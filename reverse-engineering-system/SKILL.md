---
name: reverse-engineering-system
description: Universal rigor framework for reverse-engineering ANY source — a video, a competitor's product/funnel, a codebase, a document, a business model, a design system, an ad campaign, a physical product. Use whenever Jayson wants to understand HOW something was made/works well enough to rebuild, replicate, or compete with it — "ireverse engineer mo", "paano ginawa ito", "suriin mo kung paano gumagana ito", "i-decode mo itong [video/site/funnel/product/system]". This is the METHODOLOGY/quality-control LAYER, not a domain analyst itself: `SOURCE → REVERSE-ENGINEERING SYSTEM → DOMAIN SKILL → OUTPUT`. It owns the INGEST → INVENTORY → MAP → VALIDATE → PACKAGE scaffolding, SOURCE_LOCK, the registry, evidence-vs-inference labeling, confidence levels, continuity checks, and the reconstruction test; a domain-specific skill (`video-reverse-engineer` for video → SHOT_SPEC, a future `web-reverse-engineer` for sites → COMPONENT_SPEC, a future `project-reverse-engineer` for codebases/projects → PROJECT_SPEC) plugs in for the actual DECOMPOSE/EXTRACT/RECONSTRUCT domain expertise. Always load this skill first for any reverse-engineering task, then dispatch to (or create) the matching domain skill.
---

# Reverse-Engineering System

## Why this exists
Reverse-engineering fails silently in one specific way: a plausible-sounding guess gets written down next to a verified fact, with nothing distinguishing them. By the time the output is used to rebuild something, nobody can tell which parts are load-bearing (actually observed in the source) and which parts are filler (assumed because they seemed reasonable). This skill makes that distinction structural, not a matter of remembering to be careful.

## Architecture: methodology layer + domain skills

**This skill is not a domain analyst.** It never itself decides "this is a 35mm lens shot" or "this button uses a debounced handler" — that judgment belongs to a domain skill. What this skill owns is the discipline those judgments have to be delivered through, so that a video analysis and a website analysis and a codebase analysis all come out with the same guarantees: traceable to source, labeled evidence vs inference, confidence-rated, and reconstruction-tested.

```
SOURCE  →  REVERSE-ENGINEERING SYSTEM  →  DOMAIN SKILL  →  OUTPUT
video   →       (this skill)           → video-reverse-engineer  → SHOT_SPEC
website →       (this skill)           → web-reverse-engineer*   → COMPONENT_SPEC
project →       (this skill)           → project-reverse-engineer* → PROJECT_SPEC
(*not built yet — create on demand from the Domain Skill Contract below)
```

**Division of labor across the pipeline:**
- **System layer owns** (domain-agnostic, run these exactly the same way regardless of source type): INGEST (SOURCE_LOCK), INVENTORY (the registry), MAP (dependency map + continuity checks), VALIDATE (the reconstruction test), PACKAGE, FINAL AUDIT.
- **Domain skill owns** (source-type-specific expertise plugs in here): DECOMPOSE (which dimensions matter for this source type — camera/lighting for video, DOM/state/props for a component, module/dependency-graph for a codebase) and EXTRACT (the actual domain-expert findings) and RECONSTRUCT (producing the domain's native output format).
- **The contract between them:** a domain skill's DECOMPOSE/EXTRACT/RECONSTRUCT output must still obey the system layer's rules — every finding EVIDENCE- or INFERENCE-labeled, every finding confidence-rated, every claim traceable to a registry ID. A domain skill that skips this is being run outside the system, not inside it — don't let that happen silently.

### Domain Skill Contract (what a new `<domain>-reverse-engineer` skill must do to plug in)
1. **Naming convention:** skill name `<domain>-reverse-engineer` (e.g. `video-reverse-engineer`, `web-reverse-engineer`, `project-reverse-engineer`); output type `<DOMAIN>_SPEC` in caps (e.g. `SHOT_SPEC`, `COMPONENT_SPEC`, `PROJECT_SPEC`) — this is the deliverable's name, referenced consistently in PACKAGE.
2. **Accepts from the system layer:** the INVENTORY registry (IDs + one-line descriptions) for its source type, and the SOURCE_LOCK'd raw material.
3. **Supplies to the system layer:** its own DECOMPOSE dimensions (what sub-parts it looks at per registry ID) and its EXTRACT findings — each already carrying EVIDENCE/INFERENCE + confidence level, not left for the system layer to retrofit.
4. **Returns:** a RECONSTRUCT-stage output shaped as that domain's `_SPEC` (e.g. `video-reverse-engineer` → a shot-by-shot `SHOT_SPEC` + AI-generation prompt scaffold; a hypothetical `web-reverse-engineer` → a `COMPONENT_SPEC` per UI component with markup/state/behavior; a hypothetical `project-reverse-engineer` → a `PROJECT_SPEC` covering architecture, module dependency graph, data flow).
5. **Still subject to:** MAP's continuity checks, VALIDATE's reconstruction test, and FINAL AUDIT — the domain skill doesn't get to skip these because it "already knows" its domain is solid.

If Jayson asks to reverse-engineer a source type with no existing domain skill (a website, a physical product, a business model), either run this skill's generic DECOMPOSE/EXTRACT/RECONSTRUCT directly using source-appropriate dimensions (fine for a one-off), or — if the source type will recur — build the new `<domain>-reverse-engineer` skill against this contract first, then dispatch to it (build it, register it in `SKILLS-INDEX.md`, per LAW #1/LAW 2).

## The pipeline

```
INGEST → INVENTORY → DECOMPOSE → EXTRACT → MAP → RECONSTRUCT → VALIDATE → PACKAGE
```

### 1. INGEST
Bring in the actual source material — nothing else counts yet.
- Identify every source file/artifact (video file, URL, screenshots, exported data, downloaded page, product sample, document).
- Apply **SOURCE_LOCK**: from this point forward, the original source files are the ONLY authority. Not memory of similar things, not training-data assumptions about "how these usually work," not a half-remembered version from earlier in the conversation. If a claim can't be traced back to something in the ingested source, it does not belong in INVENTORY/EXTRACT — it belongs in an explicitly-labeled inference (see step 4).
- Record what you could NOT ingest (paywalled page, video quality too low to read a frame, missing file) — gaps are findings too, not silent omissions.

### 2. INVENTORY
Before analyzing anything, list what's actually there.
- Build a **SHOT/ASSET REGISTRY** — every discrete element gets a stable ID. For a video: every shot/scene. For a product: every component/feature. For a funnel: every page/step. For a codebase: every module/file. Format:

  | ID | Type | Location/Timestamp | One-line description |
  |---|---|---|---|
  | S01 | shot | 0:00–0:03 | Wide establishing, locked camera |
  | F01 | feature | /pricing page | Three-tier pricing table |

- IDs are referenced everywhere downstream (DECOMPOSE, EXTRACT, MAP) instead of re-describing the element each time — this is what keeps later steps traceable back to a specific piece of source.

### 3. DECOMPOSE
Break each registry entry into its constituent parts.
- For each ID, split it into the dimensions relevant to the source type (e.g. video shot → camera/lighting/subject/audio/edit; a funnel step → copy/offer/CTA/design/psychology; a product feature → mechanism/dependencies/UI/data model).
- Don't decompose past the point where you're inventing sub-parts that aren't actually distinguishable in the source — decomposition depth should match what the source actually supports observing.

### 4. EXTRACT
Pull out the specific facts, and **label every single one** as one of:
- **EVIDENCE** — directly observed in the ingested source (a timestamp, a visible UI element, a line of code, a stated price). Cite exactly where (which ID, what timestamp/location).
- **INFERENCE** — a reasonable conclusion that is NOT directly visible but is implied strongly by evidence (e.g. "this is likely rendered server-side because the page has no visible JS framework markers" — reasoned, but not directly observed).
- Never write a finding without one of these two labels. Never let an inference get restated later as if it were evidence — if it gets promoted, that's a specific failure this skill exists to prevent.
- Attach a **CONFIDENCE LEVEL** to every finding, evidence or inference:
  - **HIGH** — directly and unambiguously observed, or inferred from strong, specific evidence.
  - **MEDIUM** — observed but with some ambiguity (low video quality, partial page load, inferred from indirect signals).
  - **LOW** — a guess offered because it's useful to have SOMETHING there, explicitly flagged as weak.
  - A LOW-confidence item must say what evidence would raise its confidence (e.g. "would confirm with a second frame at 0:07" or "would confirm by viewing page source").

### 5. MAP
Build the **DEPENDENCY MAP** — what relies on what.
- Which elements can't be understood/rebuilt without another element already being in place (e.g. Shot S04's lighting only makes sense given S01-S03's established time-of-day arc; Feature F03 depends on the data model established in F01).
- Run **CONTINUITY CHECKS** across three axes and log any breaks found:
  - **Visual continuity** — do elements that should match across the source actually match (same character wardrobe across shots, same brand color across pages, same UI state across screens)?
  - **Temporal continuity** — does the sequence/timing make sense (a video's implied time-of-day arc, a funnel's logical step order, a changelog's chronological consistency)?
  - **Technical continuity** — do the technical facts stay internally consistent (frame rate doesn't change mid-video without a reason, an API's response shape stays consistent, a pricing figure doesn't contradict itself across pages)?
- A continuity break is itself a finding — log it with its own confidence level, don't silently smooth it over when reconstructing.

### 6. RECONSTRUCT
Using ONLY what's in INVENTORY + EXTRACT + MAP, build the reconstruction — a prompt scaffold, a rebuilt page, a replicated feature, a redrawn diagram, whatever the actual deliverable is.
- If a gap shows up here (something the reconstruction needs but EXTRACT didn't capture), that's a signal to go back to EXTRACT/INGEST rather than papering over it with an uncredited assumption. Every new fact introduced at this stage must still get an EVIDENCE/INFERENCE label and a confidence level — RECONSTRUCT doesn't get an exemption from step 4's discipline.

### 7. VALIDATE — the RECONSTRUCTION TEST
Before calling it done, ask directly: **could this actually be rebuilt from the extracted data alone, by someone who never saw the original source?** Not "does this feel complete" — the literal test is whether the registry + extracted facts + dependency map, handed to a third party, are sufficient to reproduce the source's technique/structure/mechanism.
- If the answer is no, identify exactly which piece is missing (an under-specified dimension, a fact that only exists in your head from having "seen" the source, a dependency that wasn't mapped) and go back to fill it — don't ship a reconstruction that secretly depends on tacit knowledge nobody wrote down.
- Re-run the continuity checks from step 5 against the reconstruction itself, not just the source — a reconstruction can introduce its own new continuity breaks.

### 8. PACKAGE
Deliver the final output with its scaffolding intact, not just the polished narrative:
- The registry (IDs + descriptions).
- The extracted findings, each still carrying its EVIDENCE/INFERENCE label and confidence level — don't strip these out of the final deliverable; they're what lets Jayson (or anyone downstream) know what's load-bearing vs. filler.
- The dependency map and any logged continuity breaks.
- The actual reconstruction (prompt scaffold, rebuilt asset, whatever was asked for).

### FINAL AUDIT (mandatory close-out, every time)
Before delivering, do one pass over the whole output looking specifically for:
- Any finding without an EVIDENCE/INFERENCE label.
- Any finding without a confidence level.
- Any place where an inference reads like a stated fact (missing hedge language, no "likely"/"appears to").
- Any claim that isn't traceable to a specific registry ID.
- Any gap from INGEST that got silently filled instead of flagged.

State the audit result explicitly: "FINAL AUDIT: N findings, all labeled; 0 unsupported assumptions" — or name exactly what's still unsupported and why it's being delivered anyway (e.g. Jayson explicitly said a low-confidence guess is fine here).

## Hard rules
- **SOURCE_LOCK is absolute.** If it's not traceable to the ingested source, it's an inference at best, never evidence — no exceptions for "this is obviously how it works."
- **Never mix evidence and inference in the same sentence without distinguishing them.** "The shot uses a 35mm lens (inference — no EXIF/metadata available, estimated from field-of-view) and cuts at 0:04 (evidence — visible hard cut)" is right; a sentence that blends both with no marker is wrong.
- **Confidence levels are not optional decoration.** A LOW-confidence claim delivered without the LOW label is functionally a lie about how solid the finding is.
- **The reconstruction test is not rhetorical.** If you can't actually point to which registry entries + extracted facts feed a given part of the reconstruction, that part failed the test.

## How this differs from / pairs with other skills
- `video-reverse-engineer` — the domain skill for video, plugged in per the contract above; its output is the `SHOT_SPEC`. Run it inside this skill's discipline, not standalone.
- `web-reverse-engineer`, `project-reverse-engineer` — not built yet. Build against the Domain Skill Contract above when a website or codebase/project reverse-engineering task recurs; their outputs would be `COMPONENT_SPEC` and `PROJECT_SPEC` respectively.
- `story-plausibility-auditor` — logic/plausibility QA on an already-written story/script. Different direction (auditing a forward creation, not decoding a source), but the evidence-vs-inference and confidence-level discipline here still applies when it flags a contradiction.
- `ducon-video-director`'s Story/Script Analysis Protocol — Ducon-specific equivalent; use that one for Ducon story/script analysis, this skill for everything else (or as the underlying rigor layer if asked to tighten that protocol too).
- For any source type with no domain skill yet (website, physical product, business model, one-off), run this skill's generic DECOMPOSE/EXTRACT/RECONSTRUCT directly with source-appropriate dimensions rather than skipping the discipline entirely.


<!-- AUTO-LEARN -->
**LEARNINGS (auto-log):** before work, read `references/LEARNINGS.md` in this skill (rules, problems + fixes, traps, redo recipes). New lessons are added with `python ~/.claude/skills/auto-learn-log/scripts/learn.py add reverse-engineering-system ...`.
