#!/usr/bin/env python3
"""The critic's packet for one swarm's film: what a critic who can see but cannot hear needs to judge it.
Frame sheets every 0.5 s, a sheet at each score event (with the frames either side), a spectrogram with the score's events
marked, and the onset list. Nothing from the builder's notes or code.
  python3 tools/critic_packet.py <swarm-folder> <round>"""
import os, sys, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)

def frames_at(film, ts, size=(384, 216)):
    out = []
    for t in ts:
        raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{max(0, t):.3f}', '-i', film, '-frames:v', '1', '-s', f'{size[0]}x{size[1]}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        out.append(Image.frombytes('RGB', size, raw) if len(raw) == size[0] * size[1] * 3 else Image.new('RGB', size))
    return out

def sheet(ims, labels, cols, path):
    w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols; S = Image.new('RGB', (cols * w, rows * (h + 20)), (20, 20, 20)); d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(ims, labels)):
        x, y = (i % cols) * w, (i // cols) * (h + 20); S.paste(im, (x, y + 20)); d.text((x + 4, y + 2), lb, fill=(240, 240, 200), font=FONT)
    S.save(path, quality=86)

def spectrogram(film, sc, path):
    x = C.read_audio(film); n = 2048; hop = 512; win = np.hanning(n)
    fr = np.lib.stride_tricks.sliding_window_view(x, n)[::hop] * win
    S = 20 * np.log10(np.abs(np.fft.rfft(fr, axis=1)) + 1e-6).T[:400]          # up to ~8.6 kHz
    S = np.clip((S - S.max() + 80) / 80, 0, 1)[::-1]
    img = Image.fromarray((S * 255).astype(np.uint8)).resize((1800, 400)).convert('RGB'); d = ImageDraw.Draw(img)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(2205) / 2205, 'same'))[::245]; rdb = 20 * np.log10(rms + 1e-6)
    env = Image.new('RGB', (1800, 120), (10, 10, 10)); de = ImageDraw.Draw(env)
    xs = np.linspace(0, 1799, len(rdb)); ys = 118 - np.clip((rdb + 60) / 60, 0, 1) * 110
    de.line(list(zip(xs, ys)), fill=(120, 220, 120), width=1)
    full = Image.new('RGB', (1800, 560), (0, 0, 0)); full.paste(img, (0, 20)); full.paste(env, (0, 430)); d = ImageDraw.Draw(full)
    for e in sc['events']:
        px = int(e['t'] / sc['duration'] * 1799); col = (255, 80, 80) if e['what'] == 'no_thirteenth_stroke' else (255, 210, 60)
        d.line([(px, 20), (px, 550)], fill=col, width=1)
    for t in range(0, 31, 2): d.text((int(t / 30 * 1790), 2), f'{t}s', fill=(220, 220, 220), font=FONT)
    d.text((4, 540), 'spectrogram 0-8.6 kHz (top) · loudness dB, -60..0 (bottom) · yellow: score events · red: the empty 13th-stroke slot', fill=(200, 200, 200), font=FONT)
    full.save(path)

def main():
    sw, rnd = sys.argv[1], int(sys.argv[2]); d = os.path.join(C.ROOT, sw); film = os.path.join(d, 'film.mp4'); sc = C.score()
    out = os.path.join(d, 'reviews', f'packet-r{rnd}'); os.makedirs(out, exist_ok=True)
    ts = [i * .5 for i in range(60)]
    for k, (a, b) in enumerate([(0, 30), (30, 60)]):
        sheet(frames_at(film, ts[a:b]), [f'{t:.1f} s' for t in ts[a:b]], 5, os.path.join(out, f'sheet-{k + 1}.jpg'))
    evs = [e for e in sc['events'] if not e['what'].startswith(('stroke_', 'stitch_')) or e['what'] in ('stroke_1', 'stroke_12', 'stitch_1', 'stitch_5')]
    ims, lbs = [], []
    for e in evs:
        for dt in (-.25, 0, .25):
            ims += frames_at(film, [e['t'] + dt], (320, 180)); lbs.append(f"{e['what']} {e['t'] + dt:.2f}s")
    sheet(ims, lbs, 6, os.path.join(out, 'events.jpg'))
    spectrogram(film, sc, os.path.join(out, 'sound.png'))
    snd = C.sound_report(sc, film); json.dump(snd, open(os.path.join(out, 'sound-measured.json'), 'w'), indent=1)
    print('packet', out, os.listdir(out))

if __name__ == '__main__': main()
