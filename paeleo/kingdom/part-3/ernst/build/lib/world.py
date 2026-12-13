"""Kingdom III · Ernst. The ground of the page: paper and ink, the engraved sky, the hill and its field of staked eels
(Ashton's Faith in Industry field, after REFERENCE.md), the Mechanical River (a strip of Doré's sea) and its torn seam.
Paper P: float32 H x W, 1 = white. Everything here is built once per process and cached."""
import math, functools, numpy as np
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
from PIL import Image
import engrave as E
import frag as F
import kit as K
import stage as S

W, H = 960, 540
XX, YY = E.XX, E.YY
_r = np.random.default_rng(1925)
GRAIN = (E.smooth_noise((H, W), 2, _r, 2) * .016 + E.smooth_noise((H, W), 40, _r, 2) * .02).astype(np.float32)
_v = np.hypot((XX - W / 2) / (W * .62), (YY - H / 2) / (H * .62))
VIGNETTE = np.clip(1.02 - .2 * _v ** 3, .78, 1.02).astype(np.float32)
PAPER = np.array([241, 233, 214], np.float32); INK = np.array([22, 17, 15], np.float32)
RUST = np.array([120, 62, 34], np.float32)


def to_rgb(P, night=0.0, rust=None):
    """one paper, one ink. night darkens the paper toward a blue-black (the engraver's night is denser ink, and the
    printer's paper is the same: night here is a tint laid over the whole page). rust: optional mask (0..1) where the
    ink is printed in a second, rust-brown ink (cut steel)"""
    v = np.clip(P + GRAIN, 0, 1) ** 1.12
    paper = PAPER * (1 - night) + np.array([70, 74, 92], np.float32) * night
    ink = INK
    if rust is not None:
        ink = INK[None, None, :] * (1 - rust[..., None]) + RUST[None, None, :] * rust[..., None]
        rgb = ink + (paper - ink) * v[..., None]
    else:
        rgb = ink + (paper - ink) * v[..., None]
    return np.clip(rgb * VIGNETTE[..., None], 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ sky: ruled by hand, not by a screen
@functools.lru_cache(None)
def sky(dark=0.0):
    """ruled lines that wander (each line's height drifts with a slow noise), swell and break off; heavy at the zenith,
    thinning to bare paper at the horizon, with cloud banks left as paper. dark: 0 day .. 1 night (denser lines)"""
    rng = np.random.default_rng(3)
    wob = E.smooth_noise((H, W), 90, rng, 2) * .8
    n = ndimage.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (8, 55)); n = (n - n.mean()) / (n.std() + 1e-6)
    base = 1.7 * np.clip(1 - YY / 330.0, 0, 1) ** 1.2 + .3 + dark * 1.4
    bank = np.clip((n - .2) * 2.2, 0, 1) * np.clip(YY / 110.0, 0, 1) * (1 - .7 * dark)
    w = base * (1 - .85 * bank)
    ink = E.ruled(np.clip(w, 0, 2.7), 3.0, yy=YY + wob)
    return ink.astype(np.float32)


# ------------------------------------------------------------------ hill
def hill_line():
    xs = [0, 120, 300, 520, 700, 860, 960]; ys = [364, 342, 330, 334, 338, 344, 352]
    return PchipInterpolator(xs, ys)(np.arange(W)).astype(np.float32)


TOP = hill_line()
HILL = YY >= TOP[None, :]


@functools.lru_cache(None)
def hill_ink():
    """the hill: contour lines laid by hand (each wanders, breaks, thickens toward the river), with grass ticks"""
    rng = np.random.default_rng(11)
    top = TOP
    inside = (YY >= top[None, :]) & (YY < S.RIVER_TOP)
    depth = np.clip((YY - top[None, :]) / (S.RIVER_TOP - top[None, :] + 1), 0, 1)
    wob = E.smooth_noise((H, W), 50, rng, 2) * .25
    u = depth * 26.0 + wob
    ph = u % 1.0; d = np.minimum(ph, 1 - ph) * (S.RIVER_TOP - top[None, :]) / 26.0
    light = np.clip(.5 + .5 * np.sin(XX / 170.0 + .6), 0, 1) * (1 - depth)
    tone = np.clip(.10 + .8 * depth ** 1.5 - .2 * light + .05 * E.smooth_noise((H, W), 40, rng, 2), .03, 1)
    ink = np.clip(tone + .5 - d, 0, 1)
    ticks = np.zeros((H, W), np.float32)
    for x in range(0, W, 3):
        if rng.random() < .45:
            y = top[x] + rng.uniform(-1, 4); L = rng.uniform(3, 8)
            ticks = np.maximum(ticks, E.polyline([(x, y), (x + rng.uniform(-3, 3), y - L)], .9))
    crest = E.polyline(np.stack([np.arange(W), top], 1)[::4], 1.4)
    out = np.maximum(ink * inside, np.maximum(ticks, crest))
    return out.astype(np.float32), inside | (crest > .3) | (ticks > .3)


# the field: Ashton's eels on stakes and chains around the machines (small hybrids, still; they do not count as souls)
FIELD = [(40, 9, 'eel_conger', 40, -8), (82, 5, 'eel_sharpnosed', 34, 6), (612, 3, 'eel_sharpnosed', 36, -5),
         (650, 11, 'eel_conger', 40, 7), (700, 7, 'eel_sharpnosed', 34, -9), (875, 12, 'eel_conger', 38, 5),
         (918, 4, 'eel_sharpnosed', 34, -4)]


@functools.lru_cache(None)
def field():
    """(P, alpha) of the static field: stakes with twisted iron, a staked eel on each, chains slung between them"""
    P = np.ones((H, W), np.float32); A = np.zeros((H, W), np.float32)
    tops = []
    for x, sh, eel, hgt, tilt in FIELD:
        g = TOP[x] + 10; t = g - hgt - 34
        stake = E.polyline([(x, g), (x + tilt * .2, t)], 2.2)
        tw = np.zeros_like(stake)
        for y in np.arange(t + 4, g, 5): tw = np.maximum(tw, E.polyline([(x - 2, y), (x + 2, y + 2.5)], .8))
        m = np.maximum(stake, tw * (stake > 0)); P = np.minimum(P, 1 - m); A = np.maximum(A, m)
        c = K.hybrid(sh, eel, hgt, body_len=.9)
        c = F.rotate(c if tilt > 0 else c.flip(), tilt)
        a = F.paste(P, c, x + tilt * .2, t + 2, flat=.25); A = np.maximum(A, a)
        tops.append((x + tilt * .2, t))
    for (ax, ay), (bx, by) in zip(tops[:-1], tops[1:]):
        if abs(bx - ax) > 90: continue
        pts = E.bezier((ax, ay + 4), (ax + (bx - ax) * .3, max(ay, by) + 22), (ax + (bx - ax) * .7, max(ay, by) + 22), (bx, by + 4), 30)
        ch = np.zeros((H, W), np.float32)
        for k in range(0, len(pts) - 1, 2):
            ch = np.maximum(ch, E.polyline(pts[k:k + 2], 1.3))
        P = np.minimum(P, 1 - ch * .9); A = np.maximum(A, ch)
    return P, A


# ------------------------------------------------------------------ river: Doré's sea, the seam torn
@functools.lru_cache(None)
def sea_strip():
    hh = H - S.RIVER_TOP
    ta = F.cut('dore_mariner_lonely', (310, 430, 560, 530), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62, sharpen=False)
    tb = F.cut('dore_mariner_lonely', (312, 330, 470, 430), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62, sharpen=False)
    a, b = 1 - ta.ink, 1 - tb.ink
    ov = 40; ramp = np.linspace(0, 1, ov)[None, :]
    pieces = [a, b[:, ::-1], a[:, ::-1], b] * 5; strip = pieces[0]
    for q in pieces[1:]:
        strip = np.concatenate([strip[:, :-ov], strip[:, -ov:] * (1 - ramp) + q[:, :ov] * ramp, q[:, ov:]], 1)
    return strip.astype(np.float32)


TORN = (E.smooth_noise((1, W + 400), 6, np.random.default_rng(21), 3)[0] * 2.2).astype(np.float32)


def river(P, shift):
    """the river slides by `shift` px; the seam between hill and river is a torn white edge (the cut shown)"""
    y0 = S.RIVER_TOP; S_ = sea_strip(); off = 200 + int(shift) % max(1, S_.shape[1] - W - 400)
    P[y0:, :] = S_[:, off:off + W]
    edge = y0 + TORN[:W]
    band = (YY >= edge[None, :] - 2.5) & (YY <= edge[None, :] + 1.0)
    P[band] = 1.0
    line = (np.abs(YY - (edge[None, :] + 1.6)) < .7); P[line] = np.minimum(P[line], .25)
    return edge


def plate_edge(P):
    """the printed rule round the page, inset from the sheet edge"""
    d = np.minimum(np.minimum(XX - 6, W - 7 - XX), np.minimum(YY - 6, H - 7 - YY))
    P[np.abs(d) < .9] = np.minimum(P[np.abs(d) < .9], .1)
    P[d < -1] = 1.0
