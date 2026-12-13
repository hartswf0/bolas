"""SCION 069 · the sound editor. All sound in the film is newly synthesised here (no recording is used): the films are silent, so
every sound is the edit's claim about the picture, and the counterpoint score (counterpoint.json) records for each sound event
what it agrees with on screen and where it disagrees.

Nobody in this run can hear. The sound is judged by measured onsets (tools/common.py spectral flux), levels and spectra only.

The consequential disagreement: the strokes are the sound's, not the picture's. Twelve hammer blows are heard on the twelve
retimed blows of the Steam Hammer strip, and a soul rises on each. At 9.2 s the film cuts to the same hammer at its own 1904 speed;
the picture strikes and the track stays empty (only the projector motor runs on), and nothing rises. What the viewer took as the
hammer's cause was the track's."""
import math, json
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
import common as C

SR = C.SR

def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'bandpass', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'lowpass', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'highpass', fs=SR, output='sos'), x).astype(np.float32)

def crest_times(sc, i, t0, t1, min_out=0.6):
    """times in [t0, t1] where soul i's score sway crosses its crest (phase pi/2), interpolated between frames"""
    out = []; fr = sc['frames']
    for a, b in zip(fr[:-1], fr[1:]):
        if not (t0 <= a['t'] <= t1): continue
        sa, sb = a['souls'][i], b['souls'][i]
        if not sa['visible'] or sa['out'] < min_out: continue
        pa, pb = sa['phase'], sb['phase']
        if pb < pa: pb += 2 * math.pi
        for c in (math.pi / 2, math.pi / 2 + 2 * math.pi):
            if pa < c <= pb: out.append((a['t'] + (b['t'] - a['t']) * (c - pa) / (pb - pa), sa['out']))
    return out

def home_times(sc):
    out = []
    for i in range(13):
        prev = None
        for f in sc['frames']:
            v = f['souls'][i]['visible']
            if prev and not v and f['t'] > 24: out.append((i, f['t']))
            prev = v
    return out

def build(sc, rng_seed=69):
    rng = np.random.default_rng(rng_seed)
    T = sc['duration']; n = int(T * SR); t = np.arange(n) / SR
    mix = np.zeros(n, np.float32); events = []
    def ev(at, what, agrees, disagrees=None, src='synthesised'):
        events.append(dict(t=round(at, 3), sound=what, source=src, agrees_with=agrees, **({'disagrees_with': disagrees} if disagrees else {})))

    # --- the projector motor: the residual mechanical sound, continuous from first frame to run-down. Its speed is the river's.
    speed = np.ones(n, np.float32)
    speed += 0.5 * np.clip((t - 28.0) / 0.6, 0, 1)                  # the river moves on: the motor runs faster
    rund = np.clip((t - 29.25) / 0.55, 0, 1); speed *= (1 - 0.85 * rund)  # run-down at the end of the register
    ph = 2 * np.pi * np.cumsum(55.0 * speed) / SR
    motor = 0.5 * np.sin(ph) + 0.22 * np.sin(2 * ph + .3) + 0.1 * np.sin(3 * ph + 1.1)
    gate = 1 + 0.18 * np.sin(ph * 24.0 / 55.0)                       # the shutter, 24 per second of film, as a soft flutter
    hiss = lp(rng.standard_normal(n).astype(np.float32), 900) * 0.6
    level = 0.05 * (1 - np.clip((t - 29.55) / 0.3, 0, 1))             # it stops: the last ~0.15 s is silent
    mix += (level * (motor * gate + hiss)).astype(np.float32)
    ev(0.0, 'projector motor (55 Hz + shutter flutter), runs throughout', 'the film strip that plays the river; the apparatus')
    ev(28.0, 'motor speeds up 1.5x over 0.6 s', 'river_moves_on: the strip runs faster')
    ev(29.25, 'motor runs down and stops', 'the register of sources; the steam hammer at rest')

    # --- twelve strokes: a forge blow (low drop + struck iron)
    def blow(g=1.0):
        d = 0.9; m = int(d * SR); tt = np.arange(m) / SR
        f = 48 + 60 * np.exp(-tt / 0.05)
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.22)
        crack = C.noise(d, rng, r=0.035, lp=3500) * 0.9
        iron = sum(a * np.sin(2 * np.pi * fq * tt) * np.exp(-tt / r) for fq, a, r in ((347, .35, .45), (851, .25, .3), (1423, .18, .22), (2311, .12, .15)))
        return (g * (0.9 * body + crack + iron)).astype(np.float32)
    for k, s in enumerate(sc['strokes']):
        C.add(mix, s, blow(), 0.55)
        ev(s, f'stroke {k + 1}: forge blow', f'the Steam Hammer strip strikes (retimed), soul {k + 1} leaves car {k + 1}')
        # the soul's rise: a short breath upward, over before the next stroke
        m = int(0.34 * SR); tt = np.arange(m) / SR
        br = bp(rng.standard_normal(m).astype(np.float32), 700 + 300 * k, 1600 + 300 * k) * np.sin(np.pi * tt / tt[-1]) ** 2
        C.add(mix, s + 0.12, br.astype(np.float32), 0.05)
    ev(sc['missing_stroke'], 'nothing: the motor only', 'no soul rises; the thirteenth car keeps its soul',
       'the insert 9.04-9.38 s shows the 1904 hammer striking at its own speed: the picture strikes, the track does not')

    # --- the souls' own swings, heard as wood ticks at each crest (from 9.6 s: after the empty slot)
    def tick(fq, g):
        m = int(0.12 * SR); tt = np.arange(m) / SR
        x = np.sin(2 * np.pi * fq * tt) * np.exp(-tt / 0.03) + 0.5 * np.sin(2 * np.pi * 2.71 * fq * tt) * np.exp(-tt / 0.012)
        return (g * x).astype(np.float32)
    for i in range(12):
        fq = 520 * 2 ** ((i * 2 % 12) / 12 + (i // 6) * 0.08)
        for at, out in crest_times(sc, i, 9.6, 14.6) + crest_times(sc, i, 25.2, 28.0, 0.25):
            C.add(mix, at, tick(fq, 0.10 * out))
        for at, out in crest_times(sc, i, 15.0, 24.35):        # in step: the twelve ticks fall on the voice's beat, damped
            C.add(mix, at, tick(fq, 0.04))
    ev(11.0, 'the twelve ticks coincide once', 'together: the twelve swing as one')
    ev(16.0, 'the twelve ticks fall on the voice beat (0.5 Hz)', 'locked')
    ev(25.4, 'the ticks scatter again, fading as each soul goes home', 'the twelve drift apart and come down')
    # the thirteenth: its own bell at 0.80 Hz, never on the voice's beat
    for at, out in crest_times(sc, 12, 18.0, 27.0, 0.3):
        m = int(0.6 * SR); tt = np.arange(m) / SR
        bell = sum(a * np.sin(2 * np.pi * fq * tt) * np.exp(-tt / r) for fq, a, r in ((1318, .6, .3), (3290, .25, .12), (4720, .12, .07)))
        C.add(mix, at, bell.astype(np.float32), 0.09 * out)
    ev(18.6, 'a bell at 0.80 Hz, off the voice beat', 'the thirteenth swings its own way')

    # --- the voice on the line: a buzz through vowel formants, swelling on the locked beat; the stitches close its band
    t0, t1 = 14.5, 24.4
    m0, m1 = int(t0 * SR), int(t1 * SR); tt = t[m0:m1] - t0
    f0 = 98 * (1 + 0.006 * np.sin(2 * np.pi * 5.1 * tt))
    phs = np.cumsum(f0) / SR
    src = sum(np.sin(2 * np.pi * k * phs) / k for k in range(1, 40) if k * 98 < 9000)
    vox = np.zeros_like(src)
    for fq, bw, a in ((520, 90, 1.0), (880, 110, .6), (2500, 160, .25), (3300, 200, .12)):
        r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * fq / SR
        vox += a * lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], src)
    vox = vox.astype(np.float32)
    beat = 0.62 + 0.38 * np.cos(2 * np.pi * 0.5 * (tt + t0 - 17.0))        # crests on the locked twelve's crests (0.5 Hz)
    att = np.clip(tt / 0.6, 0, 1) ** 2
    out = np.zeros_like(vox)
    edges = [t0] + sc['stitches']; cuts = [7000, 2600, 1300, 650, 330]
    for k in range(5):
        a, b = int((edges[k] - t0) * SR), int((edges[k + 1] - t0) * SR)
        seg = lp(vox, cuts[k], 4)[a:b]; out[a:b] = seg
    out[-int(0.02 * SR):] *= np.linspace(1, 0, int(0.02 * SR))
    out = out / (np.abs(out).max() + 1e-6)
    mix[m0:m1] += (0.22 * out * beat * att).astype(np.float32)
    ev(14.5, 'a voice (formant buzz, 98 Hz) begins, swelling at 0.5 Hz', 'the line comes down from the square hole')
    for k, s in enumerate(sc['stitches']):
        ev(s, f'stitch {k + 1}: needle punch; the voice loses a fifth of its band (low-pass {cuts[k + 1] if k < 4 else 0} Hz)',
           f'the square hole closes by a fifth')

    # --- the hook: a chain paying out, slowing, and stopping at 20.0
    ts = 17.5
    while ts < 19.95:
        rate = 11 - 7 * (ts - 17.5) / 2.5
        m = int(0.03 * SR); c = hp(rng.standard_normal(m).astype(np.float32), 1800) * np.exp(-np.arange(m) / SR / 0.006)
        C.add(mix, ts, c.astype(np.float32), 0.10)
        ts += 1 / rate
    ev(17.5, 'chain pays out, slowing', 'the hook comes down the line')
    ev(20.0, 'chain stops (silence under the voice)', 'the hook stops above the thirteenth')

    # --- the Stitcher reaching: a rising scrape
    m = int(0.45 * SR); tt = np.arange(m) / SR
    scr = bp(rng.standard_normal(m).astype(np.float32), 1500, 4200) * np.sin(np.pi * tt / tt[-1]) * (0.5 + 0.5 * tt / tt[-1])
    C.add(mix, 21.5, scr.astype(np.float32), 0.06)
    ev(21.5, 'rising scrape', 'the Sky Stitcher reaches up')

    # --- five stitches: needle punch + thread drawn
    for s in sc['stitches']:
        m = int(0.05 * SR); tt = np.arange(m) / SR
        pin = hp(rng.standard_normal(m).astype(np.float32), 2500) * np.exp(-tt / 0.010)
        pin += 0.8 * np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt / 0.02)
        C.add(mix, s, pin.astype(np.float32), 0.75)
        m = int(0.22 * SR); tt = np.arange(m) / SR
        thr = bp(rng.standard_normal(m).astype(np.float32), 3000, 7000) * np.sin(np.pi * tt / tt[-1]) ** 2
        C.add(mix, s + 0.07, thr.astype(np.float32), 0.05)

    # --- the line falls: a slack whistle down, and a soft landing
    m = int(0.6 * SR); tt = np.arange(m) / SR
    gl = np.sin(2 * np.pi * np.cumsum(900 * np.exp(-tt / 0.25) + 110) / SR) * np.sin(np.pi * tt / tt[-1])
    C.add(mix, 24.45, gl.astype(np.float32), 0.05)
    m = int(0.4 * SR); tt = np.arange(m) / SR
    C.add(mix, 25.0, (np.sin(2 * np.pi * 70 * tt) * np.exp(-tt / 0.08)).astype(np.float32), 0.12)
    ev(24.45, 'falling whistle, landing at 25.0', 'the line goes slack and falls')

    # --- each soul home: a low settle
    for i, at in home_times(sc):
        m = int(0.25 * SR); tt = np.arange(m) / SR
        C.add(mix, at, (np.sin(2 * np.pi * (150 + 9 * i) * tt) * np.exp(-tt / 0.05)).astype(np.float32), 0.05)
    ev(26.5, 'low settles, one per soul as it reaches its car', 'all home')
    return mix, events

def spectrum_bands(x, t0, t1):
    seg = x[int(t0 * SR):int(t1 * SR)]
    if len(seg) < 2048: return {}
    S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / SR)
    tot = S.sum() + 1e-12
    return {f'{a}-{b}Hz': round(float(S[(f >= a) & (f < b)].sum() / tot), 3) for a, b in ((0, 150), (150, 600), (600, 2000), (2000, 6000), (6000, 22050))}
