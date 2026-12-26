# Interior Bazar - weekly remix "Design your calm" (Quiet Luxury)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
BEIGE = (239, 231, 220); TAUPE = (138, 122, 106); BROWN = (74, 52, 38); GREEN = (111, 125, 92); WHITE = (255, 255, 255)
PVC = '613:1090:35:100'   # crops off the Makmore logo (top) and web address (bottom)
r = Reel('IB_Weekly', R + '/renders/weekly/ib')
shots = [dict(src='ib_panels', a=0.0, b=3.0), dict(src='ib_pvc', a=8.5, b=11.0, crop=PVC), dict(src='ib_pvc', a=5.2, b=7.6, crop=PVC),
         dict(src='ib_curtains', a=4.8, b=7.3), dict(src='ib_snap', a=9.6, b=11.1), dict(src='ib_curtains', a=12.8, b=16.0),
         dict(src='ib_floor', a=2.6, b=5.8), dict(src='ib_floor', a=5.6, b=8.8, spd=0.6)]
st, dur = r.plan(shots, ['fade', 'smoothleft', 'fade', 'slideup', 'fade', 'smoothright', 'fade'], td=0.6)
sh = canvas(); grad(sh, 0, 460, 190, 0, (18, 12, 8)); grad(sh, 1000, H, 0, 220, (18, 12, 8))
lg = logo('ib', w=110); place_logo(sh, lg, 860, 150, 0.85, 10)
shadowed(sh, lambda d, c: (text(d, 844, 182, 'INTERIOR', f('inter_m', 28), c or WHITE, 7, 'r'), text(d, 844, 224, 'BAZAR', f('inter_m', 28), c or BEIGE, 7, 'r'),
                           d.line((130, 1626, 200, 1626), fill=c or BEIGE, width=2), text(d, 222, 1600, '+91 97355 97366', f('inter_l', 40), c or WHITE, 2),
                           text(d, 130, 1666, 'GHOSH MARKET · DURGAPUR', f('inter_m', 28), c or BEIGE, 6)), blur=10, alpha=170)
r.layer(sh, 'chrome', st[1] - 0.3, st[7] + 0.4, anim='fade', fin=0.6, fout=0.5)
ti = canvas(); grad(ti, 900, 1700, 0, 180, (18, 12, 8))
shadowed(ti, lambda d, c: (text(d, W / 2, 1130, 'INTERIOR BAZAR', f('inter_m', 28), c or BEIGE, 9, 'm'), d.line((470, 1190, 610, 1190), fill=c or BEIGE, width=1),
                           text(d, W / 2, 1225, 'Design', f('italiana', 128), c or WHITE, 4, 'm'), text(d, W / 2, 1360, 'your calm.', f('italiana', 128), c or WHITE, 4, 'm')), blur=18, alpha=170)
r.layer(ti, 'title', 0, st[1] + 0.2, anim='up', fin=0.0, fout=0.45)
def chap(i, j, num, title, line, size=116):
    im = canvas()
    shadowed(im, lambda d, c: (text(d, 130, 1150, num, f('inter_m', 30), c or BEIGE, 8), text(d, 126, 1205, title, f('italiana', size), c or WHITE, 3),
                               text(d, 132, 1345, line, f('inter_l', 34), c or WHITE)), blur=16, alpha=170)
    r.layer(im, f'ch{i}', st[i] + 0.3, st[j] + 0.15, anim='up', fin=0.7, fout=0.45)
chap(1, 3, '01 — THE WALLS', 'Wall Panels', 'Fluted textures in warm wood tones.')
chap(3, 5, '02 — THE LIGHT', 'Curtains', 'Made to measure, floor to ceiling.')
im = canvas(); shadowed(im, lambda d, c: (text(d, W / 2, 1220, 'Fabric you', f('italiana', 108), c or WHITE, 3, 'm'), text(d, W / 2, 1338, 'can feel.', f('italiana', 108), c or WHITE, 3, 'm')), blur=16, alpha=170)
r.layer(im, 'fab', st[5] + 0.3, st[6] + 0.15, anim='up', fin=0.7, fout=0.45)
chap(6, 7, '03 — THE GROUND', 'Wooden Flooring', 'Natural grain. A lasting finish.', 104)
ec = Image.new('RGBA', (W, H), BEIGE + (246,)); d = ImageDraw.Draw(ec)
lg = logo('ib', w=200); place_logo(ec, lg, (W - lg.width) // 2, 380, 0.2, 10)
text(d, W / 2, 660, 'INTERIOR BAZAR', f('italiana', 100), BROWN, 8, 'm'); d.line((470, 800, 610, 800), fill=TAUPE, width=1)
text(d, W / 2, 835, 'CURTAINS · WALL PANELS · FLOORING', f('inter_m', 28), TAUPE, 6, 'm')
text(d, W / 2, 950, 'Visit our showroom', f('italiana', 72), BROWN, 2, 'm')
text(d, W / 2, 1060, 'GHOSH MARKET, BENACHITY, DURGAPUR', f('inter_l', 32), BROWN, 5, 'm')
d.rectangle((250, 1150, 830, 1262), outline=BROWN, width=2); text(d, W / 2, 1174, '+91 97355 97366', f('inter_m', 52), BROWN, 4, 'm')
text(d, W / 2, 1300, 'CALL FOR A HOME CONSULTATION', f('inter_m', 28), GREEN, 7, 'm')
r.layer(ec, 'end', st[7] + 0.35, dur, anim='up', fin=0.8, fout=0)
r.build(dict(src='ib_sheers', start=0, fade_out=2.4), grade='eq=contrast=1.05:saturation=0.9:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02')
if __name__ == '__main__':
    r.contact([1.2, 3.6, 6.2, 8.4, 10.6, 12.6, 15.3, 19], R + '/renders/weekly/ib/sheet.png', 180)
    r.finish(R + '/interior_bazar/IB_Weekly_Design_Your_Calm_Reel.mp4')
