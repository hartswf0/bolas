#!/usr/bin/env python3
"""Kingdom I · Ernst. Voices, sound and music, from the one score (script.json), after the Cyberiad's build_sound.py and
the Part III pilot's.

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by its CAST voice (Kokoro), measured, and placed after its 'pre' silence (or 'at').
   A shot lasts as long as its speech plus its tail, rounded to whole frames; cue times written against the lines
   ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
2. Sound pass: rooms are reverbs; cues are synthesised effects (series/leitmotif.py, extended in this part with iron,
   forge, road and telephone sounds); Georgia Railroad (1924) is the road, heard faint from passing cars' radios; the
   held scene's sound (lib/scene_sound.py), with the caller's words in it, is laid in alone, so K5 is measured on it.
The picture (render.py) reads timing/kingdom.json: nothing is hand-synced."""
import os, sys, json, math
import numpy as np
from scipy.ndimage import uniform_filter1d

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import voice as V
import leitmotif as LM
import scene_sound
import scene1

SR = LM.SR; FPS = 24
CEIL = .74                      # limiter ceiling (-2.6 dBFS): AAC and inter-sample peaks stay under -1 dBTP
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, 'script.json')))
CAST, SCRIPT = DATA['CAST'], DATA['SCRIPT']
ROOM = {'card': (0.0, 0.0), 'sky': (1.6, 0.16), 'night': (1.1, 0.10), 'forge': (0.6, 0.12)}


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
            a = V.render_line(ln['say'], CAST[ln['who']], False)
            st = ln['at'] if 'at' in ln else cur + ln.get('pre', .6); d = len(a) / SR
            hop = SR // FPS; envl = [float(np.sqrt(np.mean(a[i:i + hop] ** 2))) for i in range(0, len(a), hop)]
            emax = max(envl) or 1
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
    n = int(TOTAL * SR); L = np.zeros((n + SR * 6, 2), np.float32)       # beds, effects, music
    VB = np.zeros_like(L); SB = np.zeros_like(L)                          # voices; the held scene
    rng = np.random.default_rng(1989)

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
        if sh['shot'] == 'scene': continue
        for ln in sh['lines']:
            a_, b_ = int((sh['t0'] + ln['t0'] - .25) * SR), int((sh['t0'] + ln['t1'] + .2) * SR); duck[max(0, a_):b_] = .35
    duck = LM.filt(duck, 'lowpass', 4)

    def bed(t0, x, g, p=0.0, ducked=True):
        i = int(t0 * SR)
        if ducked:
            dk = duck[i:i + len(x)]
            x = x * (dk[:, None] if x.ndim == 2 else dk)[:len(x)]
        put(t0, x, g, p)

    def night_air(d, k=1.0):
        m = int(d * SR)
        return LM.fade(LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [1800, 7000]) * .05 * k, .8, .8)

    def sweeps_of(sh): return [c['at'] for c in sh['cues'] if c['k'] == 'sweep']

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        fadebed = lambda x: LM.fade(x, .6, .8)
        if name == 'scene':
            caller = V.render_line(sh['lines'][0]['say'], CAST['C'])
            assert sh['lines'][0]['t1'] <= 24.0, 'the caller must finish by 24.0 s (score VOICE)'
            S = scene_sound.build(scene1.score(), caller, scene1.adam_ring_t())
            i30 = int(30 * SR)
            put(t0, S[:i30], 1.0, buf=SB); put(t0 + 30.0, S[i30:], 1.0)      # the tails (dial tone, Adam's ring) run on
            continue
        if name in ('card1', 'card2'):
            put(t0 + cue['ring']['at'], LM.anvil(880.0 if name == 'card1' else 988.0, 2.4), .45)          # the anvil: Adam's own ring is kept for once
            bed(t0, fadebed(LM.congregation(d, 73.4, parts=(1, 3 / 2, 2), rng=np.random.default_rng(3))), .22, ducked=False)
        if name in ('sky', 'adam', 'men', 'after', 'fall'):
            bed(t0, fadebed(LM.river(d, rng, .5)), .18 if name in ('sky', 'fall') else .22, ducked=False)
            put(t0, night_air(d), 1.0)
        if name == 'sky':
            # the river of cars below: one passing every second or two
            tt = 1.0
            while tt < d - 1.5:
                put(t0 + tt, LM.car_pass(rng.uniform(1.4, 2.4), np.random.default_rng(int(tt * 10)), 200, 1400), .12 * rng.uniform(.6, 1.0))
                tt += rng.uniform(.9, 1.8)
            r = cue['radio']; dd = r['to'] - r['at'] + 1.5
            rad = LM.radio(LM.recording('georgia_railroad', 22.0, dd), 500, 2800)
            u = np.linspace(0, 1, len(rad)); rad = rad * np.sin(np.pi * u) ** 1.5
            m = len(rad); pan = np.linspace(-.8, .8, m)
            put(t0 + r['at'], np.stack([rad * np.cos((pan + 1) * np.pi / 4), rad * np.sin((pan + 1) * np.pi / 4)], 1).astype(np.float32) * 1.4, .3)
            put(t0 + .3, LM.iron_ring(1661.0, 3.0, .3) * .2, .4, -.4)             # the star: a high glint
        if name == 'forge':
            bed(t0, fadebed(LM.forge_sequence(d, 56, root=147.0, rng=rng)), .35)
            m = int(d * SR); fire = LM.filt(rng.standard_normal(m).astype(np.float32), 'lowpass', 700) * .25
            cr = np.zeros(m, np.float32)
            for _ in range(int(d * 9)):
                i = int(rng.uniform(0, d - .05) * SR); c = LM.click(rng, .03, rng.uniform(.1, .4), 1500, 8000, .002); cr[i:i + len(c)] += c[:m - i]
            put(t0, LM.fade(fire + cr, .8, .8), .5, -.2)
            r = cue['rivets']
            for k, tk in enumerate(np.arange(r['at'], r['to'], .62)):
                put(t0 + tk, LM.rivet_hit(rng, 1150 + 40 * (k % 3)), .55, .1)
            a = cue['arc']['at']; m = int(1.4 * SR); u = np.arange(m) / SR
            arc = LM.filt(rng.standard_normal(m).astype(np.float32), 'highpass', 900) * (.6 + .4 * np.sin(2 * np.pi * 100 * u)) * np.clip(u / .05, 0, 1) * np.clip((1.4 - u) / .1, 0, 1)
            put(t0 + a, arc * .3, .5, .2)
        if name in ('adam', 'men', 'after'):
            for k, s in enumerate(sweeps_of(sh)):
                put(t0 + s - .35, LM.car_pass(1.6, np.random.default_rng(300 + k)), .3)
        if name == 'adam':
            c = cue['cross']; m = int((c['to'] - c['at']) * SR); u = np.arange(m) / m
            tear = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [1200, 6000]) * (np.sin(np.pi * u) ** 2) * (.5 + .5 * (rng.random(m) > .7))
            put(t0 + c['at'], tear, .08, -.3)
        if name == 'men':
            mc = cue['men']; ts = np.linspace(mc['at'], mc['to'] - .3, 5)
            for k, tk in enumerate(ts):
                put(t0 + tk, LM.rivet_hit(rng, 700.0 + 60 * k, .5), .4, -.5 + .25 * k)
                put(t0 + tk, LM.click(rng, .15, .5, 100, 3000, .01, thud=.8), .5, -.5 + .25 * k)
        if name == 'after':
            g = cue['grow']
            bed(t0 + g['at'] - .5, LM.fade(LM.forge_sequence(g['to'] - g['at'] + 3.0, 72, root=110.0, rng=rng), 1.0, 2.0), .35)
            for k, tk in enumerate(np.arange(g['at'], g['to'], .45)):
                put(t0 + tk, LM.rivet_hit(rng, 900 + 60 * (k % 4)), .3, -.6 + (k % 5) * .3)
        if name == 'fall':
            fa = cue['fall']; dd = fa['to'] - fa['at']; m = int(dd * SR); u = np.arange(m) / SR
            f = 2400 * (90 / 2400) ** (u / dd)
            wh = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.clip(u / .4, 0, 1) * .4
            rum = LM.filt(rng.standard_normal(m).astype(np.float32), 'lowpass', 300) * (u / dd) ** 2 * 1.5
            put(t0 + fa['at'], (wh + rum).astype(np.float32), .45, 0)
            put(t0 + fa['to'], LM.fade(LM.filt(rng.standard_normal(int(3.5 * SR)).astype(np.float32), 'lowpass', 120, 2) * np.exp(-np.arange(int(3.5 * SR)) / SR / .9).astype(np.float32) * 2.5, .005, .5), .9, 0)
            put(t0 + fa['to'], LM.click(rng, .8, 2.0, 40, 3000, .08, thud=2.0), .9, 0)
        if name == 'interlude':
            gr = LM.recording('georgia_railroad', 44.0, d)
            bed(t0, LM.fade(gr, .8, 2.0), .42, ducked=False)
            m = int(d * SR); proj = np.zeros(m, np.float32)
            for k in np.arange(0, d, 1 / 18):
                i = int(k * SR); tk = LM.needle_tick(rng, .02); proj[i:i + len(tk)] += tk[:max(0, m - i)]
            put(t0, LM.fade(proj, .5, 1.0), .1, -.2)
            sw = cue['switchboard']['at']
            for k, tk in enumerate(np.arange(sw, d - .1, .25)):
                lk = LM.needle_tick(rng, .015); put(t0 + tk, lk, .3 if k % 7 == 0 else .14, -.4 + .1 * (k % 9))
            dt = LM.filt(LM.dial_tone(d - sw), 'highpass', 300, 4)
            put(t0 + sw, LM.fade(dt, .3, 1.2), .06, .3)
        if name == 'end':
            gr = LM.recording('georgia_railroad', 18.5, d)
            put(t0, LM.fade(gr, 1.5, 4.0), .42, 0)
    # voices (outside the held scene)
    for sh in shots:
        if sh['shot'] == 'scene':
            for ln in sh['lines']: ln.pop('_a', None)
            continue
        rt, wet = ROOM.get(sh['room'] or 'card', (0, 0))
        for ln in sh['lines']:
            a = ln.pop('_a'); c = CAST[ln['who']]
            put(sh['t0'] + ln['t0'], LM.reverb(a, rt, wet), .9, c.get('pan', 0.0), buf=VB)
    L_, VB_, SB_ = L[:n], VB[:n], SB[:n]
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    # the bed sits at least 10 dB under the speech of its own shot
    for sh in shots:
        if not sh['lines'] or sh['shot'] == 'scene': continue
        i0, i1 = int(sh['t0'] * SR), int((sh['t0'] + sh['d']) * SR)
        sp = np.median([rms(VB_[int((sh['t0'] + l['t0']) * SR):int((sh['t0'] + l['t1']) * SR)]) for l in sh['lines']])
        win = int(.4 * SR); seg = L_[i0:i1]
        e = np.sqrt(uniform_filter1d((seg ** 2).mean(1), win))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    talk = L_ + VB_
    g = 1.0
    for _ in range(5):
        y = LM.limit(talk * g, CEIL); g *= 10 ** ((-17.0 - LM.lufs(y)) / 20)
    talk = LM.limit(talk * g, CEIL)
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    gs = 1.0
    for _ in range(5):
        y = LM.limit(SB_[i0:i1] * gs, CEIL); gs *= 10 ** ((-19.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] = LM.limit(SB_[i0:i1] * gs, CEIL); SB_[:i0] = 0; SB_[i1:] = 0
    mix = talk + SB_
    mix = LM.limit(mix, CEIL)
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots)
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom I: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']))


if __name__ == '__main__':
    main()
