"""SCION 06 · the picture. Points and lines only, drawn at 2x and reduced; the label mask is drawn with the same geometry
at 1/2 scale (480 x 270) and handed to the Meter. Everything is a function of the frame index f and the score.

Layers (back to front): sky field (differential rings) / hill contours / river / cars / towers / holes / line, hook,
strings / fan threads and the twelve's chord line / ghosts / souls (emissive, with trails) / flashes.
"""
import math, colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage
from oscillators import *

SS = 2                       # picture supersampling
LS = 2                       # label downscale handed to the Meter (480 x 270)
VOICE = np.array([150, 205, 235], float)      # the voice's colour: cold
AMBER = np.array([255, 178, 70], float)       # the thirteenth
THREAD = np.array([225, 70, 88], float)       # the Stitcher's thread
WARM = np.array([240, 205, 140], float)       # the first hole's light
GOLD = np.array([255, 170, 60], float)        # the light behind the first hole
HUE = [np.array(colorsys.hsv_to_rgb(0.02 + 0.70 * i / 11, .72, 1.0)) * 255 for i in range(12)]
try:
    FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 26)
    FONT_S = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 20)
except OSError:
    FONT = FONT_S = ImageFont.load_default()

def C3(c, k=1.0): return tuple(int(max(0, min(255, v * k))) for v in c)
def lerp(a, b, u): return a + (b - a) * u

# background: a vertical gradient, fixed
_yy = np.linspace(0, 1, H)[:, None, None]
BG = (np.array([3, 4, 12], np.float32) * (1 - _yy) + np.array([10, 12, 24], np.float32) * _yy) * np.ones((1, W, 1), np.float32)
HILL = hill_y(np.arange(W))

# the sky field: rings of points round the first hole, each ring at its own slow rate (held rigid while the voice holds)
RINGS = []
for k in range(9):
    r = 150 + 56 * k; n = int(2 * math.pi * r / 15)
    RINGS.append((r, n, 2 * math.pi * 0.006 * (k + 1) * (-1) ** k))
FIELD_ANG = np.zeros(len(RINGS))
_field_t = [0.0]

class Painter:
    def __init__(self):
        self.im = Image.new('RGB', (W * SS, H * SS)); self.d = ImageDraw.Draw(self.im)
        self.lab = Image.new('L', (W // LS, H // LS)); self.dl = ImageDraw.Draw(self.lab)
        self.E = Image.new('RGB', (W, H)); self.de = ImageDraw.Draw(self.E)          # souls: emissive, leave trails
        self.F = Image.new('RGB', (W, H)); self.df = ImageDraw.Draw(self.F)          # flashes: emissive, no trail
        self.T = Image.new('RGB', (W, H)); self.dt = ImageDraw.Draw(self.T)          # trails: segments, accumulated with decay
        self.splat = []                                                              # (xs, ys, rgb) 1-px points
    def line(self, pts, col, w=1.0, lab=None, lw=1):
        if len(pts) < 2: return
        self.d.line([(x * SS, y * SS) for x, y in pts], C3(col), max(1, int(round(w * SS))))
        if lab: self.dl.line([(x / LS, y / LS) for x, y in pts], lab, lw)
    def disc(self, x, y, r, col, lab=None, layer='pic', lr=None):
        if col is not None:
            if layer == 'pic': self.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], C3(col))
            elif layer == 'E': self.de.ellipse([x - r, y - r, x + r, y + r], C3(col))
            else: self.df.ellipse([x - r, y - r, x + r, y + r], C3(col))
        if lab:
            lr = (lr or r) / LS; self.dl.ellipse([x / LS - lr, y / LS - lr, x / LS + lr, y / LS + lr], lab)
    def ring(self, x, y, r, col, w=1, layer='pic'):
        if layer == 'pic': self.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], outline=C3(col), width=max(1, int(w * SS)))
        else: (self.de if layer == 'E' else self.df).ellipse([x - r, y - r, x + r, y + r], outline=C3(col), width=max(1, int(w)))
    def dots(self, xs, ys, col):
        self.splat.append((np.asarray(xs, float), np.asarray(ys, float), np.asarray(col, np.float32)))

# ---------------- the parts ----------------
def sky_field(P, t):
    dt = t - _field_t[0]; _field_t[0] = t; L = lockness(t)
    for k, (r, n, w) in enumerate(RINGS):
        FIELD_ANG[k] += dt * lerp(w, 2 * math.pi * 0.004, L)        # held: every ring at one rate, a rigid sky
        a = FIELD_ANG[k] + np.arange(n) * 2 * math.pi / n
        xs = HOLE1['cx'] + r * np.cos(a); ys = HOLE1['cy'] + .62 * r * np.sin(a)
        ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < HILL[np.clip(xs.astype(int), 0, W - 1)] - 6)
        P.dots(xs[ok], ys[ok], np.array([70, 90, 140]) * (.30 + .12 * (k % 3)))

def hill(P):
    xs = np.arange(0, W, 4.0)
    for j in range(6):
        ys = hill_y(xs) + j * (8 + 3 * j)
        ok = ys < 462
        P.dots(xs[ok] + (j % 2) * 2, ys[ok], np.array([110, 150, 120]) * (.55 - .07 * j))
    P.line([(x, float(hill_y(x))) for x in range(0, W + 1, 8)], (80, 110, 92), 1)

def river(P, t, flow):
    for k, y0 in enumerate((466, 471, 490, 495, 501)):
        xs = np.arange(0, W + 1, 6.0)
        ys = y0 + 1.6 * np.sin(2 * np.pi * (xs / (70 + 9 * k) - flow * (1 + .15 * k)))
        P.line(list(zip(xs, ys)), np.array([40, 70, 120]) * (1.0 if k in (1, 3) else .7), 1)

def car(P, f, i, t, soul_home):
    x = car_x(f, i); y0, y1 = ROAD_Y - 8, ROAD_Y + 8
    if x < -40 or x > W + 40: return
    col = np.array([175, 178, 190])
    for (a, b) in [((x - 22, y0), (x + 22, y0)), ((x + 22, y0), (x + 22, y1)), ((x + 22, y1), (x - 22, y1)), ((x - 22, y1), (x - 22, y0))]:
        n = 11; P.dots(np.linspace(a[0], b[0], n), np.linspace(a[1], b[1], n), col)
    P.line([(x - 15, y0), (x - 8, y0 - 8), (x + 10, y0 - 8), (x + 17, y0)], col * .8, .5)
    for wx in (x - 12, x + 12):
        P.ring(wx, y1 + 2, 4.5, col * .9, .5); a = (x - car_x(0, i)) / 4.5
        for s in range(3):
            ang = a + s * 2 * math.pi / 3; P.line([(wx, y1 + 2), (wx + 4.5 * math.cos(ang), y1 + 2 + 4.5 * math.sin(ang))], col * .6, .5)
    P.disc(x + 22, ROAD_Y - 2, 1.6, (255, 230, 150))
    P.line([(x + 23, ROAD_Y - 2), (x + 34, ROAD_Y - 4)], (90, 80, 50), .5)
    if soul_home:   # the soul inside, dim, in its own colour; the thirteenth's brightens at the empty slot (it is kept)
        kept = math.exp(-((t - GAP - .15) / .3) ** 2) if i == 12 else 0
        c = (HUE[i] if i < 12 else AMBER) * (.55 + .45 * kept)
        P.disc(x, ROAD_Y - 1, 2.6 + 1.5 * kept, c)
        if kept > .05: P.ring(x, ROAD_Y - 1, 5 + 9 * kept, AMBER * .7 * kept, .6, layer='F')
    P.dl.rectangle([(x - 22) / LS, (y0 - 8) / LS, (x + 22) / LS, (y1 + 6) / LS], CAR_LABEL + i)
CAR_LABEL = C.CAR

def saw(P, fr, t):
    x, apex = SAW['x'], SAW['apex']; base = float(hill_y(x)) + 4
    col = np.array([190, 170, 120])
    P.line([(x - 16, base), (x, apex)], col, 1, C.SAW, 2); P.line([(x + 16, base), (x, apex)], col, 1, C.SAW, 2)
    ys = np.arange(base, apex, -12.0); zz = []
    for k, y in enumerate(ys):
        hw = 16 * (y - apex) / (base - apex); zz.append((x + (hw if k % 2 else -hw), y))
    P.line(zz, col * .7, .5)                                     # bracing: a triangle wave
    o = fr['hole1_open']; b = fr['saw_blade']
    tgt = (HOLE1['cx'] - 87 * max(o, .3), HOLE1['cy'] + 29 * max(o, .3))
    rest = (x + 62, apex - 14)
    tip = (lerp(rest[0], tgt[0], b), lerp(rest[1], tgt[1], b))
    L = math.hypot(tip[0] - x, tip[1] - apex); ux, uy = (tip[0] - x) / L, (tip[1] - apex) / L
    n = max(4, int(L / 3)); s = np.linspace(0, L, n); tooth = 7 * ((s / 11) % 1)       # the blade: a sawtooth wave
    pts = [(x + ux * si - uy * tk, apex + uy * si + ux * tk) for si, tk in zip(s, tooth)]
    P.line(pts, (235, 215, 160), 1, C.SAW, 2); P.line([(x, apex), tip], (150, 130, 90), 1, C.SAW, 2)
    return tgt

def control_tower(P, t, n_strokes, gap_seen, thirteenth_seen, L):
    x = TOWER['x']; base = float(hill_y(x)) + 2; top = TOWER['dial'][1] + TOWER['r'] + 4
    s = np.arange(0, base - top, 1.5); th = s / 4.5 + t * 2 * math.pi * lerp(0.35, F_VOICE, L)
    xs = x + 12 * np.cos(th); ys = base - s - 3 * np.sin(th)
    P.dots(xs, ys, np.array([120, 200, 150]) * .8)
    P.dl.rectangle([(x - 13) / LS, top / LS, (x + 13) / LS, base / LS], C.TOWER)
    cx, cy = TOWER['dial']; r = TOWER['r']
    P.ring(cx, cy, r + 4, (70, 120, 95), .5); P.disc(cx, cy, r + 4, None, C.TOWER)
    for k in range(13):
        a = -math.pi / 2 + k * 2 * math.pi / 13; px, py = cx + r * math.cos(a), cy + r * math.sin(a)
        if k < 12 and k < n_strokes:
            P.disc(px, py, 2.4, lerp(HUE[k], VOICE, L))
        elif k == 12 and thirteenth_seen:
            P.disc(px, py, 2.8, AMBER)
        elif k == 12:
            P.ring(px, py, 2.6, (150, 150, 150) if gap_seen else (60, 70, 70), .5)     # the empty thirteenth place
        else:
            P.ring(px, py, 1.6, (60, 80, 70), .5)
    return cx, cy, r

def dial_hand(P, cx, cy, r, pos):
    a = -math.pi / 2 + pos * 2 * math.pi / 13
    P.line([(cx, cy), (cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a))], (200, 230, 210), .7)

def hole1(P, t, o, glow1=1.0):
    if o <= 0: return
    cx, cy, rx, ry = HOLE1['cx'], HOLE1['cy'], HOLE1['rx'] * o, HOLE1['ry'] * o
    for j in range(6, 0, -1):     # light behind the hole: brighter toward its centre
        q = j / 6; P.d.ellipse([(cx - rx * q) * SS, (cy - ry * q) * SS, (cx + rx * q) * SS, (cy + ry * q) * SS], C3(GOLD * (.10 + .22 * (1 - q) ** 1.5)))
    for j in range(1, 6):
        n = 10 + 7 * j; a = 2 * math.pi * 0.05 * j * (-1) ** j * t + np.arange(n) * 2 * math.pi / n
        P.dots(cx + rx * j / 6 * np.cos(a), cy + ry * j / 6 * np.sin(a), WARM * (.95 - .06 * j) * glow1)
    n = 90; a = 2 * math.pi * 0.02 * t + np.arange(n) * 2 * math.pi / n
    P.dots(cx + rx * np.cos(a), cy + ry * np.sin(a), np.minimum(255, WARM * 1.1 * glow1))
    P.d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], outline=C3(WARM * .55), width=1)
    P.dl.ellipse([(cx - rx) / LS, (cy - ry) / LS, (cx + rx) / LS, (cy + ry) / LS], C.HOLE1)

def hole2(P, fr, t):
    """the square hole: a raster scanned at the voice's rate. Stitched shut from the Stitcher's side, a fifth at a time."""
    cx, cy, h = HOLE2['cx'], HOLE2['cy'], HOLE2['half']
    op = smooth(13.5, 14.5, t); ns = fr['stitches']
    scar = smooth(24.4, 26.0, t)
    if op <= 0: return
    side = 2 * h * math.sqrt(op); x0, y0 = cx - side / 2, cy - side / 2
    wfrac = 1 - ns / 5; x1 = x0 + side * wfrac; y1 = y0 + side
    rim = VOICE * (1 - .75 * scar)
    if ns < 5:
        P.d.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], C3(VOICE * .10))
        for yy in np.arange(y0 + 2, y1, 5.0):
            P.line([(x0 + 1, yy), (x1 - 1, yy)], VOICE * .35, .5)
        scan = y0 + side * ((t * F_VOICE) % 1.0)
        P.line([(x0, scan), (x1, scan)], VOICE * .95, 1)
        P.dl.rectangle([x0 / LS, y0 / LS, x1 / LS, y1 / LS], C.HOLE2)
    P.line([(x0, y0), (x0 + side, y0), (x0 + side, y1), (x0, y1), (x0, y0)], rim * .8, .6)
    # the stitched strips: a red zigzag across each, kept afterwards as a faint scar
    for k in range(ns):
        sx1 = x0 + side * (1 - k / 5); sx0 = sx1 - side / 5
        ys = np.linspace(y0, y1, 9); pts = [(sx0 if j % 2 else sx1, y) for j, y in enumerate(ys)]
        P.line(pts, THREAD * (1 - .6 * scar), .8)
        P.line([(sx0, y0), (sx0, y1)], THREAD * .4 * (1 - .6 * scar), .5)

def stitcher(P, fr, t):
    x, top = STITCHER['x'], STITCHER['top']; base = float(hill_y(x)) + 4
    col = np.array([200, 120, 120])
    for rx_ in (x - 12, x + 12): P.line([(rx_, base), (rx_, top)], col, 1, C.STITCHER, 2)
    for y in np.arange(base, top + 1, -18.0):
        P.line([(x - 12, y), (x + 12, y - 18)], THREAD * .7, .5); P.line([(x + 12, y), (x - 12, y - 18)], THREAD * .7, .5)
    # the arm: a boom from the tower top, telescoping toward the square hole; the needle at its tip
    S = (x, top); rest = (x + 10, top - 60)
    r = fr['stitcher_reach']; side = 2 * HOLE2['half']; R = HOLE2['cx'] + HOLE2['half']
    c = [R - (k + .5) * side / 5 for k in range(5)]
    if t < STITCHES[0]: tgt = (c[0], HOLE2['cy'])
    elif t >= STITCHES[-1]: tgt = (c[4], HOLE2['cy'])
    else:
        k = int((t - STITCHES[0]) / .6); k = min(k, 3); u = (t - STITCHES[k]) / .6
        tgt = (lerp(c[k], c[k + 1], u), HOLE2['cy'] - 34 * math.sin(math.pi * u))
    tip = (lerp(rest[0], tgt[0], r), lerp(rest[1], tgt[1], r))
    L = math.hypot(tip[0] - S[0], tip[1] - S[1]); ux, uy = (tip[0] - S[0]) / L, (tip[1] - S[1]) / L
    nx, ny = -uy * 4, ux * 4
    P.line([(S[0] + nx, S[1] + ny), (tip[0] + nx * .3, tip[1] + ny * .3)], col, .8, C.STITCHER, 2)
    P.line([(S[0] - nx, S[1] - ny), (tip[0] - nx * .3, tip[1] - ny * .3)], col, .8, C.STITCHER, 2)
    s = np.linspace(0, L, max(3, int(L / 9))); zz = [(S[0] + ux * si + (nx if j % 2 else -nx), S[1] + uy * si + (ny if j % 2 else -ny)) for j, si in enumerate(s)]
    P.line(zz, col * .6, .5)
    P.disc(tip[0], tip[1], 2.2, (255, 235, 235), C.STITCHER, layer='F', lr=3)
    P.line([tip, (tip[0] + 14, tip[1] + 22), (tip[0] + 6, tip[1] + 40)], THREAD, .6)       # the thread trailing from the needle
    return tip

def line_and_hook(P, fr, t):
    x = HOLE2['cx']; ytop = HOLE2['cy'] + HOLE2['half']
    present = fr['line'] > 0 or fr['hook_present']
    if not present or t >= 25.0: return None
    fall = 0.5 * 1100 * max(0, t - 24.4) ** 2; slack = smooth(24.4, 24.8, t)
    if fr['hook_present']:
        p = min(1, max(0, (t - 17.5) / 2.5)); u = p ** 1.35                      # accelerates down, stops hard at 20.0
        hb = lerp(YOKE[1] + 26, HOOK_STOP, u)
    else: hb = None
    yend = (hb - 26) if hb is not None else lerp(ytop, YOKE[1], fr['line'])
    ys = np.linspace(ytop, yend, 40)
    xs = x + slack * 10 * np.sin((ys - ytop) / 18 + t * 9) * (ys - ytop) / max(1, yend - ytop)
    pts = [(a, b + fall) for a, b in zip(xs, ys)]
    P.line(pts, VOICE * .85, .8, C.LINE, 1)
    # the voice travelling down the line: pulses at the voice's rate
    for k in range(3):
        u = ((t * F_VOICE * 2) + k / 3) % 1.0; yy = lerp(ytop, yend, u)
        P.disc(x, yy + fall, 1.8, VOICE, layer='F')
    if hb is not None:
        hb2 = hb + fall; hx = xs[-1]
        P.line([(hx, hb2 - 26), (hx, hb2 - 8)], (210, 225, 235), 1.2, C.HOOK, 3)
        a = np.linspace(0, math.pi * 1.25, 14); jx = hx - 5 + 5 * np.cos(a); jy = hb2 - 6 + 5 * np.sin(a) * 1.0
        P.line([(hx, hb2 - 8)] + list(zip(jx, jy)), (220, 235, 245), 1.2, C.HOOK, 3)
        for k in range(7):     # the chandelier crown: seven points round the shank
            aa = k * 2 * math.pi / 7 + t * .5; P.disc(hx + 7 * math.cos(aa), hb2 - 22 + 2.2 * math.sin(aa), 1.1, (200, 220, 240))
        P.dl.rectangle([(hx - 9) / LS, (hb2 - 26) / LS, (hx + 9) / LS, hb2 / LS], C.HOOK)
    return yend + fall

# ---------------- the frame ----------------
class Renderer:
    def __init__(self):
        self.trail = np.zeros((H, W, 3), np.float32); self.flow = 0.0; self.prev_car = car_x(0, 0); self.prev_xy = [None] * 13
    def frame(self, f):
        fr = FR[f]; t = fr['t']; P = Painter(); L = lockness(t)
        self.flow += (car_x(f, 0) - self.prev_car) / 60 + 0.004; self.prev_car = car_x(f, 0)
        sky_field(P, t); hill(P); river(P, t, self.flow)
        uni = math.exp(-((t - SC['together_t']) / .18) ** 2)          # the one moment of unison
        hole1(P, t, fr['hole1_open'], 1 + .5 * uni); hole2(P, fr, t)
        n_str = sum(t >= s for s in STROKES); gap_seen = t >= GAP; th_seen = fr['souls'][12]['visible'] or t >= 18.0
        cx, cy, r = control_tower(P, t, n_str, gap_seen, th_seen, L)
        evs = [(s, k) for k, s in enumerate(STROKES)] + [(GAP, 12)]
        past = [(s, k) for s, k in evs if t >= s]
        if past:
            (te, cur) = past[-1]; prev = past[-2][1] if len(past) > 1 else 0
            pos = prev + (cur - prev) * smooth(te, te + .12, t)
        else: pos = 0
        dial_hand(P, cx, cy, r, max(0, pos))
        tgt = saw(P, fr, t); stitcher(P, fr, t); line_and_hook(P, fr, t)
        # souls: positions
        XY = [soul_xy(f, i) for i in range(13)]; vis = [s['visible'] for s in fr['souls']]
        for i in range(13):
            car(P, f, i, t, not vis[i])
        o1 = fr['hole1_open']; piv = (PIVOT[0], HOLE1['cy'] + HOLE1['ry'] * o1)
        cols = [lerp(HUE[i], VOICE, L) for i in range(12)] + [AMBER]
        # strings from the voice's line to the twelve, while they are held
        if L > 0:
            for i in range(12):
                if vis[i]: P.line([YOKE, XY[i]], VOICE * .45 * L, .5)
        # fan threads from the hole and the chord line through the twelve
        out = [s['out'] for s in fr['souls']]
        for i in range(12):
            if vis[i] and out[i] > .5: P.line([piv, XY[i]], cols[i] * .22 * out[i], .5)
        chain = [i for i in range(11, -1, -1) if vis[i] and out[i] > .97]
        for a, b in zip(chain, chain[1:]):
            P.line([XY[a], XY[b]], (cols[a] + cols[b]) * .5 * (.75 + .9 * uni), .8 + 1.2 * uni)
        # ghosts: where each held soul would be at its own rate
        if L > 0.01:
            g = [(ghost_x(t, i), ROW_Y[i]) for i in range(12)]
            for i in range(12): P.ring(g[i][0], g[i][1], 4.0, HUE[i] * .9 * L, .7)
            for a, b in zip(range(11, 0, -1), range(10, -1, -1)): P.line([g[a], g[b]], (HUE[a] + HUE[b]) * .5 * .5 * L, .6)
        # the souls (emissive): a body, a glow, a satellite at its phase (its rate made visible)
        for i in range(13):
            if vis[i] and self.prev_xy[i] is not None:
                P.dt.line([self.prev_xy[i], XY[i]], C3(cols[i], .55), 3)
            self.prev_xy[i] = XY[i] if vis[i] else None
        for i in range(13):
            if not vis[i]: continue
            x, y = XY[i]; ph = fr['souls'][i]['phase']; c = cols[i]
            rr = 6.5 if i == 12 else 5.5
            rr = rr - 1.0 * L if i < 12 else rr
            P.disc(x, y, rr, c * (.9 - .25 * L if i < 12 else 1), layer='E'); P.disc(x, y, 2.4, lerp(c, np.array([255, 255, 255.]), .6 - .3 * L), layer='E')
            P.disc(x + 10 * math.cos(ph - math.pi / 2), y + 10 * math.sin(ph - math.pi / 2), 1.6, c, layer='F')
            if i == 12: P.ring(x, y, 10, AMBER * .8, 1, layer='F')
        for i in range(13):
            if vis[i]: P.disc(XY[i][0], XY[i][1], 0, None, C.SOUL + i, lr=7)
        # flashes: each stroke where the blade meets the hole; each stitch where the needle passes
        for s in STROKES:
            if s - .02 <= t < s + .4:
                u = (t - s) / .4; a = np.arange(16) * 2 * math.pi / 16
                for k in range(16): P.disc(tgt[0] + 40 * u * math.cos(a[k]), tgt[1] + 26 * u * math.sin(a[k]), 1.6 * (1 - u) + .4, WARM * (1 - u), layer='F')
        for k, s in enumerate(STITCHES):
            if s - .02 <= t < s + .35:
                u = (t - s) / .35; side = 2 * HOLE2['half']; xs_ = HOLE2['cx'] + HOLE2['half'] - (k + .5) * side / 5
                for j in range(9): P.disc(xs_, HOLE2['cy'] - HOLE2['half'] + j * side / 8, 2.2 * (1 - u) + .3, THREAD * (1.2 - u), layer='F')
        # titles (unlabelled)
        if t < 1.9:
            a = min(1, t / .4) * min(1, (1.9 - t) / .4)
            P.d.text((44, 40), 'THE TWO HOLES IN THE SKY', fill=C3((200, 205, 215), .8 * a), font=FONT)
        if t > 28.4:
            a = min(1, (t - 28.4) / .5)
            P.d.text((W * SS - 700, 2 * H - 96 - 120), 'SCION 06 · harmonic motion, after John Whitney', fill=C3((170, 175, 185), .7 * a), font=FONT_S)
            P.d.text((W * SS - 700, 2 * H - 96 - 92), 'drawn and synthesised in code; no outside material', fill=C3((140, 145, 155), .6 * a), font=FONT_S)
        return self.compose(P)
    def compose(self, P):
        pic = np.asarray(P.im.resize((W, H), Image.BOX), np.float32)
        img = BG + pic
        for xs, ys, col in P.splat:
            xi = np.round(xs).astype(int); yi = np.round(ys).astype(int); ok = (xi >= 0) & (xi < W) & (yi >= 0) & (yi < H)
            img[yi[ok], xi[ok]] = np.maximum(img[yi[ok], xi[ok]], col)
        E = np.asarray(P.E, np.float32); Fx = np.asarray(P.F, np.float32)
        self.trail = self.trail * .86 + np.asarray(P.T, np.float32)
        src = (E + Fx)[::2, ::2]
        glow = ndimage.gaussian_filter(src, (3, 3, 0)) * 1.1 + ndimage.gaussian_filter(src, (10, 10, 0)) * .9
        glow = np.repeat(np.repeat(glow, 2, 0), 2, 1)
        img = img + self.trail + glow + np.maximum(E, Fx)
        img = 255 * (1 - np.exp(-np.maximum(img, 0) / 255 * 1.25)) / (1 - math.exp(-1.25))   # soft shoulder
        return np.clip(img, 0, 255).astype(np.uint8), np.asarray(P.lab)
