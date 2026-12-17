"""Rule-based topic check: does a judgment actually mention what the user searched for?

Param 2 ranks by meaning, but a high similarity score alone does not prove a judgment is on topic
(for example, a narcotics bail order scores high for "bail in dowry cases"). This module adds a plain
text check on top of the model — no extra model calls, no credits:

1. The query is split into *concepts* (its content words; filler words are dropped). Each concept
   gets its variants in other languages from a hand-checked legal glossary (below) and from a
   dictionary learnt from the Supreme Court's own official translations (src/build_terms.py).
2. Each judgment's searchable words are the union of all its indexed language versions, so a Hindi
   query word also matches the Tamil copy of a judgment whose Hindi copy contains it.
3. Coverage = the share of the query's concepts a judgment contains, weighted so rare (topic) words
   count more than common ones ("dowry" outweighs "bail").

Coverage is used to (a) stop "Strong" labels on judgments that don't mention the topic, (b) lift
judgments that do, and (c) tell the user when the collection has nothing on a concept.
"""
import json
import math
import re
from bisect import bisect_left
from collections import defaultdict

from src.config import INDEX
from src.hinglish import LEXICON

# --------------------------------------------------------------------------------- glossary
# One row per legal concept: variants in English, Hinglish and Indian languages. Matching is by word
# start, so a stem ("compensat", "दुर्घटन") also matches inflected forms. Multi-word variants need all
# of their words present. Keep entries to terms we are sure of.
GLOSSARY = [
    ("dowry", "dahej dahez दहेज हुंडा வரதட்சணை వరకట్న દહેજ যৌতুক পণ ਦਾਜ ସ୍ତ୍ରୀଧନ സ്ത്രീധന ವರದಕ್ಷಿಣೆ ଯୌତୁକ 304b 498a"),
    ("bail", "zamanat jamanat zamaanat जमानत ज़मानत जामीन பிணை ஜாமீன் జామీను బెయిల్ જામીન জামিন ਜ਼ਮਾਨਤ ਜਮਾਨਤ ജാമ്യ ಜಾಮೀನು ଜାମିନ"),
    ("anticipatory", "agrim अग्रिम अटकपूर्व முன்ஜாமீன் முன்_ஜாமீன் ముందస్తు આગોતરા"),
    ("custody", "guardianship guardian अभिरक्षा संरक्षकता अभिभावक कस्टडी hirasat"),
    ("child", "children minor juvenile बच्चा बच्चे बच्चों बालक बालिका नाबालिग अवयस्क குழந்தை சிறுவர் పిల్ల బాల બાળક শিশু ਬੱਚ കുട്ടി ಮಗು ଶିଶୁ"),
    ("accident", "crash durghatna hadsa दुर्घटन अपघात விபத்து ప్రమాద અકસ્માત দুর্ঘটনা ਹਾਦਸ അപകട ಅಪಘಾತ ଦୁର୍ଘଟଣା"),
    ("motor vehicle", "motor vehicle vehicles truck road सड़क वाहन मोटर ट्रक வாகன சாலை వాహన રોડ વાહન"),
    ("aircraft", "airplane aeroplane plane flight flights aviation airline airlines airport aircrash विमान हवाई उड़ान விமான వానూర్తి విమాన વિમાન বিমান ਜਹਾਜ਼ വിമാന ವಿಮಾನ ବିମାନ"),
    ("railway", "railways rail रेल रेलवे ट्रेन ரயில் రైలు રેલ রেল ਰੇਲ റെയിൽ ರೈಲು"),
    ("ship", "vessel boat maritime जहाज नाव கப்பல் ఓడ"),
    ("death", "died deceased maut mrityu मृत्यु मौत मृतक मरण இறப்பு மரண మరణ મૃત્યુ মৃত্যু ਮੌਤ മരണ ಮರಣ ମୃତ୍ୟୁ"),
    ("compensation", "compensat muavza muavaza muavja harjana मुआवज मुआवज़ प्रतिकर भरपाई இழப்பீடு పరిహార વળતર ক্ষতিপূরণ ਮੁਆਵਜ਼ നഷ്ടപരിഹാര ಪರಿಹಾರ କ୍ଷତିପୂରଣ"),
    ("murder", "hatya qatl katl हत्या खून கொலை హత్య હત્યા হত্যা খুন ਕਤਲ കൊലപാതക ಕೊಲೆ ହତ୍ୟା"),
    ("rape", "balatkar बलात्कार दुष्कर्म அத்துமீற అత్యాచార બળાત્કાર ধর্ষণ ਬਲਾਤਕਾਰ ബലാത്സംഗ ಅತ್ಯಾಚಾರ ଧର୍ଷଣ"),
    ("sexual", "pocso पॉक्सो लैंगिक यौन பாலியல் లైంగిక જાતીય যৌন ਜਿਨਸੀ ലൈംഗിക ಲೈಂಗಿಕ"),
    ("cheque", "cheques dishonour dishonor bounce check-bounce चेक धनादेश காசோலை చెక్కు ચેક চেক ਚੈੱਕ ചെക്ക് ಚೆಕ್ negotiable परक्राम्य"),
    ("divorce", "talaq talak talaak तलाक घटस्फोट விவாகரத்து విడాకు છૂટાછેડા বিবাহবিচ্ছেদ ਤਲਾਕ വിവാഹമോചന ವಿಚ್ಛೇದನ"),
    ("maintenance", "alimony guzara gujara kharcha भरण-पोषण भरणपोषण गुजारा पोटगी ஜீவனாம்சம் భరణ ભરણપોષણ খোরপোষ ਗੁਜ਼ਾਰਾ ജീവനാംശ ಜೀವನಾಂಶ"),
    ("acquisition", "adhigrahan अधिग्रहण अर्जन भूसंपादन கையகப்படுத்த భూసేకరణ సేకరణ સંપાદન অধিগ্রহণ ಸ್ವಾಧೀನ"),
    ("land", "zameen jameen zamin bhumi भूमि जमीन ज़मीन நில భూమి જમીન জমি ਜ਼ਮੀਨ ഭൂമി ಭೂಮಿ ଜମି"),
    ("property", "properties संपत्ति सम्पत्ति मालमत्ता சொத்து ఆస్తి મિલકત সম্পত্তি ਜਾਇਦਾਦ സ്വത്ത് ಆಸ್ತಿ ସମ୍ପତ୍ତି"),
    ("tenant", "tenancy tenants kirayedar kiraydar किरायेदार किराएदार भाडेकरू வாடகை అద్దె ભાડુઆત ভাড়াটে ਕਿਰਾਏਦਾਰ വാടക ಬಾಡಿಗೆ"),
    ("eviction", "evict bedakhli बेदखल"),
    ("theft", "chori चोरी திருட்டு దొంగతన ચોરી চুরি ਚੋਰੀ മോഷണ ಕಳ್ಳತನ ଚୋରି"),
    ("cheating", "fraud dhokha धोखाधड़ी छल फसवणूक மோசடி మోసం છેતરપિંડી প্রতারণা ਧੋਖਾਧੜੀ വഞ്ചന ವಂಚನೆ"),
    ("corruption", "bribe bribery rishwat bhrashtachar भ्रष्टाचार रिश्वत லஞ்ச అవినీతి లంచ ભ્રષ્ટાચાર দুর্নীতি ਭ੍ਰਿਸ਼ਟਾਚਾਰ അഴിമതി ಭ್ರಷ್ಟಾಚಾರ"),
    ("narcotics", "narcotic ndps drugs drug ganja charas मादक गांजा नशीले போதை கஞ்சா మాదక గంజాయి માદક মাদক ਨਸ਼ੀਲ മയക്കുമരുന്ന് ಮಾದಕ"),
    ("forest", "forests jungle वन जंगल காடு வன అటవీ అడవి જંગલ বন ਜੰਗਲ ವನ ಅರಣ್ಯ"),
    ("reservation", "quota aarakshan आरक्षण இடஒதுக்கீடு రిజర్వేషన్ અનામત সংরক্ষণ ਰਾਖਵਾਂਕਰਨ സംവരണ ಮೀಸಲಾತಿ"),
    ("dismissal", "dismissed termination terminated barkhast बर्खास्त सेवामुक्त பணிநீக்க తొలగింపు"),
    ("pension", "pensions पेंशन ஓய்வூதிய పింఛన్ పెన్షన్"),
    ("disability", "disabled disabilities divyang viklang दिव्यांग विकलांग निःशक्त மாற்றுத்திறனா దివ్యాంగ દિવ્યાંગ প্রতিবন্ধী ഭിന്നശേഷി ಅಂಗವಿಕಲ"),
    ("cruelty", "harassment pratadna क्रूरता प्रताड़ना उत्पीड़न கொடுமை క్రూరత"),
    ("domestic violence", "घरेलू_हिंसा குடும்ப_வன்முறை గృహ_హింస"),
    ("kidnapping", "abduction kidnap apharan अपहरण ஆள்கடத்தல் కిడ్నాప్ અપહરણ অপহরণ ਅਗਵਾ"),
    ("quash", "quashing quashed quashment radd रद्द निरस्त अपास्त ரத்து రద్దు રદ"),
    ("recovery", "vasooli vasuli वसूली sarfaesi"),
    ("award", "awards अवार्ड पंचाट अधिनिर्णय"),
    ("reassessment", "reassess पुनर्मूल्यांकन पुनर्निर्धारण"),
    ("inquiry", "enquiry jaanch janch जांच जाँच विभागीय விசாரணை విచారణ"),
    ("arbitration", "arbitral arbitrator मध्यस्थ माध्यस्थम நடுவர் మధ్యవర్తి"),
    ("consumer", "upbhokta उपभोक्ता நுகர்வோர் వినియోగదారు"),
    ("pollution", "environment environmental प्रदूषण पर्यावरण மாசு சுற்றுச்சூழல் కాలుష్య పర్యావరణ"),
    ("election", "elections chunav चुनाव निर्वाचन தேர்தல் ఎన్నిక"),
    ("cryptocurrency", "cryptocurrencies bitcoin क्रिप्टोकरेंसी"),
    ("marriage", "vivah shadi विवाह शादी திருமண వివాహ લગ્ન বিবাহ ਵਿਆਹ വിവാഹ ಮದುವೆ"),
    ("testament", "wasiyat vasiyat वसीयत உயில் వీలునామా"),
    ("partition", "batwara bantwara बंटवारा विभाजन பாகப்பிரிவினை"),
    ("employment", "employee employees service job jobs naukri sarkari_naukri नौकरी सेवा பணி ఉద్యోగ"),
    ("tax", "taxes taxation income-tax gst कराधान आयकर வரி పన్ను"),
    ("natural justice", "नैसर्गिक_न्याय प्राकृतिक_न्याय இயற்கை_நீதி సహజ_న్యాయ સ્વાભાવિક_ન્યાય કુદરતી_ન્યાય ਕੁਦਰਤੀ_ਨਿਆਂ স্বাভাবিক_ন্যায় സ്വാഭാവിക_നീതി audi_alteram"),
]

# Filler words: dropped from queries before concepts are formed (English, Hindi, Hinglish, a few others).
STOP = set("""
a an the of in on at to for from by with and or not no is are was were be been being as into about
over under than then this that these those it its which who whom whose what when where why how
case cases matter matters related relating regarding concerning issue issues law laws legal court
courts judgment judgments judgement judgements order orders decision decisions ruling rulings
rejected rejection granted grant application applications petition petitions principle principles
followed follow dispute disputes between without against regarding filed whether
right rights person persons public people proceeding proceedings criminal logon log government
rule rules permission
கொள்கை மீறல் உரிமை உரிமைகள் విధానం ఉల్లంఘన हक्क
క్రిమినల్ आपराधिक
विवाद विवादों आरोपी अभियुक्त सिद्धांत सिद्धांतों उल्लंघन व्यक्ति व्यक्तियों अधिकार अधिकारों लोग लोगों कलम
under section sections act acts india indian supreme high district can could should would shall
will may might do does did get got any all some such other same new old me my we our you your
से में का की के को पर और या है हैं था थी थे हो होना होता होती लिए लिये कैसे क्या कौन कब कहां कहाँ
जुड़े जुड़ा जुड़ी जुड़ा संबंधित सम्बन्धित संबंधी बारे बारें एक यह वह इस उस इन उन जो तो भी ही न नहीं
मामला मामले मामलों मामलें केस केसों विषय प्रकरण अदालत न्यायालय फैसला फैसले निर्णय आदेश धारा अधिनियम
ka ki ke ko me mein mai se par aur ya hai hain tha thi kaise kya kab kahan liye liya wala wali wale
mamla mamle mamlon kaise jaankari bare baare bina vivad pareshan pareshaan jhagda jhagde chahiye milega milegi sakta sakti nahi nahin mili kab kaun kar karna karne karein kare hota hoti
மற்றும் உள்ள இல் ஒரு என்ன எப்படி வழக்கு வழக்குகள் வழக்குகளில் தீர்ப்பு
మరియు లో ఒక ఏమి ఎలా కేసు కేసులు తీర్పు
आणि मध्ये चा ची चे कसे काय प्रकरणे
""".split())

_SPLIT = re.compile(r"[\s\.,;:!?()\[\]{}\"'‘’“”/\\|–—\-+*=<>#@&%~`^_]+")


def words(text):
    """Script-safe tokeniser (Python's \\w misses Indic vowel signs, so split on punctuation instead)."""
    return [w for w in _SPLIT.split(str(text).lower()) if w]


HINGLISH_MARKERS = set("ka ki ke ko me mein mai se par aur hai hain tha thi kaise kya kab liye wala wali wale "
                       "nahi nahin mili mila hua hui gaya gayi karna kare ke liye ne".split())


def _is_filler(w, hinglish):
    """In a Hinglish query, an unknown romanised word is usually filler ('mili', 'hua'). In English or
    Indian-script queries, an unknown word (e.g. 'drones', 'सरोगेसी') is a real topic the collection lacks."""
    return hinglish and w.isascii()


def _content(w):
    return w not in STOP and (len(w) >= 3 or w.isdigit() and len(w) >= 3)


class TermIndex:
    """Word index over judgments (all language versions of a judgment pooled) + query concept coverage."""

    def __init__(self, meta, folder=INDEX):
        self.group_of_row = meta.doc_id.to_numpy()
        self.groups = sorted(set(self.group_of_row))
        gpos = {g: i for i, g in enumerate(self.groups)}
        self.row_group = [gpos[g] for g in self.group_of_row]
        self.N = len(self.groups)
        post = defaultdict(set)
        gtext = defaultdict(list)
        for i, r in enumerate(meta.itertuples()):
            g = self.row_group[i]
            ws = words(f"{r.title or ''} {r.header or ''} {r.summary or ''}")
            gtext[g].append(" ".join(ws))
            for w in set(ws):
                post[w].add(g)
        self.gtext = {g: " " + " | ".join(t) + " " for g, t in gtext.items()}
        self.post = dict(post)
        self.vocab = sorted(self.post)
        # glossary + Hinglish lexicon -> variant lookup
        self.concept_of = {}
        self.variants = {}
        for head, rest in GLOSSARY:
            vs = {head} | {v.replace("_", " ") for v in rest.split()}
            self.variants[head] = vs
            for v in vs:
                self.concept_of.setdefault(v, head)
        for keys, (eng, deva) in LEXICON.items():
            keys = [k for k in keys if k not in STOP]
            if not keys:
                continue
            head = next((self.concept_of[k] for k in keys if k in self.concept_of), None)
            if head is None:   # e.g. "cheque bounce" -> "cheque"
                head = next((self.concept_of[w] for k in keys for w in words(k) if w in self.concept_of), None)
            if head is None:
                head = keys[-1]
                self.variants.setdefault(head, {head})
            self.variants[head] |= set(keys) | {w for w in words(deva) if _content(w)}
            for k in keys:
                self.concept_of.setdefault(k, head)
        # dictionary learnt from official translations (optional file; built by src/build_terms.py)
        self.learnt = {}
        f = folder / "term_dict.json"
        if f.exists():
            self.learnt = json.loads(f.read_text())

    # ---------- matching ----------
    def _groups_for_word(self, w):
        """Judgments containing a word that starts with w (inflections), or a stem of w (len >= 4)."""
        hit = set()
        if w.isdigit():
            return set(self.post.get(w, ()))
        if len(w) >= 3:
            i = bisect_left(self.vocab, w)
            while i < len(self.vocab) and self.vocab[i].startswith(w):
                hit |= self.post[self.vocab[i]]
                i += 1
        for n in range(max(4, len(w) - 4), len(w)):
            hit |= self.post.get(w[:n], set())
        return hit

    def _groups_for_variant(self, v):
        parts = [p for p in words(v) if p]
        if not parts:
            return set()
        g = self._groups_for_word(parts[0])
        for p in parts[1:]:
            g &= self._groups_for_word(p)
        if len(parts) > 1:                    # multi-word variant: the words must appear together
            phrase = " " + " ".join(parts)
            g = {x for x in g if phrase in self.gtext[x]}
        return g

    def _lookup(self, w):
        if w in self.concept_of:
            return self.concept_of[w]
        for n in range(len(w) - 1, 3, -1):
            if w[:n] in self.concept_of:
                return self.concept_of[w[:n]]
        return None

    def concepts(self, query):
        """Content concepts of a query: list of (concept, variants, word as typed)."""
        toks = words(query)
        out, seen, i = [], set(), 0
        while i < len(toks):
            two = f"{toks[i]} {toks[i + 1]}" if i + 1 < len(toks) else None
            if two and two in self.concept_of:
                head, surface, i = self.concept_of[two], two, i + 2
            elif toks[i] not in STOP and self._lookup(toks[i]):
                head, surface, i = self._lookup(toks[i]), toks[i], i + 1
            else:
                w, i = toks[i], i + 1
                if not _content(w):
                    continue
                head = surface = w
            if head in seen:
                continue
            seen.add(head)
            if head in self.variants:          # checked glossary wins over the learnt dictionary
                vs = set(self.variants[head])
            else:
                vs = {head} | set(self.learnt.get(head, []))
            out.append((head, vs, surface))
        return out

    def coverage(self, query):
        """Returns (coverage per judgment group as list of floats, info dict)."""
        cons = self.concepts(query)
        if not cons:
            return None, {"concepts": [], "missing": []}
        hinglish = any(t in HINGLISH_MARKERS for t in words(query))
        weights, matched, missing, kept, is_gloss = [], [], [], [], []
        for head, vs, surface in cons:
            g = set()
            for v in vs:
                g |= self._groups_for_variant(v)
            df = len(g)
            if df == 0 and head not in self.variants and _is_filler(head, hinglish):
                continue          # short romanised word found nowhere (Hinglish filler): ignore it
            w = math.log((self.N + 1) / (df + 1)) + 0.1
            weights.append(w if head in self.variants else 0.6 * w)   # glossary topics count more
            matched.append(g)
            is_gloss.append(head in self.variants)
            kept.append(surface if surface == head else f"{surface} ({head})")
            if df == 0:
                missing.append(surface if surface == head else f"{surface} ({head})")
        if not kept:
            return None, {"concepts": [], "missing": []}
        # the query's main topic = its rarest concept that exists in the collection
        present = [i for i, g in enumerate(matched) if g]
        gloss = [i for i in present if is_gloss[i]]
        key = max(gloss or present, key=lambda i: weights[i]) if present else None
        has_key = [False] * self.N
        if key is not None:
            for x in matched[key]:
                has_key[x] = True
        nmatch = [0] * self.N
        for g in matched:
            for x in g:
                nmatch[x] += 1
        total = sum(weights)
        cov = [0.0] * self.N
        for w, g in zip(weights, matched):
            for x in g:
                cov[x] += w / total
        shown = kept
        return cov, {"concepts": shown, "missing": missing, "_groups": matched, "_has_key": has_key, "_nmatch": nmatch, "_n": len(kept),
                     "main_topic": shown[key] if key is not None else None}
