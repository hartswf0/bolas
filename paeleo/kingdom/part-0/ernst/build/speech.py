#!/usr/bin/env python3
"""Kingdom Prologue · Ernst (after Part IV's speech.py). The speech gate: faster-whisper (small.en, int8, CPU)
transcribes the film's own audio; every line of timing/kingdom.json is scored against the recogniser's words in its own
time window (in-order recall of content words, digits read as words). Gate: >= 0.90 for the narrator.

The narrator's measures (series/casting.py) on the film's own audio, inside his line windows: YIN F0 (median, IQR) and
words per second. The casting rule (the Vulture lower and slower than the Eelman: median F0 below, IQR no wider, the
Eelman at least 1.3x the Vulture's words per second) needs both voices, and the Eelman does not speak in the Prologue.
So the Eelman is rendered here as the series casts him (am_puck, speed 1.0, pitch 1.08, tin), saying all 24 of
his Part IV lines (his whole part), alone and dry, and the rule is checked against that reference: a check that the Prologue's narrator is
still the series Vulture, not the series gate on a two-voice film. Writes speech.json.
Usage: python3 build/speech.py [film.mp4 | audio.wav]"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, 'series'))
import voice as V
import casting as CA

# the series Eelman (Part IV CAST['E']) and all 24 of his Part IV lines (part-4/ernst/build/script.json, read once, copied): his whole part
EELMAN = {'name': 'The Eelman', 'voice': 'am_puck', 'speed': 1.0, 'fx': 'tin', 'pan': 0.0, 'pitch': 1.08}
EELMAN_LINES = [
    'Look! Behind the houses. The builder is making the other hole in the sky.',
    'It is the one that broadcasts!',
    'Whatever it is told.',
    'Every year, higher!',
    'Finished! The Superstructure!',
    'Every cover is cast in iron, with its year on it.',
    'It keeps the road clean.',
    'They come to the gate with their diplomas.',
    'They get to hold the hose!',
    'Inside is the Super Dogmatizer. Every idea goes under the press, and comes out with a number.',
    'Only a numbered idea can be sent. Up the Terminus, and out along the lines.',
    'And every lamp on the river lights up at once!',
    'Listen. He speaks to them himself.',
    'Good advice. It has a number.',
    'There is no such thing.',
    'The loose one. He broke the line and went home.',
    'What has he got?',
    'Who sent it?',
    'Then it has no number.',
    'On his porch?',
    'Then it cannot go up the line.',
    'From one car to one car? That is so slow!',
    'Eleven.',
    'Where is it going?',
]


def transcribe(path):
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
    segs, _ = m.transcribe(a, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for w in (s.words or []): words.append((w.word.strip(), float(w.start), float(w.end)))
    return words, text and ' '.join(text) or ''


def eelman_reference():
    sr = V.SR; parts, lines, t = [], [], 0.0
    for s in EELMAN_LINES:
        a = V.render_line(s, EELMAN); parts += [a, np.zeros(int(.4 * sr), np.float32)]
        lines.append(dict(who='E', say=s, t0=t, t1=t + len(a) / sr)); t += len(a) / sr + .4
    return np.concatenate(parts), sr, lines


def main(path=None):
    path = path or os.path.join(ROOT, 'film.mp4')
    T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
    lines = [dict(who=ln['who'], say=ln['say'], t0=sh['t0'] + ln['t0'], t1=sh['t0'] + ln['t1']) for sh in T['shots'] for ln in sh['lines']]
    words, text = transcribe(path)
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    mono = np.frombuffer(raw, np.float32).copy()
    film = CA.speaker_stats(mono, 16000, lines)
    ea, esr, el = eelman_reference()
    ref = CA.speaker_stats(ea, esr, el)
    stats = dict(V=film['V'], E=ref['E'])
    casting = dict(narrator=film['V'], eelman_reference=ref['E'], gate=CA.gate(stats, 'V', 'E', 1.3),
                   cast=T['cast']['V'],
                   how=('YIN (series/casting.py) at 16 kHz. The narrator: on the film audio inside each of his line windows (t0..t1); '
                        'words per second = words said / seconds of speech. The Eelman: not in this film; rendered alone, dry of any bed, '
                        'as the series casts him (am_puck 1.0, pitch 1.08, tin), saying all 24 of his Part IV lines (his whole part), measured the same way.'),
                   note=('The casting rule is a two-voice rule and the Prologue has one voice. Checked here against the rendered Eelman '
                         'reference, so it shows the narrator is still the series Vulture (lower, no wider, slower); it is not the '
                         'gate on a film where both speak.'))
    stem = os.path.join(ROOT, 'build', 'tmp', 'voices.npz')
    if os.path.exists(stem):
        z = np.load(stem); vs = CA.speaker_stats(z['x'], int(z['sr']), lines)
        casting['narrator_voice_alone'] = dict(stats=vs['V'], gate=CA.gate(dict(V=vs['V'], E=ref['E']), 'V', 'E', 1.3),
                                               note='for comparison: the narrator stem before the beds')
    p4 = os.path.join(ROOT, '..', '..', 'part-4', 'ernst', 'speech.json')
    if os.path.exists(p4):
        try:
            c4 = json.load(open(p4))['casting']['per_speaker']
            casting['part_iv_film_for_comparison'] = dict(V=c4.get('V'), E=c4.get('E'),
                                                          note='read from part-4/ernst/speech.json as it stood when this was built (Part IV was re-rendering)')
        except Exception: pass
    g = V.gate(lines, words)
    g['gate'] = dict(threshold=0.9, ok=all(v['recall'] >= 0.9 for v in g['per_speaker'].values()))
    g['narrator'] = dict(recall=g['per_speaker']['V']['recall'], f0_median_hz=film['V']['median'], f0_iqr_hz=film['V']['iqr'],
                         words_per_second=film['V']['words_per_second'], lines=film['V']['lines'], voice='am_liam', speed=0.8)
    g['recogniser'] = 'faster-whisper small.en, int8, CPU, word timestamps; content words = words minus a fixed stop list; digits read as words'
    g['audio'] = os.path.relpath(path, ROOT)
    g['casting'] = casting
    g['transcript'] = text
    s = T['scene_start_s']
    g['words_heard_inside_held_scene'] = [w for w in words if s <= w[1] < s + 30.0]
    json.dump(g, open(os.path.join(ROOT, 'speech.json'), 'w'), indent=1, ensure_ascii=False,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('narrator', g['narrator'])
    print('casting (against the Eelman reference)', casting['gate'])
    print('speech gate', g['gate'], 'overall', g['overall'])
    for r in g['lines']:
        if r['recovered_in_order'] < r['content_words']: print('  miss', r['who'], r['t0'], '|', r['say'], '|', r['heard'])
    return g


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
