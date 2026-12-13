"""Kingdom III · Ernst. The geography of the held scene (PAE-10) on the 960x540 frame, and the score's state mapped onto
it. Re-staged from score.stage (the invariants are relational), with the critic's round-1 repairs:
  - the square hole stands clearly ABOVE the torn hole (its bottom edge, y=72, above the torn hole's top, y=88);
  - the three machines stand together in one field, as Ashton's do, the derrick among the souls;
  - the twelve hang at irregular heights and spacing, sway 26 px; the rising souls pass through the derrick's tank
    (the Control Tower gathers);
  - (pilot round 1) once released they drift apart, each away from the others, and come down to their own cars on a
    path of their own that bows outward, never back through the tower (the release is a dispersal, not a gathering);
  - Number 13 has its own place under the line, turned on its side, swimming away from the hook."""
import math

W, H = 960, 540
ROAD_Y = 474                  # the line the cars stand on
RIVER_TOP = 446               # the seam between the hill plate and the river plate (a torn edge, emphasised)
HOLE1 = dict(cx=365, cy=150, rx=165, ry=62)          # the Saw's hole, torn
HOLE2 = dict(cx=640, cy=40, half=32)                 # the square; bottom edge 72 < 88, the torn hole's top
LINE_X = HOLE2['cx']
STATION13 = (LINE_X, 338)                            # Number 13's place under the line (centre of its body)
HOOK_STOP_BOT = 302                                  # the hook's lowest point when it stops (above Number 13)
SAW = dict(x=142, base=340, len=186)                 # the Sky Saw's pole: pivot on the hill, length at rest
TOWER = dict(x=566, base=344, h=176)                 # the derrick's foot and height; the tank above it
TANK = (TOWER['x'], TOWER['base'] - TOWER['h'] + 4)  # the tank's foot on the derrick's crown
GATHER = (TOWER['x'], TOWER['base'] - TOWER['h'] - 22)   # the point the rising souls are drawn through
STITCHER = dict(x=800, base=346)
SWAY_PX = 26.0
SWAY13_PX = 30.0
HOOK_Y = [222, 268, 238, 284, 226, 258, 290, 232, 274, 244, 286, 230]
HOOK_X = [196, 226, 255, 288, 316, 343, 377, 405, 433, 466, 493, 523]


def stations():
    return list(zip(HOOK_X, HOOK_Y))


ST = stations()


def car_x(fr, i): return fr['cars'][i] * W


def bez(p0, p1, p2, u):
    return ((1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1])


def soul_xy(fr, i):
    """the hook point of soul i (its eye at the top), or Number 13's centre; None while it is in its car.
    The twelve rise along a curve drawn through the derrick's tank: the Control Tower gathers them."""
    s = fr['souls'][i]
    if not s['visible']: return None
    cx = car_x(fr, i); start = (cx, ROAD_Y - 22)
    o = s['out']
    if i < 12:
        if s['state'] in ('RELEASED', 'DESCENDING'):
            end = drift(fr['t'], i)
            if s['state'] == 'RELEASED': return end[0] + SWAY_PX * s['sway'], end[1]
            # down to its own car on its own path, bowing outward, away from the others and the tower
            out_x = end[0] + (end[0] - MID_X) * .55
            ctrl = ((out_x + start[0]) / 2 + (end[0] - MID_X) * .35, min(end[1], start[1]) - 40)
            x, y = bez(start, ctrl, end, o)
            return x + SWAY_PX * s['sway'] * o, y
        end = ST[i]; ctrl = (2 * GATHER[0] - (start[0] + end[0]) / 2, 2 * GATHER[1] - (start[1] + end[1]) / 2)
        x, y = bez(start, ctrl, end, o)                                  # passes through the tank at o = 0.5
        return x + SWAY_PX * s['sway'] * o, y
    x, y = bez(start, (STATION13[0] + 120, STATION13[1] + 40), STATION13, o)
    return x + SWAY13_PX * s['sway'] * o, y


MID_X = sum(HOOK_X) / 12.0
T_FREE = 24.45                                       # the fifth stitch: the line is cut, the twelve are let go


def drift(t, i):
    """where soul i hangs once released: its station pushed outward from the middle of the twelve, and a little up"""
    u = ease((t - T_FREE) / 1.1)
    x, y = ST[i]
    return x + (x - MID_X) * .75 * u, y - 18 * u * (1 - abs(x - MID_X) / 200.0)


def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
