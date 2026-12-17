"""Nyay Khoj web API + static frontend (FastAPI).

Reuses src/search.py unchanged, so results are identical to the evaluated system. The only model
calls are the ones listed in README / docs/MODEL_CALLS.md (query embedding via src/param_client.py).

Run locally:   uvicorn src.api:app --port 8000        (or: make web)
Endpoints:     GET  /api/health      service status, corpus stats, filter options, example queries
               GET  /api/search      ?q=&k=&langs=hi|ta&courts=&acts=&year_from=&year_to=&hinglish=1
               GET  /api/compare     ?q=&k=   word-match (BM25) baseline, for the comparison view
               GET  /api/similar     ?uid=&k=&other=1   (no model call; stored vectors)
               POST /api/similar_text   {"text": "...", "k": 10}
               GET  /api/catalog     list of all judgments (uid, title, language, court) for the picker
"""
import math
import time
from collections import defaultdict, deque
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.config import LANG_NAME, LANG_NATIVE
from src.examples import EXAMPLES
from src.param_client import ApiUnavailable, BudgetExceeded, api_alive
from src.search import Index, KeywordBaseline

WEB = Path(__file__).resolve().parent / "web"
MAX_QUERY_CHARS = 300
MAX_PASTE_CHARS = 3000
RATE_LIMIT = (30, 60)          # at most 30 searches that may call the model, per visitor, per 60 s

app = FastAPI(title="Nyay Khoj", docs_url="/api/docs", redoc_url=None)
app.add_middleware(GZipMiddleware, minimum_size=1000)

IDX = Index()
KW = KeywordBaseline(IDX.meta)
_live = {"value": None, "checked": 0.0}
_hits = defaultdict(deque)


# ---------------------------------------------------------------- helpers
def live():
    """Online/offline check (1-token ping), cached for 5 minutes."""
    if _live["value"] is None or time.time() - _live["checked"] > 300:
        _live["value"], _live["checked"] = api_alive(), time.time()
    return _live["value"]


def rate_limited(request: Request):
    ip = request.headers.get("x-forwarded-for", request.client.host if request.client else "?").split(",")[0]
    now, window = time.time(), _hits[ip]
    while window and now - window[0] > RATE_LIMIT[1]:
        window.popleft()
    if len(window) >= RATE_LIMIT[0]:
        return True
    window.append(now)
    return False


def clean(v):
    if v is None:
        return None
    if isinstance(v, float) and math.isnan(v):
        return None
    s = str(v)
    return None if s in ("nan", "None", "") else s


def csv_list(s):
    # "|"-separated (court names contain commas, e.g. "District courts (UP, HLDC)")
    return [x.strip() for x in s.split("|") if x.strip()] if s else None


def also_versions(uids):
    """Other indexed language versions of the same judgment (shown as 'Also in' on the card)."""
    out = []
    for u in (uids if uids is not None else []):
        row = IDX.meta.iloc[IDX.uid_pos[u]]
        out.append({"uid": u, "lang": row.lang, "lang_name": LANG_NAME.get(row.lang, row.lang),
                    "lang_native": LANG_NATIVE.get(row.lang, row.lang), "pdf_url": clean(row.get("pdf_url"))})
    return sorted(out, key=lambda x: (x["lang"] != "en", x["lang"]))


def to_json(res):
    out = []
    for _, r in res.iterrows():
        english_pdf = None
        if r.lang != "en" and r.get("source") != "HLDC":
            t = IDX.twin(r.uid, "en")
            english_pdf = clean(t.get("pdf_url")) if t is not None else None
        out.append({
            "uid": r.uid, "lang": r.lang, "lang_name": LANG_NAME.get(r.lang, r.lang),
            "lang_native": LANG_NATIVE.get(r.lang, r.lang), "title": clean(r.get("title")) or r.uid,
            "court": clean(r.get("court")), "source": clean(r.get("source")),
            "citation": clean(r.get("citation")), "date": clean(r.get("decision_date")),
            "outcome": clean(r.get("disposal_nature")), "snippet": (r.summary or "")[:700],
            "sections": list(r.sections)[:6], "acts": list(r.acts)[:4], "pdf_url": clean(r.get("pdf_url")),
            "english_pdf_url": english_pdf, "strength": r.get("strength"), "also": also_versions(r.get("also")),
            "score": round(float(r.score), 4) if r.get("score") is not None else None,
        })
    return out


def filters_from(langs, courts, acts, year_from, year_to):
    years = None
    if year_from is not None or year_to is not None:
        lo = year_from if year_from is not None else int(IDX.meta.year.min())
        hi = year_to if year_to is not None else int(IDX.meta.year.max())
        years = (lo, hi)
    return dict(langs=csv_list(langs), courts=csv_list(courts), acts=csv_list(acts), years=years)


# ---------------------------------------------------------------- API
@app.get("/api/health")
def health():
    st = IDX.stats()
    is_live = live()
    prepared = sorted({q.split("||")[0] for q in IDX.qcache})
    langs = sorted(st["by_lang"], key=lambda l: (l != "en", -st["by_lang"][l]))
    return {
        "live": is_live,
        "stats": {"judgments": st["judgments"], "documents": st["docs"], "languages": st["languages"]},
        "languages": [{"code": l, "name": LANG_NAME.get(l, l), "native": LANG_NATIVE.get(l, l),
                       "count": st["by_lang"][l]} for l in langs],
        "courts": [{"name": c, "count": n} for c, n in st["by_court"].items()],
        "acts": sorted({a for lst in IDX.meta.acts for a in lst}),
        "years": [int(IDX.meta.year.min()), int(IDX.meta.year.max())],
        "examples": [{"label": l, "query": q} for l, q in EXAMPLES],
        "prepared": prepared,
    }


@app.get("/api/search")
def search(request: Request, q: str = Query(..., min_length=1), k: int = Query(10, ge=1, le=30),
           langs: Optional[str] = None, courts: Optional[str] = None, acts: Optional[str] = None,
           year_from: Optional[int] = None, year_to: Optional[int] = None, hinglish: int = 1):
    q = q.strip()[:MAX_QUERY_CHARS]
    if rate_limited(request):
        raise HTTPException(429, "Too many searches. Please wait a minute.")
    try:
        res, info = IDX.search(q, k=k, use_hinglish=bool(hinglish),
                               **filters_from(langs, courts, acts, year_from, year_to))
    except ApiUnavailable:
        raise HTTPException(503, "offline_not_cached")
    except BudgetExceeded:
        raise HTTPException(503, "budget_exhausted")
    return {"query": q, "results": to_json(res), "expanded": info.get("expanded"),
            "cached": info.get("cached", False), "topic": info.get("topic")}


@app.get("/api/compare")
def compare(q: str = Query(..., min_length=1), k: int = Query(10, ge=1, le=30)):
    return {"query": q, "results": to_json(KW.search(q.strip()[:MAX_QUERY_CHARS], k=k).assign(strength=None))}


@app.get("/api/similar")
def similar(uid: str, k: int = Query(10, ge=1, le=30), other: int = 1, courts: Optional[str] = None,
            acts: Optional[str] = None, langs: Optional[str] = None):
    if uid not in IDX.uid_pos:
        raise HTTPException(404, "unknown judgment")
    f = filters_from(langs, courts, acts, None, None)
    if other:
        f.pop("langs")
    base = IDX.meta.iloc[IDX.uid_pos[uid]].copy()
    base["score"], base["strength"] = 1.0, None
    import pandas as pd
    return {"base": to_json(pd.DataFrame([base]))[0],
            "results": to_json(IDX.similar(uid, k=k, other_languages_only=bool(other), **f))}


class PasteBody(BaseModel):
    text: str
    k: int = 10


@app.post("/api/similar_text")
def similar_text(body: PasteBody, request: Request):
    if rate_limited(request):
        raise HTTPException(429, "Too many searches. Please wait a minute.")
    text = body.text.strip()[:MAX_PASTE_CHARS]
    if len(text) < 20:
        raise HTTPException(400, "Paste at least a sentence.")
    try:
        return {"results": to_json(IDX.similar_text(text, k=min(max(body.k, 1), 30)))}
    except ApiUnavailable:
        raise HTTPException(503, "offline_not_cached")


@app.get("/api/catalog")
def catalog():
    m = IDX.meta
    return JSONResponse([{"uid": u, "title": clean(t) or u, "lang": l, "lang_name": LANG_NAME.get(l, l),
                          "court": clean(c)} for u, t, l, c in zip(m.uid, m.title, m.lang, m.court)])


# ---------------------------------------------------------------- frontend
app.mount("/static", StaticFiles(directory=WEB), name="static")


PAGES = {"similar", "about", "credits", "terms", "privacy", "contact"}


@app.get("/")
def index():
    return FileResponse(WEB / "index.html")


@app.get("/{page}")
def content_page(page: str):
    if page not in PAGES:
        raise HTTPException(404, "Page not found")
    return FileResponse(WEB / f"{page}.html")
