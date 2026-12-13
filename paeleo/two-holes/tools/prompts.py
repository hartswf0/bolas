#!/usr/bin/env python3
"""The four swarms of PAE-10 are the existing SCION prompts, run as written. Each prompt.md is the operator's prompt copied
from the catalogue (paeleo/scion/swarms.json or paeleo/allways/scion/scion-allways.json), not retyped, with this run's
inputs filled in a block inserted before section 1. Writes <swarm>/prompt.md and swarms.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..'); PAE = os.path.join(ROOT, '..')
scion = {str(s['id']): s for s in json.load(open(os.path.join(PAE, 'scion', 'swarms.json')))}
aw = json.load(open(os.path.join(PAE, 'allways', 'scion', 'scion-allways.json')))
aw = aw if isinstance(aw, list) else next(v for v in aw.values() if isinstance(v, list))
allways = {str(int(s['id'])): s for s in aw}

COMMON = dict(
 WORK='PAE-10, *The two holes in the sky*: the scene in `EKPHRASIS.txt`, built frame by frame to `score/two-holes-score.json` '
      '(30.0 s, 24 fps, 720 frames; made by SCION 48). The world is Clark Ashton\'s Mechanical Riverfront Kingdom on Druid Hill, '
      'North Druid Hills Road, DeKalb County, Georgia: the road as the Mechanical River, the commuters as souls in transit, the '
      'three towers of Faith in Industry (1996): the Sky Saw opens the sky, the Control Tower gathers souls, the Sky Stitcher '
      'sutures an opening when an ideology turns toxic. The square hole is the Superstructure\'s (the backyard citadel that '
      'manufactures belief and sends it out on lines); its hook is the hook of the Redemption Chandelier; the thirteenth is '
      'Number 13, who took the hook and broke free. Those names and functions are Ashton\'s, from his own accounts. The law the '
      'scene proves is this run\'s proposal, not his: **unity may be passed through but never held**. The first hole is opened '
      'by strokes from the ground and the twelve pass through one moment of unison and out of it; the second is opened by '
      'broadcast and holds them in step; the hoist needs all thirteen, the thirteenth will not lock, and its refusal is what '
      'tells the Stitcher which hole to close.',
 DELIVERY='`film.mp4`, 960×540, 24 fps, exactly 720 frames (30.0 s), H.264 + AAC stereo. With every frame, hand the label mask '
          'to `tools/common.py` `Meter.frame()` (labels in its docstring; a downscale of 2 or 4 is fine). Frames outside the '
          'master geography (cards, inserts) may be passed with `skip=True`; every event must still be found in measured frames '
          'within ±0.25 s. Write `invariants.json` from `Meter.report(sound_report(...))`, stills with `common.stills()`, '
          '`method.md` (thesis, what it is made of, measured, judged-not-measured, known limits), `sources.json` (every outside '
          'fragment: title, maker, year, archive id and URL, licence or public-domain basis, which seconds or which region was '
          'used, every transformation), and keep all build code in `build/`.',
 RESOURCES='Python 3 with numpy, Pillow and scipy; ffmpeg; Chromium with Playwright. Shared and read-only: `EKPHRASIS.txt`, '
           '`score/two-holes-score.json`, `tools/common.py` (sound primitives, measurement, the mux; it does not draw). '
           'Network: archive.org (search API, item downloads) and commons.wikimedia.org / upload.wikimedia.org (API) are '
           'reachable; loc.gov answers automated requests with a challenge page, dlg.usg.edu and workwithsounds.eu are blocked. '
           'Neither the builder nor the critics can hear: judge sound by its measured onsets, levels and spectra, and say so. '
           'The artist\'s ten photographs of the Kingdom are not in this session: do not imitate photographs of Ashton\'s '
           'sculptures; build the towers from the swarm\'s own language and Ashton\'s published descriptions.',
 RIGHTS='Use only: (a) works in the US public domain according to their archive (images and films published before 1931; '
        'sound recordings published before 1926); (b) CC0 or CC BY works, credited in `sources.json` and in the film\'s last '
        'seconds or method; (c) the swarm\'s own drawing and synthesis. Unknown is not permission. No WSB-TV newsfilm, no '
        'recordings by Ashton or the BooHoo Ramblers, no GPB footage. Nothing outside may be presented as footage of Druid '
        'Hill, Atlanta or Ashton.',
)
SW = [
 dict(key='s03-ernst', src='scion', id='3', dir='Build the scene as a collage novel in the manner of *Une semaine de bonté*: '
      'nineteenth-century wood engravings and steel engravings (machinery catalogues, telephone exchanges, Doré, anatomical '
      'and astronomical plates, *Scientific American* and *La Nature* plates), joined so the seams feel continuous. Each tower '
      'is a hybrid noun (the Saw is part steam hammer, part saint; the Stitcher part sewing machine, part heron or crane). '
      'One hybrid image must cause the next: the motif that repeats in changed function is the hole (an engraved sky torn open, '
      'then a square of the same sky cut out, then sewn). The souls are engraved figures cut from their own plates. The '
      'Ernst proof scene in section 4 is replaced by this run\'s scene; its demand (three beats, one motif repeating in '
      'changed function, a character crossing from one engraving into another) stands.'),
 dict(key='s06-whitney', src='scion', id='6', dir='The souls are the orchestra. The score already gives every soul its own '
      'frequency (0.50 + 0.03 i Hz for the twelve, 0.80 Hz for the thirteenth) and the one moment they share a phase (11.0 s); '
      'the voice imposes 0.50 Hz from 16.0 to 24.4 s. Make the harmonic structure the drama: differential rates, the single '
      'unison, the forced lock that is visibly wrong (motion without development), and the thirteenth at its own rate. Towers, '
      'holes, river and hook are drawn in the same harmonic, point-and-line language. Whitney\'s proof scene in section 4 is '
      'replaced by this scene; its demand (a phase relation creating approach, interference and reunion) stands.'),
 dict(key='s47-sound-to-action', src='scion', id='47', dir='Build the sound first and let it cause every action. The Saw\'s '
      'strokes are struck sounds; the thirteenth stroke is a measured silence. The congregation of the first hole is '
      'shape-note singing in spirit: called numbers, parts that do not quite agree, the beating between voices. The voice of '
      'the second hole is one voice on a line, a broadcast or a telephone. A candidate recording: *The Royal Telephone*, the '
      'Berge Sisters, 1922 (archive.org 78_the-royal-telephone_the-berge-sisters-f-m-lehman_gbia0438756b; US public domain as '
      'a recording published before 1926 — verify the date on the label image). Other sound is the swarm\'s own synthesis or '
      'public-domain or CC recordings. The Stitcher\'s five stitches are heard. Visemes are not required; gesture timing is. '
      'The swarm\'s own proof scene in section 4 is replaced by this scene.'),
 dict(key='a069-a-movie', src='allways', id='69', dir='Make the scene from explicitly unrelated recordings and make its '
      'construction encounterable. Candidate public-domain footage on archive.org: the Westinghouse Works films (1904, '
      'Billy Bitzer: *Girls Taking Time Checks*, *Steam Hammer*, *Welding the Big Ring*, *Coil Winding Machines*, *Casting a '
      'Guide Box*, *Panorama of Machine Co. Aisle*), and other films published before 1931 that the swarm finds. These are '
      'Pittsburgh in 1904, not Atlanta: the film must not let them pass as Druid Hill. Souls, holes, line and hook may be '
      'matted from the footage (a worker cut out of *Girls Taking Time Checks* can be a soul) or drawn over it; every '
      'apparent causal edge is marked observed, fictional or editorial in `edges.json`. Interruption cards are allowed as '
      'skipped frames. The operator\'s proof scene is replaced by this scene; its protected conditions stand.'),
]

def filled(s):
    i = s['dir']
    return (f"## INPUT · this run (PAE-10)\n\n- `[WORK]`: {COMMON['WORK']}\n- `[DIRECTION_AND_REFERENCES]`: {i}\n"
            f"- `[DELIVERY]`: {COMMON['DELIVERY']}\n- `[RESOURCES]`: {COMMON['RESOURCES']}\n- `[RIGHTS_SCOPE]`: {COMMON['RIGHTS']}\n\n"
            "The five invariants in `BRIEF.md` are measured on the film's own label masks and audio by `tools/common.py`. They only "
            "show that the description survived; whether the film is good is for an independent critic, who sees the film, "
            "`BRIEF.md` and this prompt, never the builder's notes.\n\n")

def main():
    out = []
    for s in SW:
        src = scion[s['id']] if s['src'] == 'scion' else allways[s['id']]
        p = src['prompt']; k = p.index('## 1 ·')
        text = p[:k] + filled(s) + p[k:]
        os.makedirs(os.path.join(ROOT, s['key']), exist_ok=True)
        open(os.path.join(ROOT, s['key'], 'prompt.md'), 'w').write(text)
        out.append(dict(key=s['key'], catalogue=('paeleo/scion/swarms.json' if s['src'] == 'scion' else 'paeleo/allways/scion/scion-allways.json'),
                        id=s['id'], title=src['title'], lineage=src.get('lineage'), words_verbatim=len(p.split()), words_input=len(filled(s).split()), prompt=text))
        print(s['key'], src['title'], len(p.split()), '+', len(filled(s).split()), 'words')
    json.dump(out, open(os.path.join(ROOT, 'swarms.json'), 'w'), indent=1, ensure_ascii=False)

if __name__ == '__main__': main()
