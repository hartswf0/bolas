"""Kingdom IV · Ernst. The new hybrid nouns of Part IV, built to the forms of Ashton's sculptures (kingdom/REFERENCE.md,
and the reference photographs consulted, never copied), each from found plates where a plate exists and from the
swarm's own drawing in the engraved language where none does. Every builder returns frag.Cut objects (or ink/alpha
pairs) at final size; all are cached.

  superstructure  Appletons' traction engine (boiler, flywheel, gears; 1880) on an iron arcade of the swarm's drawing,
                  under five lattice booms cut from Appletons' floating crane (mast, jib, A-frame, strut), leaning on
                  each other, with the crane's winding drums as extra flywheels: rusted, crowded
  press-pulpit    Hansard's Columbian press (Typographia, 1825; eagle and all) set on a drawn pulpit with a sounding
                  board: the press is the Super Dogmatizer's pulpit. Its die is a numbering head (own drawing)
  Terminus        a column of Lavater's shades, each in an iron porthole, on a gear, under a speaking horn: faces look
                  out of iron (Ashton's column of faces)
  Super Hoser     a fire hose on a gallows: Appletons' steam fire engine at the foot, the hose up the post and along
                  the arm, a brass nozzle hanging (own drawing)
  covers          the Sewer Brick Road's manhole covers, cast with a year each, 1996-2002 (own drawing)
  the idea        Newman's Swallow-tailed Moth (1869): small, pale, unindustrial; never stamped
  stamped ideas   the pump section of Appletons' fire engine, which reads as a lamp bulb, with a number on it
  Number 13       Doré's Amos (plate 53: 'I was no prophet ... but an herdman') cut along his contour, with shade 13
                  printed in rust over his head, the swallowed hook still at the mouth: older, on a staff
  porch           Downing's suburban cottage with its veranda (1842): a generic engraved porch
  receiver        Prescott's hand holding a telephone receiver (1878): the Dogmatizer's line, the inspectors' line
  stove           Appletons' hot-air cooking stove (vol. 2): Part V's stoves, a shade looking out of its firebox door"""
import math, functools, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import engrave as E
import frag as F
import kit as K
import stage as S

W, H = 960, 540
SS = 3


def _arr(im): return np.asarray(im, np.float32) / 255


def _hatch(shape, tone, angle, spacing):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    a = math.radians(angle); u = xx * math.cos(a) + yy * math.sin(a)
    ph = u % spacing; d = np.minimum(ph, spacing - ph)
    return np.clip(np.clip(tone, 0, 1) * spacing * .9 / 2 + .5 - d, 0, 1).astype(np.float32)


def layer():
    """an empty full-frame (ink, alpha) pair"""
    return np.zeros((H, W), np.float32), np.zeros((H, W), np.float32)


def put(I, A, c, x, y, flat=0.0):
    """lay cut c (anchor at x, y) into a full-frame ink/alpha pair (over what is there); returns the placed alpha"""
    P = 1 - I.copy(); a = F.paste(P, c, x, y, flat=flat)
    I[:] = 1 - P; A[:] = np.maximum(A, a); return a


def stroke(I, A, pts, w, k=1.0):
    m = E.polyline(pts, w) * k; I[:] = np.maximum(I, m); A[:] = np.maximum(A, m); return m


# ------------------------------------------------------------------ cuts from the plates
@functools.lru_cache(None)
def boom(kind, length):
    """a lattice boom cut from the floating crane: 'mast' (the vertical lattice column), 'jib' (the horizontal lattice
    arm), 'frame' (the A-frame tower), 'strut' (the diagonal strut). Returned upright (base at the bottom), `length` px
    long; anchor at the base's middle."""
    if kind == 'mast': c = F.cut('crane', (995, 14, 1088, 830), height=length, mode='rect', lo=1, hi=99, gamma=1.3)
    elif kind == 'jib':
        c0 = F.cut('crane', (40, 772, 1850, 838), width=length, mode='rect', lo=1, hi=99, gamma=1.3)
        c = F.Cut(np.ascontiguousarray(np.rot90(c0.ink)), np.ascontiguousarray(np.rot90(c0.alpha)))
    elif kind == 'frame':
        poly = [(990, 846), (1082, 846), (1330, 1846), (735, 1846)]
        c = F.cut('crane', (730, 840, 1335, 1850), height=length, poly=poly, lo=1, hi=99, gamma=1.3)
    else:
        poly = [(1790, 850), (1845, 872), (1262, 1842), (1198, 1832)]
        c = F.cut('crane', (1195, 845, 1850, 1848), height=length, poly=poly, lo=1, hi=99, gamma=1.3)
    # round 2 (repair 7): black iron, not a line drawing. The lattice is closed into solid members (the gaps between
    # the bars filled; only the large openings of the A-frame stay open), inked dark, with the plate's own lattice
    # printed over it in full black: no sky shows through a member.
    lat = np.clip(c.ink * 1.15, 0, 1)
    if kind != 'frame':
        sol = ndimage.binary_fill_holes(ndimage.binary_closing(lat > .22, iterations=4))
    else:                     # the A-frame tower: its two legs and four ties are iron; the inside is open
        al = c.alpha > .5; hh, ww = al.shape; sol = np.zeros_like(al)
        wl = max(4, int(ww * .085)); yy = np.arange(hh)
        for y in range(hh):
            xs = np.nonzero(al[y])[0]
            if len(xs) < 2: continue
            sol[y, xs[0]:xs[0] + wl] = True; sol[y, max(xs[0], xs[-1] - wl + 1):xs[-1] + 1] = True
            if any(abs(y - f * hh) < max(2, hh * .013) for f in (.03, .3, .55, .8)): sol[y, xs[0]:xs[-1] + 1] = True
    sol = ndimage.binary_opening(sol, iterations=1) & (c.alpha > .5)
    A = ndimage.gaussian_filter(sol.astype(np.float32), .6)
    ink = np.maximum(.74 + .1 * _hatch(lat.shape, .6, 60, 2.2), lat) * (A > .02)
    c = F.Cut(np.clip(ink, 0, 1), np.clip(A, 0, 1))
    c.anchor = (c.w / 2, c.h - 1); return c


def _small_holes(m, area):
    """the holes of mask m smaller than `area` px (to be filled)"""
    holes = ndimage.binary_fill_holes(m) & ~m
    lab, n = ndimage.label(holes)
    if n == 0: return holes
    sz = ndimage.sum(holes, lab, range(1, n + 1))
    keep = np.zeros(n + 1, bool); keep[1:] = sz < area
    return keep[lab]


@functools.lru_cache(None)
def drums(h):
    """the crane's winding drums and gear wheels: extra flywheels"""
    return F.cut('crane', (892, 1612, 1112, 1842), height=h, mode='fill', thr=.75, close=4, lo=1, hi=99, gamma=1.2)


@functools.lru_cache(None)
def traction(w):
    c = F.cut('traction', (0, 60, 1580, 1220), width=w, mode='fill', thr=.8, close=5, lo=1, hi=99, gamma=1.15)
    c.anchor = (c.w / 2, c.h - 1); return c


@functools.lru_cache(None)
def fire_engine(w):
    c = F.cut('fire_engine', (0, 70, 1730, 1370), width=w, mode='fill', thr=.8, close=5, lo=1, hi=99, gamma=1.1)
    c.anchor = (c.w / 2, c.h - 1); return c


@functools.lru_cache(None)
def columbian(w):
    """the Columbian press, the tympan and frisket folded up behind it, cut along its contour (round 2, repair 7: the
    plate's own paper rectangle is cut away; the openings of the frisket are cut out too, so the sky shows through)"""
    c = F.cut('columbian', (14, 22, 770, 640), width=w, mode='fill', thr=.8, close=6, lo=4, hi=93, gamma=1.25)
    paper = ndimage.binary_opening(c.ink < .12, iterations=2) & (c.alpha > .5)
    lab, n = ndimage.label(paper)
    if n:
        sz = ndimage.sum(paper, lab, range(1, n + 1)); keep = np.zeros(n + 1, bool); keep[1:] = sz > (w / 60.0) ** 2
        c = F.Cut(c.ink, c.alpha * (1 - ndimage.gaussian_filter(keep[lab].astype(np.float32), .7)))
    return c


@functools.lru_cache(None)
def moth(w=26):
    c = F.cut('moth', (0, 0, 775, 420), width=w, mode='fill', thr=.85, close=6, lo=2, hi=98, gamma=.9)
    c.anchor = (c.w / 2, c.h / 2); return c


@functools.lru_cache(None)
def bulb(h=S.BULB_H, number=None):
    """a stamped idea: the pump section of Appletons' fire engine (it reads as a lamp bulb), widened 1.45x so a
    serial fits on its globe; blank until the die strikes it, then with its number printed large on the globe
    (round 2, repair 1: the digits stand at least 10 px tall at the scene's scale)"""
    c = F.cut('pump_bulb', (20, 10, 560, 1150), height=h, mode='fill', thr=.85, close=24, lo=1, hi=99, gamma=1.1)
    c = F.squash(c, 1.45, 1.0)
    # the globe's outline is too faint on the right for the scissors: the globe is cut along its convex hull
    from scipy.spatial import ConvexHull
    ys, xs = np.nonzero((c.ink > .2) & (np.arange(c.h)[:, None] < c.h * .66))
    A = c.alpha.copy()
    if len(xs) > 8:
        pts = np.stack([xs, ys], 1).astype(np.float32); hull = pts[ConvexHull(pts).vertices]
        im = Image.new('L', (c.w * 4, c.h * 4), 0); ImageDraw.Draw(im).polygon([(x * 4 + 2, y * 4 + 2) for x, y in hull], 255)
        A = np.maximum(A, np.asarray(im.resize((c.w, c.h), Image.LANCZOS), np.float32) / 255)
    c = F.Cut(c.ink * .8, A); c.anchor = (c.w / 2, c.h - 1)
    if number is not None:
        s = 4; im = Image.new('L', (c.w * s, c.h * s), 0); d = ImageDraw.Draw(im)
        from card import font
        txt = str(number); fs = int(c.h * s * (.6 if len(txt) < 2 else .5))
        d.text((c.w * s / 2, c.h * s * .33), txt, font=font('serif_b', fs), fill=255, anchor='mm')
        m = np.asarray(im.resize((c.w, c.h), Image.LANCZOS), np.float32) / 255
        glass = np.zeros_like(c.alpha); glass[:int(c.h * .62)] = 1
        ink = np.where(glass > 0, c.ink * .35, c.ink)                  # the globe pale, the number black on it
        c = F.Cut(np.maximum(ink, m * c.alpha), c.alpha, c.anchor)
    return c


@functools.lru_cache(None)
def number13(h=52, flip=False):
    """Number 13, older: Doré's Amos with shade 13 in rust over his bowed head and the swallowed hook at the mouth.
    Returns (cut, rust alpha in the cut's coords). Anchor: the feet, at the label's centre of mass in x."""
    im = F.plate('amos'); mk = F.plate('amos_mask')
    a = np.asarray(im, np.float32) / 255; m = np.asarray(mk, np.float32) / 255
    sc = h / a.shape[0]; w = max(4, int(round(a.shape[1] * sc)))
    ink = 1 - F.levels(np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255, 1, 99.5, 1.15)
    al = np.clip(np.asarray(mk.resize((w, h), Image.LANCZOS), np.float32) / 255, 0, 1)
    ink = ink * al
    # the head: shade 13, facing right, printed in rust over Amos's hood (the hood stays around it)
    hm = K.shade_mask(13)[:, ::-1]; hh = h * .17; hw = hm.shape[1] * hh / hm.shape[0]      # Lavater's shade 13 faces left: turned to face right
    head = np.clip(np.asarray(Image.fromarray(hm.astype(np.float32)).resize((max(2, int(hw)), max(2, int(hh))), Image.LANCZOS)), 0, 1)
    hx, hy = int(w * .50), int(h * .035)
    rust = np.zeros_like(ink)
    y1, x1 = min(h, hy + head.shape[0]), min(w, hx + head.shape[1])
    hs = head[:y1 - hy, :x1 - hx]
    ink[hy:y1, hx:x1] = np.maximum(ink[hy:y1, hx:x1] * (1 - hs), hs)
    al[hy:y1, hx:x1] = np.maximum(al[hy:y1, hx:x1], hs); rust[hy:y1, hx:x1] = hs
    # round 2 (repair 6): he is still the eel. The swallowed hook at his mouth, its line snapped (three frayed strands),
    # and an eel's tail out from under the hem of the robe, behind him. Drawn at 4x on a widened canvas.
    pad = int(round(h * .32)); s4 = 4
    Wc, Hc = (w + 2 * pad) * s4, h * s4
    im2 = Image.new('L', (Wc, Hc), 0); d = ImageDraw.Draw(im2)
    lw = max(1, int(round(h * s4 / 95)))
    mx, my = (pad + hx + hw * .93) * s4, (hy + hh * .70) * s4                  # the mouth of shade 13 (facing right)
    u = h * s4 / 100.0
    d.line([(mx - 2 * u, my), (mx + 4 * u, my + .4 * u)], 255, lw)            # the shank, out of the mouth
    d.arc([mx + 2 * u, my - 1 * u, mx + 7 * u, my + 4 * u], 300, 160, 255, lw)  # the bend
    d.polygon([(mx + 2.2 * u, my + 1.6 * u), (mx + 1.2 * u, my + .2 * u), (mx + 3.2 * u, my + 1.0 * u)], 255)   # the barb
    lx, ly = mx + 4 * u, my - 1.5 * u
    d.line([(mx + 3.6 * u, my + .2 * u), (lx, ly), (lx + 5 * u, ly - 7 * u)], 255, max(1, lw * 2 // 3))   # the line
    for k in range(3):                                                         # where it snapped
        d.line([(lx + 5 * u, ly - 7 * u), (lx + (6 + 1.2 * k) * u, ly - (9.5 - 1.6 * k) * u)], 255, max(1, lw // 2))
    # the tail: from the back of the hem, along the ground, tapering, with a fin
    bx, by = (pad + w * .18) * s4, (h * .985) * s4
    pts = [(bx - (k / 24) * pad * 1.0 * s4, by - math.sin(k / 24 * math.pi * 1.3) * h * .06 * s4) for k in range(25)]
    for k in range(24):
        wk = max(1, int(h * s4 * .045 * (1 - k / 24) + 1)); d.line([pts[k], pts[k + 1]], 255, wk)
    d.polygon([pts[14], (pts[19][0], pts[19][1] - h * .05 * s4), pts[22]], 255)
    ex = np.asarray(im2.resize((w + 2 * pad, h), Image.LANCZOS), np.float32) / 255
    ink2 = np.zeros((h, w + 2 * pad), np.float32); al2 = np.zeros_like(ink2); r2 = np.zeros_like(ink2)
    ink2[:, pad:pad + w] = ink; al2[:, pad:pad + w] = al; r2[:, pad:pad + w] = rust
    ink = np.maximum(ink2, ex * .92); al = np.maximum(al2, ex); rust = r2; w = w + 2 * pad
    c = F.Cut(ink, al)
    ys, xs = np.nonzero(al > .5)
    c.anchor = (float(xs.mean()), float(ys.max()))
    c.hand = (pad + (w - 2 * pad) * .80, h * .30)   # where his hands are folded (the idea is held there)
    if flip:
        hx_ = c.hand[0]; c = c.flip(); rust = rust[:, ::-1].copy(); c.hand = (w - hx_, h * .30)
    return c, rust


@functools.lru_cache(None)
def porch(w):
    return F.cut('porch', None, width=w, mode='rect', lo=1, hi=99, gamma=1.05)


@functools.lru_cache(None)
def receiver(h, flip=False):
    c = F.cut('telephone', None, height=h, mode='fill', thr=.86, close=4, lo=1, hi=99, gamma=1.05)
    return c.flip() if flip else c


@functools.lru_cache(None)
def stove(w):
    c = F.cut('stove', (0, 20, 1030, 945), width=w, mode='fill', thr=.86, close=5, lo=1, hi=99, gamma=1.0)
    c.anchor = (c.w / 2, c.h - 1); return c


# ------------------------------------------------------------------ own drawing
@functools.lru_cache(None)
def cover_cut(rx, ry, year=None, k=0):
    """a manhole cover cast in iron, seen at a slant: rim, radial ribs, a ring of studs, the year cast across it"""
    s = SS; w, h = int(2 * rx * s + 4 * s), int(2 * ry * s + 4 * s)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h / 2; r = np.hypot((xx - cx) / (rx * s), (yy - cy) / (ry * s))
    disk = (r <= 1).astype(np.float32)
    ink = disk * .55
    ink[(r > .86) & (r <= 1)] = 1.0
    ang = np.arctan2((yy - cy) / (ry * s), (xx - cx) / (rx * s))
    rib = (np.abs(np.sin(ang * 6 + k)) < .16) & (r < .8) & (r > .25)
    ink[rib] = .95
    ink[(r < .25)] = .85
    hat = _hatch(ink.shape, .5, 0, 2.2 * s) * disk; ink = np.maximum(ink * .7, hat * .9) * disk
    ink[(r > .86) & (r <= 1)] = 1.0; ink[rib] = .98
    if year is not None and rx >= 40:
        from card import font
        im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
        d.text((cx, cy), str(year), font=font('serif_b', int(ry * s * .9)), fill=255, anchor='mm')
        tm = _arr(im) > .5
        ink[tm] = .05
    c = F.Cut(ink, disk).scaled(1 / s); c.anchor = (c.w / 2, c.h / 2); return c


@functools.lru_cache(None)
def gallows(top=150, foot=None, x=515, arm_x=445):
    """the Super Hoser's gallows: a timber post, an arm, a brace, and the hose up and along it (ink, alpha, full frame)"""
    foot = foot or S.GROUND_Y - 30
    I, A = layer()
    stroke(I, A, [(x, foot), (x, top)], 7)
    stroke(I, A, [(x + 4, top + 2), (arm_x - 6, top + 2)], 6)
    stroke(I, A, [(x, top + 38), (x - 34, top + 3)], 3.5)
    post = E.polyline([(x, foot), (x, top)], 5); I[post > .5] = np.maximum(.35, _hatch((H, W), .6, 90, 2.0)[post > .5])
    hx, hy = S.HOSER
    hose = [(x + 9, foot - 8), (x + 9, top + 14), (x + 6, top - 4), (arm_x + 2, top - 4), (hx + 2, top + 4), (hx, hy - 10)]
    stroke(I, A, hose, 3.2)
    stroke(I, A, [(x - 12, top + 70), (x + 12, top + 70)], 3)       # the platform the let-in stand on
    return I, A


@functools.lru_cache(None)
def nozzle(h=30):
    """the brass nozzle on the hose, pointing down and to the left"""
    s = SS; w = h * .7
    im = Image.new('L', (int(w * s), int(h * s)), 0); d = ImageDraw.Draw(im)
    W_, H_ = w * s, h * s
    d.polygon([(W_ * .55, 0), (W_ * .85, 0), (W_ * .55, H_ * .95), (W_ * .35, H_ * .95)], 255)
    d.rectangle([W_ * .45, H_ * .15, W_ * .95, H_ * .26], 255)
    m = _arr(im); ink = np.maximum(_hatch(m.shape, .55, 15, 2.2 * s) * m, (m - ndimage.binary_erosion(m > .5, iterations=s)) * 1.0)
    c = F.Cut(ink, m).scaled(1 / s); c.anchor = (c.w * .7, 0)
    return F.rotate(c, -28, (c.w * .7, 0))


@functools.lru_cache(None)
def die(w=S.DIE_W, h=S.DIE_H, number='No.'):
    """the numbering head: a block with a row of number wheels on its face"""
    s = SS; im = Image.new('L', (int(w * s), int(h * s)), 0); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w * s - 1, h * s - 1], 255)
    m = _arr(im)
    ink = np.maximum(_hatch(m.shape, .7, 90, 2.0 * s), _hatch(m.shape, .4, 0, 2.6 * s)) * m
    lab = Image.new('L', im.size, 0); dl = ImageDraw.Draw(lab)
    for k in range(5):
        x0 = (4 + k * (w - 8) / 5) * s
        dl.rectangle([x0, h * s * .45, x0 + (w - 8) / 5 * s - 2 * s, h * s * .9], 255)
    lm = _arr(lab) > .5; ink[lm] = .12
    from card import font
    dt = ImageDraw.Draw(lab)
    digits = ' '.join(number) if (number and number.isdigit()) else '8 0 1 3 7'
    t = Image.new('L', im.size, 0); ImageDraw.Draw(t).text((w * s / 2, h * s * .67), digits, font=font('mono', int(h * s * .36)), fill=255, anchor='mm')
    ink[_arr(t) > .5] = 1.0
    ink = np.maximum(ink, (m - ndimage.binary_erosion(m > .5, iterations=s)))
    c = F.Cut(ink, m).scaled(1 / s); c.anchor = (c.w / 2, c.h - 1); return c


@functools.lru_cache(None)
def gate_leaf(w, h):
    s = SS; m = np.ones((int(h * s), int(w * s)), np.float32)
    ink = np.maximum(_hatch(m.shape, .55, 90, 2.4 * s), _hatch(m.shape, .2, 0, 6 * s))
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
    for yr in (.2, .5, .8):
        ink[np.abs(yy - yr * m.shape[0]) < .8 * s] = 1
    ink[(xx < s) | (xx > m.shape[1] - s - 1) | (yy < s) | (yy > m.shape[0] - s - 1)] = 1
    return F.Cut(ink, m).scaled(1 / s)


@functools.lru_cache(None)
def terminus():
    """the Idea Transmission Terminus: (ink, alpha, rust) full frame. A column of five of Lavater's shades, each in an
    iron porthole, on a gear wheel; a speaking horn on top, insulators on a cross-arm"""
    I, A = layer(); R = np.zeros((H, W), np.float32)
    x = S.TERMINUS_X; top, base = S.TERMINUS_TOP, S.TERMINUS_BASE
    yy, xx = E.YY, E.XX
    # the column: a riveted iron shaft
    col = (np.abs(xx - x) <= 10) & (yy >= top + 16) & (yy <= base - 8)
    I[col] = np.maximum(I[col], np.maximum(E.hatch(np.full((H, W), .55, np.float32), 90, 2.4)[col], .25)); A[col] = 1
    # the gear at the foot
    r = np.hypot(xx - x, yy - (base - 4)); th = np.arctan2(yy - (base - 4), xx - x)
    gear = (r < 13 + 2.2 * (np.cos(th * 10) > 0)) & (yy <= base)
    I[gear] = np.maximum(I[gear], .85); A[gear] = 1; I[r < 4] = .1
    # four portholes, a shade looking out of each (alternating facing), printed in rust on the light behind the glass
    shades = [3, 6, 9, 11]
    for k in range(4):
        cy = top + 28 + k * 19.0; d_ = np.hypot(xx - x, yy - cy)
        ring = np.abs(d_ - 9.0) < 1.3; I[ring] = 1; A[ring] = 1
        inner = d_ < 7.8; I[inner] = .04; A[inner] = 1
        hm = K.shade_mask(shades[k]); hh = 12.0; hw = hm.shape[1] * hh / hm.shape[0]
        hd = np.clip(np.asarray(Image.fromarray(hm.astype(np.float32)).resize((max(2, int(hw)), int(hh)), Image.LANCZOS)), 0, 1)
        if k % 2: hd = hd[:, ::-1]
        x0, y0 = int(round(x - hd.shape[1] / 2 + (1 if k % 2 else -1))), int(round(cy - hh / 2 + 1))
        sl = (slice(y0, y0 + hd.shape[0]), slice(x0, x0 + hd.shape[1]))
        I[sl] = np.maximum(I[sl], hd * (inner[sl])); R[sl] = np.maximum(R[sl], hd * inner[sl])
    # the speaking horn and the insulators
    s = SS; im = Image.new('L', (W * s // 4, 40 * s), 0); d = ImageDraw.Draw(im)
    ox = x * s - W * s // 8 + 0
    hx = (x - (x - W // 8)) * s
    d.polygon([(hx - 3 * s, 20 * s), (hx + 3 * s, 20 * s), (hx + 13 * s, 2 * s), (hx - 13 * s, 2 * s)], 255)
    d.line([(hx - 18 * s, 22 * s), (hx + 18 * s, 22 * s)], 255, 2 * s)
    for dx in (-17, -9, 9, 17): d.ellipse([(hx + dx * s - 2 * s), 16 * s, (hx + dx * s + 2 * s), 21 * s], 255)
    m = np.asarray(im.resize((W // 4, 40), Image.LANCZOS), np.float32) / 255
    sl = (slice(top - 4, top + 36), slice(x - W // 8, x - W // 8 + W // 4))
    I[sl] = np.maximum(I[sl], m); A[sl] = np.maximum(A[sl], m)
    mouth = (np.abs(yy - (top - 1)) < 1.2) & (np.abs(xx - x) < 12); I[mouth] = 1; A[mouth] = 1
    return I, A, R


@functools.lru_cache(None)
def arcade():
    """the Superstructure's ground floor: an iron arcade of riveted columns and beams, open so what is inside shows;
    the gate's frame on its left side. (ink, alpha) full frame"""
    I, A = layer()
    x0, y0, x1, y1 = S.SUPER[0] + 8, 290, S.SUPER[2] - 10, S.GROUND_Y - 11
    for bx in (x0, S.GATE_X - S.GATE_HALF - 4, S.GATE_X + S.GATE_HALF + 4, 742, 800, x1):
        stroke(I, A, [(bx, y0), (bx, y1)], 5)
        I[(np.abs(E.XX - bx) < 2) & (E.YY > y0) & (E.YY < y1) & ((E.YY.astype(int) % 7) == 0)] = .2
    stroke(I, A, [(x0 - 6, y0), (x1 + 6, y0)], 7)
    stroke(I, A, [(x0 - 6, y0 - 9), (x1 + 6, y0 - 9)], 3)
    for k in range(int((x1 - x0) / 14)):
        xx = x0 + 7 + k * 14; stroke(I, A, [(xx, y0 - 8), (xx + 7, y0 - 1)], 1.4); stroke(I, A, [(xx + 7, y0 - 8), (xx + 14, y0 - 1)], 1.4)
    stroke(I, A, [(x0 - 10, y1), (x1 + 10, y1)], 4)
    # the floor of the arcade, lightly ruled, so a figure inside reads against it
    fl = (E.YY > y1 - 5) & (E.YY < y1 + 2) & (E.XX > x0) & (E.XX < x1); I[fl] = np.maximum(I[fl], .5); A[fl] = 1
    # the back wall: open ruled grey, lighter than the iron
    back = (E.YY > y0 + 3) & (E.YY < y1 - 2) & (E.XX > x0 + 3) & (E.XX < x1 - 3)
    rule = np.maximum(E.ruled(np.full((H, W), .8, np.float32), 3.2), E.hatch(np.full((H, W), .25, np.float32), 60, 5.0))
    I[back] = np.maximum(I[back], rule[back] * .75); A[back] = np.maximum(A[back], .95)
    return I, A


@functools.lru_cache(None)
def pulpit():
    """the pulpit under the press: a panelled tub on a column, a stair, a ledge (the bed) and a sounding board.
    (ink, alpha) full frame, around PRESS_X"""
    I, A = layer(); x = S.PRESS_X
    by = S.BED_Y
    tub = [(x - 38, by + 2), (x + 40, by + 2), (x + 32, by + 44), (x - 30, by + 44)]
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); d.polygon(tub, 255); m = _arr(im)
    I[:] = np.maximum(I, np.maximum(_hatch((H, W), .45, 90, 2.6) * m, .18 * m)); A[:] = np.maximum(A, m)
    for k in range(5):
        px_ = x - 28 + k * 14
        stroke(I, A, [(px_, by + 8), (px_ + 9, by + 8), (px_ + 8, by + 36), (px_ + 1, by + 36), (px_, by + 8)], 1.2)
    stroke(I, A, [(x - 44, by), (x + 46, by)], 4)                        # the ledge = the bed
    stroke(I, A, [(x, by + 44), (x, S.GROUND_Y - 11)], 9)               # the column
    stroke(I, A, [(x - 14, S.GROUND_Y - 12), (x + 14, S.GROUND_Y - 12)], 4)
    for k in range(6):                                                    # the stair, up the right side
        sx, sy = x + 34 + k * 5, by + 44 + k * 7
        stroke(I, A, [(sx, sy), (sx + 9, sy)], 2.2)
    stroke(I, A, [(x + 34, by + 40), (x + 62, by + 84)], 1.6)
    # the sounding board over the press, a hexagonal hat
    o = -26                                                               # round 2: raised with the press (the stroke is longer)
    sb = [(x - 58, 70 + o), (x + 58, 70 + o), (x + 46, 58 + o), (x, 46 + o), (x - 46, 58 + o)]
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(sb, 255); m = _arr(im)
    I[:] = np.maximum(I, np.maximum(_hatch((H, W), .6, 30, 2.4) * m, .2 * m)); A[:] = np.maximum(A, m)
    stroke(I, A, [(x - 60, 71 + o), (x + 60, 71 + o)], 3)
    stroke(I, A, [(x, 46 + o), (x, 34 + o)], 2); stroke(I, A, [(x - 5, 36 + o), (x + 5, 36 + o)], 2)
    return I, A


@functools.lru_cache(None)
def superstructure(stage=5):
    """the Superstructure as it stands in year 1997 + stage (stage 5 = 2002, finished): (ink, alpha, rust) full frame,
    without its moving parts (die, gate leaves, alarm, the idea), which are drawn per frame. Built in the order it
    goes up: the arcade (1997), the drums (1998), the engine (1999), the booms (2000-2001), the press-pulpit (2001),
    the last booms and the jib (2002). The Terminus is drawn by terminus()."""
    I, A = layer(); R = np.zeros((H, W), np.float32)
    aI, aA = arcade(); I[:] = np.maximum(I, aI); A[:] = np.maximum(A, aA); R[:] = np.maximum(R, aA * .35)
    booms = (('frame', 600, 290, 200, 14), ('mast', 640, 292, 230, 9), ('strut', 830, 292, 215, -18),
             ('mast', 790, 292, 205, -14), ('frame', 700, 292, 150, -3))
    # round 2 (repair 4): the booms go up first (two in 1998, four in 1999, all five by 2000, when the Vulture counts
    # them), then the press-pulpit (2001), then the jib and the Terminus (2002)
    nb = {0: 0, 1: 2, 2: 4, 3: 5, 4: 5, 5: 5}[stage]
    for kind, x, y, L, ang in booms[:nb]:
        c = F.rotate(boom(kind, L), ang); a = put(I, A, c, x, y); R[:] = np.maximum(R, a * .3)
    if stage >= 5:
        c = F.rotate(boom('jib', 300), 79); a = put(I, A, c, 700, 118); R[:] = np.maximum(R, a * .4)
    if stage >= 2:
        a = put(I, A, traction(110), 812, 288); R[:] = np.maximum(R, a * 1.0)       # the boiler and flywheel: rusted
    if stage >= 1:
        a = put(I, A, drums(74), 578, 288); R[:] = np.maximum(R, a * 1.0)
        a = put(I, A, drums(46), 642, 290); R[:] = np.maximum(R, a * .9)
    if stage >= 4:
        pI, pA = pulpit(); I[:] = I * (1 - pA) + pI * pA; A[:] = np.maximum(A, pA)
        put(I, A, columbian(116), S.PRESS_X + 22, 88)
        stroke(I, A, [(S.PRESS_X - 1, 128), (S.PRESS_X - 1, S.PRESS_UP - S.DIE_H)], 3)
    return I, A, R
