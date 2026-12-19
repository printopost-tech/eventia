# Divine Oasis – New Year party reel v4 (31 Dec – 1 Jan). Beat-cut to the client's own track (from 44.14 s).
# Oasis footage + generic party mood clips (crowd/confetti/fireworks). Nothing taken from the reference resort's video.
import subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SP='/tmp/claude-0/-home-user-eventia/9dd88e11-256a-5a9b-9363-f4a9b55d5f9f'; SEG=SP+'/scratchpad/oasis/seg_real'; G='/home/user/eventia/footage/oasis4'
T='/home/user/eventia/renders/oasis4/'; O=T+'ov/'; FD=SP+'/scratchpad/fonts/'; f=lambda n,s: ImageFont.truetype(FD+n,s)
W,H=1080,1920; GOLD=(236,200,130); CREAM=(255,246,230); NAVY=(10,14,30)
B=np.load(SP+'/scratchpad/oasis/song/beats.npy'); S0=44.14; B=B[B>=S0-0.01]-S0; bt=lambda i: round(float(B[i]),3)
def src(n): return f'{G}/{n}.mp4' if n.startswith('c') and len(n)==2 else f'{SEG}/{n}.mp4'
PORT={'dji_fly_20260505_213416','dji_fly_20260505_214014','POOL_NEW','BUFFET','c1','c2','c3','c4'}
# (beat, clip, ss, speed, overlay)
PLAN=[(0,'dji_fly_20260505_213416',0.0,1.0,'title'),(8,'C0163',2.0,1,'ready'),(12,'C0165',0.5,1,'ready'),
      (16,'c1',0.0,1,None),(18,'C0252',0.5,1,'w_dj'),(20,'c2',0.6,1,None),(22,'C0236',2.0,1,'w_band'),
      (24,'POOL_NEW',1.0,1,'w_pool'),(26,'dji_fly_20260505_214014',2.0,1,None),(28,'c4',3.0,1,'w_fire'),(30,'c4',34.0,1,None),
      (32,'C0133',1.0,1,'w_chhau'),(34,'C0083',2.0,1,None),(36,'BUFFET',0.0,1,'w_food'),
      (38,'C0149',1.0,1,'welcome'),(42,'C0171',1.0,1,'welcome'),(44,'c4',20.0,1,'oasis'),(48,'dji_fly_20260505_213416',5.0,0.6,'end')]
starts=[bt(p[0]) for p in PLAN]; starts[0]=0.0; DUR=round(bt(56)+1.4,3); starts.append(DUR)
def ct(d,y,t,fnt,fill,sp=0):
    w=sum(d.textlength(c,font=fnt) for c in t)+sp*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=fnt,fill=fill); x+=d.textlength(c,font=fnt)+sp
def soft(im,fn,blur=16,a=210):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); fn(ImageDraw.Draw(sh),(0,0,0,a)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur))); fn(ImageDraw.Draw(im),None)
logo=Image.open(SP+'/images/2.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
L=lambda h: logo.resize((logo.width*h//logo.height,h),Image.LANCZOS)
def layer(name,fn,logo_h=None,logo_y=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    if logo_h: lg=L(logo_h); im.alpha_composite(lg,((W-lg.width)//2,logo_y))
    soft(im,fn); im.save(O+name+'.png')
# chrome: small logo top + phone low (from the first cut to the end card)
ch=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ch)
for y in range(0,300): d.line([(0,y),(W,y)],fill=(5,6,14,int(160*(1-y/300)**1.5)))
for y in range(1400,H): d.line([(0,y),(W,y)],fill=(5,6,14,int(210*((y-1400)/520)**1.2)))
ch.alpha_composite(L(120),((W-L(120).width)//2,96))
soft(ch,lambda d,c:(ct(d,1600,'BOOK NOW  ·  +91 99039 89950',f('mont600.ttf',36),c or CREAM,2),ct(d,1656,'@the_divine_oasis_resort',f('mont500.ttf',28),c or GOLD,2)),blur=10)
ch.save(O+'chrome.png')
layer('title',lambda d,c:(ct(d,1000,'NEW YEAR CELEBRATION',f('mont600.ttf',32),c or GOLD,10),ct(d,1060,'31 Dec – 1 Jan',f('corm_it.ttf',132),c or CREAM,1),
                          ct(d,1225,'AJODHYA HILLTOP · PURULIA',f('mont500.ttf',28),c or CREAM,7)),logo_h=250,logo_y=520)
layer('ready',lambda d,c:(ct(d,1060,'Get ready to witness',f('corm_it.ttf',96),c or CREAM,1),ct(d,1175,'a brand-new celebration',f('corm_it.ttf',96),c or GOLD,1)))
for k,(kick,word) in {'w_dj':('31 DEC','DJ NIGHT'),'w_band':('31 DEC','LIVE BAND'),'w_pool':('31 DEC','POOL PARTY'),'w_fire':('MIDNIGHT','FIREWORKS'),
                      'w_chhau':('ON STAGE','CHHAU & TRIBAL DANCE'),'w_food':('ALL NIGHT','SNACKS · DINNER')}.items():
    layer(k,lambda d,c,kick=kick,word=word:(ct(d,1040,kick,f('mont600.ttf',30),c or GOLD,10),ct(d,1090,word,f('dmserif.ttf',120 if len(word)<12 else 84),c or CREAM,4)))
layer('welcome',lambda d,c:(ct(d,1050,'Welcome',f('corm_it.ttf',130),c or CREAM,1),ct(d,1200,'to the party',f('corm_it.ttf',100),c or GOLD,1)))
layer('oasis',lambda d,c:(ct(d,1060,'at The Divine Oasis Resort',f('corm_it.ttf',84),c or CREAM,1),ct(d,1170,'COME CELEBRATE WITH US',f('mont600.ttf',30),c or GOLD,9)))
# end card
ec=Image.new('RGBA',(W,H),NAVY+(212,)); d=ImageDraw.Draw(ec); lg=L(300); ec.alpha_composite(lg,((W-lg.width)//2,300))
ct(d,665,'Book your place',f('corm_it.ttf',110),CREAM,1)
ct(d,805,'NEW YEAR CELEBRATION · 31 DEC – 1 JAN',f('mont600.ttf',28),GOLD,4)
d.line((470,865,610,865),fill=GOLD,width=2)
ct(d,895,'DJ · LIVE BAND · POOL PARTY · FIREWORKS',f('mont500.ttf',26),CREAM,3)
ct(d,937,'CHHAU & TRIBAL DANCE · SNACKS · DINNER · BREAKFAST',f('mont500.ttf',24),CREAM,2)
d.rounded_rectangle((220,1010,860,1114),radius=52,outline=GOLD,width=3,fill=(236,200,130,30)); ct(d,1030,'+91 99039 89950',f('mont600.ttf',54),CREAM,2)
ct(d,1150,'@the_divine_oasis_resort',f('mont500.ttf',32),GOLD,2)
ct(d,1205,'AJODHYA HILLTOP · PURULIA',f('mont500.ttf',28),CREAM,6)
ec.save(O+'end.png')
# ---- video
GR='colorbalance=rs=0.03:bs=0.02:rh=0.04:bh=-0.03,eq=contrast=1.08:saturation=1.08:gamma=0.97'
ins=[]; fc=[]
for i,(bi,clip,ss,spd,ov) in enumerate(PLAN):
    D=starts[i+1]-starts[i]; ins+=['-ss',str(ss),'-t',str(round(D*spd+0.15,3)),'-i',src(clip)]
    pre=f"[{i}:v]setpts=(PTS-STARTPTS)/{spd},fps=30,trim=duration={D:.3f},setpts=PTS-STARTPTS"
    if clip in PORT: fc.append(f"{pre},scale=1134:2016,crop=1080:1920:27:'48*t/{D:.3f}',{GR},setsar=1,format=yuv420p[s{i}]")
    else: fc.append(f"{pre},scale=-2:2016,crop=1080:1920:'(iw-1080)/2':'48*t/{D:.3f}',{GR},setsar=1,format=yuv420p[s{i}]")
fc.append(''.join(f'[s{i}]' for i in range(len(PLAN)))+f'concat=n={len(PLAN)}:v=1:a=0[base]')
n=len(PLAN); ov=[]; END=starts[-2]
ov.append(('title',0.0,starts[1]-0.05,0.0,0.3)); ov.append(('chrome',starts[1],END+0.3,0.4,0.3))
i=0
while i<len(PLAN):
    k=PLAN[i][4]; j=i
    while j+1<len(PLAN) and PLAN[j+1][4]==k: j+=1
    if k and k not in ('title','end'): ov.append((k,starts[i]+0.04,starts[j+1]-0.04,0.18,0.15))
    i=j+1
ov.append(('end',END+0.1,DUR,0.6,0.0))
for name,*_ in ov: ins+=['-loop','1','-t',str(DUR),'-i',O+name+'.png']
last='base'
for k,(name,a,b,fi,fo) in enumerate(ov):
    ch_=f'[{n+k}]format=rgba'+(f',fade=in:st={a:.3f}:d={fi}:alpha=1' if fi else '')+(f',fade=out:st={b-fo:.3f}:d={fo}:alpha=1' if fo else '')
    fc.append(ch_+f'[o{k}]'); fc.append(f"[{last}][o{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[m{k}]"); last=f'm{k}'
fc.append(f'[{last}]fade=in:st=0:d=0.3,fade=out:st={DUR-0.6}:d=0.6,format=yuv420p[out]')
ins+=['-ss',str(S0),'-t',str(DUR),'-i',SP+'/scratchpad/oasis/song/mono.wav']
fc.append(f'[{n+len(ov)}:a]aformat=channel_layouts=stereo,afade=in:d=0.2,afade=out:st={DUR-2.2}:d=2.2[aout]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map','[aout]','-t',str(DUR),
  '-c:v','libx264','-crf','19','-preset','medium','-maxrate','10M','-bufsize','20M','-c:a','aac','-b:a','192k','-ar','48000',
  '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',T+'Oasis_v4_raw.mp4'],check=True)
print('ok',DUR,[round(s,2) for s in starts])
