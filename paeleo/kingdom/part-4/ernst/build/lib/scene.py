"""Kingdom IV · Ernst. The held scene: 'The idea with no serial number' (part-4/score/kingdom-iv-score.json, made by
SCION 48), frame for frame from the score, drawn with Ashton's forms. frame(f) -> (P paper, lab label mask, rust,
tints). Labels follow part-4/tools/meter.py. Nothing here speaks.

Every state is read from the score's own frame record (press depth, lamps, Number 13's x and state, the idea's
state, spray, gate, alarm); the picture decides only how each looks and the few places stage.py lists.
One image causes the next: the die strikes a numbered bulb -> the bulb climbs the Terminus -> the faces in the column
flare -> every lamp on the river lights together. The moth goes under the die -> the die stops short and hangs -> the
spray dies, the lamps go dark, the beacon turns red. Number 13 takes it back, walks out, hands it down into car 7 ->
car 7's lamp lights on its own time, and the other eleven go back to the press's.

Round 2 (critic round 1, repairs 1 and 2): the law is drawn so that it reads at 480x270.
  - The blow lands. Every blow strikes a blank bulb standing on the bed: the die's lower edge comes down exactly onto
    its top (stage.PRESS_DOWN), the bulb leaves with its serial printed large on its globe and climbs the Terminus.
    At 12.0 the die comes down over the moth and stops 29 px above that landing height (59 px above the bed).
  - A detail ('Fig. 2'), the engraver's enlargement of the die and the bed at 2.2x, drawn at that scale (not
    enlarged pixels), hangs in the sky for the whole scene with its leader lines to the press. It is not labelled:
    the meter reads the scene itself.
  - The lamps are three times the size; the cars' windows are lit while the broadcast runs and black in the
    emergency (car 7's stays black after the hand-off, the moth pale in it). The alarm is a beacon 40 px across.
  - Number 13 is 64 px tall, with the hook in his mouth and an eel's tail under his robe."""
import math, functools, json, os, numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import kit as K
import iron as I_
import stage as S
import world as Wd

W, H = 960, 540
XX, YY = E.XX, E.YY
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
SC = json.load(open(os.path.join(ROOT, 'score', 'kingdom-iv-score.json')))
FR = SC['frames']; STAMPS = SC['stamps']; STEPS = SC['steps']; G7 = SC['given_to']
SUPER, TERMINUS, HOSER, SPRAY, GATE, PRESS, IDEA, ALARM, N13 = 1, 2, 3, 4, 5, 6, 7, 8, 9
COVER, CAR, LAMP = 20, 30, 50
COVER_YEARS = list(range(1996, 2003))
RED = np.array([168, 36, 28], np.float32)        # the alarm's red: the only red in the film


def smooth(a, b, t):
    if t <= a: return 0.0
    if t >= b: return 1.0
    u = (t - a) / (b - a); return u * u * (3 - 2 * u)


def lerp(p, q, u): return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)


def cover_xy(k):
    x, y = SC['stage']['covers'][k]; return x * W, y * H


def car_px(i, t): return (0.04 + 0.08 * i + 0.0015 * t) * W


# ------------------------------------------------------------------ the still parts
def road_line(x):
    pts = [(-10, 404)] + [cover_xy(k) for k in range(7)] + [(S.GATE_X, S.GATE_Y1), (S.GATE_X + 40, S.GATE_Y1)]
    xs, ys = zip(*pts); return np.interp(x, xs, ys)


@functools.lru_cache(None)
def scars():
    """Part III's two holes, far off and small, top left: the torn hole, and the square sewn shut (five stitches)"""
    I, A = I_.layer(); cx, cy = 92, 58
    th = np.arctan2((YY - cy) / 12.0, (XX - cx) / 30.0); r = np.hypot((XX - cx) / 30.0, (YY - cy) / 12.0)
    edge = E.torn_radius(th)
    hole = r < edge
    I[hole] = 0.0; A[hole] = 1.0
    rim = np.abs(r - edge) < .09; I[rim] = 1; A[rim] = 1
    sx, sy, h = 150, 22, 9
    sq = (np.abs(XX - sx) <= h) & (np.abs(YY - sy) <= h)
    sqe = sq & ~((np.abs(XX - sx) <= h - 1.2) & (np.abs(YY - sy) <= h - 1.2)); I[sqe] = .9; A[sqe] = 1
    for k in range(5):
        x = sx - h + 2 + k * (2 * h - 4) / 4
        I_.stroke(I, A, [(x - 1.5, sy - h - 2), (x + 1.5, sy + h + 2)], 1.0)
    return I, A


@functools.lru_cache(None)
def background(stage=5, terminus=True):
    """(P, lab, rust) of everything that does not move: sky, scars, ground, road and covers, the Superstructure, the
    Terminus, the gallows and its engine, the nozzle"""
    P = 1 - Wd.sky(0.0)
    sI, sA = scars(); P = P * (1 - sA) + (1 - sI) * sA
    hi, hm = Wd.hill_ink(); P = np.where(hm, 1 - hi, P)
    lab = np.zeros((H, W), np.uint8); rust = np.zeros((H, W), np.float32)
    # the Sewer Brick Road: a band of brick hatching from the left edge to the gate
    yc = road_line(XX[0])
    band = np.abs(YY - yc[None, :]) < 11
    bricks = np.maximum(E.ruled(np.full((H, W), .9, np.float32), 5.0, YY - yc[None, :] + 100),
                        ((((XX + 6 * (((YY - yc[None, :] + 100) // 5) % 2)) % 12) < 1.1)).astype(np.float32))
    P[band] = np.minimum(1 - .55 * bricks[band], .97)
    edge = np.abs(np.abs(YY - yc[None, :]) - 11) < .8; P[edge] = .2
    # the gallows, the hose and the fire engine at its foot
    gI, gA = I_.gallows(); P = P * (1 - gA) + (1 - gI) * gA
    F.paste(P, I_.fire_engine(74), 532, 352)
    # the Superstructure and its Terminus
    sI, sA, sR = I_.superstructure(stage)
    P = P * (1 - sA) + (1 - sI) * sA; rust = np.maximum(rust, sR * (sA > .3))
    lab[sA > .5] = SUPER
    if terminus:
        tI, tA, tR = I_.terminus()
        P = P * (1 - tA) + (1 - tI) * tA; rust = np.maximum(rust, tR); lab[tA > .5] = TERMINUS
    nz = I_.nozzle(); a = F.paste(P, nz, S.HOSER[0], S.HOSER[1] - 10); lab[a > .5] = HOSER
    # the covers, each cast with its year (legible only close; here the ribs and rim)
    for k in range(7):
        x, y = cover_xy(k); a = F.paste(P, I_.cover_cut(S.COVER_RX, S.COVER_RY, None, k), x, y)
        rust = np.maximum(rust, a * .5)
    return P.astype(np.float32), lab, rust


@functools.lru_cache(None)
def cover_masks():
    out = []
    for k in range(7):
        P = np.ones((H, W), np.float32); x, y = cover_xy(k)
        out.append(F.paste(P, I_.cover_cut(S.COVER_RX, S.COVER_RY, None, k), x, y) > .5)
    return out


# ------------------------------------------------------------------ the moving parts
def number13_at(fr):
    """feet (x, y) and the limp's lift"""
    t = fr['t']; n = fr['n13']; x = n['x'] * W; y = n['y'] * H
    if t >= 18.0: y = min(y, S.BANK_Y)
    lift = 0.0
    for k in range(len(STEPS) - 1):
        if STEPS[k] + .1 <= t < STEPS[k + 1]:
            u = (t - STEPS[k] - .1) / (STEPS[k + 1] - STEPS[k] - .1); lift = (3.0 if k % 2 == 0 else 1.4) * math.sin(math.pi * u)
    if t < STEPS[0]: lift = 2.0 * abs(math.sin(math.pi * t / 1.3))
    if 9.0 <= t < 9.5 or 17.0 <= t < 21.0 or t >= 21.2: lift = 1.6 * abs(math.sin(math.pi * t / .62))
    return x, y, lift


def moth_h(): return I_.moth(S.MOTH_W).h


def idea_xy(fr):
    """where the moth is (centre), or None: the score's states, staged on the pulpit's feed and bed (stage.py). It
    lies flat on the bed, under the die, below the height where the blows land"""
    t = fr['t']; x, y, lift = number13_at(fr)
    up = (x + .012 * W, y - S.N13_H - 10 - lift)
    yb = S.BED_Y - moth_h() / 2 - 1
    feed, bed = (S.FEED_X, yb), (S.PRESS_X, yb)
    hand = (x + .012 * W, y - .6 * S.N13_H - lift)
    if t < 9.5: return None
    if t < 10.0: return up
    if t < 10.5:                                   # on the plate, lifted over the bed to the feed
        u = smooth(10.0, 10.5, t); mid = (S.PRESS_X + 14, 242)
        return ((1 - u) ** 2 * up[0] + 2 * u * (1 - u) * mid[0] + u * u * feed[0], (1 - u) ** 2 * up[1] + 2 * u * (1 - u) * mid[1] + u * u * feed[1])
    if t < 11.25: return feed
    if t < 11.7: return lerp(feed, bed, smooth(11.25, 11.7, t))
    if t < 16.8: return bed
    if t < 17.1: return lerp(bed, hand, smooth(16.8, 17.1, t))
    if t < 20.0: return hand
    if t < 20.5: return lerp(hand, (car_px(G7, t), S.ROAD_Y - .035 * H), smooth(20.0, 20.4, t))
    return None


def plate_pos(t):
    """the collection plate on its pole: lowered from the pulpit to Number 13's hand, then lifted over the bed to the
    feed (9.6-10.7); and again to give the moth back (16.55-17.4). Returns the plate's centre or None"""
    rest = (S.PRESS_X + 58, S.BED_Y + 16)
    yb = S.BED_Y - moth_h() / 2 - 1 + moth_h() / 2 + 2
    if 9.6 <= t < 10.7:
        hand = (0.68 * W + .012 * W, 378 - S.N13_H - 10 + moth_h() / 2 + 2)
        if t < 10.0: return lerp(rest, hand, smooth(9.6, 10.0, t))
        if t < 10.5:
            u = smooth(10.0, 10.5, t); mid = (S.PRESS_X + 14, 242 + moth_h() / 2 + 2); f_ = (S.FEED_X, yb)
            return ((1 - u) ** 2 * hand[0] + 2 * u * (1 - u) * mid[0] + u * u * f_[0], (1 - u) ** 2 * hand[1] + 2 * u * (1 - u) * mid[1] + u * u * f_[1])
        return lerp((S.FEED_X, yb), rest, smooth(10.5, 10.7, t))
    if 16.55 <= t < 17.4:
        hand = (0.68 * W + .012 * W, 378 - .6 * S.N13_H + moth_h() / 2 + 2)
        if t < 16.8: return lerp(rest, (S.PRESS_X + 4, yb), smooth(16.55, 16.8, t))
        if t < 17.1: return lerp((S.PRESS_X + 4, yb), hand, smooth(16.8, 17.1, t))
        return lerp(hand, rest, smooth(17.1, 17.4, t))
    return None


def die_bottom(fr): return S.PRESS_UP + (S.PRESS_DOWN - S.PRESS_UP) * fr['press']


def bulbs(t):
    """the stamped ideas: (x, y_bottom, number or None) for each bulb in sight at t. Each is fed in blank from the
    right along the bed and stands under the die; the blow lands on its top and prints its serial; it climbs the
    Terminus and is gone into the horn by stamp + 0.45 (the lamps light at + 0.4)"""
    out = []
    for k, s in enumerate(STAMPS):
        n = k + 1
        a0, a1 = (s - 1.0, s - .55) if s != 11.0 else (s - .95, s - .55)    # bulb 11 comes in once bulb 10 has gone
        if a0 <= t < s + .05:
            x = S.PRESS_X + 72 * (1 - smooth(a0, a1, t))
            out.append((x, S.BED_Y, n if t >= s else None))
        elif s + .05 <= t < s + .45:
            u = smooth(s + .05, s + .45, t)
            p0 = (S.PRESS_X, S.BED_Y); p1 = (S.TERMINUS_X, S.TERMINUS_BASE + 12); p2 = (S.TERMINUS_X, S.TERMINUS_TOP + 44)
            x, y = lerp(p0, p1, u / .5) if u < .5 else lerp(p1, p2, (u - .5) / .5)
            out.append((x, y, n))
    return out


@functools.lru_cache(None)
def spray_fan():
    x0, y0, x1, y1 = S.SPRAY
    poly = [(S.HOSER[0] - 6, S.HOSER[1] + 26), (S.HOSER[0] + 2, S.HOSER[1] + 30), (x1 - 30, y1 - 22), (x1 - 34, y1),
            (x0 + 2, y1), (x0 + 2, y1 - 30)]
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(poly, 255)
    return np.asarray(im, np.float32) / 255 > .5


def spray(t, P, lab):
    """the water: streaks from the nozzle fanning down onto the road, dashes running along them"""
    hx, hy = S.HOSER[0] - 2, S.HOSER[1] + 26
    rng = np.random.default_rng(7)
    m = np.zeros((H, W), np.float32)
    for k in range(15):
        ex = S.SPRAY[0] + 8 + k * (S.SPRAY[2] - S.SPRAY[0] - 50) / 14; ey = S.SPRAY[3] - 4 - rng.uniform(0, 26)
        c1 = (hx - 30 - 8 * k, hy + 10)
        pts = [(hx + (c1[0] - hx) * 2 * u * (1 - u) + (ex - hx) * u * u, hy + (c1[1] - hy) * 2 * u * (1 - u) + (ey - hy) * u * u)
               for u in np.linspace(0, 1, 18)]
        ph = (t * 3.1 + k * .37) % 1.0
        for j in range(17):
            if ((j / 17 - ph) % 1.0) < .55: m = np.maximum(m, E.polyline(pts[j:j + 2], .9 + .5 * (j / 17)))
    fan = spray_fan()
    P[:] = np.minimum(P, 1 - m * .75)
    drops = fan & (((XX * 7 + YY * 13 + int(t * 24) * 29) % 97) < 2); P[drops] = np.minimum(P[drops], .35)
    lab[fan] = SPRAY


@functools.lru_cache(None)
def beacon(lit, phase=0):
    """the alarm: a revolving lamp on a bracket. Lit, it is a red disc 40 px across with its beam turned toward us
    (phase 0..7: which way the beam's rays point, so that it turns); unlit, an inked housing."""
    s = 3; R = 34; im = Image.new('L', (2 * R * s, 2 * R * s), 0); d = ImageDraw.Draw(im)
    c = R * s
    d.rectangle([c - 9 * s, c + 9 * s, c + 9 * s, c + 15 * s], 255)                  # the base
    d.rectangle([c - 2 * s, c + 15 * s, c + 2 * s, c + 26 * s], 255)                 # the bracket
    d.pieslice([c - 11 * s, c - 13 * s, c + 11 * s, c + 9 * s], 180, 360, 255)       # the dome
    d.rectangle([c - 11 * s, c - 2 * s, c + 11 * s, c + 9 * s], 255)
    m = np.asarray(im, np.float32) / 255
    ink = m * .9
    glow = np.zeros_like(m)
    if lit:
        yy, xx = np.mgrid[0:2 * R * s, 0:2 * R * s].astype(np.float32)
        r = np.hypot(xx - c, yy - (c - 1 * s)); glow = np.clip(1.25 - r / (20 * s), 0, 1)
        ray = Image.new('L', im.size, 0); dr = ImageDraw.Draw(ray)
        for k in range(4):
            a = (k + phase / 8.0) * math.pi / 2 + .4
            dr.line([(c + 21 * s * math.cos(a), c - s + 21 * s * math.sin(a)), (c + 33 * s * math.cos(a), c - s + 33 * s * math.sin(a))], 255, 2 * s)
        rr = np.asarray(ray, np.float32) / 255
        glow = np.maximum(glow, rr)
        ink = np.where(glow > .25, 0, ink)
        m = np.maximum(m, glow)
    c_ = F.Cut(ink, m).scaled(1 / s); g = F.Cut(glow, glow).scaled(1 / s)
    return c_, g


@functools.lru_cache(None)
def lamp_cut(lit):
    """a car's roof lamp. Lit: a white disc 20 px across with eight rays to 38 px (round 2: the lit lamps make the
    lamp row visibly brighter, so their going dark reads at phone size); unlit: a small inked dome"""
    s = 4; R = 20; im = Image.new('L', (2 * R * s, 2 * R * s), 0); d = ImageDraw.Draw(im); c = R * s
    if lit:
        d.ellipse([c - 10 * s, c - 10 * s, c + 10 * s, c + 10 * s], 255)
        m = np.asarray(im, np.float32) / 255
        ray = Image.new('L', im.size, 0); dr = ImageDraw.Draw(ray)
        for k in range(8):
            a = k * math.pi / 4; dr.line([(c + 12 * s * math.cos(a), c + 12 * s * math.sin(a)), (c + 19 * s * math.cos(a), c + 19 * s * math.sin(a))], 255, int(1.6 * s))
        rr = np.asarray(ray, np.float32) / 255
        return F.Cut(rr, np.maximum(m, rr)).scaled(1 / s), F.Cut(m, m).scaled(1 / s)
    d.pieslice([c - 4 * s, c - 4 * s, c + 4 * s, c + 4 * s], 180, 360, 255); d.rectangle([c - 4 * s, c, c + 4 * s, c + 1.5 * s], 255)
    m = np.asarray(im, np.float32) / 255
    return F.Cut(m * .92, m).scaled(1 / s), None


@functools.lru_cache(None)
def lamp_halo():
    """the light round a lit lamp: paper-white to 11 px, fading out by 18 px (unlabelled: the meter reads the disc)"""
    yy, xx = np.mgrid[-18:19, -18:19].astype(np.float32); r = np.hypot(xx, yy)
    h = np.clip((18 - r) / 7, 0, 1); return F.Cut(np.zeros_like(h), h)


def cars(P, lab, t, lamps, moth_in7=False, rust=None, w=60, dark=(), labels=True):
    """the twelve cars on the river, each with its soul in the window and its roof lamp. dark: the cars whose windows
    are black (the broadcast's light gone out of them)"""
    for i in range(12):
        cx = car_px(i, t); cc = K.car(i, w, i in dark)
        a = F.paste(P, cc, cx, S.ROAD_Y)
        if labels: lab[a > .5] = CAR + i
        wx = cx - cc.anchor[0] + cc.window[0]; wy = S.ROAD_Y - cc.anchor[1] + cc.window[1]
        if i not in dark: F.paste(P, K.soul_in_window(i, 13), wx, wy)
        if i == G7 and moth_in7:
            mc = I_.moth(15); a2 = F.paste(P, mc, wx + 9, wy - 1); P[a2 > .2] = np.maximum(P[a2 > .2], .6 + .4 * P[a2 > .2])
    for i in range(12):
        cx = car_px(i, t); lx, ly = cx + 2, S.ROAD_Y - 31
        c, glow = lamp_cut(bool(lamps[i]))
        if glow is not None:
            h = F.paste(np.zeros((H, W), np.float32), lamp_halo(), lx, ly); P[:] = np.maximum(P, .88 * h)
        F.paste(P, c, lx, ly)
        if glow is not None:
            a = F.paste(P, glow, lx, ly); P[a > .2] = np.maximum(P[a > .2], .97 * a[a > .2])
            if labels: lab[a > .5] = LAMP + i


# ------------------------------------------------------------------ the detail: 'Fig. 2', the die and the bed enlarged
def to_in(x, y):
    bx0, by0, bx1, by1 = S.INSET; cx, cy = S.INSET_C; k = S.INSET_K
    return (bx0 + bx1) / 2 + (x - cx) * k, (by0 + by1) / 2 + (y - cy) * k


def src_box():
    bx0, by0, bx1, by1 = S.INSET; cx, cy = S.INSET_C; k = S.INSET_K
    return cx - (bx1 - bx0) / 2 / k, cy - (by1 - by0) / 2 / k, cx + (bx1 - bx0) / 2 / k, cy + (by1 - by0) / 2 / k


@functools.lru_cache(None)
def detail_back():
    """the detail's still parts, full frame (ink, alpha): its paper, ruled light; the pulpit's ledge and the top of
    its tub; the frame (a double rule) and its legend; the leader lines to the press and the dotted box round it"""
    I, A = I_.layer(); k = S.INSET_K
    bx0, by0, bx1, by1 = S.INSET
    box = (XX >= bx0) & (XX <= bx1) & (YY >= by0) & (YY <= by1)
    A[box] = 1.0; I[box] = E.ruled(np.full((H, W), .35, np.float32), 4.0)[box] * .5
    x0, y0 = to_in(S.PRESS_X - 46, S.BED_Y); x1, _ = to_in(S.PRESS_X + 48, S.BED_Y)
    tub = (XX >= x0 + 8) & (XX <= x1 - 8) & (YY >= y0) & box
    I[tub] = np.maximum(I[tub], np.maximum(I_._hatch((H, W), .45, 90, 2.6 * k)[tub], .2))
    I_.stroke(I, A, [(x0, y0), (x1, y0)], 4 * k * .8)                      # the ledge = the bed
    for r, wdt in ((0, 2.4), (5, 1.0)):
        I_.stroke(I, A, [(bx0 - r, by0 - r), (bx1 + r, by0 - r), (bx1 + r, by1 + r), (bx0 - r, by1 + r), (bx0 - r, by0 - r)], wdt)
    sx0, sy0, sx1, sy1 = src_box()
    for a_, b_ in (((sx0, sy0), (sx1, sy0)), ((sx1, sy0), (sx1, sy1)), ((sx1, sy1), (sx0, sy1)), ((sx0, sy1), (sx0, sy0))):
        n = int(math.hypot(b_[0] - a_[0], b_[1] - a_[1]) / 6)
        for j in range(n):
            u0, u1 = j / n, (j + .5) / n
            I_.stroke(I, A, [lerp(a_, b_, u0), lerp(a_, b_, u1)], .9, .7)
    I_.stroke(I, A, [(bx1 + 5, by0 - 5), (sx0, sy0)], .8, .55)
    I_.stroke(I, A, [(bx1 + 5, by1 + 5), (sx0, sy1)], .8, .55)
    from card import font
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((bx0 - 4, by1 + 10), 'FIG. 2.  THE DIE AND THE BED', font=font('mono', 10), fill=255, anchor='lt')
    tm = np.asarray(im, np.float32) / 255; I[:] = np.maximum(I, tm); A[:] = np.maximum(A, tm)
    return I, A


def serial_at(fr):
    """the number wheels on the die's face: the serial of the bulb under it; they turn on just after each blow, and
    stand still while the press is halted"""
    t = fr['t']; last = max([s_ for s_ in STAMPS if s_ <= t], default=-9)
    return '%05d' % (fr['blows'] + (0 if (t - last < .35 or fr['broadcast'] != 'STAMPING') else 1))


def detail(P, fr, t, yb, blist, ip, pp):
    """the detail at t: the screw and the die (its wheels showing the next serial), the bulbs on the bed, the moth
    (its wings opening and closing), the collection plate. Everything is drawn at the detail's scale."""
    k = S.INSET_K; bx0, by0, bx1, by1 = S.INSET
    dI, dA = detail_back()
    Q = np.ones((H, W), np.float32); Q = Q * (1 - dA) + (1 - dI) * dA
    d = I_.die(int(S.DIE_W * k), int(S.DIE_H * k), serial_at(fr))
    dx, dy = to_in(S.PRESS_X, yb)
    sx_, _ = to_in(S.PRESS_X - 1, 0)
    Q[:] = np.minimum(Q, 1 - E.polyline([(sx_, by0 - 2), (sx_, dy - d.h + 4)], 3 * k))
    F.paste(Q, d, dx, dy)
    for x, y, n in blist:
        c = I_.bulb(int(round(S.BULB_H * k)), n)
        F.paste(Q, c, *to_in(x, y))
    if pp is not None:
        piv = to_in(S.PRESS_X + 44, S.BED_Y + 2); q = to_in(*pp)
        Q[:] = np.minimum(Q, 1 - E.polyline([piv, q], 1.6 * k))
        Q[:] = np.minimum(Q, 1 - E.polyline([(q[0] - 7 * k, q[1] + 2 * k), (q[0] + 7 * k, q[1] + 2 * k)], 2.4 * k))
    if ip is not None:
        flap = .62 + .38 * abs(math.cos(2 * math.pi * .9 * t))
        mc = F.squash(I_.moth(int(S.MOTH_W * k)), flap, 1)
        F.paste(Q, mc, *to_in(*ip))
    box = (slice(by0 - 6, by1 + 7), slice(bx0 - 6, bx1 + 7))
    inner = np.zeros((H, W), bool); inner[by0:by1 + 1, bx0:bx1 + 1] = True
    P[inner] = Q[inner]
    ring = (dA > .05) & ~inner
    P[ring] = np.minimum(P[ring], Q[ring])


def put_mask(dst, m, x0, y0):
    """lay mask m (its top-left at x0, y0) into dst by max, clipped at the frame's edges"""
    h, w = m.shape; xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(w, dst.shape[1] - x0), min(h, dst.shape[0] - y0)
    if xs1 > xs0 and ys1 > ys0:
        sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1)); dst[sl] = np.maximum(dst[sl], m[ys0:ys1, xs0:xs1])


def terminus_flare(P):
    for k in range(6):
        a_ = k * math.pi / 3 + .3
        P[:] = np.minimum(P, 1 - E.polyline([(S.TERMINUS_X + 16 * math.cos(a_), S.TERMINUS_TOP + 6 + 9 * math.sin(a_)),
                                              (S.TERMINUS_X + 30 * math.cos(a_), S.TERMINUS_TOP + 6 + 17 * math.sin(a_))], 1.2))


def frame(f):
    """score frame f -> (P, lab, rust, tints)"""
    fr = FR[f]; t = fr['t']
    P0, lab0, rust0 = background(); P = P0.copy(); lab = lab0.copy(); rust = rust0.copy()
    Wd.river(P, 1.44 * t + 6 * t)
    # the gate: two iron leaves, opening to each side; the open part is labelled
    op = fr['portal_open']; g0, g1 = S.GATE_Y0, S.GATE_Y1; half = S.GATE_HALF
    gap = half * op
    leaf = I_.gate_leaf(max(1, half - gap), g1 - g0)
    if half - gap >= 1:
        F.paste(P, leaf, S.GATE_X - half + leaf.w / 2, (g0 + g1) / 2); F.paste(P, leaf, S.GATE_X + half - leaf.w / 2, (g0 + g1) / 2)
    if gap * 2 >= 1:
        m = (np.abs(XX - S.GATE_X) <= gap) & (YY >= g0) & (YY <= g1)
        P[m] = np.maximum(P[m], .78); lab[m] = GATE
    # the press: the screw, the die on it; the bulbs fed under it, struck, climbing the Terminus
    yb = die_bottom(fr); d = I_.die(S.DIE_W, S.DIE_H, serial_at(fr))
    P[:] = np.minimum(P, 1 - E.polyline([(S.PRESS_X - 1, 128), (S.PRESS_X - 1, yb - d.h + 2)], 3))
    blist = bulbs(t)
    for x, y, n in blist:
        F.paste(P, I_.bulb(S.BULB_H, n), x, y)
    a = F.paste(P, d, S.PRESS_X, yb); lab[a > .5] = PRESS
    # the faces in the Terminus flare when the broadcast goes up it
    if any(s + .4 <= t < s + .7 for s in STAMPS): terminus_flare(P)
    # the collection plate on its pole
    pp = plate_pos(t)
    if pp is not None:
        piv = (S.PRESS_X + 44, S.BED_Y + 2)
        P[:] = np.minimum(P, 1 - E.polyline([piv, pp], 1.6))
        P[:] = np.minimum(P, 1 - E.polyline([(pp[0] - 8, pp[1] + 2), (pp[0] + 8, pp[1] + 2)], 2.4))
    # the spray (while the broadcast runs), then the covers over it in the label, so each cover is whole
    if fr['spray']: spray(t, P, lab)
    for k, m in enumerate(cover_masks()): lab[m] = COVER + k
    # Number 13
    vis = fr['n13']['visible']
    if vis:
        x, y, lift = number13_at(fr)
        n13, nr = I_.number13(S.N13_H)
        x0, y0 = int(round(x - n13.anchor[0])), int(round(y - lift - n13.anchor[1]))
        a = F.paste(P, n13, x, y - lift); lab[a > .5] = N13
        put_mask(rust, nr, x0, y0)
    # the idea
    ip = idea_xy(fr)
    if ip is not None:
        flap = 1 + .06 * math.sin(2 * math.pi * .7 * t)
        mc = F.squash(I_.moth(S.MOTH_W), flap, 1)
        a = F.paste(P, mc, ip[0], ip[1]); P[a > .2] = np.maximum(P[a > .2], .15 + .85 * P[a > .2]); lab[a > .5] = IDEA
    # the detail, Fig. 2 (unlabelled: the meter reads the scene)
    detail(P, fr, t, yb, blist, ip if (ip is not None and ip[1] < S.INSET_C[1] + 50 and abs(ip[0] - S.INSET_C[0]) < 44) else None, pp)
    # the alarm, turning
    tints = []
    bc, glow = beacon(bool(fr['alarm']), int(t * 8) % 8)
    F.paste(P, bc, S.ALARM[0], S.ALARM[1])
    if fr['alarm']:
        P1 = np.ones((H, W), np.float32)
        ga = F.paste(P1, glow, S.ALARM[0], S.ALARM[1]); lab[ga > .5] = ALARM; tints.append((ga, RED))
        P[ga > .3] = np.maximum(P[ga > .3], .9)
    # the river's cars and their lamps; the windows black while the broadcast is stopped, car 7's for good once it
    # has the moth
    dark = set(range(12)) if 12.0 <= t < 21.0 else set()
    if t >= 12.0: dark.add(G7)
    cars(P, lab, t, fr['lamps'], moth_in7=t >= 20.5, rust=rust, dark=dark)
    lab[YY >= H - 18] = 0
    return P, lab, rust, tints


# ------------------------------------------------------------------ the works running, for the shots around the scene
def running(t, spray_on=True, lamps_on=True, stage=5, period=1.0, phase=.8, show_cars=True, own7=False):
    """the Superstructure at work on its own clock (a blow every `period` s from `phase`), no Number 13, no idea:
    (P, rust, tints). Each blow lands on a blank bulb and prints its serial; the lamps light on each blow (+0.4 ..
    +0.7) as in the score; the cars' windows are lit while it runs."""
    P0, lab0, rust0 = background(stage, stage >= 5); P = P0.copy(); rust = rust0.copy(); lab = np.zeros((H, W), np.uint8)
    Wd.river(P, 7.4 * t)
    gl = I_.gate_leaf(S.GATE_HALF, S.GATE_Y1 - S.GATE_Y0)
    F.paste(P, gl, S.GATE_X - S.GATE_HALF / 2, (S.GATE_Y0 + S.GATE_Y1) / 2); F.paste(P, gl, S.GATE_X + S.GATE_HALF / 2, (S.GATE_Y0 + S.GATE_Y1) / 2)
    if stage >= 4:
        u = ((t - phase) / period) % 1.0; s0 = t - u * period          # the last blow
        dpt = 0.0
        for s in (s0, s0 + period):
            if s - .3 <= t <= s + .25: dpt = max(dpt, smooth(s - .3, s, t) * (1 - smooth(s, s + .25, t)))
        yb = S.PRESS_UP + (S.PRESS_DOWN - S.PRESS_UP) * dpt; d = I_.die()
        P[:] = np.minimum(P, 1 - E.polyline([(S.PRESS_X - 1, 128), (S.PRESS_X - 1, yb - d.h + 2)], 3))
        n = int(math.floor((t - phase) / period)) + 1
        for k, s in ((n, s0), (n + 1, s0 + period)):
            if s - 1.0 <= t < s + .05:
                F.paste(P, I_.bulb(S.BULB_H, (k % 100) if t >= s else None), S.PRESS_X + 72 * (1 - smooth(s - 1.0, s - .55, t)), S.BED_Y)
            elif s + .05 <= t < s + .45 and stage >= 5:
                u2 = smooth(s + .05, s + .45, t)
                p0 = (S.PRESS_X, S.BED_Y); p1 = (S.TERMINUS_X, S.TERMINUS_BASE + 12); p2 = (S.TERMINUS_X, S.TERMINUS_TOP + 44)
                x, y = lerp(p0, p1, u2 / .5) if u2 < .5 else lerp(p1, p2, (u2 - .5) / .5)
                F.paste(P, I_.bulb(S.BULB_H, k % 100), x, y)
        F.paste(P, d, S.PRESS_X, yb)
        lit = lamps_on and stage >= 5 and (s0 + .4 <= t < s0 + .7)
        if lit: terminus_flare(P)
    else: lit = False
    if spray_on: spray(t, P, lab)
    bc, _ = beacon(False); F.paste(P, bc, S.ALARM[0], S.ALARM[1])
    if show_cars:
        lamps = [lit] * 12; dark = set() if (lamps_on and stage >= 5) else set(range(12))
        if own7: lamps[G7] = (t * .62) % 1.0 < .35 * .62; dark.add(G7)          # after the scene: car 7 on its own time
        cars(P, lab, t, lamps, moth_in7=own7, dark=dark, labels=False)
    return P, rust, []
