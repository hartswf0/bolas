#!/usr/bin/env python3
"""Kingdom Prologue · Ernst. Rebuild everything:  python3 build/render.py   (after Part IV's render.py, rewritten)

  1. build_sound.py      the narrator, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: card PROLOGUE, the sheet passage (night, the rise, the table:
                         lib/shots.py), the held scene (lib/scene.py, frames f0..f0+719 = score frames 0..719), the river
                         passage (Fig. 2, the plan), the interlude, card I, the end; the running caption on the panel
                         edge; rendered in segments (1 worker by default, at most 2, under nice -n 5), joined, muxed
  3. measurement         the Prologue meter (part-0/tools/meter.py) on the held scene's 720 frames only (label rows under
                         the caption zeroed), sound_report on the scene's audio cut from the final film (ffmpeg -ss
                         <start> -t 30), the frame count by ffprobe, loudness and true peak by ffmpeg's ebur128 on the
                         film -> invariants.json; the speech gate and the narrator's measures (speech.py) -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py), checks.json (check.py)
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/;  --no-sound  reuse the timing;
         --workers N (1 or 2)."""
import os, sys, json, subprocess, time, math, shutil
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))
TOOLS0 = os.path.abspath(os.path.join(ROOT, '..', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), TOOLS, TOOLS0]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 24
WORKERS = 1                    # four cores shared with three other builds: one worker (at most two)
SERIES = 'THE MECHANICAL RIVERFRONT KINGDOM'

# the held scene's caption: the Prologue ekphrasis (part-0/EKPHRASIS.txt), sentence by sentence, at the score's events.
# Its fourth paragraph (the traffic) is told where the traffic happens, between the widenings, not after them.
EKPHRASIS = [
    (0.0, 0.9, 'A survey sheet.'),
    (0.9, 5.7, 'A pen draws a hill as numbers: one ring of contour, then another inside it, climbing, six rings, and at the top a dot and a number, 997.'),
    (6.2, 7.6, 'Below the hill a dotted trail appears, a path for feet.'),
    (8.2, 8.9, 'The trail becomes a road.'),
    (8.9, 10.2, 'A blow, and the road is wider; the lowest ring is still whole.'),
    (10.2, 12.4, 'Along the road things begin to pass, one, then more, then more, then nose to tail.'),
    (12.9, 13.7, 'Another blow, wider.'),
    (13.8, 15.4, 'The hum of them rises with every widening.'),
    (16.9, 18.8, 'Another, and the road bites into the foot of the hill: the lowest ring is cut.'),
    (20.9, 22.4, 'A fourth, and the cut climbs; the second ring is cut too.'),
    (22.5, 23.3, 'The top does not move.'),
    (23.3, 24.2, '997 stays where it was.'),
    (24.5, 26.2, "Last, a surveyor's straight line is drawn across the hill and staked."),
    (26.3, 27.2, 'The hill is a lot now.'),
    (27.3, 28.3, 'The river runs below it.'),
]

END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Prologue · The Found Earthwork · 1845 – 1984'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia."),
     ('body', 'The sculptures, their names and their mythology are his. This film is a proposal for an adaptation:'),
     ('body', 'it is not his work, it does not show his sculptures, and it is not endorsed by him.'),
     ('small', 'The hill, the trail, the road, the survey and its numbers are this film\'s own: no real plat or place is shown.'), ('body', ''),
     ('head', 'Voice (Kokoro-82M, Apache-2.0)'),
     ('small', 'The Meteorite Vulture, before it fell: am_liam'), ('body', ''),
     ('head', 'The held scene'), ('small', 'Kingdom Prologue · The found earthwork · score by SCION, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ('small', 'W. & L. E. Gurley, A Manual of the Principal Instruments, Troy 1884: transit, level, rod, chain, pen'),
     ('small', "H. Gray, Anatomy, Descriptive and Surgical, London 1860: the section of the skin, as the cut bank"),
     ('small', 'R. S. Luqueer & Co., Illustrated Catalogue, New York [1890]: horse, wagon'),
     ('small', "I. D. Ware, The Coach-Makers' Illustrated Hand-Book, Philadelphia 1875: the coach"),
     ('small', 'G. D. Hiscox, Horseless Vehicles, New York 1900: trap, runabout'),
     ('small', 'G. Doré, The Doré Bible Gallery, Philadelphia [1890?]: the night sky, the plain; The Rime of the Ancient Mariner: the sea'),
     ('body', ''), ('head', 'Music'),
     ('small', 'Georgia Railroad  ·  Gid Tanner and Riley Puckett, Columbia, 1924: a few bars, far off, when the road first carries traffic'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('body', ''), ('head', 'Archive film'),
     ('small', 'Welding the Big Ring · Steam Hammer'),
     ('small', 'G. W. Bitzer for American Mutoscope & Biograph, Westinghouse Works, Pittsburgh, 1904'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION · Max Ernst · one paper, one ink, the clay\'s red and the star\'s patina · Python, NumPy, SciPy, Pillow, ffmpeg'),
     ('small', 'Sources, licences and every transformation: sources.json')],
]

# the interlude's archive film: (clip, start in the interlude s, length s or None = to the shrink, label, offset in clip s)
INTERLUDE_CLIPS = [('big_ring_sledge', 0.0, 6.0, 'Westinghouse Works, Pittsburgh · 1904', 1.6),
                   ('steam_hammer', 6.0, None, 'Westinghouse Works, Pittsburgh · 1904', 1.7)]

_STATE = {}


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


def night_inner(t, t_on):
    """inside the interlude's square: Fig. 2 at night, the river running nose to tail under the hill, the star over it"""
    import shots as SH, world as Wd
    u = min(1.0, (t - t_on) / 5.0); u = u * u * (3 - 2 * u)
    rect = fit(SH.lerp_rect(SH.SECTION_CAMS['section'], SH.rect_of(440, 250, 1.12), u))
    P, night, rust, tints = SH.section_frame(rect, t + 40.0, night=.42, key=False)     # no key: the year sits on the sky
    Wd.plate_edge(P)
    return Wd.to_rgb(P, night, rust, tints).astype(np.float32)


def state():
    if not _STATE:
        import caption as CP, interlude as IL, shots as SH, scene as SN, world as Wd, card as CD
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s.get('lines'): caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        il = [s for s in T['shots'] if s['shot'] == 'interlude'][0]
        cu = {c['k']: c for c in il['cues']}
        inter = IL.Interlude([IL.Clip(k, a, (cu['shrink']['at'] - a) if d is None else d, lab, off) for k, a, d, lab, off in INTERLUDE_CLIPS],
                             (1984, 1989, cu['years']['at'], cu['years']['to']), shrink=(cu['shrink']['at'], cu['shrink']['to']),
                             switch_at=cu['night']['at'], inner=night_inner)
        _STATE.update(T=T, caps=caps, inter=inter, SH=SH, SN=SN, Wd=Wd, CD=CD, CP=CP)
    return _STATE


def shot_of(f):
    T = state()['T']
    for s in T['shots']:
        if s['f0'] <= f < s['f0'] + s['nf']: return s
    return T['shots'][-1]


def cuts(s):
    out = [(0.0, s.get('cam0'))]
    for ln in s.get('lines', []):
        if ln.get('cam'): out.append((ln['t0'] - .2, ln['cam']))
    return out


def cam_at(s, t):
    cur = s.get('cam0')
    for a, c in cuts(s):
        if a > t: break
        cur = c
    return cur


def ease(a, b, t):
    u = min(1.0, max(0.0, (t - a) / max(1e-3, b - a))); return u * u * (3 - 2 * u)


def fit(r):
    """a camera rectangle moved (and if need be shrunk, at 16:9) to lie inside the 960 x 540 world"""
    w, h = r[2] - r[0], r[3] - r[1]
    if w > 960 or h > 540: k = min(960 / w, 540 / h); w, h = w * k, h * k
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
    cx = min(960 - w / 2, max(w / 2, cx)); cy = min(540 - h / 2, max(h / 2, cy))
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def setup_start(s, t):
    return max([x for x, c in cuts(s) if x <= t] or [0.0])


def sheet_shot(s, t):
    SH = state()['SH']; cam = cam_at(s, t); C = {c['k']: c for c in s['cues']}
    if cam in ('sky', 'rise'):
        a = setup_start(s, t); z = 1 + .012 * (t - a)                  # a slow drift in, on the night plate
        r = SH.NIGHT_CAMS[cam]; cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2
        w, h = (r[2] - r[0]) / z, (r[3] - r[1]) / z
        return SH.night_frame(fit((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)), t)
    # the table: the instruments, the blank sheet, then the push into the sheet and the pen coming to its first ring
    u = ease(C['push']['at'], C['push']['to'], t)
    rect = SH.lerp_rect((0.0, 0.0, 960.0, 540.0), SH.SHEET_RECT, u)
    pu = ease(C['pen']['at'], C['pen']['to'], t)
    return SH.table_frame(rect, t, SH.table_pen(pu) if t >= C['pen']['at'] else None)


def river_shot(s, t):
    SH = state()['SH']; cam = cam_at(s, t); C = {c['k']: c for c in s['cues']}
    if cam == 'plan':
        marks = []
        for w, k in enumerate(('contour', 'edge', 'lot')):
            a, b = C[k]['at'], C[k]['to']
            al = ease(a, a + .25, t) * (1 - .55 * ease(b, b + .6, t))      # re-inked while named, then kept lighter
            marks.append((w, al))
        return SH.plan_frame(t, marks)
    r = SH.SECTION_CAMS[cam]
    a = setup_start(s, t); z = 1 + .012 * (t - a)                      # each setup drifts in a little
    cx, cy = (r[0] + r[2]) / 2, (r[1] + r[3]) / 2; w, h = (r[2] - r[0]) / z, (r[3] - r[1]) / z
    return SH.section_frame(fit((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)), t, key=cam == 'section')   # the key only in the wide plate


def picture(f):
    """frame f of the film -> (RGB uint8 540x960x3, label mask for the held scene or None)"""
    st = state(); SH, SN, Wd, CD = st['SH'], st['SN'], st['Wd'], st['CD']
    s = shot_of(f); name = s['shot']; t = (f - s['f0']) / FPS; d = s['nf'] / FPS
    lab = None
    if name == 'card0':
        return CD.card('PROLOGUE', 'THE FOUND EARTHWORK', '1845 – 1984', SERIES, t, d), None
    if name == 'card1':
        return CD.card('I', 'ADAM', '1989', SERIES, t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        return CD.end_card(END_PAGES[k], t - k * half, half), None
    if name == 'interlude':
        rgb = st['inter'].frame(t, d)
    else:
        if name == 'scene':
            P, lab, tints = SN.frame(f - s['f0']); night, rust = 0.0, None
        elif name == 'sheet':
            P, night, rust, tints = sheet_shot(s, t)
        else:
            P, night, rust, tints = river_shot(s, t)
        P = np.array(P, np.float32)
        Wd.plate_edge(P)
        rgb = np.ascontiguousarray(Wd.to_rgb(P, night, rust, tints))
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ render
def still_times(s):
    L = s.get('lines', []); C = {c['k']: c for c in s.get('cues', [])}; n = s['shot']
    mid = lambda i: (L[i]['t0'] + L[i]['t1']) / 2
    if n == 'card0': return [3.0]
    if n == 'sheet': return [mid(0), mid(1), L[2]['t0'] + .5, C['pen']['at'] + .4, C['push']['to'] - .4]
    if n == 'scene': return [0.5, 3.0, 5.9, 7.0, 9.3, 12.0, 15.0, 18.0, 22.0, 25.4, 26.6, 29.5]
    if n == 'river': return [mid(0), mid(1), C['contour']['at'] + .6, C['edge']['at'] + .6, C['lot']['at'] + .8, mid(3), mid(4), mid(5)]
    if n == 'interlude': return [2.5, 8.0, 13.2, 17.0]
    if n == 'card1': return [3.0]
    if n == 'end': return [3.0, 9.0]
    return []


def still_frames(T):
    out = {}
    for s in T['shots']:
        for tt in still_times(s):
            out[s['f0'] + min(s['nf'] - 1, int(round(tt * FPS)))] = f"{s['shot']}_{tt:05.2f}s"
    return out


def segment(args):
    k, a, b = args
    from PIL import Image
    T = state()['T']; sc0 = T['scene_start_frame']
    out = os.path.join(TMP, f'seg_{k:02d}.v.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(CRF), '-pix_fmt', 'yuv420p', '-g', '48',
                          '-threads', '1', out], stdin=subprocess.PIPE)
    sf = still_frames(T); t0 = time.time()
    import meter as M0
    meter = M0.Meter(None)
    for f in range(a, b):
        rgb, lab = picture(f)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720: meter.frame(f - sc0, lab[::2, ::2])
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=86)
    p.stdin.close(); p.wait()
    return k, out, meter.rows, time.time() - t0


def render_film(workers=WORKERS, nseg=12):
    T = timing(); N = T['frames']
    sd = os.path.join(ROOT, 'stills'); shutil.rmtree(sd, ignore_errors=True); os.makedirs(sd)
    sc0 = T['scene_start_frame']        # the held scene is one segment: the meter's frame-to-frame state runs unbroken
    bounds = sorted({int(b) for b in np.linspace(0, N, nseg + 1) if not sc0 < b < sc0 + 720} | {sc0, sc0 + 720})
    nseg = len(bounds) - 1
    jobs = [(k, bounds[k], bounds[k + 1]) for k in range(nseg)]
    rows = []; segs = {}
    with Pool(workers) as pool:
        for k, out, r, dt in pool.imap_unordered(segment, jobs):
            segs[k] = out; rows += r; print(f'  segment {k} done in {dt:.0f} s', flush=True)
    lst = os.path.join(TMP, 'segments.txt')
    with open(lst, 'w') as fh:
        for k in range(nseg): fh.write(f"file '{segs[k]}'\n")
    film = os.path.join(ROOT, 'film.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(TMP, 'kingdom.wav'),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-ar', '44100',
                    '-shortest', '-movflags', '+faststart', film], check=True)
    for k in range(nseg): os.remove(segs[k])
    os.remove(lst)
    rows.sort(key=lambda r: r['f'])
    return film, rows


def probe_frames(film):
    o = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries',
                        'stream=nb_read_frames,width,height,r_frame_rate,codec_name', '-of', 'json', film], capture_output=True, check=True).stdout
    v = json.loads(o)['streams'][0]
    a = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=codec_name,channels,sample_rate,duration',
                                   '-of', 'json', film], capture_output=True, check=True).stdout)['streams'][0]
    fmt = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'json', film],
                                    capture_output=True, check=True).stdout)['format']
    return v, a, fmt


def loudness(path):
    """integrated loudness (LUFS) and true peak (dBTP) of a file's audio, by ffmpeg's ebur128 filter"""
    import re
    o = subprocess.run(['ffmpeg', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = o[o.rfind('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)); tp = float(re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', tail).group(1))
    return I, tp


def measure(film, rows):
    import meter as M0
    T = timing(); sc = M0.score(); s0 = T['scene_start_s']
    m = M0.Meter(sc); m.rows = rows
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = M0.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe_frames(film)
    n = int(v['nb_read_frames'])
    I, tp = loudness(film)
    inv = dict(film='film.mp4', scene='Kingdom Prologue · The found earthwork (held: score frames 0-719)',
               meter='part-0/tools/meter.py (unchanged; proved by part-0/tools/meter_check.py)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'],
               duration_s=T['frames'] / FPS, frames_equal_duration_x24=n == round(T['frames'] / FPS * 24),
               video=v, audio=a, size_bytes=int(fmt['size']), size_ok=int(fmt['size']) < 45 * 1024 * 1024,
               loudness=dict(integrated_lufs=I, true_peak_dbtp=tp, lufs_ok=abs(I + 17) <= 2, true_peak_ok=tp <= -1.0,
                             how='ffmpeg -af ebur128=peak=true on film.mp4 (the AAC as delivered)'),
               how=('Meter.frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames only, label rows under the running '
                    'caption zeroed; sound_report on ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    return inv


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Prologue · The Found Earthwork (1845-1984) · SCION Ernst',
                         'Full narration, with film times. One speaker: the Meteorite Vulture, before it fell (a star over the hill).', '']
    for s in T['shots']:
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE HELD SCENE (Kingdom Prologue, the found earthwork; 720 frames; no narration; the caption strip carries the ekphrasis)", '']
            continue
        for ln in s.get('lines', []):
            out.append(f"[{s['t0'] + ln['t0']:6.2f} s]  {T['cast'][ln['who']]['name'].upper()}: {ln['say']}")
        if s.get('lines'): out.append('')
    open(os.path.join(ROOT, 'narration.txt'), 'w').write('\n'.join(out))


def main():
    args = sys.argv[1:]
    if '--probe' in args:
        from PIL import Image
        fs = [int(x) for x in args[args.index('--probe') + 1].split(',')]
        od = os.path.join(TMP, 'probe'); os.makedirs(od, exist_ok=True)
        for f in fs:
            t0 = time.time(); rgb, _ = picture(f); s = shot_of(f)
            Image.fromarray(rgb).save(os.path.join(od, f'f{f:05d}_{s["shot"]}.png')); print(f, s['shot'], f'{time.time() - t0:.2f}s')
        return
    workers = int(args[args.index('--workers') + 1]) if '--workers' in args else WORKERS
    workers = max(1, min(2, workers))
    try: os.nice(5)                               # the shared machine
    except OSError: pass
    t0 = time.time()
    if '--no-sound' not in args:
        subprocess.run([sys.executable, os.path.join(HERE, 'build_sound.py')], check=True)
    print('picture ...', flush=True)
    film, rows = render_film(workers)
    print('measure ...', flush=True)
    inv = measure(film, rows)
    print('  frames', inv['frames_counted'], 'of', inv['frames_expected'], ' all_ok', inv['report']['all_ok'],
          ' LUFS', inv['loudness']['integrated_lufs'], ' TP', inv['loudness']['true_peak_dbtp'], ' size', inv['size_bytes'], flush=True)
    import common as C
    C.contact(os.path.join(ROOT, 'stills'), os.path.join(ROOT, 'stills', 'contact.jpg'), cols=6)
    narration()
    subprocess.run([sys.executable, os.path.join(HERE, 'speech.py'), film], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'ledger.py')], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'check.py')], check=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
