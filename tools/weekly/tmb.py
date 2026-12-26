# TripMyBudget - weekly remix "Where to next?" Bangkok · Vietnam · Kerala (Boarding Pass)
import sys, hashlib; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
ORANGE = (242, 106, 33); BLUE = (29, 58, 138); WHITE = (255, 255, 255); INK = (22, 28, 45); GREY = (120, 128, 145)
r = Reel('TMB_Weekly', R + '/renders/weekly/tmb')
shots = [dict(src='tmb_bangkok', a=1.6, b=4.4), dict(src='tmb_bangkok', a=13.9, b=16.0), dict(src='tmb_bangkok', a=21.2, b=23.4),
         dict(src='tmb_vietnam', a=4.0, b=4.9), dict(src='tmb_vietnam', a=21.2, b=22.1), dict(src='tmb_vietnam', a=24.2, b=26.1),
         dict(src='tmb_kerala', a=7.4, b=10.0, crop='506:900:107:0'), dict(src='tmb_kerala', a=21.9, b=24.0, crop='484:860:118:420'),
         dict(src='tmb_kerala', a=0.5, b=4.5, spd=0.8, crop='495:880:112:400')]
st, dur = r.plan(shots, ['slideleft', 'fade', 'slideleft', 'cut', 'cut', 'slideleft', 'fade', 'fade'], td=0.4)
def shadow(im, box, rad):
    s_ = canvas(); x0, y0, x1, y1 = box; ImageDraw.Draw(s_).rounded_rectangle((x0, y0 + 10, x1, y1 + 10), radius=rad, fill=(0, 0, 0, 110)); im.alpha_composite(s_.filter(ImageFilter.GaussianBlur(16)))
def ticket(im, box, stub=150, rad=26):
    x0, y0, x1, y1 = box; shadow(im, box, rad); d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, radius=rad, fill=WHITE + (255,)); d.rounded_rectangle((x0, y0, x0 + stub, y1), radius=rad, fill=ORANGE + (255,)); d.rectangle((x0 + stub - rad, y0, x0 + stub, y1), fill=ORANGE + (255,))
    for y in range(y0 + 16, y1 - 10, 22): d.ellipse((x0 + stub - 4, y, x0 + stub + 4, y + 8), fill=(225, 228, 235, 255))
    return d
plane = lambda d, x, y, s, c: d.text((x, y), '✈', font=f('dejavu', s), fill=c, anchor='mm')
ch = canvas(); grad(ch, 0, 330, 150, 0, (5, 12, 30))
lg = logo('tmb', w=360, whiten_blue=True); place_logo(ch, lg, (W - lg.width) // 2, 160)
d = ticket(ch, (70, 1540, 1010, 1680), 130); plane(d, 135, 1610, 64, WHITE)
d.text((235, 1556), 'BOOK NOW · CALL / WHATSAPP', font=f('jb_r', 24), fill=GREY); d.text((235, 1590), '+91 70014 55072', font=f('outfit', 62), fill=BLUE)
r.layer(ch, 'chrome', st[1] - 0.3, st[8] + 0.4, anim='fade', fin=0.4, fout=0.4)
ti = canvas(); lg2 = logo('tmb', w=440, whiten_blue=True); place_logo(ti, lg2, (W - lg2.width) // 2, 420)
shadowed(ti, lambda d, c: (text(d, W / 2, 1040, 'BANGKOK · VIETNAM · KERALA', f('jb', 32), c or ORANGE, 4, 'm'), text(d, W / 2, 1090, 'Where to', f('outfit', 150), c or WHITE, 0, 'm'), text(d, W / 2, 1250, 'next?', f('outfit', 150), c or WHITE, 0, 'm')), blur=16, alpha=210)
r.layer(ti, 'title', 0, st[1] + 0.15, anim='up', fin=0.0, fout=0.3)
for key, i, j, code, title, sub in [('bkk', 1, 3, 'BKK', 'BANGKOK', 'TEMPLES · RIVER NIGHTS'), ('vnm', 3, 6, 'VNM', 'VIETNAM', 'HA LONG BAY · HOI AN'), ('ker', 6, 8, 'KER', 'KERALA', 'BACKWATERS · WILDLIFE')]:
    im = canvas(); x0, y0, x1, y1 = 70, 1300, 1010, 1490; d = ticket(im, (x0, y0, x1, y1), 170)
    d.text((x0 + 85, y0 + 50), code, font=f('jb', 40), fill=WHITE, anchor='mm'); plane(d, x0 + 85, y0 + 120, 54, WHITE)
    d.text((x0 + 210, y0 + 26), 'DESTINATION', font=f('jb_r', 24), fill=GREY); d.text((x0 + 206, y0 + 46), title, font=f('outfit', 90), fill=INK); d.text((x0 + 210, y0 + 150), sub, font=f('jb_r', 24), fill=ORANGE)
    r.layer(im, key, st[i] + 0.25, st[j] + 0.1, anim='right')
ec = Image.new('RGBA', (W, H), BLUE + (225,)); d = ImageDraw.Draw(ec)
bx = (80, 330, 1000, 1560); shadow(ec, bx, 34); d = ImageDraw.Draw(ec); d.rounded_rectangle(bx, radius=34, fill=WHITE + (255,))
d.rounded_rectangle((80, 330, 1000, 470), radius=34, fill=ORANGE + (255,)); d.rectangle((80, 430, 1000, 470), fill=ORANGE + (255,))
d.text((540, 400), 'BOARDING PASS', font=f('jb', 44), fill=WHITE, anchor='mm')
lg3 = logo('tmb', w=500); ec.alpha_composite(lg3, ((W - lg3.width) // 2, 500)); d = ImageDraw.Draw(ec)
d.text((200, 760), 'FROM', font=f('jb_r', 26), fill=GREY); d.text((880, 760), 'TO', font=f('jb_r', 26), fill=GREY, anchor='ra')
d.text((200, 795), 'INDIA', font=f('outfit', 72), fill=INK); d.text((880, 805), 'YOUR PICK', font=f('outfit', 56), fill=INK, anchor='ra'); plane(d, 560, 840, 70, ORANGE)
d.text((200, 880), 'Your city', font=f('jb_r', 24), fill=GREY); d.text((880, 880), 'Bangkok · Vietnam · Kerala', font=f('jb_r', 24), fill=GREY, anchor='ra')
for x in range(120, 960, 26): d.line((x, 945, x + 12, 945), fill=(200, 205, 215), width=3)
d.text((540, 985), 'FLIGHTS · HOTELS · SIGHTSEEING', font=f('outfit', 36), fill=BLUE, anchor='ma')
d.text((540, 1035), 'Domestic & international packages', font=f('jb_r', 26), fill=GREY, anchor='ma')
d.rounded_rectangle((170, 1110, 910, 1230), radius=60, fill=ORANGE + (255,)); d.text((540, 1170), '+91 70014 55072', font=f('outfit', 64), fill=WHITE, anchor='mm')
d.text((540, 1262), 'BOOK NOW', font=f('jb', 30), fill=BLUE, anchor='ma'); d.text((540, 1310), 'tripmybudget.com', font=f('outfit_r', 40), fill=INK, anchor='ma')
hb = hashlib.md5(b'tmb-weekly').digest() * 4; x = 250
for i, v in enumerate(hb):
    w_ = 2 + (v % 4)
    if x + w_ > 830: break
    if i % 2 == 0: d.rectangle((x, 1390, x + w_, 1500), fill=INK)
    x += w_ + 2
r.layer(ec, 'end', st[8] + 0.35, dur, anim='up', fin=0.6, fout=0)
r.build(dict(src='tmb_bangkok', start=0, fade_out=2.2), grade='eq=contrast=1.05:saturation=1.08')
if __name__ == '__main__':
    r.contact([1.3, 3.4, 5.2, 7.1, 8.4, 9.8, 11.6, 14.0, 18.0], R + '/renders/weekly/tmb/sheet.png', 165)
    r.finish(R + '/tmb/TMB_Weekly_Where_To_Next_Reel.mp4')
