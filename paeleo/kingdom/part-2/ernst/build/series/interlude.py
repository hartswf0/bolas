"""Series kit · the archival interlude. Each part of the Kingdom ends with public-domain film carrying time forward to
the next part. The footage is printed as a plate on the page: toned into the film's one paper and one ink, set in a
ruled frame, and labelled large with its own place and year under the frame. Nothing in it passes as Druid Hill:
no Kingdom heading or Kingdom year is ever printed over archive footage (pilot round 1, repair 6).

At `switch_at` the plate has drawn in to a small square hung in a ruled sky (the other hole, the one that broadcasts),
and the film cuts into the square: a switchboard (own drawing, the same wall of jacks the square shows in the held
scene), its jacks lighting row by row under the next part's voice. Only there does the margin run the Kingdom's years
(the story's time, not the film's): the bridge to the next part is the apparatus, not the footage.

  Interlude(clips, years, label_story, shrink=(a, b), switch_at=b)
  .frame(t, d) -> RGB uint8 960x540       t in interlude seconds, d its length
Footage is read with ffmpeg (24 fps, greyscale) and cached per process."""
import os, math, functools, subprocess, numpy as np
from PIL import Image, ImageDraw
import card

W, H = 960, 540
PAPER = np.array([241, 233, 214], np.float32); INK = np.array([22, 17, 15], np.float32)
FILM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sources', 'film')


class Clip:
    def __init__(self, key, start, d, label, src_offset=0.0, speed=1.0):
        """key: file in sources/film without .mp4; start/d: where in the interlude (s); label: place · year, as
        printed; src_offset: where in the clip file to begin (s); speed: playback rate"""
        self.key, self.start, self.d, self.label, self.off, self.speed = key, start, d, label, src_offset, speed


@functools.lru_cache(None)
def frames(key, w=560, h=420):
    """the whole clip at 24 fps, greyscale, scaled to w x h: uint8 (n, h, w)"""
    p = os.path.join(FILM, key + '.mp4')
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps=24,scale={w}:{h}:flags=lanczos', '-f', 'rawvideo',
                          '-pix_fmt', 'gray', '-'], check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def tone(g, lo=3, hi=98, rng=None):
    """greyscale -> the page's paper and ink, with the archive's contrast stretched and a little gate flicker"""
    a = g.astype(np.float32)
    l, h = np.percentile(a[::4, ::4], lo), np.percentile(a[::4, ::4], hi)
    v = np.clip((a - l) / max(1.0, h - l), 0, 1) ** 1.1
    if rng is not None: v = np.clip(v * rng.uniform(.96, 1.03), 0, 1)
    return INK + (PAPER - INK) * v[..., None]


def ruled_sky(dark=.0):
    yy = np.arange(H, dtype=np.float32)[:, None] + 2.0 * np.sin(np.arange(W)[None, :] / 97.0)
    width = (1.7 * np.clip(1 - yy / 360.0, 0, 1) + .25 + dark)
    ph = (yy / 3.0) % 1.0; d = np.minimum(ph, 1 - ph) * 3.0
    return np.clip(width / 2 + .5 - d, 0, 1)


@functools.lru_cache(None)
def _board():
    """the switchboard wall, drawn once at 2x: a hatched panel, a grid of jacks (rows x cols), cords with plugs"""
    S2 = 2; w, h = W * S2, H * S2
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    ph = (xx + yy * .25) % (2.8 * S2); hatch = np.clip(.6 * 2.8 * S2 / 2 + .5 - np.minimum(ph, 2.8 * S2 - ph), 0, 1)
    ph2 = yy % (3.2 * S2); hatch2 = np.clip(.45 * 3.2 * S2 / 2 + .5 - np.minimum(ph2, 3.2 * S2 - ph2), 0, 1)
    dark = np.maximum(hatch, hatch2)
    v = 1 - dark * .92
    jx = 70 + np.arange(COLS) * ((W - 140) / (COLS - 1)); jy = 70 + np.arange(ROWS) * ((H - 190) / (ROWS - 1))
    im = Image.fromarray((v * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for y in jy:
        d.rectangle([40 * S2, (y - 20) * S2, (W - 40) * S2, (y - 17) * S2], fill=30)            # the rail over each row
        for x in jx:
            d.ellipse([(x - 9) * S2, (y - 9) * S2, (x + 9) * S2, (y + 9) * S2], fill=235, outline=20, width=3 * S2)
            d.ellipse([(x - 3.5) * S2, (y - 3.5) * S2, (x + 3.5) * S2, (y + 3.5) * S2], fill=20)
    rng = np.random.default_rng(1919)
    for k in range(14):                          # cords from the shelf up into the jacks, sagging
        a = (rng.uniform(80, W - 80), H - 20); r, c = rng.integers(0, ROWS), rng.integers(0, COLS)
        b = (jx[c], jy[r] + 10); sag = rng.uniform(40, 120)
        pts = [(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + sag * math.sin(math.pi * u)) for u in np.linspace(0, 1, 30)]
        d.line([(x * S2, y * S2) for x, y in pts], fill=10, width=int(2.4 * S2))
        d.rectangle([(b[0] - 3) * S2, (b[1] - 2) * S2, (b[0] + 3) * S2, (b[1] + 12) * S2], fill=10)
    d.rectangle([30 * S2, (H - 46) * S2, (W - 30) * S2, (H - 30) * S2], fill=25)               # the shelf
    a = np.asarray(im.resize((W, H), Image.LANCZOS), np.float32) / 255
    return a, jx, jy


ROWS, COLS = 7, 14


def switchboard(t, t_on):
    """the switchboard, close: one row of jacks lights at a time, a quarter second each, as the voice comes down"""
    v, jx, jy = _board(); v = v.copy()
    row = int(max(0.0, t - t_on) * 4) % ROWS
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    y = jy[row]
    for x in jx:
        r = np.hypot(xx[int(y) - 14:int(y) + 15, int(x) - 14:int(x) + 15] - x, yy[int(y) - 14:int(y) + 15, int(x) - 14:int(x) + 15] - y)
        blk = v[int(y) - 14:int(y) + 15, int(x) - 14:int(x) + 15]
        blk[:] = np.maximum(blk, np.clip(1.2 - r / 13, 0, 1))
    return INK + (PAPER - INK) * v[..., None]


class Interlude:
    BOX = (200, 34, 760, 454)                    # the plate's place on the page (4:3)

    def __init__(self, clips, years, label_story='THE KINGDOM', shrink=(9.6, 10.8), switch_at=10.8, square=(480, 150, 46), inside=None):
        """inside (Part II): a function (t, t_on) -> RGB float array 540x960x3 drawn inside the square once the film
        has cut into it, in place of the pilot's switchboard (each part brings its own apparatus)"""
        self.clips, self.years, self.label_story, self.shrink, self.switch_at, self.square = clips, years, label_story, shrink, switch_at, square
        self.inside = inside

    def clip_at(self, t):
        for c in self.clips:
            if c.start <= t < c.start + c.d: return c
        return self.clips[-1]

    def year_at(self, t, d):
        y0, y1, a, b = self.years                # (first year, last year, from t, to t)
        u = min(1, max(0, (t - a) / max(1e-3, b - a)))
        return int(round(y0 + (y1 - y0) * u))

    def frame(self, t, d):
        ink = tuple(int(v) for v in INK)
        if t >= self.switch_at:                  # inside the square: the apparatus, and only here the Kingdom's years
            out = (self.inside or switchboard)(t, self.switch_at)
            im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d_ = ImageDraw.Draw(im)
            pap = tuple(int(v) for v in PAPER)
            d_.rectangle([W - 210, 40, W - 26, 112], fill=pap, outline=ink, width=2)
            d_.text((W - 36, 52), self.label_story, font=card.font('mono', 12), fill=ink, anchor='rt')
            d_.text((W - 36, 70), str(self.year_at(t, d)), font=card.font('serif_b', 34), fill=ink, anchor='rt')
            return np.asarray(im, np.uint8).copy()
        rng = np.random.default_rng(int(t * 24) + 7)
        c = self.clip_at(t); x0, y0, x1, y1 = self.BOX; w, h = x1 - x0, y1 - y0
        fr = frames(c.key, w, h); k = int((c.off + (t - c.start) * c.speed) * 24) % len(fr)
        plate = tone(fr[k], rng=rng)
        for _ in range(rng.integers(0, 3)):      # hairlines and dust, as on a print of an old print
            xx = rng.integers(0, w); plate[:, xx:xx + 1] = plate[:, xx:xx + 1] * .6 + PAPER * .4
        out = np.empty((H, W, 3), np.float32); out[:] = PAPER
        a0, a1 = self.shrink
        u = 0.0 if t < a0 else min(1, (t - a0) / max(1e-3, (a1 - a0) * .85))
        u = u * u * (3 - 2 * u)
        if u > 0:                                # the plate draws in to a small square in a ruled sky
            sk = ruled_sky(.2 * u)
            out = PAPER + (INK - PAPER) * (sk[..., None] * u)
            sx, sy, sh = self.square
            tx0, ty0 = x0 + (sx - sh * 4 / 6 - x0) * u, y0 + (sy - sh / 2 - y0) * u
            tw, th = w + (sh * 4 / 3 - w) * u, h + (sh - h) * u
            im = Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).resize((max(2, int(tw)), max(2, int(th))), Image.LANCZOS)
            pl = np.asarray(im, np.float32); bx0, by0 = int(tx0), int(ty0)
            out[by0:by0 + pl.shape[0], bx0:bx0 + pl.shape[1]] = pl
            bx1, by1 = bx0 + pl.shape[1], by0 + pl.shape[0]
        else:
            out[y0:y1, x0:x1] = plate; bx0, by0, bx1, by1 = x0, y0, x1, y1
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)); d_ = ImageDraw.Draw(im)
        d_.rectangle([bx0 - 4, by0 - 4, bx1 + 3, by1 + 3], outline=ink, width=2)
        d_.rectangle([bx0 - 8, by0 - 8, bx1 + 7, by1 + 7], outline=ink, width=1)
        a = 1 - u
        if a > .02:                              # the footage's own place and year, large; 'archive film' small
            col = tuple(int(PAPER[i] + (INK[i] - PAPER[i]) * a) for i in range(3))
            place, _, year = c.label.rpartition(' · ')
            d_.text((x0, y1 + 12), 'ARCHIVE FILM', font=card.font('mono', 11), fill=col, anchor='lt')
            d_.text((x0, y1 + 28), year, font=card.font('serif_b', 34), fill=col, anchor='lt')
            d_.text((x0 + 96, y1 + 34), place.upper(), font=card.font('mono', 14), fill=col, anchor='lt')
        return np.asarray(im, np.uint8).copy()
