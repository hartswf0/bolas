"""Series kit · the archival interlude. Each part of the Kingdom ends with public-domain film carrying time forward to
the next part. The footage is printed as a plate on the page: toned into the film's one paper and one ink, set in a
ruled frame, and labelled with its own place and year in small capitals under the frame. Nothing in it passes as
Druid Hill. A second counter, in the margin, runs the Kingdom's years (the story's time, not the film's).

  Interlude(clips, years, label_story)    clips = [Clip(...)], played in order, each for its own seconds
  .frame(t, d) -> RGB uint8 960x540       t in interlude seconds, d its length
In the last `shrink` seconds the plate draws in to a small square hung in a ruled sky: the other hole, the one that
broadcasts (Part IV). Footage is read with ffmpeg (24 fps, greyscale) and cached per process."""
import os, functools, subprocess, numpy as np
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


class Interlude:
    BOX = (200, 34, 760, 454)                    # the plate's place on the page (4:3)

    def __init__(self, clips, years, label_story='THE KINGDOM, MEANWHILE', shrink=2.2, square=(480, 150, 46)):
        self.clips, self.years, self.label_story, self.shrink, self.square = clips, years, label_story, shrink, square

    def clip_at(self, t):
        for c in self.clips:
            if c.start <= t < c.start + c.d: return c
        return self.clips[-1]

    def year_at(self, t, d):
        y0, y1, a, b = self.years                # (first year, last year, from t, to t)
        u = min(1, max(0, (t - a) / max(1e-3, b - a)))
        return int(round(y0 + (y1 - y0) * u))

    def frame(self, t, d):
        rng = np.random.default_rng(int(t * 24) + 7)
        c = self.clip_at(t); x0, y0, x1, y1 = self.BOX; w, h = x1 - x0, y1 - y0
        fr = frames(c.key, w, h); k = int((c.off + (t - c.start) * c.speed) * 24) % len(fr)
        plate = tone(fr[k], rng=rng)
        # hairlines and dust, as on a print of an old print
        for _ in range(rng.integers(0, 3)):
            xx = rng.integers(0, w); plate[:, xx:xx + 1] = plate[:, xx:xx + 1] * .6 + PAPER * .4
        out = np.empty((H, W, 3), np.float32); out[:] = PAPER
        # the shrink into the square in a ruled sky
        u = 0.0 if t < d - self.shrink else min(1, (t - (d - self.shrink)) / (self.shrink * .8))
        u = u * u * (3 - 2 * u)
        if u > 0:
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
        ink = tuple(int(v) for v in INK)
        d_.rectangle([bx0 - 4, by0 - 4, bx1 + 3, by1 + 3], outline=ink, width=2)
        d_.rectangle([bx0 - 8, by0 - 8, bx1 + 7, by1 + 7], outline=ink, width=1)
        a = 1 - u
        if a > .02:
            col = tuple(int(PAPER[i] + (INK[i] - PAPER[i]) * a) for i in range(3))
            d_.text((x0, y1 + 14), 'ARCHIVE FILM  ·  ' + c.label.upper(), font=card.font('mono', 12), fill=col, anchor='lt')
        # the Kingdom's own years, in the margin
        if self.years[2] <= t:
            y = self.year_at(t, d)
            d_.text((W - 34, 64), self.label_story, font=card.font('mono', 11), fill=ink, anchor='rt')
            d_.text((W - 34, 80), str(y), font=card.font('serif_b', 34), fill=ink, anchor='rt')
        return np.asarray(im, np.uint8).copy()
