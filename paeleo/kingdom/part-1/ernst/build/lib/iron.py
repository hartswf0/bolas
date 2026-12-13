"""Kingdom I · Ernst. The hybrid nouns of Part I, made from found plates where a plate exists and from the swarm's own
drawing (in the engraving's language) where none does. Every builder returns an ICut at its final pixel size.

  iron man    = an outline plate of Albinus (Tabulae sceleti et musculorum, Leiden 1747: the man cut out along his contour
                with scissors, the outstretched arm cut off at the shoulder) printed in rust on a ground of riveted boiler
                plate (Appletons 1880, Fig. 3681), a riveted breastplate on the chest, iron-strap arms ending in hooks, and a
                face cut through the iron: two eye slits and a mouth slit, where the night (or the headlights) shows
                through. Ashton's flat, riveted, life-sized men, and Ernst's armour-on-anatomy hybrid.
  the giant   = Albinus's skeleton (Tabula I sceleti) in a work shirt of boiler plate, arms a riveted cross-beam: the one
                too big to carry.
  the shadows = two of the same anatomical men printed solid, as shades: the thieves are men, the figures iron men.
  the truck   = Whitman & Burrell's portable engine on four wheels (Appletons 1880, Fig. 1427) pulling a drawn box wagon.
  headlamp    = the head-light of 'The American Locomotive' (Appletons 1880): every car's lamps.
An ICut holds ink (1 = black), alpha (0..1), rust (0..1: the share of the ink printed in rust) and an anchor (x, y)."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import frag as F

SS = 3


class ICut:
    def __init__(self, ink, alpha, rust=None, anchor=None):
        self.ink = np.clip(ink, 0, 1).astype(np.float32); self.alpha = np.clip(alpha, 0, 1).astype(np.float32)
        self.rust = (np.zeros_like(self.ink) if rust is None else np.clip(rust, 0, 1).astype(np.float32))
        self.h, self.w = self.ink.shape; self.anchor = anchor or (self.w / 2, self.h)

    def flip(self):
        return ICut(self.ink[:, ::-1], self.alpha[:, ::-1], self.rust[:, ::-1], (self.w - self.anchor[0], self.anchor[1]))

    def scaled(self, sx, sy=None):
        sy = sx if sy is None else sy
        w, h = max(1, int(round(self.w * sx))), max(1, int(round(self.h * sy)))
        rs = lambda a: np.asarray(Image.fromarray(a).resize((w, h), Image.LANCZOS if sx < 1 else Image.BILINEAR), np.float32)
        return ICut(rs(self.ink), rs(self.alpha), rs(self.rust), (self.anchor[0] * w / self.w, self.anchor[1] * h / self.h))

    def rotated(self, deg):
        """about the anchor"""
        if abs(deg) < .05: return self
        px, py = self.anchor; pad = int(np.hypot(self.w, self.h)) + 2
        out = []
        for a in (self.ink, self.alpha, self.rust):
            big = np.zeros((2 * pad, 2 * pad), np.float32); ox, oy = int(pad - px), int(pad - py)
            big[oy:oy + self.h, ox:ox + self.w] = a
            out.append(np.asarray(Image.fromarray(big, 'F').rotate(deg, Image.BILINEAR, center=(pad, pad))))
        ys, xs = np.nonzero(out[1] > .01)
        if len(xs) == 0: return self
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        return ICut(out[0][y0:y1, x0:x1], out[1][y0:y1, x0:x1], out[2][y0:y1, x0:x1], (pad - x0, pad - y0))


def paste(P, R, c, x, y, alpha=1.0, label=None, lab=None, flat=0.0, thr=.5):
    """composite ICut c onto paper P (1 = paper) and rust map R with its anchor at (x, y); writes `label` into `lab`
    where alpha > thr. Returns the full-frame alpha placed."""
    H, W = P.shape; ax, ay = c.anchor
    x0, y0 = int(round(x - ax)), int(round(y - ay))
    xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(c.w, W - x0), min(c.h, H - y0)
    full = np.zeros((H, W), np.float32)
    if xs1 <= xs0 or ys1 <= ys0: return full
    a = c.alpha[ys0:ys1, xs0:xs1] * alpha; k = c.ink[ys0:ys1, xs0:xs1]; r = c.rust[ys0:ys1, xs0:xs1]
    if flat: k = k + (1 - k) * flat
    sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1))
    P[sl] = P[sl] * (1 - a) + (1 - k) * a
    R[sl] = R[sl] * (1 - a) + r * a
    full[sl] = a
    if lab is not None and label is not None:
        m = a > thr; lab[sl][m] = label
    return full


def _resize(a, w, h, rs=Image.LANCZOS):
    return np.asarray(Image.fromarray(np.asarray(a, np.float32)).resize((max(1, int(round(w))), max(1, int(round(h)))), rs), np.float32)


# ------------------------------------------------------------------ the found parts
@functools.lru_cache(None)
def albinus(key):
    """(line ink, silhouette) of an Albinus outline plate, cropped to the figure: line ink = how much darker than the
    plate's own paper each pixel is (the engraved contour and the muscle lines)"""
    a = np.asarray(F.plate(key), np.float32) / 255
    bg = ndimage.median_filter(a[::4, ::4], 15); bg = _resize(bg, a.shape[1], a.shape[0], Image.BILINEAR)
    d = np.clip((bg - a) / .32, 0, 1)
    ink = d > .25
    m = ndimage.binary_closing(ndimage.binary_dilation(ink, iterations=3), iterations=4)
    m = ndimage.binary_fill_holes(m); lab, n = ndimage.label(m)
    sz = ndimage.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sz)))
    m = ndimage.binary_erosion(m, iterations=2)
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return d[y0:y1, x0:x1] * m[y0:y1, x0:x1], m[y0:y1, x0:x1].astype(np.float32)


@functools.lru_cache(None)
def plate_tex(w, h, seed=0):
    """the riveted boiler plate (Fig. 3681) as a texture, w x h: dark mottled iron, tiled by mirroring"""
    a = np.asarray(F.plate('rivet_plate'), np.float32) / 255
    a = a[60:-60, 80:-80]
    a = F.levels(a, 2, 98)
    r = np.random.default_rng(seed); y0 = r.integers(0, max(1, a.shape[0] // 3)); x0 = r.integers(0, max(1, a.shape[1] // 3))
    a = np.concatenate([a, a[::-1]], 0); a = np.concatenate([a, a[:, ::-1]], 1)
    a = a[y0:, x0:]
    sc = max(w / a.shape[1], h / a.shape[0], .45)
    t = _resize(a, a.shape[1] * sc, a.shape[0] * sc)
    reps = (int(math.ceil(h / t.shape[0])) + 1, int(math.ceil(w / t.shape[1])) + 1)
    return np.tile(t, reps)[:h, :w]


def _rivets(dr, pts, r):
    for x, y in pts:
        dr.ellipse([x - r, y - r, x + r, y + r], fill=255)


def _dots(w, h, pts, r):
    im = Image.new('L', (w * SS, h * SS), 0); d = ImageDraw.Draw(im)
    _rivets(d, [(x * SS, y * SS) for x, y in pts], r * SS)
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255


FIGS = [('alb_adam', False, 0), ('alb_m2', False, 1), ('alb_m3', False, 2), ('alb_m4', False, 3), ('alb_m3', True, 4), ('alb_m2', True, 5)]


@functools.lru_cache(None)
def iron_man(i, height):
    """figure i of the six (0 is Adam) at `height` px, standing, anchor at the feet (bottom centre)"""
    key, flip, seed = FIGS[i]
    lines, sil = albinus(key)
    if flip: lines, sil = lines[:, ::-1], sil[:, ::-1]
    Hs = sil.shape[0]
    rows = np.arange(Hs)
    tor = sil[int(.22 * Hs):int(.48 * Hs)]
    cx = float(np.median(np.nonzero(tor)[1]))
    keep = (np.abs(np.arange(sil.shape[1])[None, :] - cx) < .125 * Hs) | (np.arange(Hs)[:, None] > .56 * Hs)   # scissors: the arms cut off at the shoulder
    m = sil * keep; li = lines * keep
    lab_, n_ = ndimage.label(m > .5)
    if n_ > 1: m = m * (lab_ == 1 + int(np.argmax(ndimage.sum(m > .5, lab_, range(1, n_ + 1)))))
    li = li * (m > 0)
    ys, xs = np.nonzero(m); x0, x1 = xs.min(), xs.max() + 1
    m, li = m[:, x0:x1], li[:, x0:x1]; cx -= x0
    s = height / Hs; w = int(round(m.shape[1] * s)) + int(.16 * height); pad = (w - int(round(m.shape[1] * s))) // 2
    A = np.zeros((height, w), np.float32); L = np.zeros_like(A)
    A[:, pad:pad + int(round(m.shape[1] * s))] = np.clip(_resize(m, m.shape[1] * s, height), 0, 1)[:height]
    L[:, pad:pad + int(round(m.shape[1] * s))] = np.clip(_resize(li, li.shape[1] * s, height), 0, 1)[:height]
    cxp = pad + cx * s
    rng = np.random.default_rng(11 + seed)
    # iron-strap arms hanging from the shoulders, ending in hooks (the swarm's drawing, riveted)
    im = Image.new('L', (w * SS, height * SS), 0); d = ImageDraw.Draw(im)
    arm = np.zeros_like(A); riv = []
    for side in (-1, 1):
        sx = cxp + side * .105 * height; sy = .205 * height; ex = sx + side * .03 * height; ey = .52 * height
        aw = .042 * height
        d.polygon([((sx - aw / 2) * SS, sy * SS), ((sx + aw / 2) * SS, sy * SS), ((ex + aw / 2) * SS, ey * SS), ((ex - aw / 2) * SS, ey * SS)], fill=255)
        hr = .035 * height
        hc = ex - side * hr * .8                        # the hook: a J hung from the strap's end
        d.arc([(hc - hr) * SS, (ey - hr * .6) * SS, (hc + hr) * SS, (ey + hr * 1.4) * SS], 0 if side > 0 else -25, 205 if side > 0 else 180,
              fill=255, width=max(1, int(.016 * height * SS)))
        for u in np.linspace(.12, .88, 4): riv.append((sx + (ex - sx) * u, sy + (ey - sy) * u))
    arm = np.asarray(im.resize((w, height), Image.LANCZOS), np.float32) / 255
    A = np.maximum(A, arm)
    # the breastplate: a riveted plate across the chest and belly, its edge a cut line
    bx0, bx1, by0, by1 = cxp - .085 * height, cxp + .085 * height, .2 * height, .44 * height
    YY, XX = np.mgrid[0:height, 0:w].astype(np.float32)
    breast = ((XX > bx0) & (XX < bx1) & (YY > by0) & (YY < by1)).astype(np.float32) * (A > .5)
    edge = breast - ndimage.binary_erosion(breast > .5, iterations=max(1, int(.006 * height))).astype(np.float32)
    nr = 5 if height > 90 else 3
    for u in np.linspace(.1, .9, nr):
        riv += [(bx0 + .012 * height, by0 + (by1 - by0) * u), (bx1 - .012 * height, by0 + (by1 - by0) * u)]
    for u in np.linspace(.2, .8, 3): riv += [(bx0 + (bx1 - bx0) * u, by0 + .012 * height), (bx0 + (bx1 - bx0) * u, by1 - .012 * height)]
    rr = max(.6, .007 * height)
    R = _dots(w, height, riv, rr); Rh = _dots(w, height, [(x - rr * .35, y - rr * .35) for x, y in riv], rr * .45)
    # the face cut through the iron
    hy = .055 * height + rng.uniform(-.004, .004) * height
    holes = []
    for side in (-1, 1): holes.append((cxp + side * .021 * height, hy, max(1.4, .014 * height), max(.9, .006 * height)))
    holes.append((cxp, hy + .034 * height, max(1.2, .012 * height), max(.7, .0045 * height)))
    cutm = np.zeros_like(A)
    for hx, hy_, rx, ry in holes:
        cutm = np.maximum(cutm, np.clip(1.2 - np.hypot((XX - hx) / max(rx, .6), (YY - hy_) / max(ry, .5)), 0, 1))
    A = A * (1 - cutm)
    # the surface: boiler plate under the anatomy, printed in rust; the anatomy's lines and the cut edge in black
    tex = plate_tex(w, height, seed)
    base = .62 + .3 * (1 - tex) + .08 * np.asarray(Image.fromarray((rng.random((max(2, height // 6), max(2, w // 6))) * 255).astype(np.uint8)).resize((w, height), Image.BICUBIC), np.float32) / 255
    base = np.where(breast > .5, np.clip(base + .1, 0, 1), base)
    ink = np.maximum(base * (A > 0), 0)
    lines_k = np.clip(L * 1.4, 0, 1) * (1 - breast * .6)
    contour = np.clip(A - ndimage.uniform_filter(A, 3), 0, 1) * 2 + edge
    blk = np.clip(np.maximum.reduce([lines_k, contour, R * .9]), 0, 1)
    ink = np.clip(ink + blk * (1 - ink) * 1.0, 0, 1)
    ink = ink * (1 - Rh * .7)                       # the rivet heads catch a point of light
    rust = np.clip(1 - blk * .8, 0, 1)
    ink, rust = weather(ink, rust, A, height, w, seed, seams=[(.47, bx0, bx1), (.6, 0, w), (.78, 0, w)])
    return ICut(ink, A, rust, (cxp, height))


def weather(ink, rust, A, height, w, seed, seams=()):
    """years outdoors: welded seams across the plate, black scale where the rust has flaked, rust run down in streaks"""
    r = np.random.default_rng(100 + seed)
    fine = _resize(r.random((max(2, height // 5), max(2, w // 5))), w, height, Image.BICUBIC)
    coarse = _resize(r.random((max(2, height // 30), max(2, w // 30))), w, height, Image.BICUBIC)
    blot = np.clip((fine * .55 + coarse * .45 - .6) / .1, 0, 1) * .85       # flaked scale: bare black iron, in flecks
    streak = _resize(r.random((max(2, height // 40), max(2, w // 2))), w, height, Image.BICUBIC)
    streak = np.clip((streak - .5) * 2.2, -1, 1)                           # rust runs, long and vertical
    im = Image.new('L', (w * SS, height * SS), 0); d = ImageDraw.Draw(im)
    for y, x0, x1 in seams:
        d.line([(x0 * SS, y * height * SS), (x1 * SS, (y + r.uniform(-.006, .006)) * height * SS)], fill=255, width=max(1, int(.007 * height * SS)))
    seam = np.asarray(im.resize((w, height), Image.LANCZOS), np.float32) / 255 * (A > .5)
    ink = np.clip(ink + .12 * streak * (A > 0), 0, 1)
    ink = np.maximum(ink, np.maximum(blot * .93, seam * .95) * (A > 0))
    rust = np.clip(rust * (1 - blot * .85) * (1 - seam) + .08 * np.clip(streak, 0, 1), 0, 1)
    return ink, rust


@functools.lru_cache(None)
def giant(height):
    """the one too big to carry: Albinus's skeleton in a boiler-plate work shirt, arms a riveted cross-beam with hooks"""
    lines, sil = albinus('alb_skel')
    Hs = sil.shape[0]
    tor = sil[int(.22 * Hs):int(.48 * Hs)]; cx = float(np.median(np.nonzero(tor)[1]))
    keep = (np.abs(np.arange(sil.shape[1])[None, :] - cx) < .11 * Hs) | (np.arange(Hs)[:, None] > .56 * Hs)
    m = sil * keep; li = lines * keep
    lab_, n_ = ndimage.label(m > .5)
    if n_ > 1: m = m * (lab_ == 1 + int(np.argmax(ndimage.sum(m > .5, lab_, range(1, n_ + 1)))))
    li = li * (m > 0)
    ys, xs = np.nonzero(m); x0, x1 = xs.min(), xs.max() + 1
    m, li = m[:, x0:x1], li[:, x0:x1]; cx -= x0
    s = height / Hs; bw = int(round(m.shape[1] * s)); w = int(.62 * height); pad = (w - bw) // 2
    A = np.zeros((height, w), np.float32); L = np.zeros_like(A)
    A[:, pad:pad + bw] = np.clip(_resize(m, m.shape[1] * s, height), 0, 1)[:height]
    L[:, pad:pad + bw] = np.clip(_resize(li, li.shape[1] * s, height), 0, 1)[:height]
    cxp = pad + cx * s
    YY, XX = np.mgrid[0:height, 0:w].astype(np.float32)
    im = Image.new('L', (w * SS, height * SS), 0); d = ImageDraw.Draw(im)
    # the shirt: shoulders to hips, sleeves to the elbow, a collar, buttons as rivets
    sy0, sy1 = .16 * height, .47 * height; hw = .1 * height
    shirt = [(cxp - hw * 1.25, sy0), (cxp - .02 * height, sy0 - .01 * height), (cxp, sy0 + .05 * height), (cxp + .02 * height, sy0 - .01 * height),
             (cxp + hw * 1.25, sy0), (cxp + hw * 1.05, sy1), (cxp - hw * 1.05, sy1)]
    d.polygon([(x * SS, y * SS) for x, y in shirt], fill=255)
    shirt_m = np.asarray(im.resize((w, height), Image.LANCZOS), np.float32) / 255
    # the cross-beam arms, a scarecrow's, and hooks for hands
    im2 = Image.new('L', (w * SS, height * SS), 0); d2 = ImageDraw.Draw(im2)
    by = .21 * height; bh = .03 * height
    d2.rectangle([(.04 * w) * SS, (by - bh / 2) * SS, (.96 * w) * SS, (by + bh / 2) * SS], fill=255)
    for ex in (.06 * w, .94 * w):
        hr = .03 * height
        d2.line([(ex * SS, by * SS), (ex * SS, (by + .06 * height) * SS)], fill=255, width=int(.012 * height * SS))
        d2.arc([(ex - hr) * SS, (by + .045 * height) * SS, (ex + hr) * SS, (by + .045 * height + 2 * hr) * SS], 0, 200, fill=255, width=int(.012 * height * SS))
    beam = np.asarray(im2.resize((w, height), Image.LANCZOS), np.float32) / 255
    A = np.maximum.reduce([A, shirt_m, beam])
    riv = [(cxp, sy0 + .06 * height + k * .05 * height) for k in range(5)]
    riv += [(x, by) for x in np.linspace(.08 * w, .92 * w, 11)]
    riv += [(cxp - hw * (1.2 - .15 * u), sy0 + (sy1 - sy0) * u) for u in np.linspace(.05, .95, 6)]
    riv += [(cxp + hw * (1.2 - .15 * u), sy0 + (sy1 - sy0) * u) for u in np.linspace(.05, .95, 6)]
    rr = max(.8, .006 * height)
    R = _dots(w, height, riv, rr); Rh = _dots(w, height, [(x - rr * .35, y - rr * .35) for x, y in riv], rr * .45)
    tex = plate_tex(w, height, 7)
    base = (.6 + .3 * (1 - tex)) * (A > 0)
    base = np.where(np.maximum(shirt_m, beam) > .5, np.clip(base + .15, 0, 1), base * .85)
    contour = np.clip(A - ndimage.uniform_filter(A, 3), 0, 1) * 2
    sh_edge = np.clip(shirt_m - ndimage.uniform_filter(shirt_m, 3), 0, 1) * 2
    blk = np.clip(np.maximum.reduce([np.clip(L * 1.5, 0, 1) * (1 - shirt_m * .8), contour, sh_edge, R * .9]), 0, 1)
    ink = np.clip(base + blk * (1 - base), 0, 1) * (1 - Rh * .7)
    rust = np.clip(1 - blk * .8, 0, 1)
    ink, rust = weather(ink, rust, A, height, w, 9, seams=[(.62, 0, w), (.8, 0, w)])
    return ICut(ink, A, rust, (cxp, height))


@functools.lru_cache(None)
def shadow_man(k, height):
    """a thief: one of Albinus's men printed solid, a shade, arms as they are (reaching)"""
    key = ['alb_m2', 'alb_m3'][k % 2]
    _, sil = albinus(key)
    if k % 2: sil = sil[:, ::-1]
    s = height / sil.shape[0]
    A = np.clip(_resize(sil, sil.shape[1] * s, height), 0, 1)
    return ICut(np.ones_like(A) * .97, A, None, (A.shape[1] / 2, height))


def cut_plate(key, box=None, height=None, width=None, lo=2, hi=98, gamma=1.0, mode='rect', thr=.6, close=3):
    c = F.cut(key, box, height=height, width=width, mode=mode, lo=lo, hi=hi, gamma=gamma, thr=thr, close=close)
    return ICut(c.ink, c.alpha, None, (c.w / 2, c.h))


@functools.lru_cache(None)
def headlamp(height):
    c = F.cut('headlamp', (0, 20, 250, 380), height=height, mode='fill', lo=2, hi=98, thr=.55, close=2)
    return ICut(c.ink, c.alpha, None, (c.w * .9, c.h * .55))


@functools.lru_cache(None)
def truck(width):
    """the truck: the portable engine (front, facing right) drawing a box wagon with a door at the back; anchor at the
    middle of the road line under it"""
    eng = F.cut('engine', (0, 90, 840, 790), mode='fill', lo=2, hi=98, thr=.62, close=4, height=int(width * .36))
    eng_i, eng_a = eng.ink, eng.alpha
    ew = eng_a.shape[1]; h = eng_a.shape[0]
    bw = width - int(ew * .72); bh = int(h * .62)
    W_ = width; H_ = h
    ink = np.zeros((H_, W_), np.float32); A = np.zeros_like(ink)
    # the box wagon (own drawing): planks hatched, a door outline at the back, two wheels
    YY, XX = np.mgrid[0:H_, 0:W_].astype(np.float32)
    by0, by1 = H_ - bh - int(h * .16), H_ - int(h * .16)
    box = (XX >= 0) & (XX < bw) & (YY >= by0) & (YY < by1)
    planks = ((YY - by0) % max(3, bh / 6) < 1.0)
    hatch = (((XX + YY) % 3) < 1.1)
    ink[box] = np.where(planks[box], 1.0, np.where(hatch[box], .75, .45))
    door = box & ((np.abs(XX - 3) < 1.2) | (np.abs(XX - bw * .32) < 1.2))
    ink[door] = 1.0
    edge = box & ((XX < 1.5) | (XX > bw - 2) | (YY < by0 + 1.5) | (YY > by1 - 2))
    ink[edge] = 1.0; A[box] = 1
    for wx in (bw * .22, bw * .78):
        r = h * .17; cy = H_ - r - .5
        rr = np.hypot(XX - wx, YY - cy); wm = rr < r
        spoke = (np.abs(np.sin(np.arctan2(YY - cy, XX - wx) * 5)) < .25) & (rr < r * .9)
        ink[wm] = np.where((rr[wm] > r - 1.6) | spoke[wm] | (rr[wm] < 2), 1.0, .25); A[wm] = 1
    # the engine at the front
    ox = W_ - ew; ink[:, ox:] = np.maximum(ink[:, ox:] * (1 - eng_a), eng_i * eng_a); A[:, ox:] = np.maximum(A[:, ox:], eng_a)
    # the coupling bar
    yb = by1 - 3; A[int(yb):int(yb) + 2, bw - 2:ox + 10] = 1; ink[int(yb):int(yb) + 2, bw - 2:ox + 10] = 1
    return ICut(ink, A, None, (W_ / 2, H_))


@functools.lru_cache(None)
def telephone_box(width):
    c = F.cut('telephone_box', None, width=width, mode='fill', lo=2, hi=98, thr=.7, close=4)
    return ICut(c.ink, c.alpha, None, (c.w / 2, c.h))


@functools.lru_cache(None)
def telephone_hand(height):
    c = F.cut('telephone_hand', None, height=height, mode='fill', lo=2, hi=98, thr=.7, close=4)
    return ICut(c.ink, c.alpha, None, (c.w / 2, c.h))
