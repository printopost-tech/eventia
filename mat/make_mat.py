# MAT reel: overlays (PIL) + one ffmpeg compositing pass
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; O=R+'/renders/mat/ov/'
PF=R+'/reel/assets/fonts/PlayfairDisplay-Bold.ttf'; MS=R+'/thailand/assets/fonts/Montserrat-SemiBold.ttf'; MX=R+'/thailand/assets/fonts/Montserrat-ExtraBold.ttf'
W,H=1080,1920; TEAL=(0,150,170); SAND=(255,214,140); WHITE=(255,255,255)
f=lambda p,s: ImageFont.truetype(p,s)

def shadowed(im, draw_fn, blur=10, alpha=170):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); draw_fn(ImageDraw.Draw(sh),(0,0,0,alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); draw_fn(ImageDraw.Draw(im),None)

def ctext(d,y,t,font,fill,sp=0):
    w=d.textlength(t,font=font)+sp*(len(t)-1); x=(W-w)/2
    if sp==0: d.text((x,y),t,font=font,fill=fill); return
    for ch in t: d.text((x,y),ch,font=font,fill=fill); x+=d.textlength(ch,font=font)+sp

def grad(im,y0,y1,a0,a1,col=(4,30,48)):
    d=ImageDraw.Draw(im)
    for y in range(y0,y1):
        a=int(a0+(a1-a0)*(y-y0)/max(1,y1-y0)); d.line([(0,y),(W,y)],fill=col+(a,))

logo=Image.open(R+'/footage/mat/mat_logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())

# header + footer (on through the end card start)
hd=Image.new('RGBA',(W,H),(0,0,0,0)); grad(hd,0,330,215,0); grad(hd,1500,H,0,225)
lg=logo.resize((420,int(logo.height*420/logo.width)),Image.LANCZOS); hd.alpha_composite(lg,((W-420)//2,150))
def ftr(d,c):
    ctext(d,1330,'CALL / WHATSAPP',f(MS,28),c or SAND,sp=6)
    ctext(d,1372,'+91 99332 47528',f(MX,58),c or WHITE)
shadowed(hd,ftr); hd.save(O+'hdr.png')

# captions
caps=['Pristine Beaches','Island Hopping','Coral Reefs','Golden Sunsets','Water Sports','Scenic Drives','Scuba Diving']
for i,t in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,t=t):
        ctext(d,880,'ANDAMAN',f(MS,30),c or SAND,sp=10)
        ctext(d,925,t,f(PF,96),c or WHITE)
    shadowed(im,dr,blur=14,alpha=200); im.save(O+f'cap{i}.png')

# end card
ec=Image.new('RGBA',(W,H),(4,30,48,215)); d=ImageDraw.Draw(ec)
lg=logo.resize((640,int(logo.height*640/logo.width)),Image.LANCZOS); ec.alpha_composite(lg,((W-640)//2,330))
ctext(d,700,'Your Andaman holiday,',f(PF,64),WHITE); ctext(d,780,'planned end to end',f(PF,64),SAND)
ctext(d,900,'FLIGHTS  ·  HOTELS  ·  SIGHTSEEING',f(MS,30),WHITE,sp=3)
ctext(d,948,'PRIVATE CAB  ·  24×7 SUPPORT',f(MS,30),WHITE,sp=3)
d.rounded_rectangle((200,1040,880,1150),radius=55,fill=TEAL+(255,))
ctext(d,1060,'+91 99332 47528',f(MX,58),WHITE)
ctext(d,1180,'CALL OR DM FOR PACKAGES',f(MS,30),SAND,sp=6)
ctext(d,1235,'www.majesticandamantravels.com',f(MS,34),WHITE)
ec.save(O+'end.png')

# timings: caption windows matched to the shots
win=[(0.3,2.0),(3.1,6.6),(7.0,8.8),(9.0,10.0),(10.2,12.0),(12.3,15.0),(15.9,18.0)]
END=18.3; DUR=21.767
ins=['-i',R+'/renders/mat/base_crop.mp4','-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for i in range(len(caps)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc=[f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]','[0][h]overlay=0:0[v0]']
last='v0'
for i,(a,b) in enumerate(win):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f'[{last}][c{i}]overlay=0:0:enable=\'between(t,{a},{b})\'[v{i+1}]'); last=f'v{i+1}'
n=len(caps)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.6:alpha=1[e]')
fc.append(f'[{last}][e]overlay=0:0:enable=\'gte(t,{END})\',format=yuv420p[out]')
cmd=['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','0:a',
     '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-r','30',
     '-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',R+'/renders/mat/MAT_raw.mp4']
subprocess.run(cmd,check=True); print('ok')
