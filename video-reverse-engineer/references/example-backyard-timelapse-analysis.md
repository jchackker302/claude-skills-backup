# Worked Example — Backyard Transformation Short (24s, portrait)

Source: a downloaded Pinterest short-form clip, backyard renovation theme.
Metadata: 24.07s duration, 720×1280 (portrait), 30fps, h264/aac.

This is a fully worked example of the `video-reverse-engineer` procedure —
use it as the template shape when analyzing a new video.

## Shot-by-shot breakdown

| Time | Camera | Subject/action | Lighting/grade | Editing |
|---|---|---|---|---|
| 0–2s | Locked-off static, elevated ~50–55° looking down into the yard | Neglected/overgrown yard, deteriorated open-frame pergola structure, patchy ground, clutter in raised planter beds | Flat overcast daylight | Opening hold, no cut |
| 2–8s | Same locked position | Motion-blurred figures (fast speed-ramp) actively working — cladding being fitted to the pergola frame, clutter removed from planters | Daylight, no grade shift yet | Continuous take, speed-ramped (no cuts) |
| 8–14s | Same locked position | Path resurfaced (large-format stepping-stone pavers), planter beds emptied and filled with fresh soil, bundled turf/paver material staged at the yard's edges | Daylight | Continuous, same shot |
| 14–20s | Same locked position | Turf laid across the ground, ornamental plants installed in the beds, outdoor furniture set (sectional lounge seating, coffee table, two hanging egg-chairs either side), a circular decorative wall panel installed on a slatted-wood feature wall | **Sky visibly grades from daylight → dusk (warm orange/magenta gradient) → night** | Continuous, same shot — the day-to-night arc IS the transition device, not a cut |
| 20–22s | Same locked position | Landscape and accent lighting switch on progressively (ground-level path lights, wall sconces either side of the feature panel, a light strip under the seating platform) | Full night, warm (~2700K) accent lighting against cool ambient sky | Continuous |
| 22–24s | **Slow push-in / zoom** from the full wide shot toward the feature wall and seating area | Final hero framing tightens on the finished lounge nook | Warm, intimate, interior-style glow | The ONLY camera movement in the entire clip — placed at the very end as the closing reveal |

## Identified technique pattern

**"Single locked-off elevated shot + in-frame time-lapse + day-to-night
lighting arc + one push-in reveal at the very end."**

Why this pattern is effective and cheap to replicate:
- Zero cuts = zero consistency risk between shots (no re-generating a second
  angle that has to match the first).
- All "transformation" storytelling is carried by (a) speed-ramped motion
  blur during the work phase and (b) a sky/lighting grade shift from day to
  night — both are single continuous-shot techniques, not editing tricks.
- The push-in is saved for literally the last ~2 seconds — a single moment
  of camera movement reads as a deliberate "reveal," not a jarring change,
  precisely because it's the only movement in the whole clip.
- On-screen text/branding sits in a fixed corner throughout — a static
  overlay, unrelated to the camera/lighting technique itself.

## Reusable prompt scaffold derived from this pattern

```
Static locked-off elevated aerial shot from a ~50-55° angle looking down into
the [SUBJECT SPACE], tripod-locked for the first ~90% of the duration — no
pan, no tilt, no zoom, no drift. [SUBJECT'S FIXED BACKDROP — building/wall/
structure] stays unchanged throughout.

[0s–X%] Establishing state: [describe starting condition — neglected/bare/
unfinished].

[X%–Y%] Accelerated time-lapse, workers/motion visibly busy transforming the
space — describe motion as continuous and blurred where speed is ramped,
never as a held pose.

[Y%–Z%] Materials/objects installed progressively, one described stage at a
time, in a clear systematic order.

[Z%–90%] Lighting/sky arc: [daylight → dusk → night, OR whatever arc fits the
brief] — this IS the transition device, describe it as a continuous gradient
across this whole window, not a hard cut.

[final ~8-10% of duration] The ONLY camera movement in the entire clip: a
slow push-in from the wide shot toward [the hero feature] as the closing
reveal frame.

Strictly forbidden: additional camera cuts or angle changes anywhere except
the single closing push-in; hard scene cuts (this is one continuous shot);
lighting arc jumping instead of gradient shifting; workers/subjects freezing
mid-motion when the camera is otherwise static.
```

This scaffold is a direct drop-in companion to the existing
`seedance-prompting/references/ducon-backyard-timelapse-template.md` and
`ducon-timelapse-3-part-template.md` — the push-in-reveal beat is a technique
those templates don't currently use and can be added as an optional closing
beat.
