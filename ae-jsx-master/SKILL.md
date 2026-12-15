---
name: ae-jsx-master
description: Adobe After Effects ExtendScript (.jsx) authoring — composition/layer/property/keyframe creation, SVG→AE conversion, expressions, error fixes. Activates whenever the user asks for AE JSX code, AE automation, motion graphics scripts, or hits an AE scripting error.
trigger: auto — activates on any AE JSX / AE scripting / SVG→AE task in this session
---

# AE JSX Master Skill

Canonical reference: `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\canonical-knowledge\ae-jsx-master.md` (52KB, 6770 words)

Read the canonical file BEFORE writing any AE JSX code. It is the single source of truth, consolidated from 4 source files (incl. the 396KB AE JSX MAKER database).

## Auto-trigger phrases

- "make AE jsx" / "AE script" / "after effects automation"
- "svg to ae" / "import svg to after effects"
- "animate this in AE" / "AE expression for X"
- "AE error" / "AE script not working"
- "ExtendScript" + AE context
- Any AE scripting question or error

## Top-5 killer fixes (memorize these)

| # | Fix | Why it matters |
|---|---|---|
| 1 | **Midpoint Translation:** `AE_pos = [x + w/2, y + h/2]` | Converts SVG top-left rects to AE center-anchor. Fixes #1 layout failure. |
| 2 | **Text baseline:** `AE_Y = raw_y + fontSize` for bbox-source; NOT for SVG `<text transform="matrix(... X Y)">` (already baseline) | Stops floating-text bug |
| 3 | **3-vs-4 color trap:** `doc.fillColor = [r,g,b]` (3) vs `ADBE Vector Fill Color = [r,g,b,1]` (4) | Cryptic error elimination |
| 4 | **3D→2D→1D temporal-ease try-catch ladder** wrapping every `setTemporalEaseAtKey` | Stops "is not a function" on opacity/scalar props |
| 5 | **Use ADBE match names** (`"ADBE Transform Group" > "ADBE Position"`) NOT localized names | Works on German/Spanish AE + across CS6→CC 2025 |

## Workflow

1. Read user's request — identify task type (composition setup / SVG import / animation / fix)
2. Open canonical, jump to relevant section
3. Copy a working recipe from the canonical (don't write from scratch)
4. Adapt to user's specs
5. Validate against the 20-gotcha quick-scan list in canonical
6. Output complete runnable JSX
7. If user reports error, look up in the error-symptom→fix table

## Rules

- Always emit complete runnable JSX with `app.beginUndoGroup()` / `app.endUndoGroup()`
- Always use ADBE match names
- Always use `\r` line breaks in scripts (ES3 dialect, NOT `\n`)
- Always `var` declarations (no `let`/`const`)
- Never use `Math.random()` outside render-time
- Never assign `artboardRect` manually
- 85% influence rule = `KeyframeEase(0, 33)` in / `KeyframeEase(0, 85)` out for snappy luxury motion
- 7-second timing architecture as default reel pacing
- One-variable-per-layer, no loops — for determinism + diff-friendly scripts
