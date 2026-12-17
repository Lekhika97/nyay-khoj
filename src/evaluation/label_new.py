"""Round 2 labelling sheet: only the judgments the current search shows that nobody has labelled yet.

Labels are about a (query, judgment) pair, so labels from round 1 (evaluation/results/topic_pool.csv) still
count. A judgment counts as labelled if any of its language versions was labelled for that query.
Writes evaluation/results/topic_pool_round2.csv with an empty `label` column:
    2 = relevant, 1 = partly relevant, 0 = not relevant
For easier reading, `english_summary` shows the English version of the same judgment when one exists.
Spends no credits when the test queries are already cached (they are). Usage: python -m src.evaluation.label_new
"""
import pandas as pd

from src.config import EVAL_DIR, EVAL_RESULTS
from src.search import Index

TOP_K = 5


def main():
    idx = Index()
    m = idx.meta
    doc_of = dict(zip(m.uid, m.doc_id))
    english = m[m.lang == "en"].set_index("doc_id").summary.to_dict()
    pool = pd.read_csv(EVAL_RESULTS / "topic_pool.csv", dtype=str, encoding="utf-8-sig")
    pool = pool[pd.to_numeric(pool.label, errors="coerce").notna()]
    labelled = {(r.qid, doc_of.get(r.uid)) for r in pool.itertuples()}
    q = pd.read_csv(EVAL_DIR / "topic_queries.csv")
    q = q[q.qid.isin(pool.qid.unique())]
    rows = []
    for _, r in q.iterrows():
        res, _ = idx.search(r.query, k=TOP_K)
        for _, d in res.iterrows():
            if (r.qid, d.doc_id) in labelled:
                continue
            rows.append(dict(qid=r.qid, query_lang=r.lang, query=r.query, uid=d.uid, doc_lang=d.lang,
                             title=d.get("title"), summary=d.summary[:400],
                             english_summary=(english.get(d.doc_id, "")[:400] if d.lang != "en" else ""),
                             label=""))
    out = EVAL_RESULTS / "topic_pool_round2.csv"
    pd.DataFrame(rows).to_csv(out, index=False, encoding="utf-8-sig")   # BOM so Excel shows Indian scripts
    print(f"{len(rows)} new (query, judgment) pairs to label -> {out}")


if __name__ == "__main__":
    main()
