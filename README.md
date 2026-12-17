# Nyay Khoj · न्याय खोज

[![CI](https://github.com/Lekhika97/nyay-khoj/actions/workflows/ci.yml/badge.svg)](https://github.com/Lekhika97/nyay-khoj/actions/workflows/ci.yml)

**Search court judgments in any language.** Describe a legal issue in English, हिन्दी, Hinglish, தமிழ், తెలుగు or मराठी, and Nyay Khoj finds the judgments that match its *meaning*, whatever language they were written in. The collection covers Supreme Court judgments with their official translations, and original Hindi bail orders from Uttar Pradesh district courts.

Built for the **BharatGen Param 2 Embeddathon** (Techfest, IIT Bombay, December 2026). **Param 2 Embedding is the only AI model in the product.** Every call is listed [below](#every-model-call).

| | |
|---|---|
| **Live demo** | [nyay-khoj.onrender.com](https://nyay-khoj.onrender.com) (free hosting: the first visit may take about a minute to wake) |
| **Demo video** | [Watch the 3-minute demo](https://drive.google.com/file/d/1UEVKINvLYaMCvIhGFsAdkk6R3G5CiiYA/view?usp=sharing) |
| **Team** | Dr. Lekhika Malhotra · Dr. Zafri Ahmed Borboruah |

---

## The problem, with an example

India's courts work in English **and** in regional languages:
- **District courts must often write in the state language.** In Uttar Pradesh that is Hindi, by law. **88% of India's 5 crore+ pending cases** sit in district courts.
- **The Supreme Court has translated 83,000+ judgments into 18 languages.** The Allahabad High Court has published 1 lakh Hindi judgments.

But every search tool matches **exact words in one language**.

**Example:** a lawyer in Lucknow types **"दहेज से जुड़े मामलों में जमानत"** (bail in dowry cases).
- **Keyword search** returns nothing useful in other languages. It only finds documents that contain those exact Hindi words.
- **Nyay Khoj** returns Supreme Court rulings on bail in dowry cases (Section 498A, anticipatory bail), with links to their English versions, *and* original Hindi bail orders from Azamgarh, Basti and Deoria district courts. All are labelled *Strong* because each actually mentions dowry and bail.
- **A topic the collection doesn't have:** for **"cryptocurrency fraud"**, it says so: *"No judgment in the current collection mentions 'cryptocurrency'"*. It does not dress up the nearest document as a match.

## What it does

- **One search box, any language:** results come from every language, ranked by meaning (Param 2 Embedding).
- **Honest match labels:**
  - **Strong:** the judgment actually mentions your topic (in any language) *and* closely matches its meaning.
  - **Good:** it mentions the main topic.
  - **Related:** it is only similar in meaning.
  - **A notice** appears when the collection has no close match.
- **One result per judgment,** with links to its other language versions, the official PDF and the authoritative English version.
- **Find similar judgments** across languages, from any judgment (no model call) or from pasted text.
- **Original Hindi district court orders,** searchable from English or Hinglish, with the outcome (bail granted or rejected).
- **Filters** by language, court, law and year; a **compare with keyword search** view.
- **Offline mode:** 95 prepared searches and "Find similar" keep working when the API is unreachable.
- **Retrieval only:** it never generates text, so it cannot invent a judgment or a citation.

## Who it's for

| User | What they get |
|---|---|
| **District court lawyers** (about 25 lakh advocates; about 76% practise in states whose lower courts work in Hindi or a regional language) | Precedent research in their own language, for a few hundred rupees a month instead of ₹30,000+ a year |
| **Legal-aid lawyers** (NALSA, 37 state and 709 district legal services authorities, 41,775 panel advocates) | A free or low-cost way to find how similar cases were decided, for clients whose records are in local languages |
| **Law students** | Free precedent research in their language, for moots and internships |
| **Judges, judicial academies and researchers** | A consistency check across courts that write in different languages |
| **Legal-tech builders** | A cross-language retrieval layer (API) to ground their tools in real judgments |

## Results

Full details, method and caveats are in **[evaluation/README.md](evaluation/README.md)**. Every test query with its actual outputs and human labels is in **[evaluation/queries_and_outputs.md](evaluation/queries_and_outputs.md)**.

| Test | Nyay Khoj | Keyword search (BM25) |
|---|---|---|
| **Lawyer-style queries, human-labelled** (35 queries in 6 languages, 279 labelled query–judgment pairs): P@5 | **0.77** | 0.41 |
| same queries: P@3 | **0.85** | 0.59 |
| Relevant results *in another language* in the top 5 (per query) | **1.9** | 0.17 |
| **Same judgment across languages** (1,207 judgments with official translations, both directions): correct one ranked first | **72%** | 2–3% (words only) |
| "Strong" label on a relevant judgment | **89%** (130 labels) | — |
| **Trap queries** on topics the collection lacks: "no close match" shown, no false Strong | **8 of 8** | — |

- **What the topic check adds:** without it (meaning only), P@5 is 0.63; the rule-based topic check adds 14 points.
- **Where keyword search does well:** it stays competitive on exact English and Hindi legal terms, which is why the product offers a comparison view.

## Languages tested

| | Languages |
|---|---|
| **Queries tested** (human-labelled evaluation) | English, Hindi, Hinglish (romanised Hindi), Tamil, Telugu, Marathi |
| **Documents searched** | English, Hindi, Telugu, Marathi, Punjabi, Tamil, Gujarati, Malayalam, Bengali, Odia (+1 Kannada judgment) |
| **Cross-language test** (known-item) | English ↔ Hindi, Telugu, Marathi, Punjabi, Tamil, Gujarati, Malayalam, Bengali, Odia |

Param 2 Embedding supports all 22 scheduled languages. The open Supreme Court dataset also has judgments in Nepali, Assamese, Konkani, Urdu and Santali, which are the next to index.

## Run it

**Requirements:** Python 3.9+.

```bash
git clone https://github.com/Lekhika97/nyay-khoj.git && cd nyay-khoj
make setup                     # python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cp .env.example .env           # add PARAM_API_KEY for live search; without it the app runs in offline mode
make web                       # http://localhost:8000
```

- **The built index is included** in `data/index/`, so the app works straight after cloning.
- **Spending cap:** `BUDGET_CAP=74.8 make web` makes the app refuse any model call past that total spend.
- **Streamlit version:** `make app` (http://localhost:8501) runs an older Streamlit version as a fallback.
- **Deployment (CI/CD):** every push runs the tests and builds the Docker image on GitHub Actions; if both pass, Render redeploys automatically (`render.yaml`, free plan). Set `PARAM_API_KEY` in Render, never in the repository. Setup: [docs/USER_MANUAL.md §7](docs/USER_MANUAL.md).
- **More:** building the index from scratch, evaluation and tests are in [docs/USER_MANUAL.md](docs/USER_MANUAL.md).

```bash
make test       # end-to-end, UI and API tests with a fake embedder (no credits)
make topic      # human-labelled evaluation: keyword vs meaning-only vs Nyay Khoj (no credits)
make traps      # trap queries on topics the collection lacks
make outputs    # rebuild evaluation/queries_and_outputs.md (no credits)
```

## Every model call

All calls go to **Param 2 Embedding** (`param2-embedding`, `POST /v1/embeddings`) through one function, `embed()` in [`src/param_client.py`](src/param_client.py).
- **Cached:** each call is cached on disk, so the same text is never sent twice.
- **Budget-capped:** calls are refused past the cap.
- **Logged:** each call is written to `data/index/calls.log`.

Full details, with request counts, are in [docs/MODEL_CALLS.md](docs/MODEL_CALLS.md).

| # | Where | When | What is sent |
|---|---|---|---|
| 1 | `src/search.py` · `Index.query_vector` | each new search (repeats come from the cache) | the query |
| 2 | `src/search.py` · `Index.query_vector` | only romanised-Hindi queries with a known legal word | the dictionary-expanded query (averaged with #1) |
| 3 | `src/search.py` · `Index.similar_text` | the user pastes judgment text | first 3,000 characters |
| 4 | `src/param_client.py` · `api_alive` | app start, then at most every 5 minutes | the word "ping" (online/offline check) |
| 5 | `src/build_index.py` | offline, once | a ~256-token summary per judgment |
| 6 | `src/calibrate.py` | offline, once | text samples per language (to measure tokens per character) |
| 7 | `src/build_query_cache.py` | offline, once | ~95 example and test queries for offline mode |
| 8 | `src/evaluation/eval_known_item.py` | evaluation only | short English/regional headnote openings |
| 9 | `src/evaluation/label_pool.py`, `label_new.py`, `eval_topic.py`, `eval_traps.py` | evaluation only | the 35 test queries and 8 trap queries (cached after first use) |

- **No other AI or ML model runs anywhere.** All of the following are deterministic code:
  - PDF text extraction (PyMuPDF), cleaning and act/section detection (regex);
  - the Hinglish dictionary;
  - the **topic check** (`src/terms.py`: a hand-checked multilingual legal glossary plus a dictionary learnt by *counting words* in the Supreme Court's official translations);
  - filters and labels.
- **Keyword search (BM25)** is a classic statistical method. It is used only in the comparison view and in evaluation, never to rank Nyay Khoj results.

**Credits used:** 72.88 of 100 Param 2 credits (728,843 tokens). That covers building the whole index (69.7), calibration, evaluation and testing.

## How it works

```
OFFLINE  Supreme Court PDFs + official translations, HLDC Hindi orders
         → text extraction, cleaning, ~256-token summary per document
         → Param 2 Embedding → 2,622 × 2,048 vectors + metadata

ONLINE   query (any language) → Param 2 Embedding (cached)
         → cosine similarity with every document (milliseconds)
         + topic check: are the query's topic words (or their translations) in the judgment?
         → one result per judgment → Strong / Good / Related labels → honest notice if nothing matches
```

See [docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md).

## Repository layout

```
README.md            this file
.env.example         variable names only (PARAM_API_KEY, HF_TOKEN) — never commit .env
.gitignore           lists .env
requirements.txt
Makefile             every command, one target per task
Dockerfile           web app container (Render, or any container host)
render.yaml          Render service: free plan, deploys after CI passes
.github/workflows/   CI: tests + Docker image check on every push
src/                 all code
  api.py             FastAPI app: search, compare, similar, catalog endpoints + static site
  web/               front end (HTML, CSS, vanilla JS): search, find similar, about, terms, privacy, credits
  search.py          ranking, filters, labels, find-similar; keyword baseline (comparison only)
  terms.py           rule-based topic check and multilingual legal glossary
  param_client.py    the only model client (cache, budget guard, audit log)
  download_sc.py, extract.py, ingest_hldc.py, metadata.py, hinglish.py   data pipeline
  calibrate.py, build_index.py, build_query_cache.py, build_terms.py      offline setup
  evaluation/        evaluation scripts (known-item, topic labels, trap queries, report generators)
  app/               Streamlit version (fallback)
  tests/             end-to-end, UI and API tests with a fake embedder
evaluation/          test queries, outputs and results
  README.md          methods, results, caveats
  queries_and_outputs.md   every test query, what Nyay Khoj returned, and the human label
  topic_queries.csv, trap_queries.csv, results/
data/index/          the built index (vectors, metadata, cached query vectors, thresholds, spend log)
docs/                product, market, how it works, data, user manual, model calls, brand, demo queries
extra/               screenshots, market research report, submission answers
```

## Documentation

| Document | Contents |
|---|---|
| [docs/PRODUCT.md](docs/PRODUCT.md) | the problem, who it's for, features, how it differs, limitations |
| [docs/MARKET.md](docs/MARKET.md) | market research: market size, competitors, business model canvas, go-to-market, 3-year plan, risks |
| [docs/HOW_IT_WORKS.md](docs/HOW_IT_WORKS.md) | pipeline, ranking, topic check, labels, web app, offline mode, scaling |
| [docs/DATA.md](docs/DATA.md) | sources, licences, what's indexed, known data issues |
| [evaluation/README.md](evaluation/README.md) | evaluation methods, results, baselines, caveats |
| [docs/USER_MANUAL.md](docs/USER_MANUAL.md) | using the app; running, building, testing and deploying it |
| [docs/DEMO_QUERIES.md](docs/DEMO_QUERIES.md) | 95 ready-made queries in 6 languages with results, and a demo script |
| [docs/MODEL_CALLS.md](docs/MODEL_CALLS.md) | complete list of model calls, with counts and spend |
| [docs/BRAND.md](docs/BRAND.md) | name, logo, colours, typography, voice |
| [extra/](extra/) | screenshots, full market research report, submission-form answers |

## Where it goes next

- **2027 — prove:**
  - index all 83,000+ Supreme Court translations, the Allahabad High Court's 1 lakh Hindi judgments, and 15+ languages;
  - run pilots with two UP district legal services authorities and a law school;
  - launch the free tier, a ₹199/month advocate plan and an API beta.
- **2028 — expand:**
  - add Hindi High Court judgments (MP, Rajasthan, Patna) and lawfully obtained district orders, reaching about 10 lakh documents;
  - add alerts, a citation and similarity graph, and campus and legal-aid licences.
- **2029 — institutionalise:**
  - a cross-language search module for court portals (e-SCR, High Court translation portals), offered as open public infrastructure;
  - enterprise API.
  - **Goal:** to be the multilingual retrieval layer for Indian justice.

The reasoning and numbers are in [docs/MARKET.md](docs/MARKET.md).

## Data, licences and credits

- **Supreme Court judgments and official translations:** *Indian Supreme Court Judgments*, AWS Open Data Registry (Dattam Labs), **CC-BY-4.0**.
- **District court orders:** *HLDC: Hindi Legal Documents Corpus* (Kapoor et al., Findings of ACL 2022), via the IL-TUR benchmark (Exploration Lab, IIT Kanpur). **CC-BY-NC 4.0**: non-commercial research and demonstration only. Names are masked in the source.
- **Model:** BharatGen **Param 2 Embedding**.
- **Open-source libraries:** NumPy, pandas and PyArrow (vector search, data) · PyMuPDF (PDF text extraction) · FastAPI, Uvicorn and httpx (web app) · Streamlit (fallback app) · rank-bm25 (keyword-search baseline, comparison only) · Requests, python-dotenv, tqdm · huggingface_hub (dataset download only, no models). Each is used under its own open-source licence.
- **Fonts:** Inter and Noto Sans (Google Fonts, SIL OFL).
- **Code:** MIT (see [LICENSE](LICENSE)).

Nyay Khoj is a research aid, not legal advice. Translations are for understanding; the English judgment is authoritative.

## Team

- **Dr. Lekhika Malhotra**
- **Dr. Zafri Ahmed Borboruah**
