"""Arabic QA gates for Ducon EN->AR copy. Needs no Arabic reading.

Usage:
  python arabic_qa.py en.txt ar.txt [--keep TERM ...] [--max-cps 17] [--strict] [--report out.json]
  python arabic_qa.py en.srt ar.srt  (timed mode: reading speed checked per cue, gate G9)

Gates (see references/ai-arabic-mistakes.md): G1 structure, G2 numbers, G3 terms,
G4 punctuation, G5 script hygiene, G6 orthography, G7 AI-tell phrases, G8 register,
G9 readability. G10 (native reader + back-translation) is manual and never passed by this script.
Exit code: 0 = all automated gates PASS (WARN passes unless --strict), 1 = FAIL.
"""
import argparse
import json
import re
import sys

ARABIC = re.compile(r"[؀-ۿ]")
ARABIC_INDIC = re.compile(r"[٠-٩۰-۹]")
HARAKAT = re.compile(r"[ً-ْٰ]")
DIGIT_MAP = {**{ord(c): str(i) for i, c in enumerate("٠١٢٣٤٥٦٧٨٩")},
             **{ord(c): str(i) for i, c in enumerate("۰۱۲۳۴۵۶۷۸۹")}}
NUM = re.compile(r"\d+(?:[.,]\d+)?")
LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z'-]*")
TOKEN_SPLIT = re.compile(r"[\s،؟!.…:;\"'“”«»()\[\]—–\-]+")
TIME = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)")
ORTHO = re.compile(r"(?<!\w)(انا|الى|اكثر|افضل|اجمل|اننا|انكم|انتم|لانه|لان)(?!\w)")

GATES = {
    "G1": "structure", "G2": "numbers", "G3": "brand and terms",
    "G4": "punctuation", "G5": "script hygiene", "G6": "orthography",
    "G7": "AI-tell phrases", "G8": "register", "G9": "readability",
}
MANUAL_GATES = {"G10": "native reader + back-translation (manual)"}

MSA_MARKERS = {"لذلك", "ليس", "نحن", "بل", "ونحن", "فحسب", "بأن", "لنُعفيك"}
KHALEEJI_MARKERS = {"وياك", "وياها", "وياه", "عشان", "شي", "مو", "وايد", "لين",
                    "بهالتعقيد", "تبين", "مب", "إحنا", "جي", "بس", "يف", "هالغلط"}
# Normalized (no harakat, no tatweel) phrases typical of machine or stock-AI Arabic.
AI_TELLS = ["في عالم", "في عصرنا", "لا يخفى", "بلا شك", "لا شك أن", "في الختام",
            "في نهاية المطاف", "إطلاق العنان", "تجربة لا تنسى", "تقوم ب", "يعتبر",
            "من أجل أن", "يعد من", "رحلة", "ثورة"]

DEFAULT_KEEP = ["Ducon", "Ducon Outdoor Living", "duconodl.com"]


def norm(s):
    return HARAKAT.sub("", s).replace("ـ", "")


def tokens(text):
    return [t for t in TOKEN_SPLIT.split(text) if t]


def parse_srt(text):
    """Return list of (seconds_start, seconds_end, text) from SRT content."""
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 2:
            continue
        idx = 1 if "-->" not in lines[0] else 0
        if "-->" not in lines[idx]:
            continue
        start_s, end_s = [s.strip() for s in lines[idx].split("-->")]
        cues.append((to_sec(start_s), to_sec(end_s), "\n".join(lines[idx + 1:]).strip()))
    return cues


def to_sec(stamp):
    m = TIME.search(stamp)
    if not m:
        raise ValueError(f"bad timestamp: {stamp}")
    h, mi, s, ms = (int(x) for x in m.groups())
    return h * 3600 + mi * 60 + s + ms / 1000


def check_pair(i, en, ar, keep, errors, warnings, counts):
    def add(gate, level, msg):
        (errors if level == "ERROR" else warnings).append(f"{gate} cue {i}: {msg}")

    brand_only = en.rstrip(".") in keep
    nar = norm(ar)

    # G1 structure
    if not brand_only and not ARABIC.search(ar):
        add("G1", "ERROR", "no Arabic letters in the Arabic line")
    if ar.endswith(("لـ", "ـ")) or re.search(r"\s(لـ|الـ)$", ar):
        add("G1", "ERROR", "line ends in an unfinished word or placeholder")

    # G2 numbers
    if ARABIC_INDIC.search(ar):
        add("G2", "WARN", "Eastern Arabic-Indic digits (Ducon default is Western numerals)")
    ar_digits = ar.translate(DIGIT_MAP)
    for n in NUM.findall(en):
        if n not in ar_digits and n.replace(",", "") not in ar_digits:
            add("G2", "ERROR", f"number {n} in English not found in Arabic")

    # G3 brand and terms
    for k in keep:
        if k in en and k not in ar:
            add("G3", "ERROR", f"brand/term '{k}' from English missing in Arabic")

    # G4 punctuation
    if "," in ar or "?" in ar:
        add("G4", "ERROR", "English comma or question mark in Arabic (use ، and ؟)")
    if re.search(r"\s[،؟]", ar):
        add("G4", "WARN", "space before Arabic comma or question mark")
    if re.search(r"[،؟]{2,}|\.{4,}|  +", ar):
        add("G4", "WARN", "doubled punctuation or double space")
    if ar != ar.strip():
        add("G4", "WARN", "leading or trailing whitespace")

    # G5 script hygiene
    if re.search(r"[؀-ۿ]ـ+[؀-ۿ]", ar):
        add("G5", "ERROR", "tatweel (ـ) stretching a word; remove it")
    words = nar.split()
    for a, b in zip(words, words[1:]):
        if a == b and len(a) > 1:
            add("G5", "ERROR", f"repeated word '{a}'")
    if len(HARAKAT.findall(ar)) >= 6:
        add("G5", "WARN", "heavy diacritics; keep only those needed for pronunciation")
    for w in LATIN_WORD.findall(ar):
        if not any(w in k.split() for k in keep):
            add("G5", "WARN", f"Latin word '{w}' in Arabic line (check it is intended)")
    if en.count('"') % 2 or en.count("“") != en.count("”"):
        warnings.append(f"G5 cue {i}: unbalanced quotes in English")

    # G6 orthography (clear hamza omissions only; others are manual)
    for m in ORTHO.findall(nar):
        add("G6", "ERROR", f"hamza missing in '{m}'")

    # G7 AI-tell phrases
    for t in AI_TELLS:
        if t in nar:
            add("G7", "WARN", f"AI-typical phrase '{t}'; rewrite around the meaning (SKILL section 9)")

    # G8 register
    toks = set(tokens(ar))
    msa = len(toks & MSA_MARKERS)
    kh = len(toks & KHALEEJI_MARKERS)
    counts[0] += msa
    counts[1] += kh
    if msa and kh:
        add("G8", "WARN", "mixed register (MSA and Khaleeji markers in one line)")

    # G9 readability
    if len(ar.split()) > 28:
        add("G9", "WARN", f"long line ({len(ar.split())} words); split for voiceover")
    if re.match(r"و\s", ar):
        add("G9", "WARN", "starts with 'و'; prefer a logical connector such as لذلك")


def check(pairs, keep, max_cps, timed):
    """pairs: list of (en, ar) or (en, ar, duration) when timed. Returns (errors, warnings, counts)."""
    errors, warnings, counts = [], [], [0, 0]
    for i, pair in enumerate(pairs, start=1):
        en, ar = pair[0].strip(), pair[1].strip()
        if not en and not ar:
            continue
        if en and not ar:
            errors.append(f"G1 cue {i}: Arabic missing")
            continue
        if ar and not en:
            warnings.append(f"G1 cue {i}: Arabic has no English source")
            continue
        check_pair(i, en, ar, keep, errors, warnings, counts)
        if timed:
            dur = pair[2]
            if dur <= 0:
                errors.append(f"G9 cue {i}: zero or negative duration")
            else:
                cps = len(re.sub(r"\s", "", ar)) / dur
                if cps > max_cps:
                    warnings.append(f"G9 cue {i}: {cps:.1f} chars/sec (limit {max_cps}); shorten or extend the cue")
    if counts[0] and counts[1]:
        warnings.append(f"G8 file: mixed register overall (MSA markers {counts[0]}, Khaleeji markers {counts[1]}); pick one per SKILL section 3")
    return errors, warnings, counts


def gate_summary(errors, warnings, strict):
    summary = {}
    for g, name in GATES.items():
        e = sum(1 for x in errors if x.startswith(g + " "))
        w = sum(1 for x in warnings if x.startswith(g + " "))
        status = "FAIL" if e or (strict and w) else "WARN" if w else "PASS"
        summary[g] = {"name": name, "status": status, "errors": e, "warnings": w}
    return summary


def main():
    p = argparse.ArgumentParser()
    p.add_argument("en")
    p.add_argument("ar")
    p.add_argument("--keep", action="append", default=None,
                   help="term that must appear as written; repeat for more (defaults always apply)")
    p.add_argument("--max-cps", type=float, default=17.0)
    p.add_argument("--strict", action="store_true", help="treat warnings as failures")
    p.add_argument("--report", help="write machine-readable results to this JSON file")
    a = p.parse_args()
    keep = list(dict.fromkeys(DEFAULT_KEEP + (a.keep or [])))

    with open(a.en, encoding="utf-8-sig") as f:
        en_text = f.read()
    with open(a.ar, encoding="utf-8-sig") as f:
        ar_text = f.read()

    timed = a.en.lower().endswith(".srt") and a.ar.lower().endswith(".srt")
    if timed:
        en_cues, ar_cues = parse_srt(en_text), parse_srt(ar_text)
        if len(en_cues) != len(ar_cues):
            print(f"ERROR G1 cue count differs: EN {len(en_cues)} vs AR {len(ar_cues)}")
            sys.exit(1)
        pairs = [(e[2], r[2], e[1] - e[0]) for e, r in zip(en_cues, ar_cues)]
    else:
        en_lines, ar_lines = en_text.splitlines(), ar_text.splitlines()
        if len(en_lines) != len(ar_lines):
            print(f"ERROR G1 line count differs: EN {len(en_lines)} vs AR {len(ar_lines)}")
            sys.exit(1)
        pairs = list(zip(en_lines, ar_lines))

    errors, warnings, (msa, kh) = check(pairs, keep, a.max_cps, timed)
    for e in errors:
        print("ERROR " + e)
    for w in warnings:
        print("WARN  " + w)
    print()
    summary = gate_summary(errors, warnings, a.strict)
    for g, s in summary.items():
        print(f"{g}  {s['name']:<18} {s['status']:<5} ({s['errors']} error, {s['warnings']} warning)")
    for g, name in MANUAL_GATES.items():
        print(f"{g}  {name:<18} MANUAL (not checked by script)")
    failed = any(s["status"] == "FAIL" for s in summary.values())
    label = "DRAFT" if failed else "GATES-PASSED (pending G10 before BACK-CHECKED / NATIVE APPROVED)"
    print(f"OVERALL: {'FAIL' if failed else 'PASS'}  |  status: {label}  |  MSA markers {msa}, Khaleeji markers {kh}")

    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            json.dump({"en": a.en, "ar": a.ar, "overall": "FAIL" if failed else "PASS",
                       "status": label, "gates": summary, "manual_gates": MANUAL_GATES,
                       "errors": errors, "warnings": warnings}, f, ensure_ascii=False, indent=2)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
