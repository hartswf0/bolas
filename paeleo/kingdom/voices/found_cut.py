#!/usr/bin/env python3
"""THE FOUND CUT: the series' animation and the archive's original footage, cut together on the found answers,
with a new master sound track.

Every line is played twice, as the series' own answer motif (Part II: the line says back what was said into it):
  A · the animation   the series' picture at the moment the line is spoken in its film; the series' road under it
                      (the Mechanical River); the character's line is spoken by the found archival voice, placed in the
                      shot's room; our words are the subtitle.
  B · the archive     hard cut, on a projector gate, to the original footage the sentence was really said in, with its
                      own sound: the voice comes home and says it again, in its own film.
Each A and each B is one patch: one unbroken shot, 8-10 s where the source allows, never under 6 s (CUTBASTARD patch law). Lines are the
found answers that carry ours (carry >= 0.55), minus wrong transcripts and the one private person. In series order.
Writes found-cut.mp4, found-cut-master.m4a (the master sound alone) and found-cut.json (the patch list: every patch's
record and source in and out, the conform data the CUTBASTARD matrices are built from).
usage: nice -n 10 python3 found_cut.py"""
import json, os, sys, wave, subprocess, textwrap
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H); sys.path.insert(0, H)
import numpy as np
from PIL import Image, ImageDraw
import build as B
import audition as AU
import found_reel as FR
from audition import W, HH, FPS, F, SERIF, SERIF_B, MONO
LM = B.LM; SR = B.SR
import importlib.util as _iu                      # the true-peak limiter of the series kit (Parts 0, II, V)
_sp = _iu.spec_from_file_location('lm_tp', os.path.join(K, 'part-2', 'ernst', 'build', 'series', 'leitmotif.py'))
LMT = _iu.module_from_spec(_sp); _sp.loader.exec_module(LMT)
MIN = 0.55
DROP = {'4.29.0': 'wrong transcript ("There\'s no it said mr.")', '4.45.0': 'All My Babies: a private person',
        '4.25.0': 'Alphabet Conspiracy (1959): credited actors speaking',
        '3.24.2': 'Wreckless (1935) "I\'ll hear it.": 0.6 s, the recogniser hears none of it even at home'}
PARTS = ['PROLOGUE', 'PART I', 'PART II', 'PART III', 'PART IV', 'PART V']
NAMES = FR.NAMES
PAN = {'V': -.35, 'E': .35}
ROOM = {'night': (.9, .2), 'dawn': (.6, .12), 'day': (.6, .12), 'dusk': (.7, .15), 'hill': (.7, .14), 'road': (.5, .1),
        'sky': (1.1, .22), 'forge': (.5, .12), 'line': (.8, .16), 'card': (.3, .05)}
OUT = os.path.join(H, 'found-cut.mp4'); MASTER = os.path.join(H, 'found-cut-master.m4a')

def clamp(x, a, b): return max(a, min(b, x))

# PATCH LAW (final cut): one patch = one unbroken shot, 8-10 s where the source allows it, never under 6 s.
# The series cuts its dialogue every 1.5-4 s, so a collage patch cannot sit on the line's own shot: it takes the
# nearest unbroken shot of 6 s or more that holds the speaker or the place of the line, picked by eye from the
# candidates (film seconds, inside one shot as found by shots() below).
ANIM = {'0.3.1': (20.4, 28.5),      # the survey sheet, rings drawn
        '2.1.1': (62.1, 71.2),      # the yard at dawn: vulture on the pole, Eelman at its foot
        '2.2.0': (72.9, 82.3),      # the same yard, second set-up
        '2.7.0': (104.3, 113.8),    # the boundary yard: poles, the wall begins
        '2.12.1': (113.9, 123.7),   # the boundary yard: the wall higher
        '2.29.0': (162.8, 169.4),   # the throne, the Eelman calling up the line
        '2.30.0': (137.4, 146.3),   # vultures on every pole above the wall (the Vulture's kind)
        '2.31.0': (169.6, 176.2),   # the throne, after the answer
        '3.1.0': (7.1, 14.8),       # the hill at dawn, the road of cars below
        '3.12.0': (67.9, 74.9),     # the machines on the hill
        '3.14.2': (98.0, 107.9),    # the held scene: the machines at work
        '3.27.1': (158.3, 165.6),   # the road: Number Thirteen's car among the cars
        '3.45.1': (210.3, 216.3),   # the switchboard of lamps, the Kingdom's line
        '4.9.0': (18.5, 25.0),      # the Superstructure, 2000 on the board
        '4.14.0': (36.6, 46.6),     # the Sewer Brick Road, covers with their years
        '4.26.1': (61.6, 68.0),     # the rig that houses the Dogmatizer
        '4.30.0': (75.1, 81.8),     # the Vulture over the river of cars
        '4.33.2': (100.2, 106.7),   # the porch
        '4.35.0': (106.8, 113.3),   # the porch, held: Number Thirteen's (the held scene lights a lamp every 2 s: a light change)
        '4.47.0': (189.8, 196.2),   # one car on the road, a figure inside
        '5.2.1': (18.7, 25.9),      # the eelMobile
        '5.51.2': (191.9, 198.2)}   # the steel cinema: a parade on its screen

_SHOTS = os.path.join(B.SCR, 'shots-v2.json')
def shots(path):
    """shot boundaries (s) of a film, decoded at 24 fps whatever its own rate (the archive clips run at 29.97 and 25):
    a cut is a frame whose luma difference stands 3.5x over the 12 frames either side, or whose 32-bin histogram jumps
    4x over its neighbours (dissolves, flashes); events closer than 0.5 s are one event."""
    C = json.load(open(_SHOTS)) if os.path.exists(_SHOTS) else {}
    if path not in C:
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', f'fps={FPS},scale=160:90,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
        V = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.float32)[:, 5:85]
        d = np.abs(np.diff(V, axis=0)).mean((1, 2))
        Hs = np.array([np.histogram(v, 32, (0, 255))[0] / v.size for v in V]); hd = .5 * np.abs(np.diff(Hs, axis=0)).sum(1)
        cut = []
        for i in range(len(d)):
            m = np.median(np.concatenate([d[max(0, i - 12):i], d[i + 1:i + 13]])) + .5
            mh = np.median(np.concatenate([hd[max(0, i - 12):i], hd[i + 1:i + 13]])) + .01
            if (d[i] > max(7, 3.5 * m) or hd[i] > max(.2, 4 * mh)) and (not cut or i + 1 - cut[-1] > 12): cut.append(i + 1)
        C[path] = dict(cuts=[c / FPS for c in cut], dur=len(V) / FPS); json.dump(C, open(_SHOTS, 'w'))
    c = C[path]; b = [0.0] + c['cuts'] + [c['dur']]
    return list(zip(b, b[1:]))

def film_moment(o):
    """the film time our sentence is spoken at, and the shot it falls in"""
    part = f"part-{o['part']}"; sp = json.load(open(os.path.join(K, part, 'ernst', 'speech.json')))['lines']
    ln = sp[o['line'] - 1]; import re
    sents = re.findall(r'[^.!?]+[.!?]*', ln['say']); j = int(o['id'].split('.')[2])
    before = sum(len(s.split()) for s in sents[:j])
    t = ln['t0'] + before / (2.2 if o['who'] == 'V' else 2.8)
    T = json.load(open(os.path.join(K, part, 'ernst', 'timing', 'kingdom.json')))
    sh = next((s for s in T['shots'] if s['t0'] <= t < s['t0'] + s['d']), T['shots'][-1])
    return part, t, sh

def clip_len(cid):
    return len(B.fetch_clip(cid)) / SR

def draw(x, top, who_line, big, small=None):
    img = Image.fromarray(np.array(x)); d = ImageDraw.Draw(img, 'RGBA')
    bl = textwrap.wrap(big, 54); sl = textwrap.wrap(small, 76) if small else []
    h = 30 + 30 * len(bl) + 21 * len(sl)
    d.rectangle([0, HH - h - 16, W, HH], fill=(20, 17, 13, 200)); y = HH - h - 8
    d.text((24, y), who_line, font=F(MONO, 13), fill=(214, 170, 120)); y += 22
    for l in bl: d.text((24, y), l, font=F(SERIF_B, 22), fill=(245, 238, 222)); y += 30
    for l in sl: d.text((24, y), l, font=F(SERIF, 15), fill=(190, 180, 160)); y += 21
    tw = d.textlength(top, font=F(MONO, 13)); d.rectangle([W - tw - 30, 12, W - 12, 36], fill=(20, 17, 13, 200))
    d.text((W - tw - 21, 17), top, font=F(MONO, 13), fill=(240, 232, 214))
    return np.asarray(img).tobytes()

def card(lines, d=6.0):
    img = Image.new('RGB', (W, HH), (239, 231, 214)); dr = ImageDraw.Draw(img); y = 110
    for txt, font, size, col, wrap in lines:
        for l in textwrap.wrap(txt, wrap): dr.text((60, y), l, font=F(font, size), fill=col); y += int(size * 1.35)
        y += 10
    return [np.asarray(img).tobytes()] * int(round(d * FPS))

def main():
    D = json.load(open(os.path.join(H, 'found-answers.json')))
    sel = [(o, a) for o, a in FR.pick(D['sentences']) if a['carry'] >= MIN and o['id'] not in DROP and 'All My Babies' not in (a['title'] or '')]
    rng = np.random.default_rng(2026)
    films = sorted({(a['title'], a['year']) for _, a in sel}, key=lambda x: (x[1], x[0]))
    tv = OUT + '.v.mp4'
    enc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', tv], stdin=subprocess.PIPE)
    mix = []; patches = []; frame_at = 0

    def emit(frames, audio, rec):
        nonlocal frame_at
        n = len(frames); ns = n * SR // FPS
        a = np.zeros((ns, 2), np.float32); a[:min(ns, len(audio))] = audio[:ns]
        for f in frames: enc.stdin.write(f)
        mix.append(a); rec.update(rec_in=frame_at, rec_out=frame_at + n); patches.append(rec); frame_at += n
        print(rec['patch_id'], rec['kind'], f"{n / FPS:.2f} s", rec.get('say', '')[:40], flush=True)

    def stereo(x, p=0.0):
        if x.ndim == 2:                                   # already stereo (the room reverb): pan by balance
            return (x * np.array([min(1, 1 - p), min(1, 1 + p)], np.float32)).astype(np.float32)
        g = (p + 1) * np.pi / 4; return np.stack([x * np.cos(g), x * np.sin(g)], 1).astype(np.float32) * 1.414

    # P000: the head card
    fr = card([('THE MECHANICAL RIVERFRONT KINGDOM', MONO, 16, (138, 74, 42), 60),
               ('The Found Cut', SERIF_B, 40, (42, 36, 29), 40),
               (f'{len(sel)} lines of the series, each said by a voice from the archive: first in the Kingdom, then at home, '
                f'in the film it was really said in. {len(films)} films, {films[0][1]}-{max(y for _, y in films)}.', SERIF, 19, (80, 70, 58), 74)], 8.0)
    a = np.zeros((len(fr) * SR // FPS, 2), np.float32); bc = LM.bell_chord(146.8, 4.0)
    a[int(.6 * SR):int(.6 * SR) + len(bc)] += stereo(bc) * .3
    emit(fr, a, dict(patch_id='P000', kind='card', location='title card', entities=[], source=None))

    for k, (o, ans) in enumerate(sel, 1):
        x, t0, t1 = B.cut(ans['clip'], ans['p'], ans['n'])
        xl = B.level(x); gain = float(np.sqrt(np.mean(xl ** 2)) / (np.sqrt(np.mean(x ** 2)) + 1e-12))
        Ls = len(x) / SR
        # ---- A: the animation
        part, tf, _ = film_moment(o)
        fstart, fend = ANIM[o['id']]; nA = int(round((fend - fstart) * FPS)); dA = nA / FPS
        T = json.load(open(os.path.join(K, part, 'ernst', 'timing', 'kingdom.json')))
        mid = (fstart + fend) / 2; sh = next((x for x in T['shots'] if x['t0'] <= mid < x['t0'] + x['d']), T['shots'][-1])
        lead = round(max(1.2, (dA - .4 - Ls) * .4), 2)
        frames = AU.frames(os.path.join(K, part, 'ernst', 'film.mp4'), fstart, nA)
        top = f"{PARTS[o['part']]} · {sh['shot']} · the series' picture"
        fr = [draw(f, top, f"{NAMES.get(o['who'], o['who'])} · in the archive's voice", o['say']) for f in frames]
        ns = nA * SR // FPS; aud = np.zeros((ns, 2), np.float32)
        bed = LM.fade(LM.filt(LM.river(dA + .5, rng, .5), 'lowpass', 800), .25, .25)[:ns]
        aud[:len(bed)] += stereo(bed) * .05
        rt, wet = ROOM.get(sh.get('room') or 'card', (.6, .12))
        v = LM.reverb(xl, rt, wet); i0 = int(lead * SR); k1 = min(len(v), ns - i0)
        aud[i0:i0 + k1] += stereo(v[:k1], PAN.get(o['who'], 0.0)) * .9
        # the projector gate that carries the cut into the archive: 18 ticks a second over the last 0.4 s
        for tk in np.arange(dA - .4, dA, 1 / 18):
            nt = LM.filt(LM.needle_tick(rng, .02), 'lowpass', 9000); nt[:88] *= np.linspace(0, 1, 88)   # 2 ms attack: no full-band click for the encoder to overshoot
            j = int(tk * SR); m = min(len(nt), ns - j)
            if m > 0: aud[j:j + m] += stereo(nt[:m]) * .25
        emit(fr, aud, dict(patch_id=f'P{2 * k - 1:03d}', kind='animation', line=o['id'], who=o['who'], part=o['part'], say=o['say'],
                           location=f"{part} · {sh['shot']} ({sh.get('room')})", source=dict(file=f'{part}/ernst/film.mp4', t_in=round(fstart, 3),
                           t_out=round(fstart + nA / FPS, 3)), line_in_film=round(tf, 2), voice_at=lead, voice_s=round(Ls, 3), carry=ans['carry']))
        # ---- B: the archive, at home
        span = t1 - t0; Lc = clip_len(ans['clip'])
        cp = os.path.join(B.CLIPS, ans['clip'] + '.mp4'); SH = shots(cp)
        sa, sb = next(((a_, b_) for a_, b_ in SH if a_ <= (t0 + t1) / 2 < b_), (0.0, Lc))
        # the window: 8-10 s around the sentence, inside its shot when the shot is long enough; the picture never
        # leaves the shot: where the window runs past it (a shot under the floor, or a voice carried over a cut) the
        # shot's first or last frame holds while the source sound runs on
        dB = clamp(span + 5.0, 8.0, 10.0)
        if sb - sa < dB: dB = max(6.0, min(dB, sb - sa), span + 2.0)
        s0 = clamp(t0 - (dB - span) * .4, sa, max(sa, sb - dB)) if sb - sa >= dB else t0 - (dB - span) * .4
        s0 = clamp(min(s0, t0 - .3), 0.0, max(0.0, Lc - dB)); s1 = s0 + dB
        if s1 < t1 + .3: s0 = max(0.0, t1 + .3 - dB); s1 = s0 + dB
        nB = int(round(dB * FPS)); ns = nB * SR // FPS
        p0, p1 = max(s0, sa + 5 / FPS), min(s1, sb - 5 / FPS)    # the picture: inside the shot only (5 frames clear of its cuts: seeking a 29.97 fps source lands ~0.1 s early)
        head = int(round((p0 - s0) * FPS)); tail = nB - head - int(round((p1 - p0) * FPS))
        body = AU.frames(cp, p0, nB - head - max(0, tail))
        frames = [body[0]] * head + body + [body[-1]] * max(0, tail)
        frames = frames[:nB]
        top = f"found · {ans['title']}, {ans['year']}"
        fr = [draw(f, top, f"THE ARCHIVE, AT HOME · {PARTS[o['part']]}", '“' + ans['said'] + '”', 'answers: “' + o['say'] + '”') for f in frames]
        raw = B.fetch_clip(ans['clip'])[int(s0 * SR):int(s0 * SR) + ns].astype(np.float32) * gain
        raw = LM.fade(raw, .02, .35) if len(raw) > SR else raw
        aud = np.zeros((ns, 2), np.float32); aud[:len(raw)] += stereo(raw) * .9
        emit(fr, aud, dict(patch_id=f'P{2 * k:03d}', kind='archive', line=o['id'], who=o['who'], part=o['part'], say=o['say'], said=ans['said'],
                           title=ans['title'], year=ans['year'], clip=ans['clip'], location=f"{ans['title']} ({ans['year']})",
                           source=dict(file=ans['clip'] + '.mp4', url=ans['video'], t_in=round(s0, 3), t_out=round(s0 + nB / FPS, 3)),
                           voice_at=round(t0 - s0, 3), voice_s=round(span, 3), carry=ans['carry'], shot=[round(sa, 2), round(sb, 2)], hold_head_s=round(head / FPS, 2), hold_tail_s=round(max(0, tail) / FPS, 2)))
    # tail card: the films
    cols = [f'{t}, {y}' for t, y in films]
    fr = card([('FOUND IN', MONO, 16, (138, 74, 42), 60)] + [(' · '.join(cols), SERIF, 15, (80, 70, 58), 104)] +
              [('Picture: the series (SCION 03 collage). Voices and footage: the films above, from the archive. Cut by meaning.', MONO, 12, (122, 110, 94), 120)], 8.0)
    a = np.zeros((len(fr) * SR // FPS, 2), np.float32); gl = LM.eelman_glide(5.0, 196.0, 293.7)
    a[int(1.0 * SR):int(1.0 * SR) + len(gl)] += stereo(gl) * .1
    emit(fr, a, dict(patch_id=f'P{2 * len(sel) + 1:03d}', kind='card', location='end card', entities=[], source=None))
    enc.stdin.close(); enc.wait()
    # ---- the master: to -17 LUFS integrated, the true-peak limiter at -2 dBTP (the archive's crackle makes intersample overs)
    M = np.concatenate(mix); g = 1.0
    for _ in range(6):
        y = LMT.limit_tp(M * g, -2.0); g *= 10 ** ((-17.0 - LM.lufs(y)) / 20)
    M = np.clip(LMT.limit_tp(M * g, -2.0), -1, 1)
    ta = OUT + '.wav'
    with wave.open(ta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', ta, '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', MASTER], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tv, '-i', MASTER, '-map', '0:v', '-map', '1:a', '-c', 'copy',
                    '-shortest', '-movflags', '+faststart', OUT], check=True)     # the film carries the master itself
    os.remove(tv); os.replace(ta, '/tmp/claude-0/s/829919379808/scratchpad/found-cut-master.wav')
    json.dump(dict(fps=FPS, frames=frame_at, duration=round(frame_at / FPS, 3), dropped=DROP, patches=patches),
              open(os.path.join(H, 'found-cut.json'), 'w'), indent=1)
    print('wrote', OUT, f'{frame_at / FPS:.1f} s', len(patches), 'patches')

if __name__ == '__main__': main()
