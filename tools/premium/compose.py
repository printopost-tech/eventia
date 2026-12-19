# Original premium beds (composed here, no samples). usage: compose.py ib|bmk dur out.wav
import numpy as np, wave, sys
SR=44100; kind=sys.argv[1]; DUR=float(sys.argv[2]); N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(11 if kind=='ib' else 23)
midi=lambda m:440*2**((m-69)/12)
def add(sig,st,pan=0.0,g=1.0):
    i=int(st*SR)
    if i>=N or i<0: return
    s=sig[:N-i]*g; L[i:i+len(s)]+=s*np.cos((pan+1)*np.pi/4); R[i:i+len(s)]+=s*np.sin((pan+1)*np.pi/4)
def lp(x,c):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/np.sqrt(1+(f/c)**4); return np.fft.irfft(X,len(x))
def piano(f,dur=4,v=1.0):
    n=int(dur*SR); t=np.arange(n)/SR
    s=sum(a*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(0.9+.7*k)) for k,a in enumerate([1,.42,.18,.08,.04],1))
    return s*np.minimum(1,t/.006)*np.clip((dur-t)/.4,0,1)*v
def pad(fs,dur,v=1.0,att=1.2,cut=1200):
    n=int(dur*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for f in fs:
        for d in (-.07,0,.07): s+=2*((t*f*2**(d/12)+rng.uniform())%1)-1
    return lp(s,cut)*np.minimum(1,t/att)*np.clip((dur-t)/1.2,0,1)*v
def strings(fs,dur,v=1.0):
    n=int(dur*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for f in fs:
        vib=1+0.004*np.sin(2*np.pi*5.2*t)
        for d in (-.05,0,.05): s+=np.sin(2*np.pi*np.cumsum(np.full(n,f*2**(d/12))*vib)/SR)+.35*np.sin(4*np.pi*np.cumsum(np.full(n,f*2**(d/12))*vib)/SR)
    return lp(s,2500)*np.minimum(1,t/1.0)*np.clip((dur-t)/1.0,0,1)*v
def thump(v=1):
    n=int(.5*SR); t=np.arange(n)/SR; f=42+40*np.exp(-t*18); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*6)*v
if kind=='ib':   # 72 BPM, Cmaj7 - Am9 - Fmaj7 - G6sus : calm, warm
    BEAT=60/72; BAR=4*BEAT
    prog=[[60,64,67,71],[57,60,64,67,71],[53,57,60,64],[55,60,62,64]]; roots=[36,33,41,43]
    nb=int(DUR/BAR)+1
    for b in range(nb):
        st=b*BAR; c=prog[b%4]
        add(pad([midi(m) for m in c[:4]],BAR+1.2,1,att=1.5,cut=1000),st,0,.028)
        add(piano(midi(roots[b%4]+12),BAR+1,.30),st,-.15)
        arp=[c[0]+12,c[2]+12,c[1]+24,c[2]+12,c[3]+12,c[1]+24]
        for j,m in enumerate(arp if b%2==0 else arp[:4]):
            add(piano(midi(m),2.6,.16),st+j*BAR/6+(0.03*(j%2)),.35*(-1)**j)
    final=prog[0]
else:            # 80 BPM, Dm - Bb - F - C(sus) : cinematic, assured
    BEAT=60/80; BAR=4*BEAT
    prog=[[62,65,69],[58,62,65],[60,65,69],[60,64,67]]; roots=[38,34,41,36]
    nb=int(DUR/BAR)+1
    for b in range(nb):
        st=b*BAR; c=prog[b%4]
        add(strings([midi(m) for m in c],BAR+.8,1),st,0,.020 if b<2 else .028)
        add(pad([midi(roots[b%4]+12)],BAR+.8,1,att=.6,cut=500),st,0,.05)
        for k in range(4):
            if b>=2: add(thump(.32 if k%2==0 else .18),st+k*BEAT)
        for j,m in enumerate([c[0]+12,c[1]+12,c[2]+12,c[1]+12,c[2]+12,c[0]+24,c[2]+12,c[1]+12]):
            add(piano(midi(m),2.2,.15 if b<2 else .17),st+j*BEAT/2,.3*(-1)**j)
    final=[62,65,69]
# resolve: a final chord on the last bar line, ringing out
end=max(0.0,DUR-3.2)
for m in final: add(piano(midi(m+12),3.4,.2),end,0)
add(piano(midi(final[0]),3.4,.28),end,-.1)
mix=np.stack([L,R],1)
# soft room: two short tapped echoes
for d,g in ((0.083,.22),(0.141,.15)):
    k=int(d*SR); mix[k:]+=mix[:-k]*g
mix/=np.max(np.abs(mix))*1.15
fade=np.ones(N); k=int(2.0*SR); fade[-k:]=np.linspace(1,0,k)**1.5; fade[:int(.15*SR)]=np.linspace(0,1,int(.15*SR))
mix*=fade[:,None]
with wave.open(sys.argv[3],'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print(kind,'ok',DUR)
