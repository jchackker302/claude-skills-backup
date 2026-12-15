---
name: sfx-sound-design
description: >
  How to choose and place sound effects on a video the right way: MEASURE when things really happen in the picture (motion peaks, stops,
  flashes, cuts, small UI changes), DESCRIBE every sound in the SFX Library by its shape (whoosh, riser, impact, tick...), match sound to event,
  land the PEAK OF THE SOUND on the PEAK OF THE VISUAL, duck under the voice, and LINT the result (stacked sounds, sounds with no visual cause,
  too many cues). Use for ANY video that needs sound effects: reels, ads, tutorials, screen recordings, motion graphics, Blender or After Effects renders.
  Trigger: "sound effects", "SFX", "sound design", "whoosh", "riser", "impact", "lagyan ng sound", "sync ang sound", "ang gulo ng sound effects".
  Built 2026-10-31 after Jayson said "parang hindi mo alam paano susuriin at anong gagamitin mong sound effects".
---

# SFX SOUND DESIGN (measure → choose by shape → align peak to peak → lint)

> Claude cannot LISTEN. That is why this skill works from MEASUREMENTS (video motion, sound envelopes), not from taste. Say so, and offer 2 candidates when the choice is by ear.
> Sound library: `C:\Users\MARKETING.USB\Documents\SFX Library` (Jayson's rule: look there first). Shape table of every sound: `SFX Library\_FEATURES.csv` (1149 sounds, built by `scripts/analyze_library.py`).

## 0. HARD RULE: NO RISERS (Jayson, 2026-10-31: "dont use risers!")
Never use a riser, swell or any rising build sound unless Jayson asks for one in that message. The reveal (and any key moment) is built from a hit (impact), a bass weight and a short sparkle, with the voice never ducking them (`"priority": true`). This overrides sections 3, 4 and 12 wherever a riser is mentioned. `analyze_video.py` may still report a `build` event; ignore it and leave that stretch quiet.

## 0b. HARD RULE: WHOOSH ONLY FOR MOVEMENT (Jayson, 2026-10-31: "woosh only for movements", "tama na eh")
A whoosh or swoosh goes ONLY on something that visibly MOVES (camera push, pull, spin, pan, an object or panel sliding). Never on an element that merely appears (that is a pop or tick), never on a text change, never as decoration or as a transition sound over a still frame. Each whoosh's peak sits on the peak of a measured `move` event (strength 6 or more; below 6 nothing). Approved reference: `reference/saif_sfx_plan_FINAL.json` (family A soft, whooshes at 4.13, 10.87, 16.7, 18.07, 19.43, 20.57, 23.5, 25.07, hit + bass + sparkle at 13.63, no riser). Jayson said "tama na" to this result.

## 1. The one idea
**A sound effect answers something you can SEE.** A whoosh is the sound of the thing that moved, a pop is the sound of the thing that appeared, a hit is the sound of the thing that landed. No visible cause, no sound. Where the cause is, put the sound's loudest moment exactly on the picture's biggest moment. Everything else is silence, and silence is part of the design.

What went wrong before (Jayson: "ang gulo", "hindi mo alam kung kelan"): cues were placed from guesses (whoosh start at 3.44 s while the camera actually moved fastest at 4.13 s), five sounds were stacked on one moment, a riser played over a quiet stretch, and every small camera nudge got a whoosh.

## 2. The workflow (always in this order)
1. **Measure the picture.** `python scripts/analyze_video.py <video.mp4> <out_prefix> [--split 0.47]` → `<prefix>_events.json` + `<prefix>_chart.png` (motion of left and right area, markers m move, s stop, f flash, c cut, u ui, b build). LOOK at the chart. These are the only moments that may get a sound.
2. **Classify each event** with the table in section 3 (strength decides if it deserves a sound at all).
3. **Choose each sound by shape**, not by file name. Query `_FEATURES.csv` (columns: shape, duration, peak_s, attack_ms, decay50_ms, rms_db, centroid_hz). Rules in section 4. Keep ONE family: same brightness and style for the whole video.
4. **Write the plan** (`plan.json`, example in `reference/example_plan_saif_v08b.json`): label, sound, align (peak | start | end), t (the event time from step 1), gain_db (= the level the sound's PEAK has in dBFS; sounds are normalised first), layer_with (only for a deliberate layer).
5. **Place + mix + lint:** `python scripts/place_sfx.py <video> <plan.json> <out.mp4> --events <prefix>_events.json --voice <vo.wav> --music <m.mp3> --music_db -15 --bed "<typing.wav>@4.3@-4" --chart <chart.png>`. The tool aligns peaks, ducks music and sounds under the voice, limits the peak, prints the placement table and the LINT.
6. **Fix every LINT line** (STACK, NO EVENT, BUSY, EARLY, LATE). `LINT: clean` is required before delivering.
7. **Open the chart and the video** in the app (Jayson: always open here). State what was measured and what could not be checked (listening).

## 3. Event → sound (what to put where)
| Event (from analyze_video) | Strength (mean pixel change) | Sound shape | Align | Level (peak dBFS) |
|---|---|---|---|---|
| `move` big (fast camera or object, whip, spin, push-in, pull-back) | ≥ 12 | whoosh / swoosh (0.6 to 1.3 s, peak in the middle) | `peak` at `t_peak` | -9 to -11 |
| `move` medium (a pan, a nudge) | 6 to 12 | the same swoosh, quieter, or nothing | `peak` | -13 to -16 |
| `move` small | < 6 | nothing | | |
| `stop` / `flash` / `cut` / landing, shake | any | impact or hit (peak at the very start, short decay) | `start` at the flash frame | -6 to -9 |
| `ui` (bubble, label, button appears) | small | pop / tick / click (< 0.5 s) | `peak` at `t` | -9 to -13 |
| `build` (a slow steady rise that ends in a move or flash) | | riser (peak at the end), ends ON the payoff | `end` at the payoff frame, `use_last_s` = the length of the visible build only | -12 |
| quiet stretch before a reveal | | nothing. Let it breathe. | | |
A riser is only allowed together with a payoff sound at its end (mark the hit `layer_with: "<riser label>"`). A message that appears while a big move is in progress has no visible event of its own: skip its pop.

## 4. Choosing by shape (from `_FEATURES.csv`)
| Need | Filter |
|---|---|
| whoosh / swoosh | shape `whoosh`, duration 0.6 to 1.3, peak_pos 0.3 to 0.55, centroid below 4500 Hz (soft). Bigger move = longer, lower centroid. |
| riser | shape `riser` or `swell`, peak_pos above 0.9, `use_last_s` trims it to the visible build |
| impact / hit | peak_s below 0.1 and decay50_ms 20 to 250; longer decay for bigger moments |
| pop / tick / click | duration below 0.5, peak_s below 0.2; notification and click folders |
| typing | shape `repeated` is only a hint: for text that types on screen cut real keystrokes and put one on each letter (see the SAIF skill `html-threejs-video`, `scripts/make_typing.py`) |
Brightness (centroid_hz): soft UI videos use 1000 to 3500 Hz; avoid harsh 6000+ Hz sounds near the voice.

## 5. Budget and hierarchy
- About 1 sound per 1.5 s at most (30 s video: up to 20 cues; the SAIF video uses 16).
- Hierarchy: voice > the one key hit/riser > camera whooshes > UI pops > music. Duck everything under the voice (sidechain in `place_sfx.py`).
- Never two different sounds within 0.3 s unless it is one deliberate layer.
- Final peak at or below -1 dB (`alimiter` is on); check with `ffmpeg -af volumedetect`.
- Video length stays exact (`-t`); never lengthen a video to fit sounds.

## 6. Tools in this folder
| File | Job |
|---|---|
| `scripts/analyze_library.py "<library>" [out.csv]` | describes every sound by shape/length/brightness/peak position → `_FEATURES.csv` |
| `scripts/analyze_video.py <video> <prefix>` | finds the real visual events + chart |
| `scripts/place_sfx.py` | peak-to-peak placement, normalise, duck, limit, lint, chart with cue lines |
| `reference/example_plan_saif_v08b.json`, `example_events_saif_v08b.json`, `example_chart_saif_v08b.png` | a worked example (SAIF tutorial, 16 cues, lint clean) |
Needs ffmpeg on PATH (`C:\Users\MARKETING.USB\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin`), Python with numpy and Pillow.

## 7. Worked example (SAIF tutorial, measured, not guessed)
Big moves at 4.13 (zoom in, 18), 10.87 (pull back, 17), 13.73 (reveal punch, 27 plus a flash at 13.63), 18.07 and 19.43 (detail pans, 17 and 16), 20.57 (spin back, 21), 25.07 (steps leave, 16); medium 15.07 and 16.7. Result: whoosh peaks on those times, ONE riser 12.4 to 13.6 (the visible slow push) into ONE impact at the flash, pops only on message events, nothing over the quiet typing stretch (4.8 to 10.5 s) except the keystrokes.

## 8. Checklist before delivering
[ ] chart looked at · [ ] every cue within 0.12 s of a detected event · [ ] LINT clean · [ ] riser ends on a hit · [ ] voice audible (ducked) · [ ] peak ≤ -1 dB · [ ] length exact · [ ] opened in the app · [ ] said that nothing was listened to

## 9. What Epidemic Sound Studio does (public docs, 2026-10-31) and what we copy
Sources: epidemicsound.com/blog/how-to-use-studio, epidemicsound.com/tools/studio/tutorial, help center article "Studio". The logged-in Studio itself could not be opened (it needs the user's login; Claude never types passwords), so this is from the public pages only. How individual effects are picked frame by frame is NOT published.
| Epidemic Studio | Copy in this skill |
|---|---|
| Optional text brief: project type, mood, narrative beats | Write a 2-line brief first (what the video is, the key moment). The key moment becomes the `priority` cue. |
| AI reads mood, pacing and specific actions; effects matched to visual cues (footsteps when someone walks) | `analyze_video.py` measures real events; a sound only goes on a visible cause. |
| LAYERS on a synced timeline: sound effects, ambient (a sense of environment), music | Add an AMBIENT lane when the video feels empty: one quiet bed from `SFX Librarymbient` under the whole video at about -30 dB, never louder than the voice. Keep SFX, music, voice as separate lanes. |
| Each clip offers 9 alternatives to swap in | `scripts/suggest.py "<library>" <sound>` lists 9 similar sounds (same shape, close length and brightness). Offer them when Jayson says a sound is wrong ("pan 2 use #4"). |
| Per-clip volume, fades, trim, move; solo and mute per lane | `gain_db`, built-in fades, edit `t` in the plan; `--stems <dir>` writes lane_sfx.wav, lane_music.wav, lane_voice.wav and sfx_cues.csv so he can solo/mute/move them in Premiere. |
| Export audio, video+audio, or an XML timeline (Premiere, Resolve, Final Cut) | Stems + cue csv now; a real XML timeline export is not built yet. |
Draft first, then refine: deliver one clean draft, then swap single sounds on request instead of rebuilding everything.

## 10. Key moments must be heard (Jayson, 2026-10-31: "hindi mo nilalagayan ng sound effects ang mahahalaga")
The one or two moments the whole video exists for (here: SAIF gives the render image) get the biggest, clearest sound and are never ducked by the voice: set `"priority": true` on them. Build it as one deliberate layer: riser into a big hit plus a sparkle (`layer_with`). Check the chart: the key moment must be the strongest sound of the video. Small moves get small sounds; the key moment gets the big one.

## 11. Choosing sound character (Jayson: "ang sound effect choice" was wrong even when the timing was right)
Timing is measured; character is taste, and Claude cannot listen. So deliver 3 FAMILIES on the same timing and let him pick by ear: A soft (low brightness, round), B bright tech (sci-fi, glassy clicks), C deep cinematic (low boom, long riser). Plans: `reference/example_plan_saif_*` pattern (one plan per family; same cues, different files). After he picks, record the family in memory and use it as the default for that brand.

## 12. Merged from the hermes skill `sfx-layering` (AppData\Local\hermes\skills\media\sfx-layering, read 2026-10-31)
That skill is cut-driven (ffmpeg scene cuts + librosa beats) and picks the first file of a folder, so it cannot tell WHEN or WHICH; this skill replaces that part with measured events and shape-based choice. What is worth keeping from it:
- **Starting levels (peak, dB):** impact or braam -8 (loudest SFX of the edit) · hard-cut whoosh -12 · soft swoosh -14 · riser -14 (ends exactly on the impact frame) · UI click or typing -18 (never competes with VO) · ambience bed -26 (constant floor, fade out the last 1.5 s). The levels in section 3 are a bit hotter because they are peaks after normalisation; trim to taste.
- **Braam stack (emphasis / reveal):** three layers 30 to 80 ms apart: `impact` (body, -8) + `bass` (weight, -12) + `riser` ending on the same frame (-14). Use it for the KEY moment only (mark the layers `layer_with`, `priority: true`).
- **Reveal:** riser about 1.2 s before, impact on the reveal frame, music already ducked.
- **Alternate** whoosh and swoosh so repeats are not copy-pasted; add pitch variation of +/-4 percent (`--vary 0.04` or a cue `"pitch"`).
- **Fast montages (more than 2 cuts per second):** one whoosh every 2 to 3 cuts, otherwise the mix turns into white noise.
- **UI / typing:** a quiet ambient floor under clicks so they do not sound dry.
- **Master:** limiter at -1 dBTP; listen once on speakers and once on headphones (Claude cannot: say so).
- **Licences:** everything outside `_Epidemic Previews` is Mixkit Free License (safe to publish, no attribution). `_Epidemic Previews` are low-quality preview streams for AUDITION ONLY: never use them in a published video unless the track is licensed. `analyze_library.py` results and every plan in this skill skip that folder. `SFX Library\_README.txt` holds the licence text.
- **Epidemic Studio sample projects are login-gated** (their API needs the user's session); the layering convention is music bed, SFX above it, VO on top, limiter last.
- Cut-sheet shortcut for edited footage with many cuts: its `scripts/sfx_cue_sheet.py` writes a CSV of cuts at scene threshold 0.32 (0.25 soft cuts, 0.45 busy handheld). Run it from the home folder (never from %TEMP%) and pass Windows-style paths.

## 6. HARD RULE: MATCH IMPACT TO VISUAL + NO SAME-SOUND OVERLAP (Jayson, 2026-11-04)
1. One visual event = one cue. The impact lands on the frame the object actually touches or lands; a rise uses the frame it starts moving.
2. The SAME sound file never overlaps itself: each repeat starts only after the previous copy ends (check `start_b >= start_a + length_a`). Use a different file from the same category when the same sound must repeat.
3. Match the sound's shape to the motion: moving object = whoosh (length = motion length); landing or touch = short impact (peak at the start); never an impact on a sliding movement.
4. Before saving: run the overlap check and list each cue as `frame | event | file | length`.
Blender example that passed the check: `Documents\Animation Library` event frames -> cues at 1/242/472 (flip whoosh), 50/279/513 (burner emerge), 231/438/674 (burner land); 0 same-sound overlaps.

## 7. GATES (script `scripts/sfx_gates.py`, run on the open scene)
- G1 scene inventory: all animated groups are listed (no group skipped).
- G2 event coverage: each motion cluster (real keyframe movement, grouped within 3 frames) has a cue within 3 frames.
- G3 cue on event: each cue sits within 3 frames of a real event.
- G4 no same-sound overlap.
Known open result (2026-11-04): G2 flags bricks placed one after another every ~4 frames (B4/B5 stacks, frames 287 to 335 and 521 to 569). Rule for these: one brick-placement cue per 12-frame window (not one per brick), chosen from the stone/ceramic impact family, and the cue then counts as covering its window. Frame 719 (scene end) needs no cue.

## 8. SELF-LEARNING (always on, Jayson 2026-11-04: "enable self learning sa skill na ito")
After every correction from Jayson: `python scripts/learn.py add "<mistake>" "<rule>" "<check>"`. That writes a lesson (logs/lessons.csv) and a gate (logs/gates.json). `sfx_gates.py` loads those gates. Tell Jayson the new gate id in one line. Current learned gates: G001 (cue on motion frame, not marker), G002 (one cue per brick window), G003 (selector must report ties).

## 9. PROCEDURE (pro sound design, Blender scene) — run in this order, never skip a step
1. SPOT: `scripts/spot.py <out.json>` — real motion clusters from the open scene (window 12 frames).
2. COLLECT facts: `scripts/info.py` (object type, hide_render), `scripts/visible_at.py` (visible at frame f), first-visible frame f..f+3.
3. PLAN: `scripts/plan.py` — one cue per cluster by rule (page flip, burner rise, brick wave, mechanical, camera = no cue).
4. DECIDE: `scripts/decide.py` — drop controllers and hidden-only events with the reason written; place on first-visible frame; same file min 15 frames apart.
5. PLACE: sound strips in the open scene (never a copy), volume per layer, then save.
6. GATE: `scripts/sfx_gates.py` — fails on OPEN decisions in `logs/decisions.json`. Every event must be `cue` or `no_sound` with a reason.
7. REPORT: count per decision, list OPEN items with frame and object, state what could not be checked (listening, licensing).
