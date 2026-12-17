"""Regenerate docs/DEMO_QUERIES.md from the current search, using only cached query vectors (no credits).

Usage: python -m src.evaluation.demo_report
"""
import csv
import re

from src import param_client
from src.config import EVAL_DIR, ROOT
from src.examples import EXAMPLES, EXTRA_DEMO_QUERIES
from src.search import Index
from src.terms import HINGLISH_MARKERS, words

LANG_NAME = {"en": "English", "hi": "Hindi", "mr": "Marathi", "ta": "Tamil", "te": "Telugu", "gu": "Gujarati",
             "pa": "Punjabi", "ml": "Malayalam", "bn": "Bengali", "or": "Odia", "kn": "Kannada"}
MARATHI = {"कलम", "भूसंपादन", "आणि", "चा", "ची", "चे", "कालबाह्य", "नैसर्गिक", "न्यायाचे", "जामीन", "प्रकरणे", "हक्क"}


def query_lang(q):
    if re.search(r"[஀-௿]", q):
        return "Tamil"
    if re.search(r"[ఀ-౿]", q):
        return "Telugu"
    if re.search(r"[ऀ-ॿ]", q):
        return "Marathi" if MARATHI & set(words(q)) else "Hindi"
    return "Hinglish" if HINGLISH_MARKERS & set(words(q)) else "English"


def offline(_batch):
    raise param_client.ApiUnavailable("demo report uses cached vectors only")


def row(idx, q):
    res, info = idx.search(q, k=10)
    t = info["topic"]
    top5 = list(res.strength[:5])
    langs = ", ".join(dict.fromkeys(LANG_NAME.get(l, l) for l in res.lang))
    district = int((res.source == "HLDC").sum())
    if t.get("missing"):
        notice = "No judgment mentions " + ", ".join(t["missing"])
    elif t.get("close_match") is False:
        notice = "No close match"
    elif t.get("absent_in_results") or (not t.get("full_match", True) and len(t.get("concepts", [])) > 1):
        notice = "Partial match"
    else:
        notice = ""
    return top5, langs, district, notice


def main():
    param_client.set_backend(offline)
    idx = Index()
    star = {q for _, q in EXAMPLES}
    queries = [q for _, q in EXAMPLES] + EXTRA_DEMO_QUERIES
    with open(EVAL_DIR / "topic_queries.csv") as f:
        queries += [r["query"] for r in csv.DictReader(f)]
    with open(EVAL_DIR / "trap_queries.csv") as f:
        traps = [r["query"] for r in csv.DictReader(f)]
    queries = [q for q in dict.fromkeys(x.strip() for x in queries) if q not in traps]
    groups = {}
    for q in queries:
        groups.setdefault(query_lang(q), []).append(q)
    out = ["# Demo queries", "",
           f"All {len(queries) + len(traps)} queries below are pre-computed, so they work instantly and also in offline mode. "
           "Results come from the current search (meaning + topic check) on the full index (2,622 documents, shown as "
           "1,414 judgments). ★ marks the 12 example pills shown in the app. Regenerate with `python -m src.evaluation.demo_report`.",
           "", "**Columns:**",
           "- **Top 5 labels:** S = Strong, G = Good, R = Related, for results 1–5.",
           "- **Languages in top 10:** languages of the top 10 judgments (each judgment shown once, in its best-matching language).",
           "- **District orders:** how many of the top 10 are HLDC district court orders.",
           "- **Notice:** the message shown above the results, if any.", ""]
    for lang in ["English", "Hindi", "Hinglish", "Tamil", "Telugu", "Marathi"]:
        qs = groups.get(lang, [])
        if not qs:
            continue
        out += [f"## {lang} ({len(qs)})", "", "| Query | Top 5 labels | Languages in top 10 | District orders | Notice |",
                "|---|---|---|---|---|"]
        for q in qs:
            top5, langs, district, notice = row(idx, q)
            mark = " ★" if q in star else ""
            out.append(f"| {q}{mark} | {''.join(s[0] for s in top5)} | {langs} | {district or ''} | {notice} |")
        out.append("")
    out += ["## Topics the collection doesn't cover (honesty demo)", "",
            "These must show a notice and no Strong label (all pass; see `make traps`).", "",
            "| Query | Top 5 labels | Notice |", "|---|---|---|"]
    for q in traps:
        top5, _, _, notice = row(idx, q)
        out.append(f"| {q} | {''.join(s[0] for s in top5)} | {notice} |")
    out += ["", "## Suggested 4-minute demo", "",
            "| Step | Query | What to show |", "|---|---|---|",
            "| 1. Hindi → many languages | `भूमि अधिग्रहण में मुआवज़े का विवाद` | Strong matches in Hindi, English, Tamil, Marathi…; one card per judgment with \"Also in\" links |",
            "| 2. Hinglish | `zameen adhigrahan ka muavza` | the same judgments from romanised Hindi |",
            "| 3. Tamil | `நில கையகப்படுத்தல் இழப்பீடு` | Tamil query, judgments in other languages |",
            "| 4. District court orders | `दहेज से जुड़े मामलों में जमानत` | Supreme Court rulings and original Hindi district bail orders together |",
            "| 5. English → Hindi orders | `bail application in a theft case` | English query finds Hindi district-court theft bail orders |",
            "| 6. Honesty | `cryptocurrency fraud` or `विमान दुर्घटना में मृत्यु का मुआवज़ा` | the notice says the collection has no close match; nothing is labelled Strong |",
            "| 7. Compare | rerun step 2 with *Options → Compare with word-match search* | exact-word search finds little or nothing in other languages |",
            "| 8. Find similar | *Similar judgments* under any result | the same legal issue in other languages, no model call |", ""]
    (ROOT / "docs" / "DEMO_QUERIES.md").write_text("\n".join(out))
    print(f"wrote docs/DEMO_QUERIES.md ({len(queries)} queries + {len(traps)} trap queries)")


if __name__ == "__main__":
    main()
