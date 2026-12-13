#!/usr/bin/env python3
"""Kingdom I · Ernst. Rebuild everything:  python3 build/render.py

  1. build_sound.py      the voices, the timing (timing/kingdom.json) and all the sound (build/tmp/kingdom.wav)
  2. the picture         every frame, read from the timing: the cards (series/card.py), the shots (lib/shots1.py), the
                         held scene (lib/scene1.py: film frames f0..f0+719 = score frames 0..719), the interlude
                         (series/interlude.py); the running caption on the panel edge; rendered in segments by at most
                         two worker processes, joined, muxed with the sound -> film.mp4
  3. measurement         the Kingdom I Meter (part-1/tools/meter.py) on the held scene's 720 frames only, from the label
                         masks drawn with the frames (rows under the caption strip and outside the printed rule zeroed);
                         sound_report on the scene's audio cut from the final film (ffmpeg -ss <start> -t 30); the frame
                         count by ffprobe; loudness and true peak by ffmpeg ebur128 -> invariants.json; the speech gate
                         (speech.py) and each speaker's F0 and rate (series/casting.py) -> speech.json
  4. paperwork           stills/ and contact sheet, narration.txt, sources.json (ledger.py)
Options: --probe f1,f2,...  render only those frames to build/tmp/probe/;  --no-sound  reuse the timing;
         --measure-only  measure the rendered film again (from the label masks saved in build/tmp);
         --workers N  (default 2: four swarms share this machine)."""
import os, sys, json, subprocess, time, math, shutil, re
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
PART = os.path.abspath(os.path.join(ROOT, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series'), os.path.join(PART, 'tools')]
TMP = os.path.join(HERE, 'tmp'); os.makedirs(TMP, exist_ok=True)
FPS = 24
CRF = 24

# the held scene's caption: part-1/EKPHRASIS.txt, sentence by sentence, at its events (score seconds)
EKPHRASIS = [
    (0.0, 3.0, 'Night. Six iron men stand on the hill facing the road, the tallest first: Adam.'),
    (3.0, 6.8, 'Every car that passes throws its headlights across them, left to right, one after another, and for a moment each of them is seen.'),
    (7.0, 8.0, 'A truck pulls up and stops.'),
    (8.0, 9.6, 'Two shadows climb the bank and lift the fourth iron man off his feet.'),
    (9.6, 14.0, 'They carry him down, he goes into the back, the door slams, and the truck drives off.'),
    (14.0, 14.8, 'The headlights keep coming.'),
    (14.8, 15.8, 'Now they cross an empty place.'),
    (16.0, 17.5, 'Somewhere a telephone rings.'),
    (19.0, 20.3, 'It rings again.'),
    (21.0, 21.4, 'Someone answers.'),
    (21.5, 24.5, 'A voice says it knows where he is, and hangs up.'),
    (24.6, 25.4, 'The dial tone goes on.'),
    (25.5, 28.4, 'In the empty place something new rises, twice as tall as the one who was taken, and it is bolted to the ground, four blows.'),
    (29.0, 29.9, 'The next headlights find it there.'),
]

KINGDOM = 'THE MECHANICAL RIVERFRONT KINGDOM'
END_PAGES = [
    [('title', 'The Mechanical Riverfront Kingdom'), ('head', 'Part I · Adam · 1989'), ('body', ''),
     ('body', "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia."),
     ('body', 'The sculptures, their names and their story are his. This film is a proposal for an adaptation:'),
     ('body', 'it is not his work, it does not show his sculptures, and it is not endorsed by him.'), ('body', ''),
     ('head', "The theft, after Clark Ashton's own account (paraphrased)"),
     ('small', 'One of the early figures was stolen. A woman telephoned to say she knew where it was, and hung up.'),
     ('small', 'Afterwards everything was built too big to carry away. The caller here is anonymous, a voice on a line.'), ('body', ''),
     ('head', 'Voices (Kokoro-82M, Apache-2.0)'),
     ('small', 'The star (the Meteorite Vulture, before it fell): {N}  ·  The caller: {C}, on the line'),
     ('small', 'Adam never speaks. He rings once.'), ('body', ''),
     ('head', 'The held scene'), ('small', 'Kingdom I · Adam · score and ekphrasis, frame for frame')],
    [('head', 'Engravings, cut and pasted'),
     ('small', 'B. S. Albinus, Tabulae sceleti et musculorum corporis humani, Leiden 1747 (plates by Jan Wandelaar): the men'),
     ("small", "Appletons' Cyclopaedia of Applied Mechanics, New York 1880: boiler plate, the forge, the engine, the head-lamp, crane, derrick"),
     ('small', 'G. B. Prescott, The Speaking Telephone, New York 1878: the box telephone and the hand'),
     ('small', 'W. Yarrell, A History of British Birds, vol. 1, 1843: the vulture in the fire'),
     ('small', 'Gustave Doré, The Doré Bible Gallery (Philadelphia, [1890?]): the night sky and the plain'),
     ('body', ''), ('head', 'Music'),
     ('small', 'Georgia Railroad  ·  Gid Tanner and Riley Puckett, Columbia, 1924'),
     ('small', 'Library of Congress National Jukebox, via the Internet Archive; public domain'),
     ('small', 'the forge, the rivets, the bell, the dial tone and the iron: synthesised'),
     ('body', ''), ('head', 'Archive film'),
     ('small', 'Casting a Guide Box · Steam Hammer · Welding the Big Ring'),
     ('small', 'G. W. Bitzer for American Mutoscope & Biograph, Westinghouse Works, Pittsburgh, 1904'),
     ('body', ''), ('head', 'Drawing, sound, synthesis'),
     ('small', 'SCION 03 · Max Ernst · one paper, one ink, one rust · Python, NumPy, SciPy, Pillow, ffmpeg'),
     ('small', 'Sources, licences and every transformation: sources.json')],
]

# the interlude's archive film: (clip in sources/film, start in the interlude s, length s or None = to the shrink's end, label, offset in clip s)
INTERLUDE_CLIPS = [('guide_box', 0.0, 4.6, 'Westinghouse Works, Pittsburgh · 1904', 1.0),
                   ('steam_hammer', 4.6, 4.8, 'Westinghouse Works, Pittsburgh · 1904', 1.5),
                   ('big_ring_sledge', 9.4, None, 'Westinghouse Works, Pittsburgh · 1904', .4)]


def timing():
    return json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


_STATE = {}


def state():
    if not _STATE:
        import shots1 as SH, scene1 as SN, card as CD, caption as CP, interlude as IL
        T = timing()
        caps = {}
        for s in T['shots']:
            if s['shot'] == 'scene': caps['scene'] = CP.Caption(EKPHRASIS)
            elif s['lines']: caps[s['shot']] = CP.from_lines(s['lines'], T['cast'])
        il = next(s for s in T['shots'] if s['shot'] == 'interlude'); cu = {c['k']: c for c in il['cues']}
        clips = [IL.Clip(k, a, (cu['shrink']['to'] - a) if d is None else d, lab, off) for k, a, d, lab, off in INTERLUDE_CLIPS]
        inter = IL.Interlude(clips, (1990, 1993, cu['years']['at'], cu['years']['to']), 'THE KINGDOM',
                             shrink=(cu['shrink']['at'], cu['shrink']['to']), switch_at=cu['switchboard']['at'])
        _STATE.update(T=T, caps=caps, inter=inter, SH=SH, SN=SN, CD=CD)
    return _STATE


def shot_of(f):
    T = state()['T']
    for s in T['shots']:
        if s['f0'] <= f < s['f0'] + s['nf']: return s
    return T['shots'][-1]


_d = None


def plate_edge(rgb, lab=None):
    """the printed rule round the page, inset from the sheet edge, paper outside it (as the pilot's pages)"""
    global _d
    if _d is None:
        yy, xx = np.mgrid[0:540, 0:960]
        _d = np.minimum(np.minimum(xx - 6, 960 - 7 - xx), np.minimum(yy - 6, 540 - 7 - yy))
    rule = np.abs(_d) < .9; out = _d < -1
    rgb[rule] = (rgb[rule] * .15 + np.array([24, 18, 16]) * .85).astype(np.uint8)
    rgb[out] = (236, 227, 206)
    if lab is not None: lab[rule | out] = 0


def picture(f):
    """frame f of the film -> (RGB uint8 540x960x3, label mask for the held scene or None)"""
    st = state(); SH, SN, CD = st['SH'], st['SN'], st['CD']
    s = shot_of(f); name = s['shot']; t = (f - s['f0']) / FPS; d = s['nf'] / FPS
    lab = None
    if name == 'card1': return CD.card('I', 'ADAM', '1989', KINGDOM, t, d), None
    if name == 'card2': return CD.card('II', 'THE LINE', '1993 – 1995', KINGDOM, t, d), None
    if name == 'end':
        half = d / 2; k = 0 if t < half else 1
        cast = {w: c['voice'] for w, c in st['T']['cast'].items()}          # the credits name the voices the timing used
        page = [(kind, txt.format(**cast) if '{' in txt else txt) for kind, txt in END_PAGES[k]]
        return CD.end_card(page, t - k * half, half), None
    if name == 'interlude':
        rgb = st['inter'].frame(t, d)
    elif name == 'scene':
        pg, lab = SN.frame(f - s['f0'])
        rgb = pg.rgb()
    else:
        rgb = SH.to_rgb(SH.SHOTS[name](s, t))
    rgb = np.ascontiguousarray(rgb)
    if name != 'interlude': plate_edge(rgb, lab)
    cap = st['caps'].get(name)
    if cap is not None:
        y0 = cap.draw(rgb, t, alpha=min(1.0, t / .3) if name != 'scene' else 1.0)
        if lab is not None: lab[y0:] = 0
    return rgb, lab


# ------------------------------------------------------------------ stills
def still_times(s):
    L = s.get('lines', []); C = {c['k']: c for c in s.get('cues', [])}; n = s['shot']
    mid = lambda i: (L[i]['t0'] + L[i]['t1']) / 2
    if n == 'card1': return [3.0]
    if n == 'sky': return [mid(0), mid(1), mid(2), mid(3)]
    if n == 'forge': return [mid(0), C['rivets']['at'] + 3 * .62 + .05, C['arc']['at'] + .3, mid(2)]
    if n == 'adam': return [.6, 1.4, 2.3, mid(1), [c['at'] for c in s['cues'] if c['k'] == 'sweep'][2] + .45]
    if n == 'men': return [C['men']['at'] + .9, C['men']['to'], C['sweep']['at'] + .45, mid(2), s['d'] - .3]
    if n == 'scene': return [1.0, 3.95, 8.6, 10.3, 12.0, 15.2, 16.4, 21.9, 24.4, 26.05, 27.25, 29.5]
    if n == 'after':
        g = C['grow']; sw = [c['at'] for c in s['cues'] if c['k'] == 'sweep']
        return [sw[0] + .45, mid(1), g['at'] + .5 * (g['to'] - g['at']), s['d'] - .4]
    if n == 'fall': return [mid(0), C['fall']['at'] + 1.6, C['fall']['at'] + 2.6, C['fall']['to'] + .35]
    if n == 'interlude': return [2.0, 7.0, 11.0, 14.0, 17.5]
    if n == 'card2': return [3.0]
    if n == 'end': return [3.0, 11.0]
    return []


def still_frames(T):
    out = {}
    for s in T['shots']:
        for tt in still_times(s):
            out[s['f0'] + min(s['nf'] - 1, int(round(tt * FPS)))] = f"{s['shot']}_{tt:05.2f}s"
    return out


# ------------------------------------------------------------------ parallel render
def segment(args):
    k, a, b = args
    from PIL import Image
    import meter as M
    T = state()['T']; sc0 = T['scene_start_frame']
    out = os.path.join(TMP, f'seg_{k:02d}.mp4')
    p = subprocess.Popen(['nice', '-n', '5', 'ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '960x540', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', str(CRF), '-pix_fmt', 'yuv420p', '-g', '48', '-threads', '1', out],
                         stdin=subprocess.PIPE)
    sf = still_frames(T); t0 = time.time()
    meter = M.Meter(state()['SN'].score()); labs = {}
    for f in range(a, b):
        rgb, lab = picture(f)
        p.stdin.write(np.ascontiguousarray(rgb).tobytes())
        if lab is not None and sc0 <= f < sc0 + 720:
            l2 = lab[::2, ::2].copy(); meter.frame(f - sc0, l2); labs[f - sc0] = l2
        if f in sf: Image.fromarray(rgb).save(os.path.join(ROOT, 'stills', f'still_{f:05d}_{sf[f]}.jpg'), quality=86)
    p.stdin.close(); p.wait()
    if labs:
        np.savez_compressed(os.path.join(TMP, f'labels_{k:02d}.npz'), **{f'f{j:03d}': v for j, v in labs.items()})
    return k, out, meter.rows, time.time() - t0


def render_film(workers=2, nseg=10):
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
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ac', '2', '-ar', '44100',
                    '-movflags', '+faststart', film], check=True)
    for k in range(nseg): os.remove(segs[k])
    os.remove(lst)
    rows.sort(key=lambda r: r['f'])
    return film, rows


def probe(film):
    j = lambda args: json.loads(subprocess.run(['ffprobe', '-v', 'error'] + args + ['-of', 'json', film], capture_output=True, check=True).stdout)
    v = j(['-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames,width,height,r_frame_rate,codec_name'])['streams'][0]
    a = j(['-select_streams', 'a:0', '-show_entries', 'stream=codec_name,channels,sample_rate,duration'])['streams'][0]
    fmt = j(['-show_entries', 'format=duration,size'])['format']
    return v, a, fmt


def loudness(path, ss=None, t=None):
    """integrated loudness (LUFS) and true peak (dBTP) by ffmpeg's ebur128 filter (BS.1770-4, true peak oversampled)"""
    pre = (['-ss', f'{ss:.4f}'] if ss is not None else []) + (['-t', f'{t}'] if t is not None else [])
    e = subprocess.run(['ffmpeg', '-nostats', '-hide_banner'] + pre + ['-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    summ = e[e.rfind('Summary:'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summ).group(1)); LRA = float(re.search(r'LRA:\s+(-?[\d.]+) LU', summ).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.inf]+) dBFS', summ).group(1))
    return dict(integrated_lufs=I, true_peak_dbtp=tp, lra_lu=LRA)


def _plain(o):
    if isinstance(o, np.generic): return o.item()
    if isinstance(o, np.ndarray): return o.tolist()
    raise TypeError(type(o))


def rows_from_labels():
    """the Meter rows again from the label masks saved with the frames (build/tmp/labels_*.npz)"""
    import glob, meter as M
    m = M.Meter(state()['SN'].score())
    labs = {}
    for fn in sorted(glob.glob(os.path.join(TMP, 'labels_*.npz'))):
        z = np.load(fn); labs.update({int(k[1:]): z[k] for k in z.files})
    for f in sorted(labs): m.frame(f, labs[f])
    return m.rows


def after_render(film, rows):
    print('measure ...', flush=True)
    inv = measure(film, rows)
    print('  frames', inv['frames_counted'], 'of', inv['frames_expected'], ' all_ok', inv['report'].get('all_ok'),
          ' size', inv['size_bytes'], ' loudness', inv['loudness'], flush=True)
    contact(os.path.join(ROOT, 'stills'), os.path.join(ROOT, 'stills', 'contact.jpg'))
    narration()
    subprocess.run([sys.executable, os.path.join(HERE, 'speech.py'), film], check=True)
    subprocess.run([sys.executable, os.path.join(HERE, 'ledger.py')], check=True)


def measure(film, rows):
    import meter as M
    T = timing(); sc = state()['SN'].score(); s0 = T['scene_start_s']
    m = M.Meter(sc); m.rows = rows
    cut = os.path.join(TMP, 'scene_cut.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{s0:.4f}', '-t', '30', '-i', film, '-vn', '-ac', '2', cut], check=True)
    snd = M.sound_report(sc, cut); os.remove(cut)
    rep = m.report(snd)
    v, a, fmt = probe(film)
    n = int(v['nb_read_frames'])
    lo = loudness(film); lo_scene = loudness(film, s0, 30)
    inv = dict(film='film.mp4', scene='Kingdom I · Adam (held: score frames 0-719, part-1/score/kingdom-i-score.json)',
               scene_start_frame=T['scene_start_frame'], scene_start_s=s0, scene_frames=720,
               scene_frames_in_film=[T['scene_start_frame'], T['scene_start_frame'] + 719],
               frames_expected=T['frames'], frames_counted=n, frame_count_ok=n == T['frames'] == int(round(T['duration'] * FPS)),
               duration_s=T['frames'] / FPS, video=v, audio=a, size_bytes=int(fmt['size']), size_ok=int(fmt['size']) < 45 * 2 ** 20,
               loudness=dict(film=lo, held_scene=lo_scene, ok=abs(lo['integrated_lufs'] + 17) <= 2 and lo['true_peak_dbtp'] <= -1.0,
                             how='ffmpeg ebur128=peak=true on the final film.mp4 (AAC), whole film and the held scene\'s 30 s'),
               how=('Meter(score).frame(f - scene_start_frame, lab[::2, ::2]) for the 720 scene frames only, the label mask drawn with '
                    'each frame (lib/scene1.py) with rows under the running caption and outside the printed rule zeroed; '
                    'sound_report on ffmpeg -ss scene_start_s -t 30 cut from the final film.mp4'),
               report=rep)
    json.dump(inv, open(os.path.join(ROOT, 'invariants.json'), 'w'), indent=1, default=_plain)
    return inv


def contact(sd, out, cols=5, tw=240):
    from PIL import Image, ImageDraw
    fs = sorted(x for x in os.listdir(sd) if x.startswith('still_'))
    th = int(tw * 9 / 16); rows = math.ceil(len(fs) / cols)
    sheet = Image.new('RGB', (cols * tw, rows * (th + 14)), (236, 227, 206)); d = ImageDraw.Draw(sheet)
    for k, fn in enumerate(fs):
        im = Image.open(os.path.join(sd, fn)).resize((tw, th), Image.LANCZOS)
        x, y = (k % cols) * tw, (k // cols) * (th + 14)
        sheet.paste(im, (x, y)); d.text((x + 3, y + th + 1), fn[6:-4], fill=(30, 24, 20))
    sheet.save(out, quality=86)


def narration():
    T = timing(); out = ['The Mechanical Riverfront Kingdom · Part I · Adam (1989)', 'Full dialogue, with speakers and film times.', '']
    for s in T['shots']:
        if s['shot'] == 'scene':
            out += [f"[{s['t0']:6.2f} s]  THE SCENE (Kingdom I, held, 720 frames; the caption strip carries the ekphrasis; the caller's words are its only speech)"]
            for ln in s['lines']:
                out.append(f"[{s['t0'] + ln['t0']:6.2f} s]  {T['cast'][ln['who']]['name'].upper()} (on the line): {ln['say']}")
            out.append('')
            continue
        for ln in s.get('lines', []):
            out.append(f"[{s['t0'] + ln['t0']:6.2f} s]  {T['cast'][ln['who']]['name'].upper()}: {ln['say']}")
        if s.get('lines'): out.append('')
    out += ['Adam never speaks. He rings once, at the end of the held scene, when the next headlights find the new figure.']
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
    if '--measure-only' in args:                 # re-measure the film already rendered, from its saved label masks
        after_render(os.path.join(ROOT, 'film.mp4'), rows_from_labels()); return
    workers = int(args[args.index('--workers') + 1]) if '--workers' in args else 2
    t0 = time.time()
    if '--no-sound' not in args:
        subprocess.run([sys.executable, os.path.join(HERE, 'build_sound.py')], check=True)
    print('picture ...', flush=True)
    film, rows = render_film(workers)
    after_render(film, rows)
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
