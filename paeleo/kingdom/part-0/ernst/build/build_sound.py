#!/usr/bin/env python3
"""Kingdom Prologue · Ernst. Voice, sound and music from the one score (script.json), after the Cyberiad's
build_sound.py (copied from Part IV and rewritten for the Prologue).

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by the narrator's voice (Kokoro am_liam at 0.8, the series Vulture), measured,
   and placed after its 'pre' silence. A shot lasts as long as its speech plus its tail, rounded to whole frames;
   cue times written against the lines ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
   The key line's three sentences are found in its own audio (its two longest pauses), so the plan re-inks each of
   the three lines exactly while it is named.
2. Sound pass: rooms are reverbs; cues are synthesised effects; the held scene's sound (lib/scene_sound.py, from the Prologue score) is laid in, nothing under it.
3. Level: -17 LUFS integrated; a look-ahead limiter with its ceiling at -3.1 dBFS so the true peak of the AAC in
   the film stays under -1 dBTP (measured on the film by render.py).
The picture (render.py) reads timing/kingdom.json: nothing is hand-synced."""
import os, sys, json, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS0 = os.path.abspath(os.path.join(ROOT, '..', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools')), TOOLS0]
import common as C
import voice as V
import leitmotif as LM
import scene_sound
import meter as M0

SR = C.SR; FPS = 24
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, 'script.json')))
CAST, SCRIPT = DATA['CAST'], DATA['SCRIPT']
ROOM = {'card': (0.0, 0.0), 'night': (1.1, 0.12)}
CEIL = .70                     # -3.1 dBFS sample peak: room for the AAC's inter-sample overshoot
TP_CEIL = .63                  # -4.0 dBTP before the AAC (Prologue): the held scene's cracks and the final mix are limited on
                               # their true peak; the AAC's own overshoot of a crack measured up to ~2.4 dB


def resolve(spec, lines, d):
    if isinstance(spec, (int, float)): return float(spec)
    s = spec.replace(' ', '')
    if s.startswith('end'): return d + (float(s[3:]) if len(s) > 3 else 0)
    i = int(s[1:s.index('.')]); rest = s[s.index('.') + 1:]
    base = lines[i]['t0'] if rest.startswith('t0') else lines[i]['t1']
    return base + (float(rest[2:]) if len(rest) > 2 else 0)


def frames(d): return int(round(d * FPS))


def phrases(a, n=3):
    """the n-1 longest pauses inside a spoken line -> n phrase spans (s) in the line's own time"""
    hop = int(.01 * SR); e = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    quiet = e < .06 * e.max()
    runs, k = [], 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]: j += 1
            if k > 5 and j < len(quiet) - 5: runs.append((j - k, k, j))
            k = j
        else: k += 1
    cuts = sorted(sorted(runs, reverse=True)[:n - 1], key=lambda r: r[1])
    b = [0.0] + [((k + j) / 2) * hop / SR for _, k, j in cuts] + [len(a) / SR]
    return [(round(b[i], 3), round(b[i + 1], 3)) for i in range(len(b) - 1)]


def timing():
    shots = []; f = 0
    for s in SCRIPT:
        sh = dict(shot=s['shot'], f0=f, t0=round(f / FPS, 4), room=s.get('room'), lines=[], held=bool(s.get('held')), cam0=s.get('cam0'))
        cur = 0.0
        for ln in s.get('lines', []):
            a = V.render_line(ln['say'], CAST[ln['who']], ln.get('line', False))
            st = ln['at'] if 'at' in ln else cur + ln.get('pre', .6); d = len(a) / SR
            hop = SR // FPS; envl = [float(np.sqrt(np.mean(a[i:i + hop] ** 2))) for i in range(0, len(a), hop)]
            emax = max(envl) or 1
            row = dict(who=ln['who'], say=ln['say'], t0=round(st, 3), t1=round(st + d, 3), line=bool(ln.get('line')),
                       cam=ln.get('cam'), key=bool(ln.get('key')), env=[round(min(1, (v / emax) ** .7), 2) for v in envl], _a=a)
            if ln.get('key'): row['phrases'] = [(round(st + p, 3), round(st + q, 3)) for p, q in phrases(a)]
            sh['lines'].append(row)
            cur = st + d
        d = s['d'] if 'd' in s else cur + s.get('tail', 1.5)
        sh['nf'] = frames(d); sh['d'] = sh['nf'] / FPS
        sh['cues'] = [dict({k: v for k, v in c.items() if k not in ('at', 'to')}, at=round(resolve(c['at'], sh['lines'], sh['d']), 3),
                           **({'to': round(resolve(c['to'], sh['lines'], sh['d']), 3)} if 'to' in c else {})) for c in s.get('cues', [])]
        key = [l for l in sh['lines'] if l.get('phrases')]
        if key:                                     # the plan's three re-inkings follow the three sentences as spoken
            ph = key[0]['phrases']
            for c in sh['cues']:
                i = {'contour': 0, 'edge': 1, 'lot': 2}.get(c['k'])
                if i is not None: c['at'], c['to'] = ph[i][0] - .1, ph[i][1] + (.6 if i == 2 else .15)
        shots.append(sh); f += sh['nf']
    return shots, f


def main():
    shots, NF = timing()
    TOTAL = NF / FPS
    n = int(TOTAL * SR); L = np.zeros((n + SR * 4, 2), np.float32)      # beds, effects, music
    VB = np.zeros_like(L); SB = np.zeros_like(L)                          # the voice; the held scene
    rng = np.random.default_rng(1845)

    def put(t, x, g=1.0, p=0.0, buf=None):
        B = L if buf is None else buf
        i = int(round(t * SR))
        if i < 0: x = x[-i:]; i = 0
        if i >= len(B): return
        if x.ndim == 1:
            a = (p + 1) * math.pi / 4; x = np.stack([x * math.cos(a), x * math.sin(a)], 1) * 1.414
        k = min(len(x), len(B) - i); B[i:i + k] += g * x[:k]

    duck = np.ones(len(L), np.float32)
    for sh in shots:
        for ln in sh['lines']:
            a_, b_ = int((sh['t0'] + ln['t0'] - .25) * SR), int((sh['t0'] + ln['t1'] + .2) * SR); duck[max(0, a_):b_] = .14   # -17 dB: the beds give the voice's F0 band to the voice
    duck = LM.filt(duck, 'lowpass', 4)

    def bed(t0, x, g, p=0.0, ducked=True):
        i = int(t0 * SR); x = x * (duck[i:i + len(x)][:len(x)] if ducked else 1)
        put(t0, x, g, p)

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        if name == 'scene':
            put(t0, scene_sound.build(M0.score()), 1.0, buf=SB); continue
        if name in ('card0', 'card1'):
            put(t0 + cue['ring']['at'], LM.saw_ring(196.0 if name == 'card0' else 174.6, 4.0), .45)
            put(t0 + cue['ring']['at'], scene_sound.blow('pick' if name == 'card0' else 'steam', rng), .35)
            m = int(d * SR); tt = np.arange(m) / SR
            dr = (np.sin(2 * np.pi * 41.2 * tt) + .4 * np.sin(2 * np.pi * 61.7 * tt)) * .5
            bed(t0, LM.fade(dr.astype(np.float32), 1.0, 1.5), .22, ducked=False)
        if name == 'sheet':
            # the hill's drone under the night; the wind in the plate's ruled sky; the pen when it comes
            m = int(d * SR); tt = np.arange(m) / SR
            dr = (np.sin(2 * np.pi * 30.9 * tt) + .3 * np.sin(2 * np.pi * 46.2 * tt + .5)).astype(np.float32)
            bed(t0, LM.fade(dr, 2.0, .8), .3)
            wind = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [300, 1400]) * (.6 + .4 * np.sin(2 * np.pi * .09 * tt + 1)).astype(np.float32)
            bed(t0, LM.fade(wind, 2.5, 1.0), .05, -.3)
            put(t0 + 1.0, LM.bell_chord(392.0, 4.0), .05, -.5)
            pc = cue['pen']; pm = scene_sound.scratch(.25, rng); put(t0 + pc['to'] - .3, pm, .05, .2)
            # the chain laid down as the table comes in
            ln = sh['lines'][2]
            for k in range(7): put(t0 + ln['t0'] - .15 + k * .035, scene_sound.tick(rng, .03), .05, .3 - .08 * k)
        if name == 'river':
            # the river at full flow: steady hum and engines, nose to tail; the hill's drone under it
            m = int(d * SR); tt = np.arange(m) / SR
            hm = scene_sound.hum(d, rng) * .16
            eng = np.zeros(m, np.float32)
            for k in range(int(d * 4)):
                sw = scene_sound.swell(('trap', 'runabout')[k % 2], 4.4, rng) * .065
                i = int(k * .25 * SR) - int(2 * SR); a_ = max(0, i); seg = sw[a_ - i:][:m - a_]; eng[a_:a_ + len(seg)] += seg
            riv = LM.fade((hm + eng).astype(np.float32), .3, 2.5)
            bed(t0, riv, 1.0, -.1, ducked=True)
            dr = (np.sin(2 * np.pi * 30.9 * tt) * .5).astype(np.float32); bed(t0, LM.fade(dr, .5, 2.0), .3)
            for nm in ('contour', 'edge', 'lot'):            # each line, re-inked as it is named: the pen once more
                c = cue[nm]; put(t0 + c['at'], scene_sound.scratch(min(.9, c['to'] - c['at']), rng, 26), .035, .25)
            put(t0 + sh['lines'][1]['t1'] + .3, scene_sound.mallet(rng), .12, .2)    # the crest's stake, far off
        if name == 'interlude':
            # the archive film is silent: a projector's gate, and the forge's blows struck as the film shows them;
            # then the night on the hill: the river and the star's bell
            m = int(d * SR); proj = np.zeros(m, np.float32)
            nt = cue['night']['at']
            for k in np.arange(0, nt, 1 / 18):
                i = int(k * SR); tk = LM.needle_tick(rng, .02); proj[i:i + len(tk)] += tk[:max(0, m - i)]
            put(t0, LM.fade(proj, .5, 1.0), .09, -.2)
            for k in np.arange(.6, cue['shrink']['at'], 1.32):
                put(t0 + k, scene_sound.blow('steam', rng), .18, .1)
            hm = scene_sound.hum(d - nt, rng) * .12
            put(t0 + nt, LM.fade(hm, 1.5, 1.5), 1.0, -.1)
            put(t0 + cue['years']['to'] - .4, LM.bell_chord(392.0, 3.0), .06, -.4)
        if name == 'end':
            # the brief keeps Georgia Railroad to a few far bars in the held scene; under the credits: the hill's drone and
            # the river going on below it, fading, and the star's bell once
            m = int(d * SR); tt = np.arange(m) / SR
            dr = (np.sin(2 * np.pi * 30.9 * tt) + .3 * np.sin(2 * np.pi * 46.2 * tt + .5)).astype(np.float32)
            put(t0, LM.fade(dr, 1.5, 4.0), .3)
            put(t0, LM.fade(scene_sound.hum(d, rng) * .1, 2.0, 5.0), 1.0, -.1)
            put(t0 + 1.2, LM.bell_chord(392.0, 4.0), .05, -.5)
    # the narrator, in his room
    for sh in shots:
        rt, wet = ROOM.get(sh['room'] or 'card', (0, 0))
        for ln in sh['lines']:
            a = ln.pop('_a'); c = CAST[ln['who']]
            put(sh['t0'] + ln['t0'], LM.reverb(a, rt, wet), .9, c.get('pan', 0.0), buf=VB)
    L_, VB_, SB_ = L[:n], VB[:n], SB[:n]
    # the bed sits at least 10 dB under the speech of its own shot
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    from scipy.ndimage import uniform_filter1d
    for sh in shots:
        if not sh['lines'] or sh['shot'] == 'scene': continue
        i0, i1 = int(sh['t0'] * SR), int((sh['t0'] + sh['d']) * SR)
        sp = np.median([rms(VB_[int((sh['t0'] + l['t0']) * SR):int((sh['t0'] + l['t1']) * SR)]) for l in sh['lines']])
        seg = L_[i0:i1]
        e = np.sqrt(np.maximum(uniform_filter1d((seg ** 2).mean(1), int(.4 * SR)), 0))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    # level: talk and beds to -17 LUFS integrated with a look-ahead limiter at CEIL; the held scene to -20 LUFS through
    # the same limiter (its blows keep their onsets: measured by sound_report on the film)
    talk = L_ + VB_
    g = 1.0
    for _ in range(5):
        y = LM.limit(talk * g, CEIL); lt = LM.lufs(y); g *= 10 ** ((-17.0 - lt) / 20)
    talk = LM.limit(talk * g, CEIL)
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    gs = 1.0
    for _ in range(4):
        y = LM.limit_tp(SB_[i0:i1] * gs, TP_CEIL); gs *= 10 ** ((-20.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] = LM.limit_tp(SB_[i0:i1] * gs, TP_CEIL); SB_[:i0] = 0; SB_[i1:] = 0
    mix = LM.limit_tp(talk + SB_, TP_CEIL)          # the whole film once more on its true peak (4x oversampled)
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS, true peak {LM.true_peak(mix):.1f} dBTP; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    np.savez(os.path.join(TMP, 'voices.npz'), x=(VB_ * g).mean(1).astype(np.float32), sr=SR)
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots)
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom prologue: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']),
              {c['k']: (c['at'], c.get('to')) for c in sh['cues']} if sh['shot'] == 'river' else '')


if __name__ == '__main__':
    main()
