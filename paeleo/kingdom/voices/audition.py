#!/usr/bin/env python3
"""The voice audition as one film: every tryout's audio over the series' own pictures.
- a synthetic line plays over the shot of the film where that line is spoken (Parts I, II, IV);
- a found answer (tryout 9) shows the archival clip it was really said in, labelled with its title and year;
- a word collage (tryouts 7, 8) shows each fragment's own footage in turn, a mosaic of the films the words were cut from.
Only the tryout's audio is heard. A card before each tryout names it, its recipe and its gate.
Needs the clip cache that build.py fills (scratch/voices/clips).   usage: nice -n 10 python3 audition.py"""
import json, os, subprocess, textwrap
import numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
CLIPS = '/tmp/claude-0/s/829919379808/scratchpad/voices/clips'
TRANS = '/home/user/cineosis-lab/lab/odyssey/transcripts.json'
W, HH, FPS = 960, 540, 24
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'; SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
F = lambda p, s: ImageFont.truetype(p, s)
# where each line of the script is spoken in the films (film, film time of the line's start)
FILM = {'E1': ('part-2', 'meeting'), 'V1': ('part-2', 'eel in a hat'), 'E2': ('part-2', 'I am the Eelman'),
        'E3': ('part-4', 'one that broadcasts'), 'V2': ('part-4', 'looks like a crane'), 'V3': ('part-2', 'goes up comes'), 'N1': ('part-1', 'Before I fell')}
NAMES = {'V': 'THE METEORITE VULTURE', 'E': 'THE EELMAN', 'N': 'THE STAR', 'AE': 'THE ARCHIVE ANSWERS', 'AV': 'THE ARCHIVE ANSWERS', 'AN': 'THE ARCHIVE ANSWERS'}

def film_time(part, key):
    s = json.load(open(os.path.join(K, part, 'ernst/speech.json')))
    if key == 'meeting': key = 'Allow me'
    return next(l['t0'] for l in s['lines'] if key in (l.get('say') or ''))

def frames(path, t, n):
    """n frames of `path` from time t, fitted into 960x540 on black; the last frame repeats if the source runs out"""
    vf = f'fps={FPS},scale={W}:{HH}:force_original_aspect_ratio=decrease,pad={W}:{HH}:(ow-iw)/2:(oh-ih)/2'
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{max(0, t):.3f}', '-i', path, '-frames:v', str(n), '-vf', vf,
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = [np.frombuffer(raw[i:i + W * HH * 3], np.uint8).reshape(HH, W, 3) for i in range(0, len(raw) - W * HH * 3 + 1, W * HH * 3)]
    if not fr: fr = [np.zeros((HH, W, 3), np.uint8)]
    while len(fr) < n: fr.append(fr[-1])
    return fr[:n]

def caption(img, who, say, label=None):
    d = ImageDraw.Draw(img, 'RGBA')
    lines = textwrap.wrap(say, 58); h = 30 + 30 * len(lines)
    d.rectangle([0, HH - h - 14, W, HH], fill=(20, 17, 13, 190))
    d.text((24, HH - h - 6), NAMES.get(who, who), font=F(MONO, 13), fill=(214, 170, 120))
    for i, l in enumerate(lines): d.text((24, HH - h + 14 + 30 * i), l, font=F(SERIF, 22), fill=(240, 232, 214))
    if label:
        tw = d.textlength(label, font=F(MONO, 13)); d.rectangle([W - tw - 30, 12, W - 12, 36], fill=(20, 17, 13, 190))
        d.text((W - tw - 21, 17), label, font=F(MONO, 13), fill=(240, 232, 214))
    return img

def card(n, title, why, gate, d=3.5):
    img = Image.new('RGB', (W, HH), (239, 231, 214)); dr = ImageDraw.Draw(img)
    dr.text((60, 120), f'TRYOUT {n}', font=F(MONO, 16), fill=(138, 74, 42))
    for i, l in enumerate(textwrap.wrap(title, 40)): dr.text((60, 150 + 44 * i), l, font=F(SERIF_B, 36), fill=(42, 36, 29))
    y = 170 + 44 * len(textwrap.wrap(title, 40))
    for i, l in enumerate(textwrap.wrap(why, 78)): dr.text((60, y + 26 * i), l, font=F(SERIF, 18), fill=(80, 70, 58))
    dr.text((60, HH - 80), gate, font=F(MONO, 14), fill=(122, 110, 94))
    return [np.asarray(img)] * int(d * FPS)

def main():
    R = json.load(open(os.path.join(H, 'results.json'))); S = json.load(open(os.path.join(H, 'selection.json')))
    T = json.load(open(TRANS)); meta = lambda c: (T.get(c) or {}).get('title', '?'), lambda c: (T.get(c) or {}).get('year', '')
    title_of = lambda c: next((q.get('title') for v in R.values() if isinstance(v, dict) for q in (v.get('fragments') or []) if q.get('clip') == c and q.get('title')), None) or meta[0](c)
    year_of = lambda c: next((q.get('year') for v in R.values() if isinstance(v, dict) for q in (v.get('fragments') or []) if q.get('clip') == c and q.get('year')), None) or meta[1](c)
    ft = {k: (p, film_time(p, key)) for k, (p, key) in FILM.items()}
    out = os.path.join(H, 'audition.mp4'); tmpa = os.path.join(H, 'audition_audio.wav')
    chunks, audio, chapters, t_all = [], [], [], 0.0
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-pix_fmt', 'yuv420p', os.path.join(H, 'audition.v.mp4')], stdin=subprocess.PIPE)
    sr = 44100
    for n, (slug, r) in enumerate((k, v) for k, v in R.items() if not k.startswith('_')):
        g = (r.get('measure') or {}).get('gate') or {}
        gate = 'casting gate: ' + ('pass' if g.get('ok') else 'fails') if isinstance(g, dict) and 'ok' in g else ''
        cf = card(slug.split('-')[0], r['title'], r.get('why', ''), gate)
        for f in cf: enc.stdin.write(f.tobytes())
        audio.append(np.zeros((len(cf) * sr // FPS, 2), np.float32)); chapters.append((t_all, slug)); t_all += len(cf) / FPS
        a = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(H, 'tryout', slug + '.m4a'), '-f', 'f32le', '-ac', '2', '-ar', str(sr), '-'],
                           capture_output=True).stdout
        a = np.frombuffer(a, np.float32).reshape(-1, 2); nfr = int(round(len(a) / sr * FPS)); a = a[:nfr * sr // FPS]
        if len(a) < nfr * sr // FPS: a = np.vstack([a, np.zeros((nfr * sr // FPS - len(a), 2), np.float32)])
        audio.append(a)
        L = sorted(r['lines'], key=lambda l: l['t0']); frags = r.get('fragments') or S.get(slug, [])
        bounds = [0.0] + [l['t0'] for l in L[1:]] + [len(a) / sr]
        bounds[0] = 0.0
        for i, l in enumerate(L):
            f0, f1 = int(round(bounds[i] * FPS)), int(round(bounds[i + 1] * FPS)); nn = max(1, f1 - f0)
            lead = l['t0'] - bounds[i]
            if l.get('answer'):
                q = next(q for q in frags if q.get('answers') == l['id'][:-1])
                fr = frames(os.path.join(CLIPS, q['clip'] + '.mp4'), q['t0'] - lead, nn)
                lab = f"found · {title_of(q['clip'])}, {year_of(q['clip'])}"
            elif slug.startswith(('7-', '8-')):
                qs = [q for q in frags if q.get('line') == l['id']]
                spans = [(q['t1'] - q['t0']) if 'clip' in q else .25 for q in qs] or [1]
                tot = sum(spans); fr = []; lab = None
                head = int(round(lead * FPS)); body = nn - head
                fr += frames(os.path.join(CLIPS, qs[0]['clip'] + '.mp4'), qs[0]['t0'] - lead, head) if qs and 'clip' in qs[0] and head > 0 else [np.zeros((HH, W, 3), np.uint8)] * max(0, head)
                labs = []
                for q, sp in zip(qs, spans):
                    k = max(1, int(round(body * sp / tot)))
                    if 'clip' in q:
                        fr += frames(os.path.join(CLIPS, q['clip'] + '.mp4'), q['t0'], k); labs += [f"“{q['words']}” · {title_of(q['clip'])}, {year_of(q['clip'])}"] * k
                    else:
                        fr += [np.zeros((HH, W, 3), np.uint8)] * k; labs += ['(never said in the archive)'] * k
                fr = (fr + [fr[-1]] * nn)[:nn]; labs = ([None] * head + labs + [labs[-1] if labs else None] * nn)[:nn]
            else:
                p, t = ft[l['id']]; fr = frames(os.path.join(K, p, 'ernst/film.mp4'), t - lead, nn); lab = f"{p.replace('part-', 'Part ').replace('Part 1', 'Part I').replace('Part 2', 'Part II').replace('Part 4', 'Part IV')} · the film's picture"
            for j, x in enumerate(fr):
                img = Image.fromarray(np.array(x)); lb = labs[j] if slug.startswith(('7-', '8-')) and not l.get('answer') else lab
                enc.stdin.write(np.asarray(caption(img, l['who'], l['say'], lb)).tobytes())
        t_all += nfr / FPS
        print(slug, f'{nfr / FPS:.1f} s', flush=True)
    enc.stdin.close(); enc.wait()
    A = np.vstack(audio); import wave
    with wave.open(tmpa, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(A, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(H, 'audition.v.mp4'), '-i', tmpa, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                    '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(tmpa); os.remove(os.path.join(H, 'audition.v.mp4'))
    json.dump([dict(t=round(t, 2), tryout=s) for t, s in chapters], open(os.path.join(H, 'audition-chapters.json'), 'w'), indent=1)
    print('wrote', out, f'{t_all:.1f} s')

if __name__ == '__main__': main()
