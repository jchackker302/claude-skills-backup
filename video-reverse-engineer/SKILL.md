---
name: video-reverse-engineer
description: Use when Jayson gives a video file (any source — Pinterest, TikTok, IG, downloaded mp4) and wants to know HOW it was made, so it can be replicated with AI generation. Extracts frames, analyzes camera angle/movement, pacing, lighting arc, and editing structure into a timestamped shot breakdown + a reusable AI-generation prompt scaffold. Trigger: "suriin mo itong video", "ireverse engineer mo", "paano ginawa itong video", "gawin mo skill/prompt para ma-replicate ito". This is the DOMAIN SKILL for video in the `reverse-engineering-system` architecture (`SOURCE → REVERSE-ENGINEERING SYSTEM → DOMAIN SKILL → OUTPUT`, built 2026-09-23) — its shot breakdown becomes the SHOT REGISTRY, camera/lighting/edit claims each get EVIDENCE vs INFERENCE + a confidence level, and its deliverable is a `SHOT_SPEC` that must pass the system layer's reconstruction test before being handed over. Always load `reverse-engineering-system` first; it dispatches to this skill for the video-specific DECOMPOSE/EXTRACT/RECONSTRUCT work. For a non-video source (website, codebase, product, funnel, business model), load `reverse-engineering-system` directly — either its generic path, or a future `web-reverse-engineer`/`project-reverse-engineer` domain skill built against the same contract.
---

# Video Reverse-Engineer

Goal: given ANY video file, produce a complete technical breakdown of its
camera work, pacing, and editing structure — precise enough that an AI
video/image generator (Seedance, Kling, Higgsfield) could recreate the same
*technique* on a different subject. This is style/technique extraction, not
content reproduction — never quote on-screen text, captions, or branding
verbatim; describe them generically ("bottom-left watermark text," "on-screen
caption naming the theme") instead of transcribing them.

**vs `ig-post-analyzer`:** use this skill for a local video file with no
caption/comments/engagement context needed — pure technique extraction. Use
`ig-post-analyzer` for a live Instagram URL where the full post context
(caption, likes, comments, account) matters — it downloads the post, does
the same frame/audio breakdown, and additionally outputs engagement
psychology + attribution analysis + auto-archives to
`BOILER-ROOM/reel-analysis/`. If Jayson pastes an Instagram URL, default to
`ig-post-analyzer`.

## Quick start (scripts, use these first)

1. `python "C:/Users/MARKETING.USB/.claude/skills/video-reverse-engineer/scripts/vr_extract.py" "<video>" --out "<scratch>/vr" --dense START:END`
   → `meta.json` (fps, size, duration), `frames/`, `sheet_NN.jpg` contact sheets, `scenes.json` (real cut timestamps from ffmpeg scene detection), `timeline.json`, and `dense_START_END.jpg` at native fps for the window you name.
2. Read the sheets and `scenes.json`. Cut count = length of `scenes.json`, never a guess from the sheet.
3. Write the timed prompt to a file, then `python ".../scripts/vr_gate.py" "<prompt>.md" --duration SECONDS`. Fix every FAIL, rerun until PASS.

Ffmpeg lives at `C:\Users\MARKETING.USB\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin` (not on PATH in Git Bash; use the /c/... path).

## Procedure

### 1. Get technical metadata first
```bash
ffprobe -v error -show_entries format=duration \
  -show_entries stream=width,height,r_frame_rate,codec_name \
  -of default=noprint_wrappers=1 "<video_path>"
```
Record: duration, resolution (portrait/landscape), fps.

### 2. Extract frames at a density matched to duration
Short-form (under ~30s): sample at 2fps for fine motion/cut detection.
Longer videos: drop to 1fps or 0.5fps and increase interval between reads.
```bash
ffmpeg -y -i "<video_path>" -vf "fps=2,scale=360:-1" "<scratch_dir>/frame_%03d.jpg"
```
Always output to the scratchpad directory, never the source folder.

### 3. Read a spread of frames across the FULL timeline
Don't read every extracted frame — sample evenly across the whole duration
(e.g. every 3rd–4th frame) using the Read tool (batch multiple Read calls in
one message for parallelism). Always include: first frame, last frame, and
enough mid-points to catch every distinct visual change (lighting shift,
new object appearing, camera move).

### 4. Build the shot-by-shot breakdown table
For each timestamp sampled, log:
- **Camera**: locked-off static / pan / tilt / push-in-zoom / handheld / drone move — and WHEN in the timeline it changes (most short-form content is a single locked shot with at most one push-in/zoom near the end as a "hero reveal" beat — flag this pattern when seen, it's common and cheap to replicate).
- **Subject/action**: what's changing frame to frame — is it progressive (same scene evolving) or cut-based (different scenes)?
- **Lighting/color arc**: does the grade shift across the video (day→dusk→night is a common reveal device)? Flat/consistent lighting throughout is also worth noting explicitly.
- **Editing technique**: hard cuts vs one continuous take with in-frame time-lapse/speed-ramp vs cross-dissolve transitions. Count actual cuts — many trending short-form clips use ZERO cuts (one locked camera, all change happens via speed-ramped motion in-frame), which is the cheapest and most consistency-safe pattern to replicate with AI.
- **Pacing**: is motion continuous/blurred (fast time-lapse) or discrete step-changes? Note where motion blur appears — that's the model's cue for "accelerated" segments vs normal-speed segments.

### 5. Identify the reusable technique pattern
Name the pattern explicitly, e.g.:
- "Single locked-off elevated shot, full transformation via time-lapse + lighting arc, one push-in reveal at the end" (see `references/example-backyard-timelapse-analysis.md`)
- "Multi-cut hero sequence: wide establishing → detail cutaways → closing wide"
- "Handheld walk-through, continuous motion, no cuts"

### 6. Output a reusable AI-generation prompt scaffold
Convert the breakdown into a prompt template with the same structure our
Ducon timelapse prompts use: camera lock statement first, zone/stage
definitions, timestamped beats, lighting arc description, and a forbidden
list covering the anti-patterns this specific technique is vulnerable to
(e.g. "no extra camera cuts if the source was single-shot," "no flat lighting
if the source used a day→night arc").

## Hard rules

- **Never quote on-screen text/captions/branding verbatim.** Describe them
  generically (position, style, purpose) — this is copyright-safe technique
  analysis, not content reproduction.
- **Never reproduce the source video's actual subject matter as the deliverable** — the deliverable is the TECHNIQUE (camera/timing/lighting/editing), described abstractly enough to apply to a different subject (e.g. a Ducon villa instead of the source video's yard).
- Always extract frames to the scratchpad directory, never leave extracted frames in the user's project folders.
- If the source video is a multi-scene edit (several distinct locations/subjects cut together), break the analysis into per-scene mini-tables rather than forcing one continuous timeline.

## Gates

- **G-VR1 — Subject speed from consecutive frames only.** Before describing how people/vehicles/objects MOVE (speed, amount of motion, "minimal", "standing", "walking"), extract at least 24 CONSECUTIVE frames at native fps over that window (`ffmpeg -ss T -t 1 -vf "crop=...,scale=300:-1,tile=6x4"`) and log: how many frames each person stays visible, how far they jump per frame, and whether they render as a readable body or a blur smear. Sampled sheets (2/4/12 fps) show each sampled frame as a still dot and make fast time-lapse people look calm. Never write "kaunti/minimal motion" for a subject without this check.

- **G-VR2 — Replicate means replicate.** When Jayson asks to apply a reverse-engineered video to a new subject, the default is a 1:1 structural match: same beats, same order, same proportional timing (scale every timestamp by new_length ÷ source_length), same camera behaviour, same transitions. Only the SUBJECT changes. My own "fixes" (hook changes, extra splits, different payoff) go in a separate one-line offer, never into the main plan.

- **G-VR3 — Cut count from the detector.** The number of cuts and their timestamps come from `scenes.json` (ffmpeg scene detection), not from eyeballing a contact sheet. Any count written in the breakdown must match it, or the difference is named.

- **G-VR4 — Gestures need native-fps capture.** A snap, wave, clap or turn lasting under 1 s is invisible at 2 fps. For any beat that contains a gesture, capture the window at native fps (`vr_extract.py --dense START:END`) and describe the gesture from consecutive frames before naming it.

- **G-VR5 — Ending stays clear when Jayson adds the logo.** If he asks for an empty ending, the final beat has no text, logo, lettering or title card. Run `vr_gate.py --duration` and it must PASS the closing-hold and lettering checks.

## Lessons Log

- 2026-10-08 — Aerial build time-lapse: I described the workers as "barely moving, background texture" from 4 fps and 12 fps sheets. Jayson: "ang tao kumikilos ng napakabilis… halos motion blur nalang ang nakikita sa tao." Consecutive 24 fps frames confirmed it: each worker stays 1–3 frames then jumps or vanishes, and at 11.4–12.4 s they are only ghost smears. Root cause: sparse sampling hid frame-to-frame speed (same family as the 2026-09-22 static-camera error, now extended from camera to subjects). → G-VR1.
- 2026-10-08 — Applying the same technique to the Classic Villa: v1 changed the hook, split clips into Kling pairs, swapped the payoff and used the truck crane. Jayson: "keep it 100% similar sa nireverse engineer natin… 20s Seedance 2.5… workers the whole time… DAF truck hindi gagamitin ang crane." Root cause: I treated "can you do this" as "improve this". → G-VR2; v2 = source timing × 0.882.
- 2026-12-07 — Storyboard-wins clip (25 s, Desktop mp4): the first pass read the finger-snap from a 1 fps sheet and guessed the cut count. Root cause: no detector and no native-fps window for the gesture. → G-VR3, G-VR4, scripts `vr_extract.py` + `vr_gate.py`. Ending left empty for the manual logo → G-VR5.

## Reference

`references/example-backyard-timelapse-analysis.md` — a fully worked example
(24s Pinterest backyard-transformation clip) showing the complete procedure
end to end, including the "single locked shot + late push-in" pattern that
recurs across a lot of trending before/after content — directly reusable for
Ducon-style timelapse prompts.