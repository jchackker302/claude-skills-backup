---
name: reel-shot-planner
description: >
  Shot-count and production planner for AI car reels. Calculates how many
  Nano Banana ref images and Kling 2.5 720p clips to generate for a target
  reel — by pacing style — accounting for clip-slicing, Kling retry/fail rate,
  and the Nano Banana daily quota bottleneck. Outputs a scene/shot/clip plan
  and batch schedule. Auto-trigger when planning a reel, asking "how many
  clips/videos", or starting a Method 1 build.
---

# REEL SHOT PLANNER

A viral car reel is NOT 6 clips. Fast multi-scene reels run 25-30 cuts. This
skill estimates exactly how many assets to generate before a build starts, so
no reel stalls halfway for lack of footage.

Auto-apply when planning a reel, when asked "how many clips/videos", or at the
start of a Method 1 build.

---

## 1. THREE THINGS — do not confuse them

- **Scene** = a location/setup (wet street, tunnel, desert). A reel = 3-5 scenes.
- **Shot** = one cut in the final edit. Shot count = the pacing/phasing.
- **Clip** = one Kling generation (5s). NOT 1 clip = 1 shot.

One 5s Kling clip can be sliced into 2-4 final cuts in the edit (a 0.5s slice,
a 1.5s slice, a slowmo pass, a speed-ramp, a re-used angle). This slicing is
why viral reels look like "so many videos" — they are not all separate gens.

---

## 2. THE FORMULA

```
CLIPS TO GENERATE = (reel duration / avg shot length) / slice_factor × retry_factor

slice_factor = 2.5   one 5s clip yields ~2.5 final cuts
retry_factor = 1.5 slow / 2.0 medium / 2.5 fast
               (Kling fails sometimes — direction bug, morph — regenerate)
```

Always overshoot. Editor shoot ratio: produce 1.5-2x the footage the final
reel uses. Only the best cuts make the edit.

---

## 3. ESTIMATE TABLE — by pacing style

| Style | Length | Avg shot | Final cuts | KLING CLIPS to gen | Nano Banana imgs |
|---|---|---|---|---|---|
| Slow cinematic (zp_cinema) | 18-20s | ~3s | 6-7 | **10-12** | 7-9 |
| Medium pace | 20s | ~1.5s | 13-15 | **15-20** | 10-14 |
| Fast multi-scene viral | 20-25s | ~0.7-1s | 25-30 | **30-40** | 16-22 |

Fast viral build = 30-40 Kling clips, from 4-5 scenes, 6-8 clips per scene.

---

## 4. THE REAL BOTTLENECK

- **Kling 2.5 = unlimited** for Jayson. 40 clips is free — costs only time
  (minutes per generation). Retries are free.
- **Nano Banana 2 = ~20 images/day** free quota. Each unique angle needs one
  ref image. A fast reel needs 16-22 ref images.

So the constraint is NOT Kling — it is the Nano Banana daily quota. One fast
viral reel ≈ a full day of Nano Banana image generation just for ref images.

Cut the image count: reuse one ref image for multiple Kling clips (different
motion prompts off the same still), and reuse scene plates across shots.

---

## 5. BATCH SCHEDULE — one fast viral reel (2 days)

**Day 1 — Images:** Nano Banana, generate 16-22 ref images. Burn the 20/day
quota, finish the rest next morning. 2K resolution, 9:16 forced via transparent
PNG (see nano-banana-2-x1 skill).

**Day 1-2 — Video:** Kling 2.5, 30-40 clips, 6-8 per scene. Same direction per
scene to avoid the U-turn bug (see kling-2-5-720p skill). 5s clips.

**Day 2 — Edit:** slice clips into cuts, beat-sync, 6-layer sound design
(see car-reel-sound-design skill), color grade, export 1080p.

Slow cinematic reel = 1 day total. Fast viral = 2 days.

---

## 6. SCENE / SHOT / CLIP PLAN TEMPLATE

Fill before any build:

```
REEL: <name>          STYLE: <slow/medium/fast>      TARGET: <Xs>
FINAL CUTS: <N>        CLIPS TO GEN: <N>     REF IMAGES: <N>

SCENE 1 — <location>           clips: <n>   direction: <L/R/toward/away>
  ref images: <list>
  clip prompts: <1-line each>
SCENE 2 — <location>           clips: <n>   direction: <...>
  ...
SCENE 3-5 — <...>

MUSIC: <trending track + tempo>
HOOK (0-3s): <which scene/shot>
```

---

## 7. RULES

- Plan scene/shot/clip counts BEFORE generating anything.
- Overshoot 1.5-2x — never generate exactly the final count.
- Reuse ref images across multiple Kling clips to beat the 20/day quota.
- Group clips by scene; keep one direction per scene (U-turn bug).
- Fast viral = 30-40 clips minimum. Do not under-build and stall.
- Kling clips = 5s (less drift, easier to slice and chain than 10s).
