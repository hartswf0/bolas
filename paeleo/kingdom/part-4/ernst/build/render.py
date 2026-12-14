#!/usr/bin/env python3
#!/usr/bin/env python3
"""Kingdom IV · Ernst. Rebuild everything:  python3 build/render.py   (copied from the Part III pilot, rewritten)

  1. build_sound.py      the voices, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: cards IV and V, the shots (lib/shots.py), the held scene
                         (lib/scene.py, frames f0..f0+719 = score frames 0..719), the interlude; the running caption
                         on the panel edge; rendered in parallel segments (4 workers), joined, muxed -> film.mp4
  3. measurement         the Kingdom IV meter (part-4/tools/meter.py) on the held scene's 720 frames only (label rows
                         under the caption zeroed), sound_report on the scene's audio cut from the final film
                         (ffmpeg -ss <start> -t 30), the frame count by ffprobe, loudness and true peak by ffmpeg's
                         ebur128 on the film -> invariants.json; the speech and casting gates (speech.py) -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py)
  5. the series rules    check.py measures the carried-over rules on the final film -> checks.json
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/ (for looking);  --no-sound  reuse the timing."""
import os, sys, json, subprocess, time, math, shutil
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))
TOOLS4 = os.path.abspath(os.path.join(ROOT, '..', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), TOOLS, TOOLS4]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 25
WORKERS = 2                    # the run lead's limit: the machine's 4 cores are shared; run under nice -n 5
lab_shape = (540, 960)

# the held scene's caption: the Kingdom IV ekphrasis (part-4/EKPHRASIS.txt), sentence by sentence, at its events
EKPHRASIS = [
    (0.0, 1.0, 'Behind the house the Superstructure stands in its booms, and inside it the press comes down once a second.'),
    (1.0, 2.0, 'Every blow stamps a number on an idea, and the idea goes up the Terminus and out along the lines.'),
    (2.0, 3.0, 'Below on the river twelve lamps light in the twelve cars, all together, a breath after every blow.'),
    (3.0, 4.0, 'Outside the gate the Super Hoser sprays everyone on the road.'),
    (4.0, 6.0, 'An old man comes up the Sewer Brick Road, one iron cover at a time, with a limp, out of step with the press.'),
    (6.0, 6.8, 'It is Number 13.'), (6.8, 7.6, 'The hose soaks him.'), (8.0, 9.0, 'The gate opens and he goes in.'),
    (9.5, 10.6, 'He holds up something small that nobody sent him.'),
    (11.7, 12.3, 'The press comes down on it and stops short.'), (12.3, 12.8, 'There is no number to stamp.'),
    (12.8, 13.3, 'The blow does not land.'), (13.3, 14.5, 'The press stops, the lamps on the river go dark, and the hose stops.'),
    (14.5, 15.5, 'A red lamp turns and turns.'),
    (17.0, 18.2, 'He takes his idea back and walks out.'),
    (18.2, 20.4, 'He goes down to the river and hands it in at the window of one car.'),
    (20.5, 22.0, 'Its lamp lights by itself, slower, on its own time.'),
    (22.0, 25.0, 'Then the press starts again, and eleven lamps light together again.'), (26.0, 27.0, 'One does not.'),
]

END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Part IV · The Superstructure · 1997 – 2002'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia."),
     ('body', 'The sculptures, their names and their mythology are his. This film is a proposal for an adaptation:'),
     ('body', 'it is not his work, it does not show his sculptures, and it is not endorsed by him.'),
     ('small', 'After his account, paraphrased briefly: the Superstructure, the Super Dogmatizer and its press, the Idea Transmission'),
     ('small', 'Terminus, the Sewer Brick Road, the Super Hoser, the recruits who take over the hose, and the stock-advice example.'),
     ('small', "This film's proposal, not his: the serial-number law, and Number 13 bringing an idea from his porch."), ('body', ''),
     ('head', 'Voices (Kokoro-82M, Apache-2.0)'),
     ('small', 'The Meteorite Vulture: am_liam  ·  The Eelman: am_puck  ·  The Super Dogmatizer: am_michael'),
     ('small', 'The inspectors: am_adam, bm_daniel  ·  Number 13: bm_fable'), ('body', ''),
     ('head', 'The held scene'), ('small', 'Kingdom IV · The idea with no serial number · score by SCION 48, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ("small", "Appletons' Cyclopaedia of Applied Mechanics, New York 1880: traction engine, floating crane, fire engine, stove"),
     ('small', 'T. C. Hansard, Typographia, London 1825: the Columbian press'),
     ('small', 'G. Doré, The Doré Bible Gallery, Philadelphia [1890?]: Amos; the skies and the plain'),
     ('small', 'A. J. Downing, Cottage Residences, New York 1842: the porch  ·  E. Newman, British Moths, 1869: the moth'),
     ('small', 'G. B. Prescott, The Speaking Telephone, New York 1878: the receiver'),
     ('small', 'J. C. Lavater, Essays on Physiognomy, 1789: the shades  ·  W. Yarrell, British Fishes and Birds: eels, vulture'),
     ('body', ''), ('head', 'Music'),
     ('small', 'John Henry  ·  Georgia Railroad  ·  Gid Tanner and Riley Puckett, Columbia, 1924'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('body', ''), ('head', 'Archive film'),
     ('small', 'Open Hearth Furnace / Scrapping a Ship · Ford Motor Company, 1926 · Ford Film Collection, National Archives'),
     ('small', 'Welding the Big Ring · Steam Hammer · G. W. Bitzer for American Mutoscope & Biograph, Westinghouse Works, Pittsburgh, 1904'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION 03 · Max Ernst · one paper, one ink (and the alarm\'s red) · Python, NumPy, SciPy, Pillow, ffmpeg'),
     ('small', 'Sources, licences and every transformation: sources.json')],
]


# the interlude's archive film: (clip in sources/film, start in the interlude s, length s or None = to the end, label, offset in clip s)
INTERLUDE_CLIPS = [('open_hearth', 0.0, 4.4, 'Ford, Dearborn, Michigan · 1926', 0.6),
                   ('big_ring_sledge', 4.4, 3.6, 'Westinghouse Works, Pittsburgh · 1904', 1.6),
                   ('steam_hammer', 8.0, None, 'Westinghouse Works, Pittsburgh · 1904', 1.7)]


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


def state():
    if not _STATE:
        import caption as CP, interlude as IL, shots as SH, scene as SN, world as Wd, card as CD, iron as I_
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s['shot'] not in ('card4', 'card5', 'end') and s.get('lines'): caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        il = [s for s in T['shots'] if s['shot'] == 'interlude'][0]
        cu = {c['k']: c for c in il['cues']}
        inter = IL.Interlude([IL.Clip(k, a, (cu['shrink']['at'] - a) if d is None else d, lab, off) for k, a, d, lab, off in INTERLUDE_CLIPS],
                             (2002, 2007, cu['years']['at'], cu['years']['to']), shrink=(cu['shrink']['at'], cu['shrink']['to']),
                             switch_at=cu['door']['at'], inner=stove_door)
        _STATE.update(T=T, caps=caps, inter=inter, SH=SH, SN=SN, Wd=Wd, CD=CD, CP=CP)
    return _STATE


def stove_door(t, t_on):
    """the interlude's last image, toward Part V: Appletons' stove (1880), and in its iron firebox door a round window
    with a face looking out of it (shade 5, in rust), the fire coming up behind it"""
    import iron as I_, engrave as E, kit as K, frag as F, world as Wd
    from PIL import Image
    u = min(1.0, (t - t_on) / 4.0)
    P = np.ones((540, 960), np.float32)
    P = np.minimum(P, 1 - E.ruled(np.full((540, 960), .9, np.float32), 3.0) * .8)
    k = 1 + .12 * u; st = I_.stove(int(470 * k))
    F.paste(P, st, 480, 505 + 30 * u)
    cx, cy, r = 480 - 122 * k, 340 + 8 * u, 34 * k
    d = np.hypot(E.XX - cx, E.YY - cy)
    door = (np.abs(E.XX - cx) < r * 1.5) & (np.abs(E.YY - cy) < r * 1.25)
    P[door] = 1 - np.maximum(E.hatch(np.full((540, 960), .75, np.float32), 90, 2.6), .3)[door]
    P[d < r] = .97 * (.55 + .45 * u) + .03
    P[np.abs(d - r) < 2.2] = 0.0
    for kk in range(8):
        a = kk * np.pi / 4; P[np.hypot(E.XX - cx - (r + 8) * np.cos(a), E.YY - cy - (r + 8) * np.sin(a)) < 2.2] = .05
    hm = K.shade_mask(5); hh = r * 1.35; hw = hm.shape[1] * hh / hm.shape[0]
    face = np.clip(np.asarray(Image.fromarray(hm).resize((int(hw), int(hh)), Image.LANCZOS)), 0, 1)
    x0, y0 = int(cx - hw / 2), int(cy - hh / 2 + r * .1)
    sl = (slice(y0, y0 + face.shape[0]), slice(x0, x0 + face.shape[1]))
    inside = (d < r - 1)[sl]
    P[sl] = np.where(inside, np.minimum(P[sl], 1 - face * .95), P[sl])
    rust = np.zeros_like(P); rust[sl] = face * inside
    rgb = Wd.to_rgb(P, 0.0, rust).astype(np.float32)
    return rgb


_STATE = {}


def shot_of(f):
    T = state()['T']
    for s in T['shots']:
        if s['f0'] <= f < s['f0'] + s['nf']: return s
    return T['shots'][-1]


def picture(f):
    """frame f of the film -> (RGB uint8 540x960x3, label mask for the held scene or None)"""
    st = state(); SH, SN, Wd, CD = st['SH'], st['SN'], st['Wd'], st['CD']
    s = shot_of(f); name = s['shot']; t = (f - s['f0']) / FPS; d = s['nf'] / FPS
    lab = None
    if name == 'card4':
        return CD.card('IV', 'THE SUPERSTRUCTURE', '1997 – 2002', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'card5':
        return CD.card('V', 'THE STOVES', '2007 – 2013', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        return CD.end_card(END_PAGES[k], t - k * half, half), None
    if name == 'interlude':
        rgb = st['inter'].frame(t, d)
    else:
        if name == 'scene':
            P, lab, rust, tints = SN.frame(f - s['f0']); night = 0.0
        else:
            SH.LAST.clear(); SH.LASTA.clear()
            P, night, rust, tints = SH.SHOTS[name](s, t)
        Wd.plate_edge(P)
        rgb = Wd.to_rgb(P, night, rust, tints)
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ parallel render
def still_times(s):
    """the stills: the story beats, at the times this timing gives them"""
    L = s.get('lines', []); C = {c['k']: c for c in s.get('cues', [])}; n = s['shot']
    mid = lambda i: (L[i]['t0'] + L[i]['t1']) / 2
    if n == 'card4': return [3.0]
    if n == 'building': return [mid(0), mid(1), mid(4), mid(5), mid(8), mid(9)]
    if n == 'road': return [mid(0), mid(2), mid(5), mid(7), L[8]['t1'] + .6]
    if n == 'machine': return [mid(0), mid(2), mid(3), mid(6), mid(8), L[8]['t1'] + .5]
    if n == 'thirteen': return [mid(0), C['moth']['at'] + 1.2, mid(3), mid(6), C['step']['at'] + 1.0]
    if n == 'scene': return [1.0, 4.6, 8.6, 9.6, 10.25, 11.0, 12.0, 14.0, 17.5, 19.0, 20.3, 21.45, 23.3, 27.0]
    if n == 'aftermath': return [mid(0), mid(2), mid(4), mid(6), C['count']['at'] + 2.6, mid(11), s['d'] - 1.0]
    if n == 'interlude': return [2.0, 8.0, 11.6, 16.0]
    if n == 'card5': return [3.0]
    if n == 'end': return [3.0, 9.0]
    return []


def still_frames(T):
    out = {}
    for s in T['shots']:
        for tt in still_times(s):
            if tt is None: continue
            out[s['f0'] + min(s['nf'] - 1, int(round(tt * FPS)))] = f"{s['shot']}_{tt:05.2f}s"
    return out


def segment(args):
    k, a, b = args
    from PIL import Image
    T = state()['T']; sc0 = T['scene_start_frame']
    out = os.path.join(TMP, f'seg_{k:02d}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(CRF), '-pix_fmt', 'yuv420p', '-g', '48', out],
                         stdin=subprocess.PIPE)
    rows = []; sf = still_frames(T); t0 = time.time(); boxes = {}
    import meter as M4
    meter = M4.Meter(None); SH = state()['SH']
    for f in range(a, b):
        rgb, lab = picture(f)
        if SH.LAST: boxes[f] = dict(SH.LAST)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720: meter.frame(f - sc0, lab[::2, ::2])
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=84)
    p.stdin.close(); p.wait()
    return k, out, meter.rows, boxes, time.time() - t0


def render_film(workers=WORKERS, nseg=12):
    T = timing(); N = T['frames']
    sd = os.path.join(ROOT, 'stills'); shutil.rmtree(sd, ignore_errors=True); os.makedirs(sd)
    bounds = np.linspace(0, N, nseg + 1).astype(int)
    jobs = [(k, int(bounds[k]), int(bounds[k + 1])) for k in range(nseg)]
    rows = []; segs = {}; boxes = {}
    with Pool(workers) as pool:
        for k, out, r, bx, dt in pool.imap_unordered(segment, jobs):
            segs[k] = out; rows += r; boxes.update(bx); print(f'  segment {k} done in {dt:.0f} s', flush=True)
    json.dump(boxes, open(os.path.join(TMP, 'boxes.json'), 'w'))
    lst = os.path.join(TMP, 'segments.txt')
    with open(lst, 'w') as fh:
        for k in range(nseg): fh.write(f"file '{segs[k]}'\n")
    film = os.path.join(ROOT, 'film.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(TMP, 'kingdom.wav'),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-ar', '44100',
                    '-movflags', '+faststart', film], check=True)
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
    import meter as M4
    T = timing(); sc = M4.score(); s0 = T['scene_start_s']
    m = M4.Meter(sc); m.rows = rows
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = M4.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe_frames(film)
    n = int(v['nb_read_frames'])
    I, tp = loudness(film)
    inv = dict(film='film.mp4', scene='Kingdom IV · The idea with no serial number (held: score frames 0-719)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'],
               duration_s=T['frames'] / FPS, video=v, audio=a, size_bytes=int(fmt['size']), size_ok=int(fmt['size']) < 45 * 1024 * 1024,
               loudness=dict(integrated_lufs=I, true_peak_dbtp=tp, lufs_ok=abs(I + 17) <= 2, true_peak_ok=tp <= -1.0,
                             how='ffmpeg -af ebur128=peak=true on film.mp4 (the AAC as delivered)'),
               how=('Meter.frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames only, label rows under the running '
                    'caption zeroed; sound_report on ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1)
    return inv


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Part IV · The Superstructure (1997-2002) · SCION 03 Ernst', 'Full dialogue, with speakers and film times.', '']
    for s in T['shots']:
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE HELD SCENE (Kingdom IV, The idea with no serial number; 720 frames; no dialogue; the caption strip carries the ekphrasis)", '']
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
    t0 = time.time()
    if '--no-sound' not in args:
        subprocess.run([sys.executable, os.path.join(HERE, 'build_sound.py')], check=True)
    print('picture ...', flush=True)
    film, rows = render_film()
    print('measure ...', flush=True)
    inv = measure(film, rows)
    print('  frames', inv['frames_counted'], 'of', inv['frames_expected'], ' all_ok', inv['report']['all_ok'], flush=True)
    import common as C
    C.contact(os.path.join(ROOT, 'stills'), os.path.join(ROOT, 'stills', 'contact.jpg'), cols=5)
    narration()
    subprocess.run([sys.executable, os.path.join(HERE, 'speech.py'), film], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'ledger.py')], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'check.py')], check=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
