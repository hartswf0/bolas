#!/usr/bin/env python3
"""SCION 069 · the records: edl.json (every shot and every layer of the composite, with film in/out, source and source seconds,
function and transforms), edges.json (every apparent causal edge, marked observed / fictional / editorial) and sources.json (every
source: title, maker, year, archive id and URL, PD basis, source seconds used, every transformation). Built from what render.py
actually drew (build/frames.json), so the record cannot drift from the film."""
import json, os
import stage as ST
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FPS = 24

SRC = {   # clip -> archive key, title, maker, year, place, what it shows as filmed
    'big_ring_sledge': ('big_ring', 'Welding the Big Ring', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, East Pittsburgh / Pittsburgh area, Pennsylvania',
                        'smiths and helpers welding a large iron ring over a fire; one smith swings a sledge on the weld'),
    'time_checks': ('time_checks', 'Girls Taking Time Checks', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, Pittsburgh area, Pennsylvania',
                    'women workers filing past a time clock at a shift change'),
    'steam_hammer': ('steam_hammer', 'Steam Hammer', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, Pittsburgh area, Pennsylvania',
                     'a forging crew turning a glowing billet under a steam hammer'),
    'guide_box': ('guide_box', 'Casting a Guide Box', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, Pittsburgh area, Pennsylvania',
                  'a ladle pouring molten iron into a mould'),
    'coil_winding': ('coil_winding', 'Coil Winding Machines', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, Pittsburgh area, Pennsylvania',
                     'women operating rows of coil winding machines'),
    'aisle': ('aisle', 'Panorama of Machine Co. Aisle', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse Machine Co. works, Pittsburgh area, Pennsylvania',
              'a travelling view down a machine-shop aisle'),
    'generator_hook': ('generator', 'Assembling a Generator', 'G. W. "Billy" Bitzer, camera; American Mutoscope & Biograph Co. (Westinghouse Works series)', 1904, 'Westinghouse works, Pittsburgh area, Pennsylvania',
                       'a crane shackle lowered on its chain over a generator frame'),
    'market_cars': ('market_street', 'A Trip Down Market Street (Before the Fire)', 'Miles Brothers (Harry, Herbert, Earle and Joe Miles)', 1906, 'Market Street, San Francisco, California',
                    'the view from the front of a cable car travelling down Market Street: carriages, automobiles, pedestrians'),
    'market_walker': ('market_street', 'A Trip Down Market Street (Before the Fire)', 'Miles Brothers (Harry, Herbert, Earle and Joe Miles)', 1906, 'Market Street, San Francisco, California',
                      'a man in a bowler hat walking ahead of the cable car along the tracks'),
    'manhatta_clouds': ('manhatta', 'Manhatta', 'Paul Strand and Charles Sheeler', 1921, 'New York harbour, New York',
                        'sunset clouds over the harbour (the shot after the intertitle "Gorgeous clouds of sunset!")'),
}
ROLE = {  # role -> (what it plays in the scene, function, base transforms)
    'sky': ('the sky', 'cue', ['grey -> silver tone', 'crop box (0,18)-(400,158) of 400x300, scaled to 960x353', 'ping-pong at x0.8', 'per-frame flicker of its own']),
    'hole1': ('the first hole (the Saw\'s)', 'reaction', ['sepia tone', 'crop (0,70)-(320,177) of 320x240', 'matted into an ellipse that opens with the score', 'red drawn rim', 'ping-pong']),
    'hole2': ('the square hole (the Superstructure\'s)', 'cue', ['sepia tone', 'crop (180,40)-(400,260)', 'matted square; grows from its centre 13.5-14.5 s; each stitch covers a fifth from the top', 'red drawn rim and red drawn seams', 'loop']),
    'saw': ('the Sky Saw', 'cue', ['sepia tone, gamma 0.8', 'crop (35,20)-(205,440)', 'before 1.65 s slowed x0.5; after 8.85 s a freeze frame']),
    'tower': ('the Control Tower', 'cue', ['sepia tone', 'crop (150,40)-(390,350)', 'loop']),
    'stitcher': ('the Sky Stitcher', 'action', ['sepia tone', 'crop x 525-625, bottom-anchored; the crop grows upward with the reach (reveals more of the source frame)', 'red drawn arm and needle', 'loop']),
    'hook': ('the hook', 'action', ['sepia tone', 'tracked crop 124x210 around the shackle (hand keyframes)', 'played x1.2 while descending; freeze frame from 20.0 s', 'matted rectangle moved along the drawn line']),
    'soul_13': ('the thirteenth soul', 'reaction', ['blue tone', 'tracked crop 116x204 around the walker (hand keyframes)', 'slowed x0.5 and looped (jumps back every 7.2 s)', 'matted rectangle moved by the score (rise, own 0.80 Hz sway, descent)']),
    'insert': ('interruption: the empty slot of the thirteenth stroke', 'action', ['sepia tone', 'full frame 640x480 scaled to 720x540, native speed', 'aligned so the blow at source 289.96 s lands at film 9.2 s', 'no sound']),
    'register': ('final register', 'aftermath', ['sepia tone', 'full frame scaled to 400x300', 'x0.9 speed', 'beside the typed register of sources']),
}
for i in range(12): ROLE[f'soul_{i + 1:02d}'] = (f'soul {i + 1} of the twelve', 'reaction', ['sepia tone', 'crop 117x205 around a passing worker', 'own time offset, looped; one common frame for all twelve at 10.92-11.08 s and while in step', 'matted rectangle moved by the score (rise, sway, lock, descent)'])
for i in range(13): ROLE[f'car_{i + 1:02d}'] = (f'car {i + 1} (a frame of the film strip that plays the river)', 'cue', ['blue tone', 'crop (50,40)-(270,235) of 320x240', 'own time offset, looped; x3 speed after 28.0 s', 'set in a drawn film strip with sprocket holes and edge print'])
for k in range(12): ROLE[f'saw_stroke_{k + 1:02d}'] = (f'the Sky Saw, stroke {k + 1}', 'action', ['sepia tone, gamma 0.8', 'crop (35,20)-(205,440)', 'spliced: 0.35 s before to 0.25 s after one blow, so the sledge lands on the stroke', 'red splice marks on the first frame'])

def runs(frames):
    """per role: contiguous runs of frames -> film in/out, clip, source seconds"""
    out = []; openr = {}
    for fr in frames + [dict(f=len(frames), layers={})]:
        f = fr['f']
        for r in list(openr):
            if r not in fr['layers'] or fr['layers'][r][2] != openr[r]['mode'] or fr['layers'][r][0] != openr[r]['clip']:
                o = openr.pop(r); o['film_out'] = round(f / FPS, 4); out.append(o)
        for r, (clip, ss, mode) in fr['layers'].items():
            if r in openr: openr[r]['ss'].append(ss)
            else: openr[r] = dict(role=r, clip=clip, mode=mode, film_in=round(f / FPS, 4), ss=[ss])
    for o in out:
        ss = o.pop('ss'); o['source_first'] = ss[0]; o['source_last'] = ss[-1]; o['source_min'] = min(ss); o['source_max'] = max(ss)
    return sorted(out, key=lambda o: (o['film_in'], o['role']))

def main():
    frames = json.load(open(os.path.join(HERE, 'frames.json')))
    seg = json.load(open(os.path.join(HERE, 'segments.json')))
    am = json.load(open(os.path.join(HERE, 'archive_meta.json')))
    cm = json.load(open(os.path.join(HERE, 'commons_meta.json'))) if os.path.exists(os.path.join(HERE, 'commons_meta.json')) else {}
    sc = json.load(open(os.path.join(ROOT, '..', 'score', 'two-holes-score.json')))
    # --- the cut: full-frame shots
    cut = []; prev = None
    for fr in frames:
        if fr['kind'] != prev: cut.append(dict(kind=fr['kind'], f_in=fr['f'])); prev = fr['kind']
        cut[-1]['f_out'] = fr['f'] + 1
    labels = {'master': 'the composite (master geography, measured)', 'card': 'opening card (skipped by the Meter)',
              'insert': 'interruption: the smith as filmed (skipped by the Meter)', 'register': 'final register of sources (skipped by the Meter)'}
    for c in cut: c.update(film_in=round(c['f_in'] / FPS, 4), film_out=round(c['f_out'] / FPS, 4), what=labels[c['kind']])
    # --- the function chain of the scene, in film time (the montage grammar the composite performs)
    chain = [
        dict(film_in=0.0, film_out=2.0, function='cue', what='thirteen cars crawl (a film strip of Market Street, 1906); three strips stand on a drawn hill; the smith rests'),
        dict(film_in=1.65, film_out=8.85, function='action', what='twelve blows of the smith, spliced onto the twelve strokes (one splice every 0.6 s)'),
        dict(film_in=2.0, film_out=9.2, function='reaction', what='at each blow a worker from the time-clock line rises out of a frame of the strip; the first hole widens'),
        dict(film_in=9.0417, film_out=9.4167, function='action (interruption)', what='the smith as filmed, at his own speed: his next blow lands at 9.2 s, unheard, and nothing rises'),
        dict(film_in=9.4167, film_out=13.5, function='aftermath', what='the twelve sway at their own rates; for 4 frames at 11.0 s they show one and the same frame'),
        dict(film_in=13.5, film_out=16.0, function='cue', what='a square hole opens onto a ladle pouring; a red line comes down; a voice (synthesised) begins'),
        dict(film_in=15.0, film_out=24.4, function='reaction', what='one by one the twelve windows switch to one common frame: they are in step'),
        dict(film_in=17.5, film_out=20.0, function='action', what='a crane shackle (1904) comes down the drawn line and freezes above the thirteenth'),
        dict(film_in=18.0, film_out=24.4, function='reaction', what='a man walking down Market Street (1906), slowed, rises from the last frame of the strip and keeps his own gait'),
        dict(film_in=21.5, film_out=24.4, function='action', what='the Stitcher strip grows upward, a red needle reaches, five red seams close the square hole'),
        dict(film_in=24.4, film_out=28.67, function='aftermath', what='the line falls; the twelve windows return to their own offsets and come down; the strip runs three times faster'),
        dict(film_in=28.67, film_out=30.0, function='aftermath', what='register: the smith at rest, as filmed, beside where every fragment came from; the motor runs down'),
    ]
    layers = runs(frames)
    for l in layers:
        what, fn, tr = ROLE[l['role']]; s = seg[l['clip']]
        l.update(plays=what, function=fn, source_clip=s['file'], source_film=SRC[l['clip']][1], source_year=SRC[l['clip']][3],
                 source_in=l['source_min'], source_out=l['source_max'],
                 transforms=tr + [f"time mapping: {l['mode']}"])
    edl = dict(note='Times in seconds. film_in/out: this film (24 fps, 720 frames). source_in/out: seconds of the archive file named in sources.json '
                    '(the trimmed clip in sources/ starts at segments[clip].source_in). For looped / ping-pong layers source_in/out are the min/max second shown; '
                    'source_first/last are the seconds on the first and last frame of the run. Function is the montage function of the layer in the scene.',
               cut=cut, chain=chain, layers=layers,
               splices=[dict(stroke=k + 1, film=sc['strokes'][k], film_in=round(sc['strokes'][k] - .35, 3), film_out=round(sc['strokes'][k] + .25, 3),
                             blow=b, source_impact=round(seg['big_ring_sledge']['source_in'] + imp, 3))
                        for k, (b, imp) in enumerate([(x, ST.IMPACTS[x]) for x in ST.STROKE_BLOWS])],
               insert_blow=dict(blow='D', film=9.2, source_impact=round(seg['big_ring_sledge']['source_in'] + ST.IMPACTS['D'], 3)))
    json.dump(edl, open(os.path.join(ROOT, 'edl.json'), 'w'), indent=1)
    # --- sources.json
    used = {}
    for l in layers: used.setdefault(l['clip'], []).append((l['film_in'], l['film_out'], l['source_min'], l['source_max'], l['role']))
    out = []
    for clip, (key, title, maker, year, place, shows) in SRC.items():
        a = am[key]; s = seg[clip]; m = a.get('metadata', {})
        basis = (f'United States public domain: a film published in the United States in {year}, before 1931 (all US copyright terms for works published before 1931 have expired).')
        if a.get('loc_mirror'): basis += f" Library of Congress rights statement, as carried on the archive.org mirror {a['loc_mirror']['identifier']}: \"{a['loc_mirror'].get('rights', '')}\""
        if m.get('licenseurl'): basis += f" archive.org item licence field: {m['licenseurl']}."
        rec = dict(clip=clip, title=title, maker=maker, year=year, place=place, as_filmed=shows,
                   archive_id=a['identifier'], archive_url=a['item'], file=a['file'], file_url=a['url'], file_bytes=a['size'],
                   fetched_via=f"https://archive.org/cors/{a['identifier']}/<file> (same bytes; /download/ redirects to data nodes blocked in this session)",
                   loc_mirror=a.get('loc_mirror', {}).get('item'), pd_basis=basis,
                   trimmed_clip=s['file'], trimmed_source_seconds=[s['source_in'], s['source_out']],
                   seconds_used=sorted(set((round(x[2], 2), round(x[3], 2)) for x in used.get(clip, []))),
                   uses=[dict(role=x[4], film=[x[0], x[1]], source=[x[2], x[3]]) for x in used.get(clip, [])],
                   transformations=['decoded, converted to greyscale, scaled to %dx%d, H.264 (trim.py)' % (s['width'], s['height'])] +
                                   sorted(set(t for l in layers if l['clip'] == clip for t in l['transforms'])))
        if key == 'market_street':
            rec['third_party_transformation'] = ('the archive file is a stabilised encode made by a third party from archive.org ATripDownMarketStreet_HD '
                                                 '(item description of sanfran_hd_h264); the uploader marks it CC0. The camera shake removed is not this swarm\'s edit.')
        if key == 'manhatta': rec['note'] = 'Manhatta was first shown in 1921 (as New York the Magnificent). The archive item has no date field; the year is from the film\'s documented release.'
        if key in cm: rec['commons_cross_reference'] = dict(page=cm[key]['page'], licence=cm[key].get('LicenseShortName'), note='Wikimedia Commons copy of the same film; not downloaded (HTTP 429, robot policy).')
        if key == 'big_ring': rec['loc_identifier'] = 'not verified in this session (no LoC mirror found on archive.org; loc.gov unreachable)'
        out.append(rec)
    synth = dict(title='the sound track', maker='this swarm (build/sound.py)', year=2026, pd_basis='newly synthesised; no recording used',
                 transformations=['all events listed in counterpoint.json'])
    drawn = dict(title='the drawing', maker='this swarm (build/render.py, look.py)', year=2026, pd_basis='own drawing',
                 what=['the hill and its red contours', 'the red rims of both holes', 'the red line', 'the Stitcher\'s red arm and needle', 'the five red seams',
                       'the film strip, sprocket holes and edge print that hold the thirteen cars', 'slates, cards and the register (type)'])
    json.dump(dict(note='Every outside fragment in film.mp4. Rights scope: US public domain (published before 1931). No WSB-TV, GPB, Ashton or BooHoo Ramblers material. '
                        'Nothing here is footage of Druid Hill, Atlanta or Ashton\'s work.', sources=out, own=[synth, drawn]),
              open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1)
    # --- edges.json
    E = []
    def e(cause, effect, status, how, film=None, sources=None):
        E.append(dict(cause=cause, effect=effect, status=status, how=how, **({'film': film} if film else {}), **({'sources': sources} if sources else {})))
    e('the smith lifts the sledge', 'the sledge lands on the weld', 'observed', 'within one shot of Welding the Big Ring (1904); the film was shot so', [1.65, 8.85], ['Welding the Big Ring 1904'])
    e('the sledge lands', 'a stroke is heard', 'editorial', 'the film is silent; the blow sound is synthesised and placed on the splice; each piece is cut so the sledge lands on the score\'s stroke', [2.0, 8.6])
    e('the twelve blows', 'a rhythm of 0.6 s', 'editorial', 'the smith swings about once a second; the 0.6 s rhythm exists only in the splicing (twelve pieces from five blows, A B C E repeated)', [1.65, 8.85])
    e('a stroke', 'a soul rises out of a car', 'fictional', 'the score\'s event; made visible by juxtaposing a 1904 Pittsburgh smith, 1904 Pittsburgh time-clock workers and 1906 San Francisco street frames that share nothing', [2.0, 9.2], ['Welding the Big Ring 1904', 'Girls Taking Time Checks 1904', 'A Trip Down Market Street 1906'])
    e('a stroke', 'the first hole widens', 'fictional', 'score; the hole is a red-rimmed matte onto the Machine Co. aisle (1904)', [2.0, 9.2])
    e('the smith\'s next blow (as filmed)', 'no sound, no soul', 'editorial', 'the insert shows the same source at its own speed; the blow at source 289.96 s lands at 9.2 s and the track holds only the motor: the strokes were the track\'s, not the picture\'s', [9.0417, 9.4167])
    e('the twelve sway at their own rates', 'for one moment they swing together', 'fictional', 'score (frequencies chosen to share a phase at 11.0 s); the windows also show one common frame for 4 frames, an editorial sign of the unison', [10.92, 11.08])
    e('the square hole opens and the voice sounds', 'the twelve fall into step', 'fictional', 'score; made visible editorially: each window switches to one common frame of the time-clock line, so the twelve become copies', [15.0, 16.0])
    e('the ladle pours', 'molten iron fills the mould', 'observed', 'within Casting a Guide Box (1904), seen through the square hole', [13.5, 24.4], ['Casting a Guide Box 1904'])
    e('the crane lowers the shackle', 'the shackle descends', 'observed', 'within Assembling a Generator (1904)', [17.5, 20.0], ['Assembling a Generator 1904'])
    e('the voice / the square hole', 'the hook comes down the line', 'editorial', 'the shackle\'s matte is moved down a drawn red line from the square hole; the shackle and the line never met', [17.5, 20.0])
    e('the hook wants all thirteen', 'the hook stops above the thirteenth', 'editorial', 'stopping is a freeze frame of the shackle from 20.0 s; the score\'s guard (all thirteen LOCKED) cannot pass', [20.0, 24.4])
    e('the thirteenth will not fall into step', 'it keeps its own swing', 'fictional', 'score (0.80 Hz against 0.50 Hz); the picture is a man walking down Market Street in 1906 at his own gait, slowed: his walk is observed, the refusal is ours', [18.0, 27.0], ['A Trip Down Market Street 1906'])
    e('the refusal (hoist STALLED)', 'the Stitcher reaches up', 'fictional', 'score\'s machine; shown by juxtaposition with a coil-winding woman (1904) whose strip grows upward and a drawn red arm', [21.5, 22.0])
    e('the winder\'s hands', 'the coil turns', 'observed', 'within Coil Winding Machines (1904)', [0.0, 28.67], ['Coil Winding Machines 1904'])
    e('each stitch', 'the square hole closes by a fifth', 'fictional', 'drawn: a red seam and a fifth of the matte covered by the sky', [22.0, 24.4])
    e('each stitch', 'the voice loses a fifth of its band', 'editorial', 'sound: the voice is low-passed one step per stitch and stops at the fifth', [22.0, 24.4])
    e('the square hole is shut', 'the line goes slack and falls', 'fictional', 'score; drawn line and matted shackle drop together', [24.4, 25.0])
    e('the line falls', 'the twelve drift apart and come home', 'fictional', 'score; each window returns to its own time offset, one after another', [25.4, 28.0])
    e('the souls are home', 'the river moves on', 'editorial', 'the strip moves faster (score positions) and the street frames inside it play three times faster; the motor sound speeds up', [28.0, 28.67])
    e('the Saw strikes the sky', 'the first hole opens', 'fictional', 'Ashton\'s tower function, staged by this run: the smith works on a ring in a Pittsburgh shop, not on any sky', [2.0, 2.6])
    e('Manhatta\'s clouds', 'the sky over Druid Hill', 'editorial', 'a 1921 New York harbour sky is used as the sky of the scene; it is slated as Manhatta, New York 1921 throughout', [0.0, 28.67])
    e('any source', 'any other source', 'editorial', 'no edge in this film asserts that two sources share a time, a place or an incident: Pittsburgh 1904, San Francisco 1906 and New York 1921 stay separate in every slate and in the register')
    json.dump(dict(statuses=dict(observed='the cause and effect are both in one source shot, as filmed', fictional='the scene (ekphrasis and score) says so; no recording shows it',
                                 editorial='made by this edit: a cut, a splice, a freeze, a retiming, a matte or a sound placed on a picture'),
                   edges=E), open(os.path.join(ROOT, 'edges.json'), 'w'), indent=1)
    print(len(layers), 'layer runs;', len(E), 'edges;', len(out), 'sources')

if __name__ == '__main__':
    main()
