#!/usr/bin/env python3
"""SCION 06 · John Whitney, Harmonic Motion Orchestra · PAE-10, The two holes in the sky.
Run: python3 build/render.py   (numpy, Pillow, scipy, ffmpeg). Deterministic: no random state except seeded noise in the sound.
Writes film.mp4, invariants.json, stills/, phase.png, sources.json, listen.json and repairs.json next to build/.
"""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import numpy as np
from PIL import Image, ImageDraw
from oscillators import *
import picture, sound

def phase_sheet(meter, path):
    """the phase visualiser: the spread D(t) of the twelve as measured on this film's own label masks, against the score's,
    and each soul's normalised sway as a raster (rows = souls, colour = sway). The unison is the one thin column of
    agreement at 11 s; the lock is the long band 16-24.4 s; the thirteenth (bottom row) keeps its own stripes."""
    R = [r for r in meter.rows if not r.get('skip')]
    t = np.array([r['t'] for r in R]); X = np.array([[(r['souls'][i] or {}).get('cx', np.nan) for i in range(13)] for r in R])
    Z, D = C.coherence(t, X)
    ts = np.array([fr['t'] for fr in FR]); XS = np.array([[s['x'] if s['visible'] else np.nan for s in fr['souls']] for fr in FR])
    _, DS = C.coherence(ts, XS)
    Wp, Hp = 1440, 520; im = Image.new('RGB', (Wp, Hp), (12, 14, 20)); d = ImageDraw.Draw(im)
    x0, x1 = 60, Wp - 20; X_ = lambda tt: x0 + (x1 - x0) * tt / 30.0
    for k in range(13):
        y = 20 + k * 16
        for j in range(len(t)):
            z = Z[j, k]
            if np.isnan(z): continue
            c = np.array(picture.HUE[k] if k < 12 else picture.AMBER) * (.5 + .5 * np.clip(z, -1, 1))
            d.rectangle([X_(t[j]), y, X_(t[j]) + 2, y + 13], tuple(int(v) for v in np.clip(c, 0, 255)))
    y0, y1 = 250, 500; Y_ = lambda v: y1 - (y1 - y0) * min(v, 1.4) / 1.4
    for v in (.15, .2, .3): d.line([(x0, Y_(v)), (x1, Y_(v))], (50, 55, 65))
    for s in range(0, 31, 1): d.line([(X_(s), y1), (X_(s), y1 + (6 if s % 5 == 0 else 3))], (120, 120, 130))
    for DD, tt, col in ((DS, ts, (110, 110, 120)), (D, t, (240, 200, 120))):
        pts = [(X_(a), Y_(b)) for a, b in zip(tt, DD) if not np.isnan(b)]
        for p, q in zip(pts, pts[1:]):
            if abs(p[0] - q[0]) < 8: d.line([p, q], col, 2)
    d.text((x0, y0 - 16), 'D(t): spread of the twelve sways (gold: this film, measured; grey: the score). Rows above: each soul\'s sway; bottom row the thirteenth.', fill=(200, 200, 210))
    im.save(path)

if __name__ == '__main__':
    os.makedirs(os.path.join(OUT, 'stills'), exist_ok=True)
    wav = os.path.join(OUT, '_sound.wav'); info = sound.build(wav); print('sound:', info)
    film_path = os.path.join(OUT, 'film.mp4')
    meter = C.Meter(SC); film = C.Film(film_path); R = picture.Renderer()
    for f in range(NF):
        rgb, lab = R.frame(f); film.put(rgb); meter.frame(f, lab)
        if f % 48 == 0: print('frame', f, flush=True)
    film.close(wav); os.remove(wav)
    rep = meter.report(C.sound_report(SC, film_path))
    json.dump(rep, open(os.path.join(OUT, 'invariants.json'), 'w'), indent=1)
    C.stills(film_path, os.path.join(OUT, 'stills'))
    phase_sheet(meter, os.path.join(OUT, 'phase.png'))
    json.dump([], open(os.path.join(OUT, 'sources.json'), 'w'))
    print({k: (v['ok'] if isinstance(v, dict) else v) for k, v in rep.items()})
    import subprocess; subprocess.run([sys.executable, os.path.join(HERE, 'listen.py')], check=True)   # listening by measurement
    subprocess.run([sys.executable, os.path.join(HERE, 'checks.py')], check=True)                     # critic round 1's repair conditions
