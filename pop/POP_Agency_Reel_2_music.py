# Original music bed for the POP agency reel (composed here, no samples): 112 BPM, 12 bars + ring-out.
# Bars 0-3 minimal plucks+kick, 4-5 add hats, 6-7 full groove (service roll), bar 8 breath + riser, bar 9 hit ("It POPs"), 10-11 groove, final chord.
import numpy as np, wave, sys
SR=44100; BPM=112; BEAT=60/BPM; BAR=4*BEAT; DUR=12*BAR+1.6
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(7)
def add(sig,st,pan=0.0,g=1.0):
    i=int(st*SR); 
    if i>=N: return
    s=sig[:N-i]*g; L[i:i+len(s)]+=s*np.cos((pan+1)*np.pi/4); R[i:i+len(s)]+=s*np.sin((pan+1)*np.pi/4)
def lp(x,c):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/np.sqrt(1+(f/c)**4); return np.fft.irfft(X,len(x))
midi=lambda m:440*2**((m-69)/12)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/d)
def pluck(f,dur=.5,v=1):
    n=int(dur*SR); t=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*f*k*t) for k,a in enumerate([1,.5,.3,.15],1)); return s*env(n,.003,.18)*v
def kick(v=1):
    n=int(.35*SR); t=np.arange(n)/SR; f=48+90*np.exp(-t*28); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*v
def clap(v=1):
    n=int(.25*SR); s=rng.standard_normal(n); s=s-lp(s,900); return s*env(n,.002,.06)*v
def hat(v=1):
    n=int(.08*SR); s=rng.standard_normal(n); s=s-lp(s,6000); return s*env(n,.001,.02)*v
def sub(f,dur,v=1):
    n=int(dur*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*f*t)*np.minimum(1,t/.01)*np.clip((dur-t)/.05,0,1)*v
def pad(fs,dur,v=1):
    n=int(dur*SR); t=np.arange(n)/SR; s=sum(2*((t*f*2**(d/12)+rng.uniform())%1)-1 for f in fs for d in (-.08,0,.08))
    return lp(s,1400)*np.minimum(1,t/.4)*np.clip((dur-t)/.6,0,1)*v
# progression: Fm - Db - Ab - Eb  (one chord per bar)
CH=[[65,68,72],[61,65,68],[68,72,75],[63,67,70]]; RT=[41,37,44,39]
for b in range(12):
    st=b*BAR; c=CH[b%4]; r=RT[b%4]
    full = b in (6,7,10,11); mid = b in (4,5,9)
    if b==8:   # breath: pad only + riser into bar 9
        add(pad([midi(m) for m in c],BAR,.05),st)
        n=int(BAR*SR); t=np.arange(n)/SR; nz=rng.standard_normal(n); nz=nz-lp(nz,2000)
        add(nz*(t/BAR)**2*.25,st); continue
    add(pad([midi(m) for m in c],BAR+.3,.035 if b<4 else .05),st)
    for k in range(8):                                   # 8th-note plucks, arpeggiated
        m=c[[0,1,2,1,0,2,1,2][k]]+12
        add(pluck(midi(m),.45,.16 if b<4 else .2),st+k*BEAT/2,.35*(-1)**k)
    for k in range(4):
        add(kick(.9 if (full or mid) else .6),st+k*BEAT)
        if b>=4 and k in (1,3): add(clap(.32),st+k*BEAT,.1)
        add(sub(midi(r),BEAT*.9,.32 if (full or mid) else .2),st+k*BEAT)
    if b>=4:
        for k in range(8): add(hat(.12 if k%2 else .07),st+k*BEAT/2+ (BEAT/2 if False else 0),.4*(-1)**k)
    if full:
        for k in range(16): add(hat(.05),st+k*BEAT/4,-.3)
# impact on bar 9 downbeat ("It POPs") and a final chord
add(kick(1.2),9*BAR); n=int(1.5*SR); nz=rng.standard_normal(n); add(lp(nz,3000)*env(n,.002,.35)*.25,9*BAR)
for m in CH[0]: add(pad([midi(m)],2.6,.06),12*BAR-.05); 
for m in [65,68,72,77]: add(pluck(midi(m),1.6,.22),12*BAR)
add(kick(.8),12*BAR)
mix=np.stack([L,R],1); mix/=np.max(np.abs(mix))*1.12
fade=np.ones(N); k=int(1.2*SR); fade[-k:]=np.linspace(1,0,k)**2; mix*=fade[:,None]
with wave.open(sys.argv[1],'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print('dur',DUR,'bar',BAR)
