#!/usr/bin/env python3
"""PAE-10 score, made by SCION 48 (State Machines: Characters That Can Refuse).

The scene is run once as a set of small machines with fixed timings, the way PAE-09's score is the game's own knight machine.
Every frame records what each machine is doing, so every swarm builds from the same facts and the measurement can check them.

Machines
- saw:      IDLE -> STRIKING (12 strokes) -> IDLE. There is no thirteenth stroke: its slot is kept, silent and empty.
- soul i:   IN_CAR -> RISING -> FREE -> LOCKED -> RELEASED -> DESCENDING -> HOME          (i = 0..11)
- soul 12:  IN_CAR ------------------------> RISING -> REFUSING -> DESCENDING -> HOME   (the thirteenth)
- hoist:    ABSENT -> LOWERING -> WAITING_FOR_ALL -> STALLED -> FALLEN
            guard on hoisting: every soul LOCKED. Soul 12 has no transition into LOCKED, so the guard can never pass.
- stitcher: IDLE -> REACHING -> STITCHING (5) -> DONE. Triggered by the hoist entering STALLED: an opening that cannot
            carry the soul that refuses it is the kind the Stitcher closes (Ashton: it sutures openings when an ideology
            turns toxic). The trigger is this run's proposal, not something Ashton states.

Phases: each free soul sways at its own frequency, chosen so that all twelve pass through the same phase at t = 11.0 and
are spread on either side. Locked souls take the voice's phase. Released souls return to their own frequencies.

Writes score/two-holes-score.json.
"""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
N = 13                       # cars and souls; index 12 is the thirteenth
F = [0.50 + 0.03 * i for i in range(12)] + [0.80]      # own sway frequencies, Hz
F_VOICE = 0.50               # the voice's frequency
T_TOGETHER = 11.0            # the one moment the free twelve pass through the same phase
STROKES = [round(2.0 + 0.6 * k, 3) for k in range(12)]  # 2.0 .. 8.6
MISSING_STROKE = round(2.0 + 0.6 * 12, 3)               # 9.2: the slot of the thirteenth stroke, kept empty
RISE = 1.2                   # seconds from car to station
HOLE2_OPEN = (13.5, 14.5); LINE_DOWN = (14.5, 15.0); LOCK = (15.0, 16.0)
HOOK_DOWN = (17.5, 20.0); THIRTEENTH_RISES = (18.0, 19.3)
REACH = (21.5, 22.0); STITCHES = [22.0, 22.6, 23.2, 23.8, 24.4]; LINE_FALLS = (24.4, 25.0)
DESCEND = [(25.5 + 0.09 * i, 25.5 + 0.09 * i + 1.5) for i in range(12)] + [(25.4, 26.9)]   # the last soul is home at 27.99
TRAFFIC_GO = 28.0

# Suggested stage (normalised 0..1, x right, y down). Swarms may re-stage; the invariants are relational, except that
# the hook must stop above the thirteenth soul and the second hole must be above the first.
STAGE = dict(
    road_y=0.87, hill=[0.08, 0.58, 0.92, 0.80],
    saw=dict(x=0.22, base=0.80, top=0.30), tower=dict(x=0.40, base=0.80, top=0.36), stitcher=dict(x=0.80, base=0.80, top=0.40),
    hole1=dict(cx=0.40, cy=0.20, rx=0.10, ry=0.06), hole2=dict(cx=0.52, cy=0.07, half=0.045),
    stations=[(0.30 + 0.20 * (i / 11), 0.34 + 0.05 * math.sin(math.pi * i / 11)) for i in range(12)],
    thirteenth_station=(0.52, 0.47), sway_amp=0.018,
)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi

def car_x(i, t):
    base = 0.06 + 0.068 * i
    v_crawl = 0.003
    if t < TRAFFIC_GO: return base + v_crawl * t
    d = t - TRAFFIC_GO
    return base + v_crawl * TRAFFIC_GO + v_crawl * d + 0.5 * 0.06 * d * d    # the river moves on

def soul_state(i, t):
    if i < 12:
        t0 = STROKES[i]
        if t < t0: return 'IN_CAR'
        if t < t0 + RISE: return 'RISING'
        if t < LOCK[0]: return 'FREE'
        if t < STITCHES[-1]: return 'LOCKED'
        a, b = DESCEND[i]
        if t < a: return 'RELEASED'
        if t < b: return 'DESCENDING'
        return 'HOME'
    a, b = THIRTEENTH_RISES
    if t < a: return 'IN_CAR'
    if t < b: return 'RISING'
    if t < DESCEND[12][0]: return 'REFUSING'
    if t < DESCEND[12][1]: return 'DESCENDING'
    return 'HOME'

def phase(i, t):
    if i == 12: return 2 * math.pi * F[12] * (t - THIRTEENTH_RISES[0]) + math.pi / 2
    free = 2 * math.pi * F[i] * (t - T_TOGETHER)
    psi = 2 * math.pi * F_VOICE * (t - T_TOGETHER)
    if t < LOCK[0]: return free
    if t < STITCHES[-1]:
        w = smooth(*LOCK, t); return psi + (1 - w) * wrap(free - psi)
    psi_r = 2 * math.pi * F_VOICE * (STITCHES[-1] - T_TOGETHER)
    return psi_r + 2 * math.pi * F[i] * (t - STITCHES[-1])

def frame(f):
    t = f / FPS; S = STAGE; souls = []
    for i in range(N):
        st = soul_state(i, t); cx = car_x(i, t); cy = S['road_y'] - 0.03
        sx, sy = S['stations'][i] if i < 12 else S['thirteenth_station']
        if i < 12: up = smooth(STROKES[i], STROKES[i] + RISE, t)
        else: up = smooth(*THIRTEENTH_RISES, t)
        down = smooth(*DESCEND[i], t)
        k = up * (1 - down)                               # 0 in the car, 1 at the station
        ph = phase(i, t); amp = S['sway_amp'] * k
        x = cx + (sx - cx) * k + amp * math.sin(ph); y = cy + (sy - cy) * k
        souls.append(dict(state=st, x=round(x, 5), y=round(y, 5), out=round(k, 4), phase=round(ph % (2 * math.pi), 4),
                          sway=round(math.sin(ph), 4), visible=st not in ('IN_CAR', 'HOME')))
    # saw: blade position 0 (down) .. 1 (up into the sky); a stroke is the blade reaching the top at the stroke time
    blade = 0.0
    for s in STROKES:
        if s - 0.3 <= t <= s + 0.25: blade = max(blade, smooth(s - 0.3, s, t) * (1 - smooth(s, s + 0.25, t)))
    h1 = smooth(1.9, 2.1, t) * (0.25 + 0.75 * min(1.0, sum(t >= s for s in STROKES) / 12))
    stitches = sum(t >= s for s in STITCHES)
    h2 = smooth(*HOLE2_OPEN, t) * (1 - stitches / 5)
    line = smooth(*LINE_DOWN, t) * (1 - smooth(*LINE_FALLS, t))
    hook = smooth(*HOOK_DOWN, t) if t < LINE_FALLS[0] else 1.0
    hook_present = HOOK_DOWN[0] <= t < LINE_FALLS[1]
    hoist = ('ABSENT' if t < HOOK_DOWN[0] else 'LOWERING' if t < 18.0 else 'WAITING_FOR_ALL' if t < HOOK_DOWN[1]
             else 'STALLED' if t < LINE_FALLS[0] else 'FALLEN')
    stitcher = 'IDLE' if t < REACH[0] else 'REACHING' if t < REACH[1] else 'STITCHING' if t < STITCHES[-1] else 'DONE'
    reach = smooth(*REACH, t) * (1 - smooth(25.0, 26.0, t))
    voice = LINE_DOWN[0] <= t < STITCHES[-1]
    return dict(f=f, t=round(t, 4), cars=[round(car_x(i, t), 5) for i in range(N)], souls=souls, saw_blade=round(blade, 4),
                hole1_open=round(h1, 4), hole2_open=round(h2, 4), line=round(line, 4), hook_depth=round(hook, 4),
                hook_present=hook_present, hoist=hoist, stitcher=stitcher, stitcher_reach=round(reach, 4), stitches=stitches,
                voice=voice, locked=sum(s['state'] == 'LOCKED' for s in souls))

def events():
    E = [dict(t=0.0, who='river', what='river_runs')]
    E += [dict(t=2.0, who='saw', what='hole1_opens')]
    E += [dict(t=s, who='saw', what=f'stroke_{k + 1}', soul=k) for k, s in enumerate(STROKES)]
    E += [dict(t=MISSING_STROKE, who='saw', what='no_thirteenth_stroke', silent=True)]
    E += [dict(t=T_TOGETHER, who='the twelve', what='together'),
          dict(t=HOLE2_OPEN[0], who='superstructure', what='hole2_opens'),
          dict(t=LINE_DOWN[0], who='superstructure', what='line_down', note='the voice begins'),
          dict(t=LOCK[1], who='the twelve', what='locked'),
          dict(t=HOOK_DOWN[0], who='hoist', what='hook_down'),
          dict(t=THIRTEENTH_RISES[0], who='the thirteenth', what='thirteenth_rises'),
          dict(t=HOOK_DOWN[1], who='hoist', what='hook_stops', note='guard: all thirteen LOCKED; it cannot pass'),
          dict(t=REACH[0], who='stitcher', what='stitcher_reaches')]
    E += [dict(t=s, who='stitcher', what=f'stitch_{k + 1}') for k, s in enumerate(STITCHES)]
    E += [dict(t=STITCHES[-1], who='superstructure', what='voice_stops'),
          dict(t=LINE_FALLS[1], who='hoist', what='line_gone'),
          dict(t=28.0, who='souls', what='all_home'),
          dict(t=TRAFFIC_GO, who='river', what='river_moves_on')]
    return sorted(E, key=lambda e: e['t'])

def main():
    n = int(DUR * FPS)
    sc = dict(title='PAE-10 · The two holes in the sky', fps=FPS, duration=DUR, frames_n=n, made_by='SCION 48 · State Machines — Characters That Can Refuse',
              frequencies_hz=F, voice_hz=F_VOICE, together_t=T_TOGETHER, strokes=STROKES, missing_stroke=MISSING_STROKE, stitches=STITCHES,
              stage=STAGE, events=events(), frames=[frame(f) for f in range(n)])
    os.makedirs(os.path.join(ROOT, 'score'), exist_ok=True)
    p = os.path.join(ROOT, 'score', 'two-holes-score.json')
    json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events')
    for e in sc['events']: print(f"{e['t']:6.2f}  {e['who']:16s} {e['what']}")

if __name__ == '__main__': main()
