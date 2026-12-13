#!/usr/bin/env python3
"""Kingdom V · Ernst. The speech gate and the casting gate, on the final film's own audio.

Speech: faster-whisper (small.en, int8, CPU) transcribes film.mp4; every line of timing/kingdom.json is scored against
the recogniser's words in its own time window (in-order recall of content words, digits read as words). The stove
chorus speaks only numbers, and 'one' is on the stop list, so a chorus line is scored on ALL its words. The chorus
(Stove One..Twelve, Furnace Fifty-Five) is gated as one speaker, and each stove is listed too. Gate: >= 0.90 per
speaker (V, E, the radio, the chorus).
Casting (Part IV's carried rule 1): every Vulture and Eelman line is cut from the final film's audio at its timed place;
YIN F0 (series/pitch.py) gives the median and interquartile range; words per second = words / speaking time. The
Vulture must be lower (median), no wider (IQR) and the Eelman >= 1.3x as quick.
Writes speech.json.   Usage: python3 build/speech.py [film.mp4]"""
import os, sys, json, subprocess, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, 'series'))
import voice as V
import pitch as PT
SR = 44100


def transcribe(path):
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy()
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4)
    segs, _ = m.transcribe(a, language='en', word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for w in (s.words or []): words.append((w.word.strip(), float(w.start), float(w.end)))
    return words, ' '.join(text)


def norm(s):
    """the recogniser's spellings of the film's own names"""
    s = re.sub(r'eel[\s-]*mobile', 'eelmobile', s, flags=re.I)
    s = re.sub(r'blow[\s-]*out', 'blowout', s, flags=re.I)
    return s


def main(path=None):
    path = path or os.path.join(ROOT, 'film.mp4')
    T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json'))); cast = T['cast']
    lines = [dict(who=ln['who'], say=ln['say'], t0=sh['t0'] + ln['t0'], t1=sh['t0'] + ln['t1']) for sh in T['shots'] for ln in sh['lines']]
    words, text = transcribe(path)
    words = [(norm(w), s, e) for w, s, e in words]
    rows = []; per = {}
    for ln in lines:
        heard = ' '.join(w for w, s, e in words if s >= ln['t0'] - .6 and e <= ln['t1'] + .6)
        ch = cast[ln['who']].get('chorus', False)
        if ch:
            a, b = V.words(norm(ln['say'])), V.words(heard); got, n = V.lcs(a, b), len(a)
        else:
            got, n = V.recall(norm(ln['say']), heard)
        rows.append(dict(who=ln['who'], t0=round(ln['t0'], 2), say=ln['say'], heard=heard.strip(), scored_words=n, recovered_in_order=got))
        for key in ([ln['who'], 'chorus'] if ch else [ln['who']]):
            a_ = per.setdefault(key, [0, 0]); a_[0] += got; a_[1] += n
    ps = {k: dict(recovered=v[0], words=v[1], recall=round(v[0] / max(1, v[1]), 3)) for k, v in per.items()}
    gated = ['V', 'E', 'R', 'chorus']
    g = dict(per_speaker={k: ps[k] for k in gated if k in ps}, chorus_by_stove={k: v for k, v in ps.items() if cast.get(k, {}).get('chorus')},
             gate=dict(threshold=0.9, speakers=gated, ok=all(ps[k]['recall'] >= 0.9 for k in gated if k in ps)), lines=rows)
    g['recogniser'] = ('faster-whisper small.en, int8, CPU, word timestamps; content words = words minus a fixed stop list (chorus lines: '
                       'all words, since they are numbers); digits read as words; eel mobile -> eelmobile, blow out -> blowout')
    # casting, on the final film's audio
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    st = {}
    for who in ('V', 'E'):
        L = [l for l in lines if l['who'] == who]
        ch = [a[int(l['t0'] * SR):int(l['t1'] * SR)] for l in L]
        st[who] = PT.voice_stats(ch, SR, sum(len(V.words(l['say'])) for l in L), sum(l['t1'] - l['t0'] for l in L))
        st[who]['voice'] = f"{cast[who]['voice']} speed {cast[who]['speed']} shift {cast[who].get('shift', 0)} st, fx {cast[who].get('fx')}"
    g['casting'] = dict(stats=st, gate=PT.casting(st), how='YIN (fmin 60, fmax 400, 2048/512, threshold .15) on each line cut from film.mp4; '
                        'words per second over the lines\' own spoken time')
    g['audio'] = os.path.relpath(path, ROOT); g['transcript'] = text
    s = T['scene_start_s']
    g['words_heard_inside_held_scene'] = [w for w in words if s <= w[1] < s + 30.0]
    json.dump(g, open(os.path.join(ROOT, 'speech.json'), 'w'), indent=1, ensure_ascii=False)
    print('speech gate', g['gate'], {k: v['recall'] for k, v in g['per_speaker'].items()})
    print('casting', g['casting']['gate'], st)
    for r in rows:
        if r['recovered_in_order'] < r['scored_words']: print('  miss', r['who'], r['t0'], '|', r['say'], '|', r['heard'])
    return g


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
