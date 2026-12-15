# Continuity and logic gates

Run these on every shot and on every adjacent shot pair. Record an outcome for each applicable gate: PASS, FAIL, or N/A, with the evidence used. A checklist that was read is not a pass.

## Shot-state ledger

Keep one row per shot, internally. The ledger holds off-screen facts; the delivered prompt does not.

| Field | Content |
|---|---|
| Shot ID / time | `B1-S2 / 2.5–5.0 s` |
| Location zone | Room or area, inside or outside, which side of any boundary |
| Character start / end position | World position, not screen direction |
| Body orientation | Facing which world direction or object |
| Gaze target | Exact object, person or area (may be off-screen) |
| Visible in frame | Every person, prop and screen that must appear |
| Camera position | Zone, boundary side, facing direction, height, shot size |
| Prop ownership | Owner, hand, state for each prop |
| Phone / screen state | Owner, what is shown, sent or unsent |
| Character knowledge | What each character knows at the end of the shot |
| Story time | Elapsed time and any jump |
| Speech | Dialogue ID, speaker, on- or off-screen |

Keep three direction systems separate: world coordinates (north wall, garden side), screen directions (frame-left, frame-right) and character-relative directions (his left hand). Convert between them only through stated camera geometry.

## Gate list

| ID | Gate | Check |
|---|---|---|
| C01 | Geography | Every position fits the bible's location layout and route list. |
| C02 | Position continuity | End position of shot N equals start position of shot N+1, unless a movement or time jump explains the change. |
| C03 | Route | Every movement uses a real route (door, path, hallway). No climbing through windows or invented doors. Off-camera transitions are allowed. |
| C04 | Observer side | The character stays in their zone until an authorized crossing. |
| C05 | Camera placement | The camera can physically stand where stated, and that position produces the stated framing. |
| C06 | Eyeline | The gaze target exists in that direction from the character's position. A look toward an object behind the character fails. |
| C07 | Screen direction | Cuts keep consistent screen direction for movement and eyelines, or a camera move or reverse explains the change. |
| C08 | Reverse angle background | A reverse shot shows what is actually behind the camera's previous position. |
| C09 | Frame contents | Only intended subjects appear. Required subjects are present. |
| C10 | Prop continuity | Owner, hand, state and position match across shots. Hand occupancy allows every action. |
| C11 | Phone / screen state | Screen state follows a valid order (draft, then send, then result). Each screen belongs to its owner. |
| C12 | Knowledge | No character reacts to information they have not yet seen or heard. |
| C13 | Timing | Each action fits its time slot. Shot durations sum exactly to the beat duration. |
| C14 | Speech assignment | Each line has one speaker. Listeners keep closed lips. Off-screen speech stays with the same speaker. |
| C15 | Speech fit | Words per line fit about 2–2.5 words per second, with room for pauses. |
| C16 | Action verb | Each verb matches the visible start state, the motion and the end state. |
| C17 | Storyboard / video sync | Panel order and content match the video shots by shot ID. |
| C18 | Reference mapping | Each character, prop and location uses its assigned reference. A location reference does not supply identity. |
| C19 | Clean frame | No overlays, captions, logos, watermarks or end cards. Diegetic phone text is allowed when requested. |
| C20 | Lighting and time of day | Light direction and time of day match across shots unless the story changes them. |
| C21 | Threshold / peeking | Character side, camera side, target side and gaze direction are four separate facts. A camera outside does not put the observer outside. Check actual reference or output cues before certifying. |
| C22 | Frame-local text | Each delivered shot names only its visible content. Remove off-screen identities used as gaze targets; keep visible gaze direction. Re-run on the assembled prompt after any revision. Known leakage is a MAJOR failure. |
| C23 | Camera geometry | CAMERA LOCATION states zone and boundary side; CAMERA DIRECTION states what the lens faces; HEIGHT / ANGLE, LENS and FRAMING agree with subject distance and room size. Camera position is stated separately from character position. Locked coverage is preserved. |
| C24 | Prop identity | Every required prop has a positive identity, reference mapping, owner, hand, visible form and state. A category word is not a visual form. Check silhouette and state separately from the action. A known wrong prop blocks release. |

## Adjacent pair check

For each pair N → N+1, check C02, C03, C07, C08, C10, C11, C12 and C20. Changing a shot boundary invalidates both adjacent pairs.

## Recording format

```
GATE RUN: <artifact ID> v<n>
B1-S1: C01 PASS (bible layout: kitchen faces garden) | C06 PASS (window ahead of him) | C21 N/A | ...
B1-S1→S2: C02 PASS | C07 FAIL (eyeline flips frame-left to frame-right without reverse) -> fixed in v<n+1>
UNRESOLVED: <item, what is missing, who must supply it>
```

These gates check prompt consistency only. Generated output needs a separate review against the same ledger.
