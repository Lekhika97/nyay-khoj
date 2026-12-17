"""End-to-end smoke test with a FAKE embedder (spends no credits, never touches the real index/cache).

Copies data/processed/docs.parquet into a temp folder, replaces the API with deterministic random
vectors, and runs: build_index -> search -> similar -> keyword baseline -> known-item eval ->
label pool -> query cache. Accuracy numbers from this test are meaningless; it checks the plumbing.

Usage: python src/tests/smoke_test.py
"""
import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
tmp = Path(tempfile.mkdtemp(prefix="nyay_smoke_"))
os.environ["NYAY_DATA_DIR"] = str(tmp / "data")
os.environ["NYAY_EVAL_RESULTS"] = str(tmp / "results")
sys.path.insert(0, str(ROOT))

import numpy as np  # noqa: E402

from src import config  # noqa: E402

(config.PROCESSED).mkdir(parents=True, exist_ok=True)
_docs = ROOT / "data" / "processed" / "docs.parquet"
if _docs.exists():
    shutil.copy(_docs, config.PROCESSED / "docs.parquet")
else:  # fresh clone: raw/processed data isn't committed, so rebuild the input from the committed index metadata
    import pandas as _pd
    _m = _pd.read_parquet(ROOT / "data" / "index" / "meta.parquet")
    _m.assign(body=_m.summary).to_parquet(config.PROCESSED / "docs.parquet")

from src import param_client  # noqa: E402


def fake_backend(batch):
    vecs = []
    for t in batch:
        seed = int(hashlib.md5(t.encode()).hexdigest()[:8], 16)
        vecs.append(np.random.default_rng(seed).normal(size=2048).tolist())
    return vecs, {"total_tokens": sum(max(1, len(t) // 3) for t in batch)}


param_client.set_backend(fake_backend)

# ---- HLDC ingest on a synthetic file shaped like the real corpus (nested Hindi segments, district, label)
import json  # noqa: E402
fake = tmp / "hldc_fake.jsonl"
with open(fake, "w") as f:
    for i in range(60):
        f.write(json.dumps({"id": f"case_{i}", "district": ["lucknow", "kanpur", "agra"][i % 3],
                            "label": i % 2,
                            "segments": {"facts-and-arguments": ["अभियुक्त पर धारा 379 भारतीय दंड संहिता के अंतर्गत चोरी का आरोप है। " * 8],
                                         "judge-opinion": ["जमानत प्रार्थना पत्र पर सुनवाई की गई। " * 6]}},
                           ensure_ascii=False) + "\n")
sys.argv = ["ingest_hldc", "--file", str(fake), "--n", "40"]
from src import ingest_hldc  # noqa: E402
ingest_hldc.main()

sys.argv = ["build_index"]
from src import build_index  # noqa: E402
build_index.main()

from src.search import Index, KeywordBaseline  # noqa: E402
idx = Index()
for q in ["eviction from forest land", "zameen adhigrahan ka muavza", "भूमि अधिग्रहण"]:
    res, info = idx.search(q, k=5)
    assert len(res) == 5, q
    print(f"search ok: {q!r} -> {res.lang.tolist()} expanded={bool(info['expanded'])}")
res, _ = idx.search("चोरी में ज़मानत", k=5, courts=["District courts (UP, HLDC)"])
assert len(res) == 5 and set(res.source) == {"HLDC"}, res.source.tolist()
print("court filter ok:", res.court.tolist()[:2], res.disposal_nature.tolist()[:2])
res, _ = idx.search("land acquisition", k=5, langs=["hi"])
assert set(res.lang) == {"hi"}
sim = idx.similar(idx.meta.uid.iloc[0], k=5, other_languages_only=True)
assert idx.meta.lang.iloc[0] not in set(sim.lang)
print("similar ok:", sim.lang.tolist())
print("keyword ok:", len(KeywordBaseline(idx.meta).search("land acquisition compensation", k=5)), "hits")

sys.argv = ["eval_known_item", "--short"]
from src.evaluation import eval_known_item  # noqa: E402
eval_known_item.main()

from src.evaluation import label_pool  # noqa: E402
label_pool.main()

from src import build_query_cache  # noqa: E402
build_query_cache.main()
assert (config.INDEX / "query_cache.npz").exists()
print(f"\nSMOKE TEST PASSED (temp folder {tmp}; fake spend {param_client.spent():.3f} credits)")
shutil.rmtree(tmp, ignore_errors=True)
