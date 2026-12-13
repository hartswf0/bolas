"""Kingdom V · Ernst. The sound of the held scene, synthesised from the Kingdom V score's own clock
(score/kingdom-v-score.json). No dialogue, no music. Every sound has a picture-cause:

  roar      the fires: a continuous draught-and-roar, the sum of the twelve flames (its level is their total strength,
            smoothed over 60 ms so nothing clicks). The line-fed flames swell 0.2-0.5 s after each stroke: the roar
            breathes with the pump. The hand-fed fire breathes on its own 1.7 s period, panned to its stove.
  pump      14 strokes: the beam's iron clank and a low thud as the plunger bottoms in the well (1..14 s)
  flow      oil in the pipe: a low liquid rumble pushed by each stroke; it stops when the rams meet (17.6 s)
  rams      five blows (15.2..17.6 s), the heaviest sounds in the series: a sub-bass slam, a struck-iron ring
  sticks    the driver's stick into the seventh's door: a knock of wood on iron, then the door's ring (5 times)
  outs      after the shut each line-fed fire gutters and goes out far end first (18.0..21.0 s): the roar thins and
            narrows toward the hand-fed stove; nothing is struck, so nothing is heard on the pump's old grid
  seep      from 22 s: a low groan rising out of the ground, slow, without onsets; it grows as the black spreads
Judged by measured onsets (tools/meter.py sound_report) and by eye on the spectrogram; nobody in this run can hear."""
import math, numpy as np, sys, os
from scipy.signal import butter, sosfilt
from scipy.ndimage import gaussian_filter1d
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series'))
import leitmotif as LM
import common as C

SR = C.SR


def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x).astype(np.float32)


def taper(x, frac=.35):
    n = len(x); k = max(1, int(n * frac)); w = np.ones(n, np.float32)
    w[-k:] = (.5 + .5 * np.cos(np.linspace(0, np.pi, k))).astype(np.float32); return (x * w).astype(np.float32)


def pan(x, p):
    """p in -1 (left) .. 1 (right), equal power"""
    a = (min(max(p, -1), 1) + 1) * math.pi / 4; return np.stack([x * math.cos(a), x * math.sin(a)], 1).astype(np.float32)


def add2(buf, t, x2, g=1.0):
    i = int(round(t * SR))
    if i < 0 or i >= len(buf): return
    x2 = x2[:len(buf) - i]; buf[i:i + len(x2)] += g * x2


def iron(rng, f0, d, partials=((1.0, 1.0, .5), (2.32, .7, .3), (3.71, .5, .18), (5.2, .35, .1), (7.9, .2, .05))):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in partials:
        x += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    return x.astype(np.float32)


def stroke(rng):
    """the pump: the beam's clank at the bottom of the stroke, and the plunger's thud"""
    n = int(.9 * SR); t = np.arange(n) / SR
    clank = iron(rng, 310.0, .9) * .5
    click = hp(rng.standard_normal(n).astype(np.float32), 1800) * np.exp(-t / .005) * 1.2
    thud = np.sin(2 * np.pi * 55 * t * (1 + .4 * np.exp(-t / .03))) * np.exp(-t / .12) * 1.1
    return taper((clank + click + thud).astype(np.float32), .4)


def ram_blow(rng, k):
    """a ram closing: the heaviest blow in the series (Part III's strokes and stitches, Part IV's lamps are all lighter)"""
    n = int(2.2 * SR); t = np.arange(n) / SR
    slam = np.sin(2 * np.pi * 36 * t * (1 + .8 * np.exp(-t / .025))) * np.exp(-t / .35) * 1.6
    body = lp(rng.standard_normal(n).astype(np.float32), 900) * np.exp(-t / .05) * 2.5
    crack = hp(rng.standard_normal(n).astype(np.float32), 1200) * np.exp(-t / .008) * 1.6
    ring = iron(rng, 96.0 + 6 * k, 2.2, ((1.0, 1.0, .9), (2.76, .6, .5), (5.4, .4, .25), (8.93, .25, .12))) * .6
    return taper((slam + body + crack + ring).astype(np.float32), .3)


def knock(rng):
    """a stick of wood struck into an iron door: the wood's dull knock, the door's ring"""
    n = int(1.0 * SR); t = np.arange(n) / SR
    wood = (bp(rng.standard_normal(n).astype(np.float32), 350, 2600) * np.exp(-t / .010) * 3.5 + hp(rng.standard_normal(n).astype(np.float32), 2500) * np.exp(-t / .003) * 1.5
            + np.sin(2 * np.pi * 180 * t) * np.exp(-t / .03) * .8)
    door = iron(rng, 640.0, 1.0, ((1.0, 1.0, .35), (2.13, .6, .2), (3.44, .4, .12), (5.9, .2, .06))) * .35
    return taper((wood + door).astype(np.float32), .4)


def build(sc, seed=2010):
    rng = np.random.default_rng(seed)
    D = sc['duration']; n = int(D * SR); buf = np.zeros((n + SR, 2), np.float32); t = np.arange(n) / SR
    fps = sc['fps']; Fl = np.array([fr['flames'] for fr in sc['frames']], np.float32)      # 720 x 12
    tf = np.arange(len(Fl)) / fps

    def curve(v, sig=.06):
        y = np.interp(t, tf, v).astype(np.float32); return gaussian_filter1d(y, sig * SR).astype(np.float32)

    hand = sc['hand']; line = [i for i in range(12) if i != hand]
    # the roar: brown-ish noise through two bands, flickering slowly; level = total strength of the line-fed fires
    base = lp(rng.standard_normal(n).astype(np.float32), 420) * 3.0 + bp(rng.standard_normal(n).astype(np.float32), 600, 2400) * .35
    flick = 1 + .18 * gaussian_filter1d(rng.standard_normal(n).astype(np.float32), .05 * SR) * 25
    tot = curve(Fl[:, line].sum(1) / 11.0, .08)
    roar = (base * np.clip(flick, .5, 1.5) * tot * .55).astype(np.float32)
    buf[:n] += pan(roar, -.1)
    # the hand-fed fire: its own breathing, near the seventh stove
    hb = lp(rng.standard_normal(n).astype(np.float32), 300) * 3.0 + bp(rng.standard_normal(n).astype(np.float32), 500, 1800) * .3
    hv = curve(Fl[:, hand], .1)
    buf[:n] += pan((hb * hv * .5).astype(np.float32), .35)
    # the flow in the pipe: a liquid rumble pushed by each stroke, until the rams meet
    fl_on = curve(np.array([1.0 if fr['flow'] else 0.0 for fr in sc['frames']], np.float32), .04)
    push = np.zeros(n, np.float32)
    for s in sc['pump']:
        push += np.exp(-((t - s - .25) / .3) ** 2).astype(np.float32)
    liquid = bp(rng.standard_normal(n).astype(np.float32), 90, 260) * (.35 + .65 * push) * fl_on * 1.2
    gl = bp((rng.random(n) < .0015).astype(np.float32) * rng.standard_normal(n).astype(np.float32), 200, 700) * fl_on * 2.0
    buf[:n] += pan((liquid + gl).astype(np.float32), -.5)
    # pump strokes, rams, sticks
    for s in sc['pump']: add2(buf, s - .005, pan(stroke(rng), -.75), .9)
    for k, s in enumerate(sc['rams']): add2(buf, s - .005, pan(ram_blow(rng, k), -.35), 1.0)
    for s in sc["sticks"]: add2(buf, s - 1 / fps - .005, pan(knock(rng), .35), 1.6)
    # the seep: a groan rising out of the ground, no onsets
    s0 = sc['seep']; u = np.clip((t - s0) / (D - s0), 0, 1)
    on = np.clip((t - s0) / 2.5, 0, 1) ** 2
    f = 42 + 20 * u; ph = 2 * np.pi * np.cumsum(f) / SR
    groan = (np.sin(ph) + .35 * np.sin(2 * ph + .7) + .2 * np.sin(3 * ph)) * (1 + .25 * np.sin(2 * np.pi * .23 * t))
    ooze = lp(rng.standard_normal(n).astype(np.float32), 160) * 2.0
    sp = ((groan * .55 + ooze * .5) * on * (.4 + .6 * u)).astype(np.float32)
    buf[:n] += pan(sp, .55)
    return buf[:n]
