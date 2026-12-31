# Eventia Event Management - New Year 2027 services ad (all 11 services, CTA "Contact Now")
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
TEAL = (15, 59, 61); DEEP = (9, 38, 40); GOLD = (243, 198, 74); CREAM = (251, 246, 234); ROSE = (214, 130, 140)
D = R + '/renders/weekly/eventia'
LOGO = Image.open(R + '/eventia_brand/src/logo_new_hi.png').convert('RGBA')
def elogo(w): return LOGO.resize((w, LOGO.height * w // LOGO.width), Image.LANCZOS)
SV = dict(panel=dict(y=600, h=720, bg='0x0f3b3d')); EV = dict(panel=dict(y=289, h=1342, bg='0x0f3b3d')); E7 = dict(panel=dict(y=340, h=1178, bg='0x0f3b3d'))
SERV = [('WEDDING PLANNING', '& execution, start to finish'), ('VENUE HUNTING', 'the perfect place, found for you'), ('DÉCOR & STAGE', 'florals, drapes & mandap styling'),
        ('FOOD & MENU', 'curated menus guests remember'), ('PHOTOGRAPHY', '& cinematography'), ('ENTERTAINMENT', 'DJs, dancers & performers'),
        ('MAKEUP & MEHNDI', 'for the bride & her guests'), ('E-CARDS', 'stationery design & printing'), ('GIFTS & HAMPERS', 'curated favours for guests'),
        ('TRAVEL LOGISTICS', 'for you & your guests'), ('GUEST MANAGEMENT', '& budget planning')]
r = Reel('Eventia_NewYear_Ad', D)
shots = [dict(src='ev_new17', a=0.0, b=2.5, **EV), dict(src='ev_new19', a=0.0, b=2.3, **EV)]   # couple (hook), hands (intro)
shots += [dict(src=f'ev_svc{i + 1}', a=0.1, b=1.9, **SV) for i in range(11)]
shots += [dict(src=s_, a=0.3, b=1.25, **EV) for s_ in ('ev_evt1', 'ev_new18', 'ev_new21', 'ev_new20', 'ev_evt6')]   # Haldi, Mehndi, Sangeet, Destination, Reception - each image used once
shots += [dict(src='ev_evt7', a=0.2, b=2.9, **E7)]
trans = ['fade', 'slideup'] + ['slideleft'] * 10 + ['slideup'] + ['cut'] * 4 + ['fade']
st, dur = r.plan(shots, trans, td=0.3)
# persistent CTA bar + logo (whole ad until the end card)
cta = canvas(); d = ImageDraw.Draw(cta)
d.rectangle((0, 1650, W, 1800), fill=DEEP + (240,)); d.rectangle((0, 1650, W, 1654), fill=GOLD + (255,))
d.rounded_rectangle((70, 1680, 520, 1770), radius=45, fill=GOLD + (255,)); text(d, 295, 1700, 'CONTACT NOW', f('mont_xb', 40), DEEP, 2, 'm')
text(d, 560, 1688, 'CALL · WHATSAPP · DM', f('mont', 24), GOLD, 4); text(d, 558, 1718, '+91 74390 12840', f('mont_xb', 46), CREAM, 1)
lg = elogo(400); place_logo(cta, lg, (W - lg.width) // 2, 120, 0.6)
r.layer(cta, 'cta', 0.0, st[-1] + 0.3, anim='none', fin=0.0, fout=0.3)
# hook + intro
def lay(key, t0, t1, fn, anim='up', shade=True):
    im = canvas()
    if shade: grad(im, 900, 1650, 0, 210, DEEP)
    shadowed(im, fn, blur=14, alpha=200); r.layer(im, key, t0, t1, anim=anim)
lay('hook', 0.0, st[1] + 0.15, lambda d, c: (text(d, W / 2, 1150, 'HELLO 2027', f('mont_xb', 120), c or GOLD, 6, 'm'),
     text(d, W / 2, 1300, 'Planning a wedding this year?', f('pf_it', 66), c or CREAM, 0, 'm')), 'none')
lay('intro', st[1] + 0.25, st[2] + 0.1, lambda d, c: (text(d, W / 2, 1150, 'We plan it all.', f('pf_it', 104), c or CREAM, 0, 'm'),
     text(d, W / 2, 1290, '11 SERVICES · ONE TEAM', f('mont_xb', 54), c or GOLD, 4, 'm')))
# 11 service cards: counter + progress dots above, title + line below
for i, (t, s) in enumerate(SERV):
    im = canvas(); d = ImageDraw.Draw(im)
    text(d, W / 2, 420, f'SERVICE {i + 1:02d} / 11', f('mont', 30), GOLD, 8, 'm')
    x0 = W / 2 - 10 * 26 / 2
    for k in range(11):
        cx = x0 + k * 26; rad = 8 if k == i else 5
        d.ellipse((cx - rad, 515 - rad, cx + rad, 515 + rad), fill=(GOLD if k <= i else (90, 130, 128)) + (255,))
    fs = 82 if len(t) <= 13 else (72 if len(t) <= 16 else 64)
    shadowed(im, lambda d, c, t=t, s=s, fs=fs: (text(d, W / 2, 1360, t, f('mont_xb', fs), c or CREAM, 2, 'm'), text(d, W / 2, 1470, s, f('pf_it', 52), c or GOLD, 0, 'm')), blur=8, alpha=120)
    r.layer(im, f's{i}', st[2 + i] + 0.12, st[3 + i] + 0.08, anim='right', fin=0.3, fout=0.15)
# ceremonies: quick word hits
for k, (j, w_) in enumerate(zip(range(13, 18), ['HALDI', 'MEHNDI', 'SANGEET', 'DESTINATION', 'RECEPTION'])):
    im = canvas(); grad(im, 1100, 1650, 0, 200, DEEP)
    shadowed(im, lambda d, c, w_=w_: (text(d, W / 2, 1380, 'WEDDINGS · CELEBRATIONS', f('mont', 28), c or GOLD, 7, 'm'), text(d, W / 2, 1420, w_, f('mont_xb', 120), c or CREAM, 6, 'm')), blur=12, alpha=200)
    r.layer(im, f'e{k}', st[j] + 0.02, st[j + 1] + 0.02, anim='none', fin=0.08, fout=0.05)
# end card
ec = Image.new('RGBA', (W, H), TEAL + (242,)); d = ImageDraw.Draw(ec)
lg = elogo(620); place_logo(ec, lg, (W - lg.width) // 2, 230, 0.5)
text(d, W / 2, 430, 'Welcome 2027', f('pf_it', 96), CREAM, 0, 'm')
text(d, W / 2, 560, 'PLAN YOUR CELEBRATION WITH US', f('mont', 30), GOLD, 5, 'm'); d.line((440, 615, 640, 615), fill=GOLD, width=2)
for k, (t, _) in enumerate(SERV):
    col, row = k % 2, k // 2; x = 120 if col == 0 else 560; y = 660 + row * 62
    if k == 10: x = W / 2 - 200
    d.ellipse((x, y + 14, x + 12, y + 26), fill=GOLD + (255,)); text(d, x + 26, y, t.title().replace('É', 'é').replace('&', '&'), f('mont', 30), CREAM)
d.rounded_rectangle((190, 1080, 890, 1210), radius=65, fill=GOLD + (255,)); text(d, W / 2, 1112, 'CONTACT NOW', f('mont_xb', 64), DEEP, 3, 'm')
text(d, W / 2, 1250, '+91 74390 12840', f('mont_xb', 60), CREAM, 1, 'm')
text(d, W / 2, 1335, 'CALL · WHATSAPP · DM  @eventia_17', f('mont', 30), GOLD, 3, 'm')
text(d, W / 2, 1410, 'Weddings · Haldi · Mehndi · Sangeet · Receptions · Destination', f('pf_it', 38), CREAM, 0, 'm')
r.layer(ec, 'end', st[-1] + 0.3, dur, anim='up', fin=0.5, fout=0)
r.build(dict(src=D + '/music.wav', start=0, fade_out=1.8), grade='eq=contrast=1.05:saturation=1.08')
if __name__ == '__main__':
    r.contact([1.2, 3.4, 9.5, 14.0, 18.5, 21.1, 22.0, 22.9, 23.8, 26.3], D + '/sheet.png', 150)
    r.finish(R + '/eventia_brand/Eventia_NewYear_2027_Services_Ad.mp4')
