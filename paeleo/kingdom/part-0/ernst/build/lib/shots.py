"""Kingdom Prologue · Ernst. The shots around the held scene. Each shot is a function (shot, t) -> (P, night, rust,
tints), read from the timing; the camera setups cut 0.2 s before the line that names them (series rule, as in Parts
III-IV).

Two found worlds, each composed once at twice the frame's size (1920 x 1080) and seen through a camera rectangle
(so close setups stay sharp):
  NIGHT    'the sheet': Doré's night sky (Bible plate 44) over his plain (plate 59); a low rise printed in the clay
           ink, a dotted path for feet at its foot; the star (the sheet's compass star, large, in its grey-green)
           looking down, its light ruled down onto the rise.
           Setups: sky (wide), rise (close on the rise and the path)
  TABLE    the survey at night: the blank sheet pinned out on the ground (the held scene's own first frame, at .58),
           Gurley's transit standing over it on drawn legs, his levelling rod, his level, his chain across it.
           Setup: table, then the push into the sheet (which ends exactly on the held scene's first frame)
  SECTION  'Fig. 2': the cut foot of the hill in elevation, as a dissection plate. The bank the road left is Gray's
           sectional view of the skin, cut in strips and printed in the clay ink, its hairs standing as the turf;
           the contours above it are ruled across the hill and numbered as datum lines (984 ... 996; the 976 and 980
           that the road took are dotted ghosts across the bank); the spot height 997 at the top; the lot line's two
           stakes with the line drawn taut between them; lettered a-d with leader lines and a key; below, the road,
           the river nose to tail. Setups: section (wide), bank, crest, road, star
  PLAN     the survey sheet as the held scene left it (lot line staked), the traffic nose to tail; during the key
           line each of the three lines is re-inked in the clay ink as it is named: contour, road edge, lot line."""
import functools, math
import numpy as np
from PIL import Image
from scipy import ndimage
import engrave as E
import frag as F
import world as Wd
import cuts as CU
import scene as SN

W, H = 960, 540
W2, H2 = 1920, 1080
YY2, XX2 = np.mgrid[0:H2, 0:W2].astype(np.float32)
NAVY = np.array([52, 58, 82], np.float32)


def smooth(a, b, t): return SN.smooth(a, b, t)


def poly2(pts, width, shape=(H2, W2)):
    pts = np.asarray(pts, np.float32); Hh, Ww = shape
    x0 = int(max(0, pts[:, 0].min() - width - 2)); x1 = int(min(Ww, pts[:, 0].max() + width + 3))
    y0 = int(max(0, pts[:, 1].min() - width - 2)); y1 = int(min(Hh, pts[:, 1].max() + width + 3))
    out = np.zeros(shape, np.float32)
    if x1 <= x0 or y1 <= y0: return out
    py, px = np.mgrid[y0:y1, x0:x1].astype(np.float32); best = np.full(py.shape, 1e9, np.float32)
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        d, _ = E.seg_dist(px, py, ax, ay, bx, by); best = np.minimum(best, d)
    out[y0:y1, x0:x1] = np.clip(width / 2 + .5 - best, 0, 1); return out


def curve2(ys, width):
    """an anti-aliased ink line along y = ys[x] (one value per column of the 2x world)"""
    dy = np.gradient(ys); d = np.abs(YY2 - ys[None, :]) / np.sqrt(1 + dy[None, :] ** 2)
    return np.clip(width / 2 + .5 - d, 0, 1).astype(np.float32)


def view(P2, rect, out=(W, H)):
    """the camera: a rectangle (x0, y0, x1, y1) in frame (960) coordinates, cut from a 2x world"""
    x0, y0, x1, y1 = rect
    im = Image.fromarray(P2.astype(np.float32), 'F')
    return np.array(im.resize(out, Image.BICUBIC, box=(2 * x0, 2 * y0, 2 * x1, 2 * y1)), np.float32)


def rect_of(cx, cy, zoom):
    """a camera rectangle of the given zoom about (cx, cy), moved inside the frame if it would leave it"""
    w, h = W / zoom, H / zoom
    x0 = min(max(0.0, cx - w / 2), W - w); y0 = min(max(0.0, cy - h / 2), H - h)
    return (x0, y0, x0 + w, y0 + h)


def lerp_rect(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(4))


def to_screen(rect, x, y):
    x0, y0, x1, y1 = rect; return (x - x0) * W / (x1 - x0), (y - y0) * H / (y1 - y0)


@functools.lru_cache(None)
def star_patch(r, tw_q=4):
    """the compass star as ink and alpha in a local patch of size 2.6r (r in output pixels)"""
    n = int(r * 2.6) | 1; c = n / 2
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    th = np.arctan2(yy - c, xx - c); d = np.hypot(xx - c, yy - c); tw = tw_q / 8
    rr = np.zeros_like(d)
    for k in range(8):
        a = k * math.pi / 4; L = r * (1.0 + .18 * tw if k % 2 == 0 else .55 + .1 * tw); wd = .2 if k % 2 == 0 else .16
        dth = np.abs((th - a + math.pi) % (2 * math.pi) - math.pi)
        rr = np.maximum(rr, L * np.clip(1 - dth / wd, 0, 1))
    inside = d < rr
    half = (th % (math.pi / 4)) < math.pi / 8
    ph = (xx * .87 + yy * .5) % max(2.0, r / 16); hat = (ph < max(1.0, r / 32)).astype(np.float32)
    ink = np.where(inside, np.where(half, .95, hat * .9), 0)
    edge = (ndimage.binary_dilation(inside, iterations=max(1, int(r / 40))) & ~inside)
    ink = np.maximum(ink, edge * .95)
    ring = np.abs(d - r * .42) < max(.8, r / 50)
    ink = np.maximum(ink, ring * .9)
    return ink.astype(np.float32), (inside | ring | edge).astype(np.float32)


def put_patch(P, ink, al, cx, cy):
    n = ink.shape[0]; x0, y0 = int(cx - n / 2), int(cy - n / 2)
    xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(n, P.shape[1] - x0), min(n, P.shape[0] - y0)
    if xs1 <= xs0 or ys1 <= ys0: return np.zeros_like(P)
    sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1))
    a = al[ys0:ys1, xs0:xs1]; k = ink[ys0:ys1, xs0:xs1]
    P[sl] = P[sl] * (1 - a) + (1 - k) * a
    full = np.zeros_like(P); full[sl] = a; return full


# ------------------------------------------------------------------ NIGHT: the rise under the star
RISE_C, RISE_BASE, RISE_TOP, RISE_W = 1120.0, 840.0, 668.0, 360.0     # 2x coordinates
STAR_N = (380.0, 230.0, 150.0)


def rise_y(x): return RISE_BASE - (RISE_BASE - RISE_TOP) * np.exp(-((x - RISE_C) / RISE_W) ** 2)


@functools.lru_cache(None)
def night_world():
    P = np.ones((H2, W2), np.float32)
    sky = Wd.plate_v('sky_night', W2, 860, 1.0, 99.5, 1.0)
    P[:860] = .25 + .75 * sky
    g = Wd.plate_v('ground', W2, 330, 1.0, 99.5, 1.0)
    P[780:1080] = .32 + .68 * g[:300]
    prof = rise_y(XX2[0])
    inside = YY2 >= prof[None, :]
    hill = inside & (YY2 < 900)
    hat = E.hatch(np.full((H2, W2), .42, np.float32), 168, 9.0, xx=XX2, yy=YY2 + 6 * np.sin(XX2 / 90))
    P[hill] = np.minimum(1 - hat[hill] * .8, .9)
    crest = curve2(prof, 3.2)
    P = np.minimum(P, 1 - crest)
    # the path for feet: two rows of dots at the rise's foot
    rng = np.random.default_rng(7); dots = np.zeros((H2, W2), np.float32)
    for yb in (935.0, 958.0):
        x = 10.0
        while x < W2 - 10:
            y = yb + 5 * math.sin(x / 140) + 3 * math.sin(x / 47 + yb)
            dots = np.maximum(dots, poly2([(x, y), (x + 7, y + .5)], 3.2)); x += 16 + rng.uniform(-2, 2)
    P = np.minimum(P, 1 - dots * .9)
    # the star's light, ruled down onto the rise
    sx, sy, sr = STAR_N
    rays = np.zeros((H2, W2), np.float32)
    for k in range(9):
        tx = RISE_C - 300 + 75 * k
        rays = np.maximum(rays, poly2([(sx + 20, sy + 40), (tx, rise_y(tx) - 4)], 1.4) * .32)
    P = np.minimum(P, 1 - rays)
    clay = (hill & (YY2 > prof[None, :] + 4) & (prof[None, :] < RISE_BASE - 3)).astype(np.float32)
    return P, ndimage.gaussian_filter(clay, 1.0)


def night_frame(rect, t):
    P2, clay = night_world()
    P = view(P2, rect); cl = view(clay, rect)
    sx, sy, sr = STAR_N; X, Y = to_screen(rect, sx / 2, sy / 2); z = W / (rect[2] - rect[0])
    ink, al = star_patch(int(sr / 2 * z), SN.star_tw(t))
    a = put_patch(P, ink * .45, al, X, Y)                  # against the night the star is light, its edges inked
    return P, .42, None, [(np.clip(cl, 0, 1) * .5, Wd.CLAY), (a * .9, Wd.PATINA_LIGHT)]


NIGHT_CAMS = {'sky': rect_of(480, 270, 1.0), 'rise': rect_of(560, 400, 1.75)}


# ------------------------------------------------------------------ TABLE: the blank sheet, the instruments
SHEET_RECT = (200.0, 120.0, 200.0 + 960 * .58, 120.0 + 540 * .58)       # frame coordinates


@functools.lru_cache(None)
def blank_sheet():
    """the held scene's first frame without the pen: the sheet, its cartouche and its star"""
    P, lab, tints = SN.frame(0, with_pen=False)
    Wd.plate_edge(P)
    star = tints[0][0]
    return P, star


@functools.lru_cache(None)
def table_world():
    P = np.ones((H2, W2), np.float32)
    sky = Wd.plate_v('sky_night', W2, 560, 1.0, 99.5, 1.0)
    P[:560] = .22 + .78 * sky
    g = Wd.plate_v('ground', W2, 560, 1.0, 99.5, 1.0)
    P[520:1080] = .3 + .62 * g
    x0, y0, x1, y1 = [2 * v for v in SHEET_RECT]
    # the sheet's shadow, then the sheet (the held scene's own first frame), pinned
    sh = np.zeros((H2, W2), np.float32); sh[int(y0) + 10:int(y1) + 12, int(x0) + 12:int(x1) + 14] = 1
    sh = ndimage.gaussian_filter(sh, 8); P = P * (1 - .55 * sh)
    sp, star = blank_sheet(); sp = sp.astype(np.float32); star = star.astype(np.float32)
    big = np.asarray(Image.fromarray(sp, 'F').resize((int(x1 - x0), int(y1 - y0)), Image.LANCZOS), np.float32)
    P[int(y0):int(y0) + big.shape[0], int(x0):int(x0) + big.shape[1]] = big
    st = np.zeros((H2, W2), np.float32)
    st[int(y0):int(y0) + big.shape[0], int(x0):int(x0) + big.shape[1]] = np.asarray(Image.fromarray(star, 'F').resize((big.shape[1], big.shape[0]), Image.BILINEAR))
    for px, py in ((x0 + 10, y0 + 10), (x1 - 10, y0 + 10), (x0 + 10, y1 - 10), (x1 - 10, y1 - 10)):
        d = np.hypot(XX2 - px, YY2 - py); P[d < 6] = .15; P[d < 2.5] = .8
    sheet = np.zeros((H2, W2), np.float32); sheet[int(y0):int(y1), int(x0):int(x1)] = 1
    # the instruments
    tr = CU.transit(700); F.paste(P, tr, 1745, 1150)
    rd = F.rotate(CU.rod(620), 7.0); F.paste(P, rd, 120, 1040, anchor=(rd.anchor[0], rd.anchor[1]))
    lv = CU.level(150); F.paste(P, lv, 170, 1068, anchor=(0, lv.h))
    ch = F.rotate(CU.chain(1500, 16), -3.0, (0, 8)); F.paste(P, ch, 300, 1000, anchor=ch.anchor)
    return P, sheet, st


def table_frame(rect, t, pen_xy=None):
    P2, sheet, st = table_world()
    P = view(P2, rect); sm = view(sheet, rect); sa = view(st, rect)
    if pen_xy is not None:
        z = W / (rect[2] - rect[0])
        c = CU.pen(max(20, int(SN.PEN_H * .58 * z)), -28.0)
        X, Y = to_screen(rect, *pen_xy); F.paste(P, c, X, Y)
    outside = np.clip(1 - sm, 0, 1)
    return P, 0.0, None, [(outside * .52, NAVY), (np.clip(sa, 0, 1) * .85, Wd.PATINA)]


def table_pen(u):
    """the pen's nib in frame coordinates: in from the right, down onto the sheet, to where the first ring begins"""
    tx, ty = SN.ring_tip(0, 0.0)
    gx, gy = SHEET_RECT[0] + tx * .58, SHEET_RECT[1] + ty * .58
    return 1010 + (gx - 1010) * u, 600 + (gy - 600) * u


# ------------------------------------------------------------------ SECTION: Fig. 2, the cut foot
ROAD_TOP_S, ROAD_BOT_S, LANE_S = 422.0, 500.0, 494.0        # frame coordinates
CUT_TOP = 334.0                                              # the cut reaches the 980 contour


def ft_y(ft): return 420.0 - (ft - 972) * 10.8


def hill_y(x):
    """the hill's profile above the cut (frame coordinates): 997 at x = 520"""
    return CUT_TOP - (CUT_TOP - ft_y(997)) * np.exp(-(np.abs(x - 520) / 235.0) ** 2.2)


STAKE_X = (232.0, 806.0)
STAR_S = (150.0, 86.0, 58.0)


@functools.lru_cache(None)
def section_world(key=True):
    P = np.ones((H2, W2), np.float32)
    sky = Wd.plate_v('sky_night', W2, 900, 1.0, 99.5, 1.0)
    P[:900] = .28 + .72 * sky
    xs = XX2[0] / 2
    prof = hill_y(xs) * 2
    hill = (YY2 >= prof[None, :]) & (YY2 < CUT_TOP * 2)
    # the hill above the cut: the engraver's ruling, closer toward the top (shade)
    hat = E.hatch(np.full((H2, W2), .22, np.float32), 90, 9.0, xx=XX2, yy=YY2)
    P[hill] = 1 - hat[hill] * .35
    P[(YY2 >= CUT_TOP * 2) & (YY2 < ROAD_TOP_S * 2)] = 1.0
    P = np.minimum(P, 1 - curve2(prof, 3.4))
    # the contours that are left, as datum lines across the hill, numbered at the left
    ink = np.zeros((H2, W2), np.float32)
    for ft in (984, 988, 992, 996):
        y = ft_y(ft) * 2
        xin = np.nonzero(prof < y - 2)[0]
        if len(xin) < 2: continue
        ink = np.maximum(ink, poly2([(xin[0], y), (xin[-1], y)], 2.4))
        lab = SN.text_ink(str(ft), 12, italic=True, xy=(xin[0] / 2 + 26, y / 2 - 1), anchor='mm')
        lb = np.asarray(Image.fromarray(lab, 'F').resize((W2, H2), Image.BILINEAR))
        halo = ndimage.binary_dilation(lb > .1, iterations=5)
        P = np.where(halo, 1.0, P); ink = np.where(halo, 0, ink); ink = np.maximum(ink, lb)
    P = np.minimum(P, 1 - ink)
    # the bank: Gray's section of the skin, cut in strips, the strips pasted edge to edge, mirrored in turn
    bank_h = int((ROAD_TOP_S - CUT_TOP) * 2)
    turf, sk = CU.skin(bank_h); th = turf.shape[0]
    y0 = int(CUT_TOP * 2); x = 0; k = 0; seams = []
    bank = np.zeros((H2, W2), np.float32)
    while x < W2:
        tt, tile = (turf, sk) if k % 2 == 0 else (turf[:, ::-1], sk[:, ::-1])
        w = min(tile.shape[1], W2 - x)
        top = P[y0 - th:y0, x:x + w]; tv = tt[:, :w]
        P[y0 - th:y0, x:x + w] = np.minimum(top, np.where(tv < .5, tv, 1.0))       # only the hairs' ink above the cut
        P[y0:y0 + bank_h, x:x + w] = .08 + .92 * tile[:, :w]
        bank[y0:y0 + bank_h, x:x + w] = 1
        seams.append(x); x += max(w - 2, 3); k += 1
    for sx in seams[1:]:                                   # the pasted strips' seams, shown
        P[y0:y0 + bank_h, sx:sx + 2] = 1.0
    # the ghosts of the contours the road took, dotted across the bank
    for ft in (976, 980):
        y = ft_y(ft) * 2
        dots = ((XX2 % 22) < 10) & (np.abs(YY2 - y) < 1.6)
        P[dots] = np.minimum(P[dots], .05)
        lab = SN.text_ink(str(ft), 12, italic=True, xy=(30, ft_y(ft) - 9), anchor='lm')
        lb = np.asarray(Image.fromarray(lab, 'F').resize((W2, H2), Image.BILINEAR))
        P = np.where(lb > .1, np.minimum(np.maximum(P, .95 * (lb > .1)), 1 - lb), P)
    P = np.minimum(P, 1 - poly2([(0, CUT_TOP * 2), (W2, CUT_TOP * 2)], 3.0))
    # the spot height
    cx, cy = 520 * 2, ft_y(997) * 2
    P[np.hypot(XX2 - cx, YY2 - cy + 10) < 8] = 0
    lab = SN.text_ink('997', 15, italic=True, xy=(532, ft_y(997) - 18), anchor='lm')
    P = np.minimum(P, 1 - np.asarray(Image.fromarray(lab, 'F').resize((W2, H2), Image.BILINEAR)))
    # the lot line's two stakes, and the line between them
    tops = []
    for sx in STAKE_X:
        gy = hill_y(np.array([sx]))[0] * 2; X = sx * 2
        post = poly2([(X, gy + 6), (X + 2, gy - 70)], 9.0)
        P = np.minimum(P, 1 - post * .85)
        flag = poly2([(X + 2, gy - 70), (X + 26, gy - 62), (X + 2, gy - 54)], 2.6)
        P = np.minimum(P, 1 - flag)
        tops.append((X + 2, gy - 60))
    (ax, ay), (bx, by) = tops; L = math.hypot(bx - ax, by - ay)
    pts = []; s = 0.0
    while s < L:
        a = s / L; b = min(L, s + 30) / L
        pts.append([(ax + (bx - ax) * a, ay + (by - ay) * a), (ax + (bx - ax) * b, ay + (by - ay) * b)])
        c = min(L, s + 38) / L; d = min(L, s + 42) / L
        pts.append([(ax + (bx - ax) * c, ay + (by - ay) * c), (ax + (bx - ax) * d, ay + (by - ay) * d)]); s += 52
    for p in pts: P = np.minimum(P, 1 - poly2(p, 2.6))
    # the plate's letters a-d, with leader lines, and its key
    letters = [('a', (130, 318), (178, CUT_TOP - 6)), ('b', (330, 300), (352, CUT_TOP + 22)), ('c', (610, 300), (640, 392)),
               ('d', (880, 452), (848, 462)), ('e', (660, 238), (640, 262))]
    for ch, (lx, ly), (tx, ty) in letters:
        P = np.minimum(P, 1 - poly2([(lx * 2 + 10, ly * 2 + 8), (tx * 2, ty * 2)], 1.6))
        t_ = SN.text_ink(ch, 15, italic=True, xy=(lx, ly), anchor='mm')
        t2 = np.asarray(Image.fromarray(t_, 'F').resize((W2, H2), Image.BILINEAR))
        d = ndimage.binary_dilation(t2 > .1, iterations=4)
        P = np.where(d, np.maximum(P, .96), P); P = np.minimum(P, 1 - t2)
    kx0, ky0, kx1, ky1 = 700, 24, 940, 118
    if key: P = _key_box(P, kx0, ky0, kx1, ky1)
    # below the road: the plain
    g = Wd.plate_v('ground', W2, 120, 1.0, 99.5, 1.0)
    P[int(ROAD_BOT_S * 2) + 4:] = .35 + .65 * g[:H2 - int(ROAD_BOT_S * 2) - 4]
    clay = ndimage.gaussian_filter(bank, 1.0)
    return P, clay


def _key_box(P, kx0, ky0, kx1, ky1):
    """Fig. 2's key, boxed, top right"""
    P[ky0 * 2:ky1 * 2, kx0 * 2:kx1 * 2] = np.maximum(P[ky0 * 2:ky1 * 2, kx0 * 2:kx1 * 2], .97)
    box = np.zeros((H2, W2), np.float32)
    for e, wd in ((0, 2.6), (6, 1.3)):
        dd = np.minimum(np.minimum(XX2 - (kx0 * 2 + e), (kx1 * 2 - e) - XX2), np.minimum(YY2 - (ky0 * 2 + e), (ky1 * 2 - e) - YY2))
        box = np.maximum(box, np.clip(wd / 2 + .5 - np.abs(dd), 0, 1))
    P = np.minimum(P, 1 - box)
    key = np.zeros((H, W), np.float32)
    for s_, y, sz, kind in (('Fig. 2.  The foot of the rise, cut.', 40, 12, 'serif_b'), ('a. the turf    b. the cut', 62, 12, 'serif'),
                            ('c. the red clay    d. the road', 80, 12, 'serif'), ('e. the lot line, staked', 100, 12, 'serif')):
        key = np.maximum(key, SN.text_ink(s_, sz, kind, italic=(kind == 'serif'), xy=((kx0 + kx1) / 2, y)))
    P = np.minimum(P, 1 - np.asarray(Image.fromarray(key, 'F').resize((W2, H2), Image.BILINEAR)))
    return P


@functools.lru_cache(None)
def road_strip(h):
    return Wd.sea_strip(h)


def section_traffic(P, rect, t, lane=LANE_S, top=ROAD_TOP_S, bot=ROAD_BOT_S, vh=40.0, spacing=66.0, speed=240.0, shift=0.0):
    """the river at full flow: motor cars nose to tail, left to right, in frame coordinates seen through rect"""
    z = W / (rect[2] - rect[0])
    ya = int(max(0, to_screen(rect, 0, top)[1])); yb = int(min(H, to_screen(rect, 0, bot)[1]))
    if yb > ya:
        st = road_strip(max(8, yb - ya + 2)); off = int((400 + t * 34 * z) % max(1, st.shape[1] - W))
        seg = st[:yb - ya, off:off + W]
        P[ya:yb, :] = 1 - (1 - seg[:, :W]) * .36
        for yy in (ya, yb - 1):
            P[max(0, yy - 1):yy + 1, :] = .12
    h = max(8, int(round(vh * z)))
    span = W / z + 200
    n = int(span / spacing) + 2
    for k in range(n):
        x = rect[0] - 100 + ((t * speed + k * spacing + shift) % (n * spacing))
        kind = ('trap', 'runabout')[k % 2]
        c, _ = CU.vessel(kind, h)
        X, Y = to_screen(rect, x, lane)
        if -c.w < X < W + c.w: F.paste(P, c, X, Y, anchor=c.anchor)


def section_frame(rect, t, night=.36, key=True):
    P2, clay = section_world(key)
    P = view(P2, rect); cl = view(clay, rect)
    section_traffic(P, rect, t)
    sx, sy, sr = STAR_S; X, Y = to_screen(rect, sx, sy); z = W / (rect[2] - rect[0])
    ink, al = star_patch(int(sr * z), SN.star_tw(t))
    a = put_patch(P, ink * .45, al, X, Y)
    return P, night, None, [(np.clip(cl, 0, 1) * .72, Wd.CLAY), (a * .9, Wd.PATINA_LIGHT)]


SECTION_CAMS = {'section': rect_of(480, 270, 1.0), 'bank': rect_of(430, 395, 1.9), 'crest': rect_of(520, 200, 2.1),
                'road': rect_of(560, 430, 1.7), 'star': rect_of(330, 190, 1.45)}


# ------------------------------------------------------------------ PLAN: the sheet as the held scene left it
@functools.lru_cache(None)
def plan_base():
    P, lab, tints = SN.frame(719, with_pen=False, traffic=False)
    rings = np.zeros((H, W), np.float32)
    for k in range(6): rings = np.maximum(rings, (lab == 20 + k).astype(np.float32))
    road_edge = np.zeros((H, W), np.float32); top = SN.TOPS[-1]
    road_edge[int(top) - 2:int(top) + 3, :] = 1
    road_edge = np.maximum(road_edge, SN.cut_ticks(int(round(top))) > .2)
    lot = (lab == 3).astype(np.float32)
    return P, tints, [ndimage.gaussian_filter(m, .7) for m in (rings, road_edge, lot)]


def plan_frame(t, marks=()):
    """marks: [(which 0..2, alpha)] the lines re-inked in clay as they are named"""
    P, tints, lines = plan_base(); P = P.copy()
    # nose to tail on the sheet's road, as at the end of the held scene
    for k in range(int(W / 60) + 3):
        x = -60 + ((t * 240 + k * 60) % ((int(W / 60) + 3) * 60))
        kind = ('trap', 'runabout')[k % 2]; c, _ = CU.vessel(kind, SN.SMALL_H)
        F.paste(P, c, x, SN.LANE_Y, anchor=c.anchor)
    tt = list(tints) + [(np.clip(lines[w] * a * 1.6, 0, 1) * .95, Wd.CLAY) for w, a in marks if a > 0]
    return P, 0.0, None, tt
