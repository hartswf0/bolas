"""Kingdom II · Ernst. The held scene (the Kingdom II score, 720 frames, no dialogue): a hand draws a line in soapstone on
a plate, a torch follows it exactly, the piece drops free and is the Eelman, an eye is pierced, the hand goes; the line
lies still, then moves by itself, off the plate, to the foot of a pole; a cast Vulture falls onto the pole like a
meteorite. Night, in the yard of the workshop, the road beyond.

render(f) -> (P, light, verd, rust, labels): paper brightness, warm light, grey-green ink, rust ink, and the Kingdom II
label mask (uint8, 960 x 540) of exactly what is visible in that frame, layer by layer, nothing restaged. Labels as
part-2/tools/meter.py: 1 plate 2 drawn 3 kerf 4 hand (+ what it holds) 5 flame 6 the freed piece 7 eye 8 pole 9 vulture.
"""
import math, functools, numpy as np
from scipy import ndimage
import engrave as E
import frag as F
import kit as K
import kit2 as K2
import world
import stage2 as S
import line2 as L2

W, H, FPS = 960, 540, 24
PLATE, DRAWN, KERF, HAND, FLAME, EEL, EYE, POLE, VULTURE = 1, 2, 3, 4, 5, 6, 7, 8, 9
HORIZON = 300
GROUND = int(S.POLE['base'])                     # the yard's ground line at the pole's foot
DROP = 1.0                                       # the piece drops this far in its plate when it is free
NIGHT = .50
YY, XX = E.YY, E.XX


def smooth(a, b, t): return S.smooth(a, b, t)


def lerp(a, b, u): return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def stroke(pts, width, ss=4):
    """an anti-aliased stroke along a polyline (frame pixels), rasterised at ss x and reduced: a full-frame mask"""
    from PIL import Image as _I, ImageDraw as _D
    p = np.asarray(pts, float)
    out = np.zeros((H, W), np.float32)
    if len(p) < 1: return out
    m = width + 3
    x0, y0 = int(max(0, p[:, 0].min() - m)), int(max(0, p[:, 1].min() - m))
    x1, y1 = int(min(W, p[:, 0].max() + m + 1)), int(min(H, p[:, 1].max() + m + 1))
    if x1 <= x0 or y1 <= y0: return out
    im = _I.new('L', ((x1 - x0) * ss, (y1 - y0) * ss), 0); d = _D.Draw(im)
    q = [((x - x0) * ss, (y - y0) * ss) for x, y in p]
    r = width * ss / 2
    if len(q) > 1: d.line(q, 255, int(round(width * ss)), joint='curve')
    for x, y in (q[0], q[-1]): d.ellipse([x - r, y - r, x + r, y + r], 255)
    a = np.asarray(im.resize((x1 - x0, y1 - y0), _I.BOX), np.float32) / 255
    out[y0:y1, x0:x1] = a
    return out


@functools.lru_cache(None)
def drawing():
    """the soapstone's line: the Eelman's whole outline (kit2.outline_px), its arc length, and where its top (the cut
    line, w0..w8) ends"""
    p, k = K2.outline_px()
    p = np.vstack([p, p[:1]])
    return p, L2.arclen(p), k


def drawn_upto(u):
    p, L, _ = drawing(); return L2.upto(p, L, u * L[-1])


def soap_tip(u):
    p, L, _ = drawing(); return tuple(L2.point_at(p, L, u * L[-1])[0])


# ------------------------------------------------------------------ the static ground
@functools.lru_cache(None)
def sky_yard():
    """the night sky (Doré, plate 44), the road's embankment on the horizon, the yard (Doré's plain, its top rows)"""
    P = np.ones((H, W), np.float32)
    sky = world.sky_tall('night', HORIZON + 6)
    P = 1 - sky * .78
    rows = np.clip(YY - HORIZON, 0, None)
    yard = (YY >= HORIZON)
    gv = np.empty((H, W), np.float32); n = H - HORIZON
    src = world.ground_clean(W, n, 150)                       # Doré's plain, for the yard (no signatures)
    gv[HORIZON:] = src
    P = np.where(yard, .18 + .55 * gv * np.clip(1 - rows / 300, .35, 1), P)
    emb = (YY >= HORIZON - 4) & (YY < HORIZON + 10)
    P = np.where(emb, P * .45, P)
    P = np.minimum(P, 1 - E.polyline([(0, HORIZON - 4), (W, HORIZON - 5)], 1.2) * .8)
    return P.astype(np.float32)


@functools.lru_cache(None)
def ground():
    """sky_yard, and on it the forge (unlit), the bench, the pole: P and the pole's and bench's masks"""
    P = sky_yard().copy()
    # the forge, at the left, by the workshop's open side
    fc = K2.forge(250)
    F.paste(P, fc, 105, GROUND - 6)
    # the bench: a plank seen edge-on and four legs
    bx0, by0, bx1, by1 = S.BENCH
    bench = ((XX >= bx0) & (XX <= bx1) & (YY >= by0) & (YY <= by1)).astype(np.float32)
    for lx in (bx0 + 14, bx0 + 60, bx1 - 60, bx1 - 14):
        bench = np.maximum(bench, ((XX >= lx - 5) & (XX <= lx + 5) & (YY > by1) & (YY <= GROUND - 2)).astype(np.float32))
    wood = np.clip(.55 * E.hatch(.55, 0, 2.6) + .35 * E.hatch(.4, 90, 5.0), 0, 1)
    P = P * (1 - bench) + (1 - np.maximum(wood, .35)) * .8 * bench
    P = np.minimum(P, 1 - E.contour(bench > .5) * .9)
    # the pole: an iron post, hatched round, a flat cap for a perch
    px, top, base = S.POLE['x'], S.POLE['top'], S.POLE['base']
    pole = ((np.abs(XX - px) <= 6) & (YY >= top) & (YY <= base)) | ((np.abs(XX - px) <= 10) & (YY >= top - 2) & (YY <= top + 3))
    shade = np.clip((XX - (px - 6)) / 12, 0, 1)
    pink = np.clip(E.hatch(.25 + .6 * shade, 90, 2.4) + .25, 0, 1)
    P = np.where(pole, 1 - pink * .95, P)
    P = np.minimum(P, 1 - E.contour(pole) * .9) if False else P
    return P.astype(np.float32), pole, bench > .5


@functools.lru_cache(None)
def plate_steel():
    """the steel plate: ruled like a mill-finished plate, mottled with scale, a lit upper bevel, dark edges"""
    x0, y0, x1, y1 = [int(round(v)) for v in S.PLATE]
    r = np.random.default_rng(2)
    mott = E.smooth_noise((H, W), 30, r, 3)
    tone = np.clip(.42 + .05 * mott, .3, .6)
    ink = np.clip(E.hatch(tone, 90, 2.2) * .85 + E.hatch(np.clip(mott * .25 - .1, 0, 1), 78, 4.0) * .35, 0, 1)
    M = ((XX >= x0) & (XX < x1) & (YY >= y0) & (YY < y1))
    P = 1 - ink
    edge = M & ~ndimage.binary_erosion(M, iterations=2)
    P[edge] = .08
    P[(YY >= y0 + 2) & (YY < y0 + 4) & (XX >= x0 + 2) & (XX < x1 - 2)] = .9     # the bevel catches the light
    return P.astype(np.float32), M


@functools.lru_cache(None)
def soap_tex():
    r = np.random.default_rng(5)
    return np.clip(.9 + .18 * E.smooth_noise((H, W), 2, r, 1), .6, 1).astype(np.float32)


SOAP_W = 5.0                                     # the soapstone line: broad and pale, so it reads at phone size
KERF_W = 3.6


@functools.lru_cache(maxsize=8)
def drawn_mask(q):
    """the soapstone line drawn up to fraction q/600 of the whole outline"""
    return stroke(drawn_upto(q / 600), SOAP_W)


def kerf_mask(t):
    """the kerf at time t: the top line cut so far (line2: the torch at each waypoint at the score's time)"""
    return stroke(L2.kerf_pts(t), KERF_W)


# ------------------------------------------------------------------ the piece (the Eelman of Part II)
@functools.lru_cache(None)
def eel_rest_centroid():
    c = K2.eelman_line(1.0, True, 0.0)
    ys, xs = np.nonzero(c.alpha > .5)
    return (S.C0[0] - c.anchor[0] + xs.mean(), S.C0[1] - c.anchor[1] + ys.mean() + DROP)


def eel_state(t):
    """where the piece is at time t: (x, y) of its anchor (the waypoints' centroid), rotation (deg), wave, phase"""
    ox, oy = S.eel_offset(t)
    x, y = S.C0[0] + ox * W, S.C0[1] + oy * H + DROP
    # the figure's own centroid lies below and left of the waypoints' centroid; from 18.3 it is steered so that its own
    # centroid follows the score's path (c0 + offset) and leaves the plate when the score says it does
    cx, cy = eel_rest_centroid()
    k = smooth(18.3, 19.6, t)
    x += (S.C0[0] - cx) * k; y += (S.C0[1] - cy) * k
    rot = -9.0 * smooth(23.2, 24.6, t)                           # it raises its head toward the pole
    wave = 3.0 * smooth(18.2, 18.8, t) * (1 - smooth(23.6, 24.4, t))
    phase = (int((t - 18.0) * 6) % 8) if wave > 0 else 0
    return x, y, rot, round(wave, 1), phase


# ------------------------------------------------------------------ the look (round 2): it turns to the pole, looks up
LOOK = dict(turn=(25.2, 26.4), rise=(26.4, 27.7), slide=122.0, pivot=110.0, up=20.0)


def look_state(t):
    """after the Vulture lands: the flat steel turns about (edge-on, then the other face) so that its head is toward the
    pole, slides its head in to the pole's foot, then raises its head (pivoting on its tail end) to look up at the bird
    through the cut eye; after that it breathes. Returns (x, y, rot, wave, phase, flip, sx)."""
    x, y, rot, wave, phase = eel_state(min(t, 24.6))
    a, b = LOOK['turn']; u = min(1.0, max(0.0, (t - a) / (b - a)))
    flip = u >= .5
    sx = max(.06, abs(math.cos(math.pi * u)))
    x -= LOOK['slide'] * ease(u)
    if not flip:
        rot = -9.0 * (1 - .4 * ease(min(1.0, (t - 24.6) / .6)))      # a first small lift, toward the bird it has heard
        breath = 0.0
    else:
        r0, r1 = LOOK['rise']; v = ease(min(1.0, max(0.0, (t - r0) / (r1 - r0))))
        breath = 1.6 * math.sin(2 * math.pi * .45 * max(0.0, t - r1)) * ease(min(1.0, max(0.0, (t - r1) / .8)))
        rot = 5.0 + (LOOK['up'] - 5.0) * v + breath
        # pivot on the tail end: the anchor rises as the head does (see method.md)
        th = math.radians(rot); p = LOOK['pivot']
        x += -p * (1 - math.cos(th)); y += -p * math.sin(th)
    wave = 1.6 if t >= 24.9 else 0.0
    phase = int((t - 24.9) * 3.0) % 8 if wave else 0
    return x, y, rot, wave, phase, flip, sx


# ------------------------------------------------------------------ the hand and its tools
WAYPX = [tuple(p) for p in L2.WAY]
OFF = (-160.0, -230.0)                                       # where the hand goes when it leaves (its tool's tip)


def ease(u): return u * u * (3 - 2 * u)


def hand_state(t):
    """(tool, tip (x, y), flame on) or None. tool: 'soap' or 'torch'."""
    if t < 0.0 or t >= 16.5: return None
    p0 = WAYPX[0]
    eye = eye_at_rest()
    if t < 0.5: return 'soap', lerp(OFF, p0, ease(t / .5)), False
    if t < 4.0: return 'soap', soap_tip((t - .5) / 3.5), False
    rest = S.px(S.STAGE['hand_rest'])
    if t < 4.5: return 'soap', lerp(p0, rest, ease((t - 4.0) / .5)), False
    if t < 5.0: return 'torch', lerp(rest, p0, ease((t - 4.5) / .5)), False
    if t < 15.0: return 'torch', L2.torch_xy(t), True
    if t < 15.8:
        u = ease((t - 15.0) / .8); x, y = lerp(WAYPX[-1], eye, u); return 'torch', (x, y - 40 * math.sin(math.pi * u)), False
    if t < 15.85: return 'torch', eye, False
    if t < 16.1: return 'torch', (eye[0] + 2, eye[1] - 6), True        # the flame's edge on the eye: it is seen opening
    u = (t - 16.1) / .35; u = u * u
    return 'torch', lerp(eye, OFF, min(1, u)), False


@functools.lru_cache(None)
def eye_at_rest():
    c = K2.eelman_line(1.0, True, 0.0)
    return (S.C0[0] - c.anchor[0] + c.eye[0], S.C0[1] - c.anchor[1] + c.eye[1] + DROP)


@functools.lru_cache(None)
def torch_cut():
    c = K2.torch(150).flip()
    r = F.rotate(c, -52, c.anchor)
    return r


@functools.lru_cache(None)
def soap_cut():
    return F.rotate(K2.soapstone(36, 5), 14, (2.5, 0))


def tool_and_hand(tool, tip):
    """[(cut, x, y)] for the tool and the hand, the tool's working end at tip"""
    hc = K2.hand(205)
    if tool == 'soap':
        s = soap_cut()                                       # anchor: its butt; tip 36 px further along
        a = math.radians(14); dx, dy = -36 * math.sin(a), 36 * math.cos(a)
        bx, by = tip[0] - dx, tip[1] - dy
        return [(s, bx, by), (hc, bx + 2, by + 3)]
    tc = torch_cut()
    a = math.radians(52); gx, gy = tip[0] - 92 * math.cos(a) - 4, tip[1] - 92 * math.sin(a)
    return [(tc, tip[0], tip[1]), (hc, gx + 6, gy + 18)]


# ------------------------------------------------------------------ the Vulture
@functools.lru_cache(None)
def vulture_cut(height=100):
    body, head, pivot, feet = K.vulture(height)
    return K.combine(body, head, pivot[0], pivot[1])


VLOOK = (27.0, 27.5)


def vulture_looking(u, t):
    """the Vulture turns its head round and down, to the eel at the foot of its pole (u 0..1), then keeps it there,
    the head tilting a little as a bird's does"""
    height = 100
    body, hc, mc, g, pivot, feet = K.vulture_parts(height)
    flip = u >= .5
    h = K.vulture_head(height, .01, flip)
    sx = max(.15, abs(math.cos(math.pi * u)))
    if sx < .995: h = F.squash(h, sx, 1)
    tilt = 24.0 * ease(u) + 3.0 * math.sin(2 * math.pi * .6 * max(0.0, t - VLOOK[1]))
    hr = F.rotate(h, tilt if flip else -tilt * .3)
    return K.combine(body, hr, pivot[0], pivot[1])


def vulture_feet(t):
    if t < S.VULT[0]: return None
    end = (S.POLE['x'] + 4, S.POLE['top'] - 1)
    start = (S.STAGE['vulture_from'][0] * W + 60, S.STAGE['vulture_from'][1] * H - 60)
    u = min(1.0, (t - S.VULT[0]) / (S.VULT[1] - S.VULT[0]))
    s = u ** 2.2                                             # it falls, faster and faster, and stops dead
    return lerp(start, end, s)


# ------------------------------------------------------------------ the frame
def _put(P, lab, c, x, y, label, light=None, lv=0.0, flat=0.0, mask_out=None):
    a = F.paste(P, c, x, y, flat=flat)
    if label is not None: lab[a > .5] = label
    elif mask_out is not None: lab[a > .5] = 0
    if light is not None and lv: light[:] = np.maximum(light, a * lv)
    return a


def cars(t, light):
    """the river of cars on the embankment: headlights, moving right to left, some left to right"""
    r = np.random.default_rng(77)
    for i in range(16):
        sp = r.uniform(40, 90) * (1 if i % 3 else -1); ph = r.uniform(0, W + 200)
        x = (ph - sp * t) % (W + 200) - 100; y = HORIZON - 6 + (i % 2) * 1.5
        d = (XX[HORIZON - 12:HORIZON + 2] - x) ** 2 / 9 + (YY[HORIZON - 12:HORIZON + 2] - y) ** 2 / 1.5
        light[HORIZON - 12:HORIZON + 2] = np.maximum(light[HORIZON - 12:HORIZON + 2], np.exp(-d) * .9)


def render(f):
    t = f / FPS
    G, pole, bench = ground()
    P = G.copy(); lab = np.zeros((H, W), np.uint8)
    light = np.zeros((H, W), np.float32); verd = np.zeros((H, W), np.float32); rust = np.zeros((H, W), np.float32)
    lab[pole] = POLE
    cars(t, light)
    # the forge's fire: lit until the hand has gone, then it dies down (so the line's silence is dark)
    fire = .85 * (1 - smooth(15.2, 16.6, t)) * (1 + .08 * math.sin(t * 9.1) * math.sin(t * 3.7))
    if fire > .01:
        fx, fy = 105, GROUND - 6 - 250 * .62
        d = np.hypot(XX - fx, (YY - fy) * 1.4)
        light = np.maximum(light, fire * np.exp(-(d / 40) ** 2))
    # the plate (with its hole once the piece has gone from it)
    sP, sM = plate_steel()
    free = t >= S.FREE
    hole = None
    if free:
        ec = K2.eelman_line(1.0, False, 0.0)                  # the hole is the whole piece (it was pierced after)
        hole = np.zeros((H, W), np.float32)
        x0, y0 = int(round(S.C0[0] - ec.anchor[0])), int(round(S.C0[1] - ec.anchor[1] + DROP))
        hole[y0:y0 + ec.h, x0:x0 + ec.w] = ec.alpha[:min(ec.h, H - y0), :min(ec.w, W - x0)]
        hole = np.maximum(hole, ndimage.uniform_filter(hole, 3)) * sM
    pm = sM.astype(np.float32) if hole is None else sM * (1 - (hole > .5))
    P = P * (1 - pm) + sP * pm
    lab[pm > .5] = PLATE
    if hole is not None:                                     # through the hole, the night; its edge cut black
        hm = (hole > .5) & sM
        P[hm] = P[hm] * .25
        P = np.minimum(P, 1 - E.contour(hole > .5) * .9 * sM)
    # the line: drawn, then cut
    hs = hand_state(t)
    if not free:
        dq = int(round(600 * min(1, max(0, (t - S.DRAW[0]) / (S.DRAW[1] - S.DRAW[0])))))
        if dq > 0:
            dm = drawn_mask(dq)
            P = P * (1 - dm) + dm * soap_tex() * .97
            light = np.maximum(light, dm * .28)                 # chalk catches the forge light
            lab[dm > .45] = DRAWN
        if t >= S.CUT[0]:
            km = kerf_mask(min(t, S.CUT[1]))
            P = P * (1 - km) + .02 * km
            lab[km > .45] = KERF
            # the cut glows behind the torch, cooling
            if t < S.CUT[1] + 1.0:
                for back in np.linspace(0, .9, 10):
                    tb = t - back
                    if tb < S.CUT[0] or tb > S.CUT[1]: continue
                    x, y = L2.torch_xy(tb)
                    d = np.hypot(XX - x, YY - y)
                    light = np.maximum(light, km * np.exp(-(d / 5) ** 2) * (1 - back / .9) * .95)
    # the piece, free
    if free:
        flip, sx = False, 1.0
        if t >= 24.6: x, y, rot, wave, phase, flip, sx = look_state(t)
        elif t >= S.MOVE: x, y, rot, wave, phase = eel_state(t)
        else: x, y, rot, wave, phase = S.C0[0], S.C0[1] + DROP, 0.0, 0.0, 0
        eye_on = t >= S.PIERCE
        c, (ex, ey) = K2.eelman_pose(1.0, 0, rot, flip, wave, eye_on, phase)
        if sx < .999:                                        # flat steel seen turning: edge-on, then its other face
            w0 = c.w; er = c.eye_r; c = F.squash(c, sx, 1.0); ex = ex * c.w / w0; c.eye_r = er
        a = F.paste(P, c, x, y)
        lab[a > .5] = EEL
        if eye_on:
            exf, eyf = x - c.anchor[0] + ex, y - c.anchor[1] + ey
            d = np.hypot(XX - exf, (YY - eyf) * 1.15)
            em = d <= c.eye_r + .6
            lab[em] = EYE
            P[em] = 1.0
            light = np.maximum(light, (d <= c.eye_r + 1).astype(np.float32) * .9)
    # the vulture
    vf = vulture_feet(t)
    if vf is not None:
        vc = vulture_cut() if t < VLOOK[0] else vulture_looking(min(1.0, (t - VLOOK[0]) / (VLOOK[1] - VLOOK[0])), t)
        a = F.paste(P, vc, vf[0], vf[1])
        lab[a > .5] = VULTURE
        verd = np.maximum(verd, a)
        if t < S.VULT[1]:                                    # a meteor's trail, ruled, behind it
            u = (t - S.VULT[0]) / (S.VULT[1] - S.VULT[0])
            sx, sy = vulture_feet(max(S.VULT[0], t - .25))
            tr = E.polyline([(sx, sy - 40), (vf[0], vf[1] - 40)], 6) * (.4 + .5 * u)
            light = np.maximum(light, tr * (lab != VULTURE) * .6)
    # the hand, its tool, the flame
    if hs is not None:
        tool, tip, lit = hs
        for c, x, y in tool_and_hand(tool, tip):
            a = F.paste(P, c, x, y)
            lab[a > .5] = HAND
        if lit:
            fl = .85 + .15 * math.sin(t * 47) * math.sin(t * 13)
            d = np.hypot(XX - tip[0], YY - tip[1])
            core = d <= 4.5
            P[core] = 1.0
            lab[core] = FLAME
            light = np.maximum(light, np.exp(-(d / 6) ** 2) * fl)
            light = np.maximum(light, np.exp(-(d / 70) ** 2) * .38 * fl)      # the work lit by it
            r = np.random.default_rng(f)                                       # sparks, falling
            for _ in range(14):
                ang = r.uniform(.3, 2.8); L = r.uniform(6, 30)
                sx, sy = tip[0] + math.cos(ang) * L, tip[1] + math.sin(ang) * L * 1.2 + L * L / 60
                sp = (np.abs(XX[int(sy) - 2:int(sy) + 3, int(sx) - 2:int(sx) + 3] - sx) < 1.0) & (np.abs(YY[int(sy) - 2:int(sy) + 3, int(sx) - 2:int(sx) + 3] - sy) < 1.0)
                if 0 < sy < H - 3 and 0 < sx < W - 3:
                    light[int(sy) - 2:int(sy) + 3, int(sx) - 2:int(sx) + 3] = np.maximum(light[int(sy) - 2:int(sy) + 3, int(sx) - 2:int(sx) + 3], sp * .95)
    return P, light, verd, rust, lab


def frame_rgb(f):
    P, light, verd, rust, lab = render(f)
    return world.to_rgb(P, NIGHT, None, light, verd), lab
