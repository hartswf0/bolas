"""Series kit · the casting gate (new in Part II's kit; the pilot's critic round 2, repair 1, carried over as a series rule).

The Meteorite Vulture must sound lower and slower than the Eelman:
  - its median F0 below the Eelman's;
  - its F0 range (interquartile, in Hz) no wider than the Eelman's;
  - the Eelman at least 1.3x the Vulture's words per second.
Every speaker must also pass the speech gate (voice.gate, >= 90 % recall per speaker).

  yin(x, sr)                      -> (f0 per frame in Hz, voiced mask): de Cheveigne & Kawahara's YIN in plain numpy
                                     (difference function, cumulative-mean normalisation, absolute threshold .15,
                                     parabolic interpolation), 2048-sample frames, 256 hop at 16 kHz, 60-420 Hz
  f0_stats(x, sr)                 -> dict(median, p25, p75, iqr, voiced_frames)
  speaker_stats(audio, sr, lines) -> per speaker: F0 over the voiced frames inside its own lines; words per second
                                     (words spoken / summed line durations, measured from the line's own audio
                                     envelope); measured on whatever audio is given: the final mix is what a listener
                                     hears, with the bed under it
  gate(stats, low='V', high='E')  -> the casting verdict
Written for Part II; Parts IV and V were building their own at the same time (not used here)."""
import numpy as np
import voice as V


def yin(x, sr, fmin=60.0, fmax=420.0, frame=1024, hop=256, thr=0.15, floor=2e-3):
    x = np.asarray(x, np.float64)
    if x.ndim == 2: x = x.mean(1)
    tmin, tmax = int(sr / fmax), int(sr / fmin)
    W = frame; n = 1 + max(0, (len(x) - W - tmax) // hop)
    f0 = np.zeros(max(n, 0)); voiced = np.zeros(max(n, 0), bool)
    if n <= 0: return f0, voiced
    taus = np.arange(tmax + 1)
    for k in range(n):
        s = x[k * hop:k * hop + W + tmax]; a = s[:W]
        if np.sqrt(np.mean(a ** 2)) < floor: continue
        cs = np.concatenate([[0.0], np.cumsum(s * s)])
        L = 1 << int(np.ceil(np.log2(len(s) + W)))
        corr = np.fft.irfft(np.fft.rfft(s, L) * np.conj(np.fft.rfft(a, L)), L)[:tmax + 1]
        d = cs[W] + (cs[taus + W] - cs[taus]) - 2 * corr; d[0] = 0
        cm = np.ones(tmax + 1); c = np.cumsum(d[1:]); cm[1:] = d[1:] * taus[1:] / np.maximum(c, 1e-12)
        cand = np.nonzero(cm[tmin:tmax] < thr)[0]
        if len(cand) == 0: continue
        t = cand[0] + tmin
        while t + 1 < tmax and cm[t + 1] < cm[t]: t += 1
        a_, b_, c_ = cm[t - 1], cm[t], cm[t + 1]; den = a_ - 2 * b_ + c_
        tt = t + (0.5 * (a_ - c_) / den if abs(den) > 1e-12 else 0.0)
        f0[k] = sr / tt; voiced[k] = True
    return f0, voiced


def f0_stats(x, sr):
    f, v = yin(x, sr); f = f[v]
    if len(f) < 5: return dict(median=None, p25=None, p75=None, iqr=None, voiced_frames=int(len(f)))
    p25, p50, p75 = np.percentile(f, [25, 50, 75])
    return dict(median=round(float(p50), 1), p25=round(float(p25), 1), p75=round(float(p75), 1), iqr=round(float(p75 - p25), 1),
                voiced_frames=int(len(f)))


def speaker_stats(audio, sr, lines, sr_target=16000):
    """lines: [{who, say, t0, t1}] in seconds of `audio`"""
    from scipy.signal import resample_poly
    x = np.asarray(audio, np.float64)
    if x.ndim == 2: x = x.mean(1)
    if sr != sr_target: x = resample_poly(x, sr_target, sr); sr = sr_target
    out = {}
    for who in sorted(set(l['who'] for l in lines)):
        L = [l for l in lines if l['who'] == who]
        seg = np.concatenate([x[int(l['t0'] * sr):int(l['t1'] * sr)] for l in L])
        nw = sum(len(V.words(l['say'])) for l in L); dur = sum(l['t1'] - l['t0'] for l in L)
        st = f0_stats(seg, sr); st.update(words=nw, seconds=round(dur, 2), words_per_second=round(nw / max(dur, 1e-6), 3), lines=len(L))
        out[who] = st
    return out


def gate(stats, low='V', high='E', ratio=1.3):
    a, b = stats.get(low), stats.get(high)
    if not a or not b or a['median'] is None or b['median'] is None: return dict(ok=False, reason='missing speaker')
    r = b['words_per_second'] / max(a['words_per_second'], 1e-6)
    res = dict(vulture_median_f0=a['median'], eelman_median_f0=b['median'], vulture_iqr=a['iqr'], eelman_iqr=b['iqr'],
               lower=bool(a['median'] < b['median']), range_no_wider=bool(a['iqr'] <= b['iqr']), rate_ratio=round(r, 3), rate_ok=bool(r >= ratio))
    res['ok'] = res['lower'] and res['range_no_wider'] and res['rate_ok']
    return res
