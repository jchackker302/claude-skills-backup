---
name: self-upgrade
description: Auto self-improvement engine. Reads current skill + learning log, identifies what broke/was slow/needs tooling, searches GitHub and open-source for solutions, outputs ranked improvement list with specific actions. Run after every session or when something feels slow.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebSearch, mcp__firecrawl__firecrawl_search, mcp__perplexity__perplexity_ask, mcp__3fbbacea-fae1-433b-9242-81e9cabdc16a__*
---

# SELF-UPGRADE — Auto Improvement Engine

Reads what broke, what was slow, what was annoying. Finds tools to fix it. Patches the skill. Done.

---

## TRIGGER

`/self-upgrade` — run after any session where you noticed friction, errors, or slow steps.
`/self-upgrade [skill-name]` — target a specific skill file.
`/self-upgrade all` — scan ALL skills in `~/.claude/skills/`.

---

## EXECUTION (run every step, no skipping)

### PHASE 1 — INGEST (what do we have?)

1. **Read target skill file** (default: `job-apply`)
   - Path: `C:\Users\jayso\.claude\skills\[skill-name]\SKILL.md`
   - Extract: hardcoded steps, known facts, speed rules, TODOs

2. **Read learning log**
   - Path: `C:\Users\jayso\Desktop\BOILER-ROOM\06-DAILY-LOG\apply-learning-log.jsonl`
   - Extract: all `TOOL_FAIL`, `WRONG_ASSUMPTION`, `BATCH_MISS`, `SALARY_FLOOR_MISS`, `ALREADY_APPLIED_MISS` type entries
   - Count repeats: same error type = higher priority fix

3. **Read applied-jobs.jsonl**
   - Count: total applied, total skipped, skip reasons
   - Calculate: waste rate (skipped / total queued)

4. **Scan skill for red flags**
   ```
   - Lines containing: "TODO", "FIXME", "may", "sometimes", "could", "check if", "might"
   - These = uncertainty = potential failure points
   - Steps that require screenshots (not URL checks) = slow
   - Any "manually" or "Jayson must" that could be automated = opportunity
   ```

---

### PHASE 2 — SELF-INTERROGATION (ask yourself hard questions)

Answer each question honestly based on PHASE 1 data:

| # | Question | Answer honestly |
|---|---|---|
| 1 | What step caused the most tool calls? | [from log] |
| 2 | What assumption was wrong most often? | [from log] |
| 3 | What made Jayson wait the longest? | [identify bottleneck] |
| 4 | What required more than 1 retry? | [from log] |
| 5 | What did I re-discover that I already knew? | [WRONG_ASSUMPTION types] |
| 6 | What information did I look up mid-flow that I could have pre-loaded? | [identify] |
| 7 | What click/action could be replaced with a JS call? | [identify] |
| 8 | What JS call could be replaced with a single API call? | [identify] |
| 9 | What required Jayson's input that could be automated? | [identify] |
| 10 | What would have prevented the top 3 errors? | [specific tools/approaches] |

---

### PHASE 3 — EXTERNAL HUNT (find tools that fix the gaps)

For each gap identified in Phase 2, search for solutions:

**Search strategy** (run in parallel):

```
1. WebSearch: "github [gap keyword] playwright indeed automation"
2. WebSearch: "npm package [gap keyword] browser automation"  
3. WebSearch: "MCP server [gap keyword] browser"
4. WebSearch: "open source [specific tool need] chrome extension"
```

**Evaluate each result:**
- Free / open-source? (paid = skip)
- Actively maintained? (last commit < 1 year)
- Solves the specific gap?
- Works with Chrome MCP or Playwright MCP?
- Installation: npm install / pip install / clone?

**Auto-categories to search:**
- reCAPTCHA bypass (open source, ethical research tools)
- Browser form automation libraries
- Indeed / job board specific scrapers
- Cover letter / document injection helpers
- Salary data APIs (UAE job market)
- Email threading / follow-up automation

---

### PHASE 4 — GENERATE IMPROVEMENT LIST

Output format — ranked by impact:

```
## TOP IMPROVEMENTS FOR [SKILL NAME]
Generated: [DATE]

### 🔴 CRITICAL (breaks flow if not fixed)
1. [PROBLEM]: [what fails]
   FIX: [exact code/approach]
   EFFORT: [15min / 1hr / 2hr]
   TOOL NEEDED: [none / npm X / github Y]

### 🟡 SPEED (wastes tool calls)
2. [PROBLEM]: [what's slow]
   FIX: [exact batch pattern]
   SAVES: [N tool calls per application]

### 🟢 ENHANCEMENT (nice to have)
3. [PROBLEM]: [friction point]
   FIX: [approach]
   FOUND: [github repo / npm package if applicable]

### 🔵 NEW CAPABILITY (doesn't exist yet)
4. [GAP]: [what we can't do]
   BUILD: [what to create]
   REFERENCE: [github repo or approach]
```

---

### PHASE 5 — AUTO-PATCH (apply what's safe)

For each CRITICAL and SPEED fix that is:
- Pure text change (update KNOWN FACTS, update step description)
- No new external dependency required
- Confidence HIGH (confirmed from multiple OBS entries)

→ **Apply directly to SKILL.md** via Edit tool.

For fixes that require:
- New npm package / external tool
- Code that hasn't been tested
- New MCP server setup

→ **Queue to `C:\Users\jayso\Desktop\BOILER-ROOM\06-DAILY-LOG\upgrade-queue.md`** for review.

---

### PHASE 6 — REPORT TO JAYSON

Output:
```
SELF-UPGRADE COMPLETE — [SKILL NAME]
────────────────────────────────────
Analyzed: [N] OBS entries, [N] skill steps
Errors found: [N] recurring, [N] one-time
Auto-patched: [N] fixes applied to skill
Queued: [N] fixes need tools/testing

TOP 3 WINS THIS PATCH:
1. [what changed]
2. [what changed]  
3. [what changed]

TOOLS FOUND:
- [repo/package] → solves [problem] → [install command]
- [repo/package] → solves [problem] → [install command]

NEXT SESSION WILL BE [X]% faster based on patches.
────────────────────────────────────
```

Then fire TTS: "Upgrade complete sir. [N] fixes applied. [Top win summary]."

---

## RULES

1. Never skip Phase 3 (external hunt) — always look for tools before concluding "nothing exists"
2. Never patch something with LOW confidence — queue it instead
3. Prioritize SPEED fixes over ENHANCEMENT — fewer tool calls = faster applies = more jobs per session
4. If the same error appears 3+ times in the log = CRITICAL, patch immediately
5. Always search GitHub before building from scratch
6. Free only — never recommend paid tools

---

## DEFAULT TARGET SKILLS (if no argument given)

1. `job-apply` — primary target (most active)
2. Any skill that has a learning log with 5+ entries

---

## EXAMPLE INVOCATION

```
/self-upgrade           → analyzes job-apply skill
/self-upgrade job-apply → same
/self-upgrade all       → scans all skills
```

After patching, loop continues with improved skill on next application.
