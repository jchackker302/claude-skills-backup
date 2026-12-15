"""Trace real paver outlines from a photo: true top-down, true scale, exact curves.
Usage:
  python trace_pavers_topdown.py photo.jpg out_dir --paper "x1,y1,x2,y2,x3,y3,x4,y4" [--paper-mm 210x297] [--ppm 4]
  python trace_pavers_topdown.py photo.jpg out_dir --ppm 3.2          (photo already top-down, scale known)
Paper corners in photo pixels, order TL,TR,BR,BL (the paper lies flat at paver-top height or the pallet layer).
Outputs: topdown.png, overlay.png, pavers.svg (units = mm), pavers.csv (W x H mm, area), paver_NN.png (cut from the photo).
"""
import sys, os, argparse, csv
import numpy as np, cv2
from scipy import ndimage as ndi
from skimage.segmentation import watershed
from skimage.feature import peak_local_max


def rectify(img, paper, paper_mm, ppm):
    w, h = paper_mm
    src = np.float32(paper).reshape(4, 2)
    dst = np.float32([[0, 0], [w * ppm, 0], [w * ppm, h * ppm], [0, h * ppm]])
    H = cv2.getPerspectiveTransform(src, dst)
    # keep the whole photo: map photo corners, shift into positive space
    ih, iw = img.shape[:2]
    c = cv2.perspectiveTransform(np.float32([[0, 0], [iw, 0], [iw, ih], [0, ih]]).reshape(-1, 1, 2), H).reshape(-1, 2)
    mn = c.min(0); mx = c.max(0)
    size = np.minimum(mx - mn, 6000).astype(int)
    T = np.float32([[1, 0, -mn[0]], [0, 1, -mn[1]], [0, 0, 1]])
    return cv2.warpPerspective(img, T @ H, tuple(size))


def segment(img, min_area_frac=0.002):
    lab = cv2.cvtColor(cv2.GaussianBlur(img, (0, 0), 2), cv2.COLOR_BGR2LAB).astype(np.float32)
    a = lab[..., 1]; l = lab[..., 0]
    feat = np.dstack([a, l * 0.5]).reshape(-1, 2)
    _, lbl, cen = cv2.kmeans(feat, 3, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    paver = int(np.argmax(cen[:, 0]))  # most reddish cluster = paver faces
    m = (lbl.reshape(a.shape) == paver).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    m = ndi.binary_fill_holes(m).astype(np.uint8)
    d = ndi.distance_transform_edt(m)
    pk = peak_local_max(cv2.GaussianBlur(d, (0, 0), 6), min_distance=int(max(img.shape[:2]) * 0.05), labels=m)
    mk = np.zeros(m.shape, int)
    for i, (y, x) in enumerate(pk, 1): mk[y, x] = i
    lab_ws = watershed(-d, mk, mask=m)
    keep = np.zeros_like(lab_ws)
    n = 0
    for i in range(1, lab_ws.max() + 1):
        r = (lab_ws == i).astype(np.uint8)
        k = max(7, int(min(img.shape[:2]) * 0.03)) | 1  # open per paver: cuts thin leaks into cardboard/shadow
        r = cv2.morphologyEx(r, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        cc, st = cv2.connectedComponents(r)
        if cc > 2: r = (st == 1 + np.argmax([(st == j).sum() for j in range(1, cc)])).astype(np.uint8)
        if r.sum() >= min_area_frac * m.size: n += 1; keep[r > 0] = n
    return keep


def refine(img, seg, maha_in=2.8, maha_out=3.2):
    """Pass 2 (fixes colour-cluster leaks into side walls / cardboard):
    learn the real top-face colour from the CORE of every rough piece (Mahalanobis in LAB),
    then GrabCut each piece separately (sure-FG core, sure-BG far away) and cut anything off-colour."""
    H, W = img.shape[:2]
    lab = cv2.cvtColor(cv2.GaussianBlur(img, (0, 0), 1.5), cv2.COLOR_BGR2LAB).astype(np.float32)
    core = np.zeros((H, W), bool)
    for i in range(1, seg.max() + 1):
        d = ndi.distance_transform_edt(seg == i)
        core |= d > max(6, 0.35 * d.max())
    px = lab[core]; mu = px.mean(0); ic = np.linalg.inv(np.cov(px.T) + np.eye(3))
    df = lab.reshape(-1, 3) - mu
    dm = np.sqrt(np.einsum('ij,jk,ik->i', df, ic, df)).reshape(H, W)
    blur = cv2.GaussianBlur(img, (0, 0), 1.2)
    k = max(9, int(min(H, W) * 0.035)) | 1
    res = np.zeros((H, W), np.int32)
    for i in range(1, seg.max() + 1):
        r = (seg == i).astype(np.uint8)
        d = ndi.distance_transform_edt(r)
        near = cv2.dilate(r, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        ys, xs = np.where(near > 0)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1   # work only inside the piece's neighbourhood (fast on big photos)
        sl = (slice(y0, y1), slice(x0, x1))
        gc = np.full((y1 - y0, x1 - x0), cv2.GC_BGD, np.uint8)
        rr, nn, dd, dmm = r[sl], near[sl], d[sl], dm[sl]
        gc[nn > 0] = cv2.GC_PR_BGD
        gc[rr > 0] = cv2.GC_PR_FGD
        gc[(rr > 0) & (dmm > maha_in)] = cv2.GC_PR_BGD
        gc[dd > max(5, 0.5 * d.max())] = cv2.GC_FGD
        cv2.grabCut(blur[sl], gc, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
        mc = (((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)) & (dmm < maha_out)).astype(np.uint8)
        m = np.zeros((H, W), np.uint8); m[sl] = mc
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        m = ndi.binary_fill_holes(m).astype(np.uint8)
        m = (cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.5) > 0.5).astype(np.uint8)  # smooth the boundary, keep the curve
        cc, st = cv2.connectedComponents(m)
        if cc > 2: m = (st == 1 + np.argmax([(st == j).sum() for j in range(1, cc)])).astype(np.uint8)
        res[(m > 0) & (res == 0)] = i
    return res


NO_TRIM = False
CLOSE = 0.0


def trim_to_top_face(m, lab, k_sigma=3.0):
    """Cut the shaded SIDE WALLS off a piece: keep only pixels that match the top face colour
    (side walls are darker / cooler). Face colour = median of the eroded core of the mask."""
    if NO_TRIM: return m.astype(np.uint8)
    d = ndi.distance_transform_edt(m)
    core = d > 0.5 * d.max()
    px = lab[core]; mu = np.median(px, 0)
    sd = np.maximum(1.4826 * np.median(np.abs(px - mu), 0), np.array([2.0, 1.2, 1.2]))
    z = np.abs((lab - mu) / sd)
    keep = (m > 0) & (z[..., 0] < k_sigma * 1.6) & (z[..., 1] < k_sigma * 1.6) & (z[..., 2] < k_sigma * 1.6) & (lab[..., 0] > mu[0] - 6 * sd[0])
    keep = keep.astype(np.uint8)
    r = max(3, int(np.sqrt(m.sum()) * 0.03)) | 1
    keep = cv2.morphologyEx(keep, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)))
    keep = ndi.binary_fill_holes(keep).astype(np.uint8)
    n, st = cv2.connectedComponents(keep)
    if n > 2: keep = (st == 1 + np.argmax([(st == j).sum() for j in range(1, n)])).astype(np.uint8)
    return keep if keep.sum() > 0.5 * m.sum() else m.astype(np.uint8)


def segment_sam(img, area_min=0.006, area_max=0.035, pts=48, colour_max=8, solid_min=0.85, fill_min=0.7):
    """SAM (facebook/sam-vit-base) automatic masks -> one label per paver top face.
    Keeps masks whose area is paver-sized, then greedy non-overlap by SAM's own quality score."""
    from transformers import pipeline
    from PIL import Image
    gen = pipeline('mask-generation', model='facebook/sam-vit-base', device=0 if __import__('torch').cuda.is_available() else -1)
    o = gen(Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), points_per_batch=64, points_per_crop=pts,
            pred_iou_thresh=0.84, stability_score_thresh=0.88, crops_n_layers=0)
    H, W = img.shape[:2]; A = H * W
    cand = [(sc, np.asarray(m, bool)) for m, sc in zip(o['masks'], o['scores'])]
    cand = [(sc, m) for sc, m in cand if area_min * A <= m.sum() <= area_max * A]
    cand.sort(key=lambda t: -float(t[0]))
    res = np.zeros((H, W), np.int32); n = 0
    for sc, m in cand:
        if (res[m] > 0).sum() > 0.2 * m.sum(): continue
        n += 1; res[m & (res == 0)] = n
    # drop non-pavers (cardboard, bags, ground): colour far from the median piece, or not compact
    lab = cv2.cvtColor(cv2.GaussianBlur(img, (0, 0), 1.5), cv2.COLOR_BGR2LAB).astype(np.float32)
    ids = list(range(1, n + 1))
    mean = np.array([lab[res == i].mean(0) for i in ids]); med = np.median(mean, 0)
    mad = np.median(np.abs(mean - med), 0) + 1.0
    out = np.zeros_like(res); k = 0
    for j, i in enumerate(ids):
        m = (res == i).astype(np.uint8)
        c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
        solidity = cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1)
        far = float(np.abs((mean[j] - med) / mad).max())
        (_, _), (rw, rh), _ = cv2.minAreaRect(c)
        fill = cv2.contourArea(c) / max(rw * rh, 1)          # triangles / strips score low, pavers ~0.8+
        if far > colour_max or solidity < solid_min or fill < fill_min:
            M = cv2.moments(c); print('  dropped piece at (%d,%d): colour-dist %.1f, solidity %.2f, fill %.2f' % (M['m10'] / M['m00'], M['m01'] / M['m00'], far, solidity, fill))
            continue
        m = trim_to_top_face(m, lab)
        k += 1; out[m > 0] = k
    print('SAM: %d masks, %d paver-sized, %d non-overlapping, %d kept after colour/shape filter' % (len(o['masks']), len(cand), n, k))
    return out


def refine_sam_crops(big, seg, s, oversize=1.3):
    """Box-prompted SAM on a high-res crop around each coarse piece -> sharp top-face mask at `big` scale.
    seg is the coarse label image; s = big/seg scale."""
    import torch
    from transformers import SamModel, SamProcessor
    from PIL import Image
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'
    model = SamModel.from_pretrained('facebook/sam-vit-base').to(dev).eval(); proc = SamProcessor.from_pretrained('facebook/sam-vit-base')
    H, W = big.shape[:2]
    lab = cv2.cvtColor(cv2.GaussianBlur(big, (0, 0), 2.0), cv2.COLOR_BGR2LAB).astype(np.float32)
    out = np.zeros((H, W), np.int32)
    for i in range(1, seg.max() + 1):
        cm = (seg == i).astype(np.uint8)
        x, y, w, h = cv2.boundingRect(cm); x, y, w, h = [int(v * s) for v in (x, y, w, h)]
        pad = int(0.15 * max(w, h)); x0, y0 = max(x - pad, 0), max(y - pad, 0); x1, y1 = min(x + w + pad, W), min(y + h + pad, H)
        crop = Image.fromarray(cv2.cvtColor(big[y0:y1, x0:x1], cv2.COLOR_BGR2RGB))
        box = [[[x - x0, y - y0, x + w - x0, y + h - y0]]]
        inp = proc(crop, input_boxes=box, return_tensors='pt').to(dev)
        with torch.no_grad(): o = model(**inp, multimask_output=True)
        ms = proc.image_processor.post_process_masks(o.pred_masks.cpu(), inp['original_sizes'].cpu(), inp['reshaped_input_sizes'].cpu())[0][0].numpy()
        coarse = cv2.resize(cm, (W, H), interpolation=cv2.INTER_NEAREST)[y0:y1, x0:x1] > 0
        best = max(range(ms.shape[0]), key=lambda j: (ms[j] & coarse).sum() / max((ms[j] | coarse).sum(), 1))
        m = np.zeros((H, W), np.uint8); m[y0:y1, x0:x1] = ms[best]
        m0 = m.copy(); m = trim_to_top_face(m, lab)
        if CLOSE > 0:   # fill notches where a lighter patch of the face was cut off, but never grow past SAM's own mask
            r = int(np.sqrt(m.sum()) * CLOSE) | 1; ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
            m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, ke) & m0; m = ndi.binary_fill_holes(m).astype(np.uint8)
        cs = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
        if cs:
            c = max(cs, key=cv2.contourArea)
            if cv2.contourArea(c) / max(cv2.contourArea(cv2.convexHull(c)), 1) < 0.95:   # ragged edge: heavier clean-up
                r = int(np.sqrt(m.sum()) * 0.07) | 1; ke = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
                m2 = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_CLOSE, ke), cv2.MORPH_OPEN, ke)
                if m2.sum() > 0.8 * m.sum(): m = m2
        out[(m > 0) & (out == 0)] = i
    ids = [i for i in range(1, seg.max() + 1) if (out == i).any()]
    ar = {i: (out == i).sum() for i in ids}; med = np.median(list(ar.values()))
    for i in ids:                      # a piece far bigger than the rest grew into ground/cardboard: drop it
        cs = cv2.findContours((out == i).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
        (_, _), (rw, rh), _ = cv2.minAreaRect(max(cs, key=cv2.contourArea))
        if ar[i] > oversize * med or max(rw, rh) / max(min(rw, rh), 1) > 3.0:
            print('  dropped oversized/strip piece', i); out[out == i] = 0
    return out


def smooth_contour(c, sigma):
    p = c.reshape(-1, 2).astype(np.float64)
    return np.dstack([ndi.gaussian_filter1d(p[:, 0], sigma, mode='wrap'), ndi.gaussian_filter1d(p[:, 1], sigma, mode='wrap')])[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('photo'); ap.add_argument('out')
    ap.add_argument('--paper'); ap.add_argument('--paper-mm', default='210x297')
    ap.add_argument('--ppm', type=float, default=None, help='full-res pixels per mm (from the paper; default 4 when --paper is used)')
    ap.add_argument('--work', type=int, default=1600, help='max side used for segmentation (outlines are scaled back to full resolution)')
    ap.add_argument('--smooth', type=float, default=2.0, help='contour smoothing sigma in px (curve kept, pixel noise removed)')
    ap.add_argument('--sam', action='store_true', help='use SAM for the segmentation (recommended)')
    ap.add_argument('--crops', type=int, default=3200, help='with --sam: re-run SAM on every paver crop at this max side (sharper edges); 0 = off')
    ap.add_argument('--colour-max', type=float, default=8); ap.add_argument('--solid-min', type=float, default=0.85); ap.add_argument('--fill-min', type=float, default=0.7)
    ap.add_argument('--oversize', type=float, default=1.3, help='drop pieces bigger than this x median area (uniform pavers); use 2.5 for pebbles')
    ap.add_argument('--no-trim', action='store_true', help='skip side-wall colour trim (use for pebbles / uneven face colour)')
    ap.add_argument('--close', type=float, default=0.0, help='after the side-wall trim, close notches with a kernel of this x sqrt(area); 0.12 for pebbles')
    ap.add_argument('--keep-box', help='x0,y0,x1,y1 in FINAL image px: drop pieces whose centre is outside (pallet only)')
    ap.add_argument('--area-min', type=float, default=0.006); ap.add_argument('--area-max', type=float, default=0.035)
    ap.add_argument('--transparent', action='store_true', help='cut pieces on transparent background (default is white)')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    img = cv2.imread(a.photo)
    global NO_TRIM, CLOSE; NO_TRIM = a.no_trim; CLOSE = a.close
    if a.ppm is None:
        a.ppm = 4.0 if a.paper else 1.0
        if not a.paper: print('WARNING: NO SCALE given, sizes below are PIXELS, not mm. Pass --paper or --ppm.')
    if a.paper:
        pw, ph = [float(v) for v in a.paper_mm.lower().split('x')]
        img = rectify(img, [float(v) for v in a.paper.split(',')], (pw, ph), a.ppm)
    if a.paper: cv2.imwrite(os.path.join(a.out, 'topdown.png'), img)
    f = min(1.0, a.work / max(img.shape[:2]))
    small = cv2.resize(img, None, fx=f, fy=f, interpolation=cv2.INTER_AREA) if f < 1 else img
    seg = segment_sam(small, a.area_min, a.area_max, colour_max=a.colour_max, solid_min=a.solid_min, fill_min=a.fill_min) if a.sam else refine(small, segment(small))
    if a.sam and a.crops:
        f2 = min(1.0, a.crops / max(img.shape[:2]))
        big = cv2.resize(img, None, fx=f2, fy=f2, interpolation=cv2.INTER_AREA) if f2 < 1 else img
        seg = refine_sam_crops(big, seg, f2 / f, a.oversize); small = big; f = f2
    if a.keep_box:
        bx0, by0, bx1, by1 = [float(v) for v in a.keep_box.split(',')]
        for i in range(1, seg.max() + 1):
            ys, xs = np.nonzero(seg == i)
            if len(xs) and not (bx0 <= xs.mean() * (img.shape[1] / small.shape[1]) <= bx1 and by0 <= ys.mean() * (img.shape[0] / small.shape[0]) <= by1): seg[seg == i] = 0
    ov = small.copy(); rows = []; paths = []
    for i in range(1, seg.max() + 1):
        m = (seg == i).astype(np.uint8)
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        if not cs: continue
        c = max(cs, key=cv2.contourArea)
        ps = smooth_contour(c, a.smooth)
        cv2.polylines(ov, [ps.astype(np.int32).reshape(-1, 1, 2)], True, (0, 255, 255), 2)
        p = ps / f                                    # back to full-resolution pixels
        (cx, cy), (rw, rh), ang = cv2.minAreaRect(p.astype(np.float32))
        area = cv2.contourArea(p.astype(np.float32)) / a.ppm ** 2
        bx, by, bw, bh = cv2.boundingRect(c)
        partial = int(bx <= 1 or by <= 1 or bx + bw >= small.shape[1] - 1 or by + bh >= small.shape[0] - 1)  # touches photo edge = cut off, size not trustworthy
        rows.append([i, round(max(rw, rh) / a.ppm, 1), round(min(rw, rh) / a.ppm, 1), round(area, 1), partial])
        paths.append('M' + ' L'.join('%.2f,%.2f' % (x / a.ppm, y / a.ppm) for x, y in p) + ' Z')
        x, y, w, h = cv2.boundingRect(p.astype(np.int32).reshape(-1, 1, 2))
        x = max(x, 0); y = max(y, 0)
        pc = (p - [x, y]).astype(np.int32).reshape(-1, 1, 2)
        crop = img[y:y + h, x:x + w]
        alpha = cv2.drawContours(np.zeros(crop.shape[:2], np.uint8), [pc], -1, 255, -1)
        if a.transparent: cut = np.dstack([crop, alpha])
        else:  # default background = WHITE (Jayson 2026-11-16)
            k = (alpha[..., None] / 255.0)
            cut = (crop * k + 255 * (1 - k)).astype(np.uint8)
        cv2.imwrite(os.path.join(a.out, 'paver_%02d.png' % i), cut)
    H, W = img.shape[:2]
    with open(os.path.join(a.out, 'pavers.svg'), 'w') as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" width="%.1fmm" height="%.1fmm" viewBox="0 0 %.2f %.2f">\n<rect width="100%%" height="100%%" fill="#fff"/>\n' % (W / a.ppm, H / a.ppm, W / a.ppm, H / a.ppm))
        for d in paths: f.write('<path d="%s" fill="none" stroke="#000" stroke-width="0.3"/>\n' % d)
        f.write('</svg>\n')
    with open(os.path.join(a.out, 'pavers.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['id', 'length_mm', 'width_mm', 'area_mm2', 'partial']); w.writerows(rows)
    cv2.imwrite(os.path.join(a.out, 'overlay.png'), ov)
    print(len(rows), 'pavers traced; scale %.3f px/mm' % a.ppm)
    for r in rows: print(r)


if __name__ == '__main__':
    main()
