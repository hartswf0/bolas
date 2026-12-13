"""SCION 03 · Ernst. The improbable world's coordinates and the score's state mapped onto them.
Typed: every function takes the score frame (dict) and returns pixel positions on the 960x540 frame.
Re-staged from score.stage (the invariants are relational): the twelve hang in a staggered garland under a wider torn
hole so their cut-out figures do not overlap; the square hole is up and to the right, above the first; the line hangs
from it straight down to the thirteenth's station, so the hook stops above it."""
import numpy as np, math

W, H = 960, 540
ROAD_Y = 470                  # centre line of the Mechanical River (score road_y .87)
HORIZON = 300
HOLE1 = dict(cx=372, cy=112, rx=150, ry=82)          # the Saw's hole, torn
HOLE2 = dict(cx=676, cy=50, half=40)                 # the Superstructure's hole, cut square; above the first
LINE_X = HOLE2['cx']
STATION13 = (LINE_X, 342)                            # the thirteenth's place under the hook
HOOK_STOP_BOT = 296                                  # the hook's lowest point when it stops (above the thirteenth's head)
SAW = dict(x=96, base=346, top=136)
TOWER = dict(x=575, base=312, top=178)
STITCHER = dict(x=846, base=328, top=140)
SOUL_H = 50                                          # a soul's cut-out height (px)
SWAY_PX = 11.0                                       # sway amplitude (px), the score's sway in [-1, 1] times this


def stations():
    """the twelve hang in a garland under the hole: alternate souls in two tiers so neighbours never overlap"""
    out = []
    for i in range(12):
        x = 226 + i * 26.5
        sag = 16 * math.sin(math.pi * i / 11)
        y = 208 + sag + (0 if i % 2 == 0 else 54)
        out.append((x, y))
    return out


ST = stations()


def car_x(fr, i): return fr['cars'][i] * W


def soul_xy(fr, i):
    """position of soul i: from its car to its station by the score's 'out', plus its sway; None while in the car"""
    s = fr['souls'][i]
    if not s['visible']: return None
    cx = car_x(fr, i); car_top = ROAD_Y - 12
    sx, sy = (ST[i] if i < 12 else STATION13)
    o = s['out']
    x = cx + (sx - cx) * o + SWAY_PX * s['sway'] * o
    y = car_top + (sy - car_top) * o
    return x, y


def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
