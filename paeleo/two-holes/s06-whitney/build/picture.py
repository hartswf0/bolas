"""SCION 06 · the picture. Points and lines only, drawn at 2x and reduced; the label mask is drawn with the same geometry
at 1/2 scale (480 x 270) and handed to the Meter. Everything is a function of the frame index f and the score.

Layers (back to front): sky field (differential rings) / hill contours / river / cars / towers and the citadel / holes /
line, hook, strings / fan threads and the twelve's chord line / ghosts / souls (emissive, with trails) / flashes.

A waveform vocabulary, one per maker: the souls swing in sines; the Saw's blade is a sawtooth in polar form and the
first hole's rim is sawn with the same teeth; the Superstructure's citadel is built of square waves (battlements) and
its hole is square; the Stitcher's tower and stitches are triangle waves (zigzags).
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
GREY = np.array([120, 134, 146], float)       # what the voice makes of a held soul
STEEL = np.array([118, 150, 172], float)      # the citadel
HUE = [np.array(colorsys.hsv_to_rgb(0.02 + 0.70 * i / 11, .72, 1.0)) * 255 for i in range(12)]
try:
    FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 52)
    FONT_S = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 30)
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
    if soul_home:   # the soul inside, dim, in its own colour. The thirteenth's flares at the empty slot: it is kept.
        kept = 0.0
        if i == 12 and GAP - .05 <= t < GAP + 1.0: kept = math.exp(-max(0, t - GAP) / .35) * min(1, (t - GAP + .05) / .05)
        c = (HUE[i] if i < 12 else AMBER) * .55
        P.disc(x, ROAD_Y - 1, 2.6, c)
        if kept > .02:
            P.disc(x, ROAD_Y - 1, 3 + 3 * kept, AMBER * (.6 + .6 * kept), layer='F')
            rr = 8 + 40 * (1 - kept)
            P.ring(x, ROAD_Y - 1, rr, AMBER * 1.2 * kept, 3, layer='F'); P.ring(x, ROAD_Y - 1, rr * .6, AMBER * .9 * kept, 2, layer='F')
    P.dl.rectangle([(x - 22) / LS, (y0 - 8) / LS, (x + 22) / LS, (y1 + 6) / LS], C.CAR + i)

# ---------------- the three towers and the citadel ----------------
_saw_rot = [0.0, 0.0]
def saw(P, fr, t):
    """the Sky Saw: a braced mast and a toothed disc on a thrusting arm. The disc's rim is a sawtooth in polar form;
    it spins up at every stroke and is driven into the first hole's rim."""
    x = SAW['x']; px, py = SAW['pivot']; base = float(hill_y(x)) + 4
    col = np.array([200, 178, 120])
    P.line([(x - 10, base), (px - 3, py)], col, 1, C.SAW, 2); P.line([(x + 10, base), (px + 3, py)], col, 1, C.SAW, 2)
    ys = np.arange(base, py, -10.0); zz = [(x + (1 if k % 2 else -1) * (3 + 7 * (y - py) / (base - py)), y) for k, y in enumerate(ys)]
    P.line(zz, col * .65, .5)
    o = max(fr['hole1_open'], .3); b = fr['saw_blade']
    a155 = math.radians(158)
    tgt = (HOLE1['cx'] + HOLE1['rx'] * o * math.cos(a155), HOLE1['cy'] + HOLE1['ry'] * o * math.sin(a155))
    rest = (px + 34, py - 44)
    D = (lerp(rest[0], tgt[0], b), lerp(rest[1], tgt[1], b))
    dt = t - _saw_rot[1]; _saw_rot[1] = t; _saw_rot[0] += dt * 2 * math.pi * (.25 + 2.5 * b)
    L = math.hypot(D[0] - px, D[1] - py); ux, uy = (D[0] - px) / L, (D[1] - py) / L; nx, ny = -uy * 3, ux * 3
    P.line([(px + nx, py + ny), (D[0] + nx, D[1] + ny)], col, .8, C.SAW, 2); P.line([(px - nx, py - ny), (D[0] - nx, D[1] - ny)], col, .8, C.SAW, 2)
    R = SAW['disc']; th = np.linspace(0, 2 * np.pi, 193); rr = R * (.74 + .26 * ((th * 16 / (2 * np.pi)) % 1.0))
    ang = th + _saw_rot[0]
    P.line(list(zip(D[0] + rr * np.cos(ang), D[1] + rr * np.sin(ang))), (240, 222, 170), 1)
    P.ring(D[0], D[1], R * .32, col, .6)
    for k in range(5):
        aa = _saw_rot[0] + k * 2 * math.pi / 5; P.line([(D[0] + 4 * math.cos(aa), D[1] + 4 * math.sin(aa)), (D[0] + R * .7 * math.cos(aa), D[1] + R * .7 * math.sin(aa))], col * .7, .5)
    P.disc(D[0], D[1], 0, None, C.SAW, lr=R)
    return tgt

def control_tower(P, f, t, L):
    """the Control Tower gathers souls: a stem and a funnel of rotating rings open to the sky, with a 13-place dial as its
    eye. A place is lit while its soul is out of its car; the thirteenth place stays empty until the thirteenth climbs."""
    x = TOWER['x']; base = float(hill_y(x)) + 3; cx, cy = TOWER['dial']; r = TOWER['r']
    col = np.array([120, 205, 160])
    P.line([(x - 6, base), (x - 6, 318)], col * .8, .8, C.TOWER, 2); P.line([(x + 6, base), (x + 6, 318)], col * .8, .8, C.TOWER, 2)
    for y in np.arange(base, 318, -9.0): P.line([(x - 6, y), (x + 6, y - 9)], col * .5, .5)
    rings = [(318 - 15 * j, 8 + 8 * j) for j in range(6)]          # (y, radius): the funnel widens upward
    spin = t * 2 * math.pi * lerp(.12, F_VOICE * .5, L)
    for j, (y, rad) in enumerate(rings):
        n = 10 + 5 * j; a = spin * (1 if j % 2 else -1) + np.arange(n) * 2 * math.pi / n
        P.dots(x + rad * np.cos(a), y + .3 * rad * np.sin(a), col * (.55 + .08 * j))
    for k in range(10):
        a = spin + k * 2 * math.pi / 10
        P.line([(x + rings[0][1] * math.cos(a), rings[0][0] + .3 * rings[0][1] * math.sin(a)), (x + rings[-1][1] * math.cos(a), rings[-1][0] + .3 * rings[-1][1] * math.sin(a))], col * .35, .5)
    P.dl.polygon([((x - 8) / LS, 318 / LS), ((x - 48) / LS, 236 / LS), ((x + 48) / LS, 236 / LS), ((x + 8) / LS, 318 / LS)], C.TOWER)
    P.dl.rectangle([(x - 7) / LS, 318 / LS, (x + 7) / LS, base / LS], C.TOWER)
    # the dial
    P.d.ellipse([(cx - r - 6) * SS, (cy - r - 6) * SS, (cx + r + 6) * SS, (cy + r + 6) * SS], fill=(6, 10, 12), outline=C3(col * .7), width=2)
    P.disc(cx, cy, r + 6, None, C.TOWER)
    vis = [s['visible'] for s in FR[f]['souls']]
    places = []
    for k in range(13):
        a = -math.pi / 2 + k * 2 * math.pi / 13; px, py = cx + r * math.cos(a), cy + r * math.sin(a); places.append((px, py))
        if k < 12 and vis[k]:
            P.disc(px, py, 4.6, lerp(HUE[k], GREY, L) * (1 - .35 * L))
        elif k == 12 and vis[12]:
            P.disc(px, py, 5.2, AMBER)
        elif k == 12:
            fl = math.exp(-max(0, t - GAP) / .4) if t >= GAP - .02 else 0.0          # the empty place, struck by nothing
            P.ring(px, py, 5.5 + 3 * fl, np.array([150, 160, 160]) * (.6 + 1.2 * fl) if t >= GAP else np.array([70, 80, 80]), 1.2)
            if fl > .02: P.ring(px, py, 6 + 10 * (1 - fl), np.array([255, 255, 255]) * fl, 2, layer='F')
        else:
            P.ring(px, py, 3, col * .45, .7)
    # the hand: steps to each stroke's place, then to the thirteenth place at 9.2 s, and waits there
    evs = [(s, k) for k, s in enumerate(STROKES)] + [(GAP, 12)]
    past = [(s, k) for s, k in evs if t >= s]
    if past:
        (te, cur) = past[-1]; prev = past[-2][1] if len(past) > 1 else 0
        pos = prev + (cur - prev) * smooth(te, te + .12, t)
    else: pos = 0
    a = -math.pi / 2 + pos * 2 * math.pi / 13
    P.line([(cx, cy), (cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a))], (220, 240, 225), 1.4)
    P.disc(cx, cy, 2.2, (220, 240, 225))
    return places

def citadel(P, t, fall):
    """the Superstructure on the ground: a citadel of square waves (wall, towers, keep), lit windows that manufacture
    belief, and a spire whose feed line runs up into the square hole when the hole opens."""
    x0, x1 = CITADEL['x0'], CITADEL['x1']; sx, sy = CITADEL['spire']
    on = smooth(12.9, 13.5, t) * (1 - smooth(24.4, 25.4, t))
    col = STEEL * (.55 + .35 * on)
    def battlement(xa, xb, ytop, mer=8, h=7):
        pts = []; xx = xa; up = True
        while xx < xb - .1:
            nx_ = min(xb, xx + mer); y = ytop - (h if up else 0)
            pts += [(xx, y), (nx_, y)]; xx = nx_; up = not up
        return pts
    def block(xa, xb, ytop, mer=8):
        yb = float(max(hill_y(xa), hill_y(xb))) + 6
        P.line([(xa, yb), (xa, ytop)] + battlement(xa, xb, ytop, mer) + [(xb, ytop), (xb, yb)], col, 1, None)
        for yy in np.arange(ytop + 8, yb, 9.0):          # courses of points
            xs = np.arange(xa + 3, xb - 2, 5.0); P.dots(xs + (yy // 9 % 2) * 2.5, np.full(len(xs), yy), col * .55)
    block(x0 + 20, x1 - 20, 352, 10)          # curtain wall
    block(x0, x0 + 26, 318, 6); block(x1 - 26, x1, 318, 6)     # corner towers
    block(sx - 25, sx + 25, 290, 7)          # the keep
    for k, wx in enumerate((sx - 14, sx, sx + 14)):        # windows: square rasters, scanned at the voice's rate once lit
        P.d.rectangle([(wx - 4) * SS, 300 * SS, (wx + 4) * SS, 312 * SS], outline=C3(col), width=1)
        if on > 0:
            yy = 300 + 12 * ((t * F_VOICE + k / 3) % 1.0); P.line([(wx - 3, yy), (wx + 3, yy)], VOICE * on, .8)
    P.line([(sx, 290), (sx, sy)], col, 1.2)                # the spire
    for k in range(4): w_ = 10 - 2 * k; P.line([(sx - w_, 284 - 12 * k), (sx + w_, 284 - 12 * k)], col * .8, .6)
    P.disc(sx, sy, 2.2, VOICE * (.5 + .5 * on))
    # the feed line: up from the spire into the square hole (belief sent out on a line)
    grow = smooth(12.9, 13.5, t)
    if grow > 0 and t < 25.4:
        ytop = lerp(sy, LINE_TOP[1], grow); dim = 1 - smooth(24.4, 25.4, t)
        P.line([(sx, sy), (sx, ytop)], VOICE * .55 * dim, .8)
        if t > 13.5:
            for k in range(4):   # pulses going up
                u = ((t * F_VOICE * 2) + k / 4) % 1.0; P.disc(sx, lerp(sy, ytop, u), 1.7, VOICE * dim, layer='F')

def stitcher(P, fr, t):
    """the Sky Stitcher: a mast braced in cross-stitch (triangle waves), a spool at the top, and a telescoping arm with the
    needle. It reaches when the refusal reaches it, and sews the square hole shut from its own side, a fifth at a time."""
    x, top = STITCHER['x'], STITCHER['top']; base = float(hill_y(x)) + 4
    col = np.array([210, 120, 125])
    for rx_ in (x - 9, x + 9): P.line([(rx_, base), (rx_, top + 14)], col, 1, C.STITCHER, 2)
    for y in np.arange(base, top + 15, -14.0):
        P.line([(x - 9, y), (x + 9, y - 14)], THREAD * .7, .5); P.line([(x + 9, y), (x - 9, y - 14)], THREAD * .7, .5)
    S = (x, top); r = fr['stitcher_reach']
    spin = t * 2 * math.pi * (.1 + .9 * r)
    P.ring(x, top, 14, col, 1); P.disc(x, top, 0, None, C.STITCHER, lr=14)
    th = np.linspace(0, 6 * np.pi, 90); P.line(list(zip(x + (3 + 1.7 * th / np.pi) * np.cos(th + spin), top + (3 + 1.7 * th / np.pi) * np.sin(th + spin))), THREAD * .9, .6)
    rest = (x - 34, top - 64)
    side = 2 * HOLE2['half']; R = HOLE2['cx'] + HOLE2['half']
    c = [R - (k + .5) * side / 5 for k in range(5)]
    if t < STITCHES[0]: tgt = (c[0], HOLE2['cy'])
    elif t >= STITCHES[-1]: tgt = (c[4], HOLE2['cy'])
    else:
        k = min(3, int((t - STITCHES[0]) / .6)); u = (t - STITCHES[k]) / .6
        tgt = (lerp(c[k], c[k + 1], u), HOLE2['cy'] - 30 * math.sin(math.pi * u))
    tip = (lerp(rest[0], tgt[0], r), lerp(rest[1], tgt[1], r))
    L = math.hypot(tip[0] - S[0], tip[1] - S[1]); ux, uy = (tip[0] - S[0]) / L, (tip[1] - S[1]) / L
    nx, ny = -uy * 4, ux * 4
    P.line([(S[0] + nx, S[1] + ny), (tip[0] + nx * .3, tip[1] + ny * .3)], col, .9, C.STITCHER, 2)
    P.line([(S[0] - nx, S[1] - ny), (tip[0] - nx * .3, tip[1] - ny * .3)], col, .9, C.STITCHER, 2)
    s = np.linspace(0, L, max(3, int(L / 9))); zz = [(S[0] + ux * si + (nx if j % 2 else -nx), S[1] + uy * si + (ny if j % 2 else -ny)) for j, si in enumerate(s)]
    P.line(zz, col * .6, .5)
    P.line([(tip[0] - ux * 14, tip[1] - uy * 14), tip], (255, 235, 235), 1.2, C.STITCHER, 2)        # the needle
    P.disc(tip[0], tip[1], 2.0, (255, 235, 235), layer='F')
    P.line([(x, top), tip], THREAD * .8, .5)                          # thread from the spool to the needle's eye
    return tip, rest

def hole1(P, t, o, glow1=1.0):
    """the Saw's hole: light behind the sky, its rim sawn with the Saw's own teeth; rings inside turn at their own rates"""
    if o <= 0: return
    cx, cy, rx, ry = HOLE1['cx'], HOLE1['cy'], HOLE1['rx'] * o, HOLE1['ry'] * o
    for j in range(6, 0, -1):
        q = j / 6; P.d.ellipse([(cx - rx * q) * SS, (cy - ry * q) * SS, (cx + rx * q) * SS, (cy + ry * q) * SS], C3(GOLD * (.07 + .20 * (1 - q) ** 1.5)))
    for j in range(1, 6):
        n = 10 + 7 * j; a = 2 * math.pi * 0.05 * j * (-1) ** j * t + np.arange(n) * 2 * math.pi / n
        P.dots(cx + rx * j / 6 * np.cos(a), cy + ry * j / 6 * np.sin(a), WARM * (.95 - .06 * j) * glow1)
    th = np.linspace(0, 2 * np.pi, 241); tooth = 1 + .07 * ((th * 30 / (2 * np.pi)) % 1.0)
    P.line(list(zip(cx + rx * tooth * np.cos(th), cy + ry * tooth * np.sin(th))), np.minimum(255, WARM * .95 * glow1), .7)
    P.dl.ellipse([(cx - rx) / LS, (cy - ry) / LS, (cx + rx) / LS, (cy + ry) / LS], C.HOLE1)

def hole2(P, fr, t, alarm=0.0):
    """the square hole: a raster scanned at the voice's rate. Stitched shut from the Stitcher's side, a fifth at a time."""
    cx, cy, h = HOLE2['cx'], HOLE2['cy'], HOLE2['half']
    op = smooth(13.5, 14.5, t); ns = fr['stitches']
    scar = smooth(24.4, 26.0, t)
    if op <= 0: return
    side = 2 * h * math.sqrt(op); x0, y0 = cx - side / 2, cy - side / 2
    wfrac = 1 - ns / 5; x1 = x0 + side * wfrac; y1 = y0 + side
    rim = lerp(VOICE * (1 - .75 * scar), THREAD * 1.3, alarm)
    if ns < 5:
        P.d.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], C3(VOICE * .10))
        for yy in np.arange(y0 + 2, y1, 5.0):
            P.line([(x0 + 1, yy), (x1 - 1, yy)], VOICE * .35, .5)
        scan = y0 + side * ((t * F_VOICE) % 1.0)
        P.line([(x0, scan), (x1, scan)], VOICE * .95, 1)
        P.dl.rectangle([x0 / LS, y0 / LS, x1 / LS, y1 / LS], C.HOLE2)
    P.line([(x0, y0), (x0 + side, y0), (x0 + side, y1), (x0, y1), (x0, y0)], rim * .85, .6 + 1.4 * alarm)
    for k in range(ns):
        sx1 = x0 + side * (1 - k / 5); sx0 = sx1 - side / 5
        ys = np.linspace(y0, y1, 9); pts = [(sx0 if j % 2 else sx1, y) for j, y in enumerate(ys)]
        P.line(pts, THREAD * (1 - .6 * scar), .8)
        P.line([(sx0, y0), (sx0, y1)], THREAD * .4 * (1 - .6 * scar), .5)

# ---------------- the voice's line, the hook, and what happens to them ----------------
def hook_top(t):
    """the hook's crown (its top) along its path: down the voice's line from the square hole to the branch above the
    thirteenth (17.5-18.2 s), then straight down its own cable toward the thirteenth, stopping hard at 20.0 s."""
    if t < 18.2:
        u = smooth(17.5, 18.2, t); return (lerp(LINE_TOP[0], BRANCH[0], u), lerp(LINE_TOP[1], BRANCH[1], u))
    p = min(1.0, (t - 18.2) / 1.8); u = p ** 1.35
    return (BRANCH[0], lerp(BRANCH[1], HOOK_STOP - HOOK_H, u))

FALL_TO = (CITADEL['spire'][0], 248)
def fallen(pts, t, along=None):
    """24.4-25.0 s: the line goes slack, sags, and is drawn back down into the citadel it came from"""
    if t < 24.4: return pts
    u = min(1.0, (t - 24.4) / .6); e = u ** 1.4; out = []
    for j, (x, y) in enumerate(pts):
        a = along[j] if along is not None else 0.0
        q = (FALL_TO[0] + (x - FALL_TO[0]) * (1 - .8 * e), FALL_TO[1] + (y - FALL_TO[1]) * (1 - .8 * e) + 40 * math.sin(math.pi * a) * min(1, u * 3) * (1 - e))
        out.append(q)
    return out

def line_and_hook(P, fr, t, L):
    present = fr['line'] > 0 or fr['hook_present']
    if not present or t >= 25.0: return None
    n = 40; aa = np.linspace(0, 1, n); g = fr['line'] if t < 15.0 else 1.0
    main = [(lerp(LINE_TOP[0], YOKE[0], a * g), lerp(LINE_TOP[1], YOKE[1], a * g)) for a in aa]
    wob = smooth(24.4, 24.6, t)
    main = [(x, y + wob * 6 * math.sin(a * 14 + t * 10)) for (x, y), a in zip(main, aa)]
    P.line(fallen(main, t, aa), VOICE * .85, .9, C.LINE, 1)
    if t < 24.4:
        for k in range(3):     # the voice travelling down the line, at the voice's rate
            u = ((t * F_VOICE * 2) + k / 3) % 1.0; P.disc(lerp(LINE_TOP[0], YOKE[0], u * g), lerp(LINE_TOP[1], YOKE[1], u * g), 2.0, VOICE, layer='F')
    if not fr['hook_present']: return None
    hx, hy = hook_top(t)
    if t >= 18.2:          # the hook's own cable, from the branch on the voice's line
        cab = [(BRANCH[0], lerp(BRANCH[1], hy, a)) for a in aa]
        P.line(fallen(cab, t, aa), VOICE * .85, .9, C.LINE, 1)
    # the hook of the Redemption Chandelier: a crown of seven drops, a shank, a barbed J
    shape = [(hx, hy + 12), (hx, hy + HOOK_H - 12)]
    a = np.linspace(0, math.pi * 1.2, 16); J = [(hx - 9 + 9 * math.cos(v), hy + HOOK_H - 12 + 11 * math.sin(v)) for v in a]
    barb = [J[-1], (J[-1][0] + 1, J[-1][1] - 8)]
    crown = [(hx + 12 * math.cos(k * 2 * math.pi / 7 + t * .6), hy + 6 + 3 * math.sin(k * 2 * math.pi / 7 + t * .6)) for k in range(7)]
    shape_f = fallen(shape, t); J_f = fallen(J, t); barb_f = fallen(barb, t); crown_f = fallen(crown, t); top_f = fallen([(hx, hy)], t)[0]
    col = np.array([225, 238, 248])
    P.line(shape_f, col, 1.6, C.HOOK, 3); P.line(J_f, col, 1.6, C.HOOK, 3); P.line(barb_f, col, 1.2, C.HOOK, 2)
    for (cx_, cy_) in crown_f:
        P.line([top_f, (cx_, cy_)], col * .5, .5); P.disc(cx_, cy_ + 3, 1.8, (200, 225, 245)); P.disc(cx_, cy_ + 3, 0, None, C.HOOK, lr=2.5)
    xs_ = [p[0] for p in shape_f + J_f + crown_f]; ys_ = [p[1] for p in shape_f + J_f + crown_f]
    return dict(top=(hx, hy), tip=(hx, hy + HOOK_H), bbox=(min(xs_), min(ys_), max(xs_), max(ys_)))

def thirteenth_slot(P, t, hook, xy13):
    """the hoist's place for the thirteenth: a string from the hook's tip ending in an empty ring that swings in step with
    the held twelve, just short of the thirteenth, which swings its own way under it"""
    if hook is None or t < 18.2 or t >= 24.4: return None
    a = smooth(18.2, 19.0, t)
    psi = 2 * math.pi * F_VOICE * (t - SC['together_t'])
    tx, ty = hook['tip']
    rx = tx + 34 * math.sin(psi) * a; ry = ty + 16
    refused = math.exp(-((t - 20.5) / .12) ** 2) if 20.2 < t < 21.0 else 0.0
    col = lerp(VOICE, THREAD * 1.3, refused)
    P.line([(tx - 1, ty - 1), (rx, ry - 6)], col * .8 * a, .8)
    P.ring(rx, ry, 6, col * a, 1.4); P.ring(rx, ry, 6 + 6 * refused, col * refused, 2, layer='F')
    return (rx, ry)

# refusal cue path: from the thirteenth up through the hook, up its cable, up the voice's line to the square hole, round
# the hole's corner, and on to the Stitcher's needle (20.5 - 21.4 s)
CUE_T = (20.5, 21.4)
def cue_path(rest_tip):
    return [(ST13[0], ST13[1] - 12), (ST13[0], HOOK_STOP - HOOK_H), BRANCH, LINE_TOP,
            (HOLE2['cx'] + HOLE2['half'], HOLE2['cy'] + HOLE2['half']), rest_tip]

def along_path(path, s):
    segs = [(a, b, math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(path, path[1:])]
    total = sum(l for _, _, l in segs); d = s * total
    for a, b, l in segs:
        if d <= l: u = d / l; return (lerp(a[0], b[0], u), lerp(a[1], b[1], u)), total
        d -= l
    return path[-1], total

# ---------------- the frame ----------------
class Renderer:
    def __init__(self):
        self.trail = np.zeros((H, W, 3), np.float32); self.flow = 0.0; self.prev_car = car_x(0, 0); self.prev_xy = [None] * 13
    def frame(self, f):
        fr = FR[f]; t = fr['t']; P = Painter(); L = lockness(t)
        self.flow += (car_x(f, 0) - self.prev_car) / 60 + 0.004; self.prev_car = car_x(f, 0)
        sky_field(P, t); hill(P); river(P, t, self.flow)
        uni = math.exp(-((t - SC['together_t']) / .18) ** 2)          # the one moment of unison
        alarm = math.exp(-((t - 21.15) / .12) ** 2) if 20.9 < t < 21.5 else 0.0
        hole1(P, t, fr['hole1_open'], 1 + .5 * uni); hole2(P, fr, t, alarm)
        citadel(P, t, 0)
        places = control_tower(P, f, t, L)
        tgt = saw(P, fr, t); tip, rest_tip = stitcher(P, fr, t)
        hook = line_and_hook(P, fr, t, L)
        XY = [soul_xy(f, i) for i in range(13)]; vis = [s['visible'] for s in fr['souls']]
        for i in range(13): car(P, f, i, t, not vis[i])
        o1 = fr['hole1_open']; piv = (PIVOT[0], HOLE1['cy'] + HOLE1['ry'] * o1)
        own = [HUE[i] for i in range(12)] + [AMBER]
        cols = [lerp(HUE[i], GREY, L) * (1 - .45 * L) for i in range(12)] + [AMBER]
        out = [s['out'] for s in fr['souls']]
        # the tower gathers: a beam from its place on the dial to each soul while it is drawn up
        for i in range(12):
            if vis[i] and STROKES[i] <= t < STROKES[i] + RISE_FAST + .35:
                a = 1 - smooth(STROKES[i] + RISE_FAST, STROKES[i] + RISE_FAST + .35, t)
                P.line([places[i], XY[i]], own[i] * .55 * a, .6)
        if vis[12] and 18.0 <= t < 19.6:
            P.line([places[12], XY[12]], AMBER * .5 * (1 - smooth(19.2, 19.6, t)), .6)
        # strings from the voice's line to the twelve, while they are held (they snap at the last stitch)
        if L > 0:
            for i in range(12):
                if vis[i]: P.line([YOKE, XY[i]], VOICE * .30 * L, .5)
        for i in range(12):
            if vis[i] and out[i] > .5 and abs(XY[i][0] - COL_X) < AMP + 4: P.line([piv, XY[i]], cols[i] * .22 * out[i], .5)
        chain = [i for i in range(11, -1, -1) if vis[i] and out[i] > .9]
        for a, b in zip(chain, chain[1:]):
            P.line([XY[a], XY[b]], (cols[a] + cols[b]) * .5 * (.75 + .9 * uni), .8 + 1.2 * uni)
        # ghosts: where each held soul would be at its own rate -- large, bright, in its own colour
        if L > 0.01:
            g = [(ghost_x(t, i), ROW_Y[i]) for i in range(12)]
            for a, b in zip(range(11, 0, -1), range(10, -1, -1)): P.line([g[a], g[b]], (HUE[a] + HUE[b]) * .5 * .7 * L, 1.2)
            for i in range(12):
                P.ring(g[i][0], g[i][1], 8, HUE[i] * L, 2.5, layer='F'); P.ring(g[i][0], g[i][1], 8, HUE[i] * .6 * L, 1.2)
        slot = thirteenth_slot(P, t, hook, XY[12])
        # trails (accumulated), bodies, satellites
        for i in range(13):
            if vis[i] and self.prev_xy[i] is not None:
                inflight = i < 12 and STROKES[i] <= t < STROKES[i] + RISE_FAST       # a fast flight leaves only a faint streak
                P.dt.line([self.prev_xy[i], XY[i]], C3(cols[i], (.12 if inflight else .55) * (1 - .6 * L if i < 12 else 1)), 2 if inflight else 3)
            self.prev_xy[i] = XY[i] if vis[i] else None
        for i in range(13):
            if not vis[i]: continue
            x, y = XY[i]; ph = fr['souls'][i]['phase']; c = cols[i]
            if i < 12 and L > .5:          # held: small, grey, no halo
                P.disc(x, y, 4.5 - 1.2 * L, c); P.disc(x, y, 1.6, c * 1.3)
                P.disc(x + 9 * math.cos(ph - math.pi / 2), y + 9 * math.sin(ph - math.pi / 2), 1.2, c * .9)
                continue
            rr = 6.5 if i == 12 else 5.5
            P.disc(x, y, rr, c * .9, layer='E'); P.disc(x, y, 2.4, lerp(c, np.array([255, 255, 255.]), .6), layer='E')
            P.disc(x + 10 * math.cos(ph - math.pi / 2), y + 10 * math.sin(ph - math.pi / 2), 1.6, c, layer='F')
            if i == 12: P.ring(x, y, 10, AMBER * .8, 1, layer='F')
        for i in range(13):
            if vis[i]: P.disc(XY[i][0], XY[i][1], 0, None, C.SOUL + i, lr=7)
        # the refusal travels to the Stitcher (20.5-21.4 s): a red pulse from the thirteenth, up the hook and its cable,
        # up the voice's line to the square hole (which flashes: this one), and across to the needle
        if CUE_T[0] <= t < CUE_T[1] + .3:
            s = min(1.0, (t - CUE_T[0]) / (CUE_T[1] - CUE_T[0])); path = cue_path(rest_tip)
            head, total = along_path(path, s)
            tail = [along_path(path, max(0, s - k * .015))[0] for k in range(12)]
            fade = 1 - smooth(CUE_T[1], CUE_T[1] + .3, t)
            P.line(tail, THREAD * 1.3 * fade, 3.2); P.disc(head[0], head[1], 6.5, THREAD * 1.5 * fade, layer='F'); P.disc(head[0], head[1], 3, (255, 225, 225), layer='F')
            if t >= CUE_T[1]:
                u = (t - CUE_T[1]) / .3; P.ring(rest_tip[0], rest_tip[1], 6 + 22 * u, THREAD * 1.3 * (1 - u), 2, layer='F')
        # flashes: each stroke where the blade meets the hole; each stitch where the needle passes
        for s in STROKES:
            if s - .02 <= t < s + .4:
                u = (t - s) / .4; a = np.arange(16) * 2 * math.pi / 16
                for k in range(16): P.disc(tgt[0] + 40 * u * math.cos(a[k]), tgt[1] + 26 * u * math.sin(a[k]), 1.6 * (1 - u) + .4, WARM * (1 - u), layer='F')
        for k, s in enumerate(STITCHES):
            if s - .02 <= t < s + .35:
                u = (t - s) / .35; side = 2 * HOLE2['half']; xs_ = HOLE2['cx'] + HOLE2['half'] - (k + .5) * side / 5
                for j in range(9): P.disc(xs_, HOLE2['cy'] - HOLE2['half'] + j * side / 8, 2.2 * (1 - u) + .3, THREAD * (1.2 - u), layer='F')
        # titles (unlabelled): large enough for a phone; the credit sits in the sky, not over the river
        if t < 1.9:
            a = min(1, t / .3) * min(1, (1.9 - t) / .3)
            P.d.text((60, 44), 'THE TWO HOLES IN THE SKY', fill=C3((215, 220, 230), .9 * a), font=FONT)
        if t > 28.4:
            a = min(1, (t - 28.4) / .5)
            P.d.text((60, 40), 'SCION 06 · harmonic motion, after John Whitney', fill=C3((180, 185, 195), .8 * a), font=FONT_S)
            P.d.text((60, 78), 'drawn and synthesised in code; no outside material', fill=C3((150, 155, 165), .7 * a), font=FONT_S)
        self.debug = dict(hook=hook, slot=slot, xy13=XY[12])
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
