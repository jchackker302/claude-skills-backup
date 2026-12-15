"""
Repair a PDF so Adobe Illustrator (2024+) opens it without
"can't be opened, may be damaged" errors.

Root cause (most common): PDF was exported by Word/Canva/Google Docs/etc
at PDF 1.5+ using COMPRESSED OBJECT STREAMS (cross-reference streams).
Illustrator's PDF parser is inconsistent about reading these. Fix:
rebuild the file with a plain (uncompressed) xref table, disable object
streams, and pin the version to 1.5.

Usage:
    python repair_pdf.py "input.pdf" ["output.pdf"]

If output path omitted, writes "<input> (AI-ready).pdf" next to input.

Requires: pip install pikepdf   (run with a python that actually has it
installed — check `python -c "import sys; print(sys.executable)"` matches
the interpreter pip installed into; on multi-python Windows setups these
drift apart silently).
"""
import sys
from pathlib import Path

import pikepdf


def repair(input_path: str, output_path: str | None = None) -> str:
    src = Path(input_path)
    if not src.exists():
        raise FileNotFoundError(src)

    dst = Path(output_path) if output_path else src.with_name(
        f"{src.stem} (AI-ready).pdf"
    )

    pdf = pikepdf.open(src)
    pdf.save(
        dst,
        linearize=False,
        min_version="1.5",
        object_stream_mode=pikepdf.ObjectStreamMode.disable,
        compress_streams=True,
    )
    pdf.close()

    # verify round-trip
    check = pikepdf.open(dst)
    n = len(check.pages)
    check.close()
    print(f"repaired: {dst} ({n} pages)")
    return str(dst)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    out = sys.argv[2] if len(sys.argv) > 2 else None
    repair(sys.argv[1], out)
