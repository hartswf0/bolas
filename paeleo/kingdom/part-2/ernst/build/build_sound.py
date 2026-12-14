#!/usr/bin/env python3
"""Kingdom II · Ernst. Voices, sound and music, from the one score (script.json), after the pilot's build_sound.py.

  python3 build/build_sound.py  ->  timing/kingdom.json  and  build/tmp/kingdom.wav

1. Timing pass: every line is spoken by its CAST voice (Kokoro), measured, and placed after its 'pre' silence (or 'at').
   A shot lasts as long as its speech plus its tail, rounded to whole frames; cue times written against the lines
   ('L2.t1+0.5') are resolved to seconds. The held scene is exactly 720 frames.
2. Sound pass: rooms are reverbs; cues are synthesised effects; the Eelman's glide (series/leitmotif.py) is introduced;
   the one 1924 recording (Georgia Railroad) is heard only in Boundary, on the road beyond the wall, as a record and
   through the wall as it rises; Kingdom Come's dial tone is part of the score; the held scene's sound
   (lib/scene_sound2.py) is laid in alone, with nothing else under it, so its own measurement (K5) holds.
3. Level: the whole mix to -17 LUFS integrated, through a true-peak limiter (4x oversampled) with its ceiling at
   -2 dBTP, so that the AAC of the delivered film stays under -1 dBTP (measured on the film by render.py).
The picture (render.py) reads timing/kingdom.json: nothing is hand-synced."""
import os, sys, json, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import voice as V
import leitmotif as LM
import scene_sound2

SR = LM.SR; FPS = 24
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
DATA = json.load(open(os.path.join(HERE, 'script.json')))
CAST, SCRIPT = DATA['CAST'], DATA['SCRIPT']
ROOM = {'card': (0.0, 0.0), 'night': (1.1, 0.12), 'dawn': (0.6, 0.08), 'day': (0.45, 0.06), 'dusk': (0.9, 0.1)}
CEIL_DB = -2.0
ANSWER = 'Is anybody on the line?'          # what comes back down the line: the Eelman's own words, late and thin
ANS_T = []                                   # (start, duration) of the answer in the film, written to the timing


def resolve(spec, lines, d):
    if isinstance(spec, (int, float)): return float(spec)
    s = spec.replace(' ', '')
    if s.startswith('end'): return d + (float(s[3:]) if len(s) > 3 else 0)
    i = int(s[1:s.index('.')]); rest = s[s.index('.') + 1:]
    base = lines[i]['t0'] if rest.startswith('t0') else lines[i]['t1']
    return base + (float(rest[2:]) if len(rest) > 2 else 0)


def frames(d): return int(round(d * FPS))


_WM = []


def word_times(a, say, phrases):
    """when, in a line's own audio, each phrase begins (seconds from the line's start): the recogniser's word timestamps
    on the isolated line (faster-whisper small.en, one thread); if a phrase is not found, its place by characters"""
    out = []
    try:
        from faster_whisper import WhisperModel
        from scipy.signal import resample_poly
        if not _WM: _WM.append(WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=1))
        x = resample_poly(a.astype(np.float64), 16000, SR).astype(np.float32)
        segs, _ = _WM[0].transcribe(x, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
        ws = [(w.word.strip().strip('.,!?').lower(), float(w.start)) for sg in segs for w in (sg.words or [])]
    except Exception:
        ws = []
    for ph in phrases:
        first = V.words(ph)[0]
        hit = [t for w, t in ws if w == first]
        out.append(hit[0] if hit else len(a) / SR * say.index(ph) / len(say))
    return out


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
            extra = {'turn_at': [round(st + x, 3) for x in word_times(a, ln['say'], ln['turn'])]} if ln.get('turn') else {}
            sh['lines'].append(dict(who=ln['who'], say=ln['say'], t0=round(st, 3), t1=round(st + d, 3), line=bool(ln.get('line')),
                                    cam=ln.get('cam'), key=bool(ln.get('key')), **extra,
                                    env=[round(min(1, (v / emax) ** .7), 2) for v in envl], _a=a))
            cur = st + d
        d = s['d'] if 'd' in s else cur + s.get('tail', 1.5)
        sh['nf'] = frames(d); sh['d'] = sh['nf'] / FPS
        sh['cues'] = [dict({k: v for k, v in c.items() if k not in ('at', 'to')}, at=round(resolve(c['at'], sh['lines'], sh['d']), 3),
                           **({'to': round(resolve(c['to'], sh['lines'], sh['d']), 3)} if 'to' in c else {})) for c in s.get('cues', [])]
        shots.append(sh); f += sh['nf']
    return shots, f


def crickets(d, rng, rate=1.3):
    m = int(d * SR); cr = np.zeros(m, np.float32)
    for k in range(int(d * rate)):
        c0 = rng.uniform(0, max(.1, d - .4)); i = int(c0 * SR); nn = int(.25 * SR); u = np.arange(nn) / SR
        seg = (np.sin(2 * np.pi * rng.uniform(4300, 5100) * u) * (np.sin(2 * np.pi * 30 * u) > .3) * np.sin(np.pi * u / .25)).astype(np.float32)
        cr[i:i + nn] += seg[:max(0, m - i)]
    return cr


def wind(d, rng, lo=200, hi=900):
    n = int(d * SR); t = np.arange(n) / SR
    x = LM.filt(rng.standard_normal(n).astype(np.float32), 'bandpass', [lo, hi]) * (1 + .5 * np.sin(2 * np.pi * .09 * t + rng.uniform(0, 6)))
    return (x * .3).astype(np.float32)


def car_pass(rng, d=3.0):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = LM.filt(rng.standard_normal(n).astype(np.float32), 'lowpass', 900) * np.exp(-((u - .5) / .22) ** 2)
    return x.astype(np.float32)


def main():
    shots, NF = timing()
    TOTAL = NF / FPS
    n = int(TOTAL * SR); L = np.zeros((n + SR * 4, 2), np.float32)      # beds, effects, music
    VB = np.zeros_like(L); SB = np.zeros_like(L)                          # voices; the held scene
    rng = np.random.default_rng(1994)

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
        for c in sh['cues']:
            if c['k'] == 'answer':                                        # the quiet the answer comes out of
                a_, b_ = int((sh['t0'] + c['at'] - 1.2) * SR), int((sh['t0'] + c['at'] + 1.8) * SR); duck[max(0, a_):b_] = .12
    duck = LM.filt(duck, 'lowpass', 4)

    def bed(t0, x, g, p=0.0, ducked=True):
        i = int(t0 * SR); x = x * (duck[i:i + len(x)][:len(x)] if ducked else 1)
        put(t0, x, g, p)

    for sh in shots:
        t0, d, name = sh['t0'], sh['d'], sh['shot']; cue = {c['k']: c for c in sh['cues']}
        fadebed = lambda x: LM.fade(x, .6, .8)
        if name == 'scene':
            put(t0, scene_sound2.build(), 1.0, buf=SB); continue
        if name in ('card2', 'card3'):
            put(t0 + cue['ring']['at'], LM.bell_chord(146.8 if name == 'card2' else 196.0, 4.0), .35)
            if name == 'card3': bed(t0, fadebed(LM.congregation(d, 110.0, rng=np.random.default_rng(5))), .22, ducked=False)
        if name == 'workshop':
            # the yard at night: crickets, the road beyond (a steady hum, cars passing far off), the forge breathing
            bed(t0, fadebed(crickets(d, rng)), .05, ducked=False)
            road = LM.filt(LM.river(d, rng, .5), 'lowpass', 900)
            bed(t0, fadebed(road), .16, ducked=False)
            for k in range(7): put(t0 + 1.0 + k * 3.3 + rng.uniform(0, 1), car_pass(rng), .25, rng.uniform(-.7, .7))
            tt = np.arange(int(d * SR)) / SR
            fg = LM.filt(rng.standard_normal(len(tt)).astype(np.float32), 'bandpass', [90, 700]) * (1 + .35 * np.sin(2 * np.pi * .23 * tt))
            fg *= np.clip((tt - cue['pan']['at']) / 6, 0, 1)                  # the forge comes in as the camera finds it
            put(t0, LM.fade(fg.astype(np.float32), 1, .1), .08, -.4)
        if name == 'meeting':
            bed(t0, fadebed(wind(d, rng)), .25)
            bed(t0, fadebed(LM.filt(LM.river(d, rng, .4), 'lowpass', 700)), .12)
            # birds at dawn: a few short chirps, far
            for k in range(int(d / 2.5)):
                tc = rng.uniform(0, d - 1); m = int(.09 * SR); u = np.arange(m) / SR
                f = rng.uniform(2800, 4200) * (1 + .3 * u / .09)
                ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / .09)
                put(t0 + tc, ch.astype(np.float32) * duck[int((t0 + tc) * SR)], .04, rng.uniform(-.8, .8))
            # the Eelman's leitmotif: introduced as he introduces himself, and again when he names himself
            put(t0 + cue['glide']['at'], LM.eelman_glide(4.0, 196.0, 293.7), .14, .35)
            put(t0 + cue['glide2']['at'], LM.eelman_glide(3.0, 220.0, 329.6), .12, .35)
        if name == 'boundary':
            # the road beyond: Georgia Railroad (Gid Tanner and Riley Puckett, 1924) as a record playing somewhere on the
            # road, heard through the wall: the higher the wall, the lower the cutoff
            r0, r1 = cue['rise']['at'], cue['rise']['to']
            gr = LM.surface(LM.recording('georgia_railroad', 22.0, d), np.random.default_rng(24))
            tt = np.arange(len(gr)) / SR
            h = np.clip((tt - r0) / max(.1, r1 - r0), 0, 1)
            cutoff = 3600 * (330 / 3600) ** h
            bed(t0, LM.fade(LM.through_wall(gr, cutoff), 1.0, 2.0), .5, .2)
            bed(t0, fadebed(LM.filt(LM.river(d, rng, .7), 'lowpass', 1500)) * (1 - .6 * h), .18)
            # the mason at work while the wall rises: a trowel tapping each stone home
            for tk in np.arange(r0 + .2, r1 - .2, .38):
                put(t0 + tk, LM.needle_tick(rng, .08) * 1.5 + LM.derrick_thump(180.0, .08)[:int(.08 * SR)] * .3, .3, rng.uniform(-.5, .5))
            # the vultures take their poles: one clank for each, cast iron on iron
            o0, o1 = cue['others']['at'], cue['others']['to']
            # (round 2: the window opens 2.4 s before "More vultures" and the clanks are short and lower, so they do not
            # run into the line: in round 1 they lay on it, and the recogniser heard "Where vultures")
            for k, tk in enumerate(np.linspace(o0 + .2, o1 - .2, 4)):
                c_ = scene_sound2.clang(rng, 290.0 + 30 * k, .7) * np.linspace(1, 0, int(.7 * SR)) ** 2
                put(t0 + tk, c_.astype(np.float32) * .14, 1.0, -.6 + .4 * k)
        if name == 'kingdom':
            bed(t0, fadebed(wind(d, rng, 150, 700)), .3)
            bed(t0, fadebed(crickets(d, rng, .8)), .04)
            s0, s1 = cue['sit']['at'], cue['sit']['to']
            # he climbs onto the throne: wood takes the weight
            m = int(.5 * SR); u = np.arange(m) / SR
            creak = LM.filt(rng.standard_normal(m).astype(np.float32), 'bandpass', [400, 1400]) * (np.sin(2 * np.pi * 23 * u) > .2) * np.sin(np.pi * u / .5)
            put(t0 + s0 + .6, creak.astype(np.float32), .08, .2)
            # the glide resolves into the dial tone: Kingdom Come's chord
            a, b = cue['tone']['at'], cue['tone']['to']
            put(t0 + a - 1.6, LM.eelman_glide(2.0, 196.0, 293.7), .1, .3)
            put(t0 + a, LM.dial_tone(b - a), .2, 0)
            a2, b2 = cue['tone2']['at'], cue['tone2']['to']
            put(t0 + a2, LM.dial_tone(b2 - a2), .14, 0)
            # the answer: the Eelman's own last words come back down the line, late and thin: an echo, not a voice of
            # anyone (not God, not a person). Round 2: it is heard. It comes out of the quiet after his call (the dial
            # tone stops when he hangs on the line, and comes back after the answer), in the telephone band (300-3400 Hz),
            # with a short reverb only, laid on the voice buffer (round 1 laid it on the bed, whose gain is set 10 dB
            # under the speech, which buried it 1.5 dB over the gap)
            ans = V.render_line(ANSWER, CAST['E'])
            ans = LM.filt(LM.filt(ans, 'highpass', 300, 4), 'lowpass', 3400, 4)
            ans = (np.tanh(ans * 1.4) / np.tanh(1.4)).astype(np.float32)
            ANS_T.append((t0 + cue['answer']['at'], len(ans) / SR))
            put(t0 + cue['answer']['at'], LM.reverb(ans, .5, .18), .55, 0, buf=VB)
        if name == 'interlude':
            # toward Part III: the projector's gate, and the congregation of Faith in Industry coming up under the square
            m = int(d * SR); proj = np.zeros(m, np.float32)
            for k in np.arange(0, cue['inside']['at'], 1 / 18):
                i = int(k * SR); tk = LM.needle_tick(rng, .02); proj[i:i + len(tk)] += tk[:max(0, m - i)]
            put(t0, LM.fade(proj, .5, 1.0), .14, -.2)
            put(t0, LM.fade(LM.filt(LM.river(d, rng, .6), 'lowpass', 1200), 1.5, 1.0), .14)
            cg = LM.congregation(d - cue['shrink']['at'], 110.0, rng=np.random.default_rng(5))
            put(t0 + cue['shrink']['at'], cg, .3)
        if name == 'end':
            put(t0 + 1.0, LM.eelman_glide(5.0, 196.0, 293.7), .12, 0)
            put(t0 + 6.5, LM.eelman_glide(5.0, 220.0, 329.6), .10, 0)
            put(t0 + 1.0, LM.fade(LM.dial_tone(d - 2.0), 2.0, 3.0), .03, 0)
    # voices
    for sh in shots:
        rt, wet = ROOM.get(sh['room'] or 'card', (0, 0))
        for ln in sh['lines']:
            a = ln.pop('_a'); c = CAST[ln['who']]
            put(sh['t0'] + ln['t0'], LM.reverb(a, rt, wet), .9, c.get('pan', 0.0), buf=VB)
    L_, VB_, SB_ = L[:n], VB[:n], SB[:n]
    # the bed sits at least 10 dB under the speech of its own shot (the loudest 400 ms of bed sets the gain)
    from scipy.ndimage import uniform_filter1d
    rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    for sh in shots:
        if not sh['lines'] or sh['shot'] == 'scene': continue
        i0, i1 = int(sh['t0'] * SR), int((sh['t0'] + sh['d']) * SR)
        sp = np.median([rms(VB_[int((sh['t0'] + l['t0']) * SR):int((sh['t0'] + l['t1']) * SR)]) for l in sh['lines']])
        seg = L_[i0:i1]
        e = np.sqrt(np.maximum(uniform_filter1d((seg ** 2).mean(1), int(.4 * SR)), 0))
        g = min(1.0, sp * 10 ** (-10 / 20) / max(float(e.max()), 1e-9))
        L_[i0:i1] *= g
    # level: the talk and beds to -17 LUFS; the held scene keeps its own dynamics and sits at -19 LUFS; then the whole
    # mix through the true-peak limiter
    talk = L_ + VB_
    sc0 = next(s for s in shots if s['shot'] == 'scene'); i0 = int(sc0['t0'] * SR); i1 = i0 + int(30 * SR)
    g = 1.0
    for _ in range(5):
        y = LM.limit_tp(talk * g, CEIL_DB); g *= 10 ** ((-16.8 - LM.lufs(y)) / 20)
    talk = talk * g
    gs = 1.0
    for _ in range(5):
        y = LM.limit_tp(SB_[i0:i1] * gs, CEIL_DB); gs *= 10 ** ((-19.0 - LM.lufs(y)) / 20)
    SB_[i0:i1] *= gs; SB_[:i0] = 0; SB_[i1:] = 0
    mix = LM.limit_tp(talk + SB_, CEIL_DB)
    print(f'  mix: {LM.lufs(mix):.1f} LUFS integrated, sample peak {20 * np.log10(np.abs(mix).max()):.1f} dBFS; scene {LM.lufs(mix[i0:i1]):.1f} LUFS')
    mix = np.clip(mix, -1, 1)
    import wave
    with wave.open(os.path.join(TMP, 'kingdom.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
    scene = next(s for s in shots if s['shot'] == 'scene')
    assert scene['nf'] == 720
    out = dict(fps=FPS, frames=NF, duration=TOTAL, scene_start_frame=scene['f0'], scene_start_s=scene['t0'], cast=CAST, shots=shots,
               answer=ANSWER, answer_at=[round(a, 3) for a, d in ANS_T], answer_d=[round(d, 3) for a, d in ANS_T])
    os.makedirs(os.path.join(ROOT, 'timing'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'timing', 'kingdom.json'), 'w'))
    print(f'kingdom II: {TOTAL:.2f} s, {NF} frames, scene at frame {scene["f0"]} ({scene["t0"]:.3f} s)')
    for sh in shots:
        print(f"  {sh['shot']:10s} f{sh['f0']:5d} {sh['t0']:7.2f} {sh['d']:6.2f}", ' | '.join(f"{l['who']}@{l['t0']:.1f}-{l['t1']:.1f}" for l in sh['lines']))


if __name__ == '__main__':
    main()
