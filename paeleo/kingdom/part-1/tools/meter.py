"""Kingdom I · measurement of the held scene from each film's own label masks and its own audio.
Sound primitives are shared with PAE-10 (paeleo/two-holes/tools/common.py).

Label mask (uint8, H x W or any integer downscale), handed over with every frame of the held scene:
  2 the truck   3 the thieves (their shadows)   4 the headlight beam (only where it falls on the hill and figures)
  6 the new figure (the one too big to carry)
  10 + i  iron figure i (i = 0..5; 10 is Adam; 13 is the one taken, while he is visible)
  20 + i  the lit part of figure i (only while the beam is on it)
Unlabelled pixels are 0.
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, '..', '..', 'two-holes', 'tools')))
import common as C                                   # noqa: E402
FPS = 24
TRUCK, THIEVES, BEAM, NEW, FIG, LIT = 2, 3, 4, 6, 10, 20

def score(): return json.load(open(os.path.join(ROOT, 'score', 'kingdom-i-score.json')))
def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)
def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 2: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), l=float(xs.min() / wl), r=float(xs.max() / wl),
                top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)))

def sound_report(sc, wav_or_film):
    """K5. The slam, the answer, the hang-up and the four bolts are onsets. The two rings are heard (380-520 Hz at least
    8 dB over the pause between them); the dial tone is heard after the bolts (330-460 Hz, 28.3-30, at least 8 dB over the quiet before the rings)."""
    x = C.read_audio(wav_or_film); fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / C.SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    hits = []
    for name in ['slam', 'answered', 'hung_up'] + [f'bolt_{k + 1}' for k in range(len(sc['bolts']))]:
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    from scipy.signal import butter, sosfilt
    band = lambda lo, hi: sosfilt(butter(4, [lo, hi], 'bandpass', fs=C.SR, output='sos'), x)
    db = lambda y, a, b: 10 * math.log10(float(np.mean(y[int(a * C.SR):int(b * C.SR)] ** 2)) + 1e-12)
    rb = band(380, 520); ring = min(db(rb, a + .1, b - .1) for a, b in sc['rings']) - db(rb, 17.6, 18.9)
    dt = band(330, 460); dial = db(dt, 28.3, 30.0) - db(dt, 14.5, 15.8)
    return dict(ok=all(h['ok'] for h in hits) and ring >= 8 and dial >= 8, onsets=hits, ring_db=round(ring, 1), dial_tone_db=round(dial, 1))

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []
    def frame(self, f, lab):
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl)
        r = dict(f=f, t=round(f / FPS, 4), truck=B(lab == TRUCK), thieves=B(lab == THIEVES), beam=B(lab == BEAM), new=B(lab == NEW))
        r['figs'] = [B((lab == FIG + i) | (lab == LIT + i)) for i in range(6)]; r['lit'] = [bool((lab == LIT + i).sum() >= 2) for i in range(6)]
        self.rows.append(r)

    def report(self, sound=None):
        sc = self.sc; R = self.rows; t = np.array([r['t'] for r in R]); T3 = sc['taken']
        win = lambda a, b: (t >= a) & (t < b)
        def ok_t(what, found):
            want = ev(sc, what); return dict(what=what, t=want, found_at=None if found is None else round(found, 4),
                                             dt=None if found is None else round(found - want, 3), ok=found is not None and abs(found - want) <= .25)
        E = []
        for k, s in enumerate(sc['sweeps']):
            E.append(ok_t(f'sweep_{k + 1}', next((r['t'] for r in R if s - .3 <= r['t'] <= s + .5 and r['beam']), None)))
        tx = np.array([(r['truck'] or {}).get('cx', np.nan) for r in R])
        stop = None
        for k in range(len(R)):
            if t[k] > 7 and not np.isnan(tx[k]):
                j = min(len(R) - 1, k + 6)
                if not np.isnan(tx[j]) and abs(tx[j] - tx[k]) < .002: stop = float(t[k]); break
        E.append(ok_t('truck_stops', stop))
        tr = [r['t'] for r in R if r['truck']]; E.append(ok_t('truck_gone', tr[-1] + 1 / FPS if tr else None))
        b3 = np.array([(r['figs'][T3] or {}).get('bot', np.nan) for r in R]); base3 = np.nanmedian(b3[t < 8]) if (t < 8).any() else np.nan
        E.append(ok_t('lifted', next((float(tt) for tt, b in zip(t, b3) if tt > 7 and not np.isnan(b) and b < base3 - .01), None)))
        f3 = [r['t'] for r in R if r['figs'][T3]]; E.append(ok_t('into_the_truck', f3[-1] + 1 / FPS if f3 else None))
        E.append(ok_t('rises', next((r['t'] for r in R if r['new']), None)))
        K1 = dict(ok=all(e['ok'] for e in E), events=E)

        # K2 seen: every sweep lights every figure standing there, left to right
        allseen, ordered = [], []
        for s in sc['sweeps']:
            rows = [r for r in R if s <= r['t'] < s + sc['sweep_d'] + .1]
            present = [i for i in range(6) if all(r['figs'][i] for r in rows)]
            first = {i: next((r['t'] for r in rows if r['lit'][i]), None) for i in present}
            allseen.append(all(v is not None for v in first.values()))
            xs = {i: np.median([r['figs'][i]['cx'] for r in rows]) for i in present}
            seq = [i for i in sorted(present, key=lambda i: xs[i]) if first[i] is not None]
            ordered.append(all(first[a] <= first[b] for a, b in zip(seq, seq[1:])))
        K2 = dict(ok=np.mean(allseen) >= .9 and np.mean(ordered) >= .9, every_figure_seen=round(float(np.mean(allseen)), 3), left_to_right=round(float(np.mean(ordered)), 3))

        # K3 the theft, Adam, the empty place
        gone3 = not any(r['figs'][T3] for r in R if r['t'] >= 12.0)
        others = {i: round(float(np.mean([bool(r['figs'][i]) for r in R])), 3) for i in range(6) if i != T3}
        ax = np.array([(r['figs'][0] or {}).get('cx', np.nan) for r in R]); ay = np.array([(r['figs'][0] or {}).get('cy', np.nan) for r in R])
        drift = float(np.nanmax(np.hypot(ax - np.nanmedian(ax), ay - np.nanmedian(ay))))
        g = np.nanmedian([(r['figs'][T3] or {}).get('cx', np.nan) for r in R if r['t'] < 8]); gw = .03
        crossed = []
        for s in sc['sweeps']:
            if not (12.5 <= s <= 25.4): continue
            rows = [r for r in R if s <= r['t'] < s + sc['sweep_d'] + .1]
            crossed.append(any(r['beam'] and r['beam']['l'] <= g <= r['beam']['r'] for r in rows))
        empty = not any(any(f and abs(f['cx'] - g) < gw for f in r['figs']) or (r['new'] and 12.5 <= r['t'] < 25.4) for r in R if 12.5 <= r['t'] < 25.4)
        K3 = dict(ok=gone3 and min(others.values()) >= .99 and drift <= .005 and np.mean(crossed) >= .9 and empty,
                  taken_stays_gone=gone3, others_present=others, adam_never_moves=round(drift, 4),
                  light_crosses_the_empty_place=round(float(np.mean(crossed)), 3), place_stays_empty=empty)

        # K4 too big to carry
        h3 = np.nanmedian([(r['figs'][T3]['bot'] - r['figs'][T3]['top']) for r in R if r['figs'][T3] and r['t'] < 8])
        nb = R[-1]['new']; npres = np.array([bool(r['new']) for r in R])
        tall = (nb['bot'] - nb['top']) / h3 if nb else 0.0
        K4 = dict(ok=not npres[t < 25.4].any() and npres[t >= 28.6].mean() >= .95 and tall >= 2.0 and bool(nb and abs(nb['bot'] - base3) <= .02 and abs(nb['cx'] - g) <= .04)
                  and not any(r['truck'] for r in R if r['t'] >= 14.2),
                  new_absent_before=not bool(npres[t < 25.4].any()), new_present_after=round(float(npres[t >= 28.6].mean()), 3),
                  times_the_taken_height=round(tall, 2), stands_in_the_empty_place=bool(nb and abs(nb['cx'] - g) <= .04), on_the_ground=bool(nb and abs(nb['bot'] - base3) <= .02))
        out = dict(measured_frames=len(R), K1=K1, K2=K2, K3=K3, K4=K4)
        if sound is not None: out['K5'] = sound
        out['all_ok'] = bool(all(out[k]['ok'] for k in ('K1', 'K2', 'K3', 'K4') + (('K5',) if sound is not None else ())))
        return out
