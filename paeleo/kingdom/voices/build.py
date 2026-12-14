#!/usr/bin/env python3
"""The Mechanical Riverfront Kingdom · voice tryouts. Rebuilds everything in this folder:

  tryout/<name>.m4a   one file per casting: the same script (three exchanges and the star's line), 0.6 s between lines,
                      AAC 96k, -17 LUFS integrated, true peak <= -1 dBTP (measured on the .m4a with ffmpeg ebur128)
  results.json        every number the page and the README quote: recipe, casting gate, recogniser recall per line, loudness
  sources.json        every found fragment (clip title, year, URL, seconds, words) and every model with its licence
  index.html          the listening page

Idea 1, synthetic castings: Kokoro v1.0 (single voices, style-vector blends, speed, tape pitch, PSOLA flattening, a
period treatment) and Piper voices (VITS; seeded copies so that every rebuild is the same).
Idea 2, found voices, after the Found Odyssey (cineosis-lab/lab/odyssey): (a) a word collage of real archival speech,
longest runs first, each character drawn from its own pool of films; (b) the Kokoro line answered by a whole sentence an
archival person really said.

Deterministic: Kokoro and the seeded Piper models give the same samples every run; the period noise is seeded; the
archive's clips are fetched once (one at a time) and cached; faster-whisper runs greedy at temperature 0 on one thread.
usage:  nice -n 10 python3 build.py            (from anywhere; one worker; ~6 min warm)
        nice -n 10 python3 build.py --search   (search the archive again for the found tryouts; else selection.json is
                                                replayed, and only the clips it names are fetched)
        nice -n 10 python3 build.py <slug> ...  (only those tryouts; the rest of results.json is kept)
        VOICES_SCRATCH=/some/dir to move the cache"""
import os, sys, re, json, hashlib, subprocess, warnings, html, math
sys.dont_write_bytecode = True        # import the series kit without writing into Part IV's folder
warnings.filterwarnings('ignore')
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np
from scipy.signal import butter, sosfilt, resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.dirname(HERE)
SERIES = os.path.join(K, 'part-4', 'ernst', 'build', 'series')
sys.path.insert(0, SERIES)
import casting as CA          # the series casting gate (YIN, f0_stats, speaker_stats, gate)
import voice as SV            # the series speech gate (words, recall) and the PSOLA flattener
import leitmotif as LM        # BS.1770 loudness, the look-ahead limiter, the room reverb

SCR = os.environ.get('VOICES_SCRATCH', '/tmp/claude-0/s/829919379808/scratchpad/voices')
CACHE = os.path.join(SCR, 'cache'); CLIPS = os.path.join(SCR, 'clips'); PIPER = os.path.join(SCR, 'piper'); PIPER_S = os.path.join(SCR, 'piper_seeded')
for d in (CACHE, CLIPS, PIPER, PIPER_S, os.path.join(HERE, 'tryout')): os.makedirs(d, exist_ok=True)
SR = 44100
GAP = 0.6
KOKORO_DIR = '/root/kokoro'
ODYSSEY = '/home/user/cineosis-lab/lab/odyssey/transcripts.json'
HF = 'https://huggingface.co/rhasspy/piper-voices/resolve/main/'

# ------------------------------------------------------------------------------------------------ the script
# Exchanges from Part II (the meeting) and Part IV (the Superstructure), and the star's line (the Vulture narrating,
# before it fell). The same for every tryout.
SCRIPT = [
    dict(id='E1', who='E', say='Good morning! Allow me. I am a line, a steel line.'),
    dict(id='V1', who='V', say='You look like an eel in a hat.'),
    dict(id='E2', who='E', say='Then I am the Eelman!'),
    dict(id='E3', who='E', say='It is the one that broadcasts!'),
    dict(id='V2', who='V', say='It looks like a crane.'),
    dict(id='V3', who='V', say='Whatever goes up comes down. I did.'),
    dict(id='N1', who='N', say='Before I fell, I was a star. Every night I watched this hill, and the road below it.'),
]
NAME = {'V': 'Vulture', 'E': 'Eelman', 'N': 'Star (the Vulture narrating)'}

# ------------------------------------------------------------------------------------------------ the castings (idea 1)
# A member: engine kokoro {voice: name or {name: weight}, speed} or piper {model, speaker, length_scale};
# then optional pitch (tape: pitch, range in Hz and tempo all x pitch), flatten (alpha, median Hz: PSOLA pulls F0 toward
# the median, alpha < 1 narrows, > 1 widens), fx ('dry' | 'tin', the series' cut-steel comb), pan.
# The star's line is the Vulture's member, said 5 % slower (the series' `line: true`).
# treat: None (clean, close), 'room' (a small room), '78' (acoustic 78 rpm: 250-3500 Hz horn band, wow, surface noise,
# carbon grit, room; mono), 'wireless' (an early broadcast: 200-4000 Hz, carbon mic, a studio, faint hiss; mono).
CASTINGS = [
    dict(slug='0-baseline-kokoro', title='Baseline: the current casting',
         V=dict(engine='kokoro', voice='am_liam', speed=0.8, flatten=(0.62, 120.0), fx='dry', pan=-0.35),
         E=dict(engine='kokoro', voice='am_puck', speed=1.0, pitch=1.08, fx='tin', pan=0.35),
         treat=None,
         why='As in Part IV: am_liam slowed and flattened against am_puck played 8 % fast through the tin comb.'),
    dict(slug='1-emigre-and-huckster-kokoro', title='The émigré and the huckster',
         V=dict(engine='kokoro', voice='im_nicola', speed=0.78, fx='dry', pan=-0.35),
         E=dict(engine='kokoro', voice={'am_fenrir': 0.6, 'am_puck': 0.4}, speed=1.12, fx='tin', pan=0.35),
         treat='room',
         why="Kokoro's Italian voice reading English, low and level, a Lem-ish Continental deadpan; against a bright "
             "American blend (fenrir's lift, puck's quickness) that sells every machine."),
    dict(slug='2-parlour-78-kokoro', title='Parlour record, 78 rpm',
         V=dict(engine='kokoro', voice={'im_nicola': 0.6, 'bm_daniel': 0.4}, speed=0.74, flatten=(0.8, None), fx='dry', pan=0.0),
         E=dict(engine='kokoro', voice={'bm_fable': 0.6, 'am_santa': 0.4}, speed=1.2, fx='dry', pan=0.0),
         treat='78',
         why='A blended baritone that has lost its accent, against bm_fable\'s wide, sing-song lift brightened with '
             'am_santa; cut to an acoustic 78 so it sits with the Tanner and Puckett records.'),
    dict(slug='3-wireless-kokoro', title='The wireless, 1930s',
         V=dict(engine='kokoro', voice={'bm_daniel': 0.6, 'am_echo': 0.4}, speed=0.8, flatten=(0.7, 118.0), fx='dry', pan=0.0),
         E=dict(engine='kokoro', voice={'am_santa': 0.5, 'am_puck': 0.5}, speed=1.15, fx='dry', pan=0.0),
         treat='wireless',
         why='A British-American announcer, dry and level, against a high quick talker; both heard through a carbon '
             'microphone in a small studio, as the Dogmatizer\'s line is heard.'),
    dict(slug='4-arctic-and-librivox-piper', title='Piper: a CMU Arctic baritone and a LibriVox talker',
         V=dict(engine='piper', model='en_US-arctic-medium', speaker='rms', length_scale=1.2, fx='dry', pan=-0.35),
         E=dict(engine='piper', model='en_US-libritts_r-medium', speaker='176', length_scale=0.8, pitch=1.06, fx='tin', pan=0.35),
         treat='room',
         why="rms, the deepest and levelest of the 2003 CMU Arctic speakers, slowed: a voice with nothing to prove. "
             "Against LibriTTS-R reader 176, an amateur LibriVox reader with a wide, eager lilt, quickened."),
    dict(slug='5-gloomy-and-northern-piper', title='Piper: the gloomy Englishman and the northerner',
         V=dict(engine='piper', model='en_GB-semaine-medium', speaker='obadiah', length_scale=1.1, flatten=(0.8, None), fx='dry', pan=-0.35),
         E=dict(engine='piper', model='en_GB-northern_english_male-medium', length_scale=0.8, pitch=1.04, fx='tin', pan=0.35),
         treat='room',
         why="SEMAINE's Obadiah was recorded acting gloom for an emotion corpus: the only voice here built to be "
             "deadpan. Against a quick northern English man, brighter and higher. Non-commercial licence: see the README."),
    dict(slug='6-baritone-and-reader-78-piper', title='Piper on a 78: the baritone and the reader',
         V=dict(engine='piper', model='en_US-arctic-medium', speaker='rms', length_scale=1.2, fx='dry', pan=0.0),
         E=dict(engine='piper', model='en_US-libritts_r-medium', speaker='2404', length_scale=0.75, pitch=1.06, fx='dry', pan=0.0),
         treat='78',
         why="The Arctic baritone (rms) again, against LibriTTS-R reader 2404, a LibriVox volunteer who swoops through "
             "old books; cut to an acoustic 78. (LibriTTS readers were tried as the Vulture: all too wide and too quick.)"),
]
FOUND = [
    dict(slug='7-found-collage-cast', title='Found voices: the word collage, cast', kind='collage',
         why='Every word was really said on archival film. The Eelman is cut from brisk 1940s-50s industrial and '
             'booster films, the Vulture and the star from slower 1930s-40s documentary narration, each kept to its own '
             'pitch range.'),
    dict(slug='8-found-collage-open', title='Found voices: the word collage, open', kind='collage-open',
         why='The Found Odyssey\'s own method, unconstrained: the longest runs of the line\'s words from any allowed clip, '
             'whoever says them. For comparison with the cast collage: more intelligible or less, and how much less a character.'),
    dict(slug='9-found-answers', title='Found voices: the archive answers', kind='answers',
         why='The current Kokoro line, then a whole sentence an archival person really said that echoes it, '
             'brisk booster voices answering the Eelman, slow narrators answering the Vulture.'),
]

# Piper voices: the model card's dataset licence (rhasspy/piper-voices, MODEL_CARD of each)
PIPER_VOICES = {
    'en_US-arctic-medium': ('en/en_US/arctic/medium', 'CMU ARCTIC (festvox.org/cmu_arctic): rms, awb, bdl, jmk and the other original speakers under the CMU licence, any use'),
    'en_US-libritts_r-medium': ('en/en_US/libritts_r/medium', 'LibriTTS-R (openslr.org/141, from LibriVox readings): CC BY 4.0'),
    'en_GB-semaine-medium': ('en/en_GB/semaine/medium', 'DFKI SEMAINE (github.com/marytts/dfki-semaine-data): CC BY-NC-SA 4.0, non-commercial'),
    'en_GB-northern_english_male-medium': ('en/en_GB/northern_english_male/medium', 'OpenSLR 83: CC BY-SA 4.0'),
}
PIPER_CONSIDERED = {   # fetched and measured, not cast (licence or casting gate): see the README
    'en_US-john-medium': 'LibriVox: public domain', 'en_US-norman-medium': 'LibriVox: public domain',
    'en_US-ryan-low': 'RyanSpeech: CC BY-NC-SA 4.0 (non-commercial)', 'en_US-kusal-medium': 'MycroftAI mimic2: see its URL',
    'en_US-lessac-medium': 'Blizzard 2013 Lessac: its own licence (restrictive)', 
    'en_GB-alan-low': 'Mycroft AI: all rights reserved, not for commercial use', 'en_US-joe-medium': 'OHF-Voice: CC0 (creaky; YIN finds too few voiced frames to measure it)',
}


def md5(*a): return hashlib.md5('|'.join(map(str, a)).encode()).hexdigest()[:16]


def bp(x, kind, f, order=2):
    return sosfilt(butter(order, f, btype=kind, fs=SR, output='sos'), x).astype(np.float32)


def trim(a, thr=.01, lead=.03, tail=.12):
    nz = np.nonzero(np.abs(a) > thr * np.abs(a).max())[0]
    return a[max(0, nz[0] - int(lead * SR)): nz[-1] + int(tail * SR)] if len(nz) else a[:1]


# ------------------------------------------------------------------------------------------------ engines
_kok = None


def kokoro():
    global _kok
    if _kok is None:
        import onnxruntime as ort
        from kokoro_onnx import Kokoro
        so = ort.SessionOptions(); so.intra_op_num_threads = 1; so.inter_op_num_threads = 1
        _kok = Kokoro.from_session(ort.InferenceSession(os.path.join(KOKORO_DIR, 'kokoro-v1.0.onnx'), so, providers=['CPUExecutionProvider']),
                                   os.path.join(KOKORO_DIR, 'voices-v1.0.bin'))
        _kok.vecs = np.load(os.path.join(KOKORO_DIR, 'voices-v1.0.bin'))
    return _kok


def voice_label(v):
    return v if isinstance(v, str) else ' + '.join(f'{w:g}·{n}' for n, w in v.items())


def kokoro_say(text, voice, speed):
    p = os.path.join(CACHE, 'k_' + md5('kokoro', voice_label(voice), speed, text) + '.npy')
    if os.path.exists(p): return np.load(p)
    k = kokoro(); first = voice if isinstance(voice, str) else next(iter(voice))
    vec = voice if isinstance(voice, str) else sum(w * k.vecs[n] for n, w in voice.items()).astype(np.float32)
    lang = 'en-gb' if first.startswith('b') else 'en-us'
    a, sr = k.create(text, voice=vec, speed=speed, lang=lang)
    a = trim(resample_poly(a.astype(np.float64), SR, sr)); a = (a / (np.abs(a).max() + 1e-9) * .9).astype(np.float32)
    np.save(p, a); return a


def piper_model(name):
    """fetch the model once, then a copy whose two RandomNormalLike nodes carry fixed seeds (Piper's VITS noise is
    otherwise drawn afresh on every run); the model is loaded fresh for every line, so each line is reproducible"""
    src = os.path.join(PIPER, name + '.onnx'); dst = os.path.join(PIPER_S, name + '.onnx')
    if not os.path.exists(dst):
        sub = PIPER_VOICES[name][0]
        for ext in ('.onnx', '.onnx.json'):
            if not os.path.exists(src.replace('.onnx', ext)):
                subprocess.run(['curl', '-sfL', '-o', src.replace('.onnx', ext), HF + f'{sub}/{name}{ext}'], check=True)
        import onnx
        m = onnx.load(src)
        for k, n in enumerate(n for n in m.graph.node if n.op_type.startswith('Random')):
            n.attribute.append(onnx.helper.make_attribute('seed', float(1924 + k)))
        onnx.save(m, dst); open(dst + '.json', 'w').write(open(src + '.json').read())
    return dst


def piper_say(text, model, speaker, length_scale):
    p = os.path.join(CACHE, 'p_' + md5('piper', model, speaker, length_scale, text) + '.npy')
    if os.path.exists(p): return np.load(p)
    from piper_tts import PiperVoice, SynthesisConfig
    v = PiperVoice.load(piper_model(model))
    sid = v.config.speaker_id_map.get(speaker) if speaker else None
    a = np.concatenate([c.audio_float_array for c in v.synthesize(text, SynthesisConfig(speaker_id=sid, length_scale=length_scale))])
    a = trim(resample_poly(a.astype(np.float64), SR, v.config.sample_rate)); a = (a / (np.abs(a).max() + 1e-9) * .9).astype(np.float32)
    np.save(p, a); return a


def render_line(text, m, slower=False):
    f = .95 if slower else 1.0
    if m['engine'] == 'kokoro': a = kokoro_say(text, m['voice'], round(m['speed'] * f, 3))
    else: a = piper_say(text, m['model'], m.get('speaker'), round(m['length_scale'] / f, 3))
    if m.get('flatten'):
        al, ref = m['flatten']
        p = os.path.join(CACHE, 'f_' + md5(md5(a.tobytes()), al, ref) + '.npy')
        if os.path.exists(p): a = np.load(p)
        else: a = SV.flatten(a, SR, al, ref); np.save(p, a)
    pt = m.get('pitch', 1.0)
    if pt != 1.0:
        from fractions import Fraction
        r = Fraction(pt).limit_denominator(40); a = resample_poly(a, r.denominator, r.numerator).astype(np.float32)
    return SV.fx_chain(a.astype(np.float32), m.get('fx', 'dry'))


# ------------------------------------------------------------------------------------------------ treatments
def treat(x, kind, seed=1924):
    """x: mono float32 of the whole tryout. Returns stereo (n, 2)."""
    rng = np.random.default_rng(seed); n = len(x); t = np.arange(n) / SR
    if kind is None: return None
    if kind == 'room':
        return LM.reverb(x, .32, .10)[:n]
    if kind in ('78', 'wireless'):
        heavy = kind == '78'
        # the carbon button: asymmetric soft saturation and a grain of noise that rides on the voice
        e = np.sqrt(np.maximum(LM.filt(x ** 2, 'lowpass', 30), 0) + 1e-9)
        y = np.tanh(2.2 * (x + .18 * x ** 2)) / np.tanh(2.2)
        y = y + (.05 if heavy else .03) * e * LM.filt(rng.standard_normal(n).astype(np.float32), 'highpass', 1500)
        # the horn (78) or the studio (wireless): a room first, as the microphone hears it
        y = LM.reverb(y.astype(np.float32), .45 if heavy else .55, .14 if heavy else .18)[:n].mean(1)
        lo, hi = (250, 3500) if heavy else (200, 4000)
        y = bp(bp(y, 'highpass', lo, 8 if heavy else 4), 'lowpass', hi, 4)    # 8th order: the 1924 Columbias have almost nothing under 250 Hz
        if heavy:   # a horn resonance near 1.1 kHz
            y = y + .5 * bp(bp(y, 'highpass', 800, 2), 'lowpass', 1500, 2)
        # wow (0.55 Hz) and flutter (6.5 Hz): the turntable
        A, B = (.0025, .0004) if heavy else (.0008, .0002)
        pos = np.arange(n) + SR * (A * np.sin(2 * np.pi * .55 * t) / (2 * np.pi * .55) + B * np.sin(2 * np.pi * 6.5 * t) / (2 * np.pi * 6.5))
        pos = np.clip(pos, 0, n - 2); i = pos.astype(int); fr = pos - i; y = y[i] * (1 - fr) + y[i + 1] * fr
        rms = np.sqrt(np.mean(y[np.abs(y) > .05 * np.abs(y).max()] ** 2))
        # the surface: hiss swishing once a revolution (78/60 Hz), and crackle (Poisson clicks)
        hiss = bp(bp(rng.standard_normal(n).astype(np.float32), 'highpass', 300, 2), 'lowpass', 6000, 2)
        hiss *= (1 + .35 * np.sin(2 * np.pi * 1.3 * t)) * rms * (10 ** ((-30 if heavy else -40) / 20)) / (np.std(hiss) + 1e-9)
        noise = hiss
        if heavy:
            cr = np.zeros(n, np.float32); k = rng.poisson(7 * n / SR)
            for p_, a_ in zip(rng.integers(0, n - 64, k), rng.lognormal(-1.2, .8, k)):
                cr[p_:p_ + 64] += np.float32(min(a_, 2.5) * rms * .9) * np.exp(-np.arange(64) / 9.0) * rng.choice([-1, 1])
            noise = noise + bp(bp(cr, 'highpass', 300, 2), 'lowpass', 6000, 2)
        y = bp(y + noise, 'lowpass', 6000 if heavy else 7000, 2)
        return np.stack([y, y], 1).astype(np.float32)
    raise ValueError(kind)


def pan(x, p):
    return np.stack([x * math.sqrt((1 - p) / 2), x * math.sqrt((1 + p) / 2)], 1).astype(np.float32) * math.sqrt(2)


# ------------------------------------------------------------------------------------------------ the archive (idea 2)
NORM = lambda w: re.sub(r"[^a-z0-9']", '', w.lower()).strip("'")
_tr = None


def transcripts():
    global _tr
    if _tr is None: _tr = json.load(open(ODYSSEY))
    return _tr


# Never used: named public figures speaking (astronauts, Lowell Thomas, Henry Ford's company film, radio-star revues),
# feature films and dramas with credited stars, newsreels (politicians), and the excluded archives.
BLOCK = re.compile(r'lowell thomas|friendship seven|freedom seven|apollo|eagle has landed|soyuz|command performance|something to sing about|'
                   r'scrooge|gulliver|henry ford|radio dial|story of nbc|back of the mike|fighter for freedom|frederick douglass|belmont|'
                   r'pathe news|leader news|news\b|mr\. bell|president|senator|wsb|gpb|boohoo|lindbergh|federal government|'
                   r'mooch|hollywood|three little kittens|hi diddle|puppies|billie|andy\'s animal|'
                   r'back-room boy|broadway limited|street of memory', re.I)   # feature films with star comedians and actors; an unverifiable studio short
# the Eelman's films: industry, communications, building and selling
BOOSTER = re.compile(r'progress|industr|power|oil|highway|road\b|wires|telephone|telegraph|steel|iron|weld|electron|television|radio|'
                     r'plastic|diesel|train|machine|factory|rubber|metal|commun|business|money|corporation|working|aviation|'
                     r'\bcan\b|bridge|dam\b|build|limited|tomorrow|future|modern|coaxial|dial|wheels|streamlines|gasoline|'
                     r'printing|typesetting|linotype|harvest|fair\b|exposition|parade of homes|crossroads|singing wires|insurance|'
                     r'welding|sheet metal|woodworker|air\b|explosives|we use power|electrical|television', re.I)


def clip_rate(ws):
    """speaking rate inside the clip's runs of speech: words per second over inter-word gaps under 0.8 s"""
    g = np.diff([w[1] for w in ws]); g = g[g < .8]
    return float(len(g) / g.sum()) if len(g) >= 5 and g.sum() > 0 else None


def pools():
    """each character's films, in tiers: tier 1 is the character's own kind of film, tier 2 its own rate in any
    allowed year, tier 3 any allowed clip (1930-1963, not blocked). Returns {who: {clip: tier}} and the clip rates."""
    d = transcripts(); P = {'V': {}, 'E': {}}; R = {}
    for k, v in sorted(d.items()):
        y = v.get('year'); t = v.get('title') or ''
        if not y or not (1930 <= y <= 1963) or BLOCK.search(t + ' ' + v['video']): continue
        r = clip_rate(v['words']); R[k] = r
        if r is None: continue
        P['V'][k] = 1 if (y <= 1949 and r <= 3.2) else 2 if r <= 3.5 else 3
        P['E'][k] = 1 if (1940 <= y <= 1959 and r >= 3.5 and BOOSTER.search(t)) else 2 if r >= 3.4 else 3
    P['N'] = P['V']
    P['A'] = {k: 1 for k in P['V']}          # the open collage: every allowed clip, as the Found Odyssey
    return P, R


READ = set()     # every clip this build reads (a cold build fetches exactly these, one at a time)


def fetch_clip(cid):
    """the clip's sound, mono at SR, cached; fetched once, one at a time"""
    READ.add(cid)
    npy = os.path.join(CLIPS, cid + '.npy')
    if os.path.exists(npy): return np.load(npy)
    mp4 = os.path.join(CLIPS, cid + '.mp4')
    if not os.path.exists(mp4):
        print('   fetch', cid, transcripts()[cid].get('title'), transcripts()[cid].get('year'), flush=True)
        subprocess.run(['curl', '-sfL', '--retry', '3', '-o', mp4 + '.part', transcripts()[cid]['video']], check=True)
        os.replace(mp4 + '.part', mp4)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp4, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy(); np.save(npy, a); return a


def word_dur(w):
    """a generous estimate of how long a word lasts when said briskly (the transcripts give starts only)"""
    return min(.95, max(.2, .1 + .075 * len(NORM(w))))


def cut(cid, p, n, head=1.0, tail=0.0):
    """words p..p+n-1 of a clip. A word ends where the next begins (the transcript has starts only), but no later than
    a generous estimate of its own length (so a pause or a music bed after the last word is not carried along); then the
    tail is trimmed where the voice falls 30 dB under the fragment's peak; both cuts move to the quietest 10 ms nearby
    (a valley between words); 12 ms fades. head/tail: keep only that share
    of a single word (a part-word, for the words the archive never says)."""
    ws = transcripts()[cid]['words']; a = fetch_clip(cid)
    h = int(.01 * SR); env = np.sqrt(np.convolve(a.astype(np.float64) ** 2, np.ones(h) / h, 'same'))
    def valley(t, lo, hi):                       # the quietest 10 ms near a boundary: cut between words, not inside one
        i0, i1 = max(0, int((t + lo) * SR)), min(len(a) - 1, int((t + hi) * SR))
        return (i0 + int(np.argmin(env[i0:i1:h // 2])) * (h // 2)) / SR if i1 - i0 > h else t
    t0 = valley(ws[p][1], -.12, .02)
    last = ws[p + n - 1]
    t1 = min(ws[p + n][1] if p + n < len(ws) else 1e9, last[1] + word_dur(last[0]), len(a) / SR)
    t1 = min(valley(t1, -.06, .06), len(a) / SR)
    if n == 1 and (head < 1 or tail > 0):
        d = t1 - t0; t0, t1 = t0 + tail * d, t0 + head * d
    x = a[int(t0 * SR):int(t1 * SR)].astype(np.float32)
    if len(x) < 64: return x, t0, t1
    env = np.sqrt(np.convolve(x ** 2, np.ones(h) / h, 'same'))
    on = np.nonzero(env > env.max() * 10 ** (-30 / 20))[0]
    if len(on): x = x[:min(len(x), on[-1] + int(.04 * SR))]; t1 = t0 + len(x) / SR
    f = int(.012 * SR); f = min(f, len(x) // 4)
    if f > 0: x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    return x, t0, t1


_ALIGN = {}


def _aligner():
    if 'm' not in _ALIGN:
        from faster_whisper import WhisperModel
        _ALIGN['m'] = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
        pth = os.path.join(SCR, 'align.json')
        _ALIGN['cache'] = json.load(open(pth)) if os.path.exists(pth) else {}
        _ALIGN['path'] = pth
    return _ALIGN['m'], _ALIGN['cache']


def cut_whole(cid, p, n, pad=.10):
    """words p..p+n-1 of a clip, whole. cut() clips them: it caps the last word at a length estimate and trims 30 dB
    under the peak, so final words lost their ends ('That's the general idea.' was heard 'That's the general I').
    The archive's transcripts give word starts only, and energy cannot tell a voice's end from a music bed under it,
    so the sentence is aligned again: faster-whisper small.en with word timestamps on a window from the previous word
    to the next (or 2 s past the last), and the sentence's own first and last words are found in it (in order, by
    spelling). Start: the earlier of the two starts (but at most 0.25 s before the transcript's), then back to the quietest 10 ms within 80 ms. End: the recogniser's
    end of the last word plus `pad` s of the room, not past the next word's start; then forward to the quietest 10 ms
    within 60 ms. Falls back to cut() when the words are not found. 10 ms fade in, 50 ms fade out.
    Alignments are cached in SCR/align.json."""
    ws = transcripts()[cid]['words']; a = fetch_clip(cid); L = len(a) / SR
    key = f'{cid}:{p}:{n}'
    m, cache = _aligner()
    if key not in cache:
        w0 = max(0.0, (ws[p - 1][1] if p > 0 else ws[p][1] - .6) - .05)
        nxt = ws[p + n][1] if p + n < len(ws) else L
        w1 = min(L, max(nxt + .3, ws[p + n - 1][1] + 1.0), ws[p + n - 1][1] + 2.0)
        x = resample_poly(a[int(w0 * SR):int(w1 * SR)].astype(np.float64), 16000, SR).astype(np.float32)
        segs, _ = m.transcribe(x, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
        cache[key] = dict(w0=w0, nxt=nxt, words=[(NORM(w.word), round(w0 + w.start, 3), round(w0 + w.end, 3)) for sg in segs for w in (sg.words or [])])
        json.dump(cache, open(_ALIGN['path'], 'w'))
    c = cache[key]; hw = [w for w in c['words'] if w[0]]
    want = [NORM(w) for w, _ in ws[p:p + n]]; want = [w for w in want if w]
    def find(word, near, after=-1.0):
        cand = [w for w in hw if w[1] >= after - .05 and (w[0] == word or w[0][:4] == word[:4] or word in w[0] or w[0] in word)]
        return min(cand, key=lambda w: abs(w[1] - near)) if cand else None
    f = find(want[0], ws[p][1]) if want else None
    l = find(want[-1], ws[p + n - 1][1], f[1] if f else -1.0) if want else None
    if not f or not l:
        return cut(cid, p, n)
    h = int(.01 * SR); env = np.sqrt(np.convolve(a.astype(np.float64) ** 2, np.ones(h) / h, 'same'))
    def valley(t, lo, hi):
        i0, i1 = max(0, int((t + lo) * SR)), min(len(a) - 1, int((t + hi) * SR))
        return (i0 + int(np.argmin(env[i0:i1:h // 2])) * (h // 2)) / SR if i1 - i0 > h else t
    t0 = valley(max(min(f[1], ws[p][1]), ws[p][1] - .25), -.08, 0.0)   # the recogniser starts a word early after silence: at most 0.25 s back
    t1 = min(l[2] + pad, c['nxt'] if c['nxt'] > l[2] else L, L)
    t1 = min(valley(t1, 0.0, .06), L)
    x = a[int(t0 * SR):int(t1 * SR)].astype(np.float32)
    fi, fo = min(int(.01 * SR), len(x) // 4), min(int(.05 * SR), len(x) // 4)
    if fi > 0: x[:fi] *= np.linspace(0, 1, fi)
    if fo > 0: x[-fo:] *= np.linspace(1, 0, fo)
    return x, t0, t1


def context_f0(cid, p, n):
    """the speaker's F0 around a fragment: YIN over the speech from twelve words before to twelve words after it (the
    fragment alone is often too short to measure; the whole clip carries music and other voices)"""
    ws = transcripts()[cid]['words']; a = fetch_clip(cid)
    i0 = max(0, p - 12); i1 = min(len(ws) - 1, p + n + 11)
    t0 = ws[i0][1]; t1 = min(ws[i1][1] + word_dur(ws[i1][0]), len(a) / SR)
    f, nv = frag_f0(a[int(t0 * SR):int(t1 * SR)])
    return f if nv >= 25 else None


def level(x, target=-23.0):
    """speech-level match for found fragments: RMS of the loud part to target dBFS"""
    loud = x[np.abs(x) > .1 * (np.abs(x).max() + 1e-9)]
    r = np.sqrt(np.mean(loud ** 2)) if len(loud) else 1e-6
    return (x * 10 ** (target / 20) / (r + 1e-9)).astype(np.float32)


def frag_f0(x):
    y = resample_poly(x.astype(np.float64), 16000, SR)
    if len(y) < 2400: return None, 0          # too short to measure (the series' YIN needs a frame and a lag)
    s = CA.f0_stats(y, 16000)
    return s['median'], s['voiced_frames']


# F0 bands each character's found voice must sit in (measured on the fragment itself, or on its clip if the fragment
# has too few voiced frames): the Vulture low, the Eelman a brighter male voice; women's and children's voices are left
# out because the series' two are male figures.
F0_BAND = {'V': (85, 140), 'N': (85, 140), 'E': (135, 205)}       # where each character's voice should sit
F0_HARD = {'V': (75, 145), 'N': (75, 145), 'E': (125, 205)}       # outside this, the fragment is refused
# Words the archive never says (in its allowed years) are cut from a word it does say: (word, keep head share, drop tail share)
PART_WORDS = {'eel': [('steel', 1.0, .36), ('wheel', 1.0, .22)], 'star': [('start', .78, 0), ('stars', .85, 0)],
              'allow': [('allowed', .82, 0)], 'eelman': None}
SPLIT = {'eelman': ['eel', 'man']}
MAX_TRY = 25     # candidates tried (and fetched) per word before falling back: fetch only what is used, near enough


class Archive:
    def __init__(self):
        self.P, self.R = pools(); d = transcripts(); self.at = {}
        for k in sorted(self.P['V']):
            for p, w in enumerate(d[k]['words']): self.at.setdefault(NORM(w[0]), []).append((k, p))
        self.reject = {}; self.ok = {}; self.used = {'V': [], 'E': [], 'N': [], 'A': []}; self.film = {}

    def fits(self, cid, who, p, n):
        """the F0 of the voice around this fragment, in its clip: refused if unmeasurable or outside the character's hard band; inside it, the
        film's record (in or out of the character's band) steers the next choices toward films whose voice fits"""
        if who == 'A': return True, None
        key = (cid, p, n)
        if key not in self.ok:
            f = context_f0(cid, p, n)
            if f is not None:                     # and the fragment itself, where it is long enough to measure
                x, _, _ = cut(cid, p, n); y = np.concatenate([resample_poly(x.astype(np.float64), 16000, SR), np.zeros(2400)])
                ff, v = CA.yin(y, 16000, frame=640, hop=160, thr=.15)
                if v.sum() >= 5 and not (F0_HARD[who][0] <= np.median(ff[v]) <= F0_HARD[who][1]): f = float(np.median(ff[v]))
            self.ok[key] = f
        f = self.ok[key]; lo, hi = F0_HARD[who]; t = transcripts()[cid].get('title')
        if f is not None:
            b = F0_BAND[who]; self.film.setdefault((t, who), []).append(1 if b[0] <= f <= b[1] else -1)
        if f is None or not (lo <= f <= hi): self.reject[(cid, p, who)] = f; return False, f
        return True, f

    def best_run(self, toks, k, who, exclude=()):
        """the longest run of toks[k:] said word for word in one clip of the character's own films"""
        d = transcripts(); P = self.P[who]; best = None
        for cid, p in self.at.get(toks[k], []):
            if cid not in P or (cid, p, who) in self.reject or (cid, p) in exclude: continue
            ws = d[cid]['words']; n = 0
            while k + n < len(toks) and p + n < len(ws) and NORM(ws[p + n][0]) == toks[k + n]: n += 1
            target = 2.6 if who in 'VN' else 4.3 if who == 'E' else 3.3
            cold = ws[p][1] < .2                      # the clip may begin mid-word
            # the character's own kinds of film (tiers 1-2) first, then the longest run, then films whose voice has
            # measured in the character's band, tier 1 over 2, a voice already used, a rate near the character's
            fv = self.film.get((d[cid].get('title'), who)); film = float(np.mean(fv)) if fv else 0.0   # the film's voice, as measured so far
            key = (P[cid] <= 2, not cold, n, film, -P[cid], cid in self.used[who], -abs((self.R.get(cid) or 3.3) - target), cid, -p)
            if best is None or key > best[0]: best = (key, cid, p, n)
        return best

    def word_frag(self, toks, k, who):
        """the next fragment for toks[k:], with its F0 checked; falls back to part-words, then a gap"""
        tried = set()
        while len(tried) < MAX_TRY:
            b = self.best_run(toks, k, who, tried)
            if b is None: break
            _, cid, p, n = b
            ok, f0 = self.fits(cid, who, p, n)
            if ok:
                x, t0, t1 = cut(cid, p, n)
                if cid not in self.used[who]: self.used[who].append(cid)
                return dict(clip=cid, t0=round(t0, 3), t1=round(t1, 3), words=' '.join(w[0] for w in transcripts()[cid]['words'][p:p + n]),
                            n=n, p=p, tier=self.P[who][cid], f0=f0), x, n
            tried.add((cid, p))
        w = toks[k]
        for alt, head, tail in PART_WORDS.get(w) or []:
            tried = set()
            while len(tried) < MAX_TRY:
                b = self.best_run([alt], 0, who, tried)
                if b is None: break
                _, cid, p, _n = b
                ok, f0 = self.fits(cid, who, p, 1)
                if ok:
                    x, t0, t1 = cut(cid, p, 1, head, tail)
                    return dict(clip=cid, t0=round(t0, 3), t1=round(t1, 3), words=f'{transcripts()[cid]["words"][p][0]} (cut to "{w}")', n=1,
                                p=p, head=head, tail=tail, tier=self.P[who][cid], part_of=alt, f0=f0), x, 1
                tried.add((cid, p))
        return dict(gap=w), np.zeros(int(.25 * SR), np.float32), 1

    def collage(self, text, who):
        toks = []
        for w in text.split():
            w = NORM(w)
            if w: toks += SPLIT.get(w, [w])
        k = 0; frags = []; xs = []
        while k < len(toks):
            f, x, n = self.word_frag(toks, k, who); frags.append(f); xs.append(level(x) if 'clip' in f else x); k += n
        return join_frags(xs, who), frags, round(sum(f['n'] for f in frags if 'clip' in f and 'part_of' not in f) / len(toks), 3)


def join_frags(xs, who):
    sil = np.zeros(int((.14 if who in 'VN' else .02 if who == 'E' else .04) * SR), np.float32)   # the Vulture's words set apart, the Eelman's run together
    return np.concatenate([np.concatenate([x, sil]) for x in xs])


def replay(q):
    """a pinned fragment, cut again from its clip (fetched if not cached)"""
    if 'gap' in q: return np.zeros(int(.25 * SR), np.float32)
    return level(cut(q['clip'], q['p'], q['n'], q.get('head', 1.0), q.get('tail', 0.0))[0])


# ------------------------------------------------------------------------------------------------ found answers
STOPW = set(SV.STOP) | {'s', 't', 've', 're', 'll', 'd', 'm', 'o', 'oh'}
# What each line is about, for the archive to answer: (word or phrase, weight); a word also matches its plural; 'stem*'
# matches any word that begins with the stem. The best whole sentence wins; a sentence with figures in it is passed over.
THEMES = {
    'E1': [('good morning', 5), ('morning', 3), ('allow me', 4), ('how do you do', 4), ('hello', 3), ('steel', 3), ('line', 2), ('introduc*', 2)],
    'V1': [('hat', 4), ('eel', 4), ('cap', 3), ('costume', 3), ('disguise*', 3), ('look like', 3), ('looks like', 3), ('fish', 2), ('snake', 2), ('dress*', 1), ('funny', 1)],
    'E2': [('my name', 4), ('call me', 4), ('name', 3), ('i am', 3), ('man', 1)],
    'E3': [('broadcast*', 4), ('radio', 3), ('television', 3), ('antenna', 3), ('transmit*', 3), ('air', 2), ('signal', 2), ('station', 2), ('tower', 2), ('message', 2)],
    'V2': [('crane', 4), ('derrick', 4), ('tower', 3), ('hoist*', 3), ('lift*', 2), ('boom', 2), ('looks like', 2), ('steel', 1)],
    'V3': [('what goes up', 5), ('come down', 4), ('comes down', 4), ('came down', 4), ('fall*', 3), ('fell', 3), ('gravity', 3), ('down', 1), ('up', 1)],
    'N1': [('star', 4), ('every night', 4), ('night', 3), ('sky', 3), ('watch*', 3), ('hill*', 3), ('road', 3), ('below', 2), ('fell', 2)],
}


def utterances(P):
    """the archive's whole sentences in the given pool: (clip, p0, p1) word positions, sentence-shaped, 1-7 s"""
    d = transcripts(); U = []
    for cid in sorted(P):
        ws = d[cid]['words']; a = 0
        for k in range(len(ws)):
            gap = ws[k + 1][1] - ws[k][1] if k + 1 < len(ws) else 9
            end = re.search(r'[.!?]$', ws[k][0]) or gap > 1.2
            if not end: continue
            b = k + 1
            begins = ws[a][0][:1].isupper() and (a > 0 or ws[a][1] > .25)
            ends = bool(re.search(r'[.!?]$', ws[b - 1][0])) and b < len(ws)
            dur = (ws[b][1] if b < len(ws) else ws[b - 1][1] + .6) - ws[a][1]
            if begins and ends and 3 <= b - a <= 22 and 1.0 <= dur <= 7.0: U.append((cid, a, b))
            a = b
    return U


def answer_score(theme, text):
    if re.search(r'\d', text): return 0.0
    t = ' ' + ' '.join(NORM(w) for w in text.split()) + ' '
    s = 0.0
    for stem, w in theme:
        if stem.endswith('*'): s += w * bool(re.search(r' ' + re.escape(stem[:-1]), t))
        else: s += w * bool(re.search(r' ' + re.escape(stem) + r's? ', t))
    return s


def answers(arch, line):
    """the archive's answer to a line: the best-scoring whole sentence from the speaker's own films (tiers 1-2) whose
    voice fits; if none fits, from any allowed film (tier 3) in the speaker's pitch range"""
    who = 'V' if line['who'] in 'VN' else 'E'
    d = transcripts(); th = THEMES[line['id']]
    for tiers in ((1, 2), (3,)):
        P = {k: t for k, t in arch.P[who].items() if t in tiers}
        U = arch.U.setdefault((who, tiers), utterances(P))
        cands = []
        for cid, a, b in U:
            txt = ' '.join(w[0] for w in d[cid]['words'][a:b]); sc = answer_score(th, txt)
            if sc <= 0: continue
            dur = d[cid]['words'][b][1] - d[cid]['words'][a][1]
            cands.append((-(sc + (.5 if P[cid] == 1 else 0) - .08 * abs(dur - 3.0)), cid, a, b, txt))
        cands.sort()
        for _, cid, a, b, txt in cands:
            if any(u['clip'] == cid for u in arch.answered): continue
            ok, f0 = arch.fits(cid, line['who'], a, b - a)
            if ok:
                x, t0, t1 = cut(cid, a, b - a)
                f = dict(clip=cid, t0=round(t0, 3), t1=round(t1, 3), words=txt, n=b - a, p=a, tier=P[cid], f0=f0, answers=line['id'])
                arch.answered.append(f); return f, level(x), [c[4] for c in cands[:5]]
    return None, np.zeros(1, np.float32), []


# ------------------------------------------------------------------------------------------------ assembling, levels, encoding
def assemble(segs):
    """segs: [(mono, pan, entry)] in order, GAP between them. Returns mono sum, stereo, and the entries with t0/t1."""
    t = .4; ents = []; n = int((.4 + sum(len(s[0]) / SR + GAP for s in segs) + .6) * SR)
    mono = np.zeros(n, np.float32); st = np.zeros((n, 2), np.float32)
    for x, p, e in segs:
        i = int(t * SR); mono[i:i + len(x)] += x; st[i:i + len(x)] += pan(x, p)
        ents.append(dict(e, t0=round(t, 3), t1=round(t + len(x) / SR, 3))); t += len(x) / SR + GAP
    return mono, st, ents


def ebur128(path):
    r = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return dict(integrated_lufs=float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)), true_peak_dbtp=float(re.search(r'Peak:\s+(-?[\d.inf]+) dBFS', tail).group(1)))


def encode(st, path):
    """-17 LUFS, then the limiter; AAC 96k; measured on the file; the ceiling steps down until true peak <= -1 dBTP"""
    ceil = .79
    for _ in range(6):
        y = st.copy()
        for _ in range(4):
            y = y * 10 ** ((-17.0 - LM.lufs(y)) / 20); y = LM.limit(y, ceil)
        raw = np.clip(y, -1, 1).astype('<f4').tobytes()
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'aac', '-b:a', '96k',
                        '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', '-movflags', '+faststart', path], input=raw, check=True)
        m = ebur128(path)
        if m['true_peak_dbtp'] <= -1.0 and abs(m['integrated_lufs'] + 17) <= .5: break
        ceil *= .9
    m['limiter_ceiling'] = round(ceil, 3); return m


_wh = None


def recognise(path, ents):
    """faster-whisper small.en on the tryout, greedy, decoding each line's window (0.25 s either side) on its own: the
    recogniser is told where the lines are, never what they say (on the found collage, one long decode lost its
    timestamps and stopped)"""
    global _wh
    if _wh is None:
        from faster_whisper import WhisperModel
        _wh = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=1, num_workers=1)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    clips = [v for e in ents for v in (max(0.0, e['t0'] - .25), e['t1'] + .25)]
    segs, _ = _wh.transcribe(np.frombuffer(raw, np.float32).copy(), language='en', beam_size=5, temperature=0.0, word_timestamps=True,
                             condition_on_previous_text=False, vad_filter=False, clip_timestamps=clips)
    return [(w.word.strip(), float(w.start), float(w.end)) for s in segs for w in (s.words or [])]


def line_recall(ents, wt):
    """each recognised word goes to the line whose window is nearest its midpoint; in-order recall of content words
    (the series' voice.recall). The recogniser's 'eel man' / 'eel-man' is read as the one word 'Eelman'."""
    own = [[] for _ in ents]
    for w in wt:
        m = (w[1] + w[2]) / 2
        k = min(range(len(ents)), key=lambda i: (max(0.0, ents[i]['t0'] - m, m - ents[i]['t1']), i)); own[k].append(w)
    rows = []
    for e, heard in zip(ents, own):
        txt = re.sub(r"\b(?:eel|eels|ill|heal|he'll)[\s-]+man\b", 'eelman', ' '.join(w[0] for w in heard), flags=re.I)
        got, n = SV.recall(e['say'], txt)
        rows.append(dict(id=e['id'], who=e['who'], say=e['say'], heard=' '.join(w[0] for w in heard), recovered=got, content_words=n,
                         recall=round(got / max(1, n), 2), span=(round(heard[0][1], 3), round(heard[-1][2], 3)) if heard else None))
    return rows


def measure(path, ents):
    """recall per line (the recogniser on the delivered .m4a), the casting gate (the series' casting.py: YIN over the
    recogniser's word spans of each line; words per second over the lines), the star measured alongside"""
    wt = recognise(path, ents)
    rows = line_recall(ents, wt)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(np.float64)
    lines = [dict(who=e['who'], say=e['say'], t0=e['t0'], t1=e['t1']) for e in ents]
    spans = [tuple(r['span']) if r['span'] else (e['t0'], e['t1']) for r, e in zip(rows, ents)]
    stats = CA.speaker_stats(a, 16000, lines, spans=spans)
    g = CA.gate(stats, 'V', 'E', 1.3)
    per = {}
    for r in rows:
        q = per.setdefault(r['who'], [0, 0]); q[0] += r['recovered']; q[1] += r['content_words']
    rec = {k: round(v[0] / max(1, v[1]), 3) for k, v in per.items()}
    rec['all'] = round(sum(v[0] for v in per.values()) / max(1, sum(v[1] for v in per.values())), 3)
    return dict(lines=rows, recall=rec, stats=stats, gate=g, heard=' '.join(w[0] for w in wt))


def spectrum(path):
    """long-term spectrum of the louder half of the frames: the share of energy above 3.5 kHz and below 250 Hz (dB of
    the total; an acoustic 78 has almost nothing outside 250-3500 Hz, a modern TTS voice a great deal above it), and
    the spectral centroid"""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).astype(np.float64)
    n = 4096; fr = np.array([a[i:i + n] * np.hanning(n) for i in range(0, len(a) - n, n // 2)])
    e = (fr ** 2).sum(1); fr = fr[e > np.percentile(e, 50)]
    P = (np.abs(np.fft.rfft(fr, axis=1)) ** 2).mean(0); f = np.fft.rfftfreq(n, 1 / SR)
    db = lambda m: round(float(10 * np.log10(P[m].sum() / P.sum() + 1e-12)), 1)
    return dict(above_3500_db=db(f > 3500), below_250_db=db(f < 250), centroid_hz=int((P * f).sum() / P.sum()))


# ------------------------------------------------------------------------------------------------ the tryouts
def build_casting(c):
    segs = []
    for ln in SCRIPT:
        m = c['V'] if ln['who'] in 'VN' else c['E']
        x = render_line(ln['say'], m, slower=ln['who'] == 'N')
        segs.append((x, m.get('pan', 0.0), dict(ln)))
    mono, st, ents = assemble(segs)
    if c['treat'] in ('78', 'wireless'): st = treat(mono, c['treat'])
    elif c['treat'] == 'room':
        st = np.stack([LM.reverb(st[:, 0], .32, .10)[:len(st)].mean(1), LM.reverb(st[:, 1], .32, .10, seed=6)[:len(st)].mean(1)], 1)
    return st, ents, []


SELECTION = os.path.join(HERE, 'selection.json')


def build_found(f, arch, pins=None):
    """pins: the fragments a previous search chose (selection.json): replayed as they are, so a rebuild fetches only
    the clips it uses. Without pins (first build, or `build.py --search`) the archive is searched and the pins written."""
    segs = []; frags = []
    base = CASTINGS[0]
    for ln in SCRIPT:
        if f['kind'] in ('collage', 'collage-open'):
            who = ln['who'] if f['kind'] == 'collage' else 'A'
            if pins is not None:
                fr = [dict(q) for q in pins if q['line'] == ln['id']]; x = join_frags([replay(q) for q in fr], who)
                cov = round(sum(q['n'] for q in fr if 'clip' in q and 'part_of' not in q) / max(1, sum(q.get('n', 1) for q in fr)), 3)
            else:
                x, fr, cov = arch.collage(ln['say'], who)
                for q in fr: q['line'] = ln['id']
            frags += fr
            segs.append((x, -.35 if ln['who'] in 'VN' else .35, dict(ln, coverage=cov, runs=len([q for q in fr if 'clip' in q]))))
        else:
            m = base['V'] if ln['who'] in 'VN' else base['E']
            x = render_line(ln['say'], m, slower=ln['who'] == 'N')
            segs.append((x, m.get('pan', 0.0), dict(ln)))
            if pins is not None:
                q = next((dict(q) for q in pins if q['line'] == ln['id']), None); y = replay(q) if q else None
            else:
                q, y, top = answers(arch, ln)
                if q: q['line'] = ln['id']; q['candidates'] = top
            if q:
                frags.append(q)
                segs.append((y, 0.0, dict(id=ln['id'] + 'a', who='A' + ('V' if ln['who'] in 'VN' else 'E'), say=q['words'], answer=True)))
    mono, st, ents = assemble(segs)
    st = np.stack([LM.reverb(st[:, 0], .3, .06)[:len(st)].mean(1), LM.reverb(st[:, 1], .3, .06, seed=6)[:len(st)].mean(1)], 1)
    return st, ents, frags


def clip_meta(cid):
    v = transcripts()[cid]
    return dict(title=v.get('title'), year=v.get('year'), url=v['video'])


def main():
    search = '--search' in sys.argv
    only = set(a for a in sys.argv[1:] if not a.startswith('--'))
    sel = json.load(open(SELECTION)) if os.path.exists(SELECTION) else {}
    res_p = os.path.join(HERE, 'results.json')
    results = json.load(open(res_p)) if (only and os.path.exists(res_p)) else {}
    arch = None
    for c in CASTINGS + FOUND:
        if only and c['slug'] not in only: continue
        print('…', c['slug'], flush=True)
        if 'kind' in c:
            pins = None if (search or c['slug'] not in sel) else sel[c['slug']]
            if pins is None and arch is None: arch = Archive(); arch.U = {}; arch.answered = []
            st, ents, frags = build_found(c, arch, pins)
            if pins is None:
                sel[c['slug']] = [{k: v for k, v in q.items() if k not in ('title', 'year', 'url')} for q in frags]
                json.dump(sel, open(SELECTION, 'w'), indent=1)
        else:
            st, ents, frags = build_casting(c)
        path = os.path.join(HERE, 'tryout', c['slug'] + '.m4a')
        loud = encode(st, path)
        scored = [e for e in ents if not e.get('answer')]
        ms = measure(path, ents)
        ms['lines'] = [r for r in ms['lines'] if not r['id'].endswith('a')] + [dict(r, answer=True) for r in ms['lines'] if r['id'].endswith('a')]
        if 'kind' in c and c['kind'] == 'answers':     # the gate on the double act's own (Kokoro) lines; the answers alongside
            ms['answer_recall'] = round(sum(r['recovered'] for r in ms['lines'] if r.get('answer')) / max(1, sum(r['content_words'] for r in ms['lines'] if r.get('answer'))), 3)
        for q in frags:
            if 'clip' in q: q.update(clip_meta(q['clip']))
        if 'kind' in c: results.setdefault('_archive', {})['clips_read'] = len(READ)
        results[c['slug']] = dict(title=c['title'], why=c['why'], recipe=recipe(c), loudness=loud, spectrum=spectrum(path), duration_s=round(len(st) / SR, 2),
                                  lines=ents, measure=ms, fragments=frags)
        g = ms['gate']
        print(f"   gate {'PASS' if g.get('ok') else 'FAIL'} F0 {g.get('median_hz')} IQR st {g.get('iqr_st')} rate x{g.get('rate_ratio')} · recall {ms['recall']} · {loud}", flush=True)
        json.dump(results, open(res_p, 'w'), indent=1, default=float)
    write_sources(results); write_page(results)


def recipe(c):
    if 'kind' in c:
        return dict(found=c['kind'], pools=POOL_TEXT, base=('Kokoro lines as the baseline casting' if c['kind'] == 'answers' else None))
    def mem(m):
        r = dict(engine=m['engine'])
        if m['engine'] == 'kokoro': r.update(voice=voice_label(m['voice']), speed=m['speed'])
        else: r.update(model=m['model'] + (f":{m['speaker']}" if m.get('speaker') else ''), length_scale=m['length_scale'],
                       licence=PIPER_VOICES[m['model']][1])
        for k in ('pitch', 'flatten', 'fx', 'pan'):
            if k in m: r[k] = m[k]
        return r
    return dict(V=mem(c['V']), E=mem(c['E']), treatment=c['treat'] or 'clean')


POOL_TEXT = ('Eelman: 1940-1959 films whose titles are industrial, communications, building or booster subjects, clip speaking '
             'rate >= 3.5 words/s (tier 1); then any 1930-1963 clip >= 3.4 w/s (2); then any allowed clip (3). Vulture and star: '
             '1930-1949 clips <= 3.2 w/s (1); then any 1930-1963 clip <= 3.5 w/s (2); then any allowed clip (3). Each fragment '
             'is refused if the voice around it, in its clip, measures outside the character\'s range (YIN, which must find at least 25 voiced frames: Vulture 75-145 Hz, Eelman 125-205 Hz), '
             'and films whose voice measures in the character\'s band (Vulture 85-140, Eelman 135-205 Hz) are preferred.')

FOUND_TEXT = {
    'collage': 'Each line assembled left to right from the longest runs of its own words really said in one clip, from the '
               'character\'s own films. ' + POOL_TEXT + ' Words the archive never says are cut from words it does (eel from '
               'steel, star from start, allow from allowed) or left as a short silence. The Vulture\'s words are set 0.14 s apart, '
               'the Eelman\'s 0.02 s. Each fragment cut at its word starts, moved to the quietest 10 ms nearby, 12 ms fades, level matched, a light room.',
    'collage-open': 'As the Found Odyssey: the longest runs from any allowed clip (1930-1963, blocked titles excluded), '
                    'with no pitch check, whoever says them; part-words and gaps as in the cast collage.',
    'answers': 'Each line in the baseline Kokoro casting (am_liam / am_puck), then the best-scoring whole sentence from the '
               'speaker\'s films (the cast collage\'s pools and pitch ranges) that echoes the line\'s words and themes.',
}

TREAT_TEXT = {
    'clean': 'close and dry, no room', 'room': 'a small room (0.32 s, 10 % wet)',
    '78': 'acoustic 78 rpm: carbon-button grit, a 0.45 s room, 250-3500 Hz horn band with a 1.1 kHz resonance, 0.55 Hz wow and 6.5 Hz flutter, surface hiss at -30 dB swishing at 1.3 Hz, crackle; mono',
    'wireless': 'an early broadcast: carbon microphone, a 0.55 s studio, 200-4000 Hz, faint hiss at -40 dB, slight wow; mono',
}


# Films to verify before any use: who is speaking, and whether the film's copyright lapsed (a renewal search)
VERIFY = {
    'RCA Presentation: Television, An': 'the 1939 RCA film also has David Sarnoff (a named public figure) speaking; the fragment used is its anonymous narrator, but verify',
}


def write_sources(results):
    out = dict(
        note=('Found fragments are cut from the Moving Image Archive clips in the Cineosis Lab\'s Odyssey collection '
              '(cineosis-lab/lab/odyssey/transcripts.json, words timed by the lab\'s recogniser). The series rule today allows only '
              'films before 1931 and sound recordings before 1926; every clip used here is 1930-1963. Adopting found voices would '
              'need that rule changed, e.g. to "public-domain archival films, verified per clip, as the Cineosis Lab uses". '
              'No clip from WSB-TV, GPB or the BooHoo Ramblers; titles with named public figures, newsreels and feature films are excluded.'),
        models=dict(kokoro=dict(model='Kokoro v1.0 (kokoro-onnx 0.6.1), /root/kokoro/kokoro-v1.0.onnx', licence='Apache-2.0'),
                    piper={k: dict(url=HF + v[0] + '/', licence=v[1]) for k, v in PIPER_VOICES.items()},
                    piper_measured_not_cast=PIPER_CONSIDERED),
        fragments={})
    out['clips_read_by_the_build'] = results.get('_archive', {}).get('clips_read')
    for slug, r in results.items():
        if slug.startswith('_'): continue
        if r['fragments']:
            out['fragments'][slug] = [dict(line=q['line'], words=q.get('words'), gap=q.get('gap'), clip=q.get('clip'), title=q.get('title'), year=q.get('year'),
                                           url=q.get('url'), seconds=[q.get('t0'), q.get('t1')] if 'clip' in q else None, tier=q.get('tier'),
                                           f0_hz=q.get('f0'), part_of=q.get('part_of'), public_figure=False, verify=VERIFY.get(q.get('title')),
                                           transformations='cut at word starts, trailing silence trimmed, 12 ms fades, level matched, light room')
                                      for q in r['fragments']]
    json.dump(out, open(os.path.join(HERE, 'sources.json'), 'w'), indent=1, ensure_ascii=False)


def write_page(results):
    e = html.escape
    secs = []
    for c in CASTINGS + FOUND:
        r = results.get(c['slug'])
        if not r: continue
        g = r['measure']['gate']; st = r['measure']['stats']; lo = r['loudness']; sp = r['spectrum']
        rc = r['measure']['recall']
        if 'kind' in c:
            rec = f"<tr><td>Recipe</td><td>{e(FOUND_TEXT[c['kind']])}</td></tr>"
        else:
            def m(k):
                x = r['recipe'][k]
                s = (f"Kokoro <i>{e(x['voice'])}</i> at speed {x['speed']}" if x['engine'] == 'kokoro' else f"Piper <i>{e(x['model'])}</i>, length scale {x['length_scale']}")
                if x.get('pitch'): s += f", played at ×{x['pitch']} (tape)"
                if x.get('flatten'): s += f", F0 flattened α {x['flatten'][0]}" + (f" toward {x['flatten'][1]:g} Hz" if x['flatten'][1] else '')
                if x.get('fx') == 'tin': s += ', the tin comb'
                if x['engine'] == 'piper': s += f" <span class='note'>({e(x['licence'])})</span>"
                return s
            rec = (f"<tr><td>Vulture (and the star)</td><td>{m('V')}</td></tr><tr><td>Eelman</td><td>{m('E')}</td></tr>"
                   f"<tr><td>Treatment</td><td>{e(TREAT_TEXT[r['recipe']['treatment']])}</td></tr>")
        def sp_(k):
            s = st.get(k) or {}
            return f"{s.get('median')} Hz, IQR {s.get('iqr_st')} st, {s.get('words_per_second')} words/s" if s else '—'
        gate = (f"<b>{'passes' if g.get('ok') else 'fails'}</b> · F0 {g.get('median_hz', ['?', '?'])[0]} &lt; {g.get('median_hz', ['?', '?'])[1]} Hz "
                f"({'ok' if g.get('lower') else 'no'}) · range {g.get('iqr_st', ['?', '?'])[0]} ≤ {g.get('iqr_st', ['?', '?'])[1]} st (margin {g.get('iqr_margin_st')}, {'ok' if g.get('range_no_wider') else 'no'}) · "
                f"rate ×{g.get('rate_ratio')} ≥ 1.3 ({'ok' if g.get('rate_ok') else 'no'})")
        lines = ''.join(f"<tr><td class='who'>{e(l['id'])}</td><td>{e(l['say'])}</td><td>{e(l['heard'])}</td><td>{l['recall']:.2f}</td></tr>"
                        for l in r['measure']['lines'])
        frag = ''
        if r['fragments']:
            frag = '<details><summary>Fragments and sources</summary><table class="m"><tr><th>line</th><th>words</th><th>film</th><th>s</th><th>F0</th></tr>' + ''.join(
                (f"<tr><td class='who'>{e(q['line'])}</td><td>{e(q['words'])}</td><td><a href='{e(q['url'])}'>{e(q['title'] or '')}</a> ({q['year']}) · tier {q['tier']}</td>"
                 f"<td class='t'>{q['t0']:.2f}–{q['t1']:.2f}</td><td class='t'>{q['f0'] or ''}</td></tr>") if 'clip' in q else
                f"<tr><td class='who'>{e(q['line'])}</td><td colspan='4'><i>gap: “{e(q['gap'])}” is never said in the pool</i></td></tr>"
                for q in r['fragments']) + '</table></details>'
        secs.append(f"""<h2 id="{e(c['slug'])}">{e(c['title'])} <span class="mono">{e(c['slug'])}.m4a · {r['duration_s']:.0f} s</span></h2>
<audio controls preload="none" src="tryout/{e(c['slug'])}.m4a"></audio>
<p>{e(c['why'])}</p>
<table class="m">{rec}
<tr><td>Casting gate (series rule)</td><td>{gate}</td></tr>
<tr><td>Vulture · Eelman · star</td><td>{sp_('V')} · {sp_('E')} · {sp_('N')}</td></tr>
<tr><td>Recogniser recall (faster-whisper small.en)</td><td>Vulture {rc.get('V', 0):.2f} · Eelman {rc.get('E', 0):.2f} · star {rc.get('N', 0):.2f}{(' · answers %.2f' % r['measure']['answer_recall']) if 'answer_recall' in r['measure'] else ''}</td></tr>
<tr><td>Spectrum (louder half of the frames)</td><td>energy above 3.5 kHz {sp['above_3500_db']} dB, below 250 Hz {sp['below_250_db']} dB, centroid {sp['centroid_hz']} Hz</td></tr>
<tr><td>Loudness</td><td>{lo['integrated_lufs']} LUFS · true peak {lo['true_peak_dbtp']} dBTP</td></tr></table>
<details><summary>Line by line: what the recogniser heard</summary><table class="m">{lines}</table></details>{frag}""")
    css = open(os.path.join(K, 'tools', 'page.py')).read()
    css = css[css.index('<style>') + 7:css.index('</style>')].replace('{{', '{').replace('}}', '}')
    css += 'audio{width:100%;margin:8px 0}details{margin:6px 0;font-size:15px}summary{cursor:pointer;color:var(--rust)}'
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Voice tryouts · The Mechanical Riverfront Kingdom</title><style>{css}</style></head><body><main>
<div class="mono"><a href="../">The Mechanical Riverfront Kingdom</a> · voices · a tryout</div>
<h1>Voice tryouts</h1>
<p class="lede">The same three exchanges and the star's line, cast ten ways: other synthetic voices (Kokoro blends, Piper, a 78 and a wireless) and found voices cut from archival film, after the Found Odyssey.</p>
<p class="note">Every number below is measured on the delivered .m4a: the casting gate with the series' <span class="mono">casting.py</span> (the Vulture's median F0 below the Eelman's, its F0 range in semitones no wider, the Eelman ≥ 1.3× the Vulture's words per second), and recall by faster-whisper small.en. The found voices are 1930–1963 films: outside the series' current sources rule (films before 1931). See <a href="README.md">the README</a> and <a href="sources.json">sources.json</a>.</p>
<table class="cast"><tr><td>The script</td><td>{'<br>'.join(e(NAME[l['who']] + ': ' + l['say']) for l in SCRIPT)}</td></tr></table>
{''.join(secs)}
<h2>Credits</h2><p class="note">Kokoro v1.0 (Apache-2.0). Piper voices (rhasspy/piper-voices): en_US-arctic rms (CMU ARCTIC licence), en_US-libritts_r readers 176, 7704 and 2404 (CC BY 4.0), en_GB-semaine obadiah (CC BY-NC-SA 4.0, non-commercial), en_GB-northern_english_male (CC BY-SA 4.0). Found voices: Moving Image Archive clips via the Cineosis Lab's Odyssey collection; every fragment's film, year and URL is in sources.json.</p>
</main></body></html>"""
    open(os.path.join(HERE, 'index.html'), 'w').write(doc)


if __name__ == '__main__':
    main()
