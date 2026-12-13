#!/usr/bin/env python3
"""Kingdom IV held scene: 'The idea with no serial number'. Made by SCION 48 (State Machines: Characters That Can Refuse).

The facility's guard: an idea is stamped only if it carries a manufacturer's serial number. Number 13's idea has none, so
the guard cannot pass, the press halts short, and the whole broadcast stops (state of emergency). The idea cannot be
transmitted, only handed on: given to one car, it lights that car's lamp on its own rhythm, which the broadcast never
recaptures. The law of Part IV: a belief with no serial number cannot be broadcast, only handed on.

Machines
- press (the Super Dogmatizer): STAMPING (a blow each whole second 1..11) -> HALTED (12.0, stops short of the idea, silent)
                                 -> HALTED (emergency) -> STAMPING (21..29)
- broadcast: each blow sends a pulse; every captured lamp is lit from blow+0.4 to blow+0.7 s
- lamp i (i = 0..11, in car i): CAPTURED -> DARK (emergency) -> CAPTURED, except lamp 7, which after the hand-off is OWN:
  lit for 0.35 s every 1/F_OWN s, never on the broadcast's grid
- Number 13: ROAD (7 steps, a limp, on the seven covers of the Sewer Brick Road) -> GATE -> INSIDE -> HOLDING_UP ->
  INSPECTED -> TAKING_BACK -> OUT -> HANDING_ON -> LEAVING -> GONE
- idea: ABSENT -> HELD (9.5) -> UNDER_PRESS (10.5) -> HELD (17.0) -> GIVEN (20.5: into car 7) -> ABSENT
- hoser: SPRAYING while the broadcast runs, STOPPED in the emergency; its spray never enters the Superstructure
- alarm: lit at 2 Hz from 12.5 to 20.0
Writes score/kingdom-iv-score.json.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
N = 12; GIVEN_TO = 7
STAMPS = [float(k) for k in range(1, 12)] + [float(k) for k in range(21, 30)]
NO_STAMP = 12.0                                  # the press comes down on the idea and stops short: silent
SILENT_GRID = [float(k) for k in range(13, 21)]  # the broadcast is stopped: no blows
STEPS = [1.5, 2.7, 3.4, 4.6, 5.3, 6.5, 7.2]      # a limp: long, short, long, short ...
LAMP_ON, LAMP_OFF = 0.4, 0.7
F_OWN = 0.62; OWN_ON = 0.35; HANDOFF = 20.5
PORTAL_OPEN = (8.0, 8.5); ENTER = 9.0; HOLD_UP = 9.5; PLACE = (10.0, 10.5); PRESS_HALT = 12.0
ALARM = (12.5, 20.0); TAKE_BACK = 17.0; EXIT = 18.0; PORTAL_SHUT = (18.5, 19.0); RESUME = 21.0; GONE = 26.0
SPRAY_ON = [(0.5, 12.0), (21.0, 30.0)]

STAGE = dict(
    road_y=0.88, ground_y=0.72,
    covers=[(0.10 + 0.065 * k, 0.74 - 0.012 * k) for k in range(7)], cover_r=0.022,
    superstructure=[0.56, 0.18, 0.90, 0.70], portal=dict(x=0.62, y0=0.56, y1=0.70, half=0.025),
    terminus=dict(x=0.80, top=0.03, base=0.20), press=dict(x=0.72, up=0.36, down=0.50, half=0.03),
    anvil=(0.72, 0.555), hoser=dict(x=0.47, y=0.33), spray=[0.24, 0.38, 0.52, 0.78],
    alarm=(0.86, 0.24), n13_h=0.09,
)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def lerp(p, q, u): return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)
def car_x(i, t): return 0.04 + 0.08 * i + 0.0015 * t

def n13(t):
    S = STAGE; C = S['covers']; gate = (S['portal']['x'], S['portal']['y1']); inside = (0.68, 0.70)
    road = (car_x(GIVEN_TO, HANDOFF) - 0.035, S['road_y'] - 0.01)
    start = (C[0][0] - 0.07, C[0][1])
    if t < STEPS[0]: return 'ROAD', lerp(start, C[0], smooth(0.2, STEPS[0], t))
    for k in range(len(STEPS) - 1):
        if t < STEPS[k + 1]: return 'ROAD', lerp(C[k], C[k + 1], smooth(STEPS[k] + 0.1, STEPS[k + 1], t))
    if t < ENTER: return 'GATE', lerp(C[-1], gate, smooth(STEPS[-1] + 0.1, 8.8, t))
    if t < HOLD_UP: return 'INSIDE', lerp(gate, inside, smooth(ENTER, HOLD_UP, t))
    if t < PLACE[1]: return 'HOLDING_UP', inside
    if t < TAKE_BACK: return 'INSPECTED', inside
    if t < EXIT: return 'TAKING_BACK', lerp(inside, gate, smooth(TAKE_BACK, EXIT, t))
    if t < 20.0: return 'OUT', lerp(gate, road, smooth(EXIT, 20.0, t))
    if t < 21.0: return 'HANDING_ON', road
    if t < GONE: return 'LEAVING', lerp(road, (1.06, S['road_y'] - 0.01), smooth(21.2, GONE, t))
    return 'GONE', (1.2, S['road_y'])

def press_depth(t):
    """0 up .. 1 down on the anvil. Each blow reaches the bottom at the whole second."""
    d = 0.0
    for s in STAMPS:
        if s - 0.3 <= t <= s + 0.25: d = max(d, smooth(s - 0.3, s, t) * (1 - smooth(s, s + 0.25, t)))
    if PRESS_HALT - 0.3 <= t < RESUME - 0.5:     # comes down on the idea and stops short; stays there
        d = max(d, 0.72 * smooth(PRESS_HALT - 0.3, PRESS_HALT, t) * (1 - smooth(TAKE_BACK - 0.6, TAKE_BACK - 0.1, t)))
    return d

def lamps(t):
    cap = any(s + LAMP_ON <= t < s + LAMP_OFF for s in STAMPS)
    out = []
    for i in range(N):
        if i == GIVEN_TO and t >= HANDOFF: out.append(((t - HANDOFF) * F_OWN) % 1.0 < OWN_ON * F_OWN)
        else: out.append(cap)
    return out

def frame(f):
    t = f / FPS; S = STAGE
    st, (x, y) = n13(t)
    if t < HOLD_UP: idea = None
    elif t < PLACE[0]: idea = ('HELD', x + 0.012, y - S['n13_h'] - 0.02)
    elif t < PLACE[1]: idea = ('HELD', *lerp((x + 0.012, y - S['n13_h'] - 0.02), S['anvil'], smooth(*PLACE, t)))
    elif t < TAKE_BACK: idea = ('UNDER_PRESS', *S['anvil'])
    elif t < 20.0: idea = ('HELD', x + 0.012, y - S['n13_h'] * 0.6)
    elif t < HANDOFF: idea = ('GIVEN', *lerp((x + 0.012, y - S['n13_h'] * 0.6), (car_x(GIVEN_TO, t), S['road_y'] - 0.035), smooth(20.0, HANDOFF - 0.1, t)))
    else: idea = None
    spray = any(a <= t < b for a, b in SPRAY_ON)
    portal = smooth(*PORTAL_OPEN, t) * (1 - smooth(*PORTAL_SHUT, t))
    alarm = ALARM[0] <= t < ALARM[1] and ((t - ALARM[0]) * 2.0) % 1.0 < 0.5
    blows = sum(t >= s for s in STAMPS)
    return dict(f=f, t=round(t, 4), cars=[round(car_x(i, t), 5) for i in range(N)], lamps=lamps(t),
                n13=dict(state=st, x=round(x, 5), y=round(y, 5), visible=st != 'GONE'),
                idea=None if idea is None else dict(state=idea[0], x=round(idea[1], 5), y=round(idea[2], 5)),
                press=round(press_depth(t), 4), blows=blows, spray=spray, portal_open=round(portal, 4), alarm=alarm,
                broadcast='STAMPING' if (t < PRESS_HALT - 0.3 or t >= RESUME - 0.3) else 'HALTED')

def events():
    E = [dict(t=s, who='press', what=f'stamp_{k + 1}') for k, s in enumerate(STAMPS)]
    E += [dict(t=s, who='number 13', what=f'step_{k + 1}', cover=k) for k, s in enumerate(STEPS)]
    E += [dict(t=PORTAL_OPEN[0], who='gate', what='gate_opens'), dict(t=ENTER, who='number 13', what='enters'),
          dict(t=HOLD_UP, who='number 13', what='idea_shown'), dict(t=NO_STAMP, who='press', what='no_stamp', silent=True),
          dict(t=PRESS_HALT + LAMP_ON, who='lamps', what='lamps_dark'), dict(t=ALARM[0], who='alarm', what='alarm_on'),
          dict(t=TAKE_BACK, who='number 13', what='takes_back'), dict(t=EXIT, who='number 13', what='exits'),
          dict(t=ALARM[1], who='alarm', what='alarm_off'), dict(t=HANDOFF, who='number 13', what='handed_on', car=GIVEN_TO),
          dict(t=RESUME + LAMP_ON, who='lamps', what='eleven_relight'), dict(t=GONE, who='number 13', what='gone')]
    return sorted(E, key=lambda e: e['t'])

def main():
    n = int(DUR * FPS)
    sc = dict(title='Kingdom IV · The idea with no serial number', fps=FPS, duration=DUR, frames_n=n,
              made_by='SCION 48 · State Machines — Characters That Can Refuse', stamps=STAMPS, no_stamp=NO_STAMP,
              silent_grid=SILENT_GRID, steps=STEPS, lamp_window=[LAMP_ON, LAMP_OFF], given_to=GIVEN_TO, f_own=F_OWN,
              stage=STAGE, events=events(), frames=[frame(f) for f in range(n)])
    p = os.path.join(ROOT, 'score', 'kingdom-iv-score.json'); json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events')

if __name__ == '__main__': main()
