# Ducon DAF Crane Truck — Reference Specs for AI Video Generation

Source: Truck reference image analyzed via Gemini 2.5 Flash, 2026-07-11.

## Quick Reference

| Attribute | Value |
|-----------|-------|
| Make/Model | DAF CF/XF (cab-over-engine) |
| Cab color | Bright white |
| Crane color | Bright orange (matching flatbed) |
| Crane type | ATLAS hydraulic knuckle boom loader crane |
| Attachment | Multi-tine grapple/claw (dark grey/black) |
| Axles | 3 (6x4 — 1 front steer, 2 rear drive) |
| Wheels | 10 total (2 front, 8 rear dual) |
| Cargo bed | Deep-sided open-top container, bright orange |
| Roof beacon | Amber (orange) warning light, center-mounted |
| Exhaust | Polished chrome/stainless vertical pipe, passenger side |
| Rear | Black underrun bar with yellow/black chevron stripes |
| Branding | Side panels have artistic murals (abstract patterns, historical figures, landscapes) |

## Cab Details

- **Grille:** Large, black, horizontally slatted with honeycomb mesh. Silver/grey trim bar above main grille.
- **Headlights:** Complex multi-element clear-lens with integrated DRLs/fog lights below main beam.
- **Bumper:** White, integrated with cab, lower black section.
- **Side mirrors:** Large black casings with multiple segments on black arms.
- **Roof:** White with black air deflector/spoiler. Central amber beacon. Thin antenna.
- **Exhaust:** Polished chrome vertical pipe with perforated heat shield, passenger side.
- **Fenders:** Black plastic over wheels.
- **Fuel tank:** Silver/metallic cylindrical, driver side chassis.
- **Steps:** Black textured steps to cab doors.
- **Windshield:** Large, slightly curved, tinted. Two wipers.

## Crane Details

- **Type:** Hydraulic knuckle boom loader crane with multiple articulated sections.
- **Attachment:** Multi-tine grapple/claw — designed for gripping bulk materials and bundled cargo.
- **Hydraulics:** Black hoses bundled along crane arms. Silver/black cylinders for actuation.
- **Operator station:** Small black seat with visible controls on crane's main column.
- **Stowed position:** Crane folds over front of flatbed, grapple facing rear. Yellow base plate visible at articulation point.
- **Outriggers:** Black rectangular hydraulic beams with circular feet, retracted when stowed.

## Cargo Bed Details

- **Type:** Deep-sided, open-top container.
- **Color:** Bright orange (interior + exterior).
- **Interior:** Grey/silver rectangular rack compartments lining inner walls — designed for organizing modular cargo (bundles).
- **Side panels:** Multi-panel artistic murals — abstract patterns, stylized landscapes (paths, trees, paved areas), historical figures in mosaic-like style. Earthy tones (browns, beiges, greens) within orange frame.
- **Rear panel:** Artwork of paved pathway/courtyard with geometric patterns, grey/brown/green tones.
- **Rear lights:** Standard red taillights, brake lights, amber turn signals in black housings.
- **No specific brand logos or readable text on flatbed itself.**

## Unloading Protocol (CRITICAL)

Blocks and pavers are ALWAYS bundled. The grapple/claw lifts ENTIRE BUNDLES — never individual pieces.

```
UNLOADING SEQUENCE:
1. Truck enters site
2. Truck parks at designated staging area
3. Outriggers deploy for stability
4. Crane unfolds from stowed position
5. Grapple grabs BUNDLE (not individual block)
6. Crane lifts bundle off flatbed
7. Bundle placed on ground at staging area
8. Repeat for remaining bundles
9. Crane folds back to stowed position
10. Outriggers retract
11. Truck exits site
```

## What to NEVER Show

- Individual blocks/pavers being lifted one-by-one
- Workers carrying single blocks off the truck
- **Workers inside, on top of, or behind the truck — BAWAL ang tao sa loob ng truck, sa cargo bed, o sa likuran (Jayson, Jul 11 2026)**
- **Workers climbing on, riding in, standing in, or reaching into the truck bed**
- **Workers unloading the truck in any way — the CRANE alone unloads and stacks all bundles on the ground; workers only pick up from bundles already on the ground**
- Forklift unloading (no forklift — crane + grapple only)
- Hook or sling attachment (grapple/claw only)
- Crane grabbing loose/unbundled material

## Crane Behavior Rules (Jayson explicit, Jul 14 2026 — HARD LOCK)

The crane truck's ONLY job in any scene:
1. **Lower paver bundles SLOWLY, ONE AT A TIME** — deliberate, careful crane
   motion, one bundle per lift, never two at once, never fast/jerky.
2. **All bundles land GROUPED TOGETHER in ONE staging spot** near the truck —
   a neat cluster of stacked bundles side by side. NEVER scattered around
   the yard, never one bundle here and another across the site.
3. **The crane does NOTHING else.** It lifts bundles, lowers bundles, folds
   away. It never touches the ground work, never spreads material, never
   gestures, never interacts with pavers/turf/plants in any way.
4. **BANNED weird action:** crane used like a paintbrush / spreader /
   magic wand "painting" pavers or turf onto the ground as it sweeps. The
   crane arm must never cause ground surfaces to appear. Ground work is
   done ONLY by kneeling workers, never by the crane. (Caught in a Jul 14
   generation — crane motion visually "painting" the yard. Instant FAIL.)
5. **BUNDLES ACCUMULATE — the pile visibly GROWS and STAYS.** (Jayson,
   Jul 14 2026) Each bundle the crane lowers remains VISIBLE on the ground
   and the staging pile grows bundle by bundle — 1 bundle, then 2 beside
   it, then 3, stacking into a real accumulating pile ("nagtatambak
   talaga"). Bundles must NEVER vanish right after touching the ground.
   If a lowered bundle disappears in the next moment = instant FAIL,
   re-render.

## Mandatory Prompt Lines (include in every truck scene)

```
No workers on, inside, or behind the truck — the crane alone unloads and stacks all bundles on the ground.
The crane lowers ONE bundle at a time, slowly, and stacks all bundles together in ONE neat staging cluster beside the truck — bundles are never scattered around the yard.
The crane only lifts and lowers bundles — it never spreads, paints, sweeps, or causes any ground surface to appear; all ground work is done by kneeling workers only.
Every lowered bundle stays visible on the ground and the staging pile grows bundle by bundle into a real accumulating stack — bundles never disappear after being placed.
The truck never vanishes — if the truck leaves the site, it is SEEN driving out through the gate on camera before it is gone.
```

## Anti-Patterns for AI Video Prompts

| Wrong | Right |
|-------|-------|
| "Worker picks up a block from the truck" | "Crane grapple lifts a bundle of pavers from the flatbed" |
| "Pavers are unloaded one by one" | "Bundled pavers are lifted off in stacks" |
| "Crane hook swings down" | "Grapple claw grips the bundle and swings" |
| "Loose blocks scattered on flatbed" | "Neatly stacked bundles in rack compartments" |
