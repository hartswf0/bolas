"""Kingdom IV · Ernst. The pictures of every shot but the held scene, read from timing/kingdom.json (the Cyberiad's
rule: the picture reads the timing; nothing is hand-synced). Each shot is a function (shot, t) -> (P paper, night,
rust mask or None, tints) on the 960x540 page; render.py turns it to RGB, prints the plate rule and the caption.

The double act's acting (vpose, vulture, eelman, close) is the Part III pilot's, copied; the setups are Part IV's:
  yard        the Superstructure going up, a stage a year (1997-2002), the year struck on a cast plate by the
              numbering head; the Vulture on a different pole each year, greening as it goes (its patina)
  road / gate the Sewer Brick Road close (covers cast with their years), the Super Hoser spraying the queue; the gate,
              the diplomas, the let-in on the gallows platform holding the hose
  press / terminus / river / phone   the press-pulpit at work and the Terminus (the Eelman in frame with each), the
              lamps lighting together, Prescott's receiver for the Dogmatizer's line
  porch / hand  Downing's cottage, Number 13 on the veranda, the moth landing on his hand; he steps off the plate
  line / n13 / two / count / car7    the inspectors' two receivers; Number 13 on the bank; the double act; the
              count, eleven, car 7 skipped (the number that is missing); car 7 close, driving on
  V / E       close: one of the two, large, against Doré's sky"""
import math, functools, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import engrave as E
import frag as F
import kit as K
import iron as I_
import stage as S
import world as Wd
import scene as SN
import card as CD

W, H = 960, 540
XX, YY = E.XX, E.YY
LAST = {}
LASTA = {}        # the Vulture's alpha in the frame just drawn (its patina is printed over it)          # the boxes of the double act in the frame just drawn (render.py records them for the checks)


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


SHRUG = ('already rusting', 'people wet', 'We will see', 'own time', 'going before')
LOOK = (-7.0, 5.0, -3.0, 8.0, -5.0, 3.0)


def listening(shot, who, t, pre=.25, post=.45):
    """(how much `who` is listening at t: 0..1, the other's smoothed voice, the other's current line or None).
    Round 2 (repair 3): a listener is never idle while the other talks: it follows the voice."""
    other = 'E' if who == 'V' else 'V'
    for ln in shot.get('lines', []):
        if ln['who'] != who and ln['t0'] - pre <= t < ln['t1'] + post:
            u = min(1.0, (t - ln['t0'] + pre) / .35) * min(1.0, (ln['t1'] + post - t) / .35)
            return max(0.0, u), env_smooth(shot, ln['who'], t, .3), ln
    return 0.0, 0.0, None


def vpose(shot, t):
    """the Vulture's acting, read from its lines: speech nods and opens the bill; each line has its own look (pitch);
    a question tips the head up; a key line turns the head (mirrored, through edge-on) and back; some lines end in a
    shrug of the wings"""
    e = env_at(shot, 'V', t); es = env_smooth(shot, 'V', t)
    pitch = shrug = 0.0; toggles = []
    vl = [l for l in shot.get('lines', []) if l['who'] == 'V']
    for k, l in enumerate(vl):
        s = l['say']; a, b = l['t0'], l['t1']
        if l.get('key'): toggles += [a + .3, b + .9]
        elif s.endswith('?'): pitch += 9 * ease((t - a + .1) / .3) * (1 - ease((t - b - .4) / .4))
        else: pitch += LOOK[k % len(LOOK)] * ease((t - a + .15) / .35) * (1 - ease((t - b - .3) / .4))
        if any(x in s for x in SHRUG): shrug += bump(t, b - .55, .75)
    flips, sx = 0, 1.0
    for a in toggles:
        u = (t - a) / .32
        if u >= .5: flips += 1
        if 0 <= u <= 1: sx = min(sx, max(.14, abs(math.cos(math.pi * u))))
    nod = -10.0 * e * math.sin(t * 4.6) - 1.6 * math.sin(t * .7)
    # listening: the head bobs with the other's phrases and tips toward the speaker, the body leans in; on a long
    # line it cocks its head to look with the other eye, and back; the bill parts at the other's loud words
    li, eo, ln = listening(shot, 'V', t)
    lgape = 0.0
    if li > 0:
        nod += li * (3.2 * math.sin(2 * math.pi * 1.05 * t) + 9.0 * eo * math.sin(2 * math.pi * 2.3 * t))
        pitch += li * (-6.0 + 5.0 * eo)
        lgape = li * max(0.0, eo - .45) * 14
        if ln['t1'] - ln['t0'] > 1.6:
            for a in (ln['t0'] + .5, ln['t1'] - .25):
                u = (t - a) / .32
                if u >= .5: flips += 1
                if 0 <= u <= 1: sx = min(sx, max(.14, abs(math.cos(math.pi * u))))
    gape = max(min(16.0, 20 * e), lgape)
    return dict(e=e, gape=int(round(gape / 2)) * 2, nod=nod, pitch=pitch, flip=flips % 2 == 1, sx=sx,
                shrug=shrug + .5 * li * eo, lean=-3.5 * es - 4.0 * li)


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
    a1 = F.paste(P, b, x, foot); a2 = F.paste(P, hr, hx, hy); LASTA['V'] = np.maximum(a1, a2)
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
    # listening (round 2, repair 3): it swings toward the Vulture's voice, twitches on its stresses, and its mouth
    # opens as if to cut in
    li, eo, _ = listening(shot, 'E', t)
    lsw = li * (5.0 * math.sin(2 * math.pi * .8 * t) + 6.0 * eo * math.sin(2 * math.pi * 3.1 * t))
    if li > 0 and eo > .5: lvl = max(lvl, int(round(2 + 3 * (eo - .5) * 2)))
    # reactions (cues 'gape' and 'recoil'): the jaw drops, the body jerks back and tips up, not speaking
    rk = 0.0
    g_ = cue(shot, 'gape')
    if g_ and g_[0] <= t < g_[1] and e < .08:
        lvl = max(lvl, int(round(6 * ease((t - g_[0]) / .25))))
    r_ = cue(shot, 'recoil')
    if r_: rk = bump(t, r_[0], max(.3, r_[1] - r_[0])) if r_[0] <= t < r_[1] else 0.0
    c = K.eelman_mouth(length, lvl, flip)
    if sx < .995: c = F.squash(c, sx, 1)
    x = x - (-1 if flip else 1) * .05 * length * es                       # leans in toward the Vulture to argue
    x = x + (-1 if flip else 1) * .08 * length * rk                       # and jerks back on a recoil
    ang = 2.4 * math.sin(t * 1.3) + 7.0 * e * math.sin(t * 13.0) + (-1 if flip else 1) * 4.0 * es + lsw - 9.0 * rk
    bob = 3.0 * e * math.sin(t * 17.0) + 1.8 * math.sin(t * .9) + li * 3.0 * math.sin(2 * math.pi * 1.3 * t) - .06 * length * rk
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
        if kind == 'yard': pass
    else:
        eelman(P, shot, t, 560, 250, 700, wire_top=0)
    return P




# ------------------------------------------------------------------ Part IV: tools
GREEN = (92, 116, 98)          # the Vulture's patina: grey-green cast metal (a second printing, as the rust is)


def text_mask(s, x, y, size, kind='serif_b', anchor='mm'):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x, y), s, font=CD.font(kind, size), fill=255, anchor=anchor)
    return np.asarray(im, np.float32) / 255


def zoom(A, box):
    """crop box (x0, y0, x1, y1) of a full-frame float array and enlarge it to the frame (an engraving enlarged)"""
    x0, y0, x1, y1 = box
    im = Image.fromarray(np.ascontiguousarray(A[int(y0):int(math.ceil(y1)), int(x0):int(math.ceil(x1))]).astype(np.float32), 'F')
    return np.array(im.resize((W, H), Image.BILINEAR), np.float32)


def poleb(P, x, top, bottom, w):
    pP, pA = _pole(int(x), int(top), int(bottom), int(w))
    m = pA > .01; P[m] = P[m] * (1 - pA[m]) + pP[m] * pA[m]


def patina(level):
    a = LASTA.get('V')
    return [] if a is None or level <= 0 else [(np.clip(a * level, 0, 1), GREEN)]


def limp(t, rate=.62):
    return 2.0 * abs(math.sin(math.pi * t / rate)) * (1.0 if int(t / rate) % 2 == 0 else .45)


@functools.lru_cache(None)
def diploma(h=12):
    s = 4; im = Image.new('L', (int(h * 1.6 * s), int(h * s)), 0); d = ImageDraw.Draw(im)
    d.rectangle([2 * s, h * s * .25, h * 1.6 * s - 2 * s, h * s * .75], 255)
    d.ellipse([0, h * s * .2, 5 * s, h * s * .8], 255); d.line([(h * .8 * s, h * s * .2), (h * .8 * s, h * s * .8)], 0, s)
    m = np.asarray(im, np.float32) / 255
    return F.Cut(m * .35 + (m - (np.asarray(im.filter(ImageFilter.MinFilter(5)), np.float32) / 255)).clip(0, 1) * .8, m).scaled(1 / s)


def queue_soul(P, i, x, y, h, t, scroll=True):
    """one of the commuters: a soul (shade on an eel, as in Part III) standing, a diploma under its fin"""
    c = K.soul(i % 12, h); b = 1.2 * math.sin(t * 2.3 + i * 1.9)
    F.paste(P, c, x, y + b)
    if scroll: F.paste(P, diploma(max(6, int(h * .16))), x + c.w * .32, y + b + h * .12)


def water(P, src, ends, t, w=1.0, k=.75):
    """streaks of water from src to each end, dashes running down them"""
    for j, (ex, ey) in enumerate(ends):
        c1 = (src[0] + (ex - src[0]) * .2, src[1] + 6)
        pts = [(src[0] + (c1[0] - src[0]) * 2 * u * (1 - u) + (ex - src[0]) * u * u, src[1] + (c1[1] - src[1]) * 2 * u * (1 - u) + (ey - src[1]) * u * u)
               for u in np.linspace(0, 1, 20)]
        ph = (t * 3.1 + j * .37) % 1.0
        for q in range(19):
            if ((q / 19 - ph) % 1.0) < .55: ink(P, E.polyline(pts[q:q + 2], w * (.8 + .7 * q / 19)), k)


# ------------------------------------------------------------------ building: the year counter, 1997 -> 2002
YEAR_PLATE = (24, 104, 204, 170)              # the hole's cut-out spans x 60-125, y 44-72 (scene.scars)
VP_X = (64, 150, 236, 322, 108, 194)          # the Vulture's poles: a different one each year


def year_of(shot, t):
    a, b = cue(shot, 'years'); u = min(1.0, max(0.0, (t - a) / max(1e-3, b - a)))
    k = min(5, int(u * 5 + 1e-6)) if t < b else 5
    tk = a + (b - a) * k / 5                                # when this year was struck
    return 1997 + k, k, u, tk


def year_plate(P, year, since):
    """a cast plate at the left, the year struck into it by the numbering head (the year counter). Round 2 (repair
    9): below the torn hole and clear of it, which stays open in the sky above"""
    x0, y0, x1, y1 = YEAR_PLATE
    box = (E.XX >= x0) & (E.XX <= x1) & (E.YY >= y0) & (E.YY <= y1)
    P[box] = np.minimum(P[box], .86)
    ink(P, E.polyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], 2.2))
    hit = 1.0 - ease((since - .05) / .35) if since >= 0 else 0.0
    ink(P, text_mask(str(year), (x0 + x1) / 2 + 1.5 * hit, (y0 + y1) / 2 + 4 + 2 * hit, 46), .95)
    if 0 <= since < .25:                                     # the die, just struck, sliding off it to the right (not up: the hole)
        d = K_die(); F.paste(P, d, (x0 + x1) / 2 + 150 * ease(since / .25), y0 - 1)


@functools.lru_cache(None)
def K_die():
    return I_.die(110, 30).scaled(1.0)


def building(shot, t):
    cam, since, nv = cam_at(shot, t)
    year, k, u, tk = year_of(shot, t)
    if cam in ('V', 'E'):
        P = close(shot, t, 'day', cam, nv); return P, 0.0, None, patina(.25 + .75 * u) if cam == 'V' else []
    P, rust, _ = SN.running(t, spray_on=False, lamps_on=False, stage=k)
    for px_ in VP_X: poleb(P, px_ + 4, 330, Wd.TOP[int(px_)] + 30, 10)
    vulture(P, shot, t, VP_X[k], 332, 118, pole_on=False)
    eelman(P, shot, t, 400, 112, 210, wire_top=0)
    year_plate(P, year, t - tk)
    return P, 0.0, rust, patina(.25 + .75 * u)


# ------------------------------------------------------------------ road: the Sewer Brick Road, the hose, the gate
def road_y(x): return 470 - (x - 0) * .14


@functools.lru_cache(None)
def road_back():
    P = 1 - Wd.sky_tall('day', 300)
    g = Wd.plate_v('ground', W, 260)
    yy = E.YY; top = 300 + 6 * np.sin(np.arange(W) / 90.0)
    below = yy >= top[None, :]
    rows = np.clip((yy - top[None, :]).astype(int), 0, g.shape[0] - 1)
    P = np.where(below, .35 + .65 * g[rows, E.XX.astype(int)], P)
    ink(P, (np.abs(yy - top[None, :]) < 1.0).astype(np.float32), .9)
    yc = road_y(E.XX[0])
    band = np.abs(yy - yc[None, :]) < 34
    bricks = np.maximum(E.ruled(np.full((H, W), .9, np.float32), 9.0, yy - yc[None, :] + 200),
                        ((((E.XX + 11 * (((yy - yc[None, :] + 200) // 9) % 2)) % 22) < 1.4)).astype(np.float32))
    P[band] = np.minimum(1 - .5 * bricks[band], .95)
    ink(P, (np.abs(np.abs(yy - yc[None, :]) - 34) < 1.1).astype(np.float32))
    rust = np.zeros((H, W), np.float32)
    for k in range(7):
        x = 70 + k * 118; a = F.paste(P, I_.cover_cut(52, 19, 1996 + k, k), x, road_y(x) + 4); rust = np.maximum(rust, a * .6)
    # the gallows at the right, the fire engine at its foot, the hose up it
    ink(P, E.polyline([(860, 330), (860, 70)], 9)); ink(P, E.polyline([(866, 74), (735, 74)], 8))
    ink(P, E.polyline([(860, 130), (810, 76)], 4)); ink(P, E.polyline([(838, 190), (900, 190)], 4))
    ink(P, E.polyline([(872, 320), (872, 64), (742, 64), (735, 96)], 4))
    F.paste(P, I_.fire_engine(170), 880, 380)
    F.paste(P, I_.nozzle(54), 736, 96)
    return P.astype(np.float32), rust


ROAD_SRC = (712, 140)


def road(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None, []
    if cam == 'gate': return gate_view(shot, t)
    P0, rust = road_back(); P = P0.copy()
    for j in range(6):                                       # the queue, walking up the road, soaked
        x = (60 + j * 120 + 14 * t) % 760 + 20
        queue_soul(P, j + 2, x, road_y(x) - 96, 92, t)
    water(P, ROAD_SRC, [(200 + 70 * j, road_y(200 + 70 * j) - 4) for j in range(8)], t, 1.2, .7)
    queue_soul(P, 9, 852, 124, 62, t, scroll=False)          # on the platform, one of the let-in, holding the hose
    vulture(P, shot, t, 70, 300, 150); eelman(P, shot, t, 480, 70, 230)
    return P, 0.0, rust, []


GATE_BOX = (392, 158, 808, 392)          # round 2 (repair 4): wide enough to hold the gallows platform and the gate


def gate_view(shot, t):
    """the gate, close: the queue with its diplomas; one goes in; the ones let in stand on the gallows platform
    holding the hose (Ashton's 'hosed become hosers')"""
    P, rust, _ = SN.running(t, spray_on=True, lamps_on=False)
    P = zoom(P, GATE_BOX); rust = zoom(rust, GATE_BOX)
    sc = W / (GATE_BOX[2] - GATE_BOX[0])
    gx = (S.GATE_X - GATE_BOX[0]) * sc; gy = (S.GATE_Y1 - GATE_BOX[1]) * sc
    op = bump((t % 4.0), 1.0, 2.0)                          # the gate opens for one, every four seconds
    m = (np.abs(E.XX - gx) <= S.GATE_HALF * sc * op) & (E.YY >= (S.GATE_Y0 - GATE_BOX[1]) * sc) & (E.YY <= gy)
    P[m] = np.maximum(P[m], .8)
    for j in range(5):
        x = gx - 70 - j * 78 + 40 * ((t % 4.0) / 4.0)
        if x < gx - 30: queue_soul(P, j + 3, x, gy - 150 - (gx - x) * .04, 120, t)
    plat = []
    for j in range(2):                                        # on the platform, holding the hose
        c = K.soul((9 + j) % 12, 70); x = (488 - GATE_BOX[0]) * sc + 34 * j; y = (220 - GATE_BOX[1]) * sc - 74
        queue_soul(P, 9 + j, x, y, 70, t, scroll=False)
        plat.append([round(x - c.anchor[0]), round(y - c.anchor[1] - 2), round(x - c.anchor[0] + c.w), round(y - c.anchor[1] + c.h + 2)])
    hx = (S.HOSER[0] - GATE_BOX[0]) * sc                      # the hose in their fins, down to the nozzle
    ink(P, E.polyline([((515 - GATE_BOX[0]) * sc, (214 - GATE_BOX[1]) * sc), (plat[1][0] + 10, plat[1][1] + 40), (plat[0][0] + 8, plat[0][1] + 44), (hx + 6, (S.HOSER[1] + 4 - GATE_BOX[1]) * sc)], 4.5))
    LAST['platform'] = plat
    eelman(P, shot, t, 840, 60, 170)
    return P, 0.0, rust, []


# ------------------------------------------------------------------ machine: the press-pulpit, the Terminus, the lamps, the line
PRESS_BOX = (360, 40, 960, 377.5)
TERM_BOX = (650, 0, 890, 135)


def machine(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None, []
    if cam == 'phone': return phone(shot, t, 'D')
    lamps_at = cue(shot, 'lamps')[0]
    if cam in ('press', 'terminus'):
        P, rust, _ = SN.running(t, spray_on=True, lamps_on=True)
        box = PRESS_BOX if cam == 'press' else TERM_BOX
        P = zoom(P, box); rust = zoom(rust, box)
        if cam == 'press': eelman(P, shot, t, 210, 150, 260)
        else: eelman(P, shot, t, 190, 250, 250)
        return P, 0.0, rust, []
    return river_view(shot, t, lit_from=lamps_at), 0.0, None, []


@functools.lru_cache(None)
def river_back():
    P = 1 - Wd.sky_tall('day', 360)
    hi, hm = Wd.hill_ink(); P = np.where(hm, 1 - hi, P)
    return P.astype(np.float32)


@functools.lru_cache(None)
def big_lamp(lit, r=9):
    c, g = SN.lamp_cut(lit); k = r / (6.46 if lit else 4.2)     # the close views keep their round-1 lamp size
    return c.scaled(k), (g.scaled(k) if g is not None else None)


def river_view(shot, t, lit_from=0.0, two=True, own7=None, count=None):
    """the river, close: cars large, each with its lamp on the roof; the lamps light together on the broadcast
    (a blow every second); car 7 lights on its own time once it has the moth (own7 = the hand-off time)"""
    P = river_back().copy(); Wd.river(P, 9 * t)
    u = ((t - .8) % 1.0); lit = t >= lit_from and .4 <= u < .7
    boxes = []
    for i in range(12):
        cx = 54 + i * 77.5 + 3.0 * math.sin(.35 * t + i * .9); cc = K.car(i, 72)     # round 2: all twelve in frame
        ry = S.ROAD_Y + 10 + 3.0 * math.sin(2 * math.pi * .5 * t + 1.3 * i)          # each car floats on the river (round 2, repair 6)
        boxes.append([round(cx - cc.anchor[0]), round(ry - cc.anchor[1]) - 47, round(cx - cc.anchor[0] + cc.w), round(ry - cc.anchor[1] + cc.h)])
        F.paste(P, cc, cx, ry)
        wx = cx - cc.anchor[0] + cc.window[0]; wy = ry - cc.anchor[1] + cc.window[1]
        F.paste(P, K.soul_in_window(i, 16), wx, wy)
        l = lit
        if own7 is not None and i == 7:
            l = t >= own7 and ((t - own7) * .62) % 1.0 < .35 * .62; F.paste(P, I_.moth(13), wx + 13, wy - 1)
        c, g = big_lamp(bool(l), 6)
        F.paste(P, c, cx + 2, ry - 36)
        if g is not None:
            a = F.paste(np.ones((H, W), np.float32), g, cx + 2, ry - 36); P[a > .2] = np.maximum(P[a > .2], a[a > .2])
        if count is not None:
            k = count.get(i)
            if k is not None: ink(P, text_mask(str(k[0]), cx + 2, ry - 62, 22) * k[1])
    LAST['cars'] = boxes
    if two:
        vulture(P, shot, t, 90, 400, 170); eelman(P, shot, t, 700, 120, 250)
    return P


@functools.lru_cache(None)
def phone_back():
    P = np.ones((H, W), np.float32)
    ink(P, E.ruled(np.full((H, W), .55, np.float32), 4.0) * .5)
    return P


def phone(shot, t, who):
    """the line: Prescott's hand at the receiver, large; the wire running off to the Terminus. For the inspectors:
    two hands, facing, and the wire between them"""
    P = phone_back().copy()
    if who == 'D':
        e = env_smooth(shot, 'D', t, .15); c = I_.receiver(470)
        c = F.squash(c, 1 + .025 * e, 1 + .025 * e)
        F.paste(P, c, 600, 280)
        ink(P, E.polyline([(560, 520), (420, 470), (200, 500), (0, 430)], 2.4))
        return P, 0.0, None, []
    eI = env_smooth(shot, 'I', t, .15); eJ = env_smooth(shot, 'J', t, .15)
    a = F.squash(I_.receiver(380, True), 1 + .03 * eI, 1 + .03 * eI); b = F.squash(I_.receiver(380), 1 + .03 * eJ, 1 + .03 * eJ)
    F.paste(P, a, 230, 270); F.paste(P, b, 730, 270)
    pts = [(300 + 360 * u, 470 + 40 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 30)]
    ink(P, E.polyline(pts, 2.2))
    return P, 0.0, None, []


# ------------------------------------------------------------------ thirteen: the porch, the moth, the step off the plate
PORCH_X0, PORCH_Y0, PORCH_W = 50, 16, 860


@functools.lru_cache(None)
def porch_back():
    P = np.ones((H, W), np.float32)
    F.paste(P, I_.porch(PORCH_W), PORCH_X0 + PORCH_W / 2, PORCH_Y0 + I_.porch(PORCH_W).h / 2)
    return P


N13_PORCH = (360, 500, 150)       # feet x, y, height on the veranda


def n13_porch(P, rust, x, y, h, t, speak=0.0, sway=0.0):
    """Number 13 at (x, y) feet, h tall; speak tips him forward, sway (degrees) rocks him on his feet. His head is
    printed in rust in every pose, at any size, cut at the frame's edge (round 2, repair 6)"""
    c, r = I_.number13(h); hand = (c.hand[0] - c.anchor[0], c.hand[1] - c.anchor[1])
    deg = -3 * speak + sway
    rc = F.Cut(r, r, c.anchor)
    if abs(deg) > .05:
        c = F.rotate(c, deg, c.anchor); rc = F.rotate(rc, deg, rc.anchor)
        th = math.radians(deg); hand = (hand[0] * math.cos(th) + hand[1] * math.sin(th), -hand[0] * math.sin(th) + hand[1] * math.cos(th))
    a = F.paste(P, c, x, y)
    x0, y0 = int(round(x - rc.anchor[0])), int(round(y - rc.anchor[1]))
    SN.put_mask(rust, rc.alpha, x0, y0)
    hb = np.nonzero(rc.alpha > .5)
    if len(hb[0]): LAST['n13head'] = [x0 + int(hb[1].min()), y0 + int(hb[0].min()), x0 + int(hb[1].max()) + 1, y0 + int(hb[0].max()) + 1]
    return (x + hand[0], y + hand[1])


@functools.lru_cache(None)
def porch_moth():
    """the moth in the porch wide, printed darker than the plate so it reads against the grey engraving"""
    m = I_.moth(46)
    return F.Cut(np.clip(m.ink * 1.5 + .25, 0, 1), m.alpha, m.anchor)


def moth_at(shot, t, hand):
    """the moth: (round 2, repair 6) from cue 'moth_circle' it circles in front of the porch, over the pale wall, then (cue 'moth') it comes
    down onto his hand"""
    a, b = cue(shot, 'moth')
    c0 = cue(shot, 'moth_circle')
    def circ(tt):
        ph = 2 * math.pi * .45 * (tt - (c0[0] if c0 else a))
        return (480 + 130 * math.cos(ph) + 20 * math.sin(3 * ph), 296 + 26 * math.sin(ph))        # over the pale wall
    flap = .35 + .65 * abs(math.cos(t * 22))
    if t < a:
        return (circ(t), flap) if (c0 and t >= c0[0]) else (None, 1.0)
    if t >= b: return hand, 1.0
    u = (t - a) / (b - a); s = circ(a) if c0 else (1000.0, 90.0); m = (hand[0] + 260, hand[1] - 200)
    x = (1 - u) ** 2 * s[0] + 2 * u * (1 - u) * m[0] + u * u * hand[0] + 18 * math.sin(9 * u) * (1 - u)
    y = (1 - u) ** 2 * s[1] + 2 * u * (1 - u) * m[1] + u * u * hand[1] + 14 * math.sin(13 * u) * (1 - u)
    return (x, y), flap


def thirteen(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None, []
    rust = np.zeros((H, W), np.float32)
    if cam == 'hand':
        P = zoom(porch_back(), (260, 180, 580, 360)).clip(0, 1)
        P = .35 + .65 * P
        hx, hy = n13_porch(P, rust, 470, 1150, 1100, t, sway=.6 * math.sin(t * 1.1))
        fl = .5 + .5 * abs(math.cos(2 * math.pi * .85 * t))                 # its wings open and close
        mc = F.squash(I_.moth(150), fl, 1); mx, my = hx - 10 + 12 * math.sin(t * .9), hy - 30 + 4 * math.sin(t * 1.7)
        F.paste(P, mc, mx, my)
        LAST['moth'] = [round(mx - 75), round(my - mc.h / 2), round(mx + 75), round(my + mc.h / 2)]
        return P, 0.0, rust, []
    P = porch_back().copy()
    x, y, h = N13_PORCH
    st = cue(shot, 'step')
    if st and t >= st[0]:
        u = (t - st[0]) / max(.1, st[1] - st[0]); x = x + 700 * ease(u * 1.15); y = y + 14 * ease(u * 3)
        y -= limp(t)
    rock = 0.0 if (st and t >= st[0]) else 1.6 * math.sin(2 * math.pi * .55 * t) + .8 * math.sin(2 * math.pi * 1.1 * t)
    y = y - (2.0 * abs(math.sin(math.pi * 1.1 * t)) if not (st and t >= st[0]) else 0.0)
    hand = n13_porch(P, rust, x, y, h, t, sway=rock)
    mp, fl = moth_at(shot, t, (hand[0] - 2, hand[1] - 6))
    if mp is not None:
        F.paste(P, F.squash(porch_moth(), fl, 1), mp[0], mp[1]); LAST['moth'] = [round(mp[0] - 23), round(mp[1] - 14), round(mp[0] + 23), round(mp[1] + 14)]
    vulture(P, shot, t, 70, 520, 160); eelman(P, shot, t, 770, 54, 200)
    return P, 0.0, rust, []


# ------------------------------------------------------------------ aftermath
N13_BOX = (420, 300, 780, 502.5)


def aftermath(shot, t):
    cam, since, nv = cam_at(shot, t)
    if cam in ('V', 'E'): return close(shot, t, 'day', cam, nv), 0.0, None, []
    if cam == 'line': return phone(shot, t, 'IJ')
    if cam == 'n13':
        P, rust, _ = SN.running(t + 30, spray_on=True, lamps_on=True, own7=True)
        P = zoom(P, N13_BOX); rust = zoom(rust, N13_BOX)
        e = env_smooth(shot, 'N', t, .2)
        n13_porch(P, rust, 420, 400, 150, t, speak=e)
        return P, 0.0, rust, []
    if cam == 'two':
        P, rust, _ = SN.running(t + 30, spray_on=True, lamps_on=True, own7=True)
        vulture(P, shot, t, 120, 474, 230); eelman(P, shot, t, 330, 120, 300)
        return P, 0.0, rust, []
    own7 = 0.0
    if cam == 'count':
        c = cue(shot, 'count')[0]; cnt = {}
        for k in range(11):
            tk = c + .15 + k * .22; i = k if k < 7 else k + 1
            if t >= tk: cnt[i] = (k + 1, min(1.0, (t - tk) / .1))
        return river_view(shot, t, 0.0, two=False, own7=own7, count=cnt), 0.0, None, []
    return car7(shot, t)


@functools.lru_cache(None)
def big_car7():
    return K.car(7, 420)


def car7(shot, t):
    """car 7, close: its driver (shade 9, the soul the pilot gave car 7, facing the way it drives) at the window, the
    moth beside him, the roof lamp lighting on its own time; it drives on"""
    P = river_back().copy(); Wd.river(P, 14 * t)
    a, b = cue(shot, 'drive'); u = max(0.0, (t - a) / max(.1, b - a))
    cx = 440 + 520 * u * u
    cc = big_car7(); y = 470 + 1.5 * math.sin(t * 2.1)
    F.paste(P, cc, cx, y)
    wx = cx - cc.anchor[0] + cc.window[0]; wy = y - cc.anchor[1] + cc.window[1]
    F.paste(P, K.soul_in_window(7, 84), wx - 6, wy + 4)
    F.paste(P, F.squash(I_.moth(64), .92 + .08 * math.sin(t * 1.3), 1), wx + 62, wy - 4)
    lit = (t * .62) % 1.0 < .35 * .62
    c, g = big_lamp(lit, 22)
    F.paste(P, c, cx + 8, y - cc.anchor[1] - 18)
    if g is not None:
        al = F.paste(np.ones((H, W), np.float32), g, cx + 8, y - cc.anchor[1] - 18); P[al > .2] = np.maximum(P[al > .2], al[al > .2])
    return P, 0.0, None, []


SHOTS = dict(building=building, road=road, machine=machine, thirteen=thirteen, aftermath=aftermath)
