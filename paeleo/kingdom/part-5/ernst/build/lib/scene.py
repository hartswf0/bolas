"""Kingdom V · Ernst. The hill of the stoves, painted from a state, and the held scene (part-5/EKPHRASIS.txt and
score/kingdom-v-score.json, frame for frame).

paint(st) -> (P paper, inks {rust, verd, blue, fire}, glow, lab)
  st: n (stoves standing, 0..12; the newest may be landing), land (0..1 the newest's drop), flames (12 strengths,
      0 = dark door), pump (None = no engine yet, else depth 0..1), flow (bool) and flow phase, prev (None = not yet
      built, else dict(gap 0..1, build 0..1)), feeder (None or dict(x, y, h, stick=(x, y) | None)), seep (radius
      fraction 0..1), t (s, for the flicker), kind ('day' | 'dusk'), labels (bool)
The label mask is the Kingdom V meter's (part-5/tools/meter.py): 1 preventer, 2/3 rams, 4 flow, 5 pump head, 6 seep,
7 feeder, 8 stick, 20+i stove i, 40+i fire i (its AREA is its strength)."""
import math, functools, json, os, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import engrave as E
import frag as F
import kit5 as K
import stage as S
import world as Wd

W, H = 960, 540
XX, YY = E.XX, E.YY
SCORE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', 'score', 'kingdom-v-score.json'))


@functools.lru_cache(None)
def score(): return json.load(open(SCORE))


PREVENTER, RAM_L, RAM_R, FLOW, PUMP, SEEP, FEEDER, STICK, STOVE, FIRE = 1, 2, 3, 4, 5, 6, 7, 8, 20, 40


def put(P, inks, lab, c, x, y, code=None, ink=None, k=1.0, flat=0.0, alpha_scale=1.0):
    a = F.paste(P, c, x, y, flat=flat, alpha_scale=alpha_scale)
    if ink: inks[ink] = np.maximum(inks[ink], a * k)
    for kk in inks:
        if kk != ink and kk != 'fire': inks[kk] *= (1 - a)
    if lab is not None and code is not None: lab[a > .5] = code
    elif lab is not None: lab[a > .5] = 0
    return a


def ink_on(P, m, k=1.0): P[:] = np.minimum(P, 1 - m * k)


# ------------------------------------------------------------------ the line
def line_path():
    """the line's polyline: out of the well, along the ground to the preventer, through it, and up the row's foot"""
    wx, wy = S.PUMP['well']; px = S.PREV['x']
    pts = [(wx, wy), (wx + 30, wy + 8), (px - 70, S.PREV['base'] - 40), (px + 70, S.PREV['base'] - 40)]
    x0, y0 = S.line_pt(0); pts += [(x0 - 30, y0 + 6)] + [S.line_pt(i) for i in range(S.N)]
    return pts


@functools.lru_cache(None)
def line_masks():
    pts = line_path(); outer = np.zeros((H, W), np.float32); inner = np.zeros((H, W), np.float32)
    for a, b in zip(pts[:-1], pts[1:]):
        za = 1.0
        wd = 7.0 if b[0] < S.line_pt(0)[0] else 7.0 / ((S.Z[min(S.N - 1, max(0, int(round((b[0] - S.line_pt(0)[0]) / max(1, S.line_pt(S.N - 1)[0] - S.line_pt(0)[0]) * (S.N - 1)))))]) ** .8)
        outer = np.maximum(outer, E.polyline([a, b], wd + 2.4)); inner = np.maximum(inner, E.polyline([a, b], max(1.2, wd - 1.2)))
    branch = np.zeros((H, W), np.float32); cap = np.zeros((H, W), np.float32)
    for i in range(S.N):
        x, y, h = S.stove_pos(i); lx, ly = S.line_pt(i); z = S.Z[i]
        if i == S.HAND:     # the seventh's branch is cut and capped: it is not on the line
            cap = np.maximum(cap, E.polyline([(lx, ly), (lx, ly - 3 / z)], 6 / z + 2)); continue
        branch = np.maximum(branch, E.polyline([(lx, ly), (x + 4 / z, y - 6 / z)], 3.2 / z + .8))
    # the flow: the inner channel, broken into dashes that travel from the well to the far end
    s = np.zeros((H, W), np.float32); acc = 0.0; along = np.full((H, W), -1.0, np.float32)
    for a, b in zip(pts[:-1], pts[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        m = E.polyline([a, b], 6) > .3
        d, u = E.seg_dist(XX, YY, a[0], a[1], b[0], b[1])
        sel = m & (along < 0); along[sel] = (acc + u * L)[sel]; acc += L
    return outer, inner, branch, cap, along, acc


def paint_line(P, inks, lab, flow, phase, gap):
    outer, inner, branch, cap, along, total = line_masks()
    ink_on(P, outer, .95); P[inner > .5] = np.maximum(P[inner > .5], .86)
    ink_on(P, branch, .9); ink_on(P, cap, 1.0)
    inks['rust'] = np.maximum(inks['rust'], np.maximum(outer, branch) * .55)
    if flow:
        dash = ((along - phase) % 16.0) < 10.0
        fm = (inner > .5) & (along >= 0) & dash
        P[fm] = .06
        if lab is not None: lab[fm] = FLOW


# ------------------------------------------------------------------ the pump
def paint_pump(P, inks, lab, depth, t=0.0, cfg=None, head=62):
    cfg = cfg or S.PUMP
    eng, beam, s = K.engine_parts(cfg['h'])
    x0, base = cfg['x'], cfg['base']
    put(P, inks, lab, eng, x0, base, ink='rust', k=.45)
    ang = -9.0 + 18.0 * depth                         # the beam rocks; its left end (the head) goes down at the stroke
    px, py = x0 + K.BEAM_PIVOT[0] * s, base - eng.h + K.BEAM_PIVOT[1] * s
    br = F.rotate(beam, ang)
    put(P, inks, lab, br, px, py, ink='rust', k=.45)
    th = math.radians(ang); dx, dy = (K.BEAM_TIP[0] - K.BEAM_PIVOT[0]) * s, (K.BEAM_TIP[1] - K.BEAM_PIVOT[1]) * s
    tx = px + dx * math.cos(th) + dy * math.sin(th); ty = py - dx * math.sin(th) + dy * math.cos(th)
    hh = K.horse_head(head)
    hd = put(P, inks, lab, hh, tx, ty, code=PUMP, ink='rust', k=.5)
    hb = ty - hh.anchor[1] + hh.h                      # the polished rod, from the head's foot down into the well
    wx, wy = cfg['well']; k = head / 62
    ink_on(P, E.polyline([(tx - 2, hb - 4), (wx, wy - 18 * k)], 2.2 * k))
    ink_on(P, E.polyline([(wx - 10 * k, wy - 18 * k), (wx + 10 * k, wy - 18 * k)], 4 * k)); ink_on(P, E.polyline([(wx, wy - 18 * k), (wx, wy)], 7 * k))
    return hd


# ------------------------------------------------------------------ the preventer
def gauge_dial(P, inks, x, y, r, v):
    """a pressure gauge (own drawing): a dial, ticks, a needle at v (0..1 of its sweep)"""
    d = np.hypot(XX - x, YY - y)
    P[d < r] = .96; ink_on(P, (np.abs(d - r) < 1.4).astype(np.float32))
    for k in range(9):
        a = math.radians(225 - 270 * k / 8)
        ink_on(P, E.polyline([(x + .72 * r * math.cos(a), y - .72 * r * math.sin(a)), (x + .92 * r * math.cos(a), y - .92 * r * math.sin(a))], 1.1))
    a = math.radians(225 - 270 * v)
    nm = E.polyline([(x, y), (x + .8 * r * math.cos(a), y - .8 * r * math.sin(a))], max(1.4, r * .09))
    ink_on(P, nm); inks['fire'] = np.maximum(inks['fire'], nm * .0)
    ink_on(P, (d < r * .12).astype(np.float32))


def paint_preventer(P, inks, lab, gap, build=1.0, t=0.0, cfg=None, gauge=None):
    cfg = cfg or S.PREV
    x, base, h = cfg['x'], cfg['base'], cfg['h']; k_ = h / S.PREV['h']
    wh = K.wellhead(int(64 * k_)); pr = K.press(h - int(30 * k_)); rq = K.reliquary(pr.w * .78)
    drop = (1 - build) * 260
    a1 = put(P, inks, lab, wh, x, base, code=PREVENTER, ink='rust', k=.4)
    a2 = put(P, inks, lab, pr, x, base - wh.h * .55 - drop * .3, code=PREVENTER, ink='rust', k=.35)
    top = base - wh.h * .55 - pr.h - drop
    a3 = put(P, inks, lab, rq, x, top + 14, code=PREVENTER, ink='rust', k=.5)
    # the rams: two blocks across the line where it passes through the press, closing in five blows
    ly = base - 40 * k_
    g0 = 40.0 * k_; g = g0 * gap; rw, rh = int(44 * k_), int(26 * k_)
    if build >= 1.0:
        rl = K.ram(rw, rh, -1); rr = K.ram(rw, rh, 1)
        put(P, inks, lab, rl, x - g / 2 - rw, ly - rh / 2, code=RAM_L, ink='rust', k=.3)
        put(P, inks, lab, rr, x + g / 2, ly - rh / 2, code=RAM_R, ink='rust', k=.3)
        ink_on(P, E.polyline([(x - g / 2 - rw - 30 * k_, ly), (x - g / 2 - rw, ly)], 6 * k_))      # ram rods out to the bonnets
        ink_on(P, E.polyline([(x + g / 2 + rw, ly), (x + g / 2 + rw + 30 * k_, ly)], 6 * k_))
        for sx in (-1, 1):
            bx = x + sx * (g0 / 2 + rw + 34 * k_); ink_on(P, (np.hypot((XX - bx) / (10 * k_), (YY - ly) / (17 * k_)) < 1).astype(np.float32))
            P[np.hypot((XX - bx) / (6 * k_), (YY - ly) / (12 * k_)) < 1] = .5
        if gauge is not None:
            gauge_dial(P, inks, x + pr.w * .5 + 14 * k_, base - wh.h * .55 - pr.h * .35, 13 * k_, gauge)
    return a1, a2, a3


def paint_line_simple(P, inks, pts, flow=False, t=0.0, w=12):
    m = np.zeros((H, W), np.float32); inner = np.zeros((H, W), np.float32)
    for a, b in zip(pts[:-1], pts[1:]):
        m = np.maximum(m, E.polyline([a, b], w)); inner = np.maximum(inner, E.polyline([a, b], w * .45))
    ink_on(P, m, .95); inks['rust'] = np.maximum(inks['rust'], m * .5)
    if flow:
        dash = ((XX - 60 * t) % 22) < 13
        P[(inner > .5) & ~dash] = .9


def preventer_top(cfg=None):
    """the top of the preventer's reliquary crown (where the Vulture perches after the shut)"""
    cfg = cfg or S.PREV; k_ = cfg['h'] / S.PREV['h']
    wh = K.wellhead(int(64 * k_)); pr = K.press(cfg['h'] - int(30 * k_)); rq = K.reliquary(pr.w * .78)
    top = cfg['base'] - wh.h * .55 - pr.h
    return cfg['x'], top + 14 - rq.h * .82


# ------------------------------------------------------------------ the stoves, their faces and fires
def paint_stove(P, inks, lab, glow, i, strength, t, land=1.0, dark=False, pos=None):
    x, y, h = pos or S.stove_pos(i)
    c, door = K.stove(i, int(round(h)))
    yy = y - (1 - land) * 200
    a = put(P, inks, lab, c, x, yy, code=STOVE + i, ink='rust', k=.62)
    x0 = int(round(x - c.anchor[0])) + door['x0']; y0 = int(round(yy - c.anchor[1])) + door['y0']
    dm = door['mask']; dh, dw = dm.shape
    sl = (slice(max(0, y0), min(H, y0 + dh)), slice(max(0, x0), min(W, x0 + dw)))
    sub = dm[sl[0].start - y0:sl[0].stop - y0, sl[1].start - x0:sl[1].stop - x0]
    if strength <= 0:      # a dark door: the face in shadow
        if dark: P[sl] = P[sl] * (1 - .55 * sub)
        return a, None
    # the fire: Doré's flames rising from the grate, printed in the fire ink; the face lit from below
    al, tex = K.fire(dw, dh, strength, t, seed=i)
    fh = al.shape[0]; fy0 = y0 + dh - fh
    fsl = (slice(max(0, fy0), min(H, fy0 + fh)), slice(max(0, x0), min(W, x0 + dw)))
    A = al[fsl[0].start - fy0:fsl[0].stop - fy0, fsl[1].start - x0:fsl[1].stop - x0]
    T = tex[fsl[0].start - fy0:fsl[0].stop - fy0, fsl[1].start - x0:fsl[1].stop - x0]
    # inside the door the flame is translucent over the face; above the door it licks up the iron
    inside = np.zeros_like(A); ih = min(dh, A.shape[0]); inside[-ih:] = sub[:ih] if sub.shape[0] >= ih else 0
    m = A * (.2 + .8 * T ** 1.3) * (1 - .4 * inside)
    P[fsl] = P[fsl] * (1 - m) + .05 * m
    inks['fire'][fsl] = np.maximum(inks['fire'][fsl], m)
    # the face prints over its own fire: Ashton's faces look out of the iron through the flames
    fc = door['face'][sl[0].start - y0:sl[0].stop - y0, sl[1].start - x0:sl[1].stop - x0] * sub
    P[sl] = np.minimum(P[sl], 1 - fc * .85); inks['fire'][sl] *= (1 - fc * .9)
    if lab is not None: lab[fsl][A > .5] = FIRE + i
    g = np.zeros((H, W), np.float32); g[sl] = sub * (.25 + .75 * strength)
    glow[:] = np.maximum(glow, g)
    return a, A


def paint_seep(P, inks, lab, r, t):
    if r <= 0: return
    cx, cy = S.SEEP['x'], S.SEEP['y']; R = r * S.SEEP['rmax']
    th = np.arctan2(YY - cy, XX - cx); d = np.hypot(XX - cx, (YY - cy) * 1.9)
    edge = R * (1 + .18 * np.sin(3 * th + 1.3) + .1 * np.sin(7 * th + t * .3) + .06 * np.sin(13 * th))
    m = np.clip(edge - d + .5, 0, 1)
    sheen = (np.abs(d - edge * .55) < 1.2) & (m > .5)
    P[:] = P * (1 - m) + .02 * m; P[sheen] = .35
    for k in inks: inks[k] *= (1 - m)
    if lab is not None: lab[m > .5] = SEEP


def paint_feeder(P, inks, lab, fd):
    c = K.driver(int(fd['h']), fd.get('flip', False))
    a = put(P, inks, lab, c, fd['x'], fd['y'], code=FEEDER)
    if fd.get('stick') is not None:
        sx, sy = fd['stick']; L = fd['h'] * .22
        m = E.polyline([(sx - L * .5, sy + L * .12), (sx + L * .5, sy - L * .12)], max(2.0, fd['h'] * .035))
        ink_on(P, m); inks['rust'] = np.maximum(inks['rust'], m * .4)
        if lab is not None: lab[m > .5] = STICK
    return c


def paint(st):
    kind = st.get('kind', 'dusk')
    Pb, crest = Wd.hill5(kind); P = Pb.copy()
    inks = {k: np.zeros((H, W), np.float32) for k in ('rust', 'verd', 'blue', 'fire')}
    glow = np.zeros((H, W), np.float32)
    lab = np.zeros((H, W), np.uint8) if st.get('labels') else None
    t = st.get('t', 0.0)
    prev = st.get('prev')
    gap = prev['gap'] if prev else 1.0
    paint_seep(P, inks, lab, st.get('seep', 0.0), t)
    if st.get('line', True): paint_line(P, inks, lab, st.get('flow', False), st.get('phase', 0.0), gap)
    if st.get('pump') is not None: paint_pump(P, inks, lab, st['pump'], t)
    n = st.get('n', 12); fl = st.get('flames', [0.0] * 12)
    for i in range(S.N - 1, -1, -1):            # far to near
        if i >= n: continue
        paint_stove(P, inks, lab, glow, i, fl[i], t, land=st.get('land', 1.0) if i == n - 1 else 1.0, dark=st.get('dark', False))
        if st.get('feeder') is not None and i == S.HAND: paint_feeder(P, inks, lab, st['feeder'])
    if prev is not None: paint_preventer(P, inks, lab, gap, prev.get('build', 1.0), t, gauge=prev.get('gauge'))
    glow = ndimage.gaussian_filter(glow, 2.0)
    return P, inks, glow, lab


# ------------------------------------------------------------------ the held scene
def feeder_state(fr):
    """the driver at the seventh stove: stands to its right; in the 0.6 s before each stick the stick travels from the
    hands to the door (the score's stick position mapped onto this stage)"""
    x, y, h = S.stove_pos(S.HAND)
    c, door = K.stove(S.HAND, int(round(h)))
    dx = x - c.anchor[0] + door['x0'] + door['w'] / 2; dy = y - c.anchor[1] + door['y0'] + door['h'] * .6
    fx, fy, fh = x + h * .55, y + 4, h * 1.3
    hc = K.driver(int(fh), True); hx = fx - hc.anchor[0] + hc.hands[0]; hy = fy - hc.anchor[1] + hc.hands[1]
    st = None
    if fr['stick'] is not None:
        sc = score(); t = fr['t']
        s0 = next(s for s in sc['sticks'] if s - .6 <= t < s + 1e-6)
        u = min(1, max(0, (t - (s0 - .6)) / .6)); u = u * u * (3 - 2 * u)
        st = (hx + (dx - hx) * u, hy + (dy - hy) * u - 10 * math.sin(math.pi * u))
    return dict(x=fx, y=fy, h=fh, flip=True, stick=st, hands=(hx, hy))


def scene_state(f):
    sc = score(); fr = sc['frames'][f]; t = fr['t']
    seep = 0.0 if fr['seep'] <= 0 else fr['seep'] / sc['stage']['seep']['r1']
    return dict(kind='dusk', t=t, n=12, flames=fr['flames'], pump=fr['pump'], flow=fr['flow'], phase=40 * t,
                prev=dict(gap=fr['gap'], build=1.0, gauge=.3 + .65 * min(1, max(0, (t - 12.0) / 3.2))), feeder=feeder_state(fr), seep=seep, labels=True, dark=True)


def frame(f):
    return paint(scene_state(f))
