"""Nyay Khoj — search Indian court judgments in any language.

Run:  streamlit run src/app/streamlit_app.py
Documentation for judges and developers lives in README.md and docs/ (kept out of the product UI).
"""
import html
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from src.config import INDEX, LANG_NAME, LANG_NATIVE  # noqa: E402
from src.examples import EXAMPLES  # noqa: E402
from src.param_client import ApiUnavailable, BudgetExceeded, api_alive  # noqa: E402
from src.search import Index, KeywordBaseline  # noqa: E402

st.set_page_config(page_title="Nyay Khoj · न्याय खोज", page_icon="⚖️", layout="wide")
st.markdown(f"<style>{(ROOT / 'src' / 'app' / 'style.css').read_text()}</style>", unsafe_allow_html=True)

LANG_COLOR = {
    "en": "#3d5a80", "hi": "#c0503a", "ta": "#7a3b8f", "te": "#23897a", "mr": "#c98a2b", "gu": "#5b8a3c",
    "ml": "#1f6f7a", "pa": "#a25f74", "bn": "#83506f", "or": "#56656e", "kn": "#8d5f3a", "ur": "#3f6b3a",
    "ne": "#6b5b95", "as": "#88693d", "kok": "#4f7c6b", "sa": "#7a6a53",
}


# ---------------------------------------------------------------- data
@st.cache_resource(show_spinner="Loading judgments…")
def load_index():
    return Index()


@st.cache_resource
def load_keyword(_idx):
    return KeywordBaseline(_idx.meta)


@st.cache_data(ttl=300, show_spinner=False)
def live_api():
    return api_alive()


if not (INDEX / "vectors.npy").exists():
    st.error("No index found. Build it first — see docs/USER_MANUAL.md.")
    st.stop()

idx = load_index()
stats = idx.stats()
LIVE = live_api()


# ---------------------------------------------------------------- helpers
def esc(x):
    return html.escape(str(x)) if x is not None and str(x) not in ("nan", "None", "") else ""


def lang_badge(code, small=False):
    name = LANG_NATIVE.get(code, code)
    label = name if code == "en" else f"{name} · {LANG_NAME.get(code, code)}"
    return f'<span class="nk-lang{" small" if small else ""}" style="--c:{LANG_COLOR.get(code, "#555")}">{esc(label)}</span>'


def strength(score, label):
    pct = max(6, min(100, int((score - 0.40) / 0.40 * 100)))
    return (f'<span class="nk-strength {label}"><b>{label} match</b>'
            f'<span class="nk-bar"><i style="width:{pct}%"></i></span></span>')


def card(r, show_strength=True):
    title = esc(r.get("title")) or esc(r.uid)
    meta = " · ".join(x for x in [esc(r.get("court")), esc(r.get("citation")), esc(r.get("decision_date")),
                                  esc(r.get("disposal_nature"))] if x)
    chips = [f"Section {esc(s)}" for s in list(r.sections)[:4]] + [esc(a) for a in list(r.acts)[:3]]
    chip_html = "".join(f'<span class="nk-chip">{c}</span>' for c in chips)
    links = []
    if esc(r.get("pdf_url")):
        links.append(f'<a href="{esc(r.pdf_url)}" target="_blank">Read the judgment ↗</a>')
    if r.lang != "en" and r.get("source") != "HLDC":
        t = idx.twin(r.uid, "en")
        if t is not None and esc(t.get("pdf_url")):
            links.append(f'<a href="{esc(t.pdf_url)}" target="_blank">English version ↗</a>')
    if r.get("source") == "HLDC":
        links.append('<span class="nk-meta">Original Hindi order from a district court</span>')
    right = strength(r.score, r.strength) if show_strength else ""
    return (f'<div class="nk-card" style="--c:{LANG_COLOR.get(r.lang, "#555")}">'
            f'<div class="nk-row">{lang_badge(r.lang)}{right}</div>'
            f'<div class="nk-ctitle">{title}</div><div class="nk-meta">{meta}</div>'
            f'<div class="nk-snippet" lang="{esc(r.lang)}">{esc(r.summary[:600])}</div>'
            f'<div class="nk-chips">{chip_html}</div><div class="nk-links">{"".join(links)}</div></div>')


def mini_row(r):
    title = esc(r.get("title")) or esc(r.uid)
    return (f'<div class="nk-mini">{lang_badge(r.lang, small=True)}<span class="t" title="{title}">{title}</span>'
            f'<span class="s">{esc(r.get("strength", ""))}</span></div>')


def found_line(res):
    langs = res.lang.value_counts()
    badges = "".join(lang_badge(l, small=True) for l in langs.index)
    return (f'<div class="nk-found"><b>{len(res)}</b> judgments in <b>{len(langs)}</b> '
            f'language{"s" if len(langs) != 1 else ""} {badges}</div>')


def fmt_lang(code):
    n = stats["by_lang"].get(code, 0)
    return f"English ({n})" if code == "en" else f"{LANG_NATIVE.get(code, code)} · {LANG_NAME.get(code, code)} ({n})"


# ---------------------------------------------------------------- hero
court_note = " and district courts of Uttar Pradesh" if len(stats["by_court"]) > 1 else ""
st.markdown(
    f'<div class="nk-hero"><div class="nk-eyebrow">Nyay Khoj · न्याय खोज</div>'
    f'<h1 class="nk-title">Search court judgments <em>in any language</em></h1>'
    f'<p class="nk-sub">Describe a legal issue in English, हिन्दी, Hinglish, தமிழ், తెలుగు or मराठी. '
    f'Nyay Khoj finds judgments by meaning, whatever language they were written in.</p>'
    f'<div class="nk-stats"><span class="nk-stat"><b>{stats["judgments"]:,}</b> judgments</span>'
    f'<span class="nk-stat"><b>{stats["languages"]}</b> languages</span>'
    f'<span class="nk-stat">Supreme Court of India{court_note}</span></div></div>',
    unsafe_allow_html=True)

if not LIVE:
    st.markdown('<div class="nk-banner"><b>Offline mode.</b> New searches need the live service. Earlier and '
                'prepared searches still work — pick one below or type it again.</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.markdown("### Filters")
    langs = st.multiselect("Language of judgment",
                           sorted(stats["by_lang"], key=lambda l: (l != "en", -stats["by_lang"][l])),
                           format_func=fmt_lang, placeholder="All languages")
    courts = st.multiselect("Court", list(stats["by_court"]), placeholder="All courts") \
        if len(stats["by_court"]) > 1 else []
    years = sorted(int(y) for y in idx.meta.year.unique())
    year_rng = st.slider("Year", years[0], years[-1], (years[0], years[-1])) if len(years) > 1 else None
    all_acts = sorted({a for lst in idx.meta.acts for a in lst})
    acts = st.multiselect("Law mentioned", all_acts, placeholder="Any law")
    k = st.slider("Number of results", 5, 30, 10)
    with st.expander("Search options"):
        use_hinglish = st.toggle("Understand Hinglish", value=True, key="hinglish",
                                 help="Helps with Hindi typed in English letters, e.g. 'zamanat', 'dahej'.")
        compare = st.toggle("Compare with word-match search", value=False, key="compare",
                            help="Shows side by side what a traditional exact-word search would return.")

filters = dict(langs=langs or None, courts=courts or None, acts=acts or None,
               years=year_rng if year_rng and year_rng != (years[0], years[-1]) else None)

tab_search, tab_similar = st.tabs(["Search", "Find similar judgments"])

# ---------------------------------------------------------------- search
with tab_search:
    if "q" not in st.session_state:
        st.session_state.q = EXAMPLES[0][1]
    prepared = sorted({q.split("||")[0] for q in idx.qcache})
    options = [f"{l} · {q}" for l, q in EXAMPLES] if LIVE else [f"{q}" for q in prepared[:24]]
    picked = st.pills("Examples", options, selection_mode="single", default=options[0] if options else None,
                      key="example_pick", label_visibility="collapsed")
    # Only a *change* of example pill replaces the query (first load keeps whatever is in the box)
    if "prev_pill" not in st.session_state:
        st.session_state.prev_pill = picked
    elif picked != st.session_state.prev_pill:
        st.session_state.prev_pill = picked
        if picked:
            st.session_state.q = picked.split(" · ", 1)[1] if LIVE and " · " in picked else picked
    query = st.text_input("Search", key="q", placeholder="Describe the legal issue in any language…",
                          label_visibility="collapsed")

    if query and query.strip():
        try:
            with st.spinner("Searching…"):
                res, info = idx.search(query, k=k, use_hinglish=use_hinglish, **filters)
        except ApiUnavailable:
            st.info("This search is not available offline. Choose one of the example searches above.")
            st.stop()
        except BudgetExceeded:
            st.error("The search service has reached its usage limit.")
            st.stop()
        if res.empty:
            st.info("No judgments match these filters.")
        elif compare:
            left, right = st.columns(2, gap="large")
            kw = load_keyword(idx).search(query, k=k)
            with left:
                st.markdown('<div class="nk-coltitle">Nyay Khoj · by meaning</div>' + found_line(res)
                            + "".join(mini_row(r) for _, r in res.iterrows()), unsafe_allow_html=True)
            with right:
                body = ('<div class="nk-found">No judgment contains these exact words.</div>' if kw.empty
                        else found_line(kw) + "".join(mini_row(r) for _, r in kw.iterrows()))
                st.markdown('<div class="nk-coltitle">Word-match search · exact words</div>' + body,
                            unsafe_allow_html=True)
        else:
            st.markdown(found_line(res), unsafe_allow_html=True)
            for i, r in res.iterrows():
                st.markdown(card(r), unsafe_allow_html=True)
                if i < 5:
                    with st.expander("Similar judgments in other languages"):
                        sim = idx.similar(r.uid, k=5, other_languages_only=True)
                        st.markdown("".join(mini_row(s) for _, s in sim.iterrows()) or "None found.",
                                    unsafe_allow_html=True)

# ---------------------------------------------------------------- find similar
with tab_similar:
    m = idx.meta
    labels = {u: f"{LANG_NAME.get(l, l)} · {str(t)[:90]}" for u, l, t in zip(m.uid, m.lang, m.title.fillna(m.uid))}
    c1, c2 = st.columns([3, 1])
    with c1:
        uid = st.selectbox("Choose a judgment", m.uid.tolist(), format_func=lambda u: labels[u])
    with c2:
        other_only = st.toggle("Other languages only", value=True)
    base = m.iloc[idx.uid_pos[uid]].copy()
    base["score"], base["strength"] = 1.0, "Strong"
    st.markdown(card(base, show_strength=False), unsafe_allow_html=True)
    sim = idx.similar(uid, k=10, other_languages_only=other_only,
                      **({k_: v for k_, v in filters.items() if k_ != "langs"} if other_only else filters))
    st.markdown('<div class="nk-coltitle" style="margin-top:1rem">Most similar judgments</div>' + found_line(sim),
                unsafe_allow_html=True)
    for _, r in sim.iterrows():
        st.markdown(card(r), unsafe_allow_html=True)
    if LIVE:
        with st.expander("Or paste text from any judgment"):
            pasted = st.text_area("Judgment text", height=140, label_visibility="collapsed",
                                  placeholder="Paste a paragraph from an order or judgment, in any language")
            if st.button("Find similar judgments", type="primary") and pasted.strip():
                for _, r in idx.similar_text(pasted, k=10, **filters).iterrows():
                    st.markdown(card(r), unsafe_allow_html=True)

hldc_note = "; Hindi district-court orders from the HLDC research corpus" if len(stats["by_court"]) > 1 else ""
st.markdown('<div class="nk-foot">Nyay Khoj is a research aid, not legal advice. Sources: Supreme Court of India '
            f'judgments and official translations{hldc_note}. '
            'Translations are for understanding — the English judgment is authoritative.</div>',
            unsafe_allow_html=True)
