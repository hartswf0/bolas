#!/usr/bin/env python3
"""Kingdom V · Ernst. Writes sources.json: every outside fragment in the film, with title, maker, year, archive id
and URL, the public-domain basis, the region or seconds used, and the transformations; then the voices, the fonts,
the words, the swarm's own drawing and synthesis, and what was consulted but never used."""
import os, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import render as R

PLATES = os.path.join(ROOT, 'sources', 'plates'); FILM = os.path.join(ROOT, 'sources', 'film')

PRINT = ["page rendered from the archive's scan (pdftoppm at the dpi given, or the JPEG 2000 leaf) and converted to greyscale",
         "cropped to the region given (page pixels)", "levels (black and white points at percentiles) and gamma (build/lib/frag.py, kit5.py)",
         "cut along its contour where noted (silhouette of the levelled plate, largest piece, holes filled)",
         "resampled with Lanczos to the size used", "printed in the film's one ink on its one paper, with hand-laid washes (rust on iron, grey-green on "
         "the Vulture, blue on the eelMobile's band, vermilion only on fire), grain and vignette (build/lib/world.py to_rgb5)"]

BOOK_BASIS = {
    'oriental': "Published Albany, N.Y., 1868: public domain in the US (published before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT (Columbia University Libraries scan).",
    'lavater2': "Published London 1789: public domain in the US (published before 1931) and worldwide. archive.org rights field: Public Domain Mark (Wellcome Collection copy).",
    'ganot': "Published New York 1881: public domain in the US (published before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'dore_bible': "Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'yarrell_fishes2': "Published London 1836; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'yarrell_birds1': "Published London 1843; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
}
STOVE_USE = ("one of the twelve stoves (kit5.ROW_TYPES): cut along its contour, the floor line and the engravers' names under the feet cut away "
             "(kit5.STOVES sig), its firebox door opened (arched, round or square) and a Lavater head set into it; printed with the rust wash; "
             "34-150 px tall on the hill, 250-1300 px in the closes")
USES = {
    'face': "a face in a firebox door: the engraved head scaled to fill the door, cropped by its rim, printed over the stove's own window and "
            "over its fire (the face prints on top of the flames); the door darkens when the fire is out",
    'face_03': "the seventh stove's face (the gaunt head): as the other faces; the seventh is the hand-fed stove",
    'dore_furnace': "the flames: the bright tongues at the foot of plate 50 (rows 66-93 %, columns 28-86 % of the crop) as the flame texture inside a "
                    "drawn flame shape whose area is the fire's strength; printed in the vermilion fire ink only",
    'beam_engine': "the pump: the condensing engine cut from its page, its walking beam cut out along kit5.BEAM_POLY and rocked on its own pivot "
                   "(+-9 degrees) with a drawn nodding head at its end over the well; the engraving's reference letters (B, D, F ...) are kept",
    'press': "the Blowout Preventer's body: the hydraulic press cut along its contour (largest piece), on a drawn well-head spool, crowned with a "
             "drawn reliquary, with two drawn ram blocks and a drawn gauge",
    'workman': "the driver of car 7: the workman at the press's lever, cut on kit5.WORKMAN_POLY and mirrored; the lever's stub in his hands is "
               "his stick; a drawn armful of sticks in the climb",
    'projector': "the Bateman 5000: the projecting apparatus cut on kit5.PROJ_POLY from its dark room, set on a drawn lattice gantry; the "
                 "plate's own screen is not used (the screen is drawn)",
    'vulture': "the Meteorite Vulture: cut along a drawn contour, head and mandible cut separately (Part III's kit, unchanged); printed in "
               "the grey-green wash of Ashton's cast Vulture in every passage",
    'eel_conger': "the Eelman's body (Part III's kit, unchanged) and the head of the eelMobile (the front of the plate, cut along its contour, "
                  "mirrored, turned level)",
    'shade_02': "the Eelman's head (Part III's kit, unchanged)",
    'sky_day': "the day sky (the eelMobile, the stoves): plate 25's sky", 'sky_dawn': "the dusk sky of the hill (2008-2013), laid darker: plate 59's sky",
    'ground': "the hill: the foreground plain of plate 59, only its top 105 rows (above Doré's and Quartley's signatures), tilted up the hill",
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j)); bm = m['book_meta']
        use = STOVE_USE if key.startswith('stove_') else USES.get(key) or (USES['face'] if key.startswith('face_') else '')
        img = [p for p in (key + '.jpg', key + '.png') if os.path.exists(os.path.join(PLATES, p))][0]
        out.append(dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                        publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                        fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole file)",
                        page=m['page'], dpi=m.get('dpi'), region_box_px=m['box'], kept_in=f'sources/plates/{img}',
                        pd_basis=BOOK_BASIS[m['book']], used_as=use, transformations=PRINT))
    return out


def recordings(T):
    sh = {s['shot']: s for s in T['shots']}
    base = dict(maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records', year='1924',
                pd_basis=('Public domain in the US: sound recording first published 1924; under the Music Modernization Act (17 U.S.C. sec. 1401) '
                          'recordings first published before 1925 entered the public domain on 1 January 2025. archive.org rights field: '
                          '"Public domain. Sound recording first published 1924"; licence URL: Public Domain Mark 1.0.'),
                source_of_record='Library of Congress National Jukebox, mirrored on archive.org; the excerpts copied from the Part III pilot\'s sources/sound')
    jh = dict(base, key='john_henry', kind='sound recording', title='John Henry', recorded='1924-09-12', archive_id='loc-jukebox-674473-john-henry',
              url='https://archive.org/details/loc-jukebox-674473-john-henry', kept_in='sources/sound/john-henry_002-036.m4a (seconds 2-36)',
              seconds_used=[dict(recording_s=[3.0, round(3.0 + sh['driver']['d'], 2)], where="'driver': the driver of car 7 comes up the hill (Number 13's theme carried on by whoever refuses)",
                                 how='high-passed 90 Hz (the surface kept), faded in 1 s and out 2 s, ducked under the lines but kept above 45 %'),
                            dict(recording_s=[3.0, 10.0], where="'aftermath': after 'And what is fed by hand keeps.'", how='high-passed 90 Hz, faded out 2.5 s'),
                            dict(recording_s=[18.0, 34.0], where="'end': under the credits", how='high-passed 90 Hz, faded in 1.5 s and out 4 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])
    gr = dict(base, key='georgia_railroad', kind='sound recording', title='Georgia Railroad', recorded='1924-09-11', archive_id='loc-jukebox-674449-georgia-railroad',
              url='https://archive.org/details/loc-jukebox-674449-georgia-railroad', kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66)',
              seconds_used=[dict(recording_s=[22.0, round(22.0 + sh['bus']['d'], 2)], where="'bus': the road's tune on the eelMobile's radio",
                                 how='a wide radio band 180-5200 Hz with a slow wow, so the record\'s surface and strums stay; ducked to 40 % under the lines')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])
    return [jh, gr]


def footage(T):
    import shots as SH
    sh = {s['shot']: s for s in T['shots']}['bateman']; fa = next(c['at'] for c in sh['cues'] if c['k'] == 'film')
    out = []
    for k, (key, a, label, off) in enumerate(SH.CLIPS):
        m = json.load(open(os.path.join(FILM, key + '.json')))
        b = SH.CLIPS[k + 1][1] if k + 1 < len(SH.CLIPS) else sh['d'] - fa
        out.append(dict(key=key, kind='film', title=m['title'], year=m['year'], place=m['place'], maker='unknown (Library of Congress paper print / film collection)',
                        archive_id=m['archive_id'], url=m['url'], file=m['file'], pd_basis=m['rights'],
                        kept_in=f'sources/film/{key}.mp4 (seconds {m["excerpt_s"][0]}-{m["excerpt_s"][1]} of the archive file)',
                        clip_seconds_used=[off, round(off + (b - a), 2)], bateman_seconds=[round(fa + a, 2), round(fa + b, 2)], label_printed=label,
                        transformations=m['transformations'] + ['resampled to 24 fps, 560 x 420 (Lanczos)', 'printed in the film\'s ink on its paper in a ruled frame '
                                                                 'with its own title or place and year under it; seen first on the Bateman\'s drawn screen, then as a plate',
                                                                 'no Kingdom heading or Kingdom year is printed over any archive frame']))
    return out


def main():
    T = R.timing(); cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Part V · The Stoves (2007-2013)',
        rights_summary=('Every outside picture is an engraving published 1789-[1890?] or a film published 1898-1903, public domain in the US by '
                        'publication before 1931; the two recordings were published in 1924 and are public domain under the Music Modernization Act. '
                        'The voices are synthesised with Kokoro (Apache-2.0). No CC BY material is used. Nothing outside is presented as Druid Hill '
                        '(DeKalb County, Georgia), Atlanta or Ashton: the archive film is labelled with its own title, place and year, and no Kingdom heading '
                        'or year is printed over it. No WSB-TV, GPB or BooHoo Ramblers material. No company or person in the 2010 Gulf disaster is named; '
                        "the radio states the fact plainly (a well blew out under a drilling rig in the Gulf of Mexico; eleven workers were killed; the well "
                        "is still flowing) and nothing of the disaster is shown. Clark Ashton's sculptures were consulted from photographs only; none is "
                        'reproduced, traced or pasted; he is never voiced, drawn or imitated.'),
        fragments=plates() + footage(T),
        sound=recordings(T),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], shift_semitones=v.get('shift', 0), fx=v['fx']) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised',
                                'shift: played slower (or faster) by a rational resampling, pitch and pace together (series/voice.shift)',
                                "fx 'tin' (the Eelman): a 3.1 ms comb and a 120 Hz high-pass", "fx 'stove' (the chorus): a 1.9 ms comb, a hollow 380-900 Hz body",
                                "fx 'radio': 300-3400 Hz, soft clip, faint hiss", 'room reverbs per passage (synthesised impulse responses)'],
                    note=('Part V recast the Vulture (am_santa in Part III) to am_adam slowed two semitones, after measuring F0 and rate (speech.json, casting). '
                          'am_onyx (Pugg in the Cyberiad) is not used.')),
        words=dict(dialogue='written for this film (build/script.json; narration.txt)',
                   ekphrasis='part-5/EKPHRASIS.txt, printed sentence by sentence in the caption strip during the held scene',
                   ashton=('the names of his works (The Stoves, the eelMobile, the Blowout Preventers, the Bateman 5000, 55 Furnaces) and the facts in '
                           'part-5/BRIEF.md and REFERENCE.md, credited on the end card; his accounts are not quoted')),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, labels, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence', use='fallback only')],
        own_drawing=['the eelMobile\'s coachwork: body, windows, blue band, roof rack, spoked wheels (kit5.eelmobile)', 'the christening bottle and its shards',
                     'the line, its branches, the capped stub of the seventh, the flow', 'the nodding head of the pump, its rod and well',
                     'the reliquary crown, the well-head spool, the ram blocks, bonnets and gauge of the Blowout Preventer', 'the flame shapes (filled with Doré\'s flames)',
                     'the seep (the black ground)', 'the road, the cars (Part III\'s kit) and car 7\'s lamp', 'the sticks', 'the Bateman\'s gantry, screen and beam',
                     'the counters, year tags and the count\'s numerals', 'the year-card markers and the end cards', 'the caption strip, plate rule, grain and vignette'],
        own_sound=['the held scene: roar, flares, pump strokes, oil in the pipe, five ram blows, five knocks of wood on iron, the seep\'s groan (lib/scene_sound.py)',
                   "the stoves' draught chords (series/leitmotif.draught_chord), iron clanks, the bottle, the radio's static, footsteps, ticks of the count, "
                   'the projector at 18 frames a second, the furnaces\' count, wind'],
        consulted_not_used=[dict(what="photographs of Clark Ashton's sculptures (reference only)", where='a scratch folder outside this repository',
                                 how='looked at to learn the forms (rusted stoves on legs with faces in their doors; the blue-and-white bus; the cast Vulture); '
                                     'never copied, traced, pasted, committed or put in the film'),
                            dict(what='Part IV (part-4/ernst), being built at the same time', how='looked at for continuity only (car 7, its lamp); nothing copied or depended on'),
                            dict(what='the Kingdom V score', where='part-5/score/kingdom-v-score.json', how='drives the held scene frame for frame; not an outside fragment')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
