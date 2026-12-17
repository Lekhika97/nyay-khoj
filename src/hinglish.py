"""Rule-based Hinglish (romanised Hindi) query expansion.

Param 2 is weaker on romanised Hindi than on Devanagari (our tests: ~0.87 vs ~0.96 similarity to
English). For romanised queries we append English and Devanagari equivalents of known legal words,
embed the expanded query, and average it with the original query vector. Pure dictionary lookup —
no model involved.
"""
import re

LEXICON = {
    ("zamanat", "jamanat", "zamaanat", "bail"): ("bail", "ज़मानत"),
    ("agrim", "anticipatory", "pre arrest", "pre-arrest"): ("anticipatory bail", "अग्रिम ज़मानत"),
    ("dahej", "dahez", "dowry"): ("dowry harassment", "दहेज प्रताड़ना"),
    ("talaq", "talak", "divorce", "talaak"): ("divorce dissolution of marriage", "तलाक विवाह विच्छेद"),
    ("kharcha", "guzara", "gujara", "bharan poshan", "maintenance"): ("maintenance", "भरण-पोषण"),
    ("kirayedar", "kiraydar", "kirayadar", "tenant"): ("tenant", "किरायेदार"),
    ("makan malik", "makaan malik", "landlord"): ("landlord", "मकान मालिक"),
    ("bedakhli", "khali karana", "khali karwana", "eviction"): ("eviction", "बेदखली"),
    ("zameen", "jameen", "zamin", "bhumi", "jamin"): ("land", "भूमि"),
    ("batwara", "bantwara", "partition"): ("partition of property", "बंटवारा विभाजन"),
    ("muavza", "muavaza", "muavja", "compensation", "harjana"): ("compensation", "मुआवज़ा प्रतिकर"),
    ("check bounce", "cheque bounce", "chek bounce", "check baunce"): (
        "cheque dishonour Section 138 Negotiable Instruments Act", "चेक अनादरण धारा 138 परक्राम्य लिखत"),
    ("giraftari", "giraftar", "arrest"): ("arrest", "गिरफ्तारी"),
    ("hatya", "qatl", "katl", "murder", "khoon"): ("murder", "हत्या"),
    ("chori", "theft"): ("theft", "चोरी"),
    ("dhokha", "dhokhadhadi", "fraud", "420"): ("cheating fraud", "धोखाधड़ी छल"),
    ("balatkar", "rape"): ("rape sexual assault", "बलात्कार"),
    ("durghatna", "accident", "hadsa"): ("motor accident compensation", "सड़क दुर्घटना"),
    ("naukri se nikala", "barkhast", "dismissal", "nikaal diya"): ("dismissal from service", "सेवा से बर्खास्तगी"),
    ("vasiyat", "wasiyat", "will"): ("will testament", "वसीयत"),
    ("adhigrahan", "acquisition"): ("land acquisition", "भूमि अधिग्रहण"),
    ("jungle", "van vibhag", "forest"): ("forest", "वन"),
    ("sasural", "sasuraal", "in laws", "in-laws"): ("in-laws matrimonial home", "ससुराल"),
    ("pati", "husband"): ("husband", "पति"),
    ("patni", "biwi", "wife"): ("wife", "पत्नी"),
    ("pension", "sarkari naukri", "promotion", "tarakki"): ("service matter pension promotion", "सेवा पेंशन पदोन्नति"),
    ("bhrashtachar", "rishwat", "ghoos", "bribe"): ("corruption bribery", "भ्रष्टाचार रिश्वत"),
    ("nasha", "drugs", "ganja", "charas", "ndps"): ("narcotics NDPS", "मादक पदार्थ"),
    ("tax", "kar", "income tax"): ("tax", "कर"),
    ("adalat", "court", "kachehri"): ("court", "न्यायालय"),
    ("faisla", "faisala", "judgment"): ("judgment", "निर्णय"),
    ("apil", "appeal"): ("appeal", "अपील"),
    ("saza", "sazaa", "sentence", "conviction"): ("conviction sentence", "दोषसिद्धि सज़ा"),
    ("bari", "riha", "acquittal"): ("acquittal", "दोषमुक्ति"),
    ("thekedar", "theka", "contract"): ("contract", "संविदा अनुबंध"),
    ("bijli", "electricity"): ("electricity", "बिजली विद्युत"),
    ("panchayat", "chunav", "election"): ("election", "चुनाव निर्वाचन"),
    ("aarakshan", "reservation", "quota"): ("reservation", "आरक्षण"),
    ("mazdoor", "majdoor", "workman", "labour"): ("workman industrial dispute", "कर्मकार श्रमिक"),
    ("bima", "insurance"): ("insurance", "बीमा"),
    ("bank", "loan", "karz", "karza"): ("bank loan recovery", "बैंक ऋण"),
    ("makan", "ghar", "flat", "builder"): ("house flat builder", "मकान फ्लैट"),
}

_ASCII = re.compile(r"^[\x00-\x7F]+$")


def is_romanised(query):
    """True for queries typed in Latin letters (English or Hinglish)."""
    return bool(_ASCII.match(query.strip()))


def expand(query):
    """Return an expanded query string, or None if no dictionary word matched."""
    q = " " + query.lower() + " "
    extra = []
    for variants, (en, hi) in LEXICON.items():
        if any(re.search(r"(?<![a-z])" + re.escape(v) + r"(?![a-z])", q) for v in variants):
            extra += [en, hi]
    if not extra:
        return None
    return query + " | " + " | ".join(dict.fromkeys(extra))
