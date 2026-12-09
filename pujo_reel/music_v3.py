#!/usr/bin/env python3
"""Original upbeat festive-pop track for the Eventia V3 reel (synthesised, no samples).

Same 112.5 BPM grid as the dhak track (bar = 64 frames), so cuts still land on the beat,
but a different sound: four-on-the-floor kick, claps, hats, plucky arp, bass and warm pad.

Usage: python3 music_v3.py OUT.wav SECONDS [CHAPTER_BARS e.g. 2,5,7,12,15,18] [END_BAR]
"""
import sys
import wave

import numpy as np

SR = 44100
BPM = 112.5
BEAT = 60 / BPM
STEP = BEAT / 4
BAR = 4 * BEAT
rng = np.random.default_rng(5)
t_ = lambda d: np.arange(int(d * SR)) / SR
midi = lambda m: 440 * 2 ** ((m - 69) / 12)


def place(buf, t, sig, g=1.0):
    i = int(round(t * SR))
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += g * sig[: j - i]


def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s
        y[i] = s
    return y


def kick():
    t = t_(0.35)
    f = 48 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 1.1


def clap():
    t = t_(0.22)
    n = rng.standard_normal(len(t))
    n = n - lp(n, 900)
    e = np.exp(-t * 22) + 0.6 * np.exp(-((t - 0.012) % 0.02) * 60) * (t < 0.04)
    return n * e * 0.5


def hat(open_=False):
    t = t_(0.22 if open_ else 0.05)
    n = rng.standard_normal(len(t))
    n = n - lp(n, 6000)
    return n * np.exp(-t * (14 if open_ else 90)) * 0.22


def pluck(f, d=0.28):
    t = t_(d)
    s = sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3)) * 0.35
    return s * np.exp(-t * 11)


def bass(f, d=BEAT * 0.9):
    t = t_(d)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) * 0.9


def pad(freqs, d):
    t = t_(d)
    s = sum(np.sin(2 * np.pi * f * t + p) + 0.5 * np.sin(2 * np.pi * f * 1.004 * t)
            for f in freqs for p in (0, 1.7)) / (len(freqs) * 3)
    e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)
    return s * e * 0.35


def riser(d):
    t = t_(d)
    n = rng.standard_normal(len(t))
    n = n - lp(n, 1500)
    return n * (t / d) ** 2 * 0.4


def impact():
    t = t_(1.8)
    n = rng.standard_normal(len(t))
    return (np.sin(2 * np.pi * 42 * t) * np.exp(-t * 2.2) + 0.25 * lp(n, 600) * np.exp(-t * 4)) * 0.9


def reverb(x, sec=1.2, mix=0.2):
    n = int(sec * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.3 * SR))
    ir = lp(ir, 3500)
    ir /= np.abs(ir).sum() ** 0.5 * 12
    y = np.convolve(x, ir)[: len(x)]
    return x + mix * y


# chords (root midi, third, fifth): Am - F - C - G, one per bar, repeated
PROG = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
ARP = [0, 1, 2, 1, 2, 1, 2, 1]


def build(seconds, chapter_bars=(2, 5, 7, 12, 15, 18), end_bar=21):
    n = int((seconds + 1) * SR)
    drums, tonal, fx = np.zeros(n), np.zeros(n), np.zeros(n)
    K, C, HC, HO = kick(), clap(), hat(), hat(True)
    nbars = int(seconds / BAR) + 1
    for b in range(nbars):
        t0 = b * BAR
        chord = PROG[b % 4]
        hook = b < 2
        outro = b >= end_bar
        groove = not hook or b >= 1
        # drums: sparse intro bar, full groove afterwards, fade out in the outro
        if b >= 1 and b < end_bar + 2:
            for q in range(4):
                place(drums, t0 + q * BEAT, K, 1.0)
                place(drums, t0 + q * BEAT + BEAT / 2, HO, 0.7)
            for q in (1, 3):
                place(drums, t0 + q * BEAT, C, 1.0)
            for s in range(16):
                place(drums, t0 + s * STEP, HC, 0.6 if s % 2 else 0.9)
        # bass: root on offbeats
        if b >= 1:
            for q in range(4):
                place(tonal, t0 + q * BEAT + BEAT / 2, bass(midi(chord[0] - 12)), 0.8)
        # arp on 8ths
        if b >= 2 or hook:
            for s in range(8):
                note = chord[ARP[s]] + (12 if s % 4 == 3 else 0) + 12
                place(tonal, t0 + s * STEP * 2, pluck(midi(note)), 0.55 if not outro else 0.4)
        place(tonal, t0, pad([midi(m) for m in chord], BAR), 0.9)
        # riser into chapter changes, impact on the downbeat
        if b in chapter_bars:
            place(fx, t0 - 2 * BEAT, riser(2 * BEAT) if t0 >= 2 * BEAT else riser(BEAT), 1.0)
            place(fx, t0, impact(), 1.0)
    # outro: big hit and tail
    place(fx, end_bar * BAR, impact(), 1.2)
    out = drums + tonal + fx
    out = reverb(out)
    out = out[: int(seconds * SR)]
    fo = int(2.5 * SR)
    out[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    out[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    out = np.tanh(out * 1.3) / np.tanh(1.3)
    out /= np.abs(out).max() / 0.89
    return np.stack([out, np.roll(out, 90)], 1)


if __name__ == "__main__":
    out, seconds = sys.argv[1], float(sys.argv[2])
    kw = {}
    if len(sys.argv) > 3:
        kw["chapter_bars"] = tuple(int(x) for x in sys.argv[3].split(","))
    if len(sys.argv) > 4:
        kw["end_bar"] = int(sys.argv[4])
    mix = build(seconds, **kw)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())
    print("wrote", out)
