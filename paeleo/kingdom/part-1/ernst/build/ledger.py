#!/usr/bin/env python3
"""Kingdom I · Ernst. Writes sources.json: every outside fragment in the film, with title, maker, year, archive id
and URL, the public-domain basis, the region or seconds used, and the transformations; then the voices, the fonts, the
words, the swarm's own drawing and synthesis, and what was consulted but never used."""
import os, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import render as R

PLATES = os.path.join(ROOT, 'sources', 'plates')
A_MOVIE = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'a069-a-movie', 'sources.json'))

PRINT = ["rendered from the archive.org PDF with pdftoppm at the dpi given (forage.py), converted to greyscale",
         "cropped to the region given (pixels of the rendered page)",
         "levels (black and white points at percentiles), gamma; unsharp mask where noted in build/lib/frag.py",
         "resampled with Lanczos to the size used",
         "printed in the film's one ink and one rust on its one paper, under the night wash that light lifts (build/lib/night.py), with the shared grain and vignette"]

BOOK_BASIS = {
    'albinus': "Published Leiden 1747; Albinus died 1770, Wandelaar 1759: public domain in the US (published before 1931) and worldwide. Wellcome Collection copy on archive.org; rights field: Public Domain Mark.",
    'appletons1': "Published New York 1880: public domain in the US (published before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'appletons2': "Published New York 1880: public domain in the US (published before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'prescott': "Published New York 1878: public domain in the US (published before 1931). Google-digitised copy on archive.org, public domain.",
    'yarrell_birds1': "Published London 1843; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'dore_bible': "Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
}

IRON = ("one of the six iron men (build/lib/iron.py iron_man): the outline plate's figure cut along its contour (background by median filter, "
        "line ink = darker than the plate's own paper, silhouette closed, filled, largest component), the outstretched arm cut off at the shoulder; "
        "printed in rust on a ground of riveted boiler plate (rivet_plate), with a drawn riveted breastplate, iron-strap arms ending in hooks, eye "
        "and mouth slits cut through, welded seams, flaked black scale and rust runs (iron.weather)")
USES = {
    'alb_adam': "Adam (figure 0, the tallest): " + IRON + "; 30 % of the frame tall in the held scene, up to 470 px in the forge",
    'alb_m2': "figures 1 and 5 (5 mirrored): " + IRON + "; also the first thief's shade (printed solid)",
    'alb_m3': "figures 2 and 4 (4 mirrored): " + IRON + "; also the second thief's shade (printed solid, mirrored)",
    'alb_m4': "figure 3, the one who is taken: " + IRON,
    'alb_skel': "the new figure, the giant (iron.giant): the skeleton in a drawn boiler-plate work shirt with rivet buttons, the arms a riveted "
                "cross-beam ending in hooks; 2.2 x the taken figure's height in the held scene; the same cut, scaled 0.9-1.2, for the giants of 'after'",
    'rivet_plate': "the boiler-plate texture of every iron man and the giant: levelled, mirrored and tiled, printed under the anatomy",
    'headlamp': "the engraved head-lamp: in 'adam' (camera adamlit) at the foot of the frame, its lens the source of the beam that finds Adam",
    'forge': "the forge: the whole plate as a page in 'forge' (a slow drift across it), cropped closer behind Adam in 'bench' and 'adam', and "
             "pasted into the night sky as a framed vignette that Adam is carried out of (shot 'adam', camera 'cross'); the hearth lit by drawn "
             "firelight and sparks",
    'engine': "the truck's engine (iron.truck): the portable engine cut along its contour, at the front of a drawn box wagon",
    'crane': "the jib crane of 'after' and 'fall': its lines thickened and cut out as flat steel lattice, printed in rust, raised in place",
    'derrick': "the derricks of 'after' and 'fall': as the crane",
    'telephone_box': "the telephone in the held scene's vignette (15.4-28.6 s): the box telephone with its call bell, jittering while it rings",
    'telephone_hand': "the hand that answers (21.0-24.95 s) in the vignette: the only hand in the film; anonymous",
    'vulture': "the bird in the fire ('fall'): Yarrell's Egyptian Vulture cut along its silhouette (smoothed plate < .38, the largest piece), "
               "rotated 28 degrees, glimpsed in the falling star and printed mossy grey-green (SERIES.md)",
    'sky_night': "the night sky of every night page: plate 44's sky (Isaiah), levelled and enlarged to the 2x stage canvas",
    'ground': "the hill: the foreground plain of plate 59, printed in rust (the red clay rise)",
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j)); bm = m['book_meta']
        rec = dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                   publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                   fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole PDF; page rendered with pdftoppm)",
                   pdf_page=m['page'], dpi=m['dpi'], region_box_px=m['box'], kept_in=f'sources/plates/{key}.jpg',
                   pd_basis=BOOK_BASIS[m['book']], used_as=USES.get(key, ''), transformations=PRINT + (['rotated 270 degrees before cropping'] if m.get('rot') else []))
        if key in ('sky_night', 'ground', 'vulture'): rec['note'] = 'cut for the Part III pilot (kingdom/part-3/ernst/sources/plates) and copied here with its record'
        out.append(rec)
    return out


def footage():
    led = {s['clip']: s for s in json.load(open(A_MOVIE))['sources']}
    T = R.timing(); il = next(s for s in T['shots'] if s['shot'] == 'interlude'); cu = {c['k']: c for c in il['cues']}
    out = []
    for key, start, d, label, off in R.INTERLUDE_CLIPS:
        s = led[key]; dd = d if d is not None else cu['shrink']['to'] - start
        t0 = s['trimmed_source_seconds'][0] + off
        out.append(dict(key=key, kind='film', title=s['title'], maker=s['maker'], year=s['year'], place=s['place'], as_filmed=s['as_filmed'],
                        archive_id=s['archive_id'], url=s['archive_url'], file=s['file'], loc_mirror=s.get('loc_mirror'), pd_basis=s['pd_basis'],
                        kept_in=f'sources/film/{key}.mp4 (the trim made for the A Movie film, copied with its provenance: {s["trimmed_clip"]} of paeleo/two-holes/a069-a-movie)',
                        source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, round(start + dd, 2)],
                        film_seconds=[round(il['t0'] + start, 2), round(il['t0'] + start + dd, 2)], label_printed=label.upper(),
                        transformations=['the A Movie trim: decoded, greyscale, scaled (see its ledger)', 'resampled to 24 fps and 560x420 (Lanczos)',
                                         "levels 3-98 %, gamma 1.1; toned to the film's one ink and one paper", 'a small gate flicker and 0-2 hairlines per frame',
                                         'set in a ruled frame with its own place and year printed under it (no Kingdom heading or year over any archive frame)',
                                         f"the last clip draws in to a small square in a ruled sky (interlude {cu['shrink']['at']}-{cu['shrink']['to']} s); "
                                         'the film then cuts into the square, to the telephone exchange (own drawing: a switchboard)', 'no sound']))
    return out


def recordings():
    T = R.timing(); sh = {s['shot']: s for s in T['shots']}
    sky = sh['sky']; rad = next(c for c in sky['cues'] if c['k'] == 'radio')
    sc = sh['scene']; sw = R.state()['SN'].score()['sweeps']
    gr = dict(key='georgia_railroad', kind='sound recording', title='Georgia Railroad', credited_on_record='Tom Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
              maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records', year='1924', recorded='1924-09-11', matrix='140019/1',
              archive_id='loc-jukebox-674449-georgia-railroad', url='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
              loc='https://www.loc.gov/item/jukebox-674449/', file='jukebox-674449_georgia-railroad.mp3',
              pd_basis=('Public domain in the US: sound recording first published 1924; under the Music Modernization Act (17 U.S.C. sec. 1401) '
                        'recordings first published before 1925 entered the public domain on 1 January 2025 (the brief allows recordings published '
                        'before 1926). archive.org rights field: Public Domain Mark 1.0.'),
              source_of_record='Library of Congress National Jukebox, mirrored on archive.org',
              kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, AAC 128k mono; copied from the Part III pilot)',
              seconds_used=[dict(recording_s=[22.0, round(22.0 + rad['to'] - rad['at'] + 1.5, 2)], film_s=[round(sky['t0'] + rad['at'], 2), round(sky['t0'] + rad['to'] + 1.5, 2)],
                                 where="'sky': faint, from the passing cars", how='band-limited 500-2800 Hz with a slow wow (series/leitmotif.radio), a sine-squared swell, panned left to right, low'),
                            dict(recording_s=[[round(30.0 + s * 2, 1), round(31.5 + s * 2, 1)] for s in sw[1:3]], film_s=[round(sc['t0'] + s - .3, 2) for s in sw[1:3]],
                                 where='the held scene, sweeps 2 and 3: 1.5 s from each of two passing cars\' radios', how='band 600-2600 Hz, sine-squared swell, very low (no part of it near the K5 events)'),
                            dict(recording_s=[44.0, 64.0], film_s=[sh['interlude']['t0'], sh['interlude']['t0'] + sh['interlude']['d']], where="'interlude': under the archive film",
                                 how='faded in 0.8 s and out 2 s, ducked to 42 %'),
                            dict(recording_s=[18.5, 34.5], film_s=[sh['end']['t0'], sh['end']['t0'] + sh['end']['d']], where="'end': under the credits", how='faded in 1.5 s and out 4 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])
    return [gr]


def main():
    T = R.timing(); cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Part I · Adam (1989)',
        rights_summary=('Every outside picture is an engraving published 1747-[1890?] or a film published 1904, public domain in the US by '
                        'publication before 1931; the one recording was published in 1924 and is public domain under the Music Modernization Act. '
                        'The voices are synthesised with Kokoro (Apache-2.0). No CC-BY material is used. Nothing outside is presented as Druid Hill '
                        '(DeKalb County, Georgia) or Ashton: the archive film is labelled with its own place and year, and no Kingdom heading or year '
                        'is printed over it. No WSB-TV, GPB or BooHoo Ramblers material; no John Henry. '
                        "Clark Ashton's sculptures were consulted from photographs only; none is reproduced, traced or pasted; he is never voiced or "
                        "drawn: 'the builder' is offstage, and only the forge's glow and the welding arc stand for him."),
        fragments=plates() + footage(),
        sound=recordings(),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], fx=v['fx']) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised',
                                "fx 'line' (the caller): band 320-3300 Hz, soft clip; placed in the held scene at the score's VOICE (21.5 s)",
                                'room reverbs per shot (synthesised impulse responses)'],
                    note=("The star is the Meteorite Vulture before it fell; it speaks in the series' Vulture voice as Parts II and IV settled it "
                          '(am_liam, 0.8, dry). The caller is anonymous and generic.')),
        words=dict(dialogue='written for this film (build/script.json; narration.txt)',
                   theft=('the theft and the call are told in a short paraphrase of published accounts of the Kingdom (paeleo/kingdom/REFERENCE.md), '
                          'credited on the end card; no account is quoted'),
                   ekphrasis='part-1/EKPHRASIS.txt, printed sentence by sentence in the caption strip during the held scene'),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, labels, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence (DejaVu changes public domain)', use='fallback only')],
        own_drawing=['the hill crest, grass ticks, the bank hatching, the ruled road and its dashes, the verge, the chain fence on leaning stakes',
                     'the cars at night (hatched bodies, lamps, glare, tail lights) and the beams (ruled cones)', 'the star (ruled rays) and its fall',
                     "the iron men's breastplates, strap arms, hooks, rivets, face slits, seams and weathering; the giant's shirt and cross-beam",
                     "the truck's box wagon and coupling", "the telephone vignette's oval seam, the bell's drawn sound, the bolts' sparks",
                     "Adam's ring (drawn arcs)", 'the crane and derrick cut as steel from line plates', 'the forge firelight, sparks and the welding arc',
                     'the year-card marker and its emblem (series kit)', 'the caption strip, plate rule, grain and vignette',
                     'the archive plate frame, the ruled sky and the switchboard of the interlude (series kit)'],
        own_sound=['the night air, the car passes (engine and tyres), the river drone, the open-fifth chord under the cards',
                   'the forge: an ostinato of anvil rings, bellows, firecrackle, rivet hits, the arc',
                   'the held scene: car swells, truck engine, the lift scrape, the slam, the call bell, the answer, the hang-up, the dial tone '
                   '(350 + 440 Hz), the creak of the rise, four bolts, Adam\'s one ring (iron plate modes)',
                   'the men set down one by one (hammer on iron), the cranes and rivets of the growth, the fall (a falling whistle and rumble)',
                   'the projector at 18 frames a second and the exchange relays of the interlude'],
        consulted_not_used=[dict(what="photographs of Clark Ashton's sculptures (reference only)", where='scratchpad ashton-ref (not in this folder)',
                                 how='looked at to learn the look (rusted, riveted, crowded figures with faces cut in iron; the skeleton in a work shirt; '
                                     'cut-steel figures at night); never copied, traced, pasted, committed or put in the film'),
                            dict(what='the Kingdom I score', where='part-1/score/kingdom-i-score.json', how='drives the held scene frame for frame; not an outside fragment')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
