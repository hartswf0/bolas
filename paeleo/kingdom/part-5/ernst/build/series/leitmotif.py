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
RECORDINGS = {'john_henry': ('john-henry_002-036.m4a', 2.0), 'georgia_railroad': ('georgia-railroad_018-066.m4a', 18.0)}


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


# ---------------------------------------------------------------- Part V: true peak, and the stoves' own instruments
def true_peak(x, os_=4):
    """the true peak (BS.1770-4 annex 2: 4x oversampled), linear, over both channels"""
    from scipy.signal import resample_poly
    x = x if x.ndim == 2 else x[:, None]
    return float(max(np.abs(resample_poly(x[:, c].astype(np.float64), os_, 1)).max() for c in range(x.shape[1])))


def limit_tp(x, ceiling_db=-2.0, look=.005, os_=4):
    """a lookahead limiter on the TRUE peak: the 4x oversampled envelope (max over each sample's four phases) sets the
    gain, so inter-sample peaks stay under the ceiling too (Part III's sample-peak limiter left +0.7 dBTP)"""
    from scipy.signal import resample_poly
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    X = x if x.ndim == 2 else x[:, None]; n = len(X); c = 10 ** (ceiling_db / 20)
    pk = np.zeros(n)
    for ch in range(X.shape[1]):
        u = np.abs(resample_poly(X[:, ch].astype(np.float64), os_, 1))[:n * os_].reshape(-1, os_).max(1)
        pk = np.maximum(pk, u[:n] if len(u) >= n else np.pad(u, (0, n - len(u))))
    g = np.minimum(1.0, c / np.maximum(pk, 1e-9)); L = max(1, int(look * SR))
    g = minimum_filter1d(g, 2 * L + 1); g = uniform_filter1d(g, L); g = minimum_filter1d(g, L)
    y = X * g[:, None]
    return (y if x.ndim == 2 else y[:, 0]).astype(np.float32)


def draught_chord(d, root=55.0, notes=(0, 7, 12, 15, 19), rng=None, swell=.08, q=18.0):
    """the stoves' own organ: noise blown across stovepipes, each pipe a narrow resonant band of air at its pitch
    (plus its second partial), swelling slowly and out of step, as draughts do. No onsets."""
    rng = rng or np.random.default_rng(55); n = int(d * SR); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
    for k, m in enumerate(notes):
        f = root * 2 ** (m / 12)
        src = rng.standard_normal(n).astype(np.float32)
        y = filt(src, 'bandpass', [f * (1 - 1 / q), f * (1 + 1 / q)], 2) * 6 + filt(src, 'bandpass', [2 * f * (1 - 1 / q), 2 * f * (1 + 1 / q)], 2) * 2
        sw = .55 + .45 * np.sin(2 * np.pi * swell * (1 + .37 * k) * t + rng.uniform(0, 6))
        out += (y * sw).astype(np.float32)
    out /= (np.abs(out).max() + 1e-9)
    return fade(out, 1.5, 2.0)


def iron_clank(rng, f0=180.0, d=1.2, heavy=.6):
    """an iron thing set down: a dull body thump and a few inharmonic partials"""
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1.0, 1.0, .4), (2.31, .55, .22), (3.9, .35, .12), (6.2, .2, .06)):
        x += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    th = np.sin(2 * np.pi * 60 * t * (1 + .5 * np.exp(-t / .02))) * np.exp(-t / .09) * heavy * 2
    ck = filt(rng.standard_normal(n).astype(np.float32), 'highpass', 1500) * np.exp(-t / .004) * .6
    return (fade((x * .35 + th + ck).astype(np.float32), .0005, .2) * .6).astype(np.float32)


def glass(rng, d=1.4):
    """a bottle broken on a steel bow (the christening): a crack, then shards ringing and falling"""
    n = int(d * SR); t = np.arange(n) / SR
    crack = filt(rng.standard_normal(n).astype(np.float32), 'highpass', 2000) * np.exp(-t / .012) * 1.5
    sh = np.zeros(n, np.float32)
    for k in range(40):
        t0 = rng.exponential(.18); i = int(t0 * SR)
        if i >= n: continue
        m = n - i; u = np.arange(m) / SR; f = rng.uniform(2500, 7500)
        sh[i:] += (np.sin(2 * np.pi * f * u) * np.exp(-u / rng.uniform(.02, .08)) * rng.uniform(.1, .4) * np.exp(-t0 / .5)).astype(np.float32)
    clong = np.sin(2 * np.pi * 220 * t) * np.exp(-t / .5) * .25 + np.sin(2 * np.pi * 517 * t) * np.exp(-t / .3) * .15
    return fade((crack + sh + clong).astype(np.float32), .0005, .3)


def projector_run(d, fps=18, rng=None):
    """a projector: a motor's hum and the shutter's tick, fps a second"""
    rng = rng or np.random.default_rng(18); n = int(d * SR); t = np.arange(n) / SR
    hum = (np.sin(2 * np.pi * 120 * t) * .3 + np.sin(2 * np.pi * 240 * t) * .12) * (1 + .1 * np.sin(2 * np.pi * fps * t))
    x = hum.astype(np.float32)
    for k in np.arange(0, d, 1 / fps):
        i = int(k * SR); tk = needle_tick(rng, .02); x[i:i + len(tk)] += tk[:max(0, n - i)] * .8
    return fade(x, .4, .8)
