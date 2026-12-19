# TripMyBudget – "Boarding Pass" style (Geist Bold + JetBrains Mono; TMB orange/blue/white)
import subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/eventia'; T=R+'/renders/tmb4/'; O=T+'ov/'; os.makedirs(O,exist_ok=True)
GB=R+'/renders/tmb/fonts/Geist-Bold.ttf'; GS=R+'/renders/tmb/fonts/Geist-SemiBold.ttf'
JB='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf'; JM='/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf'
NS='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
W,H=1080,1920; ORANGE=(242,106,33); BLUE=(29,58,138); WHITE=(255,255,255); INK=(22,28,45); GREY=(120,128,145)
f=lambda p,s: ImageFont.truetype(p,s)
SRC=R+'/footage/tmb4/src.mp4'
# shots (source in/out) – first 1.47 s skipped (burned-in label)
SEG=[(0.3,5.7),(7.2,12.4),(12.7,15.6),(17.2,20.8),(21.8,25.2),(9.0,12.4)]   # each shot cropped clear of the source's captions
SPD=[1,1,1,1,1,0.8]
CROP=['crop=495:880:112:400','crop=506:900:107:0','crop=470:835:125:445','crop=545:970:87:310','crop=484:860:118:420','crop=506:900:107:0']
DUR=round(sum((b-a)/s for (a,b),s in zip(SEG,SPD)),3)
st=[0];[st.append(st[-1]+(b-a)/s) for (a,b),s in zip(SEG,SPD)]
logo=Image.open(R+'/footage/tmb/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def shadow(im,box,r,blur=16,a=110):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); x0,y0,x1,y1=box; ImageDraw.Draw(sh).rounded_rectangle((x0,y0+10,x1,y1+10),radius=r,fill=(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def ticket(im,box,stub=150,r=26):
    """white ticket with orange stub and perforation"""
    x0,y0,x1,y1=box; shadow(im,box,r); d=ImageDraw.Draw(im)
    d.rounded_rectangle(box,radius=r,fill=WHITE+(255,)); d.rounded_rectangle((x0,y0,x0+stub,y1),radius=r,fill=ORANGE+(255,)); d.rectangle((x0+stub-r,y0,x0+stub,y1),fill=ORANGE+(255,))
    for y in range(y0+16,y1-10,22): d.ellipse((x0+stub-4,y,x0+stub+4,y+8),fill=(225,228,235,255))
    for cy in (y0,y1): d.ellipse((x0+stub-14,cy-14,x0+stub+14,cy+14),fill=(0,0,0,0))
    return d
def plane(d,cx,cy,s,col):  # simple plane glyph
    d.text((cx,cy),'✈',font=f('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s),fill=col,anchor='mm')

# header: logo on a white luggage-tag (top-left) + contact ticket low
hd=Image.new('RGBA',(W,H),(0,0,0,0))
lw=300; lg=logo.resize((lw,lw*logo.height//logo.width),Image.LANCZOS)
lw=380; lg=logo.resize((lw,lw*logo.height//logo.width),Image.LANCZOS); lx,ly=(W-lw)//2,170
# tagline blue -> white (recolouring allowed per register); soft dark shadow, no box
px=lg.load()
for yy in range(lg.height):
    for xx in range(lg.width):
        r_,g_,b_,a_=px[xx,yy]
        if a_ and b_>r_+30: px[xx,yy]=(255,255,255,a_)
sh=Image.new('RGBA',lg.size,(0,0,0,0)); sh.putalpha(lg.getchannel('A').point(lambda v:int(v*0.75)))
gl=Image.new('RGBA',(W,H),(0,0,0,0)); gl.alpha_composite(sh,(lx,ly+3)); gl=gl.filter(ImageFilter.GaussianBlur(7))
hd.alpha_composite(gl)
hd.alpha_composite(lg,(lx,ly))
cb=(70,1540,1010,1680); d=ticket(hd,cb,stub=130)
plane(d,135,1610,64,WHITE)
d.text((235,1556),'BOOK NOW · CALL / WHATSAPP',font=f(JM,24),fill=GREY)
d.text((235,1590),'+91 70014 55072',font=f(GB,62),fill=BLUE)
hd.save(O+'hdr.png')

# captions: boarding-pass strip with gate-style label
caps=[('KERALA',"GOD'S OWN COUNTRY",'KER',0.15,5.25),('ALLEPPEY','BACKWATER HOUSEBOATS','ALP',5.55,10.45),
      ('FORT KOCHI','CHINESE FISHING NETS','COK',10.75,13.35),('KOVALAM','LIGHTHOUSE BEACH','KOV',13.65,16.95),
      ('THEKKADY','WILDLIFE & SPICES','TKD',17.25,20.35)]
win=[]
for k,(title,sub,code,a,b) in enumerate(caps):
    win.append((a,b))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); x0,y0,x1,y1=70,1300,1010,1490; d=ticket(im,(x0,y0,x1,y1),stub=170)
    d.text((x0+85,y0+50),code,font=f(JB,40),fill=WHITE,anchor='mm'); plane(d,x0+85,y0+120,54,WHITE)
    d.text((x0+210,y0+26),'DESTINATION',font=f(JM,24),fill=GREY)
    fs=86 if len(title)<10 else 72
    d.text((x0+206,y0+50),title,font=f(GB,fs),fill=INK)
    d.text((x0+210,y0+152),sub,font=f(JM,24),fill=ORANGE)
    im.save(O+f'cap{k}.png')

# end card: big boarding pass on TMB blue
END=round(st[5]+0.1,2)
ec=Image.new('RGBA',(W,H),BLUE+(222,)); d=ImageDraw.Draw(ec)
lw=520; lg=logo.resize((lw,lw*logo.height//logo.width),Image.LANCZOS)
bx=(80,330,1000,1560); shadow(ec,bx,34); d.rounded_rectangle(bx,radius=34,fill=WHITE+(255,))
d.rounded_rectangle((80,330,1000,470),radius=34,fill=ORANGE+(255,)); d.rectangle((80,430,1000,470),fill=ORANGE+(255,))
d.text((540,400),'BOARDING PASS',font=f(JB,44),fill=WHITE,anchor='mm')
ec.alpha_composite(lg,((W-lw)//2,505))
d.text((200,760),'FROM',font=f(JM,26),fill=GREY); d.text((760,760),'TO',font=f(JM,26),fill=GREY)
d.text((200,795),'INDIA',font=f(GB,72),fill=INK); d.text((880,805),'KERALA',font=f(GB,62),fill=INK,anchor='ra')
plane(d,540,835,70,ORANGE)
d.text((200,880),'Your city',font=f(JM,24),fill=GREY); d.text((880,880),'Kerala',font=f(JM,24),fill=GREY,anchor='ra')
for x in range(120,960,26): d.line((x,945,x+12,945),fill=(200,205,215),width=3)
d.text((540,985),'FLIGHTS · HOTELS · SIGHTSEEING',font=f(GS,34),fill=BLUE,anchor='ma')
d.text((540,1035),'Alleppey · Kochi · Kovalam · Thekkady',font=f(JM,26),fill=GREY,anchor='ma')
d.rounded_rectangle((170,1110,910,1230),radius=60,fill=ORANGE+(255,))
d.text((540,1170),'+91 70014 55072',font=f(GB,64),fill=WHITE,anchor='mm')
d.text((540,1262),'BOOK NOW',font=f(JB,30),fill=BLUE,anchor='ma')
d.text((540,1310),'tripmybudget.com',font=f(GS,40),fill=INK,anchor='ma')
# barcode
import hashlib; hb=hashlib.md5(b'tmb-ker').digest()*4; x=250
for i,v in enumerate(hb):
    w=2+(v%4); 
    if x+w>830: break
    if i%2==0: d.rectangle((x,1390,x+w,1500),fill=INK)
    x+=w+2
ec.save(O+'end.png')

# ---- ffmpeg: cut + reframe video, keep music continuous from the start
vparts=''.join(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{SPD[i]},{CROP[i]},scale=1080:1920:flags=lanczos,setsar=1,fps=30[s{i}];" for i,(a,b) in enumerate(SEG))
fc=[vparts+''.join(f'[s{i}]' for i in range(len(SEG)))+f'concat=n={len(SEG)}:v=1:a=0[base]']
ins=['-i',SRC,'-loop','1','-t',str(DUR),'-i',O+'hdr.png']
for k in range(len(win)): ins+=['-loop','1','-t',str(DUR),'-i',O+f'cap{k}.png']
ins+=['-loop','1','-t',str(DUR),'-i',O+'end.png']
fc.append(f'[1]format=rgba,fade=out:st={END}:d=0.4:alpha=1[h]'); fc.append('[base][h]overlay=0:0[v0]'); last='v0'
for k,(a,b) in enumerate(win):
    fc.append(f'[{k+2}]format=rgba,fade=in:st={a}:d=0.3:alpha=1,fade=out:st={b-0.25}:d=0.25:alpha=1[c{k}]')
    fc.append(f"[{last}][c{k}]overlay=0:0:enable='between(t,{a},{b})'[v{k+1}]"); last=f'v{k+1}'
n=len(win)+2
fc.append(f'[{n}]format=rgba,fade=in:st={END}:d=0.6:alpha=1[e]')
fc.append(f"[{last}][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p,fade=out:st={DUR-0.5}:d=0.5[out]")
fc.append(f'[0:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,afade=out:st={DUR-2}:d=2[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-movflags','+faststart',T+'TMB4_raw.mp4'],check=True)
print('ok',DUR,'end at',END,win)
