#!/usr/bin/env python3
"""SCION 069 · cuts the source seconds actually used out of the cached whole films (fetch.py) into sources/, grey, no sound
(the archive files carry none we use), downscaled, H.264. render.py reads only these. Each trimmed clip keeps its source in-point
in segments.json, so every frame on screen maps back to a second of a named film."""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CACHE = os.environ.get('FETCH_CACHE', '/tmp/claude-0/s/829919379808/scratchpad/dl')
OUT = os.path.join(ROOT, 'sources')

# clip: (cached film, source in s, source out s, width, height, what it plays)
SEGMENTS = {
    'big_ring_sledge': ('big_ring.mp4', 283.9, 291.6, 640, 480, 'the Sky Saw (a smith swinging a sledge on the weld), the 9.2 s insert, the final register'),
    'time_checks': ('time_checks.mp4', 18.0, 36.0, 640, 480, 'the twelve souls (women passing the time clock)'),
    'steam_hammer': ('steam_hammer.mp4', 40.0, 52.0, 640, 480, 'the Control Tower (the hammer frame and the glowing billet)'),
    'guide_box': ('guide_box.mp4', 55.0, 67.0, 640, 480, 'the square hole (the ladle pouring)'),
    'coil_winding': ('coil_winding.mp4', 35.0, 49.0, 640, 480, 'the Sky Stitcher (a winder at her machine)'),
    'aisle': ('aisle.mp4', 14.0, 42.0, 320, 240, 'the first hole (the travelling view down the aisle)'),
    'generator_hook': ('generator.mp4', 110.0, 120.0, 640, 480, 'the hook (a crane shackle on its chain)'),
    'market_cars': ('market_street.mp4', 100.0, 124.0, 320, 240, 'the river: thirteen frames of a film strip'),
    'market_walker': ('market_street.mp4', 351.0, 361.0, 640, 480, 'the thirteenth soul (a man walking ahead of the cable car)'),
    'manhatta_clouds': ('manhatta.ogv', 557.2, 565.8, 400, 300, 'the sky (sunset clouds over the harbour)'),
}

def main():
    os.makedirs(OUT, exist_ok=True); rec = {}
    for k, (f, a, b, w, h, what) in SEGMENTS.items():
        dst = os.path.join(OUT, k + '.mp4')
        if not os.path.exists(dst):
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a}', '-i', os.path.join(CACHE, f), '-t', f'{b - a}', '-an',
                            '-vf', f'scale={w}:{h},format=gray', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', dst], check=True)
        rec[k] = dict(film=f, source_in=a, source_out=b, width=w, height=h, plays=what, file=f'sources/{k}.mp4', bytes=os.path.getsize(dst))
    json.dump(rec, open(os.path.join(HERE, 'segments.json'), 'w'), indent=1)
    print(sum(r['bytes'] for r in rec.values()) / 1e6, 'MB')

if __name__ == '__main__':
    main()
