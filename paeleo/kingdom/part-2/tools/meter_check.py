#!/usr/bin/env python3
"""Proof of the Kingdom II meter, not a film: the score's suggested stage as label masks and a sound track, measured
faithful and broken. Writes meter-check.json."""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter as M
import importlib.util as _iu
_sp = _iu.spec_from_file_location('k2score', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score.py')); SC = _iu.module_from_spec(_sp); _sp.loader.exec_module(SC)
C = M.C
S = 4; w, h = 960 // S, 540 // S
X = np.mgrid[0:h, 0:w][1] / w; Y = np.mgrid[0:h, 0:w][0] / h
rect = lambda x0, y0, x1, y1: (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)
def disc(x, y, r): return ((X - x) * 16 / 9) ** 2 + (Y - y) ** 2 <= r * r
def poly_mask(pts, upto, r=.006):
    m = np.zeros((h, w), bool)
    for u in np.linspace(0, upto, max(2, int(200 * upto))): x, y = SC.along(u); m |= disc(x, y, r)
    return m

FULL = None
def labels(fr, st, broken=None):
    global FULL
    if FULL is None: FULL = poly_mask(SC.PATH, 1.0)
    L = np.zeros((h, w), np.uint8); t = fr['t']
    L[rect(*st['plate'])] = M.PLATE
    p = st['pole']; L[rect(p['x'] - .008, p['top'], p['x'] + .008, p['base'])] = M.POLE
    if not fr['free']:
        if fr['drawn'] > 0: L[poly_mask(SC.PATH, fr['drawn']) ] = M.DRAWN
        if fr['kerf'] > 0: L[poly_mask(SC.PATH, fr['kerf'])] = M.KERF
    else:
        ox, oy = fr['eel_offset']
        if broken == 'follows_its_drawing' and t >= 18: ox, oy = 0.0, 0.0
        if broken == 'carried_off' and t >= 18: ox, oy = SC.eel_offset(t)
        m = np.zeros((h, w), bool)
        for u in np.linspace(0, 1, 120): x, y = SC.along(u); m |= disc(x + ox, y + oy, .012)
        L[m] = M.EEL
        if fr['eye']: x, y = SC.along(0.12); L[disc(x + ox, y + oy, .01)] = M.EYE
        if broken == 'follows_its_drawing' and t >= 18:      # it moves, but only along its own drawing
            L[L == M.EEL] = 0; L[L == M.EYE] = 0; u = min(1, (t - 18) / 6)
            m = np.zeros((h, w), bool)
            for v in np.linspace(0, 1, 60): x, y = SC.along(min(1, v * .5 + u * .5)); m |= disc(x, y, .012)
            L[m] = M.EEL
    if fr['torch'] is not None:
        x, y = fr['torch']
        if broken == 'torch_strays': y += .05 * math.sin(t * 3)
        L[disc(x, y, .008)] = M.FLAME
    hand = fr['hand']
    if broken == 'carried_off' and 18 <= t <= 24: hand = [SC.along(0.5)[0] + fr['eel_offset'][0], SC.along(0.5)[1] + fr['eel_offset'][1] - .04]
    if hand is not None and -.05 < hand[0] < 1.05: L[disc(hand[0], hand[1] - .03, .02)] = M.HAND
    if fr['vulture'] is not None: L[disc(*fr['vulture'], .03)] = M.VULTURE
    return L

def track(sc, broken=None):
    rng = np.random.default_rng(1); b = C.tl(sc['duration']) + 0.002 * rng.standard_normal(int(sc['duration'] * C.SR)).astype(np.float32)
    a, z = sc['cut']; n = int((z - a) * C.SR); C.add(b, a, 0.05 * rng.standard_normal(n).astype(np.float32))      # the hiss
    for name in ('drops_free', 'eye_pierced', 'vulture_lands'): C.add(b, M.ev(sc, name), C.noise(.1, rng, r=.04))
    if broken == 'noisy_thought':
        for tt in (18.0, 19.5, 21.0, 22.5): C.add(b, tt, C.noise(.08, rng, r=.03))
    return b

def run(sc, broken=None):
    m = M.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], broken))
    p = os.path.join(M.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, track(sc, broken))
    r = m.report(M.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = M.score(); out = {}
    for b in [None, 'torch_strays', 'follows_its_drawing', 'carried_off', 'noisy_thought']:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=bool(r['all_ok']), **{i: bool(r[i]['ok']) for i in ('K1', 'K2', 'K3', 'K4', 'K5')})
        fails = [e['what'] + f"({e.get('dt')})" for e in r['K1']['events'] if not e['ok']]
        print(f"{k:20s}", out[k], 'K1 fails:', fails[:6])
        if b is None:
            for kk in ('K2', 'K3', 'K4'): print('  ', kk, {x: v for x, v in r[kk].items() if x != 'ok'})
            print('   K5', {x: v for x, v in r['K5'].items() if x not in ('ok', 'onsets')}, [o['ratio_to_local_median'] for o in r['K5']['onsets']])
    json.dump(out, open(os.path.join(M.ROOT, 'meter-check.json'), 'w'), indent=1)
