"""Kingdom I · Ernst. The held scene's sound, from the score's own events (score seconds 0..30; stereo at SR).

  the cars      a swell for every sweep, panned left to right with the beam; engine under 240 Hz and tyres over 1.6 kHz,
                so nothing of theirs sits in the bell's band (380-520 Hz) or the dial tone's (330-460 Hz)
  the radio     Georgia Railroad (Tanner & Puckett, 1924) faint from two passing cars (sweeps 2 and 3), through a car radio
  the truck     a slow engine, arriving at 7.0, idling, leaving 12.5-14.0 (smooth, no chuffs: the slam must stand alone)
  the theft     a scrape of iron as he is lifted (8.5); THE SLAM at 12.0
  the telephone the call bell rings 16.0-17.5 and 19.0-20.5 and stops dead; the receiver is lifted (21.0, a click); a
                breath; the caller's words (21.5, on the line); the hang-up (24.5, a clunk); the dial tone from 24.6 on
  the rise      a long creak of iron as the new figure is raised (25.5); FOUR BOLTS, hammer on iron (26.0 26.6 27.2 27.8)
  Adam          rings once, at adam_ring_t (the last headlights finding the new figure): iron, struck by light
K5 is measured on this sound as it comes out of the final film."""
import numpy as np, math
import leitmotif as LM

SR = LM.SR


def build(sc, caller, adam_t, rng=None):
    rng = rng or np.random.default_rng(1989)
    n = int(30.0 * SR) + 4 * SR; S = np.zeros((n, 2), np.float32)

    def put(t, x, g=1.0, p=0.0):
        i = int(round(t * SR))
        if x.ndim == 1:
            a = (p + 1) * math.pi / 4; x = np.stack([x * math.cos(a), x * math.sin(a)], 1) * 1.414
        k = min(len(x), n - i); S[i:i + k] += g * x[:k]

    tt = np.arange(n) / SR
    air = LM.filt(rng.standard_normal(n).astype(np.float32), 'lowpass', 180, 4) * .05      # night air, low: no hiss (it would bury the onsets)
    put(0, air, 1.0, 0)
    for k, s in enumerate(sc['sweeps']):
        put(s - .35, LM.car_pass(1.6, np.random.default_rng(100 + k), tyre=.04), .32)
    for s in sc['sweeps'][1:3]:
        r = LM.radio(LM.recording('georgia_railroad', 30.0 + s * 2, 1.5), 600, 2600)
        u = np.linspace(0, 1, len(r)); r = r * np.sin(np.pi * u) ** 2
        put(s - .3, r, .16, -.6 + .8 * 0)
    # the truck
    a, st, lv, gone = 7.0, 8.0, 12.5, 14.0
    m = int((gone - a) * SR); u = np.arange(m) / SR + a
    f0 = np.where(u < st, 38 + 10 * (st - u), np.where(u < lv, 34, 34 + 18 * (u - lv)))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    amp = np.clip((u - a) / 1.0, 0, 1) * np.where(u < lv, 1, np.clip((gone - u) / 1.5, 0, 1)) * np.where((u > st) & (u < lv), .55, 1)
    eng = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * amp
    eng = LM.filt(eng.astype(np.float32), 'lowpass', 220, 4)
    pan = np.clip((u - a) / (gone - a), 0, 1)
    put(a, np.stack([eng * np.cos(pan * np.pi / 2), eng * np.sin(pan * np.pi / 2)], 1).astype(np.float32), .9)
    # the lift: iron scraping on the clay
    m = int(.5 * SR); sc_ = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [1800, 5000]) * np.sin(np.pi * np.arange(m) / m) ** 2
    put(8.5, sc_, .12, .1)
    # the slam
    put(12.0, LM.click(rng, .4, 1.6, 120, 6000, .02, thud=1.4), 1.0, -.05)
    # the telephone (somewhere: it is placed to the right, where the vignette is)
    for r0, r1 in sc['rings']:
        put(r0, LM.bell(r1 - r0), 1.0, .45)
    put(21.0, LM.click(rng, .12, 1.3, 600, 8000, .004, thud=.3), 1.0, .45)
    m = int(.4 * SR); br = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [400, 2500]) * np.sin(np.pi * np.arange(m) / m) ** 2
    put(21.1, br, .03, .45)
    put(21.5, caller, .8, .3)
    put(24.5, LM.click(rng, .3, 1.5, 150, 5000, .012, thud=1.0), 1.0, .45)
    dt = LM.dial_tone(30.0 - 24.6 + 3.0)
    dt = LM.filt(LM.filt(dt, 'highpass', 300, 4), 'lowpass', 3300, 4)
    dt[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))
    tail = np.arange(len(dt)) / SR; dt *= np.clip((30.0 - 24.6 + 2.6 - tail) / 1.2, 0, 1)
    put(24.6, dt, .14, .45)
    # the rise: a long creak (a smooth glide, no ticks)
    m = int(3.0 * SR); u = np.arange(m) / SR
    cr = np.sin(2 * np.pi * np.cumsum(60 + 25 * np.sin(u * 2.2)) / SR) * (.5 + .5 * np.sin(np.pi * u / 3.0)) * np.sin(np.pi * u / 3.0)
    cr = LM.filt(cr.astype(np.float32), 'lowpass', 250, 2)
    put(25.5, cr, .25, 0)
    for b in sc['bolts']:
        put(b, LM.click(rng, .25, 1.8, 300, 9000, .008, thud=1.2), 1.0, .05)
        put(b, LM.rivet_hit(rng, 1320.0), .9, .05)
    put(adam_t, LM.iron_ring(185.0, 4.0, .8), .85, -.55)
    return S
