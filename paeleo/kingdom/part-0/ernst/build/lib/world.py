"""Kingdom Prologue · Ernst. The ground of the page (carried from Parts III-IV's world.py, cut down to what the Prologue
uses): paper and ink, the grain and vignette, the second printings, Doré's found skies and plain, the Ancient
Mariner's sea strip (the engraved river), the printed rule round the page.
Paper P: float32 H x W, 1 = white. Everything here is built once per process and cached."""
import functools, numpy as np
from PIL import Image
import engrave as E
import frag as F

W, H = 960, 540
XX, YY = E.XX, E.YY
_r = np.random.default_rng(1925)
GRAIN = (E.smooth_noise((H, W), 2, _r, 2) * .016 + E.smooth_noise((H, W), 40, _r, 2) * .02).astype(np.float32)
_v = np.hypot((XX - W / 2) / (W * .62), (YY - H / 2) / (H * .62))
VIGNETTE = np.clip(1.02 - .2 * _v ** 3, .78, 1.02).astype(np.float32)
PAPER = np.array([241, 233, 214], np.float32); INK = np.array([22, 17, 15], np.float32)
RUST = np.array([120, 62, 34], np.float32)
CLAY = np.array([150, 62, 38], np.float32)        # the Prologue's second ink: the red clay of the cut bank
PATINA = np.array([96, 118, 98], np.float32)      # the star's grey-green (the Meteorite Vulture's metal, before it fell)
PATINA_LIGHT = np.array([196, 222, 196], np.float32)   # the same, as light against the night sky


def to_rgb(P, night=0.0, rust=None, tints=()):
    """one paper, one ink. night darkens the paper toward a blue-black. rust: optional mask (0..1) where the ink is
    printed in rust. tints: [(mask, rgb)] second printings over the first (Part IV's; here the clay and the patina)"""
    v = np.clip(P + GRAIN, 0, 1) ** 1.12
    paper = PAPER * (1 - night) + np.array([70, 74, 92], np.float32) * night
    if rust is not None:
        ink = INK[None, None, :] * (1 - rust[..., None]) + RUST[None, None, :] * rust[..., None]
        rgb = ink + (paper - ink) * v[..., None]
    else:
        rgb = INK + (paper - INK) * v[..., None]
    for m, col in tints:
        rgb = rgb * (1 - m[..., None]) + (np.asarray(col, np.float32) * (.35 + .65 * v[..., None])) * m[..., None]
    return np.clip(rgb * VIGNETTE[..., None], 0, 255).astype(np.uint8)


def plate_v(key, w, h, lo=1.0, hi=99.5, gamma=1.0):
    """a found plate as paper brightness v (1 = paper), levelled and resampled to w x h"""
    a = np.asarray(F.plate(key), np.float32) / 255
    l, h_ = np.percentile(a, lo), np.percentile(a, hi)
    v = np.clip((a - l) / max(1e-3, h_ - l), 0, 1) ** gamma
    return np.asarray(Image.fromarray((v * 255).astype(np.uint8)).resize((int(w), int(h)), Image.LANCZOS), np.float32) / 255


@functools.lru_cache(None)
def sky_tall(kind, rows, w=W):
    """a found sky (Doré: day = Bible plate 25, night = plate 44) stretched to `rows`, as ink (1 = black); rows below
    the plate repeat its last row"""
    key, gamma, k = {'day': ('sky_day', .85, .8), 'night': ('sky_night', 1.0, 1.0)}[kind]
    v = plate_v(key, w, rows, 1.0, 99.5, gamma)
    full = np.empty((H if w == W else int(H * w / W), w), np.float32); full[:rows] = v[:len(full)]; full[rows:] = v[-1:]
    return np.clip((1 - full) * k, 0, 1).astype(np.float32)


@functools.lru_cache(None)
def ground_v(w=W, rows=200):
    """Doré's foreground plain (plate 59), as paper brightness, w x rows"""
    return plate_v('ground', w, rows, 1.0, 99.5, 1.0)


@functools.lru_cache(None)
def sea_strip(hh):
    """the engraved river: Doré's sea (The Rime of the Ancient Mariner, 'So lonely'), as paper brightness hh rows tall,
    pieced from two cuts mirrored and cross-faded into a long strip (Parts III-IV's sea_strip)"""
    ta = F.cut('dore_mariner_lonely', (310, 430, 560, 530), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62, sharpen=False)
    tb = F.cut('dore_mariner_lonely', (312, 330, 470, 430), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62, sharpen=False)
    a, b = 1 - ta.ink, 1 - tb.ink
    ov = min(40, a.shape[1] // 3, b.shape[1] // 3); ramp = np.linspace(0, 1, ov)[None, :]
    pieces = [a, b[:, ::-1], a[:, ::-1], b] * 8; strip = pieces[0]
    for q in pieces[1:]:
        strip = np.concatenate([strip[:, :-ov], strip[:, -ov:] * (1 - ramp) + q[:, :ov] * ramp, q[:, ov:]], 1)
    return strip.astype(np.float32)


def plate_edge(P):
    """the printed rule round the page, inset from the sheet edge"""
    d = np.minimum(np.minimum(XX - 6, W - 7 - XX), np.minimum(YY - 6, H - 7 - YY))
    P[np.abs(d) < .9] = np.minimum(P[np.abs(d) < .9], .1)
    P[d < -1] = 1.0
