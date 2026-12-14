#!/usr/bin/env python3
"""Kingdom IV · Ernst. The series rules carried over from the pilot (kingdom/SERIES.md, part-4/BRIEF.md), measured on
the final film.mp4 and the timing, where they can be measured. Writes checks.json. Run by render.py after the film is
made, while build/tmp still holds boxes.json (the double act's boxes in every frame, recorded as each was drawn).
  python3 build/check.py

  (round 2: motion is measured as the critic measures it: the film decoded at 240x135 (area), grey, a pixel "moves"
   when it changes by more than 12 levels from the previous frame, the caption strip excluded)
  listeners    in each two-shot, the listener's box moves >= 1 % during at least one of the other's lines (mean over the line)
  reactions    every key line is followed within 1.5 s by a cut to the listener's close-up; and after "We shall see" and
               "On my porch" the listener's close-up, not speaking, lasts >= 0.75 s inside 1.5 s after the line's start
               and inside 1.5 s after its end, with a pose change (>= 5 % of its box changed against its first frame)
  alive        no 6 s window from 7 s to the interlude averages under 0.3 % moving pixels
  eelman       every Eelman line that names a machine is said with the Eelman in the frame with that machine
  patina       the Vulture prints grey-green (G above R) in the building passage, measured on the film over the Vulture's
               own pixels (its alpha, re-drawn from the build), not its box (round 2: the box held the warm sky)
  red          the alarm's red (R - G > 90: not the rust) appears only in the held scene while the alarm is lit
  level        integrated loudness and true peak of the film (from invariants.json)
Judged, not measured here (method.md): signatures cropped away; whatever is named is wholly in frame."""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [HERE, os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
FPS = 24; FILM = os.path.join(ROOT, 'film.mp4'); TMP = os.path.join(HERE, 'tmp')
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
TWO = {'yard', 'road', 'river', 'porch', 'two'}
MACHINE_WORDS = {'Superstructure': 'yard', 'Dogmatizer': 'press', 'press': 'press', 'Terminus': 'terminus', 'lamp': 'river',
                 'builder': 'yard', 'hose': 'gate', 'gate': 'gate'}


def decode(w, h, ss, n, rgb=False, u8=False):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', FILM, '-frames:v', str(n), '-vf', f'scale={w}:{h}:flags=area',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24' if rgb else 'gray', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape((-1, h, w, 3) if rgb else (-1, h, w))
    return a if u8 else a.astype(np.float32)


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


CAP_Y = 130          # the caption strip at 240x135 (rows >= 522 at 960)


def motion(G, fa, fb, box=None):
    """mean fraction of moving pixels (> 12 levels frame to frame, 240x135) over frames fa+1..fb-1, inside box (960 coords)"""
    fr = []
    for f in range(max(1, fa), min(len(G), fb)):
        if box is None: y0, y1, x0, x1 = 0, CAP_Y, 0, 240
        else:
            bx = box(f) if callable(box) else box
            if bx is None: continue
            x0, y0, x1, y1 = bx; x0, y0 = max(0, int(x0 // 4)), max(0, int(y0 // 4)); x1, y1 = min(240, int(-(-x1 // 4))), min(CAP_Y, int(-(-y1 // 4)))
            if x1 - x0 < 2 or y1 - y0 < 2: continue
        d = np.abs(G[f, y0:y1, x0:x1].astype(np.int16) - G[f - 1, y0:y1, x0:x1]); fr.append(float((d > 12).mean()))
    return float(np.mean(fr)) if fr else None


def segments(s, cams):
    """[(fa, fb)] film frames of shot s where the camera is one of cams, run by run"""
    out = []; run = None
    for f in range(s['f0'], s['f0'] + s['nf']):
        on = cam_at(s, (f - s['f0']) / FPS) in cams
        if on and run is None: run = f
        if not on and run is not None: out.append((run, f)); run = None
    if run is not None: out.append((run, s['f0'] + s['nf']))
    return out


def main():
    boxes = {int(k): v for k, v in json.load(open(os.path.join(TMP, 'boxes.json'))).items()}
    out = {}
    G = decode(240, 135, 0.0, T['frames'], u8=True)
    out['film_frames_decoded'] = int(len(G))
    # listeners react: in each two-shot, the listener's box during the other's lines
    L = []
    for s in T['shots']:
        for fa, fb in segments(s, TWO):
            per = {}
            for ln in s.get('lines', []):
                if ln['who'] not in ('V', 'E'): continue
                other = 'E' if ln['who'] == 'V' else 'V'
                la, lb = max(fa, s['f0'] + int(ln['t0'] * FPS)), min(fb, s['f0'] + int(ln['t1'] * FPS))
                if lb - la < 6: continue
                m = motion(G, la, lb, lambda f: boxes.get(f, {}).get(other))
                if m is None: continue
                per.setdefault(other, []).append(dict(say=ln['say'][:50], t0=round(la / FPS, 2), moving=round(m, 4)))
            for who, ls in per.items():
                best = max(x['moving'] for x in ls)
                L.append(dict(shot=s['shot'], cam=cam_at(s, (fa - s['f0']) / FPS), film_s=[round(fa / FPS, 2), round(fb / FPS, 2)], listener=who,
                              best=best, ok=best >= .01, lines=ls))
    out['listeners'] = dict(ok=all(x['ok'] for x in L), n=len(L), two_shots=L,
                            how='240x135 area, grey, > 12 levels, caption excluded; per two-shot run, the best of the other\'s lines')
    # reaction close-ups after key lines
    R = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if not ln.get('key'): continue
            want = 'E' if ln['who'] in ('V', 'N') else 'V'
            nxt = [(a, c) for a, c in cuts(s) if a >= ln['t1'] - 1.0]
            hit = next(((a, c) for a, c in nxt if c == want), None)
            R.append(dict(shot=s['shot'], say=ln['say'], speaker=ln['who'], close_up=want, cut_at=None if hit is None else round(hit[0] - ln['t1'], 2),
                          ok=hit is not None and hit[0] - ln['t1'] <= 1.5))
    RC = []
    for s in T['shots']:
        for ln in s.get('lines', []):
            if ln['say'] not in ('We shall see.', 'On my porch.'): continue
            want = 'E'
            speaking = lambda tt: any(l['who'] == want and l['t0'] <= tt < l['t1'] for l in s['lines'])
            fr = [f for f in range(s['f0'] + int(ln['t0'] * FPS), s['f0'] + int((ln['t1'] + 1.5) * FPS))
                  if cam_at(s, (f - s['f0']) / FPS) == want and not speaking((f - s['f0']) / FPS) and f in boxes and want in boxes[f]]
            in_start = sum(1 for f in fr if (f - s['f0']) / FPS < ln['t0'] + 1.5) / FPS
            in_end = sum(1 for f in fr if (f - s['f0']) / FPS >= ln['t1']) / FPS
            chg = 0.0
            if fr:
                x0, y0, x1, y1 = boxes[fr[0]][want]; x0, y0 = max(0, int(x0 // 4)), max(0, int(y0 // 4)); x1, y1 = min(240, int(x1 // 4) + 1), min(CAP_Y, int(y1 // 4) + 1)
                ref = G[fr[0], y0:y1, x0:x1].astype(np.int16)
                chg = max(float((np.abs(G[f, y0:y1, x0:x1].astype(np.int16) - ref) > 12).mean()) for f in fr)
            RC.append(dict(shot=s['shot'], say=ln['say'], line_film_s=[round(s['t0'] + ln['t0'], 2), round(s['t0'] + ln['t1'], 2)], listener=want,
                           closeup_s_within_1_5_after_start=round(in_start, 2), closeup_s_within_1_5_after_end=round(in_end, 2),
                           pose_change=round(chg, 3), ok=in_start >= .75 and in_end >= .75 and chg >= .05))
    out['reactions'] = dict(ok=all(r['ok'] for r in R) and all(r['ok'] for r in RC), key_lines=R, listener_closeups=RC)
    # alive: 6 s windows of the whole frame
    per = np.zeros(len(G))
    for f in range(1, len(G), 256):
        e = min(len(G), f + 256)
        per[f:e] = (np.abs(G[f:e, :CAP_Y].astype(np.int16) - G[f - 1:e - 1, :CAP_Y]) > 12).mean((1, 2))
    np.save(os.path.join(TMP, 'motion.npy'), per)                       # for repairs.py
    inter = next(x for x in T['shots'] if x['shot'] == 'interlude')['f0']
    a0 = 7 * FPS; c = np.concatenate([[0], np.cumsum(per)]); w = 6 * FPS
    means = [(c[f + w] - c[f]) / w for f in range(a0, inter - w + 1)]
    k = int(np.argmin(means))
    out['alive'] = dict(ok=float(min(means)) >= .003, min_6s_window=round(float(min(means)), 4), at_film_s=round((a0 + k) / FPS, 2),
                        range_s=[7.0, round(inter / FPS, 2)])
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
    # the Vulture's patina in the building passage: over its own pixels (round 2)
    import render as RD
    s = next(x for x in T['shots'] if x['shot'] == 'building'); P = []
    for f in range(s['f0'] + 12, s['f0'] + s['nf'] - 12, 24):
        RD.picture(f); a = RD.state()['SH'].LASTA.get('V')
        if a is None: continue
        im = decode(960, 540, f / FPS, 1, rgb=True)[0]
        m = (a > .6); m[522:] = False
        if m.sum() < 200: continue
        P.append(float((im[..., 1] - im[..., 0])[m].mean()))
    out['patina'] = dict(ok=len(P) > 0 and float(np.median(P)) > 4, green_minus_red_on_vulture=[round(p, 1) for p in P],
                         median=round(float(np.median(P)), 1) if P else None,
                         note=('mean G - R (8-bit) on the film over the Vulture\'s own pixels (its alpha > .6, re-drawn from the build), one '
                               'frame a second; round 1 measured its whole box, sky included, which is warm paper (G - R < 0)'))
    # the alarm's red: only while lit. Round 2: the red is told from the rust by R - G > 90, midway between the rust ink
    # (120, 62, 34: R - G = 58, decoded up to ~65 through chroma subsampling) and the alarm's red (168, 36, 28: 132). Round 1
    # counted R - G > 60, which took in the rust of Number 13's head and the Terminus faces: those were its 8 "unlit" pixels.
    sc = T['scene_start_s']; g = decode(480, 270, sc, 720, rgb=True)
    red = ((g[..., 0] - g[..., 1]) > 90).reshape(len(g), -1).sum(1)
    rust_like = (((g[..., 0] - g[..., 1]) > 45) & ((g[..., 0] - g[..., 1]) <= 90)).reshape(len(g), -1).sum(1)
    import scene as SN
    lit = np.array([bool(SN.FR[k]['alarm']) for k in range(len(g))])
    sweep = subprocess.run(['ffmpeg', '-v', 'error', '-i', FILM, '-vf', 'fps=4,scale=480:270:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                           capture_output=True, check=True).stdout
    sw = np.frombuffer(sweep, np.uint8).reshape(-1, 270, 480, 3).astype(np.int16)
    hot = [round(k / 4, 2) for k in range(len(sw)) if ((sw[k, ..., 0] - sw[k, ..., 1]) > 90).sum() > 2]
    lit_film = [(sc + a_ / FPS, sc + (b_ + 1) / FPS) for a_, b_ in [(np.nonzero(lit)[0].min(), np.nonzero(lit)[0].max())]]
    outside = [t for t in hot if not any(a_ - .25 <= t <= b_ + .25 for a_, b_ in lit_film)]
    out['red'] = dict(ok=bool(red[~lit].max() < 3) and bool(np.median(red[lit]) > 10) and not outside, threshold='R - G > 90 at 480x270',
                      red_px_unlit_max=int(red[~lit].max()), red_px_lit_median=int(np.median(red[lit])),
                      rust_px_median=int(np.median(rust_like)), film_sweep_4fps_red_outside_alarm_s=outside,
                      note='round 1 failed on rust (R - G 58-65), not on red; the picture was right, the check measured the wrong pixels')
    inv = json.load(open(os.path.join(ROOT, 'invariants.json')))
    out['level'] = inv.get('loudness'); out['size_bytes'] = inv['size_bytes']; out['size_ok'] = inv['size_bytes'] < 45 * 1024 * 1024
    out['all_ok'] = bool(all(out[k]['ok'] for k in ('listeners', 'reactions', 'alive', 'eelman_with_machines', 'patina', 'red')) and \
        out['level']['lufs_ok'] and out['level']['true_peak_ok'] and out['size_ok'])
    json.dump(out, open(os.path.join(ROOT, 'checks.json'), 'w'), indent=1,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))      # numpy scalars
    print('checks:', {k: (v['ok'] if isinstance(v, dict) and 'ok' in v else v) for k, v in out.items() if k != 'level'}, out['level'])
    for k, sub in (('listeners', 'two_shots'), ('reactions', 'key_lines'), ('reactions', 'listener_closeups'), ('eelman_with_machines', 'lines')):
        for x in out[k].get(sub, []):
            if not x['ok']: print('  fail', k, x)


if __name__ == '__main__':
    main()
