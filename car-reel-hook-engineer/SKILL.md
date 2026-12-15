---
name: car-reel-hook-engineer
description: >
  Engineers the first 3 seconds of an AI car reel — the hook. Up to 50% of
  viewers drop in 3 seconds; 3-second hold rate decides whether the reel hits
  Explore. Covers visual hook types, mute-first design, first-frame text,
  hook-shot selection, the hook scorecard, and car-specific hook patterns.
  Auto-trigger when planning a reel, building the first shot, or asked to
  improve a hook / opening.
---

# CAR REEL HOOK ENGINEER

The first 3 seconds decide the reel. Up to 50% of viewers leave inside 3
seconds. A 3-second hold above 60% gets 5-10x more reach than one below 40%.
The hook is not part of the reel — it IS the reel's survival.

Engineer the hook BEFORE generating any other shot. Auto-apply when planning
a reel, building the opening, or improving a weak opener.

---

## 1. THE 3-SECOND LAW

- 0.0-0.5s: the thumb-stop. The frame must stop the scroll instantly.
- 0.5-2.0s: the hold. Something must escalate or promise more.
- 2.0-3.0s: the commit. The viewer decides to stay for the whole reel.

If nothing happens in the first second, the reel is dead — algorithm never
pushes it to Explore.

---

## 2. HOOKS ARE VISUAL FIRST (not text)

~50% of reels are watched on MUTE. The hook must work with zero sound.

In 2026, movement + surprising visuals beat words. Strongest car hooks:
- **Motion toward camera** — car or detail rushing at the lens
- **Unexpected first frame** — wet paint, fire, smoke, reflection, an extreme
  macro before the viewer knows what they are looking at
- **A reveal tease** — start mid-detail, the full car not yet shown
- **Sudden title text** snapping in on frame 1
- **A pattern break** — something that does not look like a normal car video

---

## 3. THE 6 CAR-REEL HOOK TYPES

| Hook type | What it does | Example opening shot |
|---|---|---|
| Curiosity gap | viewer must see what it is | extreme macro of wet carbon — unrecognizable for 1s |
| Beauty shock | instant visual pleasure | taillight glowing in rain, gloss reflection |
| Motion rush | movement triggers reflex attention | front splitter rushing toward lens |
| Status / desire | aspiration fires instantly | hero car framed like a trophy, low angle |
| Pattern break | breaks the "normal car video" expectation | unusual angle, unusual texture, unexpected color |
| Question text | first-frame text poses a question | "Which one would you pick?" over the car |

Pick ONE per reel. Stacking hooks dilutes.

---

## 4. FIRST-FRAME TEXT

Add a short text line on frame 1 — for the mute viewers, it states what the
reel is in one glance.
- Keep it under 6 words.
- Big, high-contrast, safe-zone (not under the IG UI).
- Add it in post (Premiere/After Effects) with real fonts — never bake text
  into the Nano Banana image (it garbles — see nano-banana-2-x1 skill).
- Examples: "Rainy days x GT3 RS" / "The detail nobody notices" /
  "Wait for the reveal".

---

## 5. HOOK-SHOT SELECTION (for the build)

The hook shot is generated and graded FIRST, judged hardest.
- It must be the single most visually striking clip in the whole reel.
- For AI reels: the cleanest, sharpest Kling clip — slowest motion, least
  artifacting, since the hook frame gets the most scrutiny.
- Open on the strongest scene, not a slow build-up. Front-load the best.
- If the reel has a reveal, the hook teases it — show a fragment, withhold
  the whole.

---

## 6. HOOK SCORECARD — rate before locking the reel

Score each 1-10. Below 7 on any line = rebuild the hook.

```
Thumb-stop (0-0.5s): does frame 1 stop the scroll?        __/10
Mute-clarity:        does it work with no sound?          __/10
Hold (0.5-2s):       does something escalate/promise?     __/10
Visual strength:     is this the best shot in the reel?   __/10
Curiosity/desire:    does the viewer NEED to keep watching __/10
```

Target total: 40+/50. The hook is the only shot that must be near-perfect.

---

## 6b. MASTER PROMPT — ALWAYS GENERATE 5 HOOK OPTIONS

STANDING RULE: a hook is ALWAYS delivered as 5 options. Never 1, never 3 —
always 5. Each option MUST include both prompts: the IMAGE prompt (Nano
Banana start frame) and the VIDEO prompt (Kling motion). Every shot = image
prompt + video prompt; the hook is no exception.

Master prompt = ONE meta-prompt fed to an Assistant. It outputs 5 IMAGE
prompts + 5 VIDEO prompts in two clean lists — image prompt N pairs with
video prompt N. Two lists = fast to wire (image list → image-gen node,
video list → video-gen node), no interleaving.

```
You are a hook prompt generator for car reels. Based on the reel concept
[CONCEPT] and the car [CAR], generate 5 hook options for the first 3 seconds.
Each must stop the scroll within 0.5s and work fully on mute. Use a DIFFERENT
hook type per option: curiosity gap, beauty shock, motion rush, status/desire,
pattern break. Backgrounds near-black or minimal.

Output in TWO blocks, plain numbered lines, no extra text:

=== IMAGE PROMPTS ===
1. [Nano Banana 2 image prompt, 2K, vertical 9:16]
2. ...
3. ...
4. ...
5. ...

=== VIDEO PROMPTS ===
1. [Kling 2.5 720p motion prompt, 5s, image-to-video, ONE motion]
2. ...
3. ...
4. ...
5. ...

Video prompt N must animate image prompt N. Same number = same hook.
```

Export each block as a LIST. Score the 5 with the Section 6 scorecard, pick
the highest as the opening; the other 4 are A/B backups.

---

## 7. RULES

- Hook = ALWAYS 5 options. Each option carries its own image prompt + video
  prompt. Never deliver fewer than 5.
- Engineer the hook before generating other shots — it drives the build.
- One hook type per reel. No stacking.
- Design for mute — visual carries it, sound is a bonus.
- Best shot goes FIRST, never saved for later.
- First-frame text in post, never inside the AI image.
- Hook shot = cleanest Kling clip (slow motion, least artifact).
- If 3-second hold tests weak, the hook is wrong — rebuild it, not the body.

---

## 8. SOURCES

- OpusClip — Instagram Reels hook formulas / 3-second holds
- The Social Snippet — Instagram hook ideas 2026
- TrueFuture Media — Reels reach 2026 algorithm guide
- Metricool — reel retention & skip rate
