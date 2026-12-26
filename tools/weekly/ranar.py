# Ranar Special - weekly remix "The Northeast is calling" (Bold Adventure)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
SAFF = (255, 153, 51); CHAR = (24, 24, 28); WHITE = (255, 255, 255)
AR = dict(crop='612:1088:54:0')         # Arunachal clip: crop off the third-party watermark strip (shots used are after its title)
KA = dict(crop='557:990:82:290')        # Kamakhya clip: crop off its burned-in label
r = Reel('Ranar_Weekly', R + '/renders/weekly/ranar')
shots = [dict(src='ranar_flags', a=0.5, b=3.5), dict(src='ranar_trail', a=1.0, b=3.6), dict(src='ranar_arunachal', a=32.6, b=35.4, **AR),
         dict(src='ranar_arunachal', a=22.4, b=25.0, **AR), dict(src='ranar_kamakhya', a=13.5, b=16.0, **KA), dict(src='ranar_arunachal', a=13.0, b=15.6, **AR),
         dict(src='ranar_trail', a=6.0, b=10.8, spd=0.8)]
st, dur = r.plan(shots, ['slideup', 'zoomin', 'slideleft', 'wipeup', 'slideright', 'fade'], td=0.4)
ch = canvas(); grad(ch, 0, 360, 200, 0, (10, 10, 12)); grad(ch, 1150, 1700, 0, 215, (10, 10, 12))
lg = logo('ranar', w=250); place_logo(ch, lg, 80, 150, 0.7)
d = ImageDraw.Draw(ch); d.rectangle((80, 1560, 1000, 1680), fill=CHAR + (235,)); d.rectangle((80, 1560, 100, 1680), fill=SAFF + (255,))
text(d, 130, 1576, 'BOOK NOW · CALL', f('mont', 26), SAFF, 4); text(d, 130, 1608, '+91 87775 62733', f('mont_xb', 56), WHITE)
r.layer(ch, 'chrome', 0.0, st[6] + 0.4, anim='none', fin=0.0, fout=0.4)
caps = [(0, 'ARUNACHAL · ASSAM', 'THE NORTHEAST', 'IS CALLING'), (1, 'HIGH TRAILS', 'WALK THE', 'MOUNTAINS'), (2, 'ARUNACHAL', 'ROARING', 'WATERFALLS'),
        (3, 'BUDDHIST HERITAGE', 'GOLDEN', 'PAGODAS'), (4, 'GUWAHATI', 'MAA', 'KAMAKHYA'), (5, 'ARUNACHAL', 'LAKESIDE', 'VALLEYS')]
for i, k, l1, l2 in caps:
    im = canvas(); dd = ImageDraw.Draw(im)
    w_ = tw(dd, k, f('mont', 28), 5) + 40
    dd.rectangle((80, 1196, 80 + w_, 1242), fill=SAFF + (255,)); text(dd, 100, 1203, k, f('mont', 28), CHAR, 5)
    fs = 104 if max(len(l1), len(l2)) < 12 else 92
    shadowed(im, lambda d, c, l1=l1, l2=l2, fs=fs: (text(d, 76, 1262, l1, f('mont_xb', fs), c or WHITE, 2), text(d, 76, 1376, l2, f('mont_xb', fs), c or SAFF, 2)), blur=14, alpha=170)
    r.layer(im, f'cap{i}', st[i] + (0.1 if i == 0 else 0.3), st[i + 1] + 0.1, anim='left')
ec = Image.new('RGBA', (W, H), CHAR + (236,)); d = ImageDraw.Draw(ec)
lg = logo('ranar', w=420); place_logo(ec, lg, (W - lg.width) // 2, 290, 0.6)
text(d, W / 2, 540, 'GROUP TOURS FROM KOLKATA', f('mont', 32), SAFF, 7, 'm')
text(d, W / 2, 600, 'ARUNACHAL &', f('mont_xb', 84), WHITE, 2, 'm'); text(d, W / 2, 700, 'KAZIRANGA', f('mont_xb', 84), SAFF, 4, 'm')
rs, num = f('noto_b', 64), f('mont_xb', 84)
def price(y, label, amt):
    text(d, W / 2, y, label, f('mont', 28), WHITE, 5, 'm')
    w1 = d.textlength('₹', font=rs) + 8; w2 = d.textlength(amt, font=num); x0 = (W - w1 - w2) / 2
    d.text((x0, y + 52), '₹', font=rs, fill=WHITE); d.text((x0 + w1, y + 40), amt, font=num, fill=WHITE)
price(820, '10 NIGHTS / 11 DAYS · PER PERSON', '22,500')
price(990, 'GUWAHATI & MAA KAMAKHYA · PER PERSON', '16,500')
d.rectangle((150, 1160, 930, 1280), fill=SAFF + (255,)); text(d, W / 2, 1178, '+91 87775 62733', f('mont_xb', 64), CHAR, 0, 'm')
text(d, W / 2, 1310, 'BOOK NOW · CALL OR WHATSAPP', f('mont', 30), WHITE, 4, 'm'); text(d, W / 2, 1365, 'ranarspecials.in', f('mont', 38), SAFF, 0, 'm')
r.layer(ec, 'end', st[6] + 0.35, dur, anim='up', fin=0.6, fout=0)
r.build(dict(src='ranar_arunachal', start=7.0, fade_out=2.2), grade='eq=contrast=1.06:saturation=1.1')
if __name__ == '__main__':
    r.contact([1.3, 3.6, 6.3, 8.6, 10.8, 13.0, 17.0], R + '/renders/weekly/ranar/sheet.png', 190)
    r.finish(R + '/ranar/Ranar_Weekly_Northeast_Calling_Reel.mp4')
