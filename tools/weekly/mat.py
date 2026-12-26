# Majestic Andaman Travels - weekly remix "Andaman, your way" (Ocean Editorial, framed window)
import sys; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
TEAL = (0, 150, 170); DEEP = (3, 38, 52); SAND = (255, 214, 140); WHITE = (255, 255, 255)
PY, PH = 430, 985
P = dict(y=PY, h=PH, bg='0x032634')
EX = dict(crop='720:657:0:330', panel=P)     # Explore Andaman clip: footage window only (their bands/price left out)
IS = dict(crop='592:540:0:516', panel=P)     # island clip: below its burned-in captions
AN = dict(crop='720:657:0:300', panel=P)     # Andamans clip: below its location labels
r = Reel('MAT_Weekly', R + '/renders/weekly/mat')
shots = [dict(src='mat_island', a=3.1, b=5.3, **IS), dict(src='mat_andamans', a=3.3, b=5.0, **AN), dict(src='mat_explore', a=7.1, b=10.0, **EX),
         dict(src='mat_andamans', a=7.2, b=9.0, **AN), dict(src='mat_explore', a=10.2, b=13.3, **EX), dict(src='mat_andamans', a=10.2, b=12.0, **AN),
         dict(src='mat_island', a=15.1, b=16.45, **IS), dict(src='mat_island', a=16.5, b=18.85, spd=0.6, **IS)]
st, dur = r.plan(shots, ['slideleft', 'wipeleft', 'slideleft', 'wipeleft', 'slideleft', 'wipeleft', 'fade'])
fr = canvas(); d = ImageDraw.Draw(fr)
d.rectangle((0, 0, W, PY), fill=DEEP + (255,)); d.rectangle((0, PY + PH, W, H), fill=DEEP + (255,))
grad(fr, PY + PH - 420, PY + PH, 0, 190, (2, 20, 30), 1.4)
d.rectangle((0, PY - 3, W, PY), fill=SAND + (255,)); d.rectangle((0, PY + PH, W, PY + PH + 3), fill=SAND + (255,))
lg = logo('mat', w=420); place_logo(fr, lg, (W - lg.width) // 2, (PY - lg.height) // 2 + 10, 0.4)
text(d, W / 2, PY + PH + 45, 'CALL / WHATSAPP FOR PACKAGES', f('mont', 28), SAND, 5, 'm')
text(d, W / 2, PY + PH + 88, '+91 99332 47528', f('mont_xb', 62), WHITE, 0, 'm')
r.layer(fr, 'frame', 0, st[7] + 0.5, anim='none', fin=0.0, fout=0.5)
caps = [(0, 'ANDAMAN ISLANDS', 'Your island escape'), (1, 'WILD COASTLINE', 'Cliffs & hidden coves'), (2, 'HAVELOCK', 'Radhanagar sunsets'),
        (3, 'UNDER THE SEA', 'Scuba & snorkelling'), (4, 'NEIL ISLAND', 'The Natural Bridge'), (5, 'ON THE WATER', 'Parasailing & sports'), (6, 'UNTOUCHED', 'Mangroves & lagoons')]
for i, k, t in caps:
    im = canvas()
    shadowed(im, lambda d, c, k=k, t=t: (text(d, W / 2, PY + PH - 210, k, f('mont', 30), c or SAND, 10, 'm'), text(d, W / 2, PY + PH - 168, t, f('playfair', 80 if len(t) < 19 else 70), c or WHITE, 0, 'm')), blur=12, alpha=200)
    r.layer(im, f'cap{i}', st[i] + (0.15 if i == 0 else 0.35), st[i + 1] + 0.1, anim='up')
ec = Image.new('RGBA', (W, H), DEEP + (238,)); d = ImageDraw.Draw(ec)
lg = logo('mat', w=600); place_logo(ec, lg, (W - lg.width) // 2, 330, 0.3)
text(d, W / 2, 650, 'Your Andaman holiday,', f('playfair', 64), WHITE, 0, 'm'); text(d, W / 2, 730, 'planned end to end', f('playfair', 64), SAND, 0, 'm')
text(d, W / 2, 850, 'PORT BLAIR · HAVELOCK · NEIL ISLAND', f('mont', 30), WHITE, 3, 'm')
text(d, W / 2, 900, 'FLIGHTS · HOTELS · SIGHTSEEING · CAB · 24×7', f('mont', 28), WHITE, 2, 'm')
d.rounded_rectangle((200, 990, 880, 1100), radius=55, fill=TEAL + (255,)); text(d, W / 2, 1010, '+91 99332 47528', f('mont_xb', 58), WHITE, 0, 'm')
text(d, W / 2, 1130, 'CALL OR DM FOR PACKAGES', f('mont', 30), SAND, 6, 'm'); text(d, W / 2, 1185, 'www.majesticandamantravels.com', f('mont', 34), WHITE, 0, 'm')
r.layer(ec, 'end', st[7] + 0.4, dur, anim='up', fin=0.7, fout=0)
r.build(dict(src='mat_andamans', start=0, fade_out=2.2), grade='eq=contrast=1.05:saturation=1.1')
if __name__ == '__main__':
    r.contact([1.2, 2.4, 4.6, 6.2, 8.2, 10.2, 11.4, 14.0], R + '/renders/weekly/mat/sheet.png', 180)
    r.finish(R + '/mat/MAT_Weekly_Andaman_Your_Way_Reel.mp4')
