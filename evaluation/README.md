# Evaluation

> Full build, 17 Dec 2026: 2,622 documents (1,414 distinct judgments/orders) in 11 languages.
>
> **This folder:** [`topic_queries.csv`](topic_queries.csv) (35 lawyer-style test queries) · [`trap_queries.csv`](trap_queries.csv) (8 queries on topics the collection lacks) · [`queries_and_outputs.md`](queries_and_outputs.md) (**every test query, what Nyay Khoj returned, and the human label for each result**) · [`results/`](results/) (raw outputs and labels). The scripts that produce them are in [`src/evaluation/`](../src/evaluation/); none of them costs credits once the queries are cached.
>
> | Reproduce | Command |
> |---|---|
> | Known-item test (§1) | `make eval` |
> | Topic metrics from human labels (§2) | `make topic` |
> | Trap queries (§2) | `make traps` |
> | Rebuild `queries_and_outputs.md` | `make outputs` |

## At a glance

| Question | Result |
|---|---|
| Does a lawyer-style query return relevant judgments? | **P@5 0.77** for Nyay Khoj vs **0.41** for word-match search (35 queries, 279 human-labelled query–judgment pairs) |
| Does it find relevant judgments written in *other* languages? | **1.9 per query** in the top 5, vs **0.17** for word-match |
| Can it find the same judgment across languages? | correct translation ranked **first 72%** of the time among up to ~1,000 candidates (1,207 judgments, both directions); word-match without shared numbers: 2–3% |
| Is "Strong" trustworthy? | **89%** of Strong labels were relevant (130 labels) |
| Does it admit when it has nothing? | **8 of 8** trap queries showed a "no close match" notice and no Strong label; **0 of 35** real queries showed it wrongly |
| Languages tested | queries in **English, Hindi, Hinglish, Tamil, Telugu, Marathi**; documents in **English, Hindi, Telugu, Marathi, Punjabi, Tamil, Gujarati, Malayalam, Bengali, Odia** (+1 Kannada) |

## 1. Can it find the same judgment across languages?

### Method
The Supreme Court publishes official translations of its judgments, which gives a fair, automatic test. For every judgment indexed in English **and** in a regional language X:

| Test | Query | Must find | Searched among |
|---|---|---|---|
| English → X | English headnote summary (~256 tokens) | its version in X | **all** indexed documents in X (for Hindi: 498 Supreme Court translations + 500 HLDC orders) |
| X → English | the summary in X | its English version | **all 914** indexed English judgments |
| Short English query → X | only the first ~150 characters of the English headnote (closer to a real query) | its version in X | all documents in X (≤ 60 pairs per language, to cap cost) |

**Metrics:**
- **R@1:** correct document ranked first.
- **R@5:** correct document in the top 5.

**Baselines:**
- **Word-match search (BM25)** on the same text, standing in for today's keyword portals.
- **Word-match, words only:** the same, with digits removed. Translations share section numbers, years and case numbers, which lets word matching pair a translation with its original without understanding the text. Real users don't search by case number, so this is the fair baseline.

### Overall (1,207 pairs in each direction)

| Method | English → X: R@1 / R@5 | X → English: R@1 / R@5 |
|---|---|---|
| **Nyay Khoj (Param 2)** | **72.6% / 79.5%** | **71.3% / 76.7%** |
| Word-match (BM25) | 17.1% / 37.4% | 37.4% / 48.1% |
| Word-match, words only | 2.2% / 7.0% | 3.1% / 6.0% |

Short English query → X (448 pairs): Nyay Khoj R@1 **52.2%**, R@5 **67.0%**.

### By language (Nyay Khoj R@1 / R@5; baselines R@1)

| Language | Pairs | English → X | X → English | Short English → X | Words-only (→X / →EN) | BM25 (→X / →EN) |
|---|---|---|---|---|---|---|
| Hindi | 498 | **0.85** / 0.87 | **0.87** / 0.90 | 0.92 / 0.92 (n=60) | 0.00 / 0.03 | 0.11 / 0.52 |
| Telugu | 185 | **0.50** / 0.63 | **0.42** / 0.52 | 0.17 / 0.38 (n=60) | 0.01 / 0.03 | 0.07 / 0.17 |
| Marathi | 130 | **0.76** / 0.82 | **0.77** / 0.81 | 0.60 / 0.75 (n=60) | 0.05 / 0.02 | 0.32 / 0.21 |
| Punjabi | 99 | **0.91** / 0.96 | **0.88** / 0.93 | 0.33 / 0.67 (n=60) | 0.12 / 0.05 | 0.59 / 0.43 |
| Tamil | 94 | **0.66** / 0.69 | **0.62** / 0.70 | 0.58 / 0.65 (n=60) | 0.02 / 0.05 | 0.15 / 0.47 |
| Gujarati | 91 | **0.47** / 0.66 | **0.43** / 0.55 | 0.52 / 0.60 (n=60) | 0.01 / 0.01 | 0.01 / 0.01 |
| Malayalam | 82 | **0.70** / 0.77 | **0.68** / 0.70 | 0.63 / 0.72 (n=60) | 0.02 / 0.05 | 0.21 / 0.51 |
| Bengali | 14 | **0.43** / 0.57 | **0.29** / 0.36 | 0.21 / 0.57 (n=14) | 0.00 / 0.00 | 0.21 / 0.21 |
| Odia | 14 | **0.43** / 0.71 | **0.36** / 0.50 | 0.43 / 0.79 (n=14) | 0.07 / 0.00 | 0.14 / 0.14 |

### What it shows
- **It works across languages:** Param 2 finds the official translation of a judgment first about **72%** of the time, in either direction, among hundreds to ~1,000 candidates. Word matching manages **2–3%** once shared numbers are removed.
- **Best languages:**
  - Hindi: English → Hindi 85%, Hindi → English 87%, short query → Hindi 92%. This holds even with the 500 HLDC district orders in the Hindi pool as distractors.
  - Punjabi: 91% / 88%.
  - Marathi: 76% / 77%.
- **Middle:** Malayalam (≈70%) and Tamil (62–66%).
- **Weaker:** Telugu (42–50%), Gujarati (43–47%), and the small Bengali and Odia samples (14 pairs each). Two causes:
  1. **Content mismatch:** many Telugu and Gujarati versions translate only the judgment text, while the English version opens with a headnote. So the test compares a legal summary with a paragraph of facts. That's why short headnote queries do poorly in Telugu (17%).
  2. **Garbled extraction:** 15 Telugu PDFs had to be dropped for garbled text, a sign of poorer PDF quality in that language.
- **Word matching looks better than it is:** full BM25 does reasonably for some languages (e.g. Hindi → English 52%) purely through shared numbers. With words only it collapses to 0–12%.

### Caveats
- **Upper bound:** regional Supreme Court documents are translations of the English judgments, so this is an upper bound for native-language documents. The HLDC orders are original Hindi and are covered by §2.
- **Small samples:** Bengali and Odia have only 14 pairs each. Treat their numbers as indicative.

## 2. Do lawyer-style queries return relevant judgments?

### Method
- **Queries:** 35 written as a lawyer would search ([`topic_queries.csv`](topic_queries.csv)): English 10, Hindi 10, Hinglish 9, Tamil 2, Telugu 2, Marathi 2. Five are about bail and target the HLDC district orders.
- **Labels, in two rounds,** each pair labelled by a team member as 2 = relevant, 1 = partly relevant, 0 = not relevant:
  - **Round 1** ([`topic_pool.csv`](results/topic_pool.csv)): the meaning-only search's top 5 plus word-match's top 3 (237 rows).
  - **Round 2** ([`topic_pool_round2.csv`](results/topic_pool_round2.csv)): the 75 new judgments that the topic-checked search surfaced in its top 5.
- **Scored per judgment:** the language versions of one judgment count as **one** result. Its label is the highest label any of its versions received. This gives 279 labelled query–judgment pairs.
- **Correction:** an earlier draft counted the Hindi and Tamil copies of the same judgment as two hits (P@5 0.72). The figures below replace it.

**Systems compared** ([`src/evaluation/eval_topic.py`](../src/evaluation/eval_topic.py)):
- **Word-match (BM25):** for comparison only.
- **Nyay Khoj v1:** Param 2 meaning only.
- **Nyay Khoj v2:** the current product, Param 2 plus the rule-based topic check ([`src/terms.py`](../src/terms.py)).

**Metrics:**
- **P@3 and P@5:** the share of the top 3 or top 5 that are relevant (label ≥ 1). Unlabelled results count as not relevant; their share is reported in the "unlabelled" column.
- **Cross-language relevant:** relevant top-5 results written in a different language from the query.
- **Strong correct:** the share of "Strong" labels that land on a relevant judgment.

### Results (35 queries, 279 labelled pairs)

| System | P@3 | P@5 | Unlabelled in top 5 | Cross-language relevant in top 5 | "Strong" correct |
|---|---|---|---|---|---|
| **Nyay Khoj v2 (topic check)** | **0.85** | **0.77** | 4% | **1.89** | 89% of 130 (fully relevant: 69%) |
| Nyay Khoj v1 (meaning only) | 0.72 | 0.63 | 6% | 1.51 | 97% of 61 |
| Word-match (BM25) | 0.59 | 0.41 | 27% | 0.17 | n/a |

**P@5 by query language:**

| Query language | Word-match | v1 | **v2** | v2 cross-language relevant |
|---|---|---|---|---|
| English (10) | 0.56 | 0.64 | **0.82** | 1.7 |
| Hindi (10) | 0.50 | 0.64 | **0.72** | 1.5 |
| Hinglish (9) | 0.13 | 0.58 | **0.76** | 2.1 |
| Marathi (2) | 0.50 | 0.80 | **0.90** | 2.0 |
| Tamil (2) | 0.40 | 0.70 | **0.80** | 2.5 |
| Telugu (2) | 0.30 | 0.60 | **0.70** | 3.0 |

### What it shows
- **The topic check adds about 14 points of P@5** over meaning alone (0.63 → 0.77), and it improves every query language. Hinglish improves most (0.58 → 0.76).
- **Nyay Khoj finds relevant judgments in other languages; word-match almost never does.** That's about 1.9 relevant cross-language results in the top 5, against 0.17.
- **Word-match is competitive on exact English and Hindi terms** (P@3 0.87 for English). Its P@5 is understated because 27% of its top 5 was never labelled.
- **"Strong" is used about twice as often now and is right 89% of the time.** It is slightly less precise than v1's sparing use (97% of 61), so "Strong" means "mentions your topic and closely matches", not "certainly decisive".

### Topics the collection doesn't cover (trap queries)
Eight queries on topics absent from the collection ([`trap_queries.csv`](trap_queries.csv)): air-crash compensation (English, Hindi), cryptocurrency (English, Hinglish), satellites, drones, surrogacy (Hindi) and ragging. A query **passes** if no top-5 result is labelled Strong **and** the page shows a "no close match" / "no judgment mentions …" notice ([`src/evaluation/eval_traps.py`](../src/evaluation/eval_traps.py)).

**Result: 8 of 8 pass.** Before the topic check, these queries returned the nearest documents labelled as Strong or Good matches, for example a truck-accident case for "plane crash". None of the 35 real test queries shows the notice wrongly.

### Caveats
- **Small test set:** 35 queries, labelled by the team, not by independent lawyers. Tamil, Telugu and Marathi have 2 queries each.
- **The glossary was written while looking at failures.** The topic check uses a hand-checked legal glossary (about 50 concepts) and a dictionary learnt from the official translations. Some glossary entries were added after seeing failures on these queries, so the v2 figures are somewhat optimistic for unseen topics. A fresh query set is the next step.
- **Labels for v1** come from round 1 and are complete for its top 5 (6% unlabelled because of the per-judgment merge).

## 3. Match-strength labels

**First version:** cut-offs learned from near-identical translation pairs (median correct score 0.82). With them, real searches were almost always labelled *Weak*.

**Second version (score only):** *Good* from about 0.66 and *Strong* from about 0.74, plus an upgrade when a result stood out from the query's typical score. This still labelled off-topic judgments as Strong. For example, a narcotics bail case scored 0.75 for "bail in dowry cases".

**Current rule (search):** the label combines the score with whether the judgment actually mentions the query's topic, in any language:
- **Strong:** mentions the main topic word and most other topic words, **and** its score is at least 0.05 above the query's typical document score.
- **Good:** mentions the main topic word and at least half of the topic words.
- **Related:** similar in meaning but doesn't mention the topic. A judgment without the topic word can never be Strong.

**Find similar** (no query words) still uses the score cut-offs, recalibrated from the labels: Good ≥ 0.662, Strong ≥ 0.739.

## 4. Cost and speed

| | Full build |
|---|---|
| Documents indexed | 2,622 (Supreme Court 2,122 · HLDC 500) |
| Credits for the index | 69.7 (~266 tokens per document) |
| Credits in total (calibration, index, evaluation, cached queries, trap queries) | 72.9 (728,843 tokens) |
| Local search time (2,622 × 2,048 matrix) | a few milliseconds |
| Query embedding latency (event API) | 5–20 s per new query; cached repeats are instant |
