# Nyay Khoj Claims India's Empty Vernacular-Search Lane

The research supports one finding: **no product on the Indian market lets a lawyer search in one language and get back judgments written or published in another**, and Nyay Khoj already shows this working. On 35 human-labelled queries (279 labelled query–judgment pairs, two labelling rounds) it reaches **Precision@5 of 0.77 against 0.41 for keyword search**, and it returns **1.9 relevant cross-language results in the top 5 against 0.17**, about 11 times more. It also passes **8 of 8 "trap" queries** on topics the collection does not cover: instead of passing off the nearest document as a match, it says there is no close match. The gap matters because **88% of India's roughly 5.4 crore pending cases sit in district courts** that mostly work in Hindi or a regional language, and **about 76% of enrolled advocates practise in states whose lower courts use those languages**. Meanwhile every paid database (SCC Online, Manupatra, CaseMine) and every free one (Indian Kanoon, eCourts, e-SCR) is built for English or single-language keyword search. The state is producing the raw material at speed: **83,000+ Supreme Court judgments in 18 languages** and **1 lakh Allahabad High Court judgments in Hindi**. None of it can be searched across languages. Our estimates put the market at a **TAM of about ₹1,190 crore (US$135M)**, a regional-first **SAM of about ₹290 crore (US$33M)** and a **year-3 SOM of about ₹7.5 crore ARR (US$0.85M)**, with a range of ₹2.6–16.8 crore. That is a real but modest business on its own. The bigger outcome depends on Nyay Khoj becoming the multilingual retrieval layer that courts, legal-aid bodies and other legal-AI products plug into, not on selling advocate subscriptions alone. For the hackathon, the pitch should open with that gap, show the cross-language demo live, put the measured lift on screen, and present a staged plan: students and legal aid first, then advocates and an API, then institutions and government.

*Conventions. Figures with a linked source are sourced. Figures marked **(est.)** are this report's estimates, with the arithmetic shown. FX is ₹88 = US$1 throughout. 1 crore = 10 million; 1 lakh = 100,000. Product metrics come from the team's own build and evaluation.*

## Demand is rising in the Hindi belt while keyword search loses users

### Google Trends shows legal search growing, Hindi demand clustering where incumbents are weakest

The team pulled Google Trends data for India from Jan 2019 to 15 Dec 2026 through the unofficial pytrends client. The output is not hosted anywhere, so **re-run each query on trends.google.com before putting a chart on a slide** ([Google Trends, example re-run](https://trends.google.com/trends/explore?date=2019-01-01%202026-12-15&geo=IN&q=case%20law)). Trends values are relative 0–100 indices within each query set. They are not search volumes and cannot be compared across sets. Four signals stand out:

- **"case law" rose about 2.6x**, from an index of 20.6 in 2019 to 54.5 in 2025.
- **"high court judgement" rose about 54%**, from 54.9 to 84.5, and Tamil Nadu ranks first regionally. That is a direct argument for Tamil support.
- **"bns" (Bharatiya Nyaya Sanhita) went from 1.0 before 2024 to 92.2 in 2026**, the largest legal-search trend in the data. Searches shifted from "ipc in hindi", which peaked at 83.1 in 2023, to "bns in hindi", which went from 0 to 30.9. The 1 July 2024 criminal-law overhaul changed section numbers (IPC 302 is now BNS 103), and practitioner guides say the change "trips up practitioners" ([LawSikho](https://lawsikho.com/blog/ipc-to-bns-conversion)). That makes search by meaning more valuable than search by section number.
- **Hindi legal searches and Indian Kanoon searches come from different places.** "ipc in hindi" is strongest in UP (100), Rajasthan (62), MP (59) and Chhattisgarh (57), and "धारा" is strongest in MP, Chhattisgarh and UP. Indian Kanoon's interest clusters in Delhi (100), Chandigarh (93), Tamil Nadu and Maharashtra, and UP, Bihar and Rajasthan are not in its top 15. The leading free tool is weakest exactly where Hindi legal demand is highest.

### Traffic is moving away from keyword search and toward AI and news

Google Trends interest in "indian kanoon" fell from 56.8 to 42.4 in 2026, a drop of about 25%, while ChatGPT interest reached a record. Semrush ranks indiankanoon.org at **3.25M monthly visits in Nov 2026, down 33.8% year on year**, while **ecourts.gov.in (+32.5%), livelaw.in (+35.5%) and barandbench.com (+78%) grew** ([Semrush trending legal sites](https://www.semrush.com/trending-websites/in/legal)). Treat the Indian Kanoon numbers as approximate. Semrush's own overview page shows 3.75M visits for Nov 2026, with 3.25M of that from organic search, and Ahrefs estimated only about 1.8M organic visits in mid-2025 ([Semrush overview](https://www.semrush.com/website/indiankanoon.org/overview/)). On a slide, say "3–4.5M monthly visits (Semrush, late 2026)". The direction is clear even if the totals are not: interest in legal information is growing, and the default keyword engine is losing share. One reading is that users are moving to AI-native search, though that is not proven. It is an opening for Nyay Khoj and also a warning, because general chatbots are absorbing the same queries.

Government infrastructure shows how large the latent audience is. The multilingual eCourts services portal gets **about 35 lakh hits a day**, and the eCourts app has **3.84 crore downloads** ([PIB, 7 Aug 2026](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc202687946901.pdf)).

### Lawyers are adopting AI but want Indian context and verifiable sources

The only Indian survey found was run by a vendor (Manupatra, May 2025, 227 respondents). Nearly **60% had used AI tools in the past year**, mostly for research, and the top barrier, cited by **42.44%**, was that tools "don't adequately support Indian laws or context" ([Manupatra Academy](https://manupatracademy.com/assets/pdf/Survey-Report-on-Adoption-of-AI-in-the-Indian-Legal-Landscape.pdf)). Courts are moving from caution to formal rules, and those rules favour retrieval over generation:

- The Kerala High Court's July 2025 policy bans AI for decisions and legal reasoning and permits only approved tools ([Bar & Bench](https://www.barandbench.com/news/in-a-first-kerala-high-court-issues-policy-for-use-of-ai-by-judges-says-no-ai-for-judgments)).
- The Supreme Court asked the Bar Council of India (BCI) to set up an expert panel after a trial judge cited an AI-generated judgment that does not exist ([Bar & Bench](https://www.barandbench.com/news/litigation/after-trial-judge-cites-ai-generated-judgment-supreme-court-asks-bci-to-set-up-expert-panel-to-examine-issue)).
- The draft *Regulations for Use of AI in Courts, 2026* keep AI assistive only ([Bar & Bench](https://www.barandbench.com/amp/story/news/lawyers-can-use-ai-ifsupreme-court-releases-draft-regulations-for-use-of-ai-in-courts-invites-inputs)). Their final status is unverified.

A tool that **only retrieves real judgments and never generates answers** sits on the safe side of every one of these rules.

### Policy money targets translation and sovereign models, not cross-language retrieval

Courts are working more in regional languages:

- Hindi is authorised in the High Courts of Rajasthan, UP, MP and Bihar, and proposals from Tamil Nadu, Gujarat, Karnataka, West Bengal and Chhattisgarh are pending ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2042983)).
- The UP Subordinate Courts (Language) Act, 1970 makes Hindi the language of UP's lower-court judgments ([IndiaCode](https://www.indiacode.nic.in/bitstream/123456789/16229/3/english_17_of_1970.pdf)).
- CJI Surya Kant has said every citizen "should be able to read an authenticated translated copy in the language of his or her state" ([newsonair](https://www.newsonair.gov.in/cji-calls-for-citizens-right-to-read-court-judgements-in-their-own-language)).

The translation output is accelerating. The Allahabad High Court took about 28 months to translate its first 50,000 judgments into Hindi and about 10 months for the next 50,000, reaching **1,00,000 on 5 Oct 2026** ([LiveLaw](https://www.livelaw.in/news-updates/allahabad-high-court-makes-1-lakh-judgments-available-hindi-through-ai-assisted-translation-554106)).

Public money is going into this work:

- **eCourts Phase III**: ₹7,210 crore, of which **₹53.57 crore** is earmarked for AI/ML in High Courts through 2027. "Legal research" and "translations" are named uses ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc202687946901.pdf)). Another source cites a ₹1,500 crore AI figure; treat it as unverified ([Policy Edge](https://www.policyedge.in/p/indian-judiciary-confirms-ai-is-in)).
- **BharatGen**, the developer of Param 2, received **₹988.6 crore under the IndiaAI Mission**, the largest single allocation ([Business Today](https://www.businesstoday.in/tech-today/story/indiaai-mission-grants-rs-1500-cr-boost-bharatgen-bags-largest-share-of-rs-989-cr-494774-2025-09-19)). DST and IIT Bombay cite ₹1,058 crore and ₹1,293 crore. Say "₹1,000+ crore in government backing".

None of this money is going into making the translated corpus searchable across languages.

### Product Hunt and funding data: an open slot and a hot category

On Product Hunt, Indian legal-research launches get little traction:

- ThePrecedent (semantic case search): **13 upvotes** ([Product Hunt](https://www.producthunt.com/products/theprecedent/launches)).
- Vaquill AI (legal data API): **3 upvotes** ([Product Hunt](https://www.producthunt.com/products/vaquill-2/launches)).
- **No multilingual or cross-language legal-search launch was found** in the Legal Services category. Its top performers are contract and consumer "AI lawyer" tools with plain pain-point taglines ([Product Hunt Legal Services](https://www.producthunt.com/categories/legal-services?order=top_free)).

Product Hunt is therefore useful for a credibility badge and for reaching API developers, not for reaching advocates.

Global legal-tech venture funding roughly doubled, from **US$2.2B in 2024 to US$4.6B in 2025**, and passed US$2.2B by late Aug 2026 ([Crunchbase News](https://news.crunchbase.com/venture/legal-tech-startuo-funding-down-ai-acquisitions-2026/)). Other trackers put 2025 at up to US$5.99B because they count differently. **Harvey raised at US$15.5B** in Sep 2026 ([Harvey](https://www.harvey.ai/blog/harvey-raises-dollar550m-at-a-dollar155b-valuation-to-help-legal-teams-own-their-intelligence)) and **Legora at US$8.8B** in Oct 2026 ([Bloomberg Government](https://news.bgov.com/artificial-intelligence/legal-ai-startup-legora-raises-funds-at-8-8-billion-valuation)).

Indian legal-tech funding is small by comparison. Equity funding was about **US$15.1M in 2024, US$58.7M in 2025 (mostly SpotDraft) and US$9.34M in 2026 to August**, per one secondary blog summarising Tracxn ([eCourtsIndia blog](https://blogs.ecourtsindia.com/2026/04/17/indian-legaltech-vc-funding-793-million-2026/)). Seed rounds cluster at about US$1.5–5M (Jhana, NYAI, Lucio, Nyayanidhi). Vernacular litigation research has **no funded leader**. That is open space, and also a sign that nobody has yet shown it can make money.

On growth potential, Ken Research sizes India AI legal-tech and compliance at **US$423M in 2025, growing 24.5% a year to US$1,962M by 2032**, with "AI legal research & litigation intelligence" at 16.7% of the total ([Ken Research](https://www.kenresearch.com/india-ai-powered-legaltech-compliance-market)). Projecting that slice forward at the same rate (est.) gives **about US$88M (₹770 crore) in 2026 and about US$170M (₹1,500 crore) by 2029**.

## Twenty products sit close, but none retrieves across languages

The competitive set falls into five groups:

- **English-first incumbents** that have added generative AI at ₹30,000–67,000 per user per year.
- **AI startups** offering LLM chat over English corpora, some of which accept Hindi prompts.
- **Government portals** that translate judgments but search one language at a time.
- **Near overlaps**: eCourtsIndia has district data but only keyword search, and NyaySetu-Indic is a student project.
- **Global analogs** that show where value builds up: in proprietary corpora and workflow embedding.

### Incumbents: deep English coverage, little district coverage, no vernacular search

**SCC Online** (Eastern Book Company) leads on quality. Web Edition Platinum costs **₹33,500 a year (US$380)**, and the AI Pro add-on costs ₹51,500–67,500 per user plus 18% GST. AI Pro is built on Azure OpenAI ([Pundora](https://pundora.in/compare-legal-research-databases-india); [Microsoft Source Asia](https://news.microsoft.com/source/asia/2026/01/21/code-of-law-how-ai-is-helping-indias-lawyers-work-faster)). Its own coverage sheet lists only "District Courts (Selected Judgments)" ([SCC Online coverage v12](https://www.scconline.com/home/docs/SCC_Online_Data_Coverage_v12.pdf)).

**Manupatra** ranges from **₹14,250 to ₹55,460 a year**. It claims 150K+ users, a vendor figure, and its interface is widely called dated ([Manupatra Advance plan](https://www.manupatra.ai/subscription-plans/advance-plan.pdf); [Judicio](https://judicio.ai/blogs/best-legal-ai-tools-india-2026)).

**Indian Kanoon** is the free default, with about 3 crore documents. Prism AI launched in Dec 2025 with a Premium tier at **₹5,000 a year** and Pro at ₹15,000, plus MCP access for AI assistants and a prepaid API at ₹0.02–0.50 per call ([Indian Kanoon pricing](https://indiankanoon.org/prism/pricing/); [IK API pricing](https://api.indiankanoon.org/pricing/)). It covers only "a few District Courts (Delhi and Bengaluru)" ([eCourtsIndia blog](https://blogs.ecourtsindia.com/2026/04/16/ecourtsindia-vs-indiankanoon-vs-scc-online-comparison/)).

**CaseMine** charges ₹12,999–41,999. Its AMICUS assistant is GPT-based, and no Indian languages are mentioned ([CaseMine FAQ](https://www.casemine.com/home/faq)). Sources disagree on whether CaseMine prices in ₹, US$ or £.

**Westlaw India's** archive is reportedly frozen at March 2021, and Lexis+ AI's Indian content is "promised, not yet shipped". Both claims rest on a single vendor blog.

**Every incumbent's AI is generative Q&A over an English corpus.**

### AI startups: crowded, thinly funded, and multilingual only at the prompt

The 2024–26 wave includes Jhana, Bharat.Law, Judicio, NYAI, Lucio, Niyam, KanoonGPT, NyayGuru, JuniorLawyer, Pundora and others. When these products say "multilingual", they mean one of two things: they translate documents, or an LLM accepts a Hindi question and answers from English judgments.

- **Bharat.Law** markets Q&A in 10 Indian languages and translation in 13, priced at ₹12,000–1,00,000 a year. The language of its corpus is not stated ([bharat.law/llms.txt](https://bharat.law/llms.txt)).
- **Judicio** claims all 22 scheduled languages at ₹9,999–24,999 a month (self-reported).
- **Pundora** explicitly lists "no district-court orders" ([Pundora](https://pundora.in/compare-legal-research-databases-india)).
- **Jhana** raised US$1.6M ([Law.com](https://www.law.com/legaltechnews/2024/09/25/india-based-startup-jhana-ai-which-offers-ai-paralegal-raises-1-6m/)) and has since shifted toward consulting and court automation.

**None indexes judgments written in Hindi or Tamil**. A Hindi district bail order cannot be found from an English query in any of them.

### Government: translating at scale, searching one language at a time

The Supreme Court's **e-SCR** uses Elasticsearch free-text search and lists which translations exist for an English-searched judgment ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2078399)). A 2023 review found no keyword search in its vernacular section, which may since have changed ([SC Observer](https://scobserver.in/?p=8374)). The **eCourts judgment portal** offers keyword search over High Court judgments. District orders can only be looked up by case number or party name, with no content search at all ([Barabanki district court circular](https://barabanki.dcourts.gov.in/?p=6824)).

The judiciary's AI tools are aimed at judges or are still experimental. SUPACE "remains in an experimental stage"; LegRAA, SHRUTI and PANINI handle research, dictation and translation ([PIB backgrounder, Feb 2026](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026211785401.pdf)). The one plan found for a Hindi judgment search engine (2021) never shipped ([Siliconeer/PIB](https://siliconeer.com/current/?p=245586)). Government is better treated as a supplier, partner and eventual buyer than as a near-term competitor.

### Nearest overlaps and the real threats

**eCourtsIndia** is the most dangerous adjacent player. It holds **34 crore+ case records, including district and taluka courts**. It says district data is "often scanned and in regional languages", and it already sells ₹2 AI order summaries and ₹250-a-month plans ([eCourtsIndia blog](https://blogs.ecourtsindia.com/2026/04/17/district-court-lawyers-forgotten-market/)). Its search is keyword-only. If it added multilingual embeddings, it would combine Nyay Khoj's capability with a far bigger corpus.

**Bharat.Law** has the multilingual marketing and could add vernacular retrieval. **Indian Kanoon** has the traffic and an MCP channel. **NyaySetu-Indic**, a student GitHub project, already runs Hindi, Marathi and Gujarati queries against an English Supreme Court corpus ([GitHub](https://github.com/Ritulaharwani29/nyaysetu-indic)). The technique itself is not secret.

### Comparison table

| Product | Type | Coverage | Vernacular / district content searchable? | Cross-language retrieval? | AI approach | Price (₹/yr unless noted) | Threat |
|---|---|---|---|---|---|---|---|
| **Nyay Khoj** | Student build on BharatGen Param 2 | 2,622 docs: SC + official translations, 500 Hindi UP bail orders; 9 doc languages | **Yes (Hindi bail orders, regional SC translations)** | **Yes: any of 22 query languages → any doc language** | Dense retrieval, find-similar, no generation | Free (hackathon) | — |
| SCC Online | Incumbent (EBC) | SC, all HCs, tribunals; 4M+ judgments | "Selected" district judgments; English only | No | Generative Q&A (Azure OpenAI) | 33,500–49,500; AI Pro 51,500–67,500 + GST | Medium: brand and quality, could add multilingual |
| Manupatra | Incumbent | SC since 1950, HCs, tribunals | Not stated; English | No (translation tool) | AI Search/Summary | 14,250–55,460 | Low–medium |
| Indian Kanoon | Free incumbent | ~3 crore docs | Delhi and Bengaluru district courts only | No | Prism AI, MCP, API | Free; 5,000 / 15,000 | **High**: traffic plus API channel |
| CaseMine | Incumbent | SC, HCs, tribunals, UK/US | No | No | GPT assistant (AMICUS) | 12,999–41,999 (currency disputed) | Low–medium |
| LegitQuest / Lexlegis | Incumbent / AI | Broad / tax | Not stated | No | Generative chat | ~29,500+ / 86,400–2,88,000 | Low |
| Westlaw / Lexis India | Global incumbents | Indian content reportedly stale (unverified) | No | No | CoCounsel / Lexis+ AI | Not stated | Low in India, high as acquirers |
| eCourtsIndia | Private aggregator | 34 crore+ case records incl. district | **District orders yes, keyword only** | No | ₹2 AI summaries | Free; ₹250/month | **High**: has the data |
| Bharat.Law (NyAi) | AI startup | SC, HC, tribunals; case tracking | Not stated | Hindi Q&A over English corpus | Generative cited answers | 12,000–1,00,000 | **High**: multilingual positioning |
| Jhana | AI startup | 16M+ docs claimed | No | Partial | AI paralegal | ₹3,300–5,000/month | Low (pivoting) |
| Judicio, Niyam, KanoonGPT, NyayGuru, JuniorLawyer | AI startups | SC/HC | No | Prompt or translation only | LLM wrappers | ₹99/day to ₹24,999/month | Low–medium, fragmented |
| Pundora | AI startup (Sept 2026) | 1.89 crore SC/HC judgments | **Explicitly no district orders** | No | AI research | Free waitlist | Low |
| e-SCR (Supreme Court) | Government | SC reported judgments + 83k translations | Translations listed, not cross-searchable | No | Elasticsearch | Free | Medium long-term; better as partner |
| eCourts judgment portal | Government | 1.69 crore HC judgments | No content search for district orders | No | Keyword | Free | Medium long-term; partner |
| Allahabad HC SUVAS | Government | 1 lakh Hindi judgments | Published as files, no search described | No | Translation | Free | Supplier |
| Adalat AI | Non-profit | Courtroom ASR, 4,000–6,000 courtrooms | Not search | No | Speech-to-text | Free to courts | Partner / B2G template |
| NyaySetu-Indic | Student GitHub | English SC corpus | No | Yes (3 Indic → English) | bge-m3 | Free | Shows the technique is replicable |

### Global analogs show where the money builds up

| Analog | Model | Outcome | Lesson for Nyay Khoj |
|---|---|---|---|
| vLex / Vincent (110 jurisdictions) | Corpus + AI research | **Acquired by Clio for US$1B** (2025) ([TechCrunch](https://techcrunch.com/2025/06/30/legal-software-company-clio-drops-1b-on-law-data-giant-vlex)) | "Data is one of the only long-term defensible competitive moats" |
| Casetext (US) | AI legal assistant | **US$650M cash to Thomson Reuters** despite "limited initial revenue" ([Thomson Reuters](https://thomsonreuters.com/en/press-releases/2023/august/thomson-reuters-completes-acquisition-of-casetext-inc)) | A technology lead can be bought before it reaches scale |
| Doctrine (France + 4 EU countries) | Non-English legal search, about 27K daily users | **Acquired by RELX** (Sept 2026) after raising only about US$14M of VC ([LexisNexis](https://www.lexisnexis.com/community/pressroom/b/news/posts/relx-completes-acquisition-of-doctrine-and-sets-ambition-to-serve-one-million-legal-professionals-across-europe)) | A single-country, non-English search leader attracts global incumbents |
| Jus Mundi (80 countries) | Multilingual arbitration search | US$22M Series B ([Artificial Lawyer](https://www.artificiallawyer.com/2024/09/12/jus-mundi-bags-22m-launches-jus-ai-arbitration-assistant/)) | 70+ institutional partnerships feed the corpus |
| Jusbrasil (Brazil) | Free SEO traffic + PRO + B2B/government | 40M+ monthly users; added a B2B unit ([Abreu Advogados](https://abreuadvogados.com/en/blogs/the-worlds-largest-legaltech/)) | Pair traffic with B2B early |
| CanLII (Canada, EN/FR) | Non-profit funded by a per-lawyer levy | BC levy rises to C$50 in 2026, partly to fund AI search ([Law Society of BC](https://www.lawsociety.bc.ca/news-and-engagement/news/overview-of-2026-fees)) | A bar-council or state funding route exists for a public-good corpus |
| Harvey / Legora | Enterprise AI workflow | US$15.5B / US$8.8B; Harvey at about 39x ARR (secondary) | The big multiples go to workflow sold to top firms, not to search alone |

Even vLex's Vincent worked only in English and Spanish as of 2023. **No comparable found anywhere offers query-in-one-language, retrieve-in-another across many low-resource languages.** The global analogs also carry a legal warning. In Sep 2026 the Third Circuit held that ROSS Intelligence's training on Westlaw headnotes was not fair use ([Haynes Boone](https://www.haynesboone.com/news/alerts/third-circuit-rejects-fair-use-for-rosss-copying-of-westlaw-headnotes)). India's *EBC v. D.B. Modak* likewise protects SCC's copy-edits and headnotes ([SC judgment](https://api.sci.gov.in/jonew/judis/30019.pdf)). Nyay Khoj must index only raw public judgment text.

## The gap is vernacular retrieval, and the moat must be built, not assumed

### Three gaps no one fills

The **first gap is cross-language retrieval over the translated corpus**. The Supreme Court has published 83,000+ translations in 18 languages and the Allahabad High Court 1 lakh in Hindi, all as single-language files with no layer that connects a Tamil query to an English ruling or an English query to a Hindi translation. Bharat.Law's founder makes the point himself: keyword search works only if "the document uses the same language as the query", while real case files mix English pleadings, Hindi evidence and Marathi revenue records ([Bar & Bench](https://www.barandbench.com/view-point/the-search-tax-indian-litigations-hidden-cost)).

The **second and more defensible gap is search by meaning over vernacular district-court orders**. About 25 crore of eCourtsIndia's records are district and taluka cases, and legacy tools were "built on SC/HC reported judgments, not district data" ([eCourtsIndia](https://blogs.ecourtsindia.com/2026/04/17/district-court-lawyers-forgotten-market/)). No product found indexes Hindi district orders for content search.

The **third gap is price**. District advocates' willingness to pay is "real, but capped at a few hundred rupees a month", and they want UPI and monthly billing (same source). SCC costs ₹30,000+, which is "a significant financial barrier" for junior advocates ([Jurigram](https://jurigram.com/advocates/resources/legal-research/scc-online-free-access-advocates)).

Nyay Khoj addresses four of the six recurring complaints about incumbents: price, language, district coverage, and AI reliability. It does not address dated interfaces or breadth of coverage. Breadth is a corpus problem to solve over three years.

### USP in one line

*"Ask in your language, find the judgment in any language, and see the real text, not an AI's guess."* For the jury, the USP has three parts: **cross-language** (query in 22 languages, results in 9 today and 15+ soon), **vernacular-first coverage** (Hindi district bail orders that no database indexes), and **retrieval-only trust** (every result is a real judgment linked to the authoritative English version, so there are no hallucinated citations). It also **admits when the collection has nothing on a topic** instead of passing off the nearest document as a match.

### Unfair advantages, ranked by how long they last

| Advantage | Evidence | How long it lasts | How to make it last |
|---|---|---|---|
| Measured cross-language lift and honest labels | P@5 0.77 vs 0.41 (keyword); cross-language relevant in top 5: 1.9 vs 0.17; "Strong" correct 89% of the time; 8/8 trap queries answered honestly | Short: multilingual embeddings are commoditising | Publish the benchmark; grow the human-labelled multilingual legal test set into an asset others cite |
| Vernacular district corpus | 500 Hindi UP bail orders today; no competitor indexes these by meaning | **Medium–long** | Aligned multilingual corpus across SC, HC and district; cleaning, OCR and alignment are hard to copy |
| Sovereign-model alignment | Built on BharatGen Param 2 (IIT Bombay, IndiaAI-funded) | Medium | Become a BharatGen reference application; use it for court "approved tool" lists (an inference, not a confirmed procurement rule) |
| Retrieval-only fits court AI rules | Kerala policy, SC white paper, the fake-judgment episode | Medium | Market "verifiable by design"; keep generation out of the core product |
| Free, growing supply side | SUVAS output is accelerating (Allahabad's second 50k took ~10 months, half the time of the first) | Long, but open to everyone | Be first to make it searchable; offer e-SCR "you translated it, we make it findable" |
| Low build cost | Whole index built for about 73 Param 2 credits at 0.10 credits per 1k tokens | Short | Use the cost advantage to give a generous free tier |
| Institutional network | IIT Bombay / Techfest / BharatGen | Medium | Convert into SINE incubation, SISFS grant and introductions to the eCommittee |

The honest assessment: **the technology alone is not a moat**. A student GitHub project already does part of it, and eCourtsIndia or Indian Kanoon could ship embeddings in a quarter. The moats Nyay Khoj must build over 2027–29 are the ones vLex and Doctrine built: a cleaned, aligned corpus; a citation and similarity graph that improves with use; institutional embedding through legal aid, courts and APIs; and a public benchmark that defines what "good" means for Indian multilingual legal retrieval.

## A ₹290 crore reachable market, ₹7.5 crore within three years

### TAM: about ₹1,190 crore (US$135M), cross-checked three ways

No published India-specific size for "legal research databases" exists, and the private revenues of SCC Online and Manupatra are not public. The TAM is therefore triangulated:

- **Top-down (Ken Research):** US$423M × 16.7% × 1.245 = **about US$88M (₹770 crore) for 2026** ([Ken Research](https://www.kenresearch.com/india-ai-powered-legaltech-compliance-market)).
- **IMARC ratio:** IMARC's 2026 India legal-services figure of **US$29.24B** ([IMARC](https://www.imarcgroup.com/india-legal-services-market)) × an assumed 0.3–0.5% spent on research gives ₹770–1,290 crore.
- **Mordor ratio:** Mordor's **US$2.64B** ([Mordor](https://www.mordorintelligence.com/industry-reports/india-legal-services-market)) × an assumed 3–5% gives ₹700–1,160 crore.

**Flag:** IMARC and Mordor differ by about 11x, probably because IMARC counts all legal fees and Mordor only organised firm revenue. Neither publishes its method. All three approaches land at **₹700–1,300 crore**.

**Bottom-up TAM (est., 2026)**

| Segment | Count (basis) | ARPU | ₹ crore/yr |
|---|---|---|---|
| Practising advocates | 25 lakh enrolled ([LawBhoomi](https://lawbhoomi.com/how-many-lawyers-are-there-in-india/)) × 50% practising (est.) = 12 lakh | ₹6,000 blended | 720 |
| Law firms + corporate legal teams | 20,000 buying entities (**unsourced placeholder**) | ₹1.5 lakh | 300 |
| Law students | 8 lakh (~2,000 colleges × 400; **unverified**) | ₹1,000 | 80 |
| Law schools (institutional) | ~2,000 ([Careers360](https://news.careers360.com/bar-council-of-india-bci-imposes-three-year-ban-on-establishing-new-law-schools-sets-stricter-compliance-rules-cles-inspections)) | ₹1 lakh | 20 |
| Judges | ~24,400 (23,558 district + 781 HC + SC) ([ThePrint](https://theprint.in/judiciary/the-long-wait-for-justice-begins-with-an-empty-judges-chair-23-posts-in-district-high-courts-vacant/2997236/)) | ₹10,000/seat | 24 |
| Judicial academies | ~30 (est.) | ₹10 lakh | 3 |
| Legal aid | 709 DLSAs × ₹50k + 37 SLSAs × ₹5 lakh + 41,775 panel advocates × ₹2,000 ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2081476)) | mixed | 14 |
| Government platforms | AI component ~₹13 crore/yr + search projects | — | 20 |
| API licensing | ~100 serious buyers among 911–960 legal-tech firms ([DealStreetAsia](https://dealstreetasia.com/stories/legal-tech-startups-india-320478)) | ₹10 lakh | 10 |
| **Total** | | | **≈1,190 (US$135M)** |

The advocate line is *potential* spend, assuming every practising advocate paid around Indian Kanoon Premium. Actual spend today is lower, which is why the Ken anchor (₹770 crore) sits below the bottom-up figure.

### SAM: about ₹290 crore (US$33M), the regional-first slice

| Segment | Arithmetic (est.) | ₹ crore/yr |
|---|---|---|
| Regional-language district advocates | 25 lakh × 76.5% in 12 regional-language states (2023 data: 15.40 of 20.13 lakh) × 50% practising × 80% district = **7.65 lakh** × ₹2,400 | 185 |
| Legal aid (all) | as in TAM | 14 |
| Judges + academies in regional states | 75% of judges (~17,700) × ₹10k + 22 academies × ₹10 lakh | 20 |
| Students and law schools (Hindi belt + South) | 60% of TAM student and institutional lines | 60 |
| Government | 50% of TAM line | 10 |
| API licensing | 50% of TAM line | 5 |
| **Total** | | **≈294, stated as ₹250–300 crore (US$28–34M)** |

The model is most sensitive to the practising share. At 40% instead of 50%, the advocate line falls to ₹146 crore and SAM to about ₹255 crore.

### SOM: about ₹7.5 crore ARR by December 2029 (base case)

| Line | Conservative | **Base** | Upside |
|---|---|---|---|
| Paying regional advocates × ₹2,400 | 3,850 (0.5%) → ₹0.9 cr | **11,550 (1.5%) → ₹2.8 cr** | 23,100 (3%) → ₹5.5 cr |
| Legal aid (SLSA ₹5 lakh, DLSA ₹50k) | 2 + 20 → ₹0.2 cr | **5 + 75 → ₹0.6 cr** | 10 + 200 → ₹1.5 cr |
| Judicial academies (₹10 lakh) | 2 → ₹0.2 cr | **5 → ₹0.5 cr** | 10 → ₹1 cr |
| Law schools (₹1 lakh) + students (₹600) | 30 + 3k → ₹0.5 cr | **100 + 10k → ₹1.6 cr** | 250 + 30k → ₹4.3 cr |
| Government module (HC / eCourts / SUVAS) | ₹0.5 cr | **₹1.0 cr** | ₹2 cr |
| API licences (₹10 lakh) | 3 → ₹0.3 cr | **10 → ₹1.0 cr** | 25 → ₹2.5 cr |
| **SOM ARR** | **₹2.6 cr (US$0.3M)** | **₹7.5 cr (US$0.85M)** | **₹16.8 cr (US$1.9M)** |
| Share of SAM | ~1% | ~2.6% | ~6% |

**Sanity check.** Lawyered, a comparable Indian legal startup, reported **₹4.5 crore revenue in FY25** after about four years, with a ₹1.8 crore loss ([Inc42](https://inc42.com/company/lawyered/financials/)). The base case is therefore ambitious for a student team and depends on landing at least one institutional contract. Present ₹7.5 crore as the base and ₹2.6 crore as the floor.

Freemium arithmetic also sets the user target. At 2–3% conversion, a common planning range given global norms of 3–5% ([ChartMogul](https://chartmogul.com/reports/saas-conversion-report/)) and Indian price sensitivity, 11,550 payers needs **about 4–5 lakh monthly active users**. That is roughly a tenth of Indian Kanoon's monthly visits.

**What a unicorn would require.** At Harvey-like 30–40x ARR, a ₹8,800 crore (US$1B) valuation needs about **US$25–35M (₹220–310 crore) of ARR**. That is roughly the *entire* SAM today. Nyay Khoj cannot reach that from advocate subscriptions in India. The path that could get there has four parts:

- become the **multilingual retrieval infrastructure** under Indian legal AI and government portals;
- expand into **grounded workflow**, such as drafting with retrieved precedents, once trust is established;
- reach **citizens** through Tele-Law-scale channels, which served 1 crore+ beneficiaries ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2081476));
- **export** the playbook to other multilingual jurisdictions.

The realistic alternative outcome is a strategic sale on the Doctrine or Casetext pattern.

## Business Model Canvas: nine blocks the team can transcribe

| Block | Practical answer for Nyay Khoj |
|---|---|
| **1. Key Partners** | **BharatGen / IIT Bombay**: Param 2 Embedding, credibility, SINE incubation route. **Supreme Court e-SCR / SUVAS cells** (SC, Allahabad, Patna): source of official translations (CC-BY-4.0 AWS open dataset today). **IndiaAI Mission / Bhashini**: sovereign-AI showcase and language stack. **NALSA, SLSAs, DLSAs**: legal-aid pilots. **NLUs and law colleges** (start in UP and Tamil Nadu): ambassadors and campus licences. **Agami / OpenNyAI** and philanthropies: DPG ecosystem and grants. **HLDC dataset authors**: licence for the district-order corpus. **Cloud / GPU host**: Docker deployment. Later, **an existing GeM vendor** for government procurement. |
| **2. Key Activities** | Ingest, OCR, clean and align multilingual judgments (SC → HC → district). Embed and index with Param 2; maintain hybrid semantic + keyword ranking. Grow and publish the human-labelled multilingual relevance benchmark. Build features: find-similar, filters, IPC↔BNS mapping, alerts. Run institutional pilots (DLSA, academy, campus). Create SEO pages for every judgment and translation. Keep compliance work going: licences, anonymisation, takedowns. |
| **3. Key Resources** | Param 2 Embedding access (0.10 credits per 1k tokens; whole index built for ~73 credits). The aligned corpus: 2,622 docs in 9 languages now, expandable to 15+. The labelled test set (35 queries, 279 labelled query–judgment pairs, 8 trap queries) and evaluation harness. The rule-based topic check with its multilingual legal glossary and a dictionary learnt from official translations. FastAPI + vanilla JS app with offline caching. Team skills in multilingual NLP and legal data. Techfest/IIT Bombay brand and the hackathon result. |
| **4. Value Propositions** | *Advocates (district / regional):* "Ask in Hindi, Hinglish or Tamil; find the ruling in any language," with roughly twice the useful top-5 results of keyword search (P@5 0.77 vs 0.41) and labels that admit when nothing matches, for a few hundred rupees a month instead of ₹30,000+. *Students:* free precedent research in their own language. *Legal aid:* panel lawyers find supporting precedent fast for clients who speak regional languages. *Courts / government:* makes the SUVAS translation investment findable; retrieval-only fits the AI rules. *Legal-AI builders:* a cross-language retrieval API that grounds their answers in real judgments. |
| **5. Customer Relationships** | Self-serve freemium web app (with offline mode for poor connectivity). Community-led: campus ambassadors, Hindi and Tamil tutorial content, bar-association workshops (educational, compliant with BCI Rule 36). Dedicated pilot manager for DLSAs, academies and campuses, with usage reports. Developer docs and a sandbox for API users. A feedback loop where users flag relevance, which feeds the benchmark. |
| **6. Channels** | SEO on per-judgment and per-translation pages (Indian Kanoon gets ~68% of traffic from Google organic ([Semrush](https://www.semrush.com/website/indiankanoon.org/overview/))). Campus ambassador programme. Bar-association library demos. SLSA/DLSA circulars. BharatGen/IndiaAI showcase and the Techfest network. Legal WhatsApp/Telegram communities. Product Hunt (credibility and API developers). GeM through a partner in Year 3. |
| **7. Customer Segments** | **Beachhead users:** law students in the Hindi belt and Tamil Nadu. **First paying institutional customer:** legal aid (UP DLSAs and SLSA). **Core paying individuals:** regional-language district-court advocates (~7.65 lakh, est.), juniors first. **B2B:** legal-AI startups and publishers (API). **Later institutions:** judicial academies, law schools, High Court SUVAS cells, eCourts. |
| **8. Cost Structure** | Lean team of 3–5 (est. ₹5–10 lakh/month burn in Years 1–2). Embedding compute: low, ~73 credits for the current index, scaling with corpus tokens. Vector storage and hosting. Corpus ingestion, OCR and annotation (the main variable cost). Relevance labelling by law students (paid stipends). Pilot travel and workshops. Legal and compliance (licences, DPDP). Later: a sales hire for institutions. |
| **9. Revenue Streams** | Freemium advocate subscriptions (₹199/month or ₹1,999/year; Chamber ₹4,999/year). Student Plus (₹599/year) and campus licences (₹50k–1 lakh/year). Legal-aid licences (DLSA ₹50k, SLSA ₹5 lakh/year). Judicial academy licences (~₹10 lakh/year). API (₹0.50–2 per query or ₹10 lakh/year enterprise). Government search-module projects (₹25 lakh–1 crore). Non-dilutive: prize money, SISFS (up to ₹20 lakh), philanthropy. |

## Revenue streams with pricing anchored to the market

Prices sit deliberately between **Indian Kanoon Premium (~₹5,000/year)** and the **₹250/month** frontier set by eCourtsIndia. That matches district-court economics and undercuts Manupatra's ₹14,250 entry plan by about 7x.

| Stream | Plan / unit | Price | Benchmark | What's included | Year it matters |
|---|---|---|---|---|---|
| Free tier | Individual | ₹0 | Indian Kanoon free, e-SCR | Unlimited cross-language search over SC + translations; 10 find-similar per day; offline cache | 2027 (acquisition) |
| Advocate ("Vakil") | Individual | **₹199/month or ₹1,999/year (~US$23)** | eCourtsIndia ₹250/month; SCC starter ~₹800–1,000/month ([Jurigram](https://jurigram.com/advocates/resources/legal-research/scc-online-free-access-advocates)) | Unlimited find-similar, district-order corpus, IPC↔BNS filter, saved searches, UPI monthly billing | 2027→ |
| Chamber | 1–3 seats | ₹4,999/year | Indian Kanoon Premium ₹5,000 | Alerts on new similar judgments, export, shared folders | 2028→ |
| Student Plus | Individual | ₹599/year (free with college ID for basic use) | Bar & Bench student plan ₹699–999 ([Bar & Bench](https://barandbench.com/apprentice-lawyer/annual-subscription-law-students)) | Moot research packs, multilingual similar-case lists | 2027→ |
| Campus licence | Institution | ₹50,000–1 lakh/year | NLU library budgets (NALSAR ₹3.75 crore total, 2021 ([NALSAR](https://library.nalsar.ac.in/library-acquisitions-2021/))) | IP-based access, faculty dashboard, training | 2027 pilots, 2028 paid |
| Legal aid | DLSA / SLSA | ₹50,000 / ₹5 lakh per year; panel seat ₹2,000 | No direct benchmark (est.) | Seats for panel lawyers, usage reports, Hindi/regional UI | 2027 pilots, 2028 paid |
| Judicial academy | Institution | ~₹10 lakh/year | No direct benchmark (est.) | Training module, judge accounts (free individual judge tier) | 2028→ |
| API | Per query / enterprise | ₹0.50–2 per query; ₹10 lakh/year enterprise | Indian Kanoon API ₹0.50/search ([IK API](https://api.indiankanoon.org/pricing/)) | Cross-language retrieval, find-similar, embeddings over the corpus | 2027 beta, 2028 paid |
| Government module | Project + maintenance | ₹25 lakh–1 crore | eCourts AI line ₹53.57 crore to 2027 | Cross-language search add-on for e-SCR, HC SUVAS portals or the Judgment Search Portal, possibly as an open DPG with paid hosting | 2029 |
| Non-dilutive | Grants | SISFS up to ₹20 lakh ([SISFS guidelines](https://www.startupindia.gov.in/content/dam/invest-india/Templates/public/Guidelines%20for%20Startup%20India%20Seed%20Fund%20Scheme.pdf)); Agami prize ₹10 lakh (2020 edition, dated) | Adalat AI scaled on grants and IndiaAI support | Runway for Year 1 | 2027 |

Advertising is excluded. It is weak in this category, and lawyer ads collide with Rule 36. B2C subscriptions alone are modest: at 2–3% conversion, 1 lakh monthly active users yields about 2,000–3,000 payers, or roughly ₹60–90 lakh ARR. **Institutional, API and government lines must carry about 60% of year-3 revenue** in the base case (₹4.7 of ₹7.5 crore).

## GTM: students and legal aid first, advocates and API next, government last

### Strategy in one paragraph

Copy the playbooks that have worked in India and sequence them by how hard each is for a student team:

1. **Free search with SEO, then cheap upsells** (Indian Kanoon, eCourtsIndia).
2. **Free for judges and courts → High Court pilot → state mandate.** Adalat AI went from an Ernakulam pilot in Feb 2025 to a Kerala-wide mandate in Nov 2025, backed by IndiaAI ([Elets eGov](https://egov.eletsonline.com/2025/10/kerala-high-court-makes-adalat-ai-mandatory-in-all-trial-courts-from-november/)).
3. **Campus ambassadors** (SCC Online runs 50+ across law universities ([SCC Online](https://www.scconline.com/blog/post/2026/07/22/applications-for-ebc-scc-student-ambassadors-programme-2026/))).
4. **Philanthropic and DPG ecosystems** (Agami/OpenNyAI).

Start in **Uttar Pradesh**:

- UP has the most advocates (**4.7 lakh** ([Dept of Legal Affairs](https://legalaffairs.gov.in/sites/default/files/AU2827.pdf))).
- It has the most law programmes.
- It holds **1.13 crore pending district cases**, 24% of the national district total ([LatestLY](https://www.latestly.com/india/news/court-cases-in-india-over-4-76-crore-cases-pending-in-indian-courts-92101-in-supreme-court-govt-informs-parliament-7313345.html)).
- Its lower courts must write in Hindi.
- The Allahabad High Court's 1 lakh Hindi judgments are a ready corpus.
- Nyay Khoj already indexes UP bail orders.

**Tamil Nadu** is the second wave: it is first on Google Trends for "high court judgement" and has the fastest growth in law courses.

### GTM customer segments

| Order | Segment | Why this segment, now | How to reach them | What they pay |
|---|---|---|---|---|
| 1 | **Law students** (UP, MP, Bihar, TN; moot and internship researchers) | Zero CAC through the team's network; students carry tools into chambers as juniors; heavy use builds relevance feedback | 20–50 campus ambassadors; moot-court partnerships; workshops on Hindi research methods; Techfest/IIT network | Free → Student Plus ₹599/year; campus licence ₹50k–1 lakh/year from 2028 |
| 2 | **Legal aid**: UP SLSA, DLSAs, panel advocates | Their mandate is citizens in their own language; legal aid spend is just **₹6.46 per person** ([ThePrint / IJR 2025](https://theprint.in/india/only-15-judges-per-million-population-in-the-country-2025-india-justice-report)), so a free or cheap tool fits; gives an institutional logo and testimonials; UP DLSAs work on Hindi bail matters | Pitch through the SLSA member secretary with a measured pilot (time saved per brief); NALSA conferences; Agami introductions | Pilot free in 2027 → DLSA ₹50k, SLSA ₹5 lakh/year; panel seat ₹2,000 |
| 3 | **Junior district-court advocates** (0–7 years, Hindi belt) | Largest pool (~7.65 lakh est. in SAM); priced out of SCC; bail and similar-order research is daily work | SEO on Hindi judgment pages; bar-association library demos; educational Hindi YouTube and WhatsApp content (no paid lawyer endorsements, because of Rule 36) | ₹199/month or ₹1,999/year via UPI; Chamber ₹4,999 |
| 4 | **Legal-AI builders and publishers** | 911–960 legal-tech firms, most with English-only retrieval; Indian Kanoon's API shows builders pay; the fastest B2B revenue | Developer docs, Product Hunt launch, BharatGen ecosystem, hackathon credibility | ₹0.50–2 per query; ₹10 lakh/year enterprise |
| 5 | **Judicial academies and judges** | Credibility and testimonials; "free for judges" is a proven wedge (Jhana, CaseMine) | State judicial academies in UP and TN; NJA; framed as research and training only | Free for individual judges; academy licence ~₹10 lakh/year |
| 6 | **Government**: HC SUVAS cells, e-SCR, eCourts | Large tickets and a mandate path, but slow procurement and GeM turnover thresholds | After Year-2 evidence; propose an open DPG search module with paid hosting; partner with an existing GeM vendor | ₹25 lakh–1 crore project + maintenance |

**Recommendation on who comes first.** Law students are the first *users*. Legal aid in UP is the first *institutional customer*, the lighthouse that shows a jury, a grant-maker and a court that the tool serves access to justice. **API customers and grants are the first cash.** Advocates come in once SEO and word of mouth from students and legal-aid lawyers start to compound. Keep the BCI's 2024–25 enforcement in mind ([Bar & Bench](https://www.barandbench.com/columns/lawyers-not-vendors-why-rule-36-still-matters-in-a-digital-india)): never build lawyer directories, rankings or referral features.

## Growth plan 2027–2029: prove, expand, institutionalise

| | **2027: Prove** | **2028: Expand** | **2029: Institutionalise** |
|---|---|---|---|
| Corpus | All e-SCR translations + English originals (~83k+ translated SC judgments); Allahabad HC Hindi judgments (1 lakh); HLDC licence cleared; 15+ languages | Add MP, Rajasthan and Patna HC Hindi judgments; lawfully obtained UP district orders; Tamil Nadu and Kerala regional content; **~10 lakh docs** | HC Judgment Search Portal scale (1.69 crore judgments ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2202162))) plus district orders in 3–4 states; **50 lakh+ docs** |
| Product | Free tier, Vakil plan, API beta, IPC↔BNS filter, hybrid keyword + semantic ranking | Alerts, Chamber plan, regional UI, citation/similarity graph v1, campus dashboard | Government search module (DPG option), enterprise API SLAs, grounded drafting assistant (retrieval-cited) as an add-on |
| Customers | 3 pilots: 2 UP DLSAs + 1 law school; 20 ambassadors; 2 API design partners | UP SLSA + 20 DLSAs; 1 state judicial academy; 30 campus licences; 5 API customers | 5 SLSAs + 75 DLSAs; 5 academies; 100 campuses; 10 API customers; 1 HC/eCourts contract |
| Usage | 25k MAU; 500 paying | 1.5 lakh MAU; 3,000 paying | **4–5 lakh MAU; ~11,500 paying** |
| Quality | Expand the test set from 35 to 200+ queries across 9 languages; P@5 ≥0.75; publish the benchmark | 500+ queries incl. district orders; external review by an NLU | Benchmark used by third parties; per-language quality reports |
| Revenue (est.) | ARR ₹15–25 lakh + grants (SISFS ₹20 lakh, prizes) | ARR ₹1.5–2.5 crore | **ARR ₹7.5 crore base** (₹2.6–16.8 crore range) |
| Funding / org | Incorporate, DPIIT recognition, SINE IIT Bombay incubation; BharatGen reference-app status | Seed round ~US$1.5–2M (benchmarks: Jhana US$1.6M, NYAI US$1.5M ([Entrackr](https://entrackr.com/snippets/legal-tech-startup-nyai-raises-15-mn-in-seed-round-12227113))); first sales hire | Series A readiness on institutional ARR; team ~12–15 |
| Exit test | Do users in UP come back weekly? | Does legal aid renew and pay? | Will a government body or major publisher license the retrieval layer? |

The plan follows a discipline the global analogs reward: build traffic and a B2B line together, as Jusbrasil eventually did, and lock in the corpus and institutional relationships before incumbents copy the technique. Track four metrics every year: **cross-language P@5 by language, weekly returning users in UP, institutional renewals, and the share of revenue from non-B2C lines**.

## Pitch implications: storyline, numbers to use, and risks

### Recommended storyline (5–7 minutes, about 10 slides)

1. **Hook (live).** Type the Hindi query *"दहेज से जुड़े मामलों में जमानत"* (bail in dowry cases; tested and available offline). Show Supreme Court rulings and original Hindi UP district bail orders ranked together, each labelled Strong and linked to the authoritative English text. Then type *"cryptocurrency fraud"* to show the honest "no judgment mentions…" notice. Then switch to keyword mode and show it miss them. Say: "Today, these two documents cannot find each other."
2. **Problem.** **4.79 crore** of 5.4 crore pending cases are in district courts ([NJDG mirror](https://knowmoreindia.pages.dev/judiciary)). ~76% of advocates practise where lower courts work in Hindi or a regional language. Every research tool searches in English.
3. **Why now.** 83,000+ SC judgments in 18 languages and 1 lakh Allahabad Hindi judgments, none searchable across languages. The IPC→BNS renumbering breaks section-number search. Court AI rules allow research, not generation. Param 2 makes 22-language embeddings sovereign and cheap.
4. **Solution.** One search box, 22 query languages, results in any language; find similar; retrieval only, no hallucinated citations.
5. **Proof.** **P@5 0.77 vs 0.41 (~1.9x)**; **about 11x more relevant cross-language results** in the top 5 (1.9 vs 0.17); **8 of 8 trap queries** on uncovered topics correctly show "no close match" instead of a false Strong; whole index built for ~73 credits. Be candid that keyword search stays competitive for exact legal terms, which is why the product offers both. Say that the first draft's figure (0.72) was corrected after the team found translations of one judgment being counted twice. That candour builds trust with a technical jury.
6. **Market.** TAM ₹1,190 crore → SAM ₹290 crore → SOM ₹7.5 crore ARR by 2029, with the assumptions in small print.
7. **Competition.** A 2x2 chart with *language reach* on one axis and *verifiable retrieval vs generated answers* on the other. Incumbents and LLM startups sit in English or generative quadrants; Nyay Khoj sits alone in multilingual + verifiable.
8. **Business model.** Free → ₹199/month advocates → legal aid and campus licences → API → government module.
9. **GTM and roadmap.** UP first (students, DLSAs, junior advocates), Tamil Nadu next; 2027–29 milestones table.
10. **Ask and vision.** BharatGen reference-app status, SINE incubation, an introduction to e-SCR/SUVAS for data partnership, a UP SLSA pilot. Vision: "the multilingual retrieval layer for Indian justice."

### Key numbers to put on slides

| Number | Use it as | Source / status |
|---|---|---|
| P@5 0.77 vs 0.41; P@3 0.85 vs 0.59; cross-language relevant in top 5: 1.9 vs 0.17; meaning-only version P@5 0.63 | Core proof | Team's evaluation, 35 queries, 279 labelled pairs (say "pilot evaluation") |
| 8 of 8 trap queries show "no close match"; "Strong" correct 89% of the time | Trust / honesty | Team's evaluation (`make traps`, `make topic`) |
| 2,622 docs, 9 languages, 22 query languages, ~73 credits | Build facts | Team build |
| 5.4 crore pending; 88% (4.79 crore) in district courts | Problem scale | NJDG via third-party mirror, Feb 2026; **verify live on njdg.ecourts.gov.in**; other sources give 5.03–5.93 crore, so "over 5 crore" is safest |
| ~25 lakh advocates; ~76% in regional-language-court states | Who suffers | BCI (Aug 2026); 76.5% computed from 2023 Rajya Sabha state data |
| 83,000+ SC judgments in 18 languages; 1 lakh Allahabad Hindi judgments | Supply side | PIB Aug 2026 (March 2025 count); LiveLaw Oct 2026. **Flag:** another reply gives 36,324 Hindi + 42,765 regional (~79k) |
| ₹33,500–67,500/year (SCC) vs ₹199/month | Price gap | Pundora/EBC (vendor-blog sourced); our pricing |
| 42.44% say AI tools don't support Indian law | Demand | Manupatra survey, n=227, vendor-run |
| "bns" index 1 → 92; Indian Kanoon −25–34% | Shift in demand | Google Trends re-run needed; Semrush |
| TAM ₹1,190 cr / SAM ₹290 cr / SOM ₹7.5 cr | Market | This report's estimates |
| Legal-tech VC US$2.2B → US$4.6B (2024→25); vLex US$1B, Doctrine → RELX | Investor context | Crunchbase; TechCrunch; LexisNexis |

### Risks and mitigations

| Risk | Likelihood / impact | Mitigation |
|---|---|---|
| **Data licensing**: HLDC is a research dataset; eCourts has no official API, and scraping law is unclear ([Law.asia](https://law.asia/india-data-scraping-regulation/)) | High / high | Confirm the HLDC licence before any commercial use; build on CC-BY SC data and official HC translation portals; seek a data MoU with SUVAS cells; never ingest SCC/Manupatra headnotes (*EBC v. Modak*, *TR v. ROSS*) |
| **Personal data in bail orders** (names of accused) under DPDPA 2023 | Medium / high | Follow courts' own publication practice, offer anonymised display, and run a takedown process; take legal review before scaling district corpora |
| **Fast followers**: eCourtsIndia, Indian Kanoon or Bharat.Law add multilingual embeddings | High / high | Win institutions and the corpus first; publish the benchmark; position as complement (API supplier) rather than challenger; offer the API to the followers themselves |
| **Government builds in-house** (e-SCR, PANINI) | Medium / medium | Offer an open DPG module with paid hosting and support (the OpenNyAI/Adalat precedent); turn the threat into the B2G channel |
| **Low willingness to pay** among district advocates | High / medium | Keep B2C to ~40% of revenue; lead with legal aid, campus and API; UPI monthly billing; validate with a 100-advocate survey in Lucknow, Patna and Madurai in Q1 2027 |
| **Small evaluation set** (35 queries); keyword wins on exact terms | Medium / medium | Expand to 200+ queries per year with NLU reviewers; ship hybrid ranking; report per-language scores honestly |
| **Translation quality**: SUVAS translations carry disclaimers ([SCObserver](https://scobserver.in/?p=8374)) | Medium / medium | Always link the authoritative English version; label machine translations |
| **General chatbots absorb queries** | Medium / medium | Lean on verifiability and court AI rules; sell the retrieval API *to* chatbot builders |
| **BCI Rule 36** | Low / medium | No lawyer directories, rankings or paid lawyer endorsements; keep marketing educational |
| **Model dependency** (Param 2 pricing or availability) | Low / medium | Keep the embedding layer abstracted; Param 2 is described as self-hostable; keep the index re-buildable cheaply |
| **Government procurement** (GeM turnover thresholds) | High for Year 3 / medium | Partner with an existing GeM vendor or the IIT Bombay incubator; check Startup India exemptions (unverified) |

## Conclusion

The research shows that "multilingual legal AI" in India is mostly marketing. Rivals accept a Hindi question and answer from English text. Nyay Khoj retrieves *into* Hindi and regional documents, including the district orders that hold most of India's litigation. That makes its real competitor the keyword search box, and the team's pilot already beats it on the queries that matter. The bigger strategic point is that the government is paying to create the supply (translations), sovereign-AI funding is paying for the model (Param 2), and court AI rules are steering demand toward verifiable retrieval. Nyay Khoj sits where those three policies meet, which is a stronger pitch than any single feature.

The analysis also shows what the jury pitch should not claim. Advocate subscriptions in India alone cannot produce a unicorn, and the technique can be copied. Credibility comes from saying so and then showing the moat being built: a licensed, aligned vernacular corpus; a public multilingual legal-retrieval benchmark; legal-aid and campus lighthouse customers in UP; and an API strategy that turns would-be competitors into customers. If the team frames Nyay Khoj as **the retrieval layer that makes India's translated justice findable**, the numbers, the demo and the policy story all point the same way.
