# How Nyay Khoj works

## Overview

```
OFFLINE (once)
  Supreme Court PDFs (English + official translations)      HLDC Hindi district-court bail orders
        │  PyMuPDF text extraction                               │  Hugging Face dataset (parquet)
        ▼                                                        ▼
  clean text ─► split header / headnote ─► summary (~256 tokens per document)
        │
        ▼
  Param 2 Embedding  ──►  vectors.npy (N × 2,048, unit length)  +  meta.parquet (title, court, date,
                                                                    outcome, language, acts, sections)
ONLINE (each search)
  query (any language)
        │  romanised Hindi? → add English + Devanagari legal synonyms (dictionary)
        ▼
  Param 2 Embedding (cached) ──► cosine similarity with all vectors (NumPy, milliseconds)
        ▼
  + section-number boost + topic check (are the query's topic words, or their translations, in the judgment?)
        ▼
  filters ─► one result per judgment ─► Strong / Good / Related labels ─► honest notice if nothing matches
```

## 1. Collecting judgments (`src/download_sc.py`)

- **Source:** the *Indian Supreme Court Judgments* open dataset on AWS (CC-BY-4.0). Each judgment is stored as `…/english/<ID>_EN.pdf`, and its official translations as `…/regional/<ID>_HIN.pdf`, `_TAM`, `_TEL` and so on. The shared `<ID>` links the original with its translations.
- **What gets downloaded:** a chosen number of regional PDFs per language, the English version of each, and some extra English judgments as distractors.
- **Metadata:** title, parties, citation, decision date and outcome come from the dataset's metadata file.

## 2. Cleaning and summarising (`src/extract.py`)

Steps, all deterministic:
1. **Extract text** with PyMuPDF.
2. **Remove noise:** margin letters (A–H, ए–ह), page numbers, glued watermark text (detected as a repeated 6-character window), and the standard "the English version is authoritative" disclaimer.
3. **Repair the text:** some translated PDFs repeat vowel signs (e.g. Telugu `పిిటిషన్` → `పిటిషన్`); runs of the same combining mark are collapsed into one.
4. **Split off the header:** citation, parties, date and bench end at the judges' bracket, e.g. `[B. V. NAGARATHNA AND P. K. MISHRA, JJ.]`. Only brackets containing a judge marker in some script (JJ., न्यायमूर्ति, ન્યાયમૂર્તિ, நீதியரசர்…) count.
5. **Skip to paragraph 1** when a translation has no headnote. These start with case numbers and party names, so we jump past the word "judgment" (ચુકાદો / తీర్పు / निर्णय…) to the first paragraph.
6. **Reject garbled files:** if fewer than 60% of a document's letters are in its language's script, it's dropped.
7. **Build the summary:** the first ~256 tokens of the headnote or opening, ending on a sentence boundary. The character limit per language comes from measured characters per token (`src/calibrate.py`, e.g. English 3.8, Hindi 3.6, Telugu 2.6).

## 3. District court orders (`src/ingest_hldc.py`)

- **Source:** HLDC bail orders, read from the gated IL-TUR dataset on Hugging Face.
- **Detected at run time:** the script finds the bail files and the Hindi text, outcome and district columns itself, since the dataset is gated and its layout can't be assumed.
- **Sampling:** balanced across district × outcome. The summary is the start of the facts and arguments.
- **Label meaning:** 1 = bail granted and 0 = rejected, verified from the wording of the judges' opinions.

## 4. Index (`src/build_index.py`)

- **One vector per document:** each summary is embedded by Param 2 and stored as a 2,048-dimensional unit vector in `vectors.npy`, with metadata in `meta.parquet`.
- **Priority order:** documents are embedded Hindi → Tamil → English versions → HLDC → other languages → extra English, so a budget stop still leaves the core index usable.
- **Resumable:** an interrupted build continues from the on-disk cache.

## 5. Search (`src/search.py`)

1. **Embed the query:** one Param 2 call, unless the exact text is already cached.
2. **Hinglish help:** if the query is in Latin letters and contains a known Hindi legal word (`src/hinglish.py`, about 45 entries), English and Devanagari equivalents are appended. The expanded query is embedded and averaged with the original. This is pure dictionary lookup; it was added because Param 2 is weakest on romanised Hindi (≈ 0.87 cross-language similarity vs ≈ 0.95 for native scripts in our tests).
3. **Score:** cosine similarity with every document vector (one matrix multiplication).
4. **Section boost:** +0.03 when the query and the document mention the same section number (regex over 10 scripts).
5. **Topic check (`src/terms.py`, plain rules, no model):** the query is split into its content words ("dowry", "bail"; filler such as "से जुड़े मामलों में" is dropped). Each word gets its equivalents in other languages from a hand-checked legal glossary (about 50 concepts across 12 languages plus Hinglish) and from a small dictionary learnt by counting words in the Supreme Court's own official translations (`src/build_terms.py`, about 1,150 word pairs). A judgment's words are pooled across all its language versions, so a Hindi query word also matches the Tamil copy of a judgment. **Coverage** is the share of the query's topic words a judgment contains, with rare words (the topic) counting more than common ones.
6. **Ranking:** score + 0.08 × coverage. Judgments that mention the topic are listed before merely related ones. All language versions of a judgment appear as **one result** ("Also in …").
7. **Filters:** language, court, year, law mentioned.
8. **Match-strength label:** *Strong* only if the judgment mentions the query's main topic word and most of its other topic words (in any language) **and** its score is clearly above that query's typical document score. *Good* if it mentions the main topic word and at least half of the topic words. Otherwise *Related*. A judgment that doesn't contain the topic can never be labelled Strong.
9. **Honest notice:** if no judgment in the collection mentions a topic word (for example "cryptocurrency"), or nothing in the results is a close match, the page says so above the results instead of presenting the nearest documents as matches.

**Find similar** uses the stored vector of the chosen judgment, so no model call is needed. **Pasted text** is embedded once.

## 6. Web app and API (`src/api.py`, `src/web/`)

- **Server:** FastAPI + Uvicorn (`make web`). It loads the index once at start-up and serves both a JSON API and the static front end.
- **Front end:** plain HTML, CSS and JavaScript, with no framework or build step.
  - **Pages:** home and search (`index.html`), find similar (`similar.html`), about, credits, terms, privacy and contact.
  - **Shared files:** `site.js` draws the header and footer and holds the site settings (social links, to be filled in); `app.js` runs the search and similar pages; `styles.css` holds the brand system (see [BRAND.md](BRAND.md)).
- **API:**

| Endpoint | Purpose | Model call? |
|---|---|---|
| `GET /api/health` | live/offline status, collection stats, languages, courts, laws, example searches | no (cached health ping) |
| `GET /api/search?q=&langs=&courts=&acts=&year_from=&year_to=&hinglish=` | the search; returns results, labels, "Also in" versions and the topic check (concepts, missing words, close match) | 1 per new query (+1 for Hinglish expansion) |
| `GET /api/compare?q=` | keyword (BM25) results for the comparison view | no |
| `GET /api/similar?uid=&other=` | judgments similar to a chosen one | no (stored vectors) |
| `POST /api/similar_text` | judgments similar to pasted text | 1 |
| `GET /api/catalog` | judgment list for the Find-similar picker | no |

- **List parameters** are separated by `|` (court names contain commas).
- **Safeguards:**
  - at most 30 model-calling searches per visitor per minute;
  - queries are capped at 300 characters and pasted text at 3,000;
  - the budget cap applies to every call.
- **Deployment:** the `Dockerfile` copies `src/` and `data/index/` and serves on `$PORT` (default 7860). **CI/CD:** every push runs the tests and a Docker smoke test on GitHub Actions (`.github/workflows/ci.yml`); when both pass, Render redeploys the free web service described in `render.yaml`. The API key is a server-side secret set in Render; it never reaches the repository or the browser.

## 7. Online and offline modes

- **Health check:** at start-up the app sends a 1-token "ping". If the API doesn't answer, the app switches to **offline mode**.
- **Offline searches:** any search whose exact text was embedded before still works. That means text in the on-disk cache, or among the 95 prepared queries (examples, test and trap queries) in `query_cache.npz`. Others show a message suggesting an example search. "Find similar" works fully offline.

## 8. Components and files

| File | Role |
|---|---|
| `src/config.py` | paths, constants, language tables, tuning values |
| `src/param_client.py` | the only model client: cache, budget guard, audit log |
| `src/download_sc.py`, `src/extract.py`, `src/ingest_hldc.py` | data collection and preparation |
| `src/metadata.py`, `src/hinglish.py` | rule-based act/section detection and Hinglish expansion |
| `src/terms.py` | rule-based topic check: multilingual legal glossary, coverage, labels' topic rules |
| `src/build_terms.py` | learns a cross-language word dictionary by counting words in the official translations (no model) |
| `src/calibrate.py`, `src/build_index.py`, `src/build_query_cache.py` | offline setup |
| `src/search.py` | ranking, topic check, filters, labels, one-result-per-judgment, find-similar; keyword baseline for comparison |
| `src/examples.py` | example and prepared demo queries |
| `src/api.py`, `src/web/` | the web app: FastAPI server and HTML/CSS/JS front end |
| `src/app/` | the Streamlit version (fallback) |
| `src/evaluation/` | evaluation scripts: known-item, topic labels (rounds 1 and 2), trap queries, report generators |
| `src/tests/` | end-to-end, UI and API tests with a fake embedder (no credits) |
| `evaluation/` | test queries, outputs (`queries_and_outputs.md`) and results |
| `data/index/` | vectors, metadata, cached query vectors, thresholds, learnt dictionary, spend ledger and call log |

## 9. Scaling

| Resource | Per judgment | 1 million judgments |
|---|---|---|
| Vector storage (float32) | 8 KB | ≈ 8 GB (≈ 2 GB with 8-bit quantisation; less with FAISS IVF-PQ) |
| Embedding (one-time) | ~256 tokens | ~256M tokens |
| Search | one short embedding + one matrix multiply | ~100 ms on a single CPU server with an approximate index |
