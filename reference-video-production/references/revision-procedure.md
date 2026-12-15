# Revision procedure

A revision is a scoped patch to a known artifact. It is not a rewrite, and it does not approve earlier assistant drafts.

## 1. Identify the artifact

Before editing, state internally:

- Project and STORY_BIBLE.md version.
- Artifact type: storyboard, beat video prompt, full film prompt, dialogue block, music brief.
- Artifact ID and version being revised (for example `B2_VIDEO_v3`).
- Selected variant, if the project has more than one.

If the user's message could refer to two artifacts, resolve it from the live thread. Ask only if both readings stay equally likely and the wrong one wastes the work.

## 2. Classify the request

| Request type | Authorized change | Locked |
|---|---|---|
| Fix (pronunciation, one prop, one line, one word) | That item plus necessary dependent corrections | Story, coverage, framing, shot order, ending, all other wording |
| Adjust (timing, camera on one shot, one action) | Named shot(s) and adjacent transitions | Other shots, dialogue, props, bible facts not involved |
| Redesign (new story, new ending, new coverage) | Only when the user says so in words | Reference mapping and standing rules |
| "Return the full prompt" | Output format only | Content, unless another change is also requested |

A user's " - " correction (text after the dash) is the correct version. "- ok" keeps the item unchanged.

## 3. Record the change scope

Write a scope line before editing:

```
REVISION: <artifact ID> v<n> -> v<n+1>
AUTHORIZED: <exact change, quoting the user>
DEPENDENT: <items that must change to stay consistent, with reason>
LOCKED: everything else
```

Dependent changes are allowed only when leaving them unchanged would create a contradiction (for example: a prop changes, so the prop name in later shots changes too).

## 4. Update the bible first

1. Apply the change to STORY_BIBLE.md.
2. Add a change-log entry: what changed, why, which user instruction, which artifacts are affected.
3. Mark any other artifact built from the old version as OUTDATED until it is revised.

## 5. Edit the smallest necessary portion

- Copy the previous approved version as the starting text.
- Change only the authorized and dependent lines.
- Reuse approved wording where it still applies. Do not rephrase for variety.
- Do not carry correction history, rejected options or "instead of X" wording into the prompt.

## 6. Re-run affected gates

- A changed shot invalidates its own passes and the transitions to the shot before and after it.
- A changed dialogue line invalidates the speech and timing gate.
- A changed prop invalidates C24 for every shot where the prop appears.
- Re-run C22 on the assembled prompt after every revision.

See `continuity-gates.md` and `release-review.md`.

## 7. Difference check

Compare old and new versions line by line. Every difference must trace to the AUTHORIZED or DEPENDENT list. Revert anything else.

## 8. Deliver

- Return the complete corrected artifact when the user asks for it, not a patch or an acknowledgement.
- Add one line stating what changed.
- Keep the internal checklist out of the response.
