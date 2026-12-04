"""Cinematic NYE: ambient piano intro -> ticking pulse build -> 3-2-1 hits -> celebration -> warm outro.
Timeline (seconds) is passed in so hits land exactly on the countdown."""
import numpy as np, wave, sys, json
SR = 44100
out = sys.argv[1]; cfg = json.loads(sys.argv[2])
DUR = cfg['dur']; BUILD = cfg['build']; CD = cfg['countdown']  # list of 3 hit times; CELEB = time of 'Happy New Year'
CELEB = cfg['celeb']
N = int(SR * DUR); t_all = np.arange(N) / SR
rng = np.random.default_rng(2027)
def midi(m): return 440 * 2 ** ((m - 69) / 12)
L = np.zeros(N); R = np.zeros(N)
def add(sig, st, pan=0.0, g=1.0):
    i0 = int(st * SR)
    if i0 >= N or i0 < 0: return
    seg = sig[:N - i0] * g
    L[i0:i0 + len(seg)] += seg * np.cos((pan + 1) * np.pi / 4); R[i0:i0 + len(seg)] += seg * np.sin((pan + 1) * np.pi / 4)
def lp(x, c):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / np.sqrt(1 + (f / c) ** 4); return np.fft.irfft(X, len(x))
def hp(x, c): return x - lp(x, c)
def piano(f, dur=4, v=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.0 + .8 * k)) for k, a in enumerate([1, .45, .2, .1, .05], 1))
    return s * np.minimum(1, t / .006) * np.clip((dur - t) / .3, 0, 1) * v
def pad(fs, dur, v=1.0, att=1.5):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        for d in (-.07, 0, .07): s += 2 * ((t * f * 2 ** (d / 12) + rng.uniform()) % 1) - 1
    return lp(s, 1100) * np.minimum(1, t / att) * np.clip((dur - t) / 1.5, 0, 1) * v
# harmony: Am - F - C - G  (cinematic minor -> major lift at celebration)
prog = [[57, 64, 69, 72], [53, 60, 65, 69], [48, 55, 64, 67], [55, 62, 67, 71]]
roots = [45, 41, 48, 43]
BPM = 100; beat = .6; bar = 2.4
# --- intro & build: pads + sparse piano
nb = int(CD[0] / bar) + 1
for b in range(nb):
    st = b * bar; c = prog[b % 4]
    if st >= CD[0]: break
    add(pad([midi(m) for m in c[:3]], bar + 1.5, 1), st, 0, 0.03 if st < BUILD else 0.04)
    for j, m in enumerate([c[1] + 12, c[2] + 12, c[3] + 12, c[2] + 12]):
        add(piano(midi(m), 3, .18 if st < BUILD else .22), st + j * beat, .2 * (-1) ** j)
    add(piano(midi(roots[b % 4]), 4, .3), st, -.2)
# --- build: ticking clock + low pulse 8ths + riser into countdown
def tick(hi=True):
    n = int(.03 * SR); t = np.arange(n) / SR
    return hp(rng.normal(0, 1, n), 3000 if hi else 1800) * np.exp(-t * 200)
t = BUILD; k = 0
while t < CD[0] - .01:
    add(tick(k % 2 == 0), t, .4 * (-1) ** k, .25); t += beat; k += 1
t = BUILD
while t < CD[0] - .01:
    n = int(.28 * SR); tt = np.arange(n) / SR
    b = int((t) / bar) % 4
    add(np.sin(2 * np.pi * midi(roots[b] - 12) * tt) * np.exp(-tt * 6), t, 0, .35); t += beat / 2
n = int((CD[0] - BUILD) * SR); tt = np.arange(n) / SR
add(hp(rng.normal(0, 1, n), 2500) * (tt / tt[-1]) ** 2.5 * .05, BUILD)
# --- countdown hits (big boom + tick)
def boom():
    n = int(1.2 * SR); t = np.arange(n) / SR; f = 38 + 60 * np.exp(-t * 10)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.5) + lp(rng.normal(0, 1, n), 300) * np.exp(-t * 6) * .4
for i, h in enumerate(CD):
    add(boom(), h, 0, .7); add(tick(), h, 0, .6)
    add(pad([midi(m) for m in [45, 52, 57]], .95, .5, .02), h, 0, .03)
# silence gap then celebration
def bell(f, dur=3, v=1):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * np.exp(-t * 1.6) * v
add(boom(), CELEB, 0, .8)
cel = [[48, 55, 60, 64, 67, 72], [53, 60, 65, 69, 72], [43, 55, 59, 62, 67], [48, 55, 60, 64, 67, 72]]
st = CELEB; j = 0
while st < DUR:
    c = cel[j % 4]
    add(pad([midi(m) for m in c[1:5]], bar + 1.5, 1, .3), st, 0, .045)
    for q in range(8):
        add(piano(midi(c[1 + q % 4] + 12), 2.2, .2), st + q * beat / 2, .3 * (-1) ** q)
    add(piano(midi(c[0]), 4, .35), st, -.2)
    for q in range(4):
        n = int(.3 * SR); tt = np.arange(n) / SR; f = 50 + 90 * np.exp(-tt * 30)
        add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9), st + q * beat, 0, .3)
    for q in range(3):
        add(bell(midi(c[2 + q % 3] + 24), 3, .06), st + rng.uniform(0, bar), rng.uniform(-.8, .8))
    st += bar; j += 1
# firework crackles after celeb
for i in range(40):
    tt0 = CELEB + rng.uniform(.2, min(6, DUR - CELEB - .5)); n = int(.6 * SR); tt = np.arange(n) / SR
    cr = np.zeros(n); ix = rng.integers(0, n, 60); cr[ix] = rng.normal(0, 1, 60)
    add(hp(lp(cr, 6000), 1500) * np.exp(-tt * 4), tt0, rng.uniform(-.9, .9), .12)
def rev(x, sd):
    r = np.random.default_rng(sd); n = int(2.6 * SR); t = np.arange(n) / SR
    ir = lp(r.normal(0, 1, n) * np.exp(-t * 2.4), 6000); ir /= np.sqrt((ir ** 2).sum()); m = len(x) + n
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:len(x)]
L2 = L * .75 + rev(L, 1) * .4; R2 = R * .75 + rev(R, 2) * .4
env = np.minimum(1, t_all / 1.2) * np.clip((DUR - t_all) / 2.5, 0, 1); L2 *= env; R2 *= env
mx = max(abs(L2).max(), abs(R2).max()); L2 = np.tanh(L2 / mx * 1.25) * .88; R2 = np.tanh(R2 / mx * 1.25) * .88
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L2, R2], 1) * 32767).astype(np.int16).tobytes())
print('ok')
