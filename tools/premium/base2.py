# plates for the two new reels. usage: base2.py ib|bmk out.mp4
import subprocess, sys, json
A='/home/user/eventia/footage/new3/a.mp4'; B='/home/user/eventia/footage/new3/b.mp4'
GR={'ib':'eq=contrast=1.04:saturation=0.92:gamma=0.98,colorbalance=rs=0.03:bs=-0.03:rm=0.02:bm=-0.02',
    'bmk':'eq=contrast=1.08:saturation=0.9,colorbalance=rs=-0.02:bs=0.03:rh=0.02:bh=-0.02'}
if sys.argv[1]=='ib':   # keep the snap cuts: continuous 3.0-15.65, then the last room slowed for the end card
    plan=[(B,3.0,15.65,1.0),(B,15.65,18.08,2.0)]; XF=0.0
else:
    plan=[(A,0.3,4.0,1.25),(A,4.3,6.8,1.0),(A,9.8,12.3,1.0),(A,15.1,17.6,1.2),(A,12.5,14.9,1.0),(A,20.5,25.35,1.3)]; XF=0.7
g=GR[sys.argv[1]]; ins=[]; fc=[]; lens=[]
for i,(s,a,b,spd) in enumerate(plan):
    L=(b-a)*spd; lens.append(L); ins+=['-i',s]
    push = sys.argv[1]=='bmk' or i==len(plan)-1
    crop = f",scale=1134:2016,crop=1080:1920:'27':'48*(1-t/{L:.2f})'" if push else ",scale=1080:1920"
    fc.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{spd},fps=30{crop},{g},setsar=1,format=yuv420p[s{i}]")
st=[0.0]
for L in lens[:-1]: st.append(st[-1]+L-XF)
if XF>0:
    last='s0'
    for i in range(1,len(plan)):
        fc.append(f'[{last}][s{i}]xfade=transition=fade:duration={XF}:offset={st[i]:.3f}[x{i}]'); last=f'x{i}'
else:
    fc.append(''.join(f'[s{i}]' for i in range(len(plan)))+f'concat=n={len(plan)}:v=1:a=0[x]'); last='x'
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map',f'[{last}]','-an','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',sys.argv[2]],check=True)
print(json.dumps({'total':round(st[-1]+lens[-1],3),'starts':[round(x,3) for x in st]}))
