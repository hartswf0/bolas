"""Kingdom Prologue · Ernst. The held scene, 'The Found Earthwork' (part-0/EKPHRASIS.txt), frame for frame from the
score (part-0/score/kingdom-p-score.json): the hill as a survey sheet. Every frame returns the paper P, the label mask
for the meter (part-0/tools/meter.py) and the second printings.

The staging keeps the score's stage (part-0/tools/score.py STAGE) in pixels:
  rings       six contour ellipses about (480, 243), rx 403..91, ry 194..46 px, numbered 976..996 (the film's own
              numbers) in a ladder to the lower right; each drawn by the pen in 0.7 s from its number round
  crest       the spot height: a dot at (480, 243) and its figure 997, from 5.8 s; never moves
  trail       a path for feet, two dotted rows in a band 467-488 px, from 6.5 s
  road        the band from its top edge to 518 px; the top edge climbs 467 -> 454 -> 443 -> 427 -> 402 at the
              four blows (9, 13, 17, 21 s), each step over 3 frames; its surface is Doré's engraved sea (the road is
              the river it becomes), sliding with the traffic; where it bites into the hill its edge carries the
              engraver's cutting hachures
  traffic     the score's launches and speed (0.25 frame widths a second), left to right, on one lane: coaches
              (launched before 13 s), wagons (before 17 s), motor cars 56 px (before 21 s), then small motor cars 30
              px nose to tail: the same river in changing vehicles
  lot line    from (115, 378) to (845, 162): it passes 27 px under the crest and never touches it; ruled by the pen
              along a straightedge 25.0-26.0 s, and staked at 26.0 (four survey stakes, one blow)
  the star    the sheet's compass star, top left, printed grey-green: the narrator, looking down
Decided here, not in the score: the lot line's ends (the score's suggested line runs through the crest; this one
skirts it, so the crest never moves); the pen's paths (it is off the upper rings at every instant K2 samples).

Label values (meter.py): 1 crest, 2 road, 3 lot line and stakes, 4 vehicles, 20+k ring k. Precedence: lot > crest >
cars > road > rings. The pen and the straightedge cover what is under them: covered pixels are not labelled."""
import functools, json, math, os
import numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import world as Wd
import cuts as CU
import card

W, H = 960, 540
FPS = 24
XX, YY = E.XX, E.YY
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))   # part-0
SC = json.load(open(os.path.join(ROOT, 'score', 'kingdom-p-score.json')))
ST = SC['stage']
CX, CY = ST['centre'][0] * W, ST['centre'][1] * H
RX = [r * W for r in ST['rx']]; RY = [r * H for r in ST['ry']]
HEIGHTS = ST['heights_ft']; CREST_FT = ST['crest_ft']
RINGS, RING_D = SC['rings'], SC['ring_d']
WIDEN = SC['widen']; TOPS = [v * H for v in SC['road_top']]
ROAD_BOT = ST['road_bottom'] * H                    # 518.4
TRAIL_BOT = 488.0
LANE_Y = 512.0                                       # the vehicles' ground line
LOT_A, LOT_B = (115.0, 378.0), (845.0, 162.0)
STAKES_U = [0.0, 0.36, 0.68, 1.0]
STAR = (74.0, 70.0)
NUM_ANG = math.radians(25.0)                         # where the numbers sit on the rings (lower right)
LANES = {'coach': 50, 'wagon': 50, 'trap': 56, 'runabout': 56}
SMALL_H = 30
LEAD = 18.0                                          # the score's car x is the vehicle's nose less LEAD px (the horse's head leads)
TRAIL_T = next(e['t'] for e in SC['events'] if e['what'] == 'trail')


def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ text as ink
def text_ink(s, size, kind='serif', italic=False, anchor='mm', xy=(W / 2, H / 2), angle=0.0):
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    f = card.font(kind, size)
    if italic:
        try:
            from PIL import ImageFont
            f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf', size)
        except OSError: pass
    d.text(xy, s, font=f, fill=255, anchor=anchor)
    if angle: im = im.rotate(angle, resample=Image.BICUBIC, center=xy)
    return np.asarray(im, np.float32) / 255


# ------------------------------------------------------------------ the rings
def ell_pt(k, th): return CX + RX[k] * math.cos(th), CY + RY[k] * math.sin(th)


@functools.lru_cache(None)
def ring_geom(k):
    """(ink, label mask, drawing parameter s in [0,1) per pixel, number ink, number gap) for ring k.
    The line is the ellipse with a slight engraver's swell; s runs from the end of the number's gap, round, back to it."""
    th = np.arctan2((YY - CY) / RY[k], (XX - CX) / RX[k])
    r = np.hypot((XX - CX) / RX[k], (YY - CY) / RY[k])
    # distance to the ellipse, approximately, in px
    g = np.hypot((XX - CX) / RX[k] ** 2, (YY - CY) / RY[k] ** 2) + 1e-9
    dist = np.abs(r - 1) * r / g
    wid = (1.5 if k != 1 else 2.3) + .35 * np.sin(th * 3 + k)       # 980 is the index contour, heavier
    ink = np.clip(wid / 2 + .5 - dist, 0, 1)
    lab = dist < 1.6
    # the number's gap, at NUM_ANG
    nx, ny = ell_pt(k, NUM_ANG)
    num = text_ink(str(HEIGHTS[k]), 13, italic=True, xy=(nx, ny))
    gap = np.hypot(XX - nx, YY - ny) < 17
    ink = ink * ~gap; lab = lab & ~gap
    # drawing order: from the gap's far side (screen-anticlockwise: up and round), back to its near side
    th0 = NUM_ANG - 17.0 / max(RX[k], RY[k]) * 1.25
    s = ((th0 - th) % (2 * np.pi)) / (2 * np.pi)
    return ink.astype(np.float32), lab, s.astype(np.float32), num, gap


def ring_tip(k, p):
    """the pen's nib on ring k at drawing progress p"""
    th0 = NUM_ANG - 17.0 / max(RX[k], RY[k]) * 1.25
    return ell_pt(k, th0 - 2 * math.pi * p)


@functools.lru_cache(None)
def hachures(k):
    """the engraver's hachures between ring k and ring k+1: short strokes down the slope, heavier to the south-east
    (light from the north-west), as ink"""
    rng = np.random.default_rng(40 + k)
    out = np.zeros((H, W), np.float32)
    n = int(2 * math.pi * max(RX[k], RY[k]) / 7.0)
    for j in range(n):
        th = 2 * math.pi * (j + rng.uniform(-.25, .25)) / n
        if abs((th - NUM_ANG + math.pi) % (2 * math.pi) - math.pi) < .09: continue
        sh = .5 + .5 * math.cos(th - math.radians(45))           # south-east is shade
        if sh < .45 and j % 2: continue
        if sh < .15: continue
        a = ell_pt(k + 1, th); b = ell_pt(k, th)
        a = (a[0] + (b[0] - a[0]) * .18, a[1] + (b[1] - a[1]) * .18); b = (a[0] + (b[0] - a[0]) * .78, a[1] + (b[1] - a[1]) * .78)
        out = np.maximum(out, E.polyline([a, b], .5 + .6 * sh) * (.3 + .6 * sh))
    return out


# ------------------------------------------------------------------ the sheet
def star_ink(cx, cy, r, tw=0.0):
    """the compass star (an eight-pointed rose, half of each point hatched, as engraved): ink, alpha"""
    th = np.arctan2(YY - cy, XX - cx); d = np.hypot(XX - cx, YY - cy)
    rr = np.zeros_like(d)
    for k in range(8):
        a = k * math.pi / 4; L = r * (1.0 + .18 * tw if k % 2 == 0 else .55 + .1 * tw); wd = .2 if k % 2 == 0 else .16
        dth = np.abs((th - a + math.pi) % (2 * math.pi) - math.pi)
        prof = L * np.clip(1 - dth / wd, 0, 1)
        rr = np.maximum(rr, prof)
    inside = d < rr
    half = ((th % (math.pi / 4)) < math.pi / 8)
    hat = E.hatch(np.full((H, W), .8, np.float32), 30, 2.2)
    ink = np.where(inside, np.where(half, .95, hat * .9), 0)
    edge = E.contour(inside, 1.0)
    ink = np.maximum(ink, edge)
    ring = np.abs(d - r * .42) < .8
    ink = np.maximum(ink, ring * .9)
    return np.clip(ink, 0, 1).astype(np.float32), inside | ring | (edge > .2)


@functools.lru_cache(None)
def sheet_base():
    """the blank survey sheet: paper, a ruled double border with a graduated inner rule, the cartouche, the scale"""
    P = np.ones((H, W), np.float32)
    ink = np.zeros((H, W), np.float32)
    for inset, wd in ((12, 1.6), (17, .8)):
        d = np.minimum(np.minimum(XX - inset, W - 1 - inset - XX), np.minimum(YY - inset, H - 1 - inset - YY))
        ink = np.maximum(ink, np.clip(wd / 2 + .5 - np.abs(d), 0, 1))
    # graduation ticks between the rules (every 24 px), as on a plotted sheet
    tick = ((XX.astype(int) % 24) < 1) & ((YY < 17) & (YY > 12) | (YY > H - 18) & (YY < H - 13))
    tick |= ((YY.astype(int) % 24) < 1) & ((XX < 17) & (XX > 12) | (XX > W - 18) & (XX < W - 13))
    ink = np.maximum(ink, tick * .8)
    # the cartouche (top right): the film's own words; no place, no date
    x0, y0, x1, y1 = 772, 26, 940, 98
    box = np.zeros((H, W), np.float32)
    for e, wd in ((0, 1.4), (3, .7)):
        d = np.minimum(np.minimum(XX - (x0 + e), (x1 - e) - XX), np.minimum(YY - (y0 + e), (y1 - e) - YY))
        box = np.maximum(box, np.clip(wd / 2 + .5 - np.abs(d), 0, 1))
    ink = np.maximum(ink, box)
    for s, sz, y, kind in (('SURVEY OF A RISE', 13, 41, 'serif_b'), ('beside a trail', 12, 57, 'serif'),
                           ('contours in feet, every four', 10, 72, 'serif'), ('SHEET  I', 10, 87, 'mono')):
        ink = np.maximum(ink, text_ink(s, sz, kind, italic=(kind == 'serif'), xy=((x0 + x1) / 2, y)))
    # the scale of feet, under the cartouche
    sx0, sx1, sy = 800, 912, 112
    ink = np.maximum(ink, E.polyline([(sx0, sy), (sx1, sy)], 1.2))
    for k in range(5):
        x = sx0 + (sx1 - sx0) * k / 4
        ink = np.maximum(ink, E.polyline([(x, sy - 3), (x, sy + 3)], 1.0))
        if k < 4 and k % 2 == 0: ink[int(sy - 1):int(sy + 2), int(x):int(x + (sx1 - sx0) / 4)] = .85
    ink = np.maximum(ink, text_ink('0      100      200 feet', 9, 'serif', italic=True, xy=((sx0 + sx1) / 2 + 6, sy + 11)))
    P = np.minimum(P, 1 - ink)
    # the star's N
    n = text_ink('N', 13, 'serif_b', xy=(STAR[0], STAR[1] - 52))
    P = np.minimum(P, 1 - n)
    return P


@functools.lru_cache(None)
def star_layer(tw_q):
    ink, al = star_ink(STAR[0], STAR[1], 36, tw_q / 8)
    return ink, al


def star_tw(t):
    """the star's twinkle: slow, irregular (two sines), quantised so its drawing is cached"""
    v = .5 + .3 * math.sin(2 * math.pi * .37 * t) + .2 * math.sin(2 * math.pi * 1.13 * t + 1.0)
    return int(round(max(0, min(1, v)) * 8))


# ------------------------------------------------------------------ the road
def road_top(t):
    """the road's top edge in px at time t (None before the trail); each blow raises it over 3 frames"""
    if t < TRAIL_T - 1e-9: return None
    k = sum(t >= w for w in WIDEN)
    if k == 0: return TOPS[0]
    u = min(1.0, (t - WIDEN[k - 1]) / .125)
    return TOPS[k - 1] + (TOPS[k] - TOPS[k - 1]) * u


@functools.lru_cache(None)
def river_strip():
    return Wd.sea_strip(int(ROAD_BOT - TOPS[-1]) + 4)


@functools.lru_cache(None)
def trail_ink():
    rng = np.random.default_rng(65)
    ink = np.zeros((H, W), np.float32)
    for yb in (472.0, 483.5):
        x = 18.0
        while x < W - 18:
            y = yb + 2.2 * math.sin(x / 61.0) + 1.3 * math.sin(x / 23.0 + yb)
            ink = np.maximum(ink, E.polyline([(x, y), (x + 3.2, y + .2)], 1.5))
            x += 7.5 + rng.uniform(-1, 1)
    return ink


@functools.lru_cache(None)
def cut_ticks(top_q):
    """the cutting's hachures under the road's top edge, where the edge runs inside the hill (inside ring 0)"""
    top = float(top_q)
    ink = np.zeros((H, W), np.float32)
    inside = lambda x: ((x - CX) / RX[0]) ** 2 + ((top - CY) / RY[0]) ** 2 < 1
    x = 20.0
    while x < W - 20:
        if inside(x):
            ink = np.maximum(ink, E.polyline([(x - 2.5, top + 1), (x, top + 9), (x + 2.5, top + 1)], .9))
        x += 7.0
    return ink


def road_layer(P, t, lab):
    top = road_top(t)
    if top is None: return None
    if t < WIDEN[0]:                                  # the trail: a path for feet
        u = smooth(6.5, 6.62, t)
        xe = 18 + (W - 36) * u if u < 1 else W
        band = (YY >= top) & (YY <= TRAIL_BOT) & (XX <= xe)
        ink = trail_ink() * (XX <= xe)
        P[band] = 1.0
        P[:] = np.minimum(P, 1 - ink * .85)
        lab[band & (XX >= 8) & (XX < W - 8)] = 2
        return top
    band = (YY >= top) & (YY <= ROAD_BOT)
    st = river_strip(); off = 600 + int(t * 34) % 2000
    seg = st[:, off:off + W]
    y0 = int(math.floor(top)); rows = int(ROAD_BOT) - y0 + 1
    surf = np.ones((H, W), np.float32)
    surf[y0:y0 + rows] = 1 - (1 - seg[-rows:]) * .36
    P[band] = surf[band]
    edge = E.polyline([(0, top), (W, top)], 1.7) + E.polyline([(0, ROAD_BOT + 1), (W, ROAD_BOT + 1)], 1.2)
    P[:] = np.minimum(P, 1 - np.clip(edge, 0, 1))
    P[:] = np.minimum(P, 1 - cut_ticks(int(round(top))))
    lab[band & (XX >= 8) & (XX < W - 8)] = 2
    return top


# ------------------------------------------------------------------ the traffic
def kind_of(l, i):
    if l < WIDEN[1]: return 'coach', LANES['coach']
    if l < WIDEN[2]: return 'wagon', LANES['wagon']
    if l < WIDEN[3]: return ('trap', 'runabout')[i % 2], 56
    return ('trap', 'runabout')[i % 2], SMALL_H


def vessels(t):
    """[(kind, h, front x px)] on the road at t, from the score's launches and speed"""
    out = []
    for i, l in enumerate(SC['launches']):
        if l > t: continue
        x = -0.05 + SC['speed'] * (t - l)
        if x >= 1.05: continue
        k, h = kind_of(l, i)
        out.append((k, h, x * W + LEAD))
    return out


def traffic_layer(P, t, lab, lane_y=LANE_Y):
    for k, h, fx in vessels(t):
        c, lb = CU.vessel(k, h)
        F.paste(P, c, fx, lane_y, anchor=c.anchor)
        x0 = int(round(fx - c.anchor[0])); y0 = int(round(lane_y - c.anchor[1]))
        xs0, xs1 = max(0, -x0), min(c.w, W - x0)
        if xs1 > xs0:
            sub = lab[y0:y0 + c.h, x0 + xs0:x0 + xs1]
            m = lb[:sub.shape[0], xs0:xs1]
            sub[m] = 4


# ------------------------------------------------------------------ the lot line
def lot_pt(u): return LOT_A[0] + (LOT_B[0] - LOT_A[0]) * u, LOT_A[1] + (LOT_B[1] - LOT_A[1]) * u


@functools.lru_cache(None)
def lot_geom():
    """(ink of the whole dash-dot line, its parameter u per pixel, its label mask)"""
    ax, ay = LOT_A; bx, by = LOT_B
    d, u = E.seg_dist(XX, YY, ax, ay, bx, by)
    L = math.hypot(bx - ax, by - ay); s = u * L
    ph = s % 26.0
    on = (ph < 15) | ((ph > 19) & (ph < 21.5))                    # dash, dot: the property line
    ink = np.clip(1.8 / 2 + .5 - d, 0, 1) * on
    lab = (d < 1.6) & on
    return ink.astype(np.float32), u.astype(np.float32), lab


@functools.lru_cache(None)
def stakes_ink():
    ink = np.zeros((H, W), np.float32); al = np.zeros((H, W), bool)
    for u in STAKES_U:
        x, y = lot_pt(u); d = np.hypot(XX - x, YY - y)
        ring = np.clip(1.4 / 2 + .5 - np.abs(d - 5.0), 0, 1); dot = d < 1.8
        ink = np.maximum(ink, np.maximum(ring, dot * 1.0))
        al |= d < 6.2
    return ink, al


@functools.lru_cache(None)
def straightedge():
    """the steel straightedge the lot line is ruled along (own drawing): lies just under the line, graduated"""
    ax, ay = LOT_A; bx, by = LOT_B; L = math.hypot(bx - ax, by - ay)
    ux, uy = (bx - ax) / L, (by - ay) / L; nx, ny = -uy, ux            # normal pointing down (screen)
    if ny < 0: nx, ny = -nx, -ny
    s = (XX - ax) * ux + (YY - ay) * uy; n = (XX - ax) * nx + (YY - ay) * ny
    m = (s > -30) & (s < L + 30) & (n > 3.5) & (n < 24)
    ink = np.zeros((H, W), np.float32)
    ink[m] = .12
    ink[m & (n < 5)] = .9
    ink[m & (np.abs(n - 23.5) < .6)] = .7
    ticks = m & ((s % 9.0) < 1.0) & (n < 9 + 5 * ((s % 45.0) < 1.0))
    ink[ticks] = .85
    return ink, m


# ------------------------------------------------------------------ the pen
PEN_H = 150
LOT_PEN_DEG = -152.0                                   # for the lot line the pen leans away from the crest


def pen_at(t):
    """(nib x, y, which pen) or None: the pen's path through the scene"""
    if t < 1.0:                                        # poised where the table shot left it, over the first ring
        x0, y0 = ring_tip(0, 0)
        return (x0, y0 - 6 * (1 - smooth(.4, 1.0, t)), 'up')
    for k in range(6):
        a = RINGS[k]; b = a + RING_D
        if a <= t < b: return (*ring_tip(k, smooth(a, b, t)), 'up')
        if k < 5 and b <= t < RINGS[k + 1]:
            u = smooth(b, RINGS[k + 1], t); p0 = ring_tip(k, 1.0); p1 = ring_tip(k + 1, 0.0)
            return (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u - 10 * math.sin(math.pi * u), 'up')
    if t < 5.75:                                       # to the crest, and the dot
        u = smooth(RINGS[5] + RING_D, 5.68, t); p0 = ring_tip(5, 1.0)
        return (p0[0] + (CX - p0[0]) * u, p0[1] + (CY - p0[1]) * u, 'up')
    if t < 5.98:                                       # lifted away fast, up and to the left, off the sheet
        u = smooth(5.75, 5.97, t)
        return (CX + (380 - CX) * u, CY + (-140 - CY) * u, 'up')
    if 24.55 <= t < 25.0:                              # in from the left to the line's end
        u = smooth(24.55, 25.0, t)
        return (-90 + (LOT_A[0] + 90) * u, 470 + (LOT_A[1] - 470) * u, 'lot')
    if 25.0 <= t < 26.0:
        return (*lot_pt(smooth(25.0, 26.0, t)), 'lot')
    if 26.0 <= t < 26.7:
        u = smooth(26.0, 26.7, t)
        return (LOT_B[0] + (1060 - LOT_B[0]) * u, LOT_B[1] + (560 - LOT_B[1]) * u, 'lot')
    return None


@functools.lru_cache(None)
def pen_cut(which):
    return CU.pen(PEN_H, -28.0 if which == 'up' else LOT_PEN_DEG)


# ------------------------------------------------------------------ one frame
def frame(f, with_pen=True, traffic=True):
    """score frame f (0..719) -> (P, label uint8 H x W, tints)"""
    fr = SC['frames'][f]; t = fr['t']
    P = sheet_base().copy()
    lab = np.zeros((H, W), np.uint8)
    # hachures between rings, once the upper ring of the pair is drawn
    for k in range(5):
        a = smooth(RINGS[k + 1] + RING_D - .1, RINGS[k + 1] + RING_D + .4, t)
        if a > 0: P = np.minimum(P, 1 - hachures(k) * a * .75)
    for k in range(6):
        p = fr['rings'][k]
        if p <= 0: continue
        ink, lb, s, num, gap = ring_geom(k)
        vis = s <= p
        P = np.minimum(P, 1 - ink * vis)
        lab[lb & vis] = 20 + k
        na = smooth(RINGS[k] + RING_D - .05, RINGS[k] + RING_D + .2, t)
        if na > 0: P = np.minimum(P, 1 - num * na)
    road_layer(P, t, lab)
    if traffic: traffic_layer(P, t, lab)
    if fr['crest']:
        dot = np.hypot(XX - CX, YY - CY)
        dink = np.clip(4.2 + .5 - dot, 0, 1)
        fig = text_ink(str(CREST_FT), 15, italic=True, xy=(CX + 8, CY - 9), anchor='lm')
        P = np.minimum(P, 1 - np.maximum(dink, fig))
        lab[(dot < 4.6) | (fig > .25)] = 1
    tints = []
    # the lot line
    if fr['lot'] > 0:
        if t < 26.25:
            se, sm = straightedge(); a = smooth(24.95, 25.0, t) * (1 - smooth(26.05, 26.25, t))
            P = np.where(sm, P * (1 - a) + (1 - se) * a, P); lab[sm & (a > .5) & (lab != 1)] = 0
        ink, u, lb = lot_geom(); vis = u <= fr['lot'] + 1e-6
        P = np.minimum(P, 1 - ink * vis)
        lab[lb & vis] = 3
    if fr['staked']:
        sk, sa = stakes_ink()
        P = np.where(sa, np.minimum(1.0, P + .9) , P); P = np.minimum(P, 1 - sk)
        lab[sa] = 3
    # the star, in its patina
    sk_ink, sk_al = star_layer(star_tw(t))
    P = np.where(sk_al, np.minimum(1.0, P), P); P = np.minimum(P, 1 - sk_ink)
    tints.append((sk_al.astype(np.float32) * .85, Wd.PATINA))
    # the pen, over everything; what it covers is not seen, so not labelled
    if with_pen:
        pp = pen_at(t)
        if pp is not None:
            c = pen_cut(pp[2])
            al = F.paste(P, c, pp[0], pp[1])
            lab[al > .5] = 0
    return P.astype(np.float32), lab, tints


def scene_rgb(f):
    P, lab, tints = frame(f)
    Wd.plate_edge(P)
    return Wd.to_rgb(P, 0.0, None, tints), lab
