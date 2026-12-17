# Market research

A summary of the team's market research (December 2026). The full report, with every source linked, is in [`extra/market_research_report.md`](../extra/market_research_report.md). Figures marked *(est.)* are our estimates, with the arithmetic shown in the full report. Third-party figures that conflict are flagged.

## The finding in one paragraph

**No product on the Indian market lets a lawyer search in one language and get back judgments written or published in another.** We reviewed 20+ products: paid databases, free portals, AI startups and government tools.
- **The so-called multilingual AI tools** accept a Hindi question and answer from English judgments.
- **No product indexes Hindi or regional district court orders by meaning.**

The need is large:
- **88% of India's 5 crore+ pending cases** are in district courts, which often work in Hindi or a regional language.
- **About 76% of enrolled advocates** practise in states whose lower courts use those languages.

The supply is growing fast:
- the Supreme Court has published **83,000+ judgments in 18 languages**;
- the Allahabad High Court has published **1 lakh in Hindi**, and its second 50,000 took about 10 months against about 28 for the first.

None of it can be searched across languages.

## Demand signals

| Signal | Evidence | Source / status |
|---|---|---|
| Courts write in regional languages | UP and Haryana lower courts work in Hindi; Rajasthan, UP, MP and Bihar High Courts allow Hindi (Art. 348(2)); proposals pending in Tamil Nadu, Gujarat, Karnataka, West Bengal and Chhattisgarh | Government replies, news |
| Hindi legal search clusters where incumbents are weak | "ipc in hindi" and "धारा" are searched most in UP, MP, Rajasthan, Chhattisgarh and Bihar; Indian Kanoon's interest is concentrated in Delhi, Chandigarh, Tamil Nadu and Maharashtra | Google Trends (Dec 2026); re-run on trends.google.com before quoting |
| New criminal laws broke section-number search | "bns" interest rose from 1 (2019–23) to 92 (2026); "bns in hindi" went from 0 to 31 while "ipc in hindi" fell from 83 to 17 | Google Trends (Dec 2026) |
| Keyword search is losing users | Indian Kanoon traffic about −25% to −34% year on year, while eCourts, LiveLaw and Bar & Bench grew 32–78% | Semrush (Nov 2026), Google Trends |
| Lawyers want AI that knows Indian law | ~60% had used AI tools; the top barrier (42%) was "tools don't support Indian law" | Manupatra survey, n = 227 (vendor-run) |
| Court AI rules favour retrieval over generation | Kerala HC policy (Jul 2025) bans AI for decisions but allows approved tools; SC white paper (Nov 2025) and draft regulations; a trial court cited a fake AI-generated judgment | Court documents, news |
| Policy money is in place | eCourts Phase III ₹7,210 crore (AI/ML for HCs ₹53.57 crore); IndiaAI Mission ₹10,372 crore; BharatGen ~₹988 crore | PIB (sources conflict on BharatGen's total) |

## Competitors

| Product | Type | Searches regional-language or district content? | Cross-language retrieval? | Price (₹/year) | Threat |
|---|---|---|---|---|---|
| **Nyay Khoj** | this project (Param 2) | **Yes:** Hindi district bail orders, SC regional translations | **Yes** | free (hackathon) | — |
| SCC Online | incumbent (EBC) | "selected" district judgments; English only | No | 33,500–49,500; AI Pro 51,500–67,500 + GST | Medium |
| Manupatra | incumbent | English | No (translation tool) | 14,250–55,460 | Low–medium |
| Indian Kanoon | free incumbent | Delhi and Bengaluru district courts only | No | free; Prism 5,000 / 15,000 | **High** (traffic + API) |
| CaseMine | incumbent | No | No | 12,999–41,999 (currency disputed) | Low–medium |
| eCourtsIndia | private aggregator | district orders, keyword only | No | free; ₹250/month | **High** (has the data) |
| Bharat.Law (NyAi) | AI startup | not stated | Hindi Q&A over an English corpus | 12,000–1,00,000 | **High** (multilingual positioning) |
| Jhana, Judicio, Niyam, KanoonGPT, others | AI startups | No | prompt or translation only | varies | Low–medium, fragmented |
| e-SCR, eCourts portal, HC translation portals | government | translations listed, not cross-searchable | No | free | partners more than threats |
| Adalat AI | non-profit (courtroom speech-to-text) | not search | No | free to courts | partner; template for selling to courts |
| NyaySetu-Indic | student GitHub project | No | yes (3 Indic → English) | free | shows the technique can be copied |

Several prices come from competitors' own blogs; confirm before quoting.

**Global analogs:**
- **Acquisitions show what incumbents pay for search companies:** vLex was acquired by Clio for **US$1B** (2025); Casetext by Thomson Reuters for **US$650M**; Doctrine (non-English legal search, about US$14M raised) by RELX in 2026.
- **Free traffic plus business sales works at scale:** Jusbrasil (Brazil) reached 40M+ monthly users this way.
- **Only Harvey's valuation (US$15.5B) runs to a high multiple of revenue**, and Harvey sells workflow tools, not search.

No comparable anywhere searches across many low-resource languages.

**Legal warning:**
- In 2026 a US appeals court held that ROSS's AI training on Westlaw headnotes was not fair use.
- India's *EBC v. D.B. Modak* protects SCC's editorial headnotes.

So Nyay Khoj indexes **only raw public judgment text**.

## The gap and our USP

**Three gaps no one fills:**
1. **Cross-language retrieval over the translated corpus.** The 83,000+ Supreme Court translations are single-language files.
2. **Search by meaning over regional-language district court orders.** This is the more defensible gap.
3. **Price for district advocates.** Willingness to pay is "real, but capped at a few hundred rupees a month", against ₹30,000+ for SCC Online.

**USP:** *"Ask in your language, find the judgment in any language, and see the real text, not an AI's guess."* It has four parts:
- **cross-language:** 22 query languages; 9 document languages today, 15+ next;
- **regional-language-first coverage:** Hindi district orders no database indexes;
- **retrieval-only trust:** every result is a real judgment linked to the authoritative English version;
- **honesty:** it says so when the collection has nothing on a topic.

**Unfair advantages, and how long they last:**

| Advantage | Evidence | Lasts |
|---|---|---|
| Measured cross-language lift and honest labels | P@5 0.77 vs 0.41; 1.9 vs 0.17 cross-language relevant results; Strong correct 89%; 8/8 trap queries | short: the technique can be copied, so publish the benchmark |
| Regional-language district corpus | 500 Hindi UP bail orders; nobody indexes these by meaning | medium–long |
| Sovereign-model alignment | built on BharatGen Param 2 (IIT Bombay, IndiaAI) | medium |
| Fits court AI rules | retrieval only, verifiable by design | medium |
| Low build cost | whole index for ~73 credits | short |

**Honest assessment:** the technology alone is not a moat. The moats to build are the ones vLex and Doctrine built:
- a cleaned, aligned multilingual corpus;
- a citation and similarity graph;
- institutional customers (legal aid, campuses, courts);
- a public benchmark for Indian multilingual legal retrieval.

## Market size *(est.)*

| | ₹ crore / year | US$ | How |
|---|---|---|---|
| **TAM** | **~1,190** | ~135M | Bottom-up: 12 lakh practising advocates × ₹6,000, firms, students, law schools, judges, academies, legal aid, government, API. Three top-down cross-checks land at ₹700–1,300 crore |
| **SAM** | **~290** (250–300) | ~33M | The regional-first slice: 7.65 lakh regional-language district advocates × ₹2,400 = ₹185 crore, plus legal aid, regional judges and academies, Hindi-belt and southern students, part of government and API |
| **SOM (Dec 2029)** | **~7.5 ARR** (base); 2.6 floor; 16.8 upside | ~0.85M | ~11,550 paying advocates (1.5%), 5 SLSAs + 75 DLSAs, 5 academies, 100 law schools + 10k students, 1 government module, 10 API customers |

**Caveats:**
- **The published market sizes disagree.** Indian legal-services figures differ about 11 times between IMARC (US$29B) and Mordor (US$2.6B).
- **Some TAM inputs are placeholders:** the law-firm and law-student counts have no source.
- **The base case is ambitious.** A comparable Indian legal startup, Lawyered, made ₹4.5 crore in FY25 after about four years.

## Business Model Canvas

| Block | Nyay Khoj |
|---|---|
| **Key partners** | BharatGen / IIT Bombay (model, credibility, SINE incubation) · Supreme Court e-SCR and High Court translation cells (official translations) · IndiaAI Mission / Bhashini · NALSA, state and district legal services authorities (pilots) · law universities and colleges (UP, Tamil Nadu) · Agami / OpenNyAI and philanthropies · HLDC dataset authors (licence) · cloud host · later, an existing GeM vendor for government procurement |
| **Key activities** | Collect, clean and align multilingual judgments (SC → HC → district) · embed and index with Param 2 · maintain the topic check and hybrid ranking · grow and publish the labelled multilingual benchmark · build features (find similar, IPC↔BNS mapping, alerts) · run institutional pilots · SEO pages per judgment · compliance (licences, anonymisation, takedowns) |
| **Key resources** | Param 2 access (0.10 credits per 1k tokens) · the aligned corpus (2,622 documents in 9 languages; 15+ available) · the labelled test set (35 queries, 279 pairs, 8 trap queries) and evaluation harness · the topic-check glossary and learnt dictionary · the web app · team skills in multilingual NLP and legal data · IIT Bombay / Techfest network |
| **Value propositions** | *Advocates:* ask in Hindi, Hinglish or Tamil and find the ruling in any language, with about twice the useful top-5 results of keyword search, for a few hundred rupees a month · *students:* free research in their language · *legal aid:* find precedent fast for regional-language clients · *courts / government:* makes the translation investment findable; retrieval only fits AI rules · *legal-tech builders:* a cross-language retrieval API that grounds answers in real judgments |
| **Customer relationships** | Self-serve freemium web app (with offline mode) · community: campus ambassadors, Hindi and Tamil tutorials, educational bar-association workshops (compliant with BCI Rule 36) · a pilot manager with usage reports for institutions · developer docs and a sandbox · users flag relevance, which feeds the benchmark |
| **Channels** | SEO on judgment pages (Indian Kanoon gets ~68% of traffic from Google) · campus ambassadors · bar-association library demos · legal services authority circulars · BharatGen / IndiaAI showcase and Techfest network · legal WhatsApp and Telegram communities · Product Hunt (API developers) · GeM via a partner (Year 3) |
| **Customer segments** | First users: law students (Hindi belt, Tamil Nadu) · first institution: UP legal aid · core paying individuals: ~7.65 lakh regional-language district advocates *(est.)*, juniors first · B2B: legal-tech startups and publishers (API) · later: judicial academies, law schools, High Court translation cells, eCourts |
| **Cost structure** | Lean team of 3–5 (~₹5–10 lakh/month in Years 1–2, est.) · embedding compute (low: ~73 credits for today's index) · vector storage and hosting · data collection, OCR and annotation (the main variable cost) · relevance labelling by law students · pilot travel · legal and compliance (licences, data protection) · later, an institutional sales hire |
| **Revenue streams** | Free tier · Advocate ₹199/month or ₹1,999/year · Chamber ₹4,999/year · Student ₹599/year · campus licence ₹50k–1 lakh/year · legal aid ₹50k (DLSA) / ₹5 lakh (SLSA) a year · judicial academy ~₹10 lakh/year · API ₹0.50–2 per query or ₹10 lakh/year · government module ₹25 lakh–1 crore per project · non-dilutive: Startup India Seed Fund (up to ₹20 lakh), prizes, philanthropy |

**Pricing logic:** advocate plans sit between Indian Kanoon Premium (~₹5,000/year) and eCourtsIndia's ₹250/month, about 7 times below Manupatra's entry plan. No advertising: it is weak in this category and conflicts with BCI Rule 36. At 2–3% conversion, 1 lakh monthly users gives only about ₹60–90 lakh ARR. So **institutional, API and government sales must bring in about 60% of year-3 revenue**.

## Go-to-market

**Start in Uttar Pradesh:**
- 4.7 lakh advocates, the most of any state;
- 1.13 crore pending district cases (24% of the national total);
- lower courts must write in Hindi;
- the Allahabad High Court's 1 lakh Hindi judgments are a ready corpus;
- Nyay Khoj already indexes UP bail orders.

**Second wave: Tamil Nadu**, which is first on Google Trends for "high court judgement".

| Order | Segment | Why now | How to reach them | What they pay |
|---|---|---|---|---|
| 1 | Law students (UP, MP, Bihar, TN) | zero acquisition cost; they carry tools into chambers as juniors | 20–50 campus ambassadors, moot-court partnerships, the Techfest network | free → ₹599/year; campus licence from 2028 |
| 2 | Legal aid (UP state and district authorities, panel lawyers) | their mandate is citizens in their own language; spend is just ₹6.46 per person a year; gives a lighthouse customer | a measured pilot through the member secretary; Agami introductions | pilot free → ₹50k / ₹5 lakh a year |
| 3 | Junior district advocates (Hindi belt) | the largest pool; priced out of SCC; bail research is daily work | SEO on Hindi pages, bar-association demos, educational Hindi content (no paid endorsements, because of BCI Rule 36) | ₹199/month via UPI |
| 4 | Legal-tech builders and publishers | 900+ Indian legal-tech firms, mostly English-only retrieval; fastest B2B revenue | developer docs, Product Hunt, the BharatGen ecosystem | per query or ₹10 lakh/year |
| 5 | Judicial academies and judges | credibility; "free for judges" is a proven wedge | state academies in UP and TN; framed as research and training only | free for judges; ~₹10 lakh/year per academy |
| 6 | Government (HC translation cells, e-SCR, eCourts) | big tickets but slow procurement | after Year-2 evidence; an open public-infrastructure module with paid hosting | ₹25 lakh–1 crore |

**The model to copy:** Adalat AI went from a pilot in one court (Ernakulam, Feb 2025) to a Kerala-wide mandate (Nov 2025), backed by IndiaAI.

**Sequence:**
- **First users:** students.
- **First institution:** legal aid.
- **First cash:** the API and grants.
- **Never build** lawyer directories, rankings or referrals, because of BCI Rule 36.

## Three-year plan

| | 2027: Prove | 2028: Expand | 2029: Institutionalise |
|---|---|---|---|
| Corpus | all 83k+ SC translations + English originals; Allahabad HC 1 lakh Hindi judgments; HLDC licence cleared; 15+ languages | MP, Rajasthan, Patna HC Hindi judgments; lawfully obtained UP district orders; TN and Kerala content; ~10 lakh documents | HC judgment portal scale (1.69 crore) plus district orders in 3–4 states; 50 lakh+ documents |
| Product | free tier, advocate plan, API beta, IPC↔BNS filter, hybrid ranking | alerts, chamber plan, regional UI, citation/similarity graph, campus dashboard | government search module (open-infrastructure option), enterprise API, grounded drafting add-on |
| Customers | 2 UP district legal-aid pilots + 1 law school; 20 ambassadors; 2 API design partners | UP state legal-aid authority + 20 districts; 1 judicial academy; 30 campuses; 5 API customers | 5 state + 75 district legal-aid authorities; 5 academies; 100 campuses; 10 API customers; 1 HC/eCourts contract |
| Usage | 25k monthly users; 500 paying | 1.5 lakh; 3,000 paying | 4–5 lakh; ~11,500 paying |
| Quality | test set 200+ queries in 9 languages; P@5 ≥ 0.75; publish the benchmark | 500+ queries incl. district orders; external review by a law university | benchmark used by others; per-language reports |
| Revenue *(est.)* | ARR ₹15–25 lakh + grants | ARR ₹1.5–2.5 crore | ARR ₹7.5 crore (₹2.6–16.8 crore range) |
| Funding | incorporate; DPIIT recognition; SINE IIT Bombay incubation | seed ~US$1.5–2M (benchmarks: Jhana US$1.6M, NYAI US$1.5M) | Series A on institutional ARR |
| Test | do UP users return weekly? | does legal aid renew and pay? | will a government body or publisher license the retrieval layer? |

**Funding context:**
- **Legal-tech VC is at a record globally:** US$2.2B (2024) to US$4.6B (2025).
- **Indian legal AI seed rounds are small:** US$1.5–5M.

**What a unicorn would take:** about US$25–35M ARR, roughly the whole SAM today. It would require:
- becoming the retrieval infrastructure under Indian legal AI and court portals;
- moving into grounded workflow;
- reaching citizens at Tele-Law scale;
- exporting the approach to other multilingual jurisdictions.

**The realistic alternative:** a strategic sale, as Doctrine and Casetext did.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| **Data licensing:** HLDC is non-commercial; eCourts has no official API | confirm licences before commercial use; build on CC-BY SC data and official HC translation portals; seek data agreements with translation cells; never ingest publisher headnotes |
| **Personal data in bail orders** (Digital Personal Data Protection Act 2023) | follow courts' publication practice; anonymised display; a takedown process; legal review before scaling district data |
| **Fast followers** (eCourtsIndia, Indian Kanoon, Bharat.Law) | win institutions and the corpus first; publish the benchmark; sell the API *to* followers |
| **Government builds in-house** (e-SCR, PANINI) | offer an open public-infrastructure module with paid hosting, as OpenNyAI and Adalat AI have done |
| **Low willingness to pay** among district advocates | keep B2C to ~40% of revenue; UPI monthly billing; validate with a 100-advocate survey (Lucknow, Patna, Madurai) |
| **Small evaluation set** (35 queries) | grow to 200+ a year with law-university reviewers; report per-language scores |
| **Translation quality** (SUVAS disclaimers) | always link the authoritative English version |
| **General chatbots** absorb queries | lean on verifiability and court AI rules; sell retrieval to chatbot builders |
| **Model dependency** | keep the embedding layer abstracted; the index can be rebuilt cheaply |

## Positioning for the pitch

- **Frame Nyay Khoj as** *"the retrieval layer that makes India's translated justice findable."* Three policies meet here:
  - the government is paying to create the supply (translations);
  - sovereign-AI funding is paying for the model (Param 2);
  - court AI rules steer demand toward verifiable retrieval.
- **Be candid** that keyword search is competitive on exact terms, and that the moat is the corpus, the benchmark and the institutional customers, not the model alone.
