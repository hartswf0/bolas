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
W, H = C.W, C.H
ROAD_Y = 480                              # the Mechanical River: cars ride on it
CAR_W, CAR_H = 44, 16
HOLE1 = dict(cx=330, cy=112, rx=100, ry=58)          # the Saw's hole: round
HOLE2 = dict(cx=680, cy=56, half=42)                 # the Superstructure's hole: square, higher (cy 56 < 112)
COL_X = 330                                          # the twelve hang in a column under the first hole
ROW_Y = [206 + 12 * (11 - i) for i in range(12)]     # fastest (shortest pendulum) nearest the hole
PIVOT = (HOLE1['cx'], HOLE1['cy'] + HOLE1['ry'])     # where the fan of threads meets the hole
ST13 = (680, 302)                                    # the thirteenth's station, under the line
AMP = 64.0                                           # sway amplitude, px (the same for all thirteen)
LIFT = 6.0                                           # pendulum arc: rises at the ends of the swing
YOKE = (680, 150)                                    # where the voice's line ends before the hook comes down
HOOK_STOP = 266                                      # the hook's lowest point when it stops (soul 13's top is ~290)
SAW = dict(x=120, apex=232, blade=150)
TOWER = dict(x=560, dial=(560, 266), r=20)
STITCHER = dict(x=840, top=240)

def hill_y(x):
    x = np.asarray(x, float)
    return 400 - 52 * np.exp(-((x - 480) / 300) ** 2) - 7 * np.sin(x / 83.0) - 4 * np.sin(x / 31.0 + 1)

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def car_x(f, i):
    return FR[f]['cars'][i] * W

def station(i):
    return (COL_X, ROW_Y[i]) if i < 12 else ST13

def soul_xy(f, i):
    """the soul's centre: from its car to its station by the score's 'out', plus its sway (the score's sin phase)."""
    s = FR[f]['souls'][i]; k = s['out']
    cx, cy = car_x(f, i), ROAD_Y - 2
    sx, sy = station(i)
    x = cx + (sx - cx) * k + AMP * k * s['sway']
    y = cy + (sy - cy) * k - LIFT * k * s['sway'] ** 2 - 46 * math.sin(math.pi * k) * (1 if i < 12 else .6)
    return x, y

def lockness(t):
    """how far the voice holds the twelve: 0 free, 1 held (score: LOCK 15.0-16.0, released at the last stitch)"""
    return smooth(15.0, 16.0, t) * (1 - smooth(24.4, 25.0, t))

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
