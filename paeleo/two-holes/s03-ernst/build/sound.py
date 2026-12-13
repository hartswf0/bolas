"""SCION 03 · Ernst. The sound, synthesised here from the score's own clock (no recordings are used).

Every sound is caused by something the picture does; nothing plays without a picture-cause:
  river        a low rumble of iron wheels on water; it drops out at 9.2 s (the hole in the sound where the thirteenth
               stroke is not), comes back slowly, and opens up and speeds when the river moves on at 28.0 s
  strokes      steam-hammer clang (inharmonic iron partials) + a paper rip, one per soul; panned at the Saw
  the souls    each soul that is out of its car hums its own pitch; the hum swells with its sway, so twelve
               tremolos at twelve rates meet in one swell at 11.0 s and come apart again; locked, they pulse together
               at the voice's 0.5 Hz; the thirteenth has its own reed timbre and its own 0.8 Hz
  square cut   a knife drawn round a square of paper (13.5 s)
  voice        one voice on a line, band-limited like a telephone, one swell every 2 s (0.5 Hz), 14.5 to 24.4 s
  hook         a chain paying out (17.5-20.0 s), one clunk when it stops, then a held tension tone while it waits
  stitches     a needle punched through paper and the thread drawn tight, five times
  the cut line the fifth stitch severs the line: a snap, then the slack cord falling
Perception: the builder cannot hear. This is judged by measured onsets, levels and spectra only.
"""
import numpy as np, math
from scipy.signal import lfilter, butter, sosfilt
import common as C

SR = C.SR


def bp(x, lo, hi, order=2):
    sos = butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band', output='sos'); return sosfilt(sos, x).astype(np.float32)


def lp(x, f, order=2):
    sos = butter(order, f / (SR / 2), 'low', output='sos'); return sosfilt(sos, x).astype(np.float32)


def hp(x, f, order=2):
    sos = butter(order, f / (SR / 2), 'high', output='sos'); return sosfilt(sos, x).astype(np.float32)


def taper(x, frac=.35):
    """every generated sound ends in silence: no click where a buffer stops (a click is an onset the picture did not cause)"""
    n = len(x); k = max(1, int(n * frac)); w = np.ones(n, np.float32)
    w[-k:] = (.5 + .5 * np.cos(np.linspace(0, np.pi, k))).astype(np.float32)
    return (x * w).astype(np.float32)


def pan(x, p):
    """p in 0..1 (left..right), equal power"""
    x = taper(x, .08) if len(x) < 4 * SR else x
    a = p * math.pi / 2; return np.stack([x * math.cos(a), x * math.sin(a)], 1)


def add2(buf, t, x2, g=1.0):
    i = int(round(t * SR))
    if i < 0 or i >= len(buf): return
    x2 = x2[:len(buf) - i]; buf[i:i + len(x2)] += g * x2


def clang(rng, f0=96.0):
    """steam hammer on iron: inharmonic partials, a hard click at the front"""
    d = 1.2; n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, a, dec in ((1.0, 1.0, .5), (2.76, .6, .3), (5.40, .45, .18), (8.93, .3, .1), (13.3, .2, .06)):
        x += a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    click = rng.standard_normal(n).astype(np.float32) * np.exp(-t / .006)
    return taper((x * .55 + hp(click, 1500) * .9).astype(np.float32), .5)


def rip(rng, d=.22):
    """paper torn: crackle of fibres, band 1.5-7 kHz"""
    n = int(d * SR); t = np.arange(n) / SR
    crack = (rng.random(n) < .02).astype(np.float32) * rng.standard_normal(n).astype(np.float32) * 3
    x = bp(rng.standard_normal(n).astype(np.float32) * .5 + crack, 1500, 7000)
    return taper(x * (np.minimum(1, t / .003) * np.exp(-t / .09)).astype(np.float32), .4)


def punch(rng):
    """the needle through paper and the thread drawn tight"""
    n = int(.5 * SR); t = np.arange(n) / SR
    k = hp(rng.standard_normal(n).astype(np.float32), 2500) * np.exp(-t / .004) * 1.4
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t / .05) * .8
    zip_ = bp(rng.standard_normal(n).astype(np.float32), 3000, 9000) * np.clip((t - .06) / .02, 0, 1) * np.exp(-np.clip(t - .06, 0, None) / .07) * .5
    return taper((k + thump + zip_).astype(np.float32), .4)


def voice_line(dur, rng, hz=.5):
    """one voice down a line: a buzzy glottal source at 98 Hz through vowel formants, telephone band, one swell per 2 s"""
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = 98 * (1 + .01 * np.sin(2 * np.pi * 5.1 * t))
    ph = np.cumsum(2 * np.pi * f0 / SR); src = (np.sign(np.sin(ph)) * .5 + np.sin(ph) * .5 + .3 * np.sin(2 * ph)).astype(np.float32)
    v = np.zeros(n, np.float32)
    for fc, bw, g in ((520, 120, 1.0), (920, 160, .7), (2500, 300, .35)):
        v += g * bp(src, fc - bw, fc + bw)
    v = bp(v, 300, 3400, 3)
    sw = (.35 + .65 * (.5 - .5 * np.cos(2 * np.pi * hz * t)) ** 1.5).astype(np.float32)   # swells, no hard attacks
    ramp = np.clip(t / .6, 0, 1) * np.clip((dur - t) / .02, 0, 1)
    return (v * sw * ramp).astype(np.float32)


def build(sc, souls_x, events_pan):
    """souls_x: frames x 13 normalised x of each soul when visible (nan when not); events_pan: dict of pans.
    Returns stereo float32 (n, 2)."""
    rng = np.random.default_rng(1934)
    dur = sc['duration']; n = int(dur * SR); out = np.zeros((n, 2), np.float32)
    t = np.arange(n) / SR
    F = sc['frames']; ft = np.array([f['t'] for f in F])

    # --- the river: low rumble, a hole in it at 9.2 s, moves on at 28.0 s
    rum = lp(rng.standard_normal(n).astype(np.float32), 180, 2) * 3.0
    hiss = bp(rng.standard_normal(n).astype(np.float32), 400, 1800) * .25
    g = np.full(n, .55, np.float32)
    gap0, gap1 = sc['missing_stroke'] - .30, sc['missing_stroke'] + .25
    g[(t >= gap0) & (t < gap1)] = .02                                  # the sound drops out: no positive flux
    back = (t >= gap1) & (t < gap1 + 2.0); g[back] = .02 + .53 * ((t[back] - gap1) / 2.0) ** 2   # returns slowly
    mo = t >= 28.0; g[mo] = .55 + .45 * np.clip((t[mo] - 28.0) / 1.2, 0, 1)
    g[t > 29.2] *= np.clip((30.0 - t[t > 29.2]) / .8, 0, 1)
    wheels = np.sin(2 * np.pi * np.cumsum(np.where(t < 28, 31.0, 31.0 + 40 * np.clip((t - 28) / 1.5, 0, 1))) / SR).astype(np.float32) * .25
    river = (rum + hiss * np.where(t < 28, .6, 1.4) + wheels) * g
    out += pan(river, .5) * .9

    # --- strokes: clang + rip, panned at the Saw; the souls rise with a soft glissando (no attack)
    for k, ts in enumerate(sc['strokes']):
        x = clang(rng, 92 + 4 * (k % 3)); r = rip(rng)
        add2(out, ts - .004, pan(x, events_pan['saw']), 1.0)
        add2(out, ts, pan(r, events_pan['hole1']), .9)

    # --- the souls hum: twelve pitches (a just scale over 110 Hz), amplitude follows each soul's own sway
    pitches = [110 * r for r in (1, 9 / 8, 5 / 4, 4 / 3, 3 / 2, 5 / 3, 15 / 8, 2, 9 / 4, 5 / 2, 8 / 3, 3)] + [155.6]
    for i in range(13):
        vis = np.array([f['souls'][i]['visible'] for f in F], float)
        out_ = np.array([f['souls'][i]['out'] for f in F]); sway = np.array([f['souls'][i]['sway'] for f in F])
        # per-sample envelopes from per-frame values (smooth interpolation: the souls never 'attack')
        a_vis = np.interp(t, ft, vis * out_)
        a_sw = np.interp(t, ft, .5 + .5 * sway)
        a_vis = lp(a_vis.astype(np.float32), 3, 1)
        f = pitches[i] * (1 + .002 * np.sin(2 * np.pi * .3 * t + i))
        ph = np.cumsum(2 * np.pi * f / SR)
        if i < 12: s = np.sin(ph) + .25 * np.sin(2 * ph) + .1 * np.sin(3 * ph)
        else: s = np.sin(ph) + .55 * np.sin(3 * ph) + .35 * np.sin(5 * ph) + .2 * np.sin(7 * ph)   # the thirteenth: a reed
        hum = (s * a_vis * (.25 + .75 * a_sw ** 2)).astype(np.float32) * (.10 if i < 12 else .16)
        px = np.nanmean(souls_x[:, i]) if np.any(~np.isnan(souls_x[:, i])) else .5
        out += pan(hum, float(np.clip(px, .05, .95)))

    # --- the square hole is cut: a knife round four sides (13.5-13.9 s)
    t0 = sc_ev(sc, 'hole2_opens'); d = .45; m = int(d * SR); tt = np.arange(m) / SR
    knife = bp(rng.standard_normal(m).astype(np.float32), 2500, 8000) * (.4 + .6 * np.abs(np.sin(np.pi * tt / d * 4))) * np.clip(tt / .03, 0, 1) * np.clip((d - tt) / .05, 0, 1)
    add2(out, t0, pan(knife.astype(np.float32), events_pan['hole2']), .5)

    # --- the voice on the line: 14.5 to 24.4 s
    v0, v1 = sc_ev(sc, 'line_down'), sc_ev(sc, 'voice_stops')
    add2(out, v0, pan(voice_line(v1 - v0, rng, sc['voice_hz']), events_pan['hole2']), .55)

    # --- the hook: chain paying out 17.5-20.0, a clunk at 20.0, then tension while it waits (to 24.4)
    h0, h1 = sc_ev(sc, 'hook_down'), sc_ev(sc, 'hook_stops')
    for tk in np.arange(h0 + .05, h1 - .05, .085):
        lk = hp(rng.standard_normal(int(.03 * SR)).astype(np.float32), 3000) * np.exp(-np.arange(int(.03 * SR)) / SR / .004)
        add2(out, float(tk + rng.uniform(-.01, .01)), pan(lk.astype(np.float32), events_pan['hook']), .18)
    cl = clang(rng, 61.0) * .6; add2(out, h1, pan(cl, events_pan['hook']), .7)
    m = int((v1 - h1) * SR); tt = np.arange(m) / SR
    ten = (np.sin(2 * np.pi * 1318 * tt) + .4 * np.sin(2 * np.pi * 1324 * tt)) * np.clip(tt / 1.5, 0, 1) * np.clip((v1 - h1 - tt) / .01, 0, 1) * .045
    add2(out, h1, pan(ten.astype(np.float32), events_pan['hook']))

    # --- the Stitcher: a ratchet as it reaches (21.5-21.9), five punches, the line severed at the fifth
    r0 = sc_ev(sc, 'stitcher_reaches')
    for k in range(6):
        add2(out, r0 + .07 * k, pan(hp(rng.standard_normal(600).astype(np.float32), 2000) * np.exp(-np.arange(600) / 60), events_pan['stitcher']), .15)
    for ts in sc['stitches']:
        add2(out, ts - .002, pan(punch(rng), events_pan['hole2']), 1.0)
    snap = hp(rng.standard_normal(int(.05 * SR)).astype(np.float32), 800) * np.exp(-np.arange(int(.05 * SR)) / SR / .01)
    add2(out, sc['stitches'][-1] + .03, pan(snap.astype(np.float32), events_pan['hook']), .7)
    m = int(.9 * SR); tt = np.arange(m) / SR
    fall = bp(rng.standard_normal(m).astype(np.float32), 300, 2500) * np.sin(np.pi * tt / .9) ** 2 * .35
    add2(out, sc['stitches'][-1] + .1, pan(fall.astype(np.float32), events_pan['hook']))

    # --- the river moves on: an engine opening up (rising whirr)
    m = int(2.0 * SR); tt = np.arange(m) / SR
    f = 55 + 45 * np.clip(tt / 1.6, 0, 1) ** 1.5; ph = np.cumsum(2 * np.pi * f / SR)
    eng = (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.clip(tt / .6, 0, 1) * np.clip((2.0 - tt) / .8, 0, 1) * .25
    add2(out, 28.0, pan(eng.astype(np.float32), .6))
    return out


def sc_ev(sc, what): return C.ev(sc, what)
