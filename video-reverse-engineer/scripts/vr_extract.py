"""Video reverse-engineer extractor.
usage: vr_extract.py VIDEO OUTDIR [--fps F] [--chunk N] [--cols C] [--width W] [--dense START:END] [--scene T]
Writes: OUTDIR/meta.json, OUTDIR/frames/*.jpg, OUTDIR/sheet_NN.jpg, OUTDIR/scenes.json, OUTDIR/timeline.json
Read the sheets with the Read tool using limit<=300 (token guard), one sheet per call.
"""
import argparse, json, os, re, shutil, subprocess, sys

FF_FALLBACK = r"C:\Users\MARKETING.USB\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0-full_build\bin"

def tool(name):
    p = shutil.which(name)
    if p: return p
    cand = os.path.join(FF_FALLBACK, name + ".exe")
    if os.path.exists(cand): return cand
    sys.exit(f"{name} not found on PATH or in {FF_FALLBACK}")

def run(args):
    return subprocess.run(args, capture_output=True, text=True)

def probe(video, ffprobe):
    r = run([ffprobe, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video])
    j = json.loads(r.stdout)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    num, den = (v.get("r_frame_rate") or "25/1").split("/")
    fps = float(num) / float(den or 1)
    meta = {"duration": float(j["format"]["duration"]), "width": v["width"], "height": v["height"],
            "fps": round(fps, 3), "codec": v["codec_name"],
            "orientation": "portrait" if v["height"] > v["width"] else "landscape"}
    return meta

def scenes(video, ffmpeg, thr):
    r = run([ffmpeg, "-hide_banner", "-i", video, "-vf", f"select='gt(scene,{thr})',showinfo", "-an", "-f", "null", "-"])
    return [round(float(t), 2) for t in re.findall(r"pts_time:([0-9.]+)", r.stderr)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("outdir")
    ap.add_argument("--fps", type=float); ap.add_argument("--chunk", type=int, default=25)
    ap.add_argument("--cols", type=int, default=5); ap.add_argument("--width", type=int, default=300)
    ap.add_argument("--dense", help="START:END seconds, extracted at native fps in 4-col sheets")
    ap.add_argument("--scene", type=float, default=0.3)
    a = ap.parse_args()
    ffmpeg, ffprobe = tool("ffmpeg"), tool("ffprobe")
    os.makedirs(os.path.join(a.outdir, "frames"), exist_ok=True)
    meta = probe(a.video, ffprobe)
    fps = a.fps or (2.0 if meta["duration"] < 30 else 1.0)
    meta["sample_fps"] = fps
    with open(os.path.join(a.outdir, "meta.json"), "w") as f: json.dump(meta, f, indent=2)
    run([ffmpeg, "-y", "-v", "error", "-i", a.video, "-vf", f"fps={fps},scale={a.width}:-1",
         os.path.join(a.outdir, "frames", "f_%04d.jpg")])
    n = len([x for x in os.listdir(os.path.join(a.outdir, "frames")) if x.endswith(".jpg")])
    sheets = []
    per = a.chunk
    for i in range(0, n, per):
        rows = -(-min(per, n - i) // a.cols)
        out = os.path.join(a.outdir, f"sheet_{i // per + 1:02d}.jpg")
        run([ffmpeg, "-y", "-v", "error", "-i", os.path.join(a.outdir, "frames", "f_%04d.jpg"),
             "-vf", f"select='between(n\\,{i}\\,{i + per - 1})',tile={a.cols}x{rows}:padding=6:color=white",
             "-frames:v", "1", out])
        sheets.append(out)
    sc = scenes(a.video, ffmpeg, a.scene)
    with open(os.path.join(a.outdir, "scenes.json"), "w") as f: json.dump({"threshold": a.scene, "cuts_s": sc, "count": len(sc)}, f, indent=2)
    timeline = {"frame_index_to_second": {str(k): round(k / fps, 2) for k in range(n)}, "sheets": sheets}
    if a.dense:
        s, e = a.dense.split(":")
        dd = os.path.join(a.outdir, "dense"); os.makedirs(dd, exist_ok=True)
        run([ffmpeg, "-y", "-v", "error", "-ss", s, "-t", str(float(e) - float(s)), "-i", a.video,
             "-vf", f"scale={a.width}:-1", os.path.join(dd, "d_%04d.jpg")])
        dn = len([x for x in os.listdir(dd) if x.endswith(".jpg")])
        dense_sheet = os.path.join(a.outdir, f"dense_{s}_{e}.jpg")
        run([ffmpeg, "-y", "-v", "error", "-i", os.path.join(dd, "d_%04d.jpg"),
             "-vf", f"tile=6x{-(-dn // 6)}:padding=4:color=white", "-frames:v", "1", dense_sheet])
        timeline["dense"] = {"window": [float(s), float(e)], "native_fps": meta["fps"], "frames": dn, "sheet": dense_sheet}
    with open(os.path.join(a.outdir, "timeline.json"), "w") as f: json.dump(timeline, f, indent=2)
    print(json.dumps({"meta": meta, "frames": n, "sheets": len(sheets), "cuts": len(sc), "cuts_s": sc}, indent=2))

if __name__ == "__main__":
    main()
