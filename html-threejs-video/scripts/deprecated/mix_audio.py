"""Full SAIF tutorial audio mix with SFX Library cues.
Usage: python mix_audio.py <video_silent.mp4> <typing.wav> <out.mp4> [--send2 10800] [--typing 4300]
Cue table below = (file, start_ms, volume, opts). opts: 'end' = align the END of the sound to start_ms (risers), 'rev' = reversed.
Sounds come from Documents\SFX Library (copies in assets/audio/sfx_library_picks) + the Mixkit chat sounds.
Picked by envelope/length only (Claude cannot listen): swap ids here if Jayson dislikes one.
"""
import subprocess, sys, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('typing'); ap.add_argument('out')
ap.add_argument('--voice', default=None); ap.add_argument('--kinetic', action='store_true'); ap.add_argument('--send2', type=int, default=10800); ap.add_argument('--typing_ms', type=int, default=4300)
a = ap.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); AU = os.path.join(H, '..', 'assets', 'audio'); PK = os.path.join(AU, 'sfx_library_picks')
dur = {'riser_790': 2580}
C = [  # CLEAN SFX MAP (Jayson 2026-10-31: "ang gulo"): ONE sound per on-screen event, nothing stacked within 0.3 s,
       # whooshes only on real fast camera moves, riser only during the wait before the reveal.
 # chat messages (Mixkit)
 ('mixkit-2354-message-pop-alert.mp3', 300, 0.8, ''),                  # SAIF greeting
 ('mixkit-2356-dry-pop-up-notification-alert.mp3', 3000, 0.8, ''),     # photo sent
 ('mixkit-2356-dry-pop-up-notification-alert.mp3', a.send2, 0.8, ''),  # request sent
 ('mixkit-2354-message-pop-alert.mp3', 21000, 0.8, ''),                # SAIF asks "how do you feel"
 ('mixkit-2356-dry-pop-up-notification-alert.mp3', 24000, 0.8, ''),    # "I like it" sent
 # camera moves (SFX Library)
 ('sfx_library_picks/whoosh_1492.mp3', 3440, 0.35, ''),                # push-in on the typing (peak ~4.5 s)
 ('sfx_library_picks/whoosh_1492.mp3', 20400, 0.40, ''),               # spin back to the chat
 # the reveal: ONE riser during the wait, ONE hit when the design lands
 ('sfx_library_picks/riser_790.mp3', 13600, 0.50, 'end'),              # 11.02 to 13.6
 ('sfx_library_picks/impact_2183.mp3', 13600, 0.55, ''),
 # detail labels tick in
 ('sfx_library_picks/click_2568.mp3', 16550, 0.35, ''), ('sfx_library_picks/click_2568.mp3', 17950, 0.35, ''), ('sfx_library_picks/click_2568.mp3', 19350, 0.35, ''),
 # end card
 ('sfx_library_picks/impact_2182.mp3', 25450, 0.40, ''),               # number pill lands
 ('mixkit-2356-dry-pop-up-notification-alert.mp3', 26250, 0.35, ''),  # both QR cards pop (one sound)
]
if a.kinetic:
    C += [
     ('sfx_library_picks/impact_2182.mp3', 0, 0.50, ''), ('sfx_library_picks/impact_2182.mp3', 11300, 0.40, ''),
     ('sfx_library_picks/swoosh_168.mp3', 12250, 0.35, ''), ('sfx_library_picks/impact_2183.mp3', 20500, 0.45, ''),
    ]
cmd = ['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-i', os.path.join(AU, 'music_its-a-good-day_sarah-the-illstrumentalist.mp3'), '-i', a.typing, '-f', 'lavfi', '-t', '30', '-i', 'anullsrc=r=44100:cl=stereo']
fc = ['[1]atrim=0:30,afade=t=in:d=1.2,afade=t=out:st=27:d=3,volume=0.22,aformat=sample_rates=44100:channel_layouts=stereo[mus]',
      '[2]adelay=%d|%d,volume=1.2,aformat=sample_rates=44100:channel_layouts=stereo[typ]' % (a.typing_ms, a.typing_ms)]
labels = ['[3]', '[mus]', '[typ]']
for n, (f, ms, vol, o) in enumerate(C):
    cmd += ['-i', os.path.join(AU, f)]; idx = 4 + n
    start = ms - dur.get(os.path.basename(f)[:-4], 0) if 'end' in o else ms
    chain = ('areverse,' if 'rev' in o else '') + 'adelay=%d|%d,volume=%s,aformat=sample_rates=44100:channel_layouts=stereo' % (max(0, start), max(0, start), vol)
    fc.append('[%d]%s[c%d]' % (idx, chain, n)); labels.append('[c%d]' % n)
if a.voice:   # narration on top; music, sfx and typing are ducked while the voice speaks
    cmd += ['-i', a.voice]; vi = 4 + len(C)
    fc.append(''.join(labels) + 'amix=inputs=%d:normalize=0:duration=first[bus]' % len(labels))
    fc.append('[%d]aformat=sample_rates=44100:channel_layouts=stereo,asplit=2[v1][v2]' % vi)
    fc.append('[bus][v1]sidechaincompress=threshold=0.015:ratio=7:attack=15:release=350:makeup=1[duck]')
    fc.append('[duck][v2]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95,aformat=sample_rates=44100:channel_layouts=stereo[aud]')
else:
    fc.append(''.join(labels) + 'amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.95,aformat=sample_rates=44100:channel_layouts=stereo[aud]' % len(labels))
cmd += ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[aud]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', '30', a.out]
subprocess.run(cmd, check=True); print('ok', a.out)
