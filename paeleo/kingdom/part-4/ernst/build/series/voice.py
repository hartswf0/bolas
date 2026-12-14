"""Series kit · voices. The cast's voices (Kokoro, kokoro-onnx; Apache-2.0 model), their effects, and the speech gate.

  speak(text, voice, speed)  -> mono float32 at SR, trimmed, cached in build/tmp/voice-cache/ (md5 of voice|speed|text)
  render_line(text, member)  -> the line through the member's fx chain ('dry', 'tin', 'line'); an optional member['pitch']
                                (e.g. 0.85) plays the voice back slowed, like tape: pitch, pitch range and tempo all x pitch
  recall(said, heard)        -> in-order recall of content words (LCS), with digits read as words
  gate(lines, words)         -> per-speaker and overall recall, matching each line to the recogniser's words by time

A CAST member is {name, voice, speed, fx}. Parts I-VIII keep the Kingdom's double act on the same voices:
the Meteorite Vulture am_santa (slow; am_onyx until pilot round 1, but that is Pugg in the Cyberiad), the Eelman am_puck (quick), and the Super Dogmatizer am_michael on a line."""
import os, re, hashlib, numpy as np
from scipy.signal import butter, sosfilt, resample_poly

SR = 44100
KDIR = os.environ.get('KOKORO_DIR', '/root/kokoro')
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tmp', 'voice-cache')
_k = None


def kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(KDIR, 'kokoro-v1.0.onnx'), os.path.join(KDIR, 'voices-v1.0.bin'))
    return _k


def speak(text, voice, speed):
    os.makedirs(CACHE, exist_ok=True)
    key = hashlib.md5(f'{voice}|{speed}|{text}'.encode()).hexdigest()[:16]
    p = os.path.join(CACHE, key + '.npy')
    if os.path.exists(p): return np.load(p)
    lang = 'en-gb' if voice.startswith('b') else 'en-us'
    a, sr = kokoro().create(text, voice=voice, speed=speed, lang=lang)
    a = resample_poly(a.astype(np.float64), SR, sr)
    nz = np.nonzero(np.abs(a) > .01)[0]
    a = a[max(0, nz[0] - int(.03 * SR)): nz[-1] + int(.12 * SR)] if len(nz) else a[:1]
    a = (a / (np.abs(a).max() + 1e-9) * .9).astype(np.float32)
    np.save(p, a); return a


def _f(x, kind, f, order=2):
    return sosfilt(butter(order, f, btype=kind, fs=SR, output='sos'), x).astype(np.float32)


def fx_chain(a, fx):
    if fx == 'tin':      # the Eelman: a voice in a cut-steel throat, a short comb (3.1 ms) and a little brightness
        d = int(.0031 * SR); y = a.copy(); y[d:] += .35 * a[:-d]
        return (_f(y, 'highpass', 120) * .85).astype(np.float32)
    if fx == 'line':     # on a line: telephone band, a little saturation (the Dogmatizer)
        y = _f(_f(a, 'highpass', 320, 4), 'lowpass', 3300, 4)
        return (np.tanh(y * 2.2) * .7).astype(np.float32)
    return a             # 'dry': close and dry (the Vulture)


def _f0_track(x, sr, hop):
    """YIN F0 every `hop` samples (0 where unvoiced), from series/casting.py"""
    import casting as CA
    from scipy.signal import resample_poly
    x16 = resample_poly(x.astype(np.float64), 16000, sr)
    f, v = CA.yin(x16, 16000, fmin=60, fmax=400, frame=640, hop=160, thr=.12)
    f = np.where(v, f, 0.0)
    t16 = (np.arange(len(f)) * 160 + 320) / 16000.0          # frame centres, s
    tt = np.arange(0, len(x), hop) / sr
    k = np.clip(np.searchsorted(t16, tt), 0, max(0, len(f) - 1))
    return f[k] if len(f) else np.zeros(len(tt))


def flatten(x, sr, alpha, ref=None):
    """Delivery (round 2, Part IV): a drier intonation. TD-PSOLA moves every voiced period so that the F0 contour is
    pulled toward the speaker's own median in log frequency: f' = med * (f / med) ** alpha (alpha < 1 narrows the
    range; the median, the formants, the timing and the words stay). Unvoiced stretches pass unchanged."""
    x = np.asarray(x, np.float64); hop = int(sr * .005)
    f = _f0_track(x, sr, hop)
    # bridge one-frame voicing gaps, drop octave spikes against the local median
    from scipy.ndimage import median_filter
    fv = f.copy(); fm = median_filter(np.where(f > 0, f, 0), 9)
    bad = (f > 0) & (fm > 0) & ((f > fm * 1.6) | (f < fm / 1.6)); fv[bad] = fm[bad]
    voiced = fv > 0
    if voiced.sum() < 10: return x.astype(np.float32)
    med = ref or float(np.median(fv[voiced]))
    ft = np.where(voiced, med * (np.maximum(fv, 1) / med) ** alpha, 0)
    def at(arr, i): return arr[min(len(arr) - 1, int(i // hop))]
    # analysis marks: one per period in voiced stretches (at the local peak), every 5 ms elsewhere
    from scipy.signal import butter, sosfiltfilt
    xl = sosfiltfilt(butter(2, 900, 'lowpass', fs=sr, output='sos'), x)      # marks follow the fundamental's peaks
    marks = []; i = 0; n = len(x); prev_v = False
    while i < n:
        f0 = at(fv, i)
        if f0 > 0:
            P = int(sr / f0)
            if prev_v and marks:
                e = marks[-1] + P; lo, hi = max(marks[-1] + P // 2, e - P // 4), min(n, e + P // 4 + 1)
            else:
                lo, hi = i, min(n, i + P)
            if hi <= lo: break
            j = lo + int(np.argmax(xl[lo:hi])); marks.append(j); i = j + 1; prev_v = True
            i = max(i, j + P // 2)
        else:
            if prev_v and marks: i = max(i, marks[-1] + hop)
            marks.append(i); i += hop; prev_v = False
    marks = np.array(sorted(set(m for m in marks if 0 <= m < n)))
    out = np.zeros(n + 2048); wsum = np.zeros(n + 2048)
    ts = int(marks[0]) if len(marks) else 0
    while ts < n:
        k = int(np.argmin(np.abs(marks - ts))); m = int(marks[k])
        f0, f1 = at(fv, m), at(ft, ts)
        P = int(sr / f0) if f0 > 0 else hop                  # the grain: two analysis periods, Hann
        a0, a1 = max(0, m - P), min(n, m + P)
        g = x[a0:a1] * np.hanning(2 * P + 1)[P - (m - a0):P + (a1 - m)]
        o0 = ts - (m - a0)
        if o0 >= 0:
            out[o0:o0 + len(g)] += g; wsum[o0:o0 + len(g)] += np.hanning(2 * P + 1)[P - (m - a0):P + (a1 - m)]
        ts += int(sr / f1) if (f0 > 0 and f1 > 0) else hop
    y = out[:n] / np.maximum(wsum[:n], .5)
    y = y / (np.abs(y).max() + 1e-9) * np.abs(x).max()
    return y.astype(np.float32)


def render_line(text, member, slower=False):
    a = speak(text, member['voice'], round(member['speed'] * (.95 if slower else 1.0), 3))
    if member.get('flatten'): a = flatten(a, SR, member['flatten'], member.get('flatten_median'))
    p = member.get('pitch', 1.0)
    if p != 1.0:         # tape-slowed: played back at `pitch` x speed, so pitch, range (Hz) and tempo all scale by it
        from fractions import Fraction
        r = Fraction(p).limit_denominator(40)
        a = resample_poly(a, r.denominator, r.numerator).astype(np.float32)
    return fx_chain(a, member.get('fx', 'dry'))


# ---------------------------------------------------------------- the speech gate
STOP = set('a an the and or but of to in on at by for with from up as is am are was were be been being it its this that '
           'these those i you he she we they me him her us them my your his our their do does did so if then than there '
           'here what which who whom how all any each no not too very can will just one'.split())
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


ORD = {1: ['first'], 2: ['second'], 3: ['third'], 4: ['fourth'], 5: ['fifth'], 8: ['eighth'], 9: ['ninth'], 12: ['twelfth'],
       13: ['thirteenth'], 20: ['twentieth']}


def num_words(n):
    n = int(n)
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if 1900 <= n < 2100 and n % 100:
        return num_words(n // 100) + num_words(n % 100)
    if n < 1000: return [ONES[n // 100], 'hundred'] + (num_words(n % 100) if n % 100 else [])
    return [str(n)]


def words(s):
    out = []
    for w in re.findall(r"\d+(?:st|nd|rd|th)|[A-Za-z']+|\d+", s.lower().replace('’', "'")):
        if w.isdigit(): out += num_words(w)
        elif w[0].isdigit(): out += ORD.get(int(w[:-2]), num_words(w[:-2]))
        else: out.append(w.strip("'"))
    return [w for w in out if w]


def content(s): return [w for w in words(s) if w not in STOP]


def lcs(a, b):
    m = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            m[i + 1][j + 1] = m[i][j] + 1 if a[i] == b[j] else max(m[i][j + 1], m[i + 1][j])
    return m[-1][-1]


def recall(said, heard):
    c = content(said); h = content(heard)
    return (lcs(c, h), len(c))


def gate(lines, wtimes, pad=.6):
    """lines: [{who, say, t0, t1}] in film seconds; wtimes: [(word, start, end)] from the recogniser.
    Each line is scored against the recogniser's words that fall in its own time window (in order)."""
    per = {}; rows = []
    for ln in lines:
        heard = ' '.join(w for w, s, e in wtimes if s >= ln['t0'] - pad and e <= ln['t1'] + pad)
        got, n = recall(ln['say'], heard)
        rows.append(dict(who=ln['who'], t0=round(ln['t0'], 2), say=ln['say'], heard=heard.strip(), content_words=n, recovered_in_order=got))
        a = per.setdefault(ln['who'], [0, 0]); a[0] += got; a[1] += n
    tot = [sum(v[0] for v in per.values()), sum(v[1] for v in per.values())]
    return dict(per_speaker={k: dict(recovered=v[0], content_words=v[1], recall=round(v[0] / max(1, v[1]), 3)) for k, v in per.items()},
                overall=dict(recovered=tot[0], content_words=tot[1], recall=round(tot[0] / max(1, tot[1]), 3)), lines=rows)
