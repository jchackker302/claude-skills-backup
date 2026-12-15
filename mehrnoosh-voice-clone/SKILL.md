---
name: mehrnoosh-voice-clone
description: Generate audio in Madam Mehrnoosh's voice using the trained GPT-SoVITS v2Pro model (Persian/English passthrough). Use when Jayson says "clone madam voice", "generate madam VO", "TTS madam", "speak as madam", "voice mehrnoosh", "madam tts", "say madam", or asks for a voice-over in Mehrnoosh's voice for a reel/post.
when_to_invoke: |
  - "clone madam voice", "TTS madam", "generate madam VO", "speak as mehrnoosh", "say madam: ..."
  - "have madam say this", "render this in madam's voice"
  - Producing a reel from `madam-reels` or `ig-reels-production` that needs the VO track
---

# mehrnoosh-voice-clone — SKILL

Trained GPT-SoVITS v2Pro voice clone of Madam Mehrnoosh. Persian/English via Japanese passthrough.
One PowerShell call. WAV output. Drops straight into Premiere.

## When invoked — execute, don't describe

### 1. Verify the trained model exists

```powershell
Test-Path "F:\Tools\GPT-SoVITS\GPT-SoVITS-v2pro-20250604\GPT_weights_v2Pro\mehrnoosh*.ckpt"
Test-Path "F:\Tools\GPT-SoVITS\GPT-SoVITS-v2pro-20250604\SoVITS_weights_v2Pro\mehrnoosh*.pth"
```

If both true → **skip to step 3 and generate**.

### 2. If model missing — train it once (one-time, ~45-60 min, no clicks)

Tell Jayson in Tagalog:
> "Hindi pa na-train yung Madam model. I-double-click mo ito (~45-60 min, walang gagalawin):
> `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\MEHRNOOSH-MASTER\08-VOICE-CLONE\train-mehrnoosh.bat`
> Pag tapos, balik ka dito at ulitin yung request mo."

Stop. Wait for him.

### 3. Pick the reference clip per emotion

Read `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\MEHRNOOSH-MASTER\08-VOICE-CLONE\refs.json`.
Three registers:
- **`neutral`** — interviews, explainers, default
- **`excited`** — energetic delivery, "haji" cracks, hook lines
- **`calm`** — intros, soft reads

If unsure → `neutral`.

### 4. Run the inference wrapper

```powershell
$Out = "$env:USERPROFILE\Desktop\madam-<slug>.wav"   # slug = short label of the line
& "C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\MEHRNOOSH-MASTER\08-VOICE-CLONE\say-mehrnoosh.ps1" `
    -Text "<Persian or English text>" `
    -Out  $Out `
    -RefMood "neutral"   # or excited / calm
```

Override knobs (rare):
- `-Temperature 1.0` — default. Lower = more deterministic. Raise to 1.1 for variation.
- `-TopK 5` — default. `-TopP 1.0`, `-Speed 1.0`.
- `-RefWav <path>` + `-RefText "<verbatim>"` — to use a custom reference clip.

### 5. Return the WAV path

After the script prints `DONE → <path>`, hand that path back to Jayson:

> "Madam VO ready: `<path>`. Idrag mo sa Premiere timeline."

If the call fails:
- "No trained model" → step 2.
- "Reference wav not found" → check `refs.json` paths exist; fall back to `-RefWav` of an existing dataset wav.
- Other → tail `C:\Users\jayso\Desktop\BOILER-ROOM\03-WEAPONS\MEHRNOOSH-MASTER\08-VOICE-CLONE\train.log` for clues.

## File layout

```
08-VOICE-CLONE/
├── auto-train.py           ← non-interactive trainer (5 prep + 2 train steps)
├── train-mehrnoosh.bat     ← double-click to train (~45-60 min)
├── say-mehrnoosh.ps1       ← inference: -Text "..." -Out "..." -RefMood neutral|excited|calm
├── say-mehrnoosh.bat       ← drag-drop friendly wrapper
├── refs.json               ← 3 emotional reference clips (auto-selected)
├── train.log               ← stdout/stderr of training
└── dataset/                ← 197 wavs + transcripts.list
```

Trained models live at:
- `F:\Tools\GPT-SoVITS\GPT-SoVITS-v2pro-20250604\GPT_weights_v2Pro\mehrnoosh-eXX.ckpt`
- `F:\Tools\GPT-SoVITS\GPT-SoVITS-v2pro-20250604\SoVITS_weights_v2Pro\mehrnoosh_eXX_sYYY.pth`

The script auto-picks the latest by `LastWriteTime`.

## Critical rules

- **NEVER** open the WebUI. Everything is CLI. The WebUI was just there during initial install.
- Persian text → `ref_language = 日文` and `target_language = 日文` (Japanese passthrough trick).
- Mixed Persian/English in one line works. Don't split unless line >200 chars.
- Sample rate output: 32kHz. Premiere accepts it directly.
- If output sounds robotic → retrain with epoch 8 SoVITS (overfit on 12). See `TRAIN-MEHRNOOSH.md` troubleshooting.
