#!/usr/bin/env python3
"""Synthesise an original, royalty-free dark phonk/trap beat (no samples, no third-party music).

Usage: python3 tools/make_beat.py <seconds> <out.wav> [seed] [style]
  style: phonk (cowbell melody, default) | trap (bell/pluck melody) | ambient (pads + slow drums)
Same seed -> same beat. Use a new seed (e.g. the date as YYYYMMDD) for every reel.
"""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
secs = float(sys.argv[1]); out = sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
style = sys.argv[4] if len(sys.argv) > 4 else "phonk"
rng = np.random.default_rng(seed)

bpm = {"phonk": rng.choice([128, 132, 136, 140]), "trap": rng.choice([140, 144, 150]),
       "ambient": rng.choice([80, 86, 90])}[style]
beat = 60.0 / bpm; step = beat / 4  # 16th notes
N = int(secs * SR) + SR
L = np.zeros(N); R = np.zeros(N)
root = 36 + int(rng.integers(0, 7))          # MIDI root (C2..F#2)
minor = [0, 2, 3, 5, 7, 8, 10]
prog = [[0, 3, 7], [8, 12, 15], [5, 8, 12], [7, 10, 14]]
if rng.random() < .5: prog = [[0, 3, 7], [5, 8, 12], [8, 12, 15], [10, 14, 17]]

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x)
def add(sig, t, pan=0.0, gain=1.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0)); R[i:i + len(s)] += s * (1 + min(pan, 0))

def kick():
    t = np.arange(int(.35 * SR)) / SR
    f = 45 + 110 * np.exp(-t * 30)
    return np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9))
def clap():
    t = np.arange(int(.25 * SR)) / SR
    n = filt(rng.standard_normal(len(t)), "bandpass", [900, 3500]) * np.exp(-t * 22)
    return n / np.max(np.abs(n))
def hat(dec=60):
    t = np.arange(int(.08 * SR)) / SR
    n = filt(rng.standard_normal(len(t)), "highpass", 7000) * np.exp(-t * dec)
    return n / (np.max(np.abs(n)) + 1e-9)
def bass808(m, dur, glide_to=None):
    t = np.arange(int(dur * SR)) / SR
    f = np.full(len(t), hz(m))
    if glide_to is not None: f = hz(m) + (hz(glide_to) - hz(m)) * np.clip((t - dur * .6) / (dur * .3), 0, 1)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t * 200) * np.exp(-t * 1.2) * np.clip((dur - t) * 40, 0, 1)
    return np.tanh(3 * x) * env
def cowbell(m, dur=.22):
    t = np.arange(int(dur * SR)) / SR
    f = hz(m)
    x = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.48 * t))
    x = filt(x, "bandpass", [400, 4000]) * np.exp(-t * 14)
    return x / (np.max(np.abs(x)) + 1e-9)
def bell(m, dur=.6):
    t = np.arange(int(dur * SR)) / SR
    f = hz(m)
    x = np.sin(2 * np.pi * f * t + 2.2 * np.exp(-t * 6) * np.sin(2 * np.pi * f * 3.5 * t))
    return x * np.exp(-t * 5)
def pad(chord, dur):
    t = np.arange(int(dur * SR)) / SR
    x = np.zeros(len(t))
    for n in chord:
        for d in (-0.12, 0.0, 0.11):
            ph = rng.random()
            x += 2 * ((hz(n + 24) * (1 + d / 100 * 3) * t + ph) % 1) - 1
    x = filt(x, "lowpass", 900 if style != "ambient" else 1400)
    env = np.minimum(1, t / .4) * np.minimum(1, (dur - t) / .3)
    return x * env / (len(chord) * 3)

bar = beat * 4
bars = int(np.ceil(secs / bar)) + 1
kick_env = np.ones(N)
# melody: 16-step pattern over the minor scale, repeated with small variation
mel_steps = [s for s in range(16) if rng.random() < (.55 if style == "phonk" else .35)]
mel_notes = {s: root + 24 + minor[int(rng.integers(0, 7))] + (12 if rng.random() < .25 else 0) for s in mel_steps}
intro_bars = 1 if secs > 6 else 0
for b in range(bars):
    t0 = b * bar
    ch = prog[b % len(prog)]
    pd = pad([root + c for c in ch], bar + .05)
    add(pd, t0, -.3, .30); add(pd, t0 + .012, .3, .30)
    if b < intro_bars and style != "ambient":
        for s in mel_steps:
            add(cowbell(mel_notes[s]) if style == "phonk" else bell(mel_notes[s]), t0 + s * step, .2, .25)
        continue
    # drums: half-time feel
    kicks = [0, 10] if rng.random() < .5 else [0, 7, 10]
    if style == "ambient": kicks = [0, 8]
    for s in kicks:
        add(kick(), t0 + s * step, 0, .9)
        i = int((t0 + s * step) * SR); k = np.linspace(.35, 1, int(.18 * SR)); kick_env[i:i + len(k)] = k[: max(0, N - i)]
    add(clap(), t0 + 8 * step, 0, .55)
    if style != "ambient":
        for s in range(0, 16, 2):
            add(hat(), t0 + s * step, .25, .22 + .06 * (s % 4 == 0))
        if b % 2 == 1:  # hi-hat roll
            for k in range(6): add(hat(90), t0 + 12 * step + k * step / 2, -.25, .16)
    # 808 following chord roots
    add(bass808(root + ch[0] - 12, beat * 2.6, glide_to=root + prog[(b + 1) % len(prog)][0] - 12 if rng.random() < .5 else None), t0, 0, .75)
    add(bass808(root + ch[0] - 12, beat * 1.2), t0 + 10 * step, 0, .6)
    for s in mel_steps:
        m = mel_notes[s] + (12 if (b % 4 == 3 and rng.random() < .3) else 0)
        if style == "phonk": add(cowbell(m), t0 + s * step, .2 if s % 2 else -.2, .32)
        elif style == "trap": add(bell(m), t0 + s * step, .15, .22)
        elif s % 4 == 0: add(bell(m, 1.2), t0 + s * step, .1, .12)

mix = np.stack([L, R], 1)[: int(secs * SR)]
mix *= kick_env[: len(mix), None] ** .5 * .5 + .5   # light pump
mix /= np.max(np.abs(mix)) + 1e-9
mix = np.tanh(mix * 1.3)
mix /= np.max(np.abs(mix)) + 1e-9
fade = int(.6 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]; mix[:int(.03 * SR)] *= np.linspace(0, 1, int(.03 * SR))[:, None]
wavfile.write(out, SR, (mix * .89 * 32767).astype(np.int16))
print("ok", out, f"{bpm} bpm", style, "seed", seed)
