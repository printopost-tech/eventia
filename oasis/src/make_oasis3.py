# Divine Oasis – New Year party reel v3 "Golden hour to midnight"
# Portrait clips full screen with a slow drift; landscape clips shown UNCROPPED in a gold-framed panel over a blurred copy.
# Cuts land on the client track's beats (section 98.15 s – 140.13 s).
import subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP='/tmp/claude-0/-home-user-eventia/9dd88e11-256a-5a9b-9363-f4a9b55d5f9f'; SEG=SP+'/scratchpad/oasis/seg_real'
T='/home/user/eventia/renders/oasis3/'; O=T+'ov/'
FD=SP+'/scratchpad/fonts/'; f=lambda n,s: ImageFont.truetype(FD+n,s)
W,H=1080,1920; GOLD=(236,200,130); CREAM=(255,246,230); NAVY=(12,18,34)
PY,PH=500,810                         # framed panel (16:9, full width)
S0,S1=98.15,140.13; DUR=round(S1-S0,3)
B=np.load(SP+'/scratchpad/oasis/song/beats.npy'); B=B[B>=S0-0.01]-S0
bt=lambda i: round(float(B[i]),3)
# (beat_index_start, clip, ss, speed, caption-key)
PLAN=[(0,'dji_fly_20260505_173434',2.0,0.75,'title'),(8,'C0033',0.5,1,'cott'),(12,'C0082',0.5,1,'pool'),(16,'C0060',0.5,1,'room'),
      (20,'C0165',0.0,1,'dark'),(24,'C0163',0.5,1,'night'),(28,'C0149',1.0,1,'company'),(32,'dji_fly_20260505_214014',4.0,1,'poolp'),
      (36,'C0236',3.5,1,'band'),(40,'C0252',0.0,1,None),(42,'POOL_NEW',4.0,1,None),(44,'C0157',1.0,1,'chhau'),(48,'C0133',4.5,1,None),
      (52,'C0083',4.0,1,'tribal'),(56,'C0119',2.0,1,'feast'),(58,'VID20250719211656',1.0,1,'feast'),(60,'C0126',0.5,1,'feast'),
      (64,'C0165',9.8,0.5,'end')]
PORTRAIT={'dji_fly_20260505_173434','dji_fly_20260505_214014','POOL_NEW','VID20250719211656'}
starts=[bt(p[0]) for p in PLAN]+[DUR]; starts[0]=0.0

def track(d,x,y,t,fnt,fill,sp=0,anchor='m'):
    w=sum(d.textlength(c,font=fnt) for c in t)+sp*(len(t)-1); x=x-w/2 if anchor=='m' else x
    for c in t: d.text((x,y),c,font=fnt,fill=fill); x+=d.textlength(c,font=fnt)+sp
def soft(im,fn,blur=12,a=170):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
logo=Image.open(SP+'/images/2.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def L(h): return logo.resize((logo.width*h//logo.height,h),Image.LANCZOS)

# persistent chrome: small logo top, contact low, soft vignettes
ch=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ch)
for y in range(0,300): d.line([(0,y),(W,y)],fill=(6,8,16,int(150*(1-y/300)**1.5)))
for y in range(1450,H): d.line([(0,y),(W,y)],fill=(6,8,16,int(200*((y-1450)/470)**1.2)))
lg=L(120); ch.alpha_composite(lg,((W-lg.width)//2,96))
soft(ch,lambda d,c:(track(d,W/2,1590,'+91 99039 89950',f('mont600.ttf',40),c or CREAM,3),
                    track(d,W/2,1646,'@the_divine_oasis_resort',f('mont500.ttf',28),c or GOLD,2)),blur=10)
ch.save(O+'chrome.png')
# gold frame for the panel
fr=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(fr)
d.rectangle((0,PY-2,W,PY),fill=GOLD+(255,)); d.rectangle((0,PY+PH,W,PY+PH+2),fill=GOLD+(255,))
fr.save(O+'frame.png')

CAP={'cott':('GOLDEN HOUR','thatched cottages'),'pool':('GOLDEN HOUR','by the poolside'),'room':('GOLDEN HOUR','rooms to unwind'),
     'dark':('AFTER DARK','as the lights come on'),'night':('31ST DECEMBER','the party night'),'company':('31ST DECEMBER','good company'),
     'poolp':('31ST DECEMBER','pool party'),'band':('31ST DECEMBER','live band & dj'),'chhau':('ON STAGE','chhau dance'),
     'tribal':('ON STAGE','tribal dance'),'feast':('THE FEAST','snacks · dinner · breakfast')}
for k,(kick,line) in CAP.items():
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    def dr(d,c,kick=kick,line=line):
        track(d,W/2,PY+PH+40,kick,f('mont500.ttf',28),c or GOLD,9)
        track(d,W/2,PY+PH+82,line,f('corm_it.ttf',86 if len(line)<22 else 72),c or CREAM,1)
    soft(im,dr,blur=14,a=200); im.save(O+f'cap_{k}.png')
# title (over the sunset drone)
ti=Image.new('RGBA',(W,H),(0,0,0,0)); ti.alpha_composite(L(260),((W-L(260).width)//2,330))
soft(ti,lambda d,c:(track(d,W/2,1040,'The Divine Oasis',f('corm_it.ttf',118),c or CREAM,1),
                    track(d,W/2,1185,'AJODHYA HILLTOP · PURULIA',f('mont500.ttf',30),c or GOLD,8)),blur=16,a=210)
ti.save(O+'title.png')
# end card
ec=Image.new('RGBA',(W,H),NAVY+(205,)); d=ImageDraw.Draw(ec)
ec.alpha_composite(L(300),((W-L(300).width)//2,300))
track(d,W/2,690,'You are invited',f('corm_it.ttf',104),CREAM,1)
track(d,W/2,830,'JOIN THE CELEBRATION',f('mont500.ttf',30),GOLD,9)
d.line((470,890,610,890),fill=GOLD,width=2)
track(d,W/2,920,'31st December · the party night',f('corm_it.ttf',58),CREAM)
track(d,W/2,1005,'POOL PARTY · LIVE BAND & DJ · FOLK DANCE',f('mont500.ttf',26),CREAM,3)
track(d,W/2,1047,'SNACKS · DINNER · BREAKFAST',f('mont500.ttf',26),CREAM,3)
d.rounded_rectangle((230,1120,850,1222),radius=51,outline=GOLD,width=3,fill=(236,200,130,30))
track(d,W/2,1138,'+91 99039 89950',f('mont600.ttf',52),CREAM,2)
track(d,W/2,1262,'@the_divine_oasis_resort',f('mont500.ttf',32),GOLD,2)
track(d,W/2,1312,'AJODHYA HILLTOP · PURULIA',f('mont500.ttf',26),CREAM,6)
ec.save(O+'end.png')

# ---- video
GRADE='colorbalance=rs=0.04:gs=0.0:bs=-0.05:rm=0.03:bm=-0.03:rh=0.04:bh=-0.04,eq=contrast=1.07:saturation=1.04:gamma=0.98'
ins=[]; fc=[]
for i,(bi,clip,ss,spd,ck) in enumerate(PLAN):
    D=starts[i+1]-starts[i]; src=D*spd+0.1
    ins+=['-ss',str(ss),'-t',str(round(src,3)),'-i',f'{SEG}/{clip}.mp4']
    pre=f"[{i}:v]setpts=(PTS-STARTPTS)/{spd},fps=30,trim=duration={D:.3f},setpts=PTS-STARTPTS"
    if clip in PORTRAIT:
        fc.append(f"{pre},scale=1188:2112:flags=lanczos,crop=1080:1920:'54+54*sin(t/{D:.3f}*1.57)':'96*t/{D:.3f}',{GRADE},setsar=1,format=yuv420p[s{i}]")
    elif ck=='end':
        fc.append(f"{pre},scale=-2:1920:flags=lanczos,crop=1080:1920,gblur=sigma=6,{GRADE},setsar=1,format=yuv420p[s{i}]")
    else:
        fc.append(f"{pre},split[a{i}][b{i}];[a{i}]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.28:saturation=0.8[bg{i}];"
                  f"[b{i}]scale=1520:855:flags=lanczos,crop=1080:{PH}:'(iw-1080)/2-50+50*cos(t/{D:.3f}*3.14)':22,{GRADE}[fg{i}];"
                  f"[bg{i}][fg{i}]overlay=0:{PY},setsar=1,format=yuv420p[s{i}]")
fc.append(''.join(f'[s{i}]' for i in range(len(PLAN)))+f'concat=n={len(PLAN)}:v=1:a=0[base]')
n=len(PLAN); ov=[]
def add(path,a,b,fin=0.35,fout=0.3):
    ov.append((path,a,b,fin,fout))
END=starts[-2]
add(O+'title.png',0.0,starts[1]-0.05,0.0,0.4)
add(O+'chrome.png',starts[1],END+0.4,0.5,0.4)
land=[i for i,p in enumerate(PLAN) if p[1] not in PORTRAIT and p[4]!='end']
for i in land: add(O+'frame.png',starts[i],starts[i+1],0.0,0.0)
# captions: merge runs of the same key
i=0
while i<len(PLAN):
    k=PLAN[i][4]; j=i
    while j+1<len(PLAN) and PLAN[j+1][4]==k: j+=1
    if k in CAP: add(O+f'cap_{k}.png',starts[i]+0.08,starts[j+1]-0.06,0.3,0.25)
    i=j+1
add(O+'end.png',END+0.1,DUR,0.8,0.0)
for path,a,b,fi,fo in ov: ins+=['-loop','1','-t',str(DUR),'-i',path]
last='base'
for k,(path,a,b,fi,fo) in enumerate(ov):
    src=n+k; chain=f'[{src}]format=rgba'
    if fi: chain+=f',fade=in:st={a:.3f}:d={fi}:alpha=1'
    if fo: chain+=f',fade=out:st={b-fo:.3f}:d={fo}:alpha=1'
    fc.append(chain+f'[o{k}]'); fc.append(f"[{last}][o{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[m{k}]"); last=f'm{k}'
fc.append(f'[{last}]fade=in:st=0:d=0.4,fade=out:st={DUR-0.6}:d=0.6,format=yuv420p[out]')
ins+=['-ss',str(S0),'-t',str(DUR),'-i',SP+'/scratchpad/oasis/song/mono.wav']
fc.append(f'[{n+len(ov)}:a]aformat=channel_layouts=stereo,afade=in:d=0.3,afade=out:st={DUR-2.5}:d=2.5[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'Oasis_v3_raw.mp4'],check=True)
print('ok',DUR,[round(s,2) for s in starts])
