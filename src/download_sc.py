"""Download Supreme Court judgments (English + regional translations) from the AWS open-data bucket.

The bucket stores the same judgment under matching names:
    data/pdf/year=2023/english/2023_10_1001_1009_EN.pdf
    data/pdf/year=2023/regional/2023_10_1001_1009_HIN.pdf   (TAM, TEL, MAR, GUJ, MAL, PUN, ...)

Usage:
    python -m src.download_sc --year 2023 --preset small     # ~100 PDFs, for testing
    python -m src.download_sc --year 2023 --preset full      # ~2,000 PDFs (~1 GB)
    python -m src.download_sc --year 2022 --preset tamil     # extra Tamil
"""
import argparse
import concurrent.futures as cf
import random
import re
import urllib.parse
import urllib.request

from tqdm import tqdm

from src.config import BUCKET, RAW

PRESETS = {
    "small": {"HIN": 30, "TAM": 12, "TEL": 10, "MAR": 10, "GUJ": 6, "MAL": 6},
    "full": {"HIN": 500, "TEL": 200, "MAR": 132, "GUJ": 92, "MAL": 82, "TAM": 44, "PUN": 100,
             "ORI": 15, "BEN": 20, "KAN": 8},
    "tamil": {"TAM": 60},
}
EXTRA_EN = {"small": 20, "full": 300, "tamil": 0}


def list_keys(prefix):
    keys, token = [], None
    while True:
        url = f"{BUCKET}/?list-type=2&prefix={urllib.parse.quote(prefix)}"
        if token:
            url += f"&continuation-token={urllib.parse.quote(token)}"
        text = urllib.request.urlopen(url, timeout=60).read().decode()
        keys += re.findall(r"<Key>(.*?)</Key>", text)
        nxt = re.findall(r"<NextContinuationToken>(.*?)</NextContinuationToken>", text)
        if not nxt:
            return [k for k in keys if k.endswith(".pdf")]
        token = nxt[0]


def doc_id_of(key):
    return key.rsplit("/", 1)[1].rsplit("_", 1)[0]


def choose(year, caps, extra_en, seed=7):
    regional = list_keys(f"data/pdf/year={year}/regional/")
    random.Random(seed).shuffle(regional)
    chosen, count = [], {}
    for k in regional:
        code = k.rsplit("_", 1)[1].split(".")[0]
        if count.get(code, 0) < caps.get(code, 0):
            chosen.append(k)
            count[code] = count.get(code, 0) + 1
    ids = {doc_id_of(k) for k in chosen}
    english = list_keys(f"data/pdf/year={year}/english/")
    en_ids = {doc_id_of(k): k for k in english}
    twins = [en_ids[i] for i in ids if i in en_ids]
    others = [k for i, k in en_ids.items() if i not in ids]
    random.Random(seed).shuffle(others)
    return chosen + twins + others[:extra_en], count, len(twins)


def fetch(key):
    out = RAW / key.rsplit("/", 1)[1]
    if out.exists() and out.stat().st_size > 0:
        return out
    tmp = out.with_suffix(".part")
    urllib.request.urlretrieve(f"{BUCKET}/{urllib.parse.quote(key)}", tmp)
    tmp.rename(out)
    return out


def fetch_metadata(year):
    out = RAW / f"metadata_{year}.parquet"
    if not out.exists():
        urllib.request.urlretrieve(f"{BUCKET}/metadata/parquet/year={year}/metadata.parquet", out)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", default="2023")
    ap.add_argument("--preset", default="small", choices=PRESETS)
    ap.add_argument("--threads", type=int, default=8)
    a = ap.parse_args()
    keys, count, n_twins = choose(a.year, PRESETS[a.preset], EXTRA_EN[a.preset])
    print(f"regional picked: {count} | English twins: {n_twins} | total files: {len(keys)}")
    fetch_metadata(a.year)
    with cf.ThreadPoolExecutor(a.threads) as ex:
        list(tqdm(ex.map(fetch, keys), total=len(keys), desc="downloading"))
    print(f"done -> {RAW}")


if __name__ == "__main__":
    main()
