"""Kingdom I · Ernst. Every shot outside the held scene, as a function of (shot, t), read from timing/kingdom.json.

Each shot is cut by its cameras: a line's `cam` cuts in 0.2 s before the line; `cam0` opens the shot. Every camera is a
page of the collage novel: found engravings (Doré's night sky and plain, Albinus's men in boiler plate, Appletons' forge,
crane and derrick, Yarrell's vulture), the swarm's own drawing in the engraver's language, under the night wash that
light removes (lib/night.py). Light is the motif and changes function as the film goes:
  sky     the cars' lamps run along the road only: nobody on the road looks up at the hill, and the hill is dark
  adam    the first headlights thrown up the bank find Adam; the engraved head-lamp (Appletons) rules its rays on him
  men     the beam sweeps the six, left to right, as in the held scene
  after   the beam crosses the gap where the giant stands; then the hill fills with cranes, derricks and giants
  fall    the star, which has watched from the corner of every night page, comes down
The character who crosses from one engraving into another: Adam, carried out of the forge plate (pasted into the night
sky as a framed vignette) across its ruled edge and set on the hill (shot 'adam', camera 'cross')."""
import math, functools, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import night as NT
import iron as I
import frag as F
import scene1 as S1

W, H = NT.W, NT.H
XX, YY = NT.XX, NT.YY
SC = S1.score(); ST = SC['stage']
XS = [x * W for x in ST['xs']]; HS = [h * H for h in ST['heights']]; GY = NT.GROUND_Y
G = ST['xs'][SC['taken']] * W                                  # the empty place
GIANT_H = HS[SC['taken']] * SC['new_scale']
STAR = (104.0, 62.0)
ease = S1.ease


def cam_at(sh, t):
    cams = [(0.0, sh.get('cam0'))] + [(l['t0'] - .2, l['cam']) for l in sh['lines'] if l.get('cam')]
    cams += [(c['at'], c['cam']) for c in sh['cues'] if c['k'] == 'cut']
    cams.sort(key=lambda c: c[0]); cur = cams[0]
    for c in cams:
        if c[0] <= t: cur = c
    return cur[1], t - cur[0]


def cue(sh, k): return next((c for c in sh['cues'] if c['k'] == k), None)


def sweeps(sh): return [c['at'] for c in sh['cues'] if c['k'] == 'sweep']


def beam_x(t, s, d=.9):
    u = (t - s) / d
    return None if not 0 <= u < 1 else (u * 1.1 - .05) * W


# ------------------------------------------------------------------ pieces
def traffic(pg, t, view, seed=0, n=4, speed=140.0):
    """the river of cars at night: lamps along the road, left to right"""
    rng = np.random.default_rng(seed); offs = rng.uniform(0, W + 320, n); sp = speed * rng.uniform(.75, 1.25, n)
    for k in range(n):
        x = (offs[k] + sp[k] * t) % (W + 320) - 160
        X, _ = view.p(x, 0)
        if -200 < X < W + 200: NT.car(pg, x, view=view, y=NT.ROAD_Y + 8 + 6 * (k % 2), k=.9)


def sweep(pg, t, sw, view, strength=.95):
    """a car's headlights thrown up the bank as it passes (the score's sweep: 0.9 s, left to right)"""
    for s in sw:
        bx = beam_x(t, s)
        if bx is None: continue
        Lb = NT.beam_field(bx, view)
        pg.L = np.maximum(pg.L, Lb * strength)
        NT.car(pg, bx, view=view, y=NT.ROAD_Y + 8)
        return Lb
    return None


def star(pg, view, t, k=1.0, r=44.0, at=STAR):
    pg.L = np.maximum(pg.L, NT.star_rays(at[0], at[1], r, view, k=k, twinkle=math.sin(t * 2.1)))


def fig(pg, i, view, alpha=1.0, height=None, at=None, wash=.72):
    hh = int(round((height or HS[i]) * view.z))
    c = I.iron_man(i, hh)
    x, y = at or (XS[i], GY)
    X, Y = view.p(x, y)
    a = I.paste(pg.P, pg.R, c, X, Y, alpha=alpha)
    pg.N = pg.N * (1 - a) + wash * a
    return a


def giant(pg, view, x=G, scale=1.0, wash=.8, rise=1.0):
    c = I.giant(int(round(GIANT_H * scale * view.z)))
    if rise < .999: c = c.scaled(1.0, max(.01, rise))
    X, Y = view.p(x, GY)
    a = I.paste(pg.P, pg.R, c, X, Y)
    pg.N = pg.N * (1 - a) + wash * a
    return a


def sparks(pg, x, y, t, seed, n=16, k=1.6, length=40, up=True):
    rng = np.random.default_rng(seed)
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
    for _ in range(n):
        ang = rng.uniform(math.pi * 1.1, math.pi * 1.9) if up else rng.uniform(0, 2 * math.pi)
        L = rng.uniform(.3, 1) * length; o = rng.uniform(0, 1)
        x0, y0 = x + math.cos(ang) * L * o, y + math.sin(ang) * L * o
        d.line([(x0, y0), (x0 + math.cos(ang) * L * .35, y0 + math.sin(ang) * L * .35 + 4)], fill=255, width=1)
    pg.L = np.maximum(pg.L, np.asarray(im, np.float32) / 255 * k)


def glare(x, y, r, k=1.0):
    return (k * np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (2 * r * r))).astype(np.float32)


# ------------------------------------------------------------------ the forge plate (Appletons 1880, the smith's forge)
@functools.lru_cache(None)
def _forge_full():
    a = np.asarray(F.plate('forge'), np.float32) / 255
    return F.levels(a, 2, 98)


HEARTH = (1150.0, 610.0); ANVIL = (1440.0, 640.0)              # in the plate's pixels


def forge_page(box, wash=.5):
    """the forge plate seen through a box (x0, y0, x1, y1) in plate pixels, 16:9; returns (Page, map plate->screen)"""
    a = _forge_full(); x0, y0, x1, y1 = box
    im = Image.fromarray(a).transform((W, H), Image.EXTENT, (x0, y0, x1, y1), Image.BILINEAR)
    pg = NT.Page(bg=False); pg.P = np.asarray(im, np.float32).copy(); pg.R[:] = .12; pg.N[:] = wash
    sx = W / (x1 - x0); sy = H / (y1 - y0)
    return pg, (lambda x, y: ((x - x0) * sx, (y - y0) * sy)), sx


def forge_fire(pg, mp, sx, t, seed=0, k=1.0):
    hx, hy = mp(*HEARTH)
    fl = .8 + .12 * math.sin(t * 7.3) + .08 * math.sin(t * 17.1 + 1)
    pg.L = np.maximum(pg.L, glare(hx, hy, 150 * sx, 1.05 * fl * k) + glare(hx, hy - 20 * sx, 60 * sx, .7 * k))
    pg.R = np.maximum(pg.R, glare(hx, hy, 260 * sx, .35))
    sparks(pg, hx, hy - 30 * sx, t, seed=int(t * 24) + seed, n=10, length=140 * sx, k=1.4 * k)


# ------------------------------------------------------------------ the shots
def shot_sky(sh, t):
    cam, tc = cam_at(sh, t)
    if cam == 'star':
        v = NT.View(300 - 5 * tc, 160, 1.8)
        pg = NT.Page(v); star(pg, v, t, k=1.15, r=62)
        return pg
    if cam == 'road':
        v = NT.View(480, 452, 2.2)
        pg = NT.Page(v); traffic(pg, sh['t0'] + t, v, seed=3, n=7, speed=210)
        return pg
    v = NT.View(480, 300, 1.0 + .004 * tc)
    pg = NT.Page(v); star(pg, v, t); traffic(pg, sh['t0'] + t, v, seed=1, n=5)
    return pg


def shot_forge(sh, t):
    cam, tc = cam_at(sh, t)
    r = cue(sh, 'rivets'); a = cue(sh, 'arc')['at']
    hits = list(np.arange(r['at'], r['to'], .62))
    if cam == 'forge':
        u = t / 6.0
        pg, mp, sx = forge_page((40 + 90 * u, 230 + 40 * u, 1790 - 30 * u, 1214 + 23 * u), wash=.5)
        forge_fire(pg, mp, sx, t)
        X, Y = mp(1150, 1160)                             # the man being made, standing at the hearth, not yet lit by anything but the fire
        al = I.paste(pg.P, pg.R, I.iron_man(0, int(round(560 * sx))), X, Y); pg.N = pg.N * (1 - al) + .6 * al
        for h in hits:                                    # the hammer on the anvil: a spray at each blow
            if h <= t < h + .25:
                ax, ay = mp(*ANVIL); sparks(pg, ax, ay - 40 * sx, t, seed=int(h * 100), n=18, length=120 * sx, k=1.8 * (1 - (t - h) / .25))
        return pg
    if cam == 'bench':
        pg, mp, sx = forge_page((560, 160, 1790, 852), wash=.58)
        forge_fire(pg, mp, sx, t, k=.8)
        hh = 430; ax, ay = 330, 510
        c = I.iron_man(0, hh); al = I.paste(pg.P, pg.R, c, ax, ay); pg.N = pg.N * (1 - al) + .55 * al
        pg.L = np.maximum(pg.L, glare(ax + 60, ay - hh * .6, 160, .35) * (al > .5))
        rng = np.random.default_rng(7)
        pts = [(ax + rng.uniform(-.07, .07) * hh, ay - hh * rng.uniform(.62, .78)) for _ in hits]
        for h, (px, py) in zip(hits, pts):
            if h <= t < h + .22:
                u = (t - h) / .22
                pg.L = np.maximum(pg.L, glare(px, py, 5 + 14 * u, 1.8 * (1 - u)))
                sparks(pg, px, py, t, seed=int(h * 100), n=12, length=60, k=1.7 * (1 - u), up=False)
        if a <= t < a + 1.4:                              # the arc: the builder's hand only as light
            fl = .7 + .3 * abs(math.sin(t * 61)) * (1 if int(t * 30) % 3 else .4)
            px, py = ax - .09 * hh, ay - hh * .8
            pg.L = np.maximum(pg.L, glare(px, py, 7, 2.6 * fl) + glare(px, py, 90, .9 * fl))
            sparks(pg, px, py, t, seed=int(t * 24), n=20, length=70, k=1.8, up=False)
        return pg
    # 'adam': named, so wholly in frame
    pg, mp, sx = forge_page((300, 120, 1790, 958), wash=.62)
    forge_fire(pg, mp, sx, t, k=.6)
    hh = 470; c = I.iron_man(0, hh); al = I.paste(pg.P, pg.R, c, 470, 510); pg.N = pg.N * (1 - al) + .5 * al
    pg.L = np.maximum(pg.L, glare(560, 300, 220, .55) * (al > .5))
    return pg


@functools.lru_cache(None)
def _forge_vignette(w, h):
    a = _forge_full(); x0, y0, x1, y1 = 300, 150, 1790, 1240
    im = Image.fromarray(a[y0:y1, x0:x1]).resize((w, h), Image.LANCZOS)
    return np.asarray(im, np.float32)


def shot_adam(sh, t):
    cam, tc = cam_at(sh, t)
    sw = sweeps(sh)
    if cam == 'cross':
        # Adam crosses from the forge plate (pasted into the night as a framed vignette) onto the hill
        v = NT.IDENT; pg = NT.Page(v); star(pg, v, t, k=.9); traffic(pg, sh['t0'] + t, v, seed=4)
        fx0, fy0, fx1, fy1 = 560, 50, 900, 330
        fade = 1 - ease((t - 1.9) / .7)
        if fade > 0:
            vg = _forge_vignette(fx1 - fx0, fy1 - fy0)
            sl = (slice(fy0, fy1), slice(fx0, fx1))
            pg.P[sl] = pg.P[sl] * (1 - fade) + vg * fade; pg.R[sl] = pg.R[sl] * (1 - fade) + .12 * fade
            pg.N[sl] = pg.N[sl] * (1 - fade) + .35 * fade
            hx, hy = fx0 + (1150 - 300) * (fx1 - fx0) / 1490, fy0 + (610 - 150) * (fy1 - fy0) / 1090
            pg.L = np.maximum(pg.L, glare(hx, hy, 50, .9 * fade))
            rim = np.zeros((H, W), bool)
            for g in (0, 5):
                rim[fy0 - g - 2:fy0 - g, fx0 - g - 2:fx1 + g + 2] = True; rim[fy1 + g:fy1 + g + 2, fx0 - g - 2:fx1 + g + 2] = True
                rim[fy0 - g - 2:fy1 + g + 2, fx0 - g - 2:fx0 - g] = True; rim[fy0 - g - 2:fy1 + g + 2, fx1 + g:fx1 + g + 2] = True
            pg.P[rim] = pg.P[rim] * (1 - fade); pg.N[rim] = pg.N[rim] * (1 - fade * .8)
        u = ease((t - .35) / 1.9)
        x = 760 + (XS[0] - 760) * u; y = 300 + (GY - 300) * u - 70 * math.sin(math.pi * u)
        hh = 210 + (HS[0] - 210) * u
        fig(pg, 0, v, height=hh, at=(x, y), wash=.35 + .37 * u)
        return pg
    if cam == 'adamlit':
        v = NT.View(XS[0] + 60, GY - HS[0] * .45, 2.5)
        pg = NT.Page(v)
        lt = (tc - .3) / 2.6                              # a car's lamps go slowly past below him
        bx = XS[0] - 120 + 260 * lt
        Lb = NT.beam_field(bx, v, half=.07 * W)
        pg.L = np.maximum(pg.L, Lb * .95)
        fig(pg, 0, v)
        lamp = I.headlamp(200)                              # the engraved head-lamp, close, at the foot of the frame: its lens is the beam's source
        LX, _ = v.p(bx, NT.ROAD_Y); LX = float(np.clip(LX, 150, 900)); LY = H - 90
        a = I.paste(pg.P, pg.R, lamp, LX, LY)
        pg.N = pg.N * (1 - a) + .25 * a
        pg.L = np.maximum(pg.L, glare(LX, LY, 26, 2.0) + glare(LX, LY, 70, .6))
        return pg
    v = NT.View(360, 330, 1.5)                            # hill1: Adam alone on the hill above the road
    pg = NT.Page(v); star(pg, v, t, k=.8); traffic(pg, sh['t0'] + t, v, seed=5, n=3)
    sweep(pg, t, sw, v); fig(pg, 0, v)
    return pg


def shot_men(sh, t):
    cam, tc = cam_at(sh, t)
    mc = cue(sh, 'men'); ts = np.linspace(mc['at'], mc['to'] - .3, 5); sw = sweeps(sh)
    if cam == 'carry':
        v = NT.View(XS[3], GY - HS[3] * .5, 2.7)
        pg = NT.Page(v); fig(pg, 2, v); fig(pg, 4, v); fig(pg, 3, v)
        hu = cue(sh, 'hush')['at']
        if t > hu - 1.2:                                   # a shade rises behind him: anything the size of a man can be carried
            u = ease((t - hu + 1.2) / 1.6)
            for j, side in enumerate((-1, 1)):
                c = I.shadow_man(j, int(round(100 * v.z)))
                X, Y = v.p(XS[3] + side * 30, NT.ROAD_Y + (GY + 16 - NT.ROAD_Y) * u)
                a = I.paste(pg.P, pg.R, c, X, Y, alpha=u)
                pg.N = pg.N * (1 - a) + .75 * a
        return pg
    v = NT.View(480, 318, 1.12)
    pg = NT.Page(v); star(pg, v, t, k=.85); traffic(pg, sh['t0'] + t, v, seed=6, n=3)
    sweep(pg, t, sw, v)
    fig(pg, 0, v)
    for k, tk in enumerate(ts):                           # one by one: each is set down, cut steel, with a spark
        i = k + 1
        if t < tk - .3: continue
        u = ease((t - tk + .3) / .3)
        fig(pg, i, v, alpha=1.0, at=(XS[i], GY - 60 * (1 - u)))
        if tk <= t < tk + .3:
            X, Y = v.p(XS[i], GY)
            sparks(pg, X, Y - 2, t, seed=i, n=14, length=40, k=1.6 * (1 - (t - tk) / .3))
    return pg


TOWERS = [  # (kind, x, scale, from, to as fractions of the grow cue)
    ('derrick', 820.0, 1.0, 0.00, .45), ('giant', 868.0, 1.05, .15, .55), ('crane', 330.0, 1.0, .25, .70),
    ('giant', 112.0, 1.2, .40, .80), ('giant', 700.0, .9, .55, .95), ('derrick', 245.0, .8, .65, 1.0)]
# every tower is wholly inside the printed rule (what is named is wholly in frame: 'Every tower on that hill')


@functools.lru_cache(None)
def steel_lines(key, height):
    """a line engraving (crane, derrick) cut as flat steel: the lines thickened into a lattice, printed in rust"""
    box = {'crane': (300, 0, 2080, 1110), 'derrick': (0, 0, 1850, 2680)}[key]
    c = F.cut(key, box, height=height, mode='rect', lo=1, hi=99, sharpen=False)
    ink = np.clip((c.ink - .25) / .5, 0, 1)
    al = np.clip(ndimage.grey_dilation(ink, size=(2, 2)) * 1.4, 0, 1)
    ys, xs = np.nonzero(al > .1); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    al = al[y0:y1, x0:x1]
    return I.ICut(np.ones_like(al) * .9, al, np.ones_like(al) * .8, ((x1 - x0) / 2, y1 - y0))


def towers(pg, v, frac):
    for kind, x, s, a, b in TOWERS:
        u = ease((frac - a) / (b - a))
        if u <= 0: continue
        if kind == 'giant': giant(pg, v, x, s, rise=u)
        else:
            c = steel_lines(kind, int(round((300 if kind == 'derrick' else 230) * s * v.z)))
            c = c.scaled(1.0, max(.02, u))
            X, Y = v.p(x, GY + 6)
            al = I.paste(pg.P, pg.R, c, X, Y); pg.N = pg.N * (1 - al) + .7 * al


def shot_after(sh, t):
    cam, tc = cam_at(sh, t)
    sw = sweeps(sh); g = cue(sh, 'grow'); frac = (t - g['at']) / (g['to'] - g['at'])
    if cam == 'giant':
        v = NT.View(G, GY - GIANT_H * .5, 1.85)
        pg = NT.Page(v); star(pg, v, t, k=.8)
        lt = (tc - .2) / 4.0; bx = G - 160 + 330 * lt
        pg.L = np.maximum(pg.L, NT.beam_field(bx, v) * .9)
        if frac > 0: towers(pg, v, frac)
        for i in (2, 4): fig(pg, i, v)
        giant(pg, v)
        return pg
    v = NT.IDENT if cam == 'gap' else NT.View(480, 300, .98 + .0 * tc)
    pg = NT.Page(v); star(pg, v, t); traffic(pg, sh['t0'] + t, v, seed=8, n=4)
    sweep(pg, t, sw, v)
    if frac > 0: towers(pg, v, frac)
    for i in range(6):
        if i != SC['taken']: fig(pg, i, v)
    giant(pg, v)
    return pg


@functools.lru_cache(None)
def vulture_cut(height):
    a = np.asarray(F.plate('vulture'), np.float32) / 255
    m = ndimage.uniform_filter(a, 25) < .38                       # the scissors: the dark bird off its pale desert
    m = ndimage.binary_fill_holes(ndimage.binary_closing(m, iterations=4))
    lab, n = ndimage.label(m); m = lab == 1 + int(np.argmax(ndimage.sum(m, lab, range(1, n + 1))))
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    ink = 1 - F.levels(a[y0:y1, x0:x1], 2, 98); al = ndimage.gaussian_filter(m[y0:y1, x0:x1].astype(np.float32), 2)
    s = height / (y1 - y0); w = max(1, int(round((x1 - x0) * s)))
    rs = lambda q: np.asarray(Image.fromarray(q.astype(np.float32)).resize((w, height), Image.LANCZOS), np.float32)
    c = I.ICut(rs(ink), rs(al), None, (w / 2, height / 2))
    return c.rotated(-28)


def shot_fall(sh, t):
    """the star watches the hill grow; then it comes down: a streak of ruled fire, and in the fireball, glimpsed, the
    grey-green bird it will be. It strikes beyond the crest."""
    fa = cue(sh, 'fall'); v = NT.View(480, 300, 1.0)
    pg = NT.Page(v); traffic(pg, sh['t0'] + t, v, seed=9, n=4)
    towers(pg, v, 1.0)
    for i in range(6):
        if i != SC['taken']: fig(pg, i, v)
    giant(pg, v)
    pg.tint = None
    if t < fa['at']:
        k = 1.0 + .35 * ease((t - (fa['at'] - 1.2)) / 1.2)       # it brightens as it decides
        star(pg, v, t, k=k, r=44 + 10 * (k - 1))
        return pg
    u = min(1.0, (t - fa['at']) / (fa['to'] - fa['at'])); ue = u ** 1.7
    p0 = np.array(STAR); p1 = np.array([742.0, 360.0])
    p = p0 + (p1 - p0) * ue
    if u < 1:
        im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
        tail = p0 + (p1 - p0) * max(0.0, ue - .35)
        for q in range(-3, 4):
            off = np.array([-(p1 - p0)[1], (p1 - p0)[0]]); off = off / np.linalg.norm(off) * q * 2.2
            d.line([tuple(tail + off), tuple(p + off * .3)], fill=int(255 * (1 - abs(q) / 4)), width=1)
        pg.L = np.maximum(pg.L, np.asarray(im, np.float32) / 255 * 1.6)
        r = 18 + 50 * ue
        pg.L = np.maximum(pg.L, glare(p[0], p[1], r, 1.7) + NT.star_rays(p[0], p[1], r * 1.6, v, n=16, k=.9))
        if u > .35:                                     # the bird in the fire: Yarrell's vulture, cast grey-green
            vc = vulture_cut(int(r * 2.1))
            a = I.paste(pg.P, pg.R, vc, p[0], p[1], alpha=min(1.0, (u - .35) / .25) * .95)
            pg.L = pg.L * (1 - .55 * a); pg.N = pg.N * (1 - a); pg.tint = a
    else:                                               # the strike beyond the crest, and the sky without its star
        w = t - fa['to']
        pg.L = np.maximum(pg.L, glare(p1[0], p1[1] + 20, 60 + 160 * w, 2.2 * math.exp(-w / .6)))
        pg.R = np.maximum(pg.R, glare(p1[0], p1[1], 200, .5 * math.exp(-w / 1.5)))
    return pg


SHOTS = {'sky': shot_sky, 'forge': shot_forge, 'adam': shot_adam, 'men': shot_men, 'after': shot_after, 'fall': shot_fall}

GREEN = np.array([112, 128, 104], np.float32)            # mossy grey-green (SERIES.md: the Meteorite Vulture)


def to_rgb(pg):
    rgb = pg.rgb()
    tint = getattr(pg, 'tint', None)
    if tint is not None:
        v = np.clip(pg.P, 0, 1)[..., None]
        col = NT.INK * (1 - v) + GREEN * v
        a = tint[..., None]
        rgb = np.clip(rgb * (1 - a) + col * a, 0, 255).astype(np.uint8)
    return rgb
