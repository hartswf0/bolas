"""Titles · judging the sound without hearing it: levels per passage, onsets at the cuts, the stop, the spectrum.
    python3 titles/build/listen.py  -> prints, and writes build/tmp/listen.json"""
import os, sys, json, subprocess, numpy as np
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TITLES = os.path.dirname(HERE)
SR = 16000


def main():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-i', os.path.join(TITLES, 'titles.mp4'), '-ac', '1', '-ar', str(SR),
                                      '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    S = json.load(open(os.path.join(TITLES, 'shotlist.json')))
    hop = 160; n = 1024
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    M = np.abs(np.fft.rfft(fr, axis=1)); L = np.log1p(100 * M)
    flux = np.concatenate([[0], np.maximum(0, np.diff(L, axis=0)).sum(1)]); fps = SR / hop
    rms = np.sqrt((fr ** 2).mean(1)); db = 20 * np.log10(rms + 1e-9)
    out = dict(passages=[], onsets=[])
    for c in S['cut']:
        a, b = c['f0'] / 24, c['f1'] / 24; i, j = int(a * fps), int(b * fps)
        out['passages'].append(dict(kind=c['kind'], at=round(a, 2), text=c.get('text', c.get('id', '')), rms_db=round(float(np.median(db[i:j])), 1)))
        if c['kind'] == 'words':                              # the blow should be an onset at the card's first frame
            w = flux[max(0, i - 50):i + 50]; med = np.median(flux[max(0, i - 200):i + 200]) + 1e-9
            k = int(np.argmax(flux[i - 8:i + 8])) - 8
            out['onsets'].append(dict(at=round(a, 2), text=c['text'], peak_over_local_median=round(float(flux[i + k] / med), 1), offset_ms=round(k / fps * 1000)))
    ca = S['title']['cast_at']; i = int(ca * fps)
    out['stop'] = dict(at=ca, rms_db_before=round(float(np.median(db[i - 60:i - 5])), 1), onset_ratio=round(float(flux[i - 5:i + 8].max() / (np.median(flux[i - 200:i]) + 1e-9)), 1))
    for nm, (a, b) in dict(montage=(4, S['title']['at']), title=(S['title']['at'] + 3, S['title']['at'] + 14)).items():
        seg = M[int(a * fps):int(b * fps)].mean(0); f = np.fft.rfftfreq(n, 1 / SR)
        bands = [(20, 150), (150, 500), (500, 2000), (2000, 8000)]
        tot = seg.sum()
        out['spectrum_' + nm] = {f'{lo}-{hi} Hz': round(float(seg[(f >= lo) & (f < hi)].sum() / tot), 3) for lo, hi in bands}
    json.dump(out, open(os.path.join(HERE, 'tmp', 'listen.json'), 'w'), indent=1)
    for p in out['passages']: print(f"{p['at']:6.2f} {p['kind']:6s} {p['rms_db']:6.1f} dB  {p['text']}")
    for o in out['onsets']: print('blow', o)
    print('stop', out['stop']); print('spectrum montage', out['spectrum_montage']); print('spectrum title', out['spectrum_title'])


if __name__ == '__main__':
    main()
