#!/usr/bin/env python3
"""Kingdom III · Ernst. Rebuild everything:  python3 build/render.py

  1. build_sound.py      the voices, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: cards, the shots (lib/shots.py), the held scene
                         (lib/scene.py, frames f0..f0+719 = score frames 0..719), the interlude; the running caption
                         on the panel edge; rendered in parallel segments, joined, muxed with the sound -> film.mp4
  3. measurement         the PAE-10 Meter on the held scene's 720 frames only (labels under the caption strip zeroed),
                         sound_report on the scene's audio cut from the final film (ffmpeg -ss <start> -t 30), the
                         frame count by ffprobe -> invariants.json; the speech gate (speech.py) -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py)
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/ (for looking);  --no-sound  reuse the timing."""
import os, sys, json, subprocess, time, math, shutil
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), TOOLS]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 20

# the held scene's caption: the PAE-10 ekphrasis, sentence by sentence, at its events (score seconds)
EKPHRASIS = [
    (0.0, 1.0, 'Below the hill the Mechanical River runs: thirteen cars, nose to tail, barely moving.'),
    (1.0, 2.0, 'On the hill stand three iron towers, the Sky Saw, the Control Tower and the Sky Stitcher.'),
    (2.0, 3.0, 'The Saw strikes the sky and opens a hole in it.'),
    (3.0, 8.8, 'At each stroke a soul rises out of a car toward the hole: twelve strokes, twelve souls.'),
    (9.2, 10.4, 'There is no thirteenth stroke; the thirteenth car keeps its soul.'),
    (10.4, 13.4, 'Under the hole the twelve sway, each at its own pace; for one moment they all swing together, and then they drift apart again.'),
    (13.5, 15.8, 'Higher up, a second hole opens, square, and a voice comes down from it on a line.'),
    (16.0, 17.3, 'The twelve fall into step and stay in step.'),
    (17.5, 18.0, 'A hook comes down the line to hoist them, and waits: it wants all thirteen.'),
    (18.0, 19.9, 'The thirteenth soul climbs out of its car, late, swinging its own way, and will not fall into step.'),
    (20.0, 21.4, 'The hook stops above it.'),
    (21.5, 24.4, 'The Sky Stitcher reaches up and sews the square hole shut, five stitches.'),
    (25.0, 27.9, 'The line goes slack and falls; the twelve drift apart, each back to its own swing, and come down to their cars.'),
    (28.0, 28.9, 'The first hole stays open.'),
    (29.0, 29.8, 'The river moves on.'),
]

END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Part III · Faith in Industry · 1996 · pilot'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, Atlanta, Georgia."),
     ('body', 'The sculptures, their names and their mythology are his. This film is a proposal for an adaptation:'),
     ('body', 'it is not his work, it does not show his sculptures, and it is not endorsed by him.'), ('body', ''),
     ('head', 'Quoted from his marker Psychic Unity Manufactured'),
     ('small', "'psychic unity ... manufactured'  ·  'the Bearing of the Burden'  ·  'the Consecration of Commuters'"),
     ('small', "'a conduit between the known and the unknown'"), ('body', ''),
     ('head', 'Voices (Kokoro-82M, Apache-2.0)'),
     ('small', 'The Meteorite Vulture: am_onyx  ·  The Eelman: am_puck  ·  The Super Dogmatizer: am_michael'),
     ('small', "The Dogmatizer's line is from F. M. Lehman's hymn The Royal Telephone (1919)."), ('body', ''),
     ('head', 'The held scene'), ('small', 'PAE-10 · The two holes in the sky · score and ekphrasis, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ('small', 'J. C. Lavater, Essays on Physiognomy, vol. 2, London 1789: the shades'),
     ('small', 'W. Yarrell, A History of British Fishes, vol. 2, 1836: the eels and the weir'),
     ('small', 'W. Yarrell, A History of British Birds, vol. 1, 1843: the Egyptian Vulture'),
     ('small', 'J. T. Henry, The Early and Later History of Petroleum, 1873: the derrick'),
     ('small', "Singer's sewing machine of 1851, wood engraving  ·  Gustave Doré: Paradiso, canto 31; The Rime of the Ancient Mariner"),
     ('body', ''), ('head', 'Music'),
     ('small', 'John Henry  ·  Georgia Railroad  ·  Gid Tanner and Riley Puckett, Columbia, 1924'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('body', ''), ('head', 'Archive film'),
     ('small', 'A Trip Down Market Street, Miles Brothers, San Francisco, 1906'),
     ('small', 'Assembling a Generator · Coil Winding Machines · Panorama of Machine Co. Aisle'),
     ('small', 'G. W. Bitzer for American Mutoscope & Biograph, Westinghouse Works, Pittsburgh, 1904'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION 03 · Max Ernst · one paper, one ink · Python, NumPy, SciPy, Pillow, ffmpeg'),
     ('small', 'Sources, licences and every transformation: sources.json')],
]


# the interlude's archive film: (clip in sources/film, start in the interlude s, length s or None = to the end, label, offset in clip s)
INTERLUDE_CLIPS = [('market_cars', 0.0, 4.0, 'Market Street, San Francisco · 1906', 3.0),
                   ('generator_hook', 4.0, 4.0, 'Westinghouse Works, Pittsburgh · 1904', 1.0),
                   ('coil_winding', 8.0, 4.5, 'Westinghouse Works, Pittsburgh · 1904', 2.0),
                   ('aisle', 12.5, None, 'Westinghouse Machine Co., Pittsburgh · 1904', 2.0)]


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


_STATE = {}


def state():
    if not _STATE:
        import caption as CP, interlude as IL, shots as SH, scene as SN, world as Wd, card as CD
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s['shot'] not in ('card3', 'card4', 'end') and s.get('lines'): caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        il = [s for s in T['shots'] if s['shot'] == 'interlude'][0]
        yr = [c for c in il['cues'] if c['k'] == 'years'][0]
        inter = IL.Interlude([IL.Clip(k, a, (il['d'] - a) if d is None else d, lab, off) for k, a, d, lab, off in INTERLUDE_CLIPS],
                             (1997, 2002, yr['at'], yr['to']))
        _STATE.update(T=T, caps=caps, inter=inter, SH=SH, SN=SN, Wd=Wd, CD=CD, CP=CP)
    return _STATE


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
    if name == 'card3':
        return CD.card('III', 'FAITH IN INDUSTRY', 'JULY 4, 1996', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'card4':
        return CD.card('IV', 'THE SUPERSTRUCTURE', '1997 – 2002', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        return CD.end_card(END_PAGES[k], t - k * half, half), None
    if name == 'interlude':
        rgb = st['inter'].frame(t, d)
    else:
        if name == 'scene':
            P, lab = SN.frame(f - s['f0']); night, rust = 0.0, None
        else:
            P, night, rust = SH.SHOTS[name](s, t)
        Wd.plate_edge(P)
        rgb = Wd.to_rgb(P, night, rust)
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ parallel render
STILLS = {'card3': [3.6], 'dawn': [4.0, 16.0], 'machines': [3.4, 11.0, 21.0, 'wide'], 'premise': [6.0, 'count'],
          'rites': ['burden', 'consecrate'], 'scene': [1.0, 6.5, 9.4, 11.0, 14.6, 17.0, 19.0, 20.8, 23.9, 26.0, 29.2],
          'aftermath': [5.0], 'thirteen': [1.0, 8.0], 'scar': [6.0], 'interlude': [2.0, 10.0, 16.2], 'card4': [3.0], 'end': [2.5, 8.0]}


def still_frames(T):
    out = {}
    for s in T['shots']:
        for x in STILLS.get(s['shot'], []):
            if x == 'wide': tt = s['lines'][5]['t0'] + .5
            elif x == 'count': tt = [c for c in s['cues'] if c['k'] == 'count'][0]['at'] + 3.4
            elif isinstance(x, str): c = [c for c in s['cues'] if c['k'] == x][0]; tt = (c['at'] + c.get('to', c['at'])) / 2 + .8
            else: tt = x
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
    rows = []; sf = still_frames(T); t0 = time.time()
    import common as C
    meter = C.Meter(None)
    for f in range(a, b):
        rgb, lab = picture(f)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720: meter.frame(f - sc0, lab[::2, ::2])
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=90)
    p.stdin.close(); p.wait()
    return k, out, meter.rows, time.time() - t0


def render_film(workers=4, nseg=12):
    T = timing(); N = T['frames']
    sd = os.path.join(ROOT, 'stills'); shutil.rmtree(sd, ignore_errors=True); os.makedirs(sd)
    bounds = np.linspace(0, N, nseg + 1).astype(int)
    jobs = [(k, int(bounds[k]), int(bounds[k + 1])) for k in range(nseg)]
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


def measure(film, rows):
    import common as C
    T = timing(); sc = C.score(); s0 = T['scene_start_s']
    m = C.Meter(sc); m.rows = rows
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = C.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe_frames(film)
    n = int(v['nb_read_frames'])
    inv = dict(film='film.mp4', scene='PAE-10 · The two holes in the sky (held: score frames 0-719)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'],
               duration_s=T['frames'] / FPS, video=v, audio=a, size_bytes=int(fmt['size']),
               how=('Meter.frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames only, label rows under the running '
                    'caption zeroed; sound_report on ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1)
    return inv


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Part III · Faith in Industry (1996) · pilot', 'Full dialogue, with speakers and film times.', '']
    for s in T['shots']:
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE SCENE (PAE-10, held; no dialogue; the caption strip carries the ekphrasis)", '']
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
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
