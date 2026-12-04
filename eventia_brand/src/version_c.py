"""Eventia Reel C - 'Editorial': cream paper, arch windows, polaroid stack, lo-fi 84 BPM."""
import sys, math
sys.path.insert(0, __import__('os').path.dirname(__file__))
from lib import *

BEAT = 60 / 84
T_INTRO, T_EV, T_SV, T_WHY, T_CTA = 0, 6 * BEAT, 30 * BEAT, 43 * BEAT, 48 * BEAT
TOTAL = 40.5
rng = np.random.default_rng(7)

# ---------- static layers ----------
paper = prep_cover(img(0), 1.0, sharpen=False).resize((W, H))
BG = Image.blend(Image.new('RGB', (W, H), IVORY), ImageOps.grayscale(paper).convert('RGB'), 0.10)
BG = Image.blend(BG, Image.new('RGB', (W, H), (247, 238, 222)), 0.35).convert('RGBA')
GRAIN = [Image.fromarray(np.clip(rng.normal(0, 7, (H // 2, W // 2)) + 128, 0, 255).astype(np.uint8)).resize((W, H)) for _ in range(6)]

def logo_col(h, col):
    lg = LOGO.resize((int(LOGO.width * h / LOGO.height), h), Image.LANCZOS)
    out = Image.new('RGBA', lg.size, col + (255,)); out.putalpha(lg.split()[3]); return out
LOGO_T = logo_col(84, TEAL)
LOGO_BIG = logo_col(190, TEAL)

F = lambda n, s: font(n, s)
f_script = F('vibes.ttf', 96); f_script_s = F('vibes.ttf', 84)
f_serif = F('dmserif.ttf', 62); f_title = F('dmserif.ttf', 110); f_ital = F('pf_italic.ttf', 46)
f_caps = F('mont600.ttf', 26); f_caps_b = F('mont700.ttf', 30); f_idx = F('mont500.ttf', 30)
f_pol = F('pf_italic.ttf', 42); f_phone = F('dmserif.ttf', 82); f_why = F('dmserif.ttf', 64)

def spaced(text, fnt, fill, track=8):
    """letter-spaced small caps text layer"""
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    ws = [d.textlength(c, font=fnt) for c in text]; tw = int(sum(ws) + track * (len(text) - 1))
    asc, desc = fnt.getmetrics(); lay = Image.new('RGBA', (tw + 4, asc + desc + 4), (0, 0, 0, 0)); dd = ImageDraw.Draw(lay); x = 2
    for c, w in zip(text, ws): dd.text((x, 2), c, font=fnt, fill=fill); x += w + track
    return lay
def tl(text, fnt, fill): return text_layer(text, fnt, fill, shadow=False)
def put(base, lay, cx, cy, a=1.0, dy=0):
    if a > 0: paste_center(base, lay, cx, cy + dy, min(1, a))

FOOT = spaced('+91 74390 12840   ·   CALL   ·   WHATSAPP   ·   DM', f_caps, TEAL + (255,), 4)

# ---------- arch window ----------
def arch_mask(w, h):
    m = Image.new('L', (w * 2, h * 2), 0); d = ImageDraw.Draw(m)
    d.ellipse((0, 0, w * 2 - 1, w * 2 - 1), 255); d.rectangle((0, w, w * 2 - 1, h * 2 - 1), 255)
    return m.resize((w, h), Image.LANCZOS)
def arch_outline(w, h, gap=18, col=TEAL, wd=3):
    W2, H2 = w + 2 * gap, h + 2 * gap; lay = Image.new('RGBA', (W2 * 2, H2 * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = W2; d.arc((0, 0, W2 * 2 - 1, W2 * 2 - 1), 180, 360, col + (255,), wd * 2)
    d.line((0, r, 0, H2 * 2), col + (255,), wd * 2); d.line((W2 * 2 - wd, r, W2 * 2 - wd, H2 * 2), col + (255,), wd * 2)
    d.line((0, H2 * 2 - wd, W2 * 2, H2 * 2 - wd), col + (255,), wd * 2)
    return lay.resize((W2, H2), Image.LANCZOS)

_cov = {}
def cover(n, w, h, sc=1.14):
    k = (n, w, h)
    if k not in _cov:
        im = ImageOps.exif_transpose(img(n)).convert('RGB'); s = max(w * sc / im.width, h * sc / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 50, 2))
        im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.04)).enhance(0.94)
        # soft warm film tone
        a = np.asarray(im).astype(np.float32); a = a * 0.94 + np.array([14, 8, 0]); im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        _cov[k] = im
    return _cov[k]
def kb(n, w, h, p, z=0.07, focus=(0.5, 0.5)):
    im = cover(n, w, h); iw, ih = im.size; s = min(iw / w, ih / h) / (1 + z * p)
    cw, ch = w * s, h * s; cx = np.clip(iw * focus[0], cw / 2, iw - cw / 2); cy = np.clip(ih * focus[1], ch / 2, ih - ch / 2)
    return im.transform((w, h), Image.AFFINE, (cw / w, 0, cx - cw / 2, 0, ch / h, cy - ch / 2), Image.BICUBIC)

AW, AH, AX, AY = 720, 980, (W - 720) // 2, 330
MASK = arch_mask(AW, AH); OUTL = arch_outline(AW, AH)

def arch_photo(base, frame_rgb, reveal=1.0, x=AX, y=AY, mask=MASK, outl=OUTL, oa=1.0):
    m = mask
    if reveal < 1:
        a = np.asarray(m).copy(); cut = int(m.height * (1 - reveal)); a[:cut] = 0
        # soft edge
        e = min(40, m.height - cut)
        if e > 0: a[cut:cut + e] = (a[cut:cut + e] * np.linspace(0, 1, e)[:, None]).astype(np.uint8)
        m = Image.fromarray(a)
    ph = frame_rgb.convert('RGBA'); ph.putalpha(m)
    sh = Image.new('RGBA', (m.width + 120, m.height + 120), (0, 0, 0, 0)); sm = Image.new('RGBA', m.size, (60, 40, 30, 70)); sm.putalpha(m.point(lambda v: v * 70 // 255))
    sh.alpha_composite(sm, (60, 74)); base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)), (x - 60, y - 60))
    base.alpha_composite(ph, (x, y))
    g = (outl.width - m.width) // 2
    if oa > 0: base.alpha_composite(alpha(outl, oa), (x - g, y - g))

def small_logo(base, a=1.0):
    put(base, LOGO_T, W / 2, 175, a)
def footer(base, a=1.0):
    if a <= 0: return
    d = ImageDraw.Draw(base); y = 1800
    put(base, FOOT, W / 2, y, a)
    ln = Image.new('RGBA', (W, 2), (0, 0, 0, 0)); ImageDraw.Draw(ln).line((300, 0, 780, 0), TEAL + (int(120 * a),), 2); base.alpha_composite(ln, (0, y - 44))

# ---------- sections ----------
def intro(t):
    c = BG.copy(); p = t / (T_EV - T_INTRO)
    small_logo(c, ease((t - .2) / .6))
    rv = ease_out((t - 0.1) / 1.3)
    arch_photo(c, kb(61, AW, AH, p, .09), rv, oa=ease((t - .9) / .5))
    put(c, tl('every love story', f_script, BLUSH_D), W / 2, 1450, ease((t - 1.2) / .6), 20 * (1 - ease_out((t - 1.2) / .6)))
    put(c, tl('deserves a beautiful beginning', f_serif, TEAL), W / 2, 1565, ease((t - 1.9) / .6), 20 * (1 - ease_out((t - 1.9) / .6)))
    footer(c, ease((t - 2.4) / .6))
    return c

BLUSH_D = (204, 120, 128)
EVENTS = [(38, 'Haldi', 'sunshine, turmeric & laughter', (.5, .45)),
          (46, 'Mehndi & Alta', 'stories written in henna', (.5, .5)),
          (52, 'Sangeet', 'music, dance & family', (.5, .45)),
          (54, 'Wedding', 'the grand affair', (.5, .5)),
          (62, 'Destination', 'say "I do" anywhere', (.55, .5)),
          (84, 'Reception', 'an evening to remember', (.5, .5))]
EVD = 4 * BEAT
def events(t):
    c = BG.copy(); small_logo(c); footer(c)
    i = min(5, int(t / EVD)); lt = t - i * EVD; k = ease_out(lt / 0.55) if i > 0 else 1.0
    n, title, sub, fo = EVENTS[i]
    cur = kb(n, AW, AH, lt / EVD + .2, .07, fo)
    if k < 1:
        pn, _, _, pfo = EVENTS[i - 1]
        prev = kb(pn, AW, AH, 1.2, .07, pfo)
        fr = Image.new('RGB', (AW, AH)); fr.paste(prev, (0, int(-AH * 0.35 * k))); fr.paste(cur, (0, int(AH * (1 - k))))
        cur = fr
    arch_photo(c, cur)
    # index chip over arch top
    a = ease((lt - .15) / .4); dy = 26 * (1 - ease_out((lt - .15) / .5))
    put(c, spaced(f'{i + 1:02d}  /  06', f_idx, TEAL_L + (255,), 6), W / 2, 1390, a, dy)
    put(c, tl(title, f_title, TEAL), W / 2, 1490, ease((lt - .25) / .4), 30 * (1 - ease_out((lt - .25) / .5)))
    put(c, tl(sub, f_ital, BLUSH_D), W / 2, 1600, ease((lt - .4) / .4), 30 * (1 - ease_out((lt - .4) / .5)))
    # chapter label first event
    put(c, spaced('THE  CELEBRATIONS  WE  CRAFT', f_caps, TEAL + (255,), 5), W / 2, 270, 1.0)
    return c

SERV = [(82, 'Venue'), (56, 'Décor'), (53, 'Mandap & stage'), (48, 'Food & menu'), (24, 'Photography'),
        (50, 'Entertainment'), (43, 'Makeup & mehndi'), (79, 'E-cards & stationery'), (76, 'Gifts & hampers'),
        (63, 'Travel & stay'), (83, 'Guest management')]
PW, PP = 640, 32
def polaroid(n, cap, ang):
    ph = kb(n, PW - 2 * PP, PW - 2 * PP, 0.0, 0)
    card = Image.new('RGBA', (PW, PW + 110), (255, 253, 248, 255)); card.paste(ph, (PP, PP))
    d = ImageDraw.Draw(card); d.text((PW / 2, PW + 42), cap, font=f_pol, fill=INK, anchor='mm')
    big = Image.new('RGBA', (PW + 140, PW + 250), (0, 0, 0, 0))
    sh = Image.new('RGBA', card.size, (40, 25, 20, 90)); big.alpha_composite(sh, (78, 84)); big = big.filter(ImageFilter.GaussianBlur(16))
    big.alpha_composite(card, (70, 70))
    return big.rotate(ang, Image.BICUBIC, expand=True)
ANG = [-6, 5, -3, 7, -7, 4, -4, 6, -5, 3, -2]
OFF = [(-30, 10), (25, -10), (-10, 20), (30, 5), (-25, -5), (15, 15), (-20, 0), (25, 10), (-15, -10), (20, 0), (0, 5)]
POLS = [polaroid(n, cap, a) for (n, cap), a in zip(SERV, ANG)]
def services(t):
    c = BG.copy(); small_logo(c); footer(c)
    a = ease(t / .4)
    put(c, tl('what we do', f_script, BLUSH_D), W / 2, 330, a)
    put(c, spaced('FULL-SERVICE WEDDING & EVENT PLANNING', f_caps, TEAL + (255,), 4), W / 2, 420, a)
    cy = 1010
    nshow = min(11, int(t / BEAT) + 1)
    for j in range(max(0, nshow - 4), nshow):
        lt = t - j * BEAT; e = ease_back(lt / .38)
        sc = 1.25 - .25 * e; al = ease(lt / .15)
        ox, oy = OFF[j]; dy = -120 * (1 - ease_out(lt / .38))
        paste_center(c, POLS[j], W / 2 + ox, cy + oy + dy, al, sc)
    put(c, spaced(f'{nshow:02d}  /  11', f_idx, TEAL_L + (255,), 6), W / 2, 1590, 1.0)
    if t > 11 * BEAT:
        e = ease((t - 11 * BEAT) / .5); put(c, tl('& so much more', f_ital, BLUSH_D), W / 2, 1668, e)
    return c

WHY = ['personalised to your story', 'stress-free, end-to-end', 'moments that last forever']
def why(t):
    c = BG.copy(); small_logo(c); footer(c)
    put(c, tl('why Eventia', f_script, BLUSH_D), W / 2, 640, ease(t / .4))
    for j, s in enumerate(WHY):
        lt = t - (0.5 + j * 0.75) * BEAT
        put(c, tl(s, f_why, TEAL), W / 2, 820 + j * 150, ease(lt / .35), 30 * (1 - ease_out(lt / .45)))
        if j < 2:
            dot = Image.new('RGBA', (20, 20), (0, 0, 0, 0)); ImageDraw.Draw(dot).regular_polygon((10, 10, 8), 4, 45, fill=BLUSH_D)
            put(c, dot, W / 2, 895 + j * 150, ease(lt / .35))
    return c

CW, CH = 560, 700; CMASK = arch_mask(CW, CH); COUTL = arch_outline(CW, CH, 14)
def cta(t):
    c = BG.copy()
    put(c, LOGO_BIG, W / 2, 245, ease(t / .5), 20 * (1 - ease_out(t / .6)))
    arch_photo(c, kb(55, CW, CH, t / 6, .06, (.5, .35)), ease_out((t - .2) / 1.1), (W - CW) // 2, 420, CMASK, COUTL, ease((t - .8) / .5))
    put(c, tl("let's plan your forever", f_script_s, BLUSH_D), W / 2, 1230, ease((t - 1.0) / .5), 20 * (1 - ease_out((t - 1.0) / .6)))
    # phone pill
    e = ease((t - 1.5) / .5); sc = .92 + .08 * ease_back((t - 1.5) / .5)
    ph = tl(PHONE, f_phone, CREAM); pw, phh = ph.width + 40, 150
    pill = Image.new('RGBA', (pw, phh), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle((0, 0, pw - 1, phh - 1), phh // 2, fill=TEAL + (255,))
    pill.alpha_composite(ph, ((pw - ph.width) // 2, (phh - ph.height) // 2 - 4))
    put(c, pill, W / 2, 1420, e) if sc == 1 else paste_center(c, pill, W / 2, 1420, e, sc)
    put(c, spaced('CALL   ·   WHATSAPP   ·   DM US', f_caps_b, TEAL + (255,), 6), W / 2, 1565, ease((t - 2.0) / .5))
    put(c, tl('weddings · celebrations · destination events', f_ital, BLUSH_D), W / 2, 1650, ease((t - 2.4) / .5))
    put(c, spaced('BOOK YOUR CONSULTATION TODAY', f_caps, TEAL_L + (255,), 5), W / 2, 1760, ease((t - 2.8) / .5))
    return c

SECS = [(T_INTRO, intro), (T_EV, events), (T_SV, services), (T_WHY, why), (T_CTA, cta)]
XF = 0.3
def section(t):
    for k in range(len(SECS) - 1, -1, -1):
        if t >= SECS[k][0]: return k
def render(t):
    k = section(t); st, fn = SECS[k]
    fr = fn(t - st)
    if k > 0 and t - st < XF:  # paper-wipe crossfade from previous section
        pst, pfn = SECS[k - 1]; prev = pfn(t - pst)
        fr = Image.blend(prev, fr, ease((t - st) / XF))
    rgb = fr.convert('RGB')
    g = GRAIN[int(t * 12) % len(GRAIN)]
    a = np.asarray(rgb).astype(np.int16) + (np.asarray(g).astype(np.int16) - 128)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in sys.argv[2:]:
            render(float(s)).save(f'{out}_{s}.jpg', quality=88)
    else:
        encode(render, TOTAL, E + '/music_c.wav', out)
