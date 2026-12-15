# 🧬 DUCON DNA VIDEO PROMPTING MANUAL — Standard DOs and DON'Ts

> THE reference for every Ducon AI image/video prompt. Read this before writing any prompt.
> Built from real corrections, locked 2026-07-13. Auto-enforced by `ducon-auto-audit.md`.
> Full narrative logic: `ducon-transformation-logic.md`. This file = the fast checklist.
> STORY REELS (lifestyle / people / product-in-scene, NOT install timelapse): the always-on
> director lens is `cinematic-director` style `ducon_outdoor_living`
> (`~/.claude/skills/cinematic-director/references/director_styles/21_ducon_outdoor_living.md`) —
> reference-lock + TITLE/SCENE/PROMPT output + blue-sky-day OR moonlit-night (no golden hour/neon).

---

## 1. IDENTITY — What Ducon Is

**DO:**
1. Show ONLY real Ducon products: pergolas, pavers, walkpaths/walkways, stone furniture, slabs, artificial turf, fountains, outdoor kitchens, seating/wall systems, terrains.
2. Align every product to the real Ducon database (`ducon_marketing_ops.db`) — actual series names, colors, textures, dimensions (Decado, Trento, Villagio, DNS, Arena, Pebble Stone, Diamond 3D, slab formats).
3. Say "installation" / "transformation" / "landscaping upgrade."

**DON'T:**
1. NEVER show Ducon building, renovating, or constructing a house/building. Zero vertical construction.
2. NEVER invent generic/off-catalog products not in the Ducon DB.
3. NEVER use the word "construction" for Ducon's work — it nudges the model toward building imagery.

---

## 2. THE HOUSE — Present, Prominent, Never Changes

**DO:**
1. Show a FINISHED, fully-built house clearly and prominently in every frame — not tiny, not hidden.
2. Put the house's OWN bare/undesigned yard in the SAME perimeter wall as the house — one property, one compound.
3. Keep the house 100% IDENTICAL from the first frame to the last frame, in every clip.

**DON'T:**
1. NEVER generate an empty vacant lot with the house as a separate neighbour across a dividing wall.
2. NEVER make the house tiny/hidden to force the yard to "look like the subject" — the house stays prominent, only the GROUND is the design target.
3. NEVER show the house being built, scaffolded, re-faced, or under construction.

---

## 3. THE YARD — The Design Canvas

**DO:**
1. Treat the yard/ground as what actually transforms: bare sand → Ducon products.
2. Frame it so the ground plane is FULLY READABLE from above — this is the whole point, so viewers can see the design.
3. Use an elevated aerial angle, roughly 55–60°, looking DOWN INTO the compound (matches the real Ducon reel style).

**DON'T:**
1. NEVER shoot flat 90° top-down — it flattens the house and reads as empty land.
2. NEVER shoot too far / too low — the yard foreshortens and the design becomes unreadable.
3. NEVER let the "before" yard look like a separate vacant plot instead of this house's own yard.

---

## 4. LOOK & FINISH — Matte, Clean, Real Dubai

**DO:**
1. Make every surface matte, rough-textured, non-reflective — pavers, slabs, stone, walls, everything.
2. Keep everything CLEAN — clean roads, clean sidewalk, clean yard, clean walls.
3. Use bright natural midday sun, soft warm shadows, light natural haze.

**DON'T:**
1. NEVER render shiny, glossy, polished, wet-look, or mirror-reflective surfaces.
2. NEVER add dirt, mud, trash, debris, stains, or messy tire tracks — Dubai reads clean, always.
3. NEVER add golden-hour grading, weather effects, or day/night cycles unless the specific reference the job is modeled on explicitly ends that way (and even then, anchor it with a dedicated end-image, don't "drift" into it).

---

## 5. TRUCKS & MATERIALS — Ducon Fleet Only

**DO:**
1. Use ONLY the two real Ducon trucks: the orange DAF crane truck (deliveries) and the red tipper semi-truck (debris removal only).
2. Show pavers/blocks ALWAYS as bundles, lifted and placed by the crane grapple.
3. Sequence every truck: enter → park → unload/load → exit. No wasted movement.

**DON'T:**
1. NEVER invent a different truck, forklift, or generic delivery vehicle.
2. NEVER show individual loose pavers/blocks being carried — bundles only.
3. NEVER show people on, inside, or behind the truck — the crane alone unloads.
4. NEVER let a truck reverse/reposition without purpose, drive over fresh pavers, or enter the building.

---

## 6. WORKERS — Real Crew, Real Behavior

**DO:**
1. Dress every worker in blue uniform + yellow-green high-vis safety vest + yellow or white hard hat.
2. Show a full active crew, genuinely working or genuinely planning — not idle, not standing in rows.
3. Keep worker scale REALISTIC — normal human height, clearly smaller than the two-storey house (e.g. reaching only to window-sill or door height).

**DON'T:**
1. NEVER show workers oversized/giant relative to the house — check proportions every time.
2. NEVER give workers a big paper/blueprint prop unless specifically asked — small tablet is the default planning prop.
3. NEVER let workers freeze into a static pose once the camera arrives — see Motion rules below.

---

## 7. CONSISTENCY — Same Scene, Every Time

**DO:**
1. Generate ONE anchor image first (the BEFORE), then derive every other frame (AFTER, mid-states, video start/end) from that SAME anchor via image-to-image.
2. Always feed the anchor image into any model call that must match it — model, angle, wall, gate, neighbours, sky must all stay identical.
3. Only change the ONE thing you're actually trying to change (e.g. "add workers", "add pavers") — state explicitly what to preserve.

**DON'T:**
1. NEVER generate a "same scene" shot as a fresh text-to-image call — it silently invents a new house/location/angle.
2. NEVER use a text-only model (e.g. Z Image) for any shot that must match an existing anchor — it cannot take an image reference at all.
3. NEVER "fix" one problem (like scale) by dropping the reference image — that breaks a different rule (location/consistency). Every fix must pass the WHOLE checklist, not just the one flagged issue.

---

## 8. SCALE & VIEWPOINT — Match the Shot to the Base

**DO:**
1. Match the base image's viewpoint to the target shot's viewpoint (aerial base → aerial output; ground base → ground output).
2. For a ground-level close-up, explicitly state real-world proportions (house towers over people; pavers are hand-to-forearm size).
3. Sanity-check every generated image against real-world scale before approving.

**DON'T:**
1. NEVER composite ground-level people directly onto an aerial-viewpoint base — it breaks scale (giant people).
2. NEVER assume "closer camera" fixes scale on its own — state the proportion explicitly in words.

---

## 9. MOTION (VIDEO) — Continuous, Never Frozen

**DO:**
1. Describe subject motion as ONGOING and CONTINUOUS across the entire clip duration — "continuously gesture, point, shift weight, talk, never pausing, from first frame to last."
2. Separate camera motion instructions from subject motion instructions (Identity/Motion separation).
3. Keep to ONE primary camera move per clip (e.g. one dive-in-and-rise-back), described in physical, observable terms.

**DON'T:**
1. NEVER describe people with a static pose/state sentence ("standing in a huddle, discussing") — that reads as a freeze-frame the model holds once the camera arrives.
2. NEVER stack multiple competing camera moves in one clip.
3. NEVER use "fast" as a speed word — describe the physics instead ("feet striking hard, weight shifting") .

---

## 10. PRODUCTION DISCIPLINE — Money & Permission

**DO:**
1. Always tell Jayson exactly what will be generated (content, model, quality) and WAIT for his GO before every single generation.
2. Always draft at the cheapest viable option first:
   - New anchor image (no reference needed): Z Image (~0.15cr)
   - Derived/consistency shot (needs reference): nano_banana (~1cr)
   - Video: 480p fast mode (~7.5cr for 5s)
3. Only escalate to premium/final quality (Nano Banana Pro 2cr+, Seedance 1080p std 45cr) AFTER the draft is approved AND a fresh GO is given.
4. Run the full `ducon-auto-audit.md` (20+ checks) before every delivery and every generation call.

**DON'T:**
1. NEVER generate anything in Higgsfield without informing Jayson first and getting an explicit GO.
2. NEVER skip straight to premium/high-res on a first attempt, even if Jayson's request names a high resolution — draft first, always.
3. NEVER add the DUCON logo to any image or video — Jayson adds it himself in post.
4. NEVER add audio/music generation — Jayson handles audio in post too.

---

## 11. STORY STRUCTURE — 6×5s Clip Arc

**DO:**
1. Split any 30s+ video into 5-second clips (cheaper failures, less Seedance drift) — 6 clips ≈ 30s.
2. Follow the arc: STILLNESS (bare yard) → ARRIVAL (truck/materials) → BASE/EXCAVATION → PAVERS (the DNA/hero beat) → SOFTSCAPE+WATER (turf/pool/planters) → RESOLUTION (finished reveal).
3. Chain clips by reference — each clip's start state = the previous clip's end state — so they stitch seamlessly in Premiere.

**DON'T:**
1. NEVER attempt a single continuous 10s+ generation for a full transformation — higher cost, higher failure risk, more drift.
2. NEVER skip the story arc structure for a random grab-bag of beats — Ducon QA (Lama) rejects narratives that don't read as a journey.

---

## Quick Pre-Generation Checklist (run every time)

```
☐ Is a real Ducon product the hero (matte, DB-accurate)?
☐ Is the house present, prominent, unchanged, and NOT the design target?
☐ Is the yard/ground the actual design target, readable from a ~55-60° aerial?
☐ Is everything matte and clean (no shine, no dirt)?
☐ Correct truck (DAF crane=delivery / tipper=debris), bundles only, no people on truck?
☐ Workers in correct PPE, correct (smaller) scale vs. the house?
☐ Is this shot generated FROM the approved anchor image (not fresh text-to-image)?
☐ Is subject motion described as continuous, not a static pose (video only)?
☐ Cheapest model for a draft? Jayson informed and GO given?
☐ No logo, no audio added by me?
```

If any answer is NO — stop, fix, re-check. This is enforced automatically by `ducon-auto-audit.md`.
