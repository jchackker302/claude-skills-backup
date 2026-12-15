"""Pick the most accurate SFX for an event from a measured features CSV (analyze_library.py output).
Usage: python pick_sfx.py <features.csv> <event> [n]
Events (profile = target shape, duration s, peak position 0..1, centroid Hz):
  flip_whoosh   movement of a page/object: whoosh, 0.5-1.0 s, peak mid, soft (<2500 Hz)
  rise_impact   object starts to rise/appear: short impact, peak at start, 0.2-0.6 s, deep (<1500 Hz)
  land_impact   object lands/touches: impact, peak at start, 0.3-0.9 s, deep (<1500 Hz)
  brick_place   stone/brick set down: impact or hit, peak at start, 0.15-0.5 s, mid-low (<2500 Hz)
Score = sum of closeness on 4 axes (0-1 each), shape match adds 1.0. Prints the top n with reasons.
Claude cannot listen: the score is a measured match, say so when reporting.
"""
import csv, sys
PROFILE = {
 'flip_whoosh': dict(shapes=['whoosh','swell'], dur=(0.5,1.0), peak=(0.3,0.6), cen=(0,2500)),
 'rise_impact': dict(shapes=['impact','hit','tick'], dur=(0.2,0.6), peak=(0.0,0.15), cen=(0,1500)),
 'land_impact': dict(shapes=['impact','hit'], dur=(0.3,0.9), peak=(0.0,0.15), cen=(0,1500)),
 'brick_place': dict(shapes=['impact','hit'], dur=(0.15,0.5), peak=(0.0,0.15), cen=(0,2500)),
}
PREFER = {
 'flip_whoosh': ['cloth','paper','drawers','doors'],
 'rise_impact': ['ceramics','destruction','dirt-sand','doors'],
 'land_impact': ['destruction','ceramics','dirt-sand','doors'],
 'brick_place': ['ceramics','destruction','dirt-sand','doors'],
}
def closeness(x, lo, hi, width):
    if lo <= x <= hi: return 1.0
    d = lo - x if x < lo else x - hi
    return max(0.0, 1 - d / width)
def score(r, p, event=None):
    d = float(r['duration']); pk = float(r['peak_pos']); c = float(r['centroid_hz'])
    s = 0.0
    s += 1.0 if r['shape'] in p['shapes'] else 0.0
    s += closeness(d, *p['dur'], width=0.5)
    s += closeness(pk, *p['peak'], width=0.3)
    s += closeness(c, *p['cen'], width=2000)
    if event and r['category'] in PREFER[event]:
        s += 0.5 + 0.1 * (len(PREFER[event]) - PREFER[event].index(r['category'])) / len(PREFER[event])
    return round(s, 3)
def reasons(r, p):
    out = []
    out.append('shape ' + ('match' if r['shape'] in p['shapes'] else 'mismatch (%s)' % r['shape']))
    out.append('length %.2fs' % float(r['duration']))
    out.append('peak at %.2f' % float(r['peak_pos']))
    out.append('tone %d Hz' % float(r['centroid_hz']))
    return '; '.join(out)
if __name__ == '__main__':
    csv_path, event = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    p = PROFILE[event]
    rows = list(csv.DictReader(open(csv_path, encoding='utf8')))
    ranked = sorted(rows, key=lambda r: score(r, p, event), reverse=True)[:n]
    for r in ranked:
        print(f"{score(r,p,event):.2f}  {r['path']}  |  {reasons(r,p)}")
