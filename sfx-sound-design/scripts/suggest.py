"""Give 9 alternatives for one sound (like the 'nine alternative suggestions' per clip in Epidemic Studio), ranked by how similar they are in SHAPE and brightness.
Usage: python suggest.py "<library>" <sound relative path, e.g. swoosh/swoosh_168.mp3> [n=9] [--same-category]
Similarity uses _FEATURES.csv: shape must match, then distance on duration, peak position, attack, decay, brightness.
Output: ranked list with the numbers, so Jayson can say "pan 2 use #4".
"""
import sys, csv, math, os
lib, ref = sys.argv[1], sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 9
rows = [r for r in csv.DictReader(open(os.path.join(lib, '_FEATURES.csv'), encoding='utf8')) if not r['path'].startswith('_Epidemic')]
for r in rows:
    for k in ('duration', 'peak_pos', 'attack_ms', 'decay50_ms', 'centroid_hz', 'rms_db'): r[k] = float(r[k])
me = next(r for r in rows if r['path'] == ref)
def dist(r):
    return (abs(math.log((r['duration'] + .05) / (me['duration'] + .05))) * 2 + abs(r['peak_pos'] - me['peak_pos']) * 2 +
            abs(math.log((r['attack_ms'] + 10) / (me['attack_ms'] + 10))) * .5 + abs(math.log((r['decay50_ms'] + 10) / (me['decay50_ms'] + 10))) * .5 +
            abs(math.log(r['centroid_hz'] / me['centroid_hz'])) * 1.5)
cand = [r for r in rows if r['shape'] == me['shape'] and r['path'] != ref and (r['path'].split('/')[0] == me['path'].split('/')[0] or '--same-category' not in sys.argv)]
seen = set(); out = []
for r in sorted(cand, key=dist):
    key = (r['duration'], r['centroid_hz'], r['peak_pos'])      # the library repeats a sound in several folders: show it once
    if key in seen: continue
    seen.add(key); out.append(r)
    if len(out) >= n: break
print('reference:', ref, '| shape', me['shape'], '| dur', me['duration'], '| centroid', int(me['centroid_hz']))
for i, r in enumerate(out, 1): print('#%d  %-44s dur %-5s peak@%-5s centroid %-5d dist %.2f' % (i, r['path'], r['duration'], r['peak_pos'], r['centroid_hz'], dist(r)))
