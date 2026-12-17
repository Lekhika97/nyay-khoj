"""Write evaluation/queries_and_outputs.md: every test query, what Nyay Khoj returned, and how often it was right.

For each of the 35 topic queries: Nyay Khoj's top 5 (one row per judgment, with the label the product
showed and the human label) and word-match (BM25)'s top 3 for comparison. Then the 8 trap queries (topics
the collection lacks) with the notice the page showed. Uses cached query vectors only (no credits).
Usage: python -m src.evaluation.queries_outputs
"""
import csv

import pandas as pd

from src import param_client
from src.config import EVAL_DIR, EVAL_RESULTS
from src.evaluation.eval_topic import load_labels, unique_judgments
from src.search import Index, KeywordBaseline

LANG = {"en": "English", "hi": "Hindi", "mr": "Marathi", "ta": "Tamil", "te": "Telugu", "gu": "Gujarati",
        "pa": "Punjabi", "ml": "Malayalam", "bn": "Bengali", "or": "Odia", "kn": "Kannada", "hinglish": "Hinglish"}
HUMAN = {2: "✅ relevant", 1: "🟡 partly", 0: "❌ not relevant", None: "— not labelled"}


def offline(_batch):
    raise param_client.ApiUnavailable("uses cached vectors only")


def short(t, n=70):
    t = str(t or "").replace("|", "/").strip()
    return t if len(t) <= n else t[: n - 1] + "…"


def notice_text(t):
    if t.get("missing"):
        return "No judgment in the current collection mentions " + ", ".join(f"“{m}”" for m in t["missing"])
    if t.get("close_match") is False:
        return "No close match in the current collection"
    if t.get("absent_in_results") or (not t.get("full_match", True) and len(t.get("concepts", [])) > 1):
        return "No judgment matches every part of the search"
    return ""


def main():
    param_client.set_backend(offline)
    idx = Index()
    kw = KeywordBaseline(idx.meta)
    m = idx.meta
    doc_of = dict(zip(m.uid, m.doc_id))
    first = m.drop_duplicates("doc_id").set_index("doc_id")
    _, labels = load_labels(doc_of)
    q = pd.read_csv(EVAL_DIR / "topic_queries.csv")
    overall = pd.read_csv(EVAL_RESULTS / "topic_overall.csv").set_index("system")
    v2 = overall.loc["Nyay Khoj v2 (topic check)"]
    bm = overall.loc["Keyword (BM25)"]
    out = ["# Test queries and what Nyay Khoj returned", "",
           "Every query below was run on the full collection (2,622 documents = 1,414 judgments). For each, the table shows "
           "Nyay Khoj's top 5 judgments, the match label the product displayed, and the **human label** a team member gave "
           "(✅ relevant · 🟡 partly relevant · ❌ not relevant). Word-match (BM25) search's top 3 is shown for comparison. "
           "Regenerate with `make outputs` (no credits).", "",
           "## How often it was right", "",
           "| System | P@3 | P@5 | Relevant results in another language (top 5) |", "|---|---|---|---|",
           f"| **Nyay Khoj** | **{v2.P3:.2f}** | **{v2.P5:.2f}** | **{v2.cross_lang_relevant_top5:.2f}** |",
           f"| Word-match (BM25) | {bm.P3:.2f} | {bm.P5:.2f} | {bm.cross_lang_relevant_top5:.2f} |", "",
           f"When Nyay Khoj labelled a result **Strong**, it was relevant **{int(v2.strong_relevant * 100 + 0.5)}%** of the time "
           f"({int(v2.strong_labels)} Strong labels). Full method and caveats: [README.md](README.md).", ""]
    for r in q.itertuples():
        res, info = idx.search(r.query, k=5)
        out += [f"## {r.qid} · {LANG.get(r.lang, r.lang)} · {r.query}", ""]
        note = notice_text(info["topic"])
        if note:
            out += [f"> Notice shown: *{note}*", ""]
        out += ["| # | Judgment | Language | Court | Label shown | Human label |", "|---|---|---|---|---|---|"]
        rel = 0
        for i, x in enumerate(res.itertuples(), 1):
            hl = labels.get((r.qid, x.doc_id))
            rel += hl is not None and hl >= 1
            court = "District court (UP)" if x.source == "HLDC" else "Supreme Court"
            out.append(f"| {i} | {short(x.title)} | {LANG.get(x.lang, x.lang)} | {court} | {x.strength} | {HUMAN[hl]} |")
        kres = unique_judgments(kw.search(r.query, k=20), doc_of, 3)
        krel = sum(1 for d, *_ in kres if (labels.get((r.qid, d)) or 0) >= 1)
        out += ["", f"Nyay Khoj: **{rel} of 5** relevant. Word-match top 3: **{krel} of 3** relevant — "
                + "; ".join(f"{short(first.loc[d].title, 45)} ({LANG.get(lang, lang)}, {HUMAN[labels.get((r.qid, d))]})"
                            for d, lang, _, _ in kres) + ".", ""]
    out += ["## Topics the collection does not cover (trap queries)", "",
            "A trustworthy search must not pass off the nearest document as a match. Each query passes if no result is "
            "labelled Strong and the page shows a notice.", "",
            "| Query | Language | Labels shown (top 5) | Notice shown | Passed |", "|---|---|---|---|---|"]
    with open(EVAL_DIR / "trap_queries.csv") as f:
        for t in csv.DictReader(f):
            res, info = idx.search(t["query"], k=5)
            note = notice_text(info["topic"])
            ok = note and not (res.strength == "Strong").any()
            out.append(f"| {t['query']} | {LANG.get(t['lang'], t['lang'])} | {' · '.join(res.strength)} | {note or '—'} | {'✅' if ok else '❌'} |")
    (EVAL_DIR / "queries_and_outputs.md").write_text("\n".join(out) + "\n")
    print(f"wrote {EVAL_DIR / 'queries_and_outputs.md'} ({len(q)} queries + traps)")


if __name__ == "__main__":
    main()
