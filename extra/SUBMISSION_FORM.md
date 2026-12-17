# Submission form: ready-to-paste answers

Fill in the bracketed items yourself. **Never put the API key in this repository.** It goes only in the form.

**Project name**
Nyay Khoj (न्याय खोज)

**Use case**
Indian courts decide cases in English and in regional languages. 88% of India's 5 crore+ pending cases are in district courts, many of which must write in Hindi or the state language. The Supreme Court has also published 83,000+ official translations in 18 languages. But every legal search tool matches exact words in one language, so relevant law stays invisible across languages.
Example: a lawyer in Lucknow searching "दहेज से जुड़े मामलों में जमानत" (bail in dowry cases) needs both the Supreme Court's rulings and similar Hindi district-court bail orders. Keyword search finds neither across languages. Nyay Khoj returns both, ranked by meaning. For a topic it doesn't cover, such as "cryptocurrency fraud", it says so instead of showing a false match.

**What it does**
Type a legal issue in any language (English, Hindi, Hinglish, Tamil, Telugu, Marathi…). Param 2 Embedding ranks Supreme Court judgments, their official translations and Hindi district-court orders by meaning, in every language. A rule-based topic check labels each result Strong, Good or Related, and says honestly when the collection has nothing on a topic. Users can also find similar judgments across languages. It is retrieval only: it never generates text, so it cannot invent a citation.

**Who it's for**
District-court lawyers who work in Hindi and regional languages (about 25 lakh advocates; ~76% practise where lower courts use those languages). Also legal-aid lawyers (NALSA and state and district legal services authorities), law students, judges and judicial academies, researchers, and legal-tech builders who need cross-language retrieval.

**Future plans / vision**
- **2027:** index all 83,000+ Supreme Court translations and the Allahabad High Court's 1 lakh Hindi judgments in 15+ languages; run pilots with UP district legal-aid authorities and law schools; launch a free tier, a ₹199/month advocate plan and an API.
- **2028:** add Hindi High Court and lawfully obtained district orders (~10 lakh documents), alerts and a citation graph.
- **2029:** offer a cross-language search module for court portals as open public infrastructure.
- **Vision:** the multilingual retrieval layer for Indian justice.

**GitHub repository link**
https://github.com/Lekhika97/nyay-khoj (make it public before submitting)

**Languages tested on**
Queries: English, Hindi, Hinglish, Tamil, Telugu, Marathi (human-labelled evaluation). Documents searched: English, Hindi, Telugu, Marathi, Punjabi, Tamil, Gujarati, Malayalam, Bengali, Odia.

**Live demo link**
[add after deployment; check it opens in a private browser window]

**Presentation link**
[add Google Slides link set to "Anyone with the link"]

**API key used**
[the event key emailed to the team: enter it in the form only]

**Solo or team, and team name**
Team: [team name]

**Techfest Team ID and Competition ID**
[TM-… / BGA-…, or leave blank]

**Full names of all members**
Lekhika Malhotra; Zafri Ahmed Borboruah

**Team lead's email and phone number**
[team lead's email and phone]

**Team background**
[Tech / non-tech / mixed]

**In person or online**
[In person / online]

**Age**
[confirm whether any member is under 18]

**Declaration**
Param 2 Embedding is the only AI model in the product, the README lists every model call, and the work is our own.

---

**Key numbers to quote if asked:**
- **Lawyer-style queries:** P@5 0.77 vs 0.41 for keyword search (35 queries, 279 human-labelled pairs).
- **Cross-language:** 1.9 vs 0.17 relevant results from other languages in the top 5.
- **Same judgment across languages:** found first 72% of the time across 1,207 judgments with official translations.
- **Trap queries:** 8 of 8 correctly show "no close match".
- **Cost:** the whole index was built for ~73 Param 2 credits.
