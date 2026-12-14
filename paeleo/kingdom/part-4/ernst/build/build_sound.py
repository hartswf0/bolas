#!/usr/bin/env python3
"""Kingdom IV · Ernst. Voices, sound and music, from the one score (script.json), after the Cyberiad's build_sound.py
(copied from the Part III pilot and rewritten for Part IV).

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by its CAST voice (Kokoro), measured, and placed after its 'pre' silence (or 'at').
   A shot lasts as long as its speech plus its tail, rounded to whole frames; cue times written against the lines
   ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
2. Sound pass: rooms are reverbs; cues are synthesised effects; the two 1924 recordings are laid under the lines,
   unfiltered (their surface noise and strums kept), and ducked beneath them; the held scene's sound
   (lib/scene_sound.py, from the Kingdom IV score) is laid in unchanged, with nothing else under it.
3. Level: -17 LUFS integrated; a lookahead limiter with its ceiling at -3.1 dBFS so the true peak of the AAC in the
   film stays under -1 dBTP (measured on the film by render.py).
The picture (render.py) reads timing/kingdom.json: nothing is hand-synced."""
import os, sys, json, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools')),
                os.path.abspath(os.path.join(ROOT, '..', 'tools'))]
import common as C
import voice as V
import leitmotif as LM
import scene_sound
import meter as M4

SR = C.SR; FPS = 24
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, 'script.json')))
CAST, SCRIPT = DATA['CAST'], DATA['SCRIPT']
LINE_WORDS = 'Put your savings in company stock.'     # the Dogmatizer's one sentence, down the line in the scene
ROOM = {'card': (0.0, 0.0), 'hill': (0.5, 0.08), 'road': (0.35, 0.05), 'night': (1.3, 0.14), 'line': (0.25, 0.04)}
CEIL = .70                     # -3.1 dBFS sample peak: room for the AAC's inter-sample overshoot


def resolve(spec, lines, d):
    if isinstance(spec, (int, float)): return float(spec)
    s = spec.replace(' ', '')
    if s.startswith('end'): return d + (float(s[3:]) if len(s) > 3 else 0)
    i = int(s[1:s.index('.')]); rest = s[s.index('.') + 1:]
    base = lines[i]['t0'] if rest.startswith('t0') else lines[i]['t1']
    return base + (float(rest[2:]) if len(rest) > 2 else 0)


def frames(d): return int(round(d * FPS))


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
            sh['lines'].append(dict(who=ln['who'], say=ln['say'], t0=round(st, 3), t1=round(st + d, 3), line=bool(ln.get('line')),
                                    cam=ln.get('cam'), key=bool(ln.get('key')),
                                    env=[round(min(1, (v / emax) ** .7), 2) for v in envl], _a=a))
            cur = st + d
        d = s['d'] if 'd' in s else cur + s.get('tail', 1.5)
        sh['nf'] = frames(d); sh['d'] = sh['nf'] / FPS
        sh['cues'] = [dict({k: v for k, v in c.items() if k not in ('at', 'to')}, at=round(resolve(c['at'], sh['lines'], sh['d']), 3),
                           **({'to': round(resolve(c['to'], sh['lines'], sh['d']), 3)} if 'to' in c else {})) for c in s.get('cues', [])]
        shots.append(sh); f += sh['nf']
    return shots, f


def main():
    shots, NF = timing()
    TOTAL = NF / FPS
    n = int(TOTAL * SR); L = np.zeros((n + SR * 4, 2), np.float32)      # beds, effects, music
    VB = np.zeros_like(L); SB = np.zeros_like(L)                          # voices; the held scene
    rng = np.random.default_rng(1996)

    def put(t, x, g=1.0, p=0.0, buf=None):
        """x mono or stereo; p in -1..1"""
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
            a_, b_ = int((sh['t0'] + ln['t0'] - .25) * SR), int((sh['t0'] + ln['t1'] + .2) * SR); duck[max(0, a_):b_] = .32
    duck = LM.filt(duck, 'lowpass', 4)

    def bed(t0, x, g, p=0.0, ducked=True):
        i = int(t0 * SR); x = x * (duck[i:i + len(x)][:len(x)] if ducked else 1)
        put(t0, x, g, p)

    def blows(t0, a, b, period=1.0, g=.35, p=.2, quiet=()):
        """the press at work, off screen or on: a blow every period s, a chirp after each as the bulb goes up. quiet: spans
        (shot s) with no blow (round 2: while the Dogmatizer speaks down the line, the press is off screen and silent, so no
        blow masks his words)"""
        for tk in np.arange(a, b, period):
            if any(q0 <= tk <= q1 for q0, q1 in quiet): continue
            dk = float(duck[min(len(duck) - 1, int((t0 + tk) * SR))])          # under a line: further off
            put(t0 + tk, scene_sound.blow(rng), g * dk, p); put(t0 + tk + .12, scene_sound.chirp(), g * .12 * dk, p + .2)

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        if name == 'scene':
            put(t0, scene_sound.build(M4.score(), line_voice=V.render_line(LINE_WORDS, CAST['D'])), 1.0, buf=SB); continue
        fadebed = lambda x: LM.fade(x, .6, .8)
        if name in ('card4', 'card5'):
            put(t0 + cue['ring']['at'], LM.saw_ring(196.0, 4.0), .5); put(t0 + cue['ring']['at'], scene_sound.blow(rng), .4)
            bed(t0, fadebed(LM.congregation(d, 82.4 if name == 'card4' else 73.4)), .25, ducked=False)
        if name in ('building', 'road', 'machine', 'aftermath', 'thirteen'):
            x = LM.river(d, rng, .7 if name != 'thirteen' else .4)
            bed(t0, fadebed(x), .35, ducked=True)
        if name == 'building':
            # each year is struck by the numbering head as the counter turns over; rivets between
            y = cue['years']; ny = 5
            for k in range(ny + 1):
                put(t0 + y['at'] + (y['to'] - y['at']) * k / ny, scene_sound.blow(rng), .5, .1)
            for tk in np.arange(1.0, d - 1, .37):
                if rng.random() < .55: put(t0 + tk, LM.needle_tick(rng, .05), .18, rng.uniform(-.2, .6))
        if name == 'road':
            # Georgia Railroad (the road's tune), as recorded: surface noise and strums kept; and the hose's hiss
            gr = LM.recording('georgia_railroad', 20.0, d); bed(t0, LM.fade(gr, .8, 1.5), .55, .1)
            m = int(d * SR); hs = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [2500, 9000]) * .3
            bed(t0, LM.fade(hs, 1.0, 1.0), .25, -.2)
        if name == 'machine':
            blows(t0, .8, d - 1.0, 1.0, .28, quiet=[(l['t0'] - .15, l['t1'] + .1) for l in sh['lines'] if l['who'] == 'D'])
            put(t0 + cue['lamps']['at'], LM.bell_chord(523.3, 2.5), .14, .3)
        if name == 'thirteen':
            jh = LM.recording('john_henry', 3.0, d)
            i = int(t0 * SR); jh = jh * (.45 + .55 * duck[i:i + len(jh)])          # ducked, but kept recognisable
            put(t0, LM.fade(jh, 1.0, 1.5), .5, .1)
            mo = cue['moth']; m = int((mo['to'] - mo['at']) * SR); tt = np.arange(m) / SR
            fl = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [3000, 7000]) * (.5 + .5 * np.sin(2 * np.pi * 14 * tt)) * np.sin(np.pi * tt / tt[-1])
            put(t0 + mo['at'], fl.astype(np.float32), .05, .2)
        if name == 'aftermath':
            m = int(d * SR); tt = np.arange(m) / SR
            hum = LM.filt((np.sin(2 * np.pi * 50 * tt) + .4 * np.sin(2 * np.pi * 150 * tt)).astype(np.float32), 'bandpass', [300, 3300])
            l3 = sh['lines'][2]['t0']
            put(t0, LM.fade(hum[:int(l3 * SR)], .3, .5), .05, 0)
            c = cue['count']['at']
            for k in range(11):      # one soft tick for each car counted; car 7 has none
                put(t0 + c + .15 + k * .22, LM.needle_tick(rng) * .5, .35, -.6 + k * .11)
            dv = cue['drive']; m = int((dv['to'] - dv['at']) * SR); tt = np.arange(m) / SR; dd = m / SR
            f = 55 + 25 * np.clip(tt / dd, 0, 1); ph = 2 * np.pi * np.cumsum(f) / SR
            eng = (np.sin(ph) + .5 * np.sin(2 * ph)) * np.clip(tt / .5, 0, 1) * np.clip((dd - tt) / 1.5, 0, 1)
            put(t0 + dv['at'], eng.astype(np.float32), .2, .3)
            for k in range(int(dd * .62)):
                put(t0 + dv['at'] + .3 + k / .62, scene_sound.chime(784.0, .9, .09), .05, .3)
            jh = LM.recording('john_henry', 27.0, d - cue['john_henry']['at'])
            i = int((t0 + cue['john_henry']['at']) * SR); jh = jh * (.45 + .55 * duck[i:i + len(jh)])
            put(t0 + cue['john_henry']['at'], LM.fade(jh, .8, 2.0), .5, .1)
        if name == 'interlude':
            # Fire in a belly: John Henry (the steel-driving man) under the foundries, unfiltered; the projector's gate
            jh = LM.recording('john_henry', 12.0, d)
            bed(t0, LM.fade(jh, .8, 2.5), .55, ducked=False)
            m = int(d * SR); proj = np.zeros(m, np.float32)
            for k in np.arange(0, cue['door']['at'], 1 / 18):
                i = int(k * SR); tk = LM.needle_tick(rng, .02); proj[i:i + len(tk)] += tk[:max(0, m - i)]
            put(t0, LM.fade(proj, .5, 1.0), .1, -.2)
            dr = cue['door']['at']; mm = int((d - dr) * SR); tt = np.arange(mm) / SR
            fire = LM.filt(rng.standard_normal(mm).astype(np.float32), 'lowpass', 600) * (1 + .5 * np.sin(2 * np.pi * .7 * tt))
            put(t0 + dr, LM.fade(fire.astype(np.float32), 1.0, 1.5), .25, 0)
        if name == 'end':
            gr = LM.recording('georgia_railroad', 50.0, d)
            put(t0, LM.fade(gr, 1.0, 3.5), .5, 0)
    # voices
    for sh in shots:
        rt, wet = ROOM.get(sh['room'] or 'card', (0, 0))
        for ln in sh['lines']:
            a = ln.pop('_a'); c = CAST[ln['who']]
            put(sh['t0'] + ln['t0'], LM.reverb(a, rt, wet), .9, c.get('pan', 0.0), buf=VB)
    L_, VB_, SB_ = L[:n], VB[:n], SB[:n]
    # the bed sits at least 10 dB under the speech of its own shot, in the gaps as well as under the lines
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    for sh in shots:
        if not sh['lines'] or sh['shot'] == 'scene': continue
        i0, i1 = int(sh['t0'] * SR), int((sh['t0'] + sh['d']) * SR)
        sp = np.median([rms(VB_[int((sh['t0'] + l['t0']) * SR):int((sh['t0'] + l['t1']) * SR)]) for l in sh['lines']])
        on = np.zeros(i1 - i0, bool)
        for l in sh['lines']: on[max(0, int(l['t0'] * SR) - SR // 4):int(l['t1'] * SR) + SR // 4] = True
        win = int(.4 * SR); seg = L_[i0:i1]
        # the loudest 400 ms of bed anywhere in the shot sets the gain
        from scipy.ndimage import uniform_filter1d
        e = np.sqrt(np.maximum(uniform_filter1d((seg ** 2).mean(1), win), 0))      # (a running mean: O(n))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    # level: dialogue and beds to -17 LUFS integrated with a lookahead limiter at CEIL; the held scene keeps its own
    # dynamics (no limiter touches it) and sits at the loudness of the talk around it
    talk = L_ + VB_
    g = 1.0
    for _ in range(4):
        y = LM.limit(talk * g, CEIL); lt = LM.lufs(y); g *= 10 ** ((-17.0 - lt) / 20)
    talk = LM.limit(talk * g, CEIL)
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    # the scene: to -20 LUFS (a little under the talk); its few transient peaks (strokes, stitches) go through the same
    # limiter, which costs their onsets nothing measurable (I5's ratios are 15-50x)
    gs = 1.0
    for _ in range(4):
        y = LM.limit(SB_[i0:i1] * gs, CEIL); gs *= 10 ** ((-20.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] = LM.limit(SB_[i0:i1] * gs, CEIL); SB_[:i0] = 0; SB_[i1:] = 0
    mix = talk + SB_
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:      # written as is: C.write_wav would peak-normalise
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    # the voices alone, as mixed: speech.py measures the casting gate on it too, for comparison with the film's
    np.savez(os.path.join(TMP, 'voices.npz'), x=(VB_ * g).mean(1).astype(np.float32), sr=SR)
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots)
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom IV: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']))


if __name__ == '__main__':
    main()
