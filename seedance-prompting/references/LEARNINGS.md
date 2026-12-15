# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-11-23] LESSON: Run full skill procedure + show audit before delivering a Seedance prompt
- Source: Jayson: SURE KANA DITO ? 30S? PARANG MAIKLI GINAMITAN MO BA TO NG SKILL?
- What: Delivered a 30s Seedance 2.5 prompt after only loading the skill: skipped DNA manual, auto-audit scorecard, the locked 6-field per-beat template, and the project photos as @image refs.
- Cause: Rushed after 'FORGET IT just give me the prompt'; treated urgency as license to skip gates.
- Fix: Always: read DNA manual + auto-audit, use the 6-field per-beat template, attach the project photos as references, keep max 2-3 actions per beat, keep unwanted nouns out of the negative (planting), and show the filled scorecard.
- Avoid: Delivering a prompt with no visible audit scorecard

### [2026-11-23] HOWTO: Seedance 2.5 continuous 30s single-take prompt recipe
- Source: Jayson: NO CONTINUES 30S SHOT PROMPT SEEDANCE 2.5
- What: Seedance 2.5 does 30s in one pass. When Jayson asks for ONE continuous 30s shot, his request overrides the DNA 6x5s split and the one-prompt-per-shot lesson: one GENERATE line, one CONTEXT-FACTS block, timestamped beats with 6 fields, max 2-3 actions per beat, <=550 words, project photos attached as @image2-4 plus the character as @image1.
- Fix: Template saved: Documents/Ducon-GTA-Home-Reel/SEEDANCE_2.5_30s_PROMPT.md

### [2026-11-23] LESSON: 30s continuous take: anti-cut wording + side-comment dialogue
- Source: Jayson: UNA SABLAY TUMATALON ANG SCENE TAPOS HINDI NAG SASALITA DAPAT MAY MGA SIDE COMMENTS SYA DIBA
- What: First 30s Seedance 2.5 render jumped scenes and the man never spoke
- Cause: Prompt only said 'no cuts' while listing 3 separate locations; every SCRIPT field was '(no line)'
- Fix: State the camera physically travels one connected route and every location change happens by the subject moving while the camera follows; add 'without cutting' on transition beats; give the character short side-comment lines in SCRIPT + Voice line in CONTEXT; negative: hard cut, fade, time skip, silent, mute, mouth not moving
- Redo: GTA/gameplay reels: character always talks to himself (side comments), never all '(no line)'

### [2026-11-23] RULE: Ducon GTA reel: simple boxy human, not detailed
- Source: Jayson: DONT USE DETAILED HUMAN ANYMORE USE SIMPLE HUMAN BOXY TYLE
- What: Homeowner character = simple boxy low-poly game figure (box body kandura, cube head, flat headcloth + black band, dot eyes, line mouth, mitten hands); no realistic character sheet ref
- Fix: Describe boxy design in Locked state; negative: realistic human, detailed face, skin pores, individual fingers, fabric folds

### [2026-12-04] LESSON: Motion Studio: one generation per cut
- Source: Jayson: use the actual seedance 2.5 prompting skill for this feature
- What: 17-cut film was delivered as one 12k-char prompt. Split into 17 per-cut generations (60-240 words each). Cuts under ~4s may be below the model minimum: check before rendering.
- Fix: per-cut blocks in studio/studio.js seedanceFor

### [2026-12-04] LESSON: Seedance motion control drives the camera, not the prompt
- Source: Jayson: sa seedance meron akong motion control - susundin lang ng seedance ang camera mo
- What: Jayson has Seedance motion control. Seedance follows the camera from the control, not from camera text in the prompt. This frees prompt words for actions. It does NOT change the 5-12s per-generation limit or the shot count.
- Fix: When motion control is used, write the camera per shot from the control, keep camera words out of the beats, and use the freed budget for action detail. Still apply the duration math.
- Avoid: Do not treat motion control as a way around the 5s minimum or the 12s cap per generation.

### [2026-12-04] RULE: Talent stays steady: reposition by blocking, no walking or moving
- Source: Jayson: ang tao hindi gumagalaw! steady lang pero uusog base sa blocking camera angle, hindi kumikilos o naglalakad
- What: Jayson: the people do not move or walk. Camera is steady. People only shift position between shots according to blocking and camera angle.
- Fix: Prompt: camera steady, no walk/run/gesture-travel verbs; express changes as position shifts between cuts (standing spot, facing, framing). Remove walk and move verbs from ACTION lines.
- Avoid: Never write walks, moves across the frame, or travels in a beat; never handheld or drifting camera.

### [2026-12-04] RULE: Correction: talent body stays steady, no walking or gesture movement
- Source: Jayson: hindi nga naglalakad steady lang ang katawan ng tao
- What: Jayson corrected: the people's bodies stay steady. They do not walk, sway or gesture. Only the camera framing and blocking positions change between cuts.
- Fix: Prompt ACTION lines: static stance only, no walk, run, gesture or travel verbs. Express change by blocking (who stands where, facing) and camera angle per cut.
- Avoid: Never give talent walking, gesturing, body-shift or travel verbs in any beat.

### [2026-12-05] RULE: ONE PERSON REEL + CAR NO DRIVER
- Source: O9 session
- What: Jayson 2026-12-05 O9: kahit isang tao lang ok na = only the team member appears
- Fix: Car shots: Headcount 0, windows reflect sky, cabin dark; negative has driver visible, extra people. One prompt per shot, refs renumbered per generation in upload order.

### [2026-12-08] RULE: NUMBERED TIMED SCRIPT gate
- Source: Jayson: mali mali lang talaga pag kakalatag mo ng script sa timing; /fix-it ayusin ang skill never let this happen again
- What: scripts carried timestamps and shot numbers against the standing rule
- Cause: rule had no wired gate
- Fix: fix-it forbid gate added and registered
