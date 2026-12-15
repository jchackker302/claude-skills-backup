---
name: omni-flash-technique-log
description: Persistent, growing record of CONFIRMED-WORKING prompting techniques, diskarte, and logic for Google Omni Flash (Gemini/Nano Banana image and video generation). Read this BEFORE writing any prompt for this tool — reuse what already worked instead of re-deriving from scratch. Log every new confirmed-working pattern here immediately after it renders correctly. This is a companion to `gaze-direction-gate` and `ai-video-spatial-gates` (which record BUGS and universal rules) — this file records SUCCESSES specific to this tool.
metadata:
  tags: nano-banana, gemini, omni-flash, image-generation, prompting, technique-log, confirmed-working
---

# OMNI FLASH TECHNIQUE LOG — Confirmed-Working Diskarte

## HOW THIS FILE WORKS

Two other skills, `gaze-direction-gate` and `ai-video-spatial-gates`, record BUGS and the universal rules that fix them (mentioning=rendering, zero-mention, camera physics, trope overrides, script duration fit). Read those first — they apply to every tool.

This file is different: it only records what has been PROVEN TO WORK on Google Omni Flash specifically, after seeing the actual rendered output — never theory, never "should work." Every entry below either passed a real render Jayson confirmed ("gumana," "yan perfect," "tama na"), or is a tool-specific quirk observed directly. If something is untested, it does not belong here yet — it stays a hypothesis in the other gate skills until proven.

**Before writing a new prompt for this tool: read this file, reuse the confirmed patterns below instead of re-deriving them.**

**After a render is confirmed good: add the pattern here immediately**, in the same session, before moving to the next task. This registry only grows.

---

## CONFIRMED-WORKING PATTERNS

### 1. Zero-mention for off-frame objects (2026-09-20)
When a character faces the camera and reacts to something off-screen, describing ONLY the character's gaze/expression — with zero mention of the object's name, position, or appearance — renders clean every time. Naming the object (even just as "the fireworks" with no position detail) pulls it into frame in the wrong place. Confirmed on multiple renders (James/fireworks storyboard, 2x2 and 3-box versions).

### 2. Separate negative-prompt field per cell/shot, on top of zero-mention main text (2026-09-20)
Main descriptive text stays zero-mention. A separate `NEGATIVE PROMPT (Box N):` line listing the objects that must not appear (e.g. "fireworks, building, explosion, orange glow, bright light source, sky glow") — submitted as an actual separate negative-prompt input, not typed inline into the main paragraph — renders clean and is now the PREFERRED pattern over zero-mention-alone when available. Confirmed working on the James/fireworks 4-box storyboard.

### 3. Behind-the-character following shot for approach+movement (2026-09-20)
When a character is running/moving TOWARD a landmark and the shot needs to show that clearly, camera positioned behind the character (following shot, character's back to camera) renders the landmark ahead of them correctly, growing larger. A front-facing or three-quarter camera for the same moving-approach beat consistently fails (model defaults to the "hero escapes explosion" trope, landmark ends up behind the character instead of ahead). Confirmed across multiple render attempts.

### 4. Literal frame-position language over relational words (2026-09-20)
Words like "toward," "ahead," "alongside," "behind his shoulder" get taken literally and often produce wrong placement, even when meant loosely/idiomatically. Pure frame-position phrasing ("in the center of the frame," "at the top," "small, ahead of him, on the same road") is more reliable when a landmark DOES need to be described (behind-character or side-angle shots only — never for front-facing off-frame reactions, see pattern #1).

### 5. Character reference sheets hold up across grid panels (2026-09-20)
Multi-character reference sheets (e.g. a 5-person lineup with names/roles/heights) held consistent identity across a 3-4 panel storyboard grid when each character's distinguishing features were restated in the shared style block (build, headwear, vest color, held object) rather than relying on the reference image alone. Confirmed on the raiders (Toro/Boyet/Dante/Caloy/Manny) storyboard.

---

## CONFIRMED ANTI-PATTERNS (things tried and proven NOT to work)

### A. Inline negation inside the main descriptive paragraph (2026-09-20)
Writing "NO FIREWORKS VISIBLE" or similar negation as part of the main prompt text (not a real separate negative-prompt field) does not reliably suppress the object and can make it MORE likely to appear — the model's text encoder often doesn't parse negation, so the named object still gets pulled toward the frame. Do not use. Use pattern #1 (zero-mention) or pattern #2 (real separate negative-prompt field) instead.

### B. Vague/mood/genre words as style descriptors (2026-09-20)
"Professional photography style" specifically triggers a portrait rim-light/backlight convention that pushes bright anchors (fireworks, fire, sunset) behind a front-facing subject as a glow backdrop, overriding stated geography. "Cinematic," "alive," "vibrant," "dynamic," "epic," "dramatic" carry similar unpredictable risk — no fixed visual meaning, model fills in its own trained cliché. Replace with literal descriptions of light color, body position, and camera distance.

### C. Splitting one dialogue line across a hard cut (2026-09-20)
Confirmed by direct instruction (not by a bad render) — cutting one sentence's audio/lip-sync across two separate shots breaks clarity and meaning. A line stays whole inside one shot; adjust shot duration/count instead, never the line or a mid-line cut.

---

### D. Character as start frame → moderation block (2026-10-01, tool message observed directly)
The Ducon "Majlis Evolves" B1-2 video (Gemini Omni 1.1 via Magnific) was blocked: "didn't return a result due to a moderation issue", with no credits used. The tool's own hint list says: avoid using the character as the start frame and make them appear later through the prompt; use a character sheet with a grid for the face; describe plain clothing; remove music or state the audio; rerun unchanged. B1-1 of the same ad passed, and its grid showed only tiny figures, feet and backs, never a clear face. Working rule until a pass confirms it: the START FRAME is an empty location plate, the person enters within the first second, and identity comes from the character sheet attached as a reference, never from the start frame. Status: workaround applied; the pass/fail result is still to be logged here.

## OPEN QUESTIONS / NOT YET CONFIRMED (log the answer here once tested)

- Does Omni Flash's actual generation interface expose a true separate negative-prompt field, or was pattern #2's "NEGATIVE PROMPT (Box N):" line inside the same text block still being read as one block? Confirm the exact submission mechanism used and record it here.
- Maximum reliable character count in a single reference sheet before identity drift starts (tested at 5 so far, holding).
- Whether resolution/aspect ratio choice affects how well multi-panel grids keep consistent lighting/grain across boxes.

---

## HOW TO ADD A NEW ENTRY

1. Only add after seeing the actual rendered result, not from reasoning about what "should" work.
2. State the exact wording/technique used, the date, and what confirmed it worked (Jayson's direct confirmation, or a described visual check).
3. If something fails, add it to Anti-Patterns with why, so it's never retried blind.
4. Cross-check against `gaze-direction-gate` / `ai-video-spatial-gates` — if the same insight applies to ALL tools, it belongs there too, not just here.
