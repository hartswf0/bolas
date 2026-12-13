#!/usr/bin/env python3
"""SCION 47 · Sound-to-Action. Rebuilds everything: python3 build/render.py
1. sound_score.py  -> sound-score.json   (the sound first: events, times, kinds, the action each causes)
2. sound.py        -> build/out/mix.wav  (the mix of those events)
3. picture.py      -> frames, each with its label mask handed to the Meter
4. mux, invariants.json, stills/, gesture-map.json
"""
import os, sys, json, math, time
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); sys.path.insert(0, HERE)
import common as C
import sound_score
ss = sound_score.build()
import sound
mix = sound.render(ss); os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
WAV = os.path.join(HERE, 'out', 'mix.wav'); C.write_wav(WAV, mix)
import picture as P

sc = C.score(); meter = C.Meter(sc)
FILM = os.path.join(OUT, 'film.mp4'); film = C.Film(FILM)
grng = np.random.default_rng(1922)
gm = []
t0 = time.time()
for f in range(720):
    t = f / 24
    cv = P.frame(t)
    film.put(P.compose(cv, grng))
    meter.frame(f, np.asarray(cv.lab))
    if f % 6 == 0:   # the gesture map: what each soul's body is doing, sampled at 4 Hz
        row = dict(t=round(t, 3), souls=[])
        for i in range(13):
            if not P.visible(i, t): row['souls'].append(None); continue
            x, y, k, ph = P.soul_pos(i, t)
            row['souls'].append(dict(x=round(x, 1), y=round(y, 1), out=round(k, 3), phase=round(ph % (2 * math.pi), 3), viseme=P.viseme(i, t),
                                     hand=round(P.hand(i, t, ph), 2), blink=P.blink(i, t), gaze=[round(v, 2) for v in P.gaze(i, t, x, y)]))
        row['saw_angle'] = round(P.saw_angle(t), 1); row['hook_depth'] = P.hook_depth(t); row['hole2'] = [round(v, 3) for v in P.hole2_open(t)]
        gm.append(row)
    if f % 120 == 0: print(f, f'{time.time() - t0:.0f}s', flush=True)
film.close(WAV)
json.dump(dict(note='sampled at 4 Hz from picture.py state; each value is caused by an event in sound-score.json', rows=gm), open(os.path.join(OUT, 'gesture-map.json'), 'w'), separators=(',', ':'))
rep = meter.report(C.sound_report(sc, FILM))
json.dump(rep, open(os.path.join(OUT, 'invariants.json'), 'w'), indent=1, default=float)
C.stills(FILM, os.path.join(OUT, 'stills'))
print('all_ok', rep['all_ok'], {k: rep[k]['ok'] for k in ('I1', 'I2', 'I3', 'I4', 'I5')})
print('I1 fails', [(e['what'], e['found_at'], e['dt']) for e in rep['I1']['events'] if not e['ok']])
print('I2', {k: round(v, 3) for k, v in rep['I2'].items() if isinstance(v, float)})
print('I3', rep['I3']); print('I4', rep['I4']); print('I5 gap', rep['I5']['no_thirteenth_stroke'])
