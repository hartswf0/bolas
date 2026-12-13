"""Series kit · casting. The rule carried over from the pilot's round 2 (part-4/BRIEF.md, "Carried over" 1): the Vulture
is lower and slower than the Eelman. This module measures what the rule names, on any voice or on a film's own audio.

  yin(x, sr)                  -> per-frame F0 in Hz (np.nan where unvoiced): YIN (de Cheveigne & Kawahara 2002),
                                 cumulative-mean-normalised difference, threshold 0.15, 40 ms frames, 10 ms hop, 60-400 Hz
  f0_stats(x, sr)             -> median, p25, p75, iqr (Hz) and the voiced fraction
  rate(text, seconds)         -> words per second (words as voice.words counts them: digits read as words)
  audition(cands, lines)      -> for each (voice, speed): F0 stats and rate over the same lines, for choosing a voice
  measure_lines(audio, lines) -> per speaker: F0 stats over the frames inside that speaker's lines, and words / speech time

The Vulture (here the star before it fell) must have median F0 below the Eelman's, an F0 IQR no wider, and the Eelman
at least 1.3x its words per second. Part I has no Eelman: it reports the Vulture's numbers for the series to match."""
import numpy as np
from scipy.signal import resample_poly


def yin(x, sr, fmin=60.0, fmax=400.0, frame=.040, hop=.010, thr=.15):
    if sr != 16000:
        x = resample_poly(x.astype(np.float64), 16000, sr); sr = 16000
    x = np.asarray(x, np.float64)
    N = int(frame * sr); H = int(hop * sr); tmin = int(sr / fmax); tmax = int(sr / fmin)
    out = []
    rms_all = np.sqrt(np.mean(x ** 2)) + 1e-12
    for i in range(0, len(x) - N - tmax, H):
        f = x[i:i + N + tmax]
        if np.sqrt(np.mean(f[:N] ** 2)) < .08 * rms_all: out.append(np.nan); continue
        # difference function by FFT autocorrelation
        w = f[:N]; d = np.zeros(tmax + 1)
        e0 = np.sum(w ** 2)
        cs = np.cumsum(np.concatenate([[0], f ** 2]))
        ac = np.correlate(f, w, 'valid')[:tmax + 1] if len(f) >= N + tmax else None
        if ac is None: out.append(np.nan); continue
        for tau in range(1, tmax + 1): d[tau] = e0 + (cs[tau + N] - cs[tau]) - 2 * ac[tau]
        cm = np.ones_like(d); s = np.cumsum(d[1:]); cm[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(s, 1e-12)
        k = None
        for tau in range(tmin, tmax):
            if cm[tau] < thr:
                while tau + 1 < tmax and cm[tau + 1] < cm[tau]: tau += 1
                k = tau; break
        if k is None: out.append(np.nan); continue
        a, b, c = cm[k - 1], cm[k], cm[k + 1]; den = a - 2 * b + c
        p = k + (.5 * (a - c) / den if abs(den) > 1e-12 else 0)
        out.append(sr / p)
    return np.array(out)


def f0_stats(x, sr):
    f = yin(x, sr); v = f[~np.isnan(f)]
    if len(v) < 5: return dict(median=None, p25=None, p75=None, iqr=None, voiced=0.0)
    p25, med, p75 = np.percentile(v, [25, 50, 75])
    return dict(median=round(float(med), 1), p25=round(float(p25), 1), p75=round(float(p75), 1), iqr=round(float(p75 - p25), 1),
                voiced=round(float(len(v) / len(f)), 3))


def rate(text, seconds):
    import voice as V
    return round(len(V.words(text)) / max(seconds, 1e-6), 2)


def audition(cands, lines, sr=44100):
    import voice as V
    rows = []
    for v, s in cands:
        xs = [V.speak(t, v, s) for t in lines]; x = np.concatenate(xs)
        st = f0_stats(x, sr); rows.append(dict(voice=v, speed=s, **st, wps=rate(' '.join(lines), len(x) / sr)))
    return rows


def measure_lines(audio, sr, lines):
    """audio: mono float; lines: [{who, say, t0, t1}] in the audio's seconds -> {who: {f0..., words_per_s, speech_s}}"""
    out = {}
    for who in sorted(set(l['who'] for l in lines)):
        L = [l for l in lines if l['who'] == who]
        x = np.concatenate([audio[int(l['t0'] * sr):int(l['t1'] * sr)] for l in L])
        dur = sum(l['t1'] - l['t0'] for l in L)
        out[who] = dict(f0_stats(x, sr), words_per_s=rate(' '.join(l['say'] for l in L), dur), speech_s=round(dur, 2), lines=len(L))
    return out
