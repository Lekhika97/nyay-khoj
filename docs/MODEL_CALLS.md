# Model calls: complete list

**Param 2 Embedding (`param2-embedding`) is the only AI model used anywhere in Nyay Khoj.** This page lists every place the product, its setup scripts and its evaluation scripts call it.

## How calls are made

All calls go through one function, `embed()` in [`src/param_client.py`](../src/param_client.py). No other file sends requests to a model.

| Property | Detail |
|---|---|
| Endpoint | `POST https://api-3cf4b59f.bharatgen.com/v1/embeddings` (OpenAI-compatible) |
| Request body | `{"model": "param2-embedding", "input": [<text>, …]}`, up to 32 texts per request |
| Response used | one 2,048-dimensional vector per text; we normalise it to unit length |
| Cache | every vector is stored on disk (`data/index/embed_cache.sqlite`), keyed by the exact text, so the same text is never sent twice |
| Budget guard | requests are refused once total spend would exceed `BUDGET_CAP` (default 95 credits) |
| Audit log | every request is appended to `data/index/calls.log` with time, purpose, number of texts, tokens and credits |

## In the product (the app)

| # | Code location | When it happens | What is sent | Requests |
|---|---|---|---|---|
| 1 | `src/search.py` → `Index.query_vector` → `embed(purpose="query")` | the user runs a search | the query text | 1 per *new* search (repeat searches come from the cache) |
| 2 | `src/search.py` → `Index.query_vector` → `embed(purpose="query_expanded")` | only for queries typed in Latin letters that contain a known Hindi legal word (e.g. "zamanat") | the query with English and Devanagari equivalents appended by a dictionary; its vector is averaged with #1 | +1 for such searches |
| 3 | `src/search.py` → `Index.similar_text` → `embed(purpose="query")` | the user pastes judgment text in "Find similar judgments" | first 3,000 characters of the pasted text | 1 per use |
| 4 | `src/param_client.py` → `api_alive` (`purpose="healthcheck"`) | when the app starts, then at most every 5 minutes while it's open | the word "ping" (about 1 token) | decides whether the app runs in online or offline mode |

**No model call** is made by:
- "Similar judgments in other languages", or "Find similar" when you pick a judgment (these use stored vectors);
- the word-match comparison view (BM25, a classic statistical method);
- filters, the Hinglish dictionary, the topic check and match labels (`src/terms.py`), the learnt translation dictionary (`src/build_terms.py`, word counting over the official translations), act/section detection, or PDF text extraction (all deterministic code).

## Offline setup (run once by the team)

| # | Code location | Purpose | What is sent | Typical requests |
|---|---|---|---|---|
| 5 | `src/build_index.py` → `embed(purpose="index")` | build the search index | one ~256-token summary per judgment or order | 91 for the full build (2,622 documents) |
| 6 | `src/calibrate.py` → `embed_with_usage(purpose="calibration")` | measure tokens per character for each language | 5 × 1,000-character samples per language | 1 per language |
| 7 | `src/build_query_cache.py` → `embed(purpose="query" / "query_expanded")` | pre-compute searches for offline mode | 95 example, test and trap queries and their Hinglish expansions | a few (already-embedded queries are free) |

## Evaluation (run by the team, not part of the product)

| # | Code location | Purpose | What is sent |
|---|---|---|---|
| 8 | `src/evaluation/eval_known_item.py --short` → `embed(purpose="eval")` | short-query known-item test | the first 150 characters of each English headnote |
| 9 | `src/evaluation/label_pool.py`, `label_new.py`, `eval_topic.py` → `Index.search` (#1, #2) | topic-query evaluation (rounds 1 and 2) | the 35 topic queries (cached after the first run, so re-runs are free) |
| 10 | `src/evaluation/eval_traps.py` → `Index.search` (#1, #2) | trap queries on topics the collection lacks | the 8 trap queries |

`src/evaluation/queries_outputs.py` and `src/evaluation/demo_report.py`, which write the evaluation outputs and the demo-query document, make **no** model calls; they use cached query vectors only.

## Spend so far

From `data/index/spend_ledger.json` (17 Dec 2026, after the full build, the round-2 evaluation and the trap queries): **728,843 tokens, 72.88 credits** (budget: 100).

| Purpose | Requests | Credits |
|---|---|---|
| Index build (2,622 documents, including re-embeds after extraction fixes) | 91 | 69.72 |
| Evaluation (short queries) | 20 | 1.80 |
| Calibration | 7 | 1.13 |
| Search queries (prepared/cached, testing) | 44 | 0.08 |
| Hinglish expansions | 22 | 0.08 |
| Health checks | 6 | < 0.01 |

Regenerate this table:
```bash
python -c "import json,collections;r=[json.loads(l) for l in open('data/index/calls.log')];c=collections.Counter(x['purpose'] for x in r);print(c)"
```
