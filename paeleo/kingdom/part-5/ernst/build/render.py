#!/usr/bin/env python3
"""Kingdom V · Ernst. Rebuild everything:  python3 build/render.py

  1. build_sound.py      the voices, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: the cards, the passages (lib/shots.py), the held scene
                         (lib/scene.py, film frames f0..f0+719 = score frames 0..719); the running caption on the panel
                         edge; rendered in 12 segments on 4 worker processes, joined, muxed with the sound -> film.mp4
  3. measurement         the Kingdom V Meter (part-5/tools/meter.py) on the held scene's 720 label masks (at half size;
                         the label rows under the caption strip zeroed), sound_report on the scene's audio cut from the
                         final film (ffmpeg -ss <start> -t 30), the frame count by ffprobe -> invariants.json;
                         the speech and casting gates (speech.py) -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py), checks.json (check.py)
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/;  --no-sound  reuse the timing and the sound."""
import os, sys, json, subprocess, time, math, shutil
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS5 = os.path.abspath(os.path.join(ROOT, '..', 'tools'))
TOOLS = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), TOOLS5, TOOLS]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 27
lab_shape = (540, 960)

# the held scene's caption: part-5/EKPHRASIS.txt, sentence by sentence, at its events (score seconds)
EKPHRASIS = [
    (0.0, 1.0, 'Twelve iron stoves stand in a row on the hill, each with a face in its firebox door.'),
    (1.0, 2.0, 'A line runs to them out of the ground, and the pump above the well nods once a second.'),
    (2.0, 3.4, 'A breath after every nod the fires flare, all together, and the faces brighten.'),
    (3.4, 8.4, 'Only the seventh stove burns on its own time: someone feeds it by hand, a stick now and then.'),
    (12.0, 14.0, 'The gauge climbs.'),
    (14.0, 15.1, 'The Blowout Preventer does exactly what it was built to do.'),
    (15.2, 17.6, 'Its rams close in five blows, and the line is shut.'),
    (17.6, 17.95, 'The pump stops. The flow stops.'),
    (18.0, 20.1, 'One by one, from the far end, the fires on the line go out, and the faces in the doors go dark.'),
    (20.15, 21.9, 'The seventh stove keeps burning. Another stick goes in.'),
    (22.0, 25.2, 'Away from the preventer, where nobody built anything, the ground goes black.'),
    (27.0, 28.0, 'It spreads.'),
]
EKPHRASIS.sort(key=lambda e: e[0])

END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Part V · The Stoves · 2007 – 2013'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia."),
     ('body', 'The Stoves, the eelMobile, the Blowout Preventers, the Bateman 5000 and 55 Furnaces, their names and their'),
     ('body', 'mythology are his. This film is a proposal for an adaptation: the line, the pump, the seventh stove, the driver'),
     ('body', 'of car 7 and the law of the fires are the film\'s. It does not show his sculptures and is not endorsed by him.'), ('body', ''),
     ('body', 'In April 2010 a well blew out under a drilling rig in the Gulf of Mexico; eleven people on the rig were killed.'),
     ('body', 'The radio\'s words are the film\'s own, a plain statement of that fact.'), ('body', ''),
     ('head', 'Voices (Kokoro-82M, Apache-2.0)'),
     ('small', 'The Meteorite Vulture: am_adam, slowed two semitones  ·  The Eelman: am_puck  ·  A radio: af_river'),
     ('small', 'The stoves: af_heart, am_eric, bf_emma, am_fenrir, af_bella, bm_daniel, bm_george (Seven), af_sarah,'),
     ('small', 'am_liam, bf_isabella, bm_fable, af_nicole  ·  Furnace Fifty-Five: af_kore'), ('body', ''),
     ('head', 'The held scene'), ('small', 'Kingdom V · The Blowout Preventer · score and ekphrasis, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ('small', "Perry & Co., Oriental Stove Works, Albany: illustrated stove catalogue, 1868: the stoves"),
     ('small', 'J. C. Lavater, Essays on Physiognomy, vol. 2, London 1789: the faces in the doors'),
     ('small', "A. Ganot, Introductory Course of Natural Philosophy, New York 1881: the beam engine, the hydraulic press,"),
     ('small', 'the workman at its lever (the driver of car 7), the projecting microscope (the Bateman 5000)'),
     ('small', 'Gustave Doré, The Doré Bible Gallery: the skies, the plain, and the flames of The Fiery Furnace'),
     ('small', 'W. Yarrell, A History of British Fishes (1836): the Conger  ·  A History of British Birds (1843): the Vulture'),
     ('small', 'J. C. Lavater, 1789: the Eelman\'s shade'),
     ('body', ''), ('head', 'Music'),
     ('small', 'John Henry  ·  Georgia Railroad  ·  Gid Tanner and Riley Puckett, Columbia, 1924'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('small', "The rest is the stoves' own draught, roar and iron, synthesised"),
     ('body', ''), ('head', 'Archive film (Library of Congress, via the Internet Archive; public domain)'),
     ('small', 'Parade of Marines, U.S. cruiser Brooklyn, 1898  ·  Gun drill by naval cadets at Newport Training School, 1900'),
     ('small', 'Market Street before parade, San Francisco, 1903'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION 03 · Max Ernst · one paper, one ink, hand-laid washes · Python, NumPy, SciPy, Pillow, ffmpeg'),
     ('small', 'Sources, licences and every transformation: sources.json')],
]


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


_STATE = {}


def state():
    if not _STATE:
        import caption as CP, shots as SH, scene as SN, world as Wd, card as CD
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s['shot'] not in ('card5', 'card6', 'end') and s.get('lines'): caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        _STATE.update(T=T, caps=caps, SH=SH, SN=SN, Wd=Wd, CD=CD, CP=CP)
    return _STATE


def shot_of(f):
    T = state()['T']
    for s in T['shots']:
        if s['f0'] <= f < s['f0'] + s['nf']: return s
    return T['shots'][-1]


def to_rgb(Wd, r):
    if isinstance(r[0], str):          # a dissolve: ('mix', a, b, u)
        _, a, b, u = r
        ra = Wd.to_rgb5(*a); rb = Wd.to_rgb5(*b)
        return (ra.astype(np.float32) * (1 - u) + rb.astype(np.float32) * u).astype(np.uint8)
    P, night, inks, glow = r
    return Wd.to_rgb5(P, night, inks, glow)


def picture(f):
    """frame f of the film -> (RGB uint8 540x960x3, label mask for the held scene or None)"""
    st = state(); SH, SN, Wd, CD = st['SH'], st['SN'], st['Wd'], st['CD']
    s = shot_of(f); name = s['shot']; t = (f - s['f0']) / FPS; d = s['nf'] / FPS
    lab = None
    if name == 'card5':
        return CD.card('V', 'THE STOVES', '2007 – 2013', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'card6':
        return CD.card('VI', 'THE BATTLE OF DRUID HILL', '2014', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        return CD.end_card(END_PAGES[k], t - k * half, half), None
    if name == 'scene':
        P, inks, glow, lab = SN.frame(f - s['f0'])
        Wd.plate_edge(P)
        rgb = Wd.to_rgb5(P, .3, inks, glow)
    else:
        r = SH.SHOTS[name](s, t)
        if not isinstance(r[0], str): Wd.plate_edge(r[0])
        rgb = to_rgb(Wd, r)
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ parallel render
def still_times(s):
    L = s.get('lines', []); C = {c['k']: c for c in s.get('cues', [])}; n = s['shot']
    mid = lambda i: (L[i]['t0'] + L[i]['t1']) / 2
    if n in ('card5', 'card6'): return [3.4]
    if n == 'bus': return [C['bottle']['at'] - .3, mid(1), mid(2), mid(4)]
    if n == 'stoves': return [mid(3), mid(11) + .3, mid(13), mid(14), mid(17), mid(18)]
    if n == 'driver': return [mid(0), mid(2), mid(3), C['stick']['at'] - .2, mid(6)]
    if n == 'y2010': return [mid(0), (C['build']['at'] + C['build']['to']) / 2, mid(3), mid(4)]
    if n == 'scene': return [1.4, 8.3, 14.3, 16.5, 18.7, 21.5, 25.4, 29.5]
    if n == 'aftermath': return [mid(1), mid(3), mid(5), mid(7), mid(9)]
    if n == 'bateman': return [mid(0), C['film']['at'] + 3.0, mid(3), mid(4)]
    if n == 'furnaces': return [3.0, L[0]['t0'] + .3]
    if n == 'end': return [3.0, 11.0]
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
    import meter as M5
    T = state()['T']; sc0 = T['scene_start_frame']
    out = os.path.join(TMP, f'seg_{k:02d}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(CRF), '-tune', 'grain', '-pix_fmt', 'yuv420p', '-g', '48', out],
                         stdin=subprocess.PIPE)
    sf = still_frames(T); t0 = time.time(); boxes = {}
    meter = M5.Meter(None); SH = state()['SH']
    for f in range(a, b):
        rgb, lab = picture(f)
        if SH.A.LAST: boxes[f] = dict(SH.A.LAST)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720: meter.frame(f - sc0, lab[::2, ::2])
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=84)
    p.stdin.close(); p.wait()
    return k, out, meter.rows, boxes, time.time() - t0


def render_film(workers=4, nseg=12):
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
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '44100',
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


def loudness(film):
    """integrated loudness and true peak of the final film's audio, by ffmpeg's ebur128 filter (peak=true)"""
    r = subprocess.run(['ffmpeg', '-nostats', '-i', film, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    import re
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)); TP = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1))
    return dict(integrated_lufs=I, true_peak_dbtp=TP, ok=(-19.0 <= I <= -15.0) and TP <= -1.0, how='ffmpeg ebur128=peak=true on film.mp4')


def measure(film, rows):
    import meter as M5
    T = timing(); sc = M5.score(); s0 = T['scene_start_s']
    m = M5.Meter(sc); m.rows = rows
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = M5.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe_frames(film)
    n = int(v['nb_read_frames'])
    inv = dict(film='film.mp4', scene='Kingdom V · The Blowout Preventer (held: score frames 0-719)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'],
               duration_s=T['frames'] / FPS, video=v, audio=a, size_bytes=int(fmt['size']), size_ok=int(fmt['size']) < 45 * 1024 * 1024,
               loudness=loudness(film),
               how=('Meter.frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames only (part-5/tools/meter.py), label rows '
                    'under the running caption zeroed; sound_report on ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1)
    return inv


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Part V · The Stoves (2007-2013)', 'Full dialogue, with speakers and film times.', '']
    for s in T['shots']:
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE HELD SCENE (Kingdom V score, 720 frames from film frame {s['f0']}; no dialogue; the caption strip carries the ekphrasis)", '']
            continue
        if s['shot'] in ('card5', 'card6', 'end'):
            out += [f"[{s['t0']:6.2f} s]  [{ {'card5': 'CARD: V · THE STOVES · 2007-2013', 'card6': 'CARD: VI · THE BATTLE OF DRUID HILL · 2014', 'end': 'END CARDS'}[s['shot']] }]", '']
            continue
        for ln in s.get('lines', []):
            out.append(f"[{s['t0'] + ln['t0']:6.2f} s]  {T['cast'][ln['who']]['name'].upper()}: {ln['say']}")
        if s.get('lines'): out.append('')
    open(os.path.join(ROOT, 'narration.txt'), 'w').write('\n'.join(out) + '\n')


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
    print('  frames', inv['frames_counted'], 'of', inv['frames_expected'], ' all_ok', inv['report']['all_ok'], ' size', inv['size_bytes'],
          ' loudness', inv['loudness'], flush=True)
    import common as C
    C.contact(os.path.join(ROOT, 'stills'), os.path.join(ROOT, 'stills', 'contact.jpg'), cols=6)
    narration()
    subprocess.run([sys.executable, os.path.join(HERE, 'speech.py'), film], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'ledger.py')], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'check.py')], check=True)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
