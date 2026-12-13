"""Series kit · the running caption along the panel edge (after the Sixth Sally's tape print). A strip of paper at the
foot of the page carries the shot's words in small capitals: 'VULTURE. THERE IT RUNS ...', each line prefixed with
its speaker, joined by ' · '. The strip scrolls so that the word being spoken sits at about two thirds of the width;
between lines it rests. The words type out as they are spoken (nothing is printed before it is said). In the held scene the strip carries the ekphrasis, sentence by sentence, at its events.

  Caption(entries)  entries = [(t0, t1, 'TEXT')], times in shot seconds
  .draw(rgb, t)     prints the strip into the bottom 18 px of an RGB uint8 frame (in place) and returns the strip mask"""
import numpy as np
from PIL import Image, ImageDraw
import card

H_STRIP = 18


class Caption:
    def __init__(self, entries, width=960, ink=(40, 32, 26), paper=(236, 227, 206)):
        self.entries = entries; self.W = width; self.ink = ink; self.paper = paper
        f = card.font('mono', 11)
        parts, self.spans, x = [], [], 0
        for t0, t1, s in entries:
            s = s.upper() + '  ·  '
            w = f.getlength(s); self.spans.append((t0, t1, x, x + f.getlength(s[:-5]))); parts.append(s); x += w
        self.total = max(1, int(x) + width)
        im = Image.new('L', (self.total, H_STRIP), 0); d = ImageDraw.Draw(im); xx = 0
        for s in parts: d.text((xx + 16, H_STRIP / 2 + 1), s, font=f, fill=255, anchor='lm'); xx += f.getlength(s)
        self.strip = np.asarray(im, np.float32) / 255

    def offset(self, t):
        pos = 0.0
        for t0, t1, x0, x1 in self.spans:
            if t >= t1: pos = x1
            elif t >= t0: pos = x0 + (x1 - x0) * (t - t0) / max(1e-3, t1 - t0); break
            else: break
        return max(0.0, pos - self.W * .66)

    def spoken(self, t):
        pos = -1.0
        for t0, t1, x0, x1 in self.spans:
            if t >= t1: pos = x1 + 40
            elif t >= t0: pos = x0 + (x1 - x0) * (t - t0) / max(1e-3, t1 - t0) + 30; break
            else: break
        return pos

    def draw(self, rgb, t, alpha=1.0):
        o = int(self.offset(t)); seg = self.strip[:, o:o + self.W].copy()
        cut = int(self.spoken(t)) + 16 - o                     # the words type out as they are spoken
        seg[:, max(0, cut):] = 0
        if seg.shape[1] < self.W: seg = np.pad(seg, ((0, 0), (0, self.W - seg.shape[1])))
        y0 = rgb.shape[0] - H_STRIP
        band = rgb[y0:].astype(np.float32)
        band = band * (1 - .9 * alpha) + np.array(self.paper, np.float32) * .9 * alpha
        band[0] = band[0] * .5 + np.array(self.ink, np.float32) * .5 * alpha            # the rule above the strip
        a = seg[..., None] * alpha
        band = band * (1 - a) + np.array(self.ink, np.float32) * a
        rgb[y0:] = np.clip(band, 0, 255).astype(np.uint8)
        return y0


def from_lines(lines, cast):
    return Caption([(ln['t0'], ln['t1'], f"{cast[ln['who']]['name'].replace('The ', '')}. {ln['say']}") for ln in lines])
