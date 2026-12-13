#!/usr/bin/env python3
"""Kingdom V · Ernst. The carried rules (part-4/BRIEF.md, "Carried over"), measured on the final film.mp4 where they can
be measured, and stated from the build where they hold by construction. Writes checks.json. Run by render.py after the
film is made, while build/tmp still holds boxes.json (the double act's boxes in every frame, recorded as drawn).
  python3 build/check.py"""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
FPS = 24
FILM = os.path.join(ROOT, 'film.mp4'); TMP = os.path.join(HERE, 'tmp')
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


def decode(w, h):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', FILM, '-vf', f'scale={w}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def r3(x): return None if x is None else round(float(x), 3)


def main():
    import act as A
    rep = {}
    G = decode(240, 135).astype(np.int16)
    mov = np.abs(np.diff(G, axis=0)) > 12                      # mov[k]: frame k -> k+1, the pilot critic's measure
    boxes = json.load(open(os.path.join(TMP, 'boxes.json')))
    # 2a · listeners react: in two-shots the listener moves (>= 1 % moving pixels in its box) during the other's lines
    rows = []
    for s in T['shots']:
        for l in s['lines']:
            if l['who'] not in ('V', 'E'): continue
            other = 'E' if l['who'] == 'V' else 'V'
            f0, f1 = int(round((s['t0'] + l['t0']) * FPS)), int(round((s['t0'] + l['t1']) * FPS))
            vals = []
            for f in range(f0, min(f1, len(mov))):
                b = boxes.get(str(f), {})
                if not (b.get('V') and b.get('E')): continue
                x0, y0, x1, y1 = [max(0, v // 4) for v in b[other]]; x1, y1 = min(240, x1), min(135, y1)
                if x1 - x0 < 2 or y1 - y0 < 2: continue
                vals.append(float(mov[f, y0:y1, x0:x1].mean()))
            if len(vals) >= 6:
                rows.append(dict(t=round(s['t0'] + l['t0'], 2), speaker=l['who'], listener=other, say=l['say'], two_shot_frames=len(vals),
                                 listener_moving=r3(np.mean(vals))))
    rep['listeners_react'] = dict(test='in two-shots, moving-pixel fraction (240x135 grey, |diff| > 12) in the listener\'s box >= 1 % during each line',
                                  lines=rows, min=r3(min(r['listener_moving'] for r in rows)) if rows else None,
                                  ok=bool(rows) and min(r['listener_moving'] for r in rows) >= .01)
    # 2b · a key line gets the listener's reaction close within 1.5 s
    keys = []
    for s in T['shots']:
        cuts = A.cuts(s)
        for l in s['lines']:
            if not l.get('key'): continue
            other = 'E' if l['who'] == 'V' else 'V'
            nxt = next((t for t, c in cuts if c == other and t >= l['t1'] - .3), None)
            keys.append(dict(say=l['say'], speaker=l['who'], line_ends=round(s['t0'] + l['t1'], 2),
                             reaction_close_at=None if nxt is None else round(s['t0'] + nxt, 2), after_s=None if nxt is None else round(nxt - l['t1'], 2)))
    rep['reaction_close'] = dict(test='the listener\'s close setup cuts in within 1.5 s after each key line ends', key_lines=keys,
                                 ok=all(k['after_s'] is not None and k['after_s'] <= 1.5 for k in keys))
    # 3 · the Eelman shares the frame with the machines he talks about
    WITH = {'Ebus': 'the eelMobile', 'bus': 'the eelMobile', 'Erow': 'the stoves', 'face2': 'two stoves', 'Epump': 'the pump, line and stoves',
            'Eroad': 'car 7 and the stoves on the hill', 'Efeed': 'the seventh stove', 'Eprev': 'the Blowout Preventer', 'Edark': 'the dark stoves',
            'proj': 'the Bateman 5000', 'furn': 'the furnaces'}
    el = []
    for s in T['shots']:
        cam = s.get('cam0')
        for l in s['lines']:
            cam = l.get('cam') or cam
            if l['who'] == 'E': el.append(dict(shot=s['shot'], say=l['say'], cam=cam, shares_frame_with=WITH.get(cam)))
    machine_words = ('eelMobile', 'Blue and white', 'every number', 'face in its door', 'line', 'ground', 'Car seven', 'preventer', 'Preventer',
                     'new', 'Bateman', 'Marching', 'fire on the line', 'Count off', 'stop')
    named = [e for e in el if any(w in e['say'] for w in machine_words)]
    rep['eelman_shares_frame'] = dict(test='each Eelman line about a machine is spoken in a setup with that machine in frame', lines=named,
                                      ok=all(e['shares_frame_with'] for e in named))
    # 5 · loudness and true peak; 9 · size; frames
    inv = json.load(open(os.path.join(ROOT, 'invariants.json')))
    rep['loudness_true_peak'] = inv['loudness']
    rep['size'] = dict(bytes=inv['size_bytes'], mb=round(inv['size_bytes'] / 2 ** 20, 2), ok=inv['size_ok'])
    rep['frames'] = dict(expected=inv['frames_expected'], counted=inv['frames_counted'], ok=inv['frame_count_ok'])
    sp = json.load(open(os.path.join(ROOT, 'speech.json')))
    rep['speech_gate'] = dict(per_speaker=sp['per_speaker'], ok=sp['gate']['ok'])
    rep['casting'] = sp['casting']
    rep['by_construction'] = {
        '4_records_keep_their_surface': "Georgia Railroad on the eelMobile's radio through a wide band (180-5200 Hz), John Henry high-passed only at 90 Hz: "
                                        'the surface noise and strums stay (build_sound.py)',
        '6_named_wholly_in_frame': 'the eelMobile (bus, Ebus), the stoves (row, Erow, face2), the line and pump (Epump, pump), car 7 (road, Eroad), the seventh stove '
                                   '(feed, Efeed, face7), the Blowout Preventer (Eprev: whole, with its crown), the Bateman 5000 (proj: gantry, projector, screen), '
                                   '55 Furnaces (furn: all 43 new furnaces inside the frame) are drawn inside the page when named',
        '7_no_engraver_signature': "stoves cut above the names under their feet (kit5.STOVES sig); Doré's plain used only above its signatures (top 105 rows); "
                                   "Doré's furnace cropped inside its frame, 120 px above the foot; Ganot's figures cut along their contours (their reference "
                                   'letters remain in the beam engine: a seam, documented in method.md)',
        '8_ashtons_look': 'the Vulture printed in a grey-green wash in every passage (act.MASK verd); faces look out of iron in every stove door; the stoves '
                          'printed with a rust wash, crowded twelve to a row and 55 at the end',
        'archive_without_kingdom_heading': "the archive film is printed with its own title/place and year only; the year tag '2012' is printed on the "
                                           "Bateman's hill, never on the archive plate (shots.screen_page)",
    }
    rep['all_measured_ok'] = all(rep[k]['ok'] for k in ('listeners_react', 'reaction_close', 'eelman_shares_frame', 'loudness_true_peak', 'size', 'frames', 'speech_gate')) \
        and rep['casting']['gate']['ok']
    json.dump(rep, open(os.path.join(ROOT, 'checks.json'), 'w'), indent=1, ensure_ascii=False)
    print('checks:', {k: v.get('ok') for k, v in rep.items() if isinstance(v, dict) and 'ok' in v}, 'casting', rep['casting']['gate']['ok'])


if __name__ == '__main__':
    main()
