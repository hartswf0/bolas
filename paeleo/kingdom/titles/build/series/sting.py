"""Series kit · the sting (titles brief, part 3): the main title's last beat, for the head of each part.

The FAITH IN INDUSTRY ring draws itself, the three machines rise in it, the marker plate is cast around it on the
last beat of *Georgia Railroad* (the record stops dead on the blow), and a headlight reads the series title; the small
credit to Clark Ashton comes in under it, in text only. Then the part cuts to its own card, which stands in the same
place at the same roadside (card.card), so the cut is a match cut: the plate stays, its words change.

  D                     the sting's length in seconds (9.0)
  frame(t)              -> RGB uint8 960x540 at t in [0, D)
  audio()               -> stereo float32 (n, 2) at leitmotif.SR, D seconds, peak-limited, about -17 LUFS
  ring_cue(d, at=.6)    -> stereo float32, the card's ring cue as the parts lay it (saw ring + blow) with the
                           headlight passes of card.card and the river under it, d seconds
A part opens: sting (D s), then its card (6-8 s). Needs card.py, leitmotif.py and the Georgia Railroad excerpt in
../../sources/sound/ (every part already has it)."""
import math, numpy as np
from scipy.signal import butter, sosfilt
import card as C
import leitmotif as LM

SR = LM.SR
D = 9.0
PACE = .62                         # the title's beats, quicker: the cast lands at 2.6 * PACE s
CAST_AT = 2.6 * PACE
CREDIT_AT = 4.9
# the record's last phrase, ending on its beat at excerpt 45.639 s (recording 63.639 s): the cast lands on it
REC_END = 18.0 + 45.639


def frame(t):
    return C.title_frame(t, D, pace=PACE, credit_at=CREDIT_AT, fade_out=None)


def blow(rng):
    """the press: a low thump and the clang of iron (after Part IV's scene_sound.blow)"""
    d = 1.0; n = int(d * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * 55 * t) * np.exp(-t / .09) + .6 * np.sin(2 * np.pi * 92 * t) * np.exp(-t / .05)
    click = LM.filt(rng.standard_normal(n).astype(np.float32), 'highpass', 1800) * np.exp(-t / .005) * 1.3
    ring = sum(a * np.sin(2 * np.pi * 310 * r * t + rng.uniform(0, 6)) * np.exp(-t / dec)
               for r, a, dec in ((1.0, .5, .30), (2.76, .35, .16), (5.4, .25, .07), (8.9, .15, .03)))
    x = (thump * .9 + click + ring * .5).astype(np.float32)
    k = int(n * .5); x[-k:] *= (.5 + .5 * np.cos(np.linspace(0, np.pi, k))).astype(np.float32)
    return x


def whoosh(d, rng, pan_from=-1.0, pan_to=1.0, f=(300, 2400)):
    """a car passing on the road below: band noise swelling and falling, panned across"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = LM.filt(rng.standard_normal(n).astype(np.float32), 'bandpass', list(f)) * np.exp(-((u - .5) / .22) ** 2)
    x += LM.filt(rng.standard_normal(n).astype(np.float32), 'lowpass', 140) * 2.0 * np.exp(-((u - .5) / .3) ** 2)
    p = (pan_from + (pan_to - pan_from) * u + 1) * math.pi / 4
    return np.stack([x * np.cos(p), x * np.sin(p)], 1).astype(np.float32)


def put(buf, t, x, g=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= len(buf) or i + len(x) <= 0: return
    if x.ndim == 1:
        a = (pan + 1) * math.pi / 4; x = np.stack([x * math.cos(a), x * math.sin(a)], 1) * 1.414
    j0 = max(0, -i); x = x[j0:len(buf) - i]; buf[max(0, i):max(0, i) + len(x)] += g * x


def ring_cue(d, at=.6, seed=7):
    """the card's sound: the ring (saw ring 196 Hz + a blow) at `at`, the two cars whose lamps sweep the plate, the
    river under it"""
    rng = np.random.default_rng(seed); n = int(d * SR); buf = np.zeros((n, 2), np.float32)
    rv = LM.fade(LM.river(d, rng, .6), .5, .8); put(buf, 0, rv, .30)
    put(buf, at, LM.saw_ring(196.0, 4.0), .55); put(buf, at, blow(rng), .45)
    T = C.card_timing(d)
    for (a, b), g in ((T['s1'], .5), (T['s2'], .4)):
        put(buf, a - .5, whoosh(b - a + 1.0, rng), g)
    return buf


def audio(seed=3):
    rng = np.random.default_rng(seed); n = int(D * SR); buf = np.zeros((n, 2), np.float32)
    rec = LM.recording('georgia_railroad', REC_END - CAST_AT, CAST_AT)
    k = int(.015 * SR); rec[-k:] *= np.linspace(1, 0, k).astype(np.float32)          # stopped dead on the beat
    rec[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR)).astype(np.float32)
    put(buf, 0, rec, .9)
    rv = LM.fade(LM.river(D, rng, .6), 1.2, 1.0)
    env = np.clip((np.arange(n) / SR - CAST_AT + .2) / 1.5, 0, 1).astype(np.float32) * .7 + .3
    put(buf, 0, rv * env, .30)
    put(buf, CAST_AT, blow(rng), .8); put(buf, CAST_AT, LM.saw_ring(196.0, 5.0), .7)
    put(buf, 0.0, LM.saw_ring(392.0, 1.6) * .4, .5)                 # the ring begins to draw
    T = C.title_timing(PACE)
    put(buf, T['s1'][0] - .5, whoosh(T['s1'][1] - T['s1'][0] + 1.0, rng), .45)
    for _ in range(4): buf = LM.limit(buf * 10 ** ((-17.0 - LM.lufs(buf)) / 20), .70)
    return buf.astype(np.float32)
