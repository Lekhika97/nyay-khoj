PY := .venv/bin/python
MAX_CREDITS ?= 88   # make index stops here, leaving a reserve for evaluation and live searches

.PHONY: web index-dry quick setup data-small data-full hldc-inspect hldc extract calibrate index eval terms cache pool label-new topic traps app test all outputs demo-doc

setup:            ## create venv and install dependencies
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt

data-small:       ## ~160 PDFs for a quick trial
	$(PY) -m src.download_sc --year 2023 --preset small && $(PY) -m src.extract

data-full:        ## ~2,000 PDFs (2023) + extra Tamil (2022)
	$(PY) -m src.download_sc --year 2023 --preset full && $(PY) -m src.download_sc --year 2022 --preset tamil && $(PY) -m src.extract

hldc-inspect:     ## show HLDC files + detected columns (needs HF_TOKEN), writes nothing
	$(PY) -m src.ingest_hldc --inspect

hldc:             ## add 500 Hindi district-court bail orders (HLDC) to the corpus; then run `make index`
	$(PY) -m src.ingest_hldc --n 500

calibrate:        ## measure tokens per language (real API, <1 credit) and resize summaries
	$(PY) -m src.calibrate && $(PY) -m src.extract --summaries

index-dry:        ## how many documents are new and what embedding them will cost (spends nothing)
	$(PY) -m src.build_index --dry-run

index:            ## embed summaries with Param 2 (real API); stops at MAX_CREDITS total
	$(PY) -m src.build_index --max-credits $(MAX_CREDITS)

eval:             ## known-item cross-language evaluation (+ short queries, recalibrates thresholds)
	$(PY) -m src.evaluation.eval_known_item --short

terms:            ## learn the cross-language word dictionary from official translations (no model, no credits)
	$(PY) -m src.build_terms

cache:            ## pre-embed demo queries for offline demo mode
	$(PY) -m src.build_query_cache

pool:             ## build the topic-query labelling sheet
	$(PY) -m src.evaluation.label_pool

label-new:        ## round-2 sheet: only results nobody has labelled yet (no credits)
	$(PY) -m src.evaluation.label_new

topic:            ## metrics from the labelled sheets: word-match vs v1 vs v2 (no credits)
	$(PY) -m src.evaluation.eval_topic

traps:            ## queries on topics the collection lacks: must show the notice and no Strong
	$(PY) -m src.evaluation.eval_traps

quick:            ## quick end-to-end test: ~160 SC docs (7 languages) + 50 HLDC orders, ~5 credits
	$(PY) -m src.download_sc --year 2023 --preset small
	$(PY) -m src.extract
	$(PY) -m src.ingest_hldc --n 50
	$(PY) -m src.calibrate
	$(PY) -m src.extract --summaries
	$(PY) -m src.build_index
	$(PY) -m src.evaluation.eval_known_item --short
	$(PY) -m src.build_query_cache
	@echo "\nDone. Start the app with: make web"

web:              ## new web app (FastAPI + HTML/CSS/JS) at http://localhost:8000
	.venv/bin/uvicorn src.api:app --port 8000

app:              ## Streamlit version (fallback)
	.venv/bin/streamlit run src/app/streamlit_app.py

test:             ## smoke + UI tests with a fake embedder (no credits)
	$(PY) src/tests/smoke_test.py && $(PY) src/tests/app_test.py && $(PY) src/tests/api_test.py

all: data-full calibrate index eval cache

outputs:          ## evaluation/queries_and_outputs.md: every test query, its results and human labels (no credits)
	$(PY) -m src.evaluation.queries_outputs

demo-doc:         ## docs/DEMO_QUERIES.md from the current search (no credits)
	$(PY) -m src.evaluation.demo_report
