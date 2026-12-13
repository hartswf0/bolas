"""SCION 069 · the montage editor's stage. The master geography of the composite, in normalised coordinates (x right, y down),
re-staged from the score's suggestion (BRIEF allows it: the invariants are relational; the square hole stays above the first and the
hook stops above the thirteenth). Every element's place on a frame comes from the score frame: the souls use the score's own
`out` (0 in the car, 1 at the station) and `sway`, so their phases are the score's; only the stations and the amplitude are ours.

This module only computes geometry and the label mask; render.py draws the picture from the same geometry, so the mask is
exactly what is on screen (a matted fragment carries the label of the element it plays)."""
import math
import numpy as np

W, H = 960, 540
ROAD_Y = 0.865                     # centre of the film strip that plays the river
CAR_W, CAR_H = 0.060, 0.095        # one frame of the strip = one car
HILL_TOP, HILL_BASE = 0.66, 0.80
SAW = dict(x=0.095, w=0.130, top=0.22, base=0.79)
TOWER = dict(x=0.445, w=0.100, top=0.60, base=0.79)
STITCHER = dict(x=0.885, w=0.074, top=0.30, base=0.79, reach_top=0.155)
HOLE1 = dict(cx=0.40, cy=0.225, rx=0.145, ry=0.085)
HOLE2 = dict(cx=0.70, cy=0.100, hx=0.043, hy=0.0765)     # square in pixels: 41 x 41 half-sides
LINE_X = HOLE2['cx']
STATIONS = [(0.23 + 0.034 * i, 0.405 + 0.100 * (i % 2) + 0.012 * math.sin(math.pi * i / 11)) for i in range(12)]
THIRTEENTH = (0.70, 0.615)
SOUL_W, SOUL_H = 0.030, 0.095
SWAY = 0.017
HOOK_W, HOOK_H = 0.040, 0.120
HOOK_BOTTOM_FULL = THIRTEENTH[1] - SOUL_H / 2 - 0.035          # where the hook stops: above the thirteenth
LINE_REACH = 0.40                                               # how far the bare line comes down before the hook

# the editor's splice table: local seconds of sources/big_ring_sledge.mp4 (source = 283.9 + local) where the smith's sledge lands,
# read off frame strips by eye (see method.md); D is kept back for the insert at 9.2 s
IMPACTS = {'A': 2.86, 'B': 3.89, 'C': 5.00, 'D': 6.06, 'E': 7.10}
STROKE_BLOWS = ['A', 'B', 'C', 'E'] * 3

def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)

def geometry(fr):
    """score frame -> boxes (x0, y0, x1, y1 normalised) and parameters of every element on this frame"""
    g = {}
    g['cars'] = [(cx - CAR_W / 2, ROAD_Y - CAR_H / 2, cx + CAR_W / 2, ROAD_Y + CAR_H / 2) for cx in fr['cars']]
    souls = []
    for i, s in enumerate(fr['souls']):
        if not s['visible']: souls.append(None); continue
        cx, cy = fr['cars'][i], ROAD_Y - 0.02
        sx, sy = STATIONS[i] if i < 12 else THIRTEENTH
        k = s['out']
        x = cx + (sx - cx) * k + SWAY * k * s['sway']; y = cy + (sy - cy) * k
        souls.append((x - SOUL_W / 2, y - SOUL_H / 2, x + SOUL_W / 2, y + SOUL_H / 2))
    g['souls'] = souls
    o1 = fr['hole1_open']; g['hole1'] = (HOLE1['cx'], HOLE1['cy'], HOLE1['rx'] * o1, HOLE1['ry'] * o1) if o1 > 0 else None
    o2 = fr['hole2_open']
    if o2 > 0:
        t = fr['t']
        if t < 21.9:     # opening: grows from its centre
            a = math.sqrt(o2); g['hole2'] = (HOLE2['cx'] - HOLE2['hx'] * a, HOLE2['cy'] - HOLE2['hy'] * a, HOLE2['cx'] + HOLE2['hx'] * a, HOLE2['cy'] + HOLE2['hy'] * a)
        else:            # being sewn: each stitch closes a fifth, from the top down
            y1 = HOLE2['cy'] + HOLE2['hy']; y0 = y1 - 2 * HOLE2['hy'] * o2
            g['hole2'] = (HOLE2['cx'] - HOLE2['hx'], y0, HOLE2['cx'] + HOLE2['hx'], y1)
    else: g['hole2'] = None
    g['sewn'] = fr['stitches']
    h2b = HOLE2['cy'] + HOLE2['hy']
    g['fall'] = 0.0
    if fr['hoist'] == 'FALLEN' and fr['line'] > 0:      # cut loose: line and hook drop together and swing away
        u = 1 - fr['line']; g['fall'] = u
        dy = 0.55 * u * u + 0.05 * u; dx = 0.06 * u
        hb = HOOK_BOTTOM_FULL + dy
        g['hook'] = (LINE_X + dx - HOOK_W / 2, hb - HOOK_H, LINE_X + dx + HOOK_W / 2, hb)
        g['line'] = (LINE_X + dx, h2b + dy + 0.02, hb - HOOK_H + 0.004)
    elif fr['hook_present']:
        hb = h2b + 0.03 + (HOOK_BOTTOM_FULL - h2b - 0.03) * fr['hook_depth']
        g['hook'] = (LINE_X - HOOK_W / 2, hb - HOOK_H, LINE_X + HOOK_W / 2, hb)
        g['line'] = (LINE_X, h2b, hb - HOOK_H + 0.004)
    elif fr['line'] > 0:
        g['hook'] = None; g['line'] = (LINE_X, h2b, h2b + (LINE_REACH - h2b) * fr['line'])
    else: g['hook'] = None; g['line'] = None
    # the line falls 24.4-25.0: score.line goes 1 -> 0; the hook goes with it (hook_present false after 24.4)
    g['saw_blade'] = fr['saw_blade']
    r = fr['stitcher_reach']; g['stitcher_reach'] = r
    g['stitcher_top'] = STITCHER['top'] + (STITCHER['reach_top'] - STITCHER['top']) * r
    return g

def px(b, w=W, h=H):
    return int(round(b[0] * w)), int(round(b[1] * h)), int(round(b[2] * w)), int(round(b[3] * h))

def needle_path(g):
    """the Stitcher's drawn arm: from its strip's top to the right edge of the square hole, as the reach goes 0 -> 1"""
    r = g['stitcher_reach']
    x0, y0 = STITCHER['x'], g['stitcher_top']
    x1, y1 = HOLE2['cx'] + HOLE2['hx'] + 0.006, HOLE2['cy']
    return (x0, y0), (x0 + (x1 - x0) * r, y0 + (y1 - y0) * r)

def labels(g, s=1):
    """the label mask (H/s x W/s) of exactly what render.py draws"""
    w, h = W // s, H // s
    L = np.zeros((h, w), np.uint8)
    Y, X = np.mgrid[0:h, 0:w]; Xn = (X + .5) / w; Yn = (Y + .5) / h
    def rect(b, v):
        x0, y0, x1, y1 = b; L[(Xn >= x0) & (Xn < x1) & (Yn >= y0) & (Yn < y1)] = v
    rect((SAW['x'] - SAW['w'] / 2, SAW['top'], SAW['x'] + SAW['w'] / 2, SAW['base']), 1)
    rect((TOWER['x'] - TOWER['w'] / 2, TOWER['top'], TOWER['x'] + TOWER['w'] / 2, TOWER['base']), 2)
    rect((STITCHER['x'] - STITCHER['w'] / 2, g['stitcher_top'], STITCHER['x'] + STITCHER['w'] / 2, STITCHER['base']), 3)
    if g['stitcher_reach'] > 0.01:
        (ax, ay), (bx, by) = needle_path(g)
        n = 60; th = 3.0 / h
        for u in np.linspace(0, 1, n):
            x, y = ax + (bx - ax) * u, ay + (by - ay) * u
            L[(np.abs(Xn - x) < th * 1.2) & (np.abs(Yn - y) < th * 1.2)] = 3
    if g['hole1']:
        cx, cy, rx, ry = g['hole1']; L[((Xn - cx) / rx) ** 2 + ((Yn - cy) / ry) ** 2 <= 1] = 4
    if g['hole2']: rect(g['hole2'], 5)
    if g['line']:
        x, y0, y1 = g['line']; L[(np.abs(Xn - x) < 1.6 / w) & (Yn >= y0) & (Yn < y1)] = 6
    if g['hook']: rect(g['hook'], 7)
    for i, b in enumerate(g['cars']):
        rect((max(b[0], 0), b[1], min(b[2], 1), b[3]), 30 + i)
    for i, b in enumerate(g['souls']):
        if b: rect(b, 50 + i)
    return L
