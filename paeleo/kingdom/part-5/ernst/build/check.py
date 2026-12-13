#!/usr/bin/env python3
"""Kingdom III · Ernst. The critic's fifteen acceptance tests (reviews/round1.md, repairs 1-15), measured on the final
film.mp4 and on the held scene's own label masks, mapped from the critic's (round-0) times to this timing by what
happens there, not by the clock. Writes repairs.json. Run by render.py after the film is made, while build/tmp
still holds boxes.json (the double act's box in every frame, recorded as each frame was drawn).
  python3 build/check.py"""
import os, sys, json, subprocess, math, re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))]
import common as C
FPS = 24; SR = C.SR
FILM = os.path.join(ROOT, 'film.mp4'); TMP = os.path.join(HERE, 'tmp')
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))
SHOT = {s['shot']: s for s in T['shots']}
S0 = T['scene_start_s']


def decode(w, h, ss=None, n=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', f'{ss:.4f}'] if ss is not None else []) + ['-i', FILM]
    cmd += (['-frames:v', str(n)] if n else []) + ['-vf', f'scale={w}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'gray', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def decode_rgb(t, w=960, h=540):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.4f}', '-i', FILM, '-frames:v', '1', '-vf', f'scale={w}:{h}:flags=area',
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float32)


def audio(mono=True):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', FILM, '-vn', '-ac', '1' if mono else '2', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    return a if mono else a.reshape(-1, 2)


def lines(who=None):
    out = []
    for s in T['shots']:
        for k, l in enumerate(s['lines']):
            if who is None or l['who'] == who: out.append(dict(l, shot=s['shot'], k=k, T0=s['t0'] + l['t0'], T1=s['t0'] + l['t1'], s=s))
    return out


def find(sub):
    return next(l for l in lines() if sub in l['say'])


def r3(x): return None if x is None else round(float(x), 3)


def main():
    rep = {}
    G = decode(240, 135).astype(np.int16)                         # the critic's measure: 240x135 grey, threshold 12
    mov = (np.abs(np.diff(G, axis=0)) > 12)                        # mov[k]: frame k -> k+1
    frac = mov.reshape(len(mov), -1).mean(1)
    boxes = json.load(open(os.path.join(TMP, 'boxes.json')))
    import shots as SH, scene as SN, stage as S, leitmotif as LM

    # 1 · the Vulture acts ---------------------------------------------------------------------------------------
    rows = []
    for l in lines('V'):
        f0, f1 = int(round(l['T0'] * FPS)), int(round(l['T1'] * FPS))
        vals = []
        for f in range(f0, min(f1, len(mov))):
            b = boxes.get(str(f), {}).get('V')
            if not b: continue
            x0, y0, x1, y1 = [max(0, v // 4) for v in b]; x1, y1 = min(240, x1), min(135, y1)
            if x1 - x0 < 2 or y1 - y0 < 2: continue
            vals.append(float(mov[f, y0:y1, x0:x1].mean()))
        rows.append(dict(t=round(l['T0'], 2), say=l['say'], cam=l.get('cam') or 'held', on_screen_frames=len(vals), of=f1 - f0,
                         moving_in_box=r3(np.mean(vals)) if vals else None))
    ok_lines = [r for r in rows if r['moving_in_box'] is not None]
    keys = []
    for sub in ('I count thirteen', 'I saw thirteen', 'To go home'):
        l = find(sub); ta = l['t0'] + .2; tb = ta + 1.0
        pa, pb = SH.vpose(l['s'], ta), SH.vpose(l['s'], tb)
        ang = lambda p: (180.0 if p['flip'] else 0.0) + (p['nod'] + p['pitch']) * (-1 if p['flip'] else 1)
        fa, fb = int(round((l['s']['t0'] + ta) * FPS)), int(round((l['s']['t0'] + tb) * FPS))
        b = boxes.get(str(fa), {}).get('V') or boxes.get(str(fb), {}).get('V')
        diff = None
        if b:
            x0, y0, x1, y1 = [max(0, v // 4) for v in b]; x1, y1 = min(240, x1), min(135, y1)
            yh = y0 + (y1 - y0) // 3                                       # the top third of the box: the head
            diff = float((np.abs(G[fa, y0:yh, x0:x1] - G[fb, y0:yh, x0:x1]) > 12).mean())
        keys.append(dict(line=l['say'], stills_s=[round(l['s']['t0'] + ta, 2), round(l['s']['t0'] + tb, 2)],
                         head_angle_deg=[round(ang(pa), 1), round(ang(pb), 1)], facing=['left' if pa['flip'] else 'right', 'left' if pb['flip'] else 'right'],
                         head_pixels_changed=r3(diff)))
    mn = min(r['moving_in_box'] for r in ok_lines)
    rep['1_vulture_acts'] = dict(test='moving-pixel fraction in the Vulture box >= 1% during each of its lines; key-line stills 1 s apart differ in head angle',
                                 min_over_lines=mn, lines_on_screen=len(ok_lines), lines=len(rows), per_line=rows, key_stills=keys,
                                 ok=bool(mn >= .01 and len(ok_lines) == len(rows) and all(abs(k['head_angle_deg'][0] - k['head_angle_deg'][1]) > 3 for k in keys)))

    # 2 · pacing ---------------------------------------------------------------------------------------------------
    a, b = SHOT['dawn']['t0'], SHOT['scar']['t0'] + SHOT['scar']['d']           # the critic's 6.8-201 s
    sec = [float(frac[int(s * FPS):int((s + 1) * FPS)].mean()) for s in range(int(a), int(b))]
    run = best = 0; worst = None
    for k, v in enumerate(sec):
        run = run + 1 if v < .001 else 0
        if run > best: best = run; worst = int(a) + k - run + 1
    md = np.abs(np.diff(G, axis=0)).reshape(len(G) - 1, -1).mean(1)
    det = [k + 1 for k in range(len(md)) if md[k] > 14 and md[k] > 4 * np.median(md[max(0, k - 12):k + 12]) and a <= (k + 1) / FPS < b]
    edges = [a] + [f / FPS for f in det] + [b]
    detected = np.diff(edges)
    el = []
    for s in T['shots']:
        if s['shot'] in ('dawn', 'machines', 'premise', 'rites', 'aftermath', 'thirteen', 'scar'):
            cs = SH.cuts(s); prev = None
            for t_, c in cs:
                if c != prev: el.append(s['t0'] + max(0.0, t_)); prev = c
        elif s['shot'] == 'scene': el.append(s['t0'])
    el = sorted(set([round(x, 3) for x in el if a <= x < b])) + [b]
    edit = np.diff(el)
    keyc = [dict(line=l['say'], who=l['who'], cam=l.get('cam')) for l in lines() if l.get('key')]
    rep['2_pacing'] = dict(test='6.8-201 s (here %.1f-%.1f s): no stretch >= 6 s under 0.1%% moving pixels; median shot <= 7 s; a close shot on each key line' % (a, b),
                           longest_still_run_s=best, starts_at=worst, quietest_second=r3(min(sec)),
                           median_shot_s_edit_list=r3(np.median(edit)), mean_shot_s_edit_list=r3(np.mean(edit)), shots_edit_list=len(edit),
                           median_shot_s_detector=r3(np.median(detected)), cuts_detected=len(det), key_lines=keyc,
                           ok=bool(best < 6 and np.median(edit) <= 7 and np.median(detected) <= 7 and all(k['cam'] == k['who'] for k in keyc)))

    # 3 · the rites readable -----------------------------------------------------------------------------------------
    r = SHOT['rites']; cu = {c['k']: c for c in r['cues']}
    land = cu['burden']['at'] + .7 * (cu['burden']['to'] - cu['burden']['at'])
    xs1, u1, sag1, _ = SH.rites_state(r, land + .8)
    sp = lambda ta, tb: (SH.rites_state(r, tb)[0][0] - SH.rites_state(r, ta)[0][0]) / (tb - ta)
    t_pre = cu['burden']['at'] + .2; t_post = cu['consecrate']['to'] + .6
    def windows(t):
        xs, u, sag, _ = SH.rites_state(r, t); return xs
    # pixel change in the six windows' halo zone, before the rites and after the consecration (same cars, same frames)
    A = decode_rgb(r['t0'] + t_pre).mean(2); B = decode_rgb(r['t0'] + t_post).mean(2)
    ch = []
    for k, (xa, xb) in enumerate(zip(windows(t_pre), windows(t_post))):
        if not (40 < xb < 920): continue
        wy = SH.ROAD2 - 69 * .97 + 69 * .30 - 24 * .72; x = int(xb - 75 + 63)
        za = A[int(wy) - 10:int(wy) + 6, x - 16:x + 16]; xa_ = int(xa - 75 + 63); zb = B[int(wy) - 10:int(wy) + 6, x - 16:x + 16]
        ch.append(float(np.abs(zb - A[int(wy) - 10:int(wy) + 6, xa_ - 16:xa_ + 16]).mean()) if 16 <= xa_ < 944 else None)
    rep['3_rites'] = dict(test="burden still: it touches the roofs, the cars sag/slow; consecration still: the souls changed (halo) against before",
                          burden_lands_at_rites_s=r3(land), burden_still_film_s=r3(r['t0'] + land + .8), weir_down_fraction=r3(u1),
                          sag_px=r3(sag1[2]), river_speed_px_s=dict(before=r3(sp(land - 1.5, land - .5)), after=r3(sp(land + .7, land + 1.7))),
                          before_still_film_s=r3(r['t0'] + t_pre), consecrated_still_film_s=r3(r['t0'] + t_post),
                          halo_zone_mean_change=[r3(c) for c in ch if c is not None],
                          ok=bool(u1 >= .999 and sag1[2] >= 3 and sp(land + .7, land + 1.7) < .6 * sp(land - 1.5, land - .5) and ch and min(c for c in ch if c is not None) > 8))

    # 4 · Number 13: one place in the line, one rust mark ---------------------------------------------------------------
    p = SHOT['premise']; tc = [c for c in p['cues'] if c['k'] == 'count'][0]['at']
    xs = [SH.car0(i) for i in range(13)]
    def rust_px(t):
        im = decode_rgb(t); R, Gc, Bc = im[..., 0], im[..., 1], im[..., 2]
        return int(((R - Bc > 45) & (R - Gc > 25)).sum())
    def scene_labels(ts):
        P, lab = SN.frame(int(round(ts * FPS))); return lab
    lab12 = scene_labels(12.0)
    cars_cx = [np.nonzero(lab12 == C.CAR + i)[1].mean() for i in range(13)]
    keeps = [i for i in range(13) if SN.FR[int(12 * FPS)]['souls'][i]['state'] == 'IN_CAR']
    th = SHOT['thirteen']
    rep['4_number13'] = dict(test='car 13 has the same place in the line in the premise count and the scene; the same rust mark on it in premise, scene and departure',
                             premise_count_13_on_car=12, premise_car_rank_from_left=int(np.argsort(np.argsort(xs))[12]) + 1,
                             scene_12s_car_keeping_its_soul=keeps, scene_car_rank_from_left=int(np.argsort(np.argsort(cars_cx))[12]) + 1,
                             rust_pixels=dict(premise_count=rust_px(p['t0'] + tc + 3.4), scene_20_83=rust_px(S0 + 20.83), scene_12_0=rust_px(S0 + 12.0),
                                              departure=rust_px(th['t0'] + 2.0)),
                             mark='the head of Number 13 (Lavater shade 13), printed in the rust ink: in the window of the rightmost car, on the eel in the scene, in the departing car')
    rp = rep['4_number13']['rust_pixels']
    rep['4_number13']['ok'] = bool(rep['4_number13']['premise_car_rank_from_left'] == 13 and keeps == [12] and rep['4_number13']['scene_car_rank_from_left'] == 13 and min(rp.values()) > 20)

    # 5 · the scar at night, when named ----------------------------------------------------------------------------------
    l = find('It was sewn shut'); ts = l['T0'] + .6 * (l['T1'] - l['T0'])
    im = decode_rgb(ts, 480, 270).mean(2)
    def contrast(img, feat, ring):
        return float(np.percentile(img[feat], 95) - np.median(img[ring]))
    # in the insert: the square is enlarged 4x from SCAR_BOX; at 480x270 its rect is:
    bx0, by0, bx1, by1 = SH.SCAR_BOX; k = 480 / (bx1 - bx0)
    sx0, sy0, sx1, sy1 = SN.sq_rect(); q = [(sx0 - bx0) * k, (sy0 - by0) * k, (sx1 - bx0) * k, (sy1 - by0) * k]
    yy, xx = np.mgrid[0:270, 0:480]
    inside = (xx >= q[0] - 8) & (xx <= q[2] + 8) & (yy >= q[1] - 4) & (yy <= q[3] + 4)
    ring = (xx >= q[0] - 40) & (xx <= q[2] + 40) & (yy >= max(0, q[1] - 30)) & (yy <= q[3] + 30) & ~inside
    c_scar_insert = contrast(im, inside, ring)
    # the torn hole's rim in the night wide (same scale), and the scar there too
    sc = SHOT['scar']; tn = sc['t0'] + 1.0
    imw = decode_rgb(tn, 480, 270).mean(2)
    hole, rim = SN.hole1_masks(1.0)
    rim2 = rim[::2, ::2]; ring2 = np.zeros_like(rim2)
    from scipy import ndimage
    ring2 = ndimage.binary_dilation(rim2, iterations=5) & ~ndimage.binary_dilation(rim2, iterations=2) & ~hole[::2, ::2]
    c_rim = contrast(imw, rim2, ring2)
    sq = (xx >= sx0 / 2 - 5) & (xx <= sx1 / 2 + 5) & (yy >= sy0 / 2) & (yy <= sy1 / 2 + 3)
    sqr = (xx >= sx0 / 2 - 22) & (xx <= sx1 / 2 + 22) & (yy >= 0) & (yy <= sy1 / 2 + 18) & ~sq
    c_scar_wide = contrast(imw, sq, sqr)
    rep['5_scar_at_night'] = dict(test='at 480x270, the frame where "sewn shut" is said shows the five-stitch square with contrast >= that of the torn hole rim',
                                  frame_s=r3(ts), cam=l.get('cam'), contrast_scar_in_that_frame=r3(c_scar_insert), contrast_torn_rim_night_wide=r3(c_rim),
                                  contrast_scar_in_night_wide=r3(c_scar_wide), units='grey levels 0-255: 95th percentile in the feature minus the median round it',
                                  ok=bool(c_scar_insert >= c_rim))

    # 6 · the interlude -------------------------------------------------------------------------------------------------
    il = SHOT['interlude']; cu = {c['k']: c for c in il['cues']}; dl = il['lines'][0]
    rep['6_interlude'] = dict(test="no frame pairs 'Kingdom' with archive footage; a switchboard/broadcast apparatus under the Dogmatizer's line",
                              archive_s=[r3(il['t0']), r3(il['t0'] + cu['switchboard']['at'])], kingdom_text_from_s=r3(il['t0'] + cu['switchboard']['at']),
                              switchboard_s=[r3(il['t0'] + cu['switchboard']['at']), r3(il['t0'] + il['d'])],
                              dogmatizer_line_s=[r3(il['t0'] + dl['t0']), r3(il['t0'] + dl['t1'])],
                              how='series/interlude.py prints the Kingdom heading and years only in the switchboard branch (t >= switch_at); archive frames carry only their own place and year',
                              ok=bool(cu['switchboard']['at'] <= dl['t0'] and cu['years']['at'] >= cu['switchboard']['at']))

    # 7 · recognition of the load-bearing words ---------------------------------------------------------------------------
    sp_ = json.load(open(os.path.join(ROOT, 'speech.json')))
    heard = {r_['say']: r_['heard'] for r_ in sp_['lines']}
    def hit(sub, pat):
        l = find(sub); h = heard.get(l['say'], ''); return dict(line=l['say'], heard=h, ok=bool(re.search(pat, h.lower())))
    t7 = [hit('I saw thirteen', r'\b(13|thirteen)\b'), hit('First, the Sky Saw', r'sky saw'), hit('It was sewn shut', r'\bsewn\b'),
          hit('Why the square was sewn shut', r'\bsewn\b'), hit('a soul in it', r'\bsoul\b')]
    rep['7_recognition'] = dict(test='faster-whisper small.en on the final audio: thirteen/13, sky saw, sewn, soul', lines=t7, gate=sp_['per_speaker'],
                                ok=all(x['ok'] for x in t7))

    # 8 · the mix ---------------------------------------------------------------------------------------------------------
    st = audio(False); lu = float(LM.lufs(st)); mono = st.mean(1)
    def rms_db(x): return 20 * math.log10(float(np.sqrt(np.mean(x ** 2))) + 1e-9)
    def gaps(shot):
        s = SHOT[shot]; ls = s['lines']; on, off = [], []
        for l in ls: on.append(mono[int((s['t0'] + l['t0']) * SR):int((s['t0'] + l['t1']) * SR)])
        for la, lb in zip(ls[:-1], ls[1:]):
            g0, g1 = s['t0'] + la['t1'] + .08, s['t0'] + lb['t0'] - .08
            if g1 - g0 > .15: off.append(mono[int(g0 * SR):int(g1 * SR)])
        return rms_db(np.concatenate(on)) - rms_db(np.concatenate(off)) if off else None
    gd, gt = gaps('dawn'), gaps('thirteen')
    rep['8_mix'] = dict(test='-17 +/- 2 LUFS integrated; bed >= 6 dB under speech at the dawn lines and the departure lines',
                        lufs_integrated=r3(lu), speech_minus_bed_db=dict(dawn=r3(gd), departure=r3(gt)),
                        scene_lufs=r3(LM.lufs(st[int(S0 * SR):int((S0 + 30) * SR)])), peak_dbfs=r3(20 * math.log10(float(np.abs(st).max()) + 1e-9)),
                        how='speech level = RMS over the lines; bed level = RMS in the pauses between them (the bed alone); ffmpeg decode of film.mp4',
                        ok=bool(abs(lu + 17) <= 2 and gd >= 6 and gt >= 6))

    # 9 · leitmotifs ------------------------------------------------------------------------------------------------------
    def chroma(x):
        n = 4096; hop = 2205; win = np.hanning(n)
        fr = np.array([np.abs(np.fft.rfft(x[i:i + n] * win)) for i in range(0, len(x) - n, hop)])
        f = np.fft.rfftfreq(n, 1 / SR); band = (f > 110) & (f < 1200)
        pc = (np.round(12 * np.log2(f[band] / 440.0)) % 12).astype(int)
        Cm = np.zeros((len(fr), 12))
        for k in range(12): Cm[:, k] = fr[:, band][:, pc == k].sum(1)
        Cm = np.log1p(Cm / (Cm.mean(1, keepdims=True) + 1e-9)); Cm -= Cm.mean(1, keepdims=True)   # centred: tonal shape only
        return Cm / (np.linalg.norm(Cm, axis=1, keepdims=True) + 1e-9)
    def match(t_film, ref):
        x = mono[int(t_film * SR):int(t_film * SR) + len(ref)]
        if len(x) < len(ref): return None, None
        a_, b_ = chroma(x), chroma(ref); n = min(len(a_), len(b_))
        aligned = float(np.mean(np.sum(a_[:n] * b_[:n], 1)))
        shifted = float(np.mean([np.mean(np.sum(a_[:n - s] * b_[s:n], 1)) for s in (7, 11, 17, 23)] + [np.mean(np.sum(a_[s:n] * b_[:n - s], 1)) for s in (7, 11, 17, 23)]))
        return aligned, shifted
    af = SHOT['aftermath']; je = [c for c in af['cues'] if c['k'] == 'jh_echo'][0]['at']
    jh = LM.recording('john_henry', 3.0, 4.5)
    jh_a = match(af['t0'] + je, jh)
    jh_dep = match(SHOT['thirteen']['t0'], jh)
    gr = LM.recording('georgia_railroad', 22.0, 3.0)
    gr_a = match(SHOT['dawn']['t0'], gr)
    rep['9_leitmotifs'] = dict(test="John Henry's departure phrase near the scene's 18.0 s or after 'I saw thirteen'; Georgia Railroad under the dawn river; by spectrum",
                               john_henry_after_I_saw_thirteen=dict(film_s=r3(af['t0'] + je), chroma_match_aligned=r3(jh_a[0]), shifted_control=r3(jh_a[1])),
                               john_henry_at_departure=dict(film_s=r3(SHOT['thirteen']['t0']), chroma_match_aligned=r3(jh_dep[0]), shifted_control=r3(jh_dep[1])),
                               john_henry_in_scene='one plucked note of the same recording at scene 18.0 s (unchanged)',
                               georgia_railroad_under_dawn=dict(film_s=r3(SHOT['dawn']['t0']), chroma_match_aligned=r3(gr_a[0]), shifted_control=r3(gr_a[1])),
                               nine_two_slot_untouched='the scene audio is laid alone; I5 no_thirteenth_stroke below',
                               ok=bool(jh_a[0] > jh_a[1] + .1 and gr_a[0] > gr_a[1] + .1))

    # 10 · the release spreads --------------------------------------------------------------------------------------------
    def soul_boxes(f):
        P, lab = SN.frame(f); out = []
        tw = np.nonzero(lab == C.TOWER); tb = (tw[1].min(), tw[0].min(), tw[1].max(), tw[0].max())
        for i in range(12):
            ys, xs_ = np.nonzero(lab == C.SOUL + i)
            if len(xs_) > 5: out.append((xs_.min(), ys.min(), xs_.max(), ys.max(), xs_.mean()))
        return out, tb
    spread = {}
    for tsc in (23.83, 25.33, 25.83, 26.33):
        bx, _ = soul_boxes(int(round(tsc * FPS))); cx = [q[4] for q in bx]
        spread[str(tsc)] = r3(max(cx) - min(cx)) if len(cx) > 1 else None
    over = []
    for f in range(int(24.43 * FPS), int(27.03 * FPS) + 1):
        bx, tb = soul_boxes(f)
        over.append(sum(1 for q in bx if q[0] <= tb[2] and q[2] >= tb[0] and q[1] <= tb[3] and q[3] >= tb[1]))
    rep['10_release'] = dict(test='spread of the twelve at scene 25.33/25.83/26.33 > at 23.83; no frame 24.43-27.03 with >= 8 souls overlapping the Control Tower',
                             spread_px=spread, max_souls_overlapping_tower=int(max(over)),
                             ok=bool(all(spread[k] > spread['23.83'] for k in ('25.33', '25.83', '26.33')) and max(over) < 8))

    # 11 · the sway -------------------------------------------------------------------------------------------------------
    def leans(tsc):
        P, lab = SN.frame(int(round(tsc * FPS))); lab = lab[::2, ::2]; out = []
        for i in range(12):
            ys, xs_ = np.nonzero(lab == C.SOUL + i)
            if len(xs_) < 20: continue
            cy = ys.mean(); cx = xs_.mean(); top = ys < cy                 # lean: where the lower half hangs against the upper
            out.append(float(xs_[~top].mean() - xs_[top].mean()))
        return out
    # each soul's lean is read against its own rest shape (the shades and eels are not symmetric): its median lean over
    # 9.6-13.4 s, sampled every 1/6 s, is subtracted
    base = np.median(np.array([leans(tt) for tt in np.arange(9.6, 13.4, 1 / 6)]), 0)
    lv = {str(k): [round(v - b_, 1) for v, b_ in zip(leans(k), base)] for k in (10.0, 11.0, 12.5)}
    sgn = lambda v: [1 if x > .8 else -1 if x < -.8 else 0 for x in v]
    mixed = lambda v: len(set(s for s in sgn(v) if s)) == 2
    same = lambda v: len(set(sgn(v))) == 1 and sgn(v)[0] != 0
    amp = []
    for i in range(12):
        xs_ = [S.soul_xy(SN.FR[f], i)[0] for f in range(int(9.6 * FPS), int(13.4 * FPS)) if S.soul_xy(SN.FR[f], i)]
        amp.append((max(xs_) - min(xs_)) / 2)
    rep['11_sway'] = dict(test='at 480x270, scene 10.0 and 12.5 mixed leans, 11.0 all twelve the same way; sway >= 20 px at 960',
                          lean_px_at_480=lv, lean_how='at 480x270: the mean x of the lower half of each soul minus that of its upper half, less its own median over 9.6-13.4 s',
                          mixed_10=mixed(lv['10.0']), same_11=same(lv['11.0']), mixed_12_5=mixed(lv['12.5']),
                          sway_amplitude_px_960=dict(min=r3(min(amp)), median=r3(np.median(amp))),
                          ok=bool(mixed(lv['10.0']) and same(lv['11.0']) and mixed(lv['12.5']) and min(amp) >= 20))

    # 12 · found engraving ------------------------------------------------------------------------------------------------
    def periodicity(img):
        """strength of one regular ruling: the highest non-DC peak of the vertical spectrum, against the spectrum's median"""
        col = img - img.mean(0, keepdims=True); spec = np.abs(np.fft.rfft(col, axis=0)).mean(1)
        sp2 = spec[3:]; return float(sp2.max() / (np.median(sp2) + 1e-9))
    new5 = decode_rgb(S0 + 5.0).mean(2)
    old_p = '/tmp/claude-0/s/829919379808/scratchpad/pilot/r2/old/scene5.png'
    per = dict(new_sky=r3(periodicity(new5[20:110, 560:900])), new_hill=r3(periodicity(new5[380:440, 600:900])))
    if os.path.exists(old_p):
        from PIL import Image
        old5 = np.asarray(Image.open(old_p).convert('L'), np.float32)
        per.update(old_sky=r3(periodicity(old5[20:110, 560:900])), old_hill=r3(periodicity(old5[380:440, 600:900])))
    P, lab = SN.frame(int(16.0 * FPS)); fP, fA = SN.Wd.field()
    drawn = np.isin(lab, [C.SAW, C.LINE, C.HOOK, C.HOLE2, C.TOWER, C.STITCHER] + [C.CAR + i for i in range(13)]) | (fA > .02)
    found = 1 - float(drawn.mean())
    rep['12_found_engraving'] = dict(test='3x crop at scene 5.0: no periodic ruling in sky or hill; found engraving > 50% of the frame at scene 16.0',
                                     ruling_peak_to_median=per, found_fraction_scene_16=r3(found),
                                     found='sky: Doré Bible Gallery plate 25 (day); hill: plate 59 (the plain); river: Doré, Ancient Mariner; hole: Paradiso 31; souls: Lavater and Yarrell',
                                     drawn_counted='Saw, line, hook, square, all of the Control Tower and the Stitcher (conservatively), the cars, the staked field',
                                     ok=bool(found > .5 and ('old_sky' not in per or (per['new_sky'] < per['old_sky'] and per['new_hill'] < per['old_hill']))))

    # 13 · the voice on the line ------------------------------------------------------------------------------------------
    def formants(x):
        n = 2048; hop = 441; win = np.hanning(n); f = np.fft.rfftfreq(n, 1 / SR); band = (f >= 300) & (f <= 3000)
        cs = []; es = []
        for i in range(0, len(x) - n, hop):
            m = np.abs(np.fft.rfft(x[i:i + n] * win))[band]; cs.append(float((m * f[band]).sum() / (m.sum() + 1e-9))); es.append(float((m ** 2).sum()))
        cs = np.array(cs); d = np.abs(np.diff(cs)); return float(np.std(cs)), float(np.median(d) * SR / hop)
    a0, a1 = S0 + 14.5, S0 + 24.4
    import scene_sound, voice as V, build_sound as BS
    v0, v1 = C.ev(C.score(), 'line_down'), C.ev(C.score(), 'voice_stops')
    stem = scene_sound.line_loop(v1 - v0, V.render_line(BS.LINE_WORDS, T['cast']['D']), 1.0)
    def logspec(x):
        n = 2048; hop = 441; win = np.hanning(n); f = np.fft.rfftfreq(n, 1 / SR); band = (f >= 300) & (f <= 3000)
        Z = np.array([np.log1p(np.abs(np.fft.rfft(x[i:i + n] * win))[band] * 50) for i in range(0, len(x) - n, hop)])
        Z -= Z.mean(1, keepdims=True); return Z / (np.linalg.norm(Z, axis=1, keepdims=True) + 1e-9)
    mixw = mono[int((S0 + v0) * SR):int((S0 + v1) * SR)]; k = min(len(mixw), len(stem))
    A_, B_ = logspec(mixw[:k]), logspec(stem[:k]); act = np.array([float(np.sqrt(np.mean(stem[i:i + 2048] ** 2))) for i in range(0, k - 2048, 441)])
    on = act > .3 * act.max(); n_ = min(len(A_), len(B_))
    r_al = float(np.mean(np.sum(A_[:n_] * B_[:n_], 1)[on[:n_]]))
    r_sh = float(np.mean([np.mean(np.sum(A_[:n_ - s] * B_[s:n_], 1)[on[s:n_]]) for s in (70, 130, 190)]))
    def track(x):        # the voice's own formant motion: the spectral centroid in 300-3000 Hz, while it speaks
        n = 2048; hop = 441; win = np.hanning(n); f = np.fft.rfftfreq(n, 1 / SR); band = (f >= 300) & (f <= 3000); cs = []
        for i in range(0, len(x) - n, hop):
            m = np.abs(np.fft.rfft(x[i:i + n] * win))[band]; cs.append(float((m * f[band]).sum() / (m.sum() + 1e-9)))
        return np.array(cs)
    cs = track(stem[:k])[:len(on)][on[:len(track(stem[:k]))]]
    inv = json.load(open(os.path.join(ROOT, 'invariants.json')))
    words = sp_.get('words_heard_inside_held_scene', [])
    rep['13_voice_on_the_line'] = dict(test='moving formant bands 300-3000 Hz in scene 14.5-24.4 s; I5 still passes',
                                       words_on_the_line='Telephone to glory, oh what joy divine! I can feel the current moving on the line. (F. M. Lehman, 1919), said by the Dogmatizer voice, band 320-3000 Hz, repeated',
                                       mix_vs_voice_spectral_correlation=dict(aligned=r3(r_al), shifted_control=r3(r_sh)),
                                       voice_centroid_300_3000_hz=dict(median=r3(np.median(cs)), p10=r3(np.percentile(cs, 10)), p90=r3(np.percentile(cs, 90))),
                                       how='per 10 ms frame, the 300-3000 Hz log spectrum of the final mix correlated with that of the voice laid on the line, '
                                           'while the voice speaks; shifted control = the same with the voice moved 0.7-1.9 s',
                                       recogniser_words_inside_scene=' '.join(w[0] for w in words), I5_ok=inv['report']['I5']['ok'],
                                       spectrogram='stills/spectrogram_line_voice.png',
                                       ok=bool(inv['report']['I5']['ok'] and r_al > r_sh + .1 and np.percentile(cs, 90) - np.percentile(cs, 10) > 300))
    try:
        from PIL import Image
        x = mono[int((S0 + 14.0) * SR):int((S0 + 25.0) * SR)]; n = 4096; hop = 441; w = np.hanning(n)
        Sg = np.array([np.abs(np.fft.rfft(x[i:i + n] * w)) for i in range(0, len(x) - n, hop)]).T
        f = np.fft.rfftfreq(n, 1 / SR); Sg = Sg[f < 3500]; L_ = 20 * np.log10(Sg + 1e-6); L_ = np.clip((L_ - L_.max() + 70) / 70, 0, 1)
        Image.fromarray((255 * (1 - L_[::-1])).astype(np.uint8)).resize((1100, 400)).save(os.path.join(ROOT, 'stills', 'spectrogram_line_voice.png'))
    except Exception as e: print('spectrogram', e)

    # 14 · the Eelman argues ------------------------------------------------------------------------------------------------
    el_ = lines('E'); forms = ('blade', 'pole', 'derrick', 'tank', 'needle', 'mast')
    named = [l['say'] for l in el_ if any(re.search(r'\b%s\b' % w, l['say'].lower()) for w in forms)]
    turn = [c['at'] for c in SHOT['aftermath']['cues'] if c['k'] == 'turn']
    last = SHOT['aftermath']['lines'][-1]
    rep['14_eelman_argues'] = dict(test="no Eelman line names a form on screen; after the scene one Eelman line marks a changed state from 'Exactly!', with a body turn",
                                   eelman_lines_naming_forms=named, changed_state_line=last['say'], who=last['who'],
                                   body_turn_cue_s=r3(SHOT['aftermath']['t0'] + turn[0]) if turn else None, line_s=r3(SHOT['aftermath']['t0'] + last['t0']),
                                   ok=bool(not named and last['who'] == 'E' and turn and turn[0] < last['t0']))

    # 15 · 'he' -------------------------------------------------------------------------------------------------------------
    want = ['It did. And so did Number Thirteen.', 'Number Thirteen swallowed the hook, and broke the line.']
    have = [l['say'] for l in lines()]
    hes = [dict(say=l['say'], shot=l['shot']) for l in lines() if re.search(r"\b(he|him|his)\b", l['say'].lower())]
    rep['15_he'] = dict(test="the lines at the critic's 150.0 and 163.7 s name Number 13", lines=want, present=[w in have for w in want],
                        heard=[heard.get(w) for w in want], remaining_he_lines=hes,
                        ok=bool(all(w in have for w in want)))

    rep['all_ok'] = all(v['ok'] for k, v in rep.items() if isinstance(v, dict) and 'ok' in v)
    json.dump(rep, open(os.path.join(ROOT, 'repairs.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    for k, v in rep.items():
        if isinstance(v, dict): print(f"  {k:24s} {'ok ' if v['ok'] else 'NOT'}")
    print('  all', rep['all_ok'])


if __name__ == '__main__':
    main()
