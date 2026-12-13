"""Kingdom III · Ernst. The pictures of every shot but the held scene, read from timing/kingdom.json (the Cyberiad's
rule: the picture reads the timing; nothing is hand-synced). Each shot is a function (shot, t) -> (P paper, night,
rust mask or None) on the 960x540 page; render.py turns it to RGB, prints the plate rule and the running caption.

Pilot round 1 (the critic's repairs 1-5 and 14): every shot is cut, not held. script.json gives each line a camera
('cam') and each shot a first camera ('cam0'); a line's camera cuts in 0.2 s before the line, and a cue {k: cut}
cuts without a line. The setups are:
  wide / two / stage     the double act in its place, small or medium, over the shot's own ground
  V / E                  close: one of the two, large, against Doré's sky; the Vulture on one of two cast poles, and
                         from one close setup to the next it has hopped to the other pole
  saw / tower / stitcher the three machines, each in its own insert, demonstrating itself
  count                  the stage, the river stopped, the cars counted 1 to 13 from the left: 13 is the rightmost car,
                         the one that keeps its soul in the held scene
  road / road13          close on the river (rites; the departure), the Vulture in the foreground on its pole
  night / scar           the hill at night; the scar, close, its stitches catching the light, the Vulture under it
The double act acts. The Vulture (Yarrell's Egyptian Vulture, cut along its contour): its bill opens on its voice
(the lower mandible is cut from the plate along the line of the mouth), its head nods and pitches, turns (mirrored,
through edge-on) on the key lines, it breathes, shrugs, leans to speak. The Eelman (shade 2 on the Conger): it has
a mouth cut through the steel that opens on its voice, it swings and shivers when it speaks, lunges toward the
Vulture to argue, and turns its whole body away on its last line. Speech drives both through the per-frame
loudness envelope build_sound.py writes for each line."""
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
LAST = {}          # the boxes of the double act in the frame just drawn (render.py records them for the checks)


# ------------------------------------------------------------------ timing helpers
def env_at(shot, who, t):
    for ln in shot.get('lines', []):
        if ln['who'] == who and ln['t0'] <= t < ln['t1']:
            e = ln['env']; return float(e[min(len(e) - 1, int((t - ln['t0']) * 24))])
    return 0.0


def env_smooth(shot, who, t, w=.25):
    return sum(env_at(shot, who, t - w * k / 4) for k in range(5)) / 5


def cue(shot, k):
    for c in shot.get('cues', []):
        if c['k'] == k: return c['at'], c.get('to', c['at'])
    return None


def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def bump(t, a, d):
    """0 -> 1 -> 0 over [a, a + d]"""
    u = (t - a) / d
    return math.sin(math.pi * u) ** 2 if 0 <= u <= 1 else 0.0


def ink(P, m, k=1.0): P[:] = np.minimum(P, 1 - m * k)


def cuts(shot):
    out = [(0.0, shot.get('cam0') or 'wide')]
    for ln in shot.get('lines', []):
        if ln.get('cam'): out.append((ln['t0'] - .2, ln['cam']))
    for c in shot.get('cues', []):
        if c['k'] == 'cut': out.append((c['at'], c['cam']))
    return sorted(out, key=lambda x: x[0])


def cam_at(shot, t):
    """(camera, its start, how many V setups came before it in this shot)"""
    cur, since, nv, prev = 'wide', 0.0, 0, None
    for a, c in cuts(shot):
        if a > t: break
        if c != prev:
            if c == 'V' and prev is not None: nv += 1
            cur, since, prev = c, a, c
    return cur, since, nv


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


def pole(P, x, top, w):
    pP, pA = _pole(int(x), int(top), H, int(w))
    m = pA > .01; P[m] = P[m] * (1 - pA[m]) + pP[m] * pA[m]


SHRUG = ('always finishing', 'saw thirteen', 'worries me', 'gets you', 'nothing to him')
LOOK = (-7.0, 5.0, -3.0, 8.0, -5.0, 3.0)


def vpose(shot, t):
    """the Vulture's acting, read from its lines: speech nods and opens the bill; each line has its own look (pitch);
    the key lines turn the head; some lines end in a shrug of the wings"""
    e = env_at(shot, 'V', t); es = env_smooth(shot, 'V', t)
    pitch = shrug = 0.0; toggles = []; count = 0.0
    vl = [l for l in shot.get('lines', []) if l['who'] == 'V']
    for k, l in enumerate(vl):
        s = l['say']; a, b = l['t0'], l['t1']
        if l.get('key') and 'count' in s:            # looks down at the river and counts, a bob per car
            w = ease((t - a + .3) / .4) * (1 - ease((t - b - 1.2) / .6)); pitch += -14 * w
            if a <= t < b + 1.0: count = 6 * math.sin(2 * math.pi * 3.2 * (t - a)) * w
        elif l.get('key') and 'saw thirteen' in s:   # turns its head away from the Eelman, and back
            toggles += [a + .45, b + 1.1]
        elif l.get('key') and 'go home' in s:        # turns its head away, looks up, and stays turned
            toggles += [a + .3]; pitch += 10 * ease((t - a - .3) / .6)
        elif 'see how it ends' in s:                 # turns to watch the sky, and keeps watching
            toggles += [a + 1.1]; pitch += 8 * ease((t - a - 1.1) / .8)
        elif 'gets you' in s:                        # looks away from the Eelman, and back
            toggles += [a + .25, b + .6]
        else:
            pitch += LOOK[k % len(LOOK)] * ease((t - a + .15) / .35) * (1 - ease((t - b - .3) / .4))
        if any(x in s for x in SHRUG): shrug += bump(t, b - .55, .75)
    flips, sx = 0, 1.0
    for a in toggles:
        u = (t - a) / .32
        if u >= .5: flips += 1
        if 0 <= u <= 1: sx = min(sx, max(.14, abs(math.cos(math.pi * u))))
    nod = -10.0 * e * math.sin(t * 4.6) - 1.6 * math.sin(t * .7) + count
    return dict(e=e, gape=int(round(min(16.0, 20 * e) / 2)) * 2, nod=nod, pitch=pitch, flip=flips % 2 == 1, sx=sx,
                shrug=shrug, lean=-3.5 * es)


def vulture(P, shot, t, x, foot, height, pole_on=True, shadow=None, up=0.0, rec=True):
    """the Meteorite Vulture, feet at (x, foot). up: an extra upward look in degrees (the scar insert)"""
    body, hc, mc, g, pivot, feet = K.vulture_parts(height)
    ps = vpose(shot, t)
    if pole_on: pole(P, x + 4, foot - 2, max(8, height * .075))
    sy = 1 + .012 * math.sin(2 * math.pi * .33 * t) + .07 * ps['shrug']
    b = F.squash(body, 1, sy)
    lean = ps['lean']
    if abs(lean) > .25: b = F.rotate(b, lean)
    dx, dy = pivot[0] - feet[0], (pivot[1] - feet[1]) * sy
    th = math.radians(lean)
    hx = x + dx * math.cos(th) + dy * math.sin(th); hy = foot - dx * math.sin(th) + dy * math.cos(th)
    h = K.vulture_head(height, ps['gape'], ps['flip'])
    if ps['sx'] < .995: h = F.squash(h, ps['sx'], 1)
    k = max(1.0, 250.0 / height)                                         # small in the frame: act bigger
    rot = ps['nod'] * k + ps['pitch'] + up + lean
    hr = F.rotate(h, rot if not ps['flip'] else -rot + 2 * lean)
    if shadow:
        sdx, sdy, k = shadow
        F.paste(P, b, x + sdx, foot + sdy, alpha_scale=k, flat=1); F.paste(P, hr, hx + sdx, hy + sdy, alpha_scale=k, flat=1)
    F.paste(P, b, x, foot); F.paste(P, hr, hx, hy)
    if rec:
        bx0, by0 = x - b.anchor[0], foot - b.anchor[1]; hx0, hy0 = hx - hr.anchor[0], hy - hr.anchor[1]
        LAST['V'] = [round(min(bx0, hx0)), round(min(by0, hy0)), round(max(bx0 + b.w, hx0 + hr.w)), round(max(by0 + b.h, hy0 + hr.h))]


def eelman(P, shot, t, x, y, length, wire_top=0, shadow=None, rec=True):
    """the Eelman on two wires, its back at (x, y): a mouth on its voice, a swing and a shiver, a lunge to argue, and on
    its last line (cue 'turn') its whole body turns away"""
    e = env_at(shot, 'E', t); es = env_smooth(shot, 'E', t, .4)
    flip, sx = False, 1.0
    c_ = cue(shot, 'turn')
    if c_:
        u = (t - c_[0]) / .45
        flip = u >= .5
        if 0 <= u <= 1: sx = max(.12, abs(math.cos(math.pi * u)))
    lvl = int(round(6 * min(1.0, e * 1.4))) if e > .08 else 0
    c = K.eelman_mouth(length, lvl, flip)
    if sx < .995: c = F.squash(c, sx, 1)
    x = x - (-1 if flip else 1) * .05 * length * es                       # leans in toward the Vulture to argue
    ang = 2.4 * math.sin(t * 1.3) + 7.0 * e * math.sin(t * 13.0) + (-1 if flip else 1) * 4.0 * es
    bob = 3.0 * e * math.sin(t * 17.0) + 1.8 * math.sin(t * .9)
    for dx in (-length * .12, length * .16):
        ax = x + dx * math.cos(math.radians(ang)); ay = y + bob - dx * math.sin(math.radians(ang))
        ink(P, E.polyline([(x + dx * 1.3, wire_top), (ax, ay)], max(.9, length / 330)), .85)
    cr = F.rotate(c, ang)
    if shadow:
        dx, dy, k = shadow; F.paste(P, cr, x + dx, y + bob + dy, alpha_scale=k, flat=1)
    F.paste(P, cr, x, y + bob)
    if rec:
        x0, y0 = x - cr.anchor[0], y + bob - cr.anchor[1]
        LAST['E'] = [round(x0), round(y0), round(x0 + cr.w), round(y0 + cr.h)]


# ------------------------------------------------------------------ the close setups
def sky_of(kind):
    return Wd.sky_dawn() if kind == 'dawn' else Wd.sky(1.0 if kind == 'night' else 0.0)


VPOLES = (300, 640)


@functools.lru_cache(None)
def close_back(kind, who):
    """Doré's sky, full frame; a far crest low down and Doré's plain under it; for the Vulture, two cast poles"""
    P = 1 - sky_of(kind)
    top = {'day': 398, 'dawn': 370, 'night': 390}[kind]             # the crest stands where Doré's sky ends
    crest = top + 5 * np.sin(np.arange(W) / 130.0) + 3 * np.sin(np.arange(W) / 41.0)
    g = Wd.plate_v('ground', W, int(225 * W / 1365) + 1)
    below = YY >= crest[None, :]
    rows = np.clip((YY - crest[None, :]).astype(int), 0, g.shape[0] - 1)
    gv = .30 + .70 * g[rows, XX.astype(int)]
    if kind == 'night': gv = gv * .55
    P = np.where(below, gv, P)
    ink(P, (np.abs(YY - crest[None, :]) < 1.1).astype(np.float32), .9)
    if who == 'V':
        for px in VPOLES: pole(P, px + 4, 474, 22)
    return P.astype(np.float32)


def close(shot, t, kind, who, nv=0):
    P = close_back(kind, who).copy()
    if who == 'V':
        k = (nv + sum(map(ord, shot['shot']))) % 2           # the pole it is on: it hops between setups
        vulture(P, shot, t, VPOLES[k], 476, 380, pole_on=False)
    else:
        eelman(P, shot, t, 560, 250, 700, wire_top=0)
    return P


# ------------------------------------------------------------------ traffic
def traffic(P, xs, road=S.ROAD_Y, w=60, t=0.0, who=range(13), bob=.6, soul_h=None, rust=None, sag=None, lit=0.0):
    soul_h = soul_h or int(round(13 * w / 60))
    for i, cx in zip(who, xs):
        if cx < -w or cx > W + w: continue
        cc = K.car(i, w); b = bob * math.sin(t * 2.1 + i * 1.7) + (sag or {}).get(i, 0.0)
        F.paste(P, cc, cx, road + b)
        wx = cx - cc.anchor[0] + cc.window[0]; wy = road + b - cc.anchor[1] + cc.window[1]
        a = F.paste(P, K.soul_in_window(i, soul_h), wx, wy)
        if lit > 0 and i != 12:          # consecrated: a halo over the soul in the window, and its light
            hx, hy = wx, wy - soul_h * .72; rx, ry = soul_h * .55, soul_h * .17
            th = np.linspace(0, 2 * np.pi, 33)
            ink(P, E.polyline(np.stack([hx + rx * np.cos(th), hy + ry * np.sin(th)], 1), 2.2), lit)
            for k in range(8):
                q = 2 * np.pi * k / 8
                ink(P, E.polyline([(hx + rx * 1.25 * math.cos(q), hy + ry * 1.6 * math.sin(q) - 2),
                                   (hx + rx * 1.7 * math.cos(q), hy + ry * 2.6 * math.sin(q) - 4)], .9), lit * .8)
        if rust is not None and i == 12: rust[:] = np.maximum(rust, a)


def queue(n, front, spacing, v, t):
    return [front + v * t - k * spacing for k in range(n)]


def text_mask(s, x, y, size, kind='serif_b', anchor='mm'):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x, y), s, font=CD.font(kind, size), fill=255, anchor=anchor)
    return np.asarray(im, np.float32) / 255


def car0(i): return S.car_x(SN.FR[0], i)


# ------------------------------------------------------------------ dawn
@functools.lru_cache(None)
def dawn_back():
    """Doré's dawn (plate 59, the flight into Egypt), the hill and its field (no machines yet)"""
    P = 1 - Wd.sky_dawn()
    sP, sA, _ = SN.static_back(); m = sA > .01; P[m] = P[m] * (1 - sA[m]) + sP[m] * sA[m]
    return P.astype(np.float32)


def dawn(shot, t):
    cam, since, nv = cam_at(shot, t)
    night = .32 * (1 - ease(t / 7.0))
    if cam in ('V', 'E'): return close(shot, t, 'dawn', cam, nv), night, None
    P = dawn_back().copy()
    Wd.river(P, 7 * t)
    rust = np.zeros((H, W), np.float32)
    traffic(P, queue(13, 880, 70, 6.0, t), t=t, rust=rust, who=[12] + list(range(12)))
    if cam == 'two':
        vulture(P, shot, t, 200, 492, 280); eelman(P, shot, t, 700, 200, 420)
    else:
        vulture(P, shot, t, 104, 292, 190); eelman(P, shot, t, 770, 214, 300)
    return P, night, rust


# ------------------------------------------------------------------ the new machines: three inserts, cut together
PAN_W = 3 * W
GROUND = 512


@functools.lru_cache(None)
def pano_back():
    s = Wd.sky_tall('day', GROUND + 6); sky = np.concatenate([s, s[:, ::-1], s], 1)
    P = 1 - sky
    g = Wd.plate_v('ground', W, int(225 * W / 1365) + 1); g = np.concatenate([g, g[:, ::-1], g], 1)
    yy, xx = np.mgrid[0:H, 0:PAN_W].astype(np.float32)
    edge = GROUND + 3 * np.sin(xx[0] / 140.0) + 2 * np.sin(xx[0] / 37.0)
    below = yy >= edge[None, :]
    rows = np.clip((yy - edge[None, :]).astype(int), 0, g.shape[0] - 1)
    P = np.where(below, .30 + .70 * g[rows, xx.astype(int)] * .9, P)
    crest = np.abs(yy - edge[None, :]) < 1.1; P[crest] = .1
    return P.astype(np.float32)


CENTRES = {'saw': 480, 'tower': 1440, 'stitcher': 2400}


def machine_insert(shot, t, cam):
    ox = CENTRES[cam] - W / 2; o = int(round(ox))
    P = pano_back()[:, o:o + W].copy()
    t_saw = cue(shot, 'saw')[0]; t_sti = cue(shot, 'stitcher')[0]; t_tow = cue(shot, 'tower')[0]
    if cam == 'saw':      # the Sky Saw: a pole from the ground, a blade at its head; it spins, strikes, tears the sky
        px, py = 300 - ox, GROUND + 4
        strokes = [t_saw + .9 + 1.1 * k for k in range(8)]
        b = 0.0
        for ts in strokes:
            dt = t - ts
            if -.25 < dt < .5: b = max(b, ease((dt + .25) / .25) if dt < 0 else 1 - ease(dt / .5))
        bx, by = 560 - ox - 40 * b, 210 - 50 * b
        hx, hy, hr = 470 - ox, 92, 78 * min(1.0, sum(1 for s_ in strokes if s_ <= t) / 4)
        if hr > 1:
            th = np.arctan2(YY - hy, XX - hx); rr = np.hypot(XX - hx, (YY - hy) * 1.6)
            R = hr * SN.TH[((th % (2 * np.pi)) / (2 * np.pi) * 720).astype(int) % 720]
            hole = rr < R; rim = (rr >= R) & (rr < R + 4)
            b1 = SN.beyond1(); ys_, xs_ = np.nonzero(hole)
            P[hole] = b1[np.clip(ys_ - int(hy) + S.HOLE1['cy'], 0, H - 1), np.clip(xs_ - int(hx) + S.HOLE1['cx'], 0, W - 1)]
            P[rim] = 1.0
            ink(P, (np.abs(rr - R - 4) < .8).astype(np.float32), .7)
            # the souls it lets out: small shades rising out of the tear, one per stroke after the second
            for k, ts in enumerate(strokes[2:]):
                if t > ts:
                    u = (t - ts) / 2.5
                    if u < 1:
                        c = K.soul(k % 12, 46)
                        F.paste(P, c, hx - 30 + 22 * k + 10 * math.sin(t * 3 + k), hy - 10 - 120 * u, alpha_scale=1 - u, flat=.3)
        pole_ = E.polyline([(px, py), (bx, by)], 13); core = E.polyline([(px, py), (bx, by)], 5)
        ink(P, pole_); P[core > .5] = np.maximum(P[core > .5], .62)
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
    elif cam == 'tower':  # the Control Tower: a soul comes up through the derrick to the tank, again and again
        tx = 1440 - ox
        F.paste(P, K.derrick(352), tx, GROUND + 2)
        F.paste(P, K.tank(84), tx, GROUND + 2 - 352 + 6)
        for dx, L_ in ((-40, 60), (42, 44)):
            x = tx + dx; y0 = GROUND - 352 - 12
            for k in range(0, L_, 6): ink(P, E.polyline([(x, y0 + k), (x + 1, y0 + k + 4)], 2.2))
        per = 2.6; tt = max(0.0, t - t_tow + 1.0); k = int(tt // per); u = (tt % per) / per
        sy = GROUND - 40 - u * (352 - 30); sx = tx + 16 * math.sin(t * 2.6)
        al = min(1.0, u / .12, (1 - u) / .2)
        c = K.soul(k % 12, 92); c = F.rotate(c if k % 2 else c.flip(), 8 * math.sin(t * 3.3))
        F.paste(P, c, sx, sy, alpha_scale=max(0.0, al), flat=.35)
    else:                 # the Sky Stitcher: the Singer, its needle bar a mast with a cross-arm; it sews a square shut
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
        else:
            jab = .3 + .3 * math.sin(t * 9)
        F.paste(P, bar, left + bx0, top + by0 + 16 * jab, anchor=(0, 0))
        mx = left + bx0 + bar.w * .45; my = top + by0 + 16 * jab
        mtop = 38.0; ax, ay = mx - 150, mtop + 6
        ink(P, E.polyline([(mx, my), (mx, mtop)], 7)); P[E.polyline([(mx, my), (mx, mtop)], 2) > .5] = .65
        ink(P, E.polyline([(mx + 10, mtop + 2), (ax, ay)], 5)); ink(P, E.polyline([(mx, mtop + 46), (mx - 60, mtop + 6)], 2.2))
        nd = 70 + 22 * jab; ink(P, E.polyline([(ax, ay), (ax, ay + nd)], 3))
        eye = np.abs(np.hypot(XX - ax, (YY - (ay + 9)) / 2.6) - 2.2) < .9; P[eye] = 1.0
        sp = (left + 88 * sc, top + 20 * sc)
        ink(P, E.polyline([sp, (mx - 6, my - 12), (mx - 6, mtop + 8), (ax + 3, ay + 3), (ax, ay + nd)], 1.0), .8)
        if n_st < 5:      # the square it closes: a cut flap of sky, open until the stitches close it
            x0_, y0_, x1_, y1_ = int(ax - 78), 78, int(ax - 6), 150
            P[y0_:y1_, x0_:x1_] = np.minimum(P[y0_:y1_, x0_:x1_], .35 + .1 * (n_st / 5))
        SN.scar(P, (ax - 78, 78, ax - 6, 150), n_st)
    return P


@functools.lru_cache(None)
def stage_still():
    P, lab = SN.frame(0); return P


def stage(P, shot, t, v=0.0):
    Wd.river(P, 9 * t)
    rust = np.zeros((H, W), np.float32)
    traffic(P, [car0(i) + v * t for i in range(13)], t=t, rust=rust)
    return rust


def machines(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None
    if cam in CENTRES: return machine_insert(shot, t, cam), 0.0, None
    P = stage_still().copy(); rust = stage(P, shot, t, 5.0)
    vulture(P, shot, t, 46, 430, 150); eelman(P, shot, t, 880, 66, 170)
    return P, 0.0, rust


# ------------------------------------------------------------------ premise: the two-shot over the stage; the count
def premise(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None
    P = stage_still().copy(); Wd.river(P, 6 * t)
    tc = cue(shot, 'count')[0]
    v = 5.0
    tt = t if t < tc else tc + 1.2 * (1 - math.exp(-(t - tc) / 1.2))       # the river slows to a stop for the count
    xs = [car0(i) + v * (tt - (tc + 1.2)) for i in range(13)]           # it stops with every car where the scene has it
    rust = np.zeros((H, W), np.float32)
    traffic(P, xs, t=t, rust=rust)
    if cam == 'count' and t >= tc:
        for k in range(13):                                            # counted from the left: 13 is the rightmost car
            tk = tc + .2 + .2 * k
            if t < tk: break
            a = min(1.0, (t - tk) / .12)
            m = text_mask(str(k + 1), xs[k], S.ROAD_Y - 42, 22 if k < 12 else 30) * a
            ink(P, m)
            if k == 12: rust = np.maximum(rust, m)
    if cam != 'count':
        vulture(P, shot, t, 230, 470, 260); eelman(P, shot, t, 720, 150, 380)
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
    c, _ = K._crop(c); c.anchor = (c.w / 2, c.h - 2); return c


def rites_state(shot, t):
    """where the cars are and what has been laid on them: the burden comes down on chains and lands on two roofs at
    the end of its cue; those two cars sag under it, and the whole river slows; the hush stops it"""
    b0, b1 = cue(shot, 'burden'); hush = cue(shot, 'hush')[0]
    land = b0 + .7 * (b1 - b0)

    def v(tt):
        x = 11.0 - 7.0 * ease((tt - land) / .6)
        return x * (1 - ease((tt - hush) / .8))
    n = int(t * 24); dist = sum(v(k / 24) for k in range(n)) / 24
    xs = [880 + dist - 172 * k for k in range(6)]
    u = ease((t - b0) / max(.3, land - b0))
    sag = {2: 4.0 * ease((t - land) / .25), 3: 4.0 * ease((t - land) / .25)}
    return xs, u, sag, land


def rites(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None
    P = road_back().copy()
    xs, u, sag, land = rites_state(shot, t)
    b0, b1 = cue(shot, 'burden'); c0, c1 = cue(shot, 'consecrate')
    river_close(P, 10 * t if t < cue(shot, 'hush')[0] else 10 * cue(shot, 'hush')[0] + 3 * (t - cue(shot, 'hush')[0]))
    carry = (xs[2] + xs[3]) / 2
    car_h = 150 * .46
    roof = ROAD2 - car_h * .97 + car_h * .12 + sag[2]
    wy = -40 + (roof + 8 - (-40)) * u
    if t > b0 - .5:
        for dx in (-150, 150):
            ax, ay, bx_, by_ = carry + dx * 1.15, -4.0, carry + dx * .92, wy - weir().h * .78
            L = math.hypot(bx_ - ax, by_ - ay); n = int(L // 8)
            slack = 6 * ease((t - land) / .4)
            for k in range(n):
                u0, u1 = k / max(1, n), (k + .7) / max(1, n)
                sg = slack * math.sin(math.pi * u0)
                ink(P, E.polyline([(ax + (bx_ - ax) * u0 + sg, ay + (by_ - ay) * u0), (ax + (bx_ - ax) * u1 + sg, ay + (by_ - ay) * u1)], 2.4 if k % 2 else 1.4))
    lit = ease((t - c0 - .6) / .8) if t > c0 else 0.0
    traffic(P, xs, road=ROAD2, w=150, t=t, who=range(6), bob=1.2, sag=sag, lit=lit, soul_h=24)
    if t > b0 - .5:
        F.paste(P, weir(), carry, wy + 2, flat=.15)
    if t > c0:                    # the Consecration: a light ruled down out of the sky onto the windows
        a = ease((t - c0) / .8) * (1 - .6 * ease((t - c1) / 2.0))
        th = np.arctan2(YY + 60, XX - 480)
        rays = (np.abs(((th * 26 / math.pi) % 2) - 1) < .05) & (YY < roof + 30)
        P[rays] = P[rays] + (1 - P[rays]) * .55 * a
        r = np.random.default_rng(int(t * 24))
        if t < c1 + 1.5:
            for j in range(26):
                k = r.integers(0, 6); fx = xs[k] + r.uniform(-60, 60); fy = roof - r.uniform(0, 30)
                L = r.uniform(4, 10); ang = r.uniform(0, math.pi)
                ink(P, E.polyline([(fx - L * math.cos(ang), fy - L * math.sin(ang)), (fx + L * math.cos(ang), fy + L * math.sin(ang))], 1.2), a)
    vulture(P, shot, t, 84, 300, 290)                                      # the witness, in the foreground
    return P, 0.0, None


def thirteen(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None
    P = road_back(True).copy()
    river_close(P, 3 * t + (12 * (t - since) if cam == 'road' else 0))
    d0, d1 = cue(shot, 'depart')
    u = max(0.0, t - d0)
    go = 18 * u * u / 2 if u < 6 else 18 * 18 + 108 * (u - 6) + 30 * (u - 6) ** 2
    on = 9.0 * max(0.0, t - d1)                                            # and the rest of the river moves on
    xs = [690 + go] + [690 - 175 * k + on for k in range(1, 6)]
    rust = np.zeros((H, W), np.float32)
    who = [12, 0, 1, 2, 3, 4]
    traffic(P, xs, road=ROAD2, w=150, t=t, who=who, soul_h=24, rust=rust, bob=.8)
    cx = xs[0]                                    # Number 13's broken line, trailing out of the window and flapping
    if cx < W + 200:
        cc = K.car(12, 150); wx = cx - cc.anchor[0] + cc.window[0] + 10; wy = ROAD2 - cc.anchor[1] + cc.window[1] - 8
        pts = [(wx - k * 9, wy - 4 - k * 2.2 + 6 * math.sin(t * 9 + k * .7) * k / 10) for k in range(12)]
        m = E.polyline(pts, 1.3); ink(P, m); rust[:] = np.maximum(rust, m)
        for j in range(3):
            q = pts[-1]; ink(P, E.polyline([q, (q[0] - 6, q[1] + (j - 1) * 4)], .8))
    if cam == 'road13': vulture(P, shot, t, 84, 300, 290)
    return P, 0.0, rust


# ------------------------------------------------------------------ aftermath and night: the sky keeps its holes
@functools.lru_cache(None)
def after_back():
    P, lab = SN.frame(719)
    return P


def aftermath(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None
    P = after_back().copy(); Wd.river(P, 8 * t)
    rust = np.zeros((H, W), np.float32)
    traffic(P, [S.car_x(SN.FR[719], i) + 4.0 * t for i in range(13)], t=t, rust=rust)
    vulture(P, shot, t, 160, 492, 270); eelman(P, shot, t, 720, 190, 400)
    return P, 0.0, rust


@functools.lru_cache(None)
def night_back():
    """the same hill at night: Doré's night sky, the torn hole lit from behind, the scar lit, a few stars"""
    P = 1 - Wd.sky(1.0)
    hole, rim = SN.hole1_masks(1.0)
    b1 = SN.beyond1(); P[hole] = .25 + .75 * b1[hole]; P[rim] = 1.0
    glow = np.exp(-np.clip(np.hypot((XX - S.HOLE1['cx']) / S.HOLE1['rx'], (YY - S.HOLE1['cy']) / S.HOLE1['ry']) - 1, 0, None) * 3)
    P = np.where(hole, P, P + (1 - P) * .35 * glow)
    x0, y0, x1, y1 = SN.sq_rect(); dd = np.maximum(np.abs(XX - (x0 + x1) / 2), np.abs(YY - (y0 + y1) / 2)) - (x1 - x0) / 2
    P = P * (1 - .45 * np.exp(-np.clip(dd, 0, None) / 18.0))            # the night is deeper round the scar
    SN.scar_only(P, lit=True)
    rng = np.random.default_rng(13)
    for _ in range(70):
        x, y = rng.uniform(10, W - 10), rng.uniform(8, 300)
        if hole[int(y), int(x)] or abs(x - 640) < 60 and y < 100: continue
        r = rng.uniform(.8, 1.8)
        st = (np.hypot(XX - x, YY - y) < r)
        P[st] = 1.0
        if r > 1.4: P[(np.abs(XX - x) < .6) & (np.abs(YY - y) < 5)] = 1.0; P[(np.abs(YY - y) < .6) & (np.abs(XX - x) < 5)] = 1.0
    sP, sA, _ = SN.static_back(); m = sA > .01; P[m] = P[m] * (1 - sA[m]) + sP[m] * sA[m]
    return P.astype(np.float32)


SCAR_BOX = (520, 0, 760, 135)                  # the part of the night sky the insert enlarges, 4x


@functools.lru_cache(None)
def scar_back():
    """the scar, close: the night sky round the square enlarged four times, the five stitches drawn again at that scale,
    lit, so the sewn square reads even on a phone; the torn hole's lit edge at the lower left"""
    x0, y0, x1, y1 = SCAR_BOX
    base = 1 - Wd.sky(1.0)
    hole, rim = SN.hole1_masks(1.0)
    b1 = SN.beyond1(); base[hole] = .25 + .75 * b1[hole]; base[rim] = 1.0
    crop = base[y0:y1, x0:x1]
    P = np.asarray(Image.fromarray(crop).resize((W, H), Image.LANCZOS), np.float32)
    sx0, sy0, sx1, sy1 = SN.sq_rect(); k = W / (x1 - x0)
    P = P * .6
    SN.scar_only(P, ((sx0 - x0) * k, (sy0 - y0) * k, (sx1 - x0) * k, (sy1 - y0) * k), lit=True, k=k * .7)
    return np.clip(P, 0, 1).astype(np.float32)


def scar(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'):
        P = close(shot, t, 'night', cam, nv); return P, .5, None
    if cam == 'scar':
        P = scar_back().copy()
        P = P * (1 + .04 * math.sin(t * 2.0))                              # the thread glints
        vulture(P, shot, t, 20, 640, 520, pole_on=False, up=14.0)         # under it, looking up
        return np.clip(P, 0, 1), .5, None
    P = night_back().copy(); Wd.river(P, 2 * t)
    if cam == 'two':
        vulture(P, shot, t, 150, 520, 260, shadow=(14, 8, .45)); eelman(P, shot, t, 720, 230, 380, shadow=(14, 8, .45))
    else:
        vulture(P, shot, t, 80, 402, 200, shadow=(14, 8, .45)); eelman(P, shot, t, 790, 300, 270, shadow=(14, 8, .45))
    return P, .5, None


SHOTS = dict(dawn=dawn, machines=machines, premise=premise, rites=rites, aftermath=aftermath, thirteen=thirteen, scar=scar)
