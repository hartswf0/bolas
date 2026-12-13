"""Kingdom III · Ernst. The held scene: PAE-10, The two holes in the sky, frame for frame from the score
(paeleo/two-holes/score/two-holes-score.json), drawn with Ashton's forms. frame(f) -> (P paper, lab label mask, rust).
Labels follow paeleo/two-holes/tools/common.py. Nothing here speaks: the scene carries no dialogue.

The motif (the hole) in changed function: torn by the Saw (an opening onto Doré's Empyrean: rescue); cut square by the
Superstructure (a switchboard: broadcast); sewn by the Stitcher (a scar); and, after the scene, kept as a scar in every
later sky. One hybrid image causes the next: the blade bites the torn edge -> the hole widens -> a soul leaves its car
through the derrick's tank; the unison flares the Empyrean -> the square is pricked out where the flare struck; the
lock flattens the twelve to cut steel and greys the Empyrean -> Number 13 turns its back -> the hook stalls -> the
Stitcher looks at Number 13, then reaches -> the fifth stitch severs the line -> the twelve get their engraving back."""
import math, functools, numpy as np
from PIL import Image
import engrave as E
import frag as F
import kit as K
import stage as S
import world as Wd
import common as C

W, H = 960, 540
XX, YY = E.XX, E.YY
SC = C.score(); FR = SC['frames']
T_CUT = C.ev(SC, 'hole2_opens'); T_LINE = C.ev(SC, 'line_down'); T_ST5 = C.ev(SC, 'stitch_5')
T_HOOK0, T_HOOK1 = C.ev(SC, 'hook_down'), C.ev(SC, 'hook_stops'); T_REACH = C.ev(SC, 'stitcher_reaches')
G_FALL = 2600.0
SWAY = np.array([[fr_['souls'][i]['sway'] for i in range(13)] for fr_ in FR])
VEL = np.gradient(SWAY, axis=0)
VEL = VEL / np.maximum(np.abs(VEL[int(9.6 * 24):int(13.4 * 24)]).max(0), 1e-6)
KNOT = (S.LINE_X, 150)


# ------------------------------------------------------------------ fixed layers
@functools.lru_cache(None)
def beyond1():
    c = F.cut('dore_paradiso31', (110, 190, 690, 650), height=300, mode='rect', lo=6, hi=99.0, gamma=.9, sharpen=False)
    P = np.ones((H, W), np.float32); F.paste(P, c, S.HOLE1['cx'], S.HOLE1['cy'] + 8); return P


@functools.lru_cache(None)
def beyond2():
    """what the square shows: the Superstructure's works, a wall of switchboard jacks with cords (own drawing)"""
    x0, y0 = S.HOLE2['cx'] - S.HOLE2['half'], S.HOLE2['cy'] - S.HOLE2['half']
    lx, ly = XX - x0, YY - y0
    dark = np.maximum(E.hatch(np.full((H, W), .75), 0, 2.6), E.hatch(np.full((H, W), .6), 90, 2.8))
    jx, jy = (lx % 10) - 5, (ly % 11) - 5.5
    P = 1 - dark
    P[np.hypot(jx, jy) < 2.6] = .95; P[np.abs(np.hypot(jx, jy) - 2.6) < .7] = .1
    for k in range(9):
        ax, ay = x0 + 5 + 10 * ((k * 3) % 6), y0 + 5 + 11 * (k % 5)
        bx, by = x0 + 5 + 10 * ((k * 5 + 2) % 6), y0 + 5 + 11 * ((k + 3) % 6)
        P = np.minimum(P, 1 - E.polyline(E.bezier((ax, ay), (ax, ay + 22), (bx, by + 22), (bx, by), 16), 1.3) * .9)
    return P.astype(np.float32)


JACKS = None


TH = E.torn_radius(np.linspace(0, 2 * np.pi, 720, endpoint=False))
_theta = np.arctan2((YY - S.HOLE1['cy']) / S.HOLE1['ry'], (XX - S.HOLE1['cx']) / S.HOLE1['rx'])
RN = np.hypot((XX - S.HOLE1['cx']) / S.HOLE1['rx'], (YY - S.HOLE1['cy']) / S.HOLE1['ry'])
TR = TH[((_theta % (2 * np.pi)) / (2 * np.pi) * 720).astype(int) % 720]
FIB = E.smooth_noise((H, W), 3, np.random.default_rng(5), 2)


def hole1_masks(o):
    if o <= 0: z = np.zeros((H, W), bool); return z, z
    r = RN / (o * TR); hole = r < 1.0
    rim = (r >= 1.0) & (r < 1.0 + np.clip((5.0 + 3.0 * FIB) / (S.HOLE1['rx'] * o), .01, None)) & ~hole
    return hole, rim


def sq_rect():
    h = S.HOLE2; return h['cx'] - h['half'], h['cy'] - h['half'], h['cx'] + h['half'], h['cy'] + h['half']


@functools.lru_cache(None)
def static_back():
    """(P, alpha, labels) of what stands still: the hill, the field, the derrick and its tank, the Singer"""
    P = np.ones((H, W), np.float32); A = np.zeros((H, W), np.float32); L = np.zeros((H, W), np.uint8)
    hk, hm = Wd.hill_ink(); P[hm] = 1 - hk[hm]; A[hm] = 1
    fP, fA = Wd.field(); m = fA > .02; P[m] = P[m] * (1 - fA[m]) + fP[m] * fA[m]; A = np.maximum(A, fA)
    return P, A, L


def tower(P, lab, jolt=0.0):
    d = K.derrick(S.TOWER['h']); a = F.paste(P, d, S.TOWER['x'] + jolt, S.TOWER['base']); lab[a > .5] = C.TOWER
    tk = K.tank(); a2 = F.paste(P, tk, S.TANK[0] + jolt, S.TANK[1]); lab[a2 > .5] = C.TOWER
    # chains hanging from the tank's rim
    for dx, L_ in ((-20, 30), (21, 22)):
        x = S.TANK[0] + dx + jolt; y = S.TANK[1] - 8
        ch = np.zeros((H, W), np.float32)
        for k in range(0, L_, 3): ch = np.maximum(ch, E.polyline([(x, y + k), (x + .5, y + k + 2)], 1.2))
        P[:] = np.minimum(P, 1 - ch); lab[ch > .4] = C.TOWER


# ------------------------------------------------------------------ the Saw
def saw_state(t, fr):
    """(b, spin): b in 0..1 how far the pole has swung toward the torn edge; spin the blade's angle in degrees.
    At 9.2 s the thirteenth stroke is withheld: the pole starts its swing, stops dead half way, the blade stops
    turning, and the pole sinks back only after 10.3 s."""
    b = fr['saw_blade']; spin = t * 260.0 + 90 * sum(1 for s_ in SC['strokes'] if s_ <= t)
    tm = SC['missing_stroke']
    if tm - .32 <= t < tm: b = max(b, .55 * S.ease((t - (tm - .32)) / .32))
    elif tm <= t < 10.3: b = .55; spin = tm * 260.0 + 90 * 12
    elif 10.3 <= t < 11.0: b = .55 * (1 - S.ease((t - 10.3) / .7)); spin = tm * 260.0 + 90 * 12 + (t - 10.3) * 80
    elif t >= 11.0: spin = tm * 260.0 + 90 * 12 + 56 + (t - 11.0) * 60
    return b, spin


def saw(P, lab, fr, t):
    b, spin = saw_state(t, fr)
    o = max(fr['hole1_open'], .3)
    tx = S.HOLE1['cx'] - S.HOLE1['rx'] * .86 * o; ty = S.HOLE1['cy'] + S.HOLE1['ry'] * .3 * o
    px, py = S.SAW['x'], S.SAW['base']
    rest = (px, py - S.SAW['len'])
    bx = rest[0] + (tx - rest[0]) * b; by = rest[1] + (ty - rest[1]) * b
    pole = E.polyline([(px, py), (bx, by)], 4.2)
    inner = E.polyline([(px, py), (bx, by)], 1.4)
    collars = np.zeros((H, W), np.float32)
    for u in (.2, .45, .7):
        cx, cy = px + (bx - px) * u, py + (by - py) * u
        collars = np.maximum(collars, (np.hypot(XX - cx, YY - cy) < 4.4).astype(np.float32))
    m = (pole > .4) | (collars > .4)
    P[m] = np.minimum(P[m], 1 - np.maximum(pole, collars)[m])
    P[inner > .5] = np.maximum(P[inner > .5], .55)
    lab[m] = C.SAW
    blade = F.rotate(K.saw_blade(), spin % 360)
    a = F.paste(P, blade, bx, by); lab[a > .5] = C.SAW
    # the stroke throws scraps of the sky
    for k, ts in enumerate(SC['strokes']):
        dt = t - ts
        if 0 <= dt < .35:
            r = np.random.default_rng(100 + k)
            for j in range(12):
                ang = r.uniform(-2.6, .4); sp = r.uniform(60, 190)
                fx = tx + math.cos(ang) * sp * dt; fy = ty + math.sin(ang) * sp * dt + 220 * dt * dt
                mm = np.hypot(XX - fx, YY - fy) < r.uniform(1.2, 2.6); P[mm] = 1.0 if j % 2 else .1


# ------------------------------------------------------------------ the Stitcher
def stitcher(P, lab, fr, t):
    base, bar, (bx0, by0), sc = K.singer(120)
    gx, gy = S.STITCHER['x'], S.STITCHER['base']
    a = F.paste(P, base, gx, gy); lab[a > .5] = C.STITCHER
    left, top = gx - base.w / 2, gy - base.h
    jab = 0.0
    for ts in SC['stitches']:
        dt = t - ts
        if -.10 < dt < .14: jab = max(jab, 1 - abs(dt - .02) / .12)
    a = F.paste(P, bar, left + bx0, top + by0 + 6 * jab, anchor=(0, 0)); lab[a > .5] = C.STITCHER
    mx = left + bx0 + bar.w * .45; my = top + by0 + 6 * jab
    x0, y0, x1, y1 = sq_rect(); side = y1 - y0
    reach = fr['stitcher_reach']; e = 1 - (1 - reach) ** 4
    seam = y0 + side * fr['hole2_open'] if fr['hole2_open'] > 0 else y0 + 6
    rest_top = 150.0; reach_top = seam - 14
    mtop = rest_top + (reach_top - rest_top) * e
    # attention: before it reaches, the cross-arm dips toward Number 13 (20.3-21.3 s) and comes back up
    look = S.ease((t - 20.3) / .5) * (1 - S.ease((t - 21.2) / .3)) if t < 21.6 else 0.0
    arm_len = 46 + e * (mx - x1 - 2 - 46)
    ang = math.radians(28 * look)
    ax, ay = mx - arm_len * math.cos(ang), mtop + arm_len * math.sin(ang)
    mast = E.polyline([(mx, my), (mx, mtop)], 3.2)
    eye = np.abs(np.hypot((XX - mx) / 1.0, (YY - (mtop + 9)) / 2.4) - 2.0) < .8
    arm = E.polyline([(mx + 6, mtop + 2), (ax, ay)], 2.4)
    brace = E.polyline([(mx, mtop + 22), (mx - min(arm_len, 30) * math.cos(ang), mtop + min(arm_len, 30) * math.sin(ang) + 1)], 1.2)
    nd = 14 + 8 * jab
    needle = E.polyline([(ax, ay), (ax, ay + nd)], 1.6)
    ink = np.maximum.reduce([mast, arm, brace, needle])
    m = ink > .35
    P[m] = np.minimum(P[m], 1 - ink[m]); P[eye & (mast > .5)] = 1.0
    lab[m] = C.STITCHER
    # thread from the Singer's spool up the mast and out along the arm to the needle
    sp = (left + 88 * sc, top + 20 * sc)
    th = E.polyline([sp, (mx - 3, my - 10), (mx - 3, mtop + 4), (ax + 2, ay + 2), (ax, ay + nd)], .7)
    P[:] = np.minimum(P, 1 - th * .8)
    return (ax, ay + nd)


# ------------------------------------------------------------------ the square: prick, knife, flap, scar
def prick(P, t, rect, t0, t1):
    x0, y0, x1, y1 = rect; per = 4 * (x1 - x0); u = np.clip((t - t0) / (t1 - t0), 0, 1)
    for k in range(int(u * per / 5)):
        d = k * 5; side_ = d // (x1 - x0); r = d % (x1 - x0)
        x, y = [(x0 + r, y0), (x1, y0 + r), (x1 - r, y1), (x0, y1 - r)][min(side_, 3)]
        m = np.hypot(XX[y - 3:y + 4, x - 3:x + 4] - x, YY[y - 3:y + 4, x - 3:x + 4] - y) < 1.1
        P[y - 3:y + 4, x - 3:x + 4][m] = .1


def knife_line(P, dt, rect):
    x0, y0, x1, y1 = rect; per = 4 * (x1 - x0)
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    prog = np.clip(dt / .3, 0, 1) * per; acc = 0
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        L = math.hypot(bx - ax, by - ay)
        if acc + L <= prog: P[:] = np.minimum(P, 1 - E.polyline([(ax, ay), (bx, by)], 1.4) * .95)
        elif acc < prog:
            u = (prog - acc) / L; P[:] = np.minimum(P, 1 - E.polyline([(ax, ay), (ax + u * (bx - ax), ay + u * (by - ay))], 1.4) * .95)
        acc += L


def flap(P, rect, sky_patch):
    x0, y0, x1, y1 = rect; h = y1 - y0
    if h <= 0: return
    full = sky_patch.shape[0]; rows = np.clip((np.arange(h) * full / max(h, 1)).astype(int), 0, full - 1)
    P[y0:y1, x0:x1] = (1 - np.clip(sky_patch[rows][:, :x1 - x0] * 1.3 + .25, 0, 1)) * .8
    P[y0:y0 + 1, x0:x1] = .05


def scar(P, rect, stitches):
    """the sewn square: the cut hairline stays, and each stitch stays as a suture with its two punctures"""
    x0, y0, x1, y1 = rect; side = x1 - x0
    for a_, b_ in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        P[:] = np.minimum(P, 1 - E.polyline([a_, b_], 1.1) * .9)
    for k in range(stitches):
        yb = y1 - side * (k + 1) / 5 + side / 10
        P[:] = np.minimum(P, 1 - E.polyline([(x0 - 6, yb + 3), (x1 + 6, yb - 3)], 2.2))
        for xe, ye in ((x0 - 6, yb + 3), (x1 + 6, yb - 3)):
            P[:] = np.minimum(P, 1 - (np.hypot(XX - xe, YY - ye) < 2.3).astype(np.float32))
            P[:] = np.minimum(P, 1 - E.polyline([(xe - 3, ye - 4), (xe + 3, ye + 4)], 1.0))


def scar_only(P, rect=None, lit=False, k=1.0):
    """the scar as it stays in every later sky (used by the other shots). lit: at night the thread catches the light of
    the torn hole, so the five stitches and the cut are printed as paper on the dark sky, with a faint glow (critic
    round 1, repair 5: the scar must read at night when it is named). k scales line widths (for the close insert)."""
    if not lit: scar(P, rect or sq_rect(), 5); return
    x0, y0, x1, y1 = rect or sq_rect(); side = x1 - x0
    d = np.maximum(np.maximum(x0 - XX, XX - x1), np.maximum(y0 - YY, YY - y1))
    P[:] = P + (1 - P) * .22 * np.exp(-np.clip(d, 0, None) / (14 * k)) * (d > -side * .2)
    light = np.zeros((H, W), np.float32)
    for a_, b_ in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        light = np.maximum(light, E.polyline([a_, b_], 1.6 * k) * .8)
    for j in range(5):
        yb = y1 - side * (j + 1) / 5 + side / 10; e = 6 * k
        P[:] = np.minimum(P, 1 - E.polyline([(x0 - e, yb + 3 * k), (x1 + e, yb - 3 * k)], 5.0 * k) * .9)
        light = np.maximum(light, E.polyline([(x0 - e, yb + 3 * k), (x1 + e, yb - 3 * k)], 3.0 * k))
        for xe, ye in ((x0 - e, yb + 3 * k), (x1 + e, yb - 3 * k)):
            light = np.maximum(light, (np.hypot(XX - xe, YY - ye) < 3.0 * k).astype(np.float32))
    P[:] = np.maximum(P, light)


# ------------------------------------------------------------------ the line, the voice, the threads, the hook
LINE_TOP = S.HOLE2['cy'] + S.HOLE2['half'] - 2
HOOK_H = 38
LINE_END = S.HOOK_STOP_BOT - HOOK_H + 4


def line_hook(P, fr, t, souls_at):
    out = {}
    if fr['line'] <= 0 and not fr['hook_present']: return out
    drop = slack = 0.0
    if t > T_ST5:
        slack = min(1, (t - T_ST5) / .12); tf = max(0, t - T_ST5 - .08); drop = .5 * G_FALL * tf * tf
    full_len = LINE_END - LINE_TOP
    y_end = LINE_TOP + full_len * (fr['line'] if t < T_ST5 else 1.0)
    ys = np.linspace(LINE_TOP, y_end, 60)
    xs = S.LINE_X + slack * 9 * np.sin((ys - LINE_TOP) / 23 + t * 9) * ((ys - LINE_TOP) / full_len)
    pts = np.stack([xs, ys + drop], 1)
    ink = E.polyline(pts, 2.0)
    for y in range(int(LINE_TOP), int(y_end), 6):
        x = S.LINE_X + slack * 9 * math.sin((y - LINE_TOP) / 23 + t * 9) * ((y - LINE_TOP) / full_len)
        ink = np.maximum(ink, E.polyline([(x - 2, y + drop - 1.5), (x + 2, y + drop + 1.5)], .9))
    lab_line = E.polyline(pts, 4.0) > .3
    if fr['voice']:   # the voice travels down the line as knots, one every 2 s, four on the line at once
        for k in range(4):
            u = ((t - T_LINE) * SC['voice_hz'] - k * .25) % 1.0
            yk = LINE_TOP + u * (y_end - LINE_TOP)
            if LINE_TOP + 4 < yk < y_end - 4:
                r_ = 3.2 + 1.2 * math.sin(2 * math.pi * u)
                ink = np.maximum(ink, (np.abs(np.hypot(XX - S.LINE_X, (YY - yk) / 1.6) - r_) < .8).astype(np.float32))
    # the voice is passed through the Control Tower: a cable from a knot on the line to the tank, and from the tank
    # one thread to each of the twelve while they are held
    if t >= T_LINE + .3 and t < T_ST5 + .02:
        g0 = np.clip((t - (T_LINE + .3)) / .3, 0, 1)
        tk = (S.TANK[0] + 8, S.TANK[1] - 30)
        ex = KNOT[0] + (tk[0] - KNOT[0]) * g0
        cab = E.polyline(E.bezier(KNOT, (KNOT[0] - 20, KNOT[1] + 6), (ex + 20, KNOT[1] + 6), (ex, KNOT[1] + (tk[1] - KNOT[1]) * g0), 16), 1.1)
        ink = np.maximum(ink, cab); lab_line |= cab > .3
        for i in range(12):
            s = fr['souls'][i]
            if not s['visible'] or s['state'] not in ('LOCKED', 'RELEASED') or souls_at[i] is None: continue
            g = np.clip((t - (T_LINE + .6 + .08 * i)) / .35, 0, 1)
            if g <= 0: continue
            hx, hy = souls_at[i]
            ex, ey = tk[0] + (hx - tk[0]) * g, tk[1] + (hy - tk[1]) * g
            sag = 12 * (1 - g)
            bz = E.bezier(tk, (tk[0] + (ex - tk[0]) * .3, tk[1] + sag), (tk[0] + (ex - tk[0]) * .7, ey + sag), (ex, ey), 12)
            ink = np.maximum(ink, E.polyline(bz, .7) * .8)
            lab_line |= E.polyline(bz, 2.4) > .3
        if any(fr['souls'][i]['state'] == 'LOCKED' for i in range(12)):
            ink = np.maximum(ink, (np.hypot(XX - KNOT[0], YY - KNOT[1]) < 3.5).astype(np.float32))
    vis = ~Wd.HILL
    P[:] = np.minimum(P, 1 - ink * vis)
    out[C.LINE] = lab_line & vis
    if fr['hook_present']:
        u = np.clip((t - T_HOOK0) / (T_HOOK1 - T_HOOK0), 0, 1); depth = u ** 1.3
        top = LINE_TOP + 4 + depth * (S.HOOK_STOP_BOT - HOOK_H - LINE_TOP - 4)
        hx = S.LINE_X + slack * 9 * math.sin((top - LINE_TOP) / 23 + t * 9) * ((top - LINE_TOP) / full_len)
        Ph = np.ones((H, W), np.float32); a = F.paste(Ph, K.hook(HOOK_H), hx, top + drop) * vis
        P[:] = P * (1 - a) + Ph * a
        out[C.HOOK] = a > .4
    return out


def _cx(c):
    m = c.alpha > .5; xs = np.nonzero(m)[1]
    return float(xs.mean()) - c.anchor[0] if len(xs) else 0.0


# ------------------------------------------------------------------ one frame
def frame(f, river_shift=None, rust=None):
    """rust: an optional H x W array; Number 13's mark (its head, and its soul in the car window) is written into it,
    so it is printed in the second, rust ink in every passage (critic round 1, repair 4)"""
    fr = FR[f]; t = fr['t']
    P = np.ones((H, W), np.float32); lab = np.zeros((H, W), np.uint8)
    lock = fr['locked'] / 12.0
    P -= Wd.sky()
    # 1 · the torn hole: the Empyrean behind it greys under the lock and comes back after
    o1 = fr['hole1_open']; hole, rim = hole1_masks(o1)
    if hole.any():
        shade = np.clip(RN / (max(o1, 1e-3) * TR), 0, 1) ** 6
        flare = math.exp(-((t - SC['together_t']) / .45) ** 2)
        b1 = beyond1() * (1 - .35 * shade); b1 = b1 + (1 - b1) * .55 * flare
        grey = 1 - E.ruled(np.full((H, W), 2.2, np.float32), 3.0)
        b1 = b1 * (1 - .75 * lock) + grey * .75 * lock
        P[hole] = b1[hole]; P[rim] = 1.0 - .15 * np.clip(FIB[rim], 0, 1); lab[hole] = C.HOLE1
    # 2 · the square
    x0, y0, x1, y1 = sq_rect(); side = x1 - x0; o2 = fr['hole2_open']; st = fr['stitches']
    if SC['together_t'] + .6 <= t < T_CUT: prick(P, t, (x0, y0, x1, y1), SC['together_t'] + .6, T_CUT - .2)
    if t >= T_CUT - .02 and (o2 > 0 or st < 5): knife_line(P, t - T_CUT, (x0, y0, x1, y1))
    if o2 > 0:
        rev = int(round(side * o2))
        b2 = beyond2()[y0:y0 + rev, x0:x1].copy()
        if fr['voice']:   # the switchboard lights with the voice, a row at a time
            row = int(((t - T_LINE) * 4) % 6)
            yy = np.arange(rev)[:, None]; on = ((yy // 11) == row) & (b2 > .9)
            b2[on] = 1.0; b2[((yy // 11) == row) & (b2 <= .9)] *= .6
        P[y0:y0 + rev, x0:x1] = b2; lab[y0:y0 + rev, x0:x1] = C.HOLE2
        flap(P, (x0, y0 + rev, x1, y1), Wd.sky()[y0:y1, x0:x1])
    if st > 0 or (o2 == 0 and t > T_ST5): scar(P, (x0, y0, x1, y1), st)
    # 3 · the hill, the field, the derrick
    sP, sA, _ = static_back(); m = sA > .01; P[m] = P[m] * (1 - sA[m]) + sP[m] * sA[m]
    passing = [i for i in range(12) if fr['souls'][i]['state'] in ('RISING', 'DESCENDING') and abs(fr['souls'][i]['out'] - .5) < .12]
    tower(P, lab, jolt=1.5 if passing else 0.0)
    # 4 · the souls (computed before the line so the threads reach their hooks)
    souls_at = [S.soul_xy(fr, i) for i in range(13)]
    lab_line = line_hook(P, fr, t, souls_at)
    saw(P, lab, fr, t)
    stitcher(P, lab, fr, t)
    for k, mk in lab_line.items(): lab[mk] = k
    for i in range(12):
        p = souls_at[i]
        if p is None: continue
        s = fr['souls'][i]
        locked = s['state'] == 'LOCKED'
        c = K.soul(i)
        if not locked and i % 2: c = c.flip()                    # free: each its own way; held: all face the line
        # the lean leads the swing by an eighth of its period (sway plus its own normalised speed): at the unison, when
        # every swing passes the middle together, all twelve lean the same way at once; before and after it each leans
        # its own way (critic round 1, repair 11)
        tilt = -16.0 * (SWAY[f, i] + VEL[f, i]) * s['out']
        if s['state'] in ('RISING', 'DESCENDING'): tilt += 6 * math.sin(t * 7 + i)
        cr = F.rotate(c, tilt, c.anchor)
        # the lean turns the figure about its hook; its mass is set back over the score's x, so the lean shows the swing
        # without moving where the soul is (the Meter reads the souls' centres: they stay the score's)
        dx = _cx(cr) - _cx(c)
        a = F.paste(P, cr, p[0] - dx, p[1], flat=.9 if locked else 0.0)
        lab[a > .5] = C.SOUL + i
    p = souls_at[12]
    if p is not None:                                             # Number 13: on its side, its back to the hook
        s = fr['souls'][12]
        tilt = -90 + 22 * s['sway'] * s['out'] + (1 - s['out']) * 40
        c = F.rotate(K.number13(), tilt)
        a = F.paste(P, c, p[0], p[1]); lab[a > .5] = C.SOUL + 12
        if rust is not None:
            hd = F.rotate(K.number13_head(), tilt); Z = np.ones((H, W), np.float32)
            rust[:] = np.maximum(rust, F.paste(Z, hd, p[0], p[1]))
    # 5 · the river and the cars (in front: a soul leaves its car through the roof)
    sh = 9 * t if t < 28 else 9 * 28 + 9 * (t - 28) + 90 * (t - 28) ** 2
    Wd.river(P, sh if river_shift is None else river_shift)
    for i in range(13):
        cx = S.car_x(fr, i)
        if cx < -60 or cx > W + 60: continue
        bob = .6 * math.sin(t * 2.1 + i * 1.7)
        cc = K.car(i)
        a = F.paste(P, cc, cx, S.ROAD_Y + bob); lab[a > .5] = C.CAR + i
        if fr['souls'][i]['state'] in ('IN_CAR', 'HOME'):
            wx = cx - cc.anchor[0] + cc.window[0]; wy = S.ROAD_Y + bob - cc.anchor[1] + cc.window[1]
            a = F.paste(P, K.soul_in_window(i), wx, wy)
            if i == 12 and rust is not None: rust[:] = np.maximum(rust, a)
    return P, lab
