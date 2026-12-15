---
name: typography-pro
description: PROFESSIONAL TYPOGRAPHY FRAMEWORK. Mandatory reference whenever ANY type-related decision is made — size, weight, leading (line-height), tracking (letter-spacing), kerning, measure (line length), pairing, hierarchy, optical adjustments, vertical rhythm. Auto-activates on tasks involving Remotion text, web/HTML typography, posters, kinetic typography, video text, lower thirds, titles, captions, body copy, headlines, or any output where text is shown. Grounded in Bringhurst, Butterick, Tim Brown's Modular Scale, Material Design, Apple HIG. Provides EXACT numeric values — never vague advice.
---

# TYPOGRAPHY-PRO — Professional Framework

## ⚖️ ACTIVATION RULE

This skill is invoked **silently** before any output containing text. Apply its rules even if not explicitly asked. Never produce typography without numeric grounding.

---

## 📐 MODULE 1 — THE MODULAR SCALE (Foundation)

A type system has ONE base size and ONE ratio. All other sizes derive from these.

### Standard Ratios (pick one, stick with it)

| Ratio | Name | Use Case | Visual Feel |
|---|---|---|---|
| **1.067** | Minor 2nd | Dense UI, dashboards | Subtle steps |
| **1.125** | Major 2nd | Long-form articles | Conservative |
| **1.200** | Minor 3rd | Web apps, default | Balanced |
| **1.250** | Major 3rd | Marketing sites | Confident |
| **1.333** | Perfect 4th | Editorial, blogs | Strong hierarchy |
| **1.414** | Augmented 4th | Posters, ads | Dramatic |
| **1.500** | Perfect 5th | Display, branding | Bold |
| **1.618** | Golden Ratio | Luxury, editorial | Elegant |
| **1.732** | Tritone | Cinematic posters | Theatrical |
| **2.000** | Octave | Maximalist hero | Extreme contrast |

### Default base sizes by medium
- **Print body:** 10–12 pt
- **Web body:** 16–18 px (NEVER below 14 for body)
- **Mobile body:** 16 px (iOS HIG)
- **Display/poster:** depends on canvas; aim for hero text to occupy 60–80% of width
- **Video/Remotion (1080×1920):** body 36–48 px, headline 140–220 px (NOT 280+ for 9-letter words in Anton)
- **Video/Remotion (1920×1080):** body 36–60 px, headline 200–360 px

### Calculating the scale (example: base 16, ratio 1.333)
- –2: 9 (caption micro)
- –1: 12 (caption)
- 0: 16 (body)
- +1: 21 (subheading)
- +2: 28 (h3)
- +3: 38 (h2)
- +4: 50 (h1)
- +5: 67 (display sm)
- +6: 89 (display md)
- +7: 119 (display lg)
- +8: 159 (display xl)

---

## 📏 MODULE 2 — LEADING (Line-Height)

Leading is the vertical space between baselines. **THE most-broken rule in AI-generated typography.**

### The Formula
```
leading = font-size × ratio
```

### Ratios by context (NUMERIC — not "tighter" or "looser")

| Context | Ratio | Example (16px body) |
|---|---|---|
| **Body text (web)** | 1.4 – 1.6 | 22–25 px |
| **Body text (print)** | 1.2 – 1.45 | 12pt → 14.4–17.4pt |
| **Long-form reading** | 1.5 – 1.75 | 16 → 24–28 |
| **Subheadings (h3, h2)** | 1.2 – 1.3 | 28 → 34–37 |
| **Headlines (h1)** | 1.05 – 1.15 | 50 → 53–58 |
| **Display / poster** | 0.85 – 1.0 | 200 → 170–200 |
| **All-caps display** | 0.9 – 1.0 | (caps have less ascender) |
| **Captions (small text)** | 1.3 – 1.5 | 12 → 15–18 |
| **Kinetic / motion (multi-line)** | 1.2 – 1.4 | (avoid mask collision on Y-axis moves) |

### Critical Rules
1. **Bigger text = TIGHTER leading.** Display at 200px should be ~0.9 ratio, NOT 1.5.
2. **Smaller text = LOOSER leading.** 12px caption needs 1.4+ ratio.
3. **All-caps = tighter** because no descenders to clear.
4. **Wide measure (long lines) = looser leading.** Helps eye find the next line.
5. **Sans-serif typically loosens 0.05 vs serif** at same size.
6. **⚠️ MULTI-LINE OVERRIDE:** Single-line display = 0.85–1.0. **MULTI-LINE display (any `<br>` or wrapped) = 1.05–1.15 MINIMUM.** Tighter than 1.0 on multi-line WILL cause cap-to-baseline collision (lines touching/overlapping). This rule overrides Rule 1 whenever there's more than one line.

### CSS / React equivalents
- `lineHeight: 0.9` ↔ leading 0.9× (display)
- `lineHeight: 1.5` ↔ leading 1.5× (body)
- Avoid `lineHeight: 'normal'` — too unpredictable across browsers/Chromium.

---

## 🔤 MODULE 3 — TRACKING (Letter-Spacing)

Tracking is the optical horizontal space between all letters in a block.

### Numeric System (em units)

| Size Range | Default Tracking | Special Cases |
|---|---|---|
| **Display 100px+** | -0.04 to -0.02em | Tighter the bigger |
| **Headline 40–100px** | -0.02 to 0em | Slightly tight |
| **Body 14–24px** | 0 to 0.01em | Neutral |
| **Caption 10–14px** | 0.01 to 0.025em | Slightly loose for legibility |
| **All-caps any size** | +0.05 to +0.12em | Always loosen caps |
| **Small-caps** | +0.05 to +0.10em | Same as all-caps |
| **Kinetic ENTRY animation** | start +0.2 to +0.5em → end at target | "Snap-in" feel |
| **Kinetic EXIT animation** | end at +0.05 to +0.15em | "Breathing out" |

### Critical Rules (from Bringhurst + Butterick)
1. **All caps ALWAYS need 5–12% extra letterspacing.** Lowercase letters have built-in side-bearing for word-shape recognition; caps don't. Without tracking, ALLCAPSREADSLIKETHIS.
2. **Display sizes need negative tracking.** At 200px, default font tracking looks too airy; tighten -0.02 to -0.04em.
3. **Italic + bold compounds need different tracking** than upright regular. Italic typically tracks slightly tighter.
4. **Numbers need their own treatment.** Tabular figures (monospaced) for tables; proportional for prose.

### Anti-pattern
❌ Setting tracking once globally and never adjusting per-element. **Tracking is contextual.**

---

## 📖 MODULE 4 — MEASURE (Line Length)

| Context | Characters/Line | px (16 body) |
|---|---|---|
| **Optimal reading** | 45–75 chars | ~480–800 px |
| **Ideal sweet spot** | 66 chars | ~700 px |
| **Mobile body** | 35–55 chars | ~360–500 px |
| **Captions / sidebars** | 30–45 chars | ~300–450 px |
| **Headlines** | 5–12 words | flexible |
| **Display / poster** | 1–4 words per line | (1 hero word ideal) |

### Rule
**Lines longer than 90 chars are unreadable.** Set `maxWidth` accordingly.

```css
max-width: 65ch;   /* perfect for body */
```

---

## 🏛️ MODULE 5 — HIERARCHY (Contrast Principles)

Hierarchy is built through **5 contrasts** — pick 2–3 per relationship, not 1, not 5.

| Contrast Type | Example |
|---|---|
| **Size** | h1 50px vs body 16px |
| **Weight** | Black 900 vs Regular 400 |
| **Style** | Italic vs upright |
| **Color** | High-contrast accent vs muted body |
| **Space** | More margin around important elements |

### Hierarchy Levels (typical)
- **Level 1 — Hero / display:** largest size, heaviest weight, accent color OR neutral, generous space above
- **Level 2 — H1:** 50–70% of hero, bold weight, similar treatment
- **Level 3 — H2:** 40–55% of hero, semibold
- **Level 4 — H3:** 28–38% of hero, semibold/medium
- **Level 5 — Body:** base size, regular weight, comfortable leading
- **Level 6 — Caption / meta:** 70–85% of body, regular/medium, muted color

### Spacing rule
Margin-top above an element should be **proportional to its size**. Bigger element = more space above.
```
margin-top = font-size × 0.8 to 1.5
```

---

## 🎨 MODULE 6 — TYPE PAIRING (Decision Framework)

### The Default Safe Pair
**Sans-serif headline + sans-serif body, different family OR different weight + width**
Most failure-proof. Used by ~70% of modern sites.

### Pairing Strategies

| Strategy | Example | Use Case |
|---|---|---|
| **Same family, different weights** | Inter Black + Inter Regular | Minimalist, modern |
| **Display sans + neutral sans** | Anton + Inter | Editorial, viral |
| **Serif + sans** | Playfair Display + Inter | Luxury, editorial |
| **Geometric + humanist sans** | DM Sans + Inter | Tech, SaaS |
| **Mono + sans** | JetBrains Mono + Inter | Dev, technical |
| **Stencil + clean sans** | Big Shoulders Stencil + Inter | Off-road, military |

### Rules
1. **Maximum 2 families per project.** 3 only if mono is third.
2. **Pair contrasting structures:** geometric + humanist, condensed + extended, serif + sans.
3. **NEVER pair two display fonts.** Display fonts compete; you need one to dominate.
4. **NEVER pair two serifs unless one is display + one is text.** Two text serifs look indecisive.
5. **Test at actual sizes.** Pairs that look great at 100/16 might fail at 30/14.

### Curated picks from installed Google Fonts (per use-case)

**Modern luxury / SaaS:**
- Display: Fraunces, Instrument Serif, DM Serif Display
- Body: Inter, Plus Jakarta Sans, Geist

**Editorial / publication:**
- Display: Playfair Display, Cormorant
- Body: Lora, Source Serif 4, Merriweather

**Off-road / automotive (Jeepers):**
- Display: Anton, Saira Stencil One, Big Shoulders Stencil
- Body: Inter, IBM Plex Sans, Barlow

**Tech / developer:**
- Display: Space Grotesk, Outfit
- Body: Inter, Hanken Grotesk
- Mono: JetBrains Mono, Geist Mono

**Brutalist / editorial bold:**
- Display: Bebas Neue, Antonio, Black Ops One
- Body: Inter, Manrope

**Viral hooks (TikTok / Reels titles):**
- Display: Anton, Bebas Neue, Bungee, Knewave
- Body: Inter Bold, Plus Jakarta Sans Bold

---

## 🎬 MODULE 7 — KINETIC / MOTION TYPOGRAPHY

### Display-Time Formula
```
seconds = (characters ÷ 12) + 0.5
round up to nearest 0.25s
```
Example: "DOPAMINE." = 9 chars → 9/12 + 0.5 = 1.25s minimum on screen.

### Animation Timing (frames @ 30fps)

| Phase | Duration | Easing |
|---|---|---|
| **Entry** | 8–15 frames | Easing.out(Easing.cubic) — fast in, decelerate |
| **Hold** | calculated by formula above | linear |
| **Exit** | 6–12 frames | Easing.in(Easing.cubic) — accelerate out |
| **Spring entry** | stiffness 100–250, damping 10–18 | overshoot for impact |

### Tracking Animation Pattern
```ts
// "Snap-in" pattern — letters spread, then snap together
const tracking = interpolate(headlineSpring, [0, 1], [0.5, 0]);  // start +0.5em, end neutral

// "Breathing" pattern — letters drift apart slightly
const tracking = interpolate(spring, [0, 1], [0, 0.05]);  // start neutral, end loose
```

### Scale Animation Pattern — DON'T OVERSCALE
- Entry scale start: max **2.0–2.5** (NOT 3, 4)
- For "explosion" effect: scale 2.0 → 1.0 with rotation
- Exit scale: 1.0 → 0.9 (subtle) OR 1.0 → 0.0 with mask

### Vertical Stack — Leading Rule
For multi-line kinetic blocks: **leading 1.2–1.4** to prevent mask collision during Y-axis moves.

### Letter-by-letter stagger
```ts
const charSpring = spring({ frame: Math.max(0, frame - i * 2), ... });
// Stagger: 2–3 frames per letter for word reveal; 1 frame for explosive
```

### Critical Anti-Patterns
- ❌ **Linear motion** = robotic. Use ease-in/ease-out.
- ❌ **Flashing > 3 times/sec at large coverage** = seizure risk. WCAG violation.
- ❌ **Display less than 0.5s** = unreadable.
- ❌ **More than 7–9 words on screen at once** for kinetic text.
- ❌ **Tiny text in motion** — kinetic text needs to be larger than static (min 36px in video).

---

## 🖼️ MODULE 8 — PRINT TYPOGRAPHY

| Property | Value |
|---|---|
| **Body size** | 10–12 pt (most readers prefer 11) |
| **Leading** | 120–145% of body size |
| **Measure** | 60–75 chars (justified ok with hyphenation) |
| **Margins** | Inside ≥ outside; bottom ≥ top |
| **Ligatures** | Enable standard (fi, fl, ffi); discretionary by case |
| **Old-style figures** | Use in body prose, not tables |
| **Tabular figures** | Use in numeric tables only |
| **Hyphenation** | ON for justified text |

### Typographic refinements
- Use real **em dash (—)** between thoughts, **en dash (–)** for ranges, hyphen (-) for compounds
- Use **typographic quotes** ("smart quotes"), never straight `"` or `'`
- Use **prime symbols** (′ ″) for measurements, NOT quotes
- Use **non-breaking spaces** (`&nbsp;`) before units (3 km), after titles (Mr. Cadiz)
- **One space after period.** NOT two.

---

## 🌐 MODULE 9 — WEB / DIGITAL TYPOGRAPHY

| Property | Value |
|---|---|
| **Base font-size** | 16 px (browser default) |
| **Body line-height** | 1.5 – 1.7 |
| **Max measure** | 65ch via `max-width` |
| **Heading line-height** | 1.05 – 1.25 |
| **Heading margin-top** | 1.5em–2em (more for h1, less for h3) |
| **Heading margin-bottom** | 0.5em–1em |
| **Link underline** | underline-offset 3–4px, thickness 1–2px |
| **Focus ring** | min 2px, contrasting color, 4.5:1 contrast |
| **Body color** | NOT pure black `#000`; use `#1a1a1a` to `#222` |
| **Text contrast (WCAG AA)** | 4.5:1 body, 3:1 large text 18pt+ or 14pt bold+ |

### CSS reset for typography
```css
html { font-size: 16px; }
body { font-family: 'Inter', system-ui, sans-serif; line-height: 1.6; color: #1a1a1a; }
h1, h2, h3, h4, h5, h6 { line-height: 1.15; margin-top: 1.5em; margin-bottom: 0.5em; }
p { max-width: 65ch; margin: 0 0 1em; }
```

---

## 🎯 MODULE 10 — OPTICAL ADJUSTMENTS

Mathematical perfection ≠ visual correctness. The eye lies.

| Issue | Optical Fix |
|---|---|
| Round letters (O, C, G, Q) look smaller | Slightly oversize — most fonts already do this |
| Triangular letters (A, V, W) look short | Same — most fonts already adjust |
| Headlines feel airy | Tighten tracking -0.02 to -0.04em |
| Body feels cramped | Add 0.005 to 0.015em tracking |
| All-caps run-together | Add 5–12% tracking |
| Numbers look smaller than letters | Some fonts have smaller figures; try `font-feature-settings: "lnum"` for lining figures |
| Light weight looks too light on dark bg | Use one weight heavier (regular → medium) |
| Bold weight looks too heavy on light bg | Use one weight lighter |

### Hanging punctuation
Push opening quotes outside the left margin so the first character of text aligns visually:
```css
hanging-punctuation: first;  /* limited browser support, fallback to negative text-indent */
```

---

## ✅ MODULE 11 — QUALITY CHECKLIST

Before declaring typography "done":

### Hierarchy
- [ ] Hero level is at least 2× larger than next level
- [ ] Each hierarchy level uses at least 2 contrast types (size + weight, etc.)
- [ ] No two levels look ambiguously similar in size

### Leading
- [ ] Body leading 1.5–1.7 ratio
- [ ] Headlines leading 1.05–1.25 ratio
- [ ] Display leading 0.85–1.0 ratio
- [ ] All-caps leading slightly tighter than mixed-case

### Tracking
- [ ] All-caps has +5–12% letterspacing applied
- [ ] Display sizes have -0.02 to -0.04em
- [ ] Body has 0 to +0.01em
- [ ] Captions have +0.01 to +0.025em

### Measure
- [ ] Body lines 45–90 chars (66 ideal)
- [ ] Headlines 5–12 words max
- [ ] Display 1–4 words per line

### Pairing
- [ ] Maximum 2 families (3 if one is mono)
- [ ] No two competing display fonts
- [ ] Tested at actual sizes, not just preview

### Spacing
- [ ] Margin-top above headings ≥ 0.8× their font-size
- [ ] No element touches a frame edge without intent
- [ ] Vertical rhythm follows scale (not random px values)

### Anti-AI-slop
- [ ] No purple gradients on text
- [ ] No predictable font choices (Roboto everywhere)
- [ ] No flat hierarchy (everything 16px Bold)
- [ ] No emoji as design icons
- [ ] No center-aligned long body paragraphs

### Motion (if applicable)
- [ ] Each text on screen for ≥ 0.5s
- [ ] Easing used (not linear)
- [ ] No flashing > 3×/sec
- [ ] No more than 7–9 words on screen at once

---

## 🚨 MODULE 12 — CONTEXTUAL DECISION FLOW

When asked to make typography decisions:

1. **What's the medium?** → print / web / video / poster (sets base sizes)
2. **What's the tone?** → luxury / brutalist / editorial / tech / off-road (sets pairing)
3. **What's the canvas size?** → 1080×1920 / 1920×1080 / A4 / mobile (sets max headline size)
4. **What's the reading distance?** → close (≤ 0.5m) / medium (0.5–2m) / far (2m+) (sets minimum size)
5. **What's the duration on screen?** → infinite / 5+ sec / < 3 sec (sets max complexity)

Pick scale ratio + leading + tracking based on these answers — DON'T default to the same values regardless.

---

## 📚 PRIMARY SOURCES (cite when relevant)

- Bringhurst, Robert — *The Elements of Typographic Style*
- Butterick, Matthew — *Practical Typography* (https://practicaltypography.com)
- Brown, Tim — *Modular Scale* (https://www.modularscale.com)
- Apple — *Human Interface Guidelines: Typography*
- Google — *Material Design 3: Type System*
- Spiekermann, Erik — *Stop Stealing Sheep & Find Out How Type Works*

---

**This skill is invoked silently. Apply numbers, not feelings. Verify with checklist before output.**
