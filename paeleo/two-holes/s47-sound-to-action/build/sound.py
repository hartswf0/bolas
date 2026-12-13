"""SCION 47 · the mix. Renders every event of sound-score.json to a stereo track. Sonic perspective: each sound is panned to
where its maker stands on the stage and sent to a reverb in proportion to its distance; the voice is band-limited like a
telephone line. Nothing here is a recording: all synthesis, seeded.
"""
import json, os, sys, math
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); sys.path.insert(0, HERE)
import common as C
import voice as V
from stage import *

SR = C.SR; DUR = 30.0; N = int(DUR * SR)
rng = np.random.default_rng(4747)

def bp(x, lo, hi, order=2): return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x).astype(np.float32)
def lp(x, f, order=2): return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x).astype(np.float32)
def hp(x, f, order=2): return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x).astype(np.float32)

class Mix:
    def __init__(self): self.L = np.zeros(N, np.float32); self.R = np.zeros(N, np.float32); self.send = np.zeros(N, np.float32)
    def put(self, t, x, pan=0.0, gain=1.0, wet=.2):
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        x = x[:N - i] * gain; a = (pan + 1) * math.pi / 4
        self.L[i:i + len(x)] += math.cos(a) * x; self.R[i:i + len(x)] += math.sin(a) * x; self.send[i:i + len(x)] += wet * x

def strike(f=196.0, dur=1.6):
    """struck iron: inharmonic partials of a free bar, a crack of noise on top"""
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, g, d in ((1, 1.0, .9), (2.76, .7, .45), (5.40, .5, .25), (8.93, .35, .15), (13.34, .25, .08)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    crack = hp(rng.standard_normal(n).astype(np.float32), 2500) * np.exp(-t / .012) * 2.2
    thump = np.sin(2 * np.pi * 70 * t) * np.exp(-t / .07) * .8
    return (x + crack + thump).astype(np.float32)

def click(dur=.02, lo=1800, hi=5000, g=1.0):
    n = int(dur * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n).astype(np.float32), lo, hi) * np.exp(-t / (dur / 4)) * g

def clank(f=110.0, dur=.7):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for r, g, d in ((1, 1, .3), (2.3, .6, .2), (3.9, .5, .12), (6.1, .4, .06)): x += g * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d)
    c = click(.03, 800, 6000, 2.0); x[:len(c)] += c
    return x

def stitch_sound():
    """needle punch (a dry broadband tick and a small wood-block knock) and the thread pulled tight (a rising band of noise)"""
    n = int(.22 * SR); t = np.arange(n) / SR
    punch = hp(rng.standard_normal(n).astype(np.float32), 1500) * np.exp(-t / .006) * 3.0
    knock = np.sin(2 * np.pi * 950 * t) * np.exp(-t / .03) * 1.0
    pull = np.zeros(n, np.float32); m = (t > .03)
    sw = rng.standard_normal(n).astype(np.float32); pulls = bp(sw, 2500, 7000) * np.clip((t - .03) / .12, 0, 1) * np.exp(-np.maximum(0, t - .15) / .02) * .5
    return (punch + knock + pulls * m).astype(np.float32)

def pluck_glide(f0=140, f1=55, dur=.7):
    n = int(dur * SR); t = np.arange(n) / SR; f = f0 * (f1 / f0) ** (t / dur); ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + .5 * np.sin(2 * ph) + .3 * np.sin(3 * ph)) * np.exp(-t / .35)
    return x.astype(np.float32)

def breath_in(dur=.3):
    n = int(dur * SR); t = np.arange(n) / SR; e = np.sin(np.pi * t / dur) ** 2 * (t / dur)
    return bp(rng.standard_normal(n).astype(np.float32), 600, 2600) * e * .5

def telephone(x):
    y = bp(x, 300, 3400, 3); y = np.tanh(4.5 * y / (np.abs(y).max() + 1e-6)) * .6   # driven: a carbon line
    return y.astype(np.float32)

def render(ss):
    M = Mix(); E = ss['events']; t = np.arange(N) / SR
    # river: brown-ish noise, idle engine harmonics; separate L/R for width. Gains follow the crawl and the final rise.
    nl = lp(rng.standard_normal(N).astype(np.float32), 260); nr = lp(rng.standard_normal(N).astype(np.float32), 260)
    rev = np.clip((t - 28.0) / 1.2, 0, 1)
    f_eng = 34 * (1 + 1.6 * rev); ph = 2 * np.pi * np.cumsum(f_eng) / SR
    eng = sum(np.sin(k * ph + k) / k for k in range(1, 7)).astype(np.float32) * (.6 + .25 * np.sin(2 * np.pi * .23 * t))
    hiss = bp(rng.standard_normal(N).astype(np.float32), 1200, 6000) * (.02 + .7 * rev)
    river_g = (.10 + 1.4 * rev).astype(np.float32)
    # wind over the hill
    wind = bp(rng.standard_normal(N).astype(np.float32), 300, 1100) * (.05 + .03 * np.sin(2 * np.pi * .07 * t + 1))
    # the first hole's shimmer, as open as the hole
    h1 = np.zeros(N, np.float32)
    for e in E:
        if e['kind'] == 'stroke': h1 = np.maximum(h1, e['hole1_open'] * (t >= e['t']))
    h1s = lp(h1, 3)
    shim = sum(np.sin(2 * np.pi * f * t + k) * (.5 + .5 * np.sin(2 * np.pi * (.11 + .07 * k) * t + k * 2)) for k, f in enumerate((1318.5, 1760.0, 2093.0, 2637.0))).astype(np.float32) * .018 * h1s
    # the square hole's hum (it steps down with every stitch)
    st = ss['stitches']; g2 = np.clip((t - 13.5) / 1.0, 0, 1) * (1 - sum((t >= s) for s in st) / 5)
    hum = (np.sin(2 * np.pi * 60 * t) + .5 * np.sin(2 * np.pi * 120 * t) + .3 * np.sign(np.sin(2 * np.pi * 180 * t)) * .3).astype(np.float32) * .05 * g2
    dial = ((np.sin(2 * np.pi * 350 * t) + np.sin(2 * np.pi * 440 * t)) * .05 * ((t >= 13.5) & (t < 14.5)) * np.clip((t - 13.5) / .15, 0, 1)).astype(np.float32)
    # the measured silence: everything that is always there is gated down around the empty thirteenth slot
    sil = next(e for e in E if e['kind'] == 'silence'); a, b = sil['span']
    gate = np.ones(N, np.float32); gate[(t >= a) & (t < b)] = 0
    ramp_dn = (t >= a - .08) & (t < a); gate[ramp_dn] = 1 - (t[ramp_dn] - (a - .08)) / .08
    ramp_up = (t >= b) & (t < b + .5); gate[ramp_up] = ((t[ramp_up] - b) / .5) ** 2
    amb_L = (river_g * (nl * .5 + eng * .35) + hiss * .5 + wind) * gate + shim * gate
    amb_R = (river_g * (nr * .5 + eng * .35) + hiss * .5 + wind * .8) * gate + shim * gate
    M.L += amb_L * .9; M.R += amb_R * .9
    M.put(0, hum + dial, pan_of(HOLE2['cx']), 1.0, .1)
    # events
    voice_track = np.zeros(N, np.float32)
    for e in E:
        k = e['kind']
        if k == 'stroke':
            M.put(e['t'] - .002, strike(196 * (1 + .003 * (e['k'] % 3))), pan_of(300), .9, .35)
        elif k in ('call', 'syllable'):
            seq = [(p, a_, d) for p, a_, d in e['phonemes']]
            g = e.get('gain', 1.0)
            if k == 'call':
                x = V.sing(seq, e['f0'], rng, fscale=1.15, f0_end=e['f0'] * .78, vib=(5.5, .0), gain=.6)
            else:
                x = V.sing(seq, e['f0'], rng, fscale={'fa': 1.0, 'sol': 1.06, 'la': 1.14, 'mi': 1.2, 'do': 1.12}[e['shape']], gain=.55 * g)
            i = e['soul']; px = STATIONS[i][0] if i < 12 else THIRTEENTH[0]
            M.put(seq[0][1], x, pan_of(px) * .8, 1.0, .3)
        elif k == 'voice':
            seq = [(p, a_, d) for p, a_, d in e['phonemes']]
            x = V.sing(seq, e['f0'], rng, fscale=1.12, vib=(5.0, .01), jitter=.002, tilt=.8, gain=1.0)
            i = int(round(seq[0][1] * SR)); voice_track[i:i + len(x)] += x[:N - i]
        elif k == 'ratchet':
            M.put(e['t'], click(.018, 2000, 5000, .5 + .3 * e['depth']), pan_of(HOLE2['cx']), 1.0, .15)
        elif k == 'catch':
            M.put(e['t'] - .002, clank(98, .7), pan_of(HOLE2['cx']), .5, .3)
        elif k == 'breath':
            M.put(e['t'], breath_in(e['dur']), pan_of(car_x(12, e['t'])), .9, .1)
        elif k == 'creak':
            n = int(e['dur'] * SR); tt = np.arange(n) / SR
            cr = bp(rng.standard_normal(n).astype(np.float32), 150, 700) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 23 * tt))) * np.sin(np.pi * tt / e['dur'])
            M.put(e['t'], cr, pan_of(STITCHER['x']), .5, .2)
        elif k == 'stitch':
            M.put(e['t'] - .002, stitch_sound(), pan_of(HOLE2['cx'] + 20), 1.1, .2)
        elif k == 'twang':
            M.put(e['t'] + .01, pluck_glide(), pan_of(HOLE2['cx']), .35, .3)
        elif k == 'thud':
            n = int(.3 * SR); tt = np.arange(n) / SR
            M.put(e['t'], (np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / .08) + lp(rng.standard_normal(n).astype(np.float32), 400) * np.exp(-tt / .05) * .5).astype(np.float32), pan_of(HOLE2['cx']), .45, .3)
        elif k == 'landing':
            M.put(e['t'] - .01, click(.04, 300, 1500, .6), pan_of(car_x(e['soul'], e['t'])), 1.0, .1)
    # the voice on the line: telephone band, a 78-like crackle, and a gain that steps down a fifth at each stitch
    vt = telephone(voice_track)
    crk = np.zeros(N, np.float32); idx = rng.choice(N, 400, replace=False); crk[idx] = rng.standard_normal(400) * .08
    crk = hp(crk, 2000); line_on = ((t >= 14.5) & (t < ss['release'])).astype(np.float32)
    vg = (1 - sum((t >= s) for s in st) / 5) * line_on
    M.put(0, (vt * 1.4 + crk * .3 + hp(rng.standard_normal(N).astype(np.float32), 300) * .004) * vg, pan_of(HOLE2['cx']) * .6, 1.0, .12)
    # reverb: a 1.6 s decaying noise tail, the open air of the hill
    n = int(1.6 * SR); tt = np.arange(n) / SR
    irL = rng.standard_normal(n).astype(np.float32) * np.exp(-tt / .35); irR = rng.standard_normal(n).astype(np.float32) * np.exp(-tt / .35)
    irL = lp(irL, 3500); irR = lp(irR, 3500); irL[:int(.02 * SR)] = 0; irR[:int(.02 * SR)] = 0
    wl = fftconvolve(M.send, irL)[:N] * .025; wr = fftconvolve(M.send, irR)[:N] * .025
    L = M.L + wl.astype(np.float32); R = M.R + wr.astype(np.float32)
    # the measured silence also holds the reverb tails down
    L *= np.maximum(gate, .0); R *= np.maximum(gate, .0)
    fade = np.clip((DUR - t) / .4, 0, 1); L *= fade; R *= fade
    return np.stack([L, R], 1)

if __name__ == '__main__':
    ss = json.load(open(os.path.join(OUT, 'sound-score.json')))
    st = render(ss); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    C.write_wav(os.path.join(HERE, 'out', 'mix.wav'), st)
    print('wrote mix')
