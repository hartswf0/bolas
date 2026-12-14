#!/usr/bin/env python3
"""Kingdom Prologue · Ernst (after Part IV's ledger.py). Writes sources.json: every outside fragment in the film, with
title, maker, year, archive id and URL, the public-domain basis, the region or seconds used and the transformations; then
the voice, the fonts, the words, the film's own drawing and synthesis, and what was consulted but not used."""
import os, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import render as R

PLATES = os.path.join(ROOT, 'sources', 'plates')
A_MOVIE = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'a069-a-movie', 'sources.json'))

PRINT = ["converted to greyscale", "cropped to the region given (pixels of the page rendered at the dpi given, after any rotation)",
         "levels (black and white points at percentiles), gamma; unsharp mask where noted in build/lib/frag.py",
         "resampled with Lanczos to the size used", "printed in the film's one ink on its one paper, with the shared grain and vignette"]
US_PUB = 'public domain in the US (published in the US before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.'
BOOK_BASIS = {
    'gurley': 'Published Troy, N.Y., 1884 (W. & L. E. Gurley, trade catalogue and manual): ' + US_PUB,
    'gray': ('Published London 1860 (J. W. Parker); Gray died 1861, Carter 1897: public domain in the US (published before 1931) and '
             'worldwide. archive.org rights field: Public Domain Mark (Wellcome Collection copy).'),
    'luqueer': 'Published New York [1890] (R. S. Luqueer & Co., trade catalogue): ' + US_PUB,
    'coachmaker': 'Published Philadelphia 1875 (I. D. Ware): ' + US_PUB,
    'hiscox': 'Published New York 1900 (N. W. Henley & Co.): ' + US_PUB,
    'dore_bible': ("Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide. "
                   "archive.org possible-copyright-status: NOT_IN_COPYRIGHT."),
}
USES = {
    'transit': "on the surveyors' table in the sheet passage (the Engineers' Transit, its head and telescope), 350 px tall; the tripod legs are drawn",
    'level': "on the table, beside the rod, 75 px tall",
    'rod': "on the table, leaning, rotated 7 degrees, 310 px",
    'chain': "laid across the table: one link cut and repeated along a line, rotated -3 degrees",
    'pen': "the drawing pen that draws the held scene's rings and lot line, and comes in over the table; its nib is the anchor; rotated -28 degrees "
           "(the rings) and -152 degrees (the lot line)",
    'skin': "the cut bank of Fig. 2 (the section): the skin's surface layer as the turf, its deeper layers as the red clay the road cut into; tiled "
            "and mirrored along the cut with the seams shown, printed in the second ink (clay); the plate's lettering is outside the crop",
    'horse': "the horse that draws the coach and the wagon on the held scene's road (1845-1880s), flipped to face downstream, 50 px",
    'wagon': "the express wagon (the second era of the road), 50 px",
    'coach': "the coach (the first era of the road), from a scale draft in elevation, flipped, 50 px",
    'trap': "the motor trap (the third era and the river at full flow), 56 px in the held scene, 30 px nose to tail, 40 px in Fig. 2",
    'runabout': "the motor carriage (the third era and the river at full flow), 56 / 30 / 40 px as the trap",
    'sky_night': "the night sky of the sheet passage, the table and Fig. 2 (plate 44's sky)",
    'ground': "the ground under the rise and the table, and the plain below the road in Fig. 2 (plate 59's foreground plain)",
    'dore_mariner_lonely': "the river's surface: Part III's sea strip (world.sea_strip, two pieces of the plate's sea, tiled 8 times), sliding along the road",
}
COMMONS = {
    'dore_mariner_lonely': dict(title='"So lonely \'twas, that God himself / Scarce seemèd there to be" (The Rime of the Ancient Mariner)',
                                maker='Gustave Doré (designer); wood engraving', year='1876',
                                pd_basis='Published 1876; Doré died 1883: public domain in the US (before 1931) and worldwide. Commons licence field: Public domain.'),
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j))
        if 'book' in m:
            bm = m['book_meta']
            out.append(dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                            publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                            fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole PDF; page rendered with pdftoppm)",
                            pdf_page=m['page'], dpi=m['dpi'], region_box_px=m['box'], **({'rotated_deg': m['rot']} if m.get('rot') else {}),
                            **({'painted_out_to_paper_px': m['erase'], 'painted_out_why': "an engraver's signature or mark"} if m.get('erase') else {}),
                            kept_in=f'sources/plates/{key}.jpg', pd_basis=BOOK_BASIS[m['book']], used_as=USES.get(key, ''), transformations=PRINT))
        else:
            c = COMMONS[key]
            out.append(dict(key=key, kind='engraving', title=c['title'], maker=c['maker'], year=c['year'],
                            archive_id='Wikimedia Commons: ' + m['title'], url=m['page'], original=m['fetched'], original_size_px=m['original_size'],
                            kept_in=f'sources/plates/{key}.jpg (greyscale copy, from the Part III / IV kit)',
                            pd_basis=c['pd_basis'], used_as=USES.get(key, ''), transformations=PRINT))
    return out


def recordings(T):
    end = next(s for s in T['shots'] if s['shot'] == 'end')
    sc = T['scene_start_s']
    return [dict(key='georgia_railroad', kind='sound recording', title='Georgia Railroad', credited_on_record='Tom Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
                 maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records', year='1924', recorded='1924-09-11', matrix='140019/1',
                 archive_id='loc-jukebox-674449-georgia-railroad', url='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
                 loc='https://www.loc.gov/item/jukebox-674449/', file='jukebox-674449_georgia-railroad.mp3',
                 pd_basis=('Public domain in the US: sound recording first published 1924; under the Music Modernization Act (17 U.S.C. sec. 1401) '
                           'recordings first published before 1925 entered the public domain on 1 January 2025 (the brief allows sound before 1926). '
                           'archive.org rights field: "Public domain. Sound recording first published 1924; statutory protection ended per Music '
                           'Modernization Act, 17 U.S.C. sec. 1401"; licence URL: Public Domain Mark 1.0.'),
                 source_of_record='Library of Congress National Jukebox (digitised by the Packard Campus), mirrored on archive.org',
                 kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, AAC 128k mono; copied from the Part IV kit)',
                 seconds_used=[dict(recording_s=[24.0, 26.9], film_s=[round(sc + 10.0, 2), round(sc + 12.9, 2)],
                                    where='the held scene, when the road first carries traffic (river_begins): the road\'s tune, a few bars, far off',
                                    how='faded in 0.6 s and out 1.2 s, a synthesised 1.2 s room (wet .55), at -26 dB'),
                               dict(recording_s=[40.0, 40.0 + end['d']], film_s=[round(end['t0'], 2), round(end['t0'] + end['d'], 2)],
                                    where='under the end credits', how='unfiltered (surface noise and strums kept), faded in 1 s and out 3.5 s')],
                 transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'faded and placed as given'])]


def footage(T):
    led = {s['clip']: s for s in json.load(open(A_MOVIE))['sources']}
    il = next(s for s in T['shots'] if s['shot'] == 'interlude'); cu = {c['k']: c for c in il['cues']}
    out = []
    for key, start, d, label, off in R.INTERLUDE_CLIPS:
        s = led[key]; dd = d if d is not None else cu['night']['at'] - start
        t0 = s['trimmed_source_seconds'][0] + off
        out.append(dict(key=key, kind='film', title=s['title'], maker=s['maker'], year=s['year'], place=s['place'], as_filmed=s['as_filmed'],
                        archive_id=s['archive_id'], url=s['archive_url'], file=s['file'], loc_mirror=s.get('loc_mirror'), pd_basis=s['pd_basis'],
                        third_party_transformation=s.get('third_party_transformation'),
                        kept_in=f'sources/film/{key}.mp4 (the trim made for the A Movie film, copied with its provenance from the Part IV kit: {s["trimmed_clip"]} of paeleo/two-holes/a069-a-movie)',
                        source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, round(start + dd, 2)], label_printed=label.upper(),
                        transformations=['the A Movie trim: decoded, greyscale, scaled (see its ledger)', 'resampled to 24 fps and 560x420 (Lanczos)',
                                         "levels 3-98 %, gamma 1.1; toned to the film's one ink and one paper", 'a small gate flicker and 0-2 hairlines per frame',
                                         'set in a ruled frame with its own place and year printed under it',
                                         f"the last clip draws in to a small square in a ruled sky (interlude {cu['shrink']['at']:.1f}-{cu['shrink']['to']:.1f} s); "
                                         'the film then cuts into the square, to Fig. 2 at night (own drawing); the Kingdom heading and the years 1984-1989 are '
                                         'printed only there, never over an archive frame']))
    return out


def main():
    T = R.timing()
    cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Prologue · The Found Earthwork (1845-1984) · SCION Ernst',
        rights_summary=('Every outside picture is an engraving published 1860-1900 or a film published in 1904, public domain in the US by '
                        'publication before 1931 (Gray, published in London in 1860, is public domain in the US on the same rule and carries the '
                        'Public Domain Mark); the one recording was published in 1924 and is public domain under the Music Modernization Act. '
                        'The voice is synthesised with Kokoro (Apache-2.0). No CC-BY material is used. The hill, the trail, the road, the survey, '
                        'its contour heights (976-996 ft, crest 997) and its lot line are the film\'s own: no real plat, map or survey is copied '
                        'and nothing is presented as Druid Hill (DeKalb County, Georgia) or Atlanta. Engravers\' signatures are cropped away or '
                        'painted out to paper (listed per plate). The archive film is labelled with its own place and year, and no Kingdom heading '
                        'or year is printed over it. No WSB-TV, GPB or BooHoo Ramblers material. Clark Ashton is never voiced, drawn or imitated, '
                        'and none of his sculptures appears.'),
        fragments=plates() + footage(T),
        sound=recordings(T),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], fx=v['fx']) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised', 'a synthesised night-air reverb (1.1 s, wet .12)'],
                    note=('The one speaker is the series Vulture voice as Part IV recast it: am_liam at 0.8. am_onyx (Pugg in the Sixth Sally) '
                          'and bm_lewis (Trurl) are not used. speech.py also renders the series Eelman (am_puck) for the casting reference; '
                          'he is not in the film.')),
        words=dict(narration='written for this film (build/script.json; narration.txt)',
                   ekphrasis='the Prologue ekphrasis (part-0/EKPHRASIS.txt), printed sentence by sentence in the caption strip during the held scene; '
                             'its traffic paragraph is placed where the traffic happens, between the widenings',
                   from_ashton='nothing quoted; the series title and the names of the parts (Adam) are credited in the end card'),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, sheet lettering, numerals, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence (DejaVu changes public domain)', use='fallback only')],
        own_drawing=['the survey sheet (lib/scene.py): its double border and ticks, the cartouche, the scale bar, the north arrow; the six contour '
                     'rings and their numbers, the hachures, the crest dot and 997; the dotted trail; the road band and its cut ticks; the lot '
                     'line, the straightedge, the four stake symbols',
                     'the star (a compass-rose star, the Meteorite Vulture before it fell), in the patina ink',
                     'the rise at night (lib/shots.py): its profile, hatch and path; the transit\'s tripod legs; the sheet\'s pins and shadow',
                     'Fig. 2 (the section): the hill profile, the datum lines and their heights, the ghost contours, the stakes and flags, the '
                     'letters a-e and leaders, the key',
                     'the plan (the sheet as the held scene left it) and its re-inking in clay',
                     'the year cards (series/card.py), the archive plate frame and ruled sky of the interlude (series/interlude.py), the caption strip, '
                     'the plate rule, grain and vignette'],
        own_sound=['the held scene (lib/scene_sound.py): the hill\'s drone, the pen on paper for each ring, ticks for the crest and the trail\'s dots, '
                   'the four blows (pick, tamper, steam hammer, heavier steam hammer), the river\'s hum stepping up at each widening, a swell for '
                   'each vessel (wheels, then engines), the pen along the straightedge and the mallet on the stake',
                   'the night drone and wind of the sheet passage, the star\'s bell, the chain laid down, the pen; the river and engines of the '
                   'river passage, ducked under the narration; the projector gate and forge blows of the interlude; the card rings'],
        consulted_not_used=[dict(what='the Prologue score', where='part-0/score/kingdom-p-score.json', how='drives the held scene frame for frame; not an outside fragment'),
                            dict(what="Doré's plate 25 sky (the Part III day sky)", where='Part III kit', how='copied, then not used: the Prologue is all night; removed from sources/'),
                            dict(what='John Henry (1924)', where='Part IV kit', how='copied, then not used: it belongs to Number 13; removed from sources/')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
