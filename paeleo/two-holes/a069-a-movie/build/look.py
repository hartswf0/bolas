"""SCION 069 · drawing helpers: tints by provenance, source slates, text, grain. Provenance is a colour:
  Pittsburgh 1904 (Westinghouse Works, Bitzer)  warm sepia
  San Francisco 1906 (Miles Brothers)            cold blue
  sky film                                       silver
  drawn by this swarm                            red ink
so that anything red on screen was drawn here, and anything toned was filmed somewhere else, by someone else, for another reason."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

TINT = {
    'pgh': np.array([1.00, 0.84, 0.62], np.float32),
    'sf': np.array([0.62, 0.80, 1.00], np.float32),
    'sky': np.array([0.86, 0.88, 0.92], np.float32),
}
RED = np.array([214, 40, 30], np.float32)
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_fonts = {}
def font(path, size):
    k = (path, size)
    if k not in _fonts: _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]

def tone(gray, key, lo=0.06, hi=0.96, gamma=1.0):
    """grey (h, w) float 0..1 -> toned RGB float 0..255"""
    g = np.clip(gray, 0, 1) ** gamma
    g = lo + (hi - lo) * g
    return g[..., None] * TINT[key][None, None, :] * 255.0

def paste(canvas, rgb, x0, y0, mask=None):
    """paste rgb (h, w, 3) at (x0, y0), clipped to canvas; optional mask (h, w) 0..1"""
    H, W = canvas.shape[:2]; h, w = rgb.shape[:2]
    ax0, ay0 = max(0, x0), max(0, y0); ax1, ay1 = min(W, x0 + w), min(H, y0 + h)
    if ax1 <= ax0 or ay1 <= ay0: return
    src = rgb[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0]
    if mask is None: canvas[ay0:ay1, ax0:ax1] = src
    else:
        m = mask[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0][..., None]
        canvas[ay0:ay1, ax0:ax1] = canvas[ay0:ay1, ax0:ax1] * (1 - m) + src * m

def border(canvas, x0, y0, x1, y1, col=(235, 232, 220), w=1):
    H, W = canvas.shape[:2]
    x0c, x1c, y0c, y1c = max(0, x0), min(W, x1), max(0, y0), min(H, y1)
    if x1c <= x0c or y1c <= y0c: return
    c = np.array(col, np.float32)
    if 0 <= y0 < H: canvas[y0:min(H, y0 + w), x0c:x1c] = c
    if 0 <= y1 - w < H: canvas[max(0, y1 - w):y1, x0c:x1c] = c
    if 0 <= x0 < W: canvas[y0c:y1c, x0:min(W, x0 + w)] = c
    if 0 <= x1 - w < W: canvas[y0c:y1c, max(0, x1 - w):x1] = c

def text_layer(size, items):
    """items: (x, y, text, fontpath, px, rgb, anchor) -> RGBA float array"""
    im = Image.new('RGBA', size, (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, y, s, fp, px, col, anc in items:
        d.text((x, y), s, font=font(fp, px), fill=tuple(int(c) for c in col) + (255,), anchor=anc)
    return np.asarray(im).astype(np.float32)

def over(canvas, layer):
    a = layer[..., 3:4] / 255.0
    canvas[:] = canvas * (1 - a) + layer[..., :3] * a

def vtext(canvas, x, y, s, px=9, col=(240, 236, 224), bg=(0, 0, 0)):
    """vertical slate text (reads bottom to top) at (x, y) = top-left of the rotated block"""
    f = font(MONO, px); w = int(f.getlength(s)) + 4; h = px + 4
    im = Image.new('RGB', (w, h), bg); ImageDraw.Draw(im).text((2, 1), s, font=f, fill=col)
    a = np.asarray(im.rotate(90, expand=True)).astype(np.float32)
    paste(canvas, a, x, y)

def slate(canvas, x, y, s, px=9, col=(240, 236, 224), bg=(0, 0, 0)):
    f = font(MONO, px); w = int(f.getlength(s)) + 4; h = px + 4
    im = Image.new('RGB', (w, h), bg); ImageDraw.Draw(im).text((2, 1), s, font=f, fill=col)
    paste(canvas, np.asarray(im).astype(np.float32), x, y)

def grain(rng, h, w, amt=6.0):
    return rng.normal(0, amt, (h, w, 1)).astype(np.float32)
