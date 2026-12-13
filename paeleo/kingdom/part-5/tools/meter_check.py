#!/usr/bin/env python3
"""Proof of the Kingdom V meter, not a film: the score's suggested stage as label masks and a click track, measured
faithful and broken. Writes meter-check.json."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter as M
C = M.C
S = 4; w, h = 960 // S, 540 // S
X = np.mgrid[0:h, 0:w][1] / w; Y = np.mgrid[0:h, 0:w][0] / h
rect = lambda x0, y0, x1, y1: (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)

def labels(fr, st, sc, broken=None):
    L = np.zeros((h, w), np.uint8); t = fr['t']; H = sc['hand']
    p = st['preventer']; L[rect(p['x'] - .06, p['y0'], p['x'] + .06, p['y1'])] = M.PREVENTER
    gap = p['gap0'] * (fr['gap'] if broken != 'never_shuts' else max(fr['gap'], .6)); ym = (p['y0'] + p['y1']) / 2
    L[rect(p['x'] - gap / 2 - p['ram_w'], ym - .03, p['x'] - gap / 2, ym + .03)] = M.RAM_L
    L[rect(p['x'] + gap / 2, ym - .03, p['x'] + gap / 2 + p['ram_w'], ym + .03)] = M.RAM_R
    flow = fr['flow'] or broken == 'never_shuts'
    if flow: L[rect(.05, st['line_y'] - .006, .95, st['line_y'] + .006)] = M.FLOW
    pu = st['pump']; py = pu['y'] + pu['travel'] * fr['pump']
    L[rect(pu['x'] - .03, py - .03, pu['x'] + .03, py)] = M.PUMP
    for i, (sx, sy) in enumerate(st['stoves']):
        L[rect(sx - st['stove_w'] / 2, sy - st['stove_h'], sx + st['stove_w'] / 2, sy)] = M.STOVE + i
        a = fr['flames'][i]
        if broken == 'hand_goes_out' and i == H and t >= 18.5: a = 0
        if broken == 'hand_on_the_line' and i == H: a = fr['flames'][0] if t < 17.6 else .5
        if broken == 'all_stay_lit' and i != H and t >= 17.6: a = .5
        if a > 0:
            d = st['door']; L[rect(sx - d['half'], sy - d['dy'] - d['h'] * a, sx + d['half'], sy - d['dy'])] = M.FIRE + i
    fx, fy = st['feeder']; L[rect(fx - .01, fy - .1, fx + .01, fy)] = M.FEEDER
    if fr['stick']: L[rect(fr['stick']['x'] - .006, fr['stick']['y'] - .006, fr['stick']['x'] + .006, fr['stick']['y'] + .006)] = M.STICK
    if fr['seep'] > 0:
        se = st['seep']; cx = se['x'] if broken != 'seep_at_preventer' else p['x']; cy = se['y'] if broken != 'seep_at_preventer' else ym
        L[((X - cx) / fr['seep']) ** 2 + ((Y - cy) / (fr['seep'] * 16 / 9)) ** 2 <= 1] = M.SEEP
    return L

def clicks(sc, broken=None):
    rng = np.random.default_rng(1); b = C.tl(sc['duration']) + 0.002 * rng.standard_normal(int(sc['duration'] * C.SR)).astype(np.float32)
    for t in sc['pump'] + sc['rams'] + sc['sticks']: C.add(b, t, C.noise(.08, rng, r=.03))
    if broken == 'never_shuts':
        for t in sc['silent_grid']: C.add(b, t, C.noise(.08, rng, r=.03))
    return b

def run(sc, broken=None):
    m = M.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], sc, broken))
    p = os.path.join(M.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, clicks(sc, broken))
    r = m.report(M.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = M.score(); out = {}
    for b in [None, 'never_shuts', 'hand_goes_out', 'hand_on_the_line', 'all_stay_lit', 'seep_at_preventer']:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=bool(r['all_ok']), **{i: bool(r[i]['ok']) for i in ('K1', 'K2', 'K3', 'K4', 'K5')})
        fails = [e['what'] + f"({e.get('dt')})" for e in r['K1']['events'] if not e['ok']]
        print(f"{k:18s}", out[k], 'K1 fails:', fails[:6])
        if b is None:
            for kk in ('K2', 'K3', 'K4'): print('  ', kk, {x: v for x, v in r[kk].items() if x != 'ok'})
            print('   K5 grid max', max(g['peak_vs_median_stroke'] for g in r['K5']['pump_never_again']))
    json.dump(out, open(os.path.join(M.ROOT, 'meter-check.json'), 'w'), indent=1)
