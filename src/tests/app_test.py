"""Headless UI test of the Streamlit app with a FAKE embedder (no credits, temp folder).

Checks the app renders without exceptions in live mode and in demo mode (API closed).
Usage: python src/tests/app_test.py
"""
import hashlib
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
tmp = Path(tempfile.mkdtemp(prefix="nyay_app_"))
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
sys.argv = ["x", "--short"]
from src.evaluation import eval_known_item  # noqa: E402
eval_known_item.main()

from streamlit.testing.v1 import AppTest  # noqa: E402

# (Streamlit's test runner cannot re-run apps containing st.pills, so each scenario starts fresh
#  with its state preset instead of clicking widgets.)
SCENARIOS = [
    ("live, default query", fake_backend, {}),
    ("live, Hinglish query + compare", fake_backend, {"q": "zameen adhigrahan ka muavza", "compare": True}),
    ("offline mode (API closed)", dead_backend, {}),
    ("offline mode, typed query not cached", dead_backend, {"q": "a query nobody searched before"}),
]
for mode, backend, state in SCENARIOS:
    param_client.set_backend(backend)
    at = AppTest.from_file(str(ROOT / "src" / "app" / "streamlit_app.py"), default_timeout=120)
    for k_, v_ in state.items():
        at.session_state[k_] = v_
    at.run()
    assert not at.exception, f"{mode}: {at.exception}"
    md = " ".join(m.value for m in at.markdown)
    if "Hinglish" in mode:
        assert "Word-match search" in md, "compare view not rendered"
    if "not cached" in mode:
        assert any("not available offline" in i.value for i in at.info), "offline message missing"
    else:
        assert "nk-card" in md or "nk-mini" in md, f"{mode}: no results rendered"
    print(f"{mode} mode OK: {len(at.markdown)} markdown blocks, {len(at.expander)} expanders, tabs={len(at.tabs)}")

shutil.rmtree(tmp, ignore_errors=True)
print("APP TEST PASSED")
