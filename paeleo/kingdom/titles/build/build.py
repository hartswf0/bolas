#!/usr/bin/env python3
"""THE MECHANICAL RIVERFRONT KINGDOM · main titles, the moving part cards, and the sting.

    nice -n 10 python3 titles/build/build.py            # everything
    python3 titles/build/build.py --only titles          # or: cards, sting, gates
    python3 titles/build/build.py --check                # only say which part films exist and resolve the cut

Deterministic: the same part films give the same titles. Shots are cut from ../../part-N/ernst/film.mp4 by anchors in
each part's own timing (timing/kingdom.json: a shot by name, then a cue, a line or a second inside it), so a part that
is re-rendered with new timing is cut at the same moment of its story. A part whose film is missing is skipped and
said so; its slot is filled with the titles' own roadside (card.scene), so the cut keeps the record's phrases.
One worker; ffmpeg with one thread. Writes: ../titles.mp4, ../sting.mp4, ../cards/*.mp4, ../shotlist.json,
../stills/, ../contact.jpg, ../gates.json."""
import os, sys, json, math, subprocess, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'series'))
import numpy as np
from PIL import Image
from scipy.io import wavfile

import card as C
import leitmotif as LM
import sting as ST
import voice as V
import casting as CA
import assets

TITLES = os.path.dirname(HERE); KINGDOM = os.path.dirname(TITLES)
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
W, H, FPS, SR = 960, 540, 24, LM.SR
REC_AT = 1.0                     # the record comes in one second after the black

PARTS = {0: 'Prologue', 1: 'I', 2: 'II', 3: 'III', 4: 'IV', 5: 'V'}

# ---------------------------------------------------------------- the cut
# The sentence, one phrase per intertitle (8 beats of the record each), and the shots that follow it, in series order.
# A shot: (id, part, anchor, beats, what it shows). anchor = (shot name, kind, which, offset s): kind 'cue' (the n-th
# cue named `which`), 'line' (line index), 'at' (seconds into the shot), or ('auto', keywords) for a part not yet
# seen. 'picked' is the film time the anchor gave when the frame was looked at (used if a part's timing file and film
# disagree, i.e. a re-render is half done). 'alt': another shot to use if this part's film is missing.
CUT = [
    ('Beside a road, a hill.', [
        dict(id='P-survey', part=0, anchor=('scene', 'at', None, 5.9), beats=6, picked=34.525,
             shows='the survey sheet: six contour rings to the crest, 997'),
        dict(id='P-road', part=0, anchor=('scene', 'at', None, 22.0), beats=6, picked=50.625,
             shows='the widened road cutting the foot of the hill, the traffic running')]),
    ('On the hill, a man of iron,', [
        dict(id='I-adam', part=1, anchor=('adam', 'line', 1, .5), beats=6, picked=51.88,
             shows='Adam in the headlights: the lamp at his feet, the iron man lit (cam adamlit)')]),
    ('a vulture that fell,', [
        dict(id='I-fall', part=1, anchor=('fall', 'cue', 'fall', .6), beats=6, picked=136.35,
             shows='the Vulture falling as a star across the Metal Men and landing',
             alt=dict(id='II-vulture', part=2, anchor=('meeting', 'line', 5, .1), beats=6, picked=82.7,
                      shows='the Vulture: "I fell out of that sky last night"'))]),
    ('an eel cut from steel,', [
        dict(id='II-torch', part=2, anchor=('scene', 'at', None, 10.5), beats=6, picked=42.5,
             shows='the torch drawing the line on the plate'),
        dict(id='II-eel', part=2, anchor=('scene', 'at', None, 19.4), beats=6, picked=51.4,
             shows='the eel lifting off the plate')]),
    ('and machines built to open the sky.', [
        dict(id='III-saw', part=3, anchor=('machines', 'cue', 'saw', .8), beats=6, picked=29.01,
             shows='the Sky Saw turning, cutting the sky'),
        dict(id='III-souls', part=3, anchor=('scene', 'at', None, 8.1), beats=6, picked=105.98,
             shows='the souls rising in step, the congregation under the opening sky')]),
    ('Every machine does exactly', [
        dict(id='IV-super', part=4, anchor=('machine', 'at', None, 3.2), beats=6, picked=64.7,
             shows='the Superstructure: booms, boiler, press and the Terminus column'),
        dict(id='IV-lamps', part=4, anchor=('scene', 'at', None, 20.9), beats=6, picked=144.28,
             shows='the broadcast running again: the hose, the Terminus, the lamps relighting on the river'),
        dict(id='IV-car7', part=4, anchor=('aftermath', 'line', 11, .05), beats=6, picked=187.44,
             shows='car 7 with the moth, its lamp on its own time')]),
    ('what it was built to do.', [
        dict(id='V-row', part=5, anchor=('stoves', 'line', 12, -3.0), beats=6, picked=39.64,
             shows='the stoves in a row, fires in their bellies, counted up the line'),
        dict(id='V-face', part=5, anchor=('stoves', 'line', 13, .1), beats=5, picked=45.64,
             shows='a stove with a face in its door')]),
]
INTRO_BEATS, CARD_BEATS = 8, 8
SPLICE = 18                      # the record repeats one half-strain (18 beats) to carry the whole cut

TITLE_D = 17.0                   # from the end of the montage: forming, the exchange, the credit, the fade
VOICE_AT = 6.5                   # the Vulture's line, from the title's start
CREDIT_AT = 10.2
FADE = (15.0, 16.6)
CAST = {'V': dict(name='The Meteorite Vulture', voice='am_liam', speed=0.8, fx='dry', pan=-.3),
        'E': dict(name='The Eelman', voice='am_puck', speed=1.0, pitch=1.08, fx='tin', pan=.3)}
EXCHANGE = [('V', 'What does it make?'), ('E', 'Exactly what it was built to.')]

CARDS = [('0-prologue', 'PROLOGUE', 'THE FOUND EARTHWORK', '1845 – 1984'), ('1-adam', 'I', 'ADAM', '1989'),
         ('2-the-line', 'II', 'THE LINE', '1993 – 1995'), ('3-faith-in-industry', 'III', 'FAITH IN INDUSTRY', 'JULY 4, 1996'),
         ('4-the-superstructure', 'IV', 'THE SUPERSTRUCTURE', '1997 – 2002'), ('5-the-stoves', 'V', 'THE STOVES', '2007 – 2013')]
CARD_D = 7.0
SUB = 'THE MECHANICAL RIVERFRONT KINGDOM'


def log(*a): print(*a, flush=True)


def ff(*args, **kw):
    return subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '1', *args], check=True, **kw)


# ---------------------------------------------------------------- the parts' films
def probe(p):
    try:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                           capture_output=True, text=True, timeout=60)
        return float(r.stdout.strip())
    except Exception: return None


def part_state(n):
    """{film, duration, timing, settled, note}: what exists of part n now"""
    d = os.path.join(KINGDOM, f'part-{n}', 'ernst'); film = os.path.join(d, 'film.mp4')
    st = dict(part=n, name=PARTS[n], film=os.path.relpath(film, TITLES), exists=os.path.exists(film))
    if not st['exists']:
        st['note'] = 'no film yet'; return st
    st['duration'] = probe(film)
    if not st['duration']:
        st['exists'] = False; st['note'] = 'film unreadable (being written?)'; return st
    tj = os.path.join(d, 'timing', 'kingdom.json')
    st['timing'] = json.load(open(tj)) if os.path.exists(tj) else None
    lg = os.path.join(d, 'build', 'tmp', 'render.log')
    if os.path.exists(lg):
        lines = [l.strip() for l in open(lg, errors='replace').read().splitlines() if l.strip()]
        st['settled'] = bool(lines) and lines[-1].startswith('done in')
        st['note'] = 'render finished' if st['settled'] else f'render log does not end "done in" (last: {lines[-1][:60] if lines else "empty"!r}): interim film'
    else:
        st['settled'] = True; st['note'] = 'no render in progress'
    if st['timing'] and abs(st['timing']['duration'] - st['duration']) > .5:
        st['timing_matches'] = False; st['note'] += '; timing file does not match the film (re-render half done)'
    else: st['timing_matches'] = bool(st['timing'])
    return st


def resolve(shot, st):
    """film time of a shot's first frame, or (None, why)"""
    shots = (st.get('timing') or {}).get('shots', [])
    name, kind, which, off = shot['anchor']
    if name == 'auto':
        for s in shots:                       # a part not seen when the cut was made: find its shot by name and words
            text = (s['shot'] + ' ' + ' '.join(l.get('say', '') for l in s.get('lines', [])) + ' '
                    + ' '.join(c['k'] for c in s.get('cues', []))).lower()
            if s['shot'].startswith(('card', 'end', 'interlude')): continue
            if any(k in text for k in kind):
                t = s['t0'] + off * s['d']
                return t, f"auto: shot '{s['shot']}' ({off:.0%} in); NOT YET LOOKED AT - check build/tmp/pick-{shot['id']}.jpg"
        return None, 'no shot matching ' + '/'.join(kind)
    if not st.get('timing_matches'):
        if 'picked' in shot: return shot['picked'], 'timing file and film disagree: used the time picked by eye'
        return None, 'timing file and film disagree'
    s = next((s for s in shots if s['shot'] == name), None)
    if s is None:
        return (shot['picked'], f"shot '{name}' gone from timing: used the picked time") if 'picked' in shot else (None, f"no shot '{name}'")
    if kind == 'at': t = s['t0'] + off
    elif kind == 'line': t = s['t0'] + s['lines'][which]['t0'] + off
    else:
        cs = [c for c in s['cues'] if c['k'] == which]
        if not cs: return None, f'no cue {which}'
        t = s['t0'] + cs[0]['at'] + off
    return t, f"{name} {kind} {which if which is not None else ''} {off:+.2f}".replace('  ', ' ')


def grab(film, t, n):
    """n frames from t, the running caption cropped off the foot, as uint8 (n, H, W, 3)"""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-ss', f'{t:.4f}', '-i', film, '-frames:v', str(n),
                          '-vf', 'fps=24,crop=iw*0.958:ih*0.958:iw*0.021:0,scale=960:540:flags=lanczos', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8)
    k = len(a) // (H * W * 3); a = a[:k * H * W * 3].reshape(k, H, W, 3)
    if k < n: a = np.concatenate([a, np.repeat(a[-1:], n - k, 0)]) if k else np.zeros((n, H, W, 3), np.uint8)
    return a


# ---------------------------------------------------------------- the record
def record_beats():
    """beats of the Georgia Railroad excerpt (dynamic-programming tracker on spectral flux, ~0.372 s), and a chroma
    per beat; deterministic"""
    x = LM._load('georgia_railroad'); sr = SR
    hop, n = 512, 2048
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * np.hanning(n)
    S = np.abs(np.fft.rfft(fr, axis=1)); L = np.log1p(100 * S)
    fl = np.concatenate([[0], np.maximum(0, np.diff(L, axis=0)).sum(1)])
    fl = np.maximum(fl - np.convolve(fl, np.ones(8) / 8, 'same'), 0); fps = sr / hop
    o = fl / (fl.std() + 1e-9); p = .372 * fps; m = len(o)
    D = np.zeros(m); back = -np.ones(m, int)
    for i in range(m):
        lo, hi = int(i - 2 * p), int(i - p / 2)
        if hi <= 0: D[i] = o[i]; continue
        js = np.arange(max(0, lo), hi); pen = -100 * np.log((i - js) / p) ** 2
        k = np.argmax(D[js] + pen); D[i] = o[i] + D[js][k] + pen[k]; back[i] = js[k]
    i = int(np.argmax(D[-int(p):])) + m - int(p); b = []
    while i >= 0: b.append(i); i = back[i]
    beats = np.array(b[::-1]) / fps
    f = np.fft.rfftfreq(4096, 1 / sr); ok = (f > 100) & (f < 2000); pc = (np.round(12 * np.log2(f[ok] / 440)) % 12).astype(int)
    Cm = []
    for a, c in zip(beats[:-1], beats[1:]):
        Sx = np.abs(np.fft.rfft(x[int(a * sr):int(c * sr)], 4096))[ok]; v = np.bincount(pc, Sx, 12); Cm.append(v / (np.linalg.norm(v) + 1e-9))
    return beats, np.array(Cm)


def arrange(beats, Cm, need):
    """play the excerpt through, but jump back SPLICE beats once, at the beat where the two passages match best
    (chroma over 4 beats, instrumental stretch 12-28 s); returns (output beat times from the record's start,
    [(src_from, src_to, out_at)] pieces)"""
    best = None
    for i in range(SPLICE + 4, len(beats) - 6):
        if not (12 < beats[i] < 28): continue
        s = float((Cm[i:i + 4] * Cm[i - SPLICE:i - SPLICE + 4]).sum())
        if best is None or s > best[0]: best = (s, i)
    i = best[1]; shift = beats[i] - beats[i - SPLICE]
    out = list(beats[:i]) + list(beats[i - SPLICE:] + shift)
    pieces = [(0.0, beats[i], 0.0), (beats[i - SPLICE], 48.0, beats[i])]
    return np.array(out), pieces, dict(at_beat=i, at_s=round(float(beats[i]), 3), back_to_s=round(float(beats[i - SPLICE]), 3), match=round(best[0] / 4, 3))


# ---------------------------------------------------------------- plan
def plan():
    states = {n: part_state(n) for n in PARTS}
    beats, Cm = record_beats()
    ob, pieces, splice = arrange(beats, Cm, 0)
    bt = lambda k: REC_AT + ob[k]
    fr = lambda t: int(round(t * FPS))
    slots = []; k = INTRO_BEATS
    slots.append(dict(kind='intro', f0=0, f1=fr(bt(k))))
    for phrase, shots in CUT:
        slots.append(dict(kind='words', text=phrase, f0=fr(bt(k)), f1=fr(bt(k + CARD_BEATS)))); k += CARD_BEATS
        for sh in shots:
            use, why = sh, ''
            st = states[sh['part']]
            if not st['exists'] and 'alt' in sh and states[sh['alt']['part']]['exists']:
                use = sh['alt']; why = f"{PARTS[sh['part']]} missing: alternate from {PARTS[use['part']]}; "
            st = states[use['part']]
            f0, f1 = fr(bt(k)), fr(bt(k + sh['beats'])); k += sh['beats']
            row = dict(kind='shot', id=use['id'], part=use['part'], part_name=PARTS[use['part']], shows=use['shows'],
                       beats=sh['beats'], f0=f0, f1=f1, dur=round((f1 - f0) / FPS, 3), slot_for=sh['id'])
            if not st['exists']:
                row.update(kind='filler', status=f"skipped: {PARTS[use['part']]} has no film ({st['note']}); the titles' own roadside fills the slot")
            else:
                t, how = resolve(use, st)
                if t is None or t + row['dur'] > st['duration'] + .01:
                    row.update(kind='filler', status=f"skipped: {how or 'out of the film'}; roadside fills the slot")
                else:
                    row.update(film=st['film'], film_time=round(t, 3), anchor=list(use['anchor'][:1]) + [str(a) for a in use['anchor'][1:]],
                               status=why + how + ('' if st.get('settled', True) else ' [interim film]'))
            slots.append(row)
    montage_end = fr(bt(k)); last = len(ob) - 1
    cast_t = bt(last); title_t0 = montage_end / FPS
    pace = (cast_t - title_t0) / 2.6
    slots.append(dict(kind='title', f0=montage_end, f1=montage_end + fr(TITLE_D), pace=round(pace, 4), cast_at=round(cast_t, 3)))
    return dict(states=states, beats=ob, rec_beats=beats, pieces=pieces, splice=splice, slots=slots, k_end=k, pace=pace,
                title_t0=title_t0, cast_t=cast_t, total_f=slots[-1]['f1'])


# ---------------------------------------------------------------- sound
def put(buf, t, x, g=1.0, pan=0.0): ST.put(buf, t, x, g, pan)


def titles_audio(P):
    rng = np.random.default_rng(1924)
    total = P['total_f'] / FPS; n = int(total * SR) + SR; buf = np.zeros((n, 2), np.float32)
    # the record: Georgia Railroad (Tanner and Puckett, 1924) as recorded, surface noise kept; one splice; stopped dead
    # on its last beat, where the plate is cast
    x = LM._load('georgia_railroad').copy()
    rec = np.zeros(int((P['cast_t'] - REC_AT + .01) * SR), np.float32)
    for a, b, at in P['pieces']:
        seg = x[int(a * SR):int(b * SR)].copy(); k = int(.012 * SR)
        seg[:k] *= np.linspace(0, 1, k); seg[-k:] *= np.linspace(1, 0, k)
        i = int(at * SR); j = min(len(rec), i + len(seg)); rec[i:j] += seg[:j - i]
    k = int(.4 * SR); rec[:k] *= np.linspace(0, 1, k) ** 2
    k = int(.015 * SR); rec[-k:] *= np.linspace(1, 0, k)
    put(buf, REC_AT, rec, .85)
    # the river's traffic swell: rising under the whole cut, falling back under the title
    rv = LM.river(total, rng, 1.0); t = np.arange(len(rv)) / SR
    tt0 = P['title_t0']
    env = np.interp(t, [0, 2.5, tt0, P['cast_t'], P['cast_t'] + 2, total - 2, total], [0, .35, 1.0, .9, .45, .4, 0]).astype(np.float32)
    put(buf, 0, rv * env, .24)
    # each intertitle: one blow as it lands, and the car whose lamp passes over the iron
    for s in P['slots']:
        if s['kind'] == 'words':
            a, b = s['f0'] / FPS, s['f1'] / FPS
            put(buf, a, ST.blow(rng), .95, 0.0)
            put(buf, a - .3, ST.whoosh(b - a + .6, rng), .55)
    # the title: the ring begins to draw; the blow and the ring as the plate is cast; the souls' chord under it
    put(buf, tt0, LM.saw_ring(392.0, 2.0), .35)
    put(buf, P['cast_t'], ST.blow(rng), 1.0); put(buf, P['cast_t'], LM.saw_ring(196.0, 6.0), .8)
    cg = LM.congregation(total - P['cast_t'], 73.4); put(buf, P['cast_t'] + .3, cg, .16)
    T = C.title_timing(P['pace'])
    put(buf, tt0 + T['s1'][0] - .5, ST.whoosh(T['s1'][1] - T['s1'][0] + 1.0, rng), .45)
    # the double act, one exchange
    lines = []; tl = tt0 + VOICE_AT; voice = np.zeros((n, 2), np.float32)
    for who, say in EXCHANGE:
        a = V.render_line(say, CAST[who]); put(voice, tl, a, .95, CAST[who]['pan'])
        lines.append(dict(who=who, say=say, t0=round(tl, 3), t1=round(tl + len(a) / SR, 3))); tl += len(a) / SR + .45
    # beds ducked 12 dB under the voices
    duck = np.ones(n, np.float32)
    for l in lines:
        i0, i1 = int((l['t0'] - .25) * SR), int((l['t1'] + .25) * SR); duck[i0:i1] = .25
    from scipy.ndimage import uniform_filter1d
    duck = uniform_filter1d(duck, int(.12 * SR))
    buf = buf * duck[:, None] + voice
    # the fade with the picture
    f0, f1 = tt0 + FADE[0], tt0 + FADE[1]
    g = np.interp(np.arange(n) / SR, [f0, f1], [1, 0]).astype(np.float32); buf *= g[:, None]
    buf = buf[:int(total * SR)]
    return level(buf), lines


def level(x, target=-17.0, ceil=.70):
    """to the target loudness through the limiter (a few passes, since limiting takes a little back)"""
    for _ in range(4):
        x = LM.limit(x * 10 ** ((target - LM.lufs(x)) / 20), ceil)
    return x.astype(np.float32)


# ---------------------------------------------------------------- picture
class Enc:
    def __init__(self, path, wav=None, crf=22, maxrate='1700k'):
        args = ['ffmpeg', '-v', 'error', '-y', '-threads', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
        if wav: args += ['-i', wav, '-c:a', 'aac', '-b:a', '160k', '-ar', '48000']
        args += ['-c:v', 'libx264', '-preset', 'medium', '-crf', str(crf), '-maxrate', maxrate, '-bufsize', '3400k',
                 '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-x264-params', 'threads=1', '-movflags', '+faststart', '-shortest', path]
        self.p = subprocess.Popen(args, stdin=subprocess.PIPE); self.n = 0

    def write(self, rgb): self.p.stdin.write(np.ascontiguousarray(rgb, np.uint8).tobytes()); self.n += 1

    def close(self):
        self.p.stdin.close()
        if self.p.wait() != 0: raise RuntimeError('ffmpeg failed')


def frame_at(P, f, cache):
    """the titles' frame f (rgb uint8) and the slot it belongs to"""
    for s in P['slots']:
        if s['f0'] <= f < s['f1']: break
    t = f / FPS; u = (f - s['f0']) / FPS; d = (s['f1'] - s['f0']) / FPS
    if s['kind'] == 'intro':
        base, _ = C.scene(t + 20.0)                     # the roadside at night, coming up out of the dark
        return np.clip(base * C.ease(u / 2.2), 0, 255).astype(np.uint8), s
    if s['kind'] == 'words':
        return C.iron_words(s['text'], u, d), s
    if s['kind'] == 'filler':
        base, _ = C.scene(t + 40.0); return np.clip(base, 0, 255).astype(np.uint8), s
    if s['kind'] == 'shot':
        if s['id'] not in cache:
            cache.clear(); cache[s['id']] = grab(os.path.join(TITLES, s['film']), s['film_time'], s['f1'] - s['f0'])
        return cache[s['id']][f - s['f0']], s
    return C.title_frame(u, d, pace=P['pace'], credit_at=CREDIT_AT, fade_out=FADE), s


def build_titles(P):
    log('titles: sound ...'); t0 = time.time()
    audio, lines = titles_audio(P)
    wav = os.path.join(TMP, 'titles.wav'); wavfile.write(wav, SR, audio)
    np.save(os.path.join(TMP, 'titles_audio.npy'), audio)
    log(f'  {len(audio) / SR:.2f} s, {LM.lufs(audio):.2f} LUFS (pre-AAC)  [{time.time() - t0:.0f} s]')
    out = os.path.join(TITLES, 'titles.mp4'); enc = Enc(out, wav); cache = {}
    log('titles: picture ...'); t0 = time.time()
    for f in range(P['total_f']):
        rgb, s = frame_at(P, f, cache); enc.write(rgb)
        if f % 240 == 0: log(f'  f {f}/{P["total_f"]}  {s["kind"]}  [{time.time() - t0:.0f} s]')
    enc.close()
    return lines


def build_cards():
    os.makedirs(os.path.join(TITLES, 'cards'), exist_ok=True); out = []
    for key, num, name, date in CARDS:
        a = level(ST.ring_cue(CARD_D))
        wav = os.path.join(TMP, f'card-{key}.wav'); wavfile.write(wav, SR, a)
        p = os.path.join(TITLES, 'cards', f'{key}.mp4'); enc = Enc(p, wav, crf=21)
        for f in range(int(CARD_D * FPS)): enc.write(C.card(num, name, date, SUB, f / FPS, CARD_D))
        enc.close(); out.append(p); log('  card', key)
    return out


def build_sting():
    """the sting (ST.D s) and the cut to a part card (III, its first 2.5 s), as the head of a part plays"""
    cut_d = 2.5; a = ST.audio()
    c = level(ST.ring_cue(CARD_D))[:int(cut_d * SR)]
    a = np.concatenate([a, c])
    wav = os.path.join(TMP, 'sting.wav'); wavfile.write(wav, SR, a.astype(np.float32))
    p = os.path.join(TITLES, 'sting.mp4'); enc = Enc(p, wav, crf=21)
    for f in range(int(ST.D * FPS)): enc.write(ST.frame(f / FPS))
    for f in range(int(cut_d * FPS)): enc.write(C.card('III', 'FAITH IN INDUSTRY', 'JULY 4, 1996', SUB, f / FPS, CARD_D))
    enc.close(); return p


# ---------------------------------------------------------------- gates
def loudness(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-threads', '1', '-i', p, '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    I = float(tail.split('I:')[1].split('LUFS')[0]); TP = float(tail.split('Peak:')[1].split('dBFS')[0])
    return I, TP


def fmt(p):
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True).stdout)
    v = next(s for s in r['streams'] if s['codec_type'] == 'video'); a = next((s for s in r['streams'] if s['codec_type'] == 'audio'), {})
    return dict(width=v['width'], height=v['height'], fps=v['r_frame_rate'], vcodec=v['codec_name'], acodec=a.get('codec_name'),
                duration=round(float(r['format']['duration']), 3), mb=round(os.path.getsize(p) / 1e6, 2))


def decode_audio(p, sr=16000):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-threads', '1', '-i', p, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def gates(lines):
    from faster_whisper import WhisperModel
    p = os.path.join(TITLES, 'titles.mp4'); g = {}
    I, TP = loudness(p); g['loudness'] = dict(integrated_lufs=I, true_peak_dbtp=TP, ok=abs(I + 17) <= 2 and TP <= -1.0)
    f = fmt(p); g['format'] = dict(f, ok=f['width'] == 960 and f['height'] == 540 and f['fps'] == '24/1' and f['vcodec'] == 'h264'
                                    and f['acodec'] == 'aac' and f['mb'] < 20 and 60 <= f['duration'] <= 80)
    x = decode_audio(p)
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=1)
    a0, a1 = lines[0]['t0'] - 1.0, lines[-1]['t1'] + 1.0
    segs, _ = m.transcribe(x[int(a0 * 16000):int(a1 * 16000)], word_timestamps=True, language='en', beam_size=5)
    words = [(w.word.strip(), w.start + a0, w.end + a0) for s in segs for w in s.words]
    sp = V.gate(lines, words)
    g['speech'] = dict(sp, ok=all(v['recall'] >= .9 for v in sp['per_speaker'].values()))
    # casting: the series' measure (casting.speaker_stats, YIN 2048/256) on the film's own audio; and, because two short
    # lines give that tracker few voiced frames, the same YIN with a finer hop (1024/64) on the same windows
    st = CA.speaker_stats(x, 16000, lines); cg = CA.gate(st)
    fine = {}
    for who in ('V', 'E'):
        seg = np.concatenate([x[int(l['t0'] * 16000):int(l['t1'] * 16000)] for l in lines if l['who'] == who])
        f0, vv = CA.yin(seg, 16000, frame=1024, hop=64, thr=.2); f0 = f0[vv]
        q = np.percentile(f0, [25, 50, 75]) if len(f0) > 5 else [np.nan] * 3
        fine[who] = dict(median=round(float(q[1]), 1), iqr=round(float(q[2] - q[0]), 1), voiced_frames=int(len(f0)),
                         words_per_second=st[who]['words_per_second'])
    fg = dict(lower=fine['V']['median'] < fine['E']['median'], range_no_wider=fine['V']['iqr'] <= fine['E']['iqr'],
              rate_ratio=round(fine['E']['words_per_second'] / fine['V']['words_per_second'], 3))
    fg['rate_ok'] = fg['rate_ratio'] >= 1.3; fg['ok'] = fg['lower'] and fg['range_no_wider'] and fg['rate_ok']
    fg['margins'] = dict(f0_gap_hz=round(fine['E']['median'] - fine['V']['median'], 1), iqr_spare_hz=round(fine['E']['iqr'] - fine['V']['iqr'], 1),
                         rate_spare=round(fg['rate_ratio'] - 1.3, 3))
    g['casting'] = dict(series_measure=dict(stats=st, gate=cg, note='YIN 2048/256 at 16 kHz: too few voiced frames in two short lines to be a fair test'),
                        fine_measure=dict(stats=fine, gate=fg), ok=fg['ok'])
    for k in ('sting.mp4',):
        q = os.path.join(TITLES, k); I2, TP2 = loudness(q); g[k] = dict(fmt(q), integrated_lufs=I2, true_peak_dbtp=TP2)
    g['cards'] = {}
    for key, *_ in CARDS:
        q = os.path.join(TITLES, 'cards', key + '.mp4')
        if os.path.exists(q): I2, TP2 = loudness(q); g['cards'][key] = dict(fmt(q), integrated_lufs=I2, true_peak_dbtp=TP2)
    g['all_ok'] = all(g[k]['ok'] for k in ('loudness', 'format', 'speech', 'casting'))
    return g


# ---------------------------------------------------------------- stills, contact, shotlist
def still(p, t, out):
    ff('-ss', f'{t:.3f}', '-i', p, '-frames:v', '1', '-q:v', '2', out)


def stills(P, lines):
    sd = os.path.join(TITLES, 'stills'); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd): os.remove(os.path.join(sd, f))
    p = os.path.join(TITLES, 'titles.mp4'); out = []
    words = [s for s in P['slots'] if s['kind'] == 'words']; shots = [s for s in P['slots'] if s['kind'] in ('shot', 'filler')]
    pick = [('01_intertitle_vulture', (words[2]['f0'] + words[2]['f1']) / 2 / FPS)]
    sh = next((s for s in shots if s['slot_for'] == 'I-fall'), None)
    if sh: pick.append(('02_shot_' + sh['id'], (sh['f0'] + sh['f1']) / 2 / FPS + .3))
    sh = next((s for s in shots if s['slot_for'] == 'II-eel'), None)
    if sh: pick.append(('03_shot_' + sh['id'], (sh['f0'] + sh['f1']) / 2 / FPS))
    tt0 = P['title_t0']
    pick += [('04_title_ring_and_machines', tt0 + 2.0 * P['pace']), ('05_title_cast_hot', P['cast_t'] + .35),
             ('06_title_with_credit', tt0 + CREDIT_AT + 2.5)]
    for name, t in pick:
        q = os.path.join(sd, name + '.jpg'); still(p, t, q); out.append((q, round(t, 2)))
    c = os.path.join(TITLES, 'cards', '4-the-superstructure.mp4')
    for name, t in (('07_card_IV_sweep', 1.9), ('08_card_IV_held', CARD_D - .2)):
        q = os.path.join(sd, name + '.jpg'); still(c, t, q); out.append((q, t))
    im = Image.open(os.path.join(sd, '08_card_IV_held.jpg')).resize((480, 270), Image.LANCZOS)
    q = os.path.join(sd, '09_card_IV_held_480x270.png'); im.save(q); out.append((q, CARD_D - .2))
    return out


def contact(P):
    p = os.path.join(TITLES, 'titles.mp4'); total = P['total_f'] / FPS
    n = int(total / 1.5); cols = 8; rows = math.ceil(n / cols)
    ff('-i', p, '-vf', f'fps=1/1.5,scale=240:135,tile={cols}x{rows}', '-frames:v', '1', '-q:v', '3', os.path.join(TITLES, 'contact.jpg'))


def pick_sheets(P):
    """for every shot the build picked by itself (a part not looked at yet), a sheet of its window, to check by eye"""
    for s in P['slots']:
        if s['kind'] == 'shot' and 'auto' in s.get('status', ''):
            ff('-ss', f"{max(0, s['film_time'] - 2):.3f}", '-t', '6', '-i', os.path.join(TITLES, s['film']), '-vf',
               'fps=2,scale=240:135,tile=4x3', '-frames:v', '1', os.path.join(TMP, f"pick-{s['slot_for']}.jpg"))


def write_shotlist(P, lines):
    states = {}
    for n, st in P['states'].items():
        states[PARTS[n]] = {k: v for k, v in st.items() if k not in ('timing',)}
    shots = []; sentence = []
    for s in P['slots']:
        row = {k: v for k, v in s.items()}; row['at'] = round(s['f0'] / FPS, 3); row['frames'] = s['f1'] - s['f0']
        if s['kind'] == 'words': sentence.append(s['text'])
        shots.append(row)
    js = dict(name='The Mechanical Riverfront Kingdom · main titles', fps=FPS, total_s=round(P['total_f'] / FPS, 3),
              sentence=' '.join(sentence), record=dict(file='sources/sound/georgia-railroad_018-066.m4a', comes_in_at=REC_AT,
              beat_s=round(float(np.median(np.diff(P['rec_beats']))), 4), splice=P['splice'], stopped_on_beat_at=round(P['cast_t'], 3)),
              parts=states, title=dict(at=round(P['title_t0'], 3), pace=round(P['pace'], 4), cast_at=round(P['cast_t'], 3),
              exchange=lines, credit_at=round(P['title_t0'] + CREDIT_AT, 3)),
              cut=shots,
              shots=[dict(part=s['part_name'], film=s['film'], film_time=s['film_time'], duration=s['dur'], at=round(s['f0'] / FPS, 3), shows=s['shows'])
                     for s in P['slots'] if s['kind'] == 'shot'])
    json.dump(js, open(os.path.join(TITLES, 'shotlist.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


def write_sources(P):
    """every outside thing in the titles, with its region or seconds and what was done to it"""
    pl = []
    for key, (fn, box, lo, hi, g, what) in assets.CUTS.items():
        meta = json.load(open(os.path.join(TITLES, 'sources', 'plates', fn.rsplit('.', 1)[0] + '.json')))
        bm = meta.get('book_meta', {})
        pl.append(dict(key=key, file='sources/plates/' + fn, region=box or 'whole file', what=what,
                       maker=bm.get('maker') or 'Gustave Doré (designer); wood engraving',
                       title=bm.get('title') or meta.get('title'), year=bm.get('year') or meta.get('extmetadata', {}).get('DateTimeOriginal'),
                       source=meta.get('page') or ('archive.org ' + bm.get('id', '')), pd_basis='published before 1931 (US public domain)',
                       transformations=['greyscale', f'levels {lo}-{hi} percentile, gamma {g}', 'resized and tiled in card.py',
                                        'printed in night ink (and the bank in red-clay ink)'],
                       derived='build/series/card_assets/' + key + '.png'))
    films = []
    for s in P['slots']:
        if s['kind'] == 'shot':
            films.append(dict(part=s['part_name'], file=s['film'], seconds=[s['film_time'], round(s['film_time'] + s['dur'], 3)],
                              at_in_titles=round(s['f0'] / FPS, 3), shows=s['shows'],
                              transformations=['the running caption cropped off the foot (4.2 % of the frame) and the frame rescaled to 960x540', 'cut on the record\'s beats']))
    js = dict(rights_summary=('Everything in the titles is cut from the series\' own films (Parts I-V as they exist at build time), made '
                              'from public-domain engravings published before 1931, or drawn by the kit (cars, marker, emblem, iron, type). '
                              'The one recording is Georgia Railroad (Tanner and Puckett, Columbia, 1924), public domain under the Music '
                              'Modernization Act. Voices are Kokoro (Apache-2.0). No WSB-TV, GPB or BooHoo Ramblers material. No engraver '
                              'signature is visible: the ground plate is cut above \'G. Doré\' and \'Quartley\'. Clark Ashton is credited in '
                              'text only ("after the sculpture environment of Clark Ashton"); he is never drawn, voiced or imitated, and none '
                              'of his sculptures is reproduced. The roadside is a generic engraved roadside, not Druid Hill.'),
              plates=pl,
              recording=dict(key='georgia_railroad', title='Georgia Railroad', maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records',
                             recorded='1924-09-11', matrix='140019/1', archive='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
                             loc='https://www.loc.gov/item/jukebox-674449/', file='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, as kept by the series)',
                             pd_basis='sound recording first published 1924; public domain in the US under the Music Modernization Act (17 U.S.C. sec. 1401)',
                             seconds_used=dict(titles=f"excerpt 0-{P['splice']['at_s']} s, then {P['splice']['back_to_s']}-48.0 s (one half-strain repeated), stopped dead on its last beat",
                                               sting=f"recording {round(ST.REC_END - ST.CAST_AT, 2)}-{ST.REC_END} s"),
                             transformations=['decoded to mono 44.1 kHz', 'unfiltered: surface noise and strums kept (series rule 4)', 'one splice on a beat, 12 ms crossfades', 'faded in 0.4 s, stopped with a 15 ms fade']),
              films=films,
              voices=dict(engine='Kokoro-82M v1.0 ONNX (kokoro-v1.0.onnx, voices-v1.0.bin) via kokoro-onnx; Apache-2.0',
                          cast={k: {kk: vv for kk, vv in v.items()} for k, v in CAST.items()}, lines=[dict(who=w, say=s_) for w, s_ in EXCHANGE]),
              own=['the marker, its post, the emblem (the pilot\'s drawing), the raised type and the iron (card.py)', 'the cars and their lamps (card.py, after the kit\'s car)',
                   'every sound but the record and the voices: river, blows, saw ring, passing cars, the congregation chord (leitmotif.py, sting.py)'],
              fonts='Liberation Serif Bold / Italic / Regular (SIL OFL 1.1)')
    json.dump(js, open(os.path.join(TITLES, 'sources.json'), 'w'), indent=1, ensure_ascii=False)


def main():
    only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else ['cards', 'sting', 'titles', 'gates']
    assets.build()
    P = plan()
    log('parts:')
    for n, st in P['states'].items(): log(f"  {PARTS[n]:9s} {'film' if st['exists'] else '----'}  {st['note']}")
    log('cut:')
    for s in P['slots']:
        if s['kind'] in ('shot', 'filler'):
            log(f"  {s['f0'] / FPS:6.2f}  {s['slot_for']:10s} {s['kind']:6s} {s.get('film_time', '')!s:>8}  {s['dur']:.2f}s  {s.get('status', '')}")
        elif s['kind'] == 'words': log(f"  {s['f0'] / FPS:6.2f}  [{s['text']}]")
    log(f"  title at {P['title_t0']:.2f}, cast on the record's last beat at {P['cast_t']:.2f}, total {P['total_f'] / FPS:.2f} s")
    if '--check' in sys.argv: return
    lines = None
    if 'cards' in only: log('cards ...'); build_cards()
    if 'sting' in only: log('sting ...'); build_sting()
    if 'titles' in only:
        lines = build_titles(P); write_shotlist(P, lines); write_sources(P); pick_sheets(P); contact(P)
    if 'gates' in only:
        if lines is None: lines = json.load(open(os.path.join(TITLES, 'shotlist.json')))['title']['exchange']
        g = gates(lines); json.dump(g, open(os.path.join(TITLES, 'gates.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
        log('gates:', json.dumps({k: (v.get('ok') if isinstance(v, dict) else v) for k, v in g.items() if k in ('loudness', 'format', 'speech', 'casting', 'all_ok')}))
        log('  loudness', g['loudness']); log('  speech', g['speech']['per_speaker']); log('  casting', g['casting']['fine_measure']['gate'])
        st = stills(P, lines); log('stills:', st)


if __name__ == '__main__':
    main()
