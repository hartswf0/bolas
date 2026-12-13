#!/usr/bin/env python3
"""Kingdom III · Ernst. Voices, sound and music, from the one score (script.json), after the Cyberiad's build_sound.py.

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by its CAST voice (Kokoro), measured, and placed after its 'pre' silence (or 'at').
   A shot lasts as long as its speech plus its tail, rounded to whole frames; cue times written against the lines
   ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
2. Sound pass: rooms are reverbs; cues are synthesised effects; the leitmotifs (series/leitmotif.py) and the two 1924
   recordings are laid under the lines and ducked beneath them; the held scene's sound (lib/scene_sound.py) is laid in
   unchanged, with nothing else under it, so its own measurement (I5) holds.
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
LINE_WORDS = 'Telephone to glory, oh what joy divine! I can feel the current moving on the line.'   # Lehman, 1919
ROOM = {'card': (0.0, 0.0), 'hill': (0.5, 0.08), 'road': (0.35, 0.05), 'night': (1.3, 0.14), 'line': (0.25, 0.04)}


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

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        if name == 'scene':
            put(t0, scene_sound.build(C.score(), line_voice=V.render_line(LINE_WORDS, CAST['D'])), 1.0, buf=SB); continue
        fadebed = lambda x: LM.fade(x, .6, .8)
        if name in ('card3', 'card4'):
            put(t0 + cue['ring']['at'], LM.saw_ring(196.0, 4.0), .5); put(t0 + cue['ring']['at'], LM.derrick_thump(41.0, 1.5), .5)
            bed(t0, fadebed(LM.congregation(d, 82.4)), .25, ducked=False)
        if name in ('dawn', 'machines', 'premise', 'rites', 'aftermath', 'thirteen'):
            dens = 1.0 if name != 'premise' else .6
            x = LM.river(d, rng, dens)
            if name == 'rites':   # the hush: everything drops before the scene
                hu = cue['hush']['at']; tt = np.arange(len(x)) / SR; x = x * np.clip(1 - (tt - hu) / 1.0, 0, 1)
            bed(t0, fadebed(x), .55 if name in ('dawn', 'rites', 'thirteen') else .35, ducked=False)
        if name == 'dawn':
            # Georgia Railroad (the road's tune) on a car radio, up under the river before the first line, then under the talk
            r = LM.radio(LM.recording('georgia_railroad', 22.0, d)); bed(t0, LM.fade(r, .05, .8), .7, .5)
            g = cue['glide']['at']; put(t0 + g, LM.eelman_glide(2.4, 220, 330), .18, .4)
        if name == 'machines':
            bed(t0, fadebed(LM.sequence(d, 66, (0, 7, 12, 7, 3, 7), 196.0, rng)), .22)
            put(t0 + cue['saw']['at'], LM.saw_ring(587.0, 2.5), .35, -.3)
            for k in range(2): put(t0 + cue['tower']['at'] + .5 * k, LM.derrick_thump(44.0, 1.0), .7, 0)
            for k in range(5): put(t0 + cue['stitcher']['at'] + .18 * k, LM.needle_tick(rng), .6, .3)
        if name in ('premise', 'aftermath'):
            bed(t0, fadebed(LM.congregation(d, 110.0, rng=np.random.default_rng(5 if name == 'premise' else 9))), .3)
        if name == 'aftermath':   # Number 13's theme returns after 'I saw thirteen': the departure's own phrase (recording s 3.0-7.5)
            jh = LM.filt(LM.recording('john_henry', 3.0, 4.5), 'highpass', 120)
            put(t0 + cue['jh_echo']['at'], LM.fade(jh, .3, 1.5), .5, .2)
        if name == 'premise':
            for k in range(13):   # the count: thirteen soft ticks, one for each car as it is counted
                put(t0 + cue['count']['at'] + .1 + k * .12, LM.needle_tick(rng) * (.4 if k < 12 else .9), .35, -.6 + k * .1)
        if name == 'rites':
            b = cue['burden']
            for tk in np.arange(b['at'], b['to'], .09):
                lk = LM.needle_tick(rng, .03); put(t0 + tk, lk, .25, -.2)
            put(t0 + b['to'] - .3, LM.derrick_thump(60.0, .8), .6, 0)
            c = cue['consecrate']; m = int((c['to'] - c['at']) * SR); tt = np.arange(m) / SR
            sh_ = sum(np.sin(2 * np.pi * f * tt) for f in (1318.5, 1760.0, 1975.5, 2637.0)) / 4 * np.sin(np.pi * tt / (m / SR)) ** 2
            sparks = LM.filt(((rng.random(m) > .997) * rng.uniform(-1, 1, m)).astype(np.float32), 'highpass', 2500)
            put(t0 + c['at'], (sh_ * .25 + sparks).astype(np.float32), .35, .1)
        if name == 'thirteen':
            dp = cue['depart']
            m = int((dp['to'] - dp['at']) * SR); tt = np.arange(m) / SR; dd = m / SR
            f = 50 + 60 * np.clip(tt / dd, 0, 1); ph = 2 * np.pi * np.cumsum(f) / SR
            eng = (np.sin(ph) + .5 * np.sin(2 * ph)) * np.clip(tt / .5, 0, 1) * np.clip((dd - tt) / 1.5, 0, 1)
            put(t0 + dp['at'], eng.astype(np.float32), .25, .3)
            jh = LM.filt(LM.recording('john_henry', 3.0, d), 'highpass', 120)
            i = int(t0 * SR); jh = jh * (.45 + .55 * duck[i:i + len(jh)])          # ducked, but kept recognisable
            put(t0, LM.fade(jh, 1.0, 2.5), .55, .2)
        if name == 'scar':
            x = LM.congregation(d, 73.4, parts=(1, 3 / 2, 2), cents=6, rng=np.random.default_rng(13))
            bed(t0, fadebed(x), .3)
            m = int(d * SR); tt = np.arange(m) / SR
            cr = np.zeros(m, np.float32)
            for k in range(int(d * 1.3)):          # crickets in the field, far off
                c0 = rng.uniform(0, d - .4); i = int(c0 * SR); nn = int(.25 * SR); u = np.arange(nn) / SR
                cr[i:i + nn] += (np.sin(2 * np.pi * 4700 * u) * (np.sin(2 * np.pi * 30 * u) > .3) * np.sin(np.pi * u / .25)).astype(np.float32)
            bed(t0, cr * .05, 1.0, rng.uniform(-.8, .8))
            put(t0 + d - 4.2, LM.eelman_glide(3.5, 330, 220), .14, .4)
        if name == 'interlude':
            gr = LM.recording('georgia_railroad', 40.0, d)
            bed(t0, LM.fade(gr, .8, 2.0), .5)
            m = int(d * SR); proj = np.zeros(m, np.float32)
            for k in np.arange(0, d, 1 / 18):      # the projector: 18 frames a second
                i = int(k * SR); tk = LM.needle_tick(rng, .02); proj[i:i + len(tk)] += tk[:max(0, m - i)]
            put(t0, LM.fade(proj, .5, 1.0), .12, -.2)
            dl = sh['lines'][0]; m = int((dl['t1'] - dl['t0'] + 1.0) * SR); tt = np.arange(m) / SR
            hymn = np.sin(2 * np.pi * 233.1 * tt) * .5 + np.sin(2 * np.pi * 466.2 * tt) * .2
            put(t0 + dl['t0'] - .5, LM.fade(LM.filt(hymn.astype(np.float32), 'bandpass', [300, 3300]), .4, .4), .07, 0)
            sw = cue['switchboard']['at']
            for k, tk in enumerate(np.arange(sw, d - .1, .25)):   # the switchboard: a relay closes as each row of jacks lights
                lk = LM.needle_tick(rng, .015); put(t0 + tk, lk, .3 if k % 9 == 0 else .14, -.4 + .1 * (k % 9))
        if name == 'end':
            jh = LM.filt(LM.recording('john_henry', 18.0, d), 'highpass', 120)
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
        on = np.zeros(i1 - i0, bool)
        for l in sh['lines']: on[max(0, int(l['t0'] * SR) - SR // 4):int(l['t1'] * SR) + SR // 4] = True
        win = int(.4 * SR); seg = L_[i0:i1]
        # the loudest 400 ms of bed anywhere in the shot sets the gain
        e = np.sqrt(np.convolve((seg ** 2).mean(1), np.ones(win) / win, 'same'))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    # level: dialogue and beds to -17 LUFS integrated with a lookahead limiter at -1 dBFS; the held scene keeps its own
    # dynamics (no limiter touches it) and sits at the loudness of the talk around it
    talk = L_ + VB_
    g = 1.0
    for _ in range(4):
        y = LM.limit(talk * g, .89); lt = LM.lufs(y); g *= 10 ** ((-17.0 - lt) / 20)
    talk = LM.limit(talk * g, .89)
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    # the scene: to -20 LUFS (a little under the talk); its few transient peaks (strokes, stitches) go through the same
    # limiter, which costs their onsets nothing measurable (I5's ratios are 15-50x)
    gs = 1.0
    for _ in range(4):
        y = LM.limit(SB_[i0:i1] * gs, .89); gs *= 10 ** ((-20.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] = LM.limit(SB_[i0:i1] * gs, .89); SB_[:i0] = 0; SB_[i1:] = 0
    mix = talk + SB_
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:      # written as is: C.write_wav would peak-normalise
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots)
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom III: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']))


if __name__ == '__main__':
    main()
