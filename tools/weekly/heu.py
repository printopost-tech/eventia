# Hic Et Ubique - weekly remix "Kashmir, together" (Sunny Postcard; logo alone, no white card)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
RED = (214, 40, 40); ORANGE = (247, 148, 29); WHITE = (255, 255, 255); INK = (40, 30, 30); SEA = (0, 140, 190)
KS = dict(crop='518:920:101:340')     # Kashmir clip: crop below its burned-in 'Kashmir' label
r = Reel('HEU_Weekly', R + '/renders/weekly/heu')
shots = [dict(src='heu_snow', a=0.0, b=2.4), dict(src='heu_kashmir', a=0.1, b=1.9, **KS), dict(src='heu_kashmir', a=3.9, b=5.8, **KS),
         dict(src='heu_kashmir', a=10.4, b=11.25, **KS), dict(src='heu_snow', a=5.0, b=7.4), dict(src='heu_kashmir', a=12.9, b=14.7, **KS),
         dict(src='heu_snow', a=9.0, b=12.7, spd=0.85)]
st, dur = r.plan(shots, ['circleopen', 'slideleft', 'slideleft', 'zoomin', 'slideright', 'fade'], td=0.4)
ch = canvas(); grad(ch, 0, 420, 150, 0, (5, 10, 20)); grad(ch, 1300, H, 0, 200, (10, 5, 5))
lg = logo('heu', w=560, whiten_dark=True); place_logo(ch, lg, (W - lg.width) // 2, 150, 0.85)
d = ImageDraw.Draw(ch); d.rounded_rectangle((190, 1560, 890, 1662), radius=51, fill=WHITE + (250,))
text(d, W / 2, 1572, 'BOOK NOW', f('poppins_sb', 22), RED, 6, 'm'); text(d, W / 2, 1598, '+91 82409 97561', f('poppins_sb', 44), INK, 1, 'm')
r.layer(ch, 'chrome', 0.0, st[6] + 0.4, anim='none', fin=0.0, fout=0.4)
caps = [(0, 'KASHMIR TOUR', 'Kashmir', 150), (1, 'PARADISE ON EARTH', 'Peaks in the clouds', 84), (2, 'SCENIC DRIVES', 'Mountain roads', 96),
        (3, 'CRYSTAL RIVERS', 'Turquoise water', 96), (4, 'WITH YOUR PEOPLE', 'Make memories', 96), (5, 'SNOW DAYS', 'Ride the snow', 100)]
for i, k, t, fs in caps:
    im = canvas()
    shadowed(im, lambda d, c, k=k, t=t, fs=fs: (text(d, W / 2, 1250, k, f('poppins_sb', 30), c or ORANGE, 9, 'm'), text(d, W / 2, 1275 if fs > 120 else 1295, t, f('pacifico', fs), c or WHITE, 0, 'm')), blur=14, alpha=200)
    r.layer(im, f'cap{i}', st[i] + (0.1 if i == 0 else 0.25), st[i + 1] + 0.1, anim='up')
ec = Image.new('RGBA', (W, H), (0, 0, 0, 150)); sh = canvas(); ImageDraw.Draw(sh).rounded_rectangle((80, 312, 1000, 1512), radius=30, fill=(0, 0, 0, 150))
ec.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); d = ImageDraw.Draw(ec); d.rounded_rectangle((80, 300, 1000, 1500), radius=30, fill=(255, 251, 244, 255))
for i, c in enumerate([RED, ORANGE, SEA]): d.rectangle((110, 330 + i * 10, 970, 340 + i * 10), fill=c + (255,))
lg = logo('heu', w=600); ec.alpha_composite(lg, ((W - lg.width) // 2, 390)); d = ImageDraw.Draw(ec)
text(d, W / 2, 620, 'Kashmir', f('pacifico', 130), RED, 0, 'm')
text(d, W / 2, 800, 'PARADISE ON EARTH, BEAUTIFULLY PLANNED', f('poppins_sb', 26), INK, 3, 'm'); d.line((440, 860, 640, 860), fill=ORANGE, width=3)
for j, t in enumerate(['Hotel & Accommodation', 'Food', 'Local Sightseeing']): text(d, W / 2, 890 + j * 58, t, f('poppins', 38), INK, 0, 'm')
d.rounded_rectangle((200, 1090, 880, 1200), radius=55, fill=RED + (255,)); text(d, W / 2, 1110, '+91 82409 97561', f('poppins_sb', 58), WHITE, 1, 'm')
text(d, W / 2, 1230, 'BOOK NOW · CALL OR WHATSAPP', f('poppins_sb', 28), RED, 4, 'm'); text(d, W / 2, 1300, 'Complete Tourism Solution', f('pacifico', 48), SEA, 0, 'm')
d.ellipse((815, 1375, 965, 1485), outline=ORANGE, width=4); d.text((890, 1415), 'KASHMIR', font=f('poppins_sb', 22), fill=ORANGE, anchor='mm'); d.text((890, 1450), '✦ HEU ✦', font=f('dejavu', 20), fill=ORANGE, anchor='mm')
r.layer(ec, 'end', st[6] + 0.3, dur, anim='up', fin=0.6, fout=0)
r.build(dict(src='heu_kashmir', start=0, fade_out=2.0), grade='eq=contrast=1.05:saturation=1.08')
if __name__ == '__main__':
    r.contact([1.2, 2.8, 4.6, 5.9, 7.3, 9.0, 11.8], R + '/renders/weekly/heu/sheet.png', 190)
    r.finish(R + '/heu/HEU_Weekly_Kashmir_Together_Reel.mp4')
