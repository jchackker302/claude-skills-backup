"""SAIF chat tutorial, 30 s, 1920x1080: dark phone LEFT, step text RIGHT.
Run: python _build_tutorial.py <yard.jpg> <design.jpg> <avatar.png> <out_silent.mp4>
"""
import sys, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont

YARD, DESIGN, AVATAR, OUT = sys.argv[1:5]
W, H, FPS, DUR = 1920, 1080, 30, 30
S = 2
SW, SH = 446, 956                      # phone screen, units
FD = 'C:/Windows/Fonts/'
ORANGE = (232, 115, 26); CHAR = (43, 43, 43); GREY = (110, 106, 100); BG = (244, 239, 232)

def F(sz, b=False): return ImageFont.truetype(FD + ('segoeuib.ttf' if b else 'segoeui.ttf'), int(sz * S))
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(p): p = clamp(p); return 1 - (1 - p) ** 3
def spring(p, damp=6.5, freq=12.0):
    """damped elastic ease-out: 0 -> 1 with overshoot, p in seconds"""
    if p <= 0: return 0.0
    return 1 - math.exp(-damp * p) * math.cos(freq * p)

yard = Image.open(YARD).convert('RGB'); design = Image.open(DESIGN).convert('RGB')
avatar = Image.open(AVATAR).convert('RGBA')

# ---------- dark WhatsApp-style palette ----------
C_BG = (11, 20, 26); C_HEAD = (31, 44, 52); C_IN = (32, 44, 51); C_OUT = (0, 92, 75)
C_TXT = (233, 237, 239); C_SUB = (134, 150, 160); C_GREEN = (0, 168, 132); C_TICK = (83, 189, 235)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ''
    d = ImageDraw.Draw(Image.new('RGB', (4, 4)))
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw * S: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def rr_img(img, w, h, r):
    img = img.resize((int(w * S), int(h * S)), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, img.size[0] - 1, img.size[1] - 1], radius=r * S, fill=255)
    img.putalpha(m); return img

def ticks(d, x, y, col):  # x,y = right/bottom anchor, units
    for off in (0, 5):
        p = [((x - 11 + off) * S, (y - 5) * S), ((x - 8 + off) * S, (y - 2) * S), ((x - 3 + off) * S, (y - 9) * S)]
        d.line(p, fill=col, width=int(1.6 * S))

def bubble(side, text=None, img=None, buttons=None, maxw=290):
    col = C_OUT if side == 'out' else C_IN
    if img is not None:
        w = 300; h = int(w * img.size[1] / img.size[0]); pad = 4
        surf = Image.new('RGBA', (int((w + 2 * pad) * S), int((h + 2 * pad) * S)), (0, 0, 0, 0))
        d = ImageDraw.Draw(surf)
        d.rounded_rectangle([0, 0, surf.size[0] - 1, surf.size[1] - 1], radius=12 * S, fill=col)
        surf.alpha_composite(rr_img(img, w, h, 9), (pad * S, pad * S))
        d.rounded_rectangle([(w + pad - 52) * S, (h + pad - 20) * S, (w + pad - 6) * S, (h + pad - 5) * S], radius=7 * S, fill=(0, 0, 0, 120))
        d.text(((w + pad - 48) * S, (h + pad - 19) * S), '9:41', font=F(11), fill=(240, 240, 240))
        if side == 'out': ticks(d, w + pad - 8, h + pad - 6, (170, 220, 245))
        return surf, {}
    font = F(16); lines = wrap(text, font, maxw - 22)
    d0 = ImageDraw.Draw(Image.new('RGB', (4, 4)))
    tw = max(d0.textlength(l, font=font) for l in lines) / S
    w = max(tw + 22, 70); h = len(lines) * 22 + 12 + 18
    bh = int(h * S)
    extra = 0
    if buttons: extra = 8 + len(buttons) * 44
    surf = Image.new('RGBA', (int(w * S), bh + int(extra * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(surf)
    d.rounded_rectangle([0, 0, surf.size[0] - 1, bh - 1], radius=12 * S, fill=col)
    for i, l in enumerate(lines): d.text((11 * S, (7 + i * 22) * S), l, font=font, fill=C_TXT)
    d.text(((w - 38) * S, (h - 19) * S), '9:41', font=F(11), fill=C_SUB if side == 'in' else (150, 190, 180))
    if side == 'out': ticks(d, w - 6, h - 5, C_TICK)
    info = {}
    if buttons:
        # buttons span the bubble width: widen surface background for them
        for i, b in enumerate(buttons):
            y0 = h + 8 + i * 44
            d.rounded_rectangle([0, y0 * S, (w - 1) * S, (y0 + 38) * S], radius=19 * S, fill=C_IN)
            fb = F(15, True); bw = d.textlength(b, font=fb) / S
            d.text(((w - bw) / 2 * S, (y0 + 8) * S), b, font=fb, fill=C_GREEN)
            info[i] = ((w / 2), y0 + 19)
    return surf, info

# ---------- message script (appear time, side, content) ----------
RAW = [
    (0.3,  'in',  dict(text="Hi! Send me a photo of your outdoor space and I'll design it for you.")),
    (3.0,  'out', dict(img=yard)),
    (10.8, 'out', dict(text="Pergola, seating, outdoor kitchen, fountain")),
    (13.0, 'in',  dict(text="Here's the direction I'd take for your space.")),
    (13.6, 'in',  dict(img=design)),
    (21.0, 'in',  dict(text="How do you feel about this design?", buttons=["I like it", "Needs changes"])),
    (24.0, 'out', dict(text="I like it")),
    (25.2, 'in',  dict(text="Visit our showroom to choose your materials, and our team will guide you from there.")),
]
MSGS = []
for t, side, kw in RAW:
    surf, info = bubble(side, **kw)
    MSGS.append(dict(t=t, side=side, surf=surf, info=info, h=surf.size[1] / S + 6))
TYPING = (11.1, 13.0)
SEND_T = [3.0, 10.8]

# ---------- phone drawing ----------
HEAD_H, STAT_H, COMP_H = 76, 40, 76
CHAT_TOP = STAT_H + HEAD_H
CHAT_H = SH - CHAT_TOP - COMP_H
av = avatar.resize((44 * S, 44 * S), Image.LANCZOS)
am = Image.new('L', av.size, 0); ImageDraw.Draw(am).ellipse([0, 0, av.size[0] - 1, av.size[1] - 1], fill=255)
av.putalpha(am)

def ripple(d, x, y, t0, t):
    p = (t - t0) / 0.55
    if 0 <= p <= 1:
        r = (10 + 30 * ease(p)) * S; a = int(150 * (1 - p))
        d.ellipse([(x * S - r), (y * S - r), (x * S + r), (y * S + r)], outline=(255, 255, 255, a), width=3 * S)
        r2 = 8 * S * (1 - p * 0.5); d.ellipse([(x * S - r2), (y * S - r2), (x * S + r2), (y * S + r2)], fill=(255, 255, 255, int(110 * (1 - p))))

IDEA = MSGS[2]['surf']  # placeholder (unused)
IDEA_TEXT = "Pergola, seating, outdoor kitchen, fountain"
KEYS = [0.0, 0.107, 0.285, 0.448, 0.544, 0.639, 0.748, 0.842, 0.979, 1.183, 1.387, 1.646, 1.834, 2.147, 2.229, 2.325, 2.46, 2.651, 2.773, 2.882, 3.017, 3.236, 3.427, 3.521, 3.63, 3.765, 3.931, 4.106, 4.269, 4.46, 4.569, 4.651, 4.76, 4.936, 5.086, 5.261, 5.439, 5.561, 5.671, 5.765, 5.915, 6.037, 6.2]   # seconds after 4.3 s: real keystroke times of the iPhone typing recording

def phone_frame(t):
    scr = Image.new('RGBA', (SW * S, SH * S), C_BG + (255,))
    d = ImageDraw.Draw(scr, 'RGBA')
    typing_now = TYPING[0] <= t < TYPING[1]
    # --- chat layer
    chat = Image.new('RGBA', (SW * S, CHAT_H * S), C_BG + (255,))
    items = [m for m in MSGS if m['t'] <= t]
    if typing_now: items.append(dict(t=TYPING[0], side='in', typing=True, h=40))
    items.sort(key=lambda m: m['t'])
    pos = {}
    if items:
        last = items[-1]; pt = t - last['t']
        sp = spring(pt, 7.5, 13.0); p = clamp(pt / 0.12)
        shift = (1 - sp) * last['h']
        y = CHAT_H - 8 + shift
        for m in reversed(items):
            y -= m['h']; m['y'] = y
            if m is last: m['alpha'] = p
            else: m['alpha'] = 1.0
        for m in items:
            if m['y'] > CHAT_H or m['y'] + m['h'] < -20: continue
            if m.get('typing'):
                s = Image.new('RGBA', (66 * S, 34 * S), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
                sd.rounded_rectangle([0, 0, 66 * S - 1, 34 * S - 1], radius=12 * S, fill=C_IN)
                for i in range(3):
                    a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin((t * 4.5) - i * 0.9))
                    c = int(134 * a + 40 * (1 - a)); r = 4 * S
                    cx, cy = (18 + i * 15) * S, 17 * S
                    sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(c, c + 8, c + 14))
                x = 10; sx = x * S
            else:
                s = m['surf']; w = s.size[0] / S
                x = SW - 10 - w if m['side'] == 'out' else 10; sx = x * S
            sy = m['y'] * S
            if m is last:
                sc = max(0.3, 0.78 + 0.22 * sp)
                if abs(sc - 1) > 0.002:
                    ow, oh = s.size
                    s = s.resize((max(1, int(ow * sc)), max(1, int(oh * sc))), Image.LANCZOS)
                    if m['side'] == 'out': sx += ow - s.size[0]
                    sy += oh - s.size[1]
            if m['alpha'] < 1:
                s = s.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * m['alpha'])))
            chat.alpha_composite(s, (int(sx), int(sy)))
            m['x'] = x
            pos[id(m)] = m
    scr.alpha_composite(chat, (0, CHAT_TOP * S))
    d = ImageDraw.Draw(scr, 'RGBA')
    # --- viewer overlay: elastic tour of the design's details (pergola+fire pit -> water feature -> outdoor kitchen)
    VT0, VT1 = 16.5, 21.0
    if VT0 <= t <= VT1:
        va = clamp((t - VT0) / 0.25) * (1 - clamp((t - (VT1 - 0.4)) / 0.4))
        cur = [1.05, 0.5, 0.5]; prev = [1.05, 0.5, 0.5]
        for tm, tgt in [(16.55, (2.3, 0.47, 0.36)), (17.95, (2.7, 0.62, 0.45)), (19.35, (2.7, 0.85, 0.40)), (20.45, (1.05, 0.5, 0.5))]:
            k = spring(t - tm, 6.0, 11.0)
            for j in range(3): cur[j] += (tgt[j] - prev[j]) * k
            prev = list(tgt)
        z, fx, fy = max(1.0, cur[0]), cur[1], cur[2]
        ov = Image.new('RGBA', (SW * S, CHAT_H * S), (0, 0, 0, 255)); od2 = ImageDraw.Draw(ov)
        wh = 400; wy = (CHAT_H - wh) // 2 - 24
        iw = SW * z; ih = iw * design.size[1] / design.size[0]
        im = design.resize((int(iw * S), int(ih * S)), Image.LANCZOS)
        ww, whp = SW * S, wh * S
        left = fx * im.size[0] - ww / 2; top = fy * im.size[1] - whp / 2
        left = max(0, min(im.size[0] - ww, left)) if im.size[0] > ww else (im.size[0] - ww) / 2
        top = max(0, min(im.size[1] - whp, top)) if im.size[1] > whp else (im.size[1] - whp) / 2
        win = Image.new('RGB', (ww, whp), (0, 0, 0)); win.paste(im, (int(-left), int(-top)))
        ov.paste(win, (0, wy * S))
        od2.rectangle([0, wy * S - 3, ww, wy * S], fill=ORANGE); od2.rectangle([0, (wy + wh) * S, ww, (wy + wh) * S + 3], fill=ORANGE)
        lab = None
        for t0_, t1_, txt_ in [(16.55, 17.95, 'Pergola and fire pit lounge'), (17.95, 19.35, 'Water feature'), (19.35, 20.45, 'Outdoor kitchen')]:
            if t0_ <= t < t1_: lab = (txt_, t - t0_)
        if lab:
            fl = F(17, True); tw = od2.textlength(lab[0], font=fl) / S
            pw = tw + 36; sk = spring(lab[1], 5.5, 13.0); sc = max(0.2, 0.5 + 0.5 * sk)
            chip = Image.new('RGBA', (int(pw * S), 40 * S), (0, 0, 0, 0)); cd2 = ImageDraw.Draw(chip)
            cd2.rounded_rectangle([0, 0, chip.size[0] - 1, chip.size[1] - 1], radius=20 * S, fill=(232, 115, 26, 255))
            cd2.text((18 * S, 7 * S), lab[0], font=fl, fill=(255, 255, 255))
            chip = chip.resize((max(1, int(chip.size[0] * sc)), max(1, int(chip.size[1] * sc))), Image.LANCZOS)
            ov.alpha_composite(chip, (int((SW * S - chip.size[0]) / 2), int((wy + wh + 22) * S)))
        od2.line([18 * S, 12 * S, 34 * S, 28 * S], fill=(255, 255, 255), width=3 * S); od2.line([34 * S, 12 * S, 18 * S, 28 * S], fill=(255, 255, 255), width=3 * S)
        ov.putalpha(int(255 * va))
        scr.alpha_composite(ov, (0, CHAT_TOP * S))
        d = ImageDraw.Draw(scr, 'RGBA')
    # --- composer
    cy0 = SH - COMP_H
    d.rectangle([0, cy0 * S, SW * S, SH * S], fill=C_BG)
    # staged photo card
    if 1.6 <= t < 3.0:
        a = clamp((t - 1.6) / 0.15); sk = spring(t - 1.6, 7.0, 13.0)
        card =Image.new('RGBA', (180 * S, 150 * S), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([0, 0, 180 * S - 1, 150 * S - 1], radius=14 * S, fill=C_HEAD)
        card.alpha_composite(rr_img(yard, 164, 94, 9), (8 * S, 8 * S))
        cd.text((12 * S, 112 * S), 'Photo ready to send', font=F(13, True), fill=C_TXT)
        cd.text((12 * S, 130 * S - 2), 'Your yard', font=F(11), fill=C_SUB)
        card.putalpha(card.getchannel('A').point(lambda v: int(v * a)))
        scr.alpha_composite(card, (12 * S, int((cy0 - 160 + (1 - sk) * 40) * S)))
        d = ImageDraw.Draw(scr, 'RGBA')
    d.rounded_rectangle([10 * S, (cy0 + 12) * S, (SW - 66) * S, (cy0 + 56) * S], radius=22 * S, fill=C_HEAD)
    # attach "+" icon
    px, py = 34, cy0 + 34
    d.line([(px - 8) * S, py * S, (px + 8) * S, py * S], fill=C_SUB, width=2 * S); d.line([px * S, (py - 8) * S, px * S, (py + 8) * S], fill=C_SUB, width=2 * S)
    if 4.3 <= t < 10.8:
        n = sum(1 for k in KEYS if 4.3 + k <= t); txt = IDEA_TEXT[:n]
        f = F(15)
        while ImageDraw.Draw(scr).textlength(txt, font=f) > (SW - 66 - 56) * S and len(txt) > 1: txt = txt[1:]
        cur = '|' if int(t * 3) % 2 == 0 else ''
        d.text((56 * S, (cy0 + 22) * S), txt + cur, font=f, fill=C_TXT)
    else:
        d.text((56 * S, (cy0 + 22) * S), 'Message', font=F(15), fill=C_SUB)
    d.ellipse([(SW - 56) * S, (cy0 + 12) * S, (SW - 12) * S, (cy0 + 56) * S], fill=C_GREEN)
    sx, sy = SW - 34, cy0 + 34
    d.polygon([((sx - 7) * S, (sy - 8) * S), ((sx + 9) * S, sy * S), ((sx - 7) * S, (sy + 8) * S), ((sx - 4) * S, sy * S)], fill=(255, 255, 255))
    # --- header + status bar
    d.rectangle([0, 0, SW * S, CHAT_TOP * S], fill=C_HEAD)
    d.text((22 * S, 10 * S), '9:41', font=F(14, True), fill=C_TXT)
    d.rounded_rectangle([(SW - 44) * S, 14 * S, (SW - 20) * S, 26 * S], radius=3 * S, outline=C_TXT, width=S); d.rectangle([(SW - 42) * S, 16 * S, (SW - 28) * S, 24 * S], fill=C_TXT)
    d.line([(SW - 70) * S, 24 * S, (SW - 70) * S, 18 * S], fill=C_TXT, width=3 * S); d.line([(SW - 63) * S, 24 * S, (SW - 63) * S, 14 * S], fill=C_TXT, width=3 * S)
    d.line([20 * S, (STAT_H + 38) * S, 12 * S, (STAT_H + 38) * S], fill=C_TXT, width=1)
    d.line([(24) * S, (STAT_H + 26) * S, (16) * S, (STAT_H + 38) * S, ], fill=C_TXT, width=2 * S)
    d.line([(16) * S, (STAT_H + 38) * S, (24) * S, (STAT_H + 50) * S], fill=C_TXT, width=2 * S)
    scr.alpha_composite(av, (40 * S, (STAT_H + 16) * S))
    d = ImageDraw.Draw(scr, 'RGBA')
    d.text((96 * S, (STAT_H + 12) * S), 'Ducon SAIF', font=F(18, True), fill=C_TXT)
    d.text((96 * S, (STAT_H + 38) * S), 'typing…' if typing_now else 'online', font=F(13), fill=C_GREEN if typing_now else C_SUB)
    # --- tap ripples
    comp_c = cy0 + 34
    taps = [(1.2, 34, comp_c), (2.9, SW - 34, comp_c), (10.75, SW - 34, comp_c)]
    for m in items:
        if m.get('info') and m['t'] <= t and 23.5 <= t:
            bx, by = m['info'][0]; taps.append((23.5, m['x'] + bx, CHAT_TOP + m['y'] + by))
    for m in items:
        if m['surf'] is MSGS[4]['surf'] if 'surf' in m else False:
            taps.append((16.4, m['x'] + 150, CHAT_TOP + m['y'] + 85))
    # tap = soft orange translucent disc that grows and fades out over ~1 s (no ring)
    ov = Image.new('RGBA', scr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (t0, x, y) in taps:
        p = (t - t0) / 1.0
        if 0 <= p <= 1:
            r = (6 + 36 * ease(p)) * S
            a = int(165 * clamp(p / 0.08) * (1 - p) ** 1.4)
            od.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=(232, 115, 26, a))
    scr.alpha_composite(ov)
    if os.environ.get('MODE') == 'screens':
        return scr
    # screen corners
    out = Image.new('RGBA', scr.size, (0, 0, 0, 0)); mk = Image.new('L', scr.size, 0)
    ImageDraw.Draw(mk).rounded_rectangle([0, 0, scr.size[0] - 1, scr.size[1] - 1], radius=40 * S, fill=255)
    out.paste(scr, (0, 0), mk)
    return out

# ---------- phone body (static) ----------
PH_W, PH_H = SW + 24, SH + 24
PX, PY = 215, (H - PH_H) // 2
def phone_body():
    s = Image.new('RGBA', ((PH_W + 80) * S, (PH_H + 80) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle([40 * S, 56 * S, (40 + PH_W) * S, (56 + PH_H) * S], radius=58 * S, fill=(0, 0, 0, 70))
    from PIL import ImageFilter
    s = s.filter(ImageFilter.GaussianBlur(14 * S)); d = ImageDraw.Draw(s)
    d.rounded_rectangle([40 * S, 40 * S, (40 + PH_W) * S, (40 + PH_H) * S], radius=54 * S, fill=(24, 24, 26), outline=(70, 70, 74), width=2 * S)
    return s

# ---------- right panel states (static, supersampled, crossfaded) ----------
RX = 880; RW = W - RX;
STEPS = [("Share a photo of your space", "Open WhatsApp and send SAIF a photo of your yard or patio."),
         ("Tell SAIF your ideas", "Say what you imagine: pergola, seating, kitchen, fountain."),
         ("Get your design", "SAIF replies with a design of your own space."),
         ("Visit our showroom", "Happy with it? Visit a Ducon showroom to choose your materials.")]
ROWY = [330, 475, 620, 765]
def Fr(sz, b=False): return ImageFont.truetype(FD + ('segoeuib.ttf' if b else 'segoeui.ttf'), int(sz * 2))

def right_state(active):
    s = Image.new('RGBA', (RW * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    X = 20 * 2
    if active is None:
        d.text((X, 250 * 2), 'START YOUR DESIGN', font=Fr(30, True), fill=ORANGE)
        d.text((X, 305 * 2), 'Chat with SAIF', font=Fr(92, True), fill=CHAR)
        d.text((X, 430 * 2), 'on WhatsApp', font=Fr(92, True), fill=CHAR)
        d.rounded_rectangle([X, 585 * 2, (X + 640 * 2) // 1, 700 * 2], radius=58 * 2, fill=ORANGE)
        d.text((X + 44 * 2, 598 * 2), '056 544 2461', font=Fr(76, True), fill=(255, 255, 255))
        d.text((X, 745 * 2), 'Free to try  ·  Arabic and English', font=Fr(34), fill=GREY)
    else:
        d.text((X, 120 * 2), 'DUCON SAIF  ·  HOW IT WORKS', font=Fr(26, True), fill=ORANGE)
        d.text((X, 160 * 2), 'Design your outdoor', font=Fr(58, True), fill=CHAR)
        d.text((X, 228 * 2), 'space on WhatsApp', font=Fr(58, True), fill=CHAR)
        for i, (ttl, cap) in enumerate(STEPS):
            y = ROWY[i] * 2; on = (i == active); done = i < active
            col = ORANGE if on else ((150, 146, 140) if not done else (120, 116, 110))
            d.ellipse([X, y, X + 68 * 2, y + 68 * 2], fill=ORANGE if on else None, outline=ORANGE if (on or done) else (190, 184, 176), width=3 * 2)
            n = str(i + 1) if not done else '✓'
            fn = Fr(34, True); tw = d.textlength(n, font=fn)
            d.text((X + 34 * 2 - tw / 2, y + 12 * 2), n, font=fn, fill=(255, 255, 255) if on else (ORANGE if done else (170, 164, 156)))
            d.text((X + 96 * 2, y + 2 * 2), ttl, font=Fr(42 if on else 36, True), fill=CHAR if on else (150, 146, 140))
            if on: d.text((X + 96 * 2, y + 58 * 2), cap, font=Fr(27), fill=GREY)
        d.text((X, 960 * 2), 'WhatsApp  056 544 2461', font=Fr(30, True), fill=GREY)
    return s.resize((RW, H), Image.LANCZOS)

R_STATES = {k: right_state(k) for k in (0, 1, 2, 3, None)}
def state_at(t):
    seq = [(0.0, 0), (4.2, 1), (10.8, 2), (21.0, 3), (26.0, None)]
    cur = seq[0][1]; prev = None; ts = 0
    for tt, k in seq:
        if t >= tt: prev, cur, ts = cur if tt > 0 else None, k, tt
    a = clamp((t - ts) / 0.45)
    return cur, (prev if a < 1 else None), a

chip = Image.new('RGBA', (RW * 2, 120), (0, 0, 0, 0))
def make_chip():
    s = Image.new('RGBA', (460 * 2, 70 * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.rounded_rectangle([0, 0, 460 * 2 - 1, 70 * 2 - 1], radius=35 * 2, fill=(255, 236, 218), outline=ORANGE, width=3)
    d.text((28 * 2, 12 * 2), 'A few moments later…', font=Fr(34, True), fill=ORANGE)
    return s.resize((460, 70), Image.LANCZOS)
CHIP = make_chip()

body = phone_body().resize((PH_W + 80, PH_H + 80), Image.LANCZOS)

def frame(t):
    im = Image.new('RGB', (W, H), BG);
    # soft left backdrop
    ImageDraw.Draw(im).rectangle([0, 0, 840, H], fill=(236, 229, 220))
    base = im.convert('RGBA')
    base.alpha_composite(body, (PX - 40, PY - 40))
    ph = phone_frame(t).resize((SW, SH), Image.LANCZOS)
    base.alpha_composite(ph, (PX + 12, PY + 12))
    cur, prev, a = state_at(t)
    if prev is not None:
        base.alpha_composite(R_STATES[prev].point(lambda v: v) if False else R_STATES[prev], (RX, 0)) if False else None
        pl = R_STATES[prev].copy(); pl.putalpha(pl.getchannel('A').point(lambda v: int(v * (1 - a)))); base.alpha_composite(pl, (RX, 0))
        cl = R_STATES[cur].copy(); cl.putalpha(cl.getchannel('A').point(lambda v: int(v * a))); base.alpha_composite(cl, (RX, 0))
    else:
        base.alpha_composite(R_STATES[cur], (RX, 0))
    if 10.3 <= t < 13.2:
        ca = ease((t - 10.3) / 0.3) if t < 12.8 else 1 - clamp((t - 12.8) / 0.4)
        c = CHIP.copy(); c.putalpha(c.getchannel('A').point(lambda v: int(v * ca)))
        base.alpha_composite(c, (RX + 20, ROWY[2] + 110))
    d = ImageDraw.Draw(base)
    d.rectangle([RX + 20, H - 36, RX + 20 + int((RW - 60) * t / DUR), H - 32], fill=ORANGE)
    d.rectangle([RX + 20 + int((RW - 60) * t / DUR), H - 36, RX + RW - 40, H - 32], fill=(214, 207, 198))
    d.rectangle([RX + 20, H - 36, RX + 20 + int((RW - 60) * t / DUR), H - 32], fill=ORANGE)
    return base.convert('RGB')

if __name__ == '__main__':
    if os.environ.get('MODE') == 'screens':
        os.makedirs(OUT, exist_ok=True)
        only = os.environ.get('FRAMES')
        idx = [int(x) for x in only.split(',')] if only else range(FPS * DUR)
        for i in idx:
            phone_frame(i / FPS).convert('RGB').save(os.path.join(OUT, f'f_{i:04d}.jpg'), quality=93)
        sys.exit()
    if os.environ.get('PREVIEW'):
        for tt in [float(x) for x in os.environ['PREVIEW'].split(',')]:
            frame(tt).save(os.path.join(os.path.dirname(OUT), f'prev_{tt}.png'))
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for i in range(FPS * DUR):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
