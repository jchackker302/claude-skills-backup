"""
Generate narration in Mehrnoosh's voice using XTTS-v2.

Usage:
    python generate.py --text "1180 horsepower. Built for war." --lang en --out narration.wav
    python generate.py --script script.txt --lang en --out_dir lines/
"""
import argparse
import sys
from pathlib import Path

# Patch torch.load to allow Coqui's checkpoint format (PyTorch 2.6+ default broke it)
import torch
_orig_load = torch.load
def _patched_load(*args, **kwargs):
    kwargs['weights_only'] = False
    return _orig_load(*args, **kwargs)
torch.load = _patched_load

REF_WAV = Path(r"C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\voice-profiles\mehrnoosh_ref_10s.wav")
DEFAULT_OUT = Path(r"C:\Users\jayso\OneDrive\Desktop\BOILER-ROOM\reel-research\narration-out")

def get_tts():
    from TTS.api import TTS
    print("Loading XTTS-v2 (first run downloads ~1.8GB)...", flush=True)
    return TTS("tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False)

def gen_line(tts, text, lang, out_path):
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    print(f"  -> {text[:60]}...", flush=True)
    tts.tts_to_file(
        text=text,
        speaker_wav=str(REF_WAV),
        language=lang,
        file_path=str(out_path),
        split_sentences=True,
    )
    return out_path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text", help="Single line to narrate")
    ap.add_argument("--script", help="Path to multi-line script file (one beat per line)")
    ap.add_argument("--lang", default="en", help="Language code: en/fa/ar/es/etc")
    ap.add_argument("--out", help="Output WAV path (single mode)")
    ap.add_argument("--out_dir", help="Output dir (script mode)")
    args = ap.parse_args()

    if not REF_WAV.exists():
        print(f"FATAL: reference voice not found at {REF_WAV}", file=sys.stderr)
        sys.exit(2)

    tts = get_tts()

    if args.text:
        out = Path(args.out) if args.out else DEFAULT_OUT / "narration.wav"
        gen_line(tts, args.text, args.lang, out)
        print(f"\nDONE: {out}")
    elif args.script:
        script_path = Path(args.script)
        lines = [l.strip() for l in script_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        out_dir = Path(args.out_dir) if args.out_dir else DEFAULT_OUT / script_path.stem
        out_dir.mkdir(parents=True, exist_ok=True)
        for i, line in enumerate(lines, 1):
            out = out_dir / f"line_{i:02d}.wav"
            gen_line(tts, line, args.lang, out)
        print(f"\nDONE: {len(lines)} lines -> {out_dir}")
    else:
        print("Need --text OR --script", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
