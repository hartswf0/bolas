"""SCION 47 · the swarm's own voices. Typed phoneme timing -> audio, and the same timing -> visemes.

A syllable is (phonemes, t0, dur, f0, f0_end). `phones()` splits it into timed phonemes; `sing()` renders a list of timed
phonemes as harmonic-plus-formant-envelope synthesis (each harmonic of the glottal source is weighted by the vocal tract
envelope at that instant, so no time-varying filter is needed); `viseme()` maps a phoneme to the mouth sprite that shows it.
Time base: seconds, SR = 44100. Nothing here reads the picture.
"""
import math
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100
VOWELS = {  # F1, F2, F3 (Hz), adult reference; scaled per voice
    'AA': (730, 1090, 2440), 'AH': (640, 1190, 2390), 'AE': (660, 1720, 2410), 'AO': (570, 840, 2410),
    'OW': (480, 900, 2300), 'UW': (300, 870, 2240), 'IY': (270, 2290, 3010), 'IH': (390, 1990, 2550),
    'EH': (530, 1840, 2480), 'ER': (490, 1350, 1690), 'EY': (450, 2050, 2600)}
DIPH = {'AY': ('AA', 'IY'), 'OY': ('AO', 'IY'), 'AW': ('AA', 'UW')}
VOICED_C = {  # formants, voicing amplitude
    'W': ((300, 610, 2200), .55), 'R': ((330, 1060, 1380), .6), 'L': ((360, 1000, 2700), .55), 'Y': ((280, 2200, 2900), .55),
    'M': ((280, 900, 2200), .35), 'N': ((280, 1700, 2600), .35), 'NG': ((280, 2300, 2750), .35),
    'V': ((300, 1100, 2400), .3), 'DH': ((300, 1300, 2500), .3), 'Z': ((300, 1700, 2600), .3)}
NOISE = {  # noise band centre, Q-ish width, gain
    'F': (5000, 3000, .18), 'V': (5000, 3000, .10), 'TH': (6000, 4000, .14), 'DH': (5000, 4000, .08), 'S': (6500, 2500, .30),
    'Z': (6000, 2500, .15), 'SH': (3000, 1600, .30), 'HH': (1500, 2500, .10)}
STOPS = {'P': (900, .25), 'B': (700, .15), 'T': (4000, .35), 'D': (3000, .2), 'K': (2000, .35), 'G': (1800, .2), 'CH': (3200, .35), 'JH': (2800, .25)}
VOICED_STOPS = {'B', 'D', 'G', 'JH'}

VISEME = {}
for p in 'M B P'.split(): VISEME[p] = 'M'
for p in 'F V'.split(): VISEME[p] = 'F'
for p in 'TH DH'.split(): VISEME[p] = 'TH'
for p in 'OW UW W OY AO ER R AW'.split(): VISEME[p] = 'O'
for p in 'AA AH AE AY'.split(): VISEME[p] = 'A'
for p in 'IY IH EH EY Y'.split(): VISEME[p] = 'E'
for p in 'T D N L S Z K G NG JH CH SH HH'.split(): VISEME[p] = 'T'
VISEME['BREATH'] = 'breath'
OPEN = {'rest': 0.0, 'M': 0.0, 'F': .2, 'TH': .3, 'T': .35, 'E': .45, 'O': .6, 'A': 1.0, 'breath': .4}

def is_vowel(p): return p in VOWELS or p in DIPH

def phones(phs, t0, dur):
    """split a syllable into timed phonemes: onset consonants and codas take fixed lengths, the vowel the rest"""
    cl = lambda p: .045 if p in STOPS else .075 if p in NOISE and p not in VOICED_C else .06
    v = [k for k, p in enumerate(phs) if is_vowel(p)]
    vi = v[0] if v else len(phs) // 2
    on, co = phs[:vi], phs[vi + 1:]
    lo = sum(cl(p) for p in on); lc = sum(cl(p) * 1.1 for p in co)
    vd = max(.06, dur - lo - lc); s = (dur / (lo + vd + lc)) if lo + vd + lc > dur else 1.0
    out, t = [], t0
    for p in on: out.append((p, t, cl(p) * s)); t += cl(p) * s
    out.append((phs[vi], t, vd * s)); t += vd * s
    for p in co: out.append((p, t, cl(p) * 1.1 * s)); t += cl(p) * 1.1 * s
    return out

def _targets(p, frac):
    if p in DIPH: a, b = DIPH[p]; u = min(1, max(0, (frac - .3) / .6)); return tuple(VOWELS[a][i] * (1 - u) + VOWELS[b][i] * u for i in range(3)), 1.0
    if p in VOWELS: return VOWELS[p], 1.0
    if p in VOICED_C: return VOICED_C[p]
    return None, 0.0

def sing(seq, f0, rng, fscale=1.0, breathy=.02, vib=(5.2, .006), jitter=.004, tilt=1.0, f0_end=None, gain=1.0):
    """seq: [(phoneme, t, dur)] relative to the first; f0 in Hz (f0_end: glide target). Returns mono float32 (starts at seq[0][1])."""
    T0 = seq[0][1]; T1 = seq[-1][1] + seq[-1][2]; n = int((T1 - T0 + .12) * SR); t = np.arange(n) / SR
    CR = 64; tc = np.arange(0, n + CR, CR) / SR; nc = len(tc)
    F = np.zeros((nc, 3)); av = np.zeros(nc); have = np.zeros(nc, bool)
    for p, ts, d in seq:
        m = (tc >= ts - T0) & (tc < ts - T0 + d)
        for k in np.nonzero(m)[0]:
            fr, a = _targets(p, (tc[k] - (ts - T0)) / max(d, 1e-3))
            if fr is not None: F[k] = np.array(fr) * fscale; av[k] = a; have[k] = True
            else: av[k] = 0
    # formants glide through unvoiced gaps; voicing amplitude is smoothed (coarticulation, ~25 ms)
    for i in range(3):
        if have.any(): F[:, i] = np.interp(np.arange(nc), np.nonzero(have)[0], F[have, i])
    from scipy.ndimage import gaussian_filter1d, uniform_filter1d
    F = gaussian_filter1d(F, 6, axis=0); av = uniform_filter1d(av, 9)
    fe = f0 if f0_end is None else f0_end
    u = np.clip(tc / max(1e-3, T1 - T0), 0, 1); f0c = f0 * (fe / f0) ** (u * u * (3 - 2 * u))
    f0c = f0c * (1 + vib[1] * np.sin(2 * np.pi * vib[0] * tc) * np.clip(tc / .25, 0, 1)) * (1 + jitter * rng.standard_normal(nc).cumsum() / np.sqrt(np.arange(1, nc + 1)))
    f0s = np.interp(t, tc, f0c); ph = 2 * np.pi * np.cumsum(f0s) / SR
    K = int(4200 / max(60, f0 * .9)); out = np.zeros(n, np.float32)
    BW = np.array([80, 110, 160])
    for k in range(1, K + 1):
        fk = k * f0c
        env = sum(1.0 / np.sqrt(1 + ((fk - F[:, i]) / (BW[i] / 2)) ** 2) * (1.0, .6, .35)[i] for i in range(3))
        env = env * (1.0 / k ** (.6 * tilt)) * (fk < 4800)
        out += (np.interp(t, tc, env * av) * np.sin(k * ph)).astype(np.float32)
    # noise: fricatives, stop bursts, a little breath under the voicing
    nz = rng.standard_normal(n).astype(np.float32)
    for p, ts, d in seq:
        i0 = int((ts - T0) * SR); i1 = min(n, int((ts - T0 + d) * SR))
        if i1 <= i0: continue
        if p in NOISE:
            c, w, g = NOISE[p]; sos = butter(2, [max(200, c - w / 2), min(SR / 2 - 100, c + w / 2)], 'band', fs=SR, output='sos')
            e = np.sin(np.linspace(0, np.pi, i1 - i0)) ** .5
            out[i0:i1] += g * 4 * sosfilt(sos, nz[i0:i1]).astype(np.float32) * e
        if p in STOPS:
            c, g = STOPS[p]; L = min(i1 - i0, int(.018 * SR)); j0 = i0 + int(.6 * (i1 - i0)) - L // 2
            sos = butter(2, [max(200, c * .5), min(SR / 2 - 100, c * 1.6)], 'band', fs=SR, output='sos')
            out[j0:j0 + L] += g * 5 * sosfilt(sos, nz[j0:j0 + L]).astype(np.float32) * np.exp(-np.arange(L) / (.004 * SR))
    out += breathy * nz * np.interp(t, tc, av).astype(np.float32)
    a = np.minimum(1, t / .012) * np.minimum(1, (t[-1] - t) / .05)
    return (out * a * gain).astype(np.float32)

def viseme_track(seqs, t_grid):
    """seqs: list of [(phoneme, t, dur)]; returns the viseme name at each time in t_grid ('rest' between)"""
    out = ['rest'] * len(t_grid)
    for seq in seqs:
        for p, ts, d in seq:
            m = np.nonzero((t_grid >= ts - .03) & (t_grid < ts + d - .02))[0]   # the mouth leads the sound by ~30 ms
            for k in m: out[k] = VISEME.get(p, 'T') if p != 'BREATH' else 'breath'
    return out
