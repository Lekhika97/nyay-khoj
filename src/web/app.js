/* Nyay Khoj — search and find-similar pages. Talks only to our own /api; the API key never reaches the browser. */
(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const page = document.body.dataset.page;

  async function api(path, opts) {
    const r = await fetch(path, opts);
    let body = null;
    try { body = await r.json(); } catch (_) { /* not JSON */ }
    if (!r.ok) { const e = new Error((body && body.detail) || r.statusText); e.status = r.status; throw e; }
    return body;
  }

  // ------------------------------------------------------------------ shared rendering
  const langLabel = (r) => r.lang === "en" ? "English" : `${r.lang_native} · ${r.lang_name}`;
  const langTag = (r) => `<span class="lang-tag" lang="${esc(r.lang)}">${esc(langLabel(r))}</span>`;
  const MATCH_TITLE = { Strong: "Mentions every topic of your search and closely matches its meaning",
    Good: "Mentions the main topic of your search", Related: "Related in meaning, but does not mention your main topic",
    Weak: "Loosely related" };
  const match = (s) => s ? `<span class="match ${esc(s)}" title="${esc(MATCH_TITLE[s] || "")}"><i></i><i></i><i></i>${esc(s === "Related" ? "Related" : `${s} match`)}</span>` : "";

  function alsoLine(r) {
    const v = (r.also || []).filter((a) => a.lang !== "en" || !r.english_pdf_url);
    if (!v.length) return "";
    const links = v.map((a) => a.pdf_url
      ? `<a href="${esc(a.pdf_url)}" target="_blank" rel="noopener" lang="${esc(a.lang)}">${esc(a.lang === "en" ? "English" : a.lang_native)}</a>`
      : `<span lang="${esc(a.lang)}">${esc(a.lang === "en" ? "English" : a.lang_native)}</span>`).join(" · ");
    return `<div class="also-in">Also in ${links}</div>`;
  }

  function card(r, { strength = true, similar = true } = {}) {
    const district = r.source === "HLDC";
    const meta = [r.citation, r.date].filter(Boolean).map(esc).join(" · ");
    const tags = [...(r.sections || []).map((s) => `Section ${esc(s)}`), ...(r.acts || []).map(esc)].map((t) => `<span class="tag">${t}</span>`).join("");
    const acts = [];
    if (r.pdf_url) acts.push(`<a class="primary" href="${esc(r.pdf_url)}" target="_blank" rel="noopener">Read judgment</a>`);
    if (r.english_pdf_url) acts.push(`<a href="${esc(r.english_pdf_url)}" target="_blank" rel="noopener">English version</a>`);
    if (similar) acts.push(`<button type="button" data-similar="${esc(r.uid)}">Similar judgments</button>`);
    acts.push(`<button type="button" data-more>Expand</button>`);
    if (district) acts.push(`<span class="note">Original Hindi order · names masked</span>`);
    return `<article class="card">
      <div class="card-head"><div class="card-tags">${langTag(r)}<span class="court-tag">${esc(district ? r.court : "Supreme Court of India")}</span></div>${strength ? match(r.strength) : ""}</div>
      <h3>${esc(r.title)}</h3>
      <div class="meta">${meta}${r.outcome ? `${meta ? " · " : ""}<span class="outcome">${esc(r.outcome)}</span>` : ""}</div>
      ${alsoLine(r)}
      <p class="snippet" lang="${esc(r.lang)}">${esc(r.snippet)}</p>
      ${tags ? `<div class="tags">${tags}</div>` : ""}
      <div class="card-actions">${acts.join("")}</div>
    </article>`;
  }

  function summary(results, noun = "judgments") {
    const langs = [...new Set(results.map((r) => r.lang))];
    const names = langs.map((l) => langLabel(results.find((r) => r.lang === l)));
    return `<b>${results.length}</b> ${noun} in <b>${langs.length}</b> language${langs.length === 1 ? "" : "s"} <span class="muted">· ${esc(names.join(", "))}</span>`;
  }

  const skeleton = (n = 4) => Array.from({ length: n }, () =>
    `<div class="card skeleton"><div class="sk w25"></div><div class="sk w60"></div><div class="sk w90"></div><div class="sk w75"></div></div>`).join("");

  // drawer (both pages)
  async function openSimilar(uid) {
    const d = $("#drawer"); if (!d) return;
    d.hidden = false; document.body.style.overflow = "hidden";
    $("#drawer-body").innerHTML = skeleton(3);
    try {
      const s = await api(`/api/similar?${new URLSearchParams({ uid, k: 8, other: 1 })}`);
      $("#drawer-body").innerHTML = `<p class="label-sm">Selected</p>${card(s.base, { strength: false, similar: false })}
        <p class="label-sm">${s.results.length ? summary(s.results, "similar judgments") : "No similar judgments found"}</p>
        ${s.results.map((x) => card(x, { similar: false })).join("")}`;
    } catch (e) {
      $("#drawer-body").innerHTML = `<div class="empty"><h3>Could not load similar judgments</h3><p>${esc(e.message)}</p></div>`;
    }
  }
  const closeDrawer = () => { const d = $("#drawer"); if (d) { d.hidden = true; document.body.style.overflow = ""; } };

  document.addEventListener("click", (e) => {
    const s = e.target.closest("[data-similar]"); if (s) { openSimilar(s.dataset.similar); return; }
    const m = e.target.closest("[data-more]");
    if (m) { const c = m.closest(".card"); c.classList.toggle("open"); m.textContent = c.classList.contains("open") ? "Collapse" : "Expand"; return; }
    if (e.target.closest("[data-close]")) closeDrawer();
  });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") { closeDrawer(); closeDropdowns(); } });

  // ------------------------------------------------------------------ dropdown filters
  function closeDropdowns(except) { $$(".dd[open]").forEach((d) => { if (d !== except) d.open = false; }); }
  function placePanel(dd) {
    const s = dd.querySelector("summary").getBoundingClientRect(), p = dd.querySelector(".dd-panel");
    const w = Math.min(320, window.innerWidth - 24);
    p.style.top = `${s.bottom + 6}px`;
    p.style.left = `${Math.max(12, Math.min(s.left, window.innerWidth - w - 12))}px`;
  }

  // ================================================================== SEARCH PAGE
  if (page === "search") {
    const st = { health: null, q: "", langs: new Set(), courts: new Set(), acts: new Set(), y0: null, y1: null,
                 hinglish: true, compare: false, req: 0 };

    const setInputs = (q) => $$("[data-search] input").forEach((i) => { i.value = q; });

    function params() {
      const p = new URLSearchParams({ q: st.q, k: 12, hinglish: st.hinglish ? 1 : 0 });
      if (st.langs.size) p.set("langs", [...st.langs].join("|"));
      if (st.courts.size) p.set("courts", [...st.courts].join("|"));
      if (st.acts.size) p.set("acts", [...st.acts].join("|"));
      const [a, b] = st.health.years;
      if (st.y0 && st.y0 !== a) p.set("year_from", st.y0);
      if (st.y1 && st.y1 !== b) p.set("year_to", st.y1);
      return p;
    }

    function updateFilterChips() {
      const n = { langs: st.langs.size, courts: st.courts.size, acts: st.acts.size,
                  years: (st.y0 && st.y0 !== st.health.years[0]) || (st.y1 && st.y1 !== st.health.years[1]) ? 1 : 0,
                  options: (!st.hinglish ? 1 : 0) + (st.compare ? 1 : 0) };
      const labels = { langs: "Language", courts: "Court", acts: "Law", years: "Year", options: "Options" };
      $$(".dd").forEach((d) => {
        const k = d.dataset.dd, c = n[k] || 0;
        d.classList.toggle("active", c > 0);
        d.querySelector("summary").innerHTML = `${labels[k]}${c ? ` <span class="count">${c}</span>` : ""}`;
      });
      $("#clear-all").hidden = !(n.langs || n.courts || n.acts || n.years);
    }

    function showView(results) {
      $("#home").hidden = results; $("#results-view").hidden = !results;
    }

    async function search(q, push = true) {
      q = (q || "").trim(); if (!q) return;
      st.q = q; setInputs(q); showView(true); closeDropdowns();
      if (push) history.pushState({ q }, "", `/?q=${encodeURIComponent(q)}`);
      document.title = `${q} — Nyay Khoj`;
      const id = ++st.req;
      $("#notice").hidden = true; $("#also").hidden = true;
      $("#summary").innerHTML = `<span class="muted">Searching…</span>`;
      $("#results").innerHTML = skeleton();
      $$("[data-search] button").forEach((b) => { b.disabled = true; });
      try {
        const calls = [api(`/api/search?${params()}`)];
        if (st.compare) calls.push(api(`/api/compare?${new URLSearchParams({ q, k: 12 })}`));
        const [res, kw] = await Promise.all(calls);
        if (id !== st.req) return;
        render(res, kw);
      } catch (e) {
        if (id !== st.req) return;
        $("#summary").innerHTML = "";
        const msg = e.message === "offline_not_cached"
          ? ["This search isn’t available offline", "Live search is closed right now. Try one of the example searches on the home page — they still work."]
          : e.status === 429 ? ["Too many searches", "Please wait a minute and try again."]
          : ["Something went wrong", e.message];
        $("#results").innerHTML = `<div class="empty"><h3>${esc(msg[0])}</h3><p>${esc(msg[1])}</p></div>`;
      } finally {
        if (id === st.req) $$("[data-search] button").forEach((b) => { b.disabled = false; });
      }
    }

    function render(res, kw) {
      const r = res.results;
      if (!r.length) {
        $("#summary").innerHTML = "";
        $("#results").innerHTML = `<div class="empty"><h3>No judgments match these filters</h3><p>Remove a filter and try again.</p></div>`;
        return;
      }
      $("#summary").innerHTML = summary(r);
      topicNotice(res.topic);
      if (res.expanded) { $("#also").textContent = `Also searched as: ${res.expanded.split(" | ").slice(1).join(" · ")}`; $("#also").hidden = false; }
      if (kw) {
        const row = (x) => `<div class="row">${langTag(x)}<span class="t" title="${esc(x.title)}">${esc(x.title)}</span></div>`;
        $("#results").innerHTML = `<div class="compare">
          <div class="compare-col"><h3>Nyay Khoj</h3><p class="sub">Matches meaning, in every language</p>${r.map(row).join("")}</div>
          <div class="compare-col"><h3>Word-match search</h3><p class="sub">Matches exact words only</p>
            ${kw.results.length ? kw.results.map(row).join("") : `<p class="muted" style="margin:10px 0 0">No judgment contains these exact words.</p>`}</div></div>`;
      } else {
        $("#results").innerHTML = r.map((x) => card(x)).join("");
      }
    }

    // Honest notice when the collection has nothing (or nothing close) on part of the query.
    function topicNotice(t) {
      const n = $("#notice");
      if (!t || !t.concepts || !t.concepts.length) return;
      const q = (xs) => xs.map((x) => `“${esc(x)}”`).join(", ");
      let html = "";
      if (t.missing && t.missing.length) {
        html = `<b>No judgment in the current collection mentions ${q(t.missing)}.</b> The closest related judgments are shown below.`;
      } else if (t.close_match === false) {
        const detail = t.main_topic ? ` None of them is about ${q([t.main_topic])}.` : "";
        html = `<b>No close match in the current collection.</b> The judgments below are related in meaning only.${detail}`;
      } else if (t.absent_in_results && t.absent_in_results.length) {
        html = `<b>No judgment matches every part of your search.</b> None of the results below mention ${q(t.absent_in_results)}.`;
      } else if (!t.full_match && t.concepts.length > 1) {
        html = `<b>No judgment matches every part of your search.</b> The results below match most of it.`;
      }
      if (html) { n.className = "notice info"; n.innerHTML = html; n.hidden = false; }
    }

    function buildFilters() {
      const h = st.health;
      $("#p-langs").innerHTML = h.languages.map((l) => `<label class="opt"><input type="checkbox" data-f="langs" value="${esc(l.code)}">
        <span lang="${esc(l.code)}">${esc(l.code === "en" ? "English" : `${l.native} · ${l.name}`)}</span><span class="n">${l.count}</span></label>`).join("");
      if (h.courts.length > 1) {
        $("#p-courts").innerHTML = h.courts.map((c) => `<label class="opt"><input type="checkbox" data-f="courts" value="${esc(c.name)}">
          <span>${esc(c.name)}</span><span class="n">${c.count}</span></label>`).join("");
      } else { $("#dd-courts").hidden = true; }
      $("#p-acts").innerHTML = h.acts.map((a) => `<label class="opt"><input type="checkbox" data-f="acts" value="${esc(a)}"><span>${esc(a)}</span></label>`).join("");
      const [a, b] = h.years;
      const opts = (sel) => Array.from({ length: b - a + 1 }, (_, i) => a + i).map((y) => `<option ${y === sel ? "selected" : ""}>${y}</option>`).join("");
      $("#p-years").innerHTML = `<div class="year-row"><select id="y0" aria-label="From">${opts(a)}</select><span>to</span><select id="y1" aria-label="To">${opts(b)}</select></div>
        <p class="opt-note">Applies to Supreme Court judgments. District-court orders are always included.</p>`;
      st.y0 = a; st.y1 = b;
      updateFilterChips();
    }

    function buildHome() {
      const h = st.health;
      const items = h.live ? h.examples : h.prepared.slice(0, 12).map((q) => ({ label: "", query: q }));
      $("#try").innerHTML = `<span class="try-label">${h.live ? "Try an example" : "Offline mode — try a prepared search"}</span>` +
        items.map((e) => `<button type="button" class="chip" data-q="${esc(e.query)}">${e.label ? `<small>${esc(e.label)}</small>` : ""}${esc(e.query)}</button>`).join("");
      const sc = h.courts.find((c) => c.name === "Supreme Court"), dc = h.courts.find((c) => c.name !== "Supreme Court");
      $("#stats").innerHTML = `<div><b>${h.stats.judgments.toLocaleString("en-IN")}</b>judgments &amp; orders</div>
        <div><b>${h.stats.languages}</b>languages</div>
        ${sc ? `<div><b>${sc.count.toLocaleString("en-IN")}</b>Supreme Court documents</div>` : ""}
        ${dc ? `<div><b>${dc.count.toLocaleString("en-IN")}</b>district-court orders</div>` : ""}`;
      $("#scripts").innerHTML = h.languages.map((l) => `<span class="script" lang="${esc(l.code)}">${esc(l.code === "en" ? "English" : l.native)}<small>${esc(l.code === "en" ? "" : l.name)} · ${l.count}</small></span>`).join("");
    }

    // events
    $$("[data-search]").forEach((f) => f.addEventListener("submit", (e) => { e.preventDefault(); search(new FormData(f).get("q")); }));
    $("#try").addEventListener("click", (e) => { const b = e.target.closest("[data-q]"); if (b) search(b.dataset.q); });
    $$(".dd").forEach((d) => d.addEventListener("toggle", () => { if (d.open) { closeDropdowns(d); placePanel(d); } }));
    document.addEventListener("click", (e) => { if (!e.target.closest(".dd")) closeDropdowns(); });
    let lastW = window.innerWidth;   // iOS fires "resize" when the address bar hides while scrolling: ignore height-only changes
    window.addEventListener("resize", () => { if (window.innerWidth !== lastW) { lastW = window.innerWidth; closeDropdowns(); } });
    $("#filterbar").addEventListener("scroll", () => closeDropdowns(), { passive: true });
    let t;
    const rerun = () => { updateFilterChips(); clearTimeout(t); t = setTimeout(() => search(st.q, false), 250); };
    $("#filterbar").addEventListener("change", (e) => {
      const el = e.target;
      if (el.dataset.f) el.checked ? st[el.dataset.f].add(el.value) : st[el.dataset.f].delete(el.value);
      if (el.id === "y0") st.y0 = +el.value;
      if (el.id === "y1") st.y1 = +el.value;
      if (el.id === "opt-hinglish") st.hinglish = el.checked;
      if (el.id === "opt-compare") st.compare = el.checked;
      rerun();
    });
    $("#clear-all").addEventListener("click", () => {
      ["langs", "courts", "acts"].forEach((k) => st[k].clear());
      $$("#filterbar input[data-f]").forEach((i) => { i.checked = false; });
      [st.y0, st.y1] = st.health.years; $("#y0").value = st.y0; $("#y1").value = st.y1;
      rerun();
    });
    window.addEventListener("popstate", () => {
      const q = new URLSearchParams(location.search).get("q");
      if (q) search(q, false); else { showView(false); setInputs(""); document.title = "Nyay Khoj — search Indian court judgments in any language"; }
    });

    window.SITE_HEALTH.then((h) => {
      if (!h) { $("#try").innerHTML = `<p class="notice error">The search service is not reachable right now. Please try again shortly.</p>`; return; }
      st.health = h; buildHome(); buildFilters();
      const q = new URLSearchParams(location.search).get("q");
      if (q) search(q, false); else showView(false);
    });
  }

  // ================================================================== FIND SIMILAR PAGE
  if (page === "similar") {
    let catalog = null;
    const loadCatalog = async () => (catalog ||= await api("/api/catalog"));

    async function showFor(uid) {
      const other = $("#sim-other").checked ? 1 : 0;
      $("#sim-base").innerHTML = skeleton(1); $("#sim-results").innerHTML = ""; $("#sim-summary").innerHTML = "";
      try {
        const d = await api(`/api/similar?${new URLSearchParams({ uid, k: 10, other })}`);
        $("#sim-base").innerHTML = `<p class="label-sm" style="margin-bottom:8px">Selected judgment</p>${card(d.base, { strength: false, similar: false })}<div style="height:18px"></div>`;
        $("#sim-base").dataset.uid = uid;
        $("#sim-summary").innerHTML = d.results.length ? summary(d.results, "similar judgments") : "No similar judgments found.";
        $("#sim-results").innerHTML = d.results.map((x) => card(x)).join("");
        history.replaceState(null, "", `/similar?uid=${encodeURIComponent(uid)}`);
      } catch (e) { $("#sim-base").innerHTML = `<div class="empty"><h3>Could not load this judgment</h3><p>${esc(e.message)}</p></div>`; }
    }

    $$(".tabs-inline button").forEach((b) => b.addEventListener("click", () => {
      $$(".tabs-inline button").forEach((x) => { x.classList.toggle("on", x === b); x.setAttribute("aria-selected", x === b); });
      $("#mode-pick").hidden = b.dataset.mode !== "pick"; $("#mode-paste").hidden = b.dataset.mode !== "paste";
    }));
    $("#pick").addEventListener("input", async () => {
      const term = $("#pick").value.trim().toLowerCase(), list = $("#pick-list");
      if (term.length < 2) { list.hidden = true; return; }
      const hits = (await loadCatalog()).filter((c) => c.title.toLowerCase().includes(term)).slice(0, 30);
      list.innerHTML = hits.length ? hits.map((c) => `<li role="option" data-uid="${esc(c.uid)}"><span class="lang-tag">${esc(c.lang_name)}</span><span>${esc(c.title)}</span></li>`).join("")
        : `<li class="muted">No judgment matches “${esc(term)}”</li>`;
      list.hidden = false;
    });
    $("#pick-list").addEventListener("click", (e) => {
      const li = e.target.closest("[data-uid]"); if (!li) return;
      $("#pick").value = li.lastElementChild.textContent; $("#pick-list").hidden = true; showFor(li.dataset.uid);
    });
    document.addEventListener("click", (e) => { if (!e.target.closest("#mode-pick")) $("#pick-list").hidden = true; });
    $("#sim-other").addEventListener("change", () => { const u = $("#sim-base").dataset.uid; if (u) showFor(u); });
    $("#paste-go").addEventListener("click", async () => {
      const text = $("#paste").value.trim();
      if (text.length < 20) { $("#sim-summary").textContent = "Paste at least one full sentence."; return; }
      $("#sim-base").innerHTML = ""; $("#sim-results").innerHTML = skeleton(3); $("#sim-summary").innerHTML = "";
      try {
        const d = await api("/api/similar_text", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text, k: 10 }) });
        $("#sim-summary").innerHTML = summary(d.results, "similar judgments");
        $("#sim-results").innerHTML = d.results.map((x) => card(x)).join("");
      } catch (e) {
        const off = e.message === "offline_not_cached";
        $("#sim-results").innerHTML = `<div class="empty"><h3>${off ? "Pasting text needs live search" : "Something went wrong"}</h3><p>${off ? "Choose a judgment instead — that works offline." : esc(e.message)}</p></div>`;
      }
    });
    const uid = new URLSearchParams(location.search).get("uid");
    if (uid) showFor(uid);
  }
})();
