# BMK Marble & Tiles - weekly remix "Stone, up close" (Editorial Luxury)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
NAVY = (16, 27, 49); CREAM = (246, 239, 226); BEIGE = (227, 211, 184); GOLD = (214, 180, 110)
r = Reel('BMK_Weekly', R + '/renders/weekly/bmk')
SW = dict(crop='720:530:0:0', panel=dict(y=560, h=795, bg='0x0d1629'))      # marble swatch only (above the source's labels)
FU = dict(crop='720:500:0:780', panel=dict(y=580, h=750, bg='0x0d1629'))    # furniture only (below the labels)
shots = [dict(src='bmk_slabs', a=15.2, b=17.6), dict(src='bmk_swatch', a=0.0, b=2.4, **SW), dict(src='bmk_slabs', a=4.3, b=6.8),
         dict(src='bmk_swatch', a=4.0, b=6.0, **SW), dict(src='bmk_slabs', a=9.8, b=12.3), dict(src='bmk_swatch', a=6.2, b=7.8, **FU),
         dict(src='bmk_slabs', a=0.4, b=3.9), dict(src='bmk_slabs', a=20.5, b=25.3, spd=0.8)]
st, dur = r.plan(shots, ['wipeleft', 'slideup', 'wiperight', 'slidedown', 'circlecrop', 'smoothright', 'fade'])
ch = canvas(); grad(ch, 0, 330, 175, 0, (8, 12, 24)); grad(ch, 1000, H, 0, 225, (8, 12, 24))
lg = logo('bmk', w=110); place_logo(ch, lg, (W - lg.width) // 2, 130)
shadowed(ch, lambda d, c: (text(d, W / 2, 285, 'BMK MARBLE & TILES', f('mont', 28), c or CREAM, 8, 'm'),
                           text(d, W / 2, 1610, '+91 81700 04995', f('mont', 36), c or CREAM, 5, 'm'),
                           text(d, W / 2, 1662, 'CALL FOR ENQUIRIES', f('mont', 28), c or GOLD, 7, 'm')), blur=10)
r.layer(ch, 'chrome', st[1] - 0.2, st[7] + 0.4, anim='fade', fin=0.5, fout=0.4)
ti = canvas(); grad(ti, 950, 1700, 0, 200, (8, 12, 24))
shadowed(ti, lambda d, c: (text(d, W / 2, 1110, 'BHUVAN MOHAN KAR', f('mont', 30), c or CREAM, 9, 'm'),
                           text(d, W / 2, 1160, 'Stone,', f('pf_it', 140), c or CREAM, 0, 'm'),
                           text(d, W / 2, 1320, 'up close.', f('pf_it', 140), c or GOLD, 0, 'm')), blur=16, alpha=220)
r.layer(ti, 'title', 0, st[1] + 0.15, anim='up', fin=0.0, fout=0.35)
def cap(i, kick, title, panel=False, size=104):
    im = canvas()
    if panel:
        fn = lambda d, c: (text(d, W / 2, 440, kick, f('mont', 28), c or GOLD, 9, 'm'), text(d, W / 2, 1385, title, f('pf_it', size), c or CREAM, 0, 'm'))
    else:
        fn = lambda d, c: (text(d, W / 2, 1250, kick, f('mont', 28), c or GOLD, 9, 'm'), text(d, W / 2, 1300, title, f('pf_it', size), c or CREAM, 0, 'm'))
    shadowed(im, fn, blur=14, alpha=210); r.layer(im, f'cap{i}', st[i] + 0.25, st[i + 1] + 0.1, anim='up')
cap(1, 'THE MARBLE EDIT · I', 'Imperador', True); cap(2, 'STRAIGHT FROM THE YARD', 'Full-size Slabs')
cap(3, 'THE MARBLE EDIT · II', 'Carrara', True); cap(4, 'FOR EVERY ROOM', 'Floors · Walls · Tops', size=92)
cap(5, 'THE MARBLE EDIT · III', 'Tabletops & Accents', True, 92); cap(6, 'FEEL THE', 'Difference')
ec = Image.new('RGBA', (W, H), (14, 24, 44, 242)); d = ImageDraw.Draw(ec)
lg = logo('bmk', w=230); place_logo(ec, lg, (W - lg.width) // 2, 340)
text(d, W / 2, 650, 'Bhuvan Mohan Kar', f('playfair', 64), CREAM, 0, 'm')
text(d, W / 2, 745, 'MARBLE & TILES', f('mont', 28), GOLD, 9, 'm'); d.line((480, 808, 600, 808), fill=GOLD, width=2)
text(d, W / 2, 838, 'Call for enquiries', f('pf_it', 54), BEIGE, 0, 'm')
pill = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle((280, 930, 800, 1030), radius=50, outline=GOLD + (255,), width=2, fill=(214, 180, 110, 34)); ec.alpha_composite(pill); d = ImageDraw.Draw(ec)
text(d, W / 2, 948, '+91 81700 04995', f('mont_xb', 48), CREAM, 1, 'm')
text(d, W / 2, 1090, 'PURULIA BARAKAR ROAD', f('mont', 28), CREAM, 5, 'm'); text(d, W / 2, 1136, 'RAGHUNATHPUR – 723133', f('mont', 28), CREAM, 5, 'm')
text(d, W / 2, 1210, 'VISIT OUR SHOWROOM', f('mont', 28), GOLD, 6, 'm')
r.layer(ec, 'end', st[7] + 0.4, dur, anim='up', fin=0.7, fout=0)
r.build(dict(src='bmk_slabs', start=0, fade_out=2.2), grade='eq=contrast=1.08:saturation=0.95,colorbalance=rs=-0.02:bs=0.03:rh=0.02:bh=-0.02')
if __name__ == '__main__':
    r.contact([1.2, 3.4, 6, 8.2, 10.5, 13, 15.5, 18.5], R + '/renders/weekly/bmk/sheet.png', 180)
    r.finish(R + '/bmk/BMK_Weekly_Stone_Up_Close_Reel.mp4')
