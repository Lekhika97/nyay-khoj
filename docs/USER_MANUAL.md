# User manual

- **Part A** is for people using Nyay Khoj.
- **Part B** is for running, building, testing and deploying it.

## Part A: using Nyay Khoj

### Searching
1. **Type the legal issue** in the search box on the home page, in any language:
   - English: `bail application in a theft case`
   - Hindi: `दहेज से जुड़े मामलों में जमानत`
   - Hinglish (Hindi in English letters): `zameen adhigrahan ka muavza`
   - Tamil / Telugu / Marathi: `நில கையகப்படுத்தல் இழப்பீடு`, `భూ సేకరణ పరిహారం`, `भूसंपादन कलम 24 कालबाह्य`
2. **Press Enter, or click an example** under the search box.
3. **Read the results.** Each card is one judgment and shows:
   - the **language tag** (the language of the version shown) and the **court**;
   - the **match label** on the right (see below);
   - the **case title, citation, date and outcome** (for example "Bail rejected");
   - **"Also in"** links to the same judgment in other languages;
   - the **opening of the headnote or order**, in its original language;
   - **laws and sections** mentioned;
   - actions: **Read judgment** (the official PDF), **English version** (for regional-language Supreme Court judgments), **Similar judgments** and **Expand**.

**Match labels:**

| Label | Meaning |
|---|---|
| **Strong** | The judgment mentions your topic (in any language) and closely matches the meaning of your search |
| **Good** | It mentions the main topic of your search |
| **Related** | Similar in meaning, but it doesn't mention your main topic. Treat with care |

**The blue notice** above the results appears when:
- **no judgment in the collection mentions a word you searched for** (for example "cryptocurrency"). It says so, and the results below are only the closest related judgments;
- **nothing is a close match;**
- **no judgment matches every part of your search.**

**Tips:**
- **Describe the issue, not just a keyword:** `bail rejected in dowry death case` works better than `bail`.
- **Devanagari gives the best results for Hindi.** Hinglish is understood too (*Options → Understand Hinglish* is on by default).

### Filters (the bar under the search box)
- **Language:** show only judgments written in the chosen languages.
- **Court:** Supreme Court, or district courts of Uttar Pradesh.
- **Law:** for example Indian Penal Code, Land Acquisition, Arbitration Act.
- **Year:** Supreme Court decision year (district orders are always included).
- **Options:**
  - **Understand Hinglish:** adds English and Devanagari equivalents of known Hindi legal words typed in English letters.
  - **Compare with word-match search:** shows, side by side, what an exact-word search returns. Useful for demonstrations.

Active filters turn blue and show a count; **Clear filters** removes them all.

### Find similar judgments (the *Find similar* page)
1. **Choose a judgment:** type part of a party name and pick it from the list.
2. **See the most similar judgments.** By default these are only in **other languages**; switch off *Only show other languages* to include the same language. This makes no model call.
3. **Or paste text** from any order or judgment, in any language, under *Paste text*. This needs the live service.

You can also open **Similar judgments** under any search result.

### Offline mode
- **When it happens:** if the search service is unreachable (for example after the hackathon's API access ends), the header shows *Offline mode*.
- **What still works:**
  - the 95 prepared searches (examples, test queries and trap queries) and any search run before on this server;
  - **Find similar** when you pick a judgment, fully.
- **What doesn't:** new searches, and pasted text, show "not available offline".

---

## Part B: running, building and deploying (for the team)

All commands run from the project folder with the virtual environment active:
```bash
cd nyay-khoj
source .venv/bin/activate          # first time: make setup
```

### 1. Configure keys (once)
```bash
cp .env.example .env               # then edit .env
```
- **`PARAM_API_KEY`:** your Param 2 Embedding key. Required for building and for live search.
- **`HF_TOKEN`:** a Hugging Face read token. Only needed to add HLDC district court orders, after accepting the dataset terms at `huggingface.co/datasets/Exploration-Lab/IL-TUR`.
- **`BUDGET_CAP`** (optional, default 95): every model call is refused once total spend would pass this.

Never commit `.env`; it's in `.gitignore`. Give the API key to the judges in the submission form, never in the repository.

### 2. Start the app
```bash
make web                           # http://localhost:8000   (stop with Ctrl + C)
BUDGET_CAP=74.8 make web           # same, refusing any model call past 74.8 credits in total
make app                           # Streamlit version (fallback), http://localhost:8501
```
- **The built index** in `data/index/` is part of the repository, so the app starts straight after cloning.
- **"Address already in use":** another server is running on port 8000. Stop it, or run `.venv/bin/uvicorn src.api:app --port 8001`.

### 3. Quick test build (~7 credits, ~10 minutes)
```bash
make quick                         # ~160 Supreme Court docs in 7 languages + 50 HLDC orders
make web
```

### 4. Full build (~70 credits)

| Step | Command | Time | Credits |
|---|---|---|---|
| Download ~2,000 Supreme Court PDFs and extract text | `make data-full` | ~20 min | 0 |
| Add 500 HLDC district court orders | `make hldc` | ~1 min | 0 |
| (Optional) re-measure tokens per language | `make calibrate` | ~3 min | <1 |
| Preview cost (spends nothing) | `make index-dry` | seconds | 0 |
| Embed all summaries | `make index` | 40–80 min at current API speed | ~64 |
| Learn the cross-language word dictionary from official translations | `make terms` | seconds | 0 |
| Known-item evaluation (≤ 60 short queries per language) | `make eval` | ~5 min | ~2 |
| Prepared searches for offline mode | `make cache` | ~3 min | <1 |

**Safety:**
- **Resumable:** `make index` continues from the cache if interrupted, and already-embedded text is never paid for twice.
- **Soft stop:** it stops once total spend reaches **88 credits** (change with `make index MAX_CREDITS=90`), keeping a reserve for evaluation and live searches.
- **Hard stop:** every model call is refused beyond `BUDGET_CAP` (95 by default).
- **Saves on any stop:** if the build stops for any reason (budget, exhausted credits, API down), the partial index is saved. The most important documents are embedded first, so it's usable.

### 5. Evaluation

| Command | What it does | Credits |
|---|---|---|
| `make pool` | round 1 labelling sheet: `evaluation/results/topic_pool.csv` | 0 once cached |
| `make label-new` | round 2 sheet with only new, unlabelled results: `evaluation/results/topic_pool_round2.csv` | 0 |
| (fill the `label` column) | 2 relevant, 1 partly, 0 not relevant | — |
| `make topic` | P@3, P@5 and cross-language results for keyword search, meaning-only and Nyay Khoj | 0 |
| `make traps` | the 8 trap queries must show the notice and no Strong | ~0.01 the first time, then 0 |
| `make outputs` | rebuilds `evaluation/queries_and_outputs.md` (every query, results, human labels) | 0 |
| `make demo-doc` | rebuilds `docs/DEMO_QUERIES.md` | 0 |

### 6. Tests (no credits)
```bash
make test                          # end-to-end, Streamlit UI and API tests with a fake embedder
```

### 7. Deploy with CI/CD (free): GitHub → Render

Every push to GitHub runs the checks, and if they pass, Render redeploys the app automatically.

```
git push ─► GitHub Actions (.github/workflows/ci.yml)
              1. Tests: make setup + make test (fake embedder: no key, no credits)
              2. Docker image: build the Dockerfile, start it, check every page, an offline search and find-similar
           ─► both green? ─► Render rebuilds the image and redeploys (render.yaml: autoDeployTrigger: checksPass)
```

**What's in the repository:**
- `.github/workflows/ci.yml`: the checks.
- `render.yaml`: the Render service (free plan, Docker, Singapore region, health check `/api/health`, deploy only after checks pass).
- `Dockerfile`: the production image (`src/` + `data/index/`).

The API key is **not** in the repository; you set it once in Render.

**One-time setup (about 10 minutes):**
1. **Sign in** at render.com with GitHub. Allow Render to access the `nyay-khoj` repository; private repositories work.
2. **Create the service:** *New → Blueprint*, pick `Lekhika97/nyay-khoj` and branch `main`. Render reads `render.yaml` and proposes the `nyay-khoj` web service.
3. **Enter the key:** when asked for `PARAM_API_KEY`, paste the event key. Leave `BUDGET_CAP` at `73.5` (explained below). Click *Apply*.
4. **Wait for the first deploy** (5–10 minutes). The app appears at `https://nyay-khoj.onrender.com`, or a similar name if that one is taken.
5. **Check the trigger:** in the service's *Settings → Build & Deploy*, confirm **Auto-Deploy** is set to *After CI checks pass*. It comes from `render.yaml`; set it by hand if not.
6. **Test it:** open the URL in a **private browser window**. Search `cryptocurrency fraud` (the notice must appear) and `दहेज से जुड़े मामलों में जमानत` (Strong matches).

**Everyday use:**
1. Commit and push to `main`.
2. Watch the *Actions* tab on GitHub go green (about 5 minutes).
3. Render redeploys within a few minutes.
4. If a check fails, nothing is deployed, and the last good version stays live.

**Things to know:**
- **Sleep:** the free service sleeps after 15 minutes without visitors, and the next visit takes about a minute to wake it. **Open the site 1–2 minutes before a demo.**
- **Memory:** the app uses about 260 MB of the free plan's 512 MB. The CI log prints the container's memory use on every run.
- **Credits:**
  - **The cap restarts with each container.** The app's spend ledger lives inside the container, so every deploy or wake-up restarts it at the committed value (~72.9 credits). `BUDGET_CAP=73.5` therefore allows about 0.6 credits, roughly 300 new searches, per container. Prepared searches cost nothing.
  - **The search cache also resets** on restart.
  - **Your real balance is tracked by BharatGen.**
  - **Other protection:** each visitor is limited to 30 searches a minute.
- **Turning off live search:** delete `PARAM_API_KEY` in Render. The app keeps running in offline mode.
- **GitHub Actions minutes:** a private repository gets 2,000 free minutes a month (about 300 pushes); a public one gets unlimited minutes.

**Other hosts:** the same Dockerfile runs on any container host (Google Cloud Run, Koyeb, Fly.io, Hugging Face Spaces with Docker): set `PARAM_API_KEY` and, if needed, `PORT`.

### Troubleshooting

| Problem | Fix |
|---|---|
| `No module named …` | `source .venv/bin/activate` |
| `make web` fails with *address already in use* | a server is already running on port 8000: stop it (Ctrl + C in its terminal) or use another port |
| App shows *Offline mode* though a key is set | check `PARAM_API_KEY` in `.env` and your internet connection, then restart the app |
| A search says "not available offline" | the API is unreachable and this exact query was never embedded; try an example search |
| `budget_exhausted` / `STOPPED by budget guard` | the budget cap was reached; raise `BUDGET_CAP` only if you have credits left |
| A step seems stuck | the event API can take 10–60 s per request; watch progress with `tail -f data/index/calls.log` |
| Indian scripts show as boxes | fonts load from Google Fonts; check your connection and reload |
