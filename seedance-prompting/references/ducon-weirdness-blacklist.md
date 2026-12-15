# DUCON WEIRDNESS BLACKLIST — What Makes AI Results Look Wrong

Grounded in `ducon_marketing_ops.db` (installation_process 36 steps / 10 phases, products, services) + Jayson's corrections (Jul 11, 2026). Use this to pre-check every Ducon prompt and to build DO-NOT blocks.

---

## 1. PROCESS ORDER VIOLATIONS (from installation_process table)

The real sequence is: excavate → geotextile → base aggregate → compact → sharp sand → screed → lay pavers row by row → cut edges → compact (rubber pad) → joint sand → mist water. AI breaking this order looks instantly fake to anyone in the industry.

- ❌ Pavers laid directly on raw sand/dirt with no base preparation visible
- ❌ Finished surface appearing in random patches or from the center outward — real laying grows **row by row from one reference edge** (gate toward villa, or wall outward)
- ❌ Herringbone pattern changing direction or scale mid-surface
- ❌ Compactor running BEFORE pavers are laid, or compacting the loose sand bed (DB rule 3.3: DO NOT COMPACT sand bed)
- ❌ Joint sand / finishing appearing before all pavers are down
- ❌ Turf appearing as paint spreading or tiles — real turf comes in ROLLS that are unrolled, cut, seamed, then infilled
- ❌ Multiple phases at 100% simultaneously in one instant jump — phases overlap but progress must read as gradual

## 2. PHYSICS / MATERIAL VIOLATIONS

- ❌ Pavers flying, floating, self-assembling, or snapping into place like magnets
- ❌ Pavers sliding/dragging across the sand (DB rule 4.3: placed straight down, never slid)
- ❌ Bundles hovering without crane contact; straps invisible
- ❌ Crane arm bending like rubber, extending beyond physical length, or grapple passing through material
- ❌ Giant or tiny pavers relative to workers (real: 640×160×80mm max — hand-to-forearm size)
- ❌ Materials that shrink/grow; staging pile that never diminishes while surfaces grow
- ❌ Perfectly clean site during active work — real installation has cut dust, sand piles, staged bundles, tools on ground

## 3. VEHICLE WEIRDNESS

- ❌ Any truck other than the two Ducon trucks (DAF crane = delivery, red tipper = debris only)
- ❌ People inside, on top of, or behind the truck — CRANE ALONE unloads (Jayson hard rule)
- ❌ Truck morphing shape/color between shots; murals changing artwork
- ❌ Wheels not rotating while truck moves; truck sliding sideways/drifting
- ❌ Truck driving over freshly laid pavers or wet areas
- ❌ Truck entering the building or passing through walls/gate posts
- ❌ Forklifts, cement mixers, tower cranes, excavators appearing uninvited (excavator ONLY if excavation phase is scripted)
- ❌ The silver SUV (end-frame element) appearing during active installation — it arrives only in the final completed shot

## 4. PEOPLE WEIRDNESS

- ❌ Fewer than a full crew (Jayson rule: MANY workers, not 3-5)
- ❌ Workers without light green vest + white hard hat; casual-clothes people on site
- ❌ Workers teleporting, merging, duplicating, or walking through objects/materials
- ❌ Workers unloading the truck by hand or standing in the truck bed
- ❌ Extra limbs, melted hands, floating tools — keep worker shots wide/medium, avoid close-up hands
- ❌ Children, pets, bystanders inside the site
- ❌ Workers idle/standing in rows doing nothing (Lama rejects idle workers — active installation only)

## 5. SCENE / CONTINUITY WEIRDNESS

- ❌ The villa changing in ANY way — Ducon never touches the building (no scaffolding on the subject villa, no painting, no windows changing)
- ❌ Perimeter wall changing height, color, or pier design
- ❌ Background neighbor buildings progressing/changing — the neighbor construction site with scaffolding exists in the references and must stay FROZEN exactly as-is; no workers on neighbor buildings
- ❌ New trees, palm trees, bushes sprouting that are not in the END reference
- ❌ Flags multiplying; planters multiplying or migrating
- ❌ Lighting/weather drift: golden hour, day/night cycles, cloud shadows, rain (Jayson rule: constant natural daylight matching references)
- ❌ Camera drift: any pan/tilt/zoom/orbit on a locked-off aerial shot
- ❌ Road markings, sidewalk, or street changing
- ❌ Boxes at the villa door appearing/disappearing mid-sequence (they exist in both references — keep them)

## 6. READY-TO-PASTE DO-NOT BLOCK (Ducon timelapse)

```
DO NOT: pavers appearing without workers laying them, surfaces materializing in patches, pavers directly on raw sand without base layers, turf spreading like paint, compactor before pavers, bundles floating, crane bending unnaturally, crane used like a paintbrush or spreader or magic wand, crane sweeping surfaces into existence, crane touching or spreading pavers/turf/plants, bundles dropped scattered around the yard instead of one neat staging cluster, more than one bundle lifted at a time, fast jerky crane motion, giant or tiny pavers, people inside or on or behind the truck, workers unloading the truck, trucks other than the Ducon DAF crane truck, truck driving on fresh pavers, SUV present during installation, fewer workers than a full crew, workers without green vests and white hard hats, idle workers, duplicated or merging people, any change to the villa or perimeter wall, scaffolding on the subject villa, progress on background neighbor buildings, new trees or plants not in the end reference, multiplying flags or planters, lighting changes, golden hour, day/night cycle, weather effects, camera movement, on-screen text, watermark.
```

## 6.5 CONTINUITY RULES — NO SUDDEN TRANSITIONS (Jayson explicit, Jul 14 2026, HARD LOCK)

Every state change in a Ducon video must be VISIBLY CONTINUOUS on screen.
Nothing pops in, nothing vanishes, nothing jump-cuts between states.

1. **No sudden scene changes** — the shot never jumps from state A to state
   B without showing the transition happening. If something is different
   between two moments, the viewer must have SEEN it change.
2. **Truck exit must be VISIBLE** — when the truck leaves, it must be seen
   driving out through the gate on camera. A truck that is present in one
   moment and gone in the next = instant FAIL, re-render.
3. **Paver-laying process must be VISIBLE** — workers seen placing pavers,
   the paved area growing continuously frame to frame from where they
   kneel. Bare-to-paved without visible laying action = instant FAIL.
4. Same applies to every element: turf (seen unrolling), plants (seen being
   planted), pergola (seen being assembled), bundles (seen being lowered
   and accumulating). Existence changes require on-screen cause.
5. **FAST + VISIBLE, hindi SLOW** (Jayson, Jul 14 2026) — Ducon timelapse
   pacing is FAST/sped-up (hyperlapse energy), pero ang bilis ay galing sa
   SPED-UP VISIBLE MOTION, hindi sa pag-skip ng steps. Tamang mental model:
   real footage na pinabilis 10x — bawat crane lift, bawat paver na
   nailapag, bawat hakbang ay nasa screen pa rin, mabilis lang ang galaw.
   "Slow deliberate motion" = WRONG (boring, hindi timelapse). "Fast na may
   nawawalang steps" = WRONG din (teleport). Target: mabilis na animation
   kung saan kita pa rin ang kompletong proseso.

**ROOT CAUSE + REQUIRED FIX:** one short clip (5-10s) CANNOT hold 5-6
construction stages — the model compresses by teleporting/jump-cutting.
This is why these failures repeat. MANDATORY: when a transformation has
more than ~2 stages, SPLIT it into multiple clips (see
`ducon-timelapse-3-part-template.md`), each clip covering 1-2 stages with
its own start/end frame pair, chained end-to-start. Never stuff a full
transformation into one clip and hope.

## 7. PRE-SUBMIT WEIRDNESS CHECK (run before every Ducon generation)

1. Layer/process order correct or intentionally simplified? (never inverted)
2. Progress direction defined (from which edge)?
3. Crane-only unloading stated + no-people-on-truck line included?
4. End-frame-only elements (SUV) excluded from mid-sequence?
5. Background/neighbors frozen explicitly?
6. Lighting locked to references (no grading/weather)?
7. Worker count + PPE stated?
8. DO-NOT block attached?
