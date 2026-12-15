---
name: first-frame-cinematography
description: "General-purpose visual-storytelling framework for composing the FIRST FRAME (start-image) of any portrait (9:16) video shot or multi-shot sequence, before it goes into an image model (GPT Image 2, Nano Banana, etc.) and then a video model (Kling, Seedance, etc.). Resolves spatial geometry, camera physics, and axis discipline BEFORE prose description, and names the recurring logic-gap failure modes so they get caught before generation instead of after. Project-agnostic — apply this to any character/location project, not just one brand or one vignette."
tags: cinematography, blocking, first-frame, portrait-video, prompting, continuity, staging
trigger: "auto — activates whenever composing a first-frame/start-image for a portrait video shot, a multi-shot sequence, or a storyboard grid meant to seed video generation"
---

# FIRST-FRAME CINEMATOGRAPHY — Blocking & Continuity Framework

Prompting for cinematographic blocking is a **spatial-geometry and camera-physics
problem**, not an aesthetic-adjective problem. A first frame is not "a nice photo
of the scene" — it is the ONE frame a video model will animate forward from, so
every spatial fact in it (who's where, what's mid-action, which way is the axis)
becomes the physical truth the rest of the shot inherits. Get the geometry wrong
and no amount of style language fixes it.

This skill is the general framework. Project-specific applications (e.g. the
Ducon Homeowner Maintenance Vignette's exact door/threshold table) live in their
own project skill and should **reference this framework**, not duplicate it.

## The 3 Pillars — resolve ALL THREE before writing a single sentence of prose

Every first-frame prompt must resolve these three pillars, in order, before any
descriptive/aesthetic language gets added. Skipping straight to prose is what
produces vague shots that drift on regeneration.

### Pillar 1 — The Anchor and Spatial Axes
- **OTS Anchor & Screen Position:** name exactly which subject anchors the frame
  foreground (e.g. "client anchors the right-third foreground, soft focus") and
  hold that anchor across every shot that's supposed to share it — never let it
  silently swap to a different character between shots meant to be bookended
  (see Continuity below).
- **180-degree line lock:** decide which side of the action axis the camera sits
  on for a given interaction, and keep every shot in that sequence on the same
  side unless a deliberate reverse-angle is called out. An un-called-out flip
  reads as a geography error to the viewer even if each shot looks fine alone.
- **Eyeline & head height:** specify the actual eyeline angle (level / looking
  down ~15° / looking up) so height differentials between subjects resolve
  correctly — a tall subject and a shorter one need their eyelines specified
  relative to each other, not left to the model's default.
- **No direct-to-camera eye contact by default** (locked 2026-09-05, Jayson
  explicit — "wag titingin sa camera kung hindi sinabi ni user"): unless the
  user explicitly asks for a character to look at/into the camera (a direct-
  address, testimonial, or spokesperson-style beat), every subject's eyeline
  must resolve to a real in-scene or off-frame target — another character, a
  gesture, an object, the direction of travel — never the lens. State this
  explicitly in the prompt for every shot ("eyes on X, not at camera") rather
  than assuming it's implied by the shot type.

### Pillar 2 — Depth Layers & Staging
- **Three-plane separation:** explicitly assign what's in the foreground
  (subject's shoulder/a prop), midground (the actual action/interaction focus),
  and background (environment plate — a door, a fixture, a hallway) — and state
  the focus state of EACH plane (sharp/soft). AI image models default to
  flattening depth into two planes unless focus-per-layer is spelled out.
- **Physical landmarks & boundaries:** this is the pillar that most often gets
  under-specified — see the Landmark-Proximity rule below. A hard spatial
  boundary (a threshold line, a doorframe, "4ft from the counter") must be
  defined with BOTH which side of it a subject is on AND their exact distance
  from it — "on the indoor side" alone is not enough if the subject could still
  be standing 6 feet back from the door instead of touching it.
- **Resolving a position is not the same as rendering it.** The Position/State
  Table fixes where everyone IS (the internal truth the story needs), but that
  does not mean the shot has to visually contain every landmark to prove it —
  a tight insert or a close OTS can be perfectly correct on continuity while
  showing only part of the space. Don't let "make sure the state is right"
  turn into "make sure everything is visible" — those are different jobs; see
  the Action-in-Progress correction below for the concrete mistake this caused.

### Pillar 3 — Lens & Camera Placement
- **Focal length & distance:** state the actual lens/distance combination (e.g.
  "35mm equivalent, personal distance ~4ft") so perspective compression and
  background scale resolve consistently — a shot described only as "medium shot"
  without a distance/lens pairing will drift in scale across regenerations.
  Correct the compression per the story's actual reading, not just visually.
- **Camera elevation & tilt:** specify the actual camera height (chest-level,
  waist-level, eye-level) and any tilt (low-angle, high-angle looking down) —
  this is also the tool for solving Pillar 2 framing conflicts: if normal
  eye-level can't fit every element a shot needs (see Prop-Interaction Framing
  below), RAISING or LOWERING the camera is the fix, not dropping an element
  from the shot.

## The Logic-Gap Taxonomy — name the failure before it happens

These are the recurring ways a first frame breaks physical/narrative logic even
when it looks technically clean in isolation. Run every shot against this list
before generating, and again when reviewing a result.

1. **Blocking-State / Threshold Continuity Error** — a character's physical
   position doesn't match the STATE the story's timeline requires at that beat
   (shown already past a boundary they shouldn't have crossed yet, or vice
   versa). Root cause: when shots are generated independently instead of as one
   grid, nothing forces the model to remember "where is everyone right now in
   the timeline" unless each prompt states it explicitly.
2. **Landmark-Proximity Error** — a subcategory of #1 that survives even when
   the "which side" is correct: the subject is on the right side of a boundary
   but at the wrong DISTANCE from the landmark itself (e.g. "indoors" but
   standing several feet back from the door instead of touching-distance, as
   the story requires). Always specify BOTH side AND distance-from-landmark,
   never one without the other.
3. **Action-in-Progress / Prop-Interaction Framing Error** — a shot whose whole
   subject is an interaction WITH a prop (a held-open door, a handshake, a
   passed object — anything with a before/during/after state) shows the state
   already resolved or not-yet-started instead of the actual mid-action moment.
   **CORRECTION (2026-09-05, Jayson explicit — "parang ipinipilit mo ang buong
   frame ng pinto is makita... focus more on telling a story via actions,
   camera angle etc."):** the original fix for this over-corrected into
   LITERALISM — "the prop + every participant must always be simultaneously
   legible in the frame." That is wrong. **Continuity ≠ completeness.**
   Continuity means no CONTRADICTION in state/geography across cuts; it does
   NOT mean every landmark or participant must be visible in every single
   shot. Real coverage uses inserts, cutaways, tight OTS on just one element,
   and reaction shots that show only PART of a space — the viewer assembles
   continuity across the CUT SEQUENCE, not because any one frame contains
   everything. Forcing full-frame completeness produces static, over-
   explained, uncinematic compositions exactly like the "wide shot that
   crams in the door AND both characters" mistake. **The actual fix for a
   mid-action shot is to correctly resolve the STATE (per the Position/State
   Table) and then choose WHATEVER shot type best serves that beat's emotion/
   story/rhythm** — a tight insert on just a foot crossing a threshold is
   often a BETTER answer than a wide shot forcing every element into frame.
   This is a direct application of Murch's Rule of Six (Emotion 51% > Story
   23% > Rhythm 10% > Eye-trace 7% > 2D composition 5% > 3D spatial accuracy
   4%, from the Dramaturgy & Blocking Foundations in `ducon-video-production`)
   — 3D spatial completeness is the LOWEST priority, never the first thing
   solved for. When a correction is needed, ask "what shot best tells this
   beat" before asking "what shot fits every element in."
3b. **Gesture-Direction / Locomotion Mismatch Error** (locked 2026-09-05,
   Jayson explicit — "si client nakaturo sa likod, pero ang daang tinatahak
   nila is paabante"): a character's pointing/gesture direction contradicts
   the actual direction of travel or the real-world location of the
   destination being indicated. If the group is walking FORWARD toward a
   destination, the pointing hand must also indicate forward/ahead — never
   backward/behind them, even if the destination doorway would technically
   sit at a backward angle relative to a static camera framing. Resolve the
   real-world walking direction and destination bearing FIRST (as part of
   Pillar 1's spatial-axis pass), then make sure any pointing/gesture in
   that shot agrees with it — a gesture is a spatial claim just like an
   eyeline is, and must resolve the same way.
4. **Axis/Geography Flip** — the 180-degree line is crossed without a called-out
   reverse-angle, or a location's spatial layout shifts between shots (a door
   moves sides, a hallway changes width).
5. **Identity Drift** — a character's face, build, or wardrobe subtly changes
   between shots (an identity-lock failure — mitigate with character reference
   sheets, not text description alone).
6. **Scale/Proportion Error** — an object's size doesn't match real-world
   dimensions relative to a hand, doorway, or person next to it.
7. **Eyeline Mismatch** — a character is shown looking at something that isn't
   actually there or is physically behind them.
8. **Prop/Location Plausibility Error** — an object exists somewhere it never
   realistically would (e.g. exposed plumbing on an open hallway wall instead
   of inside a bathroom/utility room).
9. **Constraint Regression Error** (locked 2026-09-05, Jayson explicit —
   "nasobrahan ka naman si client sa shot 2, dapat hindi sya lalabas ng bahay
   ... ano bang mali sayo"): fixing one taxonomy violation causes a
   PREVIOUSLY-SOLVED constraint to silently break, because the prompt
   rewrite only carried forward the new fix and dropped an earlier locked
   rule instead of carrying ALL accumulated constraints forward together.
   Concretely: when Panel 2 was rewritten to fix the Prop-Interaction
   over-literalism (correction #3 above), the explicit "client stays on the
   indoor side, never steps outside" rule (correction #1/#2, already solved
   two rounds earlier) was left out of the new version — so the client was
   shown standing outside on the exterior landing after merely opening the
   door, a regression of an already-fixed error. **Fix:** every time a shot's
   prompt is rewritten for any reason, re-check it against EVERY previously
   locked constraint for that shot (the full Position/State Table row, not
   just the constraint being actively fixed) before finalizing — treat prior
   corrections as a checklist to re-verify on every rewrite, not a one-time
   patch that's assumed to still hold.
10. **Status/Respect Composition Error** (locked 2026-09-05, Jayson explicit
    — "parang taga-bukas lang ng pinto si client... si handyman parang siya
    may-ari ng bahay... must always show respect and pagiging makatao"):
    visual prominence in a shot (size in frame, sharpness, camera proximity,
    screen position) must reflect each character's actual social role and
    dignity in the story — NOT just whichever character happens to be doing
    the physical action right now. A host/homeowner character must always
    read as dignified and present, never diminished to a marginal, small,
    soft-focus figure while a service worker/visitor looms larger and
    sharper in the same frame — that visual hierarchy inversion reads as
    disrespect even if the blocking/state logic is otherwise correct.
    **This is a distinct check from Pillar 1-3 spatial correctness** — a
    shot can pass every geometry/continuity check and still fail here if it
    makes the story's host figure look subordinate to his own guest/worker.
    **Fix:** when staging an action-focus shot (e.g. a worker entering),
    choose a camera position/scale that keeps the higher-status or host
    character visually respected — comparable prominence, dignified posture
    and framing, not tiny/blurred/marginal — even if he isn't the one
    physically moving in that beat. A side-angle two-shot at comparable
    scale is often better than a deep-staged shot that shrinks the host into
    the background just to foreground the other character's action.

Any FAIL on this list → fix the prompt before generating, don't just regenerate
and hope — the fix is almost always "specify the missing half of pillar 2."

## Mandatory Post-Generation Verification Checklist (locked 2026-09-05,
Jayson explicit — "gawan mo rin ng checking sa mga ganito")

Naming the taxonomy is not enough on its own — it must actually get RUN against
every result, every time, before the image is handed over. After every
first-frame/storyboard generation:

1. Look at every shot/panel individually, not just at a glance at the whole
   grid — logic-gap errors (a backward-pointing gesture, a worker one step too
   far inside) are easy to miss at a glance and only show up on a per-panel
   look.
2. Walk the numbered Logic-Gap Taxonomy list above, one item at a time,
   against what's actually in the image — not against what the prompt asked
   for. The prompt is the intent; the image is what has to be checked.
3. Report the result as an explicit pass/fail table (shot × taxonomy item, or
   shot × "what was supposed to happen"), not a vague "looks good." Call out
   ambiguous/borderline cases explicitly instead of quietly passing them.
4. Any FAIL gets fixed before delivery — either a targeted re-prompt or a full
   regeneration, whichever is cheaper — never delivered as "good enough" with
   the flaw unmentioned.
5. If the same category of error recurs across sessions/projects, that is the
   signal the taxonomy or the Position/State Table itself is under-specified
   — fix the general rule here, not just the one image.

This checklist is not optional flavor text — treat it as the last mandatory
step of every first-frame generation, the same way the Position/State Table
is the mandatory first step.

## The Position/State Table — mandatory for any multi-shot sequence

For ANY sequence of 2+ shots meant to read as one continuous scene (whether
generated as a single grid or as independent per-shot images), build an
explicit table BEFORE writing prompts: one row per shot, one column per
character, cell = that character's (a) side of any relevant boundary, (b) exact
distance from the nearest landmark, and (c) action-progress state (not-yet /
mid-action / resolved). Pull directly from this table into each shot's prompt —
never leave position or timing to be inferred from words like "arrival" or
"departure" alone. This is what prevents Blocking-State, Landmark-Proximity, and
Prop-Interaction errors simultaneously, because all three are really the same
root cause: an under-specified table.

**Independent-generation risk:** this table matters MORE, not less, when shots
are generated one at a time (e.g. as separate start-images for per-shot video
generation) rather than as one grid — a grid gives the model all shots in view
at once and it tends to self-correct continuity; independent generation has no
such safety net.

## Applying this to a project

1. Identify the sequence's key physical landmarks (a door, a counter, a vehicle)
   and the story's required timeline of who crosses/reaches/leaves them, when.
2. Build the Position/State table for every shot before writing any prompt.
3. For every shot, resolve Pillar 1 (anchor/axis/eyeline), Pillar 2 (depth
   layers + landmark position from the table), Pillar 3 (lens/distance/camera
   height) — in that order — then add descriptive/style language last.
4. Run the Logic-Gap Taxonomy checklist before generating.
5. If a correction has to be repeated a second time, the table or this
   framework was under-specified — fix the generalized rule here (or in the
   project skill that references it), not just that one generation.
