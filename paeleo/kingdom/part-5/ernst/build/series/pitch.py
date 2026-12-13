"""Series kit · the casting gate (Part IV's carried rule 1, measured from Part V on).

  yin(x, sr)                 -> F0 per 512-sample hop (Hz; nan where unvoiced or quiet), de Cheveigne & Kawahara's YIN
  voice_stats(chunks, words) -> median F0, its interquartile range, words per second, for one speaker's lines
  casting(stats, low, quick) -> the gate: the low speaker's median F0 below the quick one's, a range no wider, and the
                                quick one at least 1.3x the low one's words per second

The lines are cut from the FINAL film's audio at their timed places (speech.py), so the measure is of what is heard,
beds and all; F0 above 400 or below 60 Hz is not counted."""
import numpy as np


def yin(x, sr, fmin=60, fmax=400, frame=2048, hop=512, thr=0.15):
    x = x.astype(np.float64); tmin, tmax = int(sr / fmax), int(sr / fmin)
    out = []; rms_all = np.sqrt(np.mean(x ** 2)) + 1e-9
    n = 1 << int(np.ceil(np.log2(2 * frame + tmax)))
    for i in range(0, len(x) - frame - tmax, hop):
        f = x[i:i + frame + tmax]
        if np.sqrt(np.mean(f[:frame] ** 2)) < .1 * rms_all: out.append(np.nan); continue
        cs = np.cumsum(np.concatenate([[0], f ** 2])); e0 = cs[frame]
        etau = cs[np.arange(tmax + 1) + frame] - cs[np.arange(tmax + 1)]
        r = np.fft.irfft(np.conj(np.fft.rfft(f[:frame], n)) * np.fft.rfft(f, n), n)[:tmax + 1]
        d = e0 + etau - 2 * r; d[0] = 0
        cm = np.concatenate([[1], d[1:] * np.arange(1, tmax + 1) / np.maximum(np.cumsum(d[1:]), 1e-12)])
        cand = np.nonzero(cm[tmin:] < thr)[0]
        if len(cand) == 0: out.append(np.nan); continue
        t = cand[0] + tmin
        while t + 1 <= tmax and cm[t + 1] < cm[t]: t += 1
        if 1 <= t < tmax:
            a, b, c = cm[t - 1], cm[t], cm[t + 1]; den = a - 2 * b + c
            t = t + (.5 * (a - c) / den if abs(den) > 1e-12 else 0)
        out.append(sr / t)
    return np.array(out)


def voice_stats(chunks, sr, n_words, seconds):
    f = np.concatenate([yin(c, sr) for c in chunks if len(c) > 4096]) if chunks else np.array([])
    f = f[~np.isnan(f)]
    if len(f) < 5: return dict(f0_median=None, f0_iqr=None, words_per_s=round(n_words / max(seconds, 1e-6), 2), voiced_frames=int(len(f)))
    q1, q2, q3 = np.percentile(f, [25, 50, 75])
    return dict(f0_median=round(float(q2), 1), f0_iqr=round(float(q3 - q1), 1), words_per_s=round(n_words / max(seconds, 1e-6), 2),
                voiced_frames=int(len(f)), words=n_words, speaking_s=round(seconds, 2))


def casting(stats, low='V', quick='E', ratio=1.3):
    a, b = stats[low], stats[quick]
    r = b['words_per_s'] / max(a['words_per_s'], 1e-6)
    ok_f0 = a['f0_median'] is not None and b['f0_median'] is not None and a['f0_median'] < b['f0_median']
    ok_rng = a['f0_iqr'] is not None and b['f0_iqr'] is not None and a['f0_iqr'] <= b['f0_iqr']
    return dict(ok=bool(ok_f0 and ok_rng and r >= ratio), lower=ok_f0, range_no_wider=ok_rng, rate_ratio=round(r, 3), rate_ok=r >= ratio)
