"""SCION 06 · the oscillator bank and the stage. Motion mathematician's layer: no drawing, no sound.

Typed boundaries
  in : score/two-holes-score.json (read-only; SCION 48). Per frame f (t = f/24 s): each soul's phase (rad, mod 2pi), sway
       (= sin phase), out (0 in car .. 1 at station), visible; cars' x (0..1); saw_blade, hole1_open, hole2_open, line,
       hook_depth, stitcher_reach, stitches (0..1 or counts).
  out: pixel coordinates on a 960 x 540 stage (x right, y down), per frame, and the souls' phases on any time grid.
Time base: seconds from the first frame; frame f is t = f/24. Nothing here is random.

The stage is re-staged from score.stage (allowed: the invariants are relational). Kept: the hook stops above the
thirteenth; the square hole is above the round one.
"""
import os, sys, math, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import common as C

SC = C.score()
FR = SC['frames']
NF = len(FR)
F_OWN = SC['frequencies_hz']             # 0.50 + 0.03 i (twelve), 0.80 (the thirteenth)
F_VOICE = SC['voice_hz']                 # 0.50
STROKES, STITCHES, GAP = SC['strokes'], SC['stitches'], SC['missing_stroke']

# ---------------- the stage (pixels) ----------------
# Round 2 re-stage (critic round 1): the square hole's bottom (y 78) is above the round hole's top (y 90); the hook
# rides the voice's line out of the square hole and then drops on its own cable to stop directly above the thirteenth;
# the Superstructure stands on the ground as a citadel whose feed line goes up into the square hole.
W, H = C.W, C.H
ROAD_Y = 480                              # the Mechanical River: cars ride on it
HOLE1 = dict(cx=300, cy=140, rx=95, ry=50)           # the Saw's hole: round, top at y 90
HOLE2 = dict(cx=760, cy=42, half=36)                 # the Superstructure's hole: square, bottom at y 78
COL_X = 300                                          # the twelve hang in a column under the first hole
ROW_Y = [212 + 13 * (11 - i) for i in range(12)]     # fastest (shortest pendulum) nearest the hole
PIVOT = (HOLE1['cx'], HOLE1['cy'] + HOLE1['ry'])     # where the fan of threads meets the hole
ST13 = (610, 300)                                    # the thirteenth's station
AMP = 64.0                                           # sway amplitude, px (the same for all thirteen)
LIFT = 6.0                                           # pendulum arc: rises at the ends of the swing
LINE_TOP = (HOLE2['cx'], HOLE2['cy'] + HOLE2['half'])  # the voice leaves the square hole here
YOKE = (430, 175)                                    # the voice's line ends here and fans into strings to the twelve
BRANCH = (ST13[0], LINE_TOP[1] + (YOKE[1] - LINE_TOP[1]) * (LINE_TOP[0] - ST13[0]) / (LINE_TOP[0] - YOKE[0]))
HOOK_STOP = 258                                      # the hook's lowest point when it stops (soul 13's top is ~287)
HOOK_H = 40                                          # the hook's height (crown to tip)
SAW = dict(x=95, pivot=(95, 250), disc=24)
TOWER = dict(x=470, dial=(470, 268), r=28)
CITADEL = dict(x0=690, x1=830, spire=(760, 236))
STITCHER = dict(x=905, top=196)
DESCEND = [(25.5 + 0.09 * i, 25.5 + 0.09 * i + 1.5) for i in range(12)] + [(25.4, 26.9)]   # the score's own descents
RISE_FAST = 0.38                                     # the twelve reach the column this long after their stroke

def hill_y(x):
    x = np.asarray(x, float)
    return 412 - 44 * np.exp(-((x - 480) / 320) ** 2) - 6 * np.sin(x / 83.0) - 3 * np.sin(x / 31.0 + 1)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def car_x(f, i):
    return FR[f]['cars'][i] * W

def station(i):
    return (COL_X, ROW_Y[i]) if i < 12 else ST13

def soul_xy(f, i):
    """the soul's centre. Sway: the score's sin(phase) times AMP, its amplitude growing with the score's 'out' as it rises.
    Place: the twelve are drawn up to the column within RISE_FAST s of their stroke (so none is in flight during the empty
    beat at 9.2 s); the thirteenth climbs at the score's own slower pace. Released (score RELEASED, DESCENDING), each soul
    keeps its full swing at its own rate, drifts apart from the column toward the sky above its own car from 24.5 s,
    and drops into the car only in the last part of the score's own descent window."""
    s = FR[f]['souls'][i]; k = s['out']; t = FR[f]['t']
    cx, cy = car_x(f, i), ROAD_Y - 2
    sx, sy = station(i)
    down = s['state'] in ('DESCENDING', 'HOME', 'RELEASED')
    if i < 12 and not down:
        w = smooth(STROKES[i], STROKES[i] + RISE_FAST, t) if t >= STROKES[i] else 0.0
        a = k
        x = cx + (sx - cx) * w + AMP * a * s['sway']
        y = cy + (sy - cy) * w - LIFT * a * s['sway'] ** 2 - 46 * math.sin(math.pi * w)
    elif down:
        # released: each soul drifts apart from the column toward the sky above its own car, swinging at its own rate
        # with its full swing, and drops to the car only at the end of the score's descent
        d0, d1 = DESCEND[i]
        wx = smooth(STITCHES[-1] + .1, d1 - .15, t)
        wy = 1 - (1 - k) ** 3
        a = min(1.0, k / 0.12)
        x = sx + (cx - sx) * wx + AMP * a * s['sway']
        y = cy + (sy - cy) * wy - LIFT * a * s['sway'] ** 2
    else:
        w = k; a = k
        x = cx + (sx - cx) * w + AMP * a * s['sway']
        y = cy + (sy - cy) * w - LIFT * a * s['sway'] ** 2 - 46 * math.sin(math.pi * w) * .6
    return x, y

def lockness(t):
    """how far the voice holds the twelve: 0 free, 1 held (score: LOCK 15.0-16.0, released at the last stitch)"""
    return smooth(15.0, 16.0, t) * (1 - smooth(24.4, 24.7, t))

def ghost_x(t, i):
    """where soul i would be if it were swinging at its own rate (shown while it is held)"""
    return COL_X + AMP * math.sin(2 * math.pi * F_OWN[i] * (t - SC['together_t']))

# ---------------- phases on an audio-rate grid (for the sound) ----------------
def phases_on(tgrid):
    """unwrapped phase (rad) and instantaneous frequency (Hz) of every soul, interpolated from the score's per-frame phase,
    plus 'out' and 'visible' on the same grid. Shapes: (13, len(tgrid))."""
    tf = np.array([fr['t'] for fr in FR])
    P = np.array([[s['phase'] for s in fr['souls']] for fr in FR]).T       # 13 x NF, mod 2pi
    P = np.unwrap(P, axis=1)
    O = np.array([[s['out'] for s in fr['souls']] for fr in FR]).T
    V = np.array([[1.0 if s['visible'] else 0.0 for s in fr['souls']] for fr in FR]).T
    ph = np.stack([np.interp(tgrid, tf, P[i]) for i in range(13)])
    fi = np.stack([np.gradient(P[i], tf) / (2 * math.pi) for i in range(13)])
    fq = np.stack([np.interp(tgrid, tf, fi[i]) for i in range(13)])
    out = np.stack([np.interp(tgrid, tf, O[i]) for i in range(13)])
    vis = np.stack([np.interp(tgrid, tf, V[i]) for i in range(13)])
    return ph, fq, out, vis
