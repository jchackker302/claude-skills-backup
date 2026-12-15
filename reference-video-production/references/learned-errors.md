# Learned errors

A log of reported failures and the corrections tested against them. Read the relevant entries before drafting. Add an entry the same session a failure is reported.

## Rules for this log

- User preferences and corrections are requirements.
- A causal explanation is a hypothesis until a comparison supports it (same prompt with and without the change, or several outputs).
- An adopted correction is not a proven fix because it is saved here. Use the status field.
- Project-specific facts go under that project's heading. They do not become defaults for other projects.
- Keep entries short. Write the positive correction, not a list of things to avoid.

## Status values

| Status | Meaning |
|---|---|
| REPORTED | User reported the failure; no correction tested yet |
| ADOPTED | Correction is now used; not yet compared |
| SUPPORTED | Comparison showed improvement in the tested cases |
| NOT SUPPORTED | Comparison showed no improvement; try another correction |
| USER RULE | A standing user requirement; applies regardless of test results |

## Entry template

```
### LE-<number>: <short title>
Date: <YYYY-MM-DD>
Project: <project name or GENERAL>
Artifact: <artifact ID and version>
Generator: <model / tool>
Failure observed: <what the output or prompt did wrong, observed facts only>
Hypothesis: <possible cause, labeled as a hypothesis>
Correction: <positive instruction now used>
Evidence: <what was compared and the result, or "none yet">
Status: REPORTED / ADOPTED / SUPPORTED / NOT SUPPORTED / USER RULE
Related gate: <C-number, if any>
```

---

## GENERAL

### LE-001: Off-screen person appears in frame
Date: from skill source
Project: GENERAL
Failure observed: Naming an off-screen person as a gaze target in a shot description can lead the generator to include that person.
Hypothesis: The name in the visual text is read as frame content.
Correction: Keep the off-screen identity in the ledger. In the prompt, describe only the visible gaze direction or action.
Evidence: none recorded yet
Status: USER RULE
Related gate: C22

### LE-002: Exclusion lists introduce the excluded item
Date: from skill source
Project: GENERAL
Failure observed: Long "no X" lists in generation prompts.
Hypothesis: Mentioning the item may introduce it (pink-elephant heuristic, not a proven mechanism).
Correction: Describe the intended scene positively. Mention only what should be seen or heard.
Evidence: none recorded yet
Status: USER RULE

### LE-003: Repeated or stuttered speech
Date: from skill source
Project: GENERAL
Failure observed: Generator repeats words or lines.
Hypothesis: Unverified. Possibly dialogue repeated across shot text and speech instructions.
Correction: Put each line once in a single dialogue block. Short instruction: "Clear conversational English. Read the single dialogue block verbatim, once." If it persists, suggest recorded dialogue plus lip-sync.
Evidence: none recorded yet
Status: ADOPTED

### LE-004: Camera eye contact added as an emotion cue
Date: from skill source
Project: GENERAL
Failure observed: Characters look into the lens without a request.
Correction: Character looks at the intended visible subject. Direct-to-camera only when the user requests it.
Status: USER RULE
Related gate: C06

### LE-005: Accent words in voice direction
Date: from skill source
Project: GENERAL
Correction: Voice direction is "Clear, natural English." No accent terms, including neutral-accent wording. Nationality is not a voice instruction.
Status: USER RULE

### LE-006: Text overlays and end cards
Date: from skill source
Project: GENERAL
Correction: "Image-only cinematic frame." Requested in-scene phone messages are allowed as diegetic content with plain, logo-free UI.
Status: USER RULE
Related gate: C19

---

## PROJECT: Father and son (tape measure)

### LE-101: Wrong prop for the father
Date: from skill source
Project: Father and son
Failure observed: Father's prop rendered as something other than the reference.
Correction: "He holds the reference yellow retractable tape-measure casing in one lowered hand, with the tape fully retracted."
Evidence: none recorded yet
Status: USER RULE
Related gate: C24
