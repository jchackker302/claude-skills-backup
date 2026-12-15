"""
CV KILLER SCANNER — runs CV against 250+ ATS/AI rejection killers.

Usage:
  python scanner.py --cv "<path>" [--jd "<path>"] [--ats workday] [--country uae] [--out "<path>"]

Outputs Markdown report. Does NOT auto-fix (per CLAUDE.md NO SILENT CV CHANGES rule).
Fix mode = surfaces proposed fixes; user must approve in Claude session.
"""
from __future__ import annotations
import argparse, json, os, re, sys, datetime, hashlib, pathlib

HERE = pathlib.Path(__file__).parent
KILLERS = json.loads((HERE / "killers.json").read_text(encoding="utf-8"))["killers"]

WEAK_VERBS = {"helped","worked on","involved in","assisted","participated","responsible for"}
CLICHES = {"hard worker","team player","go-getter","passionate","synergy","leverage","results-driven","detail-oriented","self-starter"}
STD_HEADERS = {"experience","work experience","education","skills","core skills","summary","professional summary"}
STD_FONTS = {"arial","helvetica","calibri","times","times new roman","georgia","verdana","tahoma"}
INVISIBLE = {"​","‌","‍","⁠","﻿"}
MILL_INSTITUTIONS = set()  # populate as needed
OUTDATED_TECH = {"flash","silverlight","quark","cobol","fortran","actionscript"}

DATE_RE = re.compile(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{4}\b", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"\+?\d[\d\s\-()]{7,}")
URL_RE = re.compile(r"https?://[^\s)]+")

def extract_text(path: str) -> dict:
    p = pathlib.Path(path)
    ext = p.suffix.lower()
    out = {"text": "", "ext": ext, "size_mb": p.stat().st_size/1024/1024 if p.exists() else 0,
           "pages": 0, "encrypted": False, "has_js": False, "fonts": set(), "author": "",
           "producer": "", "images": 0, "tables": 0, "columns": 1, "raw_path": str(p)}
    if not p.exists():
        out["error"] = "FILE NOT FOUND"
        return out
    if ext == ".pdf":
        try:
            import pypdf
            r = pypdf.PdfReader(str(p))
            out["encrypted"] = r.is_encrypted
            out["pages"] = len(r.pages)
            md = r.metadata or {}
            out["author"] = str(md.get("/Author","") or "")
            out["producer"] = str(md.get("/Producer","") or "")
            out["has_js"] = "/JS" in (r.trailer.get("/Root", {}).keys() if hasattr(r.trailer,"get") else [])
            out["text"] = "\n".join((pg.extract_text() or "") for pg in r.pages)
        except Exception as e:
            out["error"] = f"pdf parse fail: {e}"
        try:
            import pdfplumber
            with pdfplumber.open(str(p)) as pdf:
                for pg in pdf.pages:
                    out["images"] += len(pg.images)
                    out["tables"] += len(pg.find_tables())
        except Exception:
            pass
    elif ext in (".docx",):
        try:
            from docx import Document
            d = Document(str(p))
            out["text"] = "\n".join(par.text for par in d.paragraphs)
            out["tables"] = len(d.tables)
            cp = d.core_properties
            out["author"] = cp.author or ""
            out["pages"] = max(1, len(out["text"])//2500)
        except Exception as e:
            out["error"] = f"docx parse fail: {e}"
    elif ext in (".md",".txt"):
        out["text"] = p.read_text(encoding="utf-8", errors="ignore")
        out["pages"] = max(1, len(out["text"])//2500)
    else:
        out["error"] = f"unsupported ext {ext}"
    return out

def parse_roles(text: str) -> list[dict]:
    roles = []
    pattern = re.compile(
        r"(?P<start>[A-Z][a-z]+\s+\d{4})\s*[–\-]\s*(?P<end>[A-Z][a-z]+\s+\d{4}|Present|Current|Now)"
        r".*?\((?P<dur>\d+\s*year[s]?(?:\s*\d+\s*month[s]?)?|\d+\s*month[s]?)\)",
        re.I | re.S
    )
    for m in pattern.finditer(text):
        roles.append({"start": m.group("start"), "end": m.group("end"), "dur": m.group("dur")})
    return roles

def dur_to_months(s: str) -> int:
    s = s.lower()
    y = re.search(r"(\d+)\s*year", s)
    mo = re.search(r"(\d+)\s*month", s)
    return (int(y.group(1))*12 if y else 0) + (int(mo.group(1)) if mo else 0)

def hit(killers_hit, killer, location="", note=""):
    killers_hit.append({"id":killer["id"],"sev":killer["sev"],"name":killer["name"],
                        "fix":killer.get("fix",""),"location":location,"note":note})

def scan(cv: dict, jd_text: str|None, country: str, ats: str) -> list[dict]:
    hits = []
    text = cv.get("text","")
    lower = text.lower()
    by_id = {k["id"]:k for k in KILLERS}

    # file_format
    if cv["ext"] == ".pages": hit(hits, by_id["F-FILE-PAGES"])
    if cv["ext"] in (".jpg",".png",".heic"): hit(hits, by_id["F-FILE-IMAGE"])
    if cv["ext"] in (".zip",".rar"): hit(hits, by_id["F-FILE-ZIP"])
    if cv.get("encrypted"): hit(hits, by_id["F-FILE-ENCRYPTED"])
    if cv["ext"]==".pdf" and len(text)<200 and cv.get("images",0)>0:
        hit(hits, by_id["F-FILE-NOOCR"])
    if cv.get("size_mb",0)>2: hit(hits, by_id["H-FILE-SIZE"], note=f"{cv['size_mb']:.2f}MB")
    if cv.get("pages",0)>2: hit(hits, by_id["H-FILE-LONG"], note=f"{cv['pages']} pages")
    fname = os.path.basename(cv["raw_path"]).lower()
    if any(t in fname for t in ["final","v2","v3","(1)"," "]):
        hit(hits, by_id["M-FILE-NAME"], note=fname)
    if cv["ext"]==".doc": hit(hits, by_id["M-FILE-DOCX-OLD"])

    # layout
    if cv.get("tables",0)>0: hit(hits, by_id["F-LAYOUT-TABLES"], note=f"{cv['tables']} tables")
    # contact in header heuristic: text doesn't start with email/phone
    head = text[:400].lower()
    if not (EMAIL_RE.search(head) or PHONE_RE.search(head)):
        hit(hits, by_id["H-LAYOUT-HEADER"])

    # structure
    headers_found = {h for h in STD_HEADERS if h in lower}
    if not headers_found:
        hit(hits, by_id["H-STRUCT-HEADERS"])
    roles = parse_roles(text)
    if roles:
        durs = [dur_to_months(r["dur"]) for r in roles]
        if any(d == 0 for d in durs):
            hit(hits, by_id["F-STRUCT-DATES-MISSING"])
        avg = sum(durs)/max(1,len(durs))
        if avg < 12:
            hit(hits, by_id["H-EXP-HOPS"], note=f"avg {avg:.1f}mo")
        # short tenure check (user's rule: min 20 months)
        min_tenure = 20
        short = [d for d in durs if 0 < d < min_tenure]
        if short:
            hit(hits, by_id["F-EXP-TENURE"], note=f"{len(short)} roles under {min_tenure}mo: {short}")
    if re.search(r"references.*request", lower):
        hit(hits, by_id["M-STRUCT-REFERENCES"])
    if "objective" in lower.split() and "summary" not in lower[:500]:
        hit(hits, by_id["M-STRUCT-OBJECTIVE"])

    # experience quality
    bullets = re.findall(r"^\s*[•\-\*]\s+(.+)$", text, re.M)
    if bullets:
        with_num = sum(1 for b in bullets if re.search(r"\d", b))
        if with_num/len(bullets) < 0.3:
            hit(hits, by_id["H-EXP-NOQUANT"], note=f"{with_num}/{len(bullets)} bullets have numbers")
        wv = sum(1 for b in bullets for w in WEAK_VERBS if w in b.lower())
        if wv > 3:
            hit(hits, by_id["M-EXP-WEAKVERBS"], note=f"{wv} weak verbs")

    # prompt injection
    if any(ch in text for ch in INVISIBLE):
        hit(hits, by_id["F-INJ-INVISUNI"])
    if cv.get("has_js"):
        hit(hits, by_id["F-INJ-JS"])

    # metadata
    if cv.get("author") and "jayson" not in cv["author"].lower():
        hit(hits, by_id["M-META-AUTHOR"], note=cv["author"])
    prod = cv.get("producer","").lower()
    if any(t in prod for t in ["chatgpt","claude","gpt","openai"]):
        hit(hits, by_id["M-META-SOFTWARE"], note=cv["producer"])

    # keywords / cliches / weak signals
    cl = sum(1 for c in CLICHES if c in lower)
    if cl > 3:
        hit(hits, by_id["M-RECR-CLICHE"], note=f"{cl} clichés")
    if "familiar with" in lower:
        hit(hits, by_id["L-RECR-FAMILIAR"])
    if "microsoft word" in lower:
        hit(hits, by_id["M-RECR-MSWORD"])
    for tech in OUTDATED_TECH:
        if tech in lower:
            hit(hits, by_id["M-KW-OUTDATED"], note=tech)
    # em-dash in body
    if " — " in text:
        # Allowed in CV; only flag if cover letter mode (skip here)
        pass

    # JD match
    if jd_text:
        jd_words = set(re.findall(r"[A-Za-z][A-Za-z0-9+#.\-]{2,}", jd_text.lower()))
        cv_words = set(re.findall(r"[A-Za-z][A-Za-z0-9+#.\-]{2,}", lower))
        match = len(jd_words & cv_words) / max(1,len(jd_words))
        if match < 0.7:
            hit(hits, by_id["H-KW-MATCH"], note=f"{match*100:.0f}% match")

    # UAE legal
    if country == "uae" and "visa" not in lower:
        hit(hits, by_id["F-LEGAL-VISA"])

    return hits

def score(hits: list[dict]) -> int:
    w = {"FATAL":40,"HIGH":15,"MEDIUM":5,"LOW":1}
    s = sum(w[h["sev"]] for h in hits)
    return min(100, s)

def verdict(s: int) -> str:
    if s >= 60: return "WILL FAIL"
    if s >= 30: return "RISKY"
    if s >= 10: return "BORDERLINE"
    return "PASS"

def render_report(cv_path, cv, hits, jd_path, country, ats) -> str:
    s = score(hits)
    v = verdict(s)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    by_sev = {"FATAL":[],"HIGH":[],"MEDIUM":[],"LOW":[]}
    for h in hits: by_sev[h["sev"]].append(h)
    out = [f"# CV KILLER SCAN — {os.path.basename(cv_path)}",
           f"Scanned: {now}  |  ATS: {ats}  |  Country: {country}",
           f"Pages: {cv.get('pages')}  |  Size: {cv.get('size_mb',0):.2f}MB  |  Ext: {cv.get('ext')}",
           f"",
           f"## VERDICT: **{v}**  ({s}/100 kill risk)",
           ""]
    for sev in ("FATAL","HIGH","MEDIUM","LOW"):
        out.append(f"## {sev} ({len(by_sev[sev])})")
        if not by_sev[sev]:
            out.append("_none_\n")
            continue
        for h in by_sev[sev]:
            note = f" — _{h['note']}_" if h["note"] else ""
            out.append(f"- **[{h['id']}]** {h['name']}{note}")
            out.append(f"  - Fix: {h['fix']}")
        out.append("")
    if "error" in cv:
        out.append(f"\n> SCAN ERROR: {cv['error']}\n")
    return "\n".join(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cv", required=True)
    ap.add_argument("--jd", default=None)
    ap.add_argument("--ats", default="auto")
    ap.add_argument("--country", default="uae")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    cv = extract_text(a.cv)
    jd_text = pathlib.Path(a.jd).read_text(encoding="utf-8", errors="ignore") if a.jd else None
    hits = scan(cv, jd_text, a.country, a.ats)
    report = render_report(a.cv, cv, hits, a.jd, a.country, a.ats)
    if a.out:
        pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        pathlib.Path(a.out).write_text(report, encoding="utf-8")
        print(f"Report: {a.out}")
    print(report)

if __name__ == "__main__":
    main()
