# Nyay Khoj: product overview

**Search court judgments in any language.** Nyay Khoj is a research aid that finds Indian court judgments by meaning, across languages, and says so honestly when it has nothing on a topic.

## The problem

Indian courts decide cases in English **and** in regional languages:
- **District courts often must write in the state language.** In Uttar Pradesh that is Hindi, by law; Tamil Nadu's courts write in Tamil. **88% of India's 5 crore+ pending cases** are in district courts.
- **The Supreme Court publishes official translations** of its judgments in 18 languages: 83,000+ (36,000+ in Hindi). The Allahabad High Court has published 1 lakh Hindi judgments.

Legal search tools can't connect these languages:
- **Official portals** (the eCourts judgment search, the Supreme Court's e-SCR portal) match **exact words**. District court orders can be looked up only by case number or party name, not by their text.
- **Commercial databases** (SCC Online, Manupatra, CaseMine, Indian Kanoon) search **English** judgments. The AI tools that call themselves multilingual accept a Hindi question and answer from English material, or translate a judgment *after* you've found it.

**The result: relevant law is invisible across languages.**
- A lawyer searching in English never finds a Hindi order on the same point.
- A Tamil-speaking lawyer has to guess the English legal terms.
- A search for "cheque bounce" misses a judgment that says "धारा 138 परक्राम्य लिखत अधिनियम" (Section 138, Negotiable Instruments Act).

**What we checked:** 20+ commercial databases and AI tools, every official court portal, Product Hunt, and published research. We found **no product that searches by meaning across languages** over Indian judgments, and none that searches district court orders by meaning. See [MARKET.md](MARKET.md).

## Who it's for

| User | What they get |
|---|---|
| **District court lawyers** (about 25 lakh advocates; ~76% in states whose lower courts use Hindi or a regional language) | Search in Hindi, Hinglish or their own language and find relevant orders and judgments in every language, at a price they can afford |
| **Legal-aid lawyers** (NALSA, 37 state and 709 district authorities, 41,775 panel advocates) | A free or low-cost way to see how similar cases were decided, for clients whose records are in local languages |
| **Law students** | Free precedent research in their own language |
| **Litigants and citizens** | A way to see how cases like theirs were decided |
| **Judges, judicial academies, researchers** | A consistency check across courts that write in different languages |
| **Legal-tech builders** | Cross-language retrieval to ground their tools in real judgments |

## What it does

1. **One search box, any language.** Type in English, हिन्दी, Hinglish (Hindi in English letters), தமிழ், తెలుగు, मराठी and others. Results include judgments written in **any** language, ranked by meaning, not by matching words.
2. **Honest match labels.**
   - *Strong* means the judgment actually mentions your topic (in any language) and closely matches its meaning.
   - *Good* means it mentions the main topic.
   - *Related* means it is only similar in meaning.
   - When the collection has nothing on a topic, the page says so instead of presenting the nearest documents as matches.
3. **One result per judgment.** The Hindi, Tamil and English versions of a judgment appear as one card, with "Also in" links.
4. **Find similar judgments.** Pick any judgment, or paste text from one, and see the most similar judgments in *other* languages.
5. **The original and its translation.** Regional-language Supreme Court results link to the official English version.
6. **District court orders.** Original Hindi bail orders from Uttar Pradesh district courts, searchable from English and Hinglish, with the outcome (bail granted or rejected).
7. **Filters:** language, court, year, and law mentioned (acts and sections detected in English and Indian scripts). A **compare with keyword search** view shows what exact-word search would return.
8. **Works offline for prepared searches,** so the demo keeps working after the hackathon's API access ends.

## How well it works

On 35 lawyer-style queries in six languages, labelled by the team ([evaluation/README.md](../evaluation/README.md)):

| | Nyay Khoj | Keyword search |
|---|---|---|
| P@5 (share of top 5 that are relevant) | **0.77** | 0.41 |
| Relevant results from *other* languages in the top 5 | **1.9 per query** | 0.17 |
| "Strong" labels that were relevant | **89%** | — |
| Trap queries on topics we don't cover that honestly show "no close match" | **8 of 8** | — |

## What makes it different

| | Official portals | Commercial databases and AI tools | Nyay Khoj |
|---|---|---|---|
| Search by meaning | No (exact words) | Yes, over English | Yes |
| Judgments in Indian languages searchable | No | Translation after finding | **Yes** |
| Query in one language, results in another | No | No (Hindi question → English answer at best) | **Yes** |
| District court orders searchable by content | No | Keyword only (one aggregator) | **Yes (Hindi, UP)** |
| Can invent text or citations | No | Possible with chat-based tools | **No:** it only ranks real judgments |
| Says when it has nothing | — | Rarely | **Yes** |
| Price for an individual advocate | free | ₹14,000–67,500 a year | free now; planned ₹199/month |

## Why an Indian embedding model fits

- **Meaning, not words:** Param 2 places the same legal idea close together whether it's written in English, Hindi or Tamil. Across 1,207 judgments with official translations, the correct translation was ranked first about 72% of the time (Hindi 85–87%, Punjabi 88–91%), against 2–3% for exact-word search.
- **It can't make things up:** an embedding model ranks existing documents and generates nothing. That matters in law, and it fits court AI rules that allow research tools but not AI decisions.
- **Cheap at scale:** each judgment is embedded once (the whole index cost ~73 credits); each search costs one short call.
- **Indian data, Indian model:** court data can stay with a sovereign Indian model and Indian infrastructure.

## Business model and scale

The full analysis is in [MARKET.md](MARKET.md).
- **Revenue streams:**
  - a free tier, and an advocate plan at ₹199/month;
  - licences for law schools, legal-aid authorities and judicial academies;
  - an API for legal-tech builders;
  - a cross-language search module for court portals.
- **Institutional and API revenue** must carry about 60% of year-3 revenue.
- **Market *(est.)*:** TAM ~₹1,190 crore, SAM ~₹290 crore, SOM ~₹7.5 crore ARR by 2029.
- **Go-to-market:** Uttar Pradesh first (students, then legal aid, then junior district advocates), then Tamil Nadu.
- **Scale:** 1 million judgments is about 8 GB of vectors (≈2 GB with 8-bit quantisation), which fits on one server. New judgments are embedded once when published, with no retraining.

## Limitations (stated openly)

- **Upper-bound results:** the Supreme Court regional documents are official translations, so cross-language accuracy measured on them is an upper bound.
- **Small district sample:** only 500 HLDC orders are indexed (bail orders, Uttar Pradesh, 2019–21), and that data is licensed for non-commercial use only.
- **Summary only:** each judgment is represented by its ~256-token headnote or opening, not the full text.
- **The topic check is rule-based.** Its glossary covers about 50 legal concepts in 12 languages, plus a dictionary learnt from official translations. A word match isn't always a topic match: a child-protection case that mentions "custody" can be labelled Strong for "child custody".
- **Hinglish is the weakest input.** A dictionary helps, but its coverage is limited.
- **Small evaluation set:** 35 queries, labelled by the team, not by independent lawyers.
- **Not legal advice:** Nyay Khoj is a research aid.
