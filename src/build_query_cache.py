"""Pre-embed demo queries so the app keeps working after the event API closes (demo mode).

Stores, for each query, the exact vector the live app would use (including the Hinglish-expanded
average for romanised queries). Cost: ~200 short queries, well under 1 credit.

Usage: python -m src.build_query_cache
"""
import csv

import numpy as np

from src.config import EVAL_DIR, INDEX
from src.examples import EXAMPLES, EXTRA_DEMO_QUERIES
from src.hinglish import expand, is_romanised
from src.param_client import embed, spent


def main():
    queries = [q for _, q in EXAMPLES] + EXTRA_DEMO_QUERIES
    for name in ("topic_queries.csv", "trap_queries.csv"):   # trap queries demo the 'no close match' notice
        tq = EVAL_DIR / name
        if tq.exists():
            with open(tq) as f:
                queries += [r["query"] for r in csv.DictReader(f)]
    queries = list(dict.fromkeys(q.strip() for q in queries if q.strip()))
    # Batch everything: two embed() calls (32 texts per HTTP request) instead of one request per query
    Q = embed(queries, purpose="query")
    expanded = {q: expand(q) for q in queries if is_romanised(q) and expand(q)}
    X = embed(list(expanded.values()), purpose="query_expanded") if expanded else None
    keys, vecs = list(queries), [v for v in Q]
    for j, (q, _) in enumerate(expanded.items()):
        v = Q[queries.index(q)] + X[j]
        keys.append(f"{q}||hinglish"); vecs.append(v / np.linalg.norm(v))
    np.savez(INDEX / "query_cache.npz", queries=np.array(keys), vectors=np.vstack(vecs).astype(np.float32))
    print(f"cached {len(queries)} queries ({len(keys)} vectors) | spent {spent():.2f} credits")


if __name__ == "__main__":
    main()
