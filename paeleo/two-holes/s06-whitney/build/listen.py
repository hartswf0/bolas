#!/usr/bin/env python3
"""SCION 06 · listening by measurement (nobody in this run can hear). Reads film.mp4's own audio and writes listen.json:
loudness by passage, the onset at the unison against the free plucks around it, the strongest pitches in each passage
(is the lock one pitch? is the thirteenth's 409.6 Hz present against it?), and the stereo swing of the twelve."""
import os, sys, json, subprocess, math
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import numpy as np
from oscillators import C, SC
SR = C.SR

def stereo(path):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()

def peaks(x, a, b, fmin=100, fmax=700, k=6):
    seg = x[int(a * SR):int(b * SR)]; sp = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); fr = np.fft.rfftfreq(len(seg), 1 / SR)
    m = (fr >= fmin) & (fr <= fmax); sp, fr = sp[m], fr[m]
    loc = [j for j in range(1, len(sp) - 1) if sp[j] > sp[j - 1] and sp[j] >= sp[j + 1]]
    loc = sorted(loc, key=lambda j: -sp[j])[:k]; top = sp[loc[0]] if loc else 1
    return [(round(float(fr[j]), 1), round(float(20 * math.log10(sp[j] / top)), 1)) for j in sorted(loc, key=lambda j: -sp[j])]

if __name__ == '__main__':
    st = stereo(os.path.join(OUT, 'film.mp4')); x = st.mean(1)
    rms = lambda a, b: round(20 * math.log10(float(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2))) + 1e-9), 1)
    passages = dict(river_alone=(0, 1.9), strokes=(2.0, 8.9), rest_at_9_2=(8.95, 9.45), free_twelve=(9.5, 13.4), square_hole_and_voice=(14.5, 15.0),
                    lock=(16.0, 17.9), refusal=(19.5, 21.9), stitches=(22.0, 24.4), release_and_descent=(25.0, 28.0), river_moves_on=(28.0, 30.0))
    fl = C.flux(x); ft = (np.arange(len(fl)) * C.HOP + C.NFFT / 2) / SR
    def onset(t, w=.03): m = (ft >= t - w) & (ft <= t + w); return float(fl[m].max())
    # free plucks between 9.5 and 13.4 (other than the unison): their onset strengths
    from oscillators import phases_on
    tt = np.arange(int(9.5 * SR), int(13.4 * SR)) / SR; ph, fq, out, vis = phases_on(tt)
    pl = sorted(set(round(tt[j], 3) for i in range(12) for j in (np.nonzero(np.diff(np.floor(ph[i] / (2 * np.pi))) > 0)[0] + 1)))
    others = [onset(t) for t in pl if abs(t - 11.0) > .1]
    # stereo swing of the twelve: left-right balance follows the mean sway in 9.8-13.4 (free) and 16-24 (held)
    Lr = st[:, 0] ** 2; Rr = st[:, 1] ** 2; hop = SR // 24
    bal = np.array([(Rr[k:k + hop].mean() - Lr[k:k + hop].mean()) / (Rr[k:k + hop].mean() + Lr[k:k + hop].mean() + 1e-12) for k in range(0, len(Lr) - hop, hop)])
    env = np.sqrt(np.convolve(x ** 2, np.ones(1323) / 1323, 'same'))
    def lvl(t): return float(env[int((t - .01) * SR):int((t + .08) * SR)].max())
    others_l = [lvl(t) for t in pl if abs(t - 11.0) > .1]
    rep = dict(loudness_db={k: rms(*v) for k, v in passages.items()},
               unison_onset_vs_median_free_pluck=round(onset(11.0) / float(np.median(others)), 2),
               unison_onset_vs_strongest_other_free_pluck=round(onset(11.0) / float(max(others)), 2),
               unison_level_vs_median_free_pluck_db=round(20 * math.log10(lvl(11.0) / float(np.median(others_l))), 1),
               pitches_hz_and_db={'free_twelve 11.5-13.4': peaks(x, 11.5, 13.4), 'held 17.0-19.4': peaks(x, 17.0, 19.4),
                                  'refusal 19.6-21.9': peaks(x, 19.6, 21.9), 'released 25.0-26.0': peaks(x, 25.0, 26.0)},
               stereo_balance_range={'free 9.8-13.4': [round(float(bal[int(9.8 * 24):int(13.4 * 24)].min()), 3), round(float(bal[int(9.8 * 24):int(13.4 * 24)].max()), 3)],
                                     'held 16-24': [round(float(bal[16 * 24:24 * 24].min()), 3), round(float(bal[16 * 24:24 * 24].max()), 3)]})
    json.dump(rep, open(os.path.join(OUT, 'listen.json'), 'w'), indent=1)
    print(json.dumps(rep, indent=1))
