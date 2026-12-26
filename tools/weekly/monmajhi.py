# Monmajhi Travel Club - weekly remix "Journeys of the Northeast" (Travel Journal style)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
GREEN = (31, 61, 43); CREAM = (244, 236, 216); GOLD = (201, 162, 74); MAROON = (122, 31, 43); WHITE = (255, 255, 255)
NAG = 'delogo=x=300:y=964:w=148:h=30'          # removes the creator watermark on the Nagaland clip
NAGC = '551:980:84:300'                         # crop clear of its burned-in title
r = Reel('Monmajhi_Weekly', R + '/renders/weekly/monmajhi')
shots = [dict(src='mon_arunachal', a=26.1, b=28.6),
         dict(src='mon_nagaland', a=10.2, b=13.2, pre=NAG, crop=NAGC),
         dict(src='mon_arunachal', a=0.2, b=2.9),
         dict(src='mon_nagaland', a=19.2, b=22.4, pre=NAG, crop=NAGC),
         dict(src='mon_arunachal', a=21.0, b=23.4),
         dict(src='mon_nagaland', a=3.2, b=6.0, pre=NAG, crop=NAGC),
         dict(src='mon_arunachal', a=18.3, b=20.9),
         dict(src='mon_arunachal', a=3.0, b=5.8, spd=0.7)]
st, dur = r.plan(shots, ['slideleft', 'circleopen', 'slideright', 'wipeup', 'smoothleft', 'zoomin', 'fade'])

def badge(im, cx, cy, w):
    lg = logo('monmajhi', w=w)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((cx - w // 2, cy - w // 2 + 8, cx + w // 2, cy + w // 2 + 8), fill=(0, 0, 0, 130))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); im.alpha_composite(lg, (cx - w // 2, cy - w // 2))

# chrome: badge + name top-left, cream booking strip low
ch = canvas(); grad(ch, 0, 360, 170, 0, (12, 26, 18)); grad(ch, 1150, 1560, 0, 200, (12, 26, 18))
badge(ch, 200, 330, 170)
shadowed(ch, lambda d, c: (text(d, 305, 282, 'MONMAJHI', f('cinzel', 46), c or CREAM, 4), text(d, 307, 340, 'Travel Club', f('lora_it', 36), c or CREAM)), blur=10)
d = ImageDraw.Draw(ch); d.rectangle((0, 1560, W, 1680), fill=CREAM + (245,)); d.rectangle((0, 1560, W, 1566), fill=GOLD + (255,))
text(d, W / 2, 1578, 'BOOK YOUR SEAT', f('poppins_sb', 26), MAROON, 6, 'm'); text(d, W / 2, 1612, '79805 74686  ·  91433 04651', f('poppins_sb', 44), GREEN, 0, 'm')
r.layer(ch, 'chrome', st[1], st[7] + 0.4, anim='fade', fin=0.5, fout=0.4)

# opening title
ti = canvas(); grad(ti, 900, 1700, 0, 190, (12, 26, 18)); badge(ti, W // 2, 520, 230)
shadowed(ti, lambda d, c: (text(d, W / 2, 1060, 'MONMAJHI PRESENTS', f('poppins_sb', 28), c or GOLD, 8, 'm'),
                           text(d, W / 2, 1105, 'THE NORTHEAST', f('cinzel', 104), c or WHITE, 6, 'm'),
                           text(d, W / 2, 1240, 'journeys worth taking', f('lora_it', 50), c or CREAM, 0, 'm')), blur=16, alpha=220)
r.layer(ti, 'title', 0.0, st[1] + 0.2, anim='none', fin=0.0, fout=0.35)

caps = [(1, 'NAGALAND', 'Cherry Blossoms', 'Kohima hills'), (2, 'ARUNACHAL', 'Nuranang Falls', 'Near Tawang'),
        (3, 'NAGALAND', 'Warrior Dances', 'Hornbill Festival'), (4, 'ARUNACHAL', 'Madhuri Lake', 'High-altitude lakes'),
        (5, 'NAGALAND', 'Naga Morungs', 'Kisama Heritage Village'), (6, 'ARUNACHAL', 'Monasteries', 'Buddhist heritage')]
for i, tag, title, sub in caps:
    im = canvas(); dd = ImageDraw.Draw(im)
    w_ = tw(dd, tag, f('poppins_sb', 26), 4) + 40
    dd.rounded_rectangle((120, 1290, 120 + w_, 1336), radius=8, fill=MAROON + (235,)); text(dd, 140, 1294, tag, f('poppins_sb', 26), CREAM, 4)
    def dr(d, c, title=title, sub=sub):
        d.rectangle((120, 1356, 128, 1470), fill=c or GOLD); text(d, 152, 1352, title.upper(), f('cinzel', 70 if len(title) < 15 else 62), c or WHITE, 2)
        text(d, 154, 1438, sub, f('lora_it', 34), c or CREAM)
    shadowed(im, dr, blur=12, alpha=210)
    r.layer(im, f'cap{i}', st[i] + 0.25, st[i + 1] + 0.1, anim='left')

# end card: cream paper
ec = Image.new('RGBA', (W, H), CREAM + (246,)); d = ImageDraw.Draw(ec)
d.rectangle((60, 300, W - 60, 1690), outline=GOLD + (255,), width=3); d.rectangle((74, 314, W - 74, 1676), outline=GOLD + (150,), width=1)
badge(ec, W // 2, 470, 230)
text(d, W / 2, 612, 'GROUP TOURS', f('poppins_sb', 30), MAROON, 10, 'm')
text(d, W / 2, 660, 'THE NORTHEAST', f('cinzel', 92), GREEN, 4, 'm')
text(d, W / 2, 780, 'Arunachal · Nagaland · Assam & more', f('lora_it', 44), GREEN, 0, 'm')
d.line((400, 865, 680, 865), fill=GOLD, width=3)
text(d, W / 2, 900, 'Organised group tours from Kolkata', f('lora', 44), MAROON, 0, 'm')
text(d, W / 2, 975, 'Call for dates & package prices', f('poppins', 34), GREEN, 0, 'm')
d.rounded_rectangle((150, 1060, 930, 1250), radius=26, fill=GREEN + (255,))
text(d, W / 2, 1078, 'BOOK NOW', f('poppins_sb', 28), GOLD, 8, 'm')
text(d, W / 2, 1120, '79805 74686  ·  91433 04651', f('poppins_sb', 46), CREAM, 0, 'm')
text(d, W / 2, 1184, '90733 55419', f('poppins_sb', 46), CREAM, 0, 'm')
text(d, W / 2, 1300, 'B/11 Baghajatin Colony, Kolkata – 92', f('lora', 36), GREEN, 0, 'm')
text(d, W / 2, 1360, 'Limited seats', f('lora_it', 38), MAROON, 0, 'm')
r.layer(ec, 'end', st[7] + 0.35, dur, anim='up', fin=0.7, fout=0)

r.build(dict(src='mon_arunachal', start=0, fade_out=2.2))
if __name__ == '__main__':
    r.contact([1.2, 4, 7, 10, 13, 16, 19.5], R + '/renders/weekly/monmajhi/sheet.png')
    r.finish(R + '/monmajhi/Monmajhi_Weekly_Northeast_Reel.mp4')
