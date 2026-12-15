---
name: photoshop-controller
description: Claude controls the running Adobe Photoshop 2026 on the MARKETING.USB PC from chat, plugin-free, via the Windows COM object Photoshop.Application + ExtendScript (DoJavaScript). Use for "connect to photoshop", reading open documents/layers, editing, exporting, batch actions.
---

# Photoshop controller (COM + ExtendScript, no plugin)

Verified 2026-11-09: Photoshop 27.11.0 at `C:\Program Files\Adobe\Adobe Photoshop 2026\Photoshop.exe`; COM works from PowerShell.

## Run code
- From the PowerShell tool, call in-process with `&` (NOT `powershell -File`, which strips the JSX quotes):
  `& "C:\Users\MARKETING.USB\.claude\skills\photoshop-controller\scripts\ps.ps1" -Code -Jsx 'return app.activeDocument.name;'`
- Anything longer than one line: write the JSX to the scratchpad, then `& ...\ps.ps1 -Jsx <path.jsx>` (no quoting issues).
- The code is wrapped in a function: use `return` to send a value back (strings only; join arrays / JSON-ish strings yourself, ES3 has no JSON in old engines, so build strings).
- Errors come back as `JSX_ERROR: msg (line n)` with exit 1.

## Rules
- Photoshop must be running (COM would launch it otherwise; check `Get-Process Photoshop` first).
- Read first: list `app.documents`, layers, sizes before editing. Never close/overwrite/save over a user file without approval; save edits as a new file (`saveAs` to a new name).
- Units: use `UnitValue.as("px")`; set `app.preferences.rulerUnits = Units.PIXELS` inside a try and restore the old value.
- Modal dialogs block COM: pass `DialogModes.NO` to `executeAction`.
- Long jobs: keep each call short; batch per document.

## Remove blur (verified 2026-11-09, Ivory slab DSC03031)
- First export 100% crops (centre, edge, corner) and look: motion streaks = Shake Reduction; soft everywhere / perspective-stretched = Smart Sharpen, Remove Lens Blur.
- Smart Sharpen via ActionManager: `smartSharpen` with useLegacy false, `Amnt` #Prc, `Rds ` #Pxl, `noiseReduction` #Prc, `blur`/`blurType`/`lensBlur`, DialogModes.NO (works on 27.11).
- Slab/stone photos: 160% / 1.4 px / NR 12 was too strong (camera noise-reduction "worms" became squiggles). 110% / 1.0 px / NR 25 was right.
- Work on a duplicate document, compare before/after crops, save as `<name>_DEBLUR.psd` + `.jpg` next to the original.


<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add photoshop-controller ...`.
