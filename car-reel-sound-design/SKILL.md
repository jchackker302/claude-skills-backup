---
name: car-reel-sound-design
description: >
  Complete sound design system for AI car reels. Kling 2.5 outputs SILENT —
  100% of audio is built manually. Covers the layered audio architecture
  (music, engine, tire/road, whoosh, impact, ambience), beat-sync, transition
  sound, frequency mixing, Jayson's SFX library, and the missing-library gap.
  Auto-trigger on any car reel edit, audio/SFX task, or finishing pass.
---

# CAR REEL SOUND DESIGN

Kling 2.5 outputs **silent video**. Every sound in the final reel is built by
hand. Sound design is ~50% of a video's impact — a great edit with weak audio
feels cheap; an average edit with great audio feels premium.

Auto-apply this skill on any car reel edit, finishing pass, or audio task.

---

## 1. THE LAYERED AUDIO ARCHITECTURE

A car reel's audio is NOT one music track. It is 6 stacked layers, each owning
a frequency range and a job. Build them bottom-up.

| Layer | Job | Frequency zone |
|---|---|---|
| 1. Music bed | emotion, pacing, the spine | full range, sits -12 to -8 dB |
| 2. Engine | the car's voice — rumble, rev, whine | low-mid (80-400 Hz) + harmonics |
| 3. Tire / road | grounds the car in reality | mid (400 Hz-2 kHz) |
| 4. Whoosh / transition | motion + cut energy | mid-high sweep |
| 5. Impact / hit | punctuation on beats & reveals | low thud + high crack |
| 6. Ambience | space, air, environment | low-level wash under everything |

Rule: each layer occupies its own frequency lane. If two layers fight the same
zone, one gets muddy. Carve with EQ.

---

## 2. LAYER-BY-LAYER BUILD

**Music bed** — pick first, it dictates everything. Slow emotive track =
slow lingering cuts (zp_cinema style). Phonk/hard beat = fast aggressive cuts.
The track's tempo IS the edit's tempo. Choose trending audio for IG reach.

**Engine** — the car's identity. Sports car = high whine + hard rev crack.
Muscle = deep low rumble. Layer 2-3 engine samples: a base idle/rumble + a
rev/acceleration + an exhaust pop/crackle. Pitch-shift to match the car. Sync
the rev to a visual acceleration or a wheel push-in.

**Tire / road** — gravel scrape ≠ wet-asphalt sizzle ≠ dry tarmac hum. Match
the surface on screen. Low level, but its absence makes the car feel "floating"
— same floating problem as Kling video. Audio grounds it.

**Whoosh** — on every transition and fast camera move. Sweep direction should
match motion direction (left-move = left-panned whoosh). Jayson's library is
strong here.

**Impact** — a hit on the beat drop, the reveal, the logo, the hero frame.
Low thud + high crack stacked = a "full" impact. Do not overuse — 2-4 per reel.

**Ambience** — wind, distant city, rain hiss. Quiet wash that fills silence
between hits so the reel never feels empty/dead.

---

## 3. BEAT-SYNC — the spine

Cuts and sound hits land ON the music beat. This is the single biggest
"feels professional" lever.

1. Drop the music track first.
2. Mark every beat / every bar on the timeline.
3. Place hard cuts on beats. Place whooshes leading INTO a beat (start ~6-10
   frames before, peak on the beat).
4. Place impacts exactly ON the drop / accent.
5. Engine rev peaks on a visual + audio accent together.

Tools: Premiere — mark beats manually or use the audio waveform peaks.
Canva Beat Sync auto-matches if needed for speed.

Off by even a few frames = the power is lost. Timecode format HH:MM:SS:FF.

---

## 4. THE FINISHING MIX

- Music bed: -12 to -8 dB, ducks slightly under engine/impact moments
- Engine: -10 to -6 dB on accents, lower on sustain
- Tire/road: -20 to -15 dB (felt, not heard)
- Whoosh: -10 to -6 dB, quick in-out
- Impact: -6 to -3 dB peaks (the loudest moments)
- Ambience: -28 to -22 dB (subliminal wash)
- Master: peak no higher than -1 dB, no clipping
- Sidechain / duck the music under big impacts so the hit punches through

---

## 5. JAYSON'S SFX LIBRARY

Two folders:

**A. Transitions/impacts** — `C:\Users\jayso\OneDrive\Documents\SOUND EFFECTS`
20 files: whooshes (air, arrow, fire, wind-swoosh x3), impacts (cinematic,
epic-movie, trailer-epic, deep-impact), risers, glitch, heartbeat.
NOTE: this OneDrive\Documents folder is online-only — not writable by tooling,
only readable/usable manually by Jayson.

**B. Car layer sounds** — `C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\sfx-library\car`
~32 files, Pixabay (free, no attribution). Covers Layers 2 + 3:
car-engine, engine-rev, engine-idle, car-exhaust, car-start, tire-screech,
car-drive-by, gravel. Filenames: `car-sfx-<type>-NN.mp3`.

Together these cover all 6 audio layers. Music bed = pick trending IG audio
per reel (not stored).

---

## 6. CAR REEL AUDIO RECIPE (zp_cinema-style moody reel)

Matches the wet-GT3RS reference reel — slow, premium, calm.

1. Music: slow emotive / trending soft track. Tempo sets slow cuts.
2. Engine: low idle rumble under the b-roll, ONE soft rev on a push-in. Do not
   over-rev — the mood is calm, not aggressive.
3. Tire/road: faint wet-asphalt sizzle when the car or camera moves.
4. Whoosh: soft wind-swoosh on each motion-matched cut (Jayson has these).
5. Impact: one deep impact on the hero reveal / taillight glow. Just one.
6. Ambience: light rain hiss wash for the whole reel.
7. Beat-sync all cuts to the track. Mix per Section 4.

For aggressive/phonk reels: swap to hard engine revs, tire screech, fast
beat-synced cuts, more impacts, glitch SFX on transitions.

---

## 7. HARD DON'TS

- Don't ship a reel with music only — flat, amateur, no car presence.
- Don't skip engine sound — it IS the car; silence makes it lifeless.
- Don't let the car "float" — tire/road sound grounds it.
- Don't pile every layer in the same frequency zone — EQ-carve lanes.
- Don't place cuts off-beat — sync to the track.
- Don't overuse impacts — 2-4 per reel max, or they stop hitting.
- Don't clip the master — peak under -1 dB.
- Don't bake audio expectations into Kling — it outputs silent, always.

---

## 8. SOURCES

- Defacto Sound — car reel sound design (defactosound.com/car-reel)
- SFX Engine — car driving-by sound effect layering
- SFX Engine — cinematic sound design tips 2026
- SFX Engine — Premiere Pro sound effects tips 2026
- Canva Beat Sync
