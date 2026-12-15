---
name: illustrator-jsx-master
description: Adobe Illustrator ExtendScript (.jsx) — document/layer/path/text creation, color, font handling, HTML→AI JSX conversion, error-stack fixes. Activates on any Illustrator scripting task.
trigger: auto — activates on Illustrator JSX / Illustrator scripting / HTML→AI conversion
---

# Illustrator JSX Master Skill

Canonical reference: `C:\\Users\\jayso\\Desktop\\BOILER-ROOM\\03-WEAPONS\\canonical-knowledge\\illustrator-jsx-master.md` (40KB, 5761 words, 14 sections)
⚠️ **This file does not exist as of 2026-06-03.** If it appears in a future session, it overrides this skill.

---

## 🚀 APPROACH 1 (PREFERRED — JAYSON 2026-06-03): illustrator-mcp-server MCP

**Rule: NEVER generate a manual JSX and ask Jayson to run it, unless MCP is genuinely unavailable.** He will say "gumamit ka ng MCP." Default to MCP.

### What's installed
- Package: `illustrator-mcp-server` v1.5.1 (npm global)
- Path: `C:/Users/jayso/AppData/Roaming/npm/node_modules/illustrator-mcp-server/dist/index.js`
- Hermes config: added via `hermes mcp add illustrator-mcp --command npx --args illustrator-mcp-server`
- Tools: **66** — full list: create_document, create_text_frame, create_rectangle, create_ellipse, create_path, create_gradient, create_line, create_path_text, manage_artboards, manage_layers, manage_swatches, manage_linked_images, manage_datasets, export, export_pdf, place_image, import_svg, place_symbol, place_color_chips, place_style_guide, apply_text_style, apply_graphic_style, modify_object, align_objects, replace_color, group_objects, ungroup_objects, duplicate_objects, set_z_order, move_to_layer, undo, convert_to_outlines, assign_color_profile, resize_for_variation, create_crop_marks, save_document, close_document, open_document, select_objects, convert_coordinate, set_workflow, set_illustrator_version, get_document_info, get_artboards, get_layers, get_selection, list_text_frames, get_text_frame_detail, get_colors, get_path_items, get_effects, get_images, get_symbols, get_document_structure, find_objects, check_contrast, extract_design_tokens, preflight_check, check_text_consistency, list_fonts, list_graphic_styles, list_text_styles

### How to use
MCP tools only load at **Hermes session start**. If you're mid-session and just added it, the tools won't appear. Workflow:
1. **Jayson must have Illustrator open** (COM needs the process running)
2. Start a new Hermes session: `hermes` in terminal
3. Tools appear as `mcp_illustrator_mcp_<toolname>`
4. Typical sequence: `set_illustrator_version("2026")` → `create_document(...)` → populate layers/text/shapes → `save_document(...)` → `export(...)` or `export_pdf(...)`

### Known limitation
Direct PowerShell COM calls (`New-Object -ComObject Illustrator.Application`) from git-bash context fail with `CO_E_SERVER_EXEC_FAILURE (0x80080005)`. The MCP server handles this properly via its own transport — do NOT attempt to spawn illustrator-mcp-server from a custom Node.js `child_process.spawn` script; use it through Hermes native MCP client only.

### Also check: After Effects MCP
After the illustrator-mcp-server pattern was validated (2026-06-03), check if an equivalent `after-effects-mcp-server` exists on npm. If yes, install it the same way via `hermes mcp add`.

---

## 📄 APPROACH 2 (FALLBACK): manual JSX file + Jayson runs it

Use ONLY when MCP is genuinely unavailable (e.g., Illustrator not installed, MCP not configured, Hermes new session not practical).

---

## Auto-trigger phrases

- "illustrator jsx" / "ai jsx" / "illustrator script"
- "html to illustrator" / "convert html to ai"
- "generate ai artwork via script"
- "ai error" + script context
- "ExtendScript" + illustrator
- "AOoC" / "artboard out of canvas"
- "illustrator mcp" (redirects to MCP approach first)

## Core truths (memorize)

| Topic | Truth |
|---|---|
| Coordinate system | Bottom-left origin, Y-up (opposite of HTML/CSS) |
| Units | Points only — convert from mm/px before assigning |
| Dialect | ES3 only. `var` only. No `let`/`const`/arrow fns/template literals |
| Line breaks | `\r` not `\n` |
| Max coordinate | 16383 pt (anything beyond throws AOoC) |

## Top patterns

1. **DocumentPreset workflow** — the "AOoC killer". Never use `app.activeDocument` at creation. Never assign `artboardRect` manually.
2. **Font fallback chain** — `getFont('Arial') || getFont('Impact') || getFont('Helvetica') || getFont('Verdana')`. Always wrap font assignment.
3. **PAL palette + makeRGB() factory** — fresh object per assignment. Reusing color objects causes silent mismatch.
4. **Text Rule 26** — anchor matches alignment (left text = left anchor, center text = center anchor). Mismatch causes floating text.
5. **Text Rule 27** — margin clamping. Area text auto-clamps to bounds. Force via explicit width.

## Workflow

1. Identify task (new doc / artwork gen / HTML→AI / fix error)
2. Read canonical Section 1-3 for coordinate + units + dialect refresher
3. If HTML→AI: use 28-rule protocol in canonical Section 7
4. If error: lookup in error-stack table (ERR-24, 20, 1302, 1308, 1200, 21, 48, 1310, 1303, 5, 1260, 8000, 8007 + visual/logic 101-701)
5. Copy from 10 paste-ready recipes (canonical Section 10): boot, full-bleed bg, top-margined text, selection iteration, PNG export, font replace, palette factory, unit conversions, audit dump, safe undo wrapper
6. Output complete runnable JSX

## Output rules

- Always `app.beginUndoGroup()` / `app.endUndoGroup()` wrapping
- Always font fallback chain
- Always fresh color objects (no reuse)
- Always integer coordinates (no decimal — AI rounds and can drift)
- Always test for `app.documents.length` before accessing `activeDocument`
- Always use `\\r` line breaks

## How to run the JSX (no bridge exists)

Unlike After Effects (which has `ae-control.ps1`), Illustrator has **no bridge script** on this machine. You cannot execute JSX from Hermes directly. Two manual methods:

### Method A — Illustrator GUI (easiest)
1. Open **Illustrator**
2. **File > Scripts > Other Script...**
3. Browse to the `.jsx` file on desktop
4. Click **Open** — script runs immediately

### Method B — PowerShell (Illustrator must be open)
```powershell
& "C:\Program Files\Adobe\Adobe Illustrator 2024\Support Files\Illustrator.exe" -r "C:\Users\jayso\Desktop\SCRIPT_NAME.jsx"
```

### Template: basic boot script (paste-worthy)
```javascript
(function() {
    app.beginUndoGroup("AI Script");

    var preset = new DocumentPreset;
    preset.units = RulerUnits.Points;
    preset.width  = 1920;
    preset.height = 1080;
    preset.title  = "Script Output";

    var doc = app.documents.addDocument(DocumentColorSpace.RGB, preset);

    function makeRGB(r, g, b) {
        var c = new RGBColor();
        c.red = r; c.green = g; c.blue = b;
        return c;
    }

    // --- YOUR CODE HERE ---

    app.endUndoGroup();
})();
```

## EDP debug protocol

If user reports a bug, run the 16-category scan (A-P) from canonical Section 8 + format the bug report per canonical's template. Don't guess.
