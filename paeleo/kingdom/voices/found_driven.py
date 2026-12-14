"""The Driven Cut: the found voices alone, and the series re-acted by them.

The sound is the archive's and nothing else: for each of the 22 lines of the Found Cut, the same window of the same
clip (found-cut.json, its archive patches), untouched but for level and a fade. No series voice, no bed, no ticks.

The picture is the series collage (the Part II kit: Doré's skies and plain, the pole, the Meteorite Vulture in cast
metal, the Eelman in steel), drawn fresh for every frame and acted by that sound, read at 24 frames a second:
  the voice band (300-3000 Hz)   the speaker's mouth: the Vulture's bill, the Eelman's jaw; nods, bobs, leans (the
                                 kit's own acting, fed the archive's envelope instead of the series voice's)
  the found sentence             the camera pushes in on the speaker as it is said, and pulls back after
  the low band (30-160 Hz)       the wires swing; the camera is knocked; each hard low hit punches in
  onsets (spectral flux)         the Vulture snaps its head toward the sound
  the high band (4-10 kHz)       the lamp flares (night, dusk); the page flutters as under a projector (day, dawn)
  loudness, summed               the river runs: the louder the archive, the further it has flowed
The Super Dogmatizer is never drawn (the series keeps it a voice on a line): its patches show the telephone pole, its
wires shaking with the voice, the double act listening.

Patch law as the Found Cut: each patch one unbroken shot (no cuts inside; the push-in is a move, not a cut), 6-10 s.
Writes found-driven.mp4, found-driven-master.m4a, found-driven.json."""
import json, os, sys, wave, subprocess, math
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H); sys.path.insert(0, H)
import numpy as np
import build as B
import audition as AU
import found_cut as FC
from audition import W, HH, FPS, F, SERIF, SERIF_B, MONO
P2 = os.path.join(K, 'part-2', 'ernst', 'build')
sys.path[:0] = [os.path.join(P2, 'lib'), os.path.join(P2, 'series'), os.path.abspath(os.path.join(K, '..', 'two-holes', 'tools')),
                os.path.join(K, 'part-2', 'tools')]
_cwd = os.getcwd(); os.chdir(P2)
import shots2 as SH, world as Wd, engrave as E, stage as S
os.chdir(_cwd)
LM = B.LM; SR = B.SR; LMT = FC.LMT
OUT = os.path.join(H, 'found-driven.mp4'); MASTER = os.path.join(H, 'found-driven-master.m4a')
KIND = {0: 'night', 1: 'night', 2: 'dawn', 3: 'day', 4: 'dusk', 5: 'night'}
POLE_X, POLE_TOP = 644, 198
LAMP = (190, 176)
HOP = SR / FPS


# ------------------------------------------------------------------ hearing
def hear(x):
    """per-frame forces of a mono window: voice-band level, low-band level, high-band level, loudness, onset strength.
    Each in dB, then mapped 0..1 against the window's own floor and peak (a quiet clip acts as hard as a loud one;
    silence stays still)."""
    n = int(math.ceil(len(x) / HOP - 1e-6)); N = 2048; win = np.hanning(N).astype(np.float32)
    f = np.fft.rfftfreq(N, 1 / SR); xp = np.pad(x, (N, N))
    bands = dict(voice=(300, 3000), low=(30, 160), high=(4000, 10000), all=(30, 12000))
    out = {k: np.zeros(n, np.float32) for k in bands}; flux = np.zeros(n, np.float32); prev = None
    for i in range(n):
        c = int(i * HOP + HOP / 2) + N
        s = np.abs(np.fft.rfft(xp[c - N // 2:c + N // 2] * win)) ** 2
        for k, (a, b) in bands.items(): out[k][i] = 10 * np.log10(s[(f >= a) & (f < b)].sum() + 1e-10)
        ls = np.log10(s[(f >= 30) & (f < 8000)] + 1e-9)
        if prev is not None: flux[i] = np.maximum(ls - prev, 0).mean()
        prev = ls
    def norm(v, span=24.0):
        lo = np.percentile(v, 15); hi = max(np.percentile(v, 98), lo + 6)
        return np.clip((v - lo) / min(span, hi - lo), 0, 1).astype(np.float32)
    r = {k: norm(v) for k, v in out.items()}
    fl = flux - np.median(flux); r['onset'] = np.clip(fl / (np.percentile(fl, 99) + 1e-6), 0, 1).astype(np.float32)
    r['low_hit'] = np.clip(np.diff(r['low'], prepend=r['low'][0]) * 3, 0, 1)
    return r


def smooth(v, k):
    if k <= 1: return v
    ker = np.ones(k, np.float32) / k
    return np.convolve(np.pad(v, (k // 2, k - 1 - k // 2), mode='edge'), ker, 'valid')


def peaks(v, thr, gap, avoid=()):
    out = []
    for i in np.argsort(-v):
        if v[i] < thr: break
        if all(abs(i - j) >= gap for j in out) and not any(a <= i / FPS <= b for a, b in avoid): out.append(int(i))
    return sorted(out)


# ------------------------------------------------------------------ the shot, acted by the forces
def make_shot(who, n, R, va, vs):
    """the kit's shot dict: the speaker's 'line' runs the whole window, its envelope the voice band (the found sentence
    at full strength, the rest of the clip's voice at 0.6: the clip speaks through it throughout). The Vulture's
    head-snaps land on the strongest onsets outside the sentence."""
    i0, i1 = int(va * FPS), int((va + vs) * FPS) + 1
    env = R['voice'].copy() * .6; env[i0:i1] = R['voice'][i0:i1]
    env = np.where(env > .12, env, 0)                               # under the floor: the mouth shut
    sn = peaks(R['onset'], .55, int(1.5 * FPS), [(va - .3, va + vs + .3)])[:3]
    lines = []
    if who in ('V', 'E'):
        lines.append(dict(who=who, t0=0.0, t1=n / FPS, env=env.tolist(), say='', turn_at=[i / FPS for i in sn] if who == 'E' else []))
        if who == 'V' and sn: lines.append(dict(who='E', t0=-9.0, t1=-8.0, env=[0.0], say='', turn_at=[i / FPS for i in sn]))
    else:                                                           # the voice on the line: both listen
        lines = [dict(who='V', t0=0.0, t1=n / FPS, env=[0.0] * n, say='', turn_at=[i / FPS for i in sn]),
                 dict(who='E', t0=0.0, t1=n / FPS, env=[0.0] * n, say='')]
    return dict(shot='driven', cam0='wide', lines=lines, cues=[])


def wires(P, t, amp, phase, n_w=3, y0=110):
    """telephone wires from the left edge to the pole's crossarm, each sagging and swinging by `amp` (px)"""
    for k in range(n_w):
        ya = y0 + 14 * k; yb = POLE_TOP - 34 + 6 * k
        pts = []
        for j in range(25):
            u = j / 24; x = u * POLE_X
            sag = 22 * math.sin(math.pi * u) + amp * math.sin(math.pi * u) * math.sin(2 * math.pi * (3.1 + .4 * k) * t + phase + k)
            pts.append((x, ya + (yb - ya) * u + sag))
        SH.ink(P, E.polyline(pts, 1.4), .85)
    SH.ink(P, E.polyline([(POLE_X - 52, POLE_TOP - 36), (POLE_X + 52, POLE_TOP - 36)], 5), .9)   # the crossarm


def flow(P, x):
    """the river at the foot of the yard, engraved: a band of wave lines that slide by x px (the cut shown at its top)"""
    y0 = 372
    P[y0:] = .80 + .12 * P[y0:]                                    # water: a pale ground the lines print on
    SH.ink(P, E.polyline([(0, y0), (W, y0 + 2)], 1.6), .9)
    for k in range(9):
        y = y0 + 9 + 11 * k; lam = 46 + 9 * k; a = 1.2 + .35 * k
        pts = [(j * 12.0, y + a * math.sin(2 * math.pi * (j * 12.0 + x * (1 + .12 * k)) / lam)) for j in range(W // 12 + 2)]
        SH.ink(P, E.polyline(pts, 1.0 + .15 * k), .85)


def back(part, kind):
    return SH.yard_back(kind, 300)


def frame(part, who, shot, t, i, R, cum, va, vs):
    kind = KIND[part]
    fr = SH.Frame(back(part, kind).copy(), {'night': .42, 'dusk': .22}.get(kind, 0.0))
    P = fr.P
    flow(P, 14 * t + 420 * cum[i])                                 # the river runs with the archive's summed loudness
    low = float(smooth(R['low'], 3)[i]); hi = float(R['high'][i])
    wires(P, t, 4 + 26 * low, 0.0)
    if kind in ('night', 'dusk'):                                  # the lamp on its own post: it flares on the high band
        SH.pole(P, LAMP[0], LAMP[1] + 6, 8)
        d = np.hypot(SH.XX - LAMP[0], SH.YY - LAMP[1])
        fr.light = np.clip((.30 + .7 * hi) * np.exp(-(d / (40 + 50 * hi)) ** 2), 0, 1).astype(np.float32)
        fr.night = max(0.0, fr.night - .12 * float(R['all'][i]))
    else:
        fr.night = .06 * hi * (0.5 + 0.5 * math.sin(t * 2 * math.pi * 18))     # the flutter: a projector's gate
    SH.vulture(fr, shot, t, 640, 200, 150, pole_w=12, pole_on=False)
    SH.pole(P, POLE_X, 198, 12, 380)
    SH.eelman(fr, shot, t, 560, 330, 1.0, rot0=-5.0 - 8.0 * float(R['voice'][i]) * (who == 'E'))
    # the camera: in on the speaker while the found sentence is said, back after; knocked by the low band
    u = SH.ease((t - va + .4) / 1.2) * (1 - SH.ease((t - va - vs - .3) / 1.4))
    hit = float(smooth(R['low_hit'], 2)[i])
    z = 1.05 + .40 * u + .06 * hit
    tgt = {'V': (650, 60), 'E': (450, 300)}.get(who, (POLE_X - 160, 110))   # the fixed point of the push-in
    rng = np.random.default_rng(i)
    sh = 7 * low * low + 10 * hit
    c = (480 + (tgt[0] - 480) * u + sh * rng.uniform(-1, 1), 270 + (tgt[1] - 270) * u + sh * rng.uniform(-1, 1))
    return SH.zoom(fr, z, c).rgb()


# ------------------------------------------------------------------ the cut
def main():
    FCJ = json.load(open(os.path.join(H, 'found-cut.json')))
    arch = [p for p in FCJ['patches'] if p['kind'] == 'archive']
    films = sorted({(p['title'], p['year']) for p in arch}, key=lambda x: (x[1], x[0]))
    tv = OUT + '.v.mp4'
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', tv], stdin=subprocess.PIPE)
    mix = []; patches = []; at = 0

    def emit(frames, audio, rec):
        nonlocal at
        n = len(frames); ns = n * SR // FPS
        a = np.zeros(ns, np.float32); a[:min(ns, len(audio))] = audio[:ns]
        for f in frames: enc.stdin.write(f)
        mix.append(a); rec.update(rec_in=at, rec_out=at + n); patches.append(rec); at += n
        print(rec['patch_id'], f"{n / FPS:.2f} s", rec.get('say', '')[:40], flush=True)

    fr = FC.card([('THE MECHANICAL RIVERFRONT KINGDOM', MONO, 16, (138, 74, 42), 60),
                  ('The Driven Cut', SERIF_B, 40, (42, 36, 29), 40),
                  (f'{len(arch)} lines of the series, said by voices from the archive, and nothing else heard. The Kingdom '
                   'is drawn again for each sound: the voice opens the mouths, the low end shakes the wires and the camera, '
                   'the hiss lights the lamp, the loudness runs the river.', SERIF, 19, (80, 70, 58), 74)], 6.0)
    emit(fr, np.zeros(0, np.float32), dict(patch_id='P000', kind='card', location='title card', entities=[], source=None))

    for k, p in enumerate(arch, 1):
        s0, s1 = p['source']['t_in'], p['source']['t_out']; n = int(round((s1 - s0) * FPS)); ns = n * SR // FPS
        raw = B.fetch_clip(p['clip'])[int(s0 * SR):int(s0 * SR) + ns].astype(np.float32)
        raw = np.pad(raw, (0, max(0, ns - len(raw))))                # a window past the clip's end: silence
        va, vs = p['voice_at'], p['voice_s']
        sent = raw[int(va * SR):int((va + vs) * SR)]
        g = min(12.0, .1 / (np.sqrt(np.mean(sent ** 2)) + 1e-6))   # the found sentence to one level; the rest as it lies
        a = LM.fade(raw * g, .04, .35)
        R = hear(raw)
        cum = np.cumsum(R['all'] ** 2); cum = cum / (cum[-1] + 1e-6)
        shot = make_shot(p['who'], n, R, va, vs)
        top = f"heard · {p['title']}, {p['year']}"
        whol = f"{FC.NAMES.get(p['who'], p['who'])} · {FC.PARTS[p['part']]} · acted by the archive's sound"
        frames = []
        os.chdir(P2)
        for i in range(n):
            t = i / FPS
            rgb = frame(p['part'], p['who'], shot, t, i, R, cum, va, vs)
            frames.append(FC.draw(rgb, top, whol, '“' + p['said'] + '”', 'carries: “' + p['say'] + '”'))
        os.chdir(_cwd)
        sn = shot['lines'][0].get('turn_at') or (shot['lines'][1].get('turn_at') if len(shot['lines']) > 1 else [])
        emit(frames, a, dict(patch_id=f'P{k:03d}', kind='driven', line=p['line'], who=p['who'], part=p['part'], say=p['say'], said=p['said'],
                             title=p['title'], year=p['year'], clip=p['clip'], location=f"{KIND[p['part']]} yard ({FC.PARTS[p['part']]})",
                             source=dict(file=p['source']['file'], url=p['source']['url'], t_in=s0, t_out=round(s0 + n / FPS, 3)),
                             voice_at=va, voice_s=vs, carry=p['carry'], gain_db=round(20 * math.log10(g), 1),
                             forces=dict(voice_mean=round(float(R['voice'].mean()), 3), low_mean=round(float(R['low'].mean()), 3),
                                         high_mean=round(float(R['high'].mean()), 3), snaps_s=[round(x, 2) for x in (sn or [])])))
    cols = [f'{t}, {y}' for t, y in films]
    fr = FC.card([('HEARD IN', MONO, 16, (138, 74, 42), 60)] + [(' · '.join(cols), SERIF, 15, (80, 70, 58), 104)] +
                 [('Picture: the series (SCION 03 collage), drawn again and acted by the sound. Sound: the films above, '
                   'and nothing else.', MONO, 12, (122, 110, 94), 120)], 6.0)
    emit(fr, np.zeros(0, np.float32), dict(patch_id=f'P{len(arch) + 1:03d}', kind='card', location='end card', entities=[], source=None))
    enc.stdin.close(); enc.wait()
    M = np.concatenate(mix); M = np.stack([M, M], 1); g = 1.0
    for _ in range(6):
        y = LMT.limit_tp(M * g, -2.0); g *= 10 ** ((-17.0 - LM.lufs(y)) / 20)
    M = np.clip(LMT.limit_tp(M * g, -2.0), -1, 1)
    ta = OUT + '.wav'
    with wave.open(ta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', ta, '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', MASTER], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tv, '-i', MASTER, '-map', '0:v', '-map', '1:a', '-c', 'copy',
                    '-movflags', '+faststart', OUT], check=True)
    os.remove(tv); os.replace(ta, os.path.join(B.SCR, '..', 'found-driven-master.wav'))
    json.dump(dict(fps=FPS, frames=at, duration=round(at / FPS, 3), patches=patches), open(os.path.join(H, 'found-driven.json'), 'w'), indent=1)
    print('wrote', OUT, f'{at / FPS:.1f} s', len(patches), 'patches')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':                 # stills: one frame per patch at the found sentence
        from PIL import Image
        FCJ = json.load(open(os.path.join(H, 'found-cut.json')))
        arch = [p for p in FCJ['patches'] if p['kind'] == 'archive']
        for p in [arch[int(j)] for j in sys.argv[2:]]:
            s0, s1 = p['source']['t_in'], p['source']['t_out']; n = int(round((s1 - s0) * FPS))
            raw = B.fetch_clip(p['clip'])[int(s0 * SR):int(s0 * SR) + n * SR // FPS].astype(np.float32)
            R = hear(raw); cum = np.cumsum(R['all'] ** 2); cum /= cum[-1] + 1e-6
            shot = make_shot(p['who'], n, R, p['voice_at'], p['voice_s']); os.chdir(P2)
            for t in (0.5, p['voice_at'] + p['voice_s'] / 2):
                i = int(t * FPS); rgb = frame(p['part'], p['who'], shot, t, i, R, cum, p['voice_at'], p['voice_s'])
                Image.fromarray(rgb).save(f"/tmp/claude-0/s/829919379808/scratchpad/drv-{p['patch_id']}-{t:.1f}.png")
            os.chdir(_cwd); print(p['patch_id'], p['who'], {k: round(float(v.mean()), 2) for k, v in R.items()}, shot['lines'][0].get('turn_at'))
    else:
        main()
