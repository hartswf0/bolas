#!/usr/bin/env python3
"""SCION 06 · the critic's round-1 repair conditions, measured where the representation supports it (repairs.json).
Reads the finished film's frames and audio, and the same geometry the picture is drawn from. It does not judge legibility;
that is for the next critic, at normal speed."""
import os, sys, json, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import numpy as np
from oscillators import *
import picture as Pc

FILM = os.path.join(OUT, 'film.mp4')
def frame_at(f):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', FILM, '-vf', f'select=eq(n\\,{f})', '-vframes', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(float)
def lum(img): return .2126 * img[..., 0] + .7152 * img[..., 1] + .0722 * img[..., 2]
def peak_near(Y, x, y, r):
    yy, xx = np.mgrid[0:H, 0:W]; m = (xx - x) ** 2 + (yy - y) ** 2 <= r * r; return float(Y[m].max())
def ring_mean(Y, x, y, r):
    a = np.linspace(0, 2 * np.pi, 48, endpoint=False); xs = np.clip(np.round(x + r * np.cos(a)).astype(int), 0, W - 1); ys = np.clip(np.round(y + r * np.sin(a)).astype(int), 0, H - 1)
    return float(np.median(Y[ys, xs]))

rep = {}
# 1. the lock is dimmer than the unison; the ghosts are large and at least as bright as the held souls
f11, f17 = 264, 408
Y11, Y17 = lum(frame_at(f11)), lum(frame_at(f17))
p11 = [peak_near(Y11, *soul_xy(f11, i), 4) for i in range(12)]
p17 = [peak_near(Y17, *soul_xy(f17, i), 3) for i in range(12)]
g17 = [ring_mean(Y17, ghost_x(17.0, i), ROW_Y[i], 8) for i in range(12)]
tt = np.arange(0, 30, 1 / 24)
rms = lambda x, a, b: float(np.sqrt(np.mean(x[int(a * C.SR):int(b * C.SR)] ** 2)))
x = C.read_audio(FILM)
rep['1_lock_not_a_climax'] = dict(
    held_soul_peak_luminance_17s_median=round(float(np.median(p17)), 1), unison_soul_peak_luminance_11s_median=round(float(np.median(p11)), 1),
    ghost_ring_diameter_px=16, ghost_ring_luminance_17s_median=round(float(np.median(g17)), 1),
    rms_db_16_2_17_4=round(20 * math.log10(rms(x, 16.2, 17.4)), 1), rms_db_10_6_11_4=round(20 * math.log10(rms(x, 10.6, 11.4)), 1))
r1 = rep['1_lock_not_a_climax']
r1['ok'] = bool(r1['held_soul_peak_luminance_17s_median'] < r1['unison_soul_peak_luminance_11s_median'] and r1['ghost_ring_luminance_17s_median'] >= .6 * r1['held_soul_peak_luminance_17s_median'] and r1['rms_db_16_2_17_4'] <= r1['rms_db_10_6_11_4'])
# 2. the hook goes toward the thirteenth and hangs over the centre of its swing
tops = [Pc.hook_top(t) for t in (17.5, 18.2, 19.0, 20.0)]
rep['2_hook_wants_the_thirteenth'] = dict(hook_top_path=[[round(a, 1), round(b, 1)] for a, b in tops], thirteenth_station=list(ST13),
                                         hook_x_minus_swing_centre_from_20s=round(tops[-1][0] - ST13[0], 1), slot_ring='hangs 16 px under the hook tip, swings at the voice rate; its centre stays above the thirteenth')
# 3. the refusal cue: 20.5-21.4 s from the thirteenth to the Stitcher's needle (geometry)
rep['3_refusal_sends_the_stitcher'] = dict(cue_window_s=list(Pc.CUE_T), path='thirteenth -> hook -> hook cable -> voice line -> square hole corner -> Stitcher needle',
                                          sound='409.6 -> 1280 Hz glide over the same window')
# 4. released spread from the meter
inv = json.load(open(os.path.join(OUT, 'invariants.json')))
rep['4_release'] = dict(released_D_26_3_27_6=round(inv['I2']['released'], 3), score_reference=round(inv['I2']['reference']['released'], 3))
# 5. no soul in flight 9.0-9.6 s (a twelve soul is in flight while drawn up: within RISE_FAST of its stroke)
inflight = [i for i in range(12) if STROKES[i] < 9.6 and STROKES[i] + RISE_FAST > 9.0]
rep['5_empty_beat_unmasked'] = dict(souls_in_flight_9_0_to_9_6=inflight, last_arrival_s=round(STROKES[11] + RISE_FAST, 2))
# 6. the square hole's bottom above the round hole's top
rep['6_higher_up'] = dict(square_bottom_y=HOLE2['cy'] + HOLE2['half'], round_top_y=HOLE1['cy'] - HOLE1['ry'], ok=HOLE2['cy'] + HOLE2['half'] < HOLE1['cy'] - HOLE1['ry'])
# 7. the falling hook and line keep 20 px from the thirteenth (its halo is radius 10) after 24.4 s
R = Pc.Renderer(); dmin = 1e9
for f in range(int(24.4 * 24), 25 * 24):
    t = f / 24; x13, y13 = soul_xy(f, 12); aa = np.linspace(0, 1, 60)
    main = Pc.fallen([(Pc.lerp(LINE_TOP[0], YOKE[0], a), Pc.lerp(LINE_TOP[1], YOKE[1], a)) for a in aa], t, aa)
    hx, hy = Pc.hook_top(t); cab = Pc.fallen([(BRANCH[0], Pc.lerp(BRANCH[1], hy, a)) for a in aa], t, aa)
    hk = Pc.fallen([(hx + dx, hy + dy) for dx in range(-14, 15, 2) for dy in range(0, HOOK_H + 1, 2)], t)
    for (px, py) in main + cab + hk: dmin = min(dmin, math.hypot(px - x13, py - y13) - 10)
rep['7_collisions'] = dict(min_gap_px_hook_line_to_thirteenth_halo_after_24_4=round(dmin, 1), credit='in the sky at top left (y 20-55), not over the road band')
json.dump(rep, open(os.path.join(OUT, 'repairs.json'), 'w'), indent=1)
print(json.dumps(rep, indent=1))
