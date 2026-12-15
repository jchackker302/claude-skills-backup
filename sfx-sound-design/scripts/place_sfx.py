"""Place sound effects on a video so the PEAK OF EACH SOUND lands on the PEAK OF THE VISUAL EVENT, then mix, duck under the voice, and LINT the result.
Usage: python place_sfx.py <video.mp4> <plan.json> <out.mp4> [--events saif_events.json] [--voice v.wav] [--music m.mp3 --music_db -17]
                          [--bed typing.wav@4.3@-2]   (extra track: file@start_s@gain_db, repeatable)  [--chart out.png]
plan.json = {"library": "C:/.../SFX Library", "cues": [
   {"label": "zoom in", "sound": "whoosh/whoosh_1492.mp3", "align": "peak", "t": 4.13, "gain_db": -10},
   {"label": "riser",   "sound": "riser/riser_790.mp3",    "align": "end",  "t": 13.6, "gain_db": -10, "use_last_s": 1.3},
   {"label": "hit",     "sound": "impact/impact_2183.mp3", "align": "start","t": 13.63, "gain_db": -7}]}
gain_db = the level the sound's PEAK will have in dBFS (so -10 means it peaks at -10 dBFS; every sound is normalised first, quiet files are not a problem).
align: peak  -> the sound's loudest moment is placed at t      (whoosh, swoosh, swell: t = the visual's fastest moment)
       start -> the sound starts at t                          (impact, hit, tick, pop: they peak at once, so t = the exact frame)
       end   -> the sound ENDS at t                            (riser: t = the payoff frame; use_last_s keeps only the last seconds)
priority: true on a cue = it is mixed AFTER the voice ducking, so the voice can never bury it. Use it for the 1 or 2 KEY moments of the video (the reveal, the end hit).
--stems <dir> also writes lane_sfx.wav, lane_music.wav, lane_voice.wav and sfx_cues.csv so everything can be refined in Premiere (the lane idea of Epidemic Studio).
--vary 0.04  gives repeated uses of the same sound a random pitch within +/-4 percent (a cue can also set "pitch": 1.03) so repeats do not sound copy-pasted.
Lint (printed, never silent): sounds closer than 0.3 s that are not one deliberate layer, more than 1 SFX per 1.5 s, SFX over the voice,
and any cue that is not within 0.12 s of a detected visual event when --events is given.
"""
import sys, json, subprocess, os, argparse
import numpy as np

SR = 44100
def decode(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, dtype=np.float32)
def peak_time(x):
    w = int(0.01 * SR); n = len(x) // w
    env = np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(axis=1)); return float(env.argmax() * 0.01)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('plan'); ap.add_argument('out')
    ap.add_argument('--events'); ap.add_argument('--voice'); ap.add_argument('--music'); ap.add_argument('--music_db', type=float, default=-17)
    ap.add_argument('--bed', action='append', default=[]); ap.add_argument('--stems'); ap.add_argument('--vary', type=float, default=0.0); ap.add_argument('--chart'); ap.add_argument('--dur', type=float, default=30)
    a = ap.parse_args(); plan = json.load(open(a.plan)); lib = plan['library']
    cues = []; import random; random.seed(11); seen = {}
    for c in plan['cues']:
        path = c['sound'] if os.path.isabs(c['sound']) or ':' in c['sound'] else os.path.join(lib, c['sound'])
        x = decode(path); dur = len(x) / SR; t0 = 0.0; t1 = dur
        if 'use_last_s' in c: t0 = max(0, dur - c['use_last_s'])
        if 'use_first_s' in c: t1 = min(dur, c['use_first_s'])
        seg = x[int(t0 * SR):int(t1 * SR)]; pk = peak_time(seg); pkdb = 20 * np.log10(float(np.abs(seg).max()) + 1e-9)
        pf = c.get('pitch', 1.0)
        seen[c['sound']] = seen.get(c['sound'], 0) + 1
        if a.vary and 'pitch' not in c and sum(1 for q in plan['cues'] if q['sound'] == c['sound']) > 1 and seen[c['sound']] > 1: pf = 1 + random.uniform(-a.vary, a.vary)
        pk = pk / pf; seg_len = len(seg) / SR / pf
        al = c.get('align', 'start'); t = c['t']
        start = t - pk if al == 'peak' else (t - seg_len if al == 'end' else t)
        cues.append(dict(c, path=path, trim0=t0, trim1=t1, start=round(start, 3), length=round(seg_len, 2), peak_in=round(pk, 2), pkdb=pkdb, pitch=pf))
    # ---- lint
    ordered = sorted(cues, key=lambda c: c['t']); warn = []
    for p, q in zip(ordered, ordered[1:]):
        if q['t'] - p['t'] < 0.3 and not q.get('layer_with') == p['label']:
            warn.append('STACK: "%s" (%.2f) and "%s" (%.2f) are %.2f s apart. One event = one sound. Remove one or mark layer_with.' % (p['label'], p['t'], q['label'], q['t'], q['t'] - p['t']))
    for c in cues:
        if c['start'] < -0.01: warn.append('EARLY: "%s" would start before 0 (%.2f).' % (c['label'], c['start']))
        if c['start'] + c['length'] > a.dur + 0.05: warn.append('LATE: "%s" runs past the end (%.2f).' % (c['label'], c['start'] + c['length']))
    if len(cues) > a.dur / 1.5: warn.append('BUSY: %d cues in %.0f s (limit about 1 per 1.5 s). Silence is part of the design.' % (len(cues), a.dur))
    if a.events:
        evs = json.load(open(a.events))['events']; times = [e.get('t_peak', e.get('t', e.get('t_start'))) for e in evs]
        for c in cues:
            if min(abs(c['t'] - t) for t in times) > 0.12: warn.append('NO EVENT: "%s" at %.2f has no visual event within 0.12 s. Sound without a visual cause feels random.' % (c['label'], c['t']))
    print('%-16s %-8s %7s %7s %7s %6s' % ('label', 'align', 't', 'start', 'length', 'dB'));
    for c in ordered: print('%-16s %-8s %7.2f %7.2f %7.2f %6s' % (c['label'][:16], c.get('align', 'start'), c['t'], c['start'], c['length'], c.get('gain_db', 0)))
    print('LINT:', 'clean' if not warn else ''); [print(' -', w) for w in warn]
    # ---- mix
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', a.video, '-f', 'lavfi', '-t', str(a.dur), '-i', 'anullsrc=r=44100:cl=stereo']; fc = []; labels = ['[1]']; plabels = []; n = 2
    cue_chains = []
    def add(path, chain, lab, prio=False):
        nonlocal n
        if lab.startswith('c'): cue_chains.append((path, chain))
        cmd.extend(['-i', path]); fc.append('[%d]%s[%s]' % (n, chain, lab)); (plabels if prio else labels).append('[%s]' % lab); n += 1
    ST = 'aformat=sample_rates=44100:channel_layouts=stereo'
    if a.music: add(a.music, 'atrim=0:%s,afade=t=in:d=1.2,afade=t=out:st=%s:d=3,volume=%sdB,%s' % (a.dur, a.dur - 3, a.music_db, ST), 'mus')
    for i, b in enumerate(a.bed):
        f, st, g = (b.split('@') + ['0', '0'])[:3]; ms = int(float(st) * 1000); add(f, 'adelay=%d|%d,volume=%sdB,%s' % (ms, ms, g, ST), 'bed%d' % i)
    for i, c in enumerate(cues):
        s0 = max(0, c['start']); ms = int(s0 * 1000); skip = max(0, -c['start'])
        pit = ('asetrate=%d,aresample=44100,' % int(44100 * c['pitch'])) if abs(c['pitch'] - 1) > 0.001 else ''
        chain = ('atrim=%s:%s,asetpts=PTS-STARTPTS,' % (c['trim0'] + skip, c['trim1'])) + pit + ('afade=t=in:d=0.004,afade=t=out:st=%s:d=0.06,adelay=%d|%d,volume=%.2fdB,%s' % (max(0, c['length'] - skip - 0.06), ms, ms, c.get('gain_db', -10) - c['pkdb'], ST))
        add(c['path'], chain, 'c%d' % i, prio=bool(c.get('priority')))
    if a.voice:
        cmd.extend(['-i', a.voice]); vi = n
        fc.append(''.join(labels) + 'amix=inputs=%d:normalize=0:duration=first[bus]' % len(labels))
        fc.append('[%d]%s,asplit=2[v1][v2]' % (vi, ST))
        fc.append('[bus][v1]sidechaincompress=threshold=0.015:ratio=7:attack=15:release=350:makeup=1[duck]')
        fc.append('[duck][v2]' + ''.join(plabels) + 'amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.89,%s[aud]' % (2 + len(plabels), ST))   # priority cues (the key moments) are NOT ducked by the voice
    else:
        fc.append(''.join(labels + plabels) + 'amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.89,%s[aud]' % (len(labels) + len(plabels), ST))
    cmd += ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[aud]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(a.dur), a.out]
    subprocess.run(cmd, check=True); print('wrote', a.out)
    # ---- session log: which sound was used, where, and why (automatic on every run)
    import datetime
    logdir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'logs'); os.makedirs(logdir, exist_ok=True)
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M') + '_' + os.path.splitext(os.path.basename(a.out))[0][-60:]
    evs = json.load(open(a.events))['events'] if a.events else []
    def near(t):
        best = None
        for e in evs:
            et = e.get('t_peak', e.get('t', e.get('t_start')))
            if best is None or abs(et - t) < abs(best[1] - t): best = (e['type'], et, e.get('strength'))
        return best
    with open(os.path.join(logdir, stamp + '_cues.csv'), 'w', encoding='utf8') as fh:
        fh.write('timecode,seconds,label,sound_file,folder,align,gain_peak_db,pitch,priority,matched_event,event_time,strength' + chr(10))
        for c in ordered:
            nb = near(c['t']); tcs = '%d:%06.3f' % (int(c['t'] // 60), c['t'] % 60)
            fh.write(','.join(str(x) for x in [tcs, round(c['t'], 3), c['label'], os.path.basename(c['sound']), c['sound'].split('/')[0], c.get('align', 'start'), c.get('gain_db', -10), round(c.get('pitch', 1.0), 3), bool(c.get('priority')), nb[0] if nb else '', nb[1] if nb else '', nb[2] if nb else '']) + chr(10))
    with open(os.path.join(logdir, stamp + '.md'), 'w', encoding='utf8') as fh:
        W = lambda t='': fh.write(t + chr(10))
        W('# SFX session log: ' + os.path.basename(a.out)); W(); W('Video: ' + a.video); W('Plan: ' + a.plan); W('Library: ' + lib)
        W('Voice: ' + str(a.voice) + ' | Music: ' + str(a.music) + ' (' + str(a.music_db) + ' dB) | Beds: ' + str(a.bed) + ' | pitch variation: ' + str(a.vary)); W()
        W('| time | label | sound | align | peak dB | matched visual event |'); W('|---|---|---|---|---|---|')
        for c in ordered:
            nb = near(c['t']); W('| %.2f | %s | %s | %s | %s | %s |' % (c['t'], c['label'], c['sound'], c.get('align', 'start'), c.get('gain_db', -10), ('%s at %.2f (strength %s)' % nb) if nb else '-'))
        W(); W('Folders used: ' + ', '.join(sorted(set(c['sound'].split('/')[0] for c in cues)))); W('LINT: ' + ('clean' if not warn else '; '.join(warn)))
    print('log ->', os.path.join(logdir, stamp + '.md'))
    if a.stems:   # lanes like a timeline: sfx / music / voice as separate files (what Epidemic Studio hands you), plus a markers csv for Premiere
        os.makedirs(a.stems, exist_ok=True)
        c2 = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-t', str(a.dur), '-i', 'anullsrc=r=44100:cl=stereo']; f2 = []; l2 = ['[0]']
        for i, (pth, ch) in enumerate(cue_chains):
            c2.extend(['-i', pth]); f2.append('[%d]%s[s%d]' % (i + 1, ch, i)); l2.append('[s%d]' % i)
        f2.append(''.join(l2) + 'amix=inputs=%d:normalize=0:duration=first,alimiter=limit=0.89[o]' % len(l2))
        subprocess.run(c2 + ['-filter_complex', ';'.join(f2), '-map', '[o]', os.path.join(a.stems, 'lane_sfx.wav')], check=True)
        if a.music: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.music, '-t', str(a.dur), '-af', 'afade=t=in:d=1.2,afade=t=out:st=%s:d=3,volume=%sdB' % (a.dur - 3, a.music_db), os.path.join(a.stems, 'lane_music.wav')], check=True)
        if a.voice: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.voice, os.path.join(a.stems, 'lane_voice.wav')], check=True)
        with open(os.path.join(a.stems, 'sfx_cues.csv'), 'w', encoding='utf8') as fh:
            fh.write('time_s,label,sound,align,gain_db' + chr(10))
            for c in ordered: fh.write('%.2f,%s,%s,%s,%s' % (c['t'], c['label'], c['sound'], c.get('align', 'start'), c.get('gain_db', -10)) + chr(10))
        print('stems ->', a.stems)
    if a.chart and a.events:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import analyze_video as av
        ev, reg, dur = av.analyse(a.video); av.chart(ev, reg, dur, a.chart, cues=[dict(t=c['t'], label=c['label']) for c in cues]); print('chart', a.chart)
if __name__ == '__main__': main()
