# MAT – Andaman highlights (Ocean Editorial: Playfair + Montserrat, deep teal / white / sand), framed-window layout
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; T=R+'/renders/mat3/'; O=T+'ov/'; os.makedirs(O,exist_ok=True)
PF=R+'/reel/assets/fonts/PlayfairDisplay-Bold.ttf'; MS=R+'/thailand/assets/fonts/Montserrat-SemiBold.ttf'; MX=R+'/thailand/assets/fonts/Montserrat-ExtraBold.ttf'
W,H=1080,1920; TEAL=(0,150,170); DEEP=(3,38,52); SAND=(255,214,140); WHITE=(255,255,255)
f=lambda p,s: ImageFont.truetype(p,s)
SRC=R+'/footage/mat3/src.mp4'
WY0, WH = 300, 1212          # window: source crop 720x808 (y 256..1064) scaled 1.5x
SEG=[(4.0,16.43,1.0),(18.33,19.93,0.4)]   # (in, out, speed)
lens=[(b-a)/s for a,b,s in SEG]; DUR=round(sum(lens),3); END=round(lens[0]+0.15,2)
def ctext(d,y,t,font,fill,sp=0):
    w=sum(d.textlength(c,font=font) for c in t)+sp*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=font,fill=fill); x+=d.textlength(c,font=font)+sp
def shadowed(im,fn,blur=12,a=200):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
logo=Image.open(R+'/footage/mat/mat_logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())

# frame: teal bands, sand hairlines, logo top, phone bottom, soft shade at window foot for captions
fr=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fr)
for y in range(0,WY0): d.line([(0,y),(W,y)],fill=DEEP+(255,))
for y in range(WY0+WH,H): d.line([(0,y),(W,y)],fill=DEEP+(255,))
for y in range(WY0+WH-420,WY0+WH): d.line([(0,y),(W,y)],fill=(2,20,30,int(190*((y-(WY0+WH-420))/420)**1.4)))
d.rectangle((0,WY0-3,W,WY0),fill=SAND+(255,)); d.rectangle((0,WY0+WH,W,WY0+WH+3),fill=SAND+(255,))
lg=logo.resize((400,400*logo.height//logo.width),Image.LANCZOS); fr.alpha_composite(lg,((W-400)//2,(WY0-lg.height)//2+10))
ctext(d,WY0+WH+40,'CALL / WHATSAPP FOR PACKAGES',f(MS,28),SAND,sp=5)
ctext(d,WY0+WH+82,'+91 99332 47528',f(MX,62),WHITE)
fr.save(O+'frame.png')

caps=[('PORT BLAIR','Cellular Jail',(0.15,2.95)),('HAVELOCK','Radhanagar Beach',(3.1,6.0)),('NEIL ISLAND','Natural Bridge',(6.2,9.3)),('ANDAMAN','Island Trails',(9.5,12.3))]
for i,(k,t,_) in enumerate(caps):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,k=k,t=t):
        ctext(d,1300,k,f(MS,30),c or SAND,sp=10); ctext(d,1342,t,f(PF,84 if len(t)<15 else 76),c or WHITE)
    shadowed(im,dr); im.save(O+f'cap{i}.png')

ec=Image.new('RGBA',(W,H),DEEP+(225,)); d=ImageDraw.Draw(ec)
lg=logo.resize((600,600*logo.height//logo.width),Image.LANCZOS); ec.alpha_composite(lg,((W-600)//2,330))
ctext(d,650,'Your Andaman holiday,',f(PF,64),WHITE); ctext(d,730,'planned end to end',f(PF,64),SAND)
ctext(d,850,'PORT BLAIR · HAVELOCK · NEIL ISLAND',f(MS,30),WHITE,sp=3)
ctext(d,900,'FLIGHTS · HOTELS · SIGHTSEEING · CAB · 24×7',f(MS,28),WHITE,sp=2)
d.rounded_rectangle((200,990,880,1100),radius=55,fill=TEAL+(255,)); ctext(d,1010,'+91 99332 47528',f(MX,58),WHITE)
ctext(d,1130,'CALL OR DM FOR PACKAGES',f(MS,30),SAND,sp=6)
ctext(d,1185,'www.majesticandamantravels.com',f(MS,34),WHITE)
ec.save(O+'end.png')

vp=''.join(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{s},crop=720:808:0:256,scale=1080:{WH}:flags=lanczos,setsar=1,fps=30,pad=1080:1920:0:{WY0}:color=0x032634[s{i}];" for i,(a,b,s) in enumerate(SEG))
fc=[vp+''.join(f'[s{i}]' for i in range(len(SEG)))+f'concat=n={len(SEG)}:v=1:a=0[base]']
ins=['-i',SRC,'-loop','1','-t',str(DUR),'-i',O+'frame.png']
for i in range(len(caps)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{i}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc.append(f'[1]format=rgba,fade=out:st={END}:d=0.5:alpha=1[fr]'); fc.append('[base][fr]overlay=0:0[v0]'); last='v0'
for i,(_,_,(a,b)) in enumerate(caps):
    fc.append(f'[{i+2}]format=rgba,fade=in:st={a}:d=0.4:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}]')
    fc.append(f"[{last}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]"); last=f'v{i+1}'
n=len(caps)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.6:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.5}:d=0.5[out]")
fc.append(f'[0:a]atrim=4.0:{4.0+DUR},asetpts=PTS-STARTPTS,afade=in:d=0.3,afade=out:st={DUR-2}:d=2[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'MAT3_raw.mp4'],check=True)
print('ok',DUR,END)
