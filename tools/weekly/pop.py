# POP Agency - weekly showreel: this week's client reels in a phone frame, one per bar (Pop Kinetic)
import sys, subprocess; sys.path.insert(0, '/home/user/eventia/tools/weekly')
from remix import *
BLUE = (0, 87, 255); INK = (6, 26, 92); ICE = (214, 226, 255); WHITE = (255, 255, 255)
D = R + '/renders/weekly/pop'; BAR = 4 * 60 / 112; DUR = 27.3
PX, PY, PW, PH = 250, 470, 580, 1031            # phone screen
REELS = [('monmajhi/Monmajhi_Weekly_Northeast_Reel.mp4', 9.5, 'Monmajhi Travel Club'), ('bmk/BMK_Weekly_Stone_Up_Close_Reel.mp4', 5.2, 'BMK Marble & Tiles'),
         ('interior_bazar/IB_Weekly_Design_Your_Calm_Reel.mp4', 3.3, 'Interior Bazar'), ('oasis/Divine_Oasis_Weekly_NewYear_Teaser.mp4', 5.0, 'The Divine Oasis Resort'),
         ('mat/MAT_Weekly_Andaman_Your_Way_Reel.mp4', 5.4, 'Majestic Andaman Travels'), ('ranar/Ranar_Weekly_Northeast_Calling_Reel.mp4', 8.6, 'Ranar Special'),
         ('heu/HEU_Weekly_Kashmir_Together_Reel.mp4', 7.2, 'Hic Et Ubique'), ('tmb/TMB_Weekly_Where_To_Next_Reel.mp4', 8.4, 'TripMyBudget')]
r = Reel('POP_Weekly', D)
# background + phone frame
bg = Image.new('RGBA', (W, H), BLUE + (255,)); d = ImageDraw.Draw(bg)
import numpy as np
yy, xx = np.mgrid[0:H, 0:W]; rr = np.clip(np.sqrt(((xx - 540) / 950.0) ** 2 + ((yy - 860) / 1250.0) ** 2), 0, 1)[..., None]
c0 = np.array([40, 120, 255.0]); c1 = np.array([0, 52, 190.0]); bg = Image.fromarray((c0 * (1 - rr) + c1 * rr).astype(np.uint8), 'RGB').convert('RGBA')
for (x, y, w, h, c) in [(-300, 220, 760, 700, (255, 255, 255, 22)), (660, 1240, 640, 660, (6, 26, 92, 55))]:
    blob = canvas(); ImageDraw.Draw(blob).ellipse((x, y, x + w, y + h), fill=c); bg.alpha_composite(blob.filter(ImageFilter.GaussianBlur(60)))
bg.convert('RGB').save(D + '/bg.png')
bgp = bg.copy(); sh = canvas(); ImageDraw.Draw(sh).rounded_rectangle((PX - 22, PY - 4, PX + PW + 22, PY + PH + 40), radius=70, fill=(0, 10, 50, 150)); bgp.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26))); bgp.convert('RGB').save(D + '/bg_phone.png')
fr = canvas(); d = ImageDraw.Draw(fr)
d = ImageDraw.Draw(fr); d.rounded_rectangle((PX - 22, PY - 22, PX + PW + 22, PY + PH + 22), radius=70, outline=INK + (255,), width=22)
d.rounded_rectangle((PX + PW // 2 - 70, PY - 8, PX + PW // 2 + 70, PY + 26), radius=17, fill=INK + (255,))
fr.save(D + '/frame.png')
mask = Image.new('L', (PW, PH), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, PW - 1, PH - 1), radius=48, fill=255); mask.save(D + '/mask.png')
# text layers
def lay(key, t0, t1, fn, anim='up', fout=0.25):
    im = canvas(); shadowed(im, fn, blur=10, alpha=90); r.layer(im, key, t0, t1, anim=anim, fin=0.35, fout=fout)
lay('i1', 0.1, 2 * BAR - 0.1, lambda d, c: (text(d, W / 2, 760, 'THIS WEEK AT', f('outfit_r', 40), c or ICE, 10, 'm'), place_logo(canvas(), logo('pop', w=10), 0, 0) if False else None,
     text(d, W / 2, 820, 'Reels', f('outfit', 190), c or WHITE, 0, 'm'), text(d, W / 2, 1010, 'that pop.', f('outfit', 150), c or WHITE, 0, 'm')))
lg = logo('pop', w=150); top = canvas(); place_logo(top, lg, (W - lg.width) // 2, 150, 0.3); r.layer(top, 'top', 0, 10 * BAR, anim='none', fin=0, fout=0.3)
for i, (_, _, name) in enumerate(REELS):
    t0 = (2 + i) * BAR
    lay(f'n{i}', t0 + 0.08, t0 + BAR - 0.05, lambda d, c, name=name, i=i: (text(d, W / 2, 1560, f'{i + 1:02d} / 08', f('outfit_r', 30), c or ICE, 6, 'm'), text(d, W / 2, 1605, name, f('outfit', 56), c or WHITE, 0, 'm')), anim='right', fout=0.12)
lay('o1', 10 * BAR + 0.3, DUR, lambda d, c: (text(d, W / 2, 1040, 'Your brand could be next.', f('outfit_r', 50), c or ICE, 0, 'm'), text(d, W / 2, 1125, 'SOCIAL · DESIGN · VIDEO · WEB', f('outfit_r', 30), c or WHITE, 6, 'm')), fout=0)
end = canvas(); lg2 = logo('pop', w=480); place_logo(end, lg2, (W - lg2.width) // 2, 440, 0.25)
dd = ImageDraw.Draw(end); dd.rounded_rectangle((260, 1200, 820, 1306), radius=53, fill=WHITE + (255,)); text(dd, W / 2, 1222, '+91 93328 01110', f('outfit', 56), BLUE, 0, 'm')
text(dd, W / 2, 1340, 'printopost.com', f('outfit_r', 40), WHITE, 0, 'm'); r.layer(end, 'end', 10 * BAR, DUR, anim='up', fin=0.5, fout=0)
# video: phone screen plays the 8 reels, one per bar, hard cuts on the bar line
ins = ['-loop', '1', '-t', str(DUR), '-i', D + '/bg.png', '-loop', '1', '-t', str(DUR), '-i', D + '/bg_phone.png']
fc = [f"[0]format=yuv420p,fps=30[bg0];[1]format=yuv420p,fps=30[bg1];[bg0][bg1]overlay=0:0:enable='between(t,{2 * BAR - 0.3:.3f},{10 * BAR:.3f})'[bg]"]
for i, (p, ss, _) in enumerate(REELS):
    ins += ['-ss', str(ss), '-t', f'{BAR:.4f}', '-i', R + '/' + p]
    fc.append(f'[{i + 2}:v]fps=30,trim=duration={BAR:.4f},setpts=PTS-STARTPTS,scale={PW}:{PH},setsar=1[c{i}]')
fc.append(''.join(f'[c{i}]' for i in range(8)) + 'concat=n=8:v=1:a=0,format=rgba[ph]')
k = len(REELS) + 2
ins += ['-loop', '1', '-i', D + '/mask.png', '-loop', '1', '-t', str(DUR), '-i', D + '/frame.png']
fc.append(f'[{k}]format=gray,fps=30[mk];[ph][mk]alphamerge,setpts=PTS+{2 * BAR:.4f}/TB[phm]')
fc.append(f"[bg][phm]overlay={PX}:{PY}:enable='between(t,{2 * BAR:.3f},{10 * BAR:.3f})':eof_action=pass:repeatlast=0[v0]")
# phone slides up into view at bar 2 and away at bar 10
fc.append(f"[{k + 1}]format=rgba,fade=in:st={2 * BAR - 0.3:.3f}:d=0.3:alpha=1,fade=out:st={10 * BAR - 0.3:.3f}:d=0.3:alpha=1[fr]")
fc.append(f"[v0][fr]overlay=0:0:enable='between(t,{2 * BAR - 0.3:.3f},{10 * BAR:.3f})'[v1]")
last = 'v1'; n = k + 2
for j, L_ in enumerate(r.layers):
    ins += ['-loop', '1', '-t', str(DUR), '-i', L_['png']]
    a, b = L_['t0'], L_['t1']; ch = f"[{n + j}]format=rgba" + (f",fade=in:st={a:.3f}:d={L_['fin']}:alpha=1" if L_['fin'] else '') + (f",fade=out:st={b - L_['fout']:.3f}:d={L_['fout']}:alpha=1" if L_['fout'] and b < DUR - 0.05 else '')
    fc.append(ch + f'[o{j}]'); e = f"pow(1-min(1,(t-{a:.3f})/0.5),3)"
    xy = {'up': f"0:'70*{e}'", 'right': f"'90*{e}':0"}.get(L_['anim'], '0:0')
    fc.append(f"[{last}][o{j}]overlay={xy}:enable='between(t,{a:.3f},{b:.3f})'[m{j}]"); last = f'm{j}'
fc.append(f'[{last}]fade=out:st={DUR - 0.5}:d=0.5,format=yuv420p[out]')
ins += ['-i', D + '/music.wav']; fc.append(f'[{n + len(r.layers)}:a]atrim=0:{DUR},asetpts=PTS-STARTPTS[aout]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', '[out]', '-map', '[aout]', '-t', str(DUR), '-c:v', 'libx264', '-crf', '19',
                '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', D + '/POP_Weekly_raw.mp4'], check=True)
r.dur = DUR
r.contact([1.5, 5.0, 7.5, 11.5, 16.0, 20.0, 24.0, 26.5], D + '/sheet.png', 170)
r.finish(R + '/pop/POP_Weekly_Showreel.mp4')
