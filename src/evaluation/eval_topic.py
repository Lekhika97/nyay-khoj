"""Topic-query evaluation from human labels (rounds 1 and 2).

Labels: evaluation/results/topic_pool.csv (round 1) + evaluation/results/topic_pool_round2.csv (round 2, the new
results the topic check surfaced). 2 = relevant, 1 = partly relevant, 0 = not relevant.

Everything is scored per *judgment*: all language versions of a judgment are one result, and a
judgment's label for a query is the highest label any of its versions received. (Counting a Hindi and a
Tamil copy of the same judgment as two hits inflated the round-1 figures.)

Systems compared on the same 35 queries:
  * Keyword (BM25)               classic word matching, for comparison only
  * Nyay Khoj v1 (meaning only)  Param 2 similarity, no topic check (the round-1 system)
  * Nyay Khoj v2 (topic check)   the current product: Param 2 + rule-based topic check (src/terms.py)
Metrics: P@3, P@5 (label >= 1 counts as relevant; unlabelled counts as not relevant, and the share of
unlabelled results is reported), relevant top-5 results in a language other than the query's, and how
often a 'Strong' label lands on a relevant judgment.
Spends no credits: the test queries are cached. Usage: python -m src.evaluation.eval_topic
"""
import json

import numpy as np
import pandas as pd

from src import search as S
from src.config import EVAL_DIR, EVAL_RESULTS, INDEX
from src.search import Index, KeywordBaseline

QUERY_LANG_TO_DOC = {"hinglish": "hi"}
ROUNDS = ["topic_pool.csv", "topic_pool_round2.csv"]


def load_labels(doc_of):
    frames = []
    for f in ROUNDS:
        p = EVAL_RESULTS / f
        if p.exists():
            d = pd.read_csv(p, dtype=str, encoding="utf-8-sig")
            frames.append(d[pd.to_numeric(d.label, errors="coerce").notna()])
    pool = pd.concat(frames, ignore_index=True)
    labels = {}
    for r in pool.itertuples():
        key = (r.qid, doc_of.get(r.uid))
        labels[key] = max(labels.get(key, 0), int(float(r.label)))
    return pool, labels


def unique_judgments(res, doc_of, k):
    """First k distinct judgments of a ranked result list (rows: uid, lang, strength)."""
    out, seen = [], set()
    for r in res.itertuples():
        d = doc_of[r.uid]
        if d in seen:
            continue
        seen.add(d)
        out.append((d, r.lang, getattr(r, "strength", None), getattr(r, "score", None)))
        if len(out) == k:
            break
    return out


def v1_search(idx, query, k):
    """The round-1 ranking: meaning only (no topic boost, translations not merged), round-1 labels."""
    v, _ = idx.query_vector(query)
    scores = idx.V @ v
    qsec = set(S.sections(query))
    if qsec:
        scores = scores + S.SECTION_BOOST * idx.meta.sections.apply(lambda s: bool(qsec & set(s))).to_numpy()
    return idx._rank(scores, k)


def main():
    idx = Index()
    kw = KeywordBaseline(idx.meta)
    doc_of = dict(zip(idx.meta.uid, idx.meta.doc_id))
    pool, labels = load_labels(doc_of)
    q = pd.read_csv(EVAL_DIR / "topic_queries.csv")
    q = q[q.qid.isin(pool.qid.unique())]
    systems = {
        "Keyword (BM25)": lambda text: kw.search(text, k=30),
        "Nyay Khoj v1 (meaning only)": lambda text: v1_search(idx, text, 30),
        "Nyay Khoj v2 (topic check)": lambda text: idx.search(text, k=10)[0],
    }
    rows, strong, scored, false_missing = [], [], [], []
    for _, r in q.iterrows():
        qlang = QUERY_LANG_TO_DOC.get(r.lang, r.lang)
        for name, fn in systems.items():
            res = fn(r.query)
            top = unique_judgments(res, doc_of, 5)
            labs = [labels.get((r.qid, d)) for d, _, _, _ in top]
            rel = [l is not None and l >= 1 for l in labs]
            rows.append(dict(qid=r.qid, query_lang=r.lang, system=name,
                             P3=sum(rel[:3]) / 3, P5=sum(rel) / 5,
                             unlabelled_top5=sum(l is None for l in labs) / 5,
                             cross_lang_relevant_top5=sum(x and lang != qlang for x, (_, lang, _, _) in zip(rel, top))))
            if not name.startswith("Keyword"):
                for (d, _, st, sc), l in zip(top, labs):
                    if st == "Strong" and l is not None:
                        strong.append(dict(system=name, label=l))
            if name.startswith("Nyay Khoj v1"):
                scored += [(float(sc), l) for (d, _, _, sc), l in zip(top, labs) if l is not None]
        _, info = idx.search(r.query, k=5)
        if info["topic"].get("missing") or info["topic"].get("close_match") is False:
            false_missing.append((r.qid, r.query, info["topic"].get("missing")))
    df = pd.DataFrame(rows)
    df.to_csv(EVAL_RESULTS / "topic_per_query.csv", index=False)
    cols = ["P3", "P5", "unlabelled_top5", "cross_lang_relevant_top5"]
    order = list(systems)
    overall = df.groupby("system")[cols].mean().round(3).reindex(order)
    by_lang = df.groupby(["system", "query_lang"])[cols].mean().round(3)
    st = pd.DataFrame(strong)
    if len(st):
        sp = st.groupby("system").label.agg(strong_labels="count",
                                            strong_relevant=lambda x: round((x >= 1).mean(), 3),
                                            strong_fully_relevant=lambda x: round((x >= 2).mean(), 3))
        overall = overall.join(sp)
    overall.to_csv(EVAL_RESULTS / "topic_overall.csv")
    by_lang.to_csv(EVAL_RESULTS / "topic_by_lang.csv")
    print(f"{len(q)} queries, {len(labels)} labelled (query, judgment) pairs from {len(pool)} labelled rows\n")
    print(overall.to_string()); print(); print(by_lang.to_string())
    print(f"\nreal test queries that wrongly showed a 'no close match' notice: {len(false_missing)}")
    for x in false_missing:
        print("   ", x)
    calibrate_thresholds(scored)


def calibrate_thresholds(scored):
    """Score cut-offs for the meaning-only labels still used by 'Find similar' (no query words there)."""
    if len(scored) < 30:
        print(f"\nonly {len(scored)} labelled results; keeping default thresholds")
        return
    s = np.array([x[0] for x in scored]); lab = np.array([x[1] for x in scored])

    def best(target):
        return float(max(np.unique(s), key=lambda t: ((s >= t) == target).mean()))
    weak, good = best(lab >= 1), best(lab >= 2)
    good = max(good, weak + 0.03)
    (INDEX / "thresholds.json").write_text(json.dumps({"weak": round(weak, 3), "good": round(good, 3)}))
    print(f"\n'Find similar' thresholds from {len(scored)} labels -> Good >= {weak:.3f}, Strong >= {good:.3f}")


if __name__ == "__main__":
    main()
