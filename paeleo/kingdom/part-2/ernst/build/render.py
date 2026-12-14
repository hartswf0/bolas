#!/usr/bin/env python3
"""Kingdom II · Ernst. Rebuild everything:  python3 build/render.py   (after the Part III pilot's render.py)

  1. build_sound.py      the voices, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: cards II and III, the shots (lib/shots2.py), the held scene
                         (lib/scene2.py, frames f0..f0+719 = score frames 0..719, with its label masks), the interlude;
                         the running caption on the panel edge; rendered in parallel segments (2 workers: three swarms
                         share this machine), joined, muxed -> film.mp4
  3. measurement         the Kingdom II meter (part-2/tools/meter.py) on the held scene's 720 frames (label masks at
                         half size, rows under the running caption zeroed), sound_report on the scene's audio cut from
                         the final film (ffmpeg -ss <start> -t 30), the frame count by ffprobe, loudness and true peak by
                         ffmpeg's ebur128 on the film -> invariants.json; the speech and casting gates -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py)
  5. the series rules    check.py measures the carried-over rules on the final film -> checks.json
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/;  --no-sound  reuse the timing and the wav."""
import os, sys, json, subprocess, time, shutil
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
TOOLS = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'tools'))
TOOLS2 = os.path.abspath(os.path.join(ROOT, '..', 'tools'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), TOOLS, TOOLS2]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 27
WORKERS = 1                     # round 2: the machine is shared; one worker, run under nice -n 10

# the held scene's caption: the Kingdom II ekphrasis (part-2/EKPHRASIS.txt), sentence by sentence, at its events
EKPHRASIS = [
    (0.2, 1.6, 'On the bench lies a plate of steel.'),
    (1.6, 4.4, 'A hand draws a line on it in soapstone: a profile with sideburns and a pointed hat, a long body, a barbed tail.'),
    (5.0, 9.0, 'The torch comes on and follows the line exactly, corner to corner, hissing, throwing sparks.'),
    (15.0, 15.45, 'The torch goes out.'), (15.5, 15.95, 'The piece drops free with a clang.'),
    (16.0, 16.45, 'One last touch of the flame pierces an eye.'), (16.5, 16.9, 'The hand goes away.'),
    (16.9, 17.9, 'For a moment nothing moves.'), (18.0, 18.9, 'Then the line lifts its head by itself.'),
    (19.0, 21.4, 'It slides off the plate, away from where it was drawn, in silence.'),
    (21.5, 22.9, 'It goes over the edge of the bench and up to the foot of a pole.'),
    (23.0, 24.6, 'A vulture comes down out of the sky and settles on the pole.'),
    (25.5, 28.0, 'The eel looks up at it through the eye that was cut.'),
]
WORKSHOP = [(1.0, 3.0, '1993. The yard at night, and the road beyond it.'),
            (3.2, 7.8, 'Adam and the Metal Men stand at the edge of the yard, facing the road.'),
            (8.0, 9.5, 'Nobody on the hill talks yet.'),
            (19.2, 23.5, 'The workshop: the forge, the bench, and on the bench a plate of steel.')]

END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Part II · The Line · 1993 – 1995'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia."),
     ('body', 'The sculptures, their names and their mythology are his. This film is a proposal for an adaptation:'),
     ('body', 'it is not his work, it does not show his sculptures, and it is not endorsed by him.'),
     ('small', 'The Eelman, Boundary, the vultures on their poles and Kingdom Come are his; the hand at the bench is a catalogue engraving.'),
     ('body', ''), ('head', 'Voices (Kokoro-82M, Apache-2.0)'),
     ('small', 'The Meteorite Vulture: am_liam  ·  The Eelman: am_puck'),
     ('small', 'What answers on the line is the Eelman\'s own voice, returned: no one else speaks.'), ('body', ''),
     ('head', 'The held scene'), ('small', 'Kingdom II · The Line · score by SCION 48, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ('small', 'Buffalo Forge Co., Blacksmith Tools, Catalogue 78A, Buffalo 1908: the hand, the forge'),
     ('small', 'F. E. Satterlee Co., U. S. Welding catalogue, 1920: the cutting torch'),
     ('small', 'Notes on Building Construction, Rivingtons, London 1876: Fig. 328, rubble ashlar'),
     ('small', 'K. B. Miller, American Telephone Practice, New York 1899: Fig. 296, the pole'),
     ('small', "Baxter C. Swan, church furniture catalogue, Philadelphia 1887: No. 11, Bishop's Chair"),
     ('small', 'J. C. Lavater, Essays on Physiognomy, 1789: the shades and plate IX  ·  W. Yarrell: the Conger, the Vulture'),
     ('small', 'G. Doré, The Doré Bible Gallery, Philadelphia [1890?]: the skies and the plain'),
     ('body', ''), ('head', 'Music'),
     ('small', 'Georgia Railroad · Gid Tanner and Riley Puckett, Columbia, 1924'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('small', "The Eelman's glide and Kingdom Come's dial tone: synthesis"),
     ('body', ''), ('head', 'Archive film'),
     ('small', 'Girls Taking Time Checks · Steam Hammer: American Mutoscope & Biograph, Westinghouse Works, Pittsburgh, 1904'),
     ('small', 'Manhatta: Paul Strand and Charles Sheeler, New York, 1921'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION 03 · Max Ernst · one paper, one ink, a second ink for rust, a grey-green for cast metal'),
     ('small', 'Python, NumPy, SciPy, Pillow, ffmpeg  ·  Sources, licences and every transformation: sources.json')],
]

INTERLUDE_CLIPS = [('time_checks', 0.0, 4.2, 'Westinghouse Works, Pittsburgh · 1904', 2.0),
                   ('steam_hammer', 4.2, 4.0, 'Westinghouse Works, Pittsburgh · 1904', 3.0),
                   ('manhatta_clouds', 8.2, None, 'New York · 1921', 0.5)]
_STATE = {}


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


def state():
    if not _STATE:
        import caption as CP, interlude as IL, shots2 as SH, scene2 as SN, world as Wd, card as CD
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s['shot'] == 'workshop': caps['workshop'] = CP.Caption(WORKSHOP)
            elif s.get('lines'): caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        il = [s for s in T['shots'] if s['shot'] == 'interlude'][0]
        cu = {c['k']: c for c in il['cues']}
        inter = IL.Interlude([IL.Clip(k, a, (cu['shrink']['at'] - a + 3.0) if d is None else d, lab, off) for k, a, d, lab, off in INTERLUDE_CLIPS],
                             (1995, 1996, cu['years']['at'], cu['years']['to'] + 1.5), shrink=(cu['shrink']['at'], cu['shrink']['to']),
                             switch_at=cu['inside']['at'], square=(480, 120, 46), inside=SH.inside)
        _STATE.update(T=T, caps=caps, inter=inter, SH=SH, SN=SN, Wd=Wd, CD=CD)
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
    SH.LAST.clear()
    if name == 'card2':
        return CD.card('II', 'THE LINE', '1993 – 1995', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'card3':
        return CD.card('III', 'FAITH IN INDUSTRY', 'JULY 4, 1996', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        return CD.end_card(END_PAGES[k], t - k * half, half), None
    if name == 'interlude':
        rgb = st['inter'].frame(t, d)
    elif name == 'scene':
        rgb, lab = SN.frame_rgb(f - s['f0'])
    else:
        fr = SH.SHOTS[name](s, t)
        rgb = fr.rgb()
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ stills
def still_times(s):
    L = s.get('lines', []); C = {c['k']: c for c in s.get('cues', [])}; n = s['shot']
    mid = lambda i: (L[i]['t0'] + L[i]['t1']) / 2
    if n in ('card2', 'card3'): return [3.0]
    if n == 'workshop': return [2.0, 6.0, 14.0, 20.0, 24.5]
    if n == 'scene': return [2.0, 4.6, 7.0, 11.0, 15.2, 15.7, 16.05, 17.2, 19.2, 20.8, 22.4, 23.8, 26.0, 29.5]
    if n == 'meeting': return [mid(0), mid(1), mid(2), mid(5), mid(6), mid(8), mid(9), mid(11)]
    if n == 'boundary': return [mid(0), C['rise']['at'] + 1.5, (C['rise']['at'] + C['rise']['to']) / 2, mid(2), mid(3), mid(5), mid(6), mid(8), mid(9)]
    if n == 'kingdom': return [mid(0), mid(1), mid(2), mid(4), C['sit']['to'] + .5, mid(5), C['answer']['at'] + .5, mid(6), mid(9)]
    if n == 'interlude': return [2.0, 6.0, 9.5, 12.5]
    if n == 'end': return [3.0, 10.0]
    return []


def still_frames(T):
    out = {}
    for s in T['shots']:
        for tt in still_times(s):
            if tt is None: continue
            out[s['f0'] + min(s['nf'] - 1, int(round(tt * FPS)))] = f"{s['shot']}_{tt:05.2f}s"
    return out


# ------------------------------------------------------------------ parallel render
def segment(args):
    k, a, b = args
    from PIL import Image
    T = state()['T']; sc0 = T['scene_start_frame']
    out = os.path.join(TMP, f'seg_{k:02d}.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', str(CRF), '-tune', 'grain', '-pix_fmt', 'yuv420p', '-g', '48', out],
                         stdin=subprocess.PIPE)
    sf = still_frames(T); t0 = time.time(); boxes = {}; labs = {}
    SH = state()['SH']
    for f in range(a, b):
        rgb, lab = picture(f)
        if SH.LAST: boxes[f] = dict(SH.LAST)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720: labs[f - sc0] = lab[::2, ::2].copy()
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=84)
    p.stdin.close(); p.wait()
    if labs: np.savez_compressed(os.path.join(TMP, f'labels_{k:02d}.npz'), **{str(i): v for i, v in labs.items()})
    return k, out, boxes, time.time() - t0


def render_film(workers=WORKERS, nseg=16):
    T = timing(); N = T['frames']
    sd = os.path.join(ROOT, 'stills'); shutil.rmtree(sd, ignore_errors=True); os.makedirs(sd)
    for fn in os.listdir(TMP):
        if fn.startswith('labels_'): os.remove(os.path.join(TMP, fn))
    bounds = np.linspace(0, N, nseg + 1).astype(int)
    jobs = [(k, int(bounds[k]), int(bounds[k + 1])) for k in range(nseg)]
    segs = {}; boxes = {}
    with Pool(workers) as pool:
        for k, out, bx, dt in pool.imap_unordered(segment, jobs):
            segs[k] = out; boxes.update(bx); print(f'  segment {k} done in {dt:.0f} s', flush=True)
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
    return film


def scene_labels():
    out = {}
    for fn in sorted(os.listdir(TMP)):
        if fn.startswith('labels_'):
            z = np.load(os.path.join(TMP, fn))
            for k in z.files: out[int(k)] = z[k]
    return out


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


def measure(film):
    import meter as M2
    T = timing(); sc = M2.score(); s0 = T['scene_start_s']
    m = M2.Meter(sc)
    labs = scene_labels(); assert sorted(labs) == list(range(720)), 'scene labels missing'
    for f in range(720): m.frame(f, labs[f])
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = M2.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe_frames(film)
    n = int(v['nb_read_frames'])
    I, tp = loudness(film)
    inv = dict(film='film.mp4', scene='Kingdom II · The Line (held: score frames 0-719)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'],
               duration_s=T['frames'] / FPS, video=v, audio=a, size_bytes=int(fmt['size']), size_ok=int(fmt['size']) < 45 * 1024 * 1024,
               loudness=dict(integrated_lufs=I, true_peak_dbtp=tp, lufs_ok=abs(I + 17) <= 2, true_peak_ok=tp <= -1.0,
                             how='ffmpeg -af ebur128=peak=true on film.mp4 (the AAC as delivered)'),
               how=('Meter.frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames, the label mask of exactly what '
                    'is drawn in each frame (lib/scene2.py), rows under the running caption zeroed; sound_report on '
                    'ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1)
    return inv


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Part II · The Line (1993-1995) · SCION 03 Ernst', 'Full dialogue, with speakers and film times.', '']
    for s in T['shots']:
        if s['shot'] == 'workshop':
            out += [f"[{s['t0']:6.2f} s]  THE WORKSHOP AT NIGHT (1993; no dialogue; the caption strip: " + ' / '.join(x[2] for x in WORKSHOP) + ')', '']
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE HELD SCENE (Kingdom II, The Line; 720 frames; no dialogue; the caption strip carries the ekphrasis)", '']
            continue
        for ln in s.get('lines', []):
            out.append(f"[{s['t0'] + ln['t0']:6.2f} s]  {T['cast'][ln['who']]['name'].upper()}: {ln['say']}")
        if s['shot'] == 'kingdom':
            c = next(c for c in s['cues'] if c['k'] == 'answer')
            out.append(f"[{s['t0'] + c['at']:6.2f} s]  (THE LINE, the Eelman's own words come back down it, late and thin: \"{T.get('answer', '')}\")")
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
            Image.fromarray(rgb).save(os.path.join(od, f'f{f:05d}_{s["shot"]}.png')); print(f, s['shot'], f'{time.time() - t0:.2f}s', flush=True)
        return
    t0 = time.time()
    if '--no-sound' not in args:
        subprocess.run([sys.executable, os.path.join(HERE, 'build_sound.py')], check=True)
    print('picture ...', flush=True)
    film = render_film()
    print('measure ...', flush=True)
    inv = measure(film)
    print('  frames', inv['frames_counted'], 'of', inv['frames_expected'], ' all_ok', inv['report']['all_ok'],
          ' size', inv['size_bytes'], ' loudness', inv['loudness'], flush=True)
    import common as C
    C.contact(os.path.join(ROOT, 'stills'), os.path.join(ROOT, 'stills', 'contact.jpg'), cols=5)
    narration()
    subprocess.run([sys.executable, os.path.join(HERE, 'speech.py'), film], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'ledger.py')], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'check.py')], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'repairs.py')], check=True)          # round 2: every repair, its test, measured
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
