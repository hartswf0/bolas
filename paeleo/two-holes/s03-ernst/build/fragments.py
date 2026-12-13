"""SCION 03 · Ernst. Engraving source fragments: typed cuts from found plates.

A Fragment is (source key, crop box in the source's own pixels, a cut, a target height, levels, flip). Its output is a
cut-out in ink coverage (1 = black) with an alpha (the paper of the plate travels with the cut, as it does in a pasted
collage). Every cut here is listed in sources.json with its region and transformations."""
import os, json, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', 'sources')
Image.MAX_IMAGE_PIXELS = None
_cache = {}


def source(key):
    if key not in _cache:
        p = os.path.join(SRC, key + '.jpg')
        _cache[key] = Image.open(p).convert('L') if os.path.exists(p) else None
    return _cache[key]


def have(key): return source(key) is not None


def src_scale(key):
    """sources/ holds downscaled copies; boxes are written in the ORIGINAL file's pixels (as read on Commons)"""
    m = json.load(open(os.path.join(SRC, key + '.json')))
    return source(key).width / m['original_size'][0]


class Cut:
    """ink: float32 (h, w) 0..1;  alpha: float32 (h, w) 0..1;  anchor: (ax, ay) in the cut's pixels"""
    def __init__(self, ink, alpha, anchor=None):
        self.ink, self.alpha = ink.astype(np.float32), alpha.astype(np.float32)
        self.h, self.w = ink.shape; self.anchor = anchor or (self.w / 2, self.h / 2)


def levels(a, lo_pct=2, hi_pct=96, gamma=1.0):
    lo, hi = np.percentile(a, lo_pct), np.percentile(a, hi_pct)
    return np.clip((a - lo) / max(1e-3, hi - lo), 0, 1) ** gamma


def cut(key, box, height=None, width=None, poly=None, mode='fill', flip=False, gamma=1.0, sharpen=True, close=3, lo=2, hi=96):
    """box: (x0, y0, x1, y1) in original pixels. poly: list of (x, y) in original pixels (a scissor cut along a contour).
    mode 'fill': the silhouette of the ink on white paper, holes filled (machinery on white). 'rect': the whole box."""
    im = source(key); s = src_scale(key)
    b = [int(round(v * s)) for v in box]; part = im.crop(b)
    if height: tw, th = max(1, int(round(part.width * height / part.height))), int(height)
    else: tw, th = int(width), max(1, int(round(part.height * width / part.width)))
    # the scissor cut is made at source resolution, then everything is reduced together
    if poly is not None:
        pm = Image.new('L', part.size, 0); ImageDraw.Draw(pm).polygon([((x * s - b[0]), (y * s - b[1])) for x, y in poly], 255)
        A = np.asarray(pm, np.float32) / 255
    elif mode == 'fill':
        a = np.asarray(part, np.float32) / 255; ink = a < .6
        ink = ndimage.binary_closing(ink, iterations=close)
        A = ndimage.binary_fill_holes(ink).astype(np.float32)
        A = ndimage.binary_opening(A > .5, iterations=1).astype(np.float32)
    else:
        A = np.ones((part.height, part.width), np.float32)
    lum = part.resize((tw, th), Image.LANCZOS)
    if sharpen: lum = lum.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
    L = levels(np.asarray(lum, np.float32) / 255, lo, hi, gamma)
    A = np.asarray(Image.fromarray((A * 255).astype(np.uint8)).resize((tw, th), Image.LANCZOS), np.float32) / 255
    ink = 1 - L
    if flip: ink, A = ink[:, ::-1], A[:, ::-1]
    return Cut(ink.copy(), A.copy())


def paste(P, c, x, y, alpha_scale=1.0, anchor=None):
    """composite a Cut onto paper P (1 = white) with its anchor at (x, y); returns the alpha placed on the frame"""
    H, W = P.shape; ax, ay = anchor or c.anchor
    x0, y0 = int(round(x - ax)), int(round(y - ay))
    xs0, ys0 = max(0, -x0), max(0, -y0); xs1, ys1 = min(c.w, W - x0), min(c.h, H - y0)
    full = np.zeros((H, W), np.float32)
    if xs1 <= xs0 or ys1 <= ys0: return full
    a = c.alpha[ys0:ys1, xs0:xs1] * alpha_scale; k = c.ink[ys0:ys1, xs0:xs1]
    sl = (slice(y0 + ys0, y0 + ys1), slice(x0 + xs0, x0 + xs1))
    P[sl] = P[sl] * (1 - a) + (1 - k) * a
    full[sl] = a; return full


def rotate(c, deg, pivot=None):
    """rotate a cut about a pivot (cut pixels); the canvas grows so nothing is clipped; returns a new Cut with anchor at the pivot"""
    px, py = pivot or c.anchor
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
