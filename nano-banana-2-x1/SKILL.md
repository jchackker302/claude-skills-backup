---
name: nano-banana-2-x1
description: >
  Complete mastery manual for Nano Banana 2 (X1 tier) — Jayson's locked image
  generation model. Every limitation, error code, complaint, bug, and the fix
  for each. Covers aspect-ratio bug, character drift, text rendering, editing
  failures, blank outputs, safety blocks, quality downgrade, plus the mastery
  prompt system. Auto-trigger on any Nano Banana image job or Method 1 reel
  still generation.
---

# NANO BANANA 2 (X1) — MASTERY MANUAL

Nano Banana 2 = Google's Gemini-based image model. "X1" = the base 1x
generation tier (no upscale pass) Jayson runs inside Freepik/Magnific. This
is his locked image model. Every still — character refs, environment plates,
car refs, Method 1 frames — comes from here.

Auto-apply this skill on any image generation, image edit, or Method 1 reel
still. Do not wait to be asked.

---

## 1. WHAT IT IS GOOD AT (use the strengths)

- **Text rendering** — best-in-class for AI image (~87% accuracy on Banana 2,
  94% on Pro). Still not perfect — see Section 4.
- **Subject/face consistency across edits** — strongest in its class IF you
  feed a canon reference frame (Section 5).
- **Intent + physics + composition understanding** — reads scene logic well.
- **Multi-resolution** — 1K / 2K / 4K. Higher res fixes several bugs.

Play to these. Fight the model on its weaknesses and you lose.

---

## 2. HARD LIMITS

| Limit | Detail |
|---|---|
| Free daily quota | ~20 images / 24h (down from ~100 in 2025). Resets midnight Pacific. |
| Resolution tiers | 1K (1024²), 2K (2048²), 4K (4096²) |
| Default output shape | **Square** — ignores requested aspect ratio unless forced (Sec 3) |
| Watermark | Visible watermark + invisible SynthID on free/standard output |
| Peak-hour throttle | Free/standard accounts deprioritized — 503 downgrades common |
| Rate dimensions | RPM, TPM, RPD, IPM — hit any one = throttled |

---

## 3. THE ASPECT-RATIO BUG (biggest practical pain)

**Problem:** Nano Banana defaults to SQUARE output regardless of the prompt.
"Auto" aspect mode returns wrong dimensions — feed 2048x1024, get 1472x704
(not even the right 2:1 ratio).

**Why it matters for Jayson:** IG Reels = 9:16 vertical (1080x1920). Square
stills are useless for vertical reels without cropping/quality loss.

**FIX — force the ratio with a transparent PNG:**
1. Create a blank transparent PNG at the EXACT target ratio (e.g. 1080x1920).
2. Feed it as a reference/base image.
3. Nano Banana then locks output to those dimensions.

Secondary fix: state the ratio explicitly AND describe the framing ("vertical
9:16 composition, full car visible top to bottom"). Helps but is not reliable
alone — the transparent-PNG method is the dependable one.

---

## 4. TEXT RENDERING ISSUES

**Problem:** Small text drifts. Letterform errors at small sizes. Garbled text
when the prompt is overloaded. Text accuracy drops when the model juggles many
demands at once (multiple subjects + text + spatial layout + styling).

**FIX 1 — raise resolution.** 1K → 2K or 4K consistently fixes illegible text.
Render any text-bearing image at 2K minimum.

**FIX 2 — two-step method.** Generating text content and rendering text into
the image compete for the model's attention. Split it:
- Step 1: lock the exact text string first ("the text reads exactly: GT3 RS").
- Step 2: then render it into the layout.

**FIX 3 — for final/print, treat AI text as a draft.** Replace with real fonts
in Premiere / After Effects / Illustrator. For Jayson's reels: never bake reel
titles or overlays into the Nano Banana image — add them in post with real
typography. This matches his camera-language-only image-prompt rule.

---

## 5. CHARACTER / SUBJECT DRIFT

**Problem:** The subject "changes face" or shifts after multiple edits/frames.
Drift starts the moment you stop naming and re-referencing the subject.

**FIX — the canon frame:**
1. Generate ONE definitive reference frame of the subject (the "canon").
2. Keep that canon frame attached/visible in EVERY follow-up prompt.
3. Re-name the subject explicitly each prompt ("the same matte-grey GT3 RS
   from the reference, identical body, identical wheels").
4. Never let a generation run with no reference when consistency matters.

For Method 1 car reels: shoot the car's hero/canon still first, then drive
every other angle off that exact image. Identity lock = always reference back.

---

## 6. EDITING FAILURES — ignored edits & unwanted changes

**Problem A — edits ignored / inconsistent.** Vague prompts ("make it nicer")
get ignored or produce random style shifts.
**FIX:** specific, detailed instructions. Retry while explicitly preserving
identity, colors, and elements you want kept.

**Problem B — unwanted drift during a targeted edit.** You ask to change one
thing, the model changes others too.
**FIX — semantic masking language.** Name exactly what changes AND that the
rest stays: "change ONLY the background fog density — keep the car, lighting,
and composition identical." The word "only" + an explicit keep-list.

**Problem C — complex multi-edit confusion.** Big multi-part edits get
misread.
**FIX:** split into smaller sequential edits, one change at a time.

---

## 7. ERROR CODES — quick reference

| Code | Meaning | Fix |
|---|---|---|
| 429 RESOURCE_EXHAUSTED | rate/quota hit (~70% of all failures) | wait 60s (RPM) or wait for daily reset (midnight Pacific) |
| 500 / 502 | Google server error — your request is fine | retry in 5-15 min |
| 503 Overloaded | peak-hour congestion, free tier deprioritized | retry off-peak |
| SAFETY (Layer 1) | configurable content block | adjust safety settings / rephrase |
| IMAGE_SAFETY (Layer 2) | hard block, CANNOT be disabled | rephrase the prompt — only fix |
| 200 OK but no image / blank | prompt too complex or contradictory | simplify (Sec 8) |
| "Internal error occurred" | connection / cache / server | check connection, clear cache, restart, retry off-peak |

Note: IMAGE_SAFETY blank responses still cost tokens. Don't spam-retry a
blocked prompt — rephrase it.

---

## 8. BLANK OUTPUT (200 OK, no image)

**Cause:** internal ambiguity — overly complex prompt, contradictory elements,
extreme abstraction, or too much requested text.

**FIX — incremental subtraction:**
1. Remove one element from the prompt.
2. Regenerate.
3. Repeat until an image appears.
4. Add elements back one at a time to find the exact combination that breaks it.
5. Rebuild the prompt avoiding that combination.

Prevention: keep prompts focused. One subject, one clear scene, one job.

---

## 9. QUALITY DOWNGRADE COMPLAINT (2026)

**Reported:** "smart-downgrading" — faces look older, skin goes plastic,
detail drops, paid output feels same as free. Peaked April 2026 across Google
forums + Reddit.

**Reality:** partly real (Google tuning under load), partly peak-hour
deprioritization, partly prompt drift over long sessions.

**Mitigations:**
- Generate during off-peak hours.
- Render at 2K+ — low-res output shows the "plastic" look worst.
- Keep prompts fresh — long edit chains accumulate drift; restart from the
  canon frame instead of editing-the-edit 10 times deep.
- For skin/realistic surfaces: explicitly prompt texture ("natural skin pores"
  / "real paint micro-texture, no plastic sheen").

---

## 10. THE MASTERY PROMPT SYSTEM

### Generation prompt structure
```
[single subject + identity details] + [scene/environment] + [lighting] +
[camera/lens framing] + [explicit aspect framing] + [texture/realism cue]
```

### Rules
1. **One subject, one scene per generation.** Complexity = blank output.
2. **Force aspect ratio** with a transparent PNG at target dimensions (Sec 3).
3. **Render at 2K minimum** — fixes text, fixes plastic look, fixes detail.
4. **Canon frame for consistency** — generate the hero still first, reference
   it in everything after (Sec 5).
5. **No baked text** in reel stills — overlays go in post with real fonts.
6. **Semantic masking for edits** — "change ONLY X, keep everything else."
7. **Add realism cues** — "real paint micro-texture, accurate reflections,
   natural light falloff, no plastic sheen, no oversharpening."
8. **If blocked (IMAGE_SAFETY)** — rephrase, never spam-retry.
9. **Off-peak generation** for best quality + fewer 503s.
10. **Negative-style cues** — append unwanted traits to exclude: "no extra
    wheels, no warped body panels, no melted reflections, no text artifacts."

### For Jayson's car stills (Method 1)
- Camera-language-only image prompts (per his image-master rule) — describe
  the SHOT, not the car color/model/weather; those come from the reference.
- Generate the canon car hero still first → all angles reference it.
- 2K, vertical 9:16 forced via transparent PNG.
- Realism block: "1-hour desert dust if desert; 96% window tint so driver
  not visible on driving shots; real paint micro-texture; accurate reflections."
- The Nano Banana still then feeds Kling 2.5 720p — match the still's implied
  direction to the planned video motion (see kling-2-5-720p skill, the U-turn
  bug). The image is the first frame; get its direction right here.

---

## 11. PROMPT CRAFT REFERENCE

Nano Banana responds to clear creative direction, NOT keyword spam. Write like
you are directing an artist. Format: `[Subject] [action/state] [setting]
[lighting] [mood] [camera/lens] [aspect framing] [realism cue]`.

**Lighting:** golden hour sidelight / blue hour / harsh direct sun / soft
diffused overcast / rim-backlight / neon glow + fog / volumetric rays.

**Mood:** serene / energetic / mysterious / moody / majestic / intimate.

**Color:** warm (gold-orange) / cool (blue-cyan) / monochrome / desaturated
vintage / high saturation / teal-orange cinematic.

**Composition:** wide establishing / close-up filling frame / rule of thirds /
leading lines / symmetrical / diagonal dynamic / Dutch angle / centered.

**Camera/lens:** wide 24-35mm (epic) / standard 50mm (natural) / telephoto
85-200mm (compressed, intimate) / macro (detail) / shallow DoF + bokeh.

**Avoid:** keyword spam ("stunning amazing beautiful"), contradictions
("photorealistic painted"), vague ("something cool"), negative phrasing
("not blurry" — say what you DO want instead).

## 12. HARD DON'TS

- Don't trust requested aspect ratio without the transparent-PNG force.
- Don't bake reel text/titles into the image — post only.
- Don't run consistency-critical work with no canon reference frame.
- Don't pile multiple subjects + text + layout into one prompt — blank output.
- Don't spam-retry an IMAGE_SAFETY block — rephrase.
- Don't edit-the-edit 10 layers deep — restart from canon.
- Don't render text or detail work at 1K — use 2K+.
- Don't generate at peak hours if quality matters.

---

## 13. SOURCES (verified May 2026)

- Nano Banana 2 error guide (429/502/503/IMAGE_SAFETY) — aifreeapi.com
- 7 Common Nano Banana Pro Issues — imini.com
- Nano Banana Pro troubleshooting hub — yingtu.ai
- Aspect-ratio bug thread — Google AI Developers Forum (discuss.ai.google.dev)
- Character drift / subject consistency — medium.com/pauls-world
- Text rendering fix (resolution + two-step) — help.apiyi.com, GDELT Project
- Quality downgrade analysis — blog.laozhang.ai, help.apiyi.com
- Daily quota / limits — glbgpt.com
