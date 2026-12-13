#!/usr/bin/env python3
"""Proof of the Kingdom Prologue meter, not a film: the score's suggested stage as label masks and a sound track, measured
faithful and broken. Writes meter-check.json."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter as M
C = M.C
S = 4; w, h = 960 // S, 540 // S
X = np.mgrid[0:h, 0:w][1] / w; Y = np.mgrid[0:h, 0:w][0] / h
rect = lambda x0, y0, x1, y1: (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)
BROKEN = ['top_gets_cut', 'road_never_widens', 'flow_never_rises', 'cars_run_backwards', 'crest_moves', 'no_blows']

def cars_for(sc, t, broken):
    if broken == 'flow_never_rises': L = list(np.arange(sc['flow_start'], sc['duration'], 1.0))
    else: L = sc['launches']
    xs = [-.05 + sc['speed'] * (t - l) for l in L if l <= t and -.05 + sc['speed'] * (t - l) < 1.05]
    return [1 - x for x in xs] if broken == 'cars_run_backwards' else xs

def labels(fr, st, sc, broken=None):
    L = np.zeros((h, w), np.uint8); t = fr['t']; cx, cy = st['centre']
    ang = (np.arctan2(Y - cy, X - cx) + np.pi) / (2 * np.pi)
    for k, p in enumerate(fr['rings']):
        if p <= 0: continue
        r = np.hypot((X - cx) / st['rx'][k], (Y - cy) / st['ry'][k])
        L[(np.abs(r - 1) < 1.0 / (st['ry'][k] * h)) & (ang <= p)] = M.RING + k
    rt = fr['road_top']
    if rt is not None:
        if broken == 'road_never_widens': rt = sc['road_top'][0]
        if broken == 'top_gets_cut' and fr['widenings'] == 4: rt = .66
        L[rect(0, rt, 1, st['road_bottom'])] = M.ROAD
        ly = (rt + st['road_bottom']) / 2
        for x in cars_for(sc, t, broken):
            a, b = (x - .03, x) if broken != 'cars_run_backwards' else (x, x + .03)
            L[rect(a, ly - .012, b, ly + .012)] = M.CARS
    if fr['crest']:
        dx = .002 * (t - 5.8) if broken == 'crest_moves' else 0
        L[np.hypot(X - cx - dx, (Y - cy) * h / w) < .012] = M.CREST
    if fr['lot'] > 0:
        (x0, y0), (x1, y1) = st['lot']; xe = x0 + (x1 - x0) * fr['lot']
        yl = y0 + (X - x0) * (y1 - y0) / (x1 - x0)
        L[(X >= x0) & (X <= xe) & (np.abs(Y - yl) < .6 / h)] = M.LOT
    return L

def track(sc, broken=None):
    from scipy.signal import butter, sosfilt
    rng = np.random.default_rng(1); D = sc['duration']; n = int(D * C.SR); b = C.tl(D) + 0.002 * rng.standard_normal(n).astype(np.float32)
    car = sosfilt(butter(2, [70, 250], 'bandpass', fs=C.SR, output='sos'), rng.standard_normal(int(6 * C.SR))).astype(np.float32) * .02
    L = list(np.arange(sc['flow_start'], D, 1.0)) if broken == 'flow_never_rises' else sc['launches']
    for l in L:
        i = int(l * C.SR); seg = np.roll(car, int(rng.integers(len(car))))[:int(4.4 * C.SR)]; j = min(n, i + len(seg)); b[i:j] += seg[:j - i]
    if broken != 'no_blows':
        for name in [f'widen_{k + 1}' for k in range(len(sc['widen']))] + ['staked']: C.add(b, M.ev(sc, name), C.noise(.08, rng, r=.03), .6)
    return b

def run(sc, broken=None):
    m = M.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], sc, broken))
    p = os.path.join(M.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, track(sc, broken))
    r = m.report(M.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = M.score(); out = {}
    for b in [None] + BROKEN:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=bool(r['all_ok']), **{i: bool(r[i]['ok']) for i in ('K1', 'K2', 'K3', 'K4', 'K5')})
        fails = [e['what'] + f"({e.get('dt')})" for e in r['K1']['events'] if not e['ok']]
        print(f"{k:18s}", out[k], 'K1 fails:', fails[:6])
        if b is None or True:
            for kk in ('K2', 'K3', 'K4'): print('  ', kk, {x: v for x, v in r[kk].items() if x != 'ok'})
            print('   K5', {x: v for x, v in r['K5'].items() if x not in ('ok', 'onsets')}, [o['ratio_to_local_median'] for o in r['K5']['onsets']])
    json.dump(out, open(os.path.join(M.ROOT, 'meter-check.json'), 'w'), indent=1)
