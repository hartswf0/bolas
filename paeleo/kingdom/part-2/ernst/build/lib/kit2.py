"""Kingdom II · Ernst. The hybrid nouns of Part II, built to the forms of Ashton's sculptures (../../../../REFERENCE.md)
from found plates (sources/plates, listed in sources.json) and, where no plate exists, the swarm's own drawing in the
engraved language. Everything returns frag.Cut objects (ink 1 = black, alpha 0..1, anchor) at frame pixels.

  eelman_line(scale, eye, ..)   the Eelman of Part II: the series' Eelman (pilot: Lavater's shade 2 on Yarrell's
                                 Conger, a pointed hat, an eye cut through, a barbed tail), here built ON THE DRAWN LINE
                                 of the held scene's score: the line is its back, from the brim of the hat over the hat's
                                 point, down the nape and along the body to the barbed tail. The hat is the line's first
                                 two corners; the body is the Conger's own engraving drawn along the rest of it.
  hand()                         the hand at the bench: the gripping hand of the Buffalo Forge Co. catalogue (1908),
                                 cut along cuff, wrist and fist; it is Ashton's only presence and is never a likeness
  soapstone(), torch()           the soapstone stick (own drawing) and the cutting torch (Satterlee catalogue, 1920)
  forge(h)                       the Buffalo No. 670 C forge (1908), its cast name painted out
  wall_face(w, h)                Boundary's face: rubble ashlar (Fig. 328 of Rivington's Notes, 1876), mirrored and
                                 feather-joined into a long wall
  tpole(h)                       the telephone pole with four cross-arms (Fig. 296, Miller 1899)
  throne(h)                      the Bishop's Chair (Baxter C. Swan's catalogue, 1887): Kingdom Come's throne
  iron_face(h)                   a face looking out of iron: Lavater's plate IX, full face, cast
  metal_man(h, k)                Adam and the Metal Men (Part I): flat riveted iron figures (own drawing)
"""
import math, functools, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
import frag as F
import kit as K

W, H = 960, 540
FPS = 24


def _arr(im): return np.asarray(im, np.float32) / 255


def _resize(a, w, h, m=Image.LANCZOS):
    return np.asarray(Image.fromarray(a.astype(np.float32)).resize((max(1, int(round(w))), max(1, int(round(h)))), m), np.float32)


def _hatch(shape, tone, angle, spacing):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float32)
    a = math.radians(angle); u = xx * math.cos(a) + yy * math.sin(a)
    ph = u % spacing; d = np.minimum(ph, spacing - ph)
    return np.clip(np.clip(tone, 0, 1) * spacing * .9 / 2 + .5 - d, 0, 1).astype(np.float32)


def _edge(M, s):
    return np.clip(M - ndimage.binary_erosion(M > .5, iterations=max(1, int(s))).astype(np.float32), 0, 1)


# ------------------------------------------------------------------ the drawn path (score) in frame pixels
def path_px():
    import stage2 as S2
    return [(x * W, y * H) for x, y in S2.PATH]


def catmull(pts, n=24):
    P = np.asarray(pts, np.float64); P = np.vstack([P[0] * 2 - P[1], P, P[-1] * 2 - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(P[-2]); return np.asarray(out)


@functools.lru_cache(None)
def conger_strip():
    """the Conger's engraving as a straight strip (rows: back to belly, columns: neck to tail): in each column of the
    plate, the first run of the fish from the top (the upper body, before the tail curls under it)"""
    a = np.asarray(F.plate('eel_conger'), np.float32) / 255
    A = F.silhouette(F.levels(a, 1, 99.5), .62, 3)
    ink = 1 - F.levels(a, 2, 98, 1.0)
    cols = range(170, 900); rows = 64; out = np.zeros((rows, len(cols)), np.float32)
    for j, x in enumerate(cols):
        ys = np.nonzero(A[:, x])[0]
        if len(ys) == 0: continue
        y0 = ys[0]; y1 = y0
        while y1 + 1 < A.shape[0] and A[y1 + 1, x]: y1 += 1
        out[:, j] = np.interp(np.linspace(y0 + 1, y1 - 1, rows), np.arange(A.shape[0]), ink[:, x])
    return out


def _body_thick(u):
    """the body's depth below its back along the line (fraction of the head height): full at the nape, tapering"""
    return .58 * (1 - u) ** .9 + .07


@functools.lru_cache(None)
def eelman_line(scale=1.0, eye=True, wave=0.0, phase=0):
    """the Eelman built on the score's drawn line, at `scale` times the scene's size. Returns a Cut whose anchor is the
    centroid of the waypoints (the score's c0) and with extra attributes: .pts (the waypoints in the cut's pixels),
    .eye (the eye's centre), .mouth (the lips). mouth 0..6 opens a wedge at the lips. wave (px at scale 1) bends the
    body in a travelling S, phase 0..7 its eighth of a cycle (both quantised by the caller)."""
    ss = 4 if scale <= 1.25 else 2                            # supersampling (less for the big close-ups)
    s = ss * scale
    P = np.asarray(path_px(), np.float64)
    c0 = P.mean(0)
    pad = 60.0
    x0, y0 = P[:, 0].min() - pad, P[:, 1].min() - pad
    Q = (P - [x0, y0]) * s                                    # waypoints on the supersampled canvas
    Wc, Hc = int((P[:, 0].max() - x0 + pad) * s), int((P[:, 1].max() - y0 + pad + 30) * s)
    ink = np.zeros((Hc, Wc), np.float32); al = np.zeros_like(ink)
    head_h = 58 * s                                           # the head (Lavater's shade 2), from brim to chin
    # --- the body: the Conger drawn along the line from the nape (waypoint 3) to the tail (waypoint 8)
    back = catmull(Q[2:], 40)
    if wave:
        L = np.r_[0, np.cumsum(np.hypot(*np.diff(back, axis=0).T))]; u = L / L[-1]
        d = np.gradient(back, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9)
        back = back + nrm * (wave * s * np.sin(2 * math.pi * (u * 1.3 - phase / 8)) * u)[:, None]
    seg = np.hypot(*np.diff(back, axis=0).T); L = np.r_[0, np.cumsum(seg)]; u = L / L[-1]
    d = np.gradient(back, axis=0); t = d / (np.hypot(d[:, 0], d[:, 1])[:, None] + 1e-9)
    nrm = np.tile([[0.0, 1.0]], (len(back), 1))               # the body hangs straight down from its back, as the
    u3 = u[40]                                                # Conger lies in its plate; deep at the nape, tapering
    thick = np.interp(u, [0, u3, .55, 1], [.80, .44, .24, .06]) * head_h
    belly = back + nrm * thick[:, None]
    poly = [tuple(p) for p in back] + [tuple(p) for p in belly[::-1]]
    im = Image.new('L', (Wc, Hc), 0); ImageDraw.Draw(im).polygon(poly, 255); M = _arr(im)
    # texture: inverse map by splatting a dense (u, v) grid from the Conger strip
    tex = conger_strip(); tr, tc = tex.shape
    nu = int(L[-1] / 1.0) + 2; nv = int(thick.max() / 1.0) + 2
    uu = np.linspace(0, 1, nu); vv = np.linspace(0, 1, nv)
    bx = np.interp(uu, u, back[:, 0]); by = np.interp(uu, u, back[:, 1])
    nx = np.interp(uu, u, nrm[:, 0]); ny = np.interp(uu, u, nrm[:, 1]); th = np.interp(uu, u, thick)
    X = bx[:, None] + nx[:, None] * th[:, None] * vv[None, :]; Y = by[:, None] + ny[:, None] * th[:, None] * vv[None, :]
    T = tex[np.clip((vv[None, :] * (tr - 1)).astype(int), 0, tr - 1), np.clip((uu[:, None] * (tc - 1)).astype(int), 0, tc - 1)]
    acc = np.zeros_like(ink); cnt = np.zeros_like(ink)
    xi = np.clip(X.astype(int), 0, Wc - 1); yi = np.clip(Y.astype(int), 0, Hc - 1)
    np.add.at(acc, (yi, xi), T); np.add.at(cnt, (yi, xi), 1)
    filled = cnt > 0; body = np.where(filled, acc / np.maximum(cnt, 1), 0)
    if (~filled & (M > .5)).any():
        idx = ndimage.distance_transform_edt(~filled, return_distances=False, return_indices=True)
        body = body[idx[0], idx[1]]
    body = np.clip(ndimage.median_filter(body, 3) * .92 + .05, 0, 1) * M
    ink = np.maximum(ink, body); al = np.maximum(al, M)
    ink = np.maximum(ink, _edge(M, s * .8))                    # the cut edge of the steel
    # --- the head: shade 2 turned to face left, its crown under the hat, its nape on the line's third segment
    hm = K.shade_mask(2)[:, ::-1]
    hw = hm.shape[1] * head_h / hm.shape[0]
    head = np.clip(_resize(hm, hw, head_h), 0, 1)
    brim_y = max(Q[0, 1], Q[2, 1]) - 2 * s
    hx0 = int(Q[2, 0] - hw + 3 * s); hy0 = int(brim_y - .06 * head_h)
    h_, w_ = head.shape
    sl = (slice(hy0, hy0 + h_), slice(hx0, hx0 + w_))
    al[sl] = np.maximum(al[sl], head); ink[sl] = np.maximum(ink[sl], head)
    # --- the hat: its point is the line's second corner, its brim the first and third
    hat = Image.new('L', (Wc, Hc), 0); dh = ImageDraw.Draw(hat)
    b0 = (Q[0, 0] - 8 * s, Q[0, 1] + 3 * s); b1 = (Q[2, 0] + 10 * s, Q[2, 1] + 5 * s)
    dh.polygon([b0, tuple(Q[1]), b1], 255)
    dh.line([(b0[0] - 6 * s, b0[1] + 1 * s), (b1[0] + 4 * s, b1[1] + 1 * s)], 255, int(3.2 * s))
    Hm = _arr(hat)
    hz = _hatch(Hm.shape, .38, 60, 3.0 * s)
    ink = np.where(Hm > .5, np.maximum(hz, .22), ink); al = np.maximum(al, Hm)
    ink = np.maximum(ink, _edge(Hm, s))
    # --- the barbed tail: three barbs at the line's last corner
    tl = Image.new('L', (Wc, Hc), 0); dt = ImageDraw.Draw(tl); tx, ty = back[-1]
    dirn = t[-1]; ang = math.atan2(dirn[1], dirn[0])
    for da, ln in ((-.75, 22), (0.0, 26), (.75, 22)):
        a = ang + da; ex, ey = tx + ln * s * math.cos(a), ty + ln * s * math.sin(a)
        px, py = -math.sin(a) * 3 * s, math.cos(a) * 3 * s
        dt.polygon([(tx - px - 2 * s * math.cos(a), ty - py - 2 * s * math.sin(a)), (ex, ey), (tx + px, ty + py)], 255)
    Tm = _arr(tl); ink = np.maximum(ink, Tm); al = np.maximum(al, Tm)
    # the eye: a hole cut through the steel of the face
    ex, ey = hx0 + .30 * w_, hy0 + .36 * h_
    yy, xx = np.mgrid[0:Hc, 0:Wc].astype(np.float32)
    if eye: al[np.hypot(xx - ex, (yy - ey) * 1.15) < 3.4 * s] = 0
    # the mouth: a wedge at the lips (the face's leftmost point in the lower third of the head)
    ym = int(hy0 + .70 * h_); row = np.nonzero(al[ym, :int(hx0 + w_)] > .5)[0]; lip = float(row.min()) if len(row) else float(hx0)
    c = F.Cut(ink, al, ((c0[0] - x0) * s, (c0[1] - y0) * s)).scaled(1 / ss)
    c.pts = [((x - x0) * scale, (y - y0) * scale) for x, y in P]
    c.eye = (ex / ss, ey / ss); c.mouth = (lip / ss, ym / ss); c.head_h = head_h / ss
    c.eye_r = 3.4 * scale
    return c


def eelman_pose(scale=1.0, mouth=0, rot=0.0, flip=False, wave=0.0, eye=True, phase=0):
    """eelman_line rotated by rot degrees (counter-clockwise, about its anchor) and/or turned (mirrored); returns the
    Cut and the eye's centre in the cut's pixels (so the eye can be labelled and lit)"""
    c = eelman_line(round(scale, 3), bool(eye), round(wave, 1), int(phase))
    eye_r = c.eye_r
    ex, ey = c.eye
    if mouth:                                                 # the mouth: a wedge out of the steel at the lips
        lip, ym = c.mouth; hh = c.head_h; op = mouth / 6 * .10 * hh
        mm = Image.new('L', (c.w, c.h), 0)
        ImageDraw.Draw(mm).polygon([(lip + .22 * hh, ym - .01 * hh), (lip - 2, ym - op * .5), (lip - 2, ym + op)], 255)
        c = F.Cut(c.ink, c.alpha * (1 - _arr(mm)), c.anchor)
    if flip:
        f = c.flip(); ex = c.w - ex; c = f
    if abs(rot) > .05:
        r = F.rotate(c, rot, c.anchor)
        a = math.radians(rot); dx, dy = ex - c.anchor[0], ey - c.anchor[1]
        ex = r.anchor[0] + dx * math.cos(a) + dy * math.sin(a); ey = r.anchor[1] - dx * math.sin(a) + dy * math.cos(a)
        c = r
    c.eye_r = eye_r
    return c, (ex, ey)


# ------------------------------------------------------------------ the hand, the soapstone, the torch
# the hand of the Buffalo Forge catalogue, scissors along the cuff, the wrist and the fist (plate pixels: the plate file
# is the catalogue page cropped to the box in forage.py); the lever it held is left behind
HAND_CUT = [(62, 525), (70, 640), (75, 740), (100, 880), (145, 930), (220, 790), (300, 660), (312, 600), (350, 540),
            (420, 500), (462, 468), (505, 446), (540, 418), (558, 380), (552, 330), (536, 280), (522, 240), (498, 210),
            (478, 130), (458, 86), (430, 72), (392, 88), (300, 190), (262, 240), (222, 330), (192, 420), (150, 466),
            (120, 482)]
THUMB = (432, 76)          # the top of the fist (the thumb), where the held stick comes out once the hand is turned


@functools.lru_cache(None)
def hand(height=210):
    """the catalogue hand turned over (mirrored top to bottom): the cuff comes in from above, the thumb is lowest and
    the held tool leaves the fist under it, pointing down. Anchor: that exit point."""
    im = F.plate('hand'); a = np.asarray(im, np.float32) / 255
    pm = Image.new('L', im.size, 0); ImageDraw.Draw(pm).polygon(HAND_CUT, 255)
    A = _arr(pm.filter(ImageFilter.GaussianBlur(.8)))
    ink = (1 - F.levels(a, 1, 99, 1.0)) * (A > 0)
    ys, xs = np.nonzero(A > .5); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    ink, A = ink[y0:y1, x0:x1][::-1].copy(), A[y0:y1, x0:x1][::-1].copy()
    sc = height / ink.shape[0]
    I = np.clip(_resize(ink, ink.shape[1] * sc, height), 0, 1); Al = np.clip(_resize(A, A.shape[1] * sc, height), 0, 1)
    ex, ey = (THUMB[0] - x0) * sc, ((y1 - 1) - THUMB[1]) * sc
    return F.Cut(I, Al, (ex, ey - 4 * sc))


@functools.lru_cache(None)
def soapstone(length=34, width=5):
    """a stick of soapstone (own drawing): pale, square-ended, hatched lightly; anchor at its butt (in the fist),
    pointing down"""
    s = 4; w, h = int(width * s + 4), int(length * s + 4)
    im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).rectangle([2, 2, w - 3, h - 3], 255); M = _arr(im)
    ink = _hatch(M.shape, .12, 80, 3.5 * s) * M; ink = np.maximum(ink, _edge(M, s) * .8)
    return F.Cut(ink, M, (w / 2, 2)).scaled(1 / s)


@functools.lru_cache(None)
def torch(length=230):
    """the cutting torch of the Satterlee catalogue, cut from its page (largest piece of ink), turned so that its head
    points down: anchor at the nozzle's tip; .grip_at: the place on the body the fist closes on"""
    c = F.cut('torch', None, width=length, mode='fill', close=2, lo=1, hi=99)
    # the nozzle tip: the lowest ink in the left fifth of the cut (the head is at the left, bent down)
    A = c.alpha > .5; ys, xs = np.nonzero(A[:, :int(c.w * .2)])
    tip = (float(xs[ys == ys.max()].mean()), float(ys.max()))
    c.anchor = tip
    c.grip_at = (c.w * .62, c.h * .45)
    return c


# ------------------------------------------------------------------ the forge, the wall, the pole, the throne, the face
@functools.lru_cache(None)
def forge(height=260):
    c = F.cut('forge', None, height=height, mode='fill', close=3, lo=1, hi=99)
    # paint out the cast names: 'BUFFALO NO. 670 C' on the fire pan is covered by a piece of the same pan's front cut
    # from further left (as a collagist patches); the maker's name on the blower's housing is printed over in the
    # housing's own dark tone with a little grain
    s = height / 1780
    x0, y0, x1, y1 = [int(v * s) for v in (1260, 1180, 1620, 1345)]; dx = int(750 * s)
    c.ink[y0:y1, x0:x1] = c.ink[y0:y1, x0 - dx:x1 - dx].copy()
    x0, y0, x1, y1 = [int(v * s) for v in (95, 730, 330, 950)]
    blk = c.ink[y0:y1, x0:x1]; g = np.random.default_rng(670).normal(0, .04, blk.shape)
    fill = np.clip(ndimage.uniform_filter(np.maximum(blk, np.percentile(blk, 85)), 5) + ndimage.gaussian_filter(g, .7), 0, 1)
    yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0]
    e = np.hypot((xx - (x1 - x0) / 2) / ((x1 - x0) / 2), (yy - (y1 - y0) / 2) / ((y1 - y0) / 2))
    m = np.clip((1.05 - e) / .25, 0, 1)                   # a feathered oval, the shape of the housing's boss
    c.ink[y0:y1, x0:x1] = blk * (1 - m) + fill * m
    c.anchor = (c.w * .5, c.h)
    c.fire = (c.w * .50, c.h * .34)                           # the fire pan, where the glow comes from
    return c


@functools.lru_cache(None)
def wall_face_strip(height=150):
    """the face of Fig. 328 (rubble ashlar), as a strip of ink: the plate's front face, levelled; mirrored and
    feather-joined end to end into a long wall (the same plate pasted again, as a builder repeats a course)"""
    im = F.plate('wall'); a = np.asarray(im, np.float32) / 255
    # the figure is drawn in oblique projection: its front face is sheared back to the level (courses horizontal, a
    # shear of 0.36 about x = 230), then only that face is kept, below the cap stones
    Hh, Ww = a.shape; o = np.ones((Hh + 400, Ww), np.float32)
    for x in range(Ww):
        sh = int(round(.36 * (x - 230))); o[sh + 200:sh + 200 + Hh, x] = a[:, x]
    face = o[548:788, 242:608]
    v = F.levels(face, 2, 98, 1.0)
    sc = height / v.shape[0]; v = np.clip(_resize(v, v.shape[1] * sc, height), 0, 1)
    ov = 30; pieces = [v, v[:, ::-1]] * 6; out = pieces[0]
    ramp = np.linspace(0, 1, ov)[None, :]
    for q in pieces[1:]:
        out = np.concatenate([out[:, :-ov], out[:, -ov:] * (1 - ramp) + q[:, :ov] * ramp, q[:, ov:]], 1)
    return (1 - out).astype(np.float32)


@functools.lru_cache(None)
def tpole(height=420):
    """the pole of Fig. 296 with its four cross-arms; the guy wire that leaves its top for the right is scraped out"""
    im = F.plate('pole'); a = np.asarray(im, np.float32) / 255
    ink = 1 - F.levels(a, 1, 99, 1.0)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    d = E_seg(xx, yy, 108, 28, 252, 132)
    ink[(d < 4) & (xx > 112)] = 0; ink[(xx > 236) & (yy > 60) & (yy < 140)] = 0
    ink[yy > a.shape[0] - 20] = 0                                       # the ground line of the figure
    A = ndimage.binary_fill_holes(ndimage.binary_closing(ink > .3, iterations=3)).astype(np.float32)
    A = ndimage.binary_dilation(A > .5, iterations=1).astype(np.float32)
    ys, xs = np.nonzero(A); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    ink, A = ink[y0:y1, x0:x1], A[y0:y1, x0:x1]
    sc = height / ink.shape[0]
    I = np.clip(_resize(ink, ink.shape[1] * sc, height), 0, 1); Al = np.clip(_resize(A, A.shape[1] * sc, height), 0, 1)
    # the pole's foot: the middle of its lowest row of ink
    xs = np.nonzero(Al[-2] > .5)[0]
    c = F.Cut(I, Al, (float(xs.mean()) if len(xs) else I.shape[1] / 2, I.shape[0]))
    tops = np.nonzero(Al[:, int(c.anchor[0])] > .5)[0]
    c.top = (c.anchor[0], float(tops.min()) if len(tops) else 0.0)
    return c


def E_seg(px, py, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay; u = np.clip(((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy), 0, 1)
    return np.hypot(px - ax - u * vx, py - ay - u * vy)


@functools.lru_cache(None)
def throne(height=230):
    c = F.cut('throne', None, height=height, mode='fill', close=3, lo=1, hi=99, gamma=.9, thr=.55)
    c.anchor = (c.w * .5, c.h)
    return c


@functools.lru_cache(None)
def iron_face(height=70):
    """Lavater's plate IX cut to the face (an oval), printed as cast iron: the engraving's tones pushed dark, a raised
    rim, flecks of rust; set into the wall it looks out"""
    im = F.plate('face'); a = np.asarray(im, np.float32) / 255
    h0, w0 = a.shape; cx, cy, rx, ry = w0 * .52, h0 * .52, w0 * .34, h0 * .42
    yy, xx = np.mgrid[0:h0, 0:w0].astype(np.float32)
    A = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
    ink = 1 - F.levels(a, 1, 99, 1.0); ink = np.clip(.35 + .65 * ink, 0, 1)
    rim = A & ~ndimage.binary_erosion(A, iterations=9); ink[rim] = .9
    sc = height / (2 * ry); y0, y1 = int(cy - ry), int(cy + ry); x0, x1 = int(cx - rx), int(cx + rx)
    I = np.clip(_resize(ink[y0:y1, x0:x1], (x1 - x0) * sc, height), 0, 1)
    Al = np.clip(_resize(A[y0:y1, x0:x1].astype(np.float32), (x1 - x0) * sc, height), 0, 1)
    return F.Cut(I, Al, (I.shape[1] / 2, I.shape[0] / 2))


@functools.lru_cache(None)
def metal_man(height=120, k=0):
    """Adam and the Metal Men of Part I (own drawing, as cut steel): a flat silhouette of a man seen from behind,
    riveted at the joints, standing on a stake; k varies the stance. Anchor at the foot of the stake."""
    s = 4; h = height * s; w = int(h * .42)
    im = Image.new('L', (w, int(h * 1.12)), 0); d = ImageDraw.Draw(im)
    cx = w / 2; r = np.random.default_rng(40 + k)
    lean = r.uniform(-.04, .04) * h; arm = r.uniform(.0, .12)
    hd = h * .085
    d.ellipse([cx - hd + lean * .3, 0, cx + hd + lean * .3, hd * 2.3], 255)                      # head
    d.polygon([(cx - h * .13, hd * 2.6), (cx + h * .13, hd * 2.6), (cx + h * .10, h * .52), (cx - h * .10, h * .52)], 255)  # torso
    for sg in (-1, 1):                                                                         # arms, flat strips
        d.polygon([(cx + sg * h * .12, hd * 2.7), (cx + sg * h * .16, hd * 2.9), (cx + sg * h * (.17 + arm), h * .47),
                   (cx + sg * h * (.13 + arm), h * .47)], 255)
        d.polygon([(cx + sg * h * .02, h * .52), (cx + sg * h * .10, h * .52), (cx + sg * h * .09, h * .95), (cx + sg * h * .035, h * .95)], 255)
    d.rectangle([cx - h * .012, h * .95, cx + h * .012, h * 1.12], 255)                         # the stake
    M = _arr(im)
    ink = np.maximum(_hatch(M.shape, .75, 0, 2.6 * s) * M, .8 * M)
    ink = np.maximum(ink, _edge(M, s))
    for y in (h * .30, h * .50, h * .72):                                                       # rivets
        for x in (cx - h * .07, cx + h * .07):
            yy, xx = np.mgrid[0:M.shape[0], 0:M.shape[1]]
            ink[np.hypot(xx - x, yy - y) < 1.4 * s] = .15
    return F.Cut(ink, M, (cx, h * 1.12)).scaled(1 / s)
