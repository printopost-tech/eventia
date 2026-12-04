# Ranar Special – Arunachal reel: PIL overlays + one ffmpeg compositing pass
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; O=R+'/renders/ranar/ov/'; import os; os.makedirs(O,exist_ok=True)
PF=R+'/reel/assets/fonts/PlayfairDisplay-Bold.ttf'; MS=R+'/thailand/assets/fonts/Montserrat-SemiBold.ttf'; MX=R+'/thailand/assets/fonts/Montserrat-ExtraBold.ttf'
W,H=1080,1920; ACC=(232,186,92); WHITE=(255,255,255); NAVY=(10,22,40)
f=lambda p,s: ImageFont.truetype(p,s)
def shadowed(im,fn,blur=12,alpha=190):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
def ctext(d,y,t,font,fill,sp=0):
    w=d.textlength(t,font=font)+sp*(len(t)-1); x=(W-w)/2
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+sp
def grad(im,y0,y1,a0,a1,col=NAVY):
    d=ImageDraw.Draw(im)
    for y in range(y0,y1): d.line([(0,y),(W,y)],fill=col+(int(a0+(a1-a0)*(y-y0)/max(1,y1-y0)),))
logo=Image.open(R+'/footage/ranar/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def L(w):
    im=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS); return im.filter(ImageFilter.UnsharpMask(2,80,2))
def logo_sh(im,lg,xy):
    a=lg.getchannel('A'); sh=Image.new('RGBA',lg.size,(0,0,0,0)); sh.putalpha(a.point(lambda v:v*0.6))
    pad=Image.new('RGBA',im.size,(0,0,0,0)); pad.alpha_composite(sh,xy); im.alpha_composite(pad.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(lg,xy)

# header + footer (number sits low, clear of the scenery)
hd=Image.new('RGBA',(W,H),(0,0,0,0)); grad(hd,0,380,200,0); grad(hd,1200,H,0,235)
lg=L(340); logo_sh(hd,lg,((W-340)//2,130))
def ftr(d,c):
    ctext(d,1530,'BOOK NOW  ·  CALL / WHATSAPP',f(MS,28),c or ACC,sp=5)
    ctext(d,1572,'+91 87775 62733',f(MX,60),c or WHITE)
shadowed(hd,ftr); hd.save(O+'hdr.png')

caps=[('ARUNACHAL PRADESH','Land of the Rising Sun'),('ARUNACHAL PRADESH','Hill Towns'),('ARUNACHAL PRADESH','Lakeside Valleys'),
      ('ARUNACHAL PRADESH','Golden Pagodas'),('ARUNACHAL PRADESH','Snowy Passes'),('ARUNACHAL PRADESH','Roaring Waterfalls')]
for i,(k,t) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); fs=76 if len(t)>16 else 88
    def dr(d,c,k=k,t=t,fs=fs):
        ctext(d,1330,k,f(MS,28),c or ACC,sp=8); ctext(d,1370,t,f(PF,fs),c or WHITE)
    shadowed(im,dr,blur=14,alpha=210); im.save(O+f'cap{i}.png')

ec=Image.new('RGBA',(W,H),NAVY+(212,)); d=ImageDraw.Draw(ec)
lg=L(440); logo_sh(ec,lg,((W-440)//2,300))
ctext(d,590,'ARUNACHAL  &  KAZIRANGA',f(MS,32),ACC,sp=6)
ctext(d,640,'10 Nights / 11 Days',f(PF,80),WHITE)
ctext(d,760,'₹22,500',f(MX,96),ACC); ctext(d,872,'PER PERSON',f(MS,28),WHITE,sp=8)
ctext(d,950,'DEPARTURES  ·  12 & 23 MARCH  ·  16 & 23 APRIL',f(MS,28),WHITE,sp=2)
d.rounded_rectangle((210,1040,870,1150),radius=55,fill=ACC+(255,))
ctext(d,1062,'+91 87775 62733',f(MX,58),NAVY)
ctext(d,1180,'BOOK NOW  ·  CALL OR WHATSAPP',f(MS,30),ACC,sp=4)
ctext(d,1232,'ranarspecials.in',f(MS,36),WHITE)
ec.save(O+'end.png')

win=[(0.4,6.8),(7.2,12.0),(12.4,21.8),(22.3,30.4),(30.75,32.3)]
END=32.6; DUR=37.9
ins=['-i',R+'/renders/ranar/base_clean.mp4','-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for i in range(len(win)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc=[f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]','[0][h]overlay=0:0[v0]']; last='v0'
for i,(a,b) in enumerate(win):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"); last=f'v{i+1}'
n=len(win)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.6:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.5}:d=0.5[out]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','0:a',
  '-af',f'afade=out:st={DUR-1.2}:d=1.2','-t',str(DUR),'-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-r','30',
  '-c:a','aac','-b:a','192k','-movflags','+faststart',R+'/renders/ranar/Ranar_raw.mp4'],check=True); print('ok')
