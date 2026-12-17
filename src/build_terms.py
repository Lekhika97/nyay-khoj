"""Learn a small cross-language word dictionary from the Supreme Court's official translations.

Each Supreme Court judgment in the index exists in English and in one or more Indian languages. For
every word in a regional version we count which English words appear in the matching English version
(Dice co-occurrence over aligned pairs) and keep confident pairs, in both directions. Pure counting —
no model, no credits. Output: data/index/term_dict.json, read by src/terms.py.
Usage: python -m src.build_terms
"""
import json
from collections import Counter, defaultdict

import pandas as pd

from src.config import INDEX
from src.terms import STOP, words

MIN_DF, MIN_DICE, MIN_PAIRS = 4, 0.5, 50


def main():
    m = pd.read_parquet(INDEX / "meta.parquet")
    sc = m[m.source == "Supreme Court"]
    en = {r.doc_id: set(w for w in words(f"{r.header or ''} {r.summary}") if len(w) >= 3 and w not in STOP)
          for r in sc[sc.lang == "en"].itertuples()}
    df_en = Counter(w for ws in en.values() for w in ws)
    out = defaultdict(set)
    for lang in sorted(set(sc.lang) - {"en"}):
        pairs = [(set(w for w in words(f"{r.header or ''} {r.summary}") if len(w) >= 3 and w not in STOP), en[r.doc_id])
                 for r in sc[sc.lang == lang].itertuples() if r.doc_id in en]
        if len(pairs) < MIN_PAIRS:
            print(f"{lang}: {len(pairs)} aligned pairs, skipped (too few)")
            continue
        inv = defaultdict(list)
        for i, (a, _) in enumerate(pairs):
            for w in a:
                inv[w].append(i)
        n = 0
        for w, ids in inv.items():
            if len(ids) < MIN_DF or any(ch.isdigit() for ch in w):
                continue
            co = Counter()
            for i in ids:
                co.update(pairs[i][1])
            best = max(((2 * c / (len(ids) + df_en[y]), y) for y, c in co.items() if df_en[y] >= MIN_DF and not any(ch.isdigit() for ch in y)), default=None)
            if best and best[0] >= MIN_DICE:
                out[w].add(best[1])
                out[best[1]].add(w)
                n += 1
        print(f"{lang}: {len(pairs)} aligned pairs, {n} word pairs learnt")
    (INDEX / "term_dict.json").write_text(json.dumps({k: sorted(v) for k, v in out.items()}, ensure_ascii=False))
    print("saved", INDEX / "term_dict.json", len(out), "entries")


if __name__ == "__main__":
    main()
