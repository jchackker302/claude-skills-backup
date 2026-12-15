"""Compare + identify traced pavers against a spec sheet. usage: identify_types.py outdir ppm 'Typ1=148.7x104.6,Typ2=121.5x100.7,...'
Reads outdir/pavers.svg (px at ppm=1 when traced without scale) or mm svg + --mm. Prints per-type counts, confidence (margin to 2nd best),
flags unmatched types, writes types_sheet.png (contact sheet labelled by type) for eyeball checking."""
import re, sys, os, cv2, numpy as np
d, ppm, spec = sys.argv[1], float(sys.argv[2]), sys.argv[3]
mm = '--mm' in sys.argv
T = {k: tuple(float(v) for v in s.lower().split('x')) for k, s in (x.split('=') for x in spec.split(','))}
svg = open(d + '/pavers.svg').read()
P = [np.array([[float(v) for v in q.split(',')] for q in re.findall(r'[\d.]+,[\d.]+', p)], np.float32) for p in re.findall(r' d="([^"]+)"', svg)]
if not mm: P = [p / ppm for p in P]
rows = []
for i, p in enumerate(P, 1):
    (cx, cy), (w, h), a = cv2.minAreaRect(p); L, W = max(w, h), min(w, h)
    dist = sorted((np.hypot(L - v[0], W - v[1]) if v[0] >= v[1] else np.hypot(L - v[1], W - v[0]), k) for k, v in T.items())
    sol = cv2.contourArea(p) / max(cv2.contourArea(cv2.convexHull(p)), 1e-6)
    rows.append((i, dist[0][1], dist[0][0], dist[1][0] - dist[0][0], L, W, sol))
cnt = {k: sum(1 for r in rows if r[1] == k) for k in T}
print('counts', cnt)
for k in T:
    if cnt[k] == 0: print('NOT PRESENT in this photo: %s (%s mm) -> closest piece is %.1f mm away' % (k, 'x'.join(map(str, T[k])), min(np.hypot(r[4] - max(T[k]), r[5] - min(T[k])) for r in rows)))
low = [r for r in rows if r[3] < 8 or r[2] > 8]
print('LOW CONFIDENCE (margin<8mm or dist>8mm):', [(r[0], r[1], round(r[2], 1), round(r[3], 1)) for r in low])
# contact sheet: each cut-out labelled
cells = []
for r in rows:
    im = cv2.imread('%s/paver_%02d.png' % (d, r[0])); s = 150 / max(im.shape[:2]); im = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    c = np.full((190, 170, 3), 255, np.uint8); c[5:5 + im.shape[0], 5:5 + im.shape[1]] = im
    cv2.putText(c, '%d %s' % (r[0], r[1]), (4, 172), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 200) if r in low else (0, 0, 0), 1)
    cv2.putText(c, '%.0fx%.0f' % (r[4], r[5]), (4, 187), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (90, 90, 90), 1); cells.append(c)
n = 12; rws = [np.hstack(cells[i:i + n] + [np.full((190, 170, 3), 255, np.uint8)] * (n - len(cells[i:i + n]))) for i in range(0, len(cells), n)]
cv2.imwrite(d + '/types_sheet.png', np.vstack(rws)); print('wrote', d + '/types_sheet.png')
