"""Kingdom Prologue · measurement of the held scene from the film's own label masks and its own audio.
Sound primitives are shared with PAE-10 (paeleo/two-holes/tools/common.py).

Label mask (uint8, H x W or any integer downscale), handed over with every frame of the held scene:
  1 the crest (the spot height: its dot and its figure 997)   2 the road (trail, then road; its whole visible surface)
  3 the lot line (the surveyor's straight line, and its stakes)   4 the cars (every vehicle on the road)
  20 + k  the visible part of contour ring k (k = 0 lowest .. 5 highest)
Precedence where they overlap: lot line > crest > cars > road > rings. Unlabelled pixels are 0.
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, '..', '..', 'two-holes', 'tools')))
import common as C                                   # noqa: E402
FPS = 24
CREST, ROAD, LOT, CARS, RING = 1, 2, 3, 4, 20
GATE = 0.05                                          # where cars are counted as they come on (fraction of width)

def score(): return json.load(open(os.path.join(ROOT, 'score', 'kingdom-p-score.json')))
def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)
def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 2: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), l=float(xs.min() / wl), r=float(xs.max() / wl),
                top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)))

def sound_report(sc, wav_or_film):
    """K5. The four widenings and the staking are blows (onsets at least 3x the local median flux).
    The river is heard: traffic hum (60-300 Hz) rises at least 2 dB with every widening's era, at least 7 dB over all four,
    and is at least 3 dB above the quiet before the first car."""
    x = C.read_audio(wav_or_film); fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / C.SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    hits = []
    for name in [f'widen_{k + 1}' for k in range(len(sc['widen']))] + ['staked']:
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    from scipy.signal import butter, sosfilt
    hb = sosfilt(butter(4, [60, 300], 'bandpass', fs=C.SR, output='sos'), x)
    db = lambda a, b: 10 * math.log10(float(np.mean(hb[int(a * C.SR):int(b * C.SR)] ** 2)) + 1e-12)
    W = sc['widen']; eras = [(W[0] + 1.5, W[1] - .2), (W[1] + .5, W[2] - .2), (W[2] + .5, W[3] - .2), (W[3] + .5, sc['lot'][0] - .2)]
    lv = [db(a, b) for a, b in eras]; quiet = db(sc['rings'][-1] + 1.0, W[0] - .2)
    steps = [b - a for a, b in zip(lv, lv[1:])]
    ok = all(h['ok'] for h in hits) and min(steps) >= 2.0 and lv[-1] - lv[0] >= 7.0 and lv[0] - quiet >= 3.0
    return dict(ok=bool(ok), onsets=hits, hum_db_by_era=[round(v, 1) for v in lv], hum_steps_db=[round(v, 1) for v in steps],
                hum_over_quiet_db=round(lv[0] - quiet, 1))

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []; self._prev = None
    def frame(self, f, lab):
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl)
        road = (lab == ROAD) | (lab == CARS); cars = lab == CARS
        cols = road.any(axis=0); top = None
        if cols.sum() >= wl * .5: top = float(np.median(np.argmax(road[:, cols], axis=0)) / hl)
        hist = cars.sum(axis=0).astype(float); shift = None
        if self._prev is not None and hist.sum() > 0 and self._prev.sum() > 0:
            best = max(range(-8, 9), key=lambda s: float(np.dot(np.roll(self._prev, s), hist)))
            shift = best / wl
        self._prev = hist
        g = int(GATE * wl); gate = bool(cars[:, max(0, g - 1):g + 1].any())
        ys = np.nonzero(cars)[0] / hl
        on_road = None if top is None or len(ys) == 0 else float(np.mean(ys >= top - .01))
        r = dict(f=f, t=round(f / FPS, 4), crest=B(lab == CREST), lot=B(lab == LOT), road_top=top, gate=gate, car_shift=shift, on_road=on_road,
                 rings=[int((lab == RING + k).sum()) for k in range(6)], n=hl * wl)
        if r['lot']:
            yy, xx = np.nonzero(lab == LOT); A = np.vstack([xx / wl, np.ones(len(xx))]).T
            sol, res, *_ = np.linalg.lstsq(A, yy / hl, rcond=None); r['lot']['resid'] = float(np.sqrt(np.mean((A @ sol - yy / hl) ** 2)))
        self.rows.append(r)

    def report(self, sound=None):
        sc = self.sc; R = self.rows; t = np.array([r['t'] for r in R]); W = sc['widen']
        def ok_t(what, found):
            want = ev(sc, what); return dict(what=what, t=want, found_at=None if found is None else round(found, 4),
                                             dt=None if found is None else round(found - want, 3), ok=found is not None and abs(found - want) <= .25)
        E = []
        for k in range(6):
            full = max(r['rings'][k] for r in R) or 1
            E.append(ok_t(f'ring_{k + 1}', next((r['t'] for r in R if r['rings'][k] >= .03 * full), None)))
        E.append(ok_t('crest', next((r['t'] for r in R if r['crest']), None)))
        E.append(ok_t('trail', next((r['t'] for r in R if r['road_top'] is not None), None)))
        top = np.array([np.nan if r['road_top'] is None else r['road_top'] for r in R])
        runs, last = [], -99                           # the blows: where the road's top edge climbs (y falls) by steps
        for k in range(1, len(R)):
            if not np.isnan(top[k]) and not np.isnan(top[k - 1]) and top[k] < top[k - 1] - .004:
                if k - last > 12: runs.append(float(t[k]))
                last = k
        for k in range(len(W)): E.append(ok_t(f'widen_{k + 1}', runs[k] if k < len(runs) else None))
        E.append(ok_t('river_begins', next((r['t'] for r in R if r['gate'] or (r['on_road'] is not None and r['on_road'] > 0)), None)))
        lf = max((r['lot']['n'] for r in R if r['lot']), default=0)
        E.append(ok_t('staked', next((r['t'] for r in R if r['lot'] and r['lot']['n'] >= .95 * lf), None) if lf else None))
        K1 = dict(ok=all(e['ok'] for e in E) and len(runs) == len(W), events=E, climbs_found=len(runs))

        # K2 the road takes the foot of the hill, never the top
        at = lambda tt: R[int(np.argmin(np.abs(t - tt)))]
        v = top[~np.isnan(top)]; mono = bool(np.all(np.diff(v) <= .003))
        r0 = at(W[0] - .5)['rings'][0]; r0e = R[-1]['rings'][0]
        r1 = at(W[3] - .5)['rings'][1]; r1e = R[-1]['rings'][1]
        upper = [max(abs(at(tt)['rings'][k] - at(sc['rings'][-1] + 1.0)['rings'][k]) / max(1, at(sc['rings'][-1] + 1.0)['rings'][k])
                     for tt in np.arange(sc['rings'][-1] + 1.0, sc['lot'][0] - .1, .5)) for k in range(2, 6)]
        K2 = dict(ok=mono and r0e <= .9 * r0 and r1e <= .97 * r1 and max(upper) <= .05,
                  road_only_climbs=mono, lowest_ring_left=round(r0e / max(1, r0), 3), second_ring_left=round(r1e / max(1, r1), 3),
                  upper_rings_max_change=[round(u, 3) for u in upper])

        # K3 the river runs: cars come on faster with every widening, left to right, on the road
        edges = [float(t[k]) for k in range(1, len(R)) if R[k]['gate'] and not R[k - 1]['gate']]
        win = [(W[0] + .5, W[1] + .5), (W[1] + .5, W[2] + .5), (W[2] + .5, W[3] + .5), (W[3] + .5, sc['duration'])]
        rate = [sum(a <= e < b for e in edges) / (b - a) for a, b in win]
        sh = [r['car_shift'] for r in R if r['car_shift'] is not None]; onr = [r['on_road'] for r in R if r['on_road'] is not None]
        K3 = dict(ok=all(b >= 1.5 * a for a, b in zip(rate, rate[1:])) and rate[0] > 0 and bool(sh) and np.median(sh) > 0 and (np.mean(sh) > 0)
                  and bool(onr) and np.mean(onr) >= .98,
                  cars_per_second_by_era=[round(x, 2) for x in rate], left_to_right=round(float(np.mean(np.array(sh) > 0)), 3) if sh else None,
                  on_the_road=round(float(np.mean(onr)), 3) if onr else None)

        # K4 the crest holds; the hill becomes a lot
        cr = [(r['crest']['cx'], r['crest']['cy']) for r in R if r['crest'] and r['t'] >= sc['rings'][-1] + .7]
        drift = float(np.max(np.hypot(*(np.array(cr) - np.median(cr, axis=0)).T))) if cr else 1.0
        cp = np.mean([bool(r['crest']) for r in R if r['t'] >= ev(sc, 'crest') + .3])
        lpres = np.array([bool(r['lot']) for r in R]); lt = R[-1]['lot']
        K4 = dict(ok=drift <= .005 and cp >= .99 and not lpres[t < sc['lot'][0] - .1].any() and lpres[t >= sc['lot'][1]].mean() >= .99
                  and bool(lt) and lt['r'] - lt['l'] >= .5 and lt['resid'] <= .01,
                  crest_drift=round(drift, 4), crest_present=round(float(cp), 3), lot_absent_before=not bool(lpres[t < sc['lot'][0] - .1].any()),
                  lot_present_after=round(float(lpres[t >= sc['lot'][1]].mean()), 3), lot_span=round(lt['r'] - lt['l'], 3) if lt else 0,
                  lot_straight=round(lt['resid'], 4) if lt else None)
        out = dict(measured_frames=len(R), K1=K1, K2=K2, K3=K3, K4=K4)
        if sound is not None: out['K5'] = sound
        out['all_ok'] = bool(all(out[k]['ok'] for k in ('K1', 'K2', 'K3', 'K4') + (('K5',) if sound is not None else ())))
        return out
