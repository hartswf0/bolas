#!/usr/bin/env python3
"""The best found answers as one reel: for every sentence of the series whose archival answer carries it
(found-answers.json, carry >= MIN), the whole archival sentence, in its own voice, over its own film;
our sentence rides beneath as the subtitle (the translation), the words actually said above it.
Each found sentence is used once (a sentence that would answer two of ours goes to the one it carries better,
the other takes its next answer). In series order.   usage: nice -n 10 python3 found_reel.py"""
import json, os, sys, wave, subprocess, textwrap
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import numpy as np
from PIL import Image, ImageDraw
import build as B
import audition as AU
from audition import W, HH, FPS, F, SERIF, SERIF_B, MONO
MIN = 0.50
PARTS = ['Prologue', 'Part I', 'Part II', 'Part III', 'Part IV', 'Part V']
NAMES = {'V': 'THE METEORITE VULTURE', 'E': 'THE EELMAN', 'N': 'THE STAR', 'D': 'THE SUPER DOGMATIZER', 'C': 'THE CALLER'}

def pick(S):
    used, out = set(), {}
    cand = sorted(((a['carry'], o['id'], k) for o in S for k, a in enumerate(o['answers']) if a['carry'] >= MIN), reverse=True)
    for c, oid, k in cand:
        o = next(x for x in S if x['id'] == oid); a = o['answers'][k]; key = (a['clip'], a['p'])
        if oid in out or key in used: continue
        out[oid] = a; used.add(key)
    return [(o, out[o['id']]) for o in S if o['id'] in out]

def frame(x, o, a):
    img = Image.fromarray(np.array(x)); d = ImageDraw.Draw(img, 'RGBA')
    said = textwrap.wrap('“' + a['said'] + '”', 70); ours = textwrap.wrap(o['say'], 52)
    h = 34 + 22 * len(said) + 30 * len(ours)
    d.rectangle([0, HH - h - 16, W, HH], fill=(20, 17, 13, 200))
    y = HH - h - 8
    d.text((24, y), f"{NAMES.get(o['who'], o['who'])} · {PARTS[o['part']]}", font=F(MONO, 13), fill=(214, 170, 120)); y += 22
    for l in said: d.text((24, y), l, font=F(SERIF, 16), fill=(190, 180, 160)); y += 22
    for l in ours: d.text((24, y + 4), l, font=F(SERIF_B, 22), fill=(245, 238, 222)); y += 30
    lab = f"found · {a['title']}, {a['year']} · carry {a['carry']:.2f}"
    tw = d.textlength(lab, font=F(MONO, 13)); d.rectangle([W - tw - 30, 12, W - 12, 36], fill=(20, 17, 13, 200))
    d.text((W - tw - 21, 17), lab, font=F(MONO, 13), fill=(240, 232, 214))
    return np.asarray(img).tobytes()

def title_card(n, nfilms):
    img = Image.new('RGB', (W, HH), (239, 231, 214)); d = ImageDraw.Draw(img)
    d.text((60, 120), 'FOUND ANSWERS', font=F(MONO, 16), fill=(138, 74, 42))
    d.text((60, 150), 'The Kingdom, said by the archive', font=F(SERIF_B, 36), fill=(42, 36, 29))
    why = (f'{n} sentences of the series, each answered by one whole sentence an archival person really said, from one film '
           f'({nfilms} films in all), chosen by meaning. Our words are the subtitle; the archive\'s words are above them.')
    for i, l in enumerate(textwrap.wrap(why, 76)): d.text((60, 214 + 26 * i), l, font=F(SERIF, 18), fill=(80, 70, 58))
    return [np.asarray(img).tobytes()] * int(4 * FPS)

def main():
    D = json.load(open(os.path.join(H, 'found-answers.json'))); sel = pick(D['sentences'])
    SR = B.SR; out = os.path.join(H, 'found-reel.mp4'); tv = out + '.v.mp4'; ta = out + '.wav'
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '26', '-pix_fmt', 'yuv420p', tv], stdin=subprocess.PIPE)
    card = title_card(len(sel), len({a['film'] for _, a in sel}))
    for f in card: enc.stdin.write(f)
    audio = [np.zeros(len(card) * SR // FPS, np.float32)]; log = []
    for o, a in sel:
        x, t0, t1 = B.cut(a['clip'], a['p'], a['n'])
        x = B.level(x) if hasattr(B, 'level') else x
        lead, tail = .35, .55
        nfr = int(round((lead + len(x) / SR + tail) * FPS)); n_s = nfr * SR // FPS
        seg = np.zeros(n_s, np.float32); i0 = int(lead * SR); seg[i0:i0 + len(x)] = x[:n_s - i0]
        audio.append(seg)
        fr = AU.frames(os.path.join(B.CLIPS, a['clip'] + '.mp4'), t0 - lead, nfr)
        for f in fr: enc.stdin.write(frame(f, o, a))
        log.append(dict(id=o['id'], who=o['who'], part=o['part'], say=o['say'], said=a['said'], title=a['title'], year=a['year'],
                        clip=a['clip'], t0=round(t0, 3), t1=round(t1, 3), carry=a['carry']))
        print(f"{a['carry']:.2f} {o['who']} {o['say'][:40]!r} → {a['said'][:50]!r}", flush=True)
    enc.stdin.close(); enc.wait()
    A = np.concatenate(audio); pk = np.abs(A).max() or 1; A = A * min(1.0, .89 / pk)
    with wave.open(ta, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(A, -1, 1) * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tv, '-i', ta, '-af', 'loudnorm=I=-17:TP=-1.5:LRA=11', '-ar', '48000',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(tv); os.remove(ta)
    json.dump(log, open(os.path.join(H, 'found-reel.json'), 'w'), indent=1)
    print('wrote', out, len(sel), 'answers')

if __name__ == '__main__': main()
