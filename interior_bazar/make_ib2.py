# Interior Bazar – "Quiet Luxury" style (Italiana + Inter Light; beige/taupe/brown/muted green)
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; T=R+'/renders/ib2/'; O=T+'ov/'; os.makedirs(O,exist_ok=True)
IT=R+'/renders/ib/fonts/Italiana-Regular.ttf'; IL='/usr/share/fonts/opentype/inter/Inter-Light.otf'; IM='/usr/share/fonts/opentype/inter/Inter-Medium.otf'; IX='/usr/share/fonts/opentype/inter/Inter-ExtraLight.otf'
W,H=1080,1920; BEIGE=(239,231,220); TAUPE=(138,122,106); BROWN=(74,52,38); GREEN=(111,125,92); WHITE=(255,255,255)
f=lambda p,s: ImageFont.truetype(p,s)
def sp(d,x,y,t,font,fill,s=0,anchor='l'):
    w=sum(d.textlength(c,font=font) for c in t)+s*(len(t)-1)
    x = x-w/2 if anchor=='m' else (x-w if anchor=='r' else x)
    for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+s
def soft(im,fn,blur=14,a=150):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
def grad(im,y0,y1,a0,a1,col=(20,14,10)):
    d=ImageDraw.Draw(im)
    for y in range(y0,y1): d.line([(0,y),(W,y)],fill=col+(int(a0+(a1-a0)*(y-y0)/max(1,y1-y0)),))
logo=Image.open(R+'/footage/ib/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def L(w): return logo.resize((w,w*logo.height//logo.width),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))

# timeline: (file, in, out) – joined with 0.6 s dissolves
SRCS={'b':T+'b_clean.mp4','a':T+'a_clean.mp4','v3':R+'/footage/ib/v3.mp4'}
CL=[('b',0.3,2.3),('b',2.5,4.6),('b',5.0,8.0),('b',8.5,11.4),('a',0.3,4.4),('a',6.0,9.4),('a',10.3,13.8),('v3',2.4,5.4),('v3',5.4,8.6),('v3',6.5,9.0)]
SPD=[1,1,1,1,1,1,1.3,1,1,2.0]
XF=0.6
starts=[0]
for i,(n,a,b) in enumerate(CL[:-1]): starts.append(starts[-1]+(b-a)*SPD[i]-XF)
DUR=round(starts[-1]+(CL[-1][2]-CL[-1][1])*SPD[-1],3)

# chrome: logo top-right + wordmark, phone low
hd=Image.new('RGBA',(W,H),(0,0,0,0)); grad(hd,0,460,195,0); grad(hd,1050,H,0,215)
lg=L(120); 
def logo_sh(im,lg,xy):
    s=Image.new('RGBA',im.size,(0,0,0,0)); m=Image.new('RGBA',lg.size,(255,255,255,0)); m.putalpha(lg.getchannel('A').point(lambda v:int(v*0.85)))
    s.alpha_composite(m,xy); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(lg,xy)
logo_sh(hd,lg,(870,250))
soft(hd,lambda d,c: sp(d,840,300,'INTERIOR',f(IM,26),c or WHITE,8,'r'))
soft(hd,lambda d,c: sp(d,840,336,'BAZAR',f(IL,26),c or BEIGE,8,'r'))
def ph(d,c):
    d.line((120,1586,200,1586),fill=c or BEIGE,width=2)
    sp(d,220,1566,'+91 97355 97366',f(IM,40),c or WHITE,3); sp(d,120,1620,'GHOSH MARKET · BENACHITY · DURGAPUR',f(IL,22),c or BEIGE,4)
soft(hd,ph,blur=10); hd.save(O+'hdr.png')

# intro line + chapters
intro=Image.new('RGBA',(W,H),(0,0,0,0))
soft(intro,lambda d,c:(sp(d,W/2,830,'Crafted',f(IT,120),c or WHITE,4,'m'),sp(d,W/2,960,'for calm.',f(IT,120),c or WHITE,4,'m')),blur=18,a=170)
intro.save(O+'intro.png')
CH=[('01','Wall Panels','FLUTED PVC · WARM WOOD TONES'),('02','Curtains','SHEERS · BLACKOUTS'),('03','Wooden Flooring','NATURAL GRAIN · LASTING FINISH')]
for i,(n,t,s) in enumerate(CH):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,n=n,t=t,s=s):
        sp(d,120,1150,n,f(IX,64),c or BEIGE,6); d.line((230,1192,330,1192),fill=c or BEIGE,width=2)
        sp(d,116,1240,t,f(IT,108 if len(t)<12 else 92),c or WHITE,3); sp(d,122,1385,s,f(IL,24),c or BEIGE,5)
    soft(im,dr,blur=16,a=170); im.save(O+f'ch{i}.png')
# chapter windows (absolute): panels clip1(after intro), curtains clip2-3, floor clip4
win=[(2.9,starts[4]-0.1),(starts[4]+0.4,starts[7]-0.1),(starts[7]+0.4,starts[9]-0.1)]

# end card: beige paper
ec=Image.new('RGBA',(W,H),BEIGE+(250,)); d=ImageDraw.Draw(ec)
ec.alpha_composite(L(230),((W-230)//2,420))
sp(d,W/2,700,'INTERIOR BAZAR',f(IT,96),BROWN,6,'m')
d.line((470,830,610,830),fill=TAUPE,width=2)
sp(d,W/2,870,'CURTAINS  ·  WALL PANELS  ·  WOODEN FLOORING',f(IM,24),TAUPE,4,'m')
sp(d,W/2,990,'Visit our showroom',f(IT,64),BROWN,2,'m')
sp(d,W/2,1090,'GHOSH MARKET, BENACHITY',f(IL,30),BROWN,5,'m'); sp(d,W/2,1136,'DURGAPUR',f(IL,30),BROWN,5,'m')
d.rectangle((250,1230,830,1340),outline=BROWN,width=2)
sp(d,W/2,1258,'+91 97355 97366',f(IM,50),BROWN,3,'m')
sp(d,W/2,1385,'CALL FOR A HOME CONSULTATION',f(IL,24),GREEN,5,'m')
ec.save(O+'end.png')
END=round(starts[9]+0.3,2)

# ---- ffmpeg
ins=[]; fc=[]
for i,(n,a,b) in enumerate(CL):
    ins+=['-i',SRCS[n]]
    fc.append(f"[{i}:v]trim={a}:{b},setpts={SPD[i]}*(PTS-STARTPTS),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,"
              f"eq=contrast=1.04:saturation=0.92,colorbalance=rs=0.03:bs=-0.03:rh=0.02,format=yuv420p[c{i}]")
last='c0'
for i in range(1,len(CL)):
    fc.append(f'[{last}][c{i}]xfade=transition=fade:duration={XF}:offset={round(starts[i],3)}[x{i}]'); last=f'x{i}'
n0=len(CL)
ov=[('hdr.png',None)]
ins+=['-loop','1','-t',str(DUR),'-i',O+'hdr.png','-loop','1','-t',str(DUR),'-i',O+'intro.png']
for i in range(3): ins+=['-loop','1','-t',str(DUR),'-i',O+f'ch{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png','-i',T+'music_final.wav']
fc.append(f'[{n0}]format=rgba,fade=in:st=0.6:d=0.8:alpha=1,fade=out:st={END}:d=0.4:alpha=1[h]')
fc.append(f'[{n0+1}]format=rgba,fade=in:st=0.2:d=0.7:alpha=1,fade=out:st=2.2:d=0.5:alpha=1[it]')
fc.append(f"[{last}][h]overlay=0:0[o0];[o0][it]overlay=0:0:enable='lt(t,2.8)'[o1]"); last='o1'
for i,(a,b) in enumerate(win):
    fc.append(f'[{n0+2+i}]format=rgba,fade=in:st={a}:d=0.7:alpha=1,fade=out:st={b-0.5}:d=0.5:alpha=1[k{i}]')
    fc.append(f"[{last}][k{i}]overlay=0:0:enable='between(t,{a},{b})'[p{i}]"); last=f'p{i}'
fc.append(f'[{n0+5}]format=rgba,fade=in:st={END}:d=0.8:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.6}:d=0.6[out]")
# music: v2 track looped with a 1 s crossfade
# music_final.wav: v2 track extended by a beat-matched splice (ffmpeg-skill cut.py --segments 0-14.222,6.095-16.7),
# then afade in 0.4 s, qsin fade-out over the last 3.3 s and a light aecho tail so it rings out with the picture
fc.append(f'[{n0+6}:a]atrim=0:{DUR},asetpts=PTS-STARTPTS[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'IB2_raw.mp4'],check=True)
print('ok',DUR,END,win)
