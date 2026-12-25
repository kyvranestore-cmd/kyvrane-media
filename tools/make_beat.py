#!/usr/bin/env python3
"""Synthesise an original, royalty-free beat in current short-video styles (no samples, no third-party music).

Usage: python3 tools/make_beat.py <seconds> <out.wav> [seed] [style]
  style: funk    – Brazilian phonk / funk automotivo (~128-132 bpm, tamborzao groove, distorted slide-808, vocal-chop stabs)
         drift   – drift phonk (~150-160 bpm, distorted cowbell melody, heavy 808, fast hats)
         jersey  – Jersey club (~140-150 bpm, bouncy triplet kicks, chops, bright synth)
         drill   – UK drill (~142 bpm, sliding 808s, triplet hats, dark keys)
         phonk / trap / ambient – kept as aliases (phonk->drift, trap->drill, ambient->slow drill without hats)
Structure: short filtered intro with riser -> impact -> drop (cuts in reels land on bars).
Same seed -> same beat. Use a new seed (e.g. YYYYMMDD) and rotate styles.
"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
secs = float(sys.argv[1]); out = sys.argv[2]
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
style = sys.argv[4] if len(sys.argv) > 4 else "funk"
style = {"phonk": "drift", "trap": "drill"}.get(style, style)
ambient = style == "ambient"
if ambient: style = "drill"
rng = np.random.default_rng(seed)
bpm = int({"funk": rng.choice([128, 130, 132]), "drift": rng.choice([150, 155, 160]),
           "jersey": rng.choice([140, 145, 150]), "drill": rng.choice([140, 142, 144])}[style])
if ambient: bpm = 90
beat = 60.0 / bpm; s16 = beat / 4; bar = beat * 4
N = int(secs * SR) + 2 * SR
L = np.zeros(N); R = np.zeros(N); BUS = {"rev": np.zeros(N)}
root = 33 + int(rng.integers(0, 8))          # A1..E2
minor = [0, 2, 3, 5, 7, 8, 10]; phryg = [0, 1, 3, 5, 7, 8, 10]
scale = phryg if style in ("drift", "drill") and rng.random() < .6 else minor
progs = [[0, 8, 5, 7], [0, 5, 8, 7], [0, 3, 8, 7], [0, 10, 8, 7], [0, 0, 8, 10]]
prog = progs[int(rng.integers(0, len(progs)))]

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def filt(x, kind, f, order=2): return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x)
def T(d): return np.arange(int(d * SR)) / SR
def norm(x): return x / (np.max(np.abs(x)) + 1e-9)
def add(sig, t, pan=0.0, gain=1.0, rev=0.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * (1 - max(pan, 0)); R[i:i + len(s)] += s * (1 + min(pan, 0))
    if rev: BUS["rev"][i:i + len(s)] += s * rev

# ---------- instruments ----------
def kick(punch=1.0):
    t = T(.4); f = 48 + 150 * np.exp(-t * 35)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    click = filt(rng.standard_normal(len(t)), "highpass", 3000) * np.exp(-t * 300) * .4
    return np.tanh(3 * punch * (x + click))
def snare():
    t = T(.3)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    n = filt(rng.standard_normal(len(t)), "bandpass", [1500, 8000]) * np.exp(-t * 16)
    return norm(np.tanh(2 * (body * .6 + n)))
def clap():
    t = T(.3); env = np.zeros(len(t))
    for d in (0, .011, .022): env += (t >= d) * np.exp(-np.clip(t - d, 0, None) * (60 if d < .02 else 18))
    return norm(filt(rng.standard_normal(len(t)), "bandpass", [1000, 5000]) * env)
def hat(dec=55, open_=False):
    t = T(.35 if open_ else .07)
    x = sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (3200, 4500, 5900, 7100, 8300))
    x = filt(x + rng.standard_normal(len(t)) * 2, "highpass", 7500) * np.exp(-t * (8 if open_ else dec))
    return norm(x)
def perc(f=900, dec=25):     # rim / conga-ish for tamborzao
    t = T(.15); return np.sin(2 * np.pi * f * t * (1 + .3 * np.exp(-t * 60))) * np.exp(-t * dec)
def sub808(m, dur, to=None, dist=2.5):
    t = T(dur); f = np.full(len(t), hz(m))
    if to is not None:
        k = np.clip((t - dur * .45) / (dur * .25), 0, 1); f = hz(m) * (hz(to) / hz(m)) ** k
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.minimum(1, t * 300) * np.exp(-t * .9) * np.clip((dur - t) * 60, 0, 1)
    x = np.tanh(dist * x) * env
    return x + filt(np.tanh(6 * x), "bandpass", [300, 2500]) * .25   # grit so it is audible on phones
def cowbell(m, dur=.25):
    t = T(dur); f = hz(m)
    x = np.sign(np.sin(2 * np.pi * f * t)) + .8 * np.sign(np.sin(2 * np.pi * f * 1.5 * t))
    x = np.tanh(3 * filt(x, "bandpass", [500, 5000])) * np.exp(-t * 9)
    return norm(x)
def chop(m, dur, vowel=0):   # formant "vocal chop" from a saw
    t = T(dur); f = hz(m)
    vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * t)
    saw = 2 * ((f * vib * t) % 1) - 1 + (2 * ((f * 1.005 * t) % 1) - 1)
    forms = [(800, 1150, 2900), (400, 800, 2600), (350, 2000, 2800), (600, 1000, 2400)][vowel % 4]
    x = sum(filt(saw, "bandpass", [a * .85, a * 1.15]) * g for a, g in zip(forms, (1, .6, .3)))
    env = np.minimum(1, t / .01) * np.clip((dur - t) / .03, 0, 1)
    return norm(x * env)
def pluck(m, dur=.35):
    t = T(dur); f = hz(m)
    x = (2 * ((f * t) % 1) - 1) + (2 * ((f * 1.007 * t) % 1) - 1)
    cut = 600 + 5000 * np.exp(-t * 18)
    y = np.zeros(len(t)); blk = 512
    for i in range(0, len(t), blk):
        y[i:i + blk] = filt(x[max(0, i - 2048):i + blk], "lowpass", float(cut[i]))[-len(x[i:i + blk]):]
    return y * np.exp(-t * 6)
def keys(chord, dur):        # dark e-piano / strings pad
    t = T(dur); x = np.zeros(len(t))
    for n in chord:
        f = hz(n); x += np.sin(2 * np.pi * f * t + 1.5 * np.exp(-t * 3) * np.sin(2 * np.pi * f * 2 * t))
        for d in (-.004, .004): x += .35 * (2 * ((f * (1 + d) * t) % 1) - 1)
    x = filt(x, "lowpass", 2200) * np.minimum(1, t / .05) * np.minimum(1, (dur - t) / .2)
    return x / (len(chord) * 2)
def riser(dur):
    t = T(dur); n = rng.standard_normal(len(t))
    y = np.zeros(len(t)); blk = 2048
    for i in range(0, len(t), blk):
        fc = 300 + 9000 * (i / len(t)) ** 2
        y[i:i + blk] = filt(n[i:i + blk], "bandpass", [fc * .7, min(fc * 1.4, 20000)])
    return y * (t / dur) ** 2
def impact():
    t = T(1.2); boom = np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-t * 8)) / SR) * np.exp(-t * 3)
    return np.tanh(2 * boom) + filt(rng.standard_normal(len(t)), "lowpass", 3000) * np.exp(-t * 6) * .4

# ---------- patterns (16th steps per bar) ----------
P = {
 "funk":   dict(kick=[0, 3, 6, 10, 12], snare=[4, 12], perc=[2, 7, 9, 11, 14, 15], hats=list(range(0, 16, 2)), roll=False),
 "drift":  dict(kick=[0, 6, 8, 11], snare=[4, 12], perc=[], hats=list(range(16)), roll=True),
 "jersey": dict(kick=[0, 3, 6, 8, 10, 11, 12, 14], snare=[4, 12], perc=[], hats=list(range(0, 16, 2)), roll=False),
 "drill":  dict(kick=[0, 10], snare=[6, 14], perc=[], hats=None, roll=True),
}[style]
mel_len = 16
mel_steps = sorted(set(int(x) for x in rng.choice(16, size=int(rng.integers(5, 9)), replace=False)) | {0})
deg = [int(rng.integers(0, 7)) for _ in range(16)]
mel = {s: root + 24 + scale[deg[s]] + (12 if rng.random() < .2 else 0) for s in mel_steps}

intro = bar if secs > 7 else bar / 2
bars = int(np.ceil((secs - intro) / bar)) + 1
kick_times = []
# intro: lead alone, filtered, + riser
for s in mel_steps:
    if s * s16 < intro:
        m = mel[s]
        sig = cowbell(m) if style == "drift" else chop(m, s16 * 1.8, s) if style in ("funk", "jersey") else pluck(m)
        add(filt(sig, "lowpass", 1500), s * s16, .1, .35, rev=.3)
add(riser(intro), 0, 0, .35)
add(impact(), intro, 0, .7, rev=.2)
for b in range(bars):
    t0 = intro + b * bar
    if t0 >= secs: break
    r = root + prog[b % len(prog)]; nxt = root + prog[(b + 1) % len(prog)]
    add(keys([r + 24, r + 27 + (scale == phryg) * 0, r + 31], bar), t0, -.2, .28 if style == "drill" else .16, rev=.4)
    for s in P["kick"]:
        add(kick(1.2 if s == 0 else .9), t0 + s * s16, 0, .85); kick_times.append(t0 + s * s16)
    for s in P["snare"]:
        add(snare() if style == "drill" else clap(), t0 + s * s16, 0, .6, rev=.25)
        if style != "drill": add(snare(), t0 + s * s16, 0, .3)
    for s in P["perc"]:
        add(perc(700 if s % 2 else 1100), t0 + s * s16, .3 if s % 2 else -.3, .35)
    if not ambient:
        if P["hats"] is not None:
            for s in P["hats"]: add(hat(), t0 + s * s16, .2, .18 + .07 * (s % 4 == 0))
        else:  # drill triplet hats
            trip = beat / 3
            for k in range(12):
                if rng.random() < .85: add(hat(70), t0 + k * trip, .2, .16 + .06 * (k % 3 == 0))
        if P["roll"] and b % 2 == 1:
            for k in range(8): add(hat(90), t0 + 12 * s16 + k * s16 / 2, -.2, .10 + .02 * k)
        if b % 2 == 0: add(hat(open_=True), t0 + 14 * s16, -.3, .12)
    # 808 line with slides
    if style == "drill":
        add(sub808(r - 12, beat * 1.4, to=r - 5 if rng.random() < .5 else None), t0, 0, .8)
        add(sub808(r - 12, beat * 1.4, to=nxt - 12), t0 + 10 * s16, 0, .8)
    elif style == "jersey":
        for s in (0, 6, 12): add(sub808(r - 12, s16 * 3, dist=3), t0 + s * s16, 0, .65)
    else:
        add(sub808(r - 12, beat * 2.2, to=r if style == "funk" and rng.random() < .5 else None, dist=3.5), t0, 0, .8)
        add(sub808(r - 12, beat * 1.4, to=nxt - 12, dist=3.5), t0 + 10 * s16, 0, .75)
    # lead
    for s in mel_steps:
        m = mel[s] + (12 if b % 4 == 3 and s > 8 else 0)
        if style == "drift": add(cowbell(m), t0 + s * s16, .25 if s % 2 else -.25, .45, rev=.15)
        elif style in ("funk", "jersey"): add(chop(m, s16 * (1.8 if s % 3 else 3), s + b), t0 + s * s16, .15 if s % 2 else -.15, .38, rev=.35)
        else: add(pluck(m, .5), t0 + s * s16, .15, .30, rev=.4)

# ---------- mix bus ----------
ir_t = T(1.6); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 3.2); ir = filt(ir, "lowpass", 5000)
rev = fftconvolve(BUS["rev"], ir)[:N] * .06
L += rev; R += np.roll(rev, 441)
duck = np.ones(N)
for kt in kick_times:
    i = int(kt * SR); k = 1 - .45 * np.exp(-np.arange(int(.2 * SR)) / SR * 18); duck[i:i + len(k)] = np.minimum(duck[i:i + len(k)], k[: max(0, N - i)])
mix = np.stack([L * duck ** .6, R * duck ** .6], 1)[: int(secs * SR)]
mix = norm(mix); mix = np.tanh(mix * 1.6); mix = norm(mix)
fade = int(.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
wavfile.write(out, SR, (mix * .9 * 32767).astype(np.int16))
print("ok", out, f"{bpm} bpm", style, "seed", seed)
