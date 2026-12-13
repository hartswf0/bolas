"""Series kit · the leitmotifs and the instruments they are made of. All synthesis; the two 1924 recordings are read
from ../../sources/sound/ (public domain, LoC National Jukebox via archive.org). Sample rate SR; mono float32 unless
a function says stereo. Every leitmotif is a function of duration (and of the score where it follows one), so a later
part can call it with its own timing.

  river(d, rng, density)     the Mechanical River: a low drone of engines and tyre hiss (wider and louder each part)
  congregation(d, root)      the souls together: open fourths and fifths, the parts a few cents apart so they beat
  eelman_glide(d, f0, f1)    the Eelman's gliding tone, like a pedal steel
  sequence(d, bpm, notes)    Artemyev's slow sequence, played on the machines' own sounds (saw ring, derrick thump,
                             needle tick)
  recording(name, t0, d)     a cut of a 1924 recording: 'john_henry' (Number 13) or 'georgia_railroad' (the road)
  radio(x)                   a recording as heard from a car: band-limited, a little wow
  bell_chord(root)           the one soft consonant event at the unison
"""
import os, math, subprocess, functools, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
SND = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sources', 'sound')
RECORDINGS = {'georgia_railroad': ('georgia-railroad_018-066.m4a', 18.0)}   # Part I: no John Henry (the brief); its excerpt is not in this part's sources


def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, btype=kind, fs=SR, output='sos'), x).astype(np.float32)


def env(n, a=.005, r=.3):
    t = np.arange(n) / SR; return (np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))).astype(np.float32)


def fade(x, a=.02, b=.05):
    n = len(x); w = np.ones(n, np.float32); ka, kb = min(n, int(a * SR)), min(n, int(b * SR))
    if ka: w[:ka] = np.linspace(0, 1, ka)
    if kb: w[-kb:] = np.minimum(w[-kb:], np.linspace(1, 0, kb))
    return (x * w).astype(np.float32)


_IR = {}


def reverb(x, rt, wet, seed=5):
    """a small room or an open hill: noise impulse response with exponential decay (stereo out)"""
    if wet <= 0 or rt <= 0: return np.stack([x, x], 1)
    key = (rt, seed)
    if key not in _IR:
        r = np.random.default_rng(seed); n = int(rt * SR); t = np.arange(n) / SR
        _IR[key] = [filt(r.standard_normal(n).astype(np.float32), 'lowpass', 5000) * np.exp(-6.9 * t / rt) for _ in range(2)]
        for ir in _IR[key]: ir[:int(.01 * SR)] *= np.linspace(0, 1, int(.01 * SR)); ir /= np.sqrt(np.sum(ir ** 2))
    pad = np.concatenate([x, np.zeros(int(rt * SR), np.float32)])
    return np.stack([pad * (1 - wet) + wet * fftconvolve(pad, ir)[:len(pad)] * .8 for ir in _IR[key]], 1).astype(np.float32)


# ------------------------------------------------------------------ the leitmotifs
def river(d, rng, density=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    rum = filt(rng.standard_normal(n).astype(np.float32), 'lowpass', 160) * 3.0
    hiss = filt(rng.standard_normal(n).astype(np.float32), 'bandpass', [500, 2500]) * .22
    swell = (1 + .25 * np.sin(2 * np.pi * .07 * t + rng.uniform(0, 6))).astype(np.float32)
    drone = sum(np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * a for f, a in ((55, .22), (82.4, .12), (110.3, .06))).astype(np.float32)
    return ((rum + hiss * density + drone) * swell * .5).astype(np.float32)


def congregation(d, root=110.0, parts=(1, 4 / 3, 3 / 2, 2, 8 / 3, 3), cents=4.0, rng=None):
    """open fourths and fifths, each part a few cents off so the parts beat; slow swell"""
    rng = rng or np.random.default_rng(12); n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for k, r in enumerate(parts):
        f = root * r * 2 ** (rng.uniform(-cents, cents) / 1200)
        x += (np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) + .3 * np.sin(4 * np.pi * f * t)) * (.6 + .4 * np.sin(2 * np.pi * (.05 + .02 * k) * t + k)) / len(parts)
    return fade(x.astype(np.float32), 1.5, 1.5)


def eelman_glide(d, f0=220.0, f1=330.0):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 * (f1 / f0) ** (u * u * (3 - 2 * u)) * (1 + .006 * np.sin(2 * np.pi * 5.2 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph)
    return fade((x * .5).astype(np.float32), .3, .6)


def saw_ring(f=880.0, d=1.6, rng=None):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1, 1, .9), (1.51, .5, .6), (2.33, .35, .35), (3.9, .2, .2)):
        x += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / dec)
    return (x * env(n, .002, 2.0) * .3).astype(np.float32)


def derrick_thump(f=48.0, d=.9):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t * (1 + .3 * np.exp(-t / .05))) * np.exp(-t / .25) * .8).astype(np.float32)


def needle_tick(rng, d=.12):
    n = int(d * SR); x = filt(rng.standard_normal(n).astype(np.float32), 'highpass', 3000) * np.exp(-np.arange(n) / SR / .006)
    return (x * .5).astype(np.float32)


def sequence(d, bpm=72, notes=(0, 7, 12, 7, 3, 7), root=220.0, rng=None, voices='saw'):
    """a slow ostinato on machine sounds: each note a saw ring (pitched), every bar a derrick thump, ticks between"""
    rng = rng or np.random.default_rng(3); n = int(d * SR); x = np.zeros(n + SR * 2, np.float32)
    step = 60 / bpm / 2; k = 0; t = 0.0
    while t < d:
        i = int(t * SR); m = notes[k % len(notes)]
        s = saw_ring(root * 2 ** (m / 12), 1.4, rng) if voices == 'saw' else needle_tick(rng) * 2
        x[i:i + len(s)] += s
        if k % len(notes) == 0: th = derrick_thump(); x[i:i + len(th)] += th * .6
        tk = needle_tick(rng); j = int((t + step / 2) * SR); x[j:j + len(tk)] += tk * .25
        t += step; k += 1
    return fade(x[:n], .2, 1.0)


def bell_chord(root=220.0, d=3.5):
    """one soft consonant event (a fifth and an octave), struck lightly: the unison, heard once"""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a in ((1, 1), (1.5, .7), (2, .5), (3, .25)):
        for p, pa, dec in ((1, 1, 2.2), (2.76, .3, .5), (5.4, .12, .2)):
            x += a * pa * np.sin(2 * np.pi * root * r * p * t) * np.exp(-t / dec)
    click = filt(np.random.default_rng(9).standard_normal(n).astype(np.float32), 'bandpass', [1500, 5000]) * np.exp(-t / .004)
    return ((x / 6 + click * .5) * np.minimum(1, t / .002)).astype(np.float32)


# ------------------------------------------------------------------ the recordings
@functools.lru_cache(None)
def _load(name):
    fn, _ = RECORDINGS[name]
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(SND, fn), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); return x / (np.abs(x).max() + 1e-9)


def recording(name, t0, d):
    """t0 in the ORIGINAL recording's seconds (the excerpt in sources/ starts at RECORDINGS[name][1])"""
    x = _load(name); off = RECORDINGS[name][1]; i = int((t0 - off) * SR); j = i + int(d * SR)
    seg = x[max(0, i):j]
    if len(seg) < j - i: seg = np.concatenate([seg, np.zeros(j - i - len(seg), np.float32)])
    return seg.astype(np.float32)


def radio(x, lo=280, hi=3200, wow=.002):
    n = len(x); t = np.arange(n) / SR
    pos = np.arange(n) + wow * SR * np.sin(2 * np.pi * .6 * t) / (2 * np.pi * .6)
    pos = np.clip(pos, 0, n - 2); i = pos.astype(int); fr = pos - i
    y = x[i] * (1 - fr) + x[i + 1] * fr
    return filt(filt(y.astype(np.float32), 'highpass', lo, 3), 'lowpass', hi, 3)


# ---------------------------------------------------------------- loudness (ITU-R BS.1770-4) and a peak limiter
def _kweight(x):
    from scipy.signal import lfilter
    fs = SR
    G, Q, fc = 3.99984385397, 0.7071752369554193, 1681.9744509555319
    A = 10 ** (G / 40); w0 = 2 * math.pi * fc / fs; al = math.sin(w0) / (2 * Q); c = math.cos(w0); sA = math.sqrt(A)
    b = [A * ((A + 1) + (A - 1) * c + 2 * sA * al), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - 2 * sA * al)]
    a = [(A + 1) - (A - 1) * c + 2 * sA * al, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - 2 * sA * al]
    y = lfilter(b, a, x, axis=0)
    Q2, fc2 = 0.5003270373253953, 38.13547087613982
    w0 = 2 * math.pi * fc2 / fs; al = math.sin(w0) / (2 * Q2); c = math.cos(w0)
    b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]; a = [1 + al, -2 * c, 1 - al]
    return lfilter(b, a, y, axis=0)


def lufs(x):
    """integrated loudness (LUFS) of a mono or stereo float signal at SR, gated as in BS.1770-4"""
    x = x if x.ndim == 2 else x[:, None]
    y = _kweight(x.astype(np.float64)); n = int(.4 * SR); h = int(.1 * SR)
    if len(y) < n: return -70.0
    cs = np.cumsum(np.concatenate([np.zeros((1, y.shape[1])), y ** 2]), axis=0)
    st = np.arange(0, len(y) - n + 1, h)
    z = (cs[st + n] - cs[st]) / n
    zs = z.sum(1); l = -0.691 + 10 * np.log10(zs + 1e-12)
    g1 = l > -70
    if not g1.any(): return -70.0
    rel = -0.691 + 10 * np.log10(zs[g1].mean()) - 10
    g2 = g1 & (l > rel)
    return float(-0.691 + 10 * np.log10(zs[g2].mean()))


def limit(x, ceiling=.89, look=.005):
    """lookahead peak limiter: the gain is the running minimum of ceiling/|x| over 2*look, smoothed over look"""
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    pk = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    g = np.minimum(1.0, ceiling / np.maximum(pk, 1e-9))
    L = max(1, int(look * SR))
    g = minimum_filter1d(g, 2 * L + 1); g = uniform_filter1d(g, L)
    return (x * (g[:, None] if x.ndim == 2 else g)).astype(np.float32)


# ------------------------------------------------------------------ added in Part I: iron, the forge, the road at night, the telephone
def iron_ring(f=196.0, d=3.0, bright=1.0):
    """a flat iron figure struck: inharmonic plate modes (ratios of a free plate), long decay on the low ones (Adam's voice)"""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1, 1, 1.6), (2.76, .55 * bright, .9), (5.40, .35 * bright, .45), (8.93, .2 * bright, .25), (13.3, .1 * bright, .12)):
        x += a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t / dec)
    return (x * env(n, .001, d) * .35).astype(np.float32)


def rivet_hit(rng, f=1150.0, d=.35):
    """a hammer on a hot rivet: a dull click and a short high ring"""
    n = int(d * SR); t = np.arange(n) / SR
    click = filt(rng.standard_normal(n).astype(np.float32), 'bandpass', [800, 6000]) * np.exp(-t / .004)
    ring = (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.41 * t)) * np.exp(-t / .07)
    thud = np.sin(2 * np.pi * 90 * t) * np.exp(-t / .03)
    return ((click * .9 + ring * .25 + thud * .5) * .6).astype(np.float32)


def anvil(f=880.0, d=1.8):
    """an anvil struck: a bright inharmonic ring (the forge's own pitched sound, for the sequence)"""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1, 1, .7), (1.47, .6, .5), (2.09, .45, .35), (2.56, .3, .25), (3.9, .15, .15)):
        x += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / dec)
    return (x * env(n, .0015, d) * .25).astype(np.float32)


def forge_sequence(d, bpm=56, notes=(0, 7, 3, 7, 10, 7), root=147.0, rng=None):
    """the forge's music: a slow ostinato of anvil rings, a bellows breath under each bar"""
    rng = rng or np.random.default_rng(4); n = int(d * SR); x = np.zeros(n + SR * 2, np.float32)
    step = 60 / bpm; k = 0; t = 0.0
    while t < d:
        i = int(t * SR); a = anvil(root * 2 ** (notes[k % len(notes)] / 12), 1.6); x[i:i + len(a)] += a * (1.0 if k % 2 == 0 else .6)
        if k % len(notes) == 0:
            m = int(step * 2 * SR); u = np.arange(m) / m
            br = filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [150, 900]) * np.sin(np.pi * u) ** 2 * .25
            x[i:i + m] += br[:max(0, min(m, len(x) - i))]
        t += step; k += 1
    return fade(x[:n], .5, 1.5)


def car_pass(d=1.6, rng=None, lo=240.0, hi=1600.0, tyre=.5):
    """a car passing at night: a swell, not a click. Engine below `lo`, tyres above `hi`, a raised-cosine envelope;
    nothing between, so a telephone's bell or a dial tone stays clear in its own band. Returns stereo, left to right.
    tyre=0 leaves only the engine: broadband hiss raises the spectral-flux floor and buries onsets measured against it."""
    rng = rng or np.random.default_rng(); n = int(d * SR); u = np.arange(n) / n
    eng = filt(rng.standard_normal(n).astype(np.float32), 'lowpass', lo, 4) * 3.0
    tyre = filt(rng.standard_normal(n).astype(np.float32), 'highpass', hi, 4) * tyre
    e = (np.sin(np.pi * u) ** 2).astype(np.float32)
    x = (eng + tyre) * e
    pan = u * np.pi / 2
    return np.stack([x * np.cos(pan), x * np.sin(pan)], 1).astype(np.float32) * 1.2


def bell(d=1.5, f=450.0, rate=20.0):
    """a telephone's call bell: a hammer between two gongs at `rate` strokes a second; stops dead (damped)"""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for k in range(int(d * rate)):
        i = int(k / rate * SR); m = min(n - i, int(.3 * SR)); tt = np.arange(m) / SR
        ff = f * (1.0 if k % 2 == 0 else 1.06)
        x[i:i + m] += (np.sin(2 * np.pi * ff * tt) + .35 * np.sin(2 * np.pi * ff * 2.71 * tt) + .15 * np.sin(2 * np.pi * ff * 5.2 * tt)) * np.exp(-tt / .12)
    x *= np.clip((d - t) / .02, 0, 1)
    return (x * .3).astype(np.float32)


def dial_tone(d, f=(350.0, 440.0)):
    n = int(d * SR); t = np.arange(n) / SR
    return (sum(np.sin(2 * np.pi * ff * t) for ff in f) * .25).astype(np.float32)


def click(rng, d=.12, k=1.0, lo=300, hi=7000, dec=.006, thud=0.0):
    n = int(d * SR); t = np.arange(n) / SR
    x = filt(rng.standard_normal(n).astype(np.float32), 'bandpass', [lo, hi]) * np.exp(-t / dec)
    if thud: x = x + thud * np.sin(2 * np.pi * 70 * t) * np.exp(-t / .05)
    return (x * k).astype(np.float32)
