"""Kingdom IV · measurement of the held scene from each film's own label masks and its own audio.
Sound primitives (read_audio, flux, ...) are shared with PAE-10 (paeleo/two-holes/tools/common.py).

Label mask (uint8, H x W or any integer downscale), handed over with every frame of the held scene:
  1 the Superstructure (body, booms)   2 the Idea Transmission Terminus   3 the Super Hoser (head)   4 the spray
  5 the gate (only the open part)      6 the press (the Super Dogmatizer's stamp head)   7 the idea   8 the alarm lamp (only while lit)
  9 Number 13                          20 + k  cover k of the Sewer Brick Road (k = 0..6)
  30 + i  car i (i = 0..11)            50 + i  the lamp of car i (only while lit)
Unlabelled pixels are 0. A part that is off screen or hidden is simply absent.
"""
import json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.abspath(os.path.join(ROOT, '..', '..', 'two-holes', 'tools')))
import common as C                                   # noqa: E402  (sound primitives only)
FPS = 24
SUPER, TERMINUS, HOSER, SPRAY, GATE, PRESS, IDEA, ALARM, N13 = 1, 2, 3, 4, 5, 6, 7, 8, 9
COVER, CAR, LAMP = 20, 30, 50

def score(): return json.load(open(os.path.join(ROOT, 'score', 'kingdom-iv-score.json')))
def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)

def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 3: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), l=float(xs.min() / wl), r=float(xs.max() / wl),
                top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)))
def _overlap(a, b, pad=0.0):
    return a and b and a['l'] - pad <= b['r'] and b['l'] - pad <= a['r'] and a['top'] - pad <= b['bot'] and b['top'] - pad <= a['bot']

def sound_report(sc, wav_or_film):
    """K5. Every blow of the press and every step on a cover is heard (onset within ±80 ms, >= 3x the local median);
    the blow that does not land (12.0) is not heard; while the broadcast is stopped there are no blows on its grid."""
    x = C.read_audio(wav_or_film); fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / C.SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    hits = []
    for name in [f'stamp_{k + 1}' for k in range(len(sc['stamps']))] + [f'step_{k + 1}' for k in range(len(sc['steps']))]:
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    ref = float(np.median([strength(t)[0] for t in sc['stamps']]))
    gs, gr, _ = strength(sc['no_stamp'], .12)
    gap = dict(t=sc['no_stamp'], peak_vs_median_stamp=round(gs / max(ref, 1e-6), 3), ratio_to_local_median=round(gr, 2), ok=gs < .35 * ref and gr < 2.0)
    grid = [dict(t=t, peak_vs_median_stamp=round(strength(t, .1)[0] / max(ref, 1e-6), 3)) for t in sc['silent_grid']]
    for g in grid: g['ok'] = g['peak_vs_median_stamp'] < 0.5
    return dict(ok=all(h['ok'] for h in hits) and gap['ok'] and all(g['ok'] for g in grid), onsets=hits, no_stamp=gap, stopped_grid=grid)

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []
    def frame(self, f, lab):
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl)
        r = dict(f=f, t=round(f / FPS, 4))
        for k, v in dict(sup=SUPER, terminus=TERMINUS, hoser=HOSER, spray=SPRAY, gate=GATE, press=PRESS, idea=IDEA, alarm=ALARM, n13=N13).items():
            r[k] = B(lab == v)
        r['covers'] = [B(lab == COVER + k) for k in range(7)]; r['cars'] = [B(lab == CAR + i) for i in range(12)]
        r['lamps'] = [bool((lab == LAMP + i).sum() >= 2) for i in range(12)]
        self.rows.append(r)

    def report(self, sound=None):
        sc = self.sc; R = self.rows; t = np.array([r['t'] for r in R]); g7 = sc['given_to']
        win = lambda a, b: (t >= a) & (t < b)
        def ok_t(what, found):
            want = ev(sc, what); return dict(what=what, t=want, found_at=None if found is None else round(found, 4),
                                             dt=None if found is None else round(found - want, 3), ok=found is not None and abs(found - want) <= .25)
        E = []
        # blows: the press's lowest point near each stamp time
        pb = np.array([(r['press'] or {}).get('bot', np.nan) for r in R])
        for k, s in enumerate(sc['stamps']):
            m = win(s - .4, s + .4) & ~np.isnan(pb); E.append(ok_t(f'stamp_{k + 1}', float(t[m][np.argmax(pb[m])]) if m.any() else None))
        m = win(11.6, 12.6) & ~np.isnan(pb); E.append(ok_t('no_stamp', float(t[m][np.argmax(pb[m])]) if m.any() else None))
        # steps: Number 13 nearest each cover (centre of the plateau)
        nx = np.array([(r['n13'] or {}).get('cx', np.nan) for r in R])
        for k, s in enumerate(sc['steps']):
            cx = np.nanmedian([(r['covers'][k] or {}).get('cx', np.nan) for r in R]) if any(r['covers'][k] for r in R) else np.nan
            m = win(s - .6, s + .6) & ~np.isnan(nx)
            if not m.any() or np.isnan(cx): E.append(ok_t(f'step_{k + 1}', None)); continue
            d = np.abs(nx[m] - cx); near = t[m][d <= d.min() + .004]; E.append(ok_t(f'step_{k + 1}', float(near.mean())))
        gate_t = next((r['t'] for r in R if r['t'] > 6 and r['gate']), None); E.append(ok_t('gate_opens', gate_t))
        gx = np.nanmedian([r['gate']['cx'] for r in R if r['gate']]) if gate_t else np.nan
        sx = np.nanmedian([r['sup']['cx'] for r in R if r['sup']]) if any(r['sup'] for r in R) else np.nan
        inward = 1 if sx > gx else -1
        enter = next((r['t'] for r in R if r['t'] > 7.5 and r['n13'] and inward * (r['n13']['cx'] - gx) > 0), None); E.append(ok_t('enters', enter))
        E.append(ok_t('idea_shown', next((r['t'] for r in R if r['idea']), None)))
        lit_any = np.array([any(r['lamps']) for r in R])
        E.append(ok_t('lamps_dark', 12.4 if not lit_any[win(12.4, 12.75)].any() else None))
        al = [r['t'] for r in R if r['alarm'] and r['t'] > 11]
        E.append(ok_t('alarm_on', al[0] if al else None)); E.append(ok_t('alarm_off', al[-1] + .25 if al else None))
        ip = [(r['t'], r['idea']['cx'], r['idea']['cy']) for r in R if r['idea'] and 15.5 <= r['t'] <= 19]
        ref = next(((x, y) for tt, x, y in ip if tt >= 16.0), None)
        E.append(ok_t('takes_back', next((tt for tt, x, y in ip if ref and tt > 16 and math.hypot(x - ref[0], y - ref[1]) > .02), None)))
        E.append(ok_t('exits', next((r['t'] for r in R if r['t'] > 16.5 and r['n13'] and inward * (r['n13']['cx'] - gx) < 0), None)))
        last_idea = max((r['t'] for r in R if r['idea']), default=None)
        E.append(ok_t('handed_on', None if last_idea is None else last_idea + 1 / FPS))
        relight = next((r['t'] for r in R if r['t'] > 20.9 and sum(l for i, l in enumerate(r['lamps']) if i != g7) >= 6), None)
        E.append(ok_t('eleven_relight', relight))
        gone = all(not r['n13'] for r in R if r['t'] >= 26.0) and any(r['n13'] for r in R if 20.5 <= r['t'] <= 21.5)
        E.append(dict(what='gone', t=26.0, ok=gone, note='absent from 26.0 to the end'))
        K1 = dict(ok=all(e['ok'] for e in E), events=E)

        # K2 the broadcast's grip
        lo, hi = sc['lamp_window']; Bt = np.array([any(s + lo <= x < s + hi for s in sc['stamps']) for x in t], float)
        L = np.array([[float(l) for l in r['lamps']] for r in R])
        def corr(a, b):
            if a.std() < 1e-6 or b.std() < 1e-6: return 0.0
            return float(np.corrcoef(a, b)[0, 1])
        bef, emg, aft = win(0.5, 12.0), win(12.4, 20.4), win(21.0, 30.0)
        c_bef = [round(corr(L[bef, i], Bt[bef]), 3) for i in range(12)]
        lit_emg = [round(float(L[emg, i].mean()), 3) for i in range(12)]
        c_aft = [round(corr(L[aft, i], Bt[aft]), 3) for i in range(12)]
        on7 = t[aft][1:][np.diff(L[aft, g7]) > 0]; iv = np.diff(on7)
        own = dict(corr_with_broadcast=c_aft[g7], lit_fraction=round(float(L[aft, g7].mean()), 3),
                   median_interval=None if len(iv) == 0 else round(float(np.median(iv)), 3), expected_interval=round(1 / sc['f_own'], 3))
        own['ok'] = own['corr_with_broadcast'] < 0.3 and own['lit_fraction'] >= 0.12 and own['median_interval'] is not None and abs(own['median_interval'] - own['expected_interval']) <= .25
        K2 = dict(ok=min(c_bef) >= .7 and max(lit_emg) <= .03 and min(c for i, c in enumerate(c_aft) if i != g7) >= .7 and own['ok'],
                  captured_before=c_bef, lit_in_emergency=lit_emg, captured_after=c_aft, handed_on_lamp=own)

        # K3 the hose
        sp = np.array([bool(r['spray']) for r in R])
        on1, on2, off = float(sp[win(1, 11.5)].mean()), float(sp[win(21.5, 29.5)].mean()), float(sp[win(12.5, 20.5)].mean())
        gate_box = [r['gate'] for r in R if r['gate']]
        if gate_box:
            gl, gr = np.median([b['l'] for b in gate_box]), np.median([b['r'] for b in gate_box])
            inside = sum(1 for r in R if r['spray'] and ((inward > 0 and r['spray']['r'] > gr + .005) or (inward < 0 and r['spray']['l'] < gl - .005)))
        else: inside = None
        hosed = sum(1 for r in R if 1.5 <= r['t'] <= 8.5 and _overlap(r['spray'], r['n13']))
        K3 = dict(ok=on1 >= .9 and on2 >= .9 and off <= .05 and inside == 0 and hosed >= 24,
                  spraying_before=round(on1, 3), spraying_after=round(on2, 3), spraying_in_emergency=round(off, 3),
                  frames_spray_past_the_gate=inside, frames_number13_hosed=hosed)

        # K4 the idea: never stamped, never let go, handed in at car 7
        idp = np.array([bool(r['idea']) for r in R])
        both = [r for r in R if 12.0 <= r['t'] <= 16.8 and r['press'] and r['idea']]
        above = float(np.mean([r['press']['bot'] < r['idea']['top'] for r in both])) if both else 0.0
        n0 = [r['idea']['n'] for r in R if 11.0 <= r['t'] < 11.7 and r['idea']]
        n1 = [r['idea']['n'] for r in R if 12.0 <= r['t'] <= 16.8 and r['idea']]
        uncovered = round(float(np.min(n1) / np.median(n0)), 3) if n0 and n1 else 0.0     # the press never covers it
        carried = [r for r in R if 17.2 <= r['t'] <= 20.3 and r['idea'] and r['n13']]
        held = float(np.mean([math.hypot(r['idea']['cx'] - r['n13']['cx'], (r['idea']['cy'] - r['n13']['cy']) * 9 / 16) <= .10 for r in carried])) if carried else 0.0
        lastr = next((r for r in reversed(R) if r['idea']), None)
        into = bool(lastr and _overlap(lastr['idea'], lastr['cars'][g7], .03))
        K4 = dict(ok=not idp[t < 9.3].any() and idp[win(9.7, 20.3)].mean() >= .95 and not idp[t >= 20.75].any() and above >= .98 and uncovered >= .7 and held >= .95 and into,
                  absent_before=not bool(idp[t < 9.3].any()), present=round(float(idp[win(9.7, 20.3)].mean()), 3), absent_after=not bool(idp[t >= 20.75].any()),
                  press_above_idea=round(above, 3), idea_never_covered=uncovered, carried=round(held, 3), handed_into_car=into)
        out = dict(measured_frames=len(R), K1=K1, K2=K2, K3=K3, K4=K4)
        if sound is not None: out['K5'] = sound
        out['all_ok'] = all(out[k]['ok'] for k in ('K1', 'K2', 'K3', 'K4') + (('K5',) if sound is not None else ()))
        return out
