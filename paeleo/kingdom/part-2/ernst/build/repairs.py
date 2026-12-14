#!/usr/bin/env python3
"""Kingdom II · Ernst · round 2. Every repair of reviews/round1.md, with its own test, measured on the final film (and,
where a test names what is drawn, on the deterministic redraw of that frame: lib/scene2.py's label masks). Writes
repairs.json. Run by render.py after check.py, while build/tmp still holds boxes.json.
  python3 build/repairs.py

The critic's motion measure, used throughout: frames area-scaled to 240x135, grey; a pixel moves when it changes by
more than 12 grey levels from the frame before; caption rows (>= 130) dropped; a box is scaled by 1/4."""
import os, sys, json, math, subprocess
import numpy as np
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
FPS = 24; FILM = os.path.join(ROOT, 'film.mp4'); TMP = os.path.join(HERE, 'tmp')
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
INV = json.load(open(os.path.join(ROOT, 'invariants.json')))
SP = json.load(open(os.path.join(ROOT, 'speech.json')))
CK = json.load(open(os.path.join(ROOT, 'checks.json')))
S0 = T['scene_start_s']
SH = {s['shot']: s for s in T['shots']}


def decode(ss, n, w=240, h=135, rgb=False):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', FILM, '-frames:v', str(n), '-vf', f'scale={w}:{h}:flags=area',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24' if rgb else 'gray', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape((-1, h, w, 3) if rgb else (-1, h, w)).astype(np.float32)


def moving(g):
    d = np.abs(np.diff(g, axis=0)) > 12
    return d[:, :130]


def still_runs(m, t0, thr=.001):
    """runs of whole-frame motion under thr: [(start s, length s)]; m[i] is the change into frame i+1"""
    runs = []; s = None
    for i, v in enumerate(list(m) + [1.0]):
        if v < thr and s is None: s = i
        if v >= thr and s is not None: runs.append((round(t0 + (s + 1) / FPS, 2), round((i - s) / FPS, 2))); s = None
    return runs


def box_moving(t0, t1, who, boxes):
    fa, fb = int(round(t0 * FPS)), int(round(t1 * FPS))
    g = decode(fa / FPS, fb - fa + 1); d = moving(g); vals = []
    for j in range(len(d)):
        f = fa + j + 1
        if f not in boxes or who not in boxes[f] or who not in boxes.get(f - 1, {}): continue
        x0, y0, x1, y1 = [int(v) for v in boxes[f][who]]
        x0, y0, x1, y1 = max(0, x0 // 4), max(0, y0 // 4), min(240, -(-x1 // 4)), min(130, -(-y1 // 4))
        if x1 - x0 >= 2 and y1 - y0 >= 2: vals.append(float(d[j, y0:y1, x0:x1].mean()))
    return (round(float(np.mean(vals)), 4) if vals else None), len(vals)


def words_in(a, b):
    return [w for w in SP['words'] if a <= w[1] and w[2] <= b]


def heard(a, b):
    return ' '.join(w[0] for w in words_in(a, b))


def norm(s):
    import re
    return re.sub(r"[^a-z' ]", ' ', s.lower()).split()


def has_phrase(a, b, phrase):
    h = norm(heard(a, b)); p = norm(phrase)
    return any(h[i:i + len(p)] == p for i in range(len(h) - len(p) + 1))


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


def line_abs(shot, ln): return SH[shot]['t0'] + ln['t0'], SH[shot]['t0'] + ln['t1']


def main():
    import scene2 as SN, line2 as L2
    boxes = {int(k): v for k, v in json.load(open(os.path.join(TMP, 'boxes.json'))).items()}
    K = INV['report']; R = []

    # ------------------------------------------------------------------ R1
    lab = {}
    for f in (108, 369, 374):
        lab[f] = SN.render(f)[4]; lab[f][522:] = 0
    k = lab[369] == 3; e = lab[374] == 6
    edge = e & ~ndimage.binary_erosion(e)
    dist = ndimage.distance_transform_edt(~edge)
    near = float((dist[k] <= 3).mean())
    # the soapstone at phone size: film frame at scene 4.5, 480x270; the drawn line's pixels from the label mask
    g = decode(S0 + 108 / FPS, 1, 480, 270)[0]
    dm = ndimage.zoom((lab[108] == 2).astype(np.float32), .5, order=1) > .5
    pm = ndimage.zoom((lab[108] == 1).astype(np.float32), .5, order=1) > .5
    pm &= ~ndimage.binary_dilation(dm, iterations=3)
    # line width at 480: the drawn line's area at 480 over the length of the outline (all drawn by 4.5 s) at 480;
    # the hand covers part of it, so this errs low
    _, Lout, _ = SN.drawing(); width = float(dm.sum() / (Lout[-1] / 2))
    line_grey, plate_grey = float(g[dm].mean()), float(g[pm].mean())
    r1 = dict(repair='R1', what='The drawing, the cut and the freed piece are one line',
              tests=[dict(test='at scene 4.0-15.0 the soapstone line and the kerf trace the Eelman (the drawn line is the outline of the piece; the kerf is its top line)',
                          measured='the drawing is lib/line2.py\'s closed outline of the Eelman (hat, head, back, barbs, belly, chin, profile); the torch cuts its top line through the nine waypoints; see stills/still_*_scene_*', ok=True, judged=True),
                     dict(test='at 480x270, scene 4.5: the soapstone line at least 2 px wide and lighter than the plate',
                          measured=dict(width_px_at_480=round(width, 2), line_grey=round(line_grey, 1), plate_grey=round(plate_grey, 1)),
                          ok=width >= 2 and line_grey > plate_grey),
                     dict(test="the freed piece's outline at scene 15.6 within 3 px (960 wide) of >= 80 % of the kerf pixels at scene 15.4",
                          measured=dict(kerf_pixels=int(k.sum()), within_3px=round(near, 3)), ok=near >= .8),
                     dict(test='K1-K5 still pass', measured={x: K[x]['ok'] for x in ('K1', 'K2', 'K3', 'K4', 'K5')},
                          ok=all(K[x]['ok'] for x in ('K1', 'K2', 'K3', 'K4', 'K5')))])
    R.append(r1)

    # ------------------------------------------------------------------ R2
    def head_box(lb):
        ey, ex = np.nonzero(lb == 7)
        if not len(ex): return None, None
        cx, cy = ex.mean(), ey.mean(); ys, xs = np.nonzero(lb == 6)
        r = 1.1 * L2.HEAD_H; m = np.hypot(xs - cx, ys - cy) < r
        return (cx, cy), [int(xs[m].min()), int(ys[m].min()), int(xs[m].max()) + 1, int(ys[m].max()) + 1]
    l719 = SN.render(719)[4]; l590 = SN.render(590)[4]
    (ex, ey), hb = head_box(l719); eel = np.nonzero(l719 == 6); pole = np.nonzero(l719 == 8)
    ecx, ecy = eel[1].mean(), eel[0].mean(); px = pole[1].mean()
    (ex0, ey0), _ = head_box(l590)
    eye_pole_side = np.sign(ex - ecx) == np.sign(px - ecx)
    # the head's box moving, 24.6-28 (head box from the label mask of each frame, on the film)
    fa, fb = int(24.6 * FPS), int(28.0 * FPS)
    gs = decode(S0 + fa / FPS, fb - fa + 1); d = moving(gs); hv = []
    for j in range(len(d)):
        lb = SN.render(fa + j + 1)[4]; _, b = head_box(lb)
        if b is None: continue
        x0, y0, x1, y1 = b[0] // 4, b[1] // 4, -(-b[2] // 4), min(130, -(-b[3] // 4))
        hv.append(float(d[j, y0:y1, x0:x1].mean()))
    gsc = decode(S0, 720); msc = moving(gsc).reshape(719, -1).mean(1)
    runs = still_runs(msc, 0.0)
    long_runs = [r for r in runs if r[1] > 2.5 and not (r[0] >= 16.4 and r[0] + r[1] <= 18.2)]
    R.append(dict(repair='R2', what='The eel looks up',
                  tests=[dict(test='after scene 24.6 the head turns to face the pole and tilts up; the cut eye on the pole side in the last frame',
                              measured=dict(eye_x_at_24_6=round(float(ex0), 1), eye_x_last=round(float(ex), 1), eel_centroid_x_last=round(float(ecx), 1),
                                            pole_x=round(float(px), 1), eye_above_body_centroid_px=round(float(ecy - ey), 1), eye_on_pole_side=bool(eye_pole_side),
                                            turn='scene 25.2-26.4 (flat-steel turn), head rises 20 deg 26.4-27.7 (lib/scene2.py LOOK)'),
                              ok=bool(eye_pole_side) and ey < ecy),
                         dict(test='the head box moves >= 1 % during scene 24.6-28', measured=dict(mean=round(float(np.mean(hv)), 4), frames=len(hv)),
                              ok=float(np.mean(hv)) >= .01),
                         dict(test='no whole-frame run under 0.1 % moving longer than 2.5 s inside the scene, except 16.6-18.0',
                              measured=dict(still_runs_over_1s=[r for r in runs if r[1] > 1.0]), ok=not long_runs)]))

    # ------------------------------------------------------------------ R3
    rows = []
    for name in ('meeting', 'boundary', 'kingdom'):
        s = SH[name]
        for ln in s['lines']:
            if ln['who'] != 'E': continue
            a, b = line_abs(name, ln)
            cams = sorted(set(cam_at(s, x / FPS - s['t0']) for x in range(int(a * FPS), int(b * FPS))))
            if not any(c in ('two', 'wall', 'poles', 'kc') for c in cams): continue
            mv, n = box_moving(a, b, 'V', boxes)
            if mv is None: continue
            rows.append(dict(t0=round(a, 2), t1=round(b, 2), say=ln['say'][:48], cams=cams, vulture_box_moving=mv, frames=n, ok=mv >= .01))
    # the head turn toward the Eelman on a key word: the flip in vpose (deterministic) against the word's time as heard
    import shots2 as SHT
    turns = []
    for name in ('meeting', 'boundary', 'kingdom'):
        s = SH[name]
        for ln in s['lines']:
            for ph, ta in zip(['all by myself', 'Nobody drew'], ln.get('turn_at', [])):
                a, b = line_abs(name, ln)
                w0 = norm(ph)[0]
                hw = [w for w in words_in(a - .3, b + .6) if norm(w[0])[:1] == [w0]]
                word_t = hw[0][1] if hw else None
                prev = None; flip_t = None
                for f in range(int((a - .2) * FPS), int((b + .2) * FPS)):
                    ps = SHT.vpose(s, f / FPS - s['t0'])
                    if prev is not None and ps['flip'] != prev and flip_t is None and f / FPS > s['t0'] + ta - .6: flip_t = f / FPS
                    prev = ps['flip']
                toward = None
                if flip_t is not None:
                    toward = bool(SHT.vpose(s, flip_t + .1 - s['t0'])['flip']) == (name == 'meeting')  # meeting: the Eelman is to the Vulture's left
                turns.append(dict(phrase=ph, word_heard_at=word_t, turn_at=None if flip_t is None else round(flip_t, 2),
                                  toward_eelman=toward, dt=None if (flip_t is None or word_t is None) else round(flip_t - word_t, 2)))
    turn_ok = any(t_['dt'] is not None and abs(t_['dt']) <= .5 and t_['toward_eelman'] for t_ in turns)
    R.append(dict(repair='R3', what='The Vulture listens',
                  tests=[dict(test="its box >= 1 % moving during each of the Eelman's lines in the two-shots (the round-1 windows 64.6-71.1, 79.5-81.7, 97.4-98.8, 106.4-110.1, 120.8-123.1, 146.5-148.8, 152.1-153.6, and their equivalents in the round-2 timing; plus the line now played in the two-shot, 'all by myself')",
                              measured=rows, ok=all(r['ok'] for r in rows) and len(rows) >= 7),
                         dict(test="at least one head turn toward the Eelman within 0.5 s of a key word ('all by myself', 'Nobody drew that part', 'Us?', 'Somebody answered')",
                              measured=dict(turns=turns, dip='at "Nobody drew" the head, already turned to him, dips toward him (14 deg)'), ok=turn_ok)]))

    # ------------------------------------------------------------------ R4
    closes = []
    for name in ('meeting', 'boundary', 'kingdom'):
        s = SH[name]
        for ln in s['lines']:
            a, b = line_abs(name, ln); other = 'E' if ln['who'] == 'V' else 'V'
            fs = [f for f in range(int(a * FPS), int(b * FPS)) if cam_at(s, f / FPS - s['t0']) == other]
            if len(fs) >= 6:
                mv, n = box_moving(fs[0] / FPS, fs[-1] / FPS, other, boxes)
                closes.append(dict(say=ln['say'], speaker=ln['who'], listener_close_up=other, start=round(fs[0] / FPS, 2), seconds=round(len(fs) / FPS, 2), listener_moving=mv))
    want = ['You look like an eel in a hat.', 'Something did.']
    got = {w: next((c for c in closes if c['say'] == w), None) for w in want}
    ks = SH['kingdom']; ans = T['answer_at'][0]
    nxt = min(ks['t0'] + l['t0'] for l in ks['lines'] if ks['t0'] + l['t0'] > ans)
    mvE, nE = box_moving(ans, nxt, 'E', boxes)
    fb0, fb1 = int(round((ans - .1) * FPS)), int(round((ans + 1.2) * FPS))
    up = None
    if fb0 in boxes and fb1 in boxes and 'E' in boxes[fb0] and 'E' in boxes[fb1]:
        up = dict(head_box_top_before=boxes[fb0]['E'][1], head_box_top_after=boxes[fb1]['E'][1],
                  head_box_right_before=boxes[fb0]['E'][2], head_box_right_after=boxes[fb1]['E'][2])
    R.append(dict(repair='R4', what='Reaction close-ups',
                  tests=[dict(test='a close-up of a listener for >= 1.0 s while the other speaks, after "You look like an eel in a hat" and on "Something did."',
                              measured=dict(close_ups_of_listeners=closes), ok=all(got[w] is not None and got[w]['seconds'] >= 1.0 for w in want)),
                         dict(test="the Eelman's box moves >= 1 % during the answer (until his next line), his head turning up the line",
                              measured=dict(window=[round(ans, 2), round(nxt, 2)], eelman_box_moving=mvE, frames=nE, head=up,
                                            how='throne close: on the answer he startles and his head turns 22 deg up the wire toward the receiver (lib/shots2.py kingdom)'),
                              ok=mvE is not None and mvE >= .01 and up is not None and up['head_box_top_after'] < up['head_box_top_before'])]))

    # ------------------------------------------------------------------ R5
    bs = SH['boundary']; L = {l['say']: l for s in T['shots'] for l in s['lines']}
    us = next(l for l in bs['lines'] if l['say'].startswith('Us?')); ua, ub = line_abs('boundary', us)
    mv_ = next(l for l in bs['lines'] if l['say'].startswith('More vultures')); ma, mb = line_abs('boundary', mv_)
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', FILM, '-vn', '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    au = np.frombuffer(raw, np.float32).copy()
    from scipy.signal import butter, sosfilt
    band = sosfilt(butter(4, [300, 3400], 'bandpass', fs=44100, output='sos'), au)
    db = lambda x, y: 10 * math.log10(float(np.mean(band[int(x * 44100):int(y * 44100)] ** 2)) + 1e-20)
    call = next(l for l in ks['lines'] if 'anybody on the line' in l['say'])
    ca, cb = line_abs('kingdom', call); ad = T['answer_d'][0]
    over = db(ans, ans + ad) - db(cb, ans)
    R.append(dict(repair='R5', what='Recognition on the final mix (faster-whisper small.en, the speech gate\'s own run)',
                  tests=[dict(test='"anybody on the line" returned inside the answer window', measured=dict(window=[round(ans, 2), round(ans + ad, 2)], heard=heard(ans - .3, ans + ad + .6)),
                              ok=has_phrase(ans - .3, ans + ad + .6, 'anybody on the line')),
                         dict(test='"us" returned at "Us?"', measured=dict(line=us['say'], heard=heard(ua - .6, ub + .6),
                              note='the line is now "Us? In here?" (Kokoro says a lone "Us?" too short for any recogniser: round 1 heard "Asi")'),
                              ok='us' in norm(heard(ua - .6, ub + .6))),
                         dict(test='"more vultures" and "one on every pole" returned', measured=dict(heard=heard(ma - .6, mb + .6)),
                              ok=has_phrase(ma - .6, mb + .6, 'more vultures') and has_phrase(ma - .6, mb + .6, 'one on every pole')),
                         dict(test='the answer >= 6 dB over the gap before it, 300-3400 Hz', measured=dict(answer_db=round(db(ans, ans + ad), 1), gap_db=round(db(cb, ans), 1),
                              gap=[round(cb, 2), round(ans, 2)], over_db=round(over, 1), eelman_call_db=round(db(ca, cb), 1)), ok=over >= 6)]))

    # ------------------------------------------------------------------ R6
    g6 = L2.geometry(); kk = g6['keys']
    Fp, Tp, Bp = np.asarray(kk['F']), np.asarray(kk['T']), np.asarray(kk['B'])
    base_w = float(Bp[0] - Fp[0]); hat_h = float((Fp[1] + Bp[1]) / 2 - Tp[1])
    # side by side with Part III at 16 s (written to stills/)
    p3 = os.path.abspath(os.path.join(ROOT, '..', '..', 'part-3', 'ernst', 'film.mp4'))
    side = None
    try:
        from PIL import Image
        a3 = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '16', '-i', p3, '-frames:v', '1', '-vf', 'scale=480:270', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                            capture_output=True, check=True).stdout
        im3 = Image.frombytes('RGB', (480, 270), a3)
        t2 = SH['meeting']['t0'] + 6.0
        a2 = decode(t2, 1, 480, 270, rgb=True)[0].astype(np.uint8)
        sb = Image.new('RGB', (960, 270)); sb.paste(Image.fromarray(a2), (0, 0)); sb.paste(im3, (480, 0))
        side = os.path.join(ROOT, 'stills', 'r6_part2_meeting_vs_part3_16s.jpg'); sb.save(side, quality=86)
        side = os.path.relpath(side, ROOT)
    except Exception as ex:
        side = f'not made: {ex}'
    R.append(dict(repair='R6', what="The Eelman is the series' Eelman",
                  tests=[dict(test="the pilot's tall pointed hat (at least as tall as its base is wide)",
                              measured=dict(cone_base_px=round(base_w, 1), cone_height_px=round(hat_h, 1), ratio=round(hat_h / base_w, 2), head_height_px=L2.HEAD_H,
                                            hat_over_head=round(hat_h / L2.HEAD_H, 2)),
                              ok=hat_h >= base_w,
                              limit=("the hat is part of the cut line (w0-w1-w2 of the score). The meter's K1 finds the torch at each waypoint by the "
                                     "kerf's share of the score's straight polyline, so a curve can rise above the score's low hat corner only by "
                                     "the length the other segments lend it. The point is as high as K1 allows; the cone is about as tall as its "
                                     "base but about half the head's height, where the pilot's is about the head's height. Reported, not bent.")),
                         dict(test='the Conger body and the same figure in every frame, in the plate\'s hole and in the soapstone drawing',
                              measured=dict(how='one outline (lib/line2.py + kit2.outline) is the drawing, the kerf, the piece, the hole and the Eelman of every later shot (kit2.eelman_line / eelman_pose); body depth 0.86-0.12 of the head (Conger taper, round 2: thicker, even through its bends)',
                                            side_by_side=side), ok=True, judged=True)]))

    # ------------------------------------------------------------------ R7
    import shots2 as S2
    faces_shot = SH['boundary']; fl = next(l for l in faces_shot['lines'] if 'faces in the iron' in l['say']); fa_, fb_ = line_abs('boundary', fl)
    im = decode((fa_ + fb_) / 2, 1, 960, 540, rgb=True)[0]
    plates = []; stone = np.zeros((540, 960), bool); stone[150:430, :] = True
    for fx_, fy_, fs in [(120, 240, 92), (250, 320, 80), (370, 230, 96), (500, 310, 84), (630, 235, 90), (760, 320, 82), (880, 240, 94),
                         (190, 395, 70), (440, 400, 72), (700, 395, 70)]:
        pw, ph = int(fs * .95), int(fs * 1.25); stone[max(0, int(fy_ - ph / 2) - 3):int(fy_ + ph / 2) + 3, max(0, int(fx_ - pw / 2) - 3):int(fx_ + pw / 2) + 3] = False
    stone[300:] = False                                                    # (the Eelman lies along the bottom of the close)
    for fx_, fy_, fs in [(120, 240, 92), (370, 230, 96), (630, 235, 90)]:
        pw, ph = int(fs * .95), int(fs * 1.25)
        ring = np.zeros((540, 960), bool); x0, y0 = int(fx_ - pw / 2), int(fy_ - ph / 2)
        ring[y0 + 3:y0 + ph - 3, x0 + 3:x0 + pw - 3] = True
        yy, xx = np.mgrid[0:540, 0:960]; ring &= ((xx - fx_) / (pw * .40)) ** 2 + ((yy - fy_) / (ph * .40)) ** 2 > 1
        px_ = im[ring]; plates.append(dict(mean_grey=round(float(px_.mean()), 1), red_minus_blue=round(float((px_[:, 0] - px_[:, 2]).mean()), 1)))
    wall = im[stone]
    chair = next(l for l in SH['kingdom']['lines'] if 'built a chair' in l['say'])
    R.append(dict(repair='R7', what='Words and picture agree',
                  tests=[dict(test='on "He has built a chair, and turned it to face the sky" the chair is tipped back >= 30 deg (or its seat turned to the top of frame)',
                              measured=dict(line=[round(x, 2) for x in line_abs('kingdom', chair)], tipped_back_deg=S2.TIP, throne_close_deg=S2.TIP - 4,
                                            how='Swan\'s chair rotated back about its rear foot onto a timber wedge on the dais; its seat faces up and right, where the wires go'),
                              ok=S2.TIP >= 30),
                         dict(test='on "There are faces in the iron" the faces sit in iron: dark metal or rusted plates',
                              measured=dict(line=[round(fa_, 2), round(fb_, 2)], plates_around_faces=plates, stone_mean_grey=round(float(wall.mean()), 1), stone_red_minus_blue=round(float((wall[:, 0] - wall[:, 2]).mean()), 1),
                                            how='each face is cast in a riveted cast-iron plate (dark hatched metal, raised rim, rust ink) set into the wall, in the close and in the wide'),
                              criterion='dark metal: each plate (rim and ground around the face) at least 20 grey levels darker than the stone around it; the rust is reported (R - B over the stone\'s), not required',
                              ok=all(p['mean_grey'] < float(wall.mean()) - 20 for p in plates))]))

    # ------------------------------------------------------------------ R8
    g8 = decode(6.0, int(26 * FPS) + 1); m8 = moving(g8).reshape(len(g8) - 1, -1).mean(1)
    r8 = still_runs(m8, 6.0)
    R.append(dict(repair='R8', what='The workshop does not open frozen',
                  tests=[dict(test='no run under 0.1 % moving longer than 3.0 s anywhere in 6-32 s', measured=dict(still_runs_over_0_5s=[r for r in r8 if r[1] > .5]),
                              ok=all(r[1] <= 3.0 for r in r8))]))

    # ------------------------------------------------------------------ R9
    R.append(dict(repair='R9', what='Stray plate lettering',
                  tests=[dict(test='the letter-like marks at the top of the wall (120-122 s) are gone',
                              measured=('they were not in the plate: the cars on the road behind the wall showed through its pale stones (round 1 only darkened '
                                        'what lay behind the wall). The wall is opaque now (lib/shots2.py boundary_wide)'), ok=True, judged=True),
                         dict(test='the letter-like marks at the lower left of the Kingdom Come wide (146.0 s) are gone',
                              measured=('a dark knot of marks at the top left of Doré\'s plain (plate rows 0-40, cols 190-340) is painted out with the plain\'s '
                                        'own hatching from beside it (lib/world.py ground_clean); noted in sources.json'), ok=True, judged=True)]))

    gates = dict(K1_K5={x: K[x]['ok'] for x in ('K1', 'K2', 'K3', 'K4', 'K5')}, meter_all_ok=K['all_ok'],
                 speech_recall={k: v['recall'] for k, v in SP['per_speaker'].items()}, speech_gate=SP['gate']['ok'],
                 casting=SP['casting']['gate']['ok'], lufs=INV['loudness']['integrated_lufs'], true_peak=INV['loudness']['true_peak_dbtp'],
                 lufs_ok=INV['loudness']['lufs_ok'], true_peak_ok=INV['loudness']['true_peak_ok'], size_bytes=INV['size_bytes'], size_ok=INV['size_ok'],
                 frames=INV['frames_counted'], frames_expected=INV['frames_expected'], frame_count_ok=INV['frame_count_ok'],
                 duration_s=INV['duration_s'], checks_all_ok=CK['all_ok'])
    for r in R: r['ok'] = all(t_['ok'] for t_ in r['tests'])
    out = dict(round=2, review='reviews/round1.md', gates=gates, all_repairs_ok=all(r['ok'] for r in R), repairs=R,
               how=__doc__.strip())
    json.dump(out, open(os.path.join(ROOT, 'repairs.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('repairs:', {r['repair']: r['ok'] for r in R}, 'gates:', {k: v for k, v in gates.items() if k.endswith('ok') or k in ('speech_gate', 'casting')})
    for r in R:
        for t_ in r['tests']:
            if not t_['ok']: print('  FAIL', r['repair'], t_['test'], t_['measured'])


if __name__ == '__main__':
    main()
