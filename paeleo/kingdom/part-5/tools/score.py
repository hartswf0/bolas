#!/usr/bin/env python3
"""Kingdom V held scene: 'The Blowout Preventer'. Made by SCION 48 (State Machines: Characters That Can Refuse).

Twelve stoves. Eleven burn what the line brings up from the well; their flames flare a breath after each stroke of the
pump. The seventh (index 6) is fed by hand and burns on its own time (it carries on Part IV: the thing handed on).
The preventer does exactly what it was built to do: five ram blows shut the line. Everything fed from the line goes out,
far end first. The hand-fed stove does not. The pressure comes up somewhere else: a black seep, away from the preventer.
The law of Part V: a fire fed from the line dies with the line; a fire fed by hand keeps.

Machines
- pump: STROKING (1.0 .. 14.0, one stroke a second) -> STOPPED (no stroke again)
- preventer: OPEN -> CLOSING (rams at 15.2, 15.8, 16.4, 17.0, 17.6; each closes the gap by a fifth) -> SHUT
- flow (in the line): FLOWING -> NONE at 17.6
- stove i (i != 6): LINE_FED (flame flares from stroke+0.2 to stroke+0.5) -> OUT at 18.0 + 0.3k, far end first
- stove 6: HAND_FED (own flicker, period 1.7 s; flares after each stick) -> never out
- feeder: drops a stick into stove 6 at 3.5, 8.5, 14.5, 20.3, 25.5 (the stick is in hand for 0.6 s before)
- seep: ABSENT -> RISING (22.0, grows) away from the preventer
Writes score/kingdom-v-score.json.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
N = 12; HAND = 6
PUMP = [float(k) for k in range(1, 15)]
RAMS = [15.2, 15.8, 16.4, 17.0, 17.6]
SILENT_GRID = [float(k) for k in range(18, 30)]
STICKS = [3.5, 8.5, 14.5, 20.3, 25.5]
FLARE = (0.2, 0.5); F_OWN = 1 / 1.7
ORDER = [i for i in range(N - 1, -1, -1) if i != HAND]          # far end first
OUT = {i: round(18.0 + 0.3 * k, 3) for k, i in enumerate(ORDER)}
SEEP = 22.0

STAGE = dict(
    ground_y=0.80, stoves=[(0.07 + 0.078 * i, 0.80) for i in range(N)], stove_w=0.05, stove_h=0.16,
    door=dict(dy=0.06, half=0.014, h=0.04), pump=dict(x=0.10, y=0.30, travel=0.05),
    preventer=dict(x=0.50, y0=0.30, y1=0.52, gap0=0.08, ram_w=0.05), line_y=0.58,
    seep=dict(x=0.88, y=0.92, r0=0.01, r1=0.08), feeder=(0.07 + 0.078 * HAND + 0.04, 0.80),
)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def pump_depth(t):
    d = 0.0
    for s in PUMP:
        if s - 0.35 <= t <= s + 0.3: d = max(d, smooth(s - 0.35, s, t) * (1 - smooth(s, s + 0.3, t)))
    return d

def gap(t):
    """1 open .. 0 shut; each ram blow closes a fifth, the blow lands at its time (motion over the 0.12 s before)"""
    return 1.0 - sum(smooth(r - 0.12, r, t) for r in RAMS) / len(RAMS)

def flame(i, t):
    """0 out, 0.5 low, 1 flared"""
    if i == HAND:
        base = 0.55 + 0.2 * (((t * F_OWN) % 1.0) < 0.4)
        flare = any(s + 0.3 <= t < s + 1.0 for s in STICKS)
        return 1.0 if flare else round(base, 3)
    if t >= OUT[i]: return 0.0
    if t >= RAMS[-1]: return 0.25 * (1 - smooth(RAMS[-1], OUT[i], t)) + 0.3     # guttering, until it goes out
    return 1.0 if any(s + FLARE[0] <= t < s + FLARE[1] for s in PUMP) else 0.5

def frame(f):
    t = f / FPS; S = STAGE
    stick = None
    for s in STICKS:
        if s - 0.6 <= t < s:
            u = smooth(s - 0.6, s, t); fx, fy = S['feeder']; sx, sy = S['stoves'][HAND]
            stick = dict(x=round(fx + (sx - fx) * u, 5), y=round(fy - 0.12 + (sy - S['door']['dy'] - (fy - 0.12)) * u, 5))
    seep = 0.0 if t < SEEP else S['seep']['r0'] + (S['seep']['r1'] - S['seep']['r0']) * smooth(SEEP, DUR, t)
    return dict(f=f, t=round(t, 4), pump=round(pump_depth(t), 4), gap=round(gap(t), 4), flow=t < RAMS[-1],
                flames=[round(flame(i, t), 3) for i in range(N)], stick=stick, seep=round(seep, 4),
                state='PUMPING' if t < PUMP[-1] + 0.3 else 'CLOSING' if t < RAMS[-1] else 'SHUT')

def events():
    E = [dict(t=s, who='pump', what=f'pump_{k + 1}') for k, s in enumerate(PUMP)]
    E += [dict(t=s, who='preventer', what=f'ram_{k + 1}') for k, s in enumerate(RAMS)]
    E += [dict(t=s, who='feeder', what=f'stick_{k + 1}') for k, s in enumerate(STICKS)]
    E += [dict(t=RAMS[-1], who='line', what='flow_stops')]
    E += [dict(t=OUT[i], who=f'stove {i}', what=f'out_{i}', stove=i) for i in ORDER]
    E += [dict(t=SEEP, who='ground', what='seep_appears')]
    return sorted(E, key=lambda e: e['t'])

def main():
    n = int(DUR * FPS)
    sc = dict(title='Kingdom V · The Blowout Preventer', fps=FPS, duration=DUR, frames_n=n,
              made_by='SCION 48 · State Machines — Characters That Can Refuse', pump=PUMP, rams=RAMS, sticks=STICKS,
              silent_grid=SILENT_GRID, flare=FLARE, hand=HAND, out=OUT, order=ORDER, f_own=F_OWN, seep=SEEP,
              stage=STAGE, events=events(), frames=[frame(f) for f in range(n)])
    p = os.path.join(ROOT, 'score', 'kingdom-v-score.json'); json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events')

if __name__ == '__main__': main()
