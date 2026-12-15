import json, subprocess, sys

# usage: render_spec_gate.py VIDEO [WIDTH HEIGHT] [EXPECT_LANG]
#   default 1080 1920; audio not allowed unless EXPECT_LANG is given (then whisper must detect that language)
FFPROBE = "ffprobe"
path = sys.argv[1]
want_w, want_h = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1080, 1920)
expect_lang = sys.argv[4] if len(sys.argv) > 4 else None
out = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "stream=codec_type,width,height",
                      "-of", "json", path], capture_output=True, text=True, check=True).stdout
streams = json.loads(out)["streams"]
video = [s for s in streams if s.get("codec_type") == "video"]
audio = [s for s in streams if s.get("codec_type") == "audio"]
fails = []
if not video:
    fails.append("NO VIDEO STREAM")
elif (video[0]["width"], video[0]["height"]) != (want_w, want_h):
    fails.append(f"RESOLUTION {video[0]['width']}x{video[0]['height']} != GENERATE {want_w}x{want_h}")
if audio and not expect_lang:
    fails.append("AUDIO TRACK PRESENT but prompt says AUDIO: none generated")
if audio and expect_lang:
    import whisper
    wav = path + ".gate.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    got = whisper.load_model("small").transcribe(wav)["language"]
    if got != expect_lang:
        fails.append(f"SPEECH LANGUAGE DETECTED '{got}' != SAYS language '{expect_lang}'")
print("RESULT: FAIL" if fails else "RESULT: PASS")
for f in fails:
    print("FIX THIS PART:", f)
sys.exit(1 if fails else 0)
