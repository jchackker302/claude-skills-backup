# cinecut — Ducon hands-off, film-grade video assembler
Install: copy `cinecut/` to `~/.claude/skills/`. Needs ffmpeg (full build), python3.8+, numpy, `pip install edge-tts` (offline fallback: espeak-ng).
Check a machine: `python3 scripts/cinecut.py doctor`
Logos per division: `brand/ducon.json`. Rules: `brand/ducon-rules.md`.
Run: `claude --model haiku "/cinecut L:\...\PRJ-xxxx goal='30s ODL project reel, fast hook, EN+AR subs'"`

## Long-term maintenance (what will break over the years, and the fix)
- edge-tts stops working (Microsoft changes its API or retires a voice): QC prints "robotic espeak voice". Fix: `pip install -U edge-tts`, then `edge-tts --list-voices` and update the voice in the plan.
- New PC / ffmpeg upgrade: run `doctor`. It must show "filters OK" and libx264.
- Server path changes (L: → new drive): ids stay the same (they're stored per relative path), and clips are just re-scored once.
- Read-only share: the cache moves to ~/.cache/cinecut automatically.
- Big showroom videos (15 min): needs ~6 MB temp disk per second. Set TMPDIR to a large drive if G3 says so.
- Brand rules change: edit `brand/ducon.json` (banned/warn words) and `ducon-rules.md`; no code changes needed.
- Cache grows: delete `<folder>/.cinecut/` any time and it's rebuilt on the next scan.

## What you get per video
- `<name>.cc.mp4` preview (graded, sound-designed, subs/CTA/logo), `.thumb.jpg`, `.wa.cc.mp4`, `.en/.ar.srt`
- `<name>_project/timeline.xml` → Premiere: File > Import · Resolve: File > Import > Timeline. It uses the ORIGINAL camera files with exact in/out points, slow-mo as Time Remap, nat sound linked, SFX/Narration/Atmos/Music on their own tracks.
- `<name>_project/luts/*.cube`: the exact per-shot grade (S-Log decode + match + look). In Premiere, Lumetri > Basic > Input LUT.
- `<name>_project/shotlist.csv`: why each shot was chosen (role, size, score, speed).
- Your own SFX: put whoosh*.wav / boom*.wav / riser*.wav / hit*.wav in `<asset folder>/sfx/` or `cinecut/sfx/user/`.
- Sony S-Log3 is exact when the camera's `M01.XML` sidecar sits next to the clip (or "slog3" is in the filename). Other log/flat footage is detected and matched automatically.

## Sound director: where the music/SFX come from (legal only)
1. Your own files first: `<asset folder>/music/`, `~/cinecut/music/`, `<asset folder>/sfx/`. If Ducon has a PAID Epidemic Sound / Artlist subscription, download the tracks from the account and drop them here; the skill picks the one that fits the mood and cuts to it.
2. Otherwise it searches free libraries online: Openverse (no account) and Freesound (better SFX; free API key at freesound.org/apiv2/apply, then `setx FREESOUND_API_KEY yourkey` on Windows or `export FREESOUND_API_KEY=...` on Mac/Linux). Only CC0 / CC-BY licences are used; NC, ND and BY-SA are rejected automatically.
3. Everything downloaded is cached in `~/.cache/cinecut/library/` (with licence info), so it also works offline next time.
4. CC-BY tracks require credit: copy the lines from `<name>_project/credits.txt` into the post caption.
Do NOT use Epidemic Sound preview downloads or YouTube rips. They are not licensed for publishing and can trigger copyright claims on Ducon's accounts.
