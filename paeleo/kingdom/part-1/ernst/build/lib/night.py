"""Kingdom I · Ernst. The night page: one paper, one black ink and one rust ink, under a night wash that light removes.

A frame is built in four layers, all 540 x 960 float32:
  P    the printed page (1 = paper, 0 = full ink), as in the pilot
  R    the share of each pixel's ink printed in rust (the iron, the red clay)
  N    the night: a blue-black wash laid over the print (0 = none); the sky's wash is thinner than the ground's
  L    light (0..1): headlights, the forge, sparks, the star. Light lifts the wash and warms the paper. In this film light
       is the motif that changes function: the headlights that see, the beam over the empty place, the star that watches.
The stage is the held scene's, in its own pixels (score STAGE x 960 / x 540): the hill's crest, the road, the figures'
feet at ground_y. A View (cx, cy, z) shows part of it larger; everything is drawn through view.p() and view.s."""
import math, functools, numpy as np
from PIL import Image
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
import engrave as E
import frag as F

W, H = 960, 540
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
PAPER = np.array([238, 229, 208], np.float32); INK = np.array([24, 18, 16], np.float32)
RUST = np.array([128, 58, 28], np.float32); NIGHT = np.array([14, 17, 30], np.float32)
LAMP = np.array([255, 236, 188], np.float32)
GROUND_Y = .72 * H; ROAD_Y = .88 * H
ROAD_TOP, ROAD_BOT = 452.0, 497.0
_r = np.random.default_rng(1989)
GRAIN = (E.smooth_noise((H, W), 2, _r, 2) * .018 + E.smooth_noise((H, W), 40, _r, 2) * .02).astype(np.float32)
_v = np.hypot((XX - W / 2) / (W * .62), (YY - H / 2) / (H * .62))
VIGNETTE = np.clip(1.02 - .22 * _v ** 3, .76, 1.02).astype(np.float32)


class View:
    def __init__(self, cx=W / 2, cy=H / 2, z=1.0):
        self.cx, self.cy, self.z = cx, cy, z
        self.s = z

    def p(self, x, y): return (x - self.cx) * self.z + W / 2, (y - self.cy) * self.z + H / 2

    def inv(self, X, Y): return (X - W / 2) / self.z + self.cx, (Y - H / 2) / self.z + self.cy


IDENT = View()


# ------------------------------------------------------------------ the ground of the page, at 2x, built once
def crest(x):
    xs = [0, 140, 330, 520, 700, 860, 960]; ys = [376, 366, 372, 368, 374, 366, 372]
    return PchipInterpolator(xs, ys)(x)


@functools.lru_cache(None)
def canvas2():
    """(P, R, N) of the stage at 2x (1920 x 1080), in stage pixels x 2: Doré's night sky, the red-clay rise (Doré's
    plain printed in rust), the bank, a chain fence on leaning stakes at the road's edge, the road, the verge"""
    S = 2; w, h = W * S, H * S
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.asarray(F.plate('sky_night'), np.float32) / 255
    l, hh = np.percentile(a, 1), np.percentile(a, 99.5); a = np.clip((a - l) / (hh - l), 0, 1)
    sky = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w, 800), Image.LANCZOS), np.float32) / 255
    P = np.ones((h, w), np.float32); R = np.zeros_like(P); N = np.zeros_like(P)
    P[:800] = sky; P[800:] = sky[-1:]
    top = crest(np.arange(w) / S) * S
    hill = yy >= top[None, :]
    g = np.asarray(F.plate('ground'), np.float32) / 255
    l, hh = np.percentile(g, 1), np.percentile(g, 99.5); g = np.clip((g - l) / (hh - l), 0, 1)
    gr = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w, int(g.shape[0] * w / g.shape[1])), Image.LANCZOS), np.float32) / 255
    gfull = np.ones((h, w), np.float32); y0 = int(top.min()) - 4
    n = min(h - y0, gr.shape[0]); gfull[y0:y0 + n] = gr[:n]; gfull[y0 + n:] = np.concatenate([gr[::-1], gr])[:h - y0 - n] if h - y0 - n > 0 else gfull[y0 + n:]
    clay = .18 + .62 * (1 - gfull)
    P[hill] = 1 - clay[hill]; R[hill] = .85
    # the bank: the rise falls to the road; denser hatching toward the road
    bank = hill & (yy > 430 * S) & (yy < ROAD_TOP * S)
    hb = E.hatch(np.full((h, w), .45, np.float32), 62, 3.2 * S, xx=xx, yy=yy)
    P[bank] = np.minimum(P[bank], 1 - hb[bank] * .6)
    # the road: the engraver's ruling, dense
    road = (yy >= ROAD_TOP * S) & (yy < ROAD_BOT * S)
    ph = yy % (2.6 * S); d = np.minimum(ph, 2.6 * S - ph)
    rule = np.clip(.75 * 2.6 * S / 2 + .5 - d, 0, 1)
    P[road] = 1 - (.35 + .55 * rule[road]); R[road] = 0
    # the dashes of the centre line
    dash = road & (np.abs(yy - (ROAD_TOP + ROAD_BOT) / 2 * S) < 1.2 * S) & (((xx / S) % 46) < 22)
    P[dash] = .85
    verge = yy >= ROAD_BOT * S
    vt = E.hatch(np.full((h, w), .3, np.float32), -70, 3.6 * S, xx=xx, yy=yy)
    P[verge] = 1 - (.25 + .5 * vt[verge]); R[verge] = .35
    # the hill's crest, drawn, and grass ticks
    rng = np.random.default_rng(11)
    crest_m = np.zeros((h, w), np.float32)
    ticks = []
    for x in range(0, w, 5):
        if rng.random() < .5: ticks.append([(x, top[x] + rng.uniform(-1, 6)), (x + rng.uniform(-5, 5), top[x] - rng.uniform(6, 15))])
    im = Image.new('L', (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    for t in ticks: d.line(t, fill=255, width=2)
    d.line(list(zip(range(0, w, 4), top[::4])), fill=255, width=3)
    # Ashton's road edge: a low chain slung between leaning iron stakes, the road right behind it
    stakes = []
    for k, x in enumerate(np.arange(20, W, 52)):
        lean = rng.uniform(-6, 6); b = (x * S, (ROAD_TOP - 2) * S); t_ = ((x + lean) * S, (ROAD_TOP - 30) * S)
        d.line([b, t_], fill=255, width=4); stakes.append(t_)
    for p0, p1 in zip(stakes[:-1], stakes[1:]):
        pts = [(p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u + 14 * S * math.sin(math.pi * u) + 4) for u in np.linspace(0, 1, 24)]
        for q0, q1 in zip(pts[:-1:2], pts[1::2]): d.line([q0, q1], fill=255, width=3)
    lines = np.asarray(im, np.float32) / 255
    P = np.minimum(P, 1 - lines * .95); R = R * (1 - lines)
    # the night: thinner over the sky, thick on the ground
    N[:] = .5; N[hill] = .68; N[road] = .78; N[verge] = .8
    return P.astype(np.float32), R.astype(np.float32), N.astype(np.float32)


_vcache = {}


def background(view=IDENT):
    key = (round(view.cx, 1), round(view.cy, 1), round(view.z, 3))
    if key in _vcache: return [a.copy() for a in _vcache[key]]
    P2, R2, N2 = canvas2()
    out = []
    for a in (P2, R2, N2):
        if abs(view.z - 1) < 1e-3 and abs(view.cx - W / 2) < .01 and abs(view.cy - H / 2) < .01:
            out.append(np.asarray(Image.fromarray(a).resize((W, H), Image.LANCZOS), np.float32))
        else:
            x0, y0 = view.inv(0, 0); x1, y1 = view.inv(W, H)
            box = (x0 * 2, y0 * 2, x1 * 2, y1 * 2)
            out.append(np.asarray(Image.fromarray(a).transform((W, H), Image.EXTENT, box, Image.BILINEAR), np.float32))
    if len(_vcache) > 40: _vcache.clear()
    _vcache[key] = out
    return [a.copy() for a in out]


class Page:
    def __init__(self, view=IDENT, bg=True):
        self.view = view
        if bg: self.P, self.R, self.N = background(view)
        else:
            self.P = np.ones((H, W), np.float32); self.R = np.zeros((H, W), np.float32); self.N = np.zeros((H, W), np.float32)
        self.L = np.zeros((H, W), np.float32)
        self.lab = np.zeros((H, W), np.uint8)

    def rgb(self, warm=1.0):
        v = np.clip(self.P + GRAIN, 0, 1) ** 1.1
        ink = INK[None, None, :] * (1 - self.R[..., None]) + RUST[None, None, :] * self.R[..., None]
        day = ink + (PAPER - ink) * v[..., None]
        L = np.clip(self.L, 0, 1)[..., None]
        lit = day * (1 - .35 * L * warm) + day * (LAMP / 255) * (.35 * L * warm)
        lit = lit + (LAMP - lit) * np.clip(self.L - 1, 0, 1)[..., None] * .8          # over-bright: glare
        wash = (self.N * (1 - np.clip(self.L, 0, 1)))[..., None]
        out = lit * (1 - wash) + NIGHT * wash
        return np.clip(out * VIGNETTE[..., None], 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ light
def beam_field(bx_px, view=IDENT, src_y=ROAD_Y - 4, half=.055 * W, top=175.0, strength=1.0):
    """a car's headlights thrown up the bank onto the hill: a cone from the lamp at (bx, road) widening upward, ruled
    with rays as an engraver rules light. Returns L (0..1) in view pixels."""
    X, Y = view.inv(XX, YY)
    up = np.clip((src_y - Y) / (src_y - top), 0, 1.2)
    hw = half * (.3 + .7 * np.clip(up, 0, 1) ** .7) + 2
    dx = X - bx_px
    core = np.clip(1.15 - (np.abs(dx) / hw) ** 1.5, 0, 1)
    core = core * np.clip((src_y + 6 - Y) / 10, 0, 1) * np.clip((Y - top + 30) / 60, 0, 1)
    fall = .55 + .45 * np.clip(1 - up * .6, 0, 1)
    ang = np.arctan2(dx, np.maximum(src_y - Y, 1))
    rays = .78 + .22 * (np.cos(ang * 140) > -.2)
    glow = np.exp(-((X - bx_px) ** 2 + (Y - src_y) ** 2) / (2 * 26 ** 2))
    return np.clip((core * fall * rays + glow * .9) * strength, 0, 1.6).astype(np.float32)


def spot(x, y, r, view=IDENT, k=1.0):
    X, Y = view.p(x, y); rr = r * view.z
    return (k * np.exp(-((XX - X) ** 2 + (YY - Y) ** 2) / (2 * rr * rr))).astype(np.float32)


def car(pg, x, lamp=True, view=IDENT, y=ROAD_Y + 6, w=70, dirn=1, k=1.0):
    """a car on the road at night: a dark body (the swarm's drawing, hatched) and its lamps, glaring"""
    X, Y = view.p(x, y); s = view.z; ww = w * s; hh = 22 * s
    body = (np.abs(XX - X) < ww / 2) & (YY > Y - hh * .55) & (YY < Y)
    cab = (np.abs(XX - (X - dirn * ww * .08)) < ww * .26) & (YY > Y - hh) & (YY <= Y - hh * .5)
    m = (body | cab).astype(np.float32)
    m = ndimage.uniform_filter(m, 2)
    pg.P = np.minimum(pg.P, 1 - m * .92); pg.R = pg.R * (1 - m)
    for wx in (-.3, .3):
        wm = np.hypot(XX - (X + wx * ww), YY - Y) < 6 * s
        pg.P[wm] = .05
    if lamp:
        lx = X + dirn * ww * .5
        g = np.exp(-((XX - lx) ** 2 + (YY - (Y - hh * .35)) ** 2) / (2 * (5 * s) ** 2)) * 2.2
        streak = np.exp(-((YY - (Y - hh * .35)) ** 2) / (2 * (2 * s) ** 2)) * np.exp(-np.abs(XX - lx) / (40 * s)) * .9
        pg.L = np.maximum(pg.L, (g + streak) * k)
        tail = np.exp(-((XX - (X - dirn * ww * .5)) ** 2 + (YY - (Y - hh * .35)) ** 2) / (2 * (3 * s) ** 2))
        pg.R = np.maximum(pg.R, tail); pg.L = np.maximum(pg.L, tail * .6 * k)


def star_rays(x, y, r, view=IDENT, n=12, k=1.0, twinkle=0.0):
    """the star: an engraver's star, a bright point with ruled rays, long and short alternately"""
    X, Y = view.p(x, y); rr = r * view.z
    dx, dy = XX - X, YY - Y; d = np.hypot(dx, dy) + 1e-3; a = np.arctan2(dy, dx)
    lens = np.where((np.round(a / (2 * np.pi / n)).astype(int) % 2) == 0, 1.0, .55) * rr * (1 + .12 * twinkle)
    near = np.abs(((a + np.pi / n) % (2 * np.pi / n)) - np.pi / n) * d
    ray = np.clip(1.4 - near / (.9 + .02 * d), 0, 1) * np.clip(1 - d / lens, 0, 1)
    core = np.exp(-d ** 2 / (2 * (rr * .12) ** 2)) * 2.0
    return ((ray + core) * k).astype(np.float32)
