# mehrnoosh-narration

Generate voice narration in Mehrnoosh Carholic's cloned voice using XTTS-v2.
Apply narration to any video for English / Persian / multilingual car reel output.

## Triggers (any of these)

- `/mehrnoosh-narration`
- "narration ni mehrnoosh" / "boses ni madam" / "kanyang boses"
- "use madam voice" / "use mehrnoosh voice" / "her voice"
- "narrate with mehrnoosh"
- "clone narration"

## Reference voice profile

`C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\voice-profiles\mehrnoosh_ref_10s.wav`
- Source: Citroen 2CV classic reel (2024-08-15), 5–15s window
- 10 sec, 22.05 kHz mono
- Cleaned: highpass 80Hz, lowpass 8kHz, loudnorm -16 LUFS

## Engine

**XTTS-v2** (Coqui TTS) — multilingual voice cloning, supports English + Persian + 16 other languages.
- Model: `tts_models/multilingual/multi-dataset/xtts_v2`
- First run downloads ~1.8GB model to `~\.local\share\tts\`
- CPU mode = ~30sec per 10sec of speech. GPU = real-time.

## Usage modes

### Mode 1: Audio-only WAV
```
python generate.py --text "..." --lang en --out narration.wav
```
Generates clean narration in Mehrnoosh's voice. Use for adding to existing video.

### Mode 2: Apply to video (full pipeline)
```
python apply_to_video.py --video input.mp4 --script script.txt --lang en --out output.mp4
```
- Reads multi-line script (each line = one beat)
- Generates per-line narration in her voice
- Mixes with original video audio (ducked -18dB)
- Outputs new MP4

### Mode 3: From SRT
```
python apply_to_video.py --video input.mp4 --srt captions.srt --lang en --out output.mp4
```
- Reads SRT cue text + timing
- Generates per-cue narration
- Time-aligned to SRT timecodes
- Mixes into video

## Languages supported

- `en` — English (Dubai market default)
- `fa` — Persian/Farsi (her native, matches her real reels)
- `ar` — Arabic (GCC market)
- `es`, `fr`, `de`, `it`, `pt`, `pl`, `tr`, `ru`, `nl`, `cs`, `zh-cn`, `ja`, `hu`, `ko`, `hi`

## Quality rules

1. Keep each generated line under 12 seconds — XTTS quality degrades on long sentences
2. Use SHORT sentences with punctuation — improves prosody
3. Don't request whispers, accents, or extreme emotion — XTTS handles neutral well, struggles with extremes
4. For Dubai market: English narration in her female car-enthusiast voice = killer combo

## Pipeline trigger flow

When user invokes:
1. Read script/SRT/text input
2. Call `generate.py` for each line → produces per-line WAV
3. Concat WAVs OR time-align to SRT
4. Mix into target video at proper levels (narration -3dB, original audio -18dB)
5. Output finished MP4

## Output location default

`C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\reel-research\narration-out\`

## First-run check

Verify XTTS-v2 installed:
```
python -c "from TTS.api import TTS; print('ok')"
```
If error: `pip install --no-cache-dir TTS`

## File list

- `SKILL.md` (this file)
- `generate.py` — line-level narration generator
- `apply_to_video.py` — full pipeline (video + script/SRT → narrated MP4)
- `mehrnoosh_ref_10s.wav` (linked from `BOILER-ROOM\voice-profiles\`)
