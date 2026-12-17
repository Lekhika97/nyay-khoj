"""Add Hindi district-court bail orders from HLDC (Hindi Legal Documents Corpus) to the corpus.

HLDC (Kapoor et al., ACL Findings 2022) holds 9 lakh+ Hindi orders from Uttar Pradesh district courts.
Its bail subset is distributed as the `bail` task of Exploration-Lab/IL-TUR on Hugging Face (gated,
CC-BY-NC 4.0, research use). Because the dataset is gated, this script DISCOVERS its structure at run
time: it lists the repo files, picks the bail files, detects the Hindi text / outcome / district columns,
and prints what it found before writing anything.

Usage:
    python -m src.ingest_hldc --inspect            # list files + detected columns, writes nothing
    python -m src.ingest_hldc --n 500              # sample 500 orders, append to docs.parquet
    python -m src.ingest_hldc --file path.jsonl    # use a local copy instead of Hugging Face
Then: python -m src.build_index   (embeds only the new rows; ~13 credits for 500 orders)

Needs HF_TOKEN in .env (read token from huggingface.co/settings/tokens) after accepting the dataset terms.
"""
import argparse
import json
import os
import re
from pathlib import Path

import pandas as pd

from src.config import DEFAULT_CHARS_PER_TOKEN, PROCESSED, RAW, TARGET_TOKENS
from src.extract import CPT_JSON, summary_chunk
from src.metadata import acts, sections

REPO = "Exploration-Lab/IL-TUR"
DATA_EXT = (".parquet", ".jsonl", ".json", ".csv", ".json.gz", ".jsonl.gz")
DEV = re.compile(r"[ऀ-ॿ]")

TEXT_HINTS = ["fact", "argument", "text", "summary", "opinion", "judge", "body", "content", "document"]
LABEL_HINTS = ["label", "decision", "outcome", "bail", "verdict", "result"]
DISTRICT_HINTS = ["district", "court", "place", "location"]
ID_HINTS = ["id", "case_id", "doc_id", "uid", "name"]


# ---------------------------------------------------------------- discovery
def hf_token():
    return os.getenv("HF_TOKEN") or os.getenv("HUGGINGFACE_TOKEN") or os.getenv("HUGGING_FACE_HUB_TOKEN")


def list_bail_files():
    from huggingface_hub import HfApi
    api = HfApi(token=hf_token())
    infos = list(api.list_repo_tree(REPO, repo_type="dataset", recursive=True))
    files = [(i.path, getattr(i, "size", 0) or 0) for i in infos if hasattr(i, "size")]
    bail = [(p, s) for p, s in files if "bail" in p.lower() and p.lower().endswith(DATA_EXT)]
    return files, bail


def download(path):
    from huggingface_hub import hf_hub_download
    return hf_hub_download(REPO, path, repo_type="dataset", token=hf_token(), local_dir=RAW / "hldc")


def load_table(path):
    p = str(path)
    if p.endswith(".parquet"):
        return pd.read_parquet(p)
    if p.endswith(".csv"):
        return pd.read_csv(p)
    if p.endswith((".jsonl", ".jsonl.gz")):
        return pd.read_json(p, lines=True)
    with (open(p) if not p.endswith(".gz") else __import__("gzip").open(p, "rt")) as f:
        obj = json.load(f)
    if isinstance(obj, list):
        return pd.json_normalize(obj)
    if isinstance(obj, dict):
        vals = list(obj.values())
        if vals and isinstance(vals[0], dict):            # {id: {...}, ...}
            df = pd.json_normalize(vals)
            df.insert(0, "_id", list(obj.keys()))
            return df
        for v in vals:                                    # {"data": [...]}
            if isinstance(v, list) and v and isinstance(v[0], dict):
                return pd.json_normalize(v)
    raise ValueError(f"unrecognised JSON layout in {p}")


def flatten_text(v):
    """HLDC fields can be strings, lists of sentences, or dicts of segments."""
    if v is None or (isinstance(v, float) and pd.isna(v)):
        return ""
    if isinstance(v, str):
        return v
    if isinstance(v, (list, tuple)):
        return " ".join(flatten_text(x) for x in v)
    if isinstance(v, dict):
        return " ".join(flatten_text(x) for x in v.values())
    try:                                                  # numpy arrays
        return " ".join(flatten_text(x) for x in list(v))
    except TypeError:
        return str(v)


def devanagari_share(series, n=50):
    s = series.dropna().head(n).map(flatten_text)
    txt = "".join(s)[:20000]
    letters = [c for c in txt if c.isalpha() or DEV.match(c)]
    return (sum(bool(DEV.match(c)) for c in letters) / len(letters)) if letters else 0.0, s.str.len().mean() if len(s) else 0


def detect_columns(df):
    cols = {c: str(c).lower() for c in df.columns}
    text_cands = []
    for c, lc in cols.items():
        share, avg_len = devanagari_share(df[c])
        if share > 0.5 and avg_len > 150:
            hint = next((i for i, h in enumerate(TEXT_HINTS) if h in lc), len(TEXT_HINTS))
            text_cands.append((hint, -avg_len, c))
    text_cols = [c for _, _, c in sorted(text_cands)]
    # facts/arguments before the judge's opinion
    text_cols.sort(key=lambda c: (0 if re.search("fact|argument", cols[c]) else 1 if "opinion" not in cols[c] else 2))

    def first(hints, cond=lambda c: True):
        for h in hints:
            for c, lc in cols.items():
                if h in lc and c not in text_cols and cond(c):
                    return c
        return None

    label = first(LABEL_HINTS, lambda c: df[c].dropna().nunique() <= 5)
    district = first(DISTRICT_HINTS, lambda c: df[c].dropna().nunique() > 1)
    ident = first(ID_HINTS) or ("_id" if "_id" in df.columns else None)
    return {"text": text_cols[:3], "label": label, "district": district, "id": ident}


def outcome_name(v):
    s = str(v).strip().lower()
    if s in ("1", "1.0", "granted", "accepted", "allowed", "true", "yes", "स्वीकार", "स्वीकृत"):
        return "Bail granted"
    if s in ("0", "0.0", "rejected", "dismissed", "denied", "false", "no", "खारिज", "निरस्त", "अस्वीकार"):
        return "Bail rejected"
    return f"Outcome: {v}" if s and s != "nan" else None


# ---------------------------------------------------------------- build rows
def to_rows(df, cols, n, seed=7):
    text_cols, label, district, ident = cols["text"], cols["label"], cols["district"], cols["id"]
    if not text_cols:
        raise SystemExit("No Hindi text column detected — run with --inspect and pass --text-cols explicitly.")
    df = df.copy()
    df["_text"] = df[text_cols].apply(lambda r: " ".join(flatten_text(v) for v in r), axis=1)
    df = df[df._text.str.len() > 300]
    # stratified sample across district x outcome so the demo shows variety
    keys = [c for c in (district, label) if c]
    if keys and len(df) > n:
        per = max(1, n // max(1, df.groupby(keys, dropna=False).ngroups))
        picked = df.groupby(keys, dropna=False, group_keys=False)[df.columns.tolist()].apply(
            lambda g: g.sample(min(len(g), per), random_state=seed))
        if len(picked) < n:                                   # top up with random rows
            rest = df.drop(picked.index).sample(min(n - len(picked), len(df) - len(picked)), random_state=seed)
            picked = pd.concat([picked, rest])
        df = picked.sample(frac=1, random_state=seed).head(n)
    else:
        df = df.sample(min(n, len(df)), random_state=seed)

    cpt = dict(DEFAULT_CHARS_PER_TOKEN)
    if CPT_JSON.exists():
        cpt.update(json.loads(CPT_JSON.read_text()))
    max_chars = int(TARGET_TOKENS * cpt.get("hi", 3.4) * 0.95)
    rows = []
    for i, rd in enumerate(df.to_dict("records")):
        rid = str(rd.get(ident)) if ident else str(i)
        rid = re.sub(r"[^\w\-]+", "_", rid)[:60]
        text = re.sub(r"\s+", " ", rd["_text"]).strip()
        dist = str(rd.get(district)).strip().title() if district and rd.get(district) is not None else "Uttar Pradesh"
        out = outcome_name(rd.get(label)) if label else None
        summary = summary_chunk(text, max_chars)
        rows.append(dict(
            uid=f"HLDC_{rid}", doc_id=f"HLDC_{rid}", year=2020, lang="hi", source="HLDC",
            court=f"District Court, {dist} (UP)", header="", body=text, n_chars=len(text), script_share=1.0,
            script_ok=True, pdf_url=None, title=f"Bail application · District Court, {dist}",
            petitioner=None, respondent=None, citation=f"HLDC {rid}", case_id=None, decision_date=None,
            disposal_nature=out, judge=None, available_languages="HIN", max_chars=max_chars, summary=summary,
            sections=sections(summary), acts=acts(summary), english_uid=None))
    return pd.DataFrame(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inspect", action="store_true", help="show files and detected columns only")
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--file", help="local HLDC/IL-TUR bail file instead of downloading")
    ap.add_argument("--hf-file", help="specific repo path to use (default: smallest bail file with enough rows)")
    ap.add_argument("--text-cols", help="comma-separated text columns, overriding detection")
    a = ap.parse_args()

    if a.file:
        paths = [Path(a.file)]
    else:
        if not hf_token():
            print("note: HF_TOKEN not set in .env; trying a cached `huggingface-cli login` token")
        files, bail = list_bail_files()
        print(f"repo has {len(files)} files; bail files:")
        for p, s in sorted(bail, key=lambda x: x[1]):
            print(f"   {s / 1e6:8.1f} MB  {p}")
        if not bail:
            raise SystemExit("No files with 'bail' in their path. Check access, or pass --hf-file / --file.")
        chosen = a.hf_file or sorted(bail, key=lambda x: x[1])[0][0]
        if a.inspect and not a.hf_file:
            print(f"(inspecting the smallest: {chosen})")
        paths = [Path(download(chosen))]

    df = pd.concat([load_table(p) for p in paths], ignore_index=True)
    cols = detect_columns(df)
    if a.text_cols:
        cols["text"] = [c.strip() for c in a.text_cols.split(",")]
    print(f"\nloaded {len(df):,} rows; columns: {list(df.columns)}")
    print("detected:", json.dumps(cols, ensure_ascii=False))
    if cols["text"]:
        print("sample text:", flatten_text(df[cols["text"][0]].dropna().iloc[0])[:300])
    if cols["label"]:
        print("label values:", df[cols["label"]].value_counts().head(5).to_dict())
    if a.inspect:
        return
    if len(df) < a.n and not a.file and not a.hf_file:
        print(f"warning: only {len(df)} rows in this file; pass --hf-file for a larger split")

    new = to_rows(df, cols, a.n)
    new.to_parquet(PROCESSED / "hldc.parquet")
    docs_path = PROCESSED / "docs.parquet"
    docs = pd.read_parquet(docs_path) if docs_path.exists() else pd.DataFrame()
    if "source" not in docs.columns and len(docs):
        docs["source"] = "Supreme Court"
        docs["court"] = "Supreme Court of India"
    docs = docs[~docs.uid.astype(str).str.startswith("HLDC_")] if len(docs) else docs
    merged = pd.concat([docs, new], ignore_index=True)
    merged.to_parquet(docs_path)
    est = new.summary.str.len().sum() / DEFAULT_CHARS_PER_TOKEN["hi"]
    print(f"\nadded {len(new)} HLDC orders -> {docs_path} ({len(merged)} docs total)")
    print("outcomes:", new.disposal_nature.value_counts().to_dict())
    print(f"next: python -m src.build_index  (new rows ≈ {est:,.0f} tokens ≈ {est * 0.1 / 1000:.1f} credits)")


if __name__ == "__main__":
    main()
