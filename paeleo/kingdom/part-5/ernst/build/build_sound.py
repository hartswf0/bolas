#!/usr/bin/env python3
"""Kingdom V · Ernst. Voices, sound and music, from the one score (script.json), after the Cyberiad's build_sound.py.

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by its CAST voice (Kokoro), measured, and placed after its 'pre' silence. A shot
   lasts as long as its speech plus its tail, rounded to whole frames; cue times written against the lines
   ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
2. Sound pass: rooms are reverbs; cues are synthesised; the two 1924 recordings keep their roles (Georgia Railroad the
   road's tune, on the eelMobile's radio; John Henry for the driver of car 7, who carries Number 13's idea) and their
   surface; the rest of the music is the stoves' own: their draught blown into pipe chords, their roar, their iron.
   The held scene's sound (lib/scene_sound.py) is laid in alone, with nothing under it, so its measurement (K5) holds.
3. Level: talk and beds to -17 LUFS through a TRUE-PEAK limiter at -2 dBTP (Part III's sample-peak limiter left
   +0.7 dBTP); the scene at -20 LUFS through the same limiter. Beds sit 10 dB under the speech of their own shot.
The picture (render.py) reads timing/kingdom.json: nothing is hand-synced."""
import os, sys, json, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))]
import common as C
import voice as V
import leitmotif as LM
import scene_sound

SR = C.SR; FPS = 24
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, 'script.json')))
CAST, SCRIPT = DATA['CAST'], DATA['SCRIPT']
SCORE = os.path.abspath(os.path.join(ROOT, '..', 'score', 'kingdom-v-score.json'))
ROOM = {'card': (0.0, 0.0), 'hill': (0.5, 0.08), 'road': (0.35, 0.05), 'night': (1.1, 0.12)}
TP_CEIL = -3.0        # the AAC encode adds about 1.3 dB of inter-sample overshoot: -2.0 measured -0.7 dBTP on film.mp4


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
        cur = 0.0; cam = s.get('cam0')
        for ln in s.get('lines', []):
            a = V.render_line(ln['say'], CAST[ln['who']])
            st = ln['at'] if 'at' in ln else cur + ln.get('pre', .6); d = len(a) / SR
            hop = SR // FPS; envl = [float(np.sqrt(np.mean(a[i:i + hop] ** 2))) for i in range(0, len(a), hop)]
            emax = max(envl) or 1
            cam = ln.get('cam', cam)
            sh['lines'].append(dict(who=ln['who'], say=ln['say'], t0=round(st, 3), t1=round(st + d, 3), cam=ln.get('cam'), key=bool(ln.get('key')),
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
    rng = np.random.default_rng(2007)
    sc = json.load(open(SCORE))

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
            a_, b_ = int((sh['t0'] + ln['t0'] - .25) * SR), int((sh['t0'] + ln['t1'] + .2) * SR); duck[max(0, a_):b_] = .32
    duck = LM.filt(duck, 'lowpass', 4)

    def bed(t0, x, g, p=0.0, ducked=True):
        i = int(t0 * SR); x = x * (duck[i:i + len(x)][:len(x)] if ducked else 1)
        put(t0, x, g, p)

    def roar(d, level, seed=1):
        """the stoves' fires as a bed: brown noise, slow flicker; level a function of shot time or a number"""
        r = np.random.default_rng(seed); m = int(d * SR); tt = np.arange(m) / SR
        x = LM.filt(r.standard_normal(m).astype(np.float32), 'lowpass', 380) * 3 + LM.filt(r.standard_normal(m).astype(np.float32), 'bandpass', [600, 2200]) * .3
        lv = level(tt) if callable(level) else level
        return LM.fade((x * lv).astype(np.float32), .8, 1.0)

    def pump_strokes(t0, a, b, g=.35):
        for k, tk in enumerate(np.arange(a + .5, b, 1.0)):
            put(t0 + tk, scene_sound.stroke(rng), g, -.6)

    def flare(d, a, b, base, k):
        """the line-fed fires' roar, flaring 0.2-0.5 s after each stroke at 1 Hz from a to b"""
        def lv(tt):
            on = np.clip((tt - a) / .5, 0, 1) * np.clip((b - tt) / .5, 0, 1)
            ph = (tt - a - .5) % 1.0
            fl = np.exp(-((ph - .35) / .12) ** 2)
            return base(tt) * (1 + k * fl * on)
        return lv

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        Ls = sh['lines']
        if name == 'scene':
            put(t0, scene_sound.build(sc), 1.0, buf=SB); continue
        fadebed = lambda x: LM.fade(x, .6, .8)
        if name in ('card5', 'card6'):
            at = cue['ring']['at']
            put(t0 + at, LM.iron_clank(rng, 98.0 if name == 'card5' else 87.3, 3.0, .9), .7)
            bed(t0, LM.draught_chord(d, 49.0 if name == 'card5' else 43.65, (0, 7, 12, 19), np.random.default_rng(5)), .3, ducked=False)
            put(t0 + at, roar(d - at, lambda tt: np.clip(tt / 2.0, 0, 1) * .5, 3), .35)
        if name == 'bus':
            bed(t0, fadebed(LM.river(d, rng, .5)), .22, ducked=False)
            # Georgia Railroad (the road's tune) on the eelMobile's radio: a wide radio band, so the record's surface stays
            r = LM.radio(LM.recording('georgia_railroad', 22.0, d), lo=180, hi=5200)
            i = int(t0 * SR); r = r * (.4 + .6 * duck[i:i + len(r)][:len(r)])
            put(t0, LM.fade(r, .4, 1.2), .55, .35)
            put(t0 + cue['bottle']['at'], LM.glass(rng), .7, .25)
        if name == 'stoves':
            chorus = [l for l in Ls if CAST[l['who']].get('chorus')]
            for k, l in enumerate(chorus):            # each stove is set down on the hill, then lit
                put(t0 + l['t0'] - .55, LM.iron_clank(rng, 150.0 + 11 * k, 1.2, .8), .55, -.5 + k * .09)
            lit = lambda tt: .12 * np.clip(sum(np.clip((tt - (l['t0'] - .2)) / .6, 0, 1) for l in chorus) / 12.0, 0, 1)
            pa = cue['pump']['at']
            put(t0, roar(d, flare(d, pa, d, lambda tt: lit(tt) * 3, .9), 7), .55, .1)
            pump_strokes(t0, pa, d - .3)
            bed(t0, LM.draught_chord(d, 55.0, (0, 7, 12, 16, 19), np.random.default_rng(12)), .22)
        if name == 'driver':
            bed(t0, fadebed(LM.river(d, rng, .8)), .3, ducked=False)
            # John Henry: Number 13's theme carries on with whoever refuses, here the driver of car 7, ducked but recognisable
            jh = LM.filt(LM.recording('john_henry', 3.0, d), 'highpass', 90)
            i = int(t0 * SR); jh = jh * (.45 + .55 * duck[i:i + len(jh)][:len(jh)])
            put(t0, LM.fade(jh, 1.0, 2.0), .6, .2)
            c = cue['climb']
            for tk in np.arange(c['at'], c['to'], .62):     # footsteps up the gravel
                st = LM.filt(rng.standard_normal(int(.08 * SR)).astype(np.float32), 'bandpass', [400, 3000]) * np.exp(-np.arange(int(.08 * SR)) / SR / .02)
                put(t0 + tk, st.astype(np.float32), .12, .3)
            put(t0, roar(d, lambda tt: .25 * np.clip((tt - c['to'] + 1) / 1.5, 0, 1), 9), .5, .1)
            s_ = cue['stick']['at']
            put(t0 + s_, scene_sound.knock(rng), .55, .1)
            put(t0 + s_ + .2, roar(1.6, lambda tt: np.sin(np.pi * np.clip(tt / 1.6, 0, 1)) * .25, 11), .6, .1)
        if name == 'y2010':
            bed(t0, roar(d, .16, 13), .7, ducked=False)
            r0 = Ls[0]['t0']
            sw = int(1.2 * SR); tt = np.arange(sw) / SR       # a radio tuned in: a sweep of static, then the voice
            st = LM.filt(rng.standard_normal(sw).astype(np.float32), 'bandpass', [600, 3000]) * np.sin(np.pi * tt / 1.2) ** 2 * .3
            put(t0 + r0 - 1.3, st.astype(np.float32), .5, .15)
            b = cue['build']
            for k, tk in enumerate(np.linspace(b['at'], b['to'], 4)):      # the preventer built: set down in four pieces
                put(t0 + tk, LM.iron_clank(rng, 120.0 - 10 * k, 1.4, .7), .5, -.3)
            bed(t0 + b['at'], LM.draught_chord(d - b['at'], 41.2, (0, 7, 10, 15), np.random.default_rng(20)), .22)
        if name == 'aftermath':
            m = int(d * SR); tt = np.arange(m) / SR
            wind = LM.filt(rng.standard_normal(m).astype(np.float32), 'lowpass', 500) * (.6 + .4 * np.sin(2 * np.pi * .07 * tt))
            bed(t0, LM.fade(wind.astype(np.float32), 1, 1), .18, ducked=False)
            bed(t0, roar(d, .14, 17), .8, .15, ducked=False)                  # one fire: the seventh
            groan = np.sin(2 * np.pi * np.cumsum(48 + 6 * np.sin(2 * np.pi * .05 * tt)) / SR) * (.8 + .2 * np.sin(2 * np.pi * .23 * tt))
            bed(t0, LM.fade(groan.astype(np.float32), 2, 2), .12, .5, ducked=False)
            ca = cue['count']['at']
            for k in range(12):                       # the count passes each door; only the seventh answers
                if k == 6: continue
                put(t0 + ca + k * .55, LM.needle_tick(rng, .05), .18, -.55 + k * .1)
            jh = LM.filt(LM.recording('john_henry', 3.0, 7.0), 'highpass', 90)
            put(t0 + cue['jh']['at'], LM.fade(jh, .3, 2.5), .55, .2)
            bed(t0, LM.draught_chord(d, 36.7, (0, 12, 19), np.random.default_rng(31)), .16)
        if name == 'bateman':
            bed(t0, roar(d, .1, 19), .6, .1, ducked=False)
            put(t0, LM.projector_run(d), .22, -.3)
            fa = cue['film']['at']
            bed(t0 + fa, LM.draught_chord(d - fa, 49.0, (0, 5, 12, 17), np.random.default_rng(41), swell=.05), .25)
        if name == 'furnaces':
            ca, cb = cue['count']['at'], cue['count']['to']
            for k in range(43):                        # furnaces 13..55 appear: a soft iron note each, quickening
                u = k / 42; tk = ca + (cb - ca) * (1 - (1 - u) ** 1.6)
                put(t0 + tk, LM.iron_clank(rng, 140 + 3 * (k % 12), .6, .2), .16, rng.uniform(-.7, .7))
            bed(t0, roar(d, lambda tt: .05 + .2 * np.clip((tt - ca) / max(.1, cb - ca), 0, 1), 23), .7, ducked=False)
            bed(t0, LM.draught_chord(d, 49.0, (0, 7, 12, 16, 19, 24), np.random.default_rng(55)), .2)
        if name == 'end':
            jh = LM.filt(LM.recording('john_henry', 18.0, d), 'highpass', 90)
            put(t0, LM.fade(jh, 1.5, 4.0), .45, 0)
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
        win = int(.4 * SR); seg = L_[i0:i1]
        from scipy.ndimage import uniform_filter1d
        e = np.sqrt(uniform_filter1d((seg ** 2).mean(1), win))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    talk = L_ + VB_
    g = 1.0
    for _ in range(4):
        y = LM.limit_tp(talk * g, TP_CEIL); lt = LM.lufs(y); g *= 10 ** ((-17.0 - lt) / 20)
    talk = LM.limit_tp(talk * g, TP_CEIL)
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    gs = 1.0
    for _ in range(4):
        y = LM.limit_tp(SB_[i0:i1] * gs, TP_CEIL); gs *= 10 ** ((-20.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] = LM.limit_tp(SB_[i0:i1] * gs, TP_CEIL); SB_[:i0] = 0; SB_[i1:] = 0
    mix = talk + SB_
    mix = LM.limit_tp(mix, TP_CEIL)
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, true peak {20 * np.log10(LM.true_peak(mix)):.2f} dBTP; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:      # written as is: C.write_wav would peak-normalise
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots)
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom V: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']))


if __name__ == '__main__':
    main()
