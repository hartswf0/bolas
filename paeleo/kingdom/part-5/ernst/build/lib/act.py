"""Kingdom V · Ernst. The double act (copied from Part III's lib/shots.py, its acting unchanged): the Meteorite
Vulture (Yarrell's Egyptian Vulture, cut along its contour; bill, nod, pitch, turn, shrug, lean, all driven by its
voice's envelope) and the Eelman (shade 2 on the Conger, on two wires; mouth, swing, shiver, lunge, turn).
Part V: every paste of the Vulture is also written into MASK['verd'] so the page prints it in the grey-green of
Ashton's cast Vulture (carried rule 8); the Eelman's into MASK['steel'] (left in the one ink). LAST holds the boxes
of the two in the frame just drawn (render.py records them for the listener-motion check)."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import kit as K
import world as Wd

W, H = 960, 540
XX, YY = E.XX, E.YY
LAST = {}          # the boxes of the double act in the frame just drawn (render.py records them for the checks)
MASK = {}          # 'verd': where the Vulture was printed (set to a zero array by the shot before drawing)


def _m(key, a):
    if key in MASK: MASK[key] = np.maximum(MASK[key], a)


# ------------------------------------------------------------------ timing helpers
def env_at(shot, who, t):
    for ln in shot.get('lines', []):
        if ln['who'] == who and ln['t0'] <= t < ln['t1']:
            e = ln['env']; return float(e[min(len(e) - 1, int((t - ln['t0']) * 24))])
    return 0.0


def env_smooth(shot, who, t, w=.25):
    return sum(env_at(shot, who, t - w * k / 4) for k in range(5)) / 5


def hearing(shot, who, t):
    """1 while `who` is speaking a line (eased in over .25 s, out over .5 s after it ends), else 0: the listener's cue"""
    w = 0.0
    for ln in shot.get('lines', []):
        if ln['who'] == who and ln['t0'] - .1 <= t < ln['t1'] + .5:
            w = max(w, ease((t - ln['t0'] + .1) / .25) * (1 - ease((t - ln['t1']) / .5)))
    return w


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
    return pA


SHRUG = ('no engine', 'stop feeding', 'keeps feeding', 'Neither do we', 'not on the line')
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
        elif l.get('key') and 'not getting on' in s: # Part V: turns its head away from the bus, and back
            toggles += [a + .3, b + 1.2]
        elif l.get('key') and 'shut the ground' in s:  # looks down at the black ground, and stays looking
            pitch += -13 * ease((t - a - .2) / .6) * (1 - ease((t - b - 2.5) / .8))
        elif 'battle' in s:                          # turns to the screen
            toggles += [a + .4]
        else:
            pitch += LOOK[k % len(LOOK)] * ease((t - a + .15) / .35) * (1 - ease((t - b - .3) / .4))
        if any(x in s for x in SHRUG): shrug += bump(t, b - .55, .75)
    bc = cue(shot, 'bottle')                          # Part V: the christening; it turns to watch the bottle fly, flinches, turns back
    if bc:
        toggles += [bc[0] - .75, bc[0] + 1.0]; shrug += 1.6 * bump(t, bc[0] - .05, .55)
        pitch += -9 * bump(t, bc[0] - .1, .9)
    flips, sx = 0, 1.0
    for a in toggles:
        u = (t - a) / .32
        if u >= .5: flips += 1
        if 0 <= u <= 1: sx = min(sx, max(.14, abs(math.cos(math.pi * u))))
    ol = max(env_smooth(shot, 'E', t, .4), .55 * hearing(shot, 'E', t))   # Part V: it listens, its head following the Eelman's voice
    nod = -10.0 * e * math.sin(t * 4.6) - 1.6 * math.sin(t * .7) + count + ol * (7.0 * math.sin(t * 2.7) + 4.5 * math.sin(t * 6.9))
    return dict(e=e, gape=int(round(min(16.0, 20 * e) / 2)) * 2, nod=nod, pitch=pitch, flip=flips % 2 == 1, sx=sx,
                shrug=shrug, lean=-3.5 * es)


def vulture(P, shot, t, x, foot, height, pole_on=True, shadow=None, up=0.0, rec=True):
    """the Meteorite Vulture, feet at (x, foot). up: an extra upward look in degrees (the scar insert)"""
    body, hc, mc, g, pivot, feet = K.vulture_parts(height)
    ps = vpose(shot, t)
    if pole_on: _m('verd', pole(P, x + 4, foot - 2, max(8, height * .075)))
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
    _m('verd', F.paste(P, b, x, foot)); _m('verd', F.paste(P, hr, hx, hy))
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
    ov = max(env_smooth(shot, 'V', t, .4), .55 * hearing(shot, 'V', t))   # Part V: it listens too, swaying on its wires as the Vulture speaks
    ang = 2.4 * math.sin(t * 1.3) + 7.0 * e * math.sin(t * 13.0) + (-1 if flip else 1) * 4.0 * es + ov * (4.0 * math.sin(t * 2.2) + 3.0 * math.sin(t * 6.1))
    bob = 3.0 * e * math.sin(t * 17.0) + 1.8 * math.sin(t * .9) + ov * (2.5 * math.sin(t * 1.7) + 2.0 * math.sin(t * 5.3))
    for dx in (-length * .12, length * .16):
        ax = x + dx * math.cos(math.radians(ang)); ay = y + bob - dx * math.sin(math.radians(ang))
        ink(P, E.polyline([(x + dx * 1.3, wire_top), (ax, ay)], max(.9, length / 330)), .85)
    cr = F.rotate(c, ang)
    if shadow:
        dx, dy, k = shadow; F.paste(P, cr, x + dx, y + bob + dy, alpha_scale=k, flat=1)
    _m('steel', F.paste(P, cr, x, y + bob))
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
    g = Wd.plate_v('ground', W, int(225 * W / 1365) + 1)[:105]       # above Doré's and Quartley's signatures
    below = YY >= crest[None, :]
    rows = np.clip(((YY - crest[None, :]) * 104 / (H - crest[None, :])).astype(int), 0, g.shape[0] - 1)
    gv = .30 + .70 * g[rows, XX.astype(int)]
    if kind == 'night': gv = gv * .55
    P = np.where(below, gv, P)
    ink(P, (np.abs(YY - crest[None, :]) < 1.1).astype(np.float32), .9)
    pm = np.zeros((H, W), np.float32)
    if who == 'V':
        for px in VPOLES: pm = np.maximum(pm, pole(P, px + 4, 474, 22))
    return P.astype(np.float32), pm


def close(shot, t, kind, who, nv=0):
    P, pm = close_back(kind, who); P = P.copy(); _m('verd', pm)
    if who == 'V':
        k = (nv + sum(map(ord, shot['shot']))) % 2           # the pole it is on: it hops between setups
        vulture(P, shot, t, VPOLES[k], 476, 380, pole_on=False)
    else:
        eelman(P, shot, t, 560, 250, 700, wire_top=0)
    return P


