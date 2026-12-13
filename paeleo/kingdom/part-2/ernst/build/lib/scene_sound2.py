"""Kingdom II · Ernst. The sound of the held scene, synthesised from the Kingdom II score's own clock. No dialogue, no
music until the Vulture has landed. Every sound has its cause in the picture:

  0.0-16.6   the yard at night: a low steady room tone (the road beyond, far off, a hum with no onsets); the forge
             breathing at the left, a slow roar that dies down smoothly as the fire does (15.2-16.6)
  0.5-4.0    soapstone on steel: a dry scratch, in strokes, along the line
  5.0        the torch lit: a pop
  5.0-15.0   the cut: a hiss (2-8 kHz) with a crackle of sparks
  15.0       the torch goes out: a soft pffft
  15.5       the piece drops free: a clang (struck steel plate, inharmonic)
  16.0       the eye pierced: a short burst of the flame, a tick
  16.1-16.5  the hand withdraws: nothing (a hand is silent)
  16.6-23.0  nothing but the room tone, lower still: the line moves in silence (a thought makes no noise)
  23.0-24.5  the Vulture falls: a low rushing air, rising, with no attack
  24.5       it lands on the pole: a cast-iron clank and a short ring of the pole
  25.3-30    the Eelman's leitmotif enters, a slow gliding tone (series/leitmotif.eelman_glide), from far away
Measured by part-2/tools/meter.py sound_report on the film's own audio (K5)."""
import math, numpy as np, os, sys
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series'))
import leitmotif as LM

SR = 44100


def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x).astype(np.float32)


def add(buf, t, x, g=1.0):
    i = int(round(t * SR))
    if i >= len(buf): return
    if i < 0: x = x[-i:]; i = 0
    k = min(len(x), len(buf) - i); buf[i:i + k] += g * x[:k]


def smooth(a, b, t):
    u = np.clip((t - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)


def clang(rng, f0=163.0, d=2.6):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1.0, 1.0, .9), (1.59, .8, .7), (2.14, .7, .55), (2.65, .5, .45), (3.91, .45, .3), (5.42, .3, .2), (7.3, .2, .12)):
        x += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    hit = rng.standard_normal(n).astype(np.float32) * np.exp(-t / .004)
    return (x * .55 + hp(hit, 800) * 1.2).astype(np.float32)


def build():
    rng = np.random.default_rng(1993)
    n = int(30.0 * SR); t = np.arange(n) / SR
    out = np.zeros(n, np.float32)
    # room tone: the road far off (brown noise, lowpassed), steady; lower after the hand has gone
    room = lp(np.cumsum(rng.standard_normal(n)).astype(np.float32) * .002, 180, 2)
    room = room / (np.abs(room).max() + 1e-9) * .05
    out += room * (1 - .45 * smooth(16.0, 17.0, t))
    # the forge breathing: band noise with a slow swell, dying with the fire
    forge = bp(rng.standard_normal(n).astype(np.float32), 90, 700) * .05
    forge *= (1 + .35 * np.sin(2 * np.pi * .23 * t)) * (1 - smooth(15.2, 16.6, t))
    out += forge
    # soapstone: strokes of dry scratch along the line, 0.5-4.0
    for k, ts in enumerate(np.arange(.5, 4.0, .29)):
        m = int(.24 * SR); u = np.arange(m) / SR
        sc = bp(rng.standard_normal(m).astype(np.float32), 2500, 6500) * np.sin(np.pi * u / .24) ** 2 * (.9 + .2 * rng.random())
        add(out, ts, sc * .06)
    # the torch: pop at 5.0, hiss with sparks to 15.0, pffft at 15.0
    m = int(.18 * SR); u = np.arange(m) / SR
    add(out, 5.0, (lp(rng.standard_normal(m).astype(np.float32), 900) * np.exp(-u / .03) * .5).astype(np.float32))
    a, b = int(5.0 * SR), int(15.0 * SR); seg = np.arange(b - a) / SR
    hiss = bp(rng.standard_normal(b - a).astype(np.float32), 2000, 8000, 4) * .12
    hiss *= np.clip(seg / .15, 0, 1) * (1 + .1 * np.sin(2 * np.pi * 7.3 * seg))
    crack = (rng.random(b - a) < .0015).astype(np.float32) * rng.standard_normal(b - a).astype(np.float32)
    hiss += hp(crack, 3000) * .25
    out[a:b] += hiss * np.clip((15.0 - (seg + 5.0)) / .06, 0, 1)
    m = int(.35 * SR); u = np.arange(m) / SR
    add(out, 15.0, bp(rng.standard_normal(m).astype(np.float32), 300, 3000) * np.exp(-u / .08) * .08)
    # 15.5 the clang; 16.0 the pierce (a burst of flame and a tick through)
    add(out, 15.5, clang(rng) * .55)
    m = int(.12 * SR); u = np.arange(m) / SR
    burst = bp(rng.standard_normal(m).astype(np.float32), 1500, 9000) * np.sin(np.pi * u / .12) * .5
    tick = hp(rng.standard_normal(m).astype(np.float32), 2000) * np.exp(-u / .003) * 1.4
    add(out, 15.86, burst * .5); add(out, 16.0, tick)
    # 23.0-24.5 the fall: rushing air, rising smoothly (no attack), cut at the landing
    a, b = int(23.0 * SR), int(24.5 * SR); seg = np.arange(b - a) / SR
    nz = rng.standard_normal(b - a).astype(np.float32); lo_, hi_ = lp(nz, 500), lp(nz, 1400)
    k = (seg / 1.5) ** 2
    air = (lo_ * (1 - k) + hi_ * k) * .12 * (seg / 1.5) ** 2.5
    out[a:b] += air * np.clip((1.5 - seg) / .02, 0, 1)
    # 24.5 the landing: a clank of cast iron on the pole, the pole rings
    add(out, 24.5, clang(rng, 311.0, 2.0) * .45)
    add(out, 24.5, LM.derrick_thump(55.0, .5) * .4)
    # 25.3 the Eelman's leitmotif, from far away: the slow glide, up a fifth
    g = LM.eelman_glide(4.4, 196.0, 293.7)
    add(out, 25.3, lp(g, 2500) * .10)
    return np.stack([out, out], 1).astype(np.float32)
