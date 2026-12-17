"""Trap queries: topics the collection does not cover (evaluation/trap_queries.csv).

A trustworthy search must not present unrelated judgments as matches. For each trap query we check that
(a) no top-5 result is labelled 'Strong' and (b) the page shows the 'no close match' / 'no judgment
mentions …' notice. Costs one Param 2 call per trap query the first time (about 10 tokens each).
Usage: python -m src.evaluation.eval_traps
"""
import pandas as pd

from src.config import EVAL_DIR, EVAL_RESULTS
from src.search import Index


def main():
    idx = Index()
    t = pd.read_csv(EVAL_DIR / "trap_queries.csv")
    rows = []
    for r in t.itertuples():
        res, info = idx.search(r.query, k=5)
        top = info["topic"]
        # same rules as the page (src/web/app.js topicNotice)
        notice = (bool(top.get("missing")) or top.get("close_match") is False or bool(top.get("absent_in_results"))
                  or (not top.get("full_match", True) and len(top.get("concepts", [])) > 1))
        strong = int((res.strength == "Strong").sum())
        rows.append(dict(tid=r.tid, lang=r.lang, query=r.query, topic_absent=r.topic_absent,
                         strong_in_top5=strong, notice_shown=notice, labels=" ".join(res.strength),
                         missing=", ".join(top.get("missing") or []), passed=(strong == 0 and notice)))
    df = pd.DataFrame(rows)
    df.to_csv(EVAL_RESULTS / "trap_results.csv", index=False)
    print(df[["tid", "lang", "query", "strong_in_top5", "notice_shown", "labels", "missing", "passed"]].to_string(index=False))
    print(f"\npassed {int(df.passed.sum())} of {len(df)} trap queries")


if __name__ == "__main__":
    main()
