"""Shared for PAE-10 only: the score, sound primitives, the measurement of the five invariants from each film's own label
masks and its own audio, stills and the mux. Nothing here draws: every swarm makes its own towers, souls, holes, river.

Label mask (uint8, H x W or any integer downscale of it), handed over with every frame:
  1 the Sky Saw (tower and blade)      2 the Control Tower        3 the Sky Stitcher (tower, arm, needle)
  4 the first hole (the Saw's)         5 the second hole (square)  6 the line                7 the hook
  30 + i  car i  (i = 0..12)           50 + i  soul i  (i = 0..12; 62 is the thirteenth)
A soul is labelled only while it is out of its car (score: visible). Unlabelled pixels are 0.
"""
import json, os, subprocess, wave, math
import numpy as np
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
W, H, FPS = 960, 540, 24
SR = 44100
SAW, TOWER, STITCHER, HOLE1, HOLE2, LINE, HOOK = 1, 2, 3, 4, 5, 6, 7
CAR, SOUL = 30, 50

def score():
    return json.load(open(os.path.join(ROOT, 'score', 'two-holes-score.json')))

def ev(sc, what): return next(e['t'] for e in sc['events'] if e['what'] == what)

# ---------- sound ----------
def tl(sec): return np.zeros(int(sec * SR), np.float32)
def add(buf, t, x, gain=1.0):
    i = int(round(t * SR))
    if i >= len(buf) or i < 0: return
    x = x[:len(buf) - i]; buf[i:i + len(x)] += gain * x
def env(n, a=.005, r=.3):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4)); return e.astype(np.float32)
def tone(f, d, a=.005, r=.4, harm=(1,), detune=0.0):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n, np.float32)
    for k, h in enumerate(harm): x += (h if isinstance(h, float) else 1 / (k + 1)) * np.sin(2 * np.pi * f * (k + 1) * (1 + detune * k) * t)
    return x * env(n, a, r)
def noise(d, rng, r=.1, lp=None):
    n = int(d * SR); x = rng.standard_normal(n).astype(np.float32)
    if lp:
        from scipy.signal import lfilter
        a = math.exp(-2 * math.pi * lp / SR); x = lfilter([1 - a], [1, -a], x).astype(np.float32) * 4
    return x * env(n, .001, r)
def read_audio(path):
    """any audio or video file -> mono float32 at SR, via ffmpeg"""
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def write_wav(path, buf):
    b = buf / max(1e-6, np.abs(buf).max()) * .89
    st = np.stack([b, b], 1) if b.ndim == 1 else b
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype('<i2').tobytes())

# ---------- measurement: sound ----------
HOP, NFFT = 256, 1024
def flux(x):
    """spectral flux, half-wave rectified, on log magnitude; one value per HOP samples"""
    n = 1 + max(0, (len(x) - NFFT) // HOP); win = np.hanning(NFFT).astype(np.float32)
    fr = np.lib.stride_tricks.as_strided(x, (n, NFFT), (x.strides[0] * HOP, x.strides[0])) * win
    mag = np.log1p(100 * np.abs(np.fft.rfft(fr, axis=1)))
    d = np.diff(mag, axis=0, prepend=mag[:1]); return np.maximum(d, 0).sum(1)
def sound_report(sc, wav_or_film):
    """I5. Every stroke and every stitch is heard as an onset within ±80 ms; the slot of the thirteenth stroke is not."""
    x = read_audio(wav_or_film); fl = flux(x); ft = (np.arange(len(fl)) * HOP + NFFT / 2) / SR
    def strength(t, w=.08):
        m = (ft >= t - w) & (ft <= t + w); loc = (ft >= t - 1.0) & (ft <= t + 1.0)
        if not m.any(): return 0.0, 0.0, None
        k = np.argmax(np.where(m, fl, -1)); base = float(np.median(fl[loc])) + 1e-6
        return float(fl[k]), float(fl[k] / base), float(ft[k])
    hits = []
    for name in [f'stroke_{k + 1}' for k in range(12)] + [f'stitch_{k + 1}' for k in range(5)]:
        t = ev(sc, name); s, ratio, at = strength(t)
        hits.append(dict(what=name, t=t, onset_at=None if at is None else round(at, 3), ratio_to_local_median=round(ratio, 2), ok=ratio >= 3.0))
    strokes = [h for h in hits if h['what'].startswith('stroke')]
    ref = float(np.median([strength(h['t'])[0] for h in strokes]))
    gs, gr, gat = strength(sc['missing_stroke'], .12)
    gap = dict(t=sc['missing_stroke'], peak_vs_median_stroke=round(gs / max(ref, 1e-6), 3), ratio_to_local_median=round(gr, 2), ok=gs < .35 * ref and gr < 2.0)
    rms = lambda a, b: float(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2)) + 1e-9)
    return dict(ok=all(h['ok'] for h in hits) and gap['ok'], onsets=hits, no_thirteenth_stroke=gap,
                loudness_db=dict(whole=round(20 * math.log10(rms(0, sc['duration'])), 1), gap=round(20 * math.log10(rms(sc['missing_stroke'] - .12, sc['missing_stroke'] + .12)), 1)))

# ---------- measurement: picture ----------
def _box(m, wl, hl):
    ys, xs = np.nonzero(m)
    if len(xs) < 3: return None
    return dict(cx=float(xs.mean() / wl), cy=float(ys.mean() / hl), top=float(ys.min() / hl), bot=float(ys.max() / hl), n=int(len(xs)))

def _moving(x, t, w=2.0):
    """centred moving average over w seconds on the frames present (nan where too few)"""
    out = np.full(len(x), np.nan)
    for k in range(len(x)):
        if np.isnan(x[k]): continue
        m = (np.abs(t - t[k]) <= w / 2) & ~np.isnan(x)
        if m.sum() >= int(.8 * w * FPS): out[k] = x[m].mean()
    return out

def coherence(t, X):
    """X: frames x 12 soul centre-x (nan where absent). Returns z (frames x 12) and D(t), the spread of the twelve sways
    in units of each soul's own amplitude: about 0 when they swing together, about 0.7 when their phases are spread."""
    D = np.full(len(t), np.nan); Z = np.full(X.shape, np.nan)
    for i in range(X.shape[1]):
        d = X[:, i] - _moving(X[:, i], t)
        win = (t >= 9.6) & (t <= 24.0) & ~np.isnan(d)
        A = np.percentile(np.abs(d[win]), 90) if win.sum() > 24 else np.nan
        Z[:, i] = d / A if A and A > 1e-6 else np.nan
    for k in range(len(t)):
        z = Z[k, :12]; z = z[~np.isnan(z)]
        if len(z) >= 10: D[k] = float(np.std(z))
    return Z, D

class Meter:
    def __init__(self, sc): self.sc = sc; self.rows = []
    def frame(self, f, lab, skip=False):
        """skip=True: a frame outside the master geography (an insert, a card, a re-telling); recorded, never measured"""
        r = dict(f=f, t=round(f / FPS, 4))
        if skip: r['skip'] = True; self.rows.append(r); return
        hl, wl = lab.shape; B = lambda m: _box(m, wl, hl)
        r['saw'] = B(lab == SAW); r['tower'] = B(lab == TOWER); r['stitcher'] = B(lab == STITCHER)
        r['hole1'] = B(lab == HOLE1); r['hole2'] = B(lab == HOLE2); r['line'] = B(lab == LINE); r['hook'] = B(lab == HOOK)
        r['cars'] = [B(lab == CAR + i) for i in range(13)]; r['souls'] = [B(lab == SOUL + i) for i in range(13)]
        self.rows.append(r)
    def report(self, sound=None):
        sc = self.sc; R = [r for r in self.rows if not r.get('skip')]
        t = np.array([r['t'] for r in R]); n = lambda r, k: (r[k] or {}).get('n', 0)
        X = np.array([[(r['souls'][i] or {}).get('cx', np.nan) for i in range(13)] for r in R])
        Z, D = coherence(t, X)
        # the same detector on the score's own sways gives the reference times for 'together' and 'locked'
        ts = np.array([fr['t'] for fr in sc['frames']])
        XS = np.array([[s['x'] if s['visible'] else np.nan for s in fr['souls']] for fr in sc['frames']])
        _, DS = coherence(ts, XS)
        def first(pred, t0, lo=.6):
            for r, k in zip(R, range(len(R))):
                if r['t'] >= t0 - lo and pred(r, k): return r['t']
            return None
        def argmin_in(DD, tt, a, b):
            m = (tt >= a) & (tt <= b) & ~np.isnan(DD)
            return float(tt[m][np.argmin(DD[m])]) if m.any() else None
        def lock_t(DD, tt):
            for k in range(len(tt)):
                if tt[k] < 15.0: continue
                m = (tt >= tt[k]) & (tt <= tt[k] + .5)
                if np.any(~np.isnan(DD[m])) and np.nanmean(DD[m]) < .15: return float(tt[k])
            return None
        ref_together = argmin_in(DS, ts, 10, 12); ref_locked = lock_t(DS, ts)
        hole2_max = max([n(r, 'hole2') for r in R if 15 <= r['t'] <= 21.5] or [0])
        stit = [r for r in R if 15 <= r['t'] <= 21.5 and r['stitcher']]
        stitch_top0 = float(np.median([r['stitcher']['top'] for r in stit])) if stit else None
        hook_rows = [(r['t'], r['hook']['cy']) for r in R if r['hook']]
        def hook_still(r, k):
            if not r['hook'] or r['t'] < 19.0: return False
            later = [cy for tt, cy in hook_rows if r['t'] <= tt <= r['t'] + .5]
            return len(later) >= 8 and max(later) - min(later) < .004
        def carv(r0, r1):
            """median speed of the cars seen in both frames (a car leaving the frame does not pull the mean back)"""
            v = [(b['cx'] - a['cx']) / max(1e-6, r1['t'] - r0['t']) for a, b in zip(r0['cars'], r1['cars']) if a and b]
            return float(np.median(v)) if v else float('nan')
        crawl = [carv(R[k], R[k + 12]) for k in range(len(R) - 12) if 18 <= R[k]['t'] <= 26 and R[k + 12]['t'] - R[k]['t'] < .6]
        crawl = float(np.nanmedian(crawl)) if crawl else 0.0
        found = {
            'river_runs': first(lambda r, k: sum(1 for c in r['cars'] if c) >= 13, 0.0),
            'hole1_opens': first(lambda r, k: n(r, 'hole1') > 0, 2.0),
            'together': argmin_in(D, t, 10, 12),
            'hole2_opens': first(lambda r, k: n(r, 'hole2') > 0, 13.5),
            'line_down': first(lambda r, k: n(r, 'line') > 0, 14.5),
            'locked': lock_t(D, t),
            'hook_down': first(lambda r, k: n(r, 'hook') > 0, 17.5),
            'thirteenth_rises': first(lambda r, k: r['souls'][12] is not None, 18.0),
            'hook_stops': first(hook_still, 20.0),
            'stitcher_reaches': first(lambda r, k: stitch_top0 is not None and r['stitcher'] and r['stitcher']['top'] < stitch_top0 - .04, 21.5),
            'line_gone': first(lambda r, k: r['t'] > 24 and n(r, 'line') == 0 and n(r, 'hook') == 0, 25.0),
            'all_home': first(lambda r, k: r['t'] > 26 and all(s is None for s in r['souls']), 28.0),
            'river_moves_on': first(lambda r, k: k + 12 < len(R) and r['t'] > 27 and carv(r, R[k + 12]) > max(3 * crawl, .012), 28.0, lo=.9),
        }
        for k in range(12): found[f'stroke_{k + 1}'] = first(lambda r, kk, k=k: r['souls'][k] is not None, sc['strokes'][k])
        for k in range(5):
            frac = .02 if k == 4 else 1 - (k + 1) / 5 + .1
            found[f'stitch_{k + 1}'] = first(lambda r, kk, frac=frac: r['t'] > 21.5 and hole2_max and n(r, 'hole2') <= frac * hole2_max, sc['stitches'][k])
        expect = {e['what']: e['t'] for e in sc['events']}
        expect['together'] = ref_together; expect['locked'] = ref_locked
        I1 = []
        for e in sc['events']:
            if e['what'] not in found: continue
            ft, et = found[e['what']], expect[e['what']]
            I1.append(dict(what=e['what'], t=et, found_at=ft, dt=None if ft is None else round(ft - et, 3), ok=ft is not None and abs(ft - et) <= .25))
        span = lambda a, b: (t >= a) & (t <= b)
        mD = lambda a, b: float(np.nanmean(D[span(a, b)])) if np.any(span(a, b) & ~np.isnan(D)) else float('nan')
        at11 = float(np.nanmin(D[span(10.75, 11.25)])) if np.any(span(10.75, 11.25) & ~np.isnan(D)) else float('nan')
        I2 = dict(together_min=at11, before=mD(9.6, 10.2), after=mD(12.2, 13.2), held=mD(16.5, 24.0), released=mD(26.3, 27.6),
                  reference=dict(together_min=float(np.nanmin(DS[(ts >= 10.75) & (ts <= 11.25)])), before=float(np.nanmean(DS[(ts >= 9.6) & (ts <= 10.2)])),
                                 after=float(np.nanmean(DS[(ts >= 12.2) & (ts <= 13.2)])), held=float(np.nanmean(DS[(ts >= 16.5) & (ts <= 24)])), released=float(np.nanmean(DS[(ts >= 26.3) & (ts <= 27.6)]))))
        I2['ok'] = bool(I2['together_min'] < .2 and I2['before'] > .3 and I2['after'] > .3 and I2['held'] < .15 and I2['released'] > .3)
        after_open = [r for r in R if r['t'] >= 2.6]; h2_early = [r for r in R if r['t'] < 13.4]; h2_late = [r for r in R if r['t'] >= 24.6]
        c1 = [r['hole1']['cy'] for r in R if r['hole1'] and 14.5 <= r['t'] <= 22]; c2 = [r['hole2']['cy'] for r in R if r['hole2'] and 14.5 <= r['t'] <= 22]
        I3 = dict(hole1_open_after_2_6=float(np.mean([n(r, 'hole1') > 0 for r in after_open])) if after_open else 0.0,
                  hole1_open_last_frame=n(R[-1], 'hole1') > 0, hole2_absent_before_13_4=all(n(r, 'hole2') == 0 for r in h2_early),
                  hole2_absent_after_24_6=all(n(r, 'hole2') == 0 for r in h2_late),
                  hole2_above_hole1=bool(c1 and c2 and np.median(c2) < np.median(c1)))
        I3['ok'] = bool(I3['hole1_open_after_2_6'] > .98 and I3['hole1_open_last_frame'] and I3['hole2_absent_before_13_4'] and I3['hole2_absent_after_24_6'] and I3['hole2_above_hole1'])
        w = span(19.5, 24.0)
        z12 = Z[w, 12]; zm = np.nanmean(Z[w, :12], axis=1); ok = ~np.isnan(z12) & ~np.isnan(zm)
        corr = float(np.corrcoef(z12[ok], zm[ok])[0, 1]) if ok.sum() > 10 else float('nan')
        apart = float(np.mean(np.abs(z12[ok] - zm[ok]))) if ok.sum() else float('nan')
        above = [r['hook']['bot'] < r['souls'][12]['top'] for r in R if 20.0 <= r['t'] <= 24.4 and r['hook'] and r['souls'][12]]
        I4 = dict(corr_with_the_twelve=corr, mean_apart=apart, hook_above_it=float(np.mean(above)) if above else 0.0,
                  absent_before_17_75=all(r['souls'][12] is None for r in R if r['t'] < 17.75))
        I4['ok'] = bool(corr < .5 and apart > .5 and I4['hook_above_it'] > .98 and I4['absent_before_17_75'])
        out = dict(measured_frames=len(R), skipped_frames=len(self.rows) - len(R), I1=dict(ok=all(x['ok'] for x in I1), events=I1), I2=I2, I3=I3, I4=I4)
        if sound is not None: out['I5'] = sound
        out['all_ok'] = all(out[k]['ok'] for k in ('I1', 'I2', 'I3', 'I4') + (('I5',) if sound is not None else ()))
        return out

# ---------- film ----------
class Film:
    def __init__(self, path, w=W, h=H): self.path = path; self.p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19', '-pix_fmt', 'yuv420p', path + '.v.mp4'], stdin=subprocess.PIPE)
    def put(self, rgb): self.p.stdin.write(np.ascontiguousarray(rgb, np.uint8).tobytes())
    def close(self, wav):
        self.p.stdin.close(); self.p.wait()
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', self.path + '.v.mp4', '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', self.path], check=True)
        os.remove(self.path + '.v.mp4')

STILL_T = [1.0, 3.4, 7.0, 9.2, 11.0, 12.8, 15.0, 16.8, 19.0, 20.6, 22.4, 23.9, 25.2, 27.0, 29.2]
def stills(film, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for t in STILL_T:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', film, '-frames:v', '1', '-q:v', '3', os.path.join(out_dir, f'still_{t:04.1f}s.jpg')], check=True)
    contact(out_dir, os.path.join(out_dir, 'contact.jpg'))
def contact(stills_dir, out, cols=5):
    fs = sorted(f for f in os.listdir(stills_dir) if f.startswith('still_'))
    ims = [Image.open(os.path.join(stills_dir, f)).convert('RGB').resize((320, 180)) for f in fs]
    rows = (len(ims) + cols - 1) // cols; sheet = Image.new('RGB', (cols * 320, rows * 180))
    for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * 320, (i // cols) * 180))
    sheet.save(out, quality=88)
