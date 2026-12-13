"""SCION 03 · Ernst. The swarm's own drawing, in the language of the found plates: ruled skies, hatching, contour.
Everything here returns INK COVERAGE in [0, 1] (1 = black ink) on the 960x540 frame or on a local patch.
Nothing here is found; sources.json lists it as 'own drawing (engraving language)'."""
import numpy as np, math
from scipy import ndimage

W, H = 960, 540
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def smooth_noise(shape, scale, rng, octaves=3):
    out = np.zeros(shape, np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        s = max(1, int(scale / 2 ** o))
        g = rng.standard_normal((shape[0] // s + 3, shape[1] // s + 3)).astype(np.float32)
        z = ndimage.zoom(g, s, order=3)[:shape[0], :shape[1]]
        out += amp * z; tot += amp; amp *= .5
    out /= tot; return (out - out.mean()) / (out.std() + 1e-6)


def ruled(width_field, spacing=3.0, yy=None, offset=0.0):
    """horizontal ruled lines, each as thick as width_field says there (0 = absent): the engraver's sky and water"""
    yy = YY if yy is None else yy
    ph = (yy - offset) % spacing; d = np.minimum(ph, spacing - ph)          # distance to nearest line centre
    return np.clip(width_field / 2 + .5 - d, 0, 1).astype(np.float32)


def hatch(tone, angle=45.0, spacing=3.2, shape=None, xx=None, yy=None, wobble=None):
    """parallel hatching at an angle; line width grows with tone (0..1): the darker, the thicker"""
    xx = XX if xx is None else xx; yy = YY if yy is None else yy
    a = math.radians(angle); u = xx * math.cos(a) + yy * math.sin(a)
    if wobble is not None: u = u + wobble
    ph = u % spacing; d = np.minimum(ph, spacing - ph)
    w = np.clip(tone, 0, 1) * spacing * .9
    return np.clip(w / 2 + .5 - d, 0, 1).astype(np.float32)


def contour(mask, width=1.2):
    m = mask.astype(np.float32); e = ndimage.gaussian_filter(m, .7)
    edge = np.clip(1 - np.abs(e - .5) * 2 / max(.3, width * .5), 0, 1)
    return (edge * (ndimage.binary_dilation(mask, iterations=1) & ~ndimage.binary_erosion(mask, iterations=1))).astype(np.float32)


def seg_dist(px, py, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay; L2 = vx * vx + vy * vy + 1e-9
    u = np.clip(((px - ax) * vx + (py - ay) * vy) / L2, 0, 1)
    return np.hypot(px - (ax + u * vx), py - (ay + u * vy)), u


def polyline(pts, width, box=None):
    """anti-aliased ink stroke along a polyline (list of (x, y)); computed in a bounding box for speed"""
    pts = np.asarray(pts, np.float32)
    x0 = int(max(0, pts[:, 0].min() - width - 2)); x1 = int(min(W, pts[:, 0].max() + width + 3))
    y0 = int(max(0, pts[:, 1].min() - width - 2)); y1 = int(min(H, pts[:, 1].max() + width + 3))
    out = np.zeros((H, W), np.float32)
    if x1 <= x0 or y1 <= y0: return out
    py, px = np.mgrid[y0:y1, x0:x1].astype(np.float32); best = np.full(py.shape, 1e9, np.float32)
    for (ax, ay), (bx, by) in zip(pts[:-1], pts[1:]):
        d, _ = seg_dist(px, py, ax, ay, bx, by); best = np.minimum(best, d)
    out[y0:y1, x0:x1] = np.clip(width / 2 + .5 - best, 0, 1); return out


def bezier(p0, p1, p2, p3, n=40):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = map(lambda p: np.asarray(p, np.float32), (p0, p1, p2, p3))
    return ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)


def torn_radius(theta, rng_seed=7, k=24):
    """the torn edge: radius multiplier around the hole, fixed for the film (the same paper tears the same way)"""
    r = np.random.default_rng(rng_seed); out = np.ones_like(theta)
    for j in range(1, k):
        out += r.normal(0, .22 / j ** 1.1) * np.cos(j * theta + r.uniform(0, 6.3))
    return out
