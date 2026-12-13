#!/usr/bin/env python3
"""Kingdom Prologue held scene: 'The Found Earthwork'. Made by SCION 48 (State Machines).

Told only in maps: a hill drawn as contour rings; a trail below; the trail widened four times into a road; each widening
cuts higher into the hill's foot, so the lowest rings are cut away; the crest (997) never moves; along the road traffic
begins and its flow doubles with each widening (the Mechanical River begins to run); a lot line is staked across the hill.
The law of the Prologue: the road takes the foot of the hill, never the top; what it leaves is a found earthwork.

Machines
- pen: CONTOURING (ring k drawn at 1.0 + 0.8k, k = 0..5, lowest first) -> CREST (5.8)
- road: TRAIL (6.5) -> WIDENED x4 (9.0, 13.0, 17.0, 21.0; each a blow); the road's top edge climbs each time
- traffic: NONE -> FLOWING (10.0); cars per second 0.5, 1, 2, 4 in the four widenings' eras
- lot line: DRAWN (25.0..26.0) -> STAKED (26.0)
Writes score/kingdom-p-score.json.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
RINGS = [round(1.0 + 0.8 * k, 3) for k in range(6)]; RING_D = 0.7; CREST = 5.8
TRAIL = 6.5; WIDEN = [9.0, 13.0, 17.0, 21.0]; ROAD_TOP = [0.865, 0.84, 0.82, 0.79, 0.745]
FLOW_START = 10.0; RATE = [0.5, 1.0, 2.0, 4.0]; SPEED = 0.25; CAR_LEN = 0.03
LOT = (25.0, 26.0)
STAGE = dict(centre=(0.5, 0.45), rx=[0.42 - 0.065 * k for k in range(6)], ry=[0.36 - 0.055 * k for k in range(6)],
             heights_ft=[976, 980, 984, 988, 992, 996], crest_ft=997, road_bottom=0.96, lot=[(0.15, 0.20), (0.85, 0.70)])

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def road_top(t):
    if t < TRAIL: return None
    k = sum(t >= w for w in WIDEN); return ROAD_TOP[k]

def era(t): return max(0, sum(t >= w for w in WIDEN) - 1)

def car_launches():
    """times cars enter at the left edge; the rate is that of the era at launch"""
    out, t = [], FLOW_START
    while t < DUR:
        out.append(round(t, 4)); t += 1.0 / RATE[era(t)]
    return out
LAUNCH = car_launches()

def frame(f):
    t = f / FPS; S = STAGE
    rings = [round(smooth(s, s + RING_D, t), 4) for s in RINGS]
    rt = road_top(t)
    cars = [round(-0.05 + SPEED * (t - l), 4) for l in LAUNCH if l <= t and -0.05 + SPEED * (t - l) < 1.05]
    lane_y = None if rt is None else (rt + S['road_bottom']) / 2
    return dict(f=f, t=round(t, 4), rings=rings, crest=t >= CREST, road_top=rt, widenings=sum(t >= w for w in WIDEN),
                cars=cars, lane_y=None if lane_y is None else round(lane_y, 4), lot=round(smooth(*LOT, t), 4), staked=t >= LOT[1])

def events():
    E = [dict(t=s, who='pen', what=f'ring_{k + 1}', ft=STAGE['heights_ft'][k]) for k, s in enumerate(RINGS)]
    E += [dict(t=CREST, who='pen', what='crest'), dict(t=TRAIL, who='road', what='trail')]
    E += [dict(t=w, who='road', what=f'widen_{k + 1}') for k, w in enumerate(WIDEN)]
    E += [dict(t=FLOW_START, who='traffic', what='river_begins'), dict(t=LOT[1], who='surveyor', what='staked')]
    return sorted(E, key=lambda e: e['t'])

def main():
    n = int(DUR * FPS)
    sc = dict(title='Kingdom Prologue · The Found Earthwork', fps=FPS, duration=DUR, frames_n=n, made_by='SCION 48 · State Machines',
              rings=RINGS, ring_d=RING_D, widen=WIDEN, road_top=ROAD_TOP, rate=RATE, flow_start=FLOW_START, launches=LAUNCH,
              speed=SPEED, lot=LOT, stage=STAGE, events=events(), frames=[frame(f) for f in range(n)])
    p = os.path.join(ROOT, 'score', 'kingdom-p-score.json'); json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events;', len(LAUNCH), 'cars')

if __name__ == '__main__': main()
