"""Series kit · the casting gate (new in Part IV; pilot round 2, repair 1, now a series rule).

The Meteorite Vulture must sound lower and slower than the Eelman: its median F0 below the Eelman's, its F0 range
(interquartile, in semitones: round 2, as the critic measures it) no wider, and the Eelman at least 1.3x the Vulture's
words per second. Every speaker must also pass the speech gate (voice.gate, >= 90 % recall).
Round 2: F0 is measured as the critic does: YIN at threshold 0.1 over the word spans the recogniser aligned to each
scripted line (speaker_stats(..., spans=...)); the IQR and p10-p90 are also given in semitones.

  yin(x, sr)                      -> (f0 per frame in Hz, voiced mask), de Cheveigne & Kawahara's YIN, plain numpy
  f0_stats(x, sr)                 -> dict(median, p25, p75, iqr, voiced_frames)
  speaker_stats(audio, sr, lines) -> per speaker: F0 over the voiced frames inside its own lines, words per second
                                     (spoken words / summed line durations), measured on whatever audio is given
                                     (the final mix: then the bed is under it, as a listener hears it)
  gate(stats, low='V', high='E')  -> the casting verdict"""
import numpy as np
import voice as V


def yin(x, sr, fmin=60.0, fmax=420.0, frame=2048, hop=256, thr=0.15):
    x = np.asarray(x, np.float64)
    if x.ndim == 2: x = x.mean(1)
    tmin, tmax = int(sr / fmax), int(sr / fmin)
    n = 1 + max(0, (len(x) - frame - tmax) // hop)
    f0 = np.zeros(n); voiced = np.zeros(n, bool)
    if n <= 0: return f0, voiced
    W = frame
    for k in range(n):
        s = x[k * hop:k * hop + W + tmax]
        if np.sqrt(np.mean(s[:W] ** 2)) < 1e-3: continue
        # difference function via FFT autocorrelation
        a = s[:W]
        d = np.zeros(tmax + 1)
        e0 = np.sum(a * a)
        cs = np.concatenate([[0], np.cumsum(s ** 2)])
        F = np.fft.rfft(s, 2 * len(s)); G = np.fft.rfft(a[::-1], 2 * len(s))
        corr = np.fft.irfft(F * G)[W - 1:W - 1 + tmax + 1]
        for_tau = cs[np.arange(tmax + 1) + W] - cs[np.arange(tmax + 1)]
        d = e0 + for_tau - 2 * corr
        d[0] = 0
        cm = d[1:] * np.arange(1, tmax + 1) / np.maximum(np.cumsum(d[1:]), 1e-12)
        cm = np.concatenate([[1.0], cm])
        cand = np.nonzero(cm[tmin:tmax] < thr)[0]
        if len(cand) == 0: continue
        t = cand[0] + tmin
        while t + 1 < tmax and cm[t + 1] < cm[t]: t += 1
        if 1 <= t < tmax:                         # parabolic interpolation
            a_, b_, c_ = cm[t - 1], cm[t], cm[t + 1]; den = a_ - 2 * b_ + c_
            tt = t + (0.5 * (a_ - c_) / den if abs(den) > 1e-12 else 0.0)
        else: tt = t
        f0[k] = sr / tt; voiced[k] = True
    return f0, voiced


def f0_stats(x, sr, thr=0.1):
    f, v = yin(x, sr, frame=int(.04 * sr), hop=int(.01 * sr), thr=thr); f = f[v]
    if len(f) < 5: return dict(median=None, p25=None, p75=None, iqr=None, iqr_st=None, p10_p90_st=None, voiced_frames=int(len(f)))
    p10, p25, p50, p75, p90 = np.percentile(f, [10, 25, 50, 75, 90])
    return dict(median=round(float(p50), 1), p25=round(float(p25), 1), p75=round(float(p75), 1), iqr=round(float(p75 - p25), 1),
                iqr_st=round(float(12 * np.log2(p75 / p25)), 2), p10_p90_st=round(float(12 * np.log2(p90 / p10)), 2),
                voiced_frames=int(len(f)))


def speaker_stats(audio, sr, lines, sr_target=16000, spans=None):
    """lines: [{who, say, t0, t1}] in seconds of `audio`. spans: optional per line (same order) (a, b) in seconds, the
    recogniser's words for that line; F0 is then measured over those spans (words per second stays over the lines)"""
    from scipy.signal import resample_poly
    x = np.asarray(audio, np.float64)
    if x.ndim == 2: x = x.mean(1)
    if sr != sr_target: x = resample_poly(x, sr_target, sr); sr = sr_target
    out = {}
    for who in sorted(set(l['who'] for l in lines)):
        L = [l for l in lines if l['who'] == who]
        if spans is not None:
            sp = [spans[i] for i, l in enumerate(lines) if l['who'] == who and spans[i] is not None]
            seg = np.concatenate([x[int(a * sr):int(b * sr)] for a, b in sp] or [np.zeros(1)])
        else:
            seg = np.concatenate([x[int(l['t0'] * sr):int(l['t1'] * sr)] for l in L])
        nw = sum(len(V.words(l['say'])) for l in L); dur = sum(l['t1'] - l['t0'] for l in L)
        st = f0_stats(seg, sr); st.update(words=nw, seconds=round(dur, 2), words_per_second=round(nw / max(dur, 1e-6), 3), lines=len(L))
        out[who] = st
    return out


def gate(stats, low='V', high='E', ratio=1.3):
    a, b = stats.get(low), stats.get(high)
    if not a or not b or a['median'] is None or b['median'] is None: return dict(ok=False, reason='missing speaker')
    r = b['words_per_second'] / max(a['words_per_second'], 1e-6)
    res = dict(lower=a['median'] < b['median'], median_hz=(a['median'], b['median']),
               range_no_wider=a['iqr_st'] <= b['iqr_st'], iqr_st=(a['iqr_st'], b['iqr_st']), iqr_margin_st=round(b['iqr_st'] - a['iqr_st'], 2),
               p10_p90_st=(a['p10_p90_st'], b['p10_p90_st']), rate_ratio=round(r, 3), rate_ok=r >= ratio)
    res['ok'] = res['lower'] and res['range_no_wider'] and res['rate_ok']
    return res
