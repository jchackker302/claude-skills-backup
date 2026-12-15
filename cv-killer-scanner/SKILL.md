---
name: cv-killer-scanner
description: Scans a CV (PDF, DOCX, MD) against 250+ known ATS/AI rejection killers across 21 categories. Reports every hit with severity (FATAL / HIGH / MEDIUM / LOW), exact line/location, and fix recommendation. Optionally auto-fixes safe issues. Trigger on /cv-killer-scanner, "scan my cv", "check cv for killers", "ats audit", "why is my cv getting rejected", "cv pass rate", "fix my cv". Built from full corpus of ATS parser behavior (Sovren, Daxtra, RChilli, Textkernel, Affinda), enterprise ATS quirks (Workday, Taleo, SuccessFactors, Greenhouse, Lever, iCIMS, Eightfold, Paradox), AI scoring layers (semantic match, predicted retention, AI-content detection), and UAE/MENA-specific filters (Emiratization, DataFlow, Bayt blacklists, photo/marital/visa fields).
---

# CV KILLER SCANNER

Scan CV → report every rejection trigger → optionally fix.

## When to invoke
- User says: "scan my cv", "audit my cv", "check cv", "fix my cv", "why is my cv being rejected"
- User runs: `/cv-killer-scanner [path]`
- Before any job application (proactive)
- After any CV edit (verify no new killers introduced)

## Inputs
- CV file path (PDF / DOCX / MD / TXT)
- Optional: JD path or pasted JD (enables match-score + keyword gap)
- Optional: target ATS (workday/taleo/greenhouse/lever/icims/auto) — adjusts weighting
- Optional: target country (uae/usa/eu/uk/sg) — toggles legal/photo/marital rules

Default CV path: `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\cvs\jayson-cadiz-cv-ATS.pdf`
Default MD source: `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\cvs\MASTER-CV.md`

## Pipeline

1. **Ingest** — extract text, metadata, structure, fonts, images, links via `scanner.py`
2. **Parse** — detect sections, dates, companies, titles, skills (mimic Sovren/RChilli)
3. **Run all 21 killer modules** in parallel
4. **Score** — composite kill probability 0–100
5. **Report** — Markdown report sorted by severity
6. **Fix** (if `--fix`) — auto-rewrite safe items, surface unsafe ones for approval

## 21 Killer Modules (each = one check class)

| # | Module | Checks |
|---|---|---|
| 1 | file_format | extension, size, encryption, OCR layer, PDF version, image-only |
| 2 | layout | columns, tables, text boxes, headers/footers, fonts, font size |
| 3 | structure | section headers, order, date format, chronology, gaps |
| 4 | keyword_match | JD vs CV TF-IDF, semantic cosine, acronym pair, recency decay |
| 5 | experience | years total, per-skill years, tenure avg, hops, regression |
| 6 | education | degree level, accreditation, year, GPA, country recognition |
| 7 | legal_identity | visa, nationality, age, dates, sanctions, blacklist hash |
| 8 | duplicate_fraud | AI-content score, plagiarism, stylometry, photo match |
| 9 | application_form | knockout, salary band, location, languages, license |
| 10 | behavioral_signal | email domain, phone type, LinkedIn presence, portfolio live |
| 11 | cover_letter | AI tells, em-dash density, length, generic phrases |
| 12 | assessment | reserved (live test integration) |
| 13 | video_interview | reserved |
| 14 | social_osint | flags reserved |
| 15 | prompt_injection | white text, invisible unicode, embedded JS, hidden text |
| 16 | metadata | author, software, edit count, template fingerprint |
| 17 | cultural_fit | tone match, regional spelling, register |
| 18 | recruiter_manual | clichés, skill bars, objective statement, "familiar with" |
| 19 | sector_specific | UAE auto/luxury/finance/healthcare/tech overlays |
| 20 | system_level | role status, posting age (when JD provided) |
| 21 | hidden_signals | metadata, file fingerprint, behavioral inference |

## Severity model

- **FATAL** — auto-rejection guaranteed. Fix before any submission.
- **HIGH** — score drops below typical 0.72 threshold. Fix.
- **MEDIUM** — penalty applied; reduces shortlist odds.
- **LOW** — cosmetic / preference; fix if time.

## Hard rule — locked from CLAUDE.md
- **NO SILENT CV CHANGES.** Skill must propose fixes, state what + why, get explicit "go" before any write.
- Backup CV before any auto-fix: `versions/cv-pre-fix-{timestamp}.{ext}`.
- Never invent employment, dates, skills, degrees. Only restructure / rephrase / format.
- Never alter Jayson's writing voice locked rules (see [[jayson_writing_voice_locked]]).
- Never remove "English is second language" framing (see [[rule_language_phrasing]]).

## Commands

```
/cv-killer-scanner                          # scan default CV, no fix
/cv-killer-scanner <path>                   # scan specific CV
/cv-killer-scanner --jd <jd_path>           # scan + JD match
/cv-killer-scanner --fix                    # propose fixes, ask approval
/cv-killer-scanner --report-only            # markdown report, no fix
/cv-killer-scanner --ats workday            # bias rules to specific ATS
/cv-killer-scanner --country uae            # UAE rule overlay
```

## Run

```bash
python C:/Users/jayso/.claude/skills/cv-killer-scanner/scanner.py \
  --cv "<path>" \
  [--jd "<path>"] \
  [--fix] \
  [--ats workday] \
  [--country uae] \
  --out "C:/Users/jayso/Desktop/BOILER-ROOM/06-DAILY-LOG/cv-scan-{timestamp}.md"
```

## Output format

```md
# CV KILLER SCAN — {filename}
Scanned: {timestamp}  |  ATS: {target}  |  Country: {country}
Composite kill risk: {0-100}/100  →  {PASS / RISKY / WILL FAIL}

## FATAL ({n})
- [F-01] {killer_id} — {short} → {fix}
  - Location: {section/line}
  - Why: {1-line rationale}

## HIGH ({n})
...

## MEDIUM ({n})
...

## LOW ({n})
...

## KEYWORD GAP (if JD provided)
Missing must-haves: [...]
Missing nice-to-haves: [...]
Match score: {0-100}%

## PROPOSED FIXES
1. {file}: {before} → {after}   [SAFE / NEEDS APPROVAL]
...
```

## Output location
- Report: `C:\Users\jayso\Desktop\BOILER-ROOM\06-DAILY-LOG\cv-scan-{YYYYMMDD-HHMM}.md`
- Backup: `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\cvs\versions\cv-pre-fix-{timestamp}.{ext}`

## Verification (skill's own quality gate)
After fix: re-run scanner. Composite risk must drop. If not → revert from backup.

## Dependencies
- Python 3.10+
- `pip install pypdf pdfplumber python-docx reportlab regex langdetect`
- Optional: `pip install sentence-transformers` for semantic JD match
- Optional: `originality.ai` / `gptzero` API key for AI-content score (else uses local heuristic)

## Killer corpus reference
Full 250+ killer list in `killers.json` (this folder). Each entry:
```json
{
  "id": "F-LAYOUT-COLUMNS",
  "category": "layout",
  "severity": "FATAL",
  "name": "Multi-column layout",
  "detect": "regex|heuristic|llm",
  "rule": "...",
  "fix": "...",
  "ats_affected": ["workday", "taleo"],
  "country_scope": "*"
}
```

## Skill version
v1.0 — 2026-05-22 — initial. Covers killers from corpus parts 1 + 2 + "all killers" list (21 categories, 250+ items).
