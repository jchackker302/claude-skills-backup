---
name: "pdf-illustrator-repair"
description: >
  ALWAYS-ON (Jayson standing rule, 2026-08-09): run this on EVERY PDF
  Claude creates, converts, merges, edits, or delivers to Jayson — not
  just when he names Illustrator. Fixes "can't be opened, may be damaged"
  in Adobe Illustrator 2024+. Also triggers explicitly on "make this PDF
  Illustrator compatible", "convert this PDF for Illustrator", "AI won't
  open this PDF". Does NOT rasterize or flatten content — output stays
  live vector/text, just restructured so Illustrator's parser accepts it.
metadata:
  version: 1.1.0
  visibility: private
---

# PDF -> Illustrator Repair

## The actual problem

Illustrator 2024's PDF importer chokes on PDFs that use **compressed
object streams / cross-reference streams** (a PDF 1.5+ feature). Word,
Canva, Google Docs, and many web exporters write these by default because
they're smaller — and pypdf/most PDF readers/pdftotext all read them fine,
which is why the file "looks valid" but Illustrator still throws
`can't be opened, may be damaged`.

This is NOT usually a font-embedding or corruption problem. Don't jump to
re-exporting fonts or flattening to raster — that destroys editability the
user wants preserved.

## Fix

Rewrite the PDF with pikepdf: rebuild a plain (uncompressed) xref table,
disable object streams, pin to PDF 1.5, keep everything else (fonts,
images, vector content, page count) identical.

```bash
python "C:\Users\jayso\.claude\skills\pdf-illustrator-repair\scripts\repair_pdf.py" "input.pdf"
```

Outputs `input (AI-ready).pdf` next to the source. Pass a second arg to
control output path.

### If pikepdf import fails

Windows multi-python installs drift: `pip install pikepdf` and the
`python` on PATH can be different interpreters. Check with:

```bash
python -c "import sys; print(sys.executable)"
```

Install into the interpreter Bash actually resolves to, or call that
interpreter's full path directly, e.g.:

```bash
"/c/Users/<user>/AppData/Local/Programs/Python/Python311/python.exe" -m pip install pikepdf
```

## Verification (always do this, don't just claim it's fixed)

```python
import pikepdf
p = pikepdf.open("output.pdf")
print(len(p.pages))   # must match source page count
p.close()
```

Also re-open with pypdf as a second, independent parser check. Both must
succeed before handing the file back.

## Font access — full library available

`font-registry.json` (same folder) maps every installed font family →
file path(s)/style/format. Built from `C:\Windows\Fonts` +
`%LOCALAPPDATA%\Microsoft\Windows\Fonts`: **2492 families, 4423 files,
verified byte-level readable (0 permission errors)**. Rebuild if fonts
change:

```bash
"/c/Users/jayso/AppData/Local/Programs/Python/Python311/python.exe" "C:\Users\jayso\.claude\skills\pdf-illustrator-repair\scripts\build_font_registry.py"
```

Use this registry (don't re-glob Windows/Fonts each time) whenever a task
needs a specific font — embedding into a generated PDF (reportlab +
pikepdf), subsetting with fontTools, or base64 `@font-face` embedding
into an HTML artifact. Look up the family name, get the exact file path,
embed directly.

**HARD RULE (Jayson explicit, 2026-08-09): local fonts ONLY.** Never
reference, suggest, auto-activate, or assume Adobe Fonts (Creative Cloud
library) — it's 0 activated and stays out of scope. If a requested font
isn't in `font-registry.json`, it does not exist for this pipeline: pick
the closest local family instead and say so in one line. Do not tell
Jayson to activate anything on fonts.adobe.com unless he asks.

## What NOT to do

- Don't rasterize/flatten pages — kills editability, defeats the point of
  wanting it in Illustrator.
- Don't strip/re-embed fonts unless embedding is actually missing (check
  `/FontDescriptor` has `/FontFile`, `/FontFile2`, or `/FontFile3` per
  font first).
- Don't reach for Ghostscript `gs` distillation as first move — it's not
  installed in this environment and pikepdf's rewrite alone fixes the
  common case.
