"""Embed one summary per judgment with Param 2 and save the search index.

Priority order means that if the budget guard stops the run, the most important part of the index
(Hindi, Tamil and their English versions) is already complete. Re-running resumes from the cache.

Usage:
    python -m src.build_index                    # everything in docs.parquet
    python -m src.build_index --max-docs 300     # quick partial index
"""
import argparse
import json

import numpy as np
import pandas as pd

from src.config import INDEX, PROCESSED
from src.param_client import ApiUnavailable, BudgetExceeded, _db, _key, embed, spent

PRIORITY = ["hi", "ta", "en_twin", "hldc", "te", "mr", "gu", "ml", "pa", "bn", "or", "kn", "ur", "ne",
            "as", "kok", "sat", "en_extra"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-docs", type=int, default=None)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--dry-run", action="store_true", help="show how many documents are new and the expected cost; spend nothing")
    ap.add_argument("--max-credits", type=float, default=None,
                    help="stop once total spend reaches this many credits (keeps a reserve for live searches)")
    a = ap.parse_args()

    df = pd.read_parquet(PROCESSED / "docs.parquet")
    df = df[df.summary.str.len() > 80].copy()
    twin_ids = set(df[df.lang != "en"].doc_id)
    if "source" not in df.columns:
        df["source"], df["court"] = "Supreme Court", "Supreme Court of India"
    df["group"] = np.where(df.lang != "en", df.lang,
                           np.where(df.doc_id.isin(twin_ids), "en_twin", "en_extra"))
    df.loc[df.source == "HLDC", "group"] = "hldc"
    rank = {g: i for i, g in enumerate(PRIORITY)}
    df["order"] = df.group.map(rank).fillna(len(PRIORITY))
    df = df.sort_values(["order", "uid"]).reset_index(drop=True)
    if a.max_docs:
        df = df.head(a.max_docs)

    con = _db()
    cached = {r[0] for r in con.execute("SELECT k FROM emb")}
    con.close()
    new = df[~df.summary.map(_key).isin(cached)]
    cpt = json.loads((PROCESSED / "chars_per_token.json").read_text()) if (PROCESSED / "chars_per_token.json").exists() else {}
    est_tokens = int(sum(len(t) / cpt.get(l, 3.0) for t, l in zip(new.summary, new.lang)))
    print(f"{len(df)} documents | {len(df) - len(new)} already embedded (free) | {len(new)} new "
          f"≈ {est_tokens:,} tokens ≈ {est_tokens * 0.1 / 1000:.1f} credits | spent so far {spent():.2f}")
    if a.dry_run:
        print("dry run: nothing embedded"); return

    vecs, kept = [], []
    for start in range(0, len(df), a.batch):
        part = df.iloc[start:start + a.batch]
        if a.max_credits is not None and spent() >= a.max_credits:
            print(f"STOPPED at --max-credits {a.max_credits} (spent {spent():.2f}); saving what is embedded")
            break
        try:
            V = embed(part.summary.tolist(), purpose="index")
        except BudgetExceeded as e:
            print("STOPPED by budget guard:", e, "— saving what is embedded")
            break
        except ApiUnavailable as e:
            print("STOPPED: the API refused or failed (credits exhausted or service down):", e,
                  "— saving what is embedded; re-run later to continue")
            break
        vecs.append(V)
        kept.extend(part.index.tolist())
        print(f"{len(kept):>5}/{len(df)} docs embedded | spent {spent():.2f} credits")

    if not kept:
        raise SystemExit("nothing embedded")
    meta = df.loc[kept].drop(columns=["body", "order"]).reset_index(drop=True)
    V = np.vstack(vecs).astype(np.float32)
    np.save(INDEX / "vectors.npy", V)
    meta.to_parquet(INDEX / "meta.parquet")
    norms = np.linalg.norm(V, axis=1)
    print(f"index saved: {V.shape} | norms {norms.min():.3f}-{norms.max():.3f} | languages:",
          meta.lang.value_counts().to_dict())


if __name__ == "__main__":
    main()
