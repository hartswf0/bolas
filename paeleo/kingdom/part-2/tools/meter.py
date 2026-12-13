"""Kingdom II · measurement of the held scene from each film's own label masks and its own audio.
Sound primitives are shared with PAE-10 (paeleo/two-holes/tools/common.py).

Label mask (uint8, H x W or any integer downscale), handed over with every frame of the held scene:
  1 the plate            2 the soapstone line (where it is drawn and not yet cut)    3 the kerf (cut so far, while the piece is in the plate)
  4 the hand (with whatever it holds)   5 the torch flame (only while lit)   6 the freed piece, the Eelman (from the moment it is free)
  7 the eye (the pierced hole)   8 the pole   9 the vulture
The drawn path may be restaged (moved, scaled) but keeps the score's waypoint proportions: the torch reaches waypoint k
when the cut has covered the score's arc fraction waypoint_arc[k] of the whole path.
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, '..', '..', 'two-holes', 'tools')))
import common as C                                   # noqa: E402
FPS = 24
PLATE, DRAWN, KERF, HAND, FLAME, EEL, EYE, POLE, VULTURE = 1, 2, 3, 4, 5, 6, 7, 8, 9

def score(): return json.load(open(os.path.join(ROOT, 'score', 'kingdom-ii-score.json')))
def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)
def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 2: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), l=float(xs.min() / wl), r=float(xs.max() / wl),
                top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)))
def _near(a, b, pad):
    return bool(a and b and a['l'] - pad <= b['r'] and b['l'] - pad <= a['r'] and a['top'] - pad <= b['bot'] and b['top'] - pad <= a['bot'])

def sound_report(sc, wav_or_film):
    """K5. The clang, the pierce and the wings are heard. The torch hisses while it cuts (2-8 kHz at least 10 dB above the
    line's own movement). The line moves in silence: no onset from 17.6 to 23.8 above 0.4 of the clang."""
    x = C.read_audio(wav_or_film); fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / C.SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    hits = []
    for name in ('drops_free', 'eye_pierced', 'vulture_lands'):
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    clang = strength(ev(sc, 'drops_free'))[0]
    m = (ft >= 17.6) & (ft <= 23.8); quiet = float(fl[m].max() / max(clang, 1e-6)) if m.any() else 0.0
    from scipy.signal import butter, sosfilt
    hb = sosfilt(butter(4, [2000, 8000], 'bandpass', fs=C.SR, output='sos'), x)
    db = lambda a, b: 10 * math.log10(float(np.mean(hb[int(a * C.SR):int(b * C.SR)] ** 2)) + 1e-12)
    hiss = db(5.5, 14.5) - db(18.0, 24.0)
    return dict(ok=all(h['ok'] for h in hits) and quiet < .4 and hiss >= 10, onsets=hits,
                line_moves_in_silence=dict(max_onset_vs_clang=round(quiet, 3), ok=quiet < .4), hiss_db_over_silence=round(hiss, 1))

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []; self.ref = None
    def frame(self, f, lab):
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl); t = f / FPS
        r = dict(f=f, t=round(t, 4))
        for k, v in dict(plate=PLATE, drawn=DRAWN, kerf=KERF, hand=HAND, flame=FLAME, eel=EEL, eye=EYE, pole=POLE, vulture=VULTURE).items(): r[k] = B(lab == v)
        if self.ref is None and t >= 4.5:                 # the drawing, as drawn, before the torch touches it
            ys, xs = np.nonzero((lab == DRAWN) | (lab == KERF)); self.ref = np.stack([xs / wl * 16 / 9, ys / hl], 1) if len(xs) else None
        def dist(b):
            if not b or self.ref is None: return None
            return float(np.min(np.hypot(self.ref[:, 0] - b['cx'] * 16 / 9, self.ref[:, 1] - b['cy'])))
        r['flame_to_drawing'] = dist(r['flame']); r['eel_to_drawing'] = dist(r['eel'])
        self.rows.append(r)

    def report(self, sound=None):
        sc = self.sc; R = self.rows; t = np.array([r['t'] for r in R])
        win = lambda a, b: (t >= a) & (t < b)
        def ok_t(what, found):
            want = ev(sc, what); return dict(what=what, t=want, found_at=None if found is None else round(found, 4),
                                             dt=None if found is None else round(found - want, 3), ok=found is not None and abs(found - want) <= .25)
        n = lambda r, k: (r[k] or {}).get('n', 0)
        E = []
        nd = np.array([n(r, 'drawn') for r in R], float); ref_n = max(1.0, float(nd[win(4.4, 4.9)].max()) if win(4.4, 4.9).any() else 1.0)
        E.append(ok_t('drawn', next((r['t'] for r, v in zip(R, nd) if v >= .97 * ref_n), None)))
        E.append(ok_t('torch_on', next((r['t'] for r in R if r['flame'] and r['t'] > 3), None)))
        kn = np.array([n(r, 'kerf') for r in R], float); kfull = float(np.max(kn[win(14.6, 15.4)])) if win(14.6, 15.4).any() else 0.0
        for k, a in enumerate(sc['waypoint_arc']):
            if k == 0: E.append(ok_t('torch_at_0', next((r['t'] for r in R if r['flame'] and r['t'] > 3), None))); continue
            E.append(ok_t(f'torch_at_{k}', next((float(tt) for tt, v in zip(t, kn) if tt > 5 and kfull and v >= a * kfull * .98), None)))
        fl = [r['t'] for r in R if r['flame'] and 13.5 <= r['t'] <= 15.4]; E.append(ok_t('torch_off', fl[-1] + 1 / FPS if fl else None))
        E.append(ok_t('drops_free', next((r['t'] for r in R if r['eel']), None)))
        E.append(ok_t('eye_pierced', next((r['t'] for r in R if r['eye']), None)))
        hd = [r['t'] for r in R if r['hand']]; E.append(ok_t('hand_gone', hd[-1] + 1 / FPS if hd else None))
        ex = np.array([(r['eel'] or {}).get('cx', np.nan) for r in R]); ey = np.array([(r['eel'] or {}).get('cy', np.nan) for r in R])
        still = win(16.6, 17.5) & ~np.isnan(ex); c0 = (np.median(ex[still]), np.median(ey[still])) if still.any() else (np.nan, np.nan)
        mv = np.hypot(ex - c0[0], ey - c0[1])
        E.append(ok_t('first_move', next((float(tt) for tt, d in zip(t, mv) if tt > 16.6 and d > .006), None)))
        pl = [r['plate'] for r in R if r['plate']]; P = dict(l=np.median([b['l'] for b in pl]), r=np.median([b['r'] for b in pl]),
                                                            top=np.median([b['top'] for b in pl]), bot=np.median([b['bot'] for b in pl])) if pl else None
        off = np.array([bool(P and r['eel'] and not (P['l'] <= r['eel']['cx'] <= P['r'] and P['top'] <= r['eel']['cy'] <= P['bot'])) for r in R])
        E.append(ok_t('off_plate', next((float(tt) for tt, o in zip(t, off) if tt > 16 and o), None)))
        vy = np.array([(r['vulture'] or {}).get('cy', np.nan) for r in R]); vx = np.array([(r['vulture'] or {}).get('cx', np.nan) for r in R])
        land = None
        for k in range(len(R)):
            if t[k] < 23 or np.isnan(vy[k]): continue
            rest = slice(k, len(R))
            if np.nanmax(np.hypot(vx[rest] - vx[k], vy[rest] - vy[k])) < .012: land = float(t[k]); break
        E.append(ok_t('vulture_lands', land))
        K1 = dict(ok=all(e['ok'] for e in E), events=E)

        cut = [r for r in R if 5.2 <= r['t'] <= 14.8]
        follow = float(np.mean([r['flame_to_drawing'] is not None and r['flame_to_drawing'] <= .02 for r in cut])) if cut else 0.0
        mono = float(np.mean(np.diff(kn[win(5.0, 15.0)]) >= -2)) if win(5.0, 15.0).sum() > 2 else 0.0
        K2 = dict(ok=follow >= .95 and mono >= .98, torch_on_the_drawing=round(follow, 3), cut_only_grows=round(mono, 3))

        hand_after = any(r['hand'] for r in R if r['t'] >= 16.6)
        still_before = float(np.nanmax(mv[win(16.6, 17.9)])) if win(16.6, 17.9).any() else 1.0
        path = float(np.nansum(np.hypot(np.diff(ex[win(18, 24)]), np.diff(ey[win(18, 24)]))))
        offp = float(off[win(21.5, 30)].mean())
        far = [r['eel_to_drawing'] for r in R if 21.5 <= r['t'] <= 30]
        away = float(np.mean([d is not None and d >= .06 for d in far])) if far else 0.0
        K3 = dict(ok=not hand_after and still_before <= .006 and path >= .3 and offp >= .95 and away >= .9,
                  hand_after_16_6=hand_after, still_before_it_moves=round(still_before, 4), moved_by_itself=round(path, 3),
                  off_the_plate=round(offp, 3), away_from_its_drawing=round(away, 3))

        eyep = np.array([bool(r['eye']) for r in R])
        in_eel = float(np.mean([_near(r['eye'], r['eel'], 0.0) for r in R if r['t'] >= 16.1 and r['eye']])) if eyep[t >= 16.1].any() else 0.0
        vp = np.array([bool(r['vulture']) for r in R])
        on_pole = float(np.mean([_near(r['vulture'], r['pole'], .01) for r in R if r['t'] >= 24.6]))
        meet = bool(_near(R[-1]['eel'], R[-1]['pole'], .12))
        K4 = dict(ok=not eyep[t < 15.9].any() and eyep[t >= 16.1].mean() >= .95 and in_eel >= .95 and not vp[t < 22.9].any() and on_pole >= .95 and meet,
                  eye_after_pierce=round(float(eyep[t >= 16.1].mean()), 3), eye_in_the_eel=round(in_eel, 3), vulture_on_pole=round(on_pole, 3), eel_at_the_pole=meet)
        out = dict(measured_frames=len(R), K1=K1, K2=K2, K3=K3, K4=K4)
        if sound is not None: out['K5'] = sound
        out['all_ok'] = bool(all(out[k]['ok'] for k in ('K1', 'K2', 'K3', 'K4') + (('K5',) if sound is not None else ())))
        return out
