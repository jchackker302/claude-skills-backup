# LEARNINGS (auto-written by auto-learn-log; newest last; read this BEFORE doing the work)

Kinds: RULE = what Jayson said to always/never do. LESSON = a problem hit and how it was fixed. AVOID = a trap. HOWTO = a working recipe to redo.

### [2026-11-16] RULE: Complex paper shapes: true top-down, true scale, trace the real outline, white background
- Source: Jayson: update mo ang skill... true top down... trace outline... tama ang scaling; default background lang ng mga yan is white; mali mali ang tracing mo
- What: For irregular/curved pavers: level 1 = true top-down plan view (X,Y) rectified from the paper sheet, scale from the paper, trace each paver's own outline and cut exactly that curve; verify against the paper. Default background of the cut pieces is white.
- Cause: Sine-wave generator invents the curve; one-pass colour trace leaked into cardboard and side walls (Jayson marked it wrong).
- Fix: scripts/trace_pavers_topdown.py v2: LAB core colour model + per-piece GrabCut, white default background, SVG in mm.
- Avoid: Do not trace a non-top-down photo (side faces visible); do not simplify the curve.

### [2026-11-16] RULE: Trace top face only, use SAM
- Source: Jayson 2026-11-16
- What: Outlines included shaded side walls
- Cause: SAM masks cover wall + face
- Fix: trim_to_top_face after SAM; run with --sam
- Avoid: Never include side walls; Jayson wants pure orthographic top face only

### [2026-11-16] HOWTO: Scale from the product spec sheet, not paper
- Source: Jayson: actually i want you to provide only this sized
- What: Photo with a printed size sheet (Arena Vista: Typ1 148.7x104.6, Typ2 121.5x100.7 mm) and no paper
- Fix: Fit px/mm by minimising distance of each traced piece (minAreaRect) to the sheet types over 3-5 px/mm; got 3.85 px/mm, error 2 mm, 36 Typ1 + 36 Typ2; rerun tracer with --ppm and sort cut-outs per type
- Avoid: Do not leave sizes in pixels when a spec sheet is in the photo

### [2026-11-16] RULE: Compare and identify against the sheet
- Source: Jayson: you need an ability to compare and identify!
- What: I only size-matched and reported 2 of 5 types without evidence
- Fix: identify_types.py: counts, NOT PRESENT with closest distance, confidence, labelled types_sheet.png; look at it before reporting
- Avoid: Do not claim types are missing or present without the comparison output

### [2026-11-16] HOWTO: Shape clustering to tell moulds apart
- Source: Jayson: hindi mo ba talaga kaya malaman if mag kakaiba sila ng shape
- What: Jayson asked if I can tell whether pavers have different shapes
- Fix: cluster_shapes.py: aligned-outline IoU clustering; 72 Arena pavers -> 2 clusters (36/36, within 0.97, between 0.79) = Typ1/Typ2

### [2026-11-16] RULE: Mirror = different face
- Source: Jayson: kapag baliktad ibang face na yan
- What: Shape comparison allowed mirror/flip as the same shape
- Fix: Only rotation (0/180) allowed in cluster_shapes.py; result unchanged: 2 shapes, 36/36
- Avoid: Never treat a mirrored outline as the same paver type/face
