"""API + static frontend test with a FAKE embedder (no credits, temp folder).

Usage: python src/tests/api_test.py
"""
import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
tmp = Path(tempfile.mkdtemp(prefix="nyay_api_"))
os.environ["NYAY_DATA_DIR"] = str(tmp / "data")
os.environ["NYAY_EVAL_RESULTS"] = str(tmp / "results")
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from src import config, param_client  # noqa: E402

config.PROCESSED.mkdir(parents=True, exist_ok=True)
_docs = ROOT / "data" / "processed" / "docs.parquet"
if _docs.exists():
    shutil.copy(_docs, config.PROCESSED / "docs.parquet")
else:  # fresh clone: raw/processed data isn't committed, so rebuild the input from the committed index metadata
    import pandas as _pd
    _m = _pd.read_parquet(ROOT / "data" / "index" / "meta.parquet")
    _m.assign(body=_m.summary).to_parquet(config.PROCESSED / "docs.parquet")


def fake_backend(batch):
    return ([np.random.default_rng(int(hashlib.md5(t.encode()).hexdigest()[:8], 16)).normal(size=2048).tolist()
             for t in batch], {"total_tokens": 10 * len(batch)})


def dead_backend(batch):
    raise param_client.ApiUnavailable("closed")


param_client.set_backend(fake_backend)
sys.argv = ["x"]
from src import build_index, build_query_cache  # noqa: E402
build_index.main()
build_query_cache.main()

from fastapi.testclient import TestClient  # noqa: E402

from src import api  # noqa: E402

c = TestClient(api.app)

# static frontend
for path in ["/", "/similar", "/about", "/credits", "/terms", "/privacy", "/contact",
             "/static/styles.css", "/static/app.js", "/static/site.js", "/static/favicon.svg"]:
    assert c.get(path).status_code == 200, path

assert c.get("/nope").status_code == 404

# health
h = c.get("/api/health").json()
assert h["live"] is True and h["stats"]["documents"] > 0 and h["examples"] and h["prepared"]
print("health ok:", h["stats"], [x["name"] for x in h["courts"]])

# search + filters
r = c.get("/api/search", params={"q": "zameen adhigrahan ka muavza", "k": 5}).json()
assert len(r["results"]) == 5 and r["expanded"], r
lang = h["languages"][1]["code"]
r = c.get("/api/search", params={"q": "land acquisition", "k": 5, "langs": lang}).json()
assert {x["lang"] for x in r["results"]} == {lang}
if len(h["courts"]) > 1:
    court = [x["name"] for x in h["courts"] if "HLDC" in x["name"]][0]
    r = c.get("/api/search", params={"q": "bail", "k": 3, "courts": court}).json()
    assert r["results"] and all(x["source"] == "HLDC" for x in r["results"]), r
print("search + filters ok")

# compare, similar, catalog, paste
assert "results" in c.get("/api/compare", params={"q": "land acquisition"}).json()
uid = h and c.get("/api/catalog").json()[0]["uid"]
s = c.get("/api/similar", params={"uid": uid, "k": 4}).json()
assert s["base"]["uid"] == uid and all(x["lang"] != s["base"]["lang"] for x in s["results"])
assert c.get("/api/similar", params={"uid": "nope"}).status_code == 404
assert c.post("/api/similar_text", json={"text": "The court granted bail to the accused in a theft case."}).status_code == 200
assert c.post("/api/similar_text", json={"text": "short"}).status_code == 400
print("compare / similar / catalog / paste ok")

# offline mode: cached query works, uncached returns 503 offline_not_cached
param_client.set_backend(dead_backend)
api._live["value"] = None
assert c.get("/api/health").json()["live"] is False
assert c.get("/api/search", params={"q": h["prepared"][0]}).status_code == 200
bad = c.get("/api/search", params={"q": "a query nobody has searched before"})
assert bad.status_code == 503 and bad.json()["detail"] == "offline_not_cached"
print("offline mode ok")

shutil.rmtree(tmp, ignore_errors=True)
print("API TEST PASSED")
