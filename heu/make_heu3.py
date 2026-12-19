# HEU – Varanasi tour reel. House style "Sunny Postcard": Pacifico script + Poppins; HEU red / sunset orange / white;
# logo on a white card top centre, script captions, phone pill low, white postcard end card.
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; T=R+'/renders/heu3/'; O=T+'ov/'; os.makedirs(O,exist_ok=True)
PAC=R+'/thailand/assets/fonts/Pacifico-Regular.ttf'; PM=R+'/thailand/assets/fonts/Poppins-Medium.ttf'; PS=R+'/thailand/assets/fonts/Poppins-SemiBold.ttf'
W,H=1080,1920; RED=(214,40,40); ORANGE=(247,148,29); WHITE=(255,255,255); INK=(40,30,30); SEA=(0,140,190)
f=lambda p,s: ImageFont.truetype(p,s)
SRC=R+'/footage/heu3/src.mp4'
SEG=[(0.0,12.8)]
st=[0]
for a,b in SEG: st.append(round(st[-1]+b-a,3))
DUR=st[-1]; END=9.0
def ctext(d,y,t,font,fill,sp=0):
    w=sum(d.textlength(c,font=font) for c in t)+sp*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp
def soft(im,fn,blur=14,a=200):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
logo=Image.open(R+'/footage/heu/logo.png').convert('RGBA')
def card(im,y,cw=560):
    lg=logo.resize((cw-40,int(logo.height*(cw-40)/logo.width)),Image.LANCZOS); ch=lg.height+20; x=(W-cw)//2
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x,y+8,x+cw,y+ch+8),radius=26,fill=(0,0,0,130)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(im).rounded_rectangle((x,y,x+cw,y+ch),radius=26,fill=WHITE+(255,)); im.alpha_composite(lg,(x+20,y+10)); return y+ch

hd=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(hd)
for y in range(1300,H): d.line([(0,y),(W,y)],fill=(10,5,5,int(200*((y-1300)/620)**1.3)))
# logo only, top centre, no white card (client feedback)
nb=Image.open(T+'heu_logo_nobg.png').convert('RGBA'); lw=560; nb=nb.resize((lw,nb.height*lw//nb.width),Image.LANCZOS); lx=(W-lw)//2; ly=150
for y in range(0,420): ImageDraw.Draw(hd).line([(0,y),(W,y)],fill=(5,10,20,int(150*(1-y/420)**1.6)))
shl=Image.new('RGBA',nb.size,(0,0,0,0)); shl.putalpha(nb.getchannel('A').point(lambda v:int(v*0.85)))
glw=Image.new('RGBA',(W,H),(0,0,0,0)); glw.alpha_composite(shl,(lx,ly+3)); hd.alpha_composite(glw.filter(ImageFilter.GaussianBlur(8))); hd.alpha_composite(nb,(lx,ly))
d=ImageDraw.Draw(hd); d.rounded_rectangle((190,1560,890,1662),radius=51,fill=WHITE+(250,))
ctext(d,1572,'BOOK NOW',f(PS,22),RED,6); ctext(d,1598,'+91 82409 97561',f(PS,44),INK,1)
hd.save(O+'hdr.png')

caps={'title':('KASHMIR TOUR','Kashmir',150),'gang':('PARADISE ON EARTH','Bring your people',96),'snow':('SNOW DAYS','Fall into the snow',96)}
for k,(kick,line,fs) in caps.items():
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,kick=kick,line=line,fs=fs):
        ctext(d,1250,kick,f(PS,30),c or ORANGE,9); ctext(d,1295 if fs<120 else 1275,line,f(PAC,fs),c or WHITE)
    soft(im,dr); im.save(O+f'cap_{k}.png')
CW=[('title',0.15,2.75),('gang',2.9,5.6),('snow',5.75,8.85)]

# white postcard end card
ec=Image.new('RGBA',(W,H),(0,0,0,150)); d=ImageDraw.Draw(ec)
box=(80,300,1000,1500); sh=Image.new('RGBA',ec.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((80,312,1000,1512),radius=30,fill=(0,0,0,150)); ec.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
d=ImageDraw.Draw(ec); d.rounded_rectangle(box,radius=30,fill=(255,251,244,255))
for i,c in enumerate([RED,ORANGE,SEA]): d.rectangle((80,300+i*10,1000,310+i*10),fill=c+(255,))
d.rounded_rectangle((80,300,1000,330),radius=30,fill=None)
lg=logo.resize((600,int(logo.height*600/logo.width)),Image.LANCZOS); ec.alpha_composite(lg,((W-600)//2,370))
d=ImageDraw.Draw(ec)
ctext(d,620,'Kashmir',f(PAC,130),RED)
ctext(d,800,'PARADISE ON EARTH, BEAUTIFULLY PLANNED',f(PS,26),INK,3)
d.line((440,860,640,860),fill=ORANGE,width=3)
for j,t in enumerate(['Hotel & Accommodation','Food','Local Sightseeing']): ctext(d,890+j*58,t,f(PM,38),INK)
d.rounded_rectangle((200,1090,880,1200),radius=55,fill=RED+(255,)); ctext(d,1110,'+91 82409 97561',f(PS,58),WHITE,1)
ctext(d,1230,'BOOK NOW · CALL OR WHATSAPP',f(PS,28),RED,4)
ctext(d,1300,'Complete Tourism Solution',f(PAC,48),SEA)
# postmark stamp
d.ellipse((815,1375,965,1485),outline=ORANGE,width=4); ctext_x=875
d.text((890,1415),'KASHMIR',font=f(PS,22),fill=ORANGE,anchor='mm'); d.text((890,1450),'✦ HEU ✦',font=f('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20),fill=ORANGE,anchor='mm')
ec.save(O+'end.png')

vp=''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=30,eq=saturation=1.06:contrast=1.04[s{i}];" for i,(a,b) in enumerate(SEG))
fc=[vp+''.join(f'[s{i}]' for i in range(len(SEG)))+f'concat=n={len(SEG)}:v=1:a=0[base]']
ins=['-i',SRC,'-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for k,_,_ in CW: ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap_{k}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc.append(f'[1]format=rgba,fade=out:st={END}:d=0.5:alpha=1[h]'); fc.append('[base][h]overlay=0:0[v0]'); last='v0'
for i,(k,a,b) in enumerate(CW):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a:.3f}:d=0.4:alpha=1,fade=out:st={b-0.3:.3f}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{i+1}]"); last=f'v{i+1}'
n=len(CW)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.7:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',fade=out:st={DUR-0.5}:d=0.5,format=yuv420p[out]")
fc.append(f'[0:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=out:st={DUR-1.3}:d=1.3[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'HEU3_raw.mp4'],check=True)
print('ok',DUR,END,st)
