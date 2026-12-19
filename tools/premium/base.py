# Build a premium base plate: each shot slow push-in (Ken Burns), warm/neutral grade, 0.8 s dissolves.
# usage: base.py ib|bmk out.mp4
import subprocess, sys, json
R='/home/user/eventia'
IB=[(R+'/footage/ib/v1.mp4',0.0,4.0,1.0,'full'),(R+'/renders/ib2/b_clean.mp4',8.4,11.4,1.0,'full'),(R+'/renders/ib2/b_clean.mp4',5.0,8.0,1.0,'full'),
    (R+'/renders/ib2/a_clean.mp4',0.3,4.4,1.0,'full'),(R+'/renders/ib2/a_clean.mp4',10.3,13.8,1.3,'full'),(R+'/footage/ib/v2.mp4',12.6,16.4,1.4,'full'),
    (R+'/footage/ib/v3.mp4',2.4,6.0,1.0,'full'),(R+'/footage/ib/v3.mp4',5.5,9.0,1.6,'full')]
M=R+'/renders/bmk/prep/money_clean_1080.mp4'; P=R+'/renders/bmk/prep/podium_1080.mp4'; D=R+'/footage/bmk2/src.mp4'
BMK=[(P,0.0,1.45,2.0,'full'),(M,0.4,4.6,1.0,'full'),(D,0.0,2.4,1.5,'top'),(M,5.2,9.6,1.0,'full'),(D,4.0,6.0,1.5,'top'),
     (M,10.2,15.0,1.0,'full'),(D,6.2,7.8,1.8,'bot'),(M,16.6,20.8,1.4,'full')]
XF=0.8
plan=IB if sys.argv[1]=='ib' else BMK
GRADE={'ib':'eq=contrast=1.05:saturation=0.9:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02',
       'bmk':'eq=contrast=1.08:saturation=0.95,colorbalance=rs=-0.02:bs=0.03:rh=0.03:bh=-0.02'}[sys.argv[1]]
ins=[]; fc=[]; lens=[]
for i,(src,a,b,spd,mode) in enumerate(plan):
    L=(b-a)*spd; lens.append(L); ins+=['-i',src]
    pre=f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{spd},fps=30"
    if mode=='full':
        pre+=",scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    elif mode=='top':   # marble swatch only (above the source's label line)
        pre+=",crop=720:530:0:0,scale=1080:-2"
    else:               # furniture only (below the source's label line)
        pre+=",crop=720:500:0:780,scale=1080:-2"
    # slow push-in: scale up 6% over the shot, centre crop
    z=f"scale=w='1080*(1+0.06*t/{L:.2f})':h=-2:eval=frame" if mode=='full' else None
    if mode=='full':
        fc.append(pre+f",scale=1152:2048,crop=1080:1920:'36*(1-t/{L:.2f})+36*t/{L:.2f}*0':'64*(1-t/{L:.2f})',{GRADE},setsar=1,format=yuv420p[s{i}]")
    else:  # framed panel on deep navy, gentle drift
        fc.append(pre+f",{GRADE}[p{i}];color=c=0x0d1629:s=1080x1920:r=30:d={L:.3f}[bg{i}];[bg{i}][p{i}]overlay=0:'560-20*t/{L:.2f}':shortest=1,setsar=1,format=yuv420p[s{i}]")
st=[0.0]
for L in lens[:-1]: st.append(st[-1]+L-XF)
last='s0'
for i in range(1,len(plan)):
    fc.append(f'[{last}][s{i}]xfade=transition=fade:duration={XF}:offset={st[i]:.3f}[x{i}]'); last=f'x{i}'
total=st[-1]+lens[-1]
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',sys.argv[2]],check=True)
print(json.dumps({'total':round(total,3),'starts':[round(s,3) for s in st],'lens':[round(l,3) for l in lens]}))
