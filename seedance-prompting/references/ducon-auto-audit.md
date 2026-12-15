# 🤖 DUCON AI GENERATION — AUTO-AUDIT GATE

> **RUNS AUTOMATICALLY. NOT OPTIONAL. NOT ON REQUEST.**
> Before delivering ANY Ducon image/video prompt, AND before calling ANY Higgsfield
> `generate_image` / `generate_video` / Jimeng render, this audit runs first.
> If ANY line = FAIL → BLOCK. Do not generate. Do not deliver. Fix → re-run → only then proceed.
> Show the filled scorecard to Jayson every time so he sees it passed.

---

## WHEN IT FIRES (automatic triggers)
- Any Ducon image prompt written (reference frames, START/END, staging shots)
- Any Ducon video/Seedance/Kling prompt written
- Immediately BEFORE any Higgsfield generation tool call (even a draft) — PRE-GEN gate
- Immediately AFTER any generation returns, BEFORE showing Jayson — POST-GEN gate
- Immediately BEFORE recommending Jayson render in Jimeng

## TWO GATES, NOT ONE
This checklist mixes checks that can only be answered from the PROMPT TEXT (run before you
generate) with checks that can only be answered by LOOKING AT THE RESULT (run after generation
returns). Do not treat the whole list as "pre-generation only" — that silently skips the
output checks below. Fire-and-forget (E6) means don't poll/wait WHILE a render is in progress;
it does NOT mean skip verifying the finished output before showing Jayson.

- **PRE-GEN (prompt-level, answerable before calling the tool):** A1-A7, B1-B3, B5, C4, C5,
  D1-D4, E1-E4, E7 (reference visual check — download + eyeball every reference before firing).
- **POST-GEN (output-level, answerable only after the image/video comes back):** A8, B4, B6,
  C1-C3, C6-C8, E5. Run this pass on the returned asset before it goes to Jayson — the audit
  is not complete until both passes are PASS.

---

## THE AUTO-AUDIT (20 checks, 5 blocks)

```
═══════════════════════════════════════════════════════════
DUCON AUTO-AUDIT — [name of prompt/asset] — [date]
═══════════════════════════════════════════════════════════

BLOCK A — IDENTITY (finished house present; only the yard transforms)
☐ A1. FINISHED house is a PROMINENT anchor + its OWN bare yard is
      in the SAME enclosure (ONE property, NOT a separate empty lot
      with the house as a neighbour)?                            [PASS/FAIL]
☐ A2. The bare ground clearly reads as THIS house's yard/garden/
      driveway (belongs to the villa), design target bare→Ducon?  [PASS/FAIL]
☐ A3. Building NEVER built/renovated/scaffolded/from-scratch?    [PASS/FAIL]
☐ A4. Transformation = the YARD/GROUND changing only?           [PASS/FAIL]
☐ A5. Prompt says "already built, untouched" for the house?      [PASS/FAIL]
☐ A6. Elevated aerial ~55–60° looking DOWN INTO the yard so the
      GROUND PLANE IS FULLY READABLE (design will be visible);
      NOT flat 90° top-down, NOT far/low where yard foreshortens? [PASS/FAIL]
☐ A7. Bare yard/ground fills a large readable portion of frame
      (it is the design canvas — must be clearly seen from above)? [PASS/FAIL]
☐ A8. CONSISTENCY: if this is an AFTER/derived frame, is it made by
      IMAGE-TO-IMAGE from the anchor (BEFORE) so villa+angle+neighbours+
      wall+gate+street are IDENTICAL, only the yard changed?
      (Never a separate text-to-image scene.)                     [PASS/FAIL/NA]

BLOCK B — DUCON DNA (real products + brand truth)
☐ B1. Only real Ducon products shown (pergolas/pavers/walkpaths/
      stone furniture/slabs/turf/fountains/kitchens/seating/terrains)? [PASS/FAIL]
☐ B2. Product names/colors/series/dimensions match the Ducon DB?  [PASS/FAIL]
☐ B3. Only Ducon trucks (DAF crane = delivery, tipper = debris)? [PASS/FAIL/NA]
☐ B4. Crane-only unload, BUNDLES only, no people on/in/behind?   [PASS/FAIL/NA]
☐ B5. Workers: yellow-green high-vis vests + yellow OR white
      hard hats (matches DNA manual §6), full crew?              [PASS/FAIL/NA]
☐ B6. 🪨 ALL surfaces ROUGH/MATTE — no shiny/gloss/wet/polished? [PASS/FAIL]
☐ B7. No building/house being made (products only, not structures)?[PASS/FAIL]

BLOCK C — ANTI-AI REALISM (10-rule skill)
☐ C1. Color variation across pavers + subtle joint texture?      [PASS/FAIL]
☐ C2. Subtle/broken specular (matte, not mirror), soft shadows?  [PASS/FAIL]
☐ C3. Atmospheric haze + slight vignette/aberration named?       [PASS/FAIL]
☐ C4. Anti-AI negative block present?                            [PASS/FAIL]
☐ C5. 🧼 CLEAN Dubai look — clean roads/sidewalk/yard, NO dirt,
      no mud, no trash/debris, no stains, no messy tracks?        [PASS/FAIL]
☐ C6. 📏 CORRECT SCALE — people human-sized vs the 2-storey villa
      (villa towers over them), pavers hand-size, no giant/tiny
      figures, real-world proportions?                           [PASS/FAIL]
☐ C7. 📍 CORRECT LOCATION — is this the SAME actual property/scene
      as the approved anchor (same villa, wall, plaza, flag, gate),
      not a newly-invented generic villa? Fixing scale must NEVER
      mean dropping the image reference and going text-to-image —
      that silently swaps the location. Keep the anchor image AND
      explicit scale/proportion instructions together.           [PASS/FAIL]
☐ C8. 🛠️ MODEL CHOICE CHECK — if this shot must match/derive from
      an existing anchor image, was an IMAGE-INPUT-CAPABLE model
      used (nano_banana / nano_banana_2 / nano_banana_2_lite /
      nano_banana_pro)? Z Image is TEXT-ONLY (no medias/image input)
      — NEVER use it for any derived/consistency-dependent shot,
      even as a "cheap draft." Cheap draft for a derived shot =
      nano_banana (1cr, supports image reference), NOT z_image.  [PASS/FAIL/NA]

BLOCK D — PROMPT HEALTH (Gate-8 + planting)
☐ D1. ≤ ~550 words (video) / concise (image)?                    [PASS/FAIL]
☐ D2. No unwanted noun named in DO-NOT (planting risk)?          [PASS/FAIL]
☐ D3. Max 2-3 explicit actions per beat (video)?                 [PASS/FAIL/NA]
☐ D4. No text/watermark/LOGO in output (Jayson adds logo)?       [PASS/FAIL]

BLOCK E — SESSION HARD RULES (Jul 13 2026)
☐ E1. Jayson informed + GO received BEFORE this generation?      [PASS/FAIL]
☐ E2. Lowest/draft quality first (420p/1k), not full-res?        [PASS/FAIL]
☐ E3. DRAFT uses cheapest model (Z Image ~0.15cr for NEW anchors
      only, nano_banana ~1cr for derived/consistency shots), NOT
      premium? Premium (Nano Banana Pro 2cr) = FINAL only, after
      Jayson approves the draft AND gives a fresh GO.             [PASS/FAIL]
☐ E4. VIDEO drafts ALWAYS 480p fast mode first (~7.5cr for 5s),
      NEVER 1080p/std on the first attempt — even if Jayson's
      request specifies 1080p, draft at 480p fast first, get
      approval, THEN render 1080p std on a fresh GO.              [PASS/FAIL/NA]
☐ E6. 📤 FIRE-AND-FORGET — after sending a generation job to
      Seedance/Higgsfield, do NOT poll/wait IN A LOOP while it
      renders. Report "sent, job id X" and stay available for
      Jayson. This does NOT skip the POST-GEN pass above — the
      moment the job completes (Jayson asks, or next natural
      turn), run the POST-GEN checks on the actual result before
      calling it delivered.                                      [PASS/FAIL/NA]
☐ E7. 🔍 REFERENCE VISUAL CHECK (MANDATORY, PRE-GEN) — BEFORE any
      generation call that uses media_ids/job_ids as references,
      DOWNLOAD each reference image and LOOK at it (Read tool),
      confirming: (a) each reference actually shows what its role
      claims (start_image = truly the "before" state, end_image =
      truly the "after" state, truck sheet = truck, workers sheet =
      workers); (b) start/end are not swapped; (c) the base image is
      the one Jayson intends (e.g. bare-yard version, NOT the designed
      version — chat-pasted images DO NOT reach Higgsfield; only
      uploaded media_ids or prior job_ids work). Never fire a
      generation on unverified references. (Added Jul 14 2026 —
      wrong-base incident: designed-yard media used instead of
      bare-yard job.)                                              [PASS/FAIL]
☐ E5. 🏃 CONTINUOUS SUBJECT MOTION (video) — are people/subjects
      described as an ONGOING action across the WHOLE clip
      ("continuously gesture/talk/point/shift, never pausing, from
      start to end"), NOT a static pose/state ("standing in a
      huddle, discussing")? A pose-only description reads as a
      freeze-frame to hold once the camera arrives — subjects will
      stop moving. Per higgsfield-troubleshoot: describe what
      MOVES continuously, not what IS (source: higgsfield-ai-
      prompt-skill, installed 2026-07-13).                        [PASS/FAIL/NA]

═══════════════════════════════════════════════════════════
RESULT: [X/20]  →  ALL PASS = PROCEED | ANY FAIL = BLOCKED
If BLOCKED → list failing lines → fix prompt → re-run audit
═══════════════════════════════════════════════════════════
```

---

## LIGHTING / POOL / DUSK EXCEPTIONS (conscious, not violations)
- Default: constant natural daylight matching references (no grading/weather drift).
- Pool: NOT in the standard §1/B1 product list (pergolas/pavers/walkpaths/stone furniture/
  slabs/turf/fountains/kitchens/seating/terrains) — it is an explicit off-catalog exception,
  not a confirmed Ducon DB product. Template-banned by default. Allowed ONLY when Jayson
  explicitly opts in for a specific job, and ONLY as an in-GROUND feature, never a built
  structure. Note it as a named exception in the audit scorecard (do not silently pass B1
  as if pool were a catalog product) until confirmed against `ducon_marketing_ops.db`.
- Dusk/night ending: allowed ONLY when the reference the job is modeled on ends at dusk,
  AND the END image is generated at that lighting so it stays reference-true. Flag it as
  a conscious exception in the audit note, not a silent drift.

## PROMOTION-TO-FINAL SUB-GATE (before any non-draft render)
Before re-rendering anything at higher quality:
☐ Jayson approved the draft?                                     [PASS/FAIL]
☐ Jayson gave a fresh GO for the higher-quality render?          [PASS/FAIL]
Both PASS or the full-res render does not happen.

---

## HISTORY OF WHAT THIS GATE CATCHES (why each check exists)
- A1–A5: "DUCON NEVER DO THE ENTIRE BUILDINGS.. BACKYARD ONLY" (Jul 13) — repeated mistake.
- B3–B4: wrong/non-Ducon trucks, individual pieces instead of bundles (Jul 11).
- C1–C4: plastic AI look on outdoor landscaping (anti-ai-look skill).
- D1–D3: over-stuffed prompt hallucinated + naming SUV planted it (Jul 11 A/B test).
- D4: "NEVER ADD DUCON LOGO" (Jul 13).
- E1–E2: "NEVER generate in Higgsfield without telling me / always 420p first" (Jul 13).
- E7: start/end reference mix-up suspicion + designed-yard base used instead of bare-yard job
  (Jul 14) — references must be downloaded and visually verified before every generation.
