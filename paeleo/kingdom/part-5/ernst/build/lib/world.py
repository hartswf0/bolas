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


# ------------------------------------------------------------------ sky: found, not drawn (critic round 1, repair 12)
def plate_v(key, w, h, lo=1.0, hi=99.5, gamma=1.0):
    """a found plate as paper brightness v (1 = paper), levelled and resampled to w x h"""
    a = np.asarray(F.plate(key), np.float32) / 255
    l, h_ = np.percentile(a, lo), np.percentile(a, hi)
    v = np.clip((a - l) / max(1e-3, h_ - l), 0, 1) ** gamma
    return np.asarray(Image.fromarray((v * 255).astype(np.uint8)).resize((int(w), int(h)), Image.LANCZOS), np.float32) / 255


@functools.lru_cache(None)
def sky(dark=0.0):
    """the sky as ink (1 = black): Doré's own ruled skies, cut from the Bible Gallery plates (sky_day: plate 25; at night
    sky_night: plate 44), resampled to the page's width. dark >= .5 gives the night sky. Rows below the plate (always
    under the hill) repeat its last row."""
    night = dark >= .5
    key, hh = ('sky_night', 400) if night else ('sky_day', 410)
    v = plate_v(key, W, hh, 1.0, 99.5, 1.0 if night else .85)
    full = np.empty((H, W), np.float32); full[:hh] = v; full[hh:] = v[-1:]
    ink = (1 - full) * (1.0 if night else .8)
    return np.clip(ink, 0, 1).astype(np.float32)


@functools.lru_cache(None)
def sky_dawn():
    """the dawn sky: Doré's plate 59 (the flight into Egypt), its light low on the horizon"""
    v = plate_v('sky_dawn', W, 380, 1.0, 99.5, .9)
    full = np.empty((H, W), np.float32); full[:380] = v; full[380:] = v[-1:]
    return np.clip((1 - full) * .85, 0, 1).astype(np.float32)


@functools.lru_cache(None)
def sky_tall(kind, rows):
    """a found sky stretched to `rows` (for setups whose horizon is lower than the plate is deep)"""
    key, gamma, k = {'day': ('sky_day', .85, .8), 'night': ('sky_night', 1.0, 1.0), 'dawn': ('sky_dawn', .9, .85)}[kind]
    v = plate_v(key, W, rows, 1.0, 99.5, gamma)
    full = np.empty((H, W), np.float32); full[:rows] = v; full[rows:] = v[-1:]
    return np.clip((1 - full) * k, 0, 1).astype(np.float32)


# ------------------------------------------------------------------ hill
def hill_line():
    xs = [0, 120, 300, 520, 700, 860, 960]; ys = [364, 342, 330, 334, 338, 344, 352]
    return PchipInterpolator(xs, ys)(np.arange(W)).astype(np.float32)


TOP = hill_line()
HILL = YY >= TOP[None, :]


@functools.lru_cache(None)
def ground_v():
    """Doré's foreground plain (plate 59), as paper brightness, laid from the hill's highest point to below the seam"""
    g = plate_v('ground', W, int(225 * W / 1365) + 1, 1.0, 99.5, 1.0)
    full = np.ones((H, W), np.float32); y0 = int(TOP.min()) - 2
    n = min(H - y0, g.shape[0]); full[y0:y0 + n] = g[:n]
    if y0 + n < H: full[y0 + n:] = g[-1:]
    return full


@functools.lru_cache(None)
def hill_ink():
    """the hill: Doré's plain, found (no ruling of the builder's own), lightened so the iron stands on it, under a
    hand-drawn crest with grass ticks"""
    rng = np.random.default_rng(11)
    top = TOP
    inside = (YY >= top[None, :]) & (YY < S.RIVER_TOP)
    ink = (1 - (.30 + .70 * ground_v())) * inside
    ticks = np.zeros((H, W), np.float32)
    for x in range(0, W, 3):
        if rng.random() < .45:
            y = top[x] + rng.uniform(-1, 4); L = rng.uniform(3, 8)
            ticks = np.maximum(ticks, E.polyline([(x, y), (x + rng.uniform(-3, 3), y - L)], .9))
    crest = E.polyline(np.stack([np.arange(W), top], 1)[::4], 1.4)
    out = np.maximum(ink, np.maximum(ticks, crest))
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


# ------------------------------------------------------------------ Kingdom V: the inks and the hill of the stoves
# Une semaine de bonté's Tuesday is Fire. Part V prints in one paper and one ink, with washes laid by hand as on a
# coloured plate: rust on the iron, grey-green on the cast Vulture, blue on the eelMobile's band, and one saturated
# ink, the fire's vermilion, used for nothing but fire. 'glow' is light, not ink: the faces brighten when the fires flare.
INKS = dict(rust=np.array([112, 58, 30], np.float32), verd=np.array([70, 92, 76], np.float32),
            blue=np.array([46, 78, 138], np.float32), fire=np.array([232, 86, 16], np.float32))
GLOW = np.array([255, 150, 60], np.float32)


def to_rgb5(P, night=0.0, inks=None, glow=None):
    v = np.clip(P + GRAIN, 0, 1) ** 1.12
    paper = PAPER * (1 - night) + np.array([62, 66, 84], np.float32) * night
    ink = np.broadcast_to(INK, (H, W, 3)).astype(np.float32)
    if inks:
        for k, m in inks.items():
            if m is None: continue
            mm = np.clip(m, 0, 1)[..., None]; ink = ink * (1 - mm) + INKS[k] * mm
    rgb = ink + (paper - ink) * v[..., None]
    if inks and inks.get('fire') is not None:          # fire ink is printed over the paper, bright even at night
        fm = np.clip(inks['fire'], 0, 1)[..., None] * (1 - v[..., None]) ** .5
        rgb = rgb * (1 - fm) + INKS['fire'] * fm
    if glow is not None:
        g = np.clip(glow, 0, 1)[..., None]; rgb = rgb + (GLOW - rgb) * g * .55
    return np.clip(rgb * VIGNETTE[..., None], 0, 255).astype(np.uint8)


@functools.lru_cache(None)
def hill5(kind='dusk'):
    """the hill of the stoves: Doré's sky (day: plate 25; dusk: plate 44's night sky, laid lighter), a far crest at
    HORIZON and Doré's plain (plate 59) tilted up the hill under it, lightened so the iron stands on it"""
    import stage as S5
    if kind == 'day': skv = 1 - sky_tall('day', S5.HORIZON + 6)
    else: skv = 1 - sky_tall('dawn', S5.HORIZON + 6) * 1.1          # dusk: plate 59's low light, laid darker
    P = skv.copy()
    crest = S5.HORIZON + 4 * np.sin(np.arange(W) / 150.0) + 2 * np.sin(np.arange(W) / 37.0) - 10 * (np.arange(W) / W)
    g = plate_v('ground', W, int(225 * W / 1365) + 1)[:105]           # above Doré's and Quartley's signatures
    below = YY >= crest[None, :]
    depth = np.clip((YY - crest[None, :]) / (H - crest[None, :]), 0, 1)
    rows = np.clip((depth ** 1.6 * (g.shape[0] - 1)).astype(int), 0, g.shape[0] - 1)
    gv = .5 + .5 * g[rows, XX.astype(int)]
    if kind != 'day': gv = gv * .92
    P = np.where(below, gv, P)
    P[np.abs(YY - crest[None, :]) < 1.0] = .15
    return P.astype(np.float32), crest.astype(np.float32)
