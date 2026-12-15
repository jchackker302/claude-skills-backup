---
name: jnc-brand
description: OFFICIAL LOCKED BRAND SYSTEM for Jayson N. Cadiz (Dubai, UAE). Auto-invoke for ANY Jayson-branded design work — portfolios, pitch decks, CVs, cover letters, social posts, decks, applications, Illustrator JSX builds, brand consistency checks. Hard-locked tokens: colors, fonts, grid, eyebrow row, footer row, accent rules, italic-conviction emphasis, section labels. Reference doc is JNC_BRAND_GUIDELINE.ai (8-page master) + PDF. Source JSX in this skill folder. NEVER deviate from locked tokens. NEVER substitute fonts or colors. Use this skill whenever generating Jayson's portfolio pages, pillar pages, application materials, or any visual asset that carries the JAYSON CADIZ wordmark.
triggers:
  - "/jnc-brand"
  - "jayson brand"
  - "jnc brand"
  - "portfolio brand"
  - "branding guideline"
  - "official branding"
  - "use my brand"
  - "match my brand"
  - "gawan mo ng portfolio"
  - "gawa ng pillar page"
  - "gawa ng cover ko"
  - "gawan mo ako ng cv"
  - "build portfolio page"
---

# JNC-BRAND — Official Brand System (LOCKED v1.0)

This is Jayson Cadiz's locked brand system. Hard tokens. No deviation. When this skill is invoked, every design decision MUST resolve to a value in this document.

**Master reference files:**
- AI master: `C:\Users\jayso\OneDrive\Documents\GitHub\JNC_BRAND_GUIDELINE.ai` (8 artboards, 1920×1080)
- PDF master: `C:\Users\jayso\OneDrive\Documents\GitHub\JNC_BRAND_GUIDELINE.pdf`
- Source JSX: `C:\Users\jayso\.claude\skills\jnc-brand\build_jnc_brand_guideline.jsx`

---

## MODULE 1 — COLOR TOKENS (HARD-LOCKED)

| Role | Token | Hex | RGB | Use |
|---|---|---|---|---|
| Primary background | `BG-DARK` | `#0A0A0C` | 10·10·12 | Every page background. No other background allowed. |
| Primary accent | `ACCENT` | `#FF4B1E` | 255·75·30 | Eyebrows, numbers, conviction phrases, rules, CTA panels. Never body. |
| Primary text | `TEXT-WHITE` | `#F8F8F8` | 248·248·248 | Default body on dark. |
| Pure white | `WHITE-PURE` | `#FFFFFF` | 255·255·255 | Pure white panels (rare — accent JNC mark on white). |
| Body dim | `GRAY-B4` | `#B4B4B9` | 180·180·185 | Eyebrow meta, footer "JAYSON CADIZ". |
| Body dimmer | `GRAY-BE` | `#BEBEC3` | 190·190·195 | Subheads, sub-lines. |
| Inline body | `GRAY-99` | `#999999` | 153·153·153 | Tile body text (pillars, deliverables). |
| Footer meta | `GRAY-82` | `#82828A` | 130·130·138 | Footer details, small labels, dimmest metadata. |
| Hairline | `BORDER-1` | `#303036` | 48·48·54 | Eyebrow / section / inter-row rules at 0.5pt. |
| Footer rule | `BORDER-2` | `#484850` | 72·72·80 | Footer separator rule at 0.5pt. |

**Rules:**
- BG-DARK is the ONLY background.
- ACCENT is for: hero accent lines, numbers, eyebrows ("PORTFOLIO"), conviction italic phrases, CTA panel fills, page indicators, accent rules.
- Never use ACCENT for full body paragraphs.
- Grays carry information density — pick the lightest readable shade for hierarchy.
- Never invent new colors. Never use shadows, gradients, or filters.

---

## MODULE 2 — TYPOGRAPHY (HARD-LOCKED)

### Two families. No third family permitted.

**1. Display — `BebasNeueBold`**
- Headlines, hero stacks, section heads, pillar numbers, big sums.
- Standard sizes: **130.6pt** (hero) · **80pt** (section head) · **60pt** (pillar head) · **48pt** (sub-display) · **36pt** (subhead) · **30pt** (pillar title) · **22pt** (mini title)
- Tracking: tight, `-2` to `-25` (bigger size = tighter).
- Never below **22pt**. Never for body. Never italic (use Inter italic instead).

**2. Body + UI — `Inter 18pt` family**
Weights used:
- `Inter18pt-Bold` — eyebrow ("PORTFOLIO"), section numbers ("01"), labels at 11pt
- `Inter18pt-SemiBold` — emphasis in body
- `Inter18pt-Medium` — eyebrow meta, footer meta, info pairs at 11pt
- `Inter18pt-Regular` — body text 13pt-17pt, primary information
- `Inter18pt-Light` — stand-firsts, sub-lines at 22-26pt
- `Inter18pt-Italic` — **conviction emphasis only**, color = ACCENT

### Size table (locked):

| Element | Font | Size | Color |
|---|---|---|---|
| Eyebrow label | Inter18pt-Bold | 11 | ACCENT |
| Eyebrow meta | Inter18pt-Medium | 11 | GRAY-B4 |
| Section number | Inter18pt-Bold | 13 | ACCENT |
| Section label | Inter18pt-Medium | 13 | GRAY-B4 |
| Hero (display 1) | BebasNeueBold | 130.6 | TEXT-WHITE or ACCENT |
| Section head | BebasNeueBold | 80 | TEXT-WHITE |
| Pillar head | BebasNeueBold | 60 | TEXT-WHITE |
| Subhead | BebasNeueBold | 36 | TEXT-WHITE |
| Pillar title | BebasNeueBold | 30 | TEXT-WHITE |
| Stand-first | Inter18pt-Light | 26 | TEXT-WHITE or GRAY-B4 |
| Body | Inter18pt-Regular | 17 | GRAY-99 or GRAY-BE |
| Tile body | Inter18pt-Regular | 13 | GRAY-99 |
| Conviction emphasis | Inter18pt-Italic | match body | ACCENT |
| Footer/meta | Inter18pt-Medium | 11 | GRAY-82 |

### Tracking (letter-spacing in Illustrator units, 1000 = 1em):
- Caps eyebrow labels: **280**
- Caps section labels: **200-280**
- Big display: **-25 to -2** (negative)
- Body: **0**

---

## MODULE 3 — LAYOUT GRID (HARD-LOCKED)

- Canvas: **1920 × 1080** landscape (cover/pillar/deck pages)
- Outer margin: **72pt** (cover) · **80pt** (deep-dive pages)
- Columns: **12** · Gutter: **24pt**
- Eyebrow row baseline: **y = 60pt** (cover) or **y = 68pt** (deep-dive)
- Eyebrow rule: **y = 80pt**, full margin width, 0.5pt BORDER-1
- Section label position (deep-dive pages): **y = 130pt**, 280pt × 1.5pt ACCENT rule below
- Hero stack starts: **y = 200-240pt**
- Accent rule under hero: **220pt × 4pt** in ACCENT
- Footer rule: **y = 1024pt**, 0.5pt BORDER-2, full margin width
- Footer text baseline: **y = 1056pt**
- Page indicator: right footer in ACCENT, format `PAGE 0X OF 0Y`, tracking 280

---

## MODULE 4 — EYEBROW ROW (LOCKED PATTERN)

Every page MUST open with this row at y=60.

```
[ ACCENT BOLD ]   [ MEDIUM DIM ]      [ MEDIUM DIM ]                  [ ACCENT MEDIUM, right ]
 PORTFOLIO        JAYSON CADIZ        DUBAI, UAE                       SECTION TAG  ·  CONTEXT
```

Exact specs:
- "PORTFOLIO" at x=M, Inter18pt-Bold 11pt ACCENT, tracking 280
- "JAYSON CADIZ" at x=M+110, Inter18pt-Medium 11pt GRAY-B4, tracking 280
- "DUBAI, UAE" at x=M+250, Inter18pt-Medium 11pt GRAY-B4, tracking 280
- Section tag right-aligned, x=AB_W-M-260, Inter18pt-Medium 11pt ACCENT, tracking 280
- 0.5pt BORDER-1 rule at y=80, full width margin to margin

---

## MODULE 5 — FOOTER ROW (LOCKED PATTERN)

Every page MUST close with this footer.

```
[ rule 0.5pt BORDER-2 at y=1024 ]
[ BOLD GRAY-B4 ]   [ MEDIUM GRAY-82 ]   [ MEDIUM GRAY-82 ]              [ ACCENT MEDIUM, right ]
 JAYSON CADIZ      PORTFOLIO 2026       DUBAI, UAE                       PAGE 0X OF 0Y
```

Exact specs:
- Rule at y=1024, full margin width
- "JAYSON CADIZ" at x=M, Inter18pt-Bold 11pt GRAY-B4 (or 10pt for tight footers), tracking 200-280
- Middle meta in Inter18pt-Medium GRAY-82
- "PAGE 0X OF 0Y" right-aligned, x=AB_W-M-110, Inter18pt-Medium 11pt ACCENT, tracking 280

---

## MODULE 6 — CONVICTION EMPHASIS PATTERN

The signature voice move: within a paragraph of body text, the **closing conviction phrase** shifts to:
- Font: `Inter18pt-Italic`
- Color: `ACCENT`
- Same size as surrounding body

Use ONCE per body block. The italic-accent phrase is the SELL line — the line that closes the read. Never multiple italic phrases per paragraph. Never decorative italic.

Example:
> Most designers start every project from scratch, burning hours rebuilding what they already built last week. *I don't. I work from reusable templates that stay on-brand, so the job that used to drag for days lands on your desk the same day.*

The italic portion = the SELL.

---

## MODULE 7 — VOICE & TONE (LOCKED)

Driven by the `belfort-copy` skill. Summary rules:

**DO:**
- Start with a peer-tone opener.
- Use a concrete number anchor.
- Multiplier promise (1 → 5 / 1 → 10).
- Project the buyer's pain.
- Close with sensory metaphor.
- Italic + accent on the conviction phrase.
- Plain English a 5-year-old gets.

**DON'T:**
- "We are a passionate team of..." openers.
- Buzzwords (synergy, leverage, world-class).
- Vague "more clients" without a number.
- Brag about wins; invert it (credibility flip).
- Center long body paragraphs.
- Decorate accent color across body.
- Sentences a CEO must re-read twice.

---

## MODULE 8 — WORDMARK & LOCKUPS (LOCKED)

**Primary lockup:**
```
JAYSON CADIZ.                          (BebasNeueBold 130.6pt, TEXT-WHITE)
ONE-PERSON CREATIVE DEPARTMENT.        (BebasNeueBold 30pt, ACCENT, with 220×3pt rule above)
```

**Short mark:**
```
JNC.                                   (BebasNeueBold 180pt, ACCENT)
```

**Wordmark only:**
```
JAYSON                                 (BebasNeueBold 72pt)
CADIZ.                                 (BebasNeueBold 72pt)
```

**Clear space:** Cap-height of the letter "J" on all sides.
**Minimum print width:** 60mm. **Minimum digital width:** 240px.

**Never:** rotate, recolor (except ACCENT JNC on white), outline, drop-shadow, stretch, gradient-fill, or replace with system substitute.

---

## MODULE 9 — REUSABLE ELEMENTS

### Section label (deep-dive pages)
```
[ Inter18pt-Bold 13pt ACCENT ]   [ Inter18pt-Medium 13pt GRAY-B4, tracking 200 ]
 0X                               SECTION NAME
[ 280 × 1.5pt ACCENT rule at y+16 ]
```

### Pillar tile (6-tile cover or 3-col grid)
```
[ 44 × 3pt ACCENT rule at top ]
[ BebasNeueBold 70-80pt ACCENT number ]
[ BebasNeueBold 30-36pt TEXT-WHITE title, 2 lines ]
[ Inter18pt-Regular 13-17pt GRAY-99 body, with conviction italic accent close ]
```

### CTA panel (orange-red fill)
```
Background: ACCENT
Headers: Inter18pt-Bold 11pt BG-DARK, tracking 280
Big stat: BebasNeueBold 70-130pt BG-DARK
Sub: BebasNeueBold 22-32pt BG-DARK
Body inside: Inter18pt-SemiBold 13pt BG-DARK
Internal rule: 1pt BG-DARK
```

---

## MODULE 10 — WHEN TO USE THIS SKILL

Auto-invoke when:
- Building any portfolio page, deck, or application material for Jayson Cadiz
- Generating Illustrator JSX for Jayson's projects
- Writing copy that will appear in Jayson's branded materials (combine with `belfort-copy`)
- Designing pillar deep-dive pages, deliverable sheets, CTA closing pages
- Producing a cover letter that visually matches the portfolio
- Any "match my brand" / "use my brand" request

Never invoke when:
- Working on a CLIENT brand for Jayson (use the client's brand system instead)
- Working on non-branded technical content

---

## MODULE 11 — INTEGRATION

- **belfort-copy** — writes the words. This skill renders them.
- **typography-pro** — never overrides locked tokens here, but explains the WHY.
- **effective-print-design** — applies for print outputs (CV, brochures); MUST respect colors + fonts in this doc.
- **illustrator-jsx-master** — the production tool. JSX patterns must call exactly these tokens.
- **ai-graphic-design-workflow** — Stage 6 (Typography) and Stage 7 (Color) MUST resolve to values in this doc.

---

## MODULE 12 — JSX TEMPLATE SHORTCUT

Source JSX with all helpers + tokens is at:
`C:\Users\jayso\.claude\skills\jnc-brand\build_jnc_brand_guideline.jsx`

When building a new branded page, COPY the helper block (colors, fonts, fixT, rect, text, area, eyebrow, footer) verbatim. Only replace the per-page content function.

Standard skeleton:
```javascript
#target illustrator
var AB_W = 1920, AB_H = 1080;
var OUT_PATH = "C:/Users/jayso/OneDrive/Documents/GitHub/JNC_<PAGE_NAME>.ai";

var doc = app.documents.add(DocumentColorSpace.RGB, AB_W, AB_H);

// [COPY COLOR + FONT + HELPER BLOCK FROM SKILL JSX]

rect(0, 0, 0, AB_W, AB_H, BG);
eyebrow(0, "<SECTION TAG>");
// ...content...
footer(0, <pageNum>);

doc.saveAs(new File(OUT_PATH), new IllustratorSaveOptions());
```

---

## MODULE 13 — CHANGELOG

- **v1.0 — 2026-05-30** — Initial LOCK from 6 source SVGs (cover, decide-now, deliverables, about, projects, pillar-01). Master AI + PDF saved. Skill registered.

---

**Lock status: ACTIVE. Tokens are final. Do not deviate.**
