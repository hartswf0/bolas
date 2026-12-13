"""SCION 47 · the picture, as the sound's consequences. Reads sound-score.json and stage.py only.

Typed state per frame (`state(t)`): for every soul its rise/descent from the stroke and landing events, its phase from its
own sung beats (phase 0 on each downbeat, linear between), its viseme from its phonemes (or from the voice's while it is held),
its gaze target and blink from the events it attends to, its hand from its beat; for the Saw its blade angle from the strokes
(and the held draw-back in the silence); the holes from the stroke, carrier and stitch events; the hook from the ratchet
clicks; the Stitcher's needle from the creak and stitch events; the river from the crawl and the rev.
`draw(t)` turns that state into an RGB frame and the label mask the Meter reads.
"""
import json, os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); sys.path.insert(0, HERE)
import common as C
from stage import *
from voice import OPEN
L_SAW, L_TOWER, L_STITCHER, L_HOLE1, L_HOLE2, L_LINE, L_HOOK, L_CAR, L_SOUL = C.SAW, C.TOWER, C.STITCHER, C.HOLE1, C.HOLE2, C.LINE, C.HOOK, C.CAR, C.SOUL

SS = json.load(open(os.path.join(OUT, 'sound-score.json')))
EV = SS['events']
K2 = 2  # supersampling
rng0 = np.random.default_rng(47)

def sm(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u
def ev_kind(k): return [e for e in EV if e['kind'] == k]

STROKES = ev_kind('stroke'); STITCHES = ev_kind('stitch'); RATCHET = ev_kind('ratchet') + ev_kind('catch')
LANDING = {e['soul']: e for e in ev_kind('landing')}
SPEECH = {i: [] for i in range(13)}
for e in EV:
    if e['kind'] in ('call', 'syllable', 'breath') and 'soul' in e: SPEECH[e['soul']].append(e)
BEATS = {int(k): np.array(v['pulses']) for k, v in SS['beats'].items()}; SUBP = SS['beats']['0']['sub']
M0 = {int(k): v['m0'] for k, v in SS['beats'].items()}
RISE = {int(k): v for k, v in SS['rise'].items()}
VVIS = SS['voice_visemes']
GAP0, GAP1 = next(e for e in EV if e['kind'] == 'silence')['span']
LOCK0, LOCK1 = SS['lock']; REL = SS['release']
CATCH_T = next(e for e in EV if e['kind'] == 'catch')['t']
REV_T = next(e for e in EV if e['kind'] == 'rev')['t']

# ---------------- state ----------------
def phase(i, t):
    b = BEATS[i]; j = int(np.searchsorted(b, t, side='right')) - 1; j = max(0, min(len(b) - 2, j))
    return 2 * math.pi * (M0[i] + j + (t - b[j]) / (b[j + 1] - b[j])) / SUBP

def out_k(i, t):
    r0, r1 = RISE[i]; d0, d1 = LANDING[i]['descend']
    return sm(r0, r1, t) * (1 - sm(d0, d1, t))

def visible(i, t): return RISE[i][0] <= t < LANDING[i]['t']

def soul_pos(i, t):
    k = out_k(i, t); sx, sy = STATIONS[i] if i < 12 else THIRTEENTH
    cx = car_x(i, t); cy = ROAD_Y - 12
    ph = phase(i, t)
    x = cx + (sx - cx) * k + SWAY_PX * k * math.sin(ph)
    y = cy + (sy - cy) * k + 1.5 * k * max(0, math.cos(ph)) ** 8   # a small dip into each downbeat
    if 0 < k < 1:   # rising and falling souls arc a little, as if lifted
        y -= 18 * math.sin(math.pi * k) * (1 if i < 12 else .6)
    return x, y, k, ph

def viseme(i, t):
    if i < 12 and GAP0 <= t < GAP1 + .3: return 'M'                       # the measured silence: mouths pressed shut
    if i < 12 and LOCK0 + .5 <= t < REL: return VVIS[min(719, int(t * 24))]   # held: the voice's mouth, not their own
    for e in SPEECH[i]:
        for p, a, d in e['phonemes']:
            if a - .03 <= t < a + d - .02:
                if p == 'BREATH': return 'breath'
                from voice import VISEME
                return VISEME.get(p, 'T')
    if i == 12 and 14.5 <= t < REL: return 'M'                            # the thirteenth keeps its mouth shut to the voice
    return 'rest'

def gaze(i, t, x, y):
    """where the soul looks, as a unit vector: the sound it attends to"""
    tgt = None
    if i < 12:
        if GAP0 - .2 <= t < GAP1 + .6: tgt = (car_x(12, t), ROAD_Y)           # waiting for a thirteenth that does not come
        elif t < 13.5: tgt = (HOLE1['cx'], HOLE1['cy'] - 40)
        elif t < CATCH_T: tgt = (HOLE2['cx'], HOLE2['cy'])
        elif t < REL: tgt = soul_pos(12, t)[:2]                                # the hook stops: they look at the one it waits for
        elif t < 25.6: tgt = (x + 40 * math.sin(3 * i + t), y - 30)
        else: tgt = (car_x(i, t), ROAD_Y)
    else:
        if t < 13.5: tgt = (420, 60)
        elif t < 17.5: tgt = (HOLE2['cx'], HOLE2['cy'])
        elif t < 21.5: tgt = (420, 220) if any(abs(t - e['beat']) < .3 for e in SPEECH[12] if e['kind'] == 'syllable') else (x, HOOK_STOP - 30)
        elif t < 24.6: tgt = (HOLE2['cx'], HOLE2['cy'])
        else: tgt = (car_x(12, t), ROAD_Y)
    dx, dy = tgt[0] - x, tgt[1] - y; n = math.hypot(dx, dy) + 1e-6
    return dx / n, dy / n

def blink(i, t):
    for e in STITCHES:
        if i < 12 and e['t'] <= t < e['t'] + .1: return True                  # each stitch makes the held souls flinch
    for e in STROKES:
        if i == 12 and e['t'] <= t < e['t'] + .08: return True                # the thirteenth, in its car, hears every stroke
    if LOCK0 + .5 <= t < REL: return False                                   # held souls do not blink
    ph = (t * (0.23 + .017 * i) + .37 * i) % 1.0
    return ph < .025

def hand(i, t, ph):
    """the shape-note hand: down on the downbeat, up on the upbeat; held up in the silence"""
    if i < 12 and GAP0 - .1 <= t < GAP1 + .2: return -7.0
    c = math.cos(ph); return 7.0 * math.copysign(abs(c) ** .6, c)

def saw_angle(t):
    """degrees above the horizontal, measured from the hinge; 75 at rest, drawn back to 86, chops down to 31 on a stroke"""
    a = 75.0
    for e in STROKES:
        s = e['t']
        if s - .26 <= t < s - .04: a = lerp(75, 86, sm(s - .26, s - .06, t))
        elif s - .04 <= t < s: a = lerp(86, 31, ((t - (s - .04)) / .04) ** 2)
        elif s <= t < s + .32: a = lerp(31, 75, sm(s, s + .32, t))
    g = SS['gap']
    if g - .26 <= t < g + 1.1: a = lerp(75, 88, sm(g - .26, g - .02, t))      # the thirteenth stroke: drawn back, and held
    elif g + 1.1 <= t < g + 2.0: a = lerp(88, 75, sm(g + 1.1, g + 2.0, t))
    return a

def hole1_open(t):
    o = 0.0
    for e in STROKES:
        if t >= e['t']: o = lerp(e['hole1_open'] - .75 / 12 if e['k'] > 1 else 0.12, e['hole1_open'], sm(e['t'], e['t'] + .1, t))
    return o

def hole2_open(t):
    if t < 13.5: return 0.0, 0.0
    side = math.sqrt(sm(13.5, 14.5, t))            # the square opens from its centre over one second of dial tone
    v = 1.0
    for e in STITCHES:
        if t >= e['t']: v = lerp(e['hole2_open'] + .2, e['hole2_open'], min(1, (t - e['t']) / .08))
    return side, max(0.0, v)

def hook_depth(t):
    d = None
    for e in RATCHET:
        if t >= e['t']: d = e['depth']
    return d

def stitcher_target(t):
    """the needle's point while stitching: above the seam, through it on the stitch sound, pulled up tight"""
    S = [e['t'] for e in STITCHES]
    xs = [HOLE2['cx'] + 28 - 14 * k for k in range(5)]
    top = HOLE2['cy'] - HOLE2['half'] - 8; seam = HOLE2['cy'] + 4
    if t < S[0] - .04: return (xs[0], top)
    for k, s in enumerate(S):
        if t < s - .04: return (xs[k], top)
        if t < s: u = (t - (s - .04)) / .04; return (xs[k], lerp(top, seam, u * u))
        if t < s + .2: u = sm(s, s + .2, t); return (lerp(xs[k], xs[k] - 6, u), lerp(seam, top - 10, u))
        if k < 4 and t < S[k + 1] - .04: u = sm(s + .2, S[k + 1] - .1, t); return (lerp(xs[k] - 6, xs[k + 1], u), lerp(top - 10, top, u))
    return (xs[4] - 6, top - 10)

def ik_angles(sh, tip, l1, l2):
    dx, dy = tip[0] - sh[0], tip[1] - sh[1]; d = min(l1 + l2 - .5, max(abs(l1 - l2) + .5, math.hypot(dx, dy)))
    a = math.atan2(dy, dx); c = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d); b = math.acos(max(-1, min(1, c)))
    th1 = a + b; el = (sh[0] + l1 * math.cos(th1), sh[1] + l1 * math.sin(th1))
    return th1, math.atan2(tip[1] - el[1], tip[0] - el[0])

IDLE_ANG = (math.radians(88), math.radians(-95))      # folded against its tower: upper arm down, forearm back up
def stitcher_arm(t):
    """joint angles of the Stitcher: folded until the creak at 21.5, unfolding (ease-out) to the first stitch, stitching,
    and folding back from 25.0"""
    sh = STITCHER['shoulder']; l1, l2 = STITCHER['l1'], STITCHER['l2']
    if t < 21.5: a1, a2 = IDLE_ANG
    else:
        b1, b2 = ik_angles(sh, stitcher_target(t), l1, l2)
        if t < 21.85: u = 1 - (1 - (t - 21.5) / .35) ** 2
        elif t >= 25.0: u = 1 - sm(25.0, 26.0, t)
        else: u = 1.0
        a1 = lerp(IDLE_ANG[0], b1, u); a2 = lerp(IDLE_ANG[1], b2, u)
    el = (sh[0] + l1 * math.cos(a1), sh[1] + l1 * math.sin(a1)); tp = (el[0] + l2 * math.cos(a2), el[1] + l2 * math.sin(a2))
    return el, tp

def voice_level(t):
    if not (14.5 <= t < REL): return 0.0
    g = 1 - sum(t >= e['t'] for e in STITCHES) / 5
    return OPEN.get(VVIS[min(719, int(t * 24))], 0) * g

# ---------------- drawing ----------------
class Cv:
    def __init__(self, bg):
        self.im = bg.copy(); self.d = ImageDraw.Draw(self.im)
        self.lab = Image.new('L', (W, H), 0); self.dl = ImageDraw.Draw(self.lab)
        self.glow = Image.new('RGB', (W // 4, H // 4), 0); self.dg = ImageDraw.Draw(self.glow)
    S = staticmethod(lambda pts, s: [(x * s, y * s) for x, y in pts])
    def poly(self, pts, fill, label=0, outline=None, w=1, glow=None):
        self.d.polygon(self.S(pts, K2), fill=fill, outline=outline, width=int(w * K2) if outline else 0)
        if label: self.dl.polygon(pts, fill=label)
        if glow: self.dg.polygon(self.S(pts, .25), fill=glow)
    def ell(self, cx, cy, rx, ry, fill, label=0, glow=None, outline=None, w=1):
        self.d.ellipse([(cx - rx) * K2, (cy - ry) * K2, (cx + rx) * K2, (cy + ry) * K2], fill=fill, outline=outline, width=int(w * K2) if outline else 0)
        if label: self.dl.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=label)
        if glow: self.dg.ellipse([(cx - rx) / 4, (cy - ry) / 4, (cx + rx) / 4, (cy + ry) / 4], fill=glow)
    def line(self, pts, fill, w=1.0, label=0, glow=None, joint=True):
        self.d.line(self.S(pts, K2), fill=fill, width=max(1, int(round(w * K2))), joint='curve' if joint else None)
        if label: self.dl.line(pts, fill=label, width=max(1, int(round(w))))
        if glow: self.dg.line(self.S(pts, .25), fill=glow, width=1)

def rot(pts, c, a):
    ca, sa = math.cos(a), math.sin(a)
    return [(c[0] + (x - c[0]) * ca - (y - c[1]) * sa, c[1] + (x - c[0]) * sa + (y - c[1]) * ca) for x, y in pts]

def hill_y(x):
    xs = [0, 60, 150, 260, 430, 600, 760, 880, 960]; ys = [418, 398, 386, 348, 330, 338, 368, 408, 424]
    return float(np.interp(x, xs, ys))

def background():
    """the night over Druid Hill, the hill, the road: drawn once"""
    yy, xx = np.mgrid[0:H * K2, 0:W * K2] / K2
    top = np.array([10, 12, 34], float); mid = np.array([38, 30, 70], float); hor = np.array([92, 58, 84], float)
    u = np.clip(yy / 420, 0, 1)[..., None]
    sky = np.where(u < .6, top + (mid - top) * (u / .6), mid + (hor - mid) * ((u - .6) / .4))
    cl = np.asarray(Image.fromarray((rng0.random((27, 48)) * 255).astype(np.uint8)).resize((W * K2, H * K2), Image.BICUBIC)).astype(float) / 255
    sky = sky * (0.88 + .22 * cl[..., None])
    im = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for _ in range(170):
        x, y = rng0.uniform(0, W), rng0.uniform(0, 300); r = rng0.uniform(.4, 1.1); b = int(rng0.uniform(120, 230))
        d.ellipse([(x - r) * K2, (y - r) * K2, (x + r) * K2, (y + r) * K2], fill=(b, b, min(255, b + 20)))
    hx = np.linspace(0, W, 97); hill = [(x * K2, hill_y(x) * K2 + 3 * math.sin(x * .07) + 2 * math.sin(x * .23)) for x in hx]
    d.polygon(hill + [(W * K2, 470 * K2), (0, 470 * K2)], fill=(14, 14, 22))
    # far ridge and trees as a ragged line just under the crest
    for x in range(0, W, 3):
        y = hill_y(x) + 4; h = 4 + 5 * abs(math.sin(x * .31)) + 3 * abs(math.sin(x * .07))
        d.line([(x * K2, y * K2), (x * K2, (y - h) * K2)], fill=(18, 18, 28), width=2 * K2)
    d.rectangle([0, 470 * K2, W * K2, H * K2], fill=(20, 19, 26))
    d.rectangle([0, 474 * K2, W * K2, 504 * K2], fill=(34, 33, 40))
    for x in range(0, W, 40): d.line([(x * K2, 489 * K2), ((x + 18) * K2, 489 * K2)], fill=(84, 80, 70), width=K2)
    d.line([(0, 474 * K2), (W * K2, 474 * K2)], fill=(60, 58, 64), width=K2); d.line([(0, 504 * K2), (W * K2, 504 * K2)], fill=(52, 50, 58), width=K2)
    return im

def lattice(cv, x0, base, top, wb, wt, label, col=(30, 28, 36), hi=(90, 84, 96)):
    L = [(x0 - wb, base), (x0 - wt, top)]; R = [(x0 + wb, base), (x0 + wt, top)]
    cv.poly([L[0], L[1], R[1], R[0]], None, label)
    cv.line([L[0], L[1]], col, 3); cv.line([R[0], R[1]], col, 3)
    n = max(3, int((base - top) / 22))
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        a = (lerp(L[0][0], L[1][0], u0), lerp(base, top, u0)); b = (lerp(R[0][0], R[1][0], u1), lerp(base, top, u1))
        c = (lerp(R[0][0], R[1][0], u0), lerp(base, top, u0)); d = (lerp(L[0][0], L[1][0], u1), lerp(base, top, u1))
        cv.line([a, b], col, 1.6); cv.line([c, d], col, 1.6); cv.line([a, c], col, 1.2)
    cv.line([(x0 + wb - 1, base), (x0 + wt - 1, top)], hi, .8)   # rim light from the holes

def hook_shape(cx, bot):
    """a J-hook: shank from the line down, a curve, a barbed point; returns polyline points"""
    pts = [(cx, bot - 34), (cx, bot - 13)]
    for a in np.linspace(math.pi, 2 * math.pi + .9, 14): pts.append((cx + 9 + 9 * math.cos(a), bot - 9 + 9 * math.sin(a)))
    return pts

SHAPE_PTS = {
    'fa': [(0, -1.05), (1.0, .82), (-1.0, .82)], 'la': [(-.78, -1), (.78, -1), (.78, 1), (-.78, 1)],
    'mi': [(0, -1.12), (.95, 0), (0, 1.12), (-.95, 0)], 'do': [(0, -1.12), (.92, -.38), (.92, 1), (-.92, 1), (-.92, -.38)]}
SOUL_COL = {'fa': (246, 226, 190), 'sol': (222, 242, 214), 'la': (214, 228, 250), 'mi': (248, 214, 222), 'do': (255, 236, 160)}

def mouth(cv, cx, cy, R, vis, a, col=(40, 24, 34)):
    """the viseme sprite set, drawn in the head's frame (rotation a)"""
    s = R / 13.0
    def P(pts): return rot([(cx + x * s, cy + y * s) for x, y in pts], (cx, cy), a)
    if vis in ('rest',): cv.line(P([(-3, 0), (3, 0)]), col, 1.2 * s)
    elif vis == 'M': cv.line(P([(-3.6, 0), (3.6, 0)]), col, 2.0 * s)
    elif vis == 'F': cv.poly(P([(-3.5, -1), (3.5, -1), (3, 1.2), (-3, 1.2)]), col); cv.line(P([(-3, -1), (3, -1)]), (250, 250, 250), .8 * s)
    elif vis == 'TH': cv.poly(P([(-3.4, -1.3), (3.4, -1.3), (3, 1.6), (-3, 1.6)]), col); cv.ell(*P([(0, .6)])[0], 1.4 * s, .8 * s, (200, 90, 100))
    elif vis == 'T': cv.ell(*P([(0, 0)])[0], 3.6 * s, 1.5 * s, col)
    elif vis == 'E': cv.ell(*P([(0, 0)])[0], 4.6 * s, 1.9 * s, col)
    elif vis == 'O': cv.ell(*P([(0, .3)])[0], 2.4 * s, 3.0 * s, col)
    elif vis == 'A': cv.ell(*P([(0, .8)])[0], 3.6 * s, 3.8 * s, col)
    elif vis == 'breath': cv.ell(*P([(0, .3)])[0], 1.7 * s, 2.0 * s, col)

def draw_soul(cv, i, t, R=13.0, at=None, label=True, big=False):
    x, y, k, ph = soul_pos(i, t) if at is None else at
    shape = SHAPES[i % 4] if i < 12 else 'do'; col = SOUL_COL[shape]
    held = i < 12 and LOCK0 <= t < REL
    if held:   # the square hole's cold light takes them over as they lock
        w = sm(LOCK0, LOCK1, t) * (1 - sm(REL, REL + .4, t)); col = tuple(int(lerp(c, d, .55 * w)) for c, d in zip(col, (170, 200, 255)))
    lab = (L_SOUL + i) if label else 0
    vel = math.cos(ph) * k
    tilt = math.radians(7 * vel) if i < 12 or not big else math.radians(6 * vel)
    tail = [(x - .72 * R, y + .6 * R), (x + .72 * R, y + .6 * R), (x - 4 * vel * R / 13, y + 2.4 * R)]
    tc = tuple(int(c * .62) for c in col)
    cv.poly(tail, tc, lab, glow=tuple(int(c * .25) for c in col))
    hy = hand(i, t, ph) * R / 13
    if i == 12 and not big: hy = min(hy, 4)   # the thirteenth's hand stays low (below the hook)
    shp = (x + .55 * R, y + .75 * R); hd = (x + 1.3 * R, y + .75 * R + hy)
    cv.line([shp, hd], tc, 1.6 * R / 13, lab); cv.ell(hd[0], hd[1], .24 * R, .24 * R, col, lab)
    if shape == 'sol': cv.ell(x, y, .86 * R, R, col, lab, glow=tuple(int(c * .45) for c in col))
    else: cv.poly(rot([(x + px * R, y + py * R) for px, py in SHAPE_PTS[shape]], (x, y), tilt), col, lab, glow=tuple(int(c * .45) for c in col))
    # face
    gx, gy = gaze(i, t, *soul_pos(i, t)[:2]); ey = y - .12 * R
    for sgn in (-1, 1):
        ex, eyy = rot([(x + sgn * .36 * R, ey)], (x, y), tilt)[0]
        if blink(i, t): cv.line([(ex - .17 * R, eyy), (ex + .17 * R, eyy)], (40, 30, 40), max(1, .1 * R))
        else:
            if big: cv.ell(ex, eyy, .2 * R, .2 * R, (250, 250, 245))
            cv.ell(ex + gx * .08 * R, eyy + gy * .08 * R, .12 * R if big else .15 * R, .12 * R if big else .15 * R, (30, 22, 36))
    mx, my = rot([(x, y + .42 * R)], (x, y), tilt)[0]
    mouth(cv, mx, my, R, viseme(i, t), tilt)
    return x, y

def draw_car(cv, i, t):
    x = car_x(i, t); y = ROAD_Y; home = not (visible(i, t) and out_k(i, t) > .02)
    body = [(x - 23, y + 4), (x - 23, y - 5), (x - 14, y - 7), (x - 9, y - 15), (x + 9, y - 15), (x + 15, y - 7), (x + 23, y - 5), (x + 23, y + 4)]
    cv.poly(body, (64, 66, 84), L_CAR + i, outline=(120, 122, 140), w=.7)
    win = (236, 214, 150) if home else (40, 40, 52)
    cv.poly([(x - 7, y - 13), (x + 7, y - 13), (x + 12, y - 7), (x - 12, y - 7)], win, glow=(70, 60, 30) if home else None)
    cv.ell(x - 13, y + 5, 3.4, 3.4, (12, 12, 14)); cv.ell(x + 13, y + 5, 3.4, 3.4, (12, 12, 14))
    cv.ell(x + 23, y - 1, 2.0, 1.6, (255, 240, 200), glow=(160, 140, 90)); cv.ell(x - 23, y - 1, 1.6, 1.4, (220, 40, 40), glow=(90, 10, 10))

BG = background()
CRACKS = []
for e in STROKES:
    r = np.random.default_rng(100 + e['k']); pts = []
    a = r.uniform(-2.4, 2.4); x, y = 0.0, 0.0
    for _ in range(9): a += r.normal(0, .5); x += 7 * math.cos(a); y += 7 * math.sin(a); pts.append((x, y))
    CRACKS.append((e['t'], r.uniform(0, 2 * math.pi), pts))
RAG = np.random.default_rng(7).normal(0, 1, 64)

def frame(t):
    cv = Cv(BG)
    # ---- the first hole: torn open from the point where the blade strikes, wider with every stroke
    o = hole1_open(t)
    if o > 0:
        rx = HOLE1['rx'] * o; ry = HOLE1['ry'] * (.35 + .65 * o); cx = HOLE1['cx'] - HOLE1['rx'] + rx; cy = HOLE1['cy']
        flash = 0.0
        for e in STROKES: flash = max(flash, math.exp(-max(0, t - e['t']) / .12) if t >= e['t'] else 0)
        uni = math.exp(-abs(t - 11.0) / .15)
        pts = []
        for k in range(64):
            a = 2 * math.pi * k / 64; rr = 1 + .022 * RAG[k] + .05 * math.sin(3 * a + 1) + .035 * math.sin(5 * a + 2 + .15 * t) + .02 * math.sin(9 * a + .4 * t)
            pts.append((cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a)))
        base = np.array([255, 226, 170]); edge = np.array([214, 132, 112])
        g = 1 + .25 * flash + .3 * uni
        cv.poly(pts, tuple(int(min(255, c * .9 * g)) for c in edge), L_HOLE1, glow=tuple(int(min(255, c * .8 * g)) for c in edge))
        for s, c in [(1 - .1 * j, edge + (base - edge) * (j / 6) ** .7) for j in range(1, 7)] + [(.3, np.array([255, 248, 226])), (.16, np.array([255, 253, 244]))]:
            cv.poly([(cx + (px - cx) * s, cy + (py - cy) * s + 4 * (1 - s)) for px, py in pts], tuple(int(min(255, v * g)) for v in c))
        for (ts, ang, cp) in CRACKS:
            if t < ts: continue
            a = math.exp(-(t - ts) / .25); col = tuple(int(lerp(120, 255, a) * f) for f in (1, .82, .6))
            sx0 = HOLE1['cx'] - HOLE1['rx'] + 2; sy0 = HOLE1['cy'] + 8
            q = [(sx0 + px * 1.6, sy0 + py) for px, py in cp]
            cv.line([(sx0, sy0)] + q, col, .8 + a, glow=(int(120 * a), int(90 * a), int(40 * a)) if a > .05 else None)
    # ---- the second hole: square, higher; its light follows the voice; the stitches close it like a mouth
    side, v = hole2_open(t); c2 = HOLE2['cx'], HOLE2['cy']; hf = HOLE2['half'] * side
    if side > 0 or t >= 13.5:
        vl = voice_level(t)
        if side > 0 and v > 0:
            hh = hf * v
            cv.poly([(c2[0] - hf, c2[1] - hh), (c2[0] + hf, c2[1] - hh), (c2[0] + hf, c2[1] + hh), (c2[0] - hf, c2[1] + hh)],
                    tuple(int(min(255, c)) for c in (150 + 80 * vl, 190 + 60 * vl, 255)), L_HOLE2, glow=(int(60 + 80 * vl), int(90 + 80 * vl), 160))
            cv.poly([(c2[0] - hf * .6, c2[1] - hh * .6), (c2[0] + hf * .6, c2[1] - hh * .6), (c2[0] + hf * .6, c2[1] + hh * .6), (c2[0] - hf * .6, c2[1] + hh * .6)],
                    tuple(int(min(255, c)) for c in (215 + 40 * vl, 232 + 23 * vl, 255)))
        if side > 0:   # the closed lips of sky, top and bottom, and the frame
            hh = hf * v; skin = (24, 22, 46)
            if v < 1 and t < REL + 1.2:
                cv.poly([(c2[0] - hf, c2[1] - hf), (c2[0] + hf, c2[1] - hf), (c2[0] + hf, c2[1] - hh), (c2[0] - hf, c2[1] - hh)], skin)
                cv.poly([(c2[0] - hf, c2[1] + hh), (c2[0] + hf, c2[1] + hh), (c2[0] + hf, c2[1] + hf), (c2[0] - hf, c2[1] + hf)], skin)
            fr_a = 1 - sm(REL, REL + 1.2, t)   # once it is shut, its frame fades; the stitches stay as a scar
            if fr_a > 0: cv.line([(c2[0] - hf, c2[1] - hf), (c2[0] + hf, c2[1] - hf), (c2[0] + hf, c2[1] + hf), (c2[0] - hf, c2[1] + hf), (c2[0] - hf, c2[1] - hf)], tuple(int(lerp(b_, c_, fr_a)) for b_, c_ in zip((34, 30, 60), (120, 140, 190))), 1.2)
        for e in STITCHES:   # the stitches: red thread crossing the seam, one X per stitch, staying after the hole is shut
            if t < e['t']: continue
            k = e['k'] - 1; xk = HOLE2['cx'] + 28 - 14 * k; a = min(1, (t - e['t']) / .08); fade = 1 - .6 * sm(26, 30, t)
            col = (int(220 * fade), int(50 * fade), int(60 * fade))
            cv.line([(xk - 5, c2[1] - 9 * a), (xk + 5, c2[1] + 9 * a)], col, 1.6); cv.line([(xk + 5, c2[1] - 9 * a), (xk - 5, c2[1] + 9 * a)], col, 1.6)
            if k > 0: cv.line([(xk + 5, c2[1] - 9), (xk + 14 - 5, c2[1] + 9)], col, .8)
        if t >= REL:
            cv.line([(c2[0] - HOLE2['half'], c2[1]), (c2[0] + HOLE2['half'], c2[1])], (int(120 * (1 - .6 * sm(26, 30, t))), 40, 50), 1.0)
    # ---- towers
    lattice(cv, SAW['x'], SAW['base'], SAW['top'], 22, 6, L_SAW)
    lattice(cv, TOWER['x'], TOWER['base'], TOWER['top'], 16, 5, L_TOWER)
    cv.ell(TOWER['x'], TOWER['top'] - 6, 22, 6, None, L_TOWER, outline=(100, 92, 110), w=1.6)          # the gathering ring
    beacon = max([math.exp(-max(0, t - e['t']) / .3) for e in STROKES if t >= e['t']] + [0])
    cv.ell(TOWER['x'], TOWER['top'] - 2, 3, 3, (int(120 + 135 * beacon), int(60 + 80 * beacon), 50), L_TOWER, glow=(int(140 * beacon), int(70 * beacon), 20))
    lattice(cv, STITCHER['x'], STITCHER['base'], STITCHER['top'], 20, 6, L_STITCHER)
    # the Saw's blade: hinged at the top of its tower; a toothed edge on the striking side
    a = math.radians(saw_angle(t)); hx, hy = SAW['hinge']; L_ = 181
    tip = (hx + L_ * math.cos(a), hy - L_ * math.sin(a)); nx, ny = math.sin(a), math.cos(a)
    blade = [(hx - 3 * nx, hy - 3 * ny), (tip[0] - 2 * nx, tip[1] - 2 * ny), (tip[0] + 6 * nx, tip[1] + 6 * ny), (hx + 9 * nx, hy + 9 * ny)]
    cv.poly(blade, (52, 50, 60), L_SAW, outline=(130, 124, 140), w=.8)
    teeth = []
    for k in range(22):
        u = (k + .5) / 22; bx, by = lerp(hx + 9 * nx, tip[0] + 6 * nx, u), lerp(hy + 9 * ny, tip[1] + 6 * ny, u)
        teeth += [(bx, by), (bx + 4 * nx + 2 * math.cos(a), by + 4 * ny - 2 * math.sin(a))]
    cv.line(teeth, (150, 144, 160), .9, L_SAW)
    cv.ell(hx, hy, 5, 5, (70, 66, 80), L_SAW)
    # the Stitcher's arm and needle
    sh = STITCHER['shoulder']; el, tp = stitcher_arm(t)
    cv.line([sh, el], (40, 38, 50), 6, L_STITCHER); cv.line([el, tp], (40, 38, 50), 4, L_STITCHER)
    cv.line([sh, el], (110, 104, 120), 1); cv.line([el, tp], (110, 104, 120), 1)
    cv.ell(el[0], el[1], 4.5, 4.5, (60, 56, 70), L_STITCHER)
    ndl = (tp[0], tp[1] + 10) if t >= 21.9 else (tp[0] + 4, tp[1] + 10)
    cv.line([tp, ndl], (220, 220, 230), 1.4, L_STITCHER)
    if 21.9 <= t < 25.5:   # the red thread from the needle's eye to the last stitch
        done = [e for e in STITCHES if t >= e['t']]
        if done: k = done[-1]['k'] - 1; cv.line([(HOLE2['cx'] + 28 - 14 * k + 5, HOLE2['cy'] - 9), tp], (200, 50, 60), .7)
    # ---- the line, the strings and the hook
    lt = HOLE2['cy'] + HOLE2['half'] * max(side, .01) * max(v, 0)
    d = hook_depth(t); hook_bot = None
    fall = .5 * 1700 * (t - REL) ** 2 if t >= REL else 0.0
    if 14.5 <= t < 25.0:
        lo = HOLE2['cy'] + HOLE2['half'] + 150 * sm(14.5, 15.0, t)
        if d is not None: hook_bot = HOOK_TOP0 + 30 + d * (HOOK_STOP - HOOK_TOP0 - 30); lo = hook_bot - 30
        top_y = lt if t < REL else HOLE2['cy'] + fall
        vl = voice_level(t); lc = (int(150 + 100 * vl), int(180 + 70 * vl), 255)
        if t < REL:
            cv.line([(HOLE2['cx'], top_y), (HOLE2['cx'], lo + fall)], lc, 1.6, L_LINE, glow=(int(40 + 90 * vl), int(60 + 90 * vl), 140))
        else:   # slack: the line hangs in loops and drops
            pts = [(HOLE2['cx'] + 10 * math.sin(u * 9) * min(1, (t - REL) / .2), lerp(top_y, lo + fall, u)) for u in np.linspace(0, 1, 20)]
            cv.line(pts, (140, 150, 190), 1.4, L_LINE)
        # strings from the line to each of the twelve while they are held
        if LOCK0 <= t < REL + .45:
            j = (JUNCTION[0], min(JUNCTION[1], lo) + fall)
            for i in range(12):
                g = sm(LOCK0 + .07 * i, LOCK0 + .3 + .07 * i, t)
                if g <= 0: continue
                sx_, sy_ = soul_pos(i, t)[:2]; end = (sx_, sy_ - 13)
                if t >= REL: end = (lerp(end[0], j[0], sm(REL, REL + .45, t)), end[1] + fall)
                e2 = (lerp(j[0], end[0], g), lerp(j[1], end[1], g))
                cv.line([j, e2], (120, 150, 210), .9, L_LINE)
        if hook_bot is not None:
            hp = hook_shape(HOLE2['cx'], hook_bot + fall)
            cv.line(hp, (40, 36, 44), 4.2, L_HOOK); cv.line(hp, (190, 180, 160), 1.4)
    # ---- the river
    for i in range(13): draw_car(cv, i, t)
    # ---- the souls (trails first, then the souls)
    for i in range(13):
        if not visible(i, t): continue
        x, y, k, ph = soul_pos(i, t)
        if 0 < k < 1:
            cv.dg.line([(x / 4, y / 4), (car_x(i, t) / 4, (ROAD_Y - 12) / 4)], fill=(50, 46, 34), width=2)
    for i in range(13):
        if visible(i, t): draw_soul(cv, i, t, R=13.0 if i < 12 else 14.0)
    inset(cv, t)
    return cv

def inset(cv, t):
    """the listener: an oval portrait of the thirteenth, from just before the empty slot to its return. Not part of the
    measured geography (no labels): a close-up the film cuts into a corner, as a portrait medallion."""
    a = sm(7.3, 7.9, t) * (1 - sm(27.6, 28.3, t))
    if a <= 0: return
    cx, cy, rx, ry = 640, 66, 50, 58
    d = cv.d; bb = [(cx - rx) * K2, (cy - ry) * K2, (cx + rx) * K2, (cy + ry) * K2]
    inner = (int(26 * a + 12 * (1 - a)), int(24 * a + 12 * (1 - a)), int(40 * a + 30 * (1 - a)))
    if 18.0 <= t < 26.9:   # out of the car: the sky behind it, the hook above when it is there
        inner = (int(40 * a), int(36 * a), int(70 * a))
    d.ellipse([b - 5 * K2 if k < 2 else b + 5 * K2 for k, b in enumerate(bb)], fill=(int(30 * a), int(26 * a), int(30 * a)), outline=(int(150 * a), int(124 * a), int(70 * a)), width=K2)
    d.ellipse(bb, fill=inner, outline=(int(200 * a), int(170 * a), int(100 * a)), width=2 * K2)
    if a < .5: return
    if t < 18.0 or t >= 26.9:   # inside the car: the windscreen frame and the dash glow
        d.line([((cx - 36) * K2, (cy - 34) * K2), ((cx + 36) * K2, (cy - 34) * K2)], fill=(70, 70, 86), width=3 * K2)
        d.line([((cx - 36) * K2, (cy - 34) * K2), ((cx - 44) * K2, (cy + 30) * K2)], fill=(70, 70, 86), width=3 * K2)
        d.line([((cx + 36) * K2, (cy - 34) * K2), ((cx + 44) * K2, (cy + 30) * K2)], fill=(70, 70, 86), width=3 * K2)
    elif hook_depth(t) is not None and t < 25.0:
        hb = cy - 48 + 16 * (hook_depth(t) or 0)
        hp = [(cx + (px - HOLE2['cx']) * 1.2, hb + (py - 0) * 1.2) for px, py in hook_shape(HOLE2['cx'], 0)]
        d.line([(p[0] * K2, p[1] * K2) for p in hp], fill=(190, 180, 160), width=3 * K2)
        d.line([(cx * K2, (cy - ry + 4) * K2), (cx * K2, (hb - 34) * K2)], fill=(150, 170, 220), width=K2)
    ph = phase(12, t) if t >= 18.0 else 0.0
    sway = 5 * math.sin(ph) if 18.0 <= t < 26.9 else 0.0
    bx = cx + sway; by = cy - 6 + (0 if 18.0 <= t else 2 * math.sin(t * 1.3))
    if 17.78 <= t < 18.1: by -= 4 * sm(17.78, 18.08, t)          # the breath lifts it
    draw_soul(cv, 12, t, R=22.0, at=(bx, by, 1.0 if t >= 18.0 else 0.0, ph), label=False, big=True)

_yy, _xx = np.mgrid[0:H, 0:W]
VIG = (1 - .38 * (((_xx - W / 2) / (W * .62)) ** 2 + ((_yy - H / 2) / (H * .7)) ** 2)).clip(.55, 1)[..., None].astype(np.float32)
GRAIN = np.random.default_rng(1919).normal(0, 2.6, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.float32)
def compose(cv, grain_rng=None):
    """downsample the supersampled frame, add the light (two blurs of the glow layer), vignette and a fixed grain"""
    rgb = np.asarray(cv.im.resize((W, H), Image.LANCZOS)).astype(np.float32)
    g = cv.glow.filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BILINEAR)
    g2 = cv.glow.filter(ImageFilter.GaussianBlur(14)).resize((W, H), Image.BILINEAR)
    rgb = rgb + .55 * np.asarray(g).astype(np.float32) + .7 * np.asarray(g2).astype(np.float32)
    rgb = rgb * VIG + GRAIN   # a fixed grain, like the tooth of the paper: it does not boil
    return np.clip(rgb, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    import sys as _s
    ts = [float(a) for a in _s.argv[1:]] or [3.4, 9.2, 11.0, 16.8, 20.6, 22.4]
    ims = [Image.fromarray(compose(frame(tt), np.random.default_rng(0))) for tt in ts]
    cols = 2; rows = (len(ims) + 1) // 2; sh = Image.new('RGB', (cols * W, rows * H))
    for k, im in enumerate(ims): sh.paste(im, ((k % cols) * W, (k // cols) * H))
    sh.save(os.path.join(HERE, 'out', 'preview.png'))
