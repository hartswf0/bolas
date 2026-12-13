#!/usr/bin/env python3
"""Kingdom I · Ernst (from the Part III pilot). The speech gate: faster-whisper (small.en, int8, CPU) transcribes the film's own audio; every
line of timing/kingdom.json is scored against the recogniser's words in its own time window (in-order recall of
content words, digits read as words). Gate: >= 0.90 per speaker. Also each speaker's F0 (YIN, series/casting.py) and
words per second, on the film's own audio inside the line windows and on the voices alone; the casting rule is checked
against the series' Eelman (am_puck, as Parts II-V cast it), who does not appear in Part I. Writes speech.json.
Usage: python3 build/speech.py [film.mp4 | audio.wav]"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, 'series'))
import voice as V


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


def casting(path, lines, T):
    import casting as CA
    sr = 44100
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    film = CA.measure_lines(a, sr, lines)
    alone = {}
    for who, c in T['cast'].items():
        L = [l for l in lines if l['who'] == who]
        xs = [V.render_line(l['say'], c) for l in L]; x = np.concatenate(xs)
        alone[who] = dict(CA.f0_stats(x, sr), words_per_s=CA.rate(' '.join(l['say'] for l in L), len(x) / sr), voice=c['voice'], speed=c['speed'], fx=c['fx'])
        if c['fx'] == 'line':                  # the telephone band (320-3300 Hz) takes the fundamental away: measure the voice before it
            xd = np.concatenate([V.render_line(l['say'], dict(c, fx='dry')) for l in L])
            alone[who]['before_line_fx'] = CA.f0_stats(xd, sr)
    N = [l['say'] for l in lines if l['who'] == 'N']
    ee = np.concatenate([V.render_line(t, dict(voice='am_puck', speed=1.06, fx='tin')) for t in N])
    eel = dict(CA.f0_stats(ee, sr), words_per_s=CA.rate(' '.join(N), len(ee) / sr), voice='am_puck', speed=1.06, fx='tin',
               note="the series' Eelman (Part III pilot casting) saying every one of the star's lines, one line at a time, as the star does; he does not appear in Part I")
    v = alone['N']
    chk = dict(lower=v['median'] < eel['median'], range_no_wider=v['iqr'] <= eel['iqr'], rate_ratio=round(eel['words_per_s'] / v['words_per_s'], 2))
    chk['rate_ok'] = chk['rate_ratio'] >= 1.3; chk['ok'] = chk['lower'] and chk['range_no_wider'] and chk['rate_ok']
    return dict(film=film, voices_alone=alone, eelman_reference=eel, rule='the Vulture lower (median F0), no wider (F0 IQR) and slower '
                '(the Eelman >= 1.3x its words per second) than the Eelman', rule_check=chk,
                how="YIN (series/casting.py: 60-400 Hz, 40 ms frames, 10 ms hop, threshold .15) on the film's audio inside each line window, "
                    'and on the Kokoro voices alone; words per second = words said / seconds of speech')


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
    g['casting'] = casting(path, lines, T)
    json.dump(g, open(os.path.join(ROOT, 'speech.json'), 'w'), indent=1, ensure_ascii=False)
    print('casting', json.dumps(g['casting']['film'])[:400], g['casting']['rule_check'])
    print('speech gate', g['gate'], {k: v['recall'] for k, v in g['per_speaker'].items()}, 'overall', g['overall'])
    for r in g['lines']:
        if r['recovered_in_order'] < r['content_words']: print('  miss', r['who'], r['t0'], '|', r['say'], '|', r['heard'])
    return g


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
