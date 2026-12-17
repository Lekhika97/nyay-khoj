"""Known-item cross-language retrieval on official Supreme Court translation pairs.

For every judgment indexed in English AND a regional language:
  * EN -> LANG : English summary as the query; find its regional version among all docs of LANG
  * LANG -> EN : regional summary as the query; find its English version among all English docs
Optional --short: use only the first ~150 characters of the English headnote as the query (closer to
a real user query; costs a few hundred short embeddings).

The keyword baseline (BM25) is run on exactly the same pools for comparison.
Usage: python -m src.evaluation.eval_known_item [--short]
"""
import argparse
import json

import numpy as np
import pandas as pd

import warnings  # noqa: E402
warnings.filterwarnings("ignore", message=".*encountered in matmul")  # spurious BLAS flags on macOS
from src.config import EVAL_RESULTS, INDEX
from src.param_client import embed, spent
from src.search import tokenize


def ranks_from_scores(S, gold_cols):
    order = np.argsort(-S, axis=1)
    return np.array([int(np.where(order[i] == g)[0][0]) + 1 for i, g in enumerate(gold_cols)])


def summarize(ranks):
    return dict(R1=float(np.mean(ranks == 1)), R5=float(np.mean(ranks <= 5)),
                R10=float(np.mean(ranks <= 10)), MRR=float(np.mean(1.0 / ranks)))


def _words_only(tokens):
    # Translations share digits (section numbers, years, case numbers) that real users rarely type.
    return [t for t in tokens if not any(ch.isdigit() for ch in t)]


def bm25_ranks(query_texts, pool_texts, gold_cols, words_only=False):
    from rank_bm25 import BM25Okapi
    tok = (lambda t: _words_only(tokenize(t))) if words_only else tokenize
    bm = BM25Okapi([tok(t) or ["_"] for t in pool_texts])
    S = np.vstack([bm.get_scores(tok(q)) for q in query_texts])
    S = S + np.random.RandomState(0).rand(*S.shape) * 1e-9   # break all-zero ties randomly
    return ranks_from_scores(S, gold_cols)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--short", action="store_true")
    ap.add_argument("--max-short", type=int, default=60, help="max short-query pairs per language (caps credits)")
    a = ap.parse_args()
    V = np.load(INDEX / "vectors.npy")
    M = pd.read_parquet(INDEX / "meta.parquet")
    rows, short_scores = [], {"correct": [], "wrong": []}
    en = M[M.lang == "en"]
    en_pos = {d: i for i, d in enumerate(en.doc_id)}
    for lang in sorted(set(M.lang) - {"en"}):
        R = M[M.lang == lang]
        R = R[R.doc_id.isin(en_pos)]
        if len(R) < 3:
            continue
        r_pool = M[M.lang == lang]
        r_pos = {d: i for i, d in enumerate(r_pool.doc_id)}
        q_en_idx = [en.index[en_pos[d]] for d in R.doc_id]
        # EN -> LANG
        S = V[q_en_idx] @ V[r_pool.index].T
        gold = [r_pos[d] for d in R.doc_id]
        rk = ranks_from_scores(S, gold)
        qt, pt = en.loc[q_en_idx].summary.tolist(), r_pool.summary.tolist()
        rows.append(dict(direction=f"English → {lang}", n=len(R), pool=len(r_pool), method="Nyay Khoj (Param 2)", **summarize(rk)))
        rows.append(dict(direction=f"English → {lang}", n=len(R), pool=len(r_pool), method="Keyword (BM25)", **summarize(bm25_ranks(qt, pt, gold))))
        rows.append(dict(direction=f"English → {lang}", n=len(R), pool=len(r_pool), method="Keyword, words only", **summarize(bm25_ranks(qt, pt, gold, True))))
        # LANG -> EN
        S = V[R.index] @ V[en.index].T
        gold = [en_pos[d] for d in R.doc_id]
        rk = ranks_from_scores(S, gold)
        qt, pt = R.summary.tolist(), en.summary.tolist()
        rows.append(dict(direction=f"{lang} → English", n=len(R), pool=len(en), method="Nyay Khoj (Param 2)", **summarize(rk)))
        rows.append(dict(direction=f"{lang} → English", n=len(R), pool=len(en), method="Keyword (BM25)", **summarize(bm25_ranks(qt, pt, gold))))
        rows.append(dict(direction=f"{lang} → English", n=len(R), pool=len(en), method="Keyword, words only", **summarize(bm25_ranks(qt, pt, gold, True))))
        # Short English query -> LANG
        if a.short:
            sel = list(range(len(q_en_idx)))[:a.max_short]
            qs = [s[:150] for s in en.loc[[q_en_idx[i] for i in sel]].summary]
            Q = embed(qs, purpose="eval")
            S = Q @ V[r_pool.index].T
            gold = [r_pos[d] for d in R.doc_id.iloc[sel]]
            rk = ranks_from_scores(S, gold)
            rows.append(dict(direction=f"Short English query → {lang}", n=len(sel), pool=len(r_pool), method="Nyay Khoj (Param 2)", **summarize(rk)))
            top = S.max(axis=1)
            for t, r in zip(top, rk):
                short_scores["correct" if r == 1 else "wrong"].append(float(t))
    df = pd.DataFrame(rows)
    df.to_csv(EVAL_RESULTS / "known_item.csv", index=False)
    pd.set_option("display.width", 160)
    print(df.round(3).to_string(index=False))
    if a.short and short_scores["correct"]:
        c = np.array(short_scores["correct"])
        print(f"short-query top-1 scores when correct: median {np.median(c):.3f} "
              "(near-translation text scores high; match-strength labels are calibrated on real queries instead)")
    summary = {"pairs_evaluated": int(df[df.method.str.startswith("Nyay")].n.sum() // 2), "credits_spent_total": round(spent(), 3)}
    (EVAL_RESULTS / "known_item_summary.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
