#!/usr/bin/env python3
"""Kingdom Prologue · Ernst. The series rules carried over (kingdom/SERIES.md, part-0/BRIEF.md), measured on the final
film.mp4, the timing and the other reports where they can be measured. Writes checks.json. Run by render.py last.
  python3 build/check.py

  archive      no Kingdom heading or year over archive film: the year box (its two vertical 2 px edges) is absent from
               every interlude frame before the cut into the square, and present in every frame after it
  narrator     one speaker, the series Vulture voice (am_liam at 0.8; never am_onyx or bm_lewis); at most about a dozen
               short lines (<= 12 lines, each <= 20 words)
  held_quiet   no speech inside the held scene: no narrator line overlaps it, and the recogniser heard no words in it
  held_frames  the held scene is 720 contiguous frames whose start frame is recorded (from invariants.json)
  level, size  integrated loudness, true peak and size (from invariants.json)
Judged, not measured here (method.md): signatures cropped or painted out; nothing passes as Druid Hill or Atlanta."""
import os, sys, json, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'series'), HERE]
import voice as V
import render as R
FPS = 24; FILM = os.path.join(ROOT, 'film.mp4'); W, H = 960, 540
T = json.load(open(os.path.join(ROOT, 'timing', 'kingdom.json')))


def decode(ss, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', FILM, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'gray', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape((-1, H, W)).astype(np.float32)


def main():
    out = {}
    # archive film never carries the Kingdom's heading or year
    il = next(s for s in T['shots'] if s['shot'] == 'interlude'); cu = {c['k']: c for c in il['cues']}
    g = decode(il['t0'], il['nf'])
    sw = int(round(cu['night']['at'] * FPS))
    def box(fr):            # the year box's two vertical edges (series/interlude.py: rectangle W-210..W-26, 40..112, width 2)
        return bool((fr[44:108, W - 210:W - 208] < 90).mean() > .9 and (fr[44:108, W - 27:W - 25] < 90).mean() > .9)
    before = [box(g[k]) for k in range(min(sw - 1, len(g)))]; after = [box(g[k]) for k in range(sw + 1, len(g))]
    out['archive'] = dict(ok=not any(before) and len(after) > 0 and all(after), frames_before_cut=len(before), year_box_seen_before=int(sum(before)),
                          frames_after_cut=len(after), year_box_seen_after=int(sum(after)),
                          labels_printed_under_the_archive=[c[3] for c in R.INTERLUDE_CLIPS])
    # the narrator
    cast = T['cast']; L = [ln for s in T['shots'] for ln in s.get('lines', [])]
    nw = [len(V.words(ln['say'])) for ln in L]
    out['narrator'] = dict(ok=set(cast) == {'V'} and cast['V']['voice'] == 'am_liam' and abs(cast['V']['speed'] - .8) < 1e-6
                           and all(c['voice'] not in ('am_onyx', 'bm_lewis') for c in cast.values()) and len(L) <= 12 and max(nw) <= 20,
                           speakers=sorted(cast), voice=cast['V']['voice'], speed=cast['V']['speed'], lines=len(L), words_per_line=nw)
    # the held scene is quiet of speech
    sc = next(s for s in T['shots'] if s['shot'] == 'scene'); a, b = sc['t0'], sc['t0'] + sc['d']
    over = [ln['say'] for s in T['shots'] for ln in s.get('lines', []) if s['t0'] + ln['t1'] > a and s['t0'] + ln['t0'] < b]
    sp = json.load(open(os.path.join(ROOT, 'speech.json')))
    heard = sp.get('words_heard_inside_held_scene', [])
    out['held_quiet'] = dict(ok=not over and not heard, lines_overlapping=over, words_heard=heard)
    inv = json.load(open(os.path.join(ROOT, 'invariants.json')))
    out['held_frames'] = dict(ok=inv['scene_frames'] == 720 and sc['nf'] == 720 and inv['scene_start_frame'] == sc['f0'],
                              start_frame=inv['scene_start_frame'], frames=sc['nf'])
    out['level'] = inv.get('loudness'); out['size_bytes'] = inv['size_bytes']; out['size_ok'] = inv['size_bytes'] < 45 * 1024 * 1024
    out['frame_count_ok'] = inv['frame_count_ok']
    out['all_ok'] = bool(all(out[k]['ok'] for k in ('archive', 'narrator', 'held_quiet', 'held_frames')) and out['level']['lufs_ok']
                         and out['level']['true_peak_ok'] and out['size_ok'] and out['frame_count_ok'])
    out['judged_not_measured'] = ["engravers' signatures cropped away or painted out (sources.json lists each; stills checked by eye)",
                                  'nothing passes as Druid Hill or Atlanta: the hill, the road and the survey are drawn, unnamed, with the film\'s own numbers']
    json.dump(out, open(os.path.join(ROOT, 'checks.json'), 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print('checks:', {k: (v['ok'] if isinstance(v, dict) and 'ok' in v else v) for k, v in out.items() if k not in ('level', 'judged_not_measured')}, out['level'])


if __name__ == '__main__':
    main()
