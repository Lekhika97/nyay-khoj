"""Search engine: cosine similarity over Param 2 vectors + rule-based topic check (src/terms.py),
section boost and filters. All language versions of a judgment are shown as one result.

Model calls made here (all via src.param_client.embed):
  * Index.search      -> 1 call for the query (+1 for the Hinglish-expanded query when applicable)
  * Index.similar_text-> 1 call for pasted judgment text
  * Index.similar     -> 0 calls (uses stored vectors)
"""
import json
import re

import numpy as np
import pandas as pd

import warnings  # noqa: E402
warnings.filterwarnings("ignore", message=".*encountered in matmul")  # spurious BLAS flags on macOS
from src.config import (DEFAULT_GOOD, DEFAULT_WEAK, INDEX, MARGIN_GOOD, MARGIN_STRONG, SECTION_BOOST,
                        STRONG_MIN_MARGIN, TOPIC_BOOST)
from src.hinglish import expand, is_romanised
from src.metadata import sections
from src.param_client import ApiUnavailable, embed
from src.terms import TermIndex


class Index:
    def __init__(self, folder=INDEX):
        self.V = np.load(folder / "vectors.npy")
        self.meta = pd.read_parquet(folder / "meta.parquet")
        self.meta["sections"] = self.meta.sections.apply(list)
        self.meta["acts"] = self.meta.acts.apply(list)
        if "court" not in self.meta.columns:
            self.meta["source"], self.meta["court"] = "Supreme Court", "Supreme Court of India"
        self.meta["court_level"] = np.where(self.meta.source == "HLDC", "District courts (UP, HLDC)", "Supreme Court")
        self.uid_pos = {u: i for i, u in enumerate(self.meta.uid)}
        self.terms = TermIndex(self.meta, folder)
        self.row_group = np.array(self.terms.row_group)
        self.group_rows = {}
        for i, g in enumerate(self.row_group):
            self.group_rows.setdefault(int(g), []).append(i)
        th = folder / "thresholds.json"
        t = json.loads(th.read_text()) if th.exists() else {}
        self.weak, self.good = t.get("weak", DEFAULT_WEAK), t.get("good", DEFAULT_GOOD)
        self.m_good, self.m_strong = t.get("margin_good", MARGIN_GOOD), t.get("margin_strong", MARGIN_STRONG)
        self.qcache = {}
        qc = folder / "query_cache.npz"
        if qc.exists():
            z = np.load(qc, allow_pickle=False)
            vecs = z["vectors"]          # read the array once (z["vectors"] re-reads the whole file on every access)
            self.qcache = {str(q): vecs[i] for i, q in enumerate(z["queries"])}

    # ---------- query vectors ----------
    def query_vector(self, query, use_hinglish=True):
        """Returns (vector, info). Falls back to cached vectors when the API is unavailable."""
        info = {"expanded": None, "cached": False}
        key = query.strip()
        expanded = expand(key) if (use_hinglish and is_romanised(key)) else None
        cache_key = f"{key}||hinglish" if expanded else key
        # Offline behaviour: embed() answers from the on-disk cache without a network call when the exact
        # text was embedded before; otherwise fall back to the prepared demo-query vectors.
        try:
            v = embed(key, purpose="query")
        except ApiUnavailable:
            for k in (cache_key, key):
                if k in self.qcache:
                    info["cached"] = True
                    return self.qcache[k], info
            raise
        if expanded:
            try:
                v2 = embed(expanded, purpose="query_expanded")
                v = (v + v2) / np.linalg.norm(v + v2)
                info["expanded"] = expanded
            except ApiUnavailable:
                if cache_key in self.qcache:
                    info["cached"] = True
                    return self.qcache[cache_key], info
        return v, info

    # ---------- ranking ----------
    def label(self, score, baseline):
        """Used when there is no topic check (find-similar, or queries with no content words)."""
        margin = score - baseline
        if score >= self.good or (score >= self.weak and margin >= self.m_strong):
            return "Strong"
        if score >= self.weak or margin >= self.m_good:
            return "Good"
        return "Weak"

    @staticmethod
    def topic_label(score, baseline, cov, has_key=True, enough=True):
        """'Strong' only when the judgment contains every topic word of the query (in any language) AND
        stands out from the rest; 'Good' when it contains the main topic word and most others; otherwise
        'Related'."""
        if not has_key or not enough:          # must mention the main topic and at least half the topics
            return "Related"
        if cov >= 0.8 and score - baseline >= STRONG_MIN_MARGIN:
            return "Strong"
        if cov >= 0.5:
            return "Good"
        return "Related"

    def _rank(self, scores, k=10, langs=None, years=None, acts=None, courts=None, exclude_doc=None,
              cov=None, collapse=False, has_key=None, enough=None):
        m = self.meta
        baseline = float(np.median(scores))      # typical score of an unrelated document for this query
        mask = np.ones(len(m), dtype=bool)
        if langs:
            mask &= m.lang.isin(langs).to_numpy()
        if courts:
            mask &= m.court_level.isin(courts).to_numpy()
        if years:
            mask &= (m.year.between(*years) | (m.source == "HLDC")).to_numpy()
        if acts:
            wanted = set(acts)
            mask &= m.acts.apply(lambda a: bool(wanted & set(a))).to_numpy()
        if exclude_doc is not None:
            mask &= (m.doc_id != exclude_doc).to_numpy()
        row_cov = cov[self.row_group] if cov is not None else None
        final = scores + (TOPIC_BOOST * row_cov if row_cov is not None else 0)
        s = np.where(mask, final, -np.inf)
        order = [i for i in np.argsort(-s) if np.isfinite(s[i])]
        if collapse:                              # one result per judgment (best language version)
            seen, top = set(), []
            for i in order:
                g = int(self.row_group[i])
                if g in seen:
                    continue
                seen.add(g)
                top.append(i)
                if len(top) == k:
                    break
        else:
            top = order[:k]
        if row_cov is not None and collapse:
            # judgments that mention the topic come first: Strong, then Good, then Related (score order within each)
            pool = []
            seen = set()
            for i in order:
                g = int(self.row_group[i])
                if g in seen:
                    continue
                seen.add(g)
                pool.append(i)
                if len(pool) == max(60, 3 * k):
                    break
            kk = has_key[self.row_group[pool]] if has_key is not None else np.ones(len(pool), bool)
            ee = enough[self.row_group[pool]] if enough is not None else np.ones(len(pool), bool)
            tier = {"Strong": 0, "Good": 1, "Related": 2}
            labs = [self.topic_label(scores[i], baseline, row_cov[i], h, e) for i, h, e in zip(pool, kk, ee)]
            ranked = sorted(range(len(pool)), key=lambda j: tier[labs[j]])      # stable: keeps score order
            top = [pool[j] for j in ranked[:k]]
        out = m.iloc[top].copy()
        out["score"] = scores[top]
        if row_cov is not None:
            out["coverage"] = row_cov[top]
            keys = has_key[self.row_group[top]] if has_key is not None else [True] * len(top)
            ens = enough[self.row_group[top]] if enough is not None else [True] * len(top)
            out["strength"] = [self.topic_label(x, baseline, c, kk, e)
                               for x, c, kk, e in zip(out.score, out.coverage, keys, ens)]
        else:
            out["strength"] = [self.label(x, baseline) for x in out.score]
        out["also"] = [[self.meta.uid.iat[j] for j in self.group_rows[int(self.row_group[i])] if j != i] for i in top]
        out["baseline"] = baseline
        return out.reset_index(drop=True)

    def search(self, query, k=10, use_hinglish=True, **filters):
        v, info = self.query_vector(query, use_hinglish)
        scores = self.V @ v
        qsec = set(sections(query))
        if qsec:
            scores = scores + SECTION_BOOST * self.meta.sections.apply(lambda s: bool(qsec & set(s))).to_numpy()
        cov, topic = self.terms.coverage(query)
        cov = np.asarray(cov) if cov is not None else None
        topic["full_match"] = bool(cov is not None and cov.max() >= 0.999)
        info["topic"] = topic
        if cov is None:                           # no content words: meaning only, never 'Strong' by score alone
            topic.pop("_groups", None)
            topic.pop("_has_key", None)
            topic.pop("_nmatch", None)
            topic.pop("_n", None)
            res = self._rank(scores, k, collapse=True, **filters)
            res["strength"] = [("Good" if x == "Strong" else x) for x in res.strength]
            return res, info
        has_key = np.asarray(topic.pop("_has_key"))
        enough = np.asarray(topic.pop("_nmatch")) * 2 >= topic.pop("_n")
        res = self._rank(scores, k, cov=cov, collapse=True, has_key=has_key, enough=enough, **filters)
        topic["close_match"] = bool((res.strength.isin(["Strong", "Good"])).any()) if len(res) else False
        groups = topic.pop("_groups")
        shown = [int(self.row_group[self.uid_pos[u]]) for u in res.uid]
        topic["absent_in_results"] = [c for c, g in zip(topic["concepts"], groups)
                                      if shown and g and not any(x in g for x in shown)]
        return res, info

    def similar(self, uid, k=10, other_languages_only=False, **filters):
        i = self.uid_pos[uid]
        row = self.meta.iloc[i]
        if other_languages_only:
            filters["langs"] = [l for l in self.meta.lang.unique() if l != row.lang]
        return self._rank(self.V @ self.V[i], k, exclude_doc=row.doc_id, **filters)

    def similar_text(self, text, k=10, **filters):
        v = embed(text.strip()[:3000], purpose="query")
        return self._rank(self.V @ v, k, **filters)

    def twin(self, uid, lang="en"):
        """The same judgment in another language (official translation), if indexed."""
        doc = self.meta.iloc[self.uid_pos[uid]].doc_id
        hit = self.meta[(self.meta.doc_id == doc) & (self.meta.lang == lang)]
        return None if hit.empty else hit.iloc[0]

    def stats(self):
        m = self.meta
        return {"docs": len(m), "judgments": m.doc_id.nunique(), "languages": m.lang.nunique(),
                "by_lang": m.lang.value_counts().to_dict(),
                "by_court": m.court_level.value_counts().to_dict()}


# ---------- keyword baseline (for comparison only; never used to rank Nyay Khoj results) ----------
_TOKEN = re.compile(r"[\s\.,;:!?()\[\]{}\"'।॥|/\\\-–—]+")


def tokenize(text):
    return [t for t in _TOKEN.split((text or "").lower()) if len(t) > 1]


class KeywordBaseline:
    """BM25 over the same summaries — represents today's keyword search portals."""

    def __init__(self, meta):
        from rank_bm25 import BM25Okapi
        self.meta = meta
        self.bm25 = BM25Okapi([tokenize(t) for t in meta.summary])

    def search(self, query, k=10):
        s = self.bm25.get_scores(tokenize(query))
        top = np.argsort(-s)[:k]
        out = self.meta.iloc[top].copy()
        out["score"] = s[top]
        return out[out.score > 0].reset_index(drop=True)
