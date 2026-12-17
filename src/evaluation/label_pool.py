"""Build the pool of results to label for topic-query evaluation.

For each query in evaluation/topic_queries.csv: top 5 from Nyay Khoj + top 3 from the keyword baseline,
de-duplicated. Writes evaluation/results/topic_pool.csv with an empty `label` column:
    2 = relevant, 1 = partly relevant, 0 = not relevant
Fill it in (spreadsheet or the app's Evaluation tab), then run: python -m src.evaluation.eval_topic
"""
import pandas as pd

from src.config import EVAL_DIR, EVAL_RESULTS
from src.search import Index, KeywordBaseline


def main():
    idx = Index()
    kw = KeywordBaseline(idx.meta)
    q = pd.read_csv(EVAL_DIR / "topic_queries.csv")
    rows = []
    for _, r in q.iterrows():
        ours, _ = idx.search(r.query, k=5)
        base = kw.search(r.query, k=3)
        seen = set()
        for system, res in (("nyay_khoj", ours), ("keyword", base)):
            for rank, (_, d) in enumerate(res.iterrows(), 1):
                if d.uid in seen:
                    continue
                seen.add(d.uid)
                rows.append(dict(qid=r.qid, query_lang=r.lang, query=r.query, uid=d.uid, doc_lang=d.lang,
                                 title=d.get("title"), summary=d.summary[:400], label=""))
    out = EVAL_RESULTS / "topic_pool.csv"
    old = pd.read_csv(out, dtype=str) if out.exists() else None
    pool = pd.DataFrame(rows)
    if old is not None:  # keep labels already filled in
        lab = old.dropna(subset=["label"]).set_index(["qid", "uid"]).label.to_dict()
        pool["label"] = [lab.get((a, b), "") for a, b in zip(pool.qid, pool.uid)]
    pool.to_csv(out, index=False)
    print(f"{len(pool)} (query, judgment) pairs to label -> {out}")


if __name__ == "__main__":
    main()
