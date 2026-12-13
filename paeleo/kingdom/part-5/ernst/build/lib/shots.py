"""Kingdom V · Ernst. The pictures of every passage but the held scene, read from timing/kingdom.json (the Cyberiad's
rule: the picture reads the timing; nothing is hand-synced). Each passage is a function (shot, t) ->
(P paper, night, inks, glow) on the 960x540 page; render.py prints it (world.to_rgb5), the plate rule and the caption.

A line's camera cuts in 0.2 s before the line; a cue {k: cut} cuts without a line (lib/act.py: cuts, cam_at). Setups:
  V / E           close: the Vulture (grey-green cast, on one of two poles) or the Eelman, against Doré's sky
  bus / Ebus      the eelMobile on the bare hill (2007); with the double act / the Eelman large beside it
  row / Erow      the hill of the stoves, wide; the stoves set down one by one, a counter toward 99 in the margin
  face / face2    a firebox door, close: a Lavater head looking out of the iron; two doors, the Eelman over them
  pump / Epump    the beam engine nodding over the well, close; the hill wide with the Eelman over the pump
  road / Eroad    below the hill, the Mechanical River; car 7 stopped, its lamp lit on its own time
  climb           the driver of car 7 climbs the hill with an armful of sticks
  feed / Efeed    the seventh stove and the driver at its door, close; with the Eelman
  face7           the seventh stove's door, close (Lavater's gaunt head)
  news / build    2010: the hill at dusk, the eelMobile's radio; the Blowout Preventer lowered into the line
  prev / Eprev    the hill with the preventer, the double act small; the preventer close, the Eelman beside it
  dark / Edark    after the shut: dark doors, one fire, the black ground spreading; with the Eelman
  count           the count: a numeral over each dark door, only the seventh's in fire
  seep            the black ground, close, the Vulture looking down at it
  proj / screen   the Bateman 5000 (2012) projecting into its oval; the archive film as a plate with its own label
  furn            55 Furnaces (2013): the count climbs from 12 toward 99"""
import math, functools, numpy as np
from PIL import Image, ImageDraw
import engrave as E
import frag as F
import kit as KI
import kit5 as K
import stage as S
import world as Wd
import scene as SN
import act as A
import card as CD

W, H = 960, 540
XX, YY = E.XX, E.YY
ease, bump, cue, ink = A.ease, A.bump, A.cue, A.ink
CAP = 18


def blank():
    return {k: np.zeros((H, W), np.float32) for k in ('rust', 'verd', 'blue', 'fire')}


def begin():
    A.LAST.clear(); A.MASK.clear(); A.MASK['verd'] = np.zeros((H, W), np.float32); A.MASK['steel'] = np.zeros((H, W), np.float32)


def finish(P, inks, glow, night):
    for k in ('rust', 'blue', 'fire'):
        inks[k] = inks[k] * (1 - A.MASK['verd']) * (1 - A.MASK['steel'])
    glow = glow * (1 - A.MASK['verd']) * (1 - A.MASK['steel'])
    inks['verd'] = np.maximum(inks['verd'] * (1 - A.MASK['steel']), A.MASK['verd'] * .85)
    return P, night, inks, glow


def text_mask(s, x, y, size, kind='serif_b', anchor='mm'):
    im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).text((x, y), s, font=CD.font(kind, size), fill=255, anchor=anchor)
    return np.asarray(im, np.float32) / 255


def tag(P, s, x=22, y=20, size=17, anchor='lt', kind='serif_b'):
    """a margin label printed on the page: the year, the count. Never printed over archive film."""
    m = text_mask(s, x, y, size, kind, anchor)
    ys, xs = np.nonzero(m > .05)
    if len(xs):
        P[max(0, ys.min() - 5):ys.max() + 6, max(0, xs.min() - 8):xs.max() + 9] = .97
        ink(P, (np.abs(YY - (ys.max() + 6)) < .7) * (XX >= xs.min() - 8) * (XX <= xs.max() + 8), .8)
    ink(P, m)
    return m


# ------------------------------------------------------------------ the stage in a state
def hand_flame(t):
    return .75 if (t % 1.7) < .85 else .55


def line_flames(t, a, lit=1.0):
    """line-fed strength with the pump running from a at 1 Hz (strokes a+.5+k): 1.0 in the flare window, else 0.5"""
    if t < a + .5: return .5 * lit
    ph = (t - a - .5) % 1.0
    return (1.0 if .2 <= ph < .5 else .5) * lit


def pump_depth(t, a):
    if t < a: return 0.0
    return .5 + .5 * math.cos(2 * math.pi * (t - a - .5))


def state(kind='day', t=0.0, **kw):
    st = dict(kind=kind, t=t, n=12, flames=[0.0] * 12, pump=0.0, flow=False, phase=40 * t, prev=None, feeder=None, seep=0.0,
              labels=False, dark=False)
    st.update(kw); return st


def driver_at_seventh(t, stick_t=None, h_scale=1.3):
    """the driver standing at the seventh stove on the stage (as in the held scene); a stick going in at stick_t"""
    x, y, h = S.stove_pos(S.HAND)
    c, door = K.stove(S.HAND, int(round(h)))
    dx = x - c.anchor[0] + door['x0'] + door['w'] / 2; dy = y - c.anchor[1] + door['y0'] + door['h'] * .6
    fx, fy, fh = x + h * .55, y + 4, h * h_scale
    hc = K.driver(int(fh), True); hx = fx - hc.anchor[0] + hc.hands[0]; hy = fy - hc.anchor[1] + hc.hands[1]
    st = None
    if stick_t is not None and stick_t - .6 <= t < stick_t:
        u = ease((t - stick_t + .6) / .6); st = (hx + (dx - hx) * u, hy + (dy - hy) * u - 10 * math.sin(math.pi * u))
    return dict(x=fx, y=fy, h=fh, flip=True, stick=st)


def zoom(P, inks, glow, cx, cy, z):
    """a closer look cut from the page: the region (W/z x H/z) around cx, cy enlarged to the page"""
    w, h = W / z, H / z; x0 = int(np.clip(cx - w / 2, 0, W - w)); y0 = int(np.clip(cy - h / 2, 0, H - h))
    box = (x0, y0, x0 + int(w), y0 + int(h))
    f = lambda a: np.asarray(Image.fromarray(a.astype(np.float32)).crop(box).resize((W, H), Image.LANCZOS), np.float32)
    return np.clip(f(P), 0, 1), {k: np.clip(f(v), 0, 1) for k, v in inks.items()}, np.clip(f(glow), 0, 1)


@functools.lru_cache(None)
def sky_page(kind):
    """a page of sky and hill for the closes built at their own scale (not cut from the stage)"""
    P, crest = Wd.hill5(kind)
    return P


def stove_close(P, inks, glow, i, cx, cy, h, strength, t, dark=True):
    """stove i at height h with its door's centre at (cx, cy)"""
    c, door = K.stove(i, int(h))
    x = cx - (door['x0'] + door['w'] / 2 - c.anchor[0]); y = cy - (door['y0'] + door['h'] / 2 - c.anchor[1])
    SN.paint_stove(P, inks, None, glow, i, strength, t, dark=dark, pos=(x, y, int(h)))
    return x, y


# ------------------------------------------------------------------ the eelMobile
def eelmobile(P, inks, x, foot, length, t=0.0, lit=0.0, glow=None, rock=0.0):
    c = K.eelmobile(length)
    if abs(rock) > .05: c2 = F.rotate(c, rock)
    else: c2 = c
    a = F.paste(P, c2, x, foot)
    x0 = int(round(x - c.anchor[0])); y0 = int(round(foot - c.anchor[1]))
    band = np.zeros((H, W), np.float32)
    ys, xs = slice(max(0, y0), min(H, y0 + c.h)), slice(max(0, x0), min(W, x0 + c.w))
    band[ys, xs] = c.band[ys.start - y0:ys.stop - y0, xs.start - x0:xs.stop - x0]
    inks['blue'] = np.maximum(inks['blue'], band * .9)
    for k in ('rust', 'verd'): inks[k] *= (1 - a)
    if lit > 0 and glow is not None:
        for (wx0, wy0, wx1, wy1) in c.windows:
            g = np.zeros((H, W), np.float32)
            g[max(0, y0 + wy0):max(0, y0 + wy1), max(0, x0 + wx0):max(0, x0 + wx1)] = lit
            glow[:] = np.maximum(glow, g)
            P[g > 0] = np.maximum(P[g > 0], .8)
    return c, (x0, y0)


def bottle(P, x0, y0, x1, y1, u):
    """the christening bottle swung on its cord from the Eelman to the bus's nose; u 0..1 along the swing"""
    bx = x0 + (x1 - x0) * u; by = y0 + (y1 - y0) * u + 40 * math.sin(math.pi * u)
    ink(P, E.polyline([(x0, y0), (bx, by)], 1.0), .7)
    ang = math.atan2(y1 - y0, x1 - x0); L = 26
    ink(P, E.polyline([(bx - L / 2 * math.cos(ang), by - L / 2 * math.sin(ang)), (bx + L / 2 * math.cos(ang), by + L / 2 * math.sin(ang))], 9))
    ink(P, E.polyline([(bx + L / 2 * math.cos(ang), by + L / 2 * math.sin(ang)), (bx + (L / 2 + 9) * math.cos(ang), by + (L / 2 + 9) * math.sin(ang))], 4))


def shards(P, x, y, u, seed=7):
    r = np.random.default_rng(seed)
    for k in range(26):
        a = r.uniform(-math.pi, .3); v = r.uniform(40, 150)
        px = x + math.cos(a) * v * u; py = y + math.sin(a) * v * u + 160 * u * u
        s = r.uniform(2, 5) * (1 - .5 * u)
        ink(P, E.polyline([(px - s, py), (px + s, py + s * .6)], 1.4), 1 - u * .6)


def bus(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    if cam in ('V', 'E'):
        P = A.close(shot, t, 'day', cam, nv); inks = blank(); glow = np.zeros((H, W), np.float32)
        tag(P, '2007'); return finish(P, inks, glow, 0.0)
    P = sky_page('day').copy(); inks = blank(); glow = np.zeros((H, W), np.float32)
    bt = cue(shot, 'bottle')[0]
    rock = -1.2 * bump(t, bt, .5)
    if cam == 'Ebus':
        c, (x0, y0) = eelmobile(P, inks, 330, 470, 440, t, rock=rock)
        A.eelman(P, shot, t, 760, 120, 420)
    else:
        c, (x0, y0) = eelmobile(P, inks, 545, 478, 470, t, rock=rock)
        A.vulture(P, shot, t, 96, 525, 240)
        ex, ey = 840, 130
        A.eelman(P, shot, t, ex, ey, 270)
        nx, ny = x0 + c.nose[0], y0 + c.nose[1]
        if bt - .7 <= t < bt: bottle(P, ex - 60, ey + 40, nx - 6, ny, ease((t - bt + .7) / .7))
        elif bt <= t < bt + 1.0: shards(P, nx - 6, ny, (t - bt) / 1.0)
    tag(P, '2007')
    return finish(P, inks, glow, 0.0)


# ------------------------------------------------------------------ the stoves
def chorus_lines(shot):
    return [l for l in shot['lines'] if l['who'].startswith('S')]


def stoves_state(shot, t, kind='day'):
    ch = chorus_lines(shot)
    land_t = [l['t0'] - .9 for l in ch]
    n = sum(1 for a in land_t if t >= a)
    land = ease((t - land_t[n - 1]) / .35) if n else 1.0
    pa = cue(shot, 'pump')[0]
    fl = []
    for i in range(12):
        if i >= n or i == S.HAND: fl.append(0.0); continue       # the seventh is not on the line: it stays dark
        lit = ease((t - land_t[i] - .45) / .5)
        fl.append(line_flames(t, pa, lit) if lit > .02 else 0.0)
    return state(kind, t, n=max(n, 0), land=land, flames=fl, pump=pump_depth(t, pa), flow=t >= pa), n


def counter(P, n, extra=''):
    tag(P, f'No. {n:02d}  ·  {n} OF 99' + extra, x=W - 22, y=20, anchor='rt')


def stoves(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    st, n = stoves_state(shot, t)
    if cam in ('V', 'E'):
        P = A.close(shot, t, 'day', cam, nv); counter(P, n); return finish(P, blank(), np.zeros((H, W), np.float32), 0.0)
    if cam in ('face', 'face2'):
        P = sky_page('day').copy(); inks = blank(); glow = np.zeros((H, W), np.float32)
        if cam == 'face':
            stove_close(P, inks, glow, 3, 470, 300, 1300, st['flames'][3], t)
        else:
            stove_close(P, inks, glow, 4, 250, 330, 900, st['flames'][4], t)
            stove_close(P, inks, glow, 2, 560, 360, 1000, st['flames'][2], t)
            A.eelman(P, shot, t, 790, 120, 330)
        counter(P, n); glow = SN.ndimage.gaussian_filter(glow, 2.0)
        return finish(P, inks, glow, 0.0)
    if cam == 'pump':
        P, inks, glow = pump_close(t, cue(shot, 'pump')[0], st['flames'], 'day')
        counter(P, n); return finish(P, inks, glow, 0.0)
    P, inks, glow, _ = SN.paint(st)
    if cam == 'Erow': A.eelman(P, shot, t, 640, 120, 380)
    elif cam == 'Epump': A.eelman(P, shot, t, 300, 92, 300)
    else:
        A.vulture(P, shot, t, 868, 532, 180); A.eelman(P, shot, t, 640, 92, 250)
    counter(P, n)
    return finish(P, inks, glow, 0.0)


def pump_close(t, a, flames, kind):
    """the beam engine nodding over its well, close, the line running out to two stoves that flare with it"""
    P = sky_page(kind).copy(); inks = blank(); glow = np.zeros((H, W), np.float32)
    cfg = dict(x=40, base=500, h=420); eng, beam, s = K.engine_parts(cfg['h'])
    cfg['well'] = (int(cfg['x'] + K.BEAM_TIP[0] * s + 6), 520)
    pts = [cfg['well'], (cfg['well'][0] + 40, 528), (700, 528), (720, 470), (900, 452)]
    m = np.zeros((H, W), np.float32)
    for p, q in zip(pts[:-1], pts[1:]): m = np.maximum(m, E.polyline([p, q], 12))
    ink(P, m, .95); inks['rust'] = np.maximum(inks['rust'], m * .5)
    if t >= a:
        inner = np.zeros((H, W), np.float32)
        for p, q in zip(pts[:-1], pts[1:]): inner = np.maximum(inner, E.polyline([p, q], 5))
        dash = (((XX + YY * .3) - 60 * t) % 22) < 13
        P[(inner > .5) & dash] = .97
    SN.paint_stove(P, inks, None, glow, 1, flames[1], t, dark=True, pos=(800, 470, 250))
    SN.paint_stove(P, inks, None, glow, 0, flames[0], t, dark=True, pos=(640, 520, 300))
    SN.paint_pump(P, inks, None, pump_depth(t, a), t, cfg=cfg, head=110)
    glow = SN.ndimage.gaussian_filter(glow, 2.0)
    return P, inks, glow


# ------------------------------------------------------------------ the driver of car 7
@functools.lru_cache(None)
def road_back():
    """below the hill: Doré's sky low, the hill's flank rising to the left with the row of stoves small on its crest,
    and the road along the foot of the page"""
    P = Wd.sky_tall('dawn', 300).copy(); P = 1 - P * 1.05
    g = Wd.plate_v('ground', W, int(225 * W / 1365) + 1)[:105]
    crest = 150 + .22 * np.maximum(0, XX[0] - 80) + 6 * np.sin(XX[0] / 60)
    below = YY >= crest[None, :]
    rows = np.clip(((YY - crest[None, :]) * 104 / np.maximum(1, H - crest[None, :])).astype(int), 0, 104)
    P = np.where(below, .5 + .5 * g[rows, XX.astype(int)], P)
    ink(P, (np.abs(YY - crest[None, :]) < 1.0).astype(np.float32), .9)
    road = (YY > 452) & (YY < 500)
    P[road] = P[road] * .55 + .4
    ink(P, (np.abs(YY - 452) < .8).astype(np.float32), .8); ink(P, (np.abs(YY - 500) < .8).astype(np.float32), .8)
    return P.astype(np.float32), crest.astype(np.float32)


def car7_lamp(t):
    """car 7's lamp keeps its own time (Part IV): a slow pulse on a 1.37 s period, out of step with everything"""
    return .55 + .45 * (.5 + .5 * math.sin(2 * math.pi * t / 1.37 + 1.1))


def road_scene(shot, t, P, inks, glow, cars=True):
    Pb, crest = road_back(); P[:] = Pb
    for i in range(12):                                   # the stoves, small on the crest, burning
        x = 70 + i * 30; y = 150 + .22 * max(0, x - 80) + 6 * math.sin(x / 60) + 2
        fl = .5 if i != S.HAND else (0.0 if not cue(shot, 'stick') or t < cue(shot, 'stick')[0] else hand_flame(t))
        SN.paint_stove(P, inks, None, glow, i, fl, t, dark=True, pos=(x, y, 34))
    if cars:
        for k in range(9):                                # the Mechanical River, nose to tail, barely moving
            i = (k + 3) % 13
            cx = -60 + k * 118 + 4 * t
            c = KI.car(i, 96)
            F.paste(P, c, cx, 478 + .6 * math.sin(t * 2.1 + i))
            if i == 6:                                    # car 7: its lamp on the roof
                lx, ly = cx + 10, 478 - c.h - 6
                ink(P, E.polyline([(lx, ly + 6), (lx, ly - 4)], 3))
                lm = (np.hypot(XX - lx, (YY - ly + 8) * 1.2) < 6).astype(np.float32)
                inks['fire'] = np.maximum(inks['fire'], lm * car7_lamp(t)); P[lm > .5] = .1
                g = np.exp(-np.hypot(XX - lx, YY - ly + 8) / 18).astype(np.float32) * car7_lamp(t) * .7
                glow[:] = np.maximum(glow, g)
    return P


def sticks(P, x, y, s=1.0):
    for k, (dx, dy) in enumerate(((-14, -3), (-12, 2), (-16, 6), (-10, -6))):
        ink(P, E.polyline([(x + dx * s, y + dy * s), (x + (dx + 30) * s, y + (dy - 8) * s)], 2.6 * s))


def driver(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    inks = blank(); glow = np.zeros((H, W), np.float32)
    stk = cue(shot, 'stick')[0]
    if cam in ('V', 'E'):
        P = A.close(shot, t, 'dawn', cam, nv); return finish(P, inks, glow, .25)
    if cam in ('road', 'Eroad'):
        P = np.ones((H, W), np.float32); road_scene(shot, t, P, inks, glow)
        if cam == 'Eroad': A.eelman(P, shot, t, 700, 110, 380)
        else:
            A.vulture(P, shot, t, 90, 540, 200); A.eelman(P, shot, t, 760, 90, 260)
        return finish(P, inks, glow, .25)
    if cam == 'climb':
        P = np.ones((H, W), np.float32); road_scene(shot, t, P, inks, glow)
        a, b = cue(shot, 'climb'); u = ease((t - a) / max(.1, b - a))
        x7 = -60 + 3 * 118 + 4 * a + 30                    # car 7 (the river's fourth car) where it stood when he got out
        x = x7 + (290 - x7) * u; y = 492 + (215 - 492) * u; h = 110 + (46 - 110) * u
        c = K.driver(int(h), True)
        F.paste(P, c, x, y + 2 * math.sin(t * 9))
        hx = x - c.anchor[0] + c.hands[0]; hy = y - c.anchor[1] + c.hands[1]
        sticks(P, hx, hy, h / 120)
        A.vulture(P, shot, t, 90, 540, 200)
        return finish(P, inks, glow, .25)
    # feed / Efeed / face7: the seventh stove, close
    lit = t >= stk
    fl = 0.0 if not lit else (1.0 if t < stk + 1.0 else hand_flame(t))
    P = sky_page('dusk').copy()
    if cam == 'face7':
        stove_close(P, inks, glow, S.HAND, 470, 300, 1250, fl, t)
    else:
        sx, sy = stove_close(P, inks, glow, S.HAND, 330, 300, 420, fl, t)
        c = K.driver(440, True); fx, fy = 560, 512
        F.paste(P, c, fx, fy)
        hx = fx - c.anchor[0] + c.hands[0]; hy = fy - c.anchor[1] + c.hands[1]
        c6, door = K.stove(S.HAND, 420)
        dx = sx - c6.anchor[0] + door['x0'] + door['w'] / 2; dy = sy - c6.anchor[1] + door['y0'] + door['h'] * .6
        if t < stk - .6: sticks(P, hx, hy, 2.4)
        elif t < stk:
            u = ease((t - stk + .6) / .6); px, py = hx + (dx - hx) * u, hy + (dy - hy) * u - 30 * math.sin(math.pi * u)
            ink(P, E.polyline([(px - 30, py + 6), (px + 30, py - 6)], 7))
        if cam == 'Efeed': A.eelman(P, shot, t, 790, 110, 330)
        else: A.vulture(P, shot, t, 850, 540, 230)
    glow = SN.ndimage.gaussian_filter(glow, 2.5)
    return finish(P, inks, glow, .25)


# ------------------------------------------------------------------ 2010
def all_lit(t, a=-100.0):
    return [line_flames(t, a) if i != S.HAND else hand_flame(t) for i in range(12)]


def y2010(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    inks = blank(); glow = np.zeros((H, W), np.float32)
    if cam in ('V', 'E'):
        P = A.close(shot, t, 'dawn', cam, nv); tag(P, '2010'); return finish(P, inks, glow, .3)
    b0, b1 = cue(shot, 'build')
    build = None if t < b0 else min(1.0, (t - b0) / max(.1, b1 - b0))
    if cam == 'Eprev':
        P = sky_page('dusk').copy()
        SN.paint_line_simple(P, inks, [(0, 470), (960, 470)], flow=True, t=t)
        SN.paint_preventer(P, inks, None, 1.0, 1.0, t, cfg=dict(x=330, base=520, h=400), gauge=.35)
        A.eelman(P, shot, t, 720, 150, 380)
        tag(P, '2010'); return finish(P, inks, glow, .3)
    st = state('dusk', t, flames=all_lit(t), pump=pump_depth(t, 0), flow=True,
               prev=None if build is None else dict(gap=1.0, build=ease(build)), feeder=driver_at_seventh(t))
    P, inks, glow, _ = SN.paint(st)
    if cam == 'news':
        eelmobile(P, inks, 760, 520, 330, t, lit=.8, glow=glow)
    if cam == 'prev':
        A.vulture(P, shot, t, 868, 532, 180); A.eelman(P, shot, t, 640, 92, 250)
    tag(P, '2010')
    return finish(P, inks, glow, .3)


# ------------------------------------------------------------------ aftermath
def after_state(shot, t):
    sc = SN.score(); last = sc['frames'][-1]
    s_ = [k * 5.3 + 2.0 for k in range(8)]
    fl = [0.0] * 12; fl[S.HAND] = 1.0 if any(s <= t < s + .7 for s in s_) else hand_flame(t)
    sk = next((s for s in s_ if s - .6 <= t < s), None)
    seep = 1.0 + .45 * ease(t / max(1.0, shot['d']))
    return state('dusk', t, flames=fl, pump=last['pump'], flow=False, prev=dict(gap=0.0, build=1.0),
                 feeder=driver_at_seventh(t, sk), seep=seep, dark=True)


def aftermath(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    if cam in ('V', 'E'):
        P = A.close(shot, t, 'dawn', cam, nv); return finish(P, blank(), np.zeros((H, W), np.float32), .4)
    if cam == 'face7':
        inks = blank(); glow = np.zeros((H, W), np.float32); P = sky_page('dusk').copy()
        stove_close(P, inks, glow, S.HAND, 470, 300, 1250, after_state(shot, t)['flames'][S.HAND], t)
        glow = SN.ndimage.gaussian_filter(glow, 2.5); return finish(P, inks, glow, .4)
    P, inks, glow, _ = SN.paint(after_state(shot, t))
    if cam == 'seep':
        P, inks, glow = zoom(P, inks, glow, S.SEEP['x'] - 40, S.SEEP['y'] - 60, 1.6)
        A.vulture(P, shot, t, 140, 540, 300)
        return finish(P, inks, glow, .4)
    if cam == 'count':
        ca = cue(shot, 'count')[0]
        for i in range(12):
            if t < ca + i * .55: break
            x, y, h = S.stove_pos(i)
            m = text_mask(str(i + 1), x, y - h - 14, int(34 / S.Z[i] ** .5) + (10 if i == S.HAND else 0))
            if i == S.HAND: inks['fire'] = np.maximum(inks['fire'], m); ink(P, m)
            else: ink(P, m, .55)
    if cam == 'Edark': A.eelman(P, shot, t, 620, 92, 330)
    elif cam in ('dark', 'count'):
        px, py = SN.preventer_top()                  # the Vulture perched on the preventer's crown, a witness
        A.vulture(P, shot, t, px, py, 150, pole_on=False); A.eelman(P, shot, t, 640, 92, 250)
    return finish(P, inks, glow, .4)


# ------------------------------------------------------------------ the Bateman 5000
SCREEN = (680, 250, 400)          # the screen's centre and width on the hill
CLIPS = [('marines_1898', 0.0, 'Parade of Marines, U.S. cruiser Brooklyn · 1898', 2.0),
         ('gundrill_1900', 6.6, 'Naval Training School, Newport, Rhode Island · 1900', 3.0),
         ('market_1903', 13.2, 'Market Street, San Francisco, before a parade · 1903', 4.0)]


def clip_at(tf):
    k = max(j for j, c in enumerate(CLIPS) if tf >= c[1]) if tf >= 0 else 0
    key, a, label, off = CLIPS[k]
    import interlude as IL
    fr = IL.frames(key, 560, 420); i = int((tf - a + off) * 24) % len(fr)
    return fr[i].astype(np.float32) / 255, label


def gantry(P, x, base, top):
    """the Bateman's steel: a lattice tower (own drawing)"""
    for dx in (-30, 30): ink(P, E.polyline([(x + dx, base), (x + dx * .6, top)], 3))
    y = base
    while y > top + 10:
        y2 = y - 28; w1 = 30 - 12 * (base - y) / (base - top); w2 = 30 - 12 * (base - y2) / (base - top)
        ink(P, E.polyline([(x - w1, y), (x + w2, y2)], 1.4)); ink(P, E.polyline([(x + w1, y), (x - w2, y2)], 1.4))
        ink(P, E.polyline([(x - w2, y2), (x + w2, y2)], 1.8)); y = y2


def bateman(shot, t):
    begin(); cam, since, nv = A.cam_at(shot, t)
    inks = blank(); glow = np.zeros((H, W), np.float32)
    fa = cue(shot, 'film')[0]
    if cam == 'V':
        P = A.close(shot, t, 'dawn', cam, nv); tag(P, '2012'); return finish(P, inks, glow, .45)
    if cam == 'screen':
        return screen_page(t - fa, t, shot)
    P = sky_page('dusk').copy()
    gantry(P, 190, 520, 250)
    pc = K.projector(230); F.paste(P, pc, 190, 262)
    lx, ly = 190 - pc.anchor[0] + pc.lens[0], 262 - pc.anchor[1] + pc.lens[1]
    sx, sy, sw = SCREEN; sh_ = int(sw * .75); x0, y0 = int(sx - sw / 2), int(sy - sh_ / 2)
    for dx in (-sw * .38, sw * .38):                  # the screen's steel legs and frame (own drawing)
        ink(P, E.polyline([(sx + dx, sy), (sx + dx * 1.15, 522)], 5))
        ink(P, E.polyline([(sx + dx, sy + sh_ * .3), (sx + dx * .2, 522)], 1.6))
    P[y0:y0 + sh_, x0:x0 + sw] = .93
    ink(P, ((np.abs(XX - x0) < 3) | (np.abs(XX - (x0 + sw)) < 3)) * (YY >= y0 - 3) * (YY <= y0 + sh_ + 3))
    ink(P, ((np.abs(YY - y0) < 3) | (np.abs(YY - (y0 + sh_)) < 3)) * (XX >= x0 - 3) * (XX <= x0 + sw + 3))
    for k in range(1, 6):
        xr = x0 + sw * k / 6; ink(P, E.polyline([(xr, y0 - 3), (xr - 6, y0 - 14), (xr + 6, y0 - 14), (xr, y0 - 3)], 1.2))
    so = None
    if t >= fa:
        g, _ = clip_at(t - fa)
        im = np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((sw - 8, sh_ - 8), Image.LANCZOS), np.float32) / 255
        P[y0 + 4:y0 + sh_ - 4, x0 + 4:x0 + sw - 4] = .1 + .85 * im
    # the beam of light from the lens to the oval
    d = np.hypot(sx - lx, sy - ly); ux, uy = (sx - lx) / d, (sy - ly) / d
    along = (XX - lx) * ux + (YY - ly) * uy; across = np.abs(-(XX - lx) * uy + (YY - ly) * ux)
    beam = ((along > 0) & (along < d) & (across < 4 + along / d * sh_ * .45)).astype(np.float32) * (.35 + .1 * math.sin(t * 37))
    glow[:] = np.maximum(glow, beam * .5)
    A.eelman(P, shot, t, 520, 80, 260)
    tag(P, '2012')
    if t >= fa:                                       # the push into the screen: the page fades to the archive plate
        u = ease((t - fa) / 1.5)
        if u < 1:
            Q, n2, i2, g2 = screen_page(t - fa, t, shot)
            return ('mix', (P, .45, inks, glow), (Q, n2, i2, g2), u)
    return finish(P, inks, glow, .45)


def screen_page(tf, t, shot):
    """the archive film as a plate on the page: toned to the paper and ink, in a ruled frame, labelled with its own
    place and year; no Kingdom heading, no Kingdom year over it"""
    P = np.ones((H, W), np.float32) * .97
    g, label = clip_at(tf)
    pw, ph = 560, 420; x0, y0 = (W - pw) // 2, 34
    flick = 1 + .03 * math.sin(t * 31)
    P[y0:y0 + ph, x0:x0 + pw] = np.clip(.06 + .9 * g * flick, 0, 1)
    for k, w_ in ((4, 1.6), (9, .8)):
        ink(P, ((np.abs(XX - (x0 - k)) < w_) | (np.abs(XX - (x0 + pw + k)) < w_)) * (YY > y0 - k) * (YY < y0 + ph + k), 1)
        ink(P, ((np.abs(YY - (y0 - k)) < w_) | (np.abs(YY - (y0 + ph + k)) < w_)) * (XX > x0 - k) * (XX < x0 + pw + k), 1)
    ink(P, text_mask(label, W / 2, y0 + ph + 34, 20, 'serif_b'))
    begin()
    return P, 0.0, blank(), np.zeros((H, W), np.float32)


# ------------------------------------------------------------------ 55 Furnaces (2013)
FURN = []
_r = np.random.default_rng(55)
for k in range(43):                                  # where furnaces 13..55 stand: rows up the hill, behind the row
    row = k % 4; j = k // 4
    y = 262 + row * 13 + _r.uniform(-2, 2)
    x = 150 + j * 72 + row * 18 + _r.uniform(-6, 6)
    FURN.append((x, y, 26 + row * 5))



def furnaces(shot, t):
    begin(); inks = blank(); glow = np.zeros((H, W), np.float32)
    ca, cb = cue(shot, 'count')
    k = 0 if t < ca else min(43, int(43 * (1 - (1 - min(1, (t - ca) / max(.1, cb - ca))) ** 1.6)) + 1)
    k = min(43, k)
    sc = SN.score(); last = sc['frames'][-1]
    fl = [0.0] * 12; fl[S.HAND] = hand_flame(t)
    st = state('dusk', t, flames=fl, pump=last['pump'], flow=False, prev=dict(gap=0.0, build=1.0), seep=1.45, dark=True,
               feeder=driver_at_seventh(t))
    P, inks, glow, _ = SN.paint(st)
    speak = A.env_at(shot, 'F55', t)
    order = sorted(range(43), key=lambda j: FURN[j][1])
    shown = set(range(k))
    for j in order:
        if j not in shown: continue
        x, y, h = FURN[j]
        i = j % 12 if j % 12 != S.HAND else 5
        if not (0 <= x < W): continue
        SN.paint_stove(P, inks, None, glow, i, (.4 + .6 * speak) if j == 42 and speak > 0 else 0.0, t, dark=True, pos=(x, y, h))
    tag(P, '55 FURNACES  ·  2013')
    tag(P, f'{12 + k} OF 99', x=W - 22, y=20, anchor='rt')
    glow = SN.ndimage.gaussian_filter(glow, 2.0)
    return finish(P, inks, glow, .45)


SHOTS = dict(bus=bus, stoves=stoves, driver=driver, y2010=y2010, aftermath=aftermath, bateman=bateman, furnaces=furnaces)
