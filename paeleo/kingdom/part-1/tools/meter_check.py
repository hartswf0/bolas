#!/usr/bin/env python3
"""Proof of the Kingdom I meter, not a film: the score's suggested stage as label masks and a sound track, measured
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
    L = np.zeros((h, w), np.uint8); t = fr['t']; T3 = sc['taken']
    if fr['beam'] is not None:
        bx = fr['beam']; L[rect(bx - st['beam_half'], st['beam'][0], bx + st['beam_half'], st['beam'][1])] = M.BEAM
    for i, fg in enumerate(fr['figures']):
        if not fg['visible']:
            if broken == 'nobody_took_it' and i == T3: fg = dict(x=st['xs'][i], y=st['ground_y'], h=st['heights'][i], lit=fr['beam'] is not None and abs(fr['beam'] - st['xs'][i]) < st['beam_half'], visible=True)
            else: continue
        x, y = fg['x'], fg['y']
        if broken == 'adam_moves' and i == 0: x += .02 * np.sin(t)
        m = rect(x - st['fig_w'] / 2, y - fg['h'], x + st['fig_w'] / 2, y); L[m] = M.FIG + i
        lit = fg['lit'] if broken != 'right_to_left' else (fr['beam'] is not None and abs((1 - fr['beam']) - x) < st['beam_half'])
        if lit: L[m & (Y < y - fg['h'] * .5)] = M.LIT + i
    if fr['truck'] is not None:
        T = st['truck']; L[rect(fr['truck'] - T['w'] / 2, st['road_y'] - T['h'], fr['truck'] + T['w'] / 2, st['road_y'])] = M.TRUCK
    if fr['thieves']: L[rect(st['xs'][T3] - .06, st['ground_y'] - .18, st['xs'][T3] - .03, st['ground_y'])] = M.THIEVES
    sc_new = 1.0 if broken != 'same_size' else .45
    if fr['new'] > 0:
        x = st['xs'][T3]; hh = st['heights'][T3] * sc['new_scale'] * fr['new'] * sc_new
        if hh > .005: L[rect(x - st['fig_w'] * .7, st['ground_y'] - hh, x + st['fig_w'] * .7, st['ground_y'])] = M.NEW
    return L

def track(sc, broken=None):
    rng = np.random.default_rng(1); n = int(sc['duration'] * C.SR); b = C.tl(sc['duration']) + 0.002 * rng.standard_normal(n).astype(np.float32)
    tt = np.arange(n) / C.SR
    for a, z in sc['rings']:
        m = (tt >= a) & (tt < z); b[m] += 0.05 * (np.sin(2 * np.pi * 440 * tt[m]) + np.sin(2 * np.pi * 480 * tt[m]))
    if broken != 'no_dial_tone':
        m = tt >= M.ev(sc, 'hung_up') + .1; b[m] += 0.04 * (np.sin(2 * np.pi * 350 * tt[m]) + np.sin(2 * np.pi * 440 * tt[m]))
    for name in ['slam', 'answered', 'hung_up'] + [f'bolt_{k + 1}' for k in range(len(sc['bolts']))]: C.add(b, M.ev(sc, name), C.noise(.08, rng, r=.03), .6)
    return b

def run(sc, broken=None):
    m = M.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], sc, broken))
    p = os.path.join(M.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, track(sc, broken))
    r = m.report(M.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = M.score(); out = {}
    for b in [None, 'right_to_left', 'adam_moves', 'nobody_took_it', 'same_size', 'no_dial_tone']:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=bool(r['all_ok']), **{i: bool(r[i]['ok']) for i in ('K1', 'K2', 'K3', 'K4', 'K5')})
        fails = [e['what'] + f"({e.get('dt')})" for e in r['K1']['events'] if not e['ok']]
        print(f"{k:16s}", out[k], 'K1 fails:', fails[:6])
        if b is None:
            for kk in ('K2', 'K3', 'K4'): print('  ', kk, {x: v for x, v in r[kk].items() if x != 'ok'})
            print('   K5', {x: v for x, v in r['K5'].items() if x not in ('ok', 'onsets')}, [o['ratio_to_local_median'] for o in r['K5']['onsets']])
    json.dump(out, open(os.path.join(M.ROOT, 'meter-check.json'), 'w'), indent=1)
