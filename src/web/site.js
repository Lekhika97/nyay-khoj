/* Shared site shell: brand, header, footer and the site configuration.
   Edit SITE below to add your real links — empty values are hidden everywhere. */
window.SITE = {
  name: "Nyay Khoj",
  nameHi: "न्याय खोज",
  tagline: "Search court judgments in any language.",
  github: "",        // e.g. "https://github.com/<you>/nyay-khoj"
  email: "",         // e.g. "team@example.com"
  linkedin: "",      // e.g. "https://www.linkedin.com/in/<you>"
  x: "",             // e.g. "https://x.com/<handle>"
  slides: "",        // e.g. Google Slides link
};

(() => {
  const S = window.SITE;
  const page = document.body.dataset.page || "";
  const esc = (v) => String(v ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // Scales-of-justice mark on an Indigo 600 tile; Amber 300 pans (see docs/BRAND.md)
  const logo = `<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true">
      <rect width="40" height="40" rx="9" fill="#4f46e5"/>
      <path d="M0 9a9 9 0 0 1 9-9h22a9 9 0 0 1 9 9v6H0z" fill="#fff" opacity=".07"/>
      <path d="M20 9v20M13 31h14M11 14h18" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
      <path d="M11 14l-4 8h8zM29 14l-4 8h8z" fill="none" stroke="#fcd34d" stroke-width="1.8" stroke-linejoin="round"/>
      <circle cx="20" cy="9" r="2" fill="#fcd34d"/>
    </svg>`;
  window.SITE_LOGO = logo;

  const nav = [["/", "Search", "search"], ["/similar", "Find similar", "similar"], ["/about", "About", "about"]];
  const header = document.getElementById("site-header");
  if (header) {
    header.className = "site-header";
    header.innerHTML = `<div class="container header-inner">
        <a class="brand" href="/" aria-label="${esc(S.name)} — home">${logo}
          <span class="wordmark">${esc(S.name)}<small lang="hi">${esc(S.nameHi)}</small></span></a>
        <nav class="main-nav" aria-label="Main">${nav.map(([href, label, key]) =>
          `<a href="${href}" class="${page === key ? "active" : ""}" ${page === key ? 'aria-current="page"' : ""}>${label}</a>`).join("")}</nav>
        <div class="header-right">
          <span id="status" class="status" hidden></span>
          ${S.github ? `<a class="btn btn-quiet" href="${esc(S.github)}" target="_blank" rel="noopener">GitHub</a>` : ""}
        </div>
      </div>`;
  }

  const socials = [
    ["GitHub", S.github], ["LinkedIn", S.linkedin], ["X", S.x], ["Email", S.email ? `mailto:${S.email}` : ""],
  ].filter(([, url]) => url);
  const footer = document.getElementById("site-footer");
  if (footer) {
    footer.className = "site-footer";
    footer.innerHTML = `<div class="container footer-grid">
        <div class="footer-brand">
          <a class="brand" href="/">${logo}<span class="wordmark">${esc(S.name)}<small lang="hi">${esc(S.nameHi)}</small></span></a>
          <p>${esc(S.tagline)} A research aid that finds Indian court judgments by meaning, across languages.</p>
          <p class="fine">Not legal advice. Translations are for understanding; the English judgment is authoritative.</p>
        </div>
        <div><h4>Product</h4><a href="/">Search</a><a href="/similar">Find similar</a><a href="/about">About</a></div>
        <div><h4>Information</h4><a href="/credits">Credits</a><a href="/terms">Terms of use</a><a href="/privacy">Privacy</a></div>
        <div><h4>Connect</h4><a href="/contact">Contact &amp; socials</a>${socials.map(([l, u]) =>
          `<a href="${esc(u)}" ${u.startsWith("mailto") ? "" : 'target="_blank" rel="noopener"'}>${l}</a>`).join("")}</div>
      </div>
      <div class="container footer-base">
        <span>© 2026 ${esc(S.name)} · Built for the BharatGen Param 2 Embeddathon, Techfest IIT Bombay</span>
        <span>Search powered by BharatGen Param 2 Embedding</span>
      </div>`;
  }

  // Live / offline indicator (shared by every page)
  window.SITE_HEALTH = fetch("/api/health").then((r) => r.ok ? r.json() : null).catch(() => null).then((h) => {
    const el = document.getElementById("status");
    if (el && h) {
      el.hidden = false;
      el.textContent = h.live ? "Live" : "Offline mode";
      el.className = `status ${h.live ? "live" : "offline"}`;
      el.title = h.live ? "Search service is live" : "Live search is closed; prepared searches still work";
    }
    return h;
  });
})();
