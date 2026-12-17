# Nyay Khoj brand guide

## Name and promise
- **Name:** Nyay Khoj (न्याय खोज, "the search for justice"). Write "Nyay Khoj" in English text and "न्याय खोज" alongside it where space allows.
- **Tagline:** *Search court judgments in any language.*
- **One-line description:** Search Indian court judgments by meaning, across languages.

## Logo
**The mark:** a scales-of-justice symbol on a rounded square tile, meaning balance and fairness.
- **Tile:** Indigo 600 `#4F46E5`, corner radius 9/40 of the width, with a faint highlight on the top edge.
- **Post, beam and base:** white. **Pans and finial:** Amber 300 `#FCD34D`.
- **Same mark everywhere:** header, footer, favicon (`src/web/favicon.svg`) and app icon. It reads on navy and on white without changes.
- **Clear space:** at least a quarter of the tile's width on all sides. **Minimum size:** 16px.
- **Don't:** recolour the tile, make the pans white, add effects, or place the mark on busy images.

**The wordmark:** "Nyay Khoj" in Inter Bold (700), letter-spacing −0.02em. "न्याय खोज" sits beside it in Medium weight, in muted white on navy and Slate 400 on white.

## Colour
All colours come from the **Tailwind CSS default palette** (tailwindcss.com/docs/colors). It is an open palette used by thousands of products, and its shades are designed to meet contrast requirements.
- **Slate 900** frames the page (header, heroes, footer).
- **Indigo 600** marks every action.
- **Amber** appears only as fine detail.
- Content sits on white cards over warm **Stone** neutrals.

| Token | Tailwind | Hex | Use |
|---|---|---|---|
| Navy | slate-900 | `#0F172A` | header, home and page heroes, footer, primary text |
| Navy 2 | slate-800 | `#1E293B` | raised surfaces on navy |
| **Accent** | **indigo-600** | `#4F46E5` | primary buttons, links, "Strong match", active filters, logo tile (6.3:1 on white) |
| Accent hover | indigo-700 | `#4338CA` | hover on primary actions |
| Accent soft | indigo-50 | `#EEF2FF` | selected filters, focus rings, feature icon tiles |
| Accent light | indigo-300 | `#A5B4FC` | highlights on navy (headline phrase, hero badge, example labels) |
| Detail | amber-500 | `#F59E0B` | eyebrow rules, step circles, footer top rule |
| Detail light | amber-300 | `#FCD34D` | logo pans and finial |
| Detail text | amber-700 | `#B45309` | step numerals and labels on light backgrounds (AA) |
| Detail soft | amber-100 | `#FEF3C7` | law and section tags |
| Ink-2 | slate-600 | `#475569` | secondary text |
| Ink-3 | slate-400 | `#94A3B8` | tertiary text, icons, metadata |
| Line | stone-200 | `#E7E5E4` | borders |
| Paper | stone-100 | `#F5F5F4` | alternate sections, results background |
| White | — | `#FFFFFF` | cards, search box |

**Rules:**
- **Navy frames, indigo acts, amber decorates.** Never use amber for a button, a link or large text.
- **Never colour-code languages.** Language labels are neutral outlines with the language's own script.
- **Text contrast:** on white use Slate 900 or Slate 600. On navy use white at 100% or 74%; 52% only for metadata.
- **Offline status** uses amber text; it is the only other use of amber.

## Typography
- **Inter** for everything: 400 body, 500 UI, 600 headings and labels, 700 display.
- **Noto Sans** (Devanagari, Tamil, Telugu, Gujarati, Malayalam, Bengali, Gurmukhi, Kannada, Oriya) for Indian scripts, as automatic fallbacks.
- **Scale:**
  - display: 2–3.1rem, tight letter-spacing (−0.035em);
  - page title: 1.8–2.5rem;
  - section heading: 1.25–1.6rem;
  - body: 15px / 1.6;
  - metadata: 0.76–0.8rem.

## Components
- **Home hero:** Slate 900 with soft indigo and a hint of amber light at the edges and a faint grid; white headline with the key phrase in Indigo 300; the white search box floats on it.
- **Search box:** a large white field, 14px radius, soft shadow; indigo focus ring.
- **Filter bar:** pill-shaped dropdowns (Language, Court, Law, Year, Options). Active filters turn indigo and show a count.
- **Result card:** white, 12px radius, 1px Line border, navy title, with no colour bars. Layout from top to bottom:
  1. language tag, court, then the match strength on the right;
  2. title;
  3. metadata (citation, date, outcome);
  4. a three-line snippet;
  5. law and section tags;
  6. actions: **Read judgment**, **English version**, **Similar judgments**, **Expand**.
- **Match strength:** three dots plus a label. Strong uses Indigo, Good uses Ink-2, Related uses Ink-3. A soft-indigo notice above the results says when the collection has no close match.

## Voice
- **Plain, calm and precise.** Write the way a careful senior advocate explains something to a junior.
- **Describe what a control does:** "Read judgment", "Find similar judgments".
- **Be honest about limits:** say "research aid, not legal advice"; say translations are for understanding; label match strength.
- **Don't** use hype, exclamation marks, or "AI-powered" as a selling point. The product is the search, not the model.
