#!/usr/bin/env python3
"""Proof of the meter, not a film. Rasterises the score's suggested stage into label masks (no pictures) and a click track,
then runs the measurement on it and on four broken versions. The faithful one must pass everything; each broken one must
fail the invariant it breaks and only that one. Writes meter-check.json."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

S = 4; w, h = C.W // S, C.H // S
YY, XX = np.mgrid[0:h, 0:w] / np.array([[h]]), np.mgrid[0:h, 0:w][1] / w

def labels(fr, st, broken=None):
    L = np.zeros((h, w), np.uint8); X = np.mgrid[0:h, 0:w][1] / w; Y = np.mgrid[0:h, 0:w][0] / h
    rect = lambda x0, y0, x1, y1: (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)
    L[rect(st['saw']['x'] - .015, st['saw']['top'] + .05 * (1 - fr['saw_blade']), st['saw']['x'] + .015, st['saw']['base'])] = C.SAW
    L[rect(st['tower']['x'] - .02, st['tower']['top'], st['tower']['x'] + .02, st['tower']['base'])] = C.TOWER
    top = st['stitcher']['top'] - .2 * fr['stitcher_reach']
    L[rect(st['stitcher']['x'] - .015, top, st['stitcher']['x'] + .015, st['stitcher']['base'])] = C.STITCHER
    h1 = st['hole1']; o = fr['hole1_open']
    if o > 0: L[((X - h1['cx']) / (h1['rx'] * o)) ** 2 + ((Y - h1['cy']) / (h1['ry'] * o)) ** 2 <= 1] = C.HOLE1
    h2 = st['hole2']; o2 = fr['hole2_open']
    if broken == 'hole2_stays' and fr['t'] > 22: o2 = max(o2, .8)
    if o2 > 0: a = h2['half'] * np.sqrt(o2); L[rect(h2['cx'] - a, h2['cy'] - a, h2['cx'] + a, h2['cy'] + a)] = C.HOLE2
    hook_y = h2['cy'] + h2['half'] + .30 * fr['hook_depth']
    if fr['line'] > 0:
        y0 = h2['cy'] + h2['half']; y1 = hook_y if fr['hook_present'] else y0 + .30 * fr['line']
        L[rect(h2['cx'] - .002, h2['cy'] + h2['half'], h2['cx'] + .002, y1)] = C.LINE
    if fr['hook_present']: L[rect(h2['cx'] - .01, hook_y - .015, h2['cx'] + .01, hook_y)] = C.HOOK
    for i, cx in enumerate(fr['cars']):
        if -.05 < cx < 1.05: L[rect(cx - .025, st['road_y'] - .02, cx + .025, st['road_y'] + .02)] = C.CAR + i
    for i, s in enumerate(fr['souls']):
        if not s['visible']: continue
        x = s['x']
        if broken == 'never_lock' and i < 12 and 15 < fr['t'] < 24.4:
            x = s['x'] - st['sway_amp'] * s['out'] * s['sway'] + st['sway_amp'] * s['out'] * np.sin(2 * np.pi * (0.5 + .03 * i) * (fr['t'] - 11))
        if broken == 'thirteenth_locks' and i == 12:
            x = s['x'] - st['sway_amp'] * s['out'] * s['sway'] + st['sway_amp'] * s['out'] * fr['souls'][0]['sway']
        L[((X - x) / .012) ** 2 + ((Y - s['y']) / .02) ** 2 <= 1] = C.SOUL + i
    return L

def clicks(sc, broken=None):
    rng = np.random.default_rng(1); b = C.tl(sc['duration']) + 0.002 * rng.standard_normal(int(sc['duration'] * C.SR)).astype(np.float32)
    for t in sc['strokes'] + sc['stitches']: C.add(b, t, C.noise(.08, rng, r=.03))
    if broken == 'thirteenth_stroke': C.add(b, sc['missing_stroke'], C.noise(.08, rng, r=.03))
    return b

def run(sc, broken=None):
    m = C.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], broken))
    p = os.path.join(C.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, clicks(sc, broken))
    r = m.report(C.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = C.score(); out = {}
    for b in [None, 'never_lock', 'thirteenth_locks', 'hole2_stays', 'thirteenth_stroke']:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=r['all_ok'], **{i: r[i]['ok'] for i in ('I1', 'I2', 'I3', 'I4', 'I5')})
        fails = [e['what'] + f"({e['dt']})" for e in r['I1']['events'] if not e['ok']]
        print(f"{k:18s}", out[k], 'I1 fails:', fails[:6])
        if b is None:
            print('   I2', {x: round(v, 3) for x, v in r['I2'].items() if isinstance(v, float)}, 'ref', {x: round(v, 3) for x, v in r['I2']['reference'].items()})
            print('   I4', r['I4']); print('   I5 gap', r['I5']['no_thirteenth_stroke'])
    json.dump(out, open(os.path.join(C.ROOT, 'meter-check.json'), 'w'), indent=1)
