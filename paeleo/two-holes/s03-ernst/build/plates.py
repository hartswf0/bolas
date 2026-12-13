"""SCION 03 · Ernst. The plates of the page: which found fragment goes where, and the hybrid nouns made of them.

Hybrid nouns (the internal logic each obeys):
  the Sky Saw      = Nasmyth's steam hammer (PSM 1891) + a saint's nimbus + a saw blade (drawn): it strikes upward
  the Control Tower= a lighthouse shaft (drawn) whose lantern is a telephone switchboard of jacks: it gathers
  the Sky Stitcher = Singer's sewing machine (Scientific American 1851) on a heron's legs, with a heron's neck whose
                     beak is the needle: it sews
  the souls        = workmen cut from the steam-hammer plate: the twelve are one standing figure, repeated and mirrored;
                     the thirteenth is the other workman, bent at his labour, from the same plate's other side
  the hook         = a crane hook hung from a chandelier crown (drawn): the Redemption Chandelier's hook
The hole is the motif in changed function: torn (rescue), cut square (broadcast), sewn (scar)."""
import math, numpy as np
from PIL import Image
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
import engrave as E
import fragments as Fg
import stage as S
import common as C

W, H = 960, 540
XX, YY = E.XX, E.YY
_r = np.random.default_rng(1925)
GRAIN = (E.smooth_noise((H, W), 2, _r, 2) * .018 + E.smooth_noise((H, W), 40, _r, 2) * .02).astype(np.float32)
_v = np.hypot((XX - W / 2) / (W * .62), (YY - H / 2) / (H * .62))
VIGNETTE = np.clip(1.02 - .22 * _v ** 3, .75, 1.02).astype(np.float32)
RIVER_TOP = 446
# the plate's edge: a printed rule inset from the sheet, as on a page of a collage novel
PLATE_EDGE = np.ones((H, W), np.float32)
_d = np.minimum(np.minimum(XX - 6, W - 7 - XX), np.minimum(YY - 6, H - 7 - YY))
PLATE_EDGE[np.abs(_d) < .9] = 0.0
PLATE_EDGE[_d < -1] = 1.6                                                       # the white margin of the sheet (clipped to paper)


# ------------------------------------------------------------------ ground
def hill_line():
    xs = [0, 140, 330, 520, 700, 880, 960]; ys = [360, 330, 304, 298, 306, 326, 338]
    return PchipInterpolator(xs, ys)(np.arange(W)).astype(np.float32)


def hill_ink(top):
    """the hill: long lines that follow its swell (closer and heavier toward the river), white light on the crest,
    cross-hatching at the foot, grass ticks on the crest line"""
    rng = np.random.default_rng(11)
    inside = (YY >= top[None, :]) & (YY < RIVER_TOP)
    depth = np.clip((YY - top[None, :]) / (RIVER_TOP - top[None, :] + 1), 0, 1)
    u = depth * 30.0                                                         # one line per unit: lines follow the crest
    ph = u % 1.0; d = np.minimum(ph, 1 - ph) * (RIVER_TOP - top[None, :]) / 30.0
    light = np.clip(.5 + .5 * np.sin(XX / 140.0 + 1.0), 0, 1) * (1 - depth)
    tone = np.clip(.08 + .85 * depth ** 1.6 - .2 * light, .04, 1)
    ink = np.clip(tone * 2.0 / 2 + .5 - d, 0, 1)
    cross = E.hatch(np.clip(depth - .72, 0, 1) * 2.2, 62, 4.2)
    ink = np.maximum(ink, cross)
    ticks = np.zeros((H, W), np.float32)
    for x in range(0, W, 2):
        if rng.random() < .3:
            y = top[x] + rng.uniform(0, 5); L = rng.uniform(2, 6)
            ticks = np.maximum(ticks, E.polyline([(x, y), (x + rng.uniform(-2, 2), y - L)], .8))
    crest = E.polyline(np.stack([np.arange(W), top], 1)[::4], 1.5)
    ink = np.maximum(ink * inside, np.maximum(ticks, crest))
    return ink.astype(np.float32), inside | (crest > .3) | (ticks > .3)


# ------------------------------------------------------------------ sky and the beyonds
def sky():
    """the engraver's sky: ruled lines, heavy at the zenith and thinning to bare paper at the horizon; long cloud banks
    are left as paper where the lines break off (own drawing in the manner of a wood-engraved sky; no contour)"""
    rng = np.random.default_rng(3)
    n = ndimage.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (9, 60))
    n = (n - n.mean()) / (n.std() + 1e-6)
    base = 1.9 * np.clip(1 - YY / 290.0, 0, 1) ** 1.3 + .35
    bank = np.clip((n - .3) * 2.5, 0, 1) * np.clip(YY / 120.0, 0, 1)            # banks of cloud lower down
    w = base * (1 - .85 * bank)
    return E.ruled(np.clip(w, 0, 2.6), 3.0).astype(np.float32)


def beyond1():
    """what the torn hole shows: a radiant empyrean, rings of tiny figures round a white centre (drawn, after the
    concentric heavens of the Paradiso plates); found plate used if present in sources/"""
    P = np.ones((H, W), np.float32)
    cx, cy = S.HOLE1['cx'], S.HOLE1['cy'] + 10
    r = np.hypot((XX - cx) / 1.25, YY - cy); a = np.arctan2(YY - cy, XX - cx)
    if Fg.have('dore_paradiso31'):
        c = Fg.cut('dore_paradiso31', PL_BOX['dore_paradiso31'], height=300, mode='rect', lo=6, hi=99.0, gamma=.9)
        Pc = np.ones((H, W), np.float32); Fg.paste(Pc, c, cx, cy + 6); return Pc
    # the other side of the sky is night: a star-plate (drawn after the astronomical plates: ruled black, white stars)
    rng = np.random.default_rng(9)
    night = np.maximum(E.ruled(np.full((H, W), 2.5, np.float32), 3.0), E.hatch(np.full((H, W), .55, np.float32), 90, 3.0))
    P = 1 - night * .97
    glow = np.exp(-(r / 70) ** 2)                                           # a milky light toward the centre
    P = np.maximum(P, glow * .55 * (E.hatch(np.full((H, W), .5, np.float32), 0, 2.0) < .5))
    for k in range(160):
        sx_, sy_ = rng.normal(cx, 110), rng.normal(cy, 60); m_ = rng.uniform(.6, 2.6)
        d = np.hypot(XX - sx_, YY - sy_)
        P = np.where(d < m_, 1.0, P)
        if m_ > 2.0:                                                        # the bright ones have engraved rays
            for ang in (0, 90, 45, 135):
                th = math.radians(ang); L = m_ * 3.2
                seg = E.polyline([(sx_ - math.cos(th) * L, sy_ - math.sin(th) * L), (sx_ + math.cos(th) * L, sy_ + math.sin(th) * L)], .9)
                P = np.maximum(P, seg)
    return P.astype(np.float32)


def beyond2():
    """what the square hole shows: the Superstructure's works, a wall of switchboard jacks with cords (drawn after
    the PSM telephone-switchboard plates); found plate used if present"""
    x0, y0 = S.HOLE2['cx'] - S.HOLE2['half'], S.HOLE2['cy'] - S.HOLE2['half']
    if Fg.have('switchboard'):
        c = Fg.cut('switchboard', PL_BOX['switchboard'], height=2 * S.HOLE2['half'] + 10, mode='rect')
        Pc = np.ones((H, W), np.float32); Fg.paste(Pc, c, S.HOLE2['cx'], S.HOLE2['cy']); return Pc
    lx, ly = XX - x0, YY - y0
    dark = np.maximum(E.hatch(np.full((H, W), .75), 0, 2.6), E.hatch(np.full((H, W), .6), 90, 2.8))
    jx, jy = (lx % 10) - 5, (ly % 11) - 5.5
    jack = np.hypot(jx, jy) < 2.6
    ring = np.abs(np.hypot(jx, jy) - 2.6) < .7
    P = 1 - dark
    P[jack] = .95; P[ring] = .1
    for k in range(9):                                                     # cords hanging between jacks
        ax, ay = x0 + 5 + 10 * ((k * 3) % 8), y0 + 5 + 11 * (k % 6)
        bx, by = x0 + 5 + 10 * ((k * 5 + 2) % 8), y0 + 5 + 11 * ((k + 3) % 7)
        pts = E.bezier((ax, ay), (ax, ay + 25), (bx, by + 25), (bx, by), 20)
        P = np.minimum(P, 1 - E.polyline(pts, 1.3) * .9)
    return P.astype(np.float32)


PL_BOX = {'dore_paradiso31': (110, 190, 690, 650)}


# ------------------------------------------------------------------ the square: knife, flap, scar
def knife_line(P, dt, rect):
    x0, y0, x1, y1 = rect; per = 4 * (x1 - x0)
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    prog = np.clip(dt / .3, 0, 1) * per
    path = []; acc = 0
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        L = math.hypot(bx - ax, by - ay)
        if acc + L <= prog: path.append(((ax, ay), (bx, by)))
        elif acc < prog: u = (prog - acc) / L; path.append(((ax, ay), (ax + u * (bx - ax), ay + u * (by - ay))))
        acc += L
    for a, b in path:
        P[:] = np.minimum(P, 1 - E.polyline([a, b], 1.4) * .95)
    if 0 <= dt < .3 and path:                                                  # the knife point: a bright nick
        b = path[-1][1]; m = np.hypot(XX - b[0], YY - b[1]) < 3; P[m] = 1.0


def prick(P, t, rect, t0, t1):
    """after the unison the square is marked out first, pricked like a tailor's pattern, before the knife: the cut is
    caused, not sudden"""
    x0, y0, x1, y1 = rect; per = 4 * (x1 - x0); u = np.clip((t - t0) / (t1 - t0), 0, 1)
    n = int(u * per / 5)
    for k in range(n):
        d = k * 5; side_ = d // (x1 - x0); r = d % (x1 - x0)
        x, y = [(x0 + r, y0), (x1, y0 + r), (x1 - r, y1), (x0, y1 - r)][min(side_, 3)]
        m = np.hypot(XX[y - 3:y + 4, x - 3:x + 4] - x, YY[y - 3:y + 4, x - 3:x + 4] - y) < 1.1
        P[y - 3:y + 4, x - 3:x + 4][m] = .1


def flap(P, rect, sky_patch):
    """the cut square of sky, hinged at its lower edge, folded back into the hole: seen foreshortened and in shadow"""
    x0, y0, x1, y1 = rect
    h = y1 - y0
    if h <= 0: return
    full = sky_patch.shape[0]
    rows = np.clip((np.arange(h) * full / max(h, 1)).astype(int), 0, full - 1)
    sq = sky_patch[rows][:, :x1 - x0]
    P[y0:y1, x0:x1] = (1 - np.clip(sq * 1.3 + .25, 0, 1)) * .8
    P[y0:y0 + 1, x0:x1] = .05


def scar(P, rect, stitches, t):
    """the sewn hole: the cut outline stays, and each of the five stitches stays: a suture across the square with its
    two punctures; the third function of the hole (a scar)"""
    x0, y0, x1, y1 = rect; side = x1 - x0
    for a_, b_ in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        P[:] = np.minimum(P, 1 - E.polyline([a_, b_], 1.1) * .9)              # the cut stays: a hairline round the square
    for k in range(stitches):
        yb = y1 - side * (k + 1) / 5 + side / 10                            # the middle of the band this stitch closed
        P[:] = np.minimum(P, 1 - E.polyline([(x0 - 5, yb + 3), (x1 + 5, yb - 3)], 2.0))
        for xe, ye in ((x0 - 5, yb + 3), (x1 + 5, yb - 3)):
            P[:] = np.minimum(P, 1 - (np.hypot(XX - xe, YY - ye) < 2.2).astype(np.float32))
            P[:] = np.minimum(P, 1 - E.polyline([(xe - 3, ye - 4), (xe + 3, ye + 4)], 1.0))


# ------------------------------------------------------------------ the line, the voice, the threads, the hook
LINE_TOP = S.HOLE2['cy'] - S.HOLE2['half'] + 6
HOOK_H = 40
LINE_END = S.HOOK_STOP_BOT - HOOK_H + 6
KNOT_Y = 150
G_FALL = 2600.0


def hook_cut():
    """the Redemption Chandelier's hook: a chandelier crown (three scrolled arms, candle cups) over a crane hook (drawn)"""
    w, h = 50, HOOK_H + 4; ink = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); cx = w / 2
    def stroke(pts, wd):
        pts = np.asarray(pts, np.float32); best = np.full((h, w), 1e9, np.float32)
        for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
            d, _ = E.seg_dist(xx, yy, ax, ay, bx, by); best = np.minimum(best, d)
        return np.clip(wd / 2 + .5 - best, 0, 1)
    ink = np.maximum(ink, stroke([(cx, 0), (cx, 10)], 2.2))
    for s_ in (-1, 1):                                                         # scrolled arms
        th = np.linspace(0, math.pi * 1.3, 18)
        arm = [(cx + s_ * (4 + 15 * u / math.pi), 10 + 5 * math.sin(u)) for u in th]
        ink = np.maximum(ink, stroke(arm, 1.6))
        ink = np.maximum(ink, stroke([(cx + s_ * 21, 7), (cx + s_ * 21, 2)], 3.5))     # candle cup
    ink = np.maximum(ink, stroke([(cx - 6, 11), (cx + 6, 11)], 2.5))
    th = np.linspace(-.2, math.pi * 1.15, 30)                                  # the hook: shank then a J, thick
    jj = [(cx, 12), (cx, 22)] + [(cx - 8 + 8 * math.cos(u), 30 + 8 * math.sin(u)) for u in th[::-1]][::-1][:0]
    J = [(cx, 12), (cx, 24)] + [(cx - 7 + 7 * math.cos(-u), 31 - 7 * math.sin(-u)) for u in np.linspace(0, math.pi * 1.2, 24)]
    ink = np.maximum(ink, stroke(J, 4.2))
    hl = stroke(J, 1.2)                                                         # a white highlight down the hook
    ink = np.clip(ink - .6 * hl * (xx > cx - 3), 0, 1)
    alpha = np.clip(ndimage.gaussian_filter(ink, .6) * 3, 0, 1)
    c = Fg.Cut(ink, alpha, (cx, 0)); return c


HOOK = hook_cut()


def line_hook(P, fr, t, HILL):
    """draws the line from the square hole, the voice travelling down it, the threads to the twelve, the hook.
    Returns {label: mask} (unmasked by the hill; the caller removes what the hill hides)."""
    out = {}
    if fr['line'] <= 0 and not fr['hook_present']: return out
    t_cut = sc_stitch5 = C.ev(SC, 'stitch_5')
    drop = 0.0; slack = 0.0
    if t > t_cut:
        slack = min(1, (t - t_cut) / .12)
        tf = max(0, t - t_cut - .08); drop = .5 * G_FALL * tf * tf
    full_len = LINE_END - LINE_TOP
    y_end = LINE_TOP + full_len * (fr['line'] if t < t_cut else 1.0)
    ys = np.linspace(LINE_TOP, y_end, 60)
    xs = S.LINE_X + slack * 9 * np.sin((ys - LINE_TOP) / 23 + t * 9) * ((ys - LINE_TOP) / full_len)
    pts = np.stack([xs, ys + drop], 1)
    ink = E.polyline(pts, 2.0)
    # twist of the cord: little diagonal ticks along it
    for y in range(int(LINE_TOP), int(y_end), 6):
        x = S.LINE_X + slack * 9 * math.sin((y - LINE_TOP) / 23 + t * 9) * ((y - LINE_TOP) / full_len)
        ink = np.maximum(ink, E.polyline([(x - 2, y + drop - 1.5), (x + 2, y + drop + 1.5)], .9))
    lab_line = E.polyline(pts, 4.0) > .3
    # the voice: knots of sound travelling down the line, one every 2 s (the voice's 0.5 Hz), only while it sounds
    if fr['voice']:
        v0 = C.ev(SC, 'line_down')
        for k in range(8):
            u = ((t - v0) * SC['voice_hz'] - k * .25) % 1.0                     # four knots on the line at once, 0.5 s apart
            yk = LINE_TOP + u * (y_end - LINE_TOP)
            if LINE_TOP + 4 < yk < y_end - 4:
                r_ = 3.2 + 1.2 * math.sin(2 * math.pi * u)
                m = np.abs(np.hypot((XX - S.LINE_X) / 1.0, (YY - yk) / 1.6) - r_) < .8
                ink = np.maximum(ink, m.astype(np.float32))
    # the threads: from a knot on the line to each of the twelve, while they are held
    t_line = C.ev(SC, 'line_down')
    if t >= t_line + .4:
        for i in range(12):
            s = fr['souls'][i]
            if not s['visible'] or s['state'] not in ('LOCKED', 'RELEASED'): continue
            p = S.soul_xy(fr, i)
            if s['state'] == 'RELEASED' and t > t_cut + .02: continue                # cut with the line
            g = np.clip((t - (t_line + .4 + .08 * i)) / .35, 0, 1)
            if g <= 0: continue
            kx, ky = S.LINE_X, KNOT_Y
            hx, hy = p[0], p[1] - S.SOUL_H / 2 + 2
            ex, ey = kx + (hx - kx) * g, ky + (hy - ky) * g
            sag = 10 * (1 - g)
            th = E.polyline(E.bezier((kx, ky), (kx + (ex - kx) * .3, ky + sag), (kx + (ex - kx) * .7, ey + sag), (ex, ey), 12), .6)
            ink = np.maximum(ink, th * .7)
            lab_line |= E.polyline(E.bezier((kx, ky), (kx + (ex - kx) * .3, ky + sag), (kx + (ex - kx) * .7, ey + sag), (ex, ey), 12), 2.6) > .3
        if any(fr['souls'][i]['state'] == 'LOCKED' for i in range(12)) and t < t_cut + .02:
            m = np.hypot(XX - S.LINE_X, YY - KNOT_Y) < 3.5; ink = np.maximum(ink, m.astype(np.float32))
    vis = ~HILL
    P[:] = np.minimum(P, 1 - ink * vis)
    out[C.LINE] = lab_line
    if fr['hook_present']:
        u = np.clip((t - C.ev(SC, 'hook_down')) / (C.ev(SC, 'hook_stops') - C.ev(SC, 'hook_down')), 0, 1)
        depth = u ** 1.3                                                        # it pays out faster and faster, then stops dead
        top = LINE_TOP + 6 + depth * (S.HOOK_STOP_BOT - HOOK_H - LINE_TOP - 6)
        hx = S.LINE_X + (slack * 9 * math.sin((top - LINE_TOP) / 23 + t * 9) * ((top - LINE_TOP) / full_len))
        Ph = np.ones((H, W), np.float32)
        a = Fg.paste(Ph, HOOK, hx, top + drop)
        a = a * vis
        P[:] = P * (1 - a) + Ph * a
        out[C.HOOK] = a > .4
    return out


SC = C.score()


# ------------------------------------------------------------------ the Saw (steam hammer + nimbus + saw blade)
SAW_PIVOT = None


def saw_frame():
    """Nasmyth's hammer, its housing cut from the plate (the workmen are cut away: they become souls), with a nimbus"""
    c = Fg.cut('nasmyth_hammer', (520, 20, 1450, 1700), height=S.SAW['base'] - S.SAW['top'] - 10, mode='fill', close=2)
    return c


def saw_blade(P, lab, fr, t):
    """the blade: rests low; at each stroke the hammer drives it up into the sky's torn edge"""
    b = fr['saw_blade']
    px, py = SAW_RAM
    o_eff = max(fr['hole1_open'], .3)                                          # it bites the hole's edge where the edge now is
    tx = S.HOLE1['cx'] - S.HOLE1['rx'] * .86 * o_eff; ty = S.HOLE1['cy'] + S.HOLE1['ry'] * .3 * o_eff
    d = math.hypot(tx - px, ty - py); ux, uy = (tx - px) / d, (ty - py) / d; nx, ny = -uy, ux
    L = d - 46 * (1 - b)                                                        # retracted 46 px at rest
    tipx, tipy = px + ux * L, py + uy * L
    base_w, tip_w = 15.0, 8.0
    from PIL import ImageDraw
    # a broad saw: blade with a straight back, teeth along its upper edge pointing toward the sky
    n_t = int(L / 7)
    edge = []
    for k in range(n_t + 1):
        u = k / max(n_t, 1); wv = base_w + (tip_w - base_w) * u
        x, y = px + ux * L * u, py + uy * L * u
        edge.append((x + nx * wv, y + ny * wv))
        if k < n_t:
            u2 = (k + .5) / n_t; w2 = base_w + (tip_w - base_w) * u2 + 5
            edge.append((px + ux * L * u2 + nx * w2 + ux * 2.5, py + uy * L * u2 + ny * w2 + uy * 2.5))
    poly = [(px - nx * 1, py - ny * 1)] + edge + [(tipx - nx * 1, tipy - ny * 1)]
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(poly, 255)
    m = np.asarray(im) > 0
    u = (XX - px) * ux + (YY - py) * uy; v = (XX - px) * nx + (YY - py) * ny
    steel = E.hatch(np.clip(.12 + .25 * (1 - v / base_w), 0, 1), math.degrees(math.atan2(uy, ux)), 2.6)
    ink = np.where(m, steel, 0)
    ink = np.maximum(ink, E.contour(m, 1.0))
    sheen = (np.abs(v - 5) < 1.2) & m; ink[sheen] = 0
    # the handle that the hammer's ram drives: a dark block
    hb = (np.abs(u + 8) < 9) & (np.abs(v - 6) < 9)
    ink[hb] = np.maximum(ink[hb], E.hatch(np.full((H, W), .8, np.float32), 30, 2.4)[hb]); m |= hb
    ink = np.maximum(ink, E.contour(hb, 1.0))
    P[m] = (1 - ink)[m]
    lab[m] = C.SAW
    # the stroke throws scraps of sky: white and black flecks from the torn edge
    for k, ts in enumerate(SC['strokes']):
        dt = t - ts
        if 0 <= dt < .35:
            r = np.random.default_rng(100 + k)
            for j in range(10):
                ang = r.uniform(-2.6, .4); sp = r.uniform(60, 180)
                fx = tx + math.cos(ang) * sp * dt; fy = ty + math.sin(ang) * sp * dt + 220 * dt * dt
                mm = np.hypot(XX - fx, YY - fy) < r.uniform(1.2, 2.4)
                P[mm] = 1.0 if j % 2 else .1


SAW_RAM = (S.SAW['x'] + 12, 232)
SAW_TARGET = None


# ------------------------------------------------------------------ the Stitcher (Singer machine on heron legs, heron neck)
STITCH_BODY_TOP = None


def stitcher_body():
    return Fg.cut('singer_1851', (10, 0, 500, 500), width=132, mode='fill', close=2)


def stitcher_neck(P, lab, fr, t):
    """the heron neck: folded in an S while idle; at the reach it unfolds to the square hole's seam; the beak is the needle"""
    reach = fr['stitcher_reach']
    bx, by = NECK_BASE
    x0, y0 = S.HOLE2['cx'] - S.HOLE2['half'], S.HOLE2['cy'] - S.HOLE2['half']; side = 2 * S.HOLE2['half']
    rest_head = (bx + 22, by - 8)                                            # folded, as a heron rests: head sunk on its shoulders
    look_head = (bx - 26, by + 2)                                            # it lowers its head toward the thirteenth
    seam = y0 + side * fr['hole2_open'] if fr['hole2_open'] > 0 else y0 + 4
    jab = 0.0
    for ts in SC['stitches']:
        dt = t - ts
        if -.12 < dt < .12: jab = max(jab, 1 - abs(dt) / .12)
    reach_head = (x0 + side + 18 - 22 * jab, seam - 2)
    t_r = C.ev(SC, 'stitcher_reaches')
    if t < t_r: Lk = S.ease((t - (t_r - 1.3)) / .7)                        # attention: it looks at the one who will not lock
    else: Lk = 1 - S.ease((t - 25.2) / 1.0)
    st_x = rest_head[0] + (look_head[0] - rest_head[0]) * Lk; st_y = rest_head[1] + (look_head[1] - rest_head[1]) * Lk
    e = 1 - (1 - reach) ** 8                                                   # the neck shoots up, then settles
    hx = st_x + (reach_head[0] - st_x) * e; hy = st_y + (reach_head[1] - st_y) * e
    t13 = S.STATION13; ldx, ldy = t13[0] - look_head[0], t13[1] - look_head[1]; ln = math.hypot(ldx, ldy)
    bdx = .3 + (ldx / ln - .3) * Lk; bdy = -1 + (ldy / ln + 1) * Lk                # beak: up at rest, at the thirteenth while looking
    bdx = bdx + (-1 - bdx) * e; bdy = bdy + (0 - bdy) * e                     # and into the seam when it sews
    # S-curve control points; extended it straightens toward the target
    c1 = (bx - 30 * (1 - e) - 10 * e, by - 25 - 140 * e ** .5)
    c2 = (hx + 35 * (1 - e) + 60 * e, hy + 30 * (1 - e) - 50 * e)
    pts = E.bezier((bx, by), c1, c2, (hx, hy), 50)
    m = np.zeros((H, W), bool); wds = []
    for k in range(len(pts) - 1):
        wd = 9.0 - 4.5 * k / len(pts); wds.append(wd)
        seg = E.polyline(pts[k:k + 2], wd); m |= seg > .45
    # feathered neck: white, with a dark contour, a dark stripe down its front and short feather ticks
    edge = E.contour(m, 1.2)
    stripe = E.polyline(pts[4:-6] + np.array([0, 1.5]), 1.6) * .9
    ticks = np.zeros((H, W), np.float32)
    for k in range(2, len(pts) - 4, 2):
        (ax, ay), (bx2, by2) = pts[k], pts[k + 1]; tx_, ty_ = bx2 - ax, by2 - ay; tn = math.hypot(tx_, ty_) + 1e-6
        nx_, ny_ = -ty_ / tn, tx_ / tn; w_ = wds[k] * .45
        ticks = np.maximum(ticks, E.polyline([(ax + nx_ * w_, ay + ny_ * w_), (ax + nx_ * w_ * .2 + tx_ / tn * 3, ay + ny_ * w_ * .2 + ty_ / tn * 3)], .8))
    ink = np.maximum(edge, np.maximum(stripe, ticks * .8)) * m
    # the head: an eye, a crest plume, and the beak, which is a needle threaded from the machine's spool
    dx, dy = bdx, bdy
    hd = np.hypot((XX - hx) / 1.25, YY - hy) < 6.5
    ink = np.maximum(ink, E.contour(hd, 1.0)); m |= hd
    eye = np.hypot(XX - hx + 1, YY - hy + 1.5) < 1.3; ink[eye] = 1
    plume = np.maximum(E.polyline([(hx + 3, hy - 4), (hx + 18, hy - 10), (hx + 28, hy - 8)], 1.6), E.polyline([(hx + 3, hy - 2), (hx + 16, hy - 5), (hx + 24, hy - 2)], 1.0)); ink = np.maximum(ink, plume)
    nd = math.hypot(dx, dy); dx, dy = dx / nd, dy / nd
    beak = E.polyline([(hx + dx * 5, hy + dy * 5), (hx + dx * 16, hy + dy * 16)], 3.4)
    needle = E.polyline([(hx + dx * 16, hy + dy * 16), (hx + dx * 30, hy + dy * 30)], 1.2)
    ink = np.maximum(ink, np.maximum(beak, needle)); m |= (beak > .4) | (needle > .4)
    thread = E.polyline(E.bezier(SPOOL, (SPOOL[0] - 10, SPOOL[1] - 30), (hx + 20, hy + 6), (hx + dx * 26, hy + dy * 26), 24), .7)
    ink = np.maximum(ink, thread * .8)
    P[m] = (1 - ink)[m]
    P[:] = np.minimum(P, 1 - thread * .8)
    lab[m] = C.STITCHER


NECK_BASE = None
SPOOL = None


# ------------------------------------------------------------------ the Control Tower (lighthouse shaft + switchboard lantern)
def control_tower(P, A, L):
    x, base, top = S.TOWER['x'], S.TOWER['base'], S.TOWER['top']
    from PIL import ImageDraw
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    d.polygon([(x - 22, base), (x + 22, base), (x + 13, top + 40), (x - 13, top + 40)], 255)     # the shaft
    d.rectangle([x - 20, top + 34, x + 20, top + 40], 255)                                       # gallery
    d.rectangle([x - 15, top + 4, x + 15, top + 34], 255)                                        # the lantern: a switchboard
    d.polygon([(x - 18, top + 4), (x, top - 10), (x + 18, top + 4)], 255)                         # cap
    m = np.asarray(im) > 0
    shade = np.clip((XX - (x - 22)) / 44, 0, 1)
    ink = E.hatch(.15 + .6 * shade, 0, 3.0) * m
    ink = np.maximum(ink, E.hatch(np.clip(shade - .55, 0, 1) * 2, 90, 3.0) * m)
    lant = (YY > top + 4) & (YY < top + 34) & (np.abs(XX - x) < 15)
    jx, jy = ((XX - x + 15) % 6) - 3, ((YY - top - 4) % 6) - 3
    ink[lant] = np.where(np.hypot(jx, jy)[lant] < 1.6, 1.0, .25)
    for k in range(5):                                                       # the courses of stone
        yk = top + 40 + (base - top - 40) * (k + 1) / 6
        ink = np.maximum(ink, E.polyline([(x - 20, yk), (x + 20, yk)], 1.0) * m)
    ink = np.maximum(ink, E.contour(m, 1.2))
    for k in range(5):                                                       # the window slits
        yk = top + 60 + k * 26
        mm = (np.abs(XX - x) < 2) & (np.abs(YY - yk) < 5); ink[mm] = 1
    P[m] = (1 - ink)[m]; A[m] = 1; L[m] = C.TOWER


# ------------------------------------------------------------------ the static front: hill, tower, Saw frame, Stitcher body
def static_front(top):
    global SAW_TARGET, NECK_BASE, SPOOL
    P = np.ones((H, W), np.float32); A = np.zeros((H, W), np.float32); L = np.zeros((H, W), np.uint8)
    hk, hm = hill_ink(top)
    P[hm] = 1 - hk[hm]; A[hm] = 1
    # the Saw: the hammer's housing, standing on the hill
    sf = saw_frame()
    base_y = top[S.SAW['x']] + 8
    a = Fg.paste(P, sf, S.SAW['x'], base_y, anchor=(sf.w / 2, sf.h))
    A = np.maximum(A, a); L[a > .5] = C.SAW
    # its nimbus: engraved rays round the cylinder head, the saint in the machine
    cyl_top = base_y - sf.h + 3; hx = S.SAW['x'] - sf.w * .124; hy = cyl_top - 30      # the nimbus round the saints' heads
    r = np.hypot(XX - hx, YY - hy); ang = np.arctan2(YY - hy, XX - hx)
    ray = ((np.sin(ang * 36) > .6) & (r > 16) & (r < 34)) | (np.abs(r - 15) < .8) | (np.abs(r - 34) < .6)
    behind = ray & (a < .5)
    P[behind] = np.minimum(P[behind], .15); A[behind] = 1; L[behind] = C.SAW
    if Fg.have('dore_paradiso31'):                                             # the saint: Dante and Beatrice, cut from the plate
        st_ = Fg.cut('dore_paradiso31', (386, 700, 456, 824), height=46, poly=FIG_PILGRIMS, lo=1, hi=99, gamma=1.0)   # the hole shows
        a2 = Fg.paste(P, st_, hx, cyl_top + 4, anchor=(st_.w / 2, st_.h))
        A = np.maximum(A, a2); L[a2 > .5] = C.SAW
    SAW_TARGET = (S.HOLE1['cx'] - S.HOLE1['rx'] * .62, S.HOLE1['cy'] + S.HOLE1['ry'] * .62)
    globals()['SAW_RAM'] = (S.SAW['x'] + 10, base_y - sf.h * .3)
    # the Control Tower
    tA = np.zeros((H, W), np.float32); tP = np.ones((H, W), np.float32); tL = np.zeros((H, W), np.uint8)
    control_tower(tP, tA, tL); m = tA > 0; P[m] = tP[m]; A[m] = 1; L[m] = C.TOWER
    # the Stitcher: heron legs (drawn) under Singer's machine (found)
    body = stitcher_body()
    gx = S.STITCHER['x']; ground = top[gx] + 6
    legs_top = ground - 52
    legs = np.zeros((H, W), np.float32)
    for dx_ in (-18, 14):
        knee = (gx + dx_ + 6, ground - 26)
        legs = np.maximum(legs, E.polyline([(gx + dx_, legs_top), knee, (gx + dx_ - 2, ground)], 2.4))
        for tdx in (-7, 0, 7):                                                # toes
            legs = np.maximum(legs, E.polyline([(gx + dx_ - 2, ground), (gx + dx_ - 2 + tdx, ground + 3)], 1.4))
    lm = legs > .3; P[lm] = np.minimum(P[lm], 1 - legs[lm]); A[lm] = 1; L[lm] = C.STITCHER
    a = Fg.paste(P, body, gx, legs_top + 6, anchor=(body.w / 2, body.h))
    A = np.maximum(A, a); L[a > .5] = C.STITCHER
    NECK_BASE = (gx - body.w * .34, legs_top - body.h * .78)
    SPOOL = (gx - body.w * .42, legs_top - body.h * .88)
    return P, A, L


# ------------------------------------------------------------------ the river and the cars
SEA = None


def river(P, t):
    """the Mechanical River: a strip of Doré's moonlit sea (Rime of the Ancient Mariner, 1876) pasted three times,
    mirrored at each join, sliding under the cars; after 28 s it races"""
    global SEA
    y0 = RIVER_TOP; hh = H - y0
    if SEA is None:
        if Fg.have('dore_mariner_lonely'):
            # two strips of the same sea, joined by feathered seams (the join is hidden: water on water)
            ta = 1 - Fg.cut('dore_mariner_lonely', (322, 398, 592, 484), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62).ink
            tb = 1 - Fg.cut('dore_mariner_lonely', (330, 300, 600, 386), height=hh, mode='rect', lo=1, hi=99.6, gamma=.62).ink
            ov = 48; ramp = np.linspace(0, 1, ov)[None, :]
            pieces = [ta, tb] * 6; strip = pieces[0]
            for q in pieces[1:]:
                strip = np.concatenate([strip[:, :-ov], strip[:, -ov:] * (1 - ramp) + q[:, :ov] * ramp, q[:, ov:]], 1)
            SEA = strip.astype(np.float32)
        else:
            ys = YY[y0:, :]; xs = XX[y0:, :]
            SEA = 1 - E.ruled(np.clip(.5 + 1.4 * (ys - y0) / hh, 0, 2.4), 3.2)
            SEA = np.tile(SEA, (1, 3))
    sh = 9 * t if t < 28 else 9 * 28 + 9 * (t - 28) + 90 * (t - 28) ** 2
    period = 2 * (ta_w := (SEA.shape[1] + 11 * 48) // 12) - 2 * 48
    off = period + int(sh) % max(1, period)                                  # never the first piece: every join is feathered
    P[y0:, :] = SEA[:, off:off + W]
    bank = E.polyline([(0, y0), (W, y0)], 1.8)[y0:, :]
    P[y0:, :] = np.minimum(P[y0:, :], 1 - bank)


def cars():
    """thirteen vehicles nose to tail (drawn: a closed carriage on wheels, in the engraved manner)"""
    out = []
    for i in range(13):
        out.append(_carriage(i))
    return out


def _carriage(i):
    """a closed carriage drawn at 4x in the engraver's manner and reduced: varnished lower panel (dense hatching),
    glazed upper panel, a lamp, wheels with spokes; the thirteen are one drawing repeated, as a catalogue repeats"""
    from PIL import ImageDraw
    k = 4; w, h = 62, 40; Wk, Hk = w * k, h * k
    m = Image.new('L', (Wk, Hk), 0); dm = ImageDraw.Draw(m)
    ink = Image.new('L', (Wk, Hk), 0); di = ImageDraw.Draw(ink)
    body = [(14, 30), (Wk - 18, 30), (Wk - 10, 60), (Wk - 14, 112), (Wk - 40, 122), (40, 122), (12, 112), (8, 60)]
    dm.polygon(body, 255); di.polygon(body, outline=255, width=5)
    for y in range(66, 120, 5): di.line([(8, y), (Wk - 10, y)], 255, 3)                     # the dark lower panel
    for y in range(36, 64, 9): di.line([(12, y), (Wk - 12, y)], 255, 2)                      # lighter upper panel
    for x0 in (26, 92, 158):                                                                   # glazed windows
        dm.rectangle([x0, 38, x0 + 52, 62], 255); di.rectangle([x0, 38, x0 + 52, 62], fill=0, outline=255, width=4)
        di.line([(x0 + 8, 60), (x0 + 22, 40)], 255, 2)
    di.line([(12, 64), (Wk - 12, 64)], 255, 6)
    di.rectangle([20, 18, Wk - 24, 30], fill=0, outline=255, width=4); dm.rectangle([20, 18, Wk - 24, 30], 255)   # roof rail
    for x in range(30, Wk - 30, 14): di.line([(x, 18), (x, 30)], 255, 2)
    for cx, r in ((52, 30), (Wk - 52, 30)):                                                    # wheels
        cy = Hk - r - 2
        dm.ellipse([cx - r, cy - r, cx + r, cy + r], 255); di.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0, outline=255, width=6)
        for a in range(0, 360, 30):
            th = math.radians(a); di.line([(cx, cy), (cx + math.cos(th) * r, cy + math.sin(th) * r)], 255, 3)
        di.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], 255)
    dm.rectangle([Wk - 12, 44, Wk - 2, 60], 255); di.rectangle([Wk - 12, 44, Wk - 2, 60], fill=0, outline=255, width=3)   # lamp
    I = np.asarray(ink.resize((w, h), Image.LANCZOS), np.float32) / 255
    A = np.asarray(m.resize((w, h), Image.LANCZOS), np.float32) / 255
    A = np.clip(A * 1.4, 0, 1); I = np.clip(I * 1.25, 0, 1)
    if i % 2: I, A = I[:, ::-1], A[:, ::-1]
    return Fg.Cut(I, A, (w / 2, h / 2))


# ------------------------------------------------------------------ the souls
FIG_STAND = [(290, 928), (330, 930), (350, 950), (352, 985), (345, 1000), (372, 1030), (385, 1080), (395, 1130), (400, 1160),
             (390, 1172), (372, 1200), (380, 1300), (395, 1420), (400, 1480), (390, 1500), (335, 1500), (320, 1470), (312, 1400),
             (303, 1470), (300, 1500), (255, 1500), (260, 1450), (265, 1300), (270, 1200), (245, 1190), (240, 1140), (245, 1060),
             (262, 1020), (285, 1000), (280, 960)]
FIG_BENT = [(1450, 1250), (1490, 1238), (1520, 1255), (1540, 1300), (1580, 1305), (1620, 1340), (1650, 1400), (1660, 1450),
            (1650, 1480), (1640, 1520), (1650, 1580), (1670, 1620), (1700, 1660), (1710, 1690), (1660, 1695), (1640, 1680),
            (1600, 1640), (1540, 1640), (1520, 1690), (1470, 1695), (1460, 1680), (1475, 1640), (1480, 1560), (1500, 1510),
            (1460, 1495), (1440, 1480), (1450, 1440), (1470, 1390), (1480, 1340), (1455, 1310), (1440, 1280)]


FIG_MARINER = [(140, 160), (160, 158), (170, 180), (185, 240), (205, 232), (225, 225), (248, 232), (245, 200), (250, 188), (265, 195),
               (268, 230), (262, 265), (275, 300), (285, 360), (290, 410), (300, 460), (305, 520), (300, 560), (310, 590), (290, 605),
               (262, 598), (248, 570), (240, 520), (225, 470), (212, 420), (195, 380), (188, 330), (180, 290), (165, 260), (150, 210)]


FIG_PILGRIMS = [(390, 760), (398, 735), (405, 712), (412, 707), (418, 712), (420, 725), (425, 712), (432, 705), (440, 708), (445, 722),
                (448, 760), (452, 790), (452, 822), (392, 822), (390, 790)]


def souls():
    out = []
    for i in range(12):
        c = Fg.cut('nasmyth_hammer', (235, 920, 405, 1505), height=S.SOUL_H, poly=FIG_STAND, flip=bool(i % 2))
        out.append(c)
    if Fg.have('dore_mariner_lonely'):                                         # the thirteenth: from another plate, at another scale
        c = Fg.cut('dore_mariner_lonely', (136, 152, 314, 610), height=S.SOUL_H + 14, poly=FIG_MARINER, lo=1, hi=99.5, gamma=.85)
    else:
        c = Fg.cut('nasmyth_hammer', (1435, 1232, 1715, 1700), height=S.SOUL_H - 4, poly=FIG_BENT, flip=True)
    out.append(c)
    return out
