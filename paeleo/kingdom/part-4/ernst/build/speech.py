#!/usr/bin/env python3
"""Kingdom IV · Ernst (copied from the Part III pilot, with the casting gate added). The speech gate: faster-whisper (small.en, int8, CPU) transcribes the film's own audio; every
line of timing/kingdom.json is scored against the recogniser's words in its own time window (in-order recall of
content words, digits read as words). Gate: >= 0.90 per speaker. The casting gate (series/casting.py): on the film's own audio, over the recogniser's word spans
of each line, YIN F0 (median, IQR in semitones) and words per second; the Vulture's median F0 below the Eelman's, its IQR no wider,
and the Eelman's words per second at least 1.3 times the Vulture's. Writes speech.json.
Usage: python3 build/speech.py [film.mp4 | audio.wav]"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, 'series'))
import voice as V
import casting as CA


def transcribe(path):
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    m = WhisperModel('small.en', device='cpu', compute_type='int8')
    segs, _ = m.transcribe(a, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for w in (s.words or []): words.append((w.word.strip(), float(w.start), float(w.end)))
    return words, ' '.join(text)


def main(path=None):
    path = path or os.path.join(ROOT, 'film.mp4')
    T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
    lines = [dict(who=ln['who'], say=ln['say'], t0=sh['t0'] + ln['t0'], t1=sh['t0'] + ln['t1']) for sh in T['shots'] for ln in sh['lines']]
    words, text = transcribe(path)
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    mono = np.frombuffer(raw, np.float32).copy()
    spans = []                                 # the recogniser's words for each line: from its first word's start to its last word's end
    for l in lines:
        w = [x for x in words if l['t0'] - .15 <= x[1] < l['t1'] + .05]
        spans.append((w[0][1], max(x[2] for x in w)) if w else None)
    stats = CA.speaker_stats(mono, 16000, lines, spans=spans)
    casting = dict(per_speaker=stats, gate=CA.gate(stats, 'V', 'E', 1.3),
                   how='YIN at threshold 0.1 (series/casting.py) on the film audio at 16 kHz, over the word spans the recogniser aligned to each '
                       'line (as the critic measures); IQR and p10-p90 in semitones; words per second = words said / seconds of speech (the sum '
                       'of the speaker\'s line durations)')
    g = V.gate(lines, words)
    g['gate'] = dict(threshold=0.9, ok=all(v['recall'] >= 0.9 for v in g['per_speaker'].values()))
    g['recogniser'] = 'faster-whisper small.en, int8, CPU, word timestamps; content words = words minus a fixed stop list; digits read as words'
    g['audio'] = os.path.relpath(path, ROOT)
    stem = os.path.join(ROOT, 'build', 'tmp', 'voices.npz')     # the voices alone, as mixed (written by build_sound)
    if os.path.exists(stem):
        z = np.load(stem); vs = CA.speaker_stats(z['x'], int(z['sr']), lines, spans=spans)
        casting['voices_alone'] = dict(per_speaker={k: vs[k] for k in ('V', 'E')}, gate=CA.gate(vs, 'V', 'E', 1.3),
                                       note='for comparison only: the same measure on the voice stem before the beds; the gate is the film\'s')
    g['casting'] = casting
    g['words'] = [[w, round(a, 2), round(b, 2)] for w, a, b in words]
    g['transcript'] = text
    s = T['scene_start_s']
    g['words_heard_inside_held_scene'] = [w for w in words if s <= w[1] < s + 30.0]
    json.dump(g, open(os.path.join(ROOT, 'speech.json'), 'w'), indent=1, ensure_ascii=False)
    print('casting gate', casting['gate'])
    print('speech gate', g['gate'], {k: v['recall'] for k, v in g['per_speaker'].items()}, 'overall', g['overall'])
    for r in g['lines']:
        if r['recovered_in_order'] < r['content_words']: print('  miss', r['who'], r['t0'], '|', r['say'], '|', r['heard'])
    return g


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
