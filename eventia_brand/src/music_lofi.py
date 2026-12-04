"""Lo-fi chill: Rhodes-style chords, swung soft drums, warm bass, vinyl crackle. 84 BPM."""
import numpy as np, wave, sys
SR = 44100; DUR = float(sys.argv[2]); N = int(SR * DUR); t_all = np.arange(N) / SR
rng = np.random.default_rng(84)
BPM = 84; beat = 60 / BPM; bar = 4 * beat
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
# Fmaj9  Em7  Dm9  Cmaj7(add9)
chords = [[53, 57, 60, 64, 67], [52, 55, 59, 62, 66], [50, 53, 57, 60, 64], [48, 52, 55, 59, 62]]
bass = [41, 40, 38, 36]
def rhodes(f, dur, vel):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t + 0.6 * np.sin(2 * np.pi * f * t) * np.exp(-t * 3))  # light FM bark
    s += 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4)
    env = np.exp(-t * 0.9) * np.minimum(1, t / 0.004) * np.clip((dur - t) / 0.25, 0, 1)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.2 * t)
    return s * env * trem * vel
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR; f = 48 + 70 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8)
def snare():
    n = int(.25 * SR); t = np.arange(n) / SR
    return lp(hp(rng.normal(0, 1, n), 1500), 6000) * np.exp(-t * 16) + 0.3 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
def hat():
    n = int(.06 * SR); t = np.arange(n) / SR; return hp(rng.normal(0, 1, n), 7000) * np.exp(-t * 60)
nb = int(np.ceil(DUR / bar)) + 1
for b in range(nb):
    st = b * bar; c = chords[b % 4]
    # chords: on 1 and the "and" of 2 (syncopated lofi comp)
    for off, v in ((0, .9), (1.5 * beat, .55), (3 * beat, .4)):
        for k, m in enumerate(c):
            add(rhodes(midi(m), bar - off + .2, v * .16), st + off + k * 0.012, -0.3 + k * 0.15)
    # bass
    for off, ln in ((0, 1.4), (1.5 * beat, .4), (2 * beat, 1.6)):
        n = int(ln * beat * SR); tt = np.arange(n) / SR
        add(np.sin(2 * np.pi * midi(bass[b % 4]) * tt) * np.exp(-tt * 1.5) * np.minimum(1, tt / .01), st + off, 0, 0.32)
    if b == 0: continue  # intro bar: no drums
    for q in range(4):
        sw = 0.06 * beat
        if q in (0, 2): add(kick(), st + q * beat, 0, .55)
        if q == 2 and b % 2: add(kick(), st + 2.5 * beat + sw, 0, .3)
        if q in (1, 3): add(snare(), st + q * beat, .05, .18)
        add(hat(), st + q * beat, .3, .05); add(hat(), st + q * beat + beat / 2 + sw, .3, .035)
# vinyl crackle + hiss
cr = np.zeros(N); idx = rng.integers(0, N, int(DUR * 25)); cr[idx] = rng.normal(0, 1, len(idx)) * rng.uniform(.2, 1, len(idx))
cr = lp(cr, 5000) * 0.25 + lp(rng.normal(0, 1, N), 4000) * 0.004
L += cr; R += np.roll(cr, 700)
# tape low-pass and wobble-free warmth
L = lp(L, 7000); R = lp(R, 7000)
env = np.minimum(1, t_all / 1.0) * np.clip((DUR - t_all) / 2.5, 0, 1); L *= env; R *= env
mx = max(abs(L).max(), abs(R).max()); L = np.tanh(L / mx * 1.3) * .88; R = np.tanh(R / mx * 1.3) * .88
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([L, R], 1) * 32767).astype(np.int16).tobytes())
print('ok')
