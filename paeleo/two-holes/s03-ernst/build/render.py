#!/usr/bin/env python3
"""SCION 03 · Max Ernst — Surreal Collage Grammar. PAE-10, The two holes in the sky.
A collage novel page in the manner of Une semaine de bonté: found nineteenth-century engravings, cut and joined, and the
swarm's own drawing in the same engraved language where nothing could be found. One motif repeats in changed function:
the hole (torn by the Saw: a rescue; cut square by the Superstructure: a broadcast; sewn by the Stitcher: a scar).
Run: python3 build/render.py   (numpy, Pillow, scipy, ffmpeg; no network: the plates are in sources/)."""
import sys, os, json, math, time
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); sys.path.insert(0, HERE)
import common as C
import engrave as E
import fragments as Fg
import stage as S
import sound as SND
import plates as PL
import ledger as LG

sc = C.score(); FR = sc['frames']; W, H = C.W, C.H
FAST = '--fast' in sys.argv          # draft: all frames measured, no film written
rng = np.random.default_rng(1934)

# ---------------------------------------------------------------- the fixed world (built once)
XX, YY = E.XX, E.YY
hill_top = PL.hill_line()                              # y of the hill's crest for each x
HILL = YY >= hill_top[None, :]                         # the hill occludes what falls behind it
SKY_INK = PL.sky()                                     # ruled sky with clouds (own drawing in the engraver's manner)
BEYOND1 = PL.beyond1()                                 # what the torn hole shows
BEYOND2 = PL.beyond2()                                 # what the square hole shows: the Superstructure's works
STATIC_FRONT = PL.static_front(hill_top)               # hill, control tower, Saw frame, Stitcher body, river: (P, alpha, labels)
SOULS = PL.souls()                                     # 13 cut figures (Cut objects)
CARS = PL.cars()                                       # 13 cut vehicles
TH = E.torn_radius(np.linspace(0, 2 * np.pi, 720, endpoint=False))
theta = np.arctan2((YY - S.HOLE1['cy']) / S.HOLE1['ry'], (XX - S.HOLE1['cx']) / S.HOLE1['rx'])
rnorm = np.hypot((XX - S.HOLE1['cx']) / S.HOLE1['rx'], (YY - S.HOLE1['cy']) / S.HOLE1['ry'])
tr_at = TH[((theta % (2 * np.pi)) / (2 * np.pi) * 720).astype(int) % 720]
fib_noise = E.smooth_noise((H, W), 3, np.random.default_rng(5), 2)


def hole1_masks(o):
    """the torn hole at openness o: (hole, white torn rim); the same paper tears the same way, only further"""
    if o <= 0: z = np.zeros((H, W), bool); return z, z
    r = rnorm / (o * tr_at)
    hole = r < 1.0
    rim_w = (5.0 + 3.0 * fib_noise) / (S.HOLE1['rx'] * o)
    rim = (r >= 1.0) & (r < 1.0 + np.clip(rim_w, .01, None)) & ~hole
    return hole, rim


def sq_rect():
    h = S.HOLE2; return h['cx'] - h['half'], h['cy'] - h['half'], h['cx'] + h['half'], h['cy'] + h['half']


def frame(f):
    fr = FR[f]; t = fr['t']
    P = np.ones((H, W), np.float32)                  # the paper: 1 = white
    lab = np.zeros((H, W), np.uint8)

    # 1 · the sky, and its holes
    P -= SKY_INK
    o1 = fr['hole1_open']
    hole, rim = hole1_masks(o1)
    if hole.any():
        shade = np.clip((rnorm / (max(o1, 1e-3) * tr_at)), 0, 1) ** 6          # the paper's thickness shades the beyond near the edge
        flare = math.exp(-((t - sc['together_t']) / .45) ** 2)                 # the beyond answers the one moment of unison
        b1 = BEYOND1 * (1 - .35 * shade); b1 = b1 + (1 - b1) * .55 * flare
        P[hole] = b1[hole]
        P[rim] = 1.0 - .15 * np.clip(fib_noise[rim], 0, 1)                        # the torn edge shows the paper's white core
        lab[hole] = C.HOLE1
    x0, y0, x1, y1 = sq_rect(); o2 = fr['hole2_open']; side = x1 - x0
    st = fr['stitches']
    t_cut = C.ev(sc, 'hole2_opens')
    if sc['together_t'] + .6 <= t < t_cut:
        PL.prick(P, t, (int(x0), int(y0), int(x1), int(y1)), sc['together_t'] + .6, t_cut - .2)
    if t >= t_cut - 0.02 and (o2 > 0 or st < 5):
        PL.knife_line(P, t - t_cut, (x0, y0, x1, y1))
    if o2 > 0:
        rev = int(round(side * o2))                                               # revealed rows from the top; the flap hangs below, foreshortened
        P[y0:y0 + rev, x0:x1] = BEYOND2[y0:y0 + rev, x0:x1]
        lab[y0:y0 + rev, x0:x1] = C.HOLE2
        PL.flap(P, (x0, y0 + rev, x1, y1), SKY_INK[y0:y1, x0:x1])
    if st > 0 or (o2 == 0 and t > 24.4):
        PL.scar(P, (x0, y0, x1, y1), st, t)                                       # the sewn hole: a scar with its stitches

    # 2 · the line, the voice on it, the threads to the twelve, the hook
    lab_line = PL.line_hook(P, fr, t, HILL)
    # 3 · the hill and the fixed works on it
    sP, sA, sL = STATIC_FRONT
    P[:] = P * (1 - sA) + sP * sA
    for k, m in lab_line.items():                                                  # the line and hook hidden by the hill are not labelled
        lab[m & ~HILL] = k
    for k in (C.SAW, C.TOWER, C.STITCHER): lab[sL == k] = k
    # 4 · the Saw's blade (it strikes the sky) and the Stitcher's reach (heron neck, needle beak)
    PL.saw_blade(P, lab, fr, t)
    PL.stitcher_neck(P, lab, fr, t)
    if o2 > 0:                                                                     # the hole is what is measured; the beak at its edge is not
        rev = int(round(side * o2)); lab[y0:y0 + rev, x0:x1][lab[y0:y0 + rev, x0:x1] == C.STITCHER] = C.HOLE2
    # 5 · the souls
    for i in range(13):
        p = S.soul_xy(fr, i)
        if p is None: continue
        s = fr['souls'][i]
        c = SOULS[i]
        tilt = -9.0 * s['sway'] * s['out']
        if s['state'] in ('RISING', 'DESCENDING'): tilt += 4 * math.sin(t * 7 + i)
        cr = Fg.rotate(c, tilt, (c.w / 2, c.h * .5))
        a = Fg.paste(P, cr, p[0], p[1])
        car_mask = np.zeros((H, W), bool)
        lab[a > .5] = C.SOUL + i
    # 6 · the river and the thirteen cars (in front: a soul leaves its car through the roof)
    PL.river(P, t)
    for i in range(13):
        cx = S.car_x(fr, i)
        if cx < -60 or cx > W + 60: continue
        bob = .6 * math.sin(t * 2.1 + i * 1.7)
        a = Fg.paste(P, CARS[i], cx, S.ROAD_Y + bob)
        lab[a > .5] = C.CAR + i
        if fr['souls'][i]['state'] in ('IN_CAR', 'HOME'):                              # a passenger in the window: the soul at home
            y_ = S.ROAD_Y + bob
            sl = (slice(int(y_ - 16), int(y_ - 3)), slice(int(cx - 8), int(cx + 9)))
            hd = np.hypot(XX[sl] - cx, YY[sl] - (y_ - 9.5)) < 2.3
            sh = (np.hypot((XX[sl] - cx) / 4.2, (YY[sl] - (y_ - 4.6)) / 2.6) < 1) & (YY[sl] < y_ - 4.4)
            P[sl][hd | sh] = .08
    return P, lab


def to_rgb(P, f):
    """one paper, one ink: every fragment is printed on the same sheet (the seam is a cut, never a change of paper)"""
    paper = np.array([244, 238, 222], np.float32); ink = np.array([16, 14, 14], np.float32)
    g = PL.GRAIN
    v = np.clip(P + g, 0, 1) ** 1.15
    v = np.where(PL.PLATE_EDGE > 1, 1.0, np.minimum(v, PL.PLATE_EDGE))
    rgb = ink + (paper - ink) * v[..., None]
    return np.clip(rgb * PL.VIGNETTE[..., None], 0, 255).astype(np.uint8)


def main():
    t0 = time.time(); meter = C.Meter(sc)
    frames = range(720)
    film = None if FAST else C.Film(os.path.join(OUT, 'film.mp4'))
    souls_x = np.full((720, 13), np.nan)
    for f in frames:
        P, lab = frame(f)
        meter.frame(f, lab[::2, ::2])
        for i in range(13):
            m = lab == C.SOUL + i
            if m.any(): souls_x[f, i] = np.nonzero(m)[1].mean() / W
        if film: film.put(to_rgb(P, f))
        else:
            if f % 24 == 0: Image.fromarray(to_rgb(P, f)).save(os.path.join('/tmp', f'ernst_{f:03d}.jpg'))
        if f % 48 == 0: print(f'frame {f}  {time.time() - t0:.0f}s', flush=True)
    pans = dict(saw=S.SAW['x'] / W, hole1=S.HOLE1['cx'] / W, hole2=S.HOLE2['cx'] / W, hook=S.LINE_X / W, stitcher=S.STITCHER['x'] / W)
    audio = SND.build(sc, souls_x, pans)
    wav = os.path.join(OUT, 'build', 'sound.wav'); C.write_wav(wav, audio)
    if film:
        film.close(wav); os.remove(wav)
        snd = C.sound_report(sc, os.path.join(OUT, 'film.mp4'))
        rep = meter.report(snd)
        json.dump(rep, open(os.path.join(OUT, 'invariants.json'), 'w'), indent=1)
        C.stills(os.path.join(OUT, 'film.mp4'), os.path.join(OUT, 'stills'))
    else:
        snd = C.sound_report(sc, wav); rep = meter.report(snd)
    json.dump(LG.ledger(), open(os.path.join(OUT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    summary(rep)


def summary(rep):
    print('all_ok', rep['all_ok'])
    for k in ('I1', 'I2', 'I3', 'I4', 'I5'):
        if k in rep: print(k, rep[k]['ok'])
    print('I1 fails', [(e['what'], e['dt']) for e in rep['I1']['events'] if not e['ok']])
    print('I2', {k: round(v, 3) for k, v in rep['I2'].items() if isinstance(v, float)})
    print('I3', {k: v for k, v in rep['I3'].items()})
    print('I4', {k: (round(v, 3) if isinstance(v, float) else v) for k, v in rep['I4'].items()})
    if 'I5' in rep: print('I5 gap', rep['I5']['no_thirteenth_stroke'], 'min ratio', min(h['ratio_to_local_median'] for h in rep['I5']['onsets']))


if __name__ == '__main__':
    main()
