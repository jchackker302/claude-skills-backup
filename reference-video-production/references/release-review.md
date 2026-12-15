# Release review

A prompt is released (copy-ready) only after its review record exists and every blocking item passes.

## Release statuses

| Status | Meaning | May deliver as copy-ready? |
|---|---|---|
| RELEASED | All required gates PASS for this exact artifact version | Yes |
| RELEASED WITH NOTES | All blocking gates PASS; minor open items are listed | Yes, with the notes in one line |
| DRAFT | Gates not yet run, or a non-blocking item is open | No. Label it DRAFT |
| DRAFT BLOCKED | Bible missing, required gate missing, or a blocking failure is open | No. Deliver the bible update, findings or dependency report instead |
| OUTDATED | A bible change affects this artifact and it has not been revised | No |

## Blocking failures

Any of these blocks release:

- No STORY_BIBLE.md, or the artifact was not built from the current bible version.
- Source or scope gate not run for this revision.
- C22 frame-content leakage found and not fixed.
- C24 wrong or unspecified required prop.
- Speech assigned to the wrong speaker, a line duplicated, or a line that cannot fit its time.
- Shot durations do not sum to the approved duration, or the shot count changed without authorization.
- Unauthorized change to locked material (story, coverage, framing, ending, approved wording).
- Text overlays, captions, logos or end cards in the prompt.
- A critical fact was guessed instead of marked unresolved.

## Evidence rules

- Evidence must cite the exact artifact ID and version being delivered.
- A gate passed on an earlier version does not carry over to a changed shot.
- A changed shot invalidates its own gates and both adjacent transitions.
- A previous assistant prompt is not evidence of a passed gate.
- Never report a gate as run because its instructions exist. Report only gates actually run.
- Planned continuity is not observed continuity. Generator output needs its own review.

## Review record

Save the record in the project folder as `REVIEW_<artifact ID>_v<n>.md` (or append it to STORY_BIBLE.md under "Reviews" when the project keeps one file).

```
# Review: <artifact ID> v<n>
Date: <YYYY-MM-DD>
Bible version: <version>
Request: "<user instruction quoted>"
Scope: AUTHORIZED <...> | DEPENDENT <...> | LOCKED: all else

Pass 1
- Source: PASS / FAIL — <evidence>
- Scope: PASS / FAIL — <evidence>
- Planning: PASS / FAIL — <evidence>

Pass 2
- Continuity (C01–C24 per shot and pair): <summary; failures listed>
- Direction: PASS / FAIL — <evidence>
- Speech and timing: PASS / FAIL — <runtime arithmetic, words per line>
- Clarity, minimality, literal language: PASS / FAIL — <evidence>
- Change: PASS / FAIL — <differences and their authorization>

Open items: <none / list with owner>
Status: RELEASED / RELEASED WITH NOTES / DRAFT / DRAFT BLOCKED
```

## Delivering to the user

- Give the artifact first. State the status only if it is not RELEASED.
- Keep the gate record in the file, not in the response.
- Name a real blocker specifically: what is missing, which shot it affects, what would resolve it.
- Do not claim the prompt is error-free or that the generator will follow it.
