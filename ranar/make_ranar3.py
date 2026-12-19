# Ranar Special – Guwahati / Maa Kamakhya reel. House style "Bold Adventure":
# Montserrat ExtraBold block caps, charcoal / white / saffron, logo top-left, number low.
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; T=R+'/renders/ranar3/'; O=T+'ov/'; os.makedirs(O,exist_ok=True)
MX=R+'/thailand/assets/fonts/Montserrat-ExtraBold.ttf'; MS=R+'/thailand/assets/fonts/Montserrat-SemiBold.ttf'; NS='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
W,H=1080,1920; SAFF=(255,153,51); CHAR=(24,24,28); WHITE=(255,255,255)
f=lambda p,s: ImageFont.truetype(p,s)
SRC=R+'/renders/ranar3/base.mp4'; DUR=26.1; END=21.0
def ltext(d,x,y,t,font,fill,sp=0):
    for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp
def ctext(d,y,t,font,fill,sp=0):
    w=sum(d.textlength(c,font=font) for c in t)+sp*(len(t)-1); ltext(d,(W-w)/2,y,t,font,fill,sp)
def shadowed(im,fn,blur=12,a=210):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
def grad(im,y0,y1,a0,a1):
    d=ImageDraw.Draw(im)
    for y in range(y0,y1): d.line([(0,y),(W,y)],fill=(10,10,12,int(a0+(a1-a0)*(y-y0)/max(1,y1-y0))))
logo=Image.open(R+'/footage/ranar/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def L(w): return logo.resize((w,w*logo.height//logo.width),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
def logo_sh(im,lg,xy):
    sh=Image.new('RGBA',lg.size,(0,0,0,0)); sh.putalpha(lg.getchannel('A').point(lambda v:int(v*0.7)))
    pad=Image.new('RGBA',im.size,(0,0,0,0)); pad.alpha_composite(sh,(xy[0],xy[1]+3)); im.alpha_composite(pad.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(lg,xy)

# chrome: logo top-left with saffron tab, number low in a charcoal bar
hd=Image.new('RGBA',(W,H),(0,0,0,0)); grad(hd,0,360,200,0); grad(hd,1150,1700,0,215)
logo_sh(hd,L(260),(80,150))
d=ImageDraw.Draw(hd); d.rectangle((80,1560,1000,1680),fill=CHAR+(235,)); d.rectangle((80,1560,100,1680),fill=SAFF+(255,))
ltext(d,130,1576,'BOOK NOW · CALL',f(MS,26),SAFF,sp=4); ltext(d,130,1608,'+91 87775 62733',f(MX,56),WHITE)
hd.save(O+'hdr.png')

caps=[('ARUNACHAL PRADESH','LAND OF THE','RISING SUN',(0.15,4.4)),('TAWANG','PRAYER FLAGS','& PEAKS',(4.6,7.2)),
      ('HIGH TRAILS','WALK THE','MOUNTAINS',(7.4,12.7)),('NEAR TAWANG','NURANANG','FALLS',(12.9,15.6)),
      ('HIGH ALTITUDE','MADHURI','LAKE',(15.8,18.0)),('BUDDHIST HERITAGE','SACRED','MONASTERIES',(18.2,20.6))]
for i,(k,l1,l2,_) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,k=k,l1=l1,l2=l2):
        d.rectangle((80,1196,80+d.textlength(k,font=f(MS,28))+14*len(k)*0.32+40,1242),fill=c or SAFF)
        ltext(d,100,1203,k,f(MS,28),c or CHAR,sp=5)
        ltext(d,76,1262,l1,f(MX,104),c or WHITE,sp=2); ltext(d,76,1376,l2,f(MX,104),c or SAFF,sp=2)
    shadowed(im,dr,blur=14,a=170); im.save(O+f'cap{i}.png')

ec=Image.new('RGBA',(W,H),CHAR+(228,)); d=ImageDraw.Draw(ec)
lg=L(420); logo_sh(ec,lg,((W-420)//2,300))
ctext(d,560,'ARUNACHAL & KAZIRANGA',f(MS,34),SAFF,sp=8)
ctext(d,615,'10 NIGHTS',f(MX,92),WHITE,sp=2)
ctext(d,725,'11 DAYS',f(MX,92),SAFF,sp=6)
rs=f(NS,84); num=f(MX,110); w1=d.textlength('₹',font=rs)+10; w2=d.textlength('22,500',font=num); x0=(W-w1-w2)/2
d.text((x0,872),'₹',font=rs,fill=WHITE); d.text((x0+w1,860),'22,500',font=num,fill=WHITE)
ctext(d,1000,'PER PERSON',f(MS,30),SAFF,sp=8)
d.rectangle((150,1080,930,1200),fill=SAFF+(255,)); ctext(d,1098,'+91 87775 62733',f(MX,64),CHAR)
ctext(d,1230,'DEPARTURES · 12 & 23 MAR · 16 & 23 APR',f(MS,28),WHITE,sp=3)
ctext(d,1285,'ranarspecials.in',f(MS,38),SAFF)
ec.save(O+'end.png')

ins=['-i',SRC,'-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for i in range(len(caps)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png','-i',T+'music.wav']
# crop off the top 290 px (burned-in label), keep 9:16, anchored to the bottom
fc=['[0:v]format=yuv420p[base]',
    f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]','[base][h]overlay=0:0[v0]']; last='v0'
for i,(*_,(a,b)) in enumerate(caps):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.3:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"); last=f'v{i+1}'
n=len(caps)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.6:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',fade=out:st={DUR-0.5}:d=0.5[out]")
fc.append(f'[{n+1}:a]atrim=0:{DUR},asetpts=PTS-STARTPTS[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'R3_raw.mp4'],check=True); print('ok')
