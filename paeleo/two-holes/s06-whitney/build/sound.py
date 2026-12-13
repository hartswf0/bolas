"""SCION 06 · the sound. The souls' motion transposed nine octaves up: each soul is a partial at 512 x its swing rate
(the twelve at 256 .. 425 Hz, the thirteenth at 409.6 Hz), read off the score's own phases, so pitch and picture are
one oscillator. Every time a soul passes the centre of its swing going right (phase = 0 mod 2 pi) it is plucked at its
pitch: the twelve's plucks fall apart, converge, coincide once at 11.0 s (one twelve-note chord), and fall apart again.
The voice holds them at 0.50 Hz: all twelve partials glide to 256 Hz and pluck together every 2 s on one pitch, under the
voice's own 128 Hz tone. The thirteenth keeps 409.6 Hz and plucks at 0.8 Hz against it (8 : 5).
Strokes and stitches are struck sounds; the slot of the thirteenth stroke (9.2 s) is a composed rest of the whole orchestra
from 8.95 to 9.45 s. Nobody in this run can hear: all of this is checked by onsets, levels and spectra (see method.md).
Stereo: each soul's partial is panned by its own sway, so the swing is also a left-right motion.
"""
import math
import numpy as np
from scipy.signal import lfilter
from oscillators import *

SR = C.SR
REST = (8.95, 9.45)          # the measured silence where the thirteenth stroke would be
PITCH = 512.0                # Hz of sound per Hz of swing (nine octaves)

def pan_gains(p):
    p = np.clip(p, 0, 1); return np.cos(p * math.pi / 2), np.sin(p * math.pi / 2)

class Mix:
    def __init__(self, dur):
        self.L = C.tl(dur); self.R = C.tl(dur); self.n = len(self.L)
    def add(self, t, x, g=1.0, pan=.5):
        a, b = pan_gains(pan); C.add(self.L, t, x * a, g); C.add(self.R, t, x * b, g)
    def add_stream(self, x, pan):
        """a whole-length signal with a per-sample (or constant) pan"""
        a, b = pan_gains(pan); self.L[:len(x)] += x * a; self.R[:len(x)] += x * b

def metal(f0, d, r, rng=None):
    x = np.zeros(int(d * SR), np.float32); t = np.arange(len(x)) / SR
    for k, (m, g) in enumerate(((1, 1), (2.76, .6), (5.40, .35), (8.93, .2))):
        x += g * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t / (r / (1 + .6 * k)))
    return x * np.minimum(1, t / .002)

def resonator(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], x)

def env_steps(tt, t0, t1, fade_in=.5):
    """the voice's and the square hole's loudness: in from t0, a fifth less at each stitch, gone at the last"""
    e = np.clip((tt - t0) / fade_in, 0, 1)
    for s in STITCHES: e = e - .2 * np.clip((tt - s) / .015, 0, 1)
    return np.clip(e, 0, 1) * (tt < t1 + .02)

def build(path):
    dur = SC['duration']; M = Mix(dur); n = M.n; tt = np.arange(n) / SR; rng = np.random.default_rng(6)
    ph, fq, out, vis = phases_on(tt)
    Lk = np.array([lockness(t) for t in np.arange(0, dur, .01)]); Lk = np.interp(tt, np.arange(0, dur, .01), Lk)

    # the river: low traffic noise; it moves on at 28 s
    go = np.clip((tt - 28.0) / 1.2, 0, 1)
    M.add_stream(C.noise(dur, rng, r=1e9, lp=160)[:n] * (.05 + .07 * go), .5)
    M.add_stream(C.noise(dur, rng, r=1e9, lp=900)[:n] * .05 * go ** 2, .55)

    # the first hole: a held, open interval (1024 / 1536 Hz) that never stops
    o1 = np.interp(tt, [fr['t'] for fr in FR], [fr['hole1_open'] for fr in FR])
    sh = .8 + .2 * np.sin(2 * np.pi * .23 * tt)
    M.add_stream((np.sin(2 * np.pi * 1024 * tt) + .7 * np.sin(2 * np.pi * 1536 * tt + 1)) * .006 * o1 * sh, .35)

    # the souls' partials: continuous, at 512 x their instantaneous swing rate, panned by their sway
    for i in range(13):
        f = PITCH * fq[i]; a = out[i] * vis[i]
        if a.max() <= 0: continue
        th = np.cumsum(2 * np.pi * f / SR)
        x = np.sin(th) + (.25 * np.sin(3 * th) if i == 12 else .18 * np.sin(2 * th))
        g = (.016 * (1 - .6 * Lk) if i < 12 else .04) * a          # held partials are thinner: the lock is no climax
        base = .31 if i < 12 else .64
        M.add_stream((x * g).astype(np.float32), base + .22 * np.sin(ph[i]) * out[i])

    # the plucks: each soul at every rightward pass through the centre of its swing
    plucks = []
    for i in range(13):
        k = np.floor(ph[i] / (2 * np.pi)); idx = np.nonzero(np.diff(k) > 0)[0] + 1
        for j in idx:
            t = j / SR
            if out[i][j] < .5 or vis[i][j] < .5 or REST[0] <= t <= REST[1]: continue
            plucks.append((t, i, PITCH * fq[i][j], out[i][j], Lk[j]))
    for t, i, f, o, lk in plucks:
        if i < 12:
            x = C.tone(f, 1.2, a=.003, r=.45, harm=(1.0, .35, .12))
            M.add(t, x, .11 * o / (1 + 3.0 * lk), .31)
        else:
            x = metal(f, 1.6, .7) * .8 + C.tone(f, 1.6, a=.003, r=.5)
            M.add(t, x, .16 * o, .64)

    # the first hole rings when unity passes through it: whenever the twelve, all out and free, agree in phase
    # (|mean e^(i phase)| > 0.97). Found from the oscillator bank, not placed by hand; in this score it happens once.
    allout = (out[:12] > .97).all(0) & (Lk < .01)
    Rph = np.abs(np.exp(1j * ph[:12]).mean(0)) * allout
    up = np.nonzero((Rph[1:] > .97) & (Rph[:-1] <= .97))[0]
    unisons = []
    for j in up:
        k = j + np.argmax(Rph[j:j + SR]); t = k / SR; unisons.append(round(t, 3))
        for f0, g in ((512, .5), (1024, .35), (1536, .25), (2048, .12)):
            M.add(t, C.tone(f0, 4.0, a=.002, r=1.6), .24 * g, .35)
    # the strokes: the blade striking the sky; each names its soul's pitch
    for k, s in enumerate(STROKES):
        M.add(s, C.noise(.08, rng, r=.018), .55, .22)
        M.add(s, metal(660, 1.4, .45), .16, .22)
        M.add(s, C.tone(PITCH * F_OWN[k], 1.2, a=.002, r=.7, harm=(1.0, .3)), .12, .3)

    # the square hole: a raster hum at 64 Hz (odd harmonics) and a 2048 Hz carrier, cut a fifth at each stitch
    e2 = env_steps(tt, 13.5, STITCHES[-1], 1.0)
    hum = sum(np.sin(2 * np.pi * 64 * m * tt) / m for m in (1, 3, 5, 7, 9, 11))
    M.add_stream((hum * .006 + np.sin(2 * np.pi * 2048 * tt) * .002) * e2, .78)

    # the voice: one imposed pitch, 128 Hz, vowel-shaped, swelling on its own 0.5 Hz beat
    ev = env_steps(tt, 14.5, STITCHES[-1], .5)
    m = (tt >= 14.4) & (tt <= 24.6); tv = tt[m]
    saw = sum(np.sin(2 * np.pi * 128 * h * tv) / h for h in range(1, 36))
    vo = resonator(saw, 650, 90) + .7 * resonator(saw, 1080, 110) + .25 * resonator(saw, 2650, 160)
    vo = vo / np.abs(vo).max()
    beat = .72 + .28 * np.cos(2 * np.pi * F_VOICE * (tv - SC['together_t']))
    v = np.zeros(n, np.float32); v[m] = vo * beat * ev[m]
    M.add_stream(v * .032, .62)

    # the hook comes down (a falling glide) and stops (a clank) above the thirteenth
    m = (tt >= 17.5) & (tt < 20.0); u = (tt[m] - 17.5) / 2.5
    g = np.zeros(n, np.float32); g[m] = np.sin(2 * np.pi * np.cumsum(1100 * (330 / 1100) ** (u ** 1.35)) / SR) * (.6 + .4 * np.sin(2 * np.pi * 11 * tt[m])) * np.minimum(1, u / .1)
    M.add_stream(g * .010, .64)
    M.add(20.0, metal(196, 1.8, .6), .22, .64); M.add(20.0, C.noise(.04, rng, r=.01), .12, .64)

    # the refusal travels to the Stitcher (20.5-21.4 s): the thirteenth's own pitch glides up to the first stitch's
    # pitch (409.6 -> 1280 Hz) while a red pulse runs from the thirteenth up the hook's line to the Stitcher's needle
    m = (tt >= 20.5) & (tt < 21.45); u = (tt[m] - 20.5) / .95
    g = np.zeros(n, np.float32); g[m] = np.sin(2 * np.pi * np.cumsum(409.6 * (1280 / 409.6) ** np.clip(u, 0, 1)) / SR) * np.sin(np.pi * np.clip(u, 0, 1)) ** .7
    gp = np.zeros(n, np.float32); gp[m] = .72 + .22 * u
    a_, b_ = pan_gains(gp); M.L += g * .03 * a_; M.R += g * .03 * b_
    # the Stitcher reaches (a rising glide) and stitches: a needle click and a falling series 1280..256 Hz
    m = (tt >= 21.5) & (tt < 22.0); u = (tt[m] - 21.5) / .5
    g = np.zeros(n, np.float32); g[m] = np.sin(2 * np.pi * np.cumsum(300 * 4 ** u) / SR) * np.sin(np.pi * u)
    M.add_stream(g * .012, .94)
    for k, s in enumerate(STITCHES):
        M.add(s, C.noise(.03, rng, r=.006), .7, .8)
        M.add(s, C.tone(128 * (10 - 2 * k), .9, a=.001, r=.28, harm=(1.0, .5, .2)), .22, .8)

    # the line goes slack and falls; it lands
    m = (tt >= 24.4) & (tt < 25.0); u = (tt[m] - 24.4) / .6
    g = np.zeros(n, np.float32)
    sweep = np.sin(2 * np.pi * np.cumsum(900 * (80 / 900) ** u) / SR) * np.sin(np.pi * u) * .5
    g[m] = sweep; M.add_stream(g * .02, .68)
    M.add(25.0, C.tone(55, .8, a=.004, r=.35), .3, .6); M.add(25.0, C.noise(.15, rng, r=.06, lp=300), .25, .6)

    # home: each soul lands in its car with a low pluck an octave and a half under its own pitch
    for i in range(13):
        k = np.nonzero((out[i][:-1] > 0) & (out[i][1:] == 0) & (tt[1:] > 25))[0]
        if len(k): M.add(k[0] / SR, C.tone(PITCH * F_OWN[i] / 3, .8, a=.004, r=.3), .10, .31 if i < 12 else .64)

    st = np.stack([M.L, M.R], 1)
    C.write_wav(path, st)
    return dict(plucks=len(plucks), rest=REST, unisons=unisons)
