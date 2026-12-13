"""Kingdom III · Ernst. Engraving source fragments as typed cuts (after s03-ernst/build/fragments.py, reworked).

A Cut is ink (float32 h x w, 1 = black ink) + alpha (0..1: the paper of the plate travels with the cut, as in a pasted
collage) + anchor (x, y in the cut's pixels). Every cut is made from a file in ../sources/plates/ and is listed in
sources.json with its region and transformations. Paper P everywhere: float32, 1 = white paper, 0 = full ink."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', '..', 'sources', 'plates')
Image.MAX_IMAGE_PIXELS = None
_cache = {}


def plate(key):
    """greyscale plate as PIL L image"""
    if key not in _cache:
        for ext in ('.png', '.jpg'):
            p = os.path.join(SRC, key + ext)
            if os.path.exists(p): _cache[key] = Image.open(p).convert('L'); break
        else: raise FileNotFoundError(key)
    return _cache[key]


class Cut:
    def __init__(self, ink, alpha, anchor=None):
        self.ink, self.alpha = ink.astype(np.float32), alpha.astype(np.float32)
        self.h, self.w = ink.shape; self.anchor = anchor or (self.w / 2, self.h / 2)

    def flip(self):
        return Cut(self.ink[:, ::-1].copy(), self.alpha[:, ::-1].copy(), (self.w - self.anchor[0], self.anchor[1]))

    def scaled(self, s):
        w, h = max(1, int(round(self.w * s))), max(1, int(round(self.h * s)))
        I = np.asarray(Image.fromarray(self.ink).resize((w, h), Image.LANCZOS), np.float32)
        A = np.asarray(Image.fromarray(self.alpha).resize((w, h), Image.LANCZOS), np.float32)
        return Cut(np.clip(I, 0, 1), np.clip(A, 0, 1), (self.anchor[0] * s, self.anchor[1] * s))


def levels(a, lo_pct=2, hi_pct=97, gamma=1.0):
    lo, hi = np.percentile(a, lo_pct), np.percentile(a, hi_pct)
    return np.clip((a - lo) / max(1e-3, hi - lo), 0, 1) ** gamma


def silhouette(a, thr=.6, close=3):
    """ink on white paper -> filled silhouette mask (largest piece), as scissors follow an engraved figure"""
    ink = ndimage.binary_closing(a < thr, iterations=close)
    A = ndimage.binary_fill_holes(ink)
    lab, n = ndimage.label(A)
    if n > 1:
        sz = ndimage.sum(A, lab, range(1, n + 1)); A = lab == (1 + int(np.argmax(sz)))
    return ndimage.binary_opening(A, iterations=1)


def cut(key, box=None, height=None, width=None, poly=None, mode='fill', gamma=1.0, lo=2, hi=97, thr=.6, close=3, sharpen=True):
    """box: crop in the plate file's pixels; poly: scissor polygon in the plate file's pixels.
    mode 'fill' (silhouette of the ink), 'poly' (scissors along poly), 'rect' (the whole box)"""
    im = plate(key)
    part = im.crop(box) if box else im
    ox, oy = (box[0], box[1]) if box else (0, 0)
    a = np.asarray(part, np.float32) / 255
    if poly is not None:
        pm = Image.new('L', part.size, 0); ImageDraw.Draw(pm).polygon([(x - ox, y - oy) for x, y in poly], 255)
        A = np.asarray(pm, np.float32) / 255
    elif mode == 'fill': A = silhouette(a, thr, close).astype(np.float32)
    else: A = np.ones_like(a)
    if height: tw, th = max(1, int(round(part.width * height / part.height))), int(height)
    else: tw, th = int(width), max(1, int(round(part.height * width / part.width)))
    lum = part.resize((tw, th), Image.LANCZOS)
    if sharpen: lum = lum.filter(ImageFilter.UnsharpMask(radius=1.0, percent=50, threshold=2))
    L = levels(np.asarray(lum, np.float32) / 255, lo, hi, gamma)
    A = np.asarray(Image.fromarray((A * 255).astype(np.uint8)).resize((tw, th), Image.LANCZOS), np.float32) / 255
    return Cut(1 - L, A)


def paste(P, c, x, y, alpha_scale=1.0, anchor=None, flat=0.0):
    """composite a Cut onto paper P with its anchor at (x, y); flat in 0..1 pushes the cut's ink toward solid black
    (cut steel). Returns the full-frame alpha actually placed."""
    H, W = P.shape; ax, ay = anchor or c.anchor
    x0, y0 = int(round(x - ax)), int(round(y - ay))
    xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(c.w, W - x0), min(c.h, H - y0)
    full = np.zeros((H, W), np.float32)
    if xs1 <= xs0 or ys1 <= ys0: return full
    a = c.alpha[ys0:ys1, xs0:xs1] * alpha_scale; k = c.ink[ys0:ys1, xs0:xs1]
    if flat: k = k + (1 - k) * flat
    sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1))
    P[sl] = P[sl] * (1 - a) + (1 - k) * a
    full[sl] = a; return full


def rotate(c, deg, pivot=None):
    """rotate a cut about a pivot (cut pixels); canvas grows; returns a Cut whose anchor is the pivot"""
    px, py = pivot or c.anchor
    if abs(deg) < 1e-3: return Cut(c.ink, c.alpha, (px, py))
    pad = int(np.hypot(c.w, c.h)) + 2
    big_i = np.zeros((2 * pad, 2 * pad), np.float32); big_a = np.zeros_like(big_i)
    ox, oy = int(pad - px), int(pad - py)
    big_i[oy:oy + c.h, ox:ox + c.w] = c.ink; big_a[oy:oy + c.h, ox:ox + c.w] = c.alpha
    ri = np.asarray(Image.fromarray(big_i, 'F').rotate(deg, Image.BILINEAR, center=(pad, pad)))
    ra = np.asarray(Image.fromarray(big_a, 'F').rotate(deg, Image.BILINEAR, center=(pad, pad)))
    ys, xs = np.nonzero(ra > .01)
    if len(xs) == 0: return Cut(ri[:1, :1], ra[:1, :1], (0, 0))
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return Cut(ri[y0:y1, x0:x1], ra[y0:y1, x0:x1], (pad - x0, pad - y0))


def from_masks(ink, alpha, anchor=None, scale=1.0):
    """a Cut from arrays drawn at some resolution, reduced by scale with Lanczos"""
    c = Cut(np.clip(ink, 0, 1), np.clip(alpha, 0, 1), anchor)
    return c.scaled(scale) if scale != 1.0 else c


def squash(c, sx=1.0, sy=1.0):
    """scale a cut by sx, sy about its anchor (a head turning edge-on, a body breathing or shrugging)"""
    w, h = max(1, int(round(c.w * sx))), max(1, int(round(c.h * sy)))
    I = np.asarray(Image.fromarray(c.ink).resize((w, h), Image.BILINEAR), np.float32)
    A = np.asarray(Image.fromarray(c.alpha).resize((w, h), Image.BILINEAR), np.float32)
    return Cut(np.clip(I, 0, 1), np.clip(A, 0, 1), (c.anchor[0] * w / c.w, c.anchor[1] * h / c.h))
