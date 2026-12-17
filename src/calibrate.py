"""Measure characters-per-token for each language with one small real call per language.

Writes data/processed/chars_per_token.json, then re-run `python -m src.extract --summaries` so each
summary is ~TARGET_TOKENS long. Cost: ~5 x 1,000 characters per language (well under 1 credit total).
"""
import json

import pandas as pd

from src.config import PROCESSED
from src.param_client import embed_with_usage, spent


def main(samples=5, chars=1000):
    df = pd.read_parquet(PROCESSED / "docs.parquet")
    cpt = {}
    for lang, g in df.groupby("lang"):
        texts = [b[:chars] for b in g.body.head(samples) if len(b) >= chars // 2]
        if not texts:
            continue
        _, tokens = embed_with_usage(texts, purpose="calibration")
        cpt[lang] = round(sum(map(len, texts)) / max(tokens, 1), 3)
        print(f"{lang}: {cpt[lang]} chars/token ({tokens} tokens for {len(texts)} samples)")
    (PROCESSED / "chars_per_token.json").write_text(json.dumps(cpt, indent=1))
    print(f"saved. total spent so far: {spent():.3f} credits")


if __name__ == "__main__":
    main()
