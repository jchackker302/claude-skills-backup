"""
Trento wavy-edge texture overlay generator.

Builds a rectangle silhouette with a smooth, intentional wavy edge (low-
frequency sine sweep) plus fine irregular grain layered on top (so it reads
as a hand-cut organic edge, not a perfect vector curve or a torn-paper rip),
then fills that silhouette with a seamlessly mirror-tiled product texture
and outputs a transparent PNG ready to drop into any design as an overlay.

Usage: adjust the CONFIG block at the bottom and run, or import
build_wavy_rect() / fill_shape_with_texture() directly.

Requires: pillow, numpy (pip install pillow numpy)
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


# ============================================================
# STAGE 1 — SHAPE: smooth wave + fine grain
# ============================================================

def wavy_edge_with_grain(p0, p1, n, amp, n_waves, phase, grain_amp, seed=0):
    """One edge of the shape: a smooth low-frequency wave (the intentional
    design curve — 2 sine harmonics, second much weaker than the first so
    it only modulates rather than fights the primary sweep) PLUS a fine
    high-frequency irregular jitter on top (filtered random noise, not
    another clean sine — this is what reads as "grain"/"life" rather than
    a mathematically perfect curve). Both are eased to zero at the
    endpoints so adjacent edges meet cleanly with no visible kink at the
    corners.

    p0, p1: (x, y) endpoints of this straight edge before perturbation.
    n: number of points to sample along this edge (higher = grain survives
       better; the fine noise layer gets smoothed away if n is too low
       relative to how fast the noise oscillates).
    amp: peak displacement of the big wave, in pixels.
    n_waves: how many full wave cycles fit along this edge's length.
    phase: phase offset for this edge's wave (vary per edge so the 4 sides
       don't look identical/mirrored).
    grain_amp: peak displacement of the fine grain layer, in pixels —
       roughly 20-45% of amp reads as "textured" without overwhelming the
       big wave; much higher starts looking like noise/damage again.
    """
    rng = np.random.RandomState(seed)
    p0, p1 = np.array(p0, float), np.array(p1, float)
    direction = p1 - p0
    length = np.hypot(*direction)
    normal = np.array([-direction[1], direction[0]]) / length

    t = np.linspace(0, 1, n)
    wave = (
        amp * np.sin(2 * np.pi * n_waves * t + phase)
        + amp * 0.28 * np.sin(2 * np.pi * (n_waves * 2.3) * t + phase * 1.7 + rng.uniform(0, 6.28))
    )
    ease = np.sin(np.pi * t) ** 0.6
    wave *= ease

    raw_noise = rng.uniform(-1, 1, n)
    kernel = np.array([0.15, 0.2, 0.3, 0.2, 0.15])  # light smoothing: irregular texture, not single-pixel static
    grain = np.convolve(raw_noise, kernel, mode="same")
    grain = grain / (np.abs(grain).max() + 1e-9) * grain_amp
    grain *= ease

    total_offset = wave + grain
    pts = p0[None, :] + t[:, None] * direction[None, :] + total_offset[:, None] * normal[None, :]
    return pts


def build_wavy_rect(bounds, seed=0, amp=10, n_waves=3.5, grain_amp=4.5, n_per_side=500):
    """bounds: (left, top, right, bottom) of the base rectangle before
    perturbation. Returns a list of (x, y) polygon points ready for
    ImageDraw.polygon(). Defaults (amp=10, grain_amp=4.5) match the
    approved 'lessen 50% wavy + add texture' look from the reference
    session — halve amp again for an even subtler sweep, or raise it back
    toward 20 for a bolder wave."""
    left, top, right, bottom = bounds
    corners = [(left, top), (right, top), (right, bottom), (left, bottom)]
    rng = np.random.RandomState(seed)
    all_pts = []
    for i in range(4):
        p0, p1 = corners[i], corners[(i + 1) % 4]
        phase = rng.uniform(0, 6.28)
        pts = wavy_edge_with_grain(p0, p1, n_per_side, amp, n_waves, phase, grain_amp, seed=seed * 10 + i)
        all_pts.append(pts)
    return [tuple(p) for p in np.vstack(all_pts)]


def render_shape(canvas_size, bounds, bg_rgba, fill_rgba, seed=0, amp=10, n_waves=3.5, grain_amp=4.5, blur=0.8):
    """Draws the shape onto a flat-color canvas. bg_rgba/fill_rgba let you
    reuse the existing 'gray-background, lighter-gray-fill' convention
    (fill tone becomes the alpha mask in stage 2) or any other two colors."""
    img = Image.new("RGBA", canvas_size, bg_rgba)
    draw = ImageDraw.Draw(img)
    poly = build_wavy_rect(bounds, seed=seed, amp=amp, n_waves=n_waves, grain_amp=grain_amp)
    draw.polygon(poly, fill=fill_rgba)
    return img.filter(ImageFilter.GaussianBlur(blur))


# ============================================================
# STAGE 2 — FILL: mirror-tiled texture through the shape as an alpha mask
# ============================================================

def fill_shape_with_texture(shape_img, texture_rgba_img, bg_tone=58.0, fill_tone=196.0, texture_edge_pad_frac=0.06):
    """shape_img: RGBA image from render_shape() (or any two-flat-tone
    shape image) — its grayscale value is normalized between bg_tone and
    fill_tone to become the output alpha (this preserves the shape's own
    anti-aliased edge as a smooth alpha transition instead of a hard cut).
    texture_rgba_img: a texture with real alpha (transparent/background
    outside the product, opaque on it) — its tight bounding box is
    extracted, padded inward ~6% to avoid the product's own bevel/rough
    photographed edge, then MIRROR-tiled (2x2 block: original/flip-h/
    flip-v/flip-both) to cover the canvas. Mirror tiling — not a plain
    repeat — is what removes the visible seam a straight repeat leaves,
    since adjacent tile edges become mirror images of each other and
    match pixel-for-pixel at the border.
    Returns an RGBA PIL Image, same size as shape_img.
    """
    shape_arr = np.array(shape_img.convert("RGBA"))
    gray = shape_arr[:, :, :3].mean(axis=2)
    alpha = np.clip((gray - bg_tone) / (fill_tone - bg_tone), 0, 1)
    alpha_u8 = (alpha * 255).astype(np.uint8)
    H, W = gray.shape

    tex_arr = np.array(texture_rgba_img.convert("RGBA"))
    tex_alpha = tex_arr[:, :, 3]
    ys, xs = np.where(tex_alpha > 200)
    top, bottom, left, right = ys.min(), ys.max(), xs.min(), xs.max()
    pad_y = int((bottom - top) * texture_edge_pad_frac)
    pad_x = int((right - left) * texture_edge_pad_frac)
    tex_crop = texture_rgba_img.crop((left + pad_x, top + pad_y, right - pad_x, bottom - pad_y)).convert("RGB")
    tw, th = tex_crop.size

    flip_h = tex_crop.transpose(Image.FLIP_LEFT_RIGHT)
    flip_v = tex_crop.transpose(Image.FLIP_TOP_BOTTOM)
    flip_hv = tex_crop.transpose(Image.ROTATE_180)
    block = Image.new("RGB", (tw * 2, th * 2))
    block.paste(tex_crop, (0, 0))
    block.paste(flip_h, (tw, 0))
    block.paste(flip_v, (0, th))
    block.paste(flip_hv, (tw, th))
    bw, bh = block.size

    tiles_x = W // bw + 2
    tiles_y = H // bh + 2
    tiled = Image.new("RGB", (bw * tiles_x, bh * tiles_y))
    for iy in range(tiles_y):
        for ix in range(tiles_x):
            tiled.paste(block, (ix * bw, iy * bh))
    tiled = tiled.crop((0, 0, W, H))

    out = np.dstack([np.array(tiled), alpha_u8])
    return Image.fromarray(out, mode="RGBA")


# ============================================================
# ENTRY POINT
# ============================================================

# ============================================================
# STAGE 3 — BATCH: apply the wavy treatment to a folder of existing
# plain rectangular crops, at each file's own full native resolution
# ============================================================

REF_CANVAS = 2000.0  # the canvas size the approved amp/grain_amp values were tuned at
REF_AMP = 10.0
REF_GRAIN = 4.5
REF_MARGIN_FRAC = 0.035


def wavy_from_self(jpg_or_png_path, seed, bg_rgba=(58, 58, 58, 255), fill_rgba=(196, 196, 196, 255),
                    ref_amp=REF_AMP, ref_grain=REF_GRAIN, margin_frac=REF_MARGIN_FRAC):
    """For a crop that is ALREADY pure texture (no background to strip,
    e.g. output from ducon-catalog-texture-pipeline or the BellaR/Trento
    dimension crops) -- builds the wavy shape at that image's own full
    native size (never downscale) and mirror-tiles the SAME crop as its
    own fill texture, so the file becomes its own source with a wavy
    inset border. amp/grain scale proportionally with resolution so the
    edge "reads" the same regardless of the crop's pixel size."""
    tex = Image.open(jpg_or_png_path).convert("RGB")
    w, h = tex.size
    scale = ((w + h) / 2.0) / REF_CANVAS
    amp = ref_amp * scale
    grain_amp = ref_grain * scale
    mx, my = int(w * margin_frac), int(h * margin_frac)
    bounds = (mx, my, w - mx, h - my)

    shape_img = Image.new("RGBA", (w, h), bg_rgba)
    draw = ImageDraw.Draw(shape_img)
    poly = build_wavy_rect(bounds, seed=seed, amp=amp, n_waves=3.5, grain_amp=grain_amp, n_per_side=600)
    draw.polygon(poly, fill=fill_rgba)
    shape_img = shape_img.filter(ImageFilter.GaussianBlur(max(0.8, scale * 0.8)))

    shape_arr = np.array(shape_img)
    gray = shape_arr[:, :, :3].mean(axis=2)
    bg_tone, fill_tone = bg_rgba[0], fill_rgba[0]
    alpha = np.clip((gray - bg_tone) / (fill_tone - bg_tone), 0, 1)
    alpha_u8 = (alpha * 255).astype(np.uint8)

    flip_h = tex.transpose(Image.FLIP_LEFT_RIGHT)
    flip_v = tex.transpose(Image.FLIP_TOP_BOTTOM)
    flip_hv = tex.transpose(Image.ROTATE_180)
    block = Image.new("RGB", (w * 2, h * 2))
    block.paste(tex, (0, 0)); block.paste(flip_h, (w, 0))
    block.paste(flip_v, (0, h)); block.paste(flip_hv, (w, h))
    tiled = block.crop((0, 0, w, h))  # tex size == canvas size, so one block already covers it

    out = np.dstack([np.array(tiled), alpha_u8])
    return Image.fromarray(out, mode="RGBA")


def batch_apply_wavy(src_dir, pattern="*.JPG", seed_base=5000):
    """Runs wavy_from_self() over every matching file in src_dir, saving
    each as '<original_name>_wavy.png' alongside the source (full
    resolution, PNG for lossless alpha). Returns list of output paths.
    After running, separate the plain originals from the new wavy PNGs
    into two subfolders per the standing convention: 'Trento/' for the
    wavy-edge outputs (the actual branded deliverable) and
    'Raw_Crops_NotTrento/' for the plain rectangular sources — see
    SKILL.md "Output separation convention"."""
    import glob, os
    files = sorted(glob.glob(os.path.join(src_dir, pattern)))
    out_paths = []
    for i, path in enumerate(files):
        name = os.path.splitext(os.path.basename(path))[0]
        out_path = os.path.join(src_dir, f"{name}_wavy.png")
        result = wavy_from_self(path, seed=seed_base + i)
        result.save(out_path)
        out_paths.append(out_path)
        print(f"[{i+1}/{len(files)}] {name} -> {os.path.basename(out_path)} size={result.size}")
    return out_paths


if __name__ == "__main__":
    CANVAS = (2000, 2000)
    BOUNDS = (195, 220, 1815, 1795)   # left, top, right, bottom
    BG = (58, 58, 58, 255)
    FILL = (196, 196, 196, 255)
    TEXTURE_PATH = r"C:\Users\MARKETING.USB\Desktop\Trento_NoBG_Textures\Trento-Bella_TRE-036_F_DSC00318.png"
    SHAPE_OUT = r"C:\Users\MARKETING.USB\Desktop\trento_wavy_shape_textured_edge.png"
    OVERLAY_OUT = r"C:\Users\MARKETING.USB\Desktop\Trento_wavy_textured_edge_overlay.png"

    shape_img = render_shape(CANVAS, BOUNDS, BG, FILL, seed=3, amp=10, n_waves=3.5, grain_amp=4.5)
    shape_img.save(SHAPE_OUT)
    print("saved shape:", SHAPE_OUT)

    texture_img = Image.open(TEXTURE_PATH)
    overlay = fill_shape_with_texture(shape_img, texture_img)
    overlay.save(OVERLAY_OUT)
    print("saved overlay:", OVERLAY_OUT)
