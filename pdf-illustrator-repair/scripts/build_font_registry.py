"""
Build/refresh font-registry.json: family name -> [{path, style, format}].

Scans C:\\Windows\\Fonts (system) + %LOCALAPPDATA%\\Microsoft\\Windows\\Fonts
(per-user) — the same two stores Adobe Illustrator and every other app on
this machine reads fonts from. Verifies byte-level read access on every
file (not just name-table parse) so a permission issue can't hide behind
a "parse failed" label.

Run whenever fonts are installed/removed. Requires: pip install fonttools
"""
import glob
import json
import os

from fontTools.ttLib import TTFont

DIRS = [
    r"C:\Windows\Fonts",
    os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts"),
]
OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "font-registry.json")


def build():
    registry: dict[str, list[dict]] = {}
    perm_denied = []
    parse_failed = []

    for d in DIRS:
        for f in glob.glob(os.path.join(d, "*")):
            if not f.lower().endswith((".ttf", ".otf", ".ttc")):
                continue
            try:
                with open(f, "rb") as fh:
                    fh.read(4)
            except PermissionError:
                perm_denied.append(f)
                continue
            except OSError:
                parse_failed.append(f)
                continue

            try:
                tt = TTFont(f, fontNumber=0, lazy=True)
                names = tt["name"]
                fam = (names.getDebugName(1) or names.getDebugName(16) or "").strip()
                style = (names.getDebugName(2) or names.getDebugName(17) or "").strip()
                if not fam:
                    parse_failed.append(f)
                    continue
                registry.setdefault(fam, []).append(
                    {
                        "path": f,
                        "style": style,
                        "format": os.path.splitext(f)[1][1:].upper(),
                    }
                )
            except Exception:
                parse_failed.append(f)

    with open(OUT_PATH, "w", encoding="utf-8") as out:
        json.dump(registry, out, indent=1, ensure_ascii=False)

    print(f"families: {len(registry)}")
    print(f"total font files indexed: {sum(len(v) for v in registry.values())}")
    print(f"permission denied: {len(perm_denied)}")
    print(f"parse failed: {len(parse_failed)}")
    if perm_denied:
        print("DENIED:", perm_denied)
    if parse_failed:
        print("FAILED:", parse_failed)
    print("saved:", os.path.abspath(OUT_PATH))


if __name__ == "__main__":
    build()
