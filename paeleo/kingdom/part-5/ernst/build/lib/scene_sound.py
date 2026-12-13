"""Kingdom III · Ernst. The sound of the held scene, synthesised from the PAE-10 score's own clock (after
s03-ernst/build/sound.py, with the round-1 critic's sound repairs). No dialogue. Every sound has a picture-cause:

  river        low drone of engines and tyres; it drops out at the empty slot (8.9-9.45 s) and returns slowly; at 28 s
               it opens up as the river moves on
  strokes      the saw blade biting iron sky: a ringing blade (inharmonic) and a paper rip, one per stroke
  9.2 s        nothing. The pole swings half way and stops; the river has already dropped out
  11.0 s       one soft consonant bell chord (a fifth and an octave): the unison, heard once
  the souls    each soul out of its car hums its own pitch (open fourths and fifths over 110 Hz), swelling with its sway
  square cut   a knife drawn round the square (13.5 s)
  voice        a voice on the line, telephone band, low: the words of F. M. Lehman's hymn The Royal Telephone (1919),
               spoken by the Super Dogmatizer's voice and repeated down the line, 14.5-24.4 s (pilot round 1: moving
               formants, a voice, not a tone); without a voice given, the old wordless vowel glide
  hook         a chain paying out (17.5-20.0), one clunk when it stops, then a held tension while it waits
  18.0 s       one plucked note from the 1924 John Henry (Number 13's theme), off the strokes' grid: he climbs out
  stitches     the needle bar punching through paper, the thread drawn tight, five times
  24.4 s       the line snaps and falls
Perception: nobody in this run can hear. Judged by measured onsets, levels and spectra."""
import math, numpy as np, sys, os
from scipy.signal import butter, sosfilt
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series'))
import leitmotif as LM
import stage as S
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


def blade(rng, f0=420.0):
    d = 1.1; n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1.0, 1.0, .45), (2.41, .6, .25), (3.87, .45, .15), (6.1, .3, .08), (9.3, .2, .04)):
        x += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    click = rng.standard_normal(n).astype(np.float32) * np.exp(-t / .006)
    thud = np.sin(2 * np.pi * 70 * t) * np.exp(-t / .08)
    return taper((x * .45 + hp(click, 1500) * .9 + thud * .5).astype(np.float32), .5)


def rip(rng, d=.22):
    n = int(d * SR); t = np.arange(n) / SR
    crack = (rng.random(n) < .02).astype(np.float32) * rng.standard_normal(n).astype(np.float32) * 3
    x = bp(rng.standard_normal(n).astype(np.float32) * .5 + crack, 1500, 7000)
    return taper(x * (np.minimum(1, t / .003) * np.exp(-t / .09)).astype(np.float32), .4)


def punch(rng):
    n = int(.5 * SR); t = np.arange(n) / SR
    k = hp(rng.standard_normal(n).astype(np.float32), 2500) * np.exp(-t / .004) * 1.4
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t / .05) * .8
    zp = bp(rng.standard_normal(n).astype(np.float32), 3000, 9000) * np.clip((t - .06) / .02, 0, 1) * np.exp(-np.clip(t - .06, 0, None) / .07) * .5
    return taper((k + thump + zp).astype(np.float32), .4)


def voice_line(dur, rng, hz=.5):
    """one wordless voice down a line: glottal source at 98 Hz; its formants glide through a, o, u, e (one vowel per
    swell, 2 s), so the spectrogram shows a voice, not a drone; telephone band"""
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = 98 * (1 + .012 * np.sin(2 * np.pi * 5.1 * t)) * (1 + .04 * np.sin(2 * np.pi * hz * t))
    ph = np.cumsum(2 * np.pi * f0 / SR); src = (np.sign(np.sin(ph)) * .5 + np.sin(ph) * .5 + .3 * np.sin(2 * ph)).astype(np.float32)
    V = [(730, 1090, 2440), (570, 840, 2410), (300, 870, 2240), (530, 1840, 2480)]
    blk = int(.02 * SR); out = np.zeros(n, np.float32); zi = None
    u = (t * hz) % len(V)
    for b0 in range(0, n, blk):
        k = u[b0]; i0 = int(k) % len(V); i1 = (i0 + 1) % len(V); fr = k - int(k); fr = fr * fr * (3 - 2 * fr)
        seg = src[max(0, b0 - 2000):b0 + blk]
        y = np.zeros(len(seg), np.float32)
        for j, g in zip(range(3), (1.0, .6, .3)):
            fc = V[i0][j] * (1 - fr) + V[i1][j] * fr; bw = 60 + 40 * j
            y += g * bp(seg, fc - bw, fc + bw)
        out[b0:b0 + blk] = y[-min(blk, n - b0):]
    out = bp(out, 300, 3400, 3)
    sw = (.35 + .65 * (.5 - .5 * np.cos(2 * np.pi * hz * t)) ** 1.5).astype(np.float32)
    ramp = np.clip(t / .6, 0, 1) * np.clip((dur - t) / .02, 0, 1)
    return (out * sw * ramp).astype(np.float32)


def jh_pluck():
    """one note from the 1924 John Henry: the strongest isolated onset in the excerpt, 0.9 s, faded"""
    x = LM.recording('john_henry', 2.0, 30.0)
    fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / SR
    best, bt = 0, 3.0
    for k in range(len(fl)):
        if 3.0 < ft[k] < 28.0:
            loc = fl[max(0, k - 60):k + 60]
            r = fl[k] / (np.median(loc) + 1e-6)
            if r > best: best, bt = r, ft[k]
    i = int((bt - .02) * SR); seg = x[i:i + int(.9 * SR)].copy()
    seg *= np.exp(-np.arange(len(seg)) / SR / .35).astype(np.float32)
    return taper(seg, .3), round(bt + 2.0, 3)


def line_loop(dur, phrase, ref_rms):
    """the phrase said again and again down the line for dur seconds, telephone band, at the old glide's level"""
    n = int(dur * SR); out = np.zeros(n, np.float32); i = int(.3 * SR); gap = int(.7 * SR)
    p = bp(phrase.astype(np.float32), 320, 3000, 3)
    while i < n:
        k = min(len(p), n - i); out[i:i + k] += p[:k]; i += len(p) + gap
    t = np.arange(n) / SR
    out *= (np.clip(t / .4, 0, 1) * np.clip((dur - t) / .05, 0, 1)).astype(np.float32)
    r = float(np.sqrt(np.mean(out[out != 0] ** 2))) + 1e-9
    return (out * ref_rms / r).astype(np.float32)


def build(sc, line_voice=None):
    """stereo float32 (n, 2), 30.0 s. line_voice: mono float32 at SR, the phrase spoken on the line"""
    rng = np.random.default_rng(1934)
    dur = sc['duration']; n = int(dur * SR); out = np.zeros((n, 2), np.float32); t = np.arange(n) / SR
    F = sc['frames']; ft = np.array([f['t'] for f in F])
    ev = lambda w: C.ev(sc, w)
    P = lambda x: x / 960.0
    # river
    rum = lp(rng.standard_normal(n).astype(np.float32), 180) * 3.0
    hiss = bp(rng.standard_normal(n).astype(np.float32), 400, 1800) * .25
    g = np.full(n, .55, np.float32)
    gap0, gap1 = sc['missing_stroke'] - .30, sc['missing_stroke'] + .25
    g[(t >= gap0) & (t < gap1)] = .02
    back = (t >= gap1) & (t < gap1 + 2.0); g[back] = .02 + .53 * ((t[back] - gap1) / 2.0) ** 2
    mo = t >= 28.0; g[mo] = .55 + .45 * np.clip((t[mo] - 28.0) / 1.2, 0, 1)
    g[t < .3] *= t[t < .3] / .3
    wheels = np.sin(2 * np.pi * np.cumsum(np.where(t < 28, 31.0, 31.0 + 40 * np.clip((t - 28) / 1.5, 0, 1))) / SR).astype(np.float32) * .25
    out += pan((rum + hiss * np.where(t < 28, .6, 1.4) + wheels) * g, .5) * .9
    # strokes
    for k, ts in enumerate(sc['strokes']):
        add2(out, ts - .004, pan(blade(rng, 400 + 12 * (k % 4)), P(S.SAW['x'] + 60)), 1.0)
        add2(out, ts, pan(rip(rng), P(S.HOLE1['cx'] - 80)), .9)
    # 11.0 s: the unison, one soft consonant chord
    add2(out, sc['together_t'] - .003, pan(LM.bell_chord(220.0, 3.0), P(S.HOLE1['cx'])), .55)
    # the souls hum
    pitches = [110 * r for r in (1, 4 / 3, 3 / 2, 2, 8 / 3, 3, 4, 16 / 3, 6, 8, 9, 32 / 3)] + [155.6]
    for i in range(13):
        vis = np.array([f['souls'][i]['visible'] for f in F], float)
        o_ = np.array([f['souls'][i]['out'] for f in F]); sway = np.array([f['souls'][i]['sway'] for f in F])
        a_vis = lp(np.interp(t, ft, vis * o_).astype(np.float32), 3, 1)
        a_sw = np.interp(t, ft, .5 + .5 * sway)
        f = pitches[i] * (1 + .002 * np.sin(2 * np.pi * .3 * t + i)); ph = np.cumsum(2 * np.pi * f / SR)
        s = (np.sin(ph) + .25 * np.sin(2 * ph) + .1 * np.sin(3 * ph)) if i < 12 else (np.sin(ph) + .55 * np.sin(3 * ph) + .35 * np.sin(5 * ph) + .2 * np.sin(7 * ph))
        hum = (s * a_vis * (.25 + .75 * a_sw ** 2)).astype(np.float32) * (.06 if i < 12 else .12)
        px = S.HOOK_X[i] if i < 12 else S.LINE_X
        out += pan(hum, P(px))
    # the square cut
    t0 = ev('hole2_opens'); d = .45; m = int(d * SR); tt = np.arange(m) / SR
    knife = bp(rng.standard_normal(m).astype(np.float32), 2500, 8000) * (.4 + .6 * np.abs(np.sin(np.pi * tt / d * 4))) * np.clip(tt / .03, 0, 1) * np.clip((d - tt) / .05, 0, 1)
    add2(out, t0, pan(knife.astype(np.float32), P(S.HOLE2['cx'])), .5)
    # the voice on the line
    v0, v1 = ev('line_down'), ev('voice_stops')
    vl = voice_line(v1 - v0, rng, sc['voice_hz'])
    if line_voice is not None:
        vl = line_loop(v1 - v0, line_voice, float(np.sqrt(np.mean(vl ** 2))) * 4.5)
    add2(out, v0, pan(vl, P(S.LINE_X)), .6)
    # the hook
    h0, h1 = ev('hook_down'), ev('hook_stops')
    for tk in np.arange(h0 + .05, h1 - .05, .085):
        lk = hp(rng.standard_normal(int(.03 * SR)).astype(np.float32), 3000) * np.exp(-np.arange(int(.03 * SR)) / SR / .004)
        add2(out, float(tk + rng.uniform(-.01, .01)), pan(lk.astype(np.float32), P(S.LINE_X)), .18)
    add2(out, h1, pan(blade(rng, 150.0) * .6, P(S.LINE_X)), .6)
    m = int((v1 - h1) * SR); tt = np.arange(m) / SR
    ten = (np.sin(2 * np.pi * 1318 * tt) + .4 * np.sin(2 * np.pi * 1324 * tt)) * np.clip(tt / 1.5, 0, 1) * np.clip((v1 - h1 - tt) / .01, 0, 1) * .045
    add2(out, h1, pan(ten.astype(np.float32), P(S.LINE_X)))
    # 18.0 s: Number 13 climbs out, on a note of his own theme
    pl, _ = jh_pluck()
    add2(out, ev('thirteenth_rises') - .01, pan(LM.filt(pl, 'highpass', 150), P(870)), .8)
    # the Stitcher: ratchet as the mast climbs, five punches, the snap, the fall
    r0 = ev('stitcher_reaches')
    for k in range(6):
        add2(out, r0 + .07 * k, pan(hp(rng.standard_normal(600).astype(np.float32), 2000) * np.exp(-np.arange(600) / 60), P(S.STITCHER['x'])), .15)
    for ts in sc['stitches']:
        add2(out, ts - .002, pan(punch(rng), P(S.HOLE2['cx'] + 40)), 1.0)
    snap = hp(rng.standard_normal(int(.05 * SR)).astype(np.float32), 800) * np.exp(-np.arange(int(.05 * SR)) / SR / .01)
    add2(out, sc['stitches'][-1] + .03, pan(snap.astype(np.float32), P(S.LINE_X)), .7)
    m = int(.9 * SR); tt = np.arange(m) / SR
    add2(out, sc['stitches'][-1] + .1, pan((bp(rng.standard_normal(m).astype(np.float32), 300, 2500) * np.sin(np.pi * tt / .9) ** 2 * .35).astype(np.float32), P(S.LINE_X)))
    # the river moves on
    m = int(2.0 * SR); tt = np.arange(m) / SR
    f = 55 + 45 * np.clip(tt / 1.6, 0, 1) ** 1.5; ph = np.cumsum(2 * np.pi * f / SR)
    eng = (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.clip(tt / .6, 0, 1) * np.clip((2.0 - tt) / .8, 0, 1) * .25
    add2(out, 28.0, pan(eng.astype(np.float32), .6))
    return out
