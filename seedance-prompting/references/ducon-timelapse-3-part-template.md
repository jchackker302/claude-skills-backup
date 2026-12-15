# DUCON TIMELAPSE — 3-Part Seedance Template

Complete template for truck unloading timelapse sequence.

## ARRIVAL (5 seconds)

```
@[truck_image_ref] as the starting frame for truck positioning, site context, and lighting.

Total duration: 5 seconds.

0.0–0.5s: Silent. Truck already stationary at delivery spot. Amber beacon flashing.
0.5–3.0s: "Deploying outriggers" — hydraulic outriggers extend from sides, stabilize truck.
3.0–5.0s: Outriggers fully deployed. Truck stable, ready for unloading. Silent.

Truck: DAF CF/XF white cab, orange crane+flatbed, amber roof beacon, yellow/black chevron rear bar.
Workers: MANY workers visible, light green vests, white hard hats.
Site: outdoor delivery spot, clear ground, daylight (golden hour if available).
Camera: Wide establishing shot → medium close-up on outrigger deployment.

No camera movement. Static locked-off shot. Photorealistic. Ultra-detailed. Film grain. ARRI ALEXA.
Duration: 5 seconds exactly.
```

## UNLOAD (5 seconds)

```
@[truck_image_ref] as the starting frame for crane positioning and cargo reference.

Total duration: 5 seconds.

0.0–1.5s: Knuckle boom crane unfolds from stowed position over flatbed. Grapple opens.
1.5–3.0s: Grapple grabs LARGE BUNDLE of blocks/pavers from flatbed rack. Multiple pieces bundled together.
3.0–5.0s: Crane swings, lowers bundle to ground. Bundle touches down. Crane returns for next bundle. Silent.

Truck: DAF white cab, orange crane+flatbed. Crane folds/swings visibly (hydraulic motion).
Cargo: BUNDLES ONLY (never individual pieces). Large multi-unit stacks. Grapple has solid grip.
Workers: Many workers guide placement, light green vests, white hard hats.
Site: Same outdoor spot. Ground receiving cargo.

No camera movement. Close-up on crane mechanics. Slow, methodical motion. Photorealistic. Film grain.
Duration: 5 seconds exactly.
```

## DEPARTURE (5 seconds)

```
@[truck_image_ref] as the starting frame for exit positioning.

Total duration: 5 seconds.

0.0–2.0s: Crane folds back to stowed position over flatbed. Hydraulic folding sequence visible.
2.0–4.0s: Outriggers retract into truck frame. Truck powers up.
4.0–5.0s: Truck exits frame, site clear. Beacon lights fade as truck departs. Silent.

Truck: DAF white cab, orange crane+flatbed exiting.
Motion: Smooth reverse motion, clean exit. No jerks. Professional driving.
Site: Delivery spot now empty, bundles placed, ready for installation.
Workers: Wave goodbye, stand clear of truck path.

No camera movement. Medium wide shot → full site reveal. Photorealistic. Film grain. ARRI.
Duration: 5 seconds exactly.
```

## Critical Rules (Non-Negotiable)

1. **Bundles only.** Grapple grabs bundle → entire bundle lifts → places on ground. NEVER individual pieces.
2. **Truck stays outside.** Truck never enters building. Crane reaches in from outside. Truck stationary.
3. **Many workers.** Not 3-5. Maraming tao. All light green vests + white hard hats.
4. **Stationary arrival.** Truck already at spot when sequence starts. No approach shot. Diretso outriggers.
5. **Timing locked.** Each part is 5 seconds. Total 15 seconds. Do not vary.

## Anti-AI Realism Rules

- Pavers: color variation across units, not uniform
- Shadows: warm amber + cool blue, not neutral gray
- Dust: micro-dust in grout lines, on equipment
- Workers: asymmetric positioning, natural stance
- Truck: realistic hydraulic motion, not instant
- Edge wear: micro-chips on blocks, rounded corners
- Atmospheric: slight haze on distant background

## Prompt Formula

When generating:

1. **Complete formula always.** Every prompt must use full structure — [0s][3s][5s], shot specs, action, quality suffix.
2. **Split when overloaded.** If instructions are sobra-sobra, split into 3 separate prompts (ARRIVAL / UNLOAD / DEPARTURE). Don't force everything into one prompt.
3. **Reference-locked.** Only specify changes from reference image. Never invent elements not in reference.
