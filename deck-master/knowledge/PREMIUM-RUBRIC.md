# PREMIUM RUBRIC + BAN LIST (QA Gate 3)

> Full process: `C:\Users\jayso\.claude\PREMIUM-DESIGN-MASTERPLAN.md`
> Walang design na ma-ship kung hindi pumasa dito.

## The Render-and-Look Loop (mandatory bawat design)
1. Render output → PNG (Playwright, 2x DPR) via `tools/render-deck.js`
2. **TINGNAN ko mismo ang image** (hindi ang code)
3. Dispatch visual inspection subagent (fresh eyes): "Assume there are issues. Find them — overflow, low contrast, cramped/uneven spacing, misalignment, broken icons, cheap/AI tells."
4. Score vs rubric below. Fix loop hanggang lahat ≥4. Minimum 1 full fix-and-verify cycle.

## Premium Rubric (0-5 each; ship lang kung LAHAT ≥4)

| # | Criterion | 4 = good · 5 = agency-grade |
|---|---|---|
| 1 | Type hierarchy | Hero ≥2x next level, modular scale visible, dramatic contrast |
| 2 | Type quality | Display font w/ personality + clean body, tamang leading/tracking, all-caps tracked |
| 3 | Color discipline | Committed strategy, OKLCH, tinted neutrals, ≤defined palette |
| 4 | Composition | Varied layouts per slide, asymmetry, dominant element, HINDI card-grid-spam |
| 5 | Whitespace | Intentional breathing room, premium spacing rhythm (not cramped, not empty) |
| 6 | Icons/assets | Real SVG/generated, crisp, consistent — HINDI PIL/primitive |
| 7 | Depth/polish | Layering, shadow, glow, grain — hindi flat |
| 8 | Anti-slop | Pasa sa "did AI make this?" test (first + second order) |
| 9 | Consistency | Motif + system (color bar, footer, accent) dala sa lahat |
| 10 | Craft details | Pixel-tight alignment, edge margins, walang overflow/collision |

## Absolute Bans (auto-fail → rewrite element)
- ❌ PIL/ImageDraw icons (BANNED forever para sa premium)
- ❌ Identical card grids (same card + icon + heading inulit)
- ❌ Gradient text (background-clip:text)
- ❌ Side-stripe borders (border-left accent)
- ❌ Glassmorphism as default
- ❌ Hero-metric template (big number + label + gradient cliché)
- ❌ Emoji bilang icons
- ❌ Pure #000 / #fff (use OKLCH tinted neutrals)
- ❌ Center-aligned long body
- ❌ Calibri/Arial/Roboto default everywhere
- ❌ Em dashes sa generated copy
- ❌ Flat hierarchy (lahat pareho ng laki)

## The Final Test
Kung i-print at ipakita sa creative director sa agency sa Dubai — hindi mapapahiya.
Kayang tumayo katabi ng Awwwards/Behance work → premium. Mukhang template/AI export → FAIL, balik loop.

## Common Fixes (from real QA passes)
- Overflow → reduce row padding, tighten headline lines, use flex:1 + justify-content:center
- Low-contrast body → bump muted lightness (OKLCH L 0.72→0.82), faint 0.52→0.64
- Pill/badge straddling border → center w/ left:50%;translateX(-50%), add shadow, add card top-margin
- Misaligned price/value column → fixed-width grid column + text-align:right
- Dead whitespace → align-content:center on flex:1 grid, enlarge content/icons
- Cramped headline → shorten copy to fewer lines OR reduce size + widen container
