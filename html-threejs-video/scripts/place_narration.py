"""Cut a recorded narration into phrases (at its natural pauses) and place each phrase on the video cue it describes.
No time-stretching: the voice keeps its natural speed; only the long gaps between phrases are removed.
Usage: python place_narration.py <narration.mp3> <out.wav>
CUES = (name, source_start_s, source_end_s, video_start_s)   source times come from faster-whisper word timestamps + silencedetect
of narration_jayson_magnific_v1script_36s.mp3 ("One photo. Open WhatsApp. Send SAIF a photo of your yard. Then tell SAIF what you imagine:
a pergola, seating, an outdoor kitchen, a fountain. In moments, your yard, designed. A complete design of your own space. The pergola.
The water feature. The outdoor kitchen. Love it? Say so, or ask for changes. Visit a Ducon showroom to choose your materials. SAIF on WhatsApp. Free to try.")
For a NEW recording: re-run faster-whisper (word_timestamps=True) + ffmpeg silencedetect=noise=-38dB:d=0.18 and rewrite the source times.
"""
import subprocess, sys, wave
import numpy as np
SR = 44100
CUES = [  # v3 (Jayson: "parang nagmamadali"): every pause >= 0.5 s, 3 phrases dropped so the voice can breathe inside 30 s
 # dropped on purpose: 'One photo', 'a complete design of your own space', 'Free to try' (still on the end card)
 ('open WhatsApp',                  1.685, 2.51,  0.60),
 ('send SAIF a photo of your yard', 3.70,  5.75,  2.00),
 ('then tell SAIF what you imagine',6.60,  8.40,  4.40),
 ('a pergola, seating',             9.09, 10.69,  6.85),
 ('an outdoor kitchen, a fountain',11.36, 13.52,  9.10),
 ('In moments, your yard designed',14.65, 16.89, 12.30),   # "designed" lands on the reveal at 13.6
 ('the pergola',                   20.60, 21.17, 16.55),   # label on screen at 16.55
 ('the water feature',             21.80, 22.59, 17.95),   # label at 17.95
 ('the outdoor kitchen',           23.46, 24.44, 19.35),   # label at 19.35
 ('love it',                       25.45, 25.80, 20.95),
 ('say so',                        26.50, 27.05, 21.80),
 ('or ask for changes',            27.55, 28.98, 22.90),
 ('Visit a Ducon showroom ...',    29.88, 32.74, 25.00),   # end card at 25.45
 ('SAIF on WhatsApp',              33.49, 34.72, 28.20),
]
src, out = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout, dtype=np.float32)
track = np.zeros(30 * SR, dtype=np.float32)
for name, a, b, t in CUES:
    s = max(0, int((a - 0.04) * SR)); e = min(len(x), int((b + 0.05) * SR)); seg = x[s:e].copy()
    f = int(0.012 * SR); seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
    p = int((t - 0.04) * SR)
    if p + len(seg) > len(track): seg = seg[:len(track) - p]
    track[p:p + len(seg)] += seg
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print('placed', len(CUES), 'phrases; last phrase ends at', round(CUES[-1][3] + CUES[-1][2] - CUES[-1][1], 2), 's')
