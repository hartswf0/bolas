#!/usr/bin/env python3
"""Kingdom II · Ernst (after Part IV's check.py, copied and changed). The series rules carried over from the pilot (kingdom/SERIES.md, part-4/BRIEF.md), measured on
the final film.mp4 and the timing, where they can be measured. Writes checks.json. Run by render.py after the film is
made, while build/tmp still holds boxes.json (the double act's boxes in every frame, recorded as each was drawn).
  python3 build/check.py

  listeners    in the two-shots, during each line, the other of the pair moves: >= 1 % of the pixels in its box change
               (> 6 grey levels) from frame to frame, averaged over the line; and (round 2) the same by the critic's measure
               (240x135, > 12 grey levels) wherever the listener is in the frame, close-ups included
  reactions    every key line is followed within 1.5 s by a cut to the listener's close-up
  eelman       every Eelman line that names a thing of the Kingdom is said with the Eelman in the frame with it
  patina       the Vulture prints grey-green (G above R) in the meeting, Boundary and Kingdom Come, measured on the film over its own pixels
  level        integrated loudness and true peak of the film (from invariants.json)
Judged, not measured here (method.md): no engraver's signature printed; whatever is named is wholly in frame."""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
FPS = 24; FILM = os.path.join(ROOT, 'film.mp4'); TMP = os.path.join(HERE, 'tmp')
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
TWO = {'two', 'wall', 'poles', 'kc'}
MACHINE_WORDS = ['plate', 'pole', 'string', 'wall', 'faces', 'iron', 'vultures', 'chair', 'sky']


def decode(w, h, ss, n, rgb=False):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', FILM, '-frames:v', str(n), '-vf', f'scale={w}:{h}:flags=area',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24' if rgb else 'gray', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape((-1, h, w, 3) if rgb else (-1, h, w)).astype(np.float32)


def cuts(shot):
    out = [(0.0, shot.get('cam0') or 'wide')]
    for ln in shot.get('lines', []):
        if ln.get('cam'): out.append((ln['t0'] - .2, ln['cam']))
    for c in shot.get('cues', []):
        if c['k'] == 'cut': out.append((c['at'], c['cam']))
    return sorted(out, key=lambda x: x[0])


def cam_at(shot, t):
    cur = 'wide'
    for a, c in cuts(shot):
        if a > t: break
        cur = c
    return cur


def main():
    boxes = {int(k): v for k, v in json.load(open(os.path.join(TMP, 'boxes.json'))).items()}
    out = {}
    # listeners react
    L = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if ln['who'] not in ('V', 'E'): continue
            other = 'E' if ln['who'] == 'V' else 'V'
            fa, fb = s['f0'] + int(ln['t0'] * FPS), s['f0'] + int(ln['t1'] * FPS)
            fs = [f for f in range(fa, fb) if f in boxes and other in boxes[f] and cam_at(s, (f - s['f0']) / FPS) in TWO]
            if len(fs) < 6: continue
            g = decode(960, 540, fs[0] / FPS, fs[-1] - fs[0] + 1)
            fr = []
            for j in range(1, len(g)):
                f = fs[0] + j
                if f not in boxes or other not in boxes[f]: continue
                x0, y0, x1, y1 = [int(v) for v in boxes[f][other]]
                x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(960, x1), min(522, y1)
                if x1 - x0 < 4 or y1 - y0 < 4: continue
                d = np.abs(g[j, y0:y1, x0:x1] - g[j - 1, y0:y1, x0:x1]); fr.append(float((d > 6).mean()))
            if fr: L.append(dict(shot=s['shot'], speaker=ln['who'], listener=other, say=ln['say'][:50], cam=cam_at(s, ln['t0'] + .1),
                                 moving=round(float(np.mean(fr)), 4), ok=float(np.mean(fr)) >= .01))
    out['listeners'] = dict(ok=all(x['ok'] for x in L), n=len(L), lines=L)
    # round 2: the same, by the critic's own measure (frames area-scaled to 240x135, a pixel moves when it changes by
    # more than 12 grey levels, the caption rows dropped, the listener's box scaled by 1/4), in every shot where the
    # listener is in the frame while the other speaks: the two-shots and the reaction close-ups
    LC = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if ln['who'] not in ('V', 'E'): continue
            other = 'E' if ln['who'] == 'V' else 'V'
            fa, fb = s['f0'] + int(ln['t0'] * FPS), s['f0'] + int(ln['t1'] * FPS)
            fs = [f for f in range(fa, fb) if f in boxes and other in boxes[f]]
            if len(fs) < 12: continue
            g = decode(240, 135, fs[0] / FPS, fs[-1] - fs[0] + 1)
            fr = []
            for j in range(1, len(g)):
                f = fs[0] + j
                if f not in boxes or other not in boxes[f] or other not in boxes.get(f - 1, {}): continue
                x0, y0, x1, y1 = [int(v) for v in boxes[f][other]]
                x0, y0, x1, y1 = max(0, x0 // 4), max(0, y0 // 4), min(240, -(-x1 // 4)), min(130, -(-y1 // 4))
                if x1 - x0 < 2 or y1 - y0 < 2: continue
                fr.append(float((np.abs(g[j, y0:y1, x0:x1] - g[j - 1, y0:y1, x0:x1]) > 12).mean()))
            if len(fr) >= 12:
                cams = sorted(set(cam_at(s, (f - s['f0']) / FPS) for f in fs))
                LC.append(dict(shot=s['shot'], t0=round(s['t0'] + ln['t0'], 2), t1=round(s['t0'] + ln['t1'], 2), speaker=ln['who'], listener=other,
                               say=ln['say'][:50], cams=cams, frames=len(fr), moving=round(float(np.mean(fr)), 4), ok=float(np.mean(fr)) >= .01))
    out['listeners_critic_measure'] = dict(ok=all(x['ok'] for x in LC), n=len(LC), lines=LC,
                                           how='240x135 area, |diff| > 12 grey levels, rows >= 130 dropped, mean over the frames the listener is in')
    # reaction close-ups after key lines
    R = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if not ln.get('key'): continue
            want = 'E' if ln['who'] in ('V', 'N') else 'V'
            nxt = [(a, c) for a, c in cuts(s) if a >= ln['t1'] - .25]
            hit = next(((a, c) for a, c in nxt if c == want), None)
            R.append(dict(shot=s['shot'], say=ln['say'], speaker=ln['who'], close_up=want, cut_at=None if hit is None else round(hit[0] - ln['t1'], 2),
                          ok=hit is not None and hit[0] - ln['t1'] <= 1.5))
    out['reactions'] = dict(ok=all(r['ok'] for r in R), key_lines=R)
    # the Eelman in frame with the machines he names
    M = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if ln['who'] != 'E': continue
            named = [w for w in MACHINE_WORDS if w in ln['say']]
            if not named: continue
            fa, fb = s['f0'] + int(ln['t0'] * FPS), s['f0'] + int(ln['t1'] * FPS)
            have = np.mean([f in boxes and 'E' in boxes[f] for f in range(fa, fb)])
            cams = sorted(set(cam_at(s, (f - s['f0']) / FPS) for f in range(fa, fb)))
            M.append(dict(shot=s['shot'], say=ln['say'], names=named, cams=cams, eelman_in_frame=round(float(have), 3), ok=have >= .95))
    out['eelman_with_machines'] = dict(ok=all(m['ok'] for m in M), lines=M)
    # the Vulture's patina: grey-green on the film, over the pixels the Vulture itself occupies. The mask comes from
    # redrawing the sampled frame (the build is deterministic: render.picture) and keeping where the Vulture was pasted
    # (alpha > .5); the colour is read from the delivered film at those pixels.
    import render as R
    SH = R.state()['SH']; P = {}
    for name in ('meeting', 'boundary', 'kingdom'):
        s = next(x for x in T['shots'] if x['shot'] == name); vals = []; box_vals = []
        for f in range(s['f0'] + 12, s['f0'] + s['nf'] - 12, 24):
            if f not in boxes or 'V' not in boxes[f]: continue
            SH.LAST.clear(); fr = SH.SHOTS[name](s, (f - s['f0']) / FPS)
            m = fr.verd > .5
            m[522:] = False                              # the caption band
            if m.sum() < 50: continue
            im = decode(960, 540, f / FPS, 1, rgb=True)[0]
            vals.append(float((im[..., 1] - im[..., 0])[m].mean()))
            x0, y0, x1, y1 = [int(v) for v in boxes[f]['V']]
            bx = im[max(0, y0):min(522, y1), max(0, x0):min(960, x1)]; d = bx.mean(2) < 170
            if d.sum() >= 50: box_vals.append(float((bx[..., 1] - bx[..., 0])[d].mean()))
        P[name] = dict(green_minus_red=[round(p, 1) for p in vals], median=round(float(np.median(vals)), 1) if vals else None,
                       box_dark_median=round(float(np.median(box_vals)), 1) if box_vals else None)
    out['patina'] = dict(ok=all(v['median'] is not None and v['median'] > 4 for v in P.values()), passages=P,
                         note='mean G - R (8-bit, film) over the pixels the Vulture occupies (mask from a deterministic redraw); box_dark_median: the same over all dark pixels of its bounding box (pole, ground and sky included), for reference. The ordinary ink prints G - R = -5')
    inv = json.load(open(os.path.join(ROOT, 'invariants.json')))
    out['level'] = inv.get('loudness'); out['size_bytes'] = inv['size_bytes']; out['size_ok'] = inv['size_bytes'] < 45 * 1024 * 1024
    out['all_ok'] = bool(all(out[k]['ok'] for k in ('listeners', 'listeners_critic_measure', 'reactions', 'eelman_with_machines', 'patina')) and \
        out['level']['lufs_ok'] and out['level']['true_peak_ok'] and out['size_ok'])
    json.dump(out, open(os.path.join(ROOT, 'checks.json'), 'w'), indent=1,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))      # numpy scalars
    print('checks:', {k: (v['ok'] if isinstance(v, dict) and 'ok' in v else v) for k, v in out.items() if k != 'level'}, out['level'])
    for k in ('listeners', 'listeners_critic_measure', 'reactions', 'eelman_with_machines'):
        for x in out[k].get('lines', out[k].get('key_lines', [])):
            if not x['ok']: print('  fail', k, x)


if __name__ == '__main__':
    main()
