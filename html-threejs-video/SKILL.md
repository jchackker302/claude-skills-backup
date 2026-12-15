---
name: html-threejs-video
description: >
  Make a VIDEO from an HTML / three.js scene: the whole video is a deterministic web page (`window.renderAt(t)` draws the exact frame for any time t),
  rendered frame by frame with headless Chrome (puppeteer-core) into ffmpeg, then narration, music and sound effects are added. Use for product/UI
  tutorials, 3D phone or device mockups, animated explainers, motion graphics with exact timing, elastic spring animation, camera rigs, kinetic type,
  screen-recording style videos, and anything where the picture must be exact and repeatable (no AI video model). Worked example inside: the Ducon SAIF
  "how to use SAIF" tutorial (3D iPhone left, steps right, QR end card, narration, measured sound design). Trigger: "html video", "three.js video",
  "3D phone video", "animated tutorial video", "SAIF tutorial", "gawa ng video gamit ang three.js", "rerender the video". Sound work uses the companion skill
  `sfx-sound-design`. Saved 2026-10-31; SAIF final = sound v3 (approved: "tama na eh").
---

# HTML / THREE.JS VIDEO (deterministic frames, then sound)

## 0. How the method works (any project)
1. **The page IS the video.** One HTML file with `window.renderAt(t)` (t in seconds) sets every element from t alone: three.js camera and objects, DOM text, CSS. No hidden state, so any frame can be drawn in any order and never changes. Elastic motion = spring functions `1-e^(-d p)cos(f p)`; camera and phone moves are keyframes added as superposed springs.
2. **`?capture=1` switch.** Without it the page auto-plays in real time (auto-fit, auto-loop) for preview; with it the renderer drives `renderAt(t)`.
3. **Render:** `node capture.mjs video out.mp4` (puppeteer-core + system Chrome with SwiftShader flags): for frame i call `renderAt(i/30)`, screenshot JPEG, pipe to `ffmpeg -f image2pipe`. About 2.5 min for 900 frames at 1920x1080 on this PC. `node capture.mjs shots t1,t2` saves single frames for checks.
4. **UI screens as textures.** For a phone or laptop screen, draw the screen per frame with PIL (`MODE=screens`), save `screens/f_0000.jpg`, load frame `round(t*30)` as the three.js texture. Draw in 2x and downscale for crisp text; draw translucent shapes on a separate RGBA overlay and `alpha_composite`.
5. **Camera rig, not a single move:** keyframes of distance, look-at, yaw, pitch, roll with spring response; panels react to the same signal (push aside, tilt, ripple); impacts add shake and flash; fast moves add motion blur (CSS blur from speed).
6. **Measure, then add sound:** run `sfx-sound-design/scripts/analyze_video.py` on the silent render, place sounds on measured events, place the narration phrase by phrase, mix, lint.
7. **Always:** contact sheet of frames, decode any QR with cv2, `ffprobe` the lengths, open the result in the app, say what was not verified (listening).
Per-project setup: copy `web/*` into a work folder, `npm i three@0.160.0 puppeteer-core@22`, `python -m http.server 8765`; ffmpeg lives in the WinGet Gyan.FFmpeg folder (see the SAIF section, step 5).
To reuse for another video: keep the structure of `web/index.html` (renderer, `spring`, `rig`, `panel`, `renderAt`), replace the scene objects, text and timeline, then repeat steps 3 to 7.

# WORKED EXAMPLE: Ducon SAIF tutorial

## SAIF tutorial: everything in one place

**What it is:** a repeatable pipeline. Inputs: the customer's yard photo, the SAIF design image, the request text that produced the design, the narration recording. Output: a 30 s 1920x1080 MP4 with narration and one without. Everything needed is in this folder (`assets/`, `scripts/`, `web/`, `reference/`). Sound rules live in the companion skill `C:\Users\MARKETING.USB\.claude\skills\sfx-sound-design` (read its section 0 first).

> **Open results HERE (Jayson, repeated 8 times):** every finished video/image/page is opened in the app with `SendUserFile` (`display: "render"`), never just a file path. If a render is running, say so in one line and open the latest viewable version.
> **Claude cannot listen.** Never claim a sound or voice "sounds right": report what was measured (lint, levels, lengths, timings) and what was not (listening).

## 1. LOCKED decisions (every one came from a Jayson correction)
| # | Rule | Detail |
|---|---|---|
| 1 | **Phone LEFT, text RIGHT**, landscape 1920x1080 | The page auto-fits any window (letterboxed), auto-starts and loops (`?capture=1` disables it for rendering). |
| 2 | **Dark theme, Ducon colours** | Orange `#E8731A`, charcoal `#0E0E0F`, warm white, grey `#9A958E`; wide orange backlight that follows the phone and breathes with the zoom. |
| 3 | **Realistic 3D iPhone (three.js), not cartoon** | Titanium metal PBR, Dynamic Island, side buttons, camera bump with 3 lenses, glass sheen. |
| 4 | **Elastic spring motion, NO overlaps** | `spring(p,damp,freq)=1-e^(-damp p)cos(freq p)` for bubbles, step numbers, captions, chip, end card. Old content leaves BEFORE new enters. Chip sits beside the step-3 title. |
| 5 | **Dynamic camera (`RIG` in web/index.html)** | Camera keyframes are superposed springs. **The whole phone stays in view until the typing starts (4.0 s), then it zooms to the composer** (`[1.0 / 2.7]` keyframes at distance 32, `[4.0]` at 21). The text panel is pushed right and tilts with the phone, rows ripple, shake + flash + motion blur on impacts, detail tour of the design inside the phone (pergola and fire pit, water feature, outdoor kitchen). |
| 6 | **Tap = orange translucent disc, grows and fades about 1 s, NO ring** | Drawn on an RGBA overlay and alpha-composited. |
| 7 | **Typing = real keystrokes cut from a real recording, one per letter on the exact frame, natural pace** | Never machine-gun (avg gap at least 0.14 s, real pauses). `scripts/make_typing.py "<text>" <seconds> <outdir>`; paste `keys.json` into `KEYS`. Two sources offered so he picks by ear: iPhone Short (main) and Mixkit 1396. |
| 8 | **Request text must match the design image** | Used: "Pergola, seating, outdoor kitchen, fountain" (the design shows pergola, lounge seating, outdoor kitchen with grill, water feature, fire pit). A short or mismatching text was rejected. |
| 9 | **End card: number 056 544 2461 + BOTH QR codes** | Dubai `crm.duconodl.com/qr/gXetHi`, Abu Dhabi `crm.duconodl.com/qr/17AAEq`; never swapped. Decode both from a frame with cv2 before delivering. Lama removed a QR once when it was not live: remind him to confirm both links are live. |
| 10 | **No big text slams** | The Katana-style kinetic layer (YouTube Short EDN2oZkDMco reference) exists but is OFF: `?kinetic=1` / env `KINETIC=1` only if he asks. He approved v08 without it. |
| 11 | **Sound rules (all from the SFX work)** | NO risers. Whoosh ONLY on visible movement. One sound per event. The key moment (SAIF delivers the render at 13.63) gets bass weight + big hit + sparkle with `priority: true` so the voice never buries it. Sounds come from `Documents\SFX Library` first. Family chosen: A soft. Full rules: `sfx-sound-design`. |
| 12 | **Claims** | Site wording only ("Free to try", "visit a Ducon showroom to choose your materials"); "In moments", never "seconds"; Ducon supervises installation, never "we install". English default. No logo (official SAIF logo not available; ask Lama). WhatsApp number on EVERY SAIF reel. |
| 13 | **No AI video generation** | Deterministic render only. Higgsfield Katana (paid generation) was NOT used. |

## 2. Timeline (seconds, v08b picture)
0.3 SAIF greeting · 1.2 tap "+" · 1.6 photo card · 3.0 photo sent · 4.0 camera zooms to the composer, step 2 · 4.3 to 10.5 typing · 10.8 request sent, step 3, camera pulls back · 11.1 to 13.0 SAIF typing dots, chip "A few moments later…" · 13.0 SAIF line · **13.6 design arrives (flash, punch-in)** · 15.0 rotate · 16.5 to 20.5 detail tour (labels 16.55, 17.95, 19.35) · 20.5 spin back · 21.0 reply buttons · 23.5 tap "I like it" · 24.0 sent · 25.0 steps leave · 25.45 end card (pill, then QR Dubai +0.75, QR Abu Dhabi +0.9) · 30.0 end.

## 3. Workflow (always in this order)
1. **Inputs + brief:** yard photo, design image, the request text (check it against the design image), narration recording.
2. **Typing track:** `python scripts/make_typing.py "<request text>" 6.2 <out>` → `typing_keystrokes_synced.wav`, `_ALT.wav`, `keys.json`.
3. **Patch points (when text/timing changes)** in `scripts/build_screens.py`: `RAW` request bubble time + text, `IDEA_TEXT`, `KEYS`, typing window `if 4.3 <= t < <send>`, the send tap, `SEND_T`, `TYPING = (send+0.3, 13.0)`; in `web/index.html`: `STARTS`, chip window (3 places), `EXIT0/ENTER0`, `RIG` keyframes. The design image stays at 13.6.
4. **Render the phone screens:** `MODE=screens python scripts/build_screens.py <yard> <design> assets/images/saif_avatar.png <work>/screens` (about 1.5 min). Never regenerate while a render runs (`taskkill //F //IM node.exe` first).
5. **Render the video:** copy `web/*` and `assets/qr/*` into `<work>`, `npm i three@0.160.0 puppeteer-core@22`, serve with `python -m http.server 8765`, `node capture.mjs video <out>_silent.mp4` (about 2.5 min, 900 frames, software WebGL).
6. **Place the narration phrase by phrase:** transcribe with faster-whisper (word timestamps) and `ffmpeg silencedetect=noise=-38dB:d=0.18`, write the phrase windows into the `CUES` table of `scripts/place_narration.py`, run it → `narration_placed_30s.wav`. No stretching; every pause 0.5 s or more; keep the phrase on its screen event (e.g. "designed" lands on the reveal at 13.6; the three labels on 16.55 / 17.95 / 19.35). If the recording is longer than 30 s, drop the least important phrases rather than rushing the voice (dropped last time: "One photo", "a complete design of your own space", "Free to try").
7. **Sound effects (skill `sfx-sound-design`):** `analyze_video.py <silent.mp4> <prefix>` → events; write/adjust the plan (`assets/saif_sfx_plan_FINAL.json` is the approved one; sounds are in `assets/audio/sfx_final_picks`); `place_sfx.py <silent.mp4> <plan.json> <out.mp4> --events <prefix>_events.json --vary 0.04 --voice narration_placed_30s.wav --music assets/audio/music_its-a-good-day_sarah-the-illstrumentalist.mp3 --music_db -15 --bed "typing_keystrokes_synced.wav@4.3@-4" --stems <dir>`; LINT must say clean; also render the no-narration version (omit `--voice`).
8. **QC:** contact sheet (phone left, text right, nothing overlapping at 11 s and 25 to 26 s); tap disc has no ring; composer shows the first n letters while typing; request vs design image; both QR decode correctly; `ffprobe` 30.0 s video and audio; peak at or below -1 dB; every whoosh within 0.15 s of a measured move of strength 6 or more; no riser.
9. **Deliver:** copy finals into the project `05_FINAL` (with narration and no narration), open them HERE, state what was not verified (listening). Save a new version number, never overwrite the approved one.

## 4. Folder map
```
assets/audio/   mixkit pops (2354, 2356, 2358) · typing sources (youtube Short wav MAIN, Mixkit 1396 ALT, Freesound CC0 445048, Mixkit 1393)
                music_its-a-good-day_sarah-the-illstrumentalist.mp3 (Jayson's track, licence unknown) · narration_jayson_magnific_v1script_36s.mp3 (his recording)
                narration_placed_30s.wav · typing_keystrokes_synced.wav / _ALT_mixkit1396.wav · sfx_final_picks/ (every sound of the final plan, by folder)
                sfx_library_picks/ (older picks, kept)
assets/         saif_sfx_plan_FINAL.json · saif_events_v08b.json · narration_script_v3.md · keys_example.json · qr/ (qr_dubai.svg, qr_abudhabi.svg) · images/ (example yard, example design, saif_avatar.png)
scripts/        build_screens.py · make_typing.py · place_narration.py · deprecated/ (old mix_audio.py/.sh, replaced by sfx-sound-design/scripts/place_sfx.py)
web/            index.html (3D iPhone + panel + RIG + optional kinetic layer) · capture.mjs
reference/      SAIF-tutorial_FINAL_sound-v3_with-narration.mp4 (the approved result) · v06 videos (older look)
```
Licences: Mixkit License (free, commercial, no attribution) · Freesound CC0 · `_Epidemic Previews` are audition only, never published · the YouTube Short and the music are third-party and not cleared by this skill (tell Jayson when publishing).

## 5. Gotchas learned
- Live three.js in the pane is slow (SwiftShader about 112 ms per frame); the MP4 is rendered frame by frame so it is smooth.
- ES modules need http, not file://. Duplicate `function panel` in a module is a SyntaxError. `Object.assign(mesh,{rotation:..})` throws.
- `yt-dlp --js-runtimes node -x --audio-format wav <url>` downloads a Short's audio; video download needs `--extractor-args youtube:player_client=android`.
- Heredocs: use quoted `<<'EOF'` when the text contains backticks or `\n`, otherwise the shell eats them (it already corrupted a rule once).
- Epidemic Studio is login-gated (Claude never types passwords); use its public docs only.
- Output length: use `-t 30` in ffmpeg; the voice-mixed file may be 29.8 s of audio, harmless.

## 6. Version history
v01 first 3D render · v02 elastic motion · v03 QR end card · v04 orange tap + music · v05 real typing synced · v06 request matches the design · v07 typing zoom + wide glow · v08 dynamic camera, reactive text, detail tour (approved look) · v08b whole phone in view until typing · v08c to v10 narration placed + sound design iterations · **final = sound v3 (no risers, whoosh only on movement, soft family A, braam-style reveal), saved in project `05_FINAL` as SAIF-Tutorial_30s_FINAL_sound-v3_no-risers_with-narration.mp4 / _no-narration.mp4.** Source project: `Desktop\Race-To-Saif_2026-10-17_ODL_IG-Reel_MIX_v01_JAYSON\` (`03_VIDEO\SCREEN_SAIF-CHAT\`, `04_AUDIO\`, `05_FINAL\`).
