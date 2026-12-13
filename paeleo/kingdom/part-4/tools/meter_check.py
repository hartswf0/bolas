#!/usr/bin/env python3
"""Proof of the Kingdom IV meter, not a film. Rasterises the score's suggested stage into label masks and a click track,
runs the measurement on it and on broken versions. The faithful one must pass everything; each broken one must fail the
invariant it breaks. Writes meter-check.json."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meter as M
C = M.C
S = 4; w, h = 960 // S, 540 // S
X = np.mgrid[0:h, 0:w][1] / w; Y = np.mgrid[0:h, 0:w][0] / h
rect = lambda x0, y0, x1, y1: (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)

def labels(fr, st, broken=None):
    L = np.zeros((h, w), np.uint8); t = fr['t']
    s = st['superstructure']; L[rect(*s)] = M.SUPER
    T = st['terminus']; L[rect(T['x'] - .01, T['top'], T['x'] + .01, T['base'])] = M.TERMINUS
    g = st['portal']
    if fr['portal_open'] > .05: L[rect(g['x'] - g['half'] * fr['portal_open'], g['y0'], g['x'] + g['half'] * fr['portal_open'], g['y1'])] = M.GATE
    P = st['press']; py = P['up'] + (P['down'] - P['up']) * fr['press']
    pressed = broken == 'stamped' and 11.7 <= t <= 16.8
    if pressed: py = st['anvil'][1] + .01
    L[rect(P['x'] - P['half'], py - .04, P['x'] + P['half'], py)] = M.PRESS
    L[rect(st['hoser']['x'] - .02, st['hoser']['y'] - .02, st['hoser']['x'] + .02, st['hoser']['y'] + .02)] = M.HOSER
    spray = fr['spray'] or (broken == 'hose_never_stops')
    if spray:
        a = st['spray']; r = a[2] + (.25 if broken == 'spray_inside' else 0); L[rect(a[0], a[1], r, a[3])] = M.SPRAY
    for k, (cx, cy) in enumerate(st['covers']): L[rect(cx - st['cover_r'], cy - .01, cx + st['cover_r'], cy + .01)] = M.COVER + k
    for i, cx in enumerate(fr['cars']):
        if -.05 < cx < 1.05:
            L[rect(cx - .03, st['road_y'] - .025, cx + .03, st['road_y'] + .02)] = M.CAR + i
            lit = fr['lamps'][i]
            if broken == 'captured_again' and i == fr.get('_g7', 7) and t >= 21: lit = fr['lamps'][0]
            if broken == 'lamps_stay_on' and 12.4 <= t < 20.4: lit = ((t % 1.0) >= .4 and (t % 1.0) < .7)
            if lit: L[rect(cx - .008, st['road_y'] - .045, cx + .008, st['road_y'] - .03)] = M.LAMP + i
    if fr['alarm']: L[rect(st['alarm'][0] - .01, st['alarm'][1] - .01, st['alarm'][0] + .01, st['alarm'][1] + .01)] = M.ALARM
    n = fr['n13']
    if n['visible']: L[rect(n['x'] - .012, n['y'] - st['n13_h'], n['x'] + .012, n['y'])] = M.N13
    if fr['idea']:
        i = fr['idea']; L[rect(i['x'] - .006, i['y'] - .006, i['x'] + .006, i['y'] + .006)] = M.IDEA
    if pressed: L[rect(P['x'] - P['half'], py - .04, P['x'] + P['half'], py)] = M.PRESS     # it lands on the idea and covers it
    return L

def clicks(sc, broken=None):
    rng = np.random.default_rng(1); b = C.tl(sc['duration']) + 0.002 * rng.standard_normal(int(sc['duration'] * C.SR)).astype(np.float32)
    for t in sc['stamps'] + sc['steps']: C.add(b, t, C.noise(.08, rng, r=.03))
    if broken == 'stamped': C.add(b, sc['no_stamp'], C.noise(.08, rng, r=.03))
    if broken == 'press_keeps_going':
        for t in sc['silent_grid']: C.add(b, t, C.noise(.08, rng, r=.03))
    return b

def run(sc, broken=None):
    m = M.Meter(sc)
    for fr in sc['frames']: m.frame(fr['f'], labels(fr, sc['stage'], broken))
    p = os.path.join(M.ROOT, 'score', f'_check_{broken or "ok"}.wav'); C.write_wav(p, clicks(sc, broken))
    r = m.report(M.sound_report(sc, p)); os.remove(p); return r

if __name__ == '__main__':
    sc = M.score(); out = {}
    for b in [None, 'captured_again', 'lamps_stay_on', 'stamped', 'spray_inside', 'hose_never_stops', 'press_keeps_going']:
        r = run(sc, b); k = b or 'faithful'
        out[k] = dict(all_ok=bool(r['all_ok']), **{i: bool(r[i]['ok']) for i in ('K1', 'K2', 'K3', 'K4', 'K5')})
        fails = [e['what'] + f"({e.get('dt')})" for e in r['K1']['events'] if not e['ok']]
        print(f"{k:18s}", out[k], 'K1 fails:', fails[:6])
        if b is None:
            print('   K2', {x: v for x, v in r['K2'].items() if x != 'ok'}); print('   K3', r['K3']); print('   K4', r['K4'])
            print('   K5 gap', r['K5']['no_stamp'], 'grid max', max(g['peak_vs_median_stamp'] for g in r['K5']['stopped_grid']))
    json.dump(out, open(os.path.join(M.ROOT, 'meter-check.json'), 'w'), indent=1)
