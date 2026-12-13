"""Kingdom IV · Ernst. The sound of the held scene, synthesised from the Kingdom IV score's own clock. No dialogue
(the Dogmatizer's line may sound while the press runs, as the brief allows). Every sound has a picture-cause:

  boiler       the Superstructure's boiler and the river's engines: a low steady roar (no onsets)
  press        each blow: a thump and the clang of the numbering head on a bulb (1-11, 21-29)
  12.0 s       nothing: the die comes down on the moth and stops short, in silence
  broadcast    after each blow, as the bulb goes up the Terminus, a soft rising chirp; the lamps light on it
  steps        Number 13 on the seven cast covers: each cover rings its own pitch (the seven covers are a scale), a
               limp (long, short ...), out of step with the press (1.5, 2.7, 3.4 ... never on a whole second)
  spray        the hose: a smooth hiss while it runs (0.5-11.6, 21.0-30.0), faded, never switched (noise near 12.0
               would be heard as an onset by the meter: the hiss thins as the die starts down)
  line         the Dogmatizer's sentence on the telephone line, low, while the press runs, cut when it halts
  alarm        12.5-20.0: a siren glide, two voices sweeping, no attack anywhere (the grid 13-20 stays empty)
  out          Number 13's steps on the way out, soft, between the whole seconds; the moth handed in (20.5): a
               small felt chime; car 7's lamp: a breath of the same chime on its own time (every 1/0.62 s)
Perception: nobody in this run can hear. Judged by measured onsets (part-4/tools/meter.py sound_report), levels
and spectra."""
import math, numpy as np, sys, os
from scipy.signal import butter, sosfilt
import common as C

SR = C.SR


def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x).astype(np.float32)


def taper(x, frac=.35):
    n = len(x); k = max(1, int(n * frac)); w = np.ones(n, np.float32)
    w[-k:] = (.5 + .5 * np.cos(np.linspace(0, np.pi, k))).astype(np.float32); return (x * w).astype(np.float32)


def pan(x, p):
    a = min(max(p, 0), 1) * math.pi / 2; return np.stack([x * math.cos(a), x * math.sin(a)], 1).astype(np.float32)


def add2(buf, t, x2, g=1.0):
    i = int(round(t * SR))
    if i < 0 or i >= len(buf): return
    x2 = x2[:len(buf) - i]; buf[i:i + len(x2)] += g * x2


def blow(rng):
    """the press: a low thump and the clang of iron type on a bulb"""
    d = 1.0; n = int(d * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * 55 * t) * np.exp(-t / .09) + .6 * np.sin(2 * np.pi * 92 * t) * np.exp(-t / .05)
    click = hp(rng.standard_normal(n).astype(np.float32), 1800) * np.exp(-t / .005) * 1.3
    ring = sum(a * np.sin(2 * np.pi * 310 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
               for r, a, dec in ((1.0, .5, .30), (2.76, .35, .16), (5.4, .25, .07), (8.9, .15, .03)))
    return taper((thump * .9 + click + ring * .5).astype(np.float32), .5)


STEP_HZ = [392.0, 440.0, 523.3, 587.3, 659.3, 784.0, 880.0]     # the covers as a scale


def tonk(f, rng, heavy=True):
    """a foot on a cast-iron cover: a dull knock and the cover's own ring"""
    d = .7; n = int(d * SR); t = np.arange(n) / SR
    knock = bp(rng.standard_normal(n).astype(np.float32), 300, 3000) * np.exp(-t / .012) * (1.6 if heavy else 1.1)
    ring = (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.92 * t) * np.exp(-t / .05)) * np.exp(-t / .22)
    staff = 0
    return taper((knock + ring * (.55 if heavy else .4)).astype(np.float32), .4)


def chirp(d=.32):
    n = int(d * SR); t = np.arange(n) / SR
    f = 900 + 1500 * (t / d) ** 1.5; ph = 2 * np.pi * np.cumsum(f) / SR
    e = np.sin(np.pi * t / d) ** 2
    return (np.sin(ph) * e * .5).astype(np.float32)


def siren(d):
    """two siren voices sweeping a minor third apart, one rise-fall each 2 s, faded in and out: no attack"""
    n = int(d * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    for f0, ph0, g in ((560.0, 0.0, 1.0), (666.0, math.pi / 2, .6)):
        f = f0 * (1 + .22 * np.sin(2 * np.pi * .5 * t + ph0))
        ph = 2 * np.pi * np.cumsum(f) / SR
        out += g * (np.sin(ph) + .25 * np.sin(2 * ph))
    e = np.clip(t / 1.2, 0, 1) ** 2 * np.clip((d - t) / .8, 0, 1)
    return (lp(out, 2500) * e * .35).astype(np.float32)


def chime(f=1046.5, d=1.2, soft=.04):
    n = int(d * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t / .3)) * np.exp(-t / .45)
    return (x * np.clip(t / soft, 0, 1)).astype(np.float32)


def bed(d, rng):
    n = int(d * SR); t = np.arange(n) / SR
    roar = lp(rng.standard_normal(n).astype(np.float32), 180, 4) * 3.0
    hum = .25 * np.sin(2 * np.pi * 49 * t) + .12 * np.sin(2 * np.pi * 98.5 * t)
    return (roar + hum).astype(np.float32)


def hiss(d, rng, on):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n).astype(np.float32), 2500, 9000) * .5
    g = np.zeros(n, np.float32)
    for a, b in on:
        g = np.maximum(g, np.clip((t - a) / .6, 0, 1) * np.clip((b - t) / .5, 0, 1))
    return x * g


def line_loop(dur, phrase, ref_rms):
    """the Dogmatizer's sentence said again and again down the line, telephone band"""
    n = int(dur * SR); out = np.zeros(n, np.float32); i = int(.3 * SR); gap = int(.6 * SR)
    p = bp(phrase.astype(np.float32), 320, 3000, 3)
    while i < n:
        k = min(len(p), n - i); out[i:i + k] += p[:k]; i += len(p) + gap
    r = float(np.sqrt(np.mean(out[out != 0] ** 2))) + 1e-9
    return (out * ref_rms / r).astype(np.float32)


def build(sc, line_voice=None):
    D = sc['duration']; n = int(D * SR); buf = np.zeros((n, 2), np.float32)
    rng = np.random.default_rng(2002)
    add2(buf, 0, pan(bed(D, rng), .5), .10)
    add2(buf, 0, pan(hiss(D, rng, [(0.5, 11.6), (21.0, 30.0)]), .38), .05)   # thins before the die comes down: no noise at 12.0
    for s in sc['stamps']:
        add2(buf, s - .004, pan(blow(rng), .68), .9)
        add2(buf, s + .12, pan(chirp(), .78), .05)
    for k, s in enumerate(sc['steps']):
        add2(buf, s - .002, pan(tonk(STEP_HZ[k], rng, k % 2 == 0), .25 + .05 * k), 1.1 if k % 2 == 0 else .9)
    t = np.arange(int(7.5 * SR)) / SR
    add2(buf, 12.5, pan(siren(7.5), .75), .55)
    for ts in (17.45, 18.55, 19.4, 21.55, 22.6, 23.45, 24.5, 25.4):     # soft steps on the way out, off the whole seconds
        add2(buf, ts, pan(tonk(300.0, rng, False) * .25, .55 + .015 * (ts - 17)), .5)
    add2(buf, 20.48, pan(chime(1046.5, 1.4, .05), .65), .1)
    for k in range(8):
        ts = 20.5 + k / sc['f_own']
        if ts < D - .5: add2(buf, ts + .03, pan(chime(784.0, .9, .09), .64), .045)
    if line_voice is not None:
        ref = .014
        for a, b in ((0.3, 11.35), (21.3, 30.0)):
            x = line_loop(b - a, line_voice, ref); m = len(x); tt = np.arange(m) / SR
            x = x * np.clip(tt / .4, 0, 1) * np.clip((b - a - tt) / .3, 0, 1)
            add2(buf, a, pan(x.astype(np.float32), .82), 1.0)
    return buf
