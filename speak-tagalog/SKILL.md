---
name: speak-tagalog
description: Use when Jayson wants Claude to SPEAK / read something aloud, especially in Tagalog/Filipino (he learns better by listening). Free forever — Microsoft edge-tts neural voices, no API key, no limit. Generates an MP3 and plays it on Windows. Filipino voices Blessica (female) + Angelo (male); also English. Auto-use when Jayson says "basahin mo", "sabihin mo ng malakas", "speak", "i-audio mo", or asks to hear an explanation.
---

# speak-tagalog — free forever Tagalog/English TTS

Engine: `edge-tts` (Microsoft neural voices). Free, no key, no quota. Installed via `pip install edge-tts`.
Script: `C:\Users\jayso\mcp\speak_tagalog.py`  ·  Output: `C:\Users\jayso\mcp\tts-out\`

## Voices
| key | voice id | who |
|---|---|---|
| blessica | fil-PH-BlessicaNeural | Filipino female (default) |
| angelo | fil-PH-AngeloNeural | Filipino male |
| aria | en-US-AriaNeural | English female |
| guy | en-US-GuyNeural | English male |

## How to speak (generate + play, no window)
```powershell
$txt = "ang sasabihin dito"
$out = python "C:\Users\jayso\mcp\speak_tagalog.py" "$txt" blessica
Add-Type -AssemblyName presentationCore
$p = New-Object System.Windows.Media.MediaPlayer
$p.Open([uri]$out); Start-Sleep -Milliseconds 600; $p.Play()
# sleep ~ (words/2.5) seconds, then $p.Stop(); $p.Close()
```
- For long text, estimate play time (~150 wpm) and sleep accordingly before Stop/Close, or just leave it; MediaPlayer plays async.
- Also `SendUserFile` the mp3 so Jayson can replay anytime.

## Rules
- Default voice = blessica (Filipino female). Switch to angelo if he wants male.
- Keep spoken chunks reasonable; for long lessons, split into parts.
- Escape quotes in text for PowerShell. Long/complex text → write to a temp .txt and pass its content.
- This is FREE and offline-key-free — never suggest paid TTS (ElevenLabs etc.) unless he wants voice-cloning specifically (mehrnoosh-voice-clone).
- When Jayson is learning something, OFFER to speak the explanation — he absorbs better by listening.
