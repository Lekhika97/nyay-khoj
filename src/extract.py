"""PDF -> clean text -> header / headnote split -> one ~256-token summary per judgment.

Usage:
    python -m src.extract                 # parse all PDFs in data/raw, write data/processed/docs.parquet
    python -m src.extract --summaries     # only recompute summaries (after src.calibrate)
"""
import argparse
import collections
import unicodedata
import json
import re

import fitz  # PyMuPDF (deterministic text extraction, no ML)
import pandas as pd
from tqdm import tqdm

from src.config import (BUCKET, DEFAULT_CHARS_PER_TOKEN, FILE_LANG, PROCESSED, RAW, SCRIPT_RANGE,
                        TARGET_TOKENS)
from src.metadata import acts, sections

RAW_PARQUET = PROCESSED / "docs_raw.parquet"
DOCS_PARQUET = PROCESSED / "docs.parquet"
CPT_JSON = PROCESSED / "chars_per_token.json"


def pdf_text(path):
    with fitz.open(path) as doc:
        return "\n".join(page.get_text() for page in doc)


def is_noise(line):
    s = line.strip()
    if len(s) <= 3:                       # margin letters (A..H, ए. बी.), page numbers
        return True
    if re.fullmatch(r"[\d\s\-–]+", s):    # bare numbers
        return True
    if len(s) >= 24:                      # glued watermark text: one 6-char window repeated
        c = collections.Counter(s[i:i + 6] for i in range(len(s) - 5))
        if c.most_common(1)[0][1] >= 4:
            return True
    return False


_DISCLAIMER = re.compile(r"[^.]{0,400}English version[^.]{0,300}\.(?:[^.]{0,200}implementation\.)?", re.I)


def _collapse_repeated_marks(text):
    """Some translated PDFs repeat vowel signs (e.g. Telugu 'పిిటిషన్' for 'పిటిషన్'). Collapse runs of the
    same combining mark into one. Consonants are left alone (legitimate doubles exist)."""
    out = []
    for ch in text:
        if out and ch == out[-1] and unicodedata.category(ch) in ("Mn", "Mc"):
            continue
        out.append(ch)
    return "".join(out)


def clean(text):
    kept = [ln.strip() for ln in text.splitlines() if not is_noise(ln)]
    t = re.sub(r"\s+", " ", " ".join(kept)).strip()
    t = _collapse_repeated_marks(t)
    return _DISCLAIMER.sub(" ", t).strip()   # "translation is for understanding only; English is authentic"


_BRACKET = re.compile(r"\[([^\[\]]{8,260})\]")
# Words that mark a bench line ("[X AND Y, JJ.]") in English and Indian scripts
_JUDGE = re.compile(
    r"J\.|JJ|C\.\s?J|Justice|न्यायमूर्ति|न्यायाधीश|जे\.|जे,|ન્યાયમૂર્તિ|நீதியரசர்|நீதிபதி|న్యాయమూర్తి|ജസ്റ്റിസ്|"
    r"ന്യായാധിപ|ನ್ಯಾಯಮೂರ್ತಿ|ବିଚାରପତି|বিচারপতি|ਜੱਜ|ਜਸਟਿਸ|जज|न्या\.")
# The word "judgment" in the languages present, used when a translation has no headnote
_JUDGMENT_WORD = re.compile(
    r"J\s?U\s?D\s?G\s?M\s?E\s?N\s?T|निर्णय|फैसला|निकाल|निकालपत्र|ચુકાદો|తీర్పు|தீர்ப்பு|വിധിന്യായം|ವಿಧಿ|ತೀರ್ಪು|ରାୟ|রায়|ਫ਼ੈਸਲਾ|ਫੈਸਲਾ")
_PARA_ONE = re.compile(r"(?:^|\s)\(?(?:1|१|൧|౧|௧|૧|১|੧|୧|೧)\s?[\.\)]\s")   # "1." or "(1)" in any script


def _skip_to_first_paragraph(body):
    """For translations of the judgment itself (no headnote): drop case numbers / parties / the word
    'judgment' + judge name, and start at paragraph 1. Returns body unchanged if the pattern is absent."""
    head = body[:3000]
    m = _JUDGMENT_WORD.search(head)
    if not m:
        return body
    p = _PARA_ONE.search(body, m.end(), m.end() + 700)
    return body[p.end():].strip() if p else body


def split_header(text):
    """Header (citation, parties, date, bench) ends at the bench bracket, e.g. '[X AND Y, JJ.]'.

    Only brackets that look like a bench line (contain a judge marker) and appear in the first 1,800
    characters count; citation brackets like '[2023]' are skipped. Translations without a headnote are
    trimmed to start at paragraph 1. Otherwise a fixed 300-character header is used.
    """
    for m in _BRACKET.finditer(text[:1800]):
        inner = m.group(1)
        if m.start() < 40 or re.fullmatch(r"[\d\s]+", inner) or not _JUDGE.search(inner):
            continue
        header, body = text[:m.end()].strip(), text[m.end():].strip()
        if _JUDGMENT_WORD.search(body[:400]):          # body starts with case-number boilerplate
            body = _skip_to_first_paragraph(body)
        return header, body
    body = _skip_to_first_paragraph(text)
    if body is not text:
        return text[:len(text) - len(body)].strip(), body
    return text[:300].strip(), text[300:].strip()


def script_share(text, lang):
    """Share of letters that are in the language's expected Unicode block (detects garbled PDFs)."""
    letters = [ch for ch in text[:3000] if ch.isalpha() or 0x0900 <= ord(ch) <= 0x0DFF or 0x0600 <= ord(ch) <= 0x06FF]
    if not letters:
        return 0.0
    if lang == "en":
        return sum(ch.isascii() for ch in letters) / len(letters)
    lo, hi = SCRIPT_RANGE.get(lang, (0, 0x10FFFF))
    return sum(lo <= ord(ch) <= hi for ch in letters) / len(letters)


def summary_chunk(body, max_chars):
    s = body[:max_chars]
    cut = max(s.rfind("।"), s.rfind(". "), s.rfind("|"), s.rfind("॥"))
    return s[:cut + 1].strip() if cut > max_chars * 0.6 else s.strip()


def parse_all():
    rows = []
    pdfs = sorted(RAW.glob("*.pdf"))
    for p in tqdm(pdfs, desc="extracting"):
        stem = p.stem
        if "_" not in stem:
            continue
        doc_id, code = stem.rsplit("_", 1)
        lang = FILE_LANG.get(code, code.lower())
        try:
            raw = pdf_text(p)
        except Exception as e:  # corrupt file
            print("skip", stem, e)
            continue
        if len(raw) < 800:      # scanned image or empty -> no OCR in this build
            continue
        text = clean(raw)
        header, body = split_header(text)
        share = script_share(body, lang)
        folder = "english" if code == "EN" else "regional"
        rows.append(dict(uid=stem, doc_id=doc_id, year=int(doc_id[:4]), lang=lang, header=header,
                         body=body, n_chars=len(body), script_share=round(share, 3),
                         pdf_url=f"{BUCKET}/data/pdf/year={doc_id[:4]}/{folder}/{stem}.pdf"))
    df = pd.DataFrame(rows)
    df["script_ok"] = df.script_share >= 0.6
    bad = df[~df.script_ok]
    if len(bad):
        print(f"dropping {len(bad)} docs with garbled script:", bad.lang.value_counts().to_dict())
    df = df[df.script_ok].reset_index(drop=True)
    df.to_parquet(RAW_PARQUET)
    return df


def attach_metadata(df):
    metas = []
    for f in RAW.glob("metadata_*.parquet"):
        m = pd.read_parquet(f)
        metas.append(m[["path", "title", "petitioner", "respondent", "citation", "case_id",
                        "decision_date", "disposal_nature", "judge", "available_languages"]])
    if not metas:
        return df
    meta = pd.concat(metas).drop_duplicates("path").rename(columns={"path": "doc_id"})
    meta = meta.astype("object").where(meta.notna(), None)
    return df.merge(meta, on="doc_id", how="left")


def make_summaries(df):
    cpt = dict(DEFAULT_CHARS_PER_TOKEN)
    if CPT_JSON.exists():
        cpt.update(json.loads(CPT_JSON.read_text()))
    df["max_chars"] = df.lang.map(lambda l: int(TARGET_TOKENS * cpt.get(l, 3.0) * 0.95))
    df["summary"] = [summary_chunk(b, m) for b, m in zip(df.body, df.max_chars)]
    df["sections"] = [sections(h + " " + s) for h, s in zip(df.header, df.summary)]
    df["acts"] = [acts(h + " " + s) for h, s in zip(df.header, df.summary)]
    twins = df[df.lang == "en"].set_index("doc_id").uid.to_dict()
    df["english_uid"] = [twins.get(d) if l != "en" else None for d, l in zip(df.doc_id, df.lang)]
    return df


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--summaries", action="store_true", help="only recompute summaries")
    a = ap.parse_args()
    df = pd.read_parquet(RAW_PARQUET) if a.summaries and RAW_PARQUET.exists() else parse_all()
    df = make_summaries(attach_metadata(df))
    df["source"], df["court"] = "Supreme Court", "Supreme Court of India"
    hldc = PROCESSED / "hldc.parquet"            # keep previously ingested district-court orders
    if hldc.exists():
        df = pd.concat([df, pd.read_parquet(hldc)], ignore_index=True)
    df.to_parquet(DOCS_PARQUET)
    print(df.lang.value_counts().to_string())
    est_tokens = int((df.summary.str.len() / df.lang.map(lambda l: DEFAULT_CHARS_PER_TOKEN.get(l, 3.0))).sum())
    print(f"{len(df)} docs | estimated index cost ≈ {est_tokens:,} tokens ≈ {est_tokens * 0.1 / 1000:.1f} credits")


if __name__ == "__main__":
    main()
