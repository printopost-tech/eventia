# The Divine Oasis Resort - weekly New Year party teaser (Gilded Night)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
GOLD = (236, 200, 130); CREAM = (255, 246, 230); NAVY = (10, 14, 30)
r = Reel('Oasis_Weekly', R + '/renders/weekly/oasis')
shots = [dict(src='party4', a=10.0, b=12.8), dict(src='party2', a=1.0, b=4.0),
         dict(src='party1', a=0.0, b=0.95), dict(src='party5', a=2.0, b=2.95), dict(src='party4', a=25.0, b=25.95), dict(src='party3', a=0.3, b=1.25),
         dict(src='party1', a=1.5, b=2.9), dict(src='party4', a=38.0, b=40.2), dict(src='party2', a=5.0, b=8.2, spd=0.75)]
st, dur = r.plan(shots, ['fadeblack', 'circleopen', 'cut', 'cut', 'cut', 'zoomin', 'slideup', 'fade'])
ch = canvas(); grad(ch, 0, 300, 160, 0, (5, 6, 14)); grad(ch, 1400, H, 0, 215, (5, 6, 14))
lg = logo('oasis', h=130); place_logo(ch, lg, (W - lg.width) // 2, 90)
shadowed(ch, lambda d, c: (text(d, W / 2, 1600, 'BOOK NOW  ·  +91 99039 89950', f('mont', 36), c or CREAM, 2, 'm'),
                           text(d, W / 2, 1656, '@the_divine_oasis_resort', f('mont', 28), c or GOLD, 2, 'm')), blur=10)
r.layer(ch, 'chrome', st[1], st[8] + 0.35, anim='fade', fin=0.4, fout=0.3)
def lay(key, t0, t1, fn, anim='up', logo_h=None, logo_y=None):
    im = canvas()
    if logo_h: l_ = logo('oasis', h=logo_h); place_logo(im, l_, (W - l_.width) // 2, logo_y)
    shadowed(im, fn, blur=16, alpha=215); r.layer(im, key, t0, t1, anim=anim)
lay('title', 0.0, st[1] + 0.2, lambda d, c: (text(d, W / 2, 1000, 'NEW YEAR CELEBRATION', f('mont', 32), c or GOLD, 10, 'm'),
     text(d, W / 2, 1050, '31 Dec – 1 Jan', f('instr_it', 150), c or CREAM, 0, 'm'), text(d, W / 2, 1230, 'AJODHYA HILLTOP · PURULIA', f('mont', 28), c or CREAM, 7, 'm')), 'none', 250, 560)
lay('ready', st[1] + 0.3, st[2] + 0.05, lambda d, c: (text(d, W / 2, 1040, 'Get ready to witness', f('instr_it', 104), c or CREAM, 0, 'm'),
     text(d, W / 2, 1165, 'a brand-new celebration', f('instr_it', 104), c or GOLD, 0, 'm')))
for i, (kick, word) in zip([2, 3, 4, 5], [('31 DEC', 'MUSIC'), ('ALL NIGHT', 'DANCE'), ('MIDNIGHT', 'FIREWORKS'), ('31 DEC', 'LIGHTS')]):
    lay(f'w{i}', st[i] + 0.03, st[i + 1] + 0.02, lambda d, c, kick=kick, word=word: (text(d, W / 2, 1030, kick, f('mont', 30), c or GOLD, 10, 'm'),
        text(d, W / 2, 1080, word, f('playfair', 150), c or CREAM, 8, 'm')), 'none')
lay('welcome', st[6] + 0.1, st[7] + 0.15, lambda d, c: (text(d, W / 2, 1040, 'Welcome', f('instr_it', 150), c or CREAM, 0, 'm'),
     text(d, W / 2, 1200, 'to the party', f('instr_it', 110), c or GOLD, 0, 'm')))
lay('night', st[7] + 0.3, st[8] + 0.15, lambda d, c: (text(d, W / 2, 1030, 'AT THE DIVINE OASIS RESORT', f('mont', 30), c or GOLD, 7, 'm'),
     text(d, W / 2, 1080, 'The night', f('instr_it', 150), c or CREAM, 0, 'm'), text(d, W / 2, 1240, 'of the year', f('instr_it', 110), c or GOLD, 0, 'm')))
ec = Image.new('RGBA', (W, H), NAVY + (225,)); d = ImageDraw.Draw(ec)
lg = logo('oasis', h=290); place_logo(ec, lg, (W - lg.width) // 2, 300)
text(d, W / 2, 660, 'Book your place', f('instr_it', 120), CREAM, 0, 'm')
text(d, W / 2, 810, 'NEW YEAR CELEBRATION · 31 DEC – 1 JAN', f('mont', 28), GOLD, 4, 'm'); d.line((470, 870, 610, 870), fill=GOLD, width=2)
text(d, W / 2, 900, 'MUSIC · DJ · FIREWORKS · CELEBRATION', f('mont', 26), CREAM, 3, 'm')
text(d, W / 2, 942, 'SNACKS · DINNER · BREAKFAST', f('mont', 26), CREAM, 3, 'm')
pill = canvas(); ImageDraw.Draw(pill).rounded_rectangle((220, 1010, 860, 1114), radius=52, outline=GOLD + (255,), width=3, fill=(236, 200, 130, 34)); ec.alpha_composite(pill); d = ImageDraw.Draw(ec)
text(d, W / 2, 1030, '+91 99039 89950', f('mont_xb', 54), CREAM, 2, 'm')
text(d, W / 2, 1150, '@the_divine_oasis_resort', f('mont', 32), GOLD, 2, 'm'); text(d, W / 2, 1205, 'AJODHYA HILLTOP · PURULIA', f('mont', 28), CREAM, 6, 'm')
r.layer(ec, 'end', st[8] + 0.3, dur, anim='up', fin=0.6, fout=0)
r.build(dict(src='oasis_ref', start=0, fade_out=1.6), grade='colorbalance=rs=0.03:bs=0.02:rh=0.04:bh=-0.03,eq=contrast=1.08:saturation=1.08:gamma=0.97')
if __name__ == '__main__':
    r.contact([1.3, 4.2, 5.3, 6.2, 7.1, 8.0, 8.8, 10.2, 13.5], R + '/renders/weekly/oasis/sheet.png', 160)
    r.finish(R + '/oasis/Divine_Oasis_Weekly_NewYear_Teaser.mp4')
