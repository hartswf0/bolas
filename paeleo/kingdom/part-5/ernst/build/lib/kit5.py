"""Kingdom V · Ernst. The hybrid nouns of Part V, built to the forms of Ashton's sculptures (kingdom/REFERENCE.md: the
stoves IMG_4535/4536, DSC_7076/7078; the eelMobile DSC_7071), each cut from a found plate and joined with the swarm's
own drawing where no plate exists. All builders return frag.Cut objects at the size asked (frame pixels), cached.

  stove(i, h)        = an engraved cast-iron stove from Perry & Co.'s 1868 catalogue, cut along its contour, with an
                       engraved Lavater head (1789) set into its firebox door: Ashton's faces looking out of iron.
                       Returns the Cut plus the door's place and shape, where the fire burns.
  fire(...)          = the flame in a door: Doré's flames from The Fiery Furnace (plate 50), cut by a flame shape
                       whose area is the fire's strength (the Kingdom V meter's rule), printed in the fire ink.
  pump(depth)        = Ganot's condensing beam engine (Fig. 226), its walking beam cut from the plate and rocked on its
                       own pivot, a drawn nodding head at the beam's end over the well. Returns the head's box.
  preventer(gap)     = the Blowout Preventer: Ganot's hydraulic press (Fig. 85) on a drawn well-head spool, crowned by
                       a drawn reliquary (a gabled, arcaded chasse); two drawn ram blocks close across the line.
  driver()           = the driver of car 7: Ganot's workman at the press lever, cut along his contour; the lever's
                       stub in his hands is his stick.
  eelmobile()        = Yarrell's Conger as a bus: windows cut through its flank, a blue band, drawn wheels, a roof rack.
  projector()        = the Bateman 5000: Ganot's projecting microscope (Fig. 313) cut from its dark room, on a gantry.
"""
import math, functools, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import frag as F

SS = 3


def _arr(im): return np.asarray(im, np.float32) / 255


def _resize(a, w, h, rs=Image.LANCZOS):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize((max(1, int(round(w))), max(1, int(round(h)))), rs), np.float32)


def _hatch(shape, tone, angle, spacing, ox=0.0, oy=0.0):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    a = math.radians(angle); u = (xx + ox) * math.cos(a) + (yy + oy) * math.sin(a)
    ph = u % spacing; d = np.minimum(ph, spacing - ph)
    return np.clip(np.clip(tone, 0, 1) * spacing * .9 / 2 + .5 - d, 0, 1).astype(np.float32)


def plate_ink(key, lo=1, hi=99, gamma=1.0):
    a = np.asarray(F.plate(key), np.float32) / 255
    return 1 - F.levels(a, lo, hi, gamma)


# ------------------------------------------------------------------ the stoves
# per catalogue stove: the firebox door as (cx, cy, w, h) in fractions of the cut's box; 'arch' doors are round-topped
STOVES = {
    'aurora':     dict(door=(.50, .41, .22, .17), shape='arch', sig=.965),
    'russian':    dict(door=(.47, .335, .26, .12), shape='arch', sig=.965),
    'globe':      dict(door=(.37, .30, .22, .16), shape='round', sig=.955),
    'doubletop':  dict(door=(.50, .715, .40, .085), shape='arch', sig=.965),
    'baseburner': dict(door=(.50, .62, .44, .10), shape='arch', sig=.955),
    'superb':     dict(door=(.50, .80, .26, .14), shape='round', sig=.96),
    'parlorcook': dict(door=(.53, .30, .34, .17), shape='rect', sig=.955),
}
ROW_TYPES = ['russian', 'globe', 'doubletop', 'superb', 'baseburner', 'aurora', 'aurora', 'doubletop', 'russian', 'globe',
             'parlorcook', 'baseburner']
ROW_FACES = [1, 2, 5, 4, 6, 9, 3, 7, 10, 8, 11, 12]          # face_03 (the gaunt head, Lavater vol. 2 plate V) is the seventh's


@functools.lru_cache(None)
def stove_mask(kind):
    """the stove cut from its catalogue page along its contour (largest piece of ink, filled); anything under
    STOVES[kind]['sig'] of the height (the floor line and the engravers' names under the feet) is cut away"""
    a = np.asarray(F.plate('stove_' + kind), np.float32) / 255
    A = F.silhouette(F.levels(a, 1, 99.5), .72, 4)
    ys, xs = np.nonzero(A); y0, y1 = ys.min(), ys.max()
    A[int(y0 + STOVES[kind]['sig'] * (y1 - y0)) + 1:] = 0
    lab, n = ndimage.label(A)
    if n > 1:
        sz = ndimage.sum(A, lab, range(1, n + 1)); A = lab == (1 + int(np.argmax(sz)))
    ys, xs = np.nonzero(A)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], A[ys.min():ys.max() + 1, xs.min():xs.max() + 1].astype(np.float32)


@functools.lru_cache(None)
def face_ink(k):
    a = np.asarray(F.plate(f'face_{k:02d}'), np.float32) / 255
    return 1 - F.levels(a, 2, 99, 1.15)


def door_mask(w, h, shape):
    im = Image.new('L', (int(w * SS), int(h * SS)), 0); d = ImageDraw.Draw(im); W_, H_ = im.size
    if shape == 'arch':
        e = min(W_ - 1, int(H_ * 1.2))                      # a low wide door gets a flatter arch
        d.rectangle([0, e / 2, W_ - 1, H_ - 1], 255); d.ellipse([0, 0, W_ - 1, e], 255)
    elif shape == 'round': d.ellipse([0, 0, W_ - 1, H_ - 1], 255)
    else: d.rectangle([0, 0, W_ - 1, H_ - 1], 255)
    return np.clip(_resize(_arr(im), w, h), 0, 1)


@functools.lru_cache(None)
def stove(i, h):
    """stove i of the row at height h px. Returns (Cut, door) where door = dict(x0, y0, w, h, mask, face) in the cut's
    pixels: mask the door's opening, face the Lavater head's ink inside it (already printed into the cut)."""
    kind = ROW_TYPES[i]; a, A = stove_mask(kind)
    w = A.shape[1] * h / A.shape[0]
    ink = np.clip(_resize(1 - F.levels(a, 1, 99, 1.05), w, h), 0, 1); al = np.clip(_resize(A, w, h), 0, 1)
    cx, cy, dw, dh = STOVES[kind]['door']
    dw_, dh_ = max(4, dw * w), max(5, dh * h); dx0, dy0 = cx * w - dw_ / 2, cy * h - dh_ / 2
    m = door_mask(dw_, dh_, STOVES[kind]['shape'])
    fi = face_ink(ROW_FACES[i]); fh, fw = fi.shape
    s = max(dw_ / fw, dh_ / fh) * 1.05                     # the head fills the door, cropped by its rim
    f = np.clip(_resize(fi, fw * s, fh * s), 0, 1)
    oy, ox = int((f.shape[0] - dh_) * .30), int((f.shape[1] - dw_) / 2)
    f = f[oy:oy + m.shape[0], ox:ox + m.shape[1]]
    f = np.pad(f, ((0, m.shape[0] - f.shape[0]), (0, m.shape[1] - f.shape[1])))
    X0, Y0 = int(round(dx0)), int(round(dy0)); hh, ww = m.shape
    reg = ink[Y0:Y0 + hh, X0:X0 + ww]; mm = m[:reg.shape[0], :reg.shape[1]]
    # the door: a dark iron rim, the head printed inside it (the stove's own window is cut away)
    rim = np.clip(ndimage.binary_dilation(mm > .5, iterations=max(1, int(h / 110))) & ~(mm > .5), 0, 1).astype(np.float32)
    reg[:] = reg * (1 - mm) + f[:reg.shape[0], :reg.shape[1]] * mm
    reg[:] = np.maximum(reg, rim[:reg.shape[0], :reg.shape[1]] * .9)
    c = F.Cut(ink, al, (w / 2, h))
    return c, dict(x0=X0, y0=Y0, w=ww, h=hh, mask=mm.copy(), face=f[:mm.shape[0], :mm.shape[1]].copy())


@functools.lru_cache(None)
def flames_tex():
    """Doré's flames: the bright tongues at the foot of The Fiery Furnace, as a flame texture (1 = flame)"""
    a = np.asarray(F.plate('dore_furnace'), np.float32) / 255
    H_, W_ = a.shape
    crop = a[int(H_ * .66):int(H_ * .93), int(W_ * .28):int(W_ * .86)]
    v = F.levels(crop, 3, 99.5, 1.0)
    return v.astype(np.float32)


def fire(w, h, strength, t, seed=0, lean=0.0):
    """a fire in a door of w x h px, at strength 0..1: a flame shape (tongues rising from the grate) whose AREA is
    proportional to the strength, filled with Doré's flames. Returns (alpha, tex) arrays of shape (H_, w): the flame may
    rise above the door by up to 1.2 h when flared, so H_ = 2.2 h; the door's bottom is the array's bottom."""
    H_ = int(math.ceil(h * 2.2)); W_ = int(w)
    if strength <= 0 or W_ < 2: return np.zeros((H_, W_), np.float32), np.zeros((H_, W_), np.float32)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    u = (xx + .5) / W_; up = (H_ - yy) / h                     # height above the door's bottom, in door heights
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 6.3, 4)
    tongue = (.55 + .45 * np.abs(np.sin(math.pi * (u * 2.5 + .15 * math.sin(t * 7 + ph[0])))))
    wob = .06 * np.sin(t * 11 + ph[1] + u * 9) + .04 * np.sin(t * 17 + ph[2] + u * 23)
    top = 2.0 * strength * (tongue + wob)                      # mean height ~ 1.6 h at full strength, ~0.8 h at half
    edge = np.clip(1 - np.abs(u - .5) * 2, 0, 1) ** .5
    al = np.clip((top * (.35 + .65 * edge) - up) * h / 2.0, 0, 1)
    tex = flames_tex(); th, tw = tex.shape
    sy = th / max(1, H_ * 1.3); off = (t * 60 + seed * 37) % max(1, th * .3)
    ty = np.clip(((yy * sy) + off).astype(int), 0, th - 1)
    tx = ((u * (tw - 1) * .6 + seed * 53) % tw).astype(int)
    tv = tex[ty, tx]
    return al.astype(np.float32), tv.astype(np.float32)


# ------------------------------------------------------------------ the pump: a beam engine that nods
BEAM_POLY = [(118, 150), (530, 38), (878, 8), (888, 62), (530, 148), (118, 212)]
BEAM_PIVOT = (530, 92)
BEAM_TIP = (126, 182)


@functools.lru_cache(None)
def engine_parts(h):
    """(engine without its beam, the beam, scale): Ganot's Fig. 226 cut from its page; the walking beam cut out along
    BEAM_POLY so it can rock on its pivot; where it was, the plate's paper"""
    a = np.asarray(F.plate('beam_engine'), np.float32) / 255
    Hp, Wp = a.shape; s = h / Hp
    A = F.silhouette(F.levels(a, 1, 99.5), .62, 5).astype(np.float32)
    A[:, :18] = 0; A[-30:] = 0
    pm = Image.new('L', (Wp, Hp), 0); ImageDraw.Draw(pm).polygon(BEAM_POLY, 255); B = _arr(pm)
    ink = 1 - F.levels(a, 1, 99, 1.1)
    eng = F.Cut(_resize(ink * (1 - B), Wp * s, h), np.clip(_resize(A * (1 - B), Wp * s, h), 0, 1), (0, h))
    beam = F.Cut(_resize(ink * B, Wp * s, h), np.clip(_resize(B, Wp * s, h), 0, 1), (BEAM_PIVOT[0] * s, BEAM_PIVOT[1] * s))
    return eng, beam, s


@functools.lru_cache(None)
def horse_head(hh):
    """the nodding head (own drawing): a curved iron head, hatched, hung at the beam's end"""
    w = hh * .62; im = Image.new('L', (int(w * SS), int(hh * SS)), 0); d = ImageDraw.Draw(im); W_, H_ = im.size
    d.pieslice([-W_ * .55, 0, W_ * .95, H_ - 1], -90, 90, 255)
    d.rectangle([W_ * .1, H_ * .05, W_ * .32, H_ * .95], 255)
    M = _arr(im); M = np.clip(_resize(M, w, hh), 0, 1)
    ink = np.maximum(_hatch(M.shape, .55, 0, 2.2) * M, (M - ndimage.binary_erosion(M > .5, iterations=1)).clip(0, 1))
    return F.Cut(ink, M, (w * .22, hh * .08))


# ------------------------------------------------------------------ the Blowout Preventer
@functools.lru_cache(None)
def press(h):
    a = np.asarray(F.plate('press'), np.float32) / 255
    A = F.silhouette(F.levels(a, 1, 99.5), .6, 5).astype(np.float32)
    A[:, :int(a.shape[1] * .03)] = 0
    lab, n = ndimage.label(A > .5)
    if n > 1:
        sz = ndimage.sum(A, lab, range(1, n + 1)); A = (lab == (1 + int(np.argmax(sz)))).astype(np.float32)
    ys, xs = np.nonzero(A); a, A = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], A[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    w = a.shape[1] * h / a.shape[0]
    return F.Cut(np.clip(_resize(1 - F.levels(a, 1, 99, 1.05), w, h), 0, 1), np.clip(_resize(A, w, h), 0, 1), (w / 2, h))


@functools.lru_cache(None)
def reliquary(w):
    """the reliquary crown (own drawing in the engraved manner): a gabled chasse on four feet, an arcade of five
    round arches along its side, a ridge cresting with finials, hatched as gilt metal gone dark"""
    hh = w * .62; im = Image.new('L', (int(w * SS), int(hh * SS)), 0); d = ImageDraw.Draw(im); W_, H_ = im.size
    roof = H_ * .42; body = H_ * .88
    d.polygon([(W_ * .04, roof), (W_ * .5, H_ * .10), (W_ * .96, roof)], 255)
    d.rectangle([W_ * .06, roof, W_ * .94, body], 255)
    for fx in (.08, .9): d.rectangle([W_ * fx, body, W_ * (fx + .04), H_ - 1], 255)
    M = _arr(im)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    ink = _hatch(M.shape, .45, 90, 2.4 * SS) * M
    arc = Image.new('L', (W_, H_), 0); da = ImageDraw.Draw(arc)
    for k in range(5):
        x0 = W_ * (.10 + .165 * k); x1 = x0 + W_ * .13
        da.rectangle([x0, roof + (body - roof) * .38, x1, body - 4 * SS], 255); da.ellipse([x0, roof + (body - roof) * .2, x1, roof + (body - roof) * .2 + (x1 - x0)], 255)
    Arc = _arr(arc) > .5
    ink[Arc] = .95
    crest = Image.new('L', (W_, H_), 0); dc = ImageDraw.Draw(crest)
    for k in range(9):
        x = W_ * (.18 + .08 * k); y = H_ * .10 + abs(x - W_ * .5) / (W_ * .46) * (roof - H_ * .10)
        dc.ellipse([x - 3 * SS, y - 9 * SS, x + 3 * SS, y - 3 * SS], 255); dc.line([(x, y - 3 * SS), (x, y)], 255, 2 * SS)
    Cr = _arr(crest); ink = np.maximum(ink, Cr); M = np.maximum(M, Cr)
    rf = Image.new('L', (W_, H_), 0); ImageDraw.Draw(rf).line([(W_ * .04, roof), (W_ * .5, H_ * .10), (W_ * .96, roof)], 255, 3 * SS)
    ink = np.maximum(ink, _arr(rf)); ink = np.maximum(ink, (M - ndimage.binary_erosion(M > .5, iterations=SS)).clip(0, 1))
    c = F.Cut(ink, M, (W_ / 2, H_)).scaled(1 / SS)
    return c


@functools.lru_cache(None)
def wellhead(w):
    """the well-head spool (own drawing): a flanged cross of pipe with bolts and a hand-wheel"""
    hh = w * .55; im = Image.new('L', (int(w * SS), int(hh * SS)), 0); d = ImageDraw.Draw(im); W_, H_ = im.size
    d.rectangle([W_ * .30, 0, W_ * .70, H_ - 1], 255)
    for y in (.02, .45, .88): d.rectangle([W_ * .2, H_ * y, W_ * .8, H_ * (y + .1)], 255)
    M = _arr(im)
    ink = np.maximum(_hatch(M.shape, .6, 0, 2.2 * SS) * M, (M - ndimage.binary_erosion(M > .5, iterations=SS)).clip(0, 1))
    wh = Image.new('L', (W_, H_), 0); dw = ImageDraw.Draw(wh); cx, cy, r = W_ * .86, H_ * .5, H_ * .26
    dw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=255, width=2 * SS)
    for k in range(6):
        q = math.pi * k / 3; dw.line([(cx, cy), (cx + r * math.cos(q), cy + r * math.sin(q))], 255, SS)
    Wh = _arr(wh); ink = np.maximum(ink, Wh); M = np.maximum(M, Wh)
    return F.Cut(ink, M, (W_ * .5, H_)).scaled(1 / SS)


@functools.lru_cache(None)
def ram(w, h, side):
    """a ram block (own drawing): a heavy hatched iron block with a rubber-faced front, side -1 left / +1 right"""
    M = np.ones((int(h), int(w)), np.float32)
    ink = np.maximum(_hatch(M.shape, .7, 45 * side, 2.3), .25)
    ink[:2] = 1; ink[-2:] = 1; ink[:, :2] = 1; ink[:, -2:] = 1
    fx = slice(int(w) - 4, int(w)) if side < 0 else slice(0, 4); ink[:, fx] = 1
    for y in (h * .3, h * .7):
        ink[int(y) - 1:int(y) + 1] = 1
    return F.Cut(ink, M, (0, 0))


# ------------------------------------------------------------------ the driver
WORKMAN_POLY = [(78, 40), (100, 30), (150, 33), (168, 60), (160, 100), (150, 125), (190, 140), (212, 180), (220, 200), (232, 205),
                (232, 222), (205, 228), (195, 250), (188, 300), (185, 400), (195, 470), (200, 560), (215, 610), (228, 640), (180, 650),
                (150, 632), (145, 560), (130, 470), (115, 470), (110, 560), (100, 620), (86, 652), (36, 650), (55, 620), (65, 560),
                (60, 470), (70, 380), (55, 300), (50, 250), (28, 240), (36, 180), (60, 140), (90, 125), (85, 100), (75, 70)]


@functools.lru_cache(None)
def driver(h, flip=False):
    c = F.cut('workman', poly=WORKMAN_POLY, height=h, mode='poly', lo=1, hi=99, gamma=1.05)
    c, _ = _crop(c); c.anchor = (c.w * .45, c.h)
    c.hands = (c.w * .78, c.h * .31)
    if flip:
        hx = c.w - c.hands[0]; c = c.flip(); c.hands = (hx, c.h * .31)
    return c


def _crop(c):
    ys, xs = np.nonzero(c.alpha > .01); x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    return F.Cut(c.ink[y0:y1, x0:x1].copy(), c.alpha[y0:y1, x0:x1].copy(), (c.anchor[0] - x0, c.anchor[1] - y0)), (x0, y0)


# ------------------------------------------------------------------ the eelMobile
@functools.lru_cache(None)
def conger_head(h):
    """the head of Yarrell's Conger (the front of the plate), cut along its contour, turned level and to the right"""
    a = np.asarray(F.plate('eel_conger'), np.float32) / 255
    a = a[:190, :390]
    A = F.silhouette(F.levels(a, 1, 99.5), .62, 3).astype(np.float32)
    A[:, 360:] = 0
    lab, n = ndimage.label(A > .5)
    if n > 1:
        sz = ndimage.sum(A, lab, range(1, n + 1)); A = (lab == (1 + int(np.argmax(sz)))).astype(np.float32)
    ink = 1 - F.levels(a, 2, 98, 1.25)
    c = F.Cut(ink[:, ::-1].copy(), A[:, ::-1].copy(), (a.shape[1], a.shape[0] / 2))
    c = F.rotate(c, -14, pivot=(a.shape[1] - 10, a.shape[0] * .55))
    c, _ = _crop(c)
    s = h / c.h
    return F.Cut(np.clip(_resize(c.ink, c.w * s, h), 0, 1), np.clip(_resize(c.alpha, c.w * s, h), 0, 1), (0, h * .5))


@functools.lru_cache(None)
def eelmobile(length=430):
    """Ashton's eelMobile (2007, a blue-and-white bus) as a hybrid: a short bus body of the builder's own drawing (an
    engraved, hatched coachwork with a rounded roof, a row of windows, a roof rack and two spoked wheels) whose nose is
    the head of Yarrell's Conger. c.band is where the blue ink goes (the band under the windows and the skirt), c.windows
    the window boxes, c.nose the eel's snout. Anchor: the middle of the ground line."""
    s = SS; L = length; Hb = L * .40; hh = Hb * .62
    head = conger_head(int(hh))
    Wc = int(L + head.w * .85 + 8); Hc = int(Hb + Hb * .30 + 16)
    W_, H_ = Wc * s, Hc * s; top = 12 * s; bot = top + Hb * s
    m = Image.new('L', (W_, H_), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle([4 * s, top, L * s, bot], radius=int(Hb * s * .22), fill=255)
    M = _arr(m)
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32)
    tone = .18 + .35 * np.clip((yy - top) / (bot - top), 0, 1) ** 2
    ink = _hatch(M.shape, tone, 0, 2.6 * s) * M
    band = ((yy > top + (bot - top) * .58) & (yy < top + (bot - top) * .74) | (yy > top + (bot - top) * .90)) & (M > .5)
    ink[band] = np.maximum(ink[band], _hatch(M.shape, .7, 0, 2.0 * s)[band])
    win = Image.new('L', (W_, H_), 0); dw = ImageDraw.Draw(win); wins = []
    nwin = 7; xa, xb = L * s * .08, L * s * .93
    for k in range(nwin):
        x0 = xa + (xb - xa) * k / nwin + 3 * s; x1 = xa + (xb - xa) * (k + 1) / nwin - 3 * s
        y0 = top + (bot - top) * .14; y1 = top + (bot - top) * .50
        dw.rounded_rectangle([x0, y0, x1, y1], radius=3 * s, fill=255); wins.append((int(x0 / s), int(y0 / s), int(x1 / s), int(y1 / s)))
    Wm = _arr(win) > .5
    ink[Wm] = .1
    edge = M - ndimage.binary_erosion(M > .5, iterations=s).astype(np.float32)
    wedge = ndimage.binary_dilation(Wm, iterations=s) & ~Wm
    ink = np.maximum(ink, edge); ink[wedge] = 1
    rack = Image.new('L', (W_, H_), 0); dr = ImageDraw.Draw(rack)
    dr.line([(L * s * .12, top - 8 * s), (L * s * .80, top - 8 * s)], 255, 2 * s)
    for x in np.linspace(L * s * .12, L * s * .80, 9): dr.line([(x, top - 8 * s), (x, top + 2 * s)], 255, int(1.5 * s))
    R = _arr(rack); ink = np.maximum(ink, R); M = np.maximum(M, R)
    wl = Image.new('L', (W_, H_), 0); dl = ImageDraw.Draw(wl); wi = Image.new('L', (W_, H_), 0); di = ImageDraw.Draw(wi)
    r = Hb * s * .22
    for xr in (L * s * .2, L * s * .78):
        yb = bot + r * .35
        dl.ellipse([xr - r, yb - r, xr + r, yb + r], fill=255)
        di.ellipse([xr - r * .62, yb - r * .62, xr + r * .62, yb + r * .62], fill=255)
        for q in range(8):
            a_ = math.pi * q / 4; dl.line([(xr, yb), (xr + r * .62 * math.cos(a_), yb + r * .62 * math.sin(a_))], 0, int(1.2 * s))
    Wl = _arr(wl); Wi = _arr(wi)
    ink = np.maximum(ink * (1 - Wl), Wl * (1 - .8 * Wi * (1 - _arr(wl.point(lambda v: 255 - v)) * 0)))
    hub = Wi > .5; ink[hub & (Wl < .5)] = 1
    M = np.maximum(M, Wl)
    c = F.Cut(ink, M, (W_ / 2, bot + r * 1.35)).scaled(1 / s)
    band = band.astype(np.float32)
    band = np.clip(_resize(band, c.w, c.h), 0, 1)
    # the eel's head as the nose of the bus
    I = c.ink.copy(); Al = c.alpha.copy()
    hx0 = int(L - head.w * .15); hy0 = int(12 + Hb * .55 - head.h * .5)
    hw = min(head.w, I.shape[1] - hx0); hh_ = min(head.h, I.shape[0] - hy0)
    ha = head.alpha[:hh_, :hw]
    I[hy0:hy0 + hh_, hx0:hx0 + hw] = I[hy0:hy0 + hh_, hx0:hx0 + hw] * (1 - ha) + head.ink[:hh_, :hw] * ha
    Al[hy0:hy0 + hh_, hx0:hx0 + hw] = np.maximum(Al[hy0:hy0 + hh_, hx0:hx0 + hw], ha)
    band[hy0:hy0 + hh_, hx0:hx0 + hw] *= (1 - ha)
    out = F.Cut(I, Al, c.anchor); out.band = band * (Al > .5); out.windows = wins
    out.nose = (hx0 + hw - 2, hy0 + hh_ * .5)
    return out


# ------------------------------------------------------------------ the Bateman 5000
PROJ_POLY = [(40, 40), (200, 30), (250, 110), (390, 180), (420, 250), (390, 300), (250, 330), (240, 470), (380, 600), (390, 660),
             (330, 690), (330, 860), (300, 880), (290, 700), (110, 700), (100, 870), (70, 880), (70, 690), (30, 660), (40, 600),
             (160, 470), (150, 360), (40, 330)]
SCREEN_OVAL = (820, 108, 952, 440)


@functools.lru_cache(None)
def projector(h):
    c = F.cut('projector', poly=PROJ_POLY, height=h, mode='poly', lo=1, hi=99.5, gamma=.85)
    c, _ = _crop(c); c.anchor = (c.w * .5, c.h)
    s = h / (880 - 30); c.lens = ((420 - 40) * s, (250 - 30) * s)
    return c


@functools.lru_cache(None)
def screen_oval(w):
    """the projection oval cut from the plate (its wriggling animalcules: eels), as found"""
    x0, y0, x1, y1 = SCREEN_OVAL
    c = F.cut('projector', box=(x0, y0, x1, y1), width=w, mode='rect', lo=1, hi=99.5)
    hh, ww = c.ink.shape; yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    m = (((xx - ww / 2) / (ww / 2)) ** 2 + ((yy - hh / 2) / (hh / 2)) ** 2 <= 1).astype(np.float32)
    return F.Cut(c.ink, m, (ww / 2, hh / 2))
