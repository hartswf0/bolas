"""Kingdom Prologue · Ernst. The found nouns of the Prologue, cut from their plates (sources/plates, made by forage.py)
and composed into the hybrids the film uses. Every function returns frag.Cut objects (ink, alpha, anchor) and is cached.

The river's vessels (the motif of the traffic: the same river in changing vehicles), all facing right, anchor at the
FRONT of the wheels' ground line (x = front, y = ground):
  vessel('coach', h)     Luqueer's horse in buggy harness (1890) drawing Ware's coach (scale draft, 1875)
  vessel('wagon', h)     the same horse drawing Luqueer's express wagon (1890)
  vessel('trap', h)      Hiscox's Mueller Trap (1900)
  vessel('runabout', h)  Hiscox's Hertel Motor Carriage (1900)
The surveyor's instruments (Gurley 1884): transit(h) (with drawn tripod legs), level(h), rod(h), chain_link(w), pen(h).
The bank: skin(h) (Gray 1860, Fig. 297, A Sectional View of the Skin), as paper brightness for the clay bank."""
import functools, numpy as np
from PIL import Image
from scipy import ndimage
import frag as F
import engrave as E

KINDS = ('coach', 'wagon', 'trap', 'runabout')


def _trim(c):
    ys, xs = np.nonzero(c.alpha > .02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return F.Cut(c.ink[y0:y1, x0:x1], c.alpha[y0:y1, x0:x1], (c.anchor[0] - x0, c.anchor[1] - y0))


@functools.lru_cache(None)
def horse(h):
    """the horse in harness (Luqueer p. 11), turned to face right; its shafts run back (left). anchor: front hoof, ground"""
    c = F.cut('horse', None, height=h, mode='fill', thr=.62, close=3, lo=2, hi=96)
    c = _trim(c.flip())
    return F.Cut(c.ink, c.alpha, (c.w * .97, c.h * .97))


@functools.lru_cache(None)
def body(kind, h):
    key = {'coach': 'coach', 'wagon': 'wagon', 'trap': 'trap', 'runabout': 'runabout'}[kind]
    c = F.cut(key, None, height=h, mode='fill', thr=.6, close=3, lo=2, hi=96)
    if kind in ('coach', 'trap'): c = c.flip()          # both face left on their plates
    return _trim(c)


def _stack(parts, h):
    """compose cuts on one canvas: parts = [(cut, x of its left edge, y of its top)]; returns ink, alpha"""
    x0 = min(x for c, x, y in parts); y0 = min(y for c, x, y in parts)
    x1 = max(x + c.w for c, x, y in parts); y1 = max(y + c.h for c, x, y in parts)
    ink = np.zeros((int(y1 - y0) + 1, int(x1 - x0) + 1), np.float32); al = np.zeros_like(ink)
    for c, x, y in parts:
        sl = (slice(int(y - y0), int(y - y0) + c.h), slice(int(x - x0), int(x - x0) + c.w))
        a = c.alpha
        ink[sl] = ink[sl] * (1 - a) + c.ink * a; al[sl] = np.maximum(al[sl], a)
    return ink, al, x0, y0


@functools.lru_cache(None)
def vessel(kind, h):
    """(Cut, label) where label is the vehicle's silhouette as the meter's mask wants it: the alpha, closed across its
    gaps (between the horse's legs, the shafts) and carried by a bar through its body, so no column of it is empty"""
    if kind in ('coach', 'wagon'):
        hs = horse(int(h * 1.0))
        b = body(kind, int(h * (.98 if kind == 'coach' else .9)))
        # the horse stands in front; the body behind, its front wheel under the end of the shafts
        hx = b.w * (.80 if kind == 'coach' else .74)
        ink, al, x0, y0 = _stack([(b, 0, h - b.h), (hs, hx, h - hs.h)], h)
    else:
        b = body(kind, h); ink, al, x0, y0 = b.ink, b.alpha, 0, 0
    c = F.Cut(ink, al, (ink.shape[1] - 1, ink.shape[0] - 1))
    lab = ndimage.binary_closing(al > .3, structure=np.ones((3, 9)), iterations=2) | (al > .3)
    lab = ndimage.binary_fill_holes(lab)
    rows = np.nonzero(lab.any(1))[0]; mid = int(rows.mean())
    lab[max(0, mid - 3):mid + 4, :] = True
    return c, lab


@functools.lru_cache(None)
def transit(h):
    """the Engineers' Transit (Gurley Fig. 1), cut above its tripod; the tripod's three legs are drawn (own drawing):
    a deliberate seam between the engraver's instrument and the builder's ruled legs. anchor: the foot of the middle leg"""
    head = F.cut('transit', None, height=int(h * .55), mode='fill', thr=.62, close=2, lo=2, hi=96)
    head = _trim(head)
    legs_h = h - head.h + 6; w = max(head.w, int(legs_h * .9))
    ink = np.zeros((h, w), np.float32); al = np.zeros_like(ink)
    hx = (w - head.w) // 2
    ink[:head.h, hx:hx + head.w] = head.ink; al[:head.h, hx:hx + head.w] = head.alpha
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top = (w / 2, head.h - 8)
    for fx in (w * .06, w * .5 + 3, w * .94):
        d, u = E.seg_dist(xx, yy, top[0], top[1], fx, h - 2)
        wd = 3.2 - 1.6 * u
        leg = np.clip(wd / 2 + .5 - d, 0, 1) * (yy > head.h - 14)
        grain = (np.sin((xx * .3 + yy) * 1.7) > .2) * .35          # the wood's engraved grain
        ink = np.maximum(ink, leg * (1 - grain * (d < wd / 2 - .6))); al = np.maximum(al, leg)
    return F.Cut(ink, al, (w / 2, h - 1))


@functools.lru_cache(None)
def level(h):
    return _trim(F.cut('level', None, height=h, mode='fill', thr=.62, close=2, lo=2, hi=96))


@functools.lru_cache(None)
def rod(h):
    return _trim(F.cut('rod', None, height=h, mode='fill', thr=.75, close=2, lo=2, hi=97))


@functools.lru_cache(None)
def chain(length, h=10):
    """a surveyor's chain: Gurley's Grumman link (Fig. 68, the top link), repeated end to end, each ring through the next"""
    link = F.cut('chain', (90, 10, 960, 80), height=h, mode='fill', thr=.7, close=2, lo=2, hi=96)
    link = _trim(link)
    step = link.w - h
    n = int(length / step) + 1
    ink = np.zeros((link.h, step * n + h + 2), np.float32); al = np.zeros_like(ink)
    for k in range(n):
        sl = (slice(0, link.h), slice(k * step, k * step + link.w))
        ink[sl] = np.maximum(ink[sl], link.ink * link.alpha); al[sl] = np.maximum(al[sl], link.alpha)
    return F.Cut(ink[:, :length], al[:, :length], (0, link.h / 2))


@functools.lru_cache(None)
def pen(h, deg=-28.0):
    """the drawing pen (Gurley No. 424), tilted; anchor at the nib"""
    c = _trim(F.cut('pen', None, height=h, mode='fill', thr=.7, close=2, lo=2, hi=96))
    c = F.Cut(c.ink, c.alpha, (c.w / 2, c.h - 1))
    return F.rotate(c, deg, (c.w / 2, c.h - 1))


SKIN_SURFACE, SKIN_DEEP = 220, 650          # plate rows: the epidermis's surface, and how deep the bank shows


@functools.lru_cache(None)
def skin(bank_h):
    """Gray's sectional view of the skin as paper brightness (1 = paper): (turf, bank). The bank is the plate from the
    epidermis's surface down through the dermis to the top of the fat (rows 220-650), scaled to bank_h rows; the turf
    is what stands above the surface (the hairs), at the same scale"""
    a = np.asarray(F.plate('skin'), np.float32) / 255
    lo, hi = np.percentile(a, 2), np.percentile(a, 97)
    v = np.clip((a - lo) / max(1e-3, hi - lo), 0, 1)[:SKIN_DEEP]
    s = bank_h / (SKIN_DEEP - SKIN_SURFACE)
    w, h = int(v.shape[1] * s), int(round(SKIN_DEEP * s))
    r = np.asarray(Image.fromarray((v * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS), np.float32) / 255
    k = h - bank_h
    return r[:k], r[k:]
