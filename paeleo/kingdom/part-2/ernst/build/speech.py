#!/usr/bin/env python3
"""Kingdom II · Ernst (after the pilot's). The speech gate: faster-whisper (small.en, int8, CPU) transcribes the film's own audio; every
line of timing/kingdom.json is scored against the recogniser's words in its own time window (in-order recall of
content words, digits read as words). Gate: >= 0.90 per speaker. Then the casting gate (series/casting.py) on the same
audio: F0 (YIN) inside each speaker's own line windows, and words per second. Writes speech.json.
Usage: python3 build/speech.py [film.mp4 | audio.wav]"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, 'series'))
import voice as V
import casting as CS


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
    g = V.gate(lines, words)
    g['gate'] = dict(threshold=0.9, ok=all(v['recall'] >= 0.9 for v in g['per_speaker'].values()))
    g['recogniser'] = 'faster-whisper small.en, int8, CPU, word timestamps; content words = words minus a fixed stop list; digits read as words'
    g['audio'] = os.path.relpath(path, ROOT)
    g['transcript'] = text
    s = T['scene_start_s']
    g['words_heard_inside_held_scene'] = [w for w in words if s <= w[1] < s + 30.0]
    g['words'] = [[w, round(a_, 2), round(b_, 2)] for w, a_, b_ in words]          # every word heard, with its film times (repairs.py reads them)
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    st = CS.speaker_stats(a, 44100, lines)
    g['casting'] = dict(per_speaker=st, gate=CS.gate(st),
                        rule='the Vulture lower (median F0), no wider (F0 IQR) and slower (the Eelman >= 1.3x its words per second) than the Eelman',
                        how="YIN (series/casting.py) on the film's audio at 16 kHz inside each line window (t0..t1); words per second = words said / seconds of speech")
    print('casting', g['casting']['gate'], {k: (v['median'], v['iqr'], v['words_per_second']) for k, v in st.items()})
    json.dump(g, open(os.path.join(ROOT, 'speech.json'), 'w'), indent=1, ensure_ascii=False)
    print('speech gate', g['gate'], {k: v['recall'] for k, v in g['per_speaker'].items()}, 'overall', g['overall'])
    for r in g['lines']:
        if r['recovered_in_order'] < r['content_words']: print('  miss', r['who'], r['t0'], '|', r['say'], '|', r['heard'])
    return g


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
