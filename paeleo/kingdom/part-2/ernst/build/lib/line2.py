"""Kingdom II · Ernst (round 2). THE LINE: one line that is the drawing, the cut and the freed piece.

The score (part-2/score/kingdom-ii-score.json, read only) fixes nine waypoints and the times the torch is at each.
Between and through them the line is a curve, and the curve is the Eelman's own top outline, the way a sculptor draws
a cut-out on steel:

  w0  the front tip of the hat's brim            w1  the hat's front edge, on its way up to the point
  w1 -> the point of the hat -> down its back edge -> along the brim to  w2  the back tip of the brim
  w2 -> the back of the head -> the nape -> w3 ... w7 the back -> a notch -> w8 the point of the upper barb

The soapstone draws the whole outline (this top line, then back along the barbs, the belly, the chin and the profile).
The torch cuts the top line, and it is at waypoint k exactly at the score's time for k, moving at an even speed along
the curve between waypoints. The freed piece is the region inside the drawn outline, so its top edge is the kerf.

Why the hat is the size it is (measured, see method.md): the meter (part-2/tools/meter.py, K1) finds the torch at
waypoint k when the kerf has covered the score's straight-line arc fraction of the whole cut. A curve through the
waypoints passes only if every segment of the curve stays close to its share of the straight polyline. The score's
hat (w0-w1-w2) is a low corner; a curve can rise above it only by the length the other segments can lend. The point
of the hat here is as high as K1 allows (TIP below), and no higher: the meter was not changed and the torch's timing
was not shaped to fool it.

Everything is in frame pixels of the held scene (960 x 540) at scale 1; other shots scale and turn it."""
import math, functools
import numpy as np
import stage2 as S

W, H = 960, 540
WAY = [(x * W, y * H) for x, y in S.PATH]
C0 = (sum(p[0] for p in WAY) / len(WAY), sum(p[1] for p in WAY) / len(WAY))

TIP = 10.0          # how far the hat's front edge runs on past w1 to the point (px)
BRIM_F = 21.0       # the brim ahead of the cone (px from w0)
NAPE = 16.0         # how far the back of the head swells behind the brim (px)
BODY_SWELL = (13.0, -13.0, 12.0, -11.0)   # the back rises and sags between waypoints (px): an eel's undulation, and it keeps
                                      # each segment's share of the whole line close to the score's (K1)
NOTCH = (17.0, 5.0)  # the notch before the upper barb, from w7
HEAD_H = 58.0       # Lavater's shade 2, crown to chin


def _bez(p0, p1, p2, p3, n=24):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def _line(a, b, n=None):
    a, b = np.asarray(a, float), np.asarray(b, float); n = n or max(2, int(math.hypot(*(b - a)) / 1.5) + 2)
    return a + (b - a) * np.linspace(0, 1, n)[:, None]


def _cat(pts, i, n=30):
    """Catmull-Rom between pts[i] and pts[i+1] (centripetal enough for these gentle points)"""
    P = np.asarray(pts, float)
    p0 = P[i - 1] if i > 0 else 2 * P[i] - P[i + 1]
    p3 = P[i + 2] if i + 2 < len(P) else 2 * P[i + 1] - P[i]
    p1, p2 = P[i], P[i + 1]
    t = np.linspace(0, 1, n)[:, None]
    return .5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3)


def _swell(seg, amp):
    """lift a segment's middle by amp px (perpendicular, upward), ends fixed"""
    if not amp: return seg
    d = seg[-1] - seg[0]; nrm = np.array([d[1], -d[0]]) / (np.hypot(*d) + 1e-9)
    if nrm[1] > 0: nrm = -nrm                       # positive amp: upward
    u = np.linspace(0, 1, len(seg))[:, None]
    return seg + nrm * amp * np.sin(np.pi * u)


@functools.lru_cache(None)
def geometry(tip=TIP, swell=BODY_SWELL, brim_f=BRIM_F, nape=NAPE, notch_d=NOTCH):
    """the line. Returns dict: segs (8 arrays, segment k from w_k to w_k+1), top (the whole top line), lower (from w8
    back to w0), hat (cone polygon), brim (y of the brim line as a function of x: two points), keys"""
    w = [np.asarray(p, float) for p in WAY]
    # --- the hat: the brim from w0, the cone's front edge through w1 to the point, its back edge down, the brim to w2
    brim = lambda x: w[0][1] + (w[2][1] - w[0][1]) * (x - w[0][0]) / (w[2][0] - w[0][0])
    fx = w[0][0] + brim_f; F_ = np.array([fx, brim(fx) - 1.0])                  # where the cone stands on the brim
    dr = (w[1] - F_) / np.hypot(*(w[1] - F_))
    T = w[1] + dr * tip                                                      # the point
    bx = w[2][0] - 9.0; B_ = np.array([bx, brim(bx) - 1.0])                  # the cone's back foot
    seg0 = np.vstack([_line(w[0], F_), _line(F_, w[1])[1:]])
    seg1 = np.vstack([_line(w[1], T), _line(T, B_)[1:], _line(B_, w[2])[1:]])
    # --- the back of the head, the nape, down to the back at w3
    a = w[2] + [0.6, 4.0]
    seg2 = np.vstack([_line(w[2], a), _bez(a, a + [11 + nape, 3 - nape * .3], (w[3][0] - 24 + nape, w[3][1] - 10 - nape * .6), (w[3][0] - 17, w[3][1] - 3.5))[1:],
                      _bez((w[3][0] - 17, w[3][1] - 3.5), (w[3][0] - 11, w[3][1] - .5), (w[3][0] - 5, w[3][1]), w[3])[1:]])
    # --- the back: a smooth curve through w3..w7, then the tail to a notch and up the upper barb to w8
    back = [w[3], w[4], w[5], w[6], w[7]]
    segs = [seg0, seg1, seg2]
    for i in range(4): segs.append(_swell(_cat(back, i), swell[i]))
    notch = w[7] + list(notch_d)
    seg7 = np.vstack([_bez(w[7], w[7] + [5, -.5], notch + [-5, -1.0], notch, 16), _line(notch, w[8])[1:]])
    segs.append(seg7)
    top = np.vstack([segs[0]] + [s[1:] for s in segs[1:]])
    # --- the lower outline, from w8 back to w0: the barbs, the belly, the chin, the profile
    E_ = notch + [3.0, 5.0]                                                  # the tail's end, where the barbs spring
    barbs = [w[8], E_ + [1.5, 1.0], E_ + [23.0, -1.5], E_ + [3.5, 4.5], E_ + [15.0, 17.0], E_ + [-1.0, 6.5]]
    keys = dict(w=w, F=F_, T=T, B=B_, notch=notch, E=E_)
    return dict(segs=segs, top=top, barbs=np.asarray(barbs), keys=keys, brim=brim)


def arclen(p):
    d = np.hypot(*np.diff(p, axis=0).T); return np.r_[0, np.cumsum(d)]


def seg_lengths(g=None):
    g = g or geometry(); return [float(arclen(s)[-1]) for s in g['segs']]


def chord_lengths():
    return [math.hypot(WAY[k + 1][0] - WAY[k][0], WAY[k + 1][1] - WAY[k][1]) for k in range(8)]


def point_at(p, L, s):
    s = min(max(s, 0.0), L[-1]); i = min(int(np.searchsorted(L, s, 'right')) - 1, len(p) - 2)
    f = (s - L[i]) / max(1e-9, L[i + 1] - L[i]); return p[i] + (p[i + 1] - p[i]) * f, i


def upto(p, L, s):
    """the polyline p up to arc length s"""
    if s <= 0: return p[:1]
    q, i = point_at(p, L, s); return np.vstack([p[:i + 1], q[None]])


# ------------------------------------------------------------------ the torch's clock (the score's waypoint times)
@functools.lru_cache(None)
def _top_cum():
    g = geometry(); top = g['top']; L = arclen(top)
    ends = np.cumsum([0.0] + seg_lengths(g)); return top, L, ends


def torch_s(t):
    """arc length of the cut at time t: at waypoint k exactly at the score's WAY_T[k], even speed between"""
    top, L, ends = _top_cum()
    if t <= S.WAY_T[0]: return 0.0
    if t >= S.WAY_T[-1]: return float(L[-1])
    k = min(int((t - S.WAY_T[0]) / 1.25), 7); f = (t - S.WAY_T[k]) / (S.WAY_T[k + 1] - S.WAY_T[k])
    return float(ends[k] + f * (ends[k + 1] - ends[k]))


def torch_xy(t):
    top, L, _ = _top_cum(); return tuple(point_at(top, L, torch_s(t))[0])


def kerf_pts(t):
    top, L, _ = _top_cum(); return upto(top, L, torch_s(t))
