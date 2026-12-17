"""The ONLY place in this project where an AI model is called: Param 2 Embedding.

Every request is:
  * cached on disk (SQLite) so the same text is never paid for twice,
  * counted in a spend ledger with a hard budget cap,
  * logged to data/index/calls.log with its purpose (index / query / query_expanded / eval / calibration).
"""
import hashlib
import json
import os
import sqlite3
import threading
import time
from datetime import datetime

import warnings

warnings.filterwarnings("ignore", message=".*OpenSSL.*")

import numpy as np  # noqa: E402
import requests  # noqa: E402

from src.config import API_URL, BATCH_SIZE, BUDGET_CAP, CREDITS_PER_1K_TOKENS, INDEX, MODEL

CACHE_DB = INDEX / "embed_cache.sqlite"
LEDGER = INDEX / "spend_ledger.json"
CALL_LOG = INDEX / "calls.log"
_lock = threading.Lock()


class BudgetExceeded(RuntimeError):
    pass


class ApiUnavailable(RuntimeError):
    pass


def _db():
    con = sqlite3.connect(CACHE_DB)
    con.execute("CREATE TABLE IF NOT EXISTS emb (k TEXT PRIMARY KEY, v BLOB)")
    return con


def _key(text):
    return hashlib.sha1(f"{MODEL}|{text}".encode("utf-8")).hexdigest()


def _ledger():
    if LEDGER.exists():
        return json.loads(LEDGER.read_text())
    return {"tokens": 0, "credits": 0.0, "calls": 0}


def spent():
    return _ledger()["credits"]


def ledger():
    return _ledger()


def has_key():
    return bool(os.getenv("PARAM_API_KEY"))


def _post(batch):
    """Raw HTTP call. Returns (list_of_vectors, usage_dict)."""
    key = os.getenv("PARAM_API_KEY")
    if not key:
        raise ApiUnavailable("PARAM_API_KEY is not set (see .env.example)")
    last = None
    for attempt in range(3):
        try:
            r = requests.post(API_URL, headers={"Authorization": f"Bearer {key}"},
                              json={"model": MODEL, "input": batch}, timeout=60)
        except requests.RequestException as e:  # network down / API closed
            last = str(e)
            time.sleep(1.5 * (attempt + 1))
            continue
        if r.status_code == 200:
            data = r.json()
            vecs = [None] * len(batch)
            for item in data["data"]:
                vecs[item["index"]] = item["embedding"]
            return vecs, (data.get("usage") or {})
        last = f"HTTP {r.status_code}: {r.text[:200]}"
        if r.status_code in (400, 401, 403, 404):
            break
        time.sleep(1.5 * (attempt + 1))
    raise ApiUnavailable(last)


# Pluggable backend so tests can run without spending credits (src/tests/smoke_test.py)
_backend = _post


def set_backend(fn):
    global _backend
    _backend = fn


def _record(n_texts, usage, purpose):
    tok = usage.get("total_tokens") or usage.get("prompt_tokens") or 0
    cost = usage.get("cost")
    credits = cost if cost is not None else tok * CREDITS_PER_1K_TOKENS / 1000
    with _lock:
        led = _ledger()
        led["tokens"] += tok
        led["credits"] += credits
        led["calls"] += 1
        LEDGER.write_text(json.dumps(led, indent=1))
        with open(CALL_LOG, "a") as f:
            f.write(json.dumps({"ts": datetime.now().isoformat(timespec="seconds"), "purpose": purpose,
                                "texts": n_texts, "tokens": tok, "credits": round(credits, 6)}) + "\n")
    return tok


def _estimate_credits(texts):
    # Conservative upper bound: Indic scripts can approach 1 token per character
    return sum(len(t) for t in texts) * CREDITS_PER_1K_TOKENS / 1000


def embed(texts, purpose="query", force=False):
    """Embed one string (returns 1-D array) or a list (returns 2-D array). Vectors are L2-normalised."""
    single = isinstance(texts, str)
    texts = [texts] if single else list(texts)
    con = _db()
    try:
        have = {}
        uniq = list(dict.fromkeys(texts))
        if not force:
            for t in uniq:
                row = con.execute("SELECT v FROM emb WHERE k=?", (_key(t),)).fetchone()
                if row:
                    have[t] = np.frombuffer(row[0], dtype=np.float32)
        todo = [t for t in uniq if t not in have]
        for i in range(0, len(todo), BATCH_SIZE):
            batch = todo[i:i + BATCH_SIZE]
            if spent() + _estimate_credits(batch) > BUDGET_CAP:
                raise BudgetExceeded(f"spent {spent():.3f} credits; cap {BUDGET_CAP}")
            vecs, usage = _backend(batch)
            _record(len(batch), usage, purpose)
            for t, v in zip(batch, vecs):
                a = np.asarray(v, dtype=np.float32)
                a = a / (np.linalg.norm(a) + 1e-12)
                have[t] = a
                con.execute("INSERT OR REPLACE INTO emb VALUES (?, ?)", (_key(t), a.tobytes()))
            con.commit()
    finally:
        con.close()
    out = np.vstack([have[t] for t in texts])
    return out[0] if single else out


def embed_with_usage(texts, purpose="calibration"):
    """One uncached call that also returns the billed tokens (used to measure tokens per language)."""
    if spent() + _estimate_credits(texts) > BUDGET_CAP:
        raise BudgetExceeded(f"spent {spent():.3f}; cap {BUDGET_CAP}")
    vecs, usage = _backend(list(texts))
    tok = _record(len(texts), usage, purpose)
    return np.asarray(vecs, dtype=np.float32), tok


def api_alive():
    """True if a live call works right now (tiny, ~1 token). Used to switch the app into demo mode."""
    if not has_key() and _backend is _post:
        return False
    try:
        _, usage = _backend(["ping"])
        _record(1, usage, "healthcheck")
        return True
    except Exception:
        return False
