"""Kingdom Prologue · Ernst. The sound of the held scene, synthesised from the Prologue score's own clock
(part-0/score/kingdom-p-score.json). No speech. Every sound has a cause in the picture:

  hill      a low drone under the sheet (30.9 Hz and a faint fifth): the hill before the road; kept under 60 Hz so
            the river's band (60-300 Hz) is quiet before the first car
  pen       the pen on paper while each ring is drawn (a dry scratch, 2-7 kHz, its grain following the stroke);
            a tap for the crest's dot (5.75); the trail's dots printing (6.5, a quick patter, high only)
  blows     each widening is a single blow, never an explosion, the tool changing with the vehicles:
            9.0 a pick in clay, 13.0 a tamper, 17.0 a steam hammer, 21.0 a heavier steam hammer (with its steam)
  river     every vehicle is a swell while it is on the road (wheels on a coach road, then engines), no clicks;
            under them the river's hum, which steps up at each widening (0.5, 1, 2, 4 vehicles a second): the
            hum in 60-300 Hz rises with every era
  road      Georgia Railroad (Tanner and Puckett, 1924), a few bars, distant, when the road first carries traffic
            (10.0-12.7), as recorded (surface noise kept), in a far room
  lot       the pen ruled along the straightedge (25.0-25.9); the staking at 26.0: a mallet on a wooden stake, once
Perception: nobody in this run can hear. Judged by measured onsets and band levels (part-0/tools/meter.py
sound_report), not by listening."""
import math, numpy as np
from scipy.signal import butter, sosfilt
import common as C
import leitmotif as LM

SR = C.SR


def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x).astype(np.float32)


def add(buf, t, x, g=1.0, p=0.0):
    """buf stereo; x mono, panned p in -1..1"""
    i = int(round(t * SR))
    if i >= len(buf): return
    if i < 0: x = x[-i:]; i = 0
    a = (p + 1) * math.pi / 4; x = x[:len(buf) - i]
    buf[i:i + len(x), 0] += g * x * math.cos(a) * 1.414; buf[i:i + len(x), 1] += g * x * math.sin(a) * 1.414


def env(n, a, r):
    t = np.arange(n) / SR; return (np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))).astype(np.float32)


# ------------------------------------------------------------------ the blows
def blow(kind, rng):
    """pick: a steel point into clay (a bright ring and a crunch); tamper: a dull, heavy thud with grit; steam: a
    hammer's thud, the clang of its tup, then a breath of steam; steam2: heavier"""
    d = 1.2; n = int(d * SR); t = np.arange(n) / SR
    crack = hp(rng.standard_normal(n).astype(np.float32), 1500) * np.exp(-t / .006)          # the broadband attack
    if kind == 'pick':
        ring = sum(a * np.sin(2 * np.pi * 1240 * r * t + rng.uniform(0, 6)) * np.exp(-t / dc) for r, a, dc in ((1, .6, .25), (2.4, .3, .12), (4.1, .2, .05)))
        crunch = bp(rng.standard_normal(n).astype(np.float32), 400, 3000) * np.exp(-t / .05)
        thud = np.sin(2 * np.pi * 95 * t) * np.exp(-t / .04)
        x = crack * 1.3 + ring * .5 + crunch * .9 + thud * .5
    elif kind == 'tamper':
        thud = np.sin(2 * np.pi * 70 * t * (1 + .25 * np.exp(-t / .03))) * np.exp(-t / .07)
        grit = bp(rng.standard_normal(n).astype(np.float32), 300, 4000) * np.exp(-t / .08)
        x = crack * 1.2 + thud * 1.0 + grit * .8
    else:
        heavy = kind == 'steam2'
        f0 = 48 if heavy else 58
        thud = np.sin(2 * np.pi * f0 * t * (1 + .3 * np.exp(-t / .04))) * np.exp(-t / (.11 if heavy else .09))
        clang = sum(a * np.sin(2 * np.pi * 420 * r * t + rng.uniform(0, 6)) * np.exp(-t / dc) for r, a, dc in ((1, .5, .2), (2.76, .3, .1), (5.4, .2, .04)))
        steam = hp(rng.standard_normal(n).astype(np.float32), 3500) * np.clip((t - .08) / .05, 0, 1) * np.exp(-np.maximum(t - .08, 0) / .25) * .25
        x = crack * (1.5 if heavy else 1.3) + thud * (1.3 if heavy else 1.1) + clang * .5 + steam
    x = x.astype(np.float32); x[-int(.2 * SR):] *= np.linspace(1, 0, int(.2 * SR))
    return x


def mallet(rng):
    """a wooden mallet on a wooden stake: a hollow knock"""
    d = .6; n = int(d * SR); t = np.arange(n) / SR
    knock = bp(rng.standard_normal(n).astype(np.float32), 350, 1800) * np.exp(-t / .03)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / .05) + .5 * np.sin(2 * np.pi * 410 * t) * np.exp(-t / .03)
    crack = hp(rng.standard_normal(n).astype(np.float32), 2000) * np.exp(-t / .004)
    return (knock * 1.4 + body * .8 + crack * 1.2).astype(np.float32)


# ------------------------------------------------------------------ the pen
def scratch(d, rng, grain=38.0):
    """pen on paper: band noise whose grain follows the stroke"""
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n).astype(np.float32), 2000, 7000)
    am = .55 + .45 * np.abs(np.sin(2 * np.pi * grain * t / 2 + rng.uniform(0, 6))) * (1 + .3 * rng.standard_normal(n).astype(np.float32).clip(-1, 1))
    w = np.minimum(1, t / .04) * np.minimum(1, (d - t) / .06)
    return (x * am * w).astype(np.float32)


def tick(rng, d=.05):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp(rng.standard_normal(n).astype(np.float32), 2500) * np.exp(-t / .004)).astype(np.float32)


# ------------------------------------------------------------------ the river
def swell(kind, d, rng):
    """one vehicle passing: wheels (coach, wagon) or an engine (motor cars), a smooth swell with no attack"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    e = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.6
    if kind in ('coach', 'wagon'):
        x = bp(rng.standard_normal(n).astype(np.float32), 70, 260) * 1.2 + bp(rng.standard_normal(n).astype(np.float32), 300, 900) * .12
        x = x * (1 + .25 * np.sin(2 * np.pi * (2.2 if kind == 'coach' else 1.7) * t))      # the wheels' turning, smooth
    else:
        f = (34 if kind == 'trap' else 41) * (1 + .03 * np.sin(2 * np.pi * .4 * t))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = (np.sin(ph) * .2 + np.sin(2 * ph) * .55 + np.sin(3 * ph) * .35 + np.sin(4 * ph) * .2) * .8 + bp(rng.standard_normal(n).astype(np.float32), 80, 280) * .7
    x = x / (float(np.sqrt(np.mean(bp(x, 60, 300, 4) ** 2))) + 1e-9) * .25     # every vessel the same weight in the river's band
    return (x * e).astype(np.float32)


def hum(d, rng):
    """the river's steady hum: tyre and wheel noise and a drone in 60-300 Hz"""
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n).astype(np.float32), 65, 280) * 1.0
    x += (np.sin(2 * np.pi * 82.4 * t) * .25 + np.sin(2 * np.pi * 123.5 * t) * .12).astype(np.float32)
    return x.astype(np.float32)


# ------------------------------------------------------------------ the scene
def build(sc):
    rng = np.random.default_rng(1845)
    D = sc['duration']; n = int(D * SR); b = np.zeros((n + SR, 2), np.float32)
    ev = {e['what']: e['t'] for e in sc['events']}
    W = sc['widen']
    tt = np.arange(n + SR) / SR
    # the hill: a drone below the river's band, swelling in with the first ring
    dr = (np.sin(2 * np.pi * 30.9 * tt) + .3 * np.sin(2 * np.pi * 46.2 * tt + .5)) * np.clip((tt - .2) / 2.0, 0, 1)
    b += (dr * .09).astype(np.float32)[:, None]
    # the pen
    for k, s in enumerate(sc['rings']):
        add(b, s, scratch(sc['ring_d'], rng, 30 + 6 * k), .10, .2 - .08 * k)
        add(b, s, tick(rng), .2, .2)
    add(b, 5.72, tick(rng, .08), .45, 0)                             # the crest's dot
    for j in range(16): add(b, 6.5 + j * .0075, tick(rng, .02), .06, -.8 + .1 * j)   # the trail's dots
    # the river: a hum stepping up at each widening, and every vehicle's swell
    gains = [0.0, .035, .066, .102, .158]                              # before, and after each blow (60-300 Hz)
    hm = hum(D + 1, rng)
    g = np.zeros(n + SR, np.float32)
    for k in range(5):
        a = 0.0 if k == 0 else W[k - 1] + .08
        g[int(a * SR):] = gains[k]
    from scipy.ndimage import uniform_filter1d
    g = uniform_filter1d(g, int(.25 * SR))                            # each step rises over a quarter second
    g[:int((W[0] + .08) * SR)] = 0
    b += (hm[:len(g)] * g)[:, None]
    for i, l in enumerate(sc['launches']):
        kind = 'coach' if l < W[1] else 'wagon' if l < W[2] else ('trap', 'runabout')[i % 2]
        on = (1.1) / sc['speed']                                       # seconds on screen
        sw = swell(kind, on, rng)
        add(b, l, sw, .065, -.7 + .02 * (i % 5))
    # the road's tune, a few bars, far off, when the road first carries traffic
    gr = LM.recording('georgia_railroad', 24.0, 2.9)
    gr = LM.fade(gr, .6, 1.2)
    far = LM.reverb(gr, 1.2, .55)
    i = int(ev['river_begins'] * SR); far = far[:len(b) - i]
    b[i:i + len(far)] += far * .05
    # the blows
    for k, kind in enumerate(('pick', 'tamper', 'steam', 'steam2')):
        add(b, ev[f'widen_{k + 1}'], blow(kind, rng), .9, -.1 + .07 * k)
    # the lot line: the pen along the straightedge, then the staking
    add(b, 25.0, scratch(.9, rng, 22), .09, .3)
    add(b, ev['staked'], mallet(rng), 1.0, .15)
    return b[:n]
