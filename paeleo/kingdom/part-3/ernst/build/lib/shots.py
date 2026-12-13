"""Kingdom III · Ernst. The pictures of every shot but the held scene, read from timing/kingdom.json (the Cyberiad's
rule: the picture reads the timing; nothing is hand-synced). Each shot is a function (shot, t) -> (P paper, night,
rust mask or None) on the 960x540 page; render.py turns it to RGB, prints the plate rule and the running caption.

The double act is always the same two cut figures: the Meteorite Vulture (Yarrell's Egyptian Vulture, cut along its
contour, on a pole; its head nods on a pivot when it speaks, slowly) and the Eelman (shade 2 on the Conger, pointed
hat, barbed tail, hung on two wires; it swings and shivers when it speaks, quickly). Speech drives them through the
per-frame loudness envelope build_sound.py writes for each line."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import kit as K
import stage as S
import world as Wd
import scene as SN
import card as CD

W, H = 960, 540
XX, YY = E.XX, E.YY


# ------------------------------------------------------------------ timing helpers
def env_at(shot, who, t):
    for ln in shot.get('lines', []):
        if ln['who'] == who and ln['t0'] <= t < ln['t1']:
            e = ln['env']; return float(e[min(len(e) - 1, int((t - ln['t0']) * 24))])
    return 0.0


def cue(shot, k):
    for c in shot.get('cues', []):
        if c['k'] == k: return c['at'], c.get('to', c['at'])
    return None


def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def ink(P, m, k=1.0): P[:] = np.minimum(P, 1 - m * k)


# ------------------------------------------------------------------ the double act
@functools.lru_cache(None)
def _pole(x, top, bottom, w):
    """a cast pole: outline, vertical hatching shading to the right, a collar under the bird"""
    out = E.polyline([(x, top), (x, bottom)], w); inner = E.polyline([(x, top + 2), (x, bottom)], max(1.0, w - 3))
    tone = np.clip((XX - (x - w / 2)) / w, 0, 1) * .75 + .12
    hat = E.hatch(tone, 0, 2.6) * (inner > .5)
    col = E.polyline([(x - w * .9, top + 4), (x + w * .9, top + 4)], 4)
    P = np.ones((H, W), np.float32); ink(P, out); P[inner > .5] = 1 - hat[inner > .5]; ink(P, col)
    return P, np.maximum(out, col)


def vulture(P, x, foot, height, t, e, pole=True, shadow=None):
    """the Meteorite Vulture on its pole, feet at (x, foot); e = speech envelope (the head nods, slowly)"""
    body, head, pivot, feet = K.vulture(height)
    if pole:
        pP, pA = _pole(int(x + 4), int(foot - 2), H, int(max(8, height * .075)))
        m = pA > .01; P[m] = P[m] * (1 - pA[m]) + pP[m] * pA[m]
    nod = -9.0 * e * (.5 + .5 * math.sin(t * 4.0)) - 1.2 * math.sin(t * .7)
    hc = F.rotate(head, nod, head.anchor)
    hx, hy = x - feet[0] + pivot[0], foot - feet[1] + pivot[1]
    if shadow:
        dx, dy, k = shadow
        F.paste(P, body, x + dx, foot + dy, alpha_scale=k, flat=1); F.paste(P, hc, hx + dx, hy + dy, alpha_scale=k, flat=1)
    F.paste(P, body, x, foot); F.paste(P, hc, hx, hy)


def eelman(P, x, y, length, t, e, wire_top=0, shadow=None):
    """the Eelman on two wires, its back at (x, y); e = speech envelope (it swings and shivers, quickly)"""
    c = K.eelman(length)
    ang = 1.6 * math.sin(t * 1.1) + 6.0 * e * math.sin(t * 13.0)
    bob = 3.0 * e * math.sin(t * 17.0) + 1.5 * math.sin(t * .9)
    for dx in (-length * .12, length * .16):
        ax = x + dx * math.cos(math.radians(ang)); ay = y + bob - dx * math.sin(math.radians(ang))
        ink(P, E.polyline([(x + dx * 1.3, wire_top), (ax, ay)], .9), .85)
    cr = F.rotate(c, ang)
    if shadow:
        dx, dy, k = shadow; F.paste(P, cr, x + dx, y + bob + dy, alpha_scale=k, flat=1)
    F.paste(P, cr, x, y + bob)


# ------------------------------------------------------------------ traffic
def traffic(P, xs, road=S.ROAD_Y, w=60, t=0.0, who=range(13), bob=.6, soul_h=None, rust=None):
    soul_h = soul_h or int(round(13 * w / 60))
    for i, cx in zip(who, xs):
        if cx < -w or cx > W + w: continue
        cc = K.car(i, w); b = bob * math.sin(t * 2.1 + i * 1.7)
        F.paste(P, cc, cx, road + b)
        wx = cx - cc.anchor[0] + cc.window[0]; wy = road + b - cc.anchor[1] + cc.window[1]
        a = F.paste(P, K.soul_in_window(i, soul_h), wx, wy)
        if rust is not None and i == 12: rust[:] = np.maximum(rust, a)


def queue(n, front, spacing, v, t):
    return [front + v * t - k * spacing for k in range(n)]


def text_mask(s, x, y, size, kind='serif_b', anchor='mm'):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x, y), s, font=CD.font(kind, size), fill=255, anchor=anchor)
    return np.asarray(im, np.float32) / 255


# ------------------------------------------------------------------ dawn
SUN = (488, 300, 50)


@functools.lru_cache(None)
def dawn_back():
    """sky ruled lighter round a low engraved sun; rays ruled out of it; the hill and its field (no machines yet)"""
    sx, sy, r = SUN
    d = np.hypot(XX - sx, (YY - sy) * 1.3)
    sky = Wd.sky() * np.clip((d - r) / 260.0, .12, 1)
    P = 1 - sky
    th = np.arctan2(YY - sy, XX - sx)
    rays = ((np.abs(((th * 36 / math.pi) % 2) - 1) < .10) & (d > r + 8) & (d < 520) & (YY < sy)).astype(np.float32)
    rays *= np.clip(1 - (d - r) / 520, 0, 1) * .55
    P = np.minimum(P, 1 - rays)
    disk = d < r; rim = np.abs(d - r) < 1.1
    P[disk] = 1.0 - .55 * E.ruled(np.clip((d[disk] / r) ** 4 * 1.6, 0, 1.6)[None, :], 3.0, yy=YY[disk][None, :])[0]
    P[rim] = .15
    sP, sA, _ = SN.static_back(); m = sA > .01; P[m] = P[m] * (1 - sA[m]) + sP[m] * sA[m]
    return P.astype(np.float32)


def dawn(shot, t):
    P = dawn_back().copy()
    Wd.river(P, 7 * t)
    traffic(P, queue(13, 880, 70, 6.0, t), t=t)
    vulture(P, 104, 292, 190, t, env_at(shot, 'V', t))
    eelman(P, 770, 214, 300, t, env_at(shot, 'E', t))
    night = .32 * (1 - ease(t / 7.0))
    return P, night, None


# ------------------------------------------------------------------ the new machines: a panorama, panned on its cues
PAN_W = 3 * W
GROUND = 512


@functools.lru_cache(None)
def pano_back():
    s = Wd.sky(); sky = np.concatenate([s, s[:, ::-1], s], 1)
    P = 1 - sky
    yy, xx = np.mgrid[0:H, 0:PAN_W].astype(np.float32)
    rng = np.random.default_rng(8)
    edge = GROUND + 3 * np.sin(xx[0] / 140.0) + 2 * np.sin(xx[0] / 37.0)
    below = yy >= edge[None, :]
    depth = np.clip((yy - edge[None, :]) / 30, 0, 1)
    ph = (yy - edge[None, :]) % 4.0; dd = np.minimum(ph, 4 - ph)
    g = np.clip(.4 + 1.6 * depth + .5 - dd, 0, 1)
    P[below] = 1 - g[below]
    crest = np.abs(yy - edge[None, :]) < 1.1; P[crest] = .1
    for x in range(0, PAN_W, 4):
        if rng.random() < .5:
            y = edge[x]; L = rng.uniform(4, 10); lx = x + rng.uniform(-3, 3)
            n = int(L * 2)
            for k in range(n):
                py, px = int(y - k / 2), int(x + (lx - x) * k / n)
                if 0 <= py < H and 0 <= px < PAN_W: P[py, px] = min(P[py, px], .2)
    return P.astype(np.float32)


CENTRES = (480, 1440, 2400)


def pano_cam(shot, t):
    saw = cue(shot, 'saw')[0]; tow = cue(shot, 'tower')[0]; sti = cue(shot, 'stitcher')[0]
    x = CENTRES[0]
    x += (CENTRES[1] - CENTRES[0]) * ease((t - tow) / 1.8)
    x += (CENTRES[2] - CENTRES[1]) * ease((t - sti) / 1.8)
    return x - W / 2


def wide_at(shot):
    return shot['lines'][5]['t0'] - .4


@functools.lru_cache(None)
def stage_still():
    P, lab = SN.frame(0); return P


def machines(shot, t):
    if t >= wide_at(shot):                         # the three, small, in their places on the hill: the stage
        P = stage_still().copy(); Wd.river(P, 9 * t)
        traffic(P, [S.car_x(SN.FR[0], i) + 5 * (t - wide_at(shot)) for i in range(13)], t=t)
        return P, 0.0, None
    ox = pano_cam(shot, t); o = int(round(ox))
    P = pano_back()[:, o:o + W].copy()
    t_saw = cue(shot, 'saw')[0]; t_sti = cue(shot, 'stitcher')[0]; t_tow = cue(shot, 'tower')[0]
    # the Sky Saw: a pole from the ground, a blade at its head; after its cue it spins and strikes, and tears the sky
    px, py = 300 - ox, GROUND + 4
    strokes = [t_saw + 1.0 + 2.2 * k for k in range(6)]
    b = 0.0
    for ts in strokes:
        dt = t - ts
        if -.25 < dt < .5: b = max(b, ease((dt + .25) / .25) if dt < 0 else 1 - ease(dt / .5))
    bx, by = 560 - ox - 40 * b, 210 - ox * 0 - 50 * b
    hx, hy, hr = 470 - ox, 92, 78 * min(1.0, sum(1 for s_ in strokes if s_ <= t) / 4)
    if hr > 1:
        th = np.arctan2(YY - hy, XX - hx); rr = np.hypot(XX - hx, (YY - hy) * 1.6)
        R = hr * SN.TH[((th % (2 * np.pi)) / (2 * np.pi) * 720).astype(int) % 720]
        hole = rr < R; rim = (rr >= R) & (rr < R + 4)
        b1 = SN.beyond1(); ys_, xs_ = np.nonzero(hole)
        P[hole] = b1[np.clip(ys_ - int(hy) + S.HOLE1['cy'], 0, H - 1), np.clip(xs_ - int(hx) + S.HOLE1['cx'], 0, W - 1)]
        P[rim] = 1.0
        ink(P, (np.abs(rr - R - 4) < .8).astype(np.float32), .7)
    pole = E.polyline([(px, py), (bx, by)], 13); core = E.polyline([(px, py), (bx, by)], 5)
    ink(P, pole); P[core > .5] = np.maximum(P[core > .5], .62)
    for u in (.18, .4, .62, .82):
        cx, cy = px + (bx - px) * u, py + (by - py) * u
        ink(P, (np.hypot(XX - cx, YY - cy) < 11).astype(np.float32))
    spin = (t - t_saw) * 240 if t > t_saw else 0.0
    bl = F.rotate(K.saw_blade(112), spin % 360); F.paste(P, bl, bx, by, flat=.3)
    for k, ts in enumerate(strokes):
        dt = t - ts
        if 0 <= dt < .5:
            r = np.random.default_rng(300 + k)
            for j in range(16):
                ang = r.uniform(-2.8, -.3); sp = r.uniform(120, 320)
                fx = bx - 70 + math.cos(ang) * sp * dt; fy = by - 80 + math.sin(ang) * sp * dt + 400 * dt * dt
                mm = np.hypot(XX - fx, YY - fy) < r.uniform(2, 5); P[mm] = 1.0 if j % 2 else .1
    # the Control Tower: the derrick, its tank, chains; a soul comes up through it to the tank, again and again
    tx = 1440 - ox
    F.paste(P, K.derrick(352), tx, GROUND + 2)
    F.paste(P, K.tank(84), tx, GROUND + 2 - 352 + 6)
    for dx, L_ in ((-40, 60), (42, 44)):
        x = tx + dx; y0 = GROUND - 352 - 12
        for k in range(0, L_, 6): ink(P, E.polyline([(x, y0 + k), (x + 1, y0 + k + 4)], 2.2))
    if t > t_tow:
        per = 3.4; k = int((t - t_tow) // per); u = ((t - t_tow) % per) / per
        sy = GROUND - 40 - u * (352 - 30); sx = tx + 16 * math.sin(t * 2.6)
        al = min(1.0, u / .12, (1 - u) / .2)
        c = K.soul(k % 12, 92); c = F.rotate(c if k % 2 else c.flip(), 8 * math.sin(t * 3.3))
        F.paste(P, c, sx, sy, alpha_scale=max(0.0, al), flat=.35)
    # the Sky Stitcher: the Singer, its needle bar; a mast with a cross-arm and a needle; it sews a square shut
    base, bar, (bx0, by0), sc = K.singer(360)
    gx = 2400 - ox; F.paste(P, base, gx, GROUND + 2)
    left, top = gx - base.w / 2, GROUND + 2 - base.h
    jab = 0.0; n_st = 0
    if t > t_sti + .8:
        st_times = [t_sti + .8 + .62 * k for k in range(5)]
        n_st = sum(1 for s_ in st_times if s_ <= t)
        for ts in st_times:
            dt = t - ts
            if -.1 < dt < .16: jab = max(jab, 1 - abs(dt - .03) / .13)
    F.paste(P, bar, left + bx0, top + by0 + 16 * jab, anchor=(0, 0))
    mx = left + bx0 + bar.w * .45; my = top + by0 + 16 * jab
    mtop = 38.0; ax, ay = mx - 150, mtop + 6
    ink(P, E.polyline([(mx, my), (mx, mtop)], 7)); P[E.polyline([(mx, my), (mx, mtop)], 2) > .5] = .65
    ink(P, E.polyline([(mx + 10, mtop + 2), (ax, ay)], 5)); ink(P, E.polyline([(mx, mtop + 46), (mx - 60, mtop + 6)], 2.2))
    nd = 70 + 22 * jab; ink(P, E.polyline([(ax, ay), (ax, ay + nd)], 3))
    eye = np.abs(np.hypot(XX - ax, (YY - (ay + 9)) / 2.6) - 2.2) < .9; P[eye] = 1.0
    sp = (left + 88 * sc, top + 20 * sc)
    ink(P, E.polyline([sp, (mx - 6, my - 12), (mx - 6, mtop + 8), (ax + 3, ay + 3), (ax, ay + nd)], 1.0), .8)
    if t > t_sti:
        SN.scar(P, (ax - 78, 78, ax - 6, 150), n_st)
    return P, 0.0, None


# ------------------------------------------------------------------ premise: the two-shot over the stage; the count
def premise(shot, t):
    P = stage_still().copy(); Wd.river(P, 6 * t)
    tc = cue(shot, 'count')[0]
    v = 5.0
    tt = t if t < tc else tc + 1.2 * (1 - math.exp(-(t - tc) / 1.2))       # the river slows to a stop for the count
    xs = queue(13, 935 - v * (tc + 1.2), 66, v, tt)
    rust = np.zeros((H, W), np.float32)
    traffic(P, xs, t=t, rust=rust)
    if t >= tc:
        for k in range(13):
            tk = tc + .2 + .2 * k
            if t < tk: break
            a = min(1.0, (t - tk) / .12)
            m = text_mask(str(k + 1), xs[k], S.ROAD_Y - 42, 22 if k < 12 else 28) * a
            ink(P, m)
            if k == 12: rust = np.maximum(rust, m)
    vulture(P, 300, 300, 150, t, env_at(shot, 'V', t))
    eelman(P, 830, 74, 190, t, env_at(shot, 'E', t))
    return P, 0.0, rust


# ------------------------------------------------------------------ the road, close: rites and the thirteenth
ROAD2 = 440


@functools.lru_cache(None)
def road_back(scar=False):
    """close on the river: sky, the hill's crest lifted, a deep strip of Doré's sea"""
    P = 1 - Wd.sky()
    sP, sA, _ = SN.static_back()
    lift = S.RIVER_TOP - (ROAD2 - 44)
    sP2, sA2 = sP[lift:], sA[lift:]; Pt = P[:H - lift]
    Pt[:] = Pt * (1 - sA2) + sP2 * sA2
    if scar: SN.scar_only(P)
    return P.astype(np.float32)


@functools.lru_cache(None)
def sea_deep():
    s = Wd.sea_strip(); h = H - (ROAD2 - 44)
    return np.asarray(Image.fromarray(s).resize((s.shape[1], h), Image.LANCZOS), np.float32)


def river_close(P, shift):
    y0 = ROAD2 - 44; s = sea_deep(); off = 200 + int(shift) % max(1, s.shape[1] - W - 400)
    P[y0:, :] = s[:, off:off + W]
    edge = y0 + Wd.TORN[:W] * 1.5
    band = (YY >= edge[None, :] - 3) & (YY <= edge[None, :] + 1); P[band] = 1.0
    line = np.abs(YY - (edge[None, :] + 1.8)) < .8; P[line] = np.minimum(P[line], .25)


@functools.lru_cache(None)
def weir():
    c = F.cut('eel_weir', poly=[(170, 145), (750, 88), (752, 395), (170, 395)], width=420, mode='poly', lo=1, hi=99, gamma=.9)
    c.anchor = (c.w / 2, c.h); return c


def rites(shot, t):
    P = road_back().copy()
    hush = cue(shot, 'hush')[0]; b0, b1 = cue(shot, 'burden'); c0, c1 = cue(shot, 'consecrate')
    tt = t if t < hush else hush + .8 * (1 - math.exp(-(t - hush) / .8))
    river_close(P, 10 * tt)
    xs = queue(6, 880, 172, 11.0, tt)
    # the Burden: eel-bucks from Yarrell's weir, let down on chains onto the roofs, and carried
    u = ease((t - b0) / max(.5, b1 - b0))
    carry = (xs[2] + xs[3]) / 2
    roof = ROAD2 - 150 * .46 * .86
    wy = -40 + (roof + 6 - (-40)) * u
    if t > b0 - .5:
        for dx in (-150, 150):
            ax, ay, bx_, by_ = carry + dx * 1.15, -4.0, carry + dx * .92, wy - weir().h * .78
            L = math.hypot(bx_ - ax, by_ - ay); n = int(L // 8)
            for k in range(n):
                u0, u1 = k / max(1, n), (k + .7) / max(1, n)
                ink(P, E.polyline([(ax + (bx_ - ax) * u0, ay + (by_ - ay) * u0), (ax + (bx_ - ax) * u1, ay + (by_ - ay) * u1)], 2.4 if k % 2 else 1.4))
    traffic(P, xs, road=ROAD2, w=150, t=t, who=range(6), bob=1.2)
    if t > b0 - .5:
        F.paste(P, weir(), carry, wy + 2, flat=.15)
    # the Consecration: a light ruled down out of the sky, sparks at the roofs
    if t > c0:
        a = ease((t - c0) / .8) * (1 - .6 * ease((t - c1) / 2.0))
        th = np.arctan2(YY + 60, XX - 480)
        rays = (np.abs(((th * 48 / math.pi) % 2) - 1) < .07) & (YY < roof)
        P[rays] = P[rays] + (1 - P[rays]) * .8 * a
        r = np.random.default_rng(int(t * 24))
        if t < c1 + 1.5:
            for j in range(26):
                k = r.integers(0, 6); fx = xs[k] + r.uniform(-60, 60); fy = roof - r.uniform(0, 30)
                L = r.uniform(4, 10); ang = r.uniform(0, math.pi)
                ink(P, E.polyline([(fx - L * math.cos(ang), fy - L * math.sin(ang)), (fx + L * math.cos(ang), fy + L * math.sin(ang))], 1.2), a)
    return P, 0.0, None


def thirteen(shot, t):
    P = road_back(True).copy()
    river_close(P, 3 * t)
    d0, d1 = cue(shot, 'depart')
    u = max(0.0, t - d0)
    go = 18 * u * u / 2 if u < 6 else 18 * 18 + 108 * (u - 6) + 30 * (u - 6) ** 2
    xs = [690 + go] + [690 - 175 * k for k in range(1, 6)]
    rust = np.zeros((H, W), np.float32)
    who = [12, 0, 1, 2, 3, 4]
    traffic(P, xs, road=ROAD2, w=150, t=t if u == 0 else 0.0, who=who, soul_h=34, rust=rust, bob=.8)
    # Number 13's broken line, trailing out of the window and flapping
    cx = xs[0]
    if cx < W + 200:
        cc = K.car(12, 150); wx = cx - cc.anchor[0] + cc.window[0] + 10; wy = ROAD2 - cc.anchor[1] + cc.window[1] - 8
        pts = [(wx - k * 9, wy - 4 - k * 2.2 + 6 * math.sin(t * 9 + k * .7) * k / 10) for k in range(12)]
        m = E.polyline(pts, 1.3); ink(P, m); rust[:] = np.maximum(rust, m)
        for j in range(3):
            q = pts[-1]; ink(P, E.polyline([q, (q[0] - 6, q[1] + (j - 1) * 4)], .8))
    return P, 0.0, rust


# ------------------------------------------------------------------ aftermath and night: the sky keeps its holes
@functools.lru_cache(None)
def after_back():
    P, lab = SN.frame(719)
    return P


def aftermath(shot, t):
    P = after_back().copy(); Wd.river(P, 8 * t)
    traffic(P, queue(12, 820, 64, 4.0, t), t=t, who=range(12))
    vulture(P, 70, 410, 190, t, env_at(shot, 'V', t))
    eelman(P, 800, 310, 260, t, env_at(shot, 'E', t))
    return P, 0.0, None


@functools.lru_cache(None)
def night_back():
    """the same hill at night: the sky ruled dense, the torn hole lit from behind, the scar, a few stars"""
    P = 1 - Wd.sky(1.0)
    hole, rim = SN.hole1_masks(1.0)
    b1 = SN.beyond1(); P[hole] = .25 + .75 * b1[hole]; P[rim] = 1.0
    glow = np.exp(-np.clip(np.hypot((XX - S.HOLE1['cx']) / S.HOLE1['rx'], (YY - S.HOLE1['cy']) / S.HOLE1['ry']) - 1, 0, None) * 3)
    P = np.where(hole, P, P + (1 - P) * .35 * glow)
    SN.scar_only(P)
    rng = np.random.default_rng(13)
    for _ in range(70):
        x, y = rng.uniform(10, W - 10), rng.uniform(8, 300)
        if hole[int(y), int(x)] or abs(x - 640) < 50 and y < 90: continue
        r = rng.uniform(.8, 1.8)
        st = (np.hypot(XX - x, YY - y) < r)
        P[st] = 1.0
        if r > 1.4: P[(np.abs(XX - x) < .6) & (np.abs(YY - y) < 5)] = 1.0; P[(np.abs(YY - y) < .6) & (np.abs(XX - x) < 5)] = 1.0
    sP, sA, _ = SN.static_back(); m = sA > .01; P[m] = P[m] * (1 - sA[m]) + sP[m] * sA[m]
    return P.astype(np.float32)


def scar(shot, t):
    P = night_back().copy(); Wd.river(P, 2 * t)
    vulture(P, 120, 318, 210, t, env_at(shot, 'V', t), shadow=(14, 8, .45))
    eelman(P, 790, 300, 270, t, env_at(shot, 'E', t), shadow=(14, 8, .45))
    return P, .5, None


SHOTS = dict(dawn=dawn, machines=machines, premise=premise, rites=rites, aftermath=aftermath, thirteen=thirteen, scar=scar)
