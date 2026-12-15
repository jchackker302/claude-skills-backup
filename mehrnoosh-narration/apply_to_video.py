"""
Full pipeline: video + script/SRT -> narrated MP4 in Mehrnoosh's cloned voice.

Modes:
  Script mode (each line = one beat, evenly spaced):
    python apply_to_video.py --video in.mp4 --script script.txt --lang en --out out.mp4

  SRT mode (use exact timecodes from SRT):
    python apply_to_video.py --video in.mp4 --srt captions.srt --lang en --out out.mp4
"""
import argparse, subprocess, sys, re, shutil
from pathlib import Path

# Patch torch.load for PyTorch 2.6+ compatibility with Coqui XTTS checkpoints
import torch
_orig_load = torch.load
def _patched_load(*args, **kwargs):
    kwargs['weights_only'] = False
    return _orig_load(*args, **kwargs)
torch.load = _patched_load

REF_WAV = Path(r"C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\voice-profiles\mehrnoosh_ref_10s.wav")
FFMPEG = shutil.which("ffmpeg") or r"C:\Users\jayso\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"

def parse_srt(path):
    """Returns [(start_sec, end_sec, text), ...]."""
    text = Path(path).read_text(encoding="utf-8")
    cues = []
    for block in text.strip().split("\n\n"):
        lines = block.strip().split("\n")
        if len(lines) < 3: continue
        m = re.match(r"(\d+):(\d+):([\d.,]+)\s*-->\s*(\d+):(\d+):([\d.,]+)", lines[1])
        if not m: continue
        def to_sec(h, mn, s): return int(h)*3600 + int(mn)*60 + float(s.replace(",", "."))
        start = to_sec(m.group(1), m.group(2), m.group(3))
        end = to_sec(m.group(4), m.group(5), m.group(6))
        cue_text = " ".join(lines[2:])
        cues.append((start, end, cue_text))
    return cues

def gen_line_wav(text, lang, out_path, tts):
    print(f"  [{out_path.name}] {text[:60]}...", flush=True)
    tts.tts_to_file(
        text=text,
        speaker_wav=str(REF_WAV),
        language=lang,
        file_path=str(out_path),
        split_sentences=True,
    )

def ffprobe_duration(path):
    r = subprocess.run([FFMPEG.replace("ffmpeg","ffprobe"), "-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--script")
    ap.add_argument("--srt")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--out", required=True)
    ap.add_argument("--original_db", default="-18", help="Ducked original audio level (dB)")
    ap.add_argument("--narration_db", default="-2", help="Narration audio level (dB)")
    args = ap.parse_args()

    if not REF_WAV.exists():
        print(f"FATAL: reference voice missing at {REF_WAV}", file=sys.stderr)
        sys.exit(2)

    video = Path(args.video)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(out.parent) / f"_tmp_{out.stem}"
    tmp.mkdir(exist_ok=True)

    from TTS.api import TTS
    print("Loading XTTS-v2...", flush=True)
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False)

    # Build cue list
    if args.srt:
        cues = parse_srt(args.srt)
    elif args.script:
        lines = [l.strip() for l in Path(args.script).read_text(encoding="utf-8").splitlines() if l.strip()]
        dur = ffprobe_duration(video)
        slot = dur / len(lines)
        cues = [(i*slot, (i+1)*slot, ln) for i, ln in enumerate(lines)]
    else:
        print("Need --script or --srt", file=sys.stderr)
        sys.exit(1)

    # Generate per-cue WAVs
    wavs = []
    for i, (start, end, text) in enumerate(cues, 1):
        wav = tmp / f"line_{i:02d}.wav"
        gen_line_wav(text, args.lang, wav, tts)
        wavs.append((start, end, wav))

    # Build narration track with silence padding to match cue positions
    # ffmpeg complex filter: adelay each WAV by start*1000ms, amix together
    inputs = []
    fc_parts = []
    amix_inputs = []
    for i, (start, end, wav) in enumerate(wavs):
        inputs.extend(["-i", str(wav)])
        delay_ms = int(start * 1000)
        fc_parts.append(f"[{i+1}:a]adelay={delay_ms}|{delay_ms}[d{i}]")
        amix_inputs.append(f"[d{i}]")
    fc = ";".join(fc_parts)
    if len(amix_inputs) > 1:
        fc += f";{''.join(amix_inputs)}amix=inputs={len(amix_inputs)}:normalize=0[narr]"
    else:
        fc += f";{amix_inputs[0]}acopy[narr]"

    # Add original ducked + narration boosted
    fc += f";[0:a]volume={args.original_db}dB[origducked];[origducked][narr]amix=inputs=2:duration=longest:normalize=0[aout]"

    cmd = [FFMPEG, "-y", "-i", str(video)] + inputs + [
        "-filter_complex", fc,
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        str(out)
    ]
    print("\nMixing...", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FFMPEG ERR:", r.stderr[-800:], file=sys.stderr)
        sys.exit(3)

    print(f"\nDONE: {out}")
    print(f"Cleanup: rm -r {tmp}")

if __name__ == "__main__":
    main()
