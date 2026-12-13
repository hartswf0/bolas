#!/usr/bin/env python3
"""SCION 069 · A Movie: Borrowed Continuity, Exposed Construction — PAE-10, The two holes in the sky.

The montage editor. Builds film.mp4 (960x540, 24 fps, 720 frames) from the trimmed public-domain clips in sources/ (see trim.py,
fetch.py) and the synthesised track (sound.py), hands every frame's label mask to the shared Meter, and writes invariants.json,
edl.json, counterpoint.json and stills/. Deterministic: no randomness without a fixed seed, no network.

    python3 build/render.py            the finished cut            -> film.mp4
    python3 build/render.py --alt      the alternate interruption  -> alt/film_alt.mp4 (9.04-9.38 s is plain grey leader)
"""
import json, math, os, sys, zlib
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, '..', 'tools')); sys.path.insert(0, HERE)
import common as C
import stage as S
import look as L
import sound as SND

W, H, FPS = C.W, C.H, C.FPS
ALT = '--alt' in sys.argv
SEG = json.load(open(os.path.join(HERE, 'segments.json')))

# ---------------- the cut: which frames are measured master, which are cards and inserts ----------------
TITLE = range(7, 42)            # 0.29-1.71 s   the opening card (two parts)
INSERT = range(217, 226)        # 9.04-9.38 s   the smith as filmed (the empty slot of the thirteenth stroke)
REGISTER = range(688, 720)      # 28.67-30.0 s  the register of sources, over the smith at rest

# ---------------- clips ----------------
class Clip:
    def __init__(self, key):
        import subprocess
        r = SEG[key]; self.key = key; self.w, self.h = r['width'], r['height']; self.src_in = r['source_in']
        p = os.path.join(ROOT, r['file'])
        fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()
        a, b = fps.split('/'); self.fps = float(a) / float(b)
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True, check=True).stdout
        self.v = np.frombuffer(raw, np.uint8).reshape(-1, self.h, self.w)
        self.dur = len(self.v) / self.fps
    def idx(self, local, mode='clamp'):
        if mode == 'wrap': local = local % self.dur
        elif mode == 'pingpong':
            p = local % (2 * self.dur); local = p if p < self.dur else 2 * self.dur - p
        return int(min(len(self.v) - 1, max(0, math.floor(local * self.fps + 1e-6))))
    def crop(self, local, box, size, mode='clamp'):
        """grey 0..1 of source box (x0, y0, x1, y1 in clip pixels) resized to size (w, h); returns (img, source_seconds)"""
        k = self.idx(local, mode); x0, y0, x1, y1 = [int(round(v)) for v in box]
        x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(self.w, x1), min(self.h, y1)
        im = Image.fromarray(self.v[k, y0:y1, x0:x1]).resize((max(1, size[0]), max(1, size[1])), Image.BILINEAR)
        return np.asarray(im).astype(np.float32) / 255.0, self.src_in + k / self.fps

def flick(key, f, amt=0.05):
    """each film flickers on its own: a seeded per-film, per-frame exposure wobble"""
    h = (zlib.crc32(key.encode()) % 1000) * 7.13 + f * 1.618
    return 1.0 + amt * (math.sin(h * 3.1) * 0.6 + math.sin(h * 1.7 + 2) * 0.4)

# ---------------- the smith (the Sky Saw): twelve blows spliced onto the strokes ----------------
IMPACTS = {'A': 2.82, 'B': 3.82, 'C': 4.92, 'D': 5.99, 'E': 7.02}     # local seconds of big_ring_sledge.mp4 where the sledge lands
STROKE_BLOWS = ['A', 'B', 'C', 'E'] * 3                               # D is kept back for the insert at 9.2 s
PRE, POST = 0.35, 0.25
def saw_local(t, sc):
    for k, s in enumerate(sc['strokes']):
        if s - PRE <= t < s + POST: return IMPACTS[STROKE_BLOWS[k]] + (t - s), k, (t - (s - PRE)) < 1.0 / FPS
    if t < sc['strokes'][0] - PRE: return 0.15 + 0.5 * t, None, False          # at rest before the first stroke (slowed)
    return IMPACTS[STROKE_BLOWS[11]] + POST, None, False                        # frozen after the twelfth: the Saw is done

# crop boxes in clip pixels
SAW_BOX = (35, 20, 205, 440)
TOWER_BOX = (150, 40, 390, 350)
STITCH_X = (525, 625)
H2_BOX = (180, 40, 400, 260)
AISLE_BOX = (0, 70, 320, 177)
SKY_BOX = (0, 18, 400, 158)
CAR_BOX = (50, 40, 270, 235)
SOUL_SRC = (117, 205)
SOUL_CX = [300, 360, 330, 400, 280, 380, 345, 310, 420, 290, 370, 335]
SOUL_OFF = [1.45 * i for i in range(12)]
LOCK_OFF, LOCK_CX = 6.3, 345
HOOK_KEYS = [(4.0, 140, 60), (5.0, 194, 150), (6.0, 250, 170), (7.0, 290, 180)]
WALK_KEYS = [(0.0, 378), (0.3, 380), (1.5, 320), (2.5, 336), (3.5, 373), (4.1, 390)]

def interp(keys, t):
    xs = [k[0] for k in keys]
    return [float(np.interp(t, xs, [k[j] for k in keys])) for j in range(1, len(keys[0]))]

# ---------------- static drawing: the hill (drawn: no footage of any hill is used) ----------------
def hill_layer():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    xs = np.linspace(0, 1, 200)
    top = lambda x: S.HILL_TOP + 0.06 * (x - 0.5) ** 2 * 4 - 0.025 * np.sin(3.1 * x + .4)
    poly = [(x * W, top(x) * H) for x in xs] + [(W, S.HILL_BASE * H), (0, S.HILL_BASE * H)]
    d.polygon(poly, fill=(22, 9, 8, 255))
    for k in range(5):
        pts = [(x * W, (top(x) + 0.026 * k + 0.004 * np.sin(9 * x + k)) * H) for x in xs]
        d.line(pts, fill=(196, 44, 34, 255 - 35 * k), width=1)
    return np.asarray(im).astype(np.float32)

def sprocket_row(canvas, y, phase, col=(200, 196, 186)):
    for x in range(int(-phase) % 16 - 16, W, 16):
        if x + 7 > 0: canvas[y:y + 4, max(0, x):max(0, x + 7)] = col

EDGE = 'MARKET ST. SAN FRANCISCO 1906  MILES BROS.  NOT NORTH DRUID HILLS ROAD  NOT ATLANTA  '
SLATE_COL = (236, 230, 214)

def card(f, sc):
    """the opening card, in two parts; black, white type, one red line"""
    c = np.zeros((H, W, 3), np.float32) + 6
    t = f / FPS
    if f < 21:
        items = [(W // 2, 230, 'THE TWO HOLES IN THE SKY', L.SANSB, 46, (240, 236, 226), 'mm'),
                 (W // 2, 300, 'a movie made of films that have nothing to do with each other', L.SANS, 19, (200, 196, 186), 'mm')]
    else:
        items = [(W // 2, 176, 'Pittsburgh 1904  ·  San Francisco 1906  ·  New York 1921', L.SANS, 24, (236, 230, 214), 'mm'),
                 (W // 2, 232, 'none of it was filmed on Druid Hill or in Atlanta', L.SANS, 22, (236, 230, 214), 'mm'),
                 (W // 2, 296, 'what is red is drawn here  ·  every sound is made here', L.SANS, 20, tuple(L.RED + 30), 'mm')]
    L.over(c, L.text_layer((W, H), items))
    return c

REG_LINES = [
    ('WELDING THE BIG RING', 'E. Pittsburgh 1904', 'the Sky Saw'),
    ('GIRLS TAKING TIME CHECKS', 'E. Pittsburgh 1904', 'the twelve'),
    ('STEAM HAMMER', 'E. Pittsburgh 1904', 'the Control Tower'),
    ('COIL WINDING MACHINES', 'E. Pittsburgh 1904', 'the Sky Stitcher'),
    ('CASTING A GUIDE BOX', 'E. Pittsburgh 1904', 'the square hole'),
    ('PANORAMA OF MACHINE CO. AISLE', 'E. Pittsburgh 1904', 'the first hole'),
    ('ASSEMBLING A GENERATOR', 'E. Pittsburgh 1904', 'the hook'),
    ('A TRIP DOWN MARKET STREET', 'San Francisco 1906', 'the river, the thirteenth'),
    ('MANHATTA', 'New York 1921', 'the sky'),
]
def register(f, clips):
    """the register: the smith at rest, as filmed (big_ring_sledge, before his first swing), beside where each fragment came from"""
    c = np.zeros((H, W, 3), np.float32) + 6
    t = f / FPS; local = 0.05 + (t - REGISTER[0] / FPS) * 0.9
    img, ss = clips['big_ring_sledge'].crop(local, (0, 0, 640, 480), (400, 300))
    L.paste(c, L.tone(img, 'pgh') * flick('reg', f), 30, 120); L.border(c, 30, 120, 430, 420)
    items = [(30, 96, 'AS FILMED', L.MONO, 13, SLATE_COL, 'ls'),
             (30, 442, 'Westinghouse Works films: G. W. Bitzer, American Mutoscope & Biograph, 1904', L.MONO, 10, (180, 176, 166), 'ls'),
             (470, 70, 'WHAT YOU SAW, AND WHERE IT WAS FILMED', L.MONO, 13, SLATE_COL, 'ls')]
    y = 104
    for a, b, cc in REG_LINES:
        items += [(470, y, a, L.MONO, 12, (236, 230, 214), 'ls'), (470, y + 15, f'{b}  ->  {cc}', L.MONO, 11, (176, 172, 160), 'ls')]
        y += 34
    items += [(470, y + 6, 'hill, line, needle, stitches: drawn here', L.MONO, 11, tuple(L.RED + 30), 'ls'),
              (470, y + 22, 'sound: synthesised here; the films are silent', L.MONO, 11, tuple(L.RED + 30), 'ls'),
              (470, y + 44, 'Not Druid Hill. Not Atlanta. Not Ashton\'s work.', L.MONO, 12, (236, 230, 214), 'ls')]
    L.over(c, L.text_layer((W, H), items))
    return c, ss

def insert(f, clips, sc):
    """9.04-9.38 s: the smith as filmed, at his own speed; his next blow lands at 9.2 s and nothing is heard"""
    c = np.zeros((H, W, 3), np.float32) + 6
    t = f / FPS
    if ALT:
        c[:] = 118 + 6 * math.sin(f * 2.3)       # plain grey leader
        return c, None
    local = IMPACTS['D'] + (t - sc['missing_stroke'])
    img, ss = clips['big_ring_sledge'].crop(local, (0, 0, 640, 480), (720, 540))
    L.paste(c, L.tone(img, 'pgh') * flick('ins', f), 120, 0); L.border(c, 120, 0, 840, 540)
    L.over(c, L.text_layer((W, H), [(132, 22, 'WELDING THE BIG RING  ·  E. PITTSBURGH 1904  ·  AS FILMED', L.MONO, 13, SLATE_COL, 'ls')]))
    return c, ss

def master(f, fr, sc, clips, hill, used):
    t = f / FPS; g = S.geometry(fr)
    c = np.zeros((H, W, 3), np.float32) + 5
    def P(b): return S.px(b)
    # the sky: Manhatta's sunset clouds
    sky_h = int(0.655 * H)
    img, ss = clips['manhatta_clouds'].crop(t * 0.8, SKY_BOX, (W, sky_h), 'pingpong'); used['sky'] = ('manhatta_clouds', ss, 'pingpong x0.8')
    L.paste(c, L.tone(img, 'ny', lo=0.04, hi=0.9, gamma=1.1) * flick('sky', f, .03), 0, 0)
    L.slate(c, 6, 6, 'SKY: MANHATTA · NEW YORK 1921 · STRAND/SHEELER', 9)
    # the first hole: an opening into the travelling aisle
    if g['hole1']:
        cx, cy, rx, ry = g['hole1']; R = (S.HOLE1['rx'], S.HOLE1['ry'])
        bx0, by0 = int((S.HOLE1['cx'] - R[0]) * W), int((S.HOLE1['cy'] - R[1]) * H); bw, bh = int(2 * R[0] * W), int(2 * R[1] * H)
        img, ss = clips['aisle'].crop(t, AISLE_BOX, (bw, bh), 'pingpong'); used['hole1'] = ('aisle', ss, 'pingpong')
        yy, xx = np.mgrid[0:bh, 0:bw]; xn = (bx0 + xx + .5) / W; yn = (by0 + yy + .5) / H
        m = (((xn - cx) / rx) ** 2 + ((yn - cy) / ry) ** 2 <= 1).astype(np.float32)
        L.paste(c, L.tone(img, 'pgh') * flick('aisle', f), bx0, by0, m)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(im).ellipse([(cx - rx) * W - 1, (cy - ry) * H - 1, (cx + rx) * W + 1, (cy + ry) * H + 1], outline=tuple(int(v) for v in L.RED) + (255,), width=2)
        L.over(c, np.asarray(im).astype(np.float32))
        if fr['hole1_open'] > .6: L.slate(c, int((S.HOLE1['cx'] + .05) * W), int((S.HOLE1['cy'] + R[1]) * H) + 3, 'MACHINE CO. AISLE · PGH 1904', 8)
    # the second hole: square, onto the ladle; sewn from the top down
    if g['hole2'] or fr['stitches'] > 0:
        full = (S.HOLE2['cx'] - S.HOLE2['hx'], S.HOLE2['cy'] - S.HOLE2['hy'], S.HOLE2['cx'] + S.HOLE2['hx'], S.HOLE2['cy'] + S.HOLE2['hy'])
        if g['hole2']:
            x0, y0, x1, y1 = P(g['hole2']); X0, Y0, X1, Y1 = P(full)
            img, ss = clips['guide_box'].crop(t - 13.5, H2_BOX, (X1 - X0, Y1 - Y0), 'wrap'); used['hole2'] = ('guide_box', ss, 'loop')
            img = img[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] if fr['stitches'] > 0 else np.asarray(Image.fromarray((img * 255).astype(np.uint8)).resize((x1 - x0, y1 - y0))).astype(np.float32) / 255
            L.paste(c, L.tone(img, 'pgh', hi=1.0) * flick('gb', f), x0, y0)
            L.border(c, x0 - 1, y0 - 1, x1 + 1, y1 + 1, tuple(L.RED), 2)
            if fr['hole2_open'] > .7 and fr['stitches'] == 0: L.slate(c, X1 + 4, Y0, 'GUIDE BOX · PGH 1904', 8)
        if fr['stitches'] > 0:      # the seams: red zigzags, one per stitch, across the sewn part
            X0, Y0, X1, Y1 = P(full); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for k in range(fr['stitches']):
                yy = Y0 + (k + 0.5) * (Y1 - Y0) / 5; pts = [(X0 - 4 + j * (X1 - X0 + 8) / 10, yy + (5 if j % 2 else -5)) for j in range(11)]
                d.line(pts, fill=tuple(int(v) for v in L.RED) + (255,), width=2)
            L.over(c, np.asarray(im).astype(np.float32))
    # the hill (drawn) and the three towers (footage strips)
    L.over(c, hill)
    sl, k, splice = saw_local(t, sc)
    x0, y0, x1, y1 = P((S.SAW['x'] - S.SAW['w'] / 2, S.SAW['top'], S.SAW['x'] + S.SAW['w'] / 2, S.SAW['base']))
    img, ss = clips['big_ring_sledge'].crop(sl, SAW_BOX, (x1 - x0, y1 - y0)); used['saw' if k is None else f'saw_stroke_{k + 1:02d}'] = ('big_ring_sledge', ss, 'spliced blow' if k is not None else ('slowed x0.5, at rest' if t < 2 else 'freeze frame'))
    L.paste(c, L.tone(img, 'pgh', gamma=0.8) * flick('saw', f) * (1.45 if splice else 1.0), x0, y0); L.border(c, x0, y0, x1, y1)
    L.vtext(c, x1 + 2, y0, 'WELDING THE BIG RING · PGH 1904', 9)
    if splice: c[y0:y1, x0:x0 + 3] = L.RED; c[y0:y1, x1 - 3:x1] = L.RED       # the splice, marked
    x0, y0, x1, y1 = P((S.TOWER['x'] - S.TOWER['w'] / 2, S.TOWER['top'], S.TOWER['x'] + S.TOWER['w'] / 2, S.TOWER['base']))
    img, ss = clips['steam_hammer'].crop(t, TOWER_BOX, (x1 - x0, y1 - y0), 'wrap'); used['tower'] = ('steam_hammer', ss, 'loop')
    L.paste(c, L.tone(img, 'pgh') * flick('sh', f), x0, y0); L.border(c, x0, y0, x1, y1)
    L.vtext(c, x1 + 2, y0, 'STEAM HAMMER 1904', 9)
    x0, y0, x1, y1 = P((S.STITCHER['x'] - S.STITCHER['w'] / 2, g['stitcher_top'], S.STITCHER['x'] + S.STITCHER['w'] / 2, S.STITCHER['base']))
    scale = (STITCH_X[1] - STITCH_X[0]) / (x1 - x0)
    img, ss = clips['coil_winding'].crop(t, (STITCH_X[0], 480 - (y1 - y0) * scale, STITCH_X[1], 480), (x1 - x0, y1 - y0), 'wrap'); used['stitcher'] = ('coil_winding', ss, 'loop; crop grows upward with the reach')
    L.paste(c, L.tone(img, 'pgh') * flick('cw', f), x0, y0); L.border(c, x0, y0, x1, y1)
    L.vtext(c, x0 - 14, y0, 'COIL WINDING · PGH 1904', 9)
    if g['stitcher_reach'] > 0.01:
        (ax, ay), (bx, by) = S.needle_path(g)
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.line([(ax * W, ay * H), (bx * W, by * H)], fill=tuple(int(v) for v in L.RED) + (255,), width=4)
        d.ellipse([bx * W - 4, by * H - 4, bx * W + 4, by * H + 4], outline=(240, 220, 210, 255), width=1)
        L.over(c, np.asarray(im).astype(np.float32))
    # the line and the hook
    if g['line']:
        x, ya, yb = g['line']; xi = int(round(x * W))
        if g['fall'] > 0:      # slack: the line kinks as it drops
            im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            n = 30; pts = [(x * W + 10 * g['fall'] * math.sin(j / n * math.pi * 3), (ya + (yb - ya) * j / n) * H) for j in range(n + 1)]
            d.line(pts, fill=tuple(int(v) for v in L.RED) + (255,), width=2); L.over(c, np.asarray(im).astype(np.float32))
        else: c[int(ya * H):int(yb * H), xi - 1:xi + 1] = L.RED
    if g['hook']:
        x0, y0, x1, y1 = P(g['hook'])
        hl = 4.0 + min(1.0, max(0.0, (t - 17.5) / 2.5)) * 3.0       # the shackle's own descent, frozen once the hook stops
        hx, hy = interp(HOOK_KEYS, hl)
        img, ss = clips['generator_hook'].crop(hl, (hx - 62, hy - 140, hx + 62, hy + 70), (x1 - x0, y1 - y0)); used['hook'] = ('generator_hook', ss, 'x1.2 speed, tracked crop' if t < 20 else 'freeze frame')
        L.paste(c, L.tone(img, 'pgh') * flick('hook', f), x0, y0); L.border(c, x0, y0, x1, y1)
        if 17.9 < t < 24.4: L.slate(c, x1 + 3, y0, 'ASSEMBLING A GENERATOR · PGH 1904', 8)
    # the souls
    for i, b in enumerate(g['souls']):
        if not b: continue
        x0, y0, x1, y1 = P(b)
        if i < 12:
            together = 10.92 <= t <= 11.08
            locked = (15.0 + i / 12.0) <= t < (25.4 + 0.15 * i)
            if together or locked: off, cx = (LOCK_OFF if locked else SOUL_OFF[0]), (LOCK_CX if locked else SOUL_CX[0])
            else: off, cx = SOUL_OFF[i], SOUL_CX[i]
            img, ss = clips['time_checks'].crop(t + off, (cx - SOUL_SRC[0] / 2, 262 - SOUL_SRC[1] / 2, cx + SOUL_SRC[0] / 2, 262 + SOUL_SRC[1] / 2), (x1 - x0, y1 - y0), 'wrap')
            used[f'soul_{i + 1:02d}'] = ('time_checks', ss, 'common frame (in step)' if locked else ('common frame (together)' if together else 'own offset, loop'))
            L.paste(c, L.tone(img, 'pgh', hi=1.0) * flick('tc', f), x0, y0); L.border(c, x0, y0, x1, y1)
        else:
            wl = 0.2 + ((t - 18.0) * 0.5) % 3.6
            wx, = interp(WALK_KEYS, wl)
            img, ss = clips['market_walker'].crop(wl, (wx - 58, 260, wx + 58, 464), (x1 - x0, y1 - y0)); used['soul_13'] = ('market_walker', ss, 'slowed x0.5, looped, tracked crop')
            L.paste(c, L.tone(img, 'sf', hi=1.0) * flick('mw', f), x0, y0); L.border(c, x0, y0, x1, y1, (150, 200, 255))
    if fr['souls'][0]['visible'] and 9.6 < t < 14.5: L.slate(c, int(0.23 * W) - 14, int(0.56 * H) + 8, 'GIRLS TAKING TIME CHECKS · PGH 1904', 8)
    if g['souls'][12] and 19.5 < t < 26: L.slate(c, int((S.THIRTEENTH[0] + .02) * W), int((S.THIRTEENTH[1] + .02) * H), 'MARKET ST · SF 1906', 8)
    # the river: a film strip of thirteen frames of Market Street
    ytop, ybot = int((S.ROAD_Y - S.CAR_H / 2 - 0.02) * H), int((S.ROAD_Y + S.CAR_H / 2 + 0.02) * H)
    c[ytop:ybot] = 12
    phase = fr['cars'][0] * W
    sprocket_row(c, ytop + 2, phase); sprocket_row(c, ybot - 6, phase)
    car_t = t if t < 28.0 else 28.0 + (t - 28.0) * 3.0
    for i, b in enumerate(g['cars']):
        x0, y0, x1, y1 = P(b)
        img, ss = clips['market_cars'].crop(i * 1.83 + car_t, CAR_BOX, (x1 - x0, y1 - y0), 'wrap'); used[f'car_{i + 1:02d}'] = ('market_cars', ss, 'loop' if t < 28 else 'x3 speed')
        L.paste(c, L.tone(img, 'sf') * flick('mc' + str(i), f, .03), x0, y0)
    fnt = L.font(L.MONO, 9); s = EDGE * 6; off = int(phase) % int(fnt.getlength(EDGE))
    L.over(c, L.text_layer((W, H), [(-off, ybot + 3, s, L.MONO, 9, (214, 190, 120), 'lt')]))
    return c

def main():
    sc = C.score(); meter = C.Meter(sc)
    keys = list(SEG); clips = {k: Clip(k) for k in keys}
    hill = hill_layer()
    out = os.path.join(ROOT, 'alt' if ALT else '', 'film_alt.mp4' if ALT else 'film.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    film = C.Film(out)
    edl_frames = []
    for fr in sc['frames']:
        f = fr['f']; used = {}
        if f in TITLE:
            img = card(f, sc); meter.frame(f, None, skip=True); kind = 'card'
        elif f in INSERT:
            img, ss = insert(f, clips, sc); meter.frame(f, None, skip=True); kind = 'insert'
            if ss is not None: used['insert'] = ('big_ring_sledge', ss, 'as filmed, native speed, full frame')
        elif f in REGISTER:
            img, ss = register(f, clips); meter.frame(f, None, skip=True); kind = 'register'; used['register'] = ('big_ring_sledge', ss, 'as filmed, x0.9, full frame')
        else:
            img = master(f, fr, sc, clips, hill, used); meter.frame(f, S.labels(S.geometry(fr), 2)); kind = 'master'
        film.put(np.clip(img, 0, 255).astype(np.uint8))
        edl_frames.append(dict(f=f, kind=kind, layers={r: [c_, round(ss_, 3), m_] for r, (c_, ss_, m_) in used.items()}))
    mix, events = SND.build(sc)
    wav = out + '.wav'; C.write_wav(wav, mix); film.close(wav); os.remove(wav)
    rep = meter.report(C.sound_report(sc, out))
    tag = '_alt' if ALT else ''
    json.dump(rep, open(os.path.join(os.path.dirname(out), f'invariants{tag}.json'), 'w'), indent=1, default=float)
    json.dump(edl_frames, open(os.path.join(HERE, f'frames{tag}.json'), 'w'))
    if not ALT:
        json.dump(dict(note='every sound is synthesised in build/sound.py; nobody in this run can hear: judged by onsets, levels, spectra',
                       events=events, spectra={w: SND.spectrum_bands(mix, *w2) for w, w2 in (('strokes 2-9', (2, 9)), ('empty slot 9.08-9.32', (9.08, 9.32)), ('voice 15-22', (15, 22)), ('stitches 22-24.4', (22, 24.4)), ('end 28-30', (28, 30)))}),
                  open(os.path.join(ROOT, 'counterpoint.json'), 'w'), indent=1)
        C.stills(out, os.path.join(ROOT, 'stills'))
        import records; records.main()
    print('all_ok', rep['all_ok'], {k: rep[k]['ok'] for k in ('I1', 'I2', 'I3', 'I4', 'I5')})
    print([(e['what'], e['dt']) for e in rep['I1']['events'] if not e['ok']])

if __name__ == '__main__':
    main()
