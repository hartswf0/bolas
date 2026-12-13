"""Kingdom V · measurement of the held scene from each film's own label masks and its own audio.
Sound primitives are shared with PAE-10 (paeleo/two-holes/tools/common.py).

Label mask (uint8, H x W or any integer downscale), handed over with every frame of the held scene:
  1 the Blowout Preventer (body)   2 its left ram   3 its right ram   4 the flow in the line (only while it flows)
  5 the pump's head                6 the seep (the black ground, only where it is)   7 the feeder   8 the stick (while in hand)
  20 + i  stove i (i = 0..11; 26 is the hand-fed seventh)
  40 + i  the fire of stove i: the visible flame or lit door, only while lit; its AREA is its strength
Unlabelled pixels are 0.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, '..', '..', 'two-holes', 'tools')))
import common as C                                   # noqa: E402
FPS = 24
PREVENTER, RAM_L, RAM_R, FLOW, PUMP, SEEP, FEEDER, STICK, STOVE, FIRE = 1, 2, 3, 4, 5, 6, 7, 8, 20, 40

def score(): return json.load(open(os.path.join(ROOT, 'score', 'kingdom-v-score.json')))
def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)
def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 2: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), l=float(xs.min() / wl), r=float(xs.max() / wl),
                top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)), frac=float(len(xs) / (wl * hl)))
def _overlap(a, b, pad=0.0):
    return bool(a and b and a['l'] - pad <= b['r'] and b['l'] - pad <= a['r'] and a['top'] - pad <= b['bot'] and b['top'] - pad <= a['bot'])

def sound_report(sc, wav_or_film):
    """K5. Every pump stroke, ram blow and stick is heard (onset within ±80 ms, >= 3x local median); once the line is
    shut the pump is never heard again on its grid (18..29: < 0.5 of the median stroke)."""
    x = C.read_audio(wav_or_film); fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / C.SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    names = [f'pump_{k + 1}' for k in range(len(sc['pump']))] + [f'ram_{k + 1}' for k in range(len(sc['rams']))] + [f'stick_{k + 1}' for k in range(len(sc['sticks']))]
    hits = []
    for name in names:
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    ref = float(np.median([strength(t)[0] for t in sc['pump']]))
    grid = [dict(t=t, peak_vs_median_stroke=round(strength(t, .1)[0] / max(ref, 1e-6), 3)) for t in sc['silent_grid']]
    for g in grid: g['ok'] = g['peak_vs_median_stroke'] < 0.5
    return dict(ok=all(h['ok'] for h in hits) and all(g['ok'] for g in grid), onsets=hits, pump_never_again=grid)

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []
    def frame(self, f, lab):
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl)
        r = dict(f=f, t=round(f / FPS, 4))
        for k, v in dict(prev=PREVENTER, raml=RAM_L, ramr=RAM_R, flow=FLOW, pump=PUMP, seep=SEEP, feeder=FEEDER, stick=STICK).items(): r[k] = B(lab == v)
        r['stoves'] = [B(lab == STOVE + i) for i in range(12)]; r['fires'] = [B(lab == FIRE + i) for i in range(12)]
        self.rows.append(r)

    def report(self, sound=None):
        sc = self.sc; R = self.rows; t = np.array([r['t'] for r in R]); H = sc['hand']
        win = lambda a, b: (t >= a) & (t < b)
        def ok_t(what, found):
            want = ev(sc, what); return dict(what=what, t=want, found_at=None if found is None else round(found, 4),
                                             dt=None if found is None else round(found - want, 3), ok=found is not None and abs(found - want) <= .25)
        E = []
        pb = np.array([(r['pump'] or {}).get('bot', np.nan) for r in R])
        for k, s in enumerate(sc['pump']):
            m = win(s - .4, s + .4) & ~np.isnan(pb); E.append(ok_t(f'pump_{k + 1}', float(t[m][np.argmax(pb[m])]) if m.any() else None))
        G = np.array([(r['ramr']['l'] - r['raml']['r']) if r['raml'] and r['ramr'] else np.nan for r in R])
        g0 = np.nanmedian(G[t < 14]) if np.any(~np.isnan(G[t < 14])) else np.nan
        Gn = G / g0 if g0 and g0 > 0 else G * np.nan
        for k, s in enumerate(sc['rams']):
            thr = 1 - (k + .5) / len(sc['rams'])
            E.append(ok_t(f'ram_{k + 1}', next((float(tt) for tt, g in zip(t, Gn) if tt > 14 and g <= thr), None)))
        for k, s in enumerate(sc['sticks']):
            m = [r['t'] for r in R if r['stick'] and s - 1.0 <= r['t'] <= s + .5]
            E.append(ok_t(f'stick_{k + 1}', m[-1] + 1 / FPS if m else None))
        fl = [r['t'] for r in R if r['flow']]; E.append(ok_t('flow_stops', fl[-1] + 1 / FPS if fl else None))
        outs = {}
        for i in sc['order']:
            lit = [r['t'] for r in R if r['fires'][i] and r['t'] > 15]
            outs[i] = lit[-1] + 1 / FPS if lit else None; E.append(ok_t(f'out_{i}', outs[i]))
        E.append(ok_t('seep_appears', next((r['t'] for r in R if r['seep']), None)))
        K1 = dict(ok=all(e['ok'] for e in E), events=E)

        # K2 the line's grip: line-fed fires flare with the pump; the hand-fed one keeps its own time
        lo, hi = sc['flare']; P = np.array([any(s + lo <= x < s + hi for s in sc['pump']) for x in t], float)
        A = np.array([[(r['fires'][i] or {}).get('n', 0) for i in range(12)] for r in R], float)
        def corr(a, b): return 0.0 if a.std() < 1e-6 or b.std() < 1e-6 else float(np.corrcoef(a, b)[0, 1])
        bef = win(0.5, 14.5)
        c = [round(corr(A[bef, i], P[bef]), 3) for i in range(12)]
        alive = round(float((A[:, H] > 0).mean()), 3)
        K2 = dict(ok=min(x for i, x in enumerate(c) if i != H) >= .6 and c[H] < .3 and alive >= .95, follow_the_pump=c, hand_fed_alive=alive)

        # K3 the shut: no flow; the line-fed fires go out far end first and stay out; the hand-fed one burns on; rams shut
        flow_after = round(float(np.mean([bool(r['flow']) for r in R if r['t'] >= 17.8])), 3)
        seq = [outs[i] for i in sc['order']]
        ordered = all(a is not None for a in seq) and all(b > a for a, b in zip(seq, seq[1:]))
        relit = {i: round(float((A[t >= (outs[i] or 99) + .1, i] > 0).mean()) if (t >= (outs[i] or 99) + .1).any() else 0.0, 3) for i in sc['order']}
        hand_after = round(float((A[t >= 17.6, H] > 0).mean()), 3); last_lit = bool(A[-1, H] > 0)
        shut = round(float(np.nanmax(Gn[t >= 17.8])), 3) if np.any(~np.isnan(Gn[t >= 17.8])) else None
        K3 = dict(ok=flow_after == 0 and ordered and max(relit.values()) <= .02 and hand_after >= .95 and last_lit and shut is not None and shut <= .1,
                  flow_after_shut=flow_after, out_far_end_first=ordered, relit_after_out=relit, hand_fed_after=hand_after,
                  hand_fed_lit_at_end=last_lit, ram_gap_after=shut)

        # K4 elsewhere: the pressure comes up away from the preventer, and spreads
        S = [r['seep'] for r in R]; sp = np.array([s is not None for s in S])
        n_at = lambda tt: next(((s or {}).get('n', 0) for r, s in zip(R, S) if r['t'] >= tt), 0)
        grow = n_at(29.5) / max(1, n_at(23.0))
        apart = not any(_overlap(r['seep'], r[k], .02) for r in R for k in ('prev', 'raml', 'ramr'))
        K4 = dict(ok=not sp[t < 21.5].any() and sp[win(22.5, 30)].mean() >= .95 and grow >= 3 and apart,
                  absent_before=not bool(sp[t < 21.5].any()), present_after=round(float(sp[win(22.5, 30)].mean()), 3),
                  growth=round(grow, 2), away_from_preventer=apart)
        out = dict(measured_frames=len(R), K1=K1, K2=K2, K3=K3, K4=K4)
        if sound is not None: out['K5'] = sound
        out['all_ok'] = bool(all(out[k]['ok'] for k in ('K1', 'K2', 'K3', 'K4') + (('K5',) if sound is not None else ())))
        return out
