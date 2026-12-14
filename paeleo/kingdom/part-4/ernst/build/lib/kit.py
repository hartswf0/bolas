"""Kingdom III · Ernst. The hybrid nouns, built to the forms of Ashton's sculptures (kingdom/REFERENCE.md), each from
found plates where a plate exists and from the swarm's own drawing (in the engraved language) where none does.

  soul          = a Lavater shade (cut silhouette of a profile head, 1789) on the body of a Yarrell eel (wood engraving,
                  1836), hung on a hook through the crown; an eye cut through. Ashton's cut-steel eel souls, and Ernst's
                  hybrid noun ready-made. Twelve different shades, four different eels: no two souls alike.
  Number 13     = the shade with the queue on the spotted body of Yarrell's Muraena, the hook swallowed, the line broken.
  the Eelman    = a big shade (curls at the cheek for sideburns) on Yarrell's Conger, a drawn pointed hat, an eye cut
                  through, a drawn barbed tail.
  the Vulture   = Yarrell's Egyptian Vulture (1843), cut along its contour, set on a drawn iron pole (the Meteorite Vulture).
  the Sky Saw   = a circular saw blade (drawn) on a pivoted pole (drawn): it swings and strikes.
  Control Tower = a lattice oil derrick cut from Henry's gas-lit oil field (1873), carrying its own night, under a drawn
                  rusted tank with a pointed cap, spouts and chains: it gathers.
  Sky Stitcher  = Singer's 1851 machine (Scientific American) whose needle bar grows into a needle mast with a cross-arm.
All builders return frag.Cut objects at final size (960x540 frame pixels) unless noted. Cached in memory."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import frag as F

SS = 4  # supersampling for the swarm's own drawing


def _canvas(w, h):
    return Image.new('L', (int(w * SS), int(h * SS)), 0)


def _arr(im): return np.asarray(im, np.float32) / 255


def _hatch(shape, tone, angle, spacing):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    a = math.radians(angle); u = xx * math.cos(a) + yy * math.sin(a)
    ph = u % spacing; d = np.minimum(ph, spacing - ph)
    w = np.clip(tone, 0, 1) * spacing * .9
    return np.clip(w / 2 + .5 - d, 0, 1).astype(np.float32)


# ------------------------------------------------------------------ shades and eels
@functools.lru_cache(None)
def shade_mask(k):
    """Lavater shade k (1..13): the filled silhouette, cropped at the chin line (the bust is cut away)"""
    a = np.asarray(F.plate(f'shade_{k:02d}'), np.float32) / 255
    m = F.silhouette(a, .35, 2)
    ys, xs = np.nonzero(m); y0, y1 = ys.min(), ys.max()
    cut_y = int(y0 + .70 * (y1 - y0))
    m = m[y0:cut_y]
    ys, xs = np.nonzero(m); m = m[:, xs.min():xs.max() + 1]
    return m.astype(np.float32)


EEL_HEAD = {'eel_sharpnosed': 'left', 'eel_conger': 'left', 'eel_muraena': 'left', 'eel_broadnosed': 'right'}


@functools.lru_cache(None)
def eel_body(key, drop_head=.16):
    """the eel cut from its plate, its own head cut off, turned so the cut end is up: returns (ink, alpha) arrays"""
    a = np.asarray(F.plate(key), np.float32) / 255
    A = F.silhouette(F.levels(a, 1, 99.5), .62, 3)
    ys, xs = np.nonzero(A); a, A = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], A[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    if EEL_HEAD[key] == 'right': a, A = a[:, ::-1], A[:, ::-1]
    n = A.shape[1]; c = int(n * drop_head)
    a, A = a[:, c:], A[:, c:]
    ink = 1 - F.levels(a, 2, 98, 1.8)                 # printed darker: cut steel
    ink = np.rot90(ink, -1); A = np.rot90(A, -1)          # cut end (was left) now at the top
    return np.ascontiguousarray(ink), np.ascontiguousarray(A.astype(np.float32))


def _resize(arr, w, h):
    return np.asarray(Image.fromarray(arr.astype(np.float32)).resize((max(1, int(w)), max(1, int(h))), Image.LANCZOS), np.float32)


def hybrid(shade, eel, height=80, head_frac=.30, eye=True, hook='crown', body_len=1.0):
    """a soul: shade head on an eel body, hanging. height in final px. Anchor: the hook's eye (top), or the mouth hook."""
    s = SS; Ht = height * s; Hh = Ht * head_frac
    hm = shade_mask(shade); hw = hm.shape[1] * Hh / hm.shape[0]
    head = np.clip(_resize(hm, hw, Hh), 0, 1)
    bi, ba = eel_body(eel)
    blen = (Ht - Hh * .8) * body_len
    sc = blen / bi.shape[0]; bw = bi.shape[1] * sc
    bi = np.clip(_resize(bi, bw, blen), 0, 1); ba = np.clip(_resize(ba, bw, blen), 0, 1)
    top_pad = 14 * s if hook == 'crown' else 2 * s
    Wc = int(max(hw, bw) + 16 * s); Hc = int(top_pad + Hh * .8 + blen + 2 * s)
    ink = np.zeros((Hc, Wc), np.float32); al = np.zeros_like(ink)
    hx0 = int((Wc - hw) / 2); hy0 = int(top_pad)
    neck_x = hx0 + .40 * hw
    bx0 = int(neck_x - bw / 2); by0 = int(hy0 + Hh * .72)
    bh_, bw_ = bi.shape
    ink[by0:by0 + bh_, bx0:bx0 + bw_] = np.maximum(ink[by0:by0 + bh_, bx0:bx0 + bw_], bi * ba)
    al[by0:by0 + bh_, bx0:bx0 + bw_] = np.maximum(al[by0:by0 + bh_, bx0:bx0 + bw_], ba)
    hh_, hw_ = head.shape
    al[hy0:hy0 + hh_, hx0:hx0 + hw_] = np.maximum(al[hy0:hy0 + hh_, hx0:hx0 + hw_], head)
    ink[hy0:hy0 + hh_, hx0:hx0 + hw_] = np.maximum(ink[hy0:hy0 + hh_, hx0:hx0 + hw_], head)
    yy, xx = np.mgrid[0:Hc, 0:Wc].astype(np.float32)
    if eye:   # an eye cut through the steel: paper shows through
        ex, ey = hx0 + .66 * hw, hy0 + .40 * Hh
        e = np.hypot(xx - ex, (yy - ey) * 1.3) < max(1.6 * s, .055 * hw)
        al[e] = 0
    im = Image.new('L', (Wc, Hc), 0); d = ImageDraw.Draw(im)
    if hook == 'crown':  # an iron hook through the crown of the head, its eye at the top
        cx = hx0 + .42 * hw; top = 2 * s
        d.ellipse([cx - 3 * s, top, cx + 3 * s, top + 6 * s], outline=255, width=int(1.3 * s))
        d.line([(cx, top + 6 * s), (cx, hy0 + 4 * s)], 255, int(1.6 * s))
        d.arc([cx - 5 * s, hy0 - 1 * s, cx + 1 * s, hy0 + 7 * s], 0, 200, 255, int(1.6 * s))
        anchor = (cx, top + 1 * s)
    else:
        anchor = (hx0 + .45 * hw, hy0 + .1 * Hh)
    hk = _arr(im)
    ink = np.maximum(ink, hk); al = np.maximum(al, hk)
    c = F.Cut(ink, al, anchor)
    return c.scaled(1 / s)


SOUL_SHADES = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 2]
SOUL_EELS = ['eel_sharpnosed', 'eel_conger', 'eel_sharpnosed', 'eel_conger', 'eel_sharpnosed', 'eel_conger',
             'eel_conger', 'eel_sharpnosed', 'eel_conger', 'eel_sharpnosed', 'eel_conger', 'eel_sharpnosed']
SOUL_LEN = [1.0, .92, .85, 1.08, .95, .88, 1.04, .9, 1.0, .86, 1.06, .94]


@functools.lru_cache(None)
def soul(i, height=78):
    """soul i (0..11): facing right; .flip() faces left"""
    return hybrid(SOUL_SHADES[i], SOUL_EELS[i], height, body_len=SOUL_LEN[i])


@functools.lru_cache(None)
def number13(height=92):
    """Number 13: shade 13 on the spotted Muraena; it has swallowed the hook (a hook out of the mouth, the line broken).
    Built hanging like the others, but it is always shown turned on its side, swimming away."""
    c = hybrid(13, 'eel_muraena', height, hook='none', body_len=.95)
    s = SS; big = c.scaled(s)
    im = Image.new('L', (big.w + 30 * s, big.h), 0); d = ImageDraw.Draw(im)
    # the swallowed hook: from the mouth, a shank and a barb, and a frayed end of line
    hm = big.alpha > .5; ys, xs = np.nonzero(hm[: int(big.h * .32)])
    mx = xs.max(); my = int(ys[xs == mx].mean()) + int(.05 * big.h)
    d.line([(mx - 2 * s, my), (mx + 9 * s, my)], 255, int(1.8 * s))
    d.arc([mx + 5 * s, my - 6 * s, mx + 13 * s, my + 2 * s], 270, 135, 255, int(1.8 * s))
    for k in range(3):
        d.line([(mx + 9 * s, my), (mx + (15 + 3 * k) * s, my + (k - 1) * 3 * s)], 255, int(.9 * s))
    hk = _arr(im)
    ink = np.zeros_like(hk); al = np.zeros_like(hk)
    ink[:, :big.w] = big.ink; al[:, :big.w] = big.alpha
    c2 = F.Cut(np.maximum(ink, hk), np.maximum(al, hk), (big.w * .45, big.h * .5))
    return c2.scaled(1 / s)


@functools.lru_cache(None)
def number13_head(height=92):
    """the same cut as number13(), keeping only the head (shade 13): Number 13's mark, printed in rust everywhere"""
    c = number13(height); A = c.alpha.copy(); A[int(c.h * .36):] = 0
    return F.Cut(c.ink * (A > 0), A, c.anchor)


# ------------------------------------------------------------------ the double act
@functools.lru_cache(None)
def eelman(length=330):
    """the Eelman: horizontal, head to the left. Shade 2 (curls at the cheek) on the Conger, pointed hat, eye cut through,
    barbed tail. Anchor at the middle of the back (where its two wires hold it)."""
    s = 2
    a = np.asarray(F.plate('eel_conger'), np.float32) / 255
    A = F.silhouette(F.levels(a, 1, 99.5), .62, 3); ys, xs = np.nonzero(A)
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; A = A[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    c = int(A.shape[1] * .15); a = a[:, c:]; A = A[:, c:]
    L = length * s * .8; sc = L / A.shape[1]
    bi = np.clip(_resize(1 - F.levels(a, 2, 98), A.shape[1] * sc, A.shape[0] * sc), 0, 1)
    ba = np.clip(_resize(A.astype(np.float32), A.shape[1] * sc, A.shape[0] * sc), 0, 1)
    hm = shade_mask(2)[:, ::-1]                     # face left
    Hh = length * s * .30; hw = hm.shape[1] * Hh / hm.shape[0]
    head = np.clip(_resize(hm, hw, Hh), 0, 1)
    hat_h = Hh * .9
    hx0, hy0 = 4 * s, int(max(hat_h, bi.shape[0] / 2 - Hh * .52 + 2 * s))
    Wc = int(hw * .7 + bi.shape[1] + 40 * s); Hc = int(max(hy0 + Hh + 10 * s, hy0 + Hh * .52 + bi.shape[0] / 2 + 3 * s))
    ink = np.zeros((Hc, Wc), np.float32); al = np.zeros_like(ink)
    bx0 = int(hx0 + hw * .62); by0 = int(hy0 + Hh * .52 - bi.shape[0] / 2)
    sl = (slice(by0, by0 + bi.shape[0]), slice(bx0, bx0 + bi.shape[1]))
    ink[sl] = np.maximum(ink[sl], bi * ba); al[sl] = np.maximum(al[sl], ba)
    sl = (slice(hy0, hy0 + head.shape[0]), slice(hx0, hx0 + head.shape[1]))
    ink[sl] = np.maximum(ink[sl], head); al[sl] = np.maximum(al[sl], head)
    im = Image.new('L', (Wc, Hc), 0); d = ImageDraw.Draw(im)
    # pointed hat: a tall cone leaning back, with a brim
    bx, by = hx0 + hw * .58, hy0 + Hh * .14
    d.polygon([(bx - hw * .42, by), (bx + hw * .30, by - 2 * s), (bx + hw * .38, by - hat_h * .98)], 255)
    d.line([(bx - hw * .55, by + 2 * s), (bx + hw * .45, by - 3 * s)], 255, int(3 * s))
    hat = _arr(im)
    hatch = _hatch(hat.shape, .35, 60, 3.0 * s)
    ink = np.maximum(ink, np.where(hat > .5, np.maximum(hatch, .25), 0)); al = np.maximum(al, hat)
    edge = hat - ndimage.binary_erosion(hat > .5, iterations=s).astype(np.float32)
    ink = np.maximum(ink, edge)
    # barbed tail: three barbs at the tail end
    im2 = Image.new('L', (Wc, Hc), 0); d2 = ImageDraw.Draw(im2)
    tx, ty = bx0 + bi.shape[1] - 2 * s, by0 + bi.shape[0] * .5
    ys_, xs_ = np.nonzero(ba[:, -int(10 * s):] > .5)
    if len(ys_): ty = by0 + ys_.mean()
    for k, (dx, dy) in enumerate([(26, -14), (30, 0), (24, 14)]):
        d2.polygon([(tx - 4 * s, ty - 3 * s), (tx + dx * s, ty + dy * s), (tx - 4 * s, ty + 3 * s)], 255)
    tail = _arr(im2); ink = np.maximum(ink, tail); al = np.maximum(al, tail)
    yy, xx = np.mgrid[0:Hc, 0:Wc].astype(np.float32)
    e = np.hypot(xx - (hx0 + hw * .33), (yy - (hy0 + Hh * .40)) * 1.2) < 3.2 * s
    al[e] = 0
    anchor = (bx0 + bi.shape[1] * .35, by0 + 2 * s)
    ym = int(hy0 + Hh * .70); row = np.nonzero(al[ym, :int(hx0 + hw)] > .5)[0]
    lip = row.min() if len(row) else hx0
    c = F.Cut(ink, al, anchor).scaled(1 / s); c.mouth = (lip / s, ym / s)
    return c


VULT_POLY_Q = [(330, 3), (352, 0), (372, 6), (398, 8), (402, 16), (388, 20), (372, 24), (356, 28), (350, 40), (348, 58), (352, 72),
               (368, 92), (378, 120), (382, 150), (376, 185), (362, 215), (340, 240), (300, 262), (255, 282), (222, 292), (210, 300),
               (215, 312), (240, 325), (268, 338), (262, 345), (240, 340), (212, 330), (196, 320), (186, 330), (190, 345), (206, 362),
               (232, 372), (228, 378), (200, 372), (178, 356), (170, 330), (160, 312), (140, 316), (110, 330), (80, 345), (50, 355),
               (40, 345), (60, 320), (90, 290), (120, 250), (150, 210), (185, 170), (215, 140), (250, 110), (280, 80), (290, 55),
               (300, 25), (315, 8)]
VULT_Q = 1755 / 434.0
NECK_Q = 76


@functools.lru_cache(None)
def vulture(height=150):
    """(body, head, neck pivot in body coords): Yarrell's Egyptian Vulture cut along its contour; head separately"""
    im = F.plate('vulture'); a = np.asarray(im, np.float32) / 255
    poly = [(x * VULT_Q, y * VULT_Q) for x, y in VULT_POLY_Q]
    pm = Image.new('L', im.size, 0); ImageDraw.Draw(pm).polygon(poly, 255)
    A = np.asarray(pm, np.float32) / 255
    yy = np.arange(A.shape[0])[:, None]
    neck = NECK_Q * VULT_Q
    Ab = A * (yy >= neck - 6); Ah = A * (yy < neck + 10)
    ink = 1 - F.levels(a, 1, 99, 1.1)
    ys, xs = np.nonzero(A > .5); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    sc = height / (y1 - y0)
    def mk(al):
        I = _resize(ink[y0:y1, x0:x1], (x1 - x0) * sc, (y1 - y0) * sc); Al = _resize(al[y0:y1, x0:x1], (x1 - x0) * sc, (y1 - y0) * sc)
        return np.clip(I, 0, 1), np.clip(Al, 0, 1)
    bi, ba = mk(Ab); hi, ha = mk(Ah)
    feet = ((206 * VULT_Q - x0) * sc, (372 * VULT_Q - y0) * sc)
    pivot = ((340 * VULT_Q - x0) * sc, (neck - y0) * sc)
    return F.Cut(bi, ba, feet), F.Cut(hi, ha, pivot), pivot, feet


def _crop(c, pad=(0, 0, 0, 0)):
    """crop a cut to its alpha's box (+ pad l, t, r, b), keeping the anchor; returns (cut, (x0, y0)) in old coords"""
    ys, xs = np.nonzero(c.alpha > .01)
    x0, y0 = max(0, xs.min() - pad[0]), max(0, ys.min() - pad[1])
    x1, y1 = xs.max() + 1 + pad[2], ys.max() + 1 + pad[3]
    I = np.zeros((y1 - y0, x1 - x0), np.float32); A = np.zeros_like(I)
    h, w = min(y1, c.h) - y0, min(x1, c.w) - x0
    I[:h, :w] = c.ink[y0:y0 + h, x0:x0 + w]; A[:h, :w] = c.alpha[y0:y0 + h, x0:x0 + w]
    return F.Cut(I, A, (c.anchor[0] - x0, c.anchor[1] - y0)), (x0, y0)


@functools.lru_cache(None)
def vulture_parts(height=150):
    """the Vulture for acting (pilot round 1): body (anchor: feet), head without its lower mandible (anchor: the neck
    pivot), the lower mandible (anchor: the gape), and the gape's place in the head's coords. The mandible is cut from
    Yarrell's own beak along the line of the mouth, so the bill can open on the voice."""
    body, head, pivot, feet = vulture(height)
    s = height / (378.0 * VULT_Q) * VULT_Q            # plate-Q units -> final px (the cut's box starts at Q (40, 0))
    qx = lambda x: (x - 40) * s; qy = lambda y: y * s
    yy, xx = np.mgrid[0:head.h, 0:head.w].astype(np.float32)
    lower = (xx > qx(355)) & (yy > qy(16.5) + (xx - qx(355)) * .0) & (yy < qy(34))
    gape = (qx(355), qy(18))
    mand = F.Cut(head.ink * lower, head.alpha * lower, gape)
    upper = F.Cut(head.ink, head.alpha * ~lower, head.anchor)
    hc, (hx0, hy0) = _crop(upper, (4, 4, 14, 22))
    mc, _ = _crop(mand, (2, 2, 2, 2))
    return body, hc, mc, (gape[0] - hx0, gape[1] - hy0), pivot, feet


def combine(base, part, x, y):
    """lay cut `part` (its anchor at x, y in base's coords) over `base`; returns a new Cut with base's anchor"""
    I, A = base.ink.copy(), base.alpha.copy()
    x0, y0 = int(round(x - part.anchor[0])), int(round(y - part.anchor[1]))
    sx0, sy0 = max(0, -x0), max(0, -y0); sx1, sy1 = min(part.w, base.w - x0), min(part.h, base.h - y0)
    if sx1 > sx0 and sy1 > sy0:
        sl = (slice(y0 + sy0, y0 + sy1), slice(x0 + sx0, x0 + sx1))
        pa = part.alpha[sy0:sy1, sx0:sx1]; pi = part.ink[sy0:sy1, sx0:sx1]
        A2 = A[sl] + pa * (1 - A[sl])
        I[sl] = (I[sl] * A[sl] * (1 - pa) + pi * pa) / np.maximum(A2, 1e-4); A[sl] = A2
    return F.Cut(I, A, base.anchor)


@functools.lru_cache(None)
def vulture_head(height, gape_deg=0, flip=False):
    """the head with the bill open by gape_deg (quantised by the caller), facing right, or left if flip"""
    body, hc, mc, g, pivot, feet = vulture_parts(height)
    c = combine(hc, F.rotate(mc, -gape_deg), g[0], g[1]) if gape_deg else hc
    if not flip: return c
    d = 20 * height / 378.0                  # the pivot sits at the neck's front edge; turn about the neck's middle
    f = c.flip(); f.anchor = (f.anchor[0] + 2 * d, f.anchor[1]); return f


@functools.lru_cache(None)
def eelman_mouth(length=330, level=0, flip=False):
    """the Eelman with its mouth cut open (level 0..6): a wedge taken out of the steel at the front of the face, so the
    paper shows through, as its eye does (pilot round 1: it has a mouth now)"""
    c = eelman(length)
    if level:
        A = c.alpha.copy(); Hh = length * .30
        hx0 = 2; ym = c.mouth[1]; lip = c.mouth[0]
        op = level / 6 * .085 * Hh
        im = Image.new('L', (c.w, c.h), 0)
        ImageDraw.Draw(im).polygon([(lip + .20 * Hh * .9, ym - .01 * Hh), (lip - 6, ym - op * .55), (lip - 6, ym + op)], 255)
        A *= 1 - _arr(im); c = F.Cut(c.ink, A, c.anchor)
    return c.flip() if flip else c


# ------------------------------------------------------------------ the machines
@functools.lru_cache(None)
def saw_blade(r=34):
    """a circular saw blade (own drawing, engraved manner): 28 hooked teeth, gullets, an arbor hole, a ring of rivets,
    radial hatching with a sheen. Anchor at the arbor."""
    s = SS; R = r * s; n = 28; size = int(2 * R + 8 * s)
    c = size / 2
    pts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n; a1 = 2 * math.pi * (k + .55) / n; a2 = 2 * math.pi * (k + 1) / n
        pts += [(c + R * .86 * math.cos(a0), c + R * .86 * math.sin(a0)), (c + R * math.cos(a1), c + R * math.sin(a1)),
                (c + R * .9 * math.cos(a2 - .02), c + R * .9 * math.sin(a2 - .02))]
    m = Image.new('L', (size, size), 0); ImageDraw.Draw(m).polygon(pts, 255)
    M = _arr(m)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32); rr = np.hypot(xx - c, yy - c); th = np.arctan2(yy - c, xx - c)
    tone = .25 + .45 * (.5 + .5 * np.cos(th - 2.3))
    radial = np.clip(tone * 2.2 / 2 + .5 - np.abs(((th * 60 / math.pi) % 2) - 1) * 3.0, 0, 1)
    ink = radial * M
    ink[np.abs(rr - R * .78) < .9 * s] = 1
    ink[rr < R * .17] = 0; M2 = M.copy(); M2[rr < R * .12] = 0
    ink[np.abs(rr - R * .17) < 1.2 * s] = 1
    for k in range(6):
        a = 2 * math.pi * k / 6 + .3; ink[np.hypot(xx - c - R * .45 * math.cos(a), yy - c - R * .45 * math.sin(a)) < 2.2 * s] = 1
    edge = M - ndimage.binary_erosion(M > .5, iterations=s).astype(np.float32)
    ink = np.maximum(ink, edge)
    sheen = (np.abs(th + 2.4) < .12) & (rr > R * .25) & (rr < R * .74); ink[sheen] = 0
    return F.Cut(ink, M2, (c, c)).scaled(1 / s)


@functools.lru_cache(None)
def derrick(height=190):
    """the Control Tower's lattice: the right-hand derrick of Henry's gas-lit oil field, cut as a trapezoid that keeps
    the plate's night inside the lattice. Anchor at the middle of its foot."""
    poly = [(150, 15), (325, 15), (391, 1252), (30, 1252)]
    c = F.cut('derrick', poly=poly, height=height, mode='poly', lo=1, hi=99, gamma=.95)
    c.anchor = (c.w * (210 / 391), c.h)
    return c


@functools.lru_cache(None)
def tank(w=46):
    """the rusted tank on the derrick (own drawing): riveted cylinder, a pointed cap with finial, two spouts"""
    s = SS; W_, H_ = int((w + 30) * s), int(w * 1.6 * s)
    cx = W_ / 2; top = w * .55 * s; bot = H_ - 4 * s; hw = w * s / 2
    m = Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(m)
    d.rectangle([cx - hw, top, cx + hw, bot], 255)
    d.polygon([(cx - hw - 3 * s, top + 2 * s), (cx, 2 * s), (cx + hw + 3 * s, top + 2 * s)], 255)
    d.polygon([(cx + hw, top + 14 * s), (cx + hw + 14 * s, top + 8 * s), (cx + hw + 14 * s, top + 12 * s), (cx + hw, top + 20 * s)], 255)
    d.polygon([(cx - hw, bot - 12 * s), (cx - hw - 12 * s, bot - 2 * s), (cx - hw - 9 * s, bot), (cx - hw, bot - 6 * s)], 255)
    M = _arr(m)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    shade = np.clip((xx - (cx - hw)) / (2 * hw), 0, 1)
    ink = _hatch(M.shape, .2 + .65 * shade, 90, 2.6 * s) * M
    ink = np.maximum(ink, _hatch(M.shape, np.clip(shade - .5, 0, 1) * 1.4, 20, 3 * s) * M)
    for k in range(4):
        yk = top + (bot - top) * (k + .5) / 4
        band = (np.abs(yy - yk) < .8 * s) & (M > .5); ink[band] = 1
        for j in range(7):
            xr = cx - hw + (j + .5) * 2 * hw / 7; ink[np.hypot(xx - xr, yy - yk - 2 * s) < 1.1 * s] = 1
    rust = np.random.default_rng(4).random(M.shape) < .04
    ink[rust & (M > .5)] = 1
    edge = M - ndimage.binary_erosion(M > .5, iterations=s).astype(np.float32)
    ink = np.maximum(ink, edge)
    return F.Cut(ink, M, (cx, bot)).scaled(1 / s)


SINGER_BOX = (0, 0, 500, 470)
NEEDLEBAR = (145, 30, 200, 245)        # the needle bar and its column, in plate pixels


@functools.lru_cache(None)
def singer(width=120):
    """(machine without its needle bar, the needle bar strip, scale): the needle bar moves on its own at each stitch"""
    full = F.cut('singer_1851', SINGER_BOX, width=width, mode='fill', close=2)
    sc = width / (SINGER_BOX[2] - SINGER_BOX[0])
    x0, y0, x1, y1 = [int(round(v * sc)) for v in NEEDLEBAR]
    bar = F.Cut(full.ink[y0:y1, x0:x1].copy(), full.alpha[y0:y1, x0:x1].copy(), (0, 0))
    base = F.Cut(full.ink.copy(), full.alpha.copy(), (full.w / 2, full.h))
    base.alpha[y0:y1, x0:x1] *= 0.0
    # what was behind the bar is the plate's paper
    base.ink[y0:y1, x0:x1] = 0; base.alpha[y0:y1, x0:x1] = full.alpha[y0:y1, x0:x1] * .999
    return base, bar, (x0, y0), sc


@functools.lru_cache(None)
def hook(h=38):
    """the Redemption Chandelier's hook (own drawing): a chandelier crown of scrolled arms over a heavy hook. Anchor top."""
    s = SS; w = 46; W_, H_ = w * s, (h + 4) * s; cx = W_ / 2
    im = Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(im)
    d.line([(cx, 0), (cx, 10 * s)], 255, int(2.4 * s))
    for sg in (-1, 1):
        pts = [(cx + sg * (3 + 16 * u / math.pi) * s, (10 + 5 * math.sin(u)) * s) for u in np.linspace(0, math.pi * 1.3, 18)]
        d.line(pts, 255, int(1.7 * s))
        d.rectangle([cx + sg * 20 * s - 2 * s, 1 * s, cx + sg * 20 * s + 2 * s, 7 * s], 255)
    d.line([(cx - 6 * s, 11 * s), (cx + 6 * s, 11 * s)], 255, int(2.6 * s))
    J = [(cx, 12 * s), (cx, 24 * s)] + [(cx + (-7 + 7 * math.cos(u)) * s, (31 + 7 * math.sin(u)) * s) for u in np.linspace(0, math.pi * 1.25, 24)]
    d.line(J, 255, int(4.4 * s))
    d.polygon([(cx - 14 * s, 29 * s), (cx - 16 * s, 22 * s), (cx - 11 * s, 27 * s)], 255)
    ink = _arr(im)
    return F.Cut(ink, ink, (cx, 0)).scaled(1 / s)


@functools.lru_cache(None)
def car(i, w=60, dark=False):
    """a commuter's car (own drawing, engraved manner): a 1990s sedan in profile, hatched body, glazed cabin, two
    wheels; the window is left open so the soul inside can be printed into it. Anchor at the middle of the road line.
    dark (Part IV round 2): the windows black, the broadcast's light gone out of the car."""
    s = SS; h = w * .46; W_, H_ = int(w * s), int(h * s)
    m = Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(m)
    body = [(2 * s, H_ * .50), (W_ * .20, H_ * .42), (W_ * .32, H_ * .12), (W_ * .70, H_ * .10), (W_ * .84, H_ * .40),
            (W_ - 2 * s, H_ * .48), (W_ - 1 * s, H_ * .76), (2 * s, H_ * .78)]
    d.polygon(body, 255)
    M = _arr(m)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    rng = np.random.default_rng(31 + i)
    tone = .45 + .25 * (yy / H_) + rng.uniform(-.12, .12)
    ink = _hatch(M.shape, tone, 0, 2.4 * s) * M
    ink = np.maximum(ink, _hatch(M.shape, np.clip(yy / H_ - .5, 0, 1) * 1.2, 70, 3.2 * s) * M)
    win = Image.new('L', (W_, H_), 0); dw = ImageDraw.Draw(win)
    dw.polygon([(W_ * .34, H_ * .16), (W_ * .50, H_ * .15), (W_ * .50, H_ * .40), (W_ * .26, H_ * .41)], 255)
    dw.polygon([(W_ * .53, H_ * .15), (W_ * .68, H_ * .14), (W_ * .79, H_ * .40), (W_ * .53, H_ * .40)], 255)
    Wm = _arr(win) > .5
    ink[Wm] = .9 if dark else .08
    ink[(np.abs(yy - H_ * .44) < .9 * s) & (M > .5)] = 1
    edge = M - ndimage.binary_erosion(M > .5, iterations=s).astype(np.float32); ink = np.maximum(ink, edge)
    for wx in (W_ * .22, W_ * .78):
        r = H_ * .21; wy = H_ * .76
        disk = np.hypot(xx - wx, yy - wy) < r
        ink[disk] = 1; M[disk] = 1
        hub = np.hypot(xx - wx, yy - wy) < r * .45; ink[hub] = .1
        ink[np.hypot(xx - wx, yy - wy) < r * .15] = 1
    lamp = np.hypot((xx - (W_ - 3 * s)) / 1.6, yy - H_ * .55) < 2.2 * s; ink[lamp] = 0; M[lamp] = 1
    c = F.Cut(ink, M, (W_ / 2, H_ * .97)).scaled(1 / s)
    c.window = (w * .42, h * .30)  # window centre relative to the cut's top-left (final px): where the soul sits
    return c


@functools.lru_cache(None)
def soul_in_window(i, h=13):
    """the soul at home: its own shade, printed small in the car window (13 px), facing forward"""
    k = SOUL_SHADES[i] if i < 12 else 13
    hm = shade_mask(k); w = hm.shape[1] * h / hm.shape[0]
    a = np.clip(_resize(hm, w, h), 0, 1)
    return F.Cut(a, a, (w / 2, h * .55))
