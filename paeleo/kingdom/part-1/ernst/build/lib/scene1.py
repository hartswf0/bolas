"""Kingdom I · Ernst. The held scene: part-1/EKPHRASIS.txt and score/kingdom-i-score.json, frame for frame.

frame(k) -> (Page, lab) for score frame k (0..719). Every position comes from the score's own frame state, restaged only
where the score leaves room (the shadows, the tilt of the carried figure, the stepped rise of the new figure, the
telephone vignette). The label mask is written from what is drawn, with the values documented at the top of
part-1/tools/meter.py: 2 truck, 3 the shadows, 4 the beam where it falls on the hill and the figures, 6 the new figure,
10+i figure i, 20+i the lit part of figure i (while the beam is on it).

The stepped rise: the new figure is raised about its feet (a cut-out tilting up toward the viewer, so it lengthens in
place), a little before the first blow, then one notch at each of the four bolts: the blows drive it up. It is fully
upright at 28.5 s, as the score has it, standing in the empty place on the ground the taken figure stood on."""
import os, sys, json, math, functools, numpy as np
from PIL import Image, ImageDraw
import night as NT
import iron as I

HERE = os.path.dirname(os.path.abspath(__file__))
SCORE = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'score', 'kingdom-i-score.json'))
W, H = NT.W, NT.H
TRUCK, THIEVES, BEAM, NEW, FIG, LIT = 2, 3, 4, 6, 10, 20


@functools.lru_cache(None)
def score(): return json.load(open(SCORE))


def ease(u): u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def rise_frac(t):
    """the new figure's height fraction: 0 before 25.5; .25 by 26.0; a notch at each of the four bolts (the blows
    drive it up, with a small kick); then the last of the way to upright by 28.5"""
    sc = score(); r0, r1 = 25.5, 28.5; B = sc['bolts']
    if t < r0: return 0.0
    levels = [.25, .45, .64, .82, .93]
    f = levels[0] * ease((t - r0) / .45)
    for k, b in enumerate(B):
        if t >= b:
            u = (t - b) / .16
            f = levels[k] + (levels[k + 1] - levels[k]) * ease(u) + (.025 * math.sin(min(u, 2.0) * math.pi) if u < 2 else 0)
    tl = B[-1] + .25
    if t >= tl: f = levels[-1] + (1 - levels[-1]) * ease((t - tl) / (r1 - tl))
    return float(min(1.0, max(0.0, f)))


def carried_tilt(t, sc=None):
    sc = sc or score()
    if t < 8.9: return 0.0
    return -72 * ease((t - 8.9) / 2.4)


def vignette_alpha(t):
    return float(np.clip((t - 15.4) / .4, 0, 1) * np.clip((28.6 - t) / .8, 0, 1))


VIG = (812, 102, 118, 82)     # the telephone vignette: centre x, y, radii


def draw_vignette(pg, t, view=NT.IDENT):
    """a vignette pasted into the night sky: the box telephone with its call bell, somewhere else, lit; it rings, a
    hand lifts the receiver, a voice, the hand withdraws. A seam shown on purpose (Ernst's pasted vignette)"""
    a = vignette_alpha(t)
    if a <= 0: return
    sc = score(); cx, cy, rx, ry = VIG
    X, Y = view.p(cx, cy); s = view.z
    e = np.hypot((NT.XX - X) / (rx * s), (NT.YY - Y) / (ry * s))
    inside = np.clip((1 - e) * 40, 0, 1) * a
    pg.P = pg.P * (1 - inside) + inside * 1.0; pg.R = pg.R * (1 - inside); pg.N = pg.N * (1 - inside) + inside * .34
    ring = any(r0 <= t < r1 for r0, r1 in sc['rings'])
    jit = (1.0 if int(t * 40) % 2 else -1.0) if ring else 0.0
    box = I.telephone_box(int(150 * s))
    P2, R2 = pg.P.copy(), pg.R.copy()
    I.paste(P2, R2, box, X + jit, Y + 46 * s)
    ans, hang = 21.0, sc['events'] and next(e['t'] for e in sc['events'] if e['what'] == 'hung_up')
    if ans <= t < hang + .5:
        u = ease((t - ans) / .35) * (1 - ease((t - hang) / .45))
        hand = I.telephone_hand(int(96 * s))
        I.paste(P2, R2, hand, X - 64 * s + (1 - u) * 120 * s, Y + 40 * s - u * 6 * s, alpha=min(1, u * 3))
    if ring:                                           # the bell's sound, as an engraver draws it: short arcs
        im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
        bx, by = X + 2 * s, Y - 22 * s
        for k in range(3):
            r = (12 + 7 * k + 3 * ((t * 20) % 1)) * s
            d.arc([bx - r, by - r, bx + r, by + r], 200, 250, fill=255, width=max(1, int(1.5 * s)))
            d.arc([bx - r, by - r, bx + r, by + r], 290, 340, fill=255, width=max(1, int(1.5 * s)))
        m = np.asarray(im, np.float32) / 255; P2 = np.minimum(P2, 1 - m * .9)
    pg.P = pg.P * (1 - inside) + P2 * inside; pg.R = pg.R * (1 - inside) + R2 * inside
    rim = (np.abs(e - 1) < .012 / max(.5, s) * 1.6) | (np.abs(e - 1.045) < .006 / max(.5, s) * 1.6)
    pg.P[rim] = np.minimum(pg.P[rim], 1 - .9 * a)
    pg.L = np.maximum(pg.L, inside * .25)


def frame(k, view=NT.IDENT, star=True):
    """score frame k -> (Page, lab)"""
    sc = score(); fr = sc['frames'][k]; t = fr['t']; st = sc['stage']
    pg = NT.Page(view)
    lab = pg.lab
    # the star that watches (the narrator, before it fell)
    if star: pg.L = np.maximum(pg.L, NT.star_rays(104, 62, 44, view, k=1.0, twinkle=math.sin(t * 2.1)))
    # the beam: a car's headlights thrown up the bank as it passes, left to right
    Lb = None
    if fr['beam'] is not None:
        bx = fr['beam'] * W
        Lb = NT.beam_field(bx, view)
        pg.L = np.maximum(pg.L, Lb * .95)
    draw_vignette(pg, t, view)
    # the six iron men
    figm = np.zeros((H, W), bool)
    for i, fg in enumerate(fr['figures']):
        if not fg['visible']: continue
        c = I.iron_man(i, int(round(fg['h'] * H * view.z)))
        if i == sc['taken']: c = c.rotated(carried_tilt(t))
        X, Y = view.p(fg['x'] * W, fg['y'] * H)
        a = I.paste(pg.P, pg.R, c, X, Y, label=FIG + i, lab=lab)
        pg.N = pg.N * (1 - a) + .72 * a
        m = a > .5; figm |= m
        if Lb is not None:
            litm = m & (Lb > .35)
            lab[litm] = LIT + i
    # the new figure: raised in the empty place, bolted down
    f = rise_frac(t)
    if f > 0:
        gx = st['xs'][sc['taken']] * W; hh = int(round(st['heights'][sc['taken']] * sc['new_scale'] * H * view.z))
        c = I.giant(hh)
        if f < .999: c = c.scaled(1.0, max(.01, f))
        X, Y = view.p(gx, st['ground_y'] * H)
        a = I.paste(pg.P, pg.R, c, X, Y, label=NEW, lab=lab)
        pg.N = pg.N * (1 - a) + .82 * a
        figm |= a > .5
        if Lb is not None: pg.L = np.maximum(pg.L, Lb * (a > .5))
        for b in sc['bolts']:                          # each blow: sparks and a flash at the feet
            if b - .02 <= t < b + .3:
                u = (t - b) / .3; rng = np.random.default_rng(int(b * 100))
                pg.L = np.maximum(pg.L, NT.spot(gx, st['ground_y'] * H - 4, 10 + 30 * u, view, k=1.6 * (1 - u)))
                im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
                for _ in range(14):
                    ang = rng.uniform(math.pi * 1.05, math.pi * 1.95); L_ = rng.uniform(10, 34) * (.4 + u)
                    x0, y0 = view.p(gx + rng.uniform(-14, 14), st['ground_y'] * H - 3)
                    d.line([(x0, y0), (x0 + math.cos(ang) * L_ * view.z, y0 + math.sin(ang) * L_ * view.z)], fill=255, width=1)
                sp = np.asarray(im, np.float32) / 255 * (1 - u)
                pg.L = np.maximum(pg.L, sp * 1.8)
    # the shadows: two men, black, who climb the bank and carry the fourth man down
    if 8.0 <= t < 12.0:
        f3 = fr['figures'][sc['taken']]
        if f3['visible']: fx, fy = f3['x'] * W, f3['y'] * H
        else: fx, fy = (st['truck']['x'] - .04) * W, st['road_y'] * H - 10
        climb = ease((t - 8.0) / .5)
        for j, side in enumerate((-1, 1)):
            sx = fx + side * 30; ground = min(NT.ROAD_Y, max(st['ground_y'] * H, fy + 16 if t > 8.5 else st['ground_y'] * H))
            sy = NT.ROAD_Y + (ground - NT.ROAD_Y) * climb
            if t > 11.6: sy += (t - 11.6) * 40
            bob = 2 * math.sin(t * 9 + j * 2)
            c = I.shadow_man(j, int(100 * view.z))
            X, Y = view.p(sx, sy + bob)
            a = I.paste(pg.P, pg.R, c, X, Y, label=THIEVES, lab=lab, alpha=float(np.clip((12.0 - t) / .2, 0, 1)))
            pg.N = pg.N * (1 - a) + .75 * a
    # the truck
    if fr['truck'] is not None:
        c = I.truck(int(st['truck']['w'] * W * view.z))
        X, Y = view.p(fr['truck'] * W, st['road_y'] * H + 6)
        a = I.paste(pg.P, pg.R, c, X, Y, label=TRUCK, lab=lab)
        pg.N = pg.N * (1 - a) + .8 * a
        lx, ly = view.p(fr['truck'] * W + st['truck']['w'] * W / 2, st['road_y'] * H - 14)
        g = np.exp(-((NT.XX - lx) ** 2 + (NT.YY - ly) ** 2) / (2 * (5 * view.z) ** 2)) * 2
        streak = np.exp(-((NT.YY - ly) ** 2) / (2 * 3.0 ** 2)) * np.clip(1 - (NT.XX - lx) / (160 * view.z), 0, 1) * (NT.XX > lx) * .7
        pg.L = np.maximum(pg.L, g + streak)
        if abs(t - 12.0) < .15:                        # the slam: the wagon shudders in its lamp
            pg.L = np.maximum(pg.L, NT.spot(fr['truck'] * W - 60, st['road_y'] * H - 20, 18, view, k=.5))
    # the car whose lamps make the beam
    if fr['beam'] is not None:
        NT.car(pg, fr['beam'] * W, view=view, y=NT.ROAD_Y + 14 if fr['truck'] is not None else NT.ROAD_Y + 8)
    # the beam's label: where it falls on the hill and the figures, not on the sky or the road
    if Lb is not None:
        Xs, Ys = view.inv(NT.XX, NT.YY)
        hill = (Ys >= NT.crest(np.clip(Xs, 0, W - 1)) - 1) & (Ys < NT.ROAD_TOP)
        bm = (Lb > .35) & (hill | figm) & (lab == 0)
        lab[bm] = BEAM
    # Adam rings once: the next headlights find the new figure, and the first man answers in iron (drawn as rings of line)
    ring_t = adam_ring_t()
    if ring_t <= t < ring_t + .5:
        u = (t - ring_t) / .5
        a0 = st['xs'][0] * W; top = (st['ground_y'] - st['heights'][0] * .55) * H
        im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
        X, Y = view.p(a0, top)
        for q in range(3):
            r = (40 + 18 * q + 30 * u) * view.z
            d.arc([X - r, Y - r * 1.6, X + r, Y + r * 1.6], 300, 60, fill=255, width=1)
            d.arc([X - r, Y - r * 1.6, X + r, Y + r * 1.6], 120, 240, fill=255, width=1)
        m = np.asarray(im, np.float32) / 255 * (1 - u)
        pg.L = np.maximum(pg.L, m * 1.2)
    return pg, lab


def adam_ring_t():
    """when the last sweep reaches the new figure (the score's sweep 20 at the figure's x)"""
    sc = score(); s = sc['sweeps'][-1]; x = sc['stage']['xs'][sc['taken']]
    return round(s + (x + .05) / 1.1 * sc['sweep_d'], 3)
