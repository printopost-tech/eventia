"""Divine Oasis v2 - 'Cinematic Countdown': letterbox, film grade + grain, light leaks, minimal type, 3-2-1 into 2027."""
import sys, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = sys.argv[1]; OUT = sys.argv[2]; PREV = sys.argv[3:]
O = S + '/oasis'; SEG = O + '/seg_real'
W, H, FPS = 1080, 1920, 30
VY, VH = 0, 1920            # full-screen video
CY0, CH0 = 285, 1350        # caption layout box
TOTAL = 50.4
def font(n, s): return ImageFont.truetype(S + '/fonts/' + n, s)
GOLD = (236, 200, 130); CREAM = (255, 246, 230); WHITE = (255, 255, 255)
rng = np.random.default_rng(11)

PORT = {'BUFFET', 'IMG_COTTAGES', 'IMG_ROOM', 'POOL_NEW', 'VID20250719211231', 'VID20250719211656',
        'dji_fly_20260505_213416', 'dji_fly_20260505_214014', 'dji_fly_20260505_173434'}
# (start, end, seg, ss, pos(a,b), kind, caption)
SC = [
    (0.0, 4.2, 'dji_fly_20260505_213416', 0, (.5, .5), 'intro', None),
    (4.2, 8.4, 'C0171', 0, (.40, .55), 'title', None),
    (8.4, 10.8, 'IMG_COTTAGES', 0, (.4, .6), 'lt', ('your winter hideaway', 'cozy cottage stays')),
    (10.8, 13.2, 'IMG_ROOM', 0, (.5, .5), 'lt', ('rest in comfort', 'warm, elegant rooms')),
    (13.2, 15.0, 'C0163', 2, (.5, .5), 'chapter', ('31.12', 'the party night')),
    (15.0, 18.0, 'POOL_NEW', 0, (.5, .5), 'lt', ('31.12', 'pool party')),
    (18.0, 21.0, 'C0236', 0, (.40, .52), 'lt_top', ('31.12', 'live band & dj')),
    (21.0, 23.4, 'C0252', 1.3, (.40, .44), 'none', None),
    (23.4, 26.4, 'BUFFET', 0, (.5, .5), 'food', None),
    (26.4, 28.2, 'VID20250719211231', 0, (.5, .5), 'food', None),
    (28.2, 30.6, 'C0165', 8.0, (.60, .70), 'lt', ('31.12', 'cake cutting & fireworks')),
    (30.6, 31.8, 'C0171', 4.0, (.5, .5), 'cd', 'music'),
    (31.8, 33.0, 'dji_fly_20260505_214014', 1.0, (.5, .5), 'cd', 'lights'),
    (33.0, 34.2, 'C0163', 4.0, (.5, .5), 'cd', 'celebration'),
    (34.2, 37.8, 'dji_fly_20260505_213416', 4.0, (.5, .5), 'celeb', None),
    (37.8, 39.6, 'C0133', 0.5, (.5, .5), 'chapter', ('01.01', 'a day of culture')),
    (39.6, 42.0, 'C0083', 0, (.30, .46), 'lt', ('01.01', 'tribal dance')),
    (42.0, 44.4, 'C0133', 2.0, (.40, .50), 'lt', ('01.01', 'chhau performance')),
    (44.4, TOTAL, 'C0171', 1.0, (.45, .5), 'cta', None),
]
CUTS = [s[0] for s in SC[1:]]

class Reader:
    def __init__(self, s):
        st, en, seg, ss, (p0, p1), kind, _ = s; D = en - st + 0.3
        if seg in PORT:
            vf = f"fps={FPS},scale={W}:-2:flags=lanczos,crop={W}:{VH}:0:'(ih-{VH})*({p0}+({p1}-{p0})*t/{D})'"
        else:
            vf = f"fps={FPS},scale=-2:{VH}:flags=lanczos,crop={W}:{VH}:'(iw-{W})*({p0}+({p1}-{p0})*t/{D})':0"
        # film grade: teal shadows / warm highlights, gentle contrast, slight fade
        vf += ",colorbalance=rs=-0.06:gs=-0.01:bs=0.07:rh=0.07:gh=0.02:bh=-0.06,eq=contrast=1.08:saturation=0.92:gamma=0.97,unsharp=5:5:0.5"
        if kind in ('chapter', 'cta'): vf += ",gblur=sigma=12,eq=brightness=-0.22:saturation=0.7"
        if kind == 'cd': vf += ",eq=brightness=-0.12"
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f'{SEG}/{seg}.mp4', '-t', str(D), '-vf', vf,
                                   '-an', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, bufsize=W * VH * 3 * 4)
        self.last = np.zeros((VH, W, 3), np.uint8)
    def next(self):
        b = self.p.stdout.read(W * VH * 3)
        if len(b) == W * VH * 3: self.last = np.frombuffer(b, np.uint8).reshape(VH, W, 3)
        return self.last

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eout(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def eback(x):
    x = min(1, max(0, x)); c = 1.4; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

# ---------- type ----------
f_caps = font('mont500.ttf', 30); f_caps_s = font('mont500.ttf', 24); f_caps_b = font('mont600.ttf', 34)
f_it = font('corm_it.ttf', 104); f_it_m = font('corm_it.ttf', 74); f_it_s = font('corm_it.ttf', 54)
f_num = font('dmserif.ttf', 250); f_cd = font('dmserif.ttf', 560); f_year = font('dmserif.ttf', 300)
f_phone = font('mont600.ttf', 50)

def spaced(text, fnt, fill, track=10, a=255, shadow=True):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    ws = [d.textlength(c, font=fnt) for c in text]; tw = int(sum(ws) + track * (len(text) - 1))
    asc, desc = fnt.getmetrics(); pad = 24
    lay = Image.new('RGBA', (tw + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    def draw(dd, off, col):
        x = pad + off[0]
        for c, w in zip(text, ws): dd.text((x, pad + off[1]), c, font=fnt, fill=col); x += w + track
    if shadow:
        sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); draw(ImageDraw.Draw(sh), (0, 3), (0, 0, 0, 170))
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    draw(ImageDraw.Draw(lay), (0, 0), fill + (a,))
    return lay
def txt(text, fnt, fill, shadow=True, glow=None):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); bb = d.textbbox((0, 0), text, font=fnt); pad = 50
    lay = Image.new('RGBA', (bb[2] - bb[0] + 2 * pad, bb[3] - bb[1] + 2 * pad), (0, 0, 0, 0)); o = (pad - bb[0], pad - bb[1])
    if glow:
        g = Image.new('RGBA', lay.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(o, text, font=fnt, fill=glow); lay.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
    if shadow:
        sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((o[0], o[1] + 4), text, font=fnt, fill=(0, 0, 0, 170))
        lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(lay).text(o, text, font=fnt, fill=fill + (255,)); return lay
def put(base, lay, cx, cy, a=1.0, sc=1.0):
    if a <= 0.003: return
    if sc != 1: lay = lay.resize((max(1, int(lay.width * sc)), max(1, int(lay.height * sc))), Image.BICUBIC)
    if a < 1:
        lay = lay.copy(); lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    base.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))
def hline(base, cx, cy, w, a, col=GOLD):
    if a <= 0: return
    ImageDraw.Draw(base).line((cx - w / 2, cy, cx + w / 2, cy), col + (int(255 * a),), 2)

# ---------- logo ----------
logo_raw = Image.open(os.path.join(S, '..', 'images', '2.png')).convert('RGBA'); logo_raw = logo_raw.crop(logo_raw.getbbox())
def logo(h):
    w = int(logo_raw.width * h / logo_raw.height); return logo_raw.resize((w, h), Image.LANCZOS)
LOGO_BAR = logo(190); LOGO_BIG = logo(330)

# ---------- static bars ----------
def grad(h, a0, a1):
    g = np.zeros((h, W, 4), np.uint8); g[..., 3] = (np.linspace(a0, a1, h) ** 1.0).astype(np.uint8)[:, None]; return Image.fromarray(g)
BAR_TOP = grad(380, 170, 0); put(BAR_TOP, LOGO_BAR, W / 2, 150)
BAR_BOT = grad(420, 0, 215)
put(BAR_BOT, spaced('+91 99039 89950', f_phone, CREAM, 6), W / 2, 255)
hline(BAR_BOT, W / 2, 312, 120, .8)
put(BAR_BOT, spaced('PURULIA, WEST BENGAL  ·  THEDIVINEOASISRESORT.COM', f_caps_s, GOLD, 4), W / 2, 358)
# frame corner marks inside window (viewfinder feel)
def corners(a):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); c = (255, 255, 255, int(150 * a)); m, L = 34, 46
    for x, y, sx, sy in ((m, VY + m, 1, 1), (W - m, VY + m, -1, 1), (m, VY + VH - m, 1, -1), (W - m, VY + VH - m, -1, -1)):
        d.line((x, y, x + sx * L, y), c, 3); d.line((x, y, x, y + sy * L), c, 3)
    return lay
CORNERS = corners(1)

# ---------- grain, vignette, leaks ----------
GRAIN = [np.clip(rng.normal(0, 9, (VH // 2, W // 2)), -40, 40).astype(np.float32) for _ in range(8)]
GRAIN = [np.asarray(Image.fromarray((g + 128).astype(np.uint8)).resize((W, VH), Image.BILINEAR)).astype(np.float32) - 128 for g in GRAIN]
yy, xx = np.mgrid[0:VH, 0:W]
rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - VH / 2) / (VH / 2)) ** 2)
VIG = np.clip(1 - 0.5 * np.clip(rr - 0.45, 0, 1) ** 1.3, 0, 1)[..., None].astype(np.float32)
def leak_tex():
    a = np.zeros((VH // 4, W // 2, 3), np.float32); hh, ww = a.shape[:2]; y, x = np.mgrid[0:hh, 0:ww]
    for cx, cy, r, col in ((.15, .3, .5, (255, 120, 40)), (.0, .7, .45, (255, 60, 30)), (.35, .1, .35, (255, 200, 120))):
        g = np.exp(-(((x / ww - cx) ** 2 + (y / hh - cy) ** 2) / (r * r * .25)))
        a += g[..., None] * np.array(col, np.float32)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, VH), Image.BILINEAR).filter(ImageFilter.GaussianBlur(30))
    return np.asarray(im).astype(np.float32)
LEAK = leak_tex()
LEAK_CUTS = [4.2, 8.4, 13.2, 15.0, 23.4, 28.2, 37.8, 44.4]
def leak_amt(t):
    v = 0
    for c in LEAK_CUTS:
        d = t - c
        if -0.25 < d < 0.55: v = max(v, np.exp(-((d - 0.05) / 0.2) ** 2))
    return v

# ---------- fireworks ----------
PAL = [(255, 210, 120), (255, 245, 225), (255, 160, 70), (255, 120, 170), (150, 200, 255)]
def bursts(t0, t1, n, y0, y1):
    return [dict(t=rng.uniform(t0, t1), x=rng.uniform(150, W - 150), y=rng.uniform(y0, y1), col=PAL[rng.integers(len(PAL))],
                 n=int(rng.integers(70, 110)), sp=rng.uniform(250, 400), ang=rng.uniform(0, 2 * np.pi, 110), spd=rng.uniform(.55, 1, 110)) for _ in range(n)]
BURSTS = [dict(b, t=34.2 + k * 0.05) for k, b in enumerate(bursts(0, 0, 3, 450, 800))] + bursts(34.6, 37.0, 7, 380, 900) + bursts(28.5, 29.8, 3, 380, 700)
LIFE = 1.8
def fireworks(t):
    act = [b for b in BURSTS if 0 <= t - b['t'] < LIFE]
    if not act: return None
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for b in act:
        a = t - b['t']; fade = (1 - a / LIFE) ** 1.5
        for k in range(b['n']):
            v = b['sp'] * b['spd'][k]
            for tr in (0.0, 0.06, 0.12):
                aa = max(0, a - tr); dd = (1 - np.exp(-aa * 2.2)) / 2.2
                x = b['x'] + np.cos(b['ang'][k]) * v * dd; y = b['y'] + np.sin(b['ang'][k]) * v * dd + 90 * aa * aa
                r = (3.2 - tr * 15) * (.6 + .4 * fade); al = int(255 * fade * (1 - tr * 5))
                if al > 0 and r > .4: d.ellipse((x - r, y - r, x + r, y + r), fill=(*b['col'], al))
    g = lay.filter(ImageFilter.GaussianBlur(6)); out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(g); out.alpha_composite(g); out.alpha_composite(lay); return out

# ---------- captions ----------
def lower_third(base, lt, dur, l1, l2, top=False):
    VY, VH = CY0, CH0
    a = ease((lt - .25) / .45) * ease((dur - lt) / .3)
    if a <= 0: return
    y = VY + (230 if top else VH - 230); slide = 40 * (1 - eout((lt - .25) / .7))
    if top:
        g = np.zeros((int(y + 180), W, 4), np.uint8); g[..., 3] = (np.clip(np.linspace(1.6, 0, g.shape[0]), 0, 1) * 150 * a).astype(np.uint8)[:, None]
        base.alpha_composite(Image.fromarray(g), (0, 0))
    else:
        h0 = int(y - 220); g = np.zeros((H - h0, W, 4), np.uint8); g[..., 3] = (np.clip(np.linspace(0, 2.2, H - h0), 0, 1) ** 1.5 * 150 * a).astype(np.uint8)[:, None]
        base.alpha_composite(Image.fromarray(g), (0, h0))
    put(base, spaced(l1.upper(), f_caps, GOLD, 12), W / 2, y - 62 + slide * .5, a)
    hline(base, W / 2, y - 22, 80 * eout((lt - .3) / .6), a)
    put(base, txt(l2, f_it if len(l2) < 18 else f_it_m, CREAM), W / 2 + slide, y + 40, a)

def backdrop(base, cy, rx, ry, a):
    if a <= 0: return
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / rx) ** 2 + ((y - cy - CY0) / ry) ** 2)
    b = np.zeros((H, W, 4), np.uint8); b[..., 3] = (np.clip(1 - r, 0, 1) ** 1.2 * 190 * a).astype(np.uint8)
    base.alpha_composite(Image.fromarray(b), (0, 0))
def caption(base, s, t):
    VY, VH = CY0, CH0
    st, en, seg, ss, pos, kind, cap = s; lt = t - st; dur = en - st
    if kind == 'intro': backdrop(base, VH / 2, 700, 330, ease((lt - .6) / .6) * ease((dur - lt) / .35))
    if kind == 'title': backdrop(base, 680, 720, 420, ease(lt / .5) * ease((dur - lt) / .35))
    if kind == 'celeb': backdrop(base, 670, 720, 420, ease(lt / .4) * ease((dur - lt) / .3) * .8)
    if kind == 'intro':
        a = ease((lt - .8) / .6) * ease((dur - lt) / .35)
        put(base, spaced('THE DIVINE OASIS RESORT', f_caps_b, CREAM, 14), W / 2, VY + VH / 2 - 40, a)
        hline(base, W / 2, VY + VH / 2 + 8, 140 * eout((lt - 1.1) / .8), a)
        put(base, txt('presents', f_it_m, GOLD), W / 2, VY + VH / 2 + 70, ease((lt - 1.4) / .6) * ease((dur - lt) / .35))
    elif kind == 'title':
        a = ease((dur - lt) / .35)
        put(base, spaced('A WINTER CELEBRATION', f_caps, GOLD, 12), W / 2, VY + 470, ease((lt - .2) / .5) * a)
        for k, w in enumerate(['christmas', '& new year']):
            e = ease((lt - .5 - k * .35) / .6); put(base, txt(w, font('corm_it.ttf', 150), CREAM), W / 2, VY + 610 + k * 150 + 30 * (1 - e), e * a)
        hline(base, W / 2, VY + 900, 160 * eout((lt - 1.2) / .8), a)
        put(base, spaced('31 DEC  —  1 JAN  ·  PURULIA', f_caps, CREAM, 10), W / 2, VY + 950, ease((lt - 1.4) / .5) * a)
    elif kind in ('lt', 'lt_top'):
        lower_third(base, lt, dur, cap[0], cap[1], kind == 'lt_top')
    elif kind == 'food':
        A, B = 23.4, 28.2; a = ease((t - A - .25) / .45) * ease((B - t) / .3)
        y = VY + VH - 260
        h0 = int(y - 260); g = np.zeros((H - h0, W, 4), np.uint8); g[..., 3] = (np.clip(np.linspace(0, 2.2, H - h0), 0, 1) ** 1.5 * 160 * a).astype(np.uint8)[:, None]
        base.alpha_composite(Image.fromarray(g), (0, h0))
        put(base, spaced('ALL MEALS INCLUDED', f_caps, GOLD, 12), W / 2, y - 80, a)
        put(base, txt('breakfast · snack · dinner', f_it_m, CREAM), W / 2, y, a)
        put(base, spaced('LUNCH À LA CARTE', f_caps_s, CREAM, 10), W / 2, y + 80, a * ease((t - A - .8) / .4))
    elif kind == 'chapter':
        num, sub = cap; e = eout(lt / .9); a = ease(lt / .3) * ease((dur - lt) / .25)
        tr = int(60 - 45 * e)
        put(base, spaced(num, f_num, CREAM, tr, shadow=False), W / 2, VY + VH / 2 - 50, a)
        hline(base, W / 2, VY + VH / 2 + 110, 200 * e, a)
        put(base, txt(sub, f_it_m, GOLD), W / 2, VY + VH / 2 + 180, a * ease((lt - .35) / .4))
    elif kind == 'cd':
        e = eback(lt / .35); a = ease(lt / .08) * ease((dur - lt) / .15)
        backdrop(base, VH / 2, 640, 260, .8)
        put(base, txt(cap, font('corm_it.ttf', 190 if len(cap) < 8 else 150), CREAM, glow=(255, 200, 120, 150)), W / 2, VY + VH / 2 - 20, a, 1.3 - .3 * e)
        put(base, spaced('THE PARTY STARTS HERE', f_caps, GOLD, 12), W / 2, VY + VH - 170, 1.0)
    elif kind == 'celeb':
        a = ease((lt - .15) / .4) * ease((dur - lt) / .3); e = eout((lt - .15) / .8)
        put(base, spaced("YOU'RE INVITED", f_caps, GOLD, 14), W / 2, VY + 430, a)
        put(base, txt('welcome to', f_it, CREAM, glow=(255, 190, 110, 120)), W / 2, VY + 540, a)
        put(base, txt('the party', font('dmserif.ttf', 220), GOLD, glow=(255, 190, 110, 170)), W / 2, VY + 720, a, 1.15 - .15 * e)
        put(base, spaced('AT THE DIVINE OASIS RESORT', f_caps_s, CREAM, 10), W / 2, VY + 900, ease((lt - .9) / .5) * a)
    elif kind == 'cta':
        def ap(d0): return ease((lt - d0) / .5)
        put(base, LOGO_BIG, W / 2, VY + 260, ap(.1))
        put(base, spaced('CHRISTMAS & NEW YEAR', f_caps, GOLD, 12), W / 2, VY + 490, ap(.5))
        put(base, txt('book your celebration', f_it_m, CREAM), W / 2, VY + 570, ap(.7))
        hline(base, W / 2, VY + 650, 160 * eout((lt - .9) / .7), ap(.9))
        put(base, spaced('31ST DEC  —  1ST JAN', f_caps_b, CREAM, 10), W / 2, VY + 720, ap(1.1))
        e = ap(1.5); sc = .9 + .1 * eback((lt - 1.5) / .5)
        pill = Image.new('RGBA', (720, 130), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle((0, 0, 719, 129), 65, outline=GOLD + (255,), width=3, fill=(20, 14, 8, 150))
        put(pill, spaced('+91 99039 89950', font('mont600.ttf', 56), CREAM, 6, shadow=False), 360, 65)
        put(base, pill, W / 2, VY + 880, e, sc)
        put(base, spaced('CALL  ·  WHATSAPP  ·  DM', f_caps, GOLD, 10), W / 2, VY + 1000, ap(1.9))
        put(base, txt('Purulia, West Bengal', f_it_s, CREAM), W / 2, VY + 1090, ap(2.2))
        put(base, spaced('THEDIVINEOASISRESORT.COM', f_caps_s, CREAM, 8), W / 2, VY + 1160, ap(2.5))

# ---------- main ----------
readers = {}
def scene_at(t):
    for k in range(len(SC) - 1, -1, -1):
        if t >= SC[k][0]: return k
def frame(t):
    k = scene_at(t); s = SC[k]
    if PREV and k not in readers:
        # preview: seek reader directly to time
        st, en, seg, ss, pos, kind, cap = s; s2 = (t, en, seg, ss + (t - st), pos, kind, cap); r = Reader(s2); readers[k] = r
    elif k not in readers:
        readers[k] = Reader(s)
        if k - 2 in readers: readers.pop(k - 2).p.kill()
    v = readers[k].next().astype(np.float32)
    lt = t - s[0]
    # micro push-in on every cut (handheld-cinema feel)
    z = 1.0 + 0.035 * (1 - eout(lt / 0.6)) if k > 0 and s[5] not in ('chapter', 'cta') else 1.0
    if s[5] == 'cd': z = 1.0 + 0.08 * (1 - eout(lt / 0.5))
    if z > 1.0005:
        im = Image.fromarray(v.astype(np.uint8)); cw, ch = W / z, VH / z
        v = np.asarray(im.transform((W, VH), Image.AFFINE, (cw / W, 0, (W - cw) / 2, 0, ch / VH, (VH - ch) / 2), Image.BILINEAR)).astype(np.float32)
    v *= VIG
    la = leak_amt(t)
    if la > 0.01:
        shift = int((t * 400) % W); lk = np.roll(LEAK, shift, axis=1)
        v = v + lk * la * 0.9
    # flashes: countdown hits + new year
    for h, s0 in ((30.6, .5), (31.8, .5), (33.0, .5), (34.2, 1.0)):
        if 0 <= t - h < .4: v = v + 255 * s0 * (1 - (t - h) / .4) ** 2
    if 0 <= t - 34.2 < 0: pass
    v = v + GRAIN[int(t * FPS) % len(GRAIN)][..., None]
    v = np.clip(v, 0, 255).astype(np.uint8)
    full = Image.new('RGBA', (W, H), (8, 7, 6, 255)); full.paste(Image.fromarray(v), (0, VY))
    fw = fireworks(t)
    if fw is not None:
        win = Image.new('RGBA', (W, H), (0, 0, 0, 0)); win.paste(fw.crop((0, VY, W, VY + VH)), (0, VY)); full.alpha_composite(win)
    caption(full, s, t)
    if s[5] not in ('cta', 'chapter'): full.alpha_composite(CORNERS) if t > 0.6 else None
    # top logo + bottom contact overlays (hidden on the end card, which has its own)
    ba = ease((t - 0.9) / 0.6) * ease((44.4 - t) / 0.3)
    if ba > 0:
        bt = BAR_TOP.copy(); bt.putalpha(bt.split()[3].point(lambda x: int(x * ba))); full.alpha_composite(bt, (0, 0))
        bb = BAR_BOT.copy(); bb.putalpha(bb.split()[3].point(lambda x: int(x * ba))); full.alpha_composite(bb, (0, H - BAR_BOT.height))
    # fade from / to black
    fade = min(ease(t / 0.4), ease((TOTAL - t) / 0.6))
    if fade < 1: full = Image.blend(Image.new('RGBA', (W, H), (0, 0, 0, 255)), full, fade)
    return full.convert('RGB')

if PREV:
    for p in PREV:
        readers.clear(); frame(float(p)).save(f'{OUT}_{p}.jpg', quality=88)
else:
    nfr = int(round(TOTAL * FPS))
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', O + '/music_cine.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
    for i in range(nfr):
        enc.stdin.write(frame(i / FPS).tobytes())
        if i % 150 == 0: print(i, '/', nfr, flush=True)
    enc.stdin.close(); enc.wait(); print('done', enc.returncode)
