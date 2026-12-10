# Monmajhi Travel Club – "Travel Journal" style (Cinzel + Lora + Poppins; green/cream/maroon/gold)
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; O=R+'/renders/monmajhi/ov/'; os.makedirs(O,exist_ok=True)
CZ=R+'/reel/assets/fonts/Cinzel-Bold.ttf'; LO=R+'/reel/assets/fonts/Lora-SemiBold.ttf'; LM=R+'/reel/assets/fonts/Lora-Medium.ttf'
PM=R+'/thailand/assets/fonts/Poppins-Medium.ttf'; PS=R+'/thailand/assets/fonts/Poppins-SemiBold.ttf'
LOI='/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf'
W,H=1080,1920; GREEN=(31,61,43); CREAM=(244,236,216); GOLD=(201,162,74); MAROON=(122,31,43); WHITE=(255,255,255)
f=lambda p,s: ImageFont.truetype(p,s)
def blurshadow(im,fn,blur=12,alpha=200):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,alpha)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
def ctext(d,y,t,font,fill,sp=0):
    w=d.textlength(t,font=font)+sp*(len(t)-1); x=(W-w)/2
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+sp
def stext(d,x,y,t,font,fill,sp=0):
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+sp
def grad(im,y0,y1,a0,a1,col=(12,26,18)):
    d=ImageDraw.Draw(im)
    for y in range(y0,y1): d.line([(0,y),(W,y)],fill=col+(int(a0+(a1-a0)*(y-y0)/max(1,y1-y0)),))
logo=Image.open(R+'/footage/monmajhi/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def L(w): return logo.resize((w,w*logo.height//logo.width),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,90,2))
def badge(im,cx,cy,w):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-w//2,cy-w//2+8,cx+w//2,cy+w//2+8),fill=(0,0,0,130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    im.alpha_composite(L(w),(cx-w//2,cy-w//2))

# persistent chrome: badge top-left + name, cream contact strip low
hd=Image.new('RGBA',(W,H),(0,0,0,0)); grad(hd,0,330,170,0); grad(hd,1150,1560,0,200)
badge(hd,200,330,170)
def nm(d,c):
    stext(d,305,282,'MONMAJHI',f(CZ,46),c or CREAM,sp=4); stext(d,307,340,'Travel Club',f(LOI,36),c or CREAM)
blurshadow(hd,nm,blur=10)
d=ImageDraw.Draw(hd); d.rectangle((0,1560,W,1680),fill=CREAM+(245,)); d.rectangle((0,1560,W,1566),fill=GOLD+(255,))
ctext(d,1578,'BOOK YOUR SEAT',f(PS,26),MAROON,sp=6)
ctext(d,1612,'79805 74686  ·  91433 04651',f(PS,44),GREEN)
hd.save(O+'hdr.png')

# captions: left aligned, gold bar, maroon place tag
caps=[('KISAMA','Heritage Village'),('KISAMA','Naga Morungs'),('NAGALAND','Cherry Blossoms'),('KOHIMA','Hills in Bloom'),('HORNBILL FESTIVAL','Warrior Dances')]
for i,(tag,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(im)
    tw=sum(dd.textlength(c,font=f(PS,26)) for c in tag)+4*len(tag)+40
    dd.rounded_rectangle((120,1290,120+tw,1336),radius=8,fill=MAROON+(235,))
    stext(dd,140,1294,tag,f(PS,26),CREAM,sp=4)
    def dr(d,c,t=t):
        d.rectangle((120,1356,128,1470),fill=c or GOLD); stext(d,152,1352,t.upper(),f(CZ,70 if len(t)<15 else 62),c or WHITE,sp=2)
        stext(d,154,1438,'Nagaland',f(LOI,34),c or CREAM)
    blurshadow(im,dr,blur=12,alpha=210); im.save(O+f'cap{i}.png')
# title over the opening shot
ti=Image.new('RGBA',(W,H),(0,0,0,0))
def tt(d,c):
    ctext(d,1180,'MONMAJHI PRESENTS',f(PS,28),c or GOLD,sp=8)
    ctext(d,1225,'NAGALAND',f(CZ,124),c or WHITE,sp=8)
    ctext(d,1370,'land of festivals',f(LOI,48),c or CREAM)
blurshadow(ti,tt,blur=16,alpha=220); ti.save(O+'title.png')

# end card: cream paper
ec=Image.new('RGBA',(W,H),CREAM+(246,)); d=ImageDraw.Draw(ec)
d.rectangle((60,300,W-60,1690),outline=GOLD+(255,),width=3); d.rectangle((74,314,W-74,1676),outline=GOLD+(150,),width=1)
badge(ec,W//2,470,230)
ctext(d,612,'GROUP TOUR',f(PS,30),MAROON,sp=10)
ctext(d,660,'NAGALAND',f(CZ,104),GREEN,sp=4)
ctext(d,785,'Kohima · Kisama · Hornbill Festival',f(LOI,44),GREEN)
d.line((400,870,680,870),fill=GOLD,width=3)
ctext(d,905,'Organised group tours',f(LO,50),MAROON)
ctext(d,985,'Call for dates & package price',f(PM,34),GREEN)
d.rounded_rectangle((150,1070,930,1260),radius=26,fill=GREEN+(255,))
ctext(d,1088,'BOOK NOW',f(PS,28),GOLD,sp=8)
ctext(d,1130,'79805 74686  ·  91433 04651',f(PS,46),CREAM)
ctext(d,1194,'90733 55419',f(PS,46),CREAM)
ctext(d,1310,'B/11 Baghajatin Colony, Kolkata – 92',f(LM,36),GREEN)
ctext(d,1370,'Limited seats',f(LOI,38),MAROON)
ec.save(O+'end.png')

win=[(3.05,7.9),(8.05,9.9),(10.05,15.5),(15.65,18.95),(19.1,22.4)]
END=22.6; DUR=26.0
ins=['-i',R+'/renders/monmajhi2/base.mp4','-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for i in range(len(win)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png','-loop','1','-t',str(DUR),'-i',O+'title.png']
fc=[f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]','[0][h]overlay=0:0[v0]']; last='v0'
for i,(a,b) in enumerate(win):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"); last=f'v{i+1}'
n=len(win)+2
fc.append(f'[{n+1}]format=rgba,fade=in:st=0.2:d=0.6:alpha=1,fade=out:st=2.6:d=0.35:alpha=1[ti]'); fc.append(f"[{last}][ti]overlay=0:0:enable='lt(t,2.98)'[vt]"); last='vt'
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.7:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.5}:d=0.5[out]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','0:a',
  '-af',f'afade=out:st={DUR-1.2}:d=1.2','-t',str(DUR),'-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-r','30',
  '-c:a','aac','-b:a','192k','-movflags','+faststart',R+'/renders/monmajhi2/Monmajhi2_raw.mp4'],check=True); print('ok')
