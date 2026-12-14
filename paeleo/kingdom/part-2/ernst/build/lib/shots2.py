"""Kingdom II · Ernst. The pictures of every shot but the held scene, read from timing/kingdom.json (the Cyberiad's
rule: the picture reads the timing; nothing is hand-synced). Each shot is a function (shot, t) -> Frame(P, night,
rust, light, verd) on the 960x540 page; render.py prints it (world.to_rgb) with the running caption.

Cameras, as in the pilot: script.json gives each line a camera ('cam') and each shot a first camera ('cam0'); a line's
camera cuts in 0.2 s before the line; a cue {k: cut} cuts without a line. Setups:
  workshop   road (Adam and the Metal Men, from behind, facing the road at night; a pan to the workshop)
             bench (a push out from the plate to the held scene's own framing: the cut into the scene is invisible)
  meeting    two (the yard at dawn: the plate with its eel-shaped hole on the bench, the pole, the Vulture on it, the
             Eelman at its foot) · V · E (close-ups)
  boundary   wall (the mason's line between two stakes; the wall rising course by course between the yard and the
             road; the iron faces in it; the empty poles behind it) · faces (close on the faces, the Eelman before
             them) · poles (the wall, the vultures falling onto their poles) · V · E
  kingdom    kc (the telephone pole of Fig. 296, its wires climbing out of the frame toward the sky; the Bishop's
             Chair raised on a dais, turned up to the sky, a receiver on a wire at its arm) · throne (close: the Eelman
             on the throne, calling) · V · E
The double act acts (after the pilot's shots.py): the Vulture's bill opens on its voice, its head nods, pitches and
turns; while the Eelman talks it listens, its head bobbing to his rhythm. The Eelman's mouth opens on its voice, its
body runs in a slow wave the whole time (an eel at rest is never still), its head rises and dips as it talks, and it
leans toward the Vulture to argue. Speech drives both through the per-frame loudness envelope of each line."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import kit as K
import kit2 as K2
import world as Wd
import scene2 as SN
import card as CD

W, H = 960, 540
XX, YY = E.XX, E.YY
LAST = {}          # the boxes of the double act in the frame just drawn (render.py records them for the checks)


class Frame:
    def __init__(self, P, night=0.0):
        self.P = P; self.night = night
        self.rust = np.zeros((H, W), np.float32); self.light = np.zeros((H, W), np.float32); self.verd = np.zeros((H, W), np.float32)

    def rgb(self):
        return Wd.to_rgb(self.P, self.night, self.rust, self.light, self.verd)


# ------------------------------------------------------------------ timing helpers (the pilot's)
def env_at(shot, who, t):
    for ln in shot.get('lines', []):
        if ln['who'] == who and ln['t0'] <= t < ln['t1']:
            e = ln['env']; return float(e[min(len(e) - 1, int((t - ln['t0']) * 24))])
    return 0.0


def env_smooth(shot, who, t, w=.25):
    return sum(env_at(shot, who, t - w * k / 4) for k in range(5)) / 5


def speaking(shot, who, t, pad=.15):
    return any(ln['who'] == who and ln['t0'] - pad <= t < ln['t1'] + pad for ln in shot.get('lines', []))


def cue(shot, k):
    for c in shot.get('cues', []):
        if c['k'] == k: return c['at'], c.get('to', c['at'])
    return None


def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def bump(t, a, d):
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
    cur, since, nv, prev = 'wide', 0.0, 0, None
    for a, c in cuts(shot):
        if a > t: break
        if c != prev:
            if c == 'V' and prev is not None: nv += 1
            cur, since, prev = c, a, c
    return cur, since, nv


# ------------------------------------------------------------------ grounds
@functools.lru_cache(None)
def yard_back(kind, horizon, dark=1.0):
    """Doré's sky (day: plate 25; dawn and dusk: plate 59; night: plate 44) down to the horizon, Doré's plain below it
    (its top rows only: no signatures), a drawn horizon line"""
    sky = Wd.sky_tall({'dusk': 'dawn'}.get(kind, kind), horizon + 6)
    P = 1 - sky * (.85 if kind != 'night' else .8) * dark
    n = H - horizon
    g = Wd.ground_clean(W, n, 170)
    rows = np.clip(YY - horizon, 0, None)
    shade = {'day': .40, 'dawn': .34, 'dusk': .30, 'night': .2}[kind]
    P = np.where(YY >= horizon, shade + (1 - shade) * .78 * np.vstack([np.ones((horizon, W), np.float32), g]) * np.clip(1 - rows / 600, .5, 1), P)
    ink(P, E.polyline([(0, horizon), (W, horizon + 2)], 1.3), .85)
    return P.astype(np.float32)


@functools.lru_cache(None)
def _pole(x, top, bottom, w):
    """a cast-iron pole: outline, vertical hatching shading to the right, a collar under the bird"""
    out = E.polyline([(x, top), (x, bottom)], w); inner = E.polyline([(x, top + 2), (x, bottom)], max(1.0, w - 3))
    tone = np.clip((XX - (x - w / 2)) / w, 0, 1) * .75 + .12
    hat = E.hatch(tone, 0, 2.6) * (inner > .5)
    col = E.polyline([(x - w * .9, top + 4), (x + w * .9, top + 4)], 4)
    P = np.ones((H, W), np.float32); ink(P, out); P[inner > .5] = 1 - hat[inner > .5]; ink(P, col)
    return P, np.maximum(out, col)


def pole(P, x, top, w, bottom=H):
    pP, pA = _pole(int(x), int(top), int(bottom), int(w))
    m = pA > .01; P[m] = P[m] * (1 - pA[m]) + pP[m] * pA[m]
    return pA


# ------------------------------------------------------------------ the Vulture
LOOK = (-7.0, 5.0, -3.0, 8.0, -5.0, 3.0)
SHRUG = ('Then hard', 'arrangement', 'I did', 'come down')
AWAY = ('I saw.',)                 # after these the Vulture looks away (round 2)


FACE0 = {'meeting': True, 'boundary': False, 'kingdom': False}      # the head's first facing: toward the Eelman (flip: left)


def listening(shot, who, t, pad=.35):
    """0..1: how much `who` is listening now (the other of the pair is speaking, held over the gaps between words)"""
    other = 'E' if who == 'V' else 'V'
    k = 0.0
    for ln in shot.get('lines', []):
        if ln['who'] != other: continue
        k = max(k, ease((t - ln['t0'] + pad) / pad) * (1 - ease((t - ln['t1']) / pad)))
    return k


def vpose(shot, t):
    """the Vulture's acting, read from its lines and from the Eelman's: speech nods and opens the bill; each line has
    its own look; key lines turn the head away and back. Round 2: it listens. While the Eelman talks its head cocks and
    bobs (a bird's attention, big enough to read at phone size), it leans its head down toward him, and on the words
    marked 'turn' in the score (timing: turn_at) it snaps its head round to face him, then dips it at the next one.
    After a line marked 'away' it looks away (it has said its piece)."""
    e = env_at(shot, 'V', t); es = env_smooth(shot, 'V', t)
    lis = listening(shot, 'V', t)
    pitch = shrug = dip = 0.0; toggles = []
    vl = [l for l in shot.get('lines', []) if l['who'] == 'V']
    for k, l in enumerate(vl):
        s = l['say']; a, b = l['t0'], l['t1']
        if l.get('key'): toggles += [a + .35, b + .9]
        else: pitch += LOOK[k % len(LOOK)] * ease((t - a + .15) / .35) * (1 - ease((t - b - .3) / .4))
        if any(x in s for x in SHRUG): shrug += bump(t, b - .55, .75)
        if any(x in s for x in AWAY): toggles.append(b - .1)
    for l in shot.get('lines', []):
        ta = l.get('turn_at') or []
        if ta: toggles.append(ta[0] - .14)                              # the snap toward him lands on the word
        for x in ta[1:]: dip += 14.0 * bump(t, x - .1, .9)
    flips, sx = (1 if FACE0.get(shot.get('shot'), False) else 0), 1.0
    for a in sorted(toggles):
        u = (t - a) / .28
        if u >= .5: flips += 1
        if 0 <= u <= 1: sx = min(sx, max(.14, abs(math.cos(math.pi * u))))
    cock = lis * (12.0 * math.sin(2 * math.pi * .8 * t) + 9.0 * math.sin(2 * math.pi * 2.6 * t + .7))
    nod = -10.0 * e * math.sin(t * 4.6) - 1.6 * math.sin(t * .7) + cock
    return dict(e=e, gape=int(round(min(16.0, 20 * e) / 2)) * 2, nod=nod, pitch=pitch, flip=flips % 2 == 1, sx=sx,
                shrug=shrug, lean=-3.5 * es + 3.0 * lis * math.sin(2 * math.pi * .55 * t), dip=dip + 7.0 * lis,
                hdy=.03 * lis * math.sin(2 * math.pi * 2.1 * t + .3), step=lis * math.tanh(3 * math.sin(2 * math.pi * .6 * t)),
                breath=.012 * math.sin(2 * math.pi * .33 * t) + .028 * lis * math.sin(2 * math.pi * 1.05 * t))


def vulture(fr, shot, t, x, foot, height, pole_on=True, pole_w=None, face_left=False, rec=True, still=False):
    """the Meteorite Vulture, feet at (x, foot), printed in the grey-green of cast metal (the verd ink).
    face_left: the whole bird mirrored (the Eelman is to its left). still: no acting (a vulture that has just landed
    in the held scene's manner, or one of the others)"""
    P = fr.P
    body, hc, mc, g, pivot, feet = K.vulture_parts(int(height))
    ps = vpose(shot, t) if not still else dict(e=0, gape=0, nod=0, pitch=0, flip=False, sx=1, shrug=0, lean=0, breath=0, dip=0, hdy=0, step=0)
    if pole_on: pole(P, x + 4, foot - 2, pole_w or max(8, height * .075))
    x = x + .045 * height * ps['step']                   # it shifts its weight from foot to foot on the perch
    sy = 1 + ps['breath'] + .07 * ps['shrug']
    b = F.squash(body, 1, sy)
    lean = ps['lean']
    if abs(lean) > .25: b = F.rotate(b, lean)
    dx, dy = pivot[0] - feet[0], (pivot[1] - feet[1]) * sy
    th = math.radians(lean)
    hx = x + dx * math.cos(th) + dy * math.sin(th); hy = foot - dx * math.sin(th) + dy * math.cos(th) + ps['hdy'] * height
    h = K.vulture_head(int(height), ps['gape'], ps['flip'])
    if ps['sx'] < .995: h = F.squash(h, ps['sx'], 1)
    k = max(1.0, 250.0 / height)
    rot = ps['nod'] * k + ps['pitch'] + lean
    ang = rot if not ps['flip'] else -rot + 2 * lean
    ang += ps['dip'] if ps['flip'] else -ps['dip']                  # the head lowered toward what it looks at
    hr = F.rotate(h, ang)
    if face_left:                                     # mirror the whole bird about its feet
        b = b.flip(); hr = hr.flip(); hx = 2 * x - hx
    a1 = F.paste(P, b, x, foot); a2 = F.paste(P, hr, hx, hy)
    fr.verd[:] = np.maximum(fr.verd, np.maximum(a1, a2))
    if rec:
        ys, xs = np.nonzero(np.maximum(a1, a2) > .5)
        if len(xs): LAST['V'] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]


# ------------------------------------------------------------------ the Eelman
def eelman(fr, shot, t, x, y, scale, rot0=0.0, flip=False, rec=True, lean_dir=-1, still=False):
    """the Eelman of Part II, its anchor (the centroid of its drawn line) at (x, y). lean_dir: the side the Vulture
    is on (-1 left). Returns the placed alpha."""
    e = env_at(shot, 'E', t); es = env_smooth(shot, 'E', t, .4); ov = env_smooth(shot, 'V', t, .3)
    lvl = int(round(6 * min(1.0, e * 1.4))) if e > .08 else 0
    phase = int(t * (5 + 4 * es)) % 8
    wave = 2.0 if es < .3 else 3.0
    if still: lvl, phase, wave = 0, 0, 0.0
    lis = 0.0 if still else listening(shot, 'E', t)                 # round 2: while the Vulture talks he looks up at it
    rot = rot0 + (0 if still else 2.2 * math.sin(t * 1.3) + 6.0 * e * math.sin(t * 9.0) + 2.0 * min(1.0, ov * 2.5) * math.sin(t * 2 * math.pi * 2.7)
                  - 9.0 * lis - 4.0 * lis * math.sin(2 * math.pi * .7 * t))
    x = x + lean_dir * .04 * 330 * scale * es
    c, (ex, ey) = K2.eelman_pose(scale, lvl, -rot if flip else rot, flip, wave, True, phase)   # rot < 0: the head up
    bob = 0 if still else 2.0 * e * math.sin(t * 15.0) * scale
    a = F.paste(fr.P, c, x, y + bob)
    if rec:
        ys, xs = np.nonzero(a > .5)
        if len(xs): LAST['E'] = [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1]
    return a


# ------------------------------------------------------------------ close-ups
def close_V(fr, shot, t, kind, k=0, perch='pole'):
    x = (330, 600)[k % 2]
    if perch == 'tpole':                          # on the telephone pole's top arm
        ink(fr.P, E.polyline([(0, 480), (W, 470)], 10), .9)
        pole(fr.P, x + 4, 470, 26)
        vulture(fr, shot, t, x, 466, 370, pole_on=False)
    else:
        pole(fr.P, x + 4, 474, 24)
        vulture(fr, shot, t, x, 476, 380, pole_on=False)


def close_E(fr, shot, t, rot0=-4.0):
    eelman(fr, shot, t, 520, 330, 2.2, rot0=rot0)


# ------------------------------------------------------------------ workshop (1993): the road, the Metal Men, the forge
PAN_W = 2 * W
MEN = [(150, 150, 1), (245, 170, 2), (330, 205, 0), (430, 160, 3), (515, 175, 4), (610, 150, 5), (700, 165, 6)]


@functools.lru_cache(None)
def workshop_pano():
    """two pages side by side: the left, Adam and the Metal Men on the yard's edge, from behind, facing the road; the
    right, the held scene's own ground (the forge, the bench, the plate, the pole)"""
    G, pole_m, bench = SN.ground()
    left = SN.sky_yard()[:, ::-1]                                               # the same yard as the scene's, turned
    P = np.concatenate([left, G], 1).astype(np.float32)
    sP, sM = SN.plate_steel()
    Pm = P[:, W:]; Pm[sM] = sP[sM]
    rust = np.zeros_like(P)
    for x, h, k in MEN:                                                         # Adam is the tallest, in the middle
        c = K2.metal_man(h, k)
        a = F.paste(P, c, x, 492)
        rust = np.maximum(rust, a * .1)
    return P, rust


def workshop(shot, t):
    cam, since, _ = cam_at(shot, t)
    if cam == 'bench':                                          # the push out to the held scene's framing
        P, light, verd, rust, _ = SN.render(-1 - int((shot['d'] - t) * 24) % 7)     # (cars move; nobody yet)
        z = 1.0 + .32 * (1 - ease((t - since) / (shot['d'] - since)))
        fr = Frame(P, SN.NIGHT); fr.light = light
        return zoom(fr, z, ((SN.S.PLATE[0] + SN.S.PLATE[2]) / 2, (SN.S.PLATE[1] + SN.S.PLATE[3]) / 2))
    a, b = cue(shot, 'pan')
    # round 2: the pan runs the whole road shot (it held still 7.8 s in round 1), half linear so it never stops dead
    v = min(1.0, max(0.0, (t - a) / (b - a))); u = .5 * v + .5 * ease(v)
    ox = int(round(u * W))
    P, rust = workshop_pano()
    fr = Frame(P[:, ox:ox + W].copy(), SN.NIGHT); fr.rust = rust[:, ox:ox + W].copy()
    lt = np.zeros((H, PAN_W), np.float32)
    big = np.zeros((H, W), np.float32)
    SN.cars(t, big); lt[:, W:] = big
    big2 = np.zeros((H, W), np.float32); SN.cars(t + 40.0, big2); lt[:, :W] = big2
    fx, fy = W + 105, SN.GROUND - 6 - 250 * .62
    fire = .85 * (1 + .08 * math.sin(t * 9.1) * math.sin(t * 3.7))
    sl = lt[:, ox:ox + W]
    d = np.hypot(XX - (fx - ox), (YY - fy) * 1.4)
    fr.light = np.maximum(sl, fire * np.exp(-(d / 40) ** 2))
    return fr


def zoom(fr, z, c):
    """a camera move: the frame scaled by z about the point c (a push-in or a push-out)"""
    if abs(z - 1) < 1e-3: return fr
    x0, y0 = c[0] - c[0] / z, c[1] - c[1] / z
    w, h = W / z, H / z
    box = (x0, y0, x0 + w, y0 + h)
    def rs(a, lo=0, hi=1):
        im = Image.fromarray(a.astype(np.float32), 'F').transform((W, H), Image.EXTENT, box, Image.BILINEAR)
        return np.asarray(im, np.float32)
    out = Frame(rs(fr.P), fr.night); out.rust, out.light, out.verd = rs(fr.rust), rs(fr.light), rs(fr.verd)
    for k, (a, b, c_, d) in list(LAST.items()):
        LAST[k] = [int((a - x0) * z), int((b - y0) * z), int((c_ - x0) * z), int((d - y0) * z)]
    return out


# ------------------------------------------------------------------ the meeting (dawn)
MEET_H = 360


@functools.lru_cache(None)
def meeting_back():
    """the yard at dawn: the bench with the plate and its eel-shaped hole; the pole"""
    P = yard_back('dawn', MEET_H).copy()
    # the bench and the plate, to the left
    bx0, by0, bx1, by1 = 40, 392, 360, 404
    bench = ((XX >= bx0) & (XX <= bx1) & (YY >= by0) & (YY <= by1))
    for lx in (bx0 + 10, bx0 + 50, bx1 - 50, bx1 - 10):
        bench |= (np.abs(XX - lx) <= 4) & (YY > by1) & (YY <= 470)
    wood = np.clip(.55 * E.hatch(.55, 90, 2.6) + .35 * E.hatch(.4, 0, 5.0), 0, 1)
    P = np.where(bench, 1 - np.maximum(wood, .35) * .8, P)
    ink(P, E.contour(bench), .9)
    px0, py0, px1, py1 = 70, 296, 330, 392
    plate = (XX >= px0) & (XX < px1) & (YY >= py0) & (YY < py1)
    mott = E.smooth_noise((H, W), 30, np.random.default_rng(2), 3)
    steel = (1 - np.clip(E.hatch(np.clip(.42 + .05 * mott, .3, .6), 90, 2.2) * .85, 0, 1)) * .62
    P = np.where(plate, steel, P)
    ec = K2.eelman_line(.62, False, 0.0)                       # (the eye was pierced in the piece, not the plate)
    hole = np.zeros((H, W), np.float32); hx, hy = 200 - ec.anchor[0], 344 - ec.anchor[1]
    hole[int(hy):int(hy) + ec.h, int(hx):int(hx) + ec.w] = ec.alpha
    hm = (hole > .5) & plate
    P[hm] = P[hm] * .25 + .05 * 0                                     # the sky's dark through the hole
    sky_through = yard_back('dawn', MEET_H)
    P[hm] = sky_through[hm]                                            # through the hole: what is behind it
    ink(P, E.contour(hm), .9); ink(P, E.contour(plate), .9)
    return P.astype(np.float32)


def meeting(shot, t):
    cam, since, nv = cam_at(shot, t)
    night = .30 * (1 - ease(t / 8.0))
    if cam == 'V':
        fr = Frame(yard_back('dawn', 478).copy(), night); close_V(fr, shot, t, 'dawn', nv); return fr
    if cam == 'E':
        fr = Frame(yard_back('dawn', 300).copy(), night); close_E(fr, shot, t); return fr
    fr = Frame(meeting_back().copy(), night)
    vulture(fr, shot, t, 640, 200, 150, pole_w=12)
    pole(fr.P, 644, 198, 12, 470)
    eelman(fr, shot, t, 620, 452, 1.0, rot0=-5.0)
    return fr


# ------------------------------------------------------------------ Boundary (1994)
B_H = 300                         # the horizon, the road on its embankment
WALL = (170, 900, 376, 112)       # x0, x1, base, full height
COURSE = 14
POLES = (300, 460, 620, 780)
FACES = [(215, 58, 34), (262, 40, 30), (318, 66, 36), (372, 44, 30), (430, 60, 34), (488, 38, 30), (548, 64, 36),
         (606, 46, 30), (664, 58, 34), (720, 40, 30), (778, 64, 36), (836, 48, 30)]     # x, height above base, size


@functools.lru_cache(None)
def iron_plate(w, h, seed=0):
    """round 2: the cast-iron plate each face is cast in (own drawing): a dark plate, hatched, with a raised, lighter
    rim, a rivet at each corner, and rust in patches. Returns (paper tone, alpha, rust) on a w x h canvas"""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    rng = np.random.default_rng(seed)
    tone = .78 + .12 * E.smooth_noise((h, w), max(4, w // 5), rng, 2)
    hat = np.clip(E.hatch(np.clip(tone, 0, 1), 72, 2.2, xx=xx, yy=yy), 0, 1)
    Pp = 1 - np.maximum(hat, .62) * .92                                    # dark metal
    rim = (np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]) < max(2.0, w * .07))
    Pp = np.where(rim, .42, Pp)
    edge = (np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy]) < 1.2)
    Pp = np.where(edge, .06, Pp)
    r = max(1.6, w * .045); m = max(3.0, w * .11)
    for cx, cy in ((m, m), (w - 1 - m, m), (m, h - 1 - m), (w - 1 - m, h - 1 - m)):
        d = np.hypot(xx - cx, yy - cy); Pp = np.where(d < r, .85, np.where(d < r + 1, .1, Pp))
    rust = np.clip(E.smooth_noise((h, w), max(3, w // 4), rng, 3) * 1.8 - .35, 0, 1) * .6
    return Pp.astype(np.float32), np.ones((h, w), np.float32), rust.astype(np.float32)


def face_in_iron(fr, x, y, fs, seed=0):
    """a Lavater face cast in an iron plate set into the wall, centred at (x, y), the face fs px high"""
    pw, ph = int(fs * .95), int(fs * 1.25)
    Pp, Ap, Rp = iron_plate(pw, ph, seed)
    x0, y0 = int(x - pw / 2), int(y - ph / 2)
    xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(pw, W - x0), min(ph, H - y0)
    if xs1 <= xs0 or ys1 <= ys0: return
    sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1))
    fr.P[sl] = Pp[ys0:ys1, xs0:xs1]; fr.rust[sl] = np.maximum(fr.rust[sl], Rp[ys0:ys1, xs0:xs1])
    c = K2.iron_face(int(fs)); a = F.paste(fr.P, c, x, y, flat=.0)
    fr.P[:] = np.where(a > .5, fr.P * .55, fr.P); fr.rust[:] = np.maximum(fr.rust, a * .3)


@functools.lru_cache(None)
def boundary_back():
    P = yard_back('day', B_H).copy()
    emb = (YY >= B_H - 6) & (YY < B_H + 8)
    P = np.where(emb, P * .55, P)
    return P.astype(np.float32)


def wall_h(shot, t):
    r0, r1 = cue(shot, 'rise')
    u = ease((t - r0) / (r1 - r0))
    return WALL[3] * u


def boundary_wide(shot, t, fr):
    P = fr.P
    # the road beyond: the river of cars on the embankment (they pass behind the wall as it rises)
    for i in range(9):
        sp = (38 + 9 * i) * (1 if i % 2 else -1); x = (i * 137 + sp * t) % (W + 120) - 60
        c = K.car(i, 40); F.paste(P, c, x, B_H - 2 + (i % 2) * 3)
    # the empty poles behind the wall (the vultures take them later)
    for px in POLES: pole(P, px, 168, 9, WALL[2] - 2)
    o0, o1 = cue(shot, 'others')
    for k, px in enumerate(POLES):                                    # they fall onto their poles, one after another
        ta = o0 + (o1 - o0) * (k + 1) / (len(POLES) + 1)
        if t < ta - .6: continue
        u = min(1.0, (t - (ta - .6)) / .6) ** 2.2
        fx, fy = px + 200 * (1 - u), 168 - 260 * (1 - u)
        vulture(fr, shot, t, fx, fy, 64, pole_on=False, rec=False, still=True)
    # the wall, rising course by course; on its top the mason's line, between two stakes
    x0, x1, base, full = WALL
    h = wall_h(shot, t); hq = COURSE * math.floor(h / COURSE + 1e-6)
    strip = K2.wall_face_strip(full)
    if hq > 0:
        part = strip[full - int(hq):, :x1 - x0]
        sl = (slice(base - int(hq), base), slice(x0, x1))
        # round 2: the wall is opaque (round 1 only darkened what lay behind it, so the cars on the road showed
        # through its pale stones as letter-like marks at its top: the critic's "CTW" and "Eimo")
        P[sl] = np.minimum(.84, 1 - part * .9) * .92
        ink(P, E.polyline([(x0, base - hq), (x1, base - hq)], 2.2), .9)
        ink(P, E.polyline([(x0, base - hq), (x0, base)], 1.6), .9); ink(P, E.polyline([(x1, base - hq), (x1, base)], 1.6), .9)
        for k, (fx_, fh, fs) in enumerate(FACES):                      # the faces cast in iron plates set into it, as it rises past them
            if fh + fs * .62 <= hq: face_in_iron(fr, fx_, base - fh, fs, k)
    if hq < full - .5:                                                 # the line: the next course's top, pulled tight
        ly = base - min(full, hq + COURSE)
        for sx in (x0 - 8, x1 + 8): ink(P, E.polyline([(sx, ly - 10), (sx, base + 6)], 3.0), .95)
        ink(P, E.polyline([(x0 - 8, ly), (x1 + 8, ly)], 1.0), .9)
    ink(P, E.polyline([(0, base + 1), (W, base + 3)], 1.0), .5)


def boundary(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam == 'V':
        fr = Frame(yard_back('day', 478).copy(), 0.0); close_V(fr, shot, t, 'day', nv + 1); return fr
    if cam == 'E':
        fr = Frame(yard_back('day', 300).copy(), 0.0); close_E(fr, shot, t); return fr
    if cam == 'faces':
        fr = Frame(yard_back('day', 150).copy(), 0.0)
        strip = K2.wall_face_strip(300)
        sl = (slice(140, 440), slice(0, W))
        fr.P[sl] = np.minimum(np.full((300, W), .78, np.float32), 1 - strip[:, 300:300 + W] * .9)
        ink(fr.P, E.polyline([(0, 140), (W, 140)], 4.0), .95)
        for k, (fx_, fy_, fs) in enumerate([(120, 240, 92), (250, 320, 80), (370, 230, 96), (500, 310, 84), (630, 235, 90),
                                            (760, 320, 82), (880, 240, 94), (190, 395, 70), (440, 400, 72), (700, 395, 70)]):
            face_in_iron(fr, fx_, fy_, fs, k)
        vulture(fr, shot, t, 70, 560, 300, pole_on=False, rec=False) if False else None
        a = eelman(fr, shot, t, 560, 462, 1.3, rot0=-8.0)
        fr.rust[:] *= 1 - a                                            # the plates' rust stays on the plates, not on him
        return fr
    fr = Frame(boundary_back().copy(), 0.0)
    boundary_wide(shot, t, fr)
    vulture(fr, shot, t, 82, 330, 150, pole_w=12)
    eelman(fr, shot, t, 620, 470, 1.0, rot0=-3.0)
    if cam == 'poles': return zoom(fr, 1.14, (480, 250))
    return fr


# ------------------------------------------------------------------ Kingdom Come (1995)
K_H = 400
TP = (250, 482, 330)               # the telephone pole: foot x, foot y, height
DAIS = (520, 760, 330, 482)        # x0, x1, top, ground
SEAT = (640, 330)


@functools.lru_cache(None)
def tpole_geom():
    c = K2.tpole(TP[2])
    x0, y0 = TP[0] - c.anchor[0], TP[1] - c.anchor[1]
    A = c.alpha > .5
    rows = np.nonzero(A.sum(1) > c.w * .5)[0]                          # the cross-arms
    arms = []
    for r in rows:
        if not arms or r - arms[-1][-1] > 3: arms.append([r])
        else: arms[-1].append(r)
    ys = [y0 + (a[0] + a[-1]) / 2 for a in arms]
    xs = np.nonzero(A[int(np.mean(arms[0]))])[0]
    return c, (x0, y0), ys, (x0 + xs.min(), x0 + xs.max())


TIP = 32.0                         # round 2: the chair is tipped back on a timber wedge, its seat turned up to the sky


@functools.lru_cache(None)
def tipped_throne(height, sy=1.0, deg=TIP):
    """Swan's Bishop's Chair tipped back by deg about its rear foot (its seat turns up toward the top right, where the
    wires go). Returns the cut (anchor: the rear foot), and, relative to the rear foot, the front foot and the seat"""
    c = F.squash(K2.throne(height), 1, sy) if sy != 1.0 else K2.throne(height)
    piv = (c.w * .06, c.h - 1)
    r = F.rotate(c, deg, pivot=piv)
    th = math.radians(deg)
    rot = lambda x, y: ((x - piv[0]) * math.cos(th) + (y - piv[1]) * math.sin(th), -(x - piv[0]) * math.sin(th) + (y - piv[1]) * math.cos(th))
    return r, rot(c.w * .92, c.h - 1), rot(c.w * .52, c.h * .62)


def wedge(P, x0, y0, fx, fy, k=.9):
    """the timber wedge the tipped chair rests on: from its rear foot (x0, y0) along the floor to under its front foot
    (fx, fy), hatched as wood, outlined"""
    im = Image.new('L', (W, H), 0)
    ImageDraw.Draw(im).polygon([(x0 - 4, y0 + 1), (fx + 10, y0 + 1), (fx + 10, fy - 2), (fx - 6, fy - 2)], 255)
    m = np.asarray(im, np.float32) / 255 > .5
    wood = 1 - np.maximum(np.clip(.55 * E.hatch(.6, 90 - TIP, 2.4), 0, 1), .35) * .85
    P[:] = np.where(m, wood, P); ink(P, E.contour(m), k)
    for q in (.33, .66):                                                  # two struts
        ink(P, E.polyline([(x0 + (fx - x0) * q, y0), (x0 + (fx - x0) * q, y0 + (fy - y0) * q)], 2.0), k)


@functools.lru_cache(None)
def kc_back(dark):
    P = yard_back('dusk', K_H, 1.0).copy()
    c, (x0, y0), arm_y, (ax0, ax1) = tpole_geom()
    F.paste(P, c, TP[0], TP[1])
    # the wires: from each arm's ends up and out of the frame, toward the sky, sagging a little
    for k, ay in enumerate(arm_y[:2]):
        for ex, side in ((ax1, 1), (ax0, -1)):
            if side < 0 and k > 0: continue
            pts = [(ex + (1100 - ex) * u + 0 * side, ay + (-120 - ay) * u + 40 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 40)]
            ink(P, E.polyline(pts, 1.1), .9)
    # the dais: a platform on four posts, steps at its left
    x0d, x1d, top, gnd = DAIS
    plat = (XX >= x0d) & (XX <= x1d) & (YY >= top) & (YY <= top + 10)
    posts = np.zeros((H, W), bool)
    for px in (x0d + 6, x0d + 70, x1d - 70, x1d - 6): posts |= (np.abs(XX - px) <= 4) & (YY > top) & (YY <= gnd)
    braces = np.maximum(E.polyline([(x0d + 6, gnd), (x0d + 70, top + 10)], 2), E.polyline([(x1d - 6, gnd), (x1d - 70, top + 10)], 2))
    wood = 1 - np.maximum(np.clip(.55 * E.hatch(.6, 90, 2.4), 0, 1), .35) * .85
    P = np.where(plat | posts, wood, P); ink(P, braces, .85); ink(P, E.contour(plat | posts), .9)
    for k in range(6):                                                    # the steps
        sy_ = gnd - (gnd - top) * (k + 1) / 7; sx_ = x0d - 70 + 10 * k
        ink(P, E.polyline([(sx_, sy_), (sx_ + 34, sy_)], 3), .9)
    ink(P, E.polyline([(x0d - 70, gnd), (x0d - 10, top + 6)], 2), .9); ink(P, E.polyline([(x0d - 36, gnd), (x0d + 24, top + 6)], 2), .9)
    # the throne, raised, a little foreshortened (turned up to the sky)
    th, (fx_, fy_), _ = tipped_throne(210, .9)
    rx = SEAT[0] - 105
    F.paste(P, th, rx, top + 1)
    wedge(P, rx, top + 1, rx + fx_, top + 1 + fy_)
    # the receiver: a horn on a wire from the lowest arm, hung at the chair's right arm
    hx, hy = SEAT[0] + 70, top - 70
    ink(P, E.polyline([(ax1, arm_y[-1])] + [(ax1 + (hx - ax1) * u, arm_y[-1] + (hy - arm_y[-1]) * u + 60 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 30)], 1.2), .9)
    return P.astype(np.float32), (hx, hy)


def horn(P, x, y, s=1.0, ang=0.0):
    """the receiver (own drawing): a small flared horn, hatched"""
    pts = [(0, -3), (16, -6), (26, -12), (26, 12), (16, 6), (0, 3)]
    a = math.radians(ang)
    q = [(x + s * (px * math.cos(a) - py * math.sin(a)), y + s * (px * math.sin(a) + py * math.cos(a))) for px, py in pts]
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon(q, 255); m = np.asarray(im, np.float32) / 255
    P[:] = np.where(m > .5, 1 - np.maximum(E.hatch(np.full((H, W), .6, np.float32), 30, 2.4), .3), P)
    ink(P, E.contour(m > .5), .95)


def answer_light(fr, shot, t, path):
    """when something answers: a light runs down the wire to the receiver"""
    c_ = cue(shot, 'answer')
    if not c_: return
    u = (t - c_[0] + .9) / 1.0
    if 0 <= u <= 1.4:
        p = np.asarray(path); k = min(len(p) - 1, int(u * (len(p) - 1)))
        x, y = p[k]; d = np.hypot(XX - x, YY - y)
        fr.light[:] = np.maximum(fr.light, np.exp(-(d / 9) ** 2) * (1 - max(0, u - 1) / .4))


def kingdom(shot, t, dark=None):
    cam, since, nv = cam_at(shot, t)
    night = .25 + .35 * ease(t / shot['d']) if dark is None else dark
    if cam == 'V':
        fr = Frame(yard_back('dusk', 486).copy(), night); close_V(fr, shot, t, 'dusk', nv, perch='tpole'); return fr
    if cam == 'E':
        fr = Frame(yard_back('dusk', 300).copy(), night); close_E(fr, shot, t, rot0=-10.0); return fr
    s0, s1 = cue(shot, 'sit') if cue(shot, 'sit') else (1e9, 1e9)
    if cam == 'throne':                                                # close: the chair big, the Eelman in it
        fr = Frame(yard_back('dusk', 520).copy(), night)
        th, (fx_, fy_), _ = tipped_throne(520, 1.0, TIP - 4)
        F.paste(fr.P, th, 250, 640)
        wedge(fr.P, 250, 640, 250 + fx_, 640 + fy_)
        hx, hy = 640, 250
        wire = [(hx + 10 + (1000 - hx) * u, hy - 8 + (-60 - hy) * u - 30 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 40)]
        ink(fr.P, E.polyline(wire, 1.6), .9)
        horn(fr.P, hx, hy, 2.2, 200)
        # round 2: when the line answers he startles, and his head turns up the line toward it, and stays there,
        # listening, until he can speak ("Somebody answered!")
        ans = cue(shot, 'answer'); up = jolt = 0.0
        if ans:
            nxt = min([l['t0'] for l in shot['lines'] if l['t0'] > ans[0]] or [ans[0] + 4])
            up = ease((t - ans[0] - .1) / .8) * (1 - ease((t - nxt - 1.2) / .8))
            jolt = bump(t, ans[0] - .05, .45)
        eelman(fr, shot, t, 400 + 10 * up, 372 - 14 * up + 6 * jolt, 1.3, rot0=-22.0 - 22.0 * up - 8.0 * jolt + 3.0 * up * math.sin(2 * math.pi * 1.3 * t),
               flip=True, lean_dir=1)
        answer_light(fr, shot, t, wire[::-1])
        return fr
    P, (hx, hy) = kc_back(0)
    fr = Frame(P.copy(), night)
    c, (x0, y0), arm_y, (ax0, ax1) = tpole_geom()
    vulture(fr, shot, t, TP[0] + 2, y0 + 4, 118, pole_on=False)          # (round 2: 92 -> 118, so its listening reads)
    horn(fr.P, hx, hy, 1.0, 200)
    u = ease((t - s0) / max(.1, s1 - s0))
    _, _, (sx_, sy_) = tipped_throne(210, .9)
    seat = (SEAT[0] - 105 + sx_, SEAT[1] + 1 + sy_)
    ex, ey = 560 + (seat[0] - 10 - 560) * u, 462 + (seat[1] - 30 - 462) * u
    eelman(fr, shot, t, ex, ey, .8 - .3 * u, rot0=-6.0 - 16 * u, flip=u > .5)
    return fr


def inside(t, t_on):
    """the interlude's last image, inside the square: Kingdom Come at night, the Eelman small on the throne, the
    Vulture on the telephone pole, the wires up into the dark"""
    fake = dict(shot='inside', lines=[], cues=[{'k': 'sit', 'at': -2.0, 'to': -1.0}], d=10.0, cam0='kc')
    LAST.clear()
    fr = kingdom(fake, t, dark=.62)
    LAST.clear()
    return fr.rgb().astype(np.float32)


SHOTS = {'workshop': workshop, 'meeting': meeting, 'boundary': boundary, 'kingdom': kingdom}
