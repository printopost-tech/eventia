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

# captions: left aligned, gold bar, date tag (from the Holi Special itinerary)
caps=[('24 MAR','Nuranang Falls'),('24–26 MAR','Tawang'),('23 MAR','Sangti Valley'),('25 MAR','Mountain Lakes'),('26 MAR','Monasteries'),('25 MAR','Madhuri Lake')]
for i,(tag,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); dd=ImageDraw.Draw(im)
    tw=dd.textlength(tag,font=f(PS,26))+14*len(tag)*0+40
    dd.rounded_rectangle((120,1290,120+tw+len(tag)*4,1336),radius=8,fill=MAROON+(235,))
    stext(dd,140,1294,tag,f(PS,26),CREAM,sp=4)
    def dr(d,c,t=t):
        d.rectangle((120,1356,128,1470),fill=c or GOLD); stext(d,152,1352,t.upper(),f(CZ,70 if len(t)<15 else 62),c or WHITE,sp=2)
        stext(d,154,1438,'Arunachal Pradesh',f(LOI,34),c or CREAM)
    blurshadow(im,dr,blur=12,alpha=210); im.save(O+f'cap{i}.png')

# end card: cream paper
ec=Image.new('RGBA',(W,H),CREAM+(246,)); d=ImageDraw.Draw(ec)
d.rectangle((60,300,W-60,1690),outline=GOLD+(255,),width=3); d.rectangle((74,314,W-74,1676),outline=GOLD+(150,),width=1)
badge(ec,W//2,470,230)
ctext(d,612,'HOLI SPECIAL',f(PS,30),MAROON,sp=10)
ctext(d,660,'ARUNACHAL',f(CZ,96),GREEN,sp=4)
ctext(d,775,'Pradesh with Kamakhya',f(LOI,46),GREEN)
d.line((400,862,680,862),fill=GOLD,width=3)
ctext(d,890,'21 – 30 March',f(LO,56),MAROON)
rs,num=f('/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf',78),f(CZ,92)
w1=d.textlength('₹',font=rs)+8; w2=d.textlength('22,000',font=num); x0=(W-w1-w2)/2
d.text((x0,985),'₹',font=rs,fill=GREEN); d.text((x0+w1,975),'22,000',font=num,fill=GREEN); ctext(d,1082,'PER PERSON',f(PS,26),MAROON,sp=8)
ctext(d,1140,'Tawang · Sela Pass · Bumla · Dirang · Bomdila',f(PM,30),GREEN)
ctext(d,1182,'Rail · Stay · All meals · Sightseeing car',f(PM,30),GREEN)
d.rounded_rectangle((150,1250,930,1440),radius=26,fill=GREEN+(255,))
ctext(d,1268,'BOOK NOW',f(PS,28),GOLD,sp=8)
ctext(d,1310,'79805 74686  ·  91433 04651',f(PS,46),CREAM)
ctext(d,1374,'90733 55419',f(PS,46),CREAM)
ctext(d,1480,'B/11 Baghajatin Colony, Kolkata – 92',f(LM,36),GREEN)
ctext(d,1540,'Limited seats',f(LOI,38),MAROON)
ec.save(O+'end.png')

win=[(0.2,2.9),(3.0,5.8),(5.9,10.95),(11.1,15.8),(18.3,20.9),(21.0,23.4)]
END=23.5; DUR=30.8
ins=['-i',R+'/renders/monmajhi/base_1080.mp4','-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for i in range(len(win)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc=[f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]','[0][h]overlay=0:0[v0]']; last='v0'
for i,(a,b) in enumerate(win):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"); last=f'v{i+1}'
n=len(win)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.7:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.5}:d=0.5[out]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','0:a',
  '-af',f'afade=out:st={DUR-1.2}:d=1.2','-t',str(DUR),'-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-r','30',
  '-c:a','aac','-b:a','192k','-movflags','+faststart',R+'/renders/monmajhi/Monmajhi_raw.mp4'],check=True); print('ok')
