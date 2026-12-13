"""SCION 47 · the sound score, built first. Every sound is an event with a time, a kind, who makes it, how it is made, and the
action it causes. The picture (picture.py) reads only this file and the stage; it never reads the held-still score directly.
From the score we take only the facts the brief holds still: the stroke and stitch times, each soul's own pace (the phase
of its sway, turned here into the beats on which it sings), the voice's pace, and the river's crawl.

Writes ../sound-score.json.
"""
import json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools')); sys.path.insert(0, HERE)
import common as C
import voice as V
from stage import *

NUM = {1: [['W', 'AH', 'N']], 2: [['T', 'UW']], 3: [['TH', 'R', 'IY']], 4: [['F', 'AO', 'R']], 5: [['F', 'AY', 'V']],
       6: [['S', 'IH', 'K', 'S']], 7: [['S', 'EH'], ['V', 'AH', 'N']], 8: [['EY', 'T']], 9: [['N', 'AY', 'N']],
       10: [['T', 'EH', 'N']], 11: [['IH'], ['L', 'EH'], ['V', 'AH', 'N']], 12: [['T', 'W', 'EH', 'L', 'V']],
       13: [['TH', 'ER'], ['T', 'IY', 'N']]}
WORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve', 13: 'thirteen'}
SYL = {'fa': ['F', 'AA'], 'sol': ['S', 'OW', 'L'], 'la': ['L', 'AA'], 'mi': ['M', 'IY'], 'do': ['D', 'OW']}
# four parts, open fifths, as a shape-note class sings them; each soul a few cents off its part, so the voices beat
PART_HZ = {'fa': 110.0, 'sol': 164.81, 'la': 220.0, 'mi': 329.63, 'do': 293.66}
FSCALE = {'fa': 1.0, 'sol': 1.06, 'la': 1.14, 'mi': 1.2, 'do': 1.12}
# the voice on the line: the refrain words of F. M. Lehman's "The Royal Telephone" (published 1919, US public domain text),
# recited on one tone, two seconds to the bar, so its downbeats fall where the score's voice phase is zero (15, 17, 19, 21, 23 s)
LYRIC = [(14.50, .25, 'Tel', ['T', 'EH', 'L'], 220), (14.75, .25, 'e', ['AH'], 220), (15.00, .5, 'phone', ['F', 'OW', 'N'], 220),
         (15.50, .5, 'to', ['T', 'UW'], 220), (16.00, .5, 'glo', ['G', 'L', 'OW'], 220), (16.50, .5, 'ry', ['R', 'IY'], 196),
         (17.00, .5, 'oh', ['OW'], 220), (17.50, .5, 'what', ['W', 'AH', 'T'], 220), (18.00, .5, 'joy', ['JH', 'OY'], 220),
         (18.50, .5, 'di', ['D', 'IH'], 247), (19.00, 1.2, 'vine', ['V', 'AY', 'N'], 220), (20.50, .25, 'I', ['AY'], 220),
         (20.75, .25, 'can', ['K', 'AE', 'N'], 220), (21.00, .5, 'feel', ['F', 'IY', 'L'], 220), (21.50, .5, 'the', ['DH', 'AH'], 220),
         (22.00, .5, 'cur', ['K', 'ER'], 220), (22.50, .5, 'rent', ['R', 'EH', 'N', 'T'], 220), (23.00, .25, 'mov', ['M', 'UW', 'V'], 220),
         (23.25, .25, 'ing', ['IH', 'NG'], 220), (23.50, .25, 'on', ['AA', 'N'], 220), (23.75, .25, 'the', ['DH', 'AH'], 220),
         (24.00, .6, 'line', ['L', 'AY', 'N'], 220)]

def word_phones(sylls, t0, dur):
    n = len(sylls); out = []
    for k, s in enumerate(sylls): out += V.phones(s, t0 + k * dur / n, dur / n)
    return out

SUB = 8   # the pulse is kept at eighth-cycles: every 8th pulse is a downbeat (a sung syllable), the 4th an upbeat
def beats_from_phase(ph_unwrapped, ts, sub=1):
    """times where the unwrapped phase crosses a multiple of 2*pi/sub going up; with sub=1, the soul's downbeats"""
    out = []; q = 2 * math.pi / sub
    for k in range(len(ts) - 1):
        a, b = ph_unwrapped[k], ph_unwrapped[k + 1]
        for m in range(int(math.floor(a / q)) + 1, int(math.floor(b / q)) + 1):
            u = (q * m - a) / (b - a); out.append((round(ts[k] + u * (ts[k + 1] - ts[k]), 4), m % sub == 0))
        for m in range(int(math.floor(b / q)) + 1, int(math.floor(a / q)) + 1):   # pulled back across a pulse (the lock): that pulse is taken back
            out.pop()
    return out

def own_phase(sc, i, t, lock=(15.0, 16.0)):
    """each soul's pace, from the score's own frequencies; the pull into the voice's phase is taken by the nearest whole
    turn fixed at mid-lock, so the phase never jumps (the score's wrap jumps once, for the fastest soul, at 15.58 s)"""
    F = sc['frequencies_hz']; FV = sc['voice_hz']; T = sc['together_t']; rel = sc['stitches'][-1]
    if i == 12: return 2 * math.pi * F[12] * (t - 18.0) + math.pi / 2
    free = 2 * math.pi * F[i] * (t - T); psi = 2 * math.pi * FV * (t - T)
    mid = sum(lock) / 2; n = round((2 * math.pi * (F[i] - FV) * (mid - T)) / (2 * math.pi))
    if t < lock[0]: return free
    def sm_(a, b, x): u = min(1, max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u)
    if t < rel: return free - sm_(*lock, t) * (free - psi - 2 * math.pi * n)
    return 2 * math.pi * FV * (rel - T) + 2 * math.pi * n + 2 * math.pi * F[i] * (t - rel)

def build():
    sc = C.score(); ts = np.array([f['t'] for f in sc['frames']])
    E = []; ev = lambda **k: E.append(k)
    strokes, stitches, gap = sc['strokes'], sc['stitches'], sc['missing_stroke']
    lock0, lock1 = 15.0, 16.0; release = stitches[-1]
    # ---- the river: a drone that crawls; the engines rise at 28.0 and the river moves on
    ev(t=0.0, dur=30.0, kind='river', who='river', sound='low engine drone and tyre hiss, wide', action='thirteen cars crawl nose to tail at 0.003 W/s', crawl=0.003)
    # ---- the Saw: twelve struck strokes, each lifts one soul out of its car; the first opens the hole
    for k, t in enumerate(strokes):
        ev(t=t, dur=1.2, kind='stroke', who='saw', k=k + 1, sound='struck iron (inharmonic partials) and a crack of sky',
           action=f'the blade strikes the sky; soul {k + 1} rises out of car {k + 1} over 1.2 s; the first hole widens to {0.25 + 0.75 * (k + 1) / 12:.3f}' + ('; the first hole opens' if k == 0 else ''),
           hole1_open=round(0.25 + 0.75 * (k + 1) / 12, 4), soul=k)
        # each soul calls its own number as it comes out (shape-note practice: the number is called before the singing)
        ph = word_phones(NUM[k + 1], t + .12, .30 if k + 1 not in (7, 11) else .34)
        ev(t=round(t + .12, 3), dur=round(ph[-1][1] + ph[-1][2] - t - .12, 3), kind='call', who=f'soul {k + 1}', soul=k, word=WORDS[k + 1],
           phonemes=[[p, round(a, 4), round(d, 4)] for p, a, d in ph], f0=PART_HZ[SHAPES[k % 4]] * 2 ** ((k - 5.5) * 3 / 1200) * (1.5 if k % 4 == 0 else 1.25),
           sound='a called number, falling pitch', action='the soul\'s mouth takes the visemes of its number')
    ev(t=gap, dur=0.0, kind='silence', who='saw', span=[8.98, 9.5], sound='nothing: every sound is gated down from 8.98 to 9.5 s; no stroke, no thirteenth number',
       action='the blade draws back for a thirteenth stroke and holds; the twelve shut their mouths, hold their hands up and look down at the thirteenth car; the thirteenth, in its car, does not answer')
    # ---- the souls' own singing: each sings its shape syllable on its own downbeat (where its sway passes centre going right)
    beats = {}
    for i in range(13):
        ph = np.array([own_phase(sc, i, t) for t in ts])
        # the pulse: every eighth of a cycle of the soul's own phase (taken from the score); pulse m has phase 2*pi*m/SUB
        bt = beats_from_phase(ph, ts, SUB)
        q = 2 * math.pi / SUB; m0 = int(math.floor(ph[0] / q)) + 1
        allp = [b for b, _ in bt]; down = [b for b, isdown in bt if isdown]
        d0 = allp[1] - allp[0]; d1 = allp[-1] - allp[-2]
        pre = [round(allp[0] - d0 * k, 4) for k in range(SUB, 0, -1)]
        beats[i] = dict(pulses=pre + allp + [round(allp[-1] + d1 * (k + 1), 4) for k in range(SUB)], m0=m0 - SUB, downbeats=down, sub=SUB)
    vis = lambda i, t: sc['frames'][min(719, int(round(t * 24)))]['souls'][i]
    for i in range(13):
        shape = SHAPES[i % 4] if i < 12 else 'do'
        for b in beats[i]['downbeats']:
            s = vis(i, b)
            if i < 12:
                if b < 9.4 or not s['visible']: continue
                if b < lock0: g = 1.0
                elif b < lock1: g = max(0.0, 1 - (b - lock0) / (lock1 - lock0))   # falling into step: their own voices give way
                elif b < release: continue                                           # held: they mouth the voice and sing nothing of their own
                else: g = .85 * s['out'] + .15
                if g <= .05: continue
            else:
                if not s['visible'] or b < 18.3: continue
                g = 1.0 * max(.3, s['out'])
            f0 = PART_HZ[shape] * 2 ** (((i - 5.5) * 3 if i < 12 else 0) / 1200)
            ph = V.phones(SYL[shape], b - .07, .42)
            ev(t=round(b - .07, 4), dur=.42, kind='syllable', who=f'soul {i + 1}', soul=i, shape=shape, gain=round(g, 3), f0=round(f0, 3), beat=b,
               phonemes=[[p, round(a, 4), round(dd, 4)] for p, a, dd in ph], sound=f'"{shape}" sung on its own downbeat',
               action='the hand comes down on the beat; the mouth takes the syllable; the sway passes centre going right')
    # ---- the unison: not a separate sound but the moment every free soul's downbeat lands at once
    ev(t=sc['together_t'], dur=0.0, kind='unison', who='the twelve', sound='all twelve syllables at once: one chord, the voices beating against each other',
       action='twelve hands come down together; for one beat they swing as one, then drift')
    # ---- the second hole: a dial tone opens it; a click lets the line down; the voice comes down the line
    ev(t=13.5, dur=1.0, kind='carrier', who='superstructure', sound='dial tone (350 + 440 Hz), line hum', action='the square hole opens over 1.0 s, higher than the first', hole2_open=[13.5, 14.5])
    ev(t=14.5, dur=0.5, kind='line_click', who='superstructure', sound='a relay click', action='the line drops from the square hole over 0.5 s')
    vphon = []
    for t, d, w, phs, f0 in LYRIC:
        ph = V.phones(phs, t - (.04 if V.is_vowel(phs[0]) else .07), d); vphon += ph
        ev(t=t, dur=d, kind='voice', who='the voice', word=w, f0=f0, phonemes=[[p, round(a, 4), round(dd, 4)] for p, a, dd in ph],
           sound='one voice on a line: telephone band (300-3400 Hz), slightly saturated, crackle', action='the square hole\'s light follows the voice; the locked souls\' mouths take its visemes')
    voice_beats = [15.0, 17.0, 19.0, 21.0, 23.0]
    ev(t=lock0, dur=lock1 - lock0, kind='lock', who='the twelve', voice_beats=voice_beats, sound='the twelve voices thin out and stop; only the line is left',
       action='strings come down from the line to each of the twelve; their downbeats move onto the voice\'s and stay there; their mouths move with the voice, not their own')
    # ---- the hoist: the hook comes down the line one ratchet click at a time; the catch stops it
    clicks = [round(17.5 + .1 * j, 3) for j in range(25)]
    for j, t in enumerate(clicks):
        ev(t=t, dur=.02, kind='ratchet', who='hoist', depth=round((j + 1) / 26, 4), sound='ratchet click', action=f'the hook drops one notch (to {(j + 1) / 26:.3f} of the way)')
    ev(t=20.0, dur=.5, kind='catch', who='hoist', depth=1.0, sound='a heavy catch: the pawl locks', action='the hook stops above the thirteenth and hangs still; the twelve turn their eyes to the thirteenth')
    # ---- the thirteenth: a breath in its car, then it climbs out late and calls its own number
    ev(t=17.78, dur=.3, kind='breath', who='soul 13', soul=12, sound='an in-breath (band noise, rising)', action='the thirteenth\'s mouth opens to breathe; it climbs out at 18.0 (rise 1.3 s)', phonemes=[['BREATH', 17.78, .3]])
    ph = word_phones(NUM[13], 18.24, .52)
    ev(t=18.24, dur=.52, kind='call', who='soul 13', soul=12, word='thirteen', f0=PART_HZ['do'] * 1.25, phonemes=[[p, round(a, 4), round(d, 4)] for p, a, d in ph],
       sound='its own number, called late', action='the thirteenth\'s mouth takes the visemes of its number')
    # ---- the Stitcher
    ev(t=21.5, dur=.5, kind='creak', who='stitcher', sound='iron creak rising', action='the Stitcher\'s arm unfolds and reaches up to the square hole')
    for k, t in enumerate(stitches):
        ev(t=t, dur=.15, kind='stitch', who='stitcher', k=k + 1, sound='needle punch and thread pulled tight',
           action=f'the needle goes through; the square hole closes a fifth (open {1 - (k + 1) / 5:.1f}); the voice drops a fifth', hole2_open=round(1 - (k + 1) / 5, 3), voice_gain=round(1 - (k + 1) / 5, 3))
    ev(t=release, dur=.6, kind='twang', who='hoist', sound='the line goes slack: a plucked wire falling in pitch', action='the line and the hook go slack and fall; the strings let go of the twelve')
    ev(t=25.0, dur=.3, kind='thud', who='hoist', sound='a soft thud below the hill', action='the line and hook are gone')
    # ---- going home: each soul lands in its car with a small latch
    for i in range(13):
        fr = sc['frames']; vis_t = [f['t'] for f in fr if f['souls'][i]['visible']]
        home = round(vis_t[-1] + 1 / 24, 4)
        down0 = next(f['t'] for f in fr if f['t'] > 24.4 and f['souls'][i]['state'] == 'DESCENDING')
        ev(t=home, dur=.08, kind='landing', who=f'soul {i + 1}', soul=i, descend=[round(down0 - 1 / 24, 4), home], sound='a car-door latch',
           action=f'soul {i + 1} descends from {down0 - 1/24:.2f} s and is back in car {i + 1}; its mouth closes')
    ev(t=28.0, dur=2.0, kind='rev', who='river', sound='engines rise, tyres', action='the cars accelerate (0.06 W/s^2): the river moves on', acc=0.06)
    ev(t=2.0, dur=28.0, kind='shimmer', who='first hole', sound='a high soft cluster, louder as the hole widens; it never stops', action='the first hole stays open to the end')
    E.sort(key=lambda e: (e['t'], e['kind']))
    rise = {i: [strokes[i], strokes[i] + 1.2] for i in range(12)}; rise[12] = [18.0, 19.3]
    # the voice's visemes on the 24 fps grid: this is what the locked mouths show
    tg = np.arange(720) / 24
    vv = V.viseme_track([vphon], tg)
    def gain_at(t): return 1 - sum(t >= s for s in stitches) / 5
    voice_vis = [vv[k] if 14.5 <= tg[k] < release and gain_at(tg[k]) > 0 else 'rest' for k in range(720)]
    out = dict(title='SCION 47 · Sound-to-Action · the sound score of "The two holes in the sky"', time_base=dict(unit='s', sr=V.SR, fps=24, frames=720),
               note='Built before the picture. Every action in the picture is caused by an event here; picture.py reads only this file and stage.py.',
               coordinates='pixels, 960 x 540, y down (stage.py)', provenance='all sounds are this swarm\'s own synthesis (build/sound.py, build/voice.py); the lyric is F. M. Lehman 1919 (US public domain text)',
               events=E, beats={str(i): beats[i] for i in range(13)}, rise=rise, voice_beats=voice_beats, lock=[lock0, lock1], release=release,
               voice_visemes=voice_vis, gap=gap, strokes=strokes, stitches=stitches)
    json.dump(out, open(os.path.join(OUT, 'sound-score.json'), 'w'), indent=0)
    print('sound score:', len(E), 'events')
    return out

if __name__ == '__main__': build()
