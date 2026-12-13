#!/usr/bin/env python3
"""Kingdom I held scene: 'Adam'. Made by SCION 48 (State Machines: Characters That Can Refuse).

Six life-sized iron figures face the road; every passing car's headlights sweep them left to right, and each is seen.
One (index 3) is stolen. A telephone rings; a voice says it knows where he is; the line goes dead. In the gap a figure
twice the height is raised and bolted down: from now on everything is built too big to carry away.
Adam (index 0) never moves: he wants to be seen and refuses to be carried away.
The law of Part I: what can be carried away will be; build it bigger than the hands that would take it.

Machines
- sweep k: a beam crosses the row left to right from 0.5 + 1.5k over 0.9 s (k = 0..19); figure i is lit while the beam is on it
- truck: ABSENT -> ARRIVING (7.0) -> STOPPED (8.0) -> LEAVING (12.5) -> GONE (14.0)
- figure 3: STANDING -> LIFTED (8.5) -> CARRIED -> IN_THE_TRUCK (11.8; door slams 12.0)
- telephone (off screen): RING (16.0, 19.0; 1.5 s each) -> ANSWERED (21.0) -> VOICE (21.5..24.0) -> HUNG_UP (24.5) -> DIAL_TONE
- the new figure: ABSENT -> RISING (25.5..28.5, to 2.2x a figure's height) ; BOLTED (26.0, 26.6, 27.2, 27.8)
Writes score/kingdom-i-score.json.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
FPS, DUR = 24, 30.0
N = 6; TAKEN = 3
SWEEPS = [round(0.5 + 1.5 * k, 3) for k in range(20)]; SWEEP_D = 0.9
TRUCK = dict(arrive=7.0, stop=8.0, leave=12.5, gone=14.0)
LIFT = 8.5; INTO = 11.8; SLAM = 12.0
RINGS = [(16.0, 17.5), (19.0, 20.5)]; ANSWER = 21.0; VOICE = (21.5, 24.0); HANGUP = 24.5
RISE = (25.5, 28.5); BOLTS = [26.0, 26.6, 27.2, 27.8]; NEW_SCALE = 2.2
STAGE = dict(ground_y=0.72, road_y=0.88, xs=[0.18 + 0.12 * i for i in range(N)], heights=[0.30, 0.22, 0.24, 0.20, 0.23, 0.21],
             fig_w=0.035, beam_half=0.04, beam=[0.35, 0.80], truck=dict(x=0.50, w=0.22, h=0.10, from_x=-0.25, to_x=1.12))

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def beam_x(t):
    for s in SWEEPS:
        if s <= t < s + SWEEP_D: return (t - s) / SWEEP_D * 1.1 - 0.05
    return None

def frame(f):
    t = f / FPS; S = STAGE; bx = beam_x(t)
    figs = []
    for i in range(N):
        x, y, hgt = S['xs'][i], S['ground_y'], S['heights'][i]
        st = 'STANDING'
        if i == TAKEN:
            tx = S['truck']['x'] - 0.04; ty = S['road_y'] - 0.02
            if t >= INTO: figs.append(dict(state='IN_THE_TRUCK', visible=False)); continue
            if t >= LIFT:
                u = smooth(LIFT, INTO - 0.3, t); st = 'CARRIED'
                x = x + (tx - x) * u; y = y - 0.03 * smooth(LIFT, LIFT + 0.4, t) + (ty - y) * u
        lit = bx is not None and abs(bx - x) < S['beam_half']
        figs.append(dict(state=st, visible=True, x=round(x, 5), y=round(y, 5), h=hgt, lit=lit))
    T = S['truck']
    if t < TRUCK['arrive'] or t >= TRUCK['gone']: truck = None
    elif t < TRUCK['stop']: truck = T['from_x'] + (T['x'] - T['from_x']) * smooth(TRUCK['arrive'], TRUCK['stop'], t)
    elif t < TRUCK['leave']: truck = T['x']
    else: truck = T['x'] + (T['to_x'] - T['x']) * smooth(TRUCK['leave'], TRUCK['gone'], t) ** 1.5
    new = 0.0 if t < RISE[0] else smooth(*RISE, t)
    new_lit = new > 0.3 and bx is not None and abs(bx - S['xs'][TAKEN]) < S['beam_half']
    thieves = LIFT - 0.5 <= t < SLAM
    phone = ('RING' if any(a <= t < b for a, b in RINGS) else 'ANSWERED' if ANSWER <= t < VOICE[0] else 'VOICE' if VOICE[0] <= t < VOICE[1]
             else 'DIAL_TONE' if t >= HANGUP else 'IDLE')
    return dict(f=f, t=round(t, 4), beam=None if bx is None else round(bx, 4), figures=figs,
                truck=None if truck is None else round(truck, 5), thieves=thieves, new=round(new, 4), new_lit=new_lit,
                bolts=sum(t >= b for b in BOLTS), phone=phone)

def events():
    E = [dict(t=s, who='a car', what=f'sweep_{k + 1}') for k, s in enumerate(SWEEPS)]
    E += [dict(t=TRUCK['stop'], who='truck', what='truck_stops'), dict(t=LIFT, who='thieves', what='lifted'),
          dict(t=INTO, who='thieves', what='into_the_truck'), dict(t=SLAM, who='truck', what='slam'),
          dict(t=TRUCK['gone'], who='truck', what='truck_gone'), dict(t=RINGS[0][0], who='telephone', what='ring_1'),
          dict(t=RINGS[1][0], who='telephone', what='ring_2'), dict(t=ANSWER, who='telephone', what='answered'),
          dict(t=HANGUP, who='telephone', what='hung_up'), dict(t=RISE[0], who='the new figure', what='rises')]
    E += [dict(t=b, who='the new figure', what=f'bolt_{k + 1}') for k, b in enumerate(BOLTS)]
    return sorted(E, key=lambda e: e['t'])

def main():
    n = int(DUR * FPS)
    sc = dict(title='Kingdom I · Adam', fps=FPS, duration=DUR, frames_n=n, made_by='SCION 48 · State Machines — Characters That Can Refuse',
              sweeps=SWEEPS, sweep_d=SWEEP_D, taken=TAKEN, rings=RINGS, voice=VOICE, bolts=BOLTS, new_scale=NEW_SCALE,
              stage=STAGE, events=events(), frames=[frame(f) for f in range(n)])
    p = os.path.join(ROOT, 'score', 'kingdom-i-score.json'); json.dump(sc, open(p, 'w'), separators=(',', ':'))
    print('wrote', p, n, 'frames;', len(sc['events']), 'events')

if __name__ == '__main__': main()
