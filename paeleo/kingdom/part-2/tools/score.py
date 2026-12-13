#!/usr/bin/env python3
"""Kingdom II held scene: 'The Line'. Made by SCION 48 (State Machines: Characters That Can Refuse).

A hand draws a line in soapstone; the torch follows it exactly; the piece drops free; an eye is pierced; the hand goes.
Then the line moves on its own, away from its drawing, in silence: the birth of the Eelman, the first figure that does
not do exactly what it was made to do. The Meteorite Vulture arrives and takes its pole: the double act meets.
The law of Part II: a line cut free does not have to follow its drawing.

Machines
- soapstone (the hand): DRAWING (0.5..4.0, along the path) -> IDLE
- torch (the hand):     OFF -> CUTTING (5.0..15.0, at waypoint k at 5.0 + 1.25k) -> OFF -> PIERCE (16.0) -> OFF
- hand:                 PRESENT (0.3..16.5) -> GONE
- the piece:            IN_PLATE -> FREE (15.5, clang) -> STILL -> MOVING (18.0, by itself, silent) -> AT_THE_POLE (24.0)
- vulture:              ABSENT -> DESCENDING (23.0) -> ON_THE_POLE (24.5)
Writes score/kingdom-ii-score.json.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
# the drawn path, normalised: head (profile, hat) at the left, body to the barbed tail at the right
PATH = [(0.30, 0.52), (0.33, 0.47), (0.36, 0.50), (0.40, 0.56), (0.46, 0.57), (0.52, 0.60), (0.57, 0.58), (0.61, 0.62), (0.64, 0.58)]
DRAW = (0.5, 4.0); CUT = (5.0, 15.0); WAY_T = [round(5.0 + 1.25 * k, 3) for k in range(len(PATH))]
FREE = 15.5; PIERCE = 16.0; HAND_GONE = 16.5; MOVE = 18.0; AT_POLE = 24.0
VULT = (23.0, 24.5)
STAGE = dict(plate=[0.26, 0.42, 0.68, 0.70], bench=[0.20, 0.70, 0.74, 0.74], pole=dict(x=0.86, top=0.30, base=0.92),
             hand_rest=(0.18, 0.40), vulture_from=(1.05, -0.05), eel_len=0.34)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def along(u):
    """point at fraction u (0..1) of the path by waypoint index"""
    u = min(max(u, 0.0), 1.0) * (len(PATH) - 1); k = min(int(u), len(PATH) - 2); f = u - k
    (x0, y0), (x1, y1) = PATH[k], PATH[k + 1]; return (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)

def torch_u(t):
    if t < WAY_T[0] or t > WAY_T[-1]: return None
    k = min(int((t - WAY_T[0]) / 1.25), len(PATH) - 2); return (k + (t - WAY_T[k]) / 1.25) / (len(PATH) - 1)

# the freed eel: its offset from where it was cut (the whole piece moves rigidly, then turns)
POLE_FOOT = (STAGE['pole']['x'] - 0.10, STAGE['pole']['base'] - 0.03)
def eel_offset(t):
    if t < MOVE: return (0.0, 0.0)
    c0 = (sum(p[0] for p in PATH) / len(PATH), sum(p[1] for p in PATH) / len(PATH))
    u = smooth(MOVE, AT_POLE, t)
    # first lift and slide right along the plate, then down over the bench edge, then to the pole's foot
    mid = (STAGE['plate'][2] + 0.04, 0.66)
    lift = -0.02 * smooth(MOVE, MOVE + 0.3, t)                  # first it lifts its head, at once
    if u < 0.5: x, y = c0[0] + (mid[0] - c0[0]) * (u / 0.5), c0[1] + (mid[1] - c0[1]) * (u / 0.5) - 0.03 * math.sin(math.pi * u / 0.5) + lift
    else: v = (u - 0.5) / 0.5; x, y = mid[0] + (POLE_FOOT[0] - mid[0]) * v, mid[1] + (POLE_FOOT[1] - mid[1]) * v + lift
    return (x - c0[0], y - c0[1])

def frame(f):
    t = f / FPS; S = STAGE
    drawn = min(1.0, max(0.0, (t - DRAW[0]) / (DRAW[1] - DRAW[0])))      # a steady hand
    tu = torch_u(t)
    kerf = 0.0 if t < CUT[0] else 1.0 if t >= CUT[1] else tu      # fraction of waypoints passed (index), see arc_fractions
    tip = along(tu) if tu is not None else (along(0.12) if PIERCE - 0.15 <= t < PIERCE + 0.1 else None)
    hand = None
    if 0.3 <= t < HAND_GONE:
        if t < DRAW[1]: hand = along(drawn)
        elif tip is not None: hand = tip
        else: hand = S['hand_rest'] if t < CUT[0] or t > PIERCE + 0.1 else along(0.12)
        if t > PIERCE + 0.1: hand = (hand[0] - 0.4 * smooth(PIERCE + 0.1, HAND_GONE, t), hand[1] - 0.2 * smooth(PIERCE + 0.1, HAND_GONE, t))
    ox, oy = eel_offset(t)
    vu = smooth(*VULT, t)
    vul = None if t < VULT[0] else (S['vulture_from'][0] + (S['pole']['x'] - S['vulture_from'][0]) * vu,
                                    S['vulture_from'][1] + (S['pole']['top'] - 0.03 - S['vulture_from'][1]) * vu)
    return dict(f=f, t=round(t, 4), drawn=round(drawn, 4), kerf=round(kerf, 4), torch=None if tip is None else [round(tip[0], 5), round(tip[1], 5)],
                hand=None if hand is None else [round(hand[0], 5), round(hand[1], 5)], free=t >= FREE, eye=t >= PIERCE,
                eel_offset=[round(ox, 5), round(oy, 5)], vulture=None if vul is None else [round(vul[0], 5), round(vul[1], 5)],
                state='DRAWING' if t < DRAW[1] else 'CUTTING' if t < CUT[1] else 'FREE' if t < MOVE else 'MOVING' if t < AT_POLE else 'AT_THE_POLE')

def off_plate_t():
    c0 = (sum(p[0] for p in PATH) / len(PATH), sum(p[1] for p in PATH) / len(PATH)); P = STAGE['plate']
    for f in range(int(MOVE * FPS), int(DUR * FPS)):
        ox, oy = eel_offset(f / FPS); x, y = c0[0] + ox, c0[1] + oy
        if not (P[0] <= x <= P[2] and P[1] <= y <= P[3]): return round(f / FPS, 4)

def events():
    OFF_PLATE = off_plate_t()
    E = [dict(t=DRAW[1], who='hand', what='drawn'), dict(t=CUT[0], who='torch', what='torch_on')]
    E += [dict(t=s, who='torch', what=f'torch_at_{k}', waypoint=k) for k, s in enumerate(WAY_T)]
    E += [dict(t=CUT[1], who='torch', what='torch_off'), dict(t=FREE, who='the piece', what='drops_free'),
          dict(t=PIERCE, who='torch', what='eye_pierced'), dict(t=HAND_GONE, who='hand', what='hand_gone'),
          dict(t=MOVE, who='the line', what='first_move', silent=True), dict(t=OFF_PLATE, who='the line', what='off_plate'),
          dict(t=VULT[1], who='vulture', what='vulture_lands')]
    return sorted(E, key=lambda e: e['t'])

def arc_fractions():
    d = [0.0]
    for (x0, y0), (x1, y1) in zip(PATH, PATH[1:]): d.append(d[-1] + math.hypot((x1 - x0) * 16 / 9, y1 - y0))
    return [round(v / d[-1], 4) for v in d]

def main():
    n = int(DUR * FPS)
    sc = dict(title='Kingdom II · The Line', fps=FPS, duration=DUR, frames_n=n, made_by='SCION 48 · State Machines — Characters That Can Refuse',
              path=PATH, waypoint_t=WAY_T, waypoint_arc=arc_fractions(), cut=CUT, free=FREE, pierce=PIERCE, move=MOVE, vulture=VULT, stage=STAGE,
              events=events(), frames=[frame(f) for f in range(n)])
    p = os.path.join(ROOT, 'score', 'kingdom-ii-score.json'); json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events')

if __name__ == '__main__': main()
