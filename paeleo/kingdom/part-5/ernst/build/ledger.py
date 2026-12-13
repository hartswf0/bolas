#!/usr/bin/env python3
"""Kingdom III · Ernst. Writes sources.json: every outside fragment in the film, with title, maker, year, archive id
and URL, the public-domain or licence basis, the region or seconds used, and the transformations; then the voices,
the fonts, the quoted words, the swarm's own drawing and synthesis, and what was consulted but never used."""
import os, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import render as R

PLATES = os.path.join(ROOT, 'sources', 'plates')
A_MOVIE = os.path.abspath(os.path.join(ROOT, '..', '..', '..', 'two-holes', 'a069-a-movie', 'sources.json'))

PRINT = ["converted to greyscale", "cropped to the region given (plate pixels of the rendered page)",
         "levels (black and white points at percentiles), gamma; unsharp mask where noted in build/lib/frag.py",
         "resampled with Lanczos to the size used", "printed in the film's one ink on its one paper, with the shared grain and vignette"]

BOOK_BASIS = {
    'lavater2': "Published London 1789: public domain in the US (published before 1931) and worldwide. archive.org rights field: Public Domain Mark (Wellcome Collection copy).",
    'yarrell_fishes2': "Published London 1836; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'yarrell_birds1': "Published London 1843; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'henry_petroleum': "Published Philadelphia 1873: public domain in the US (before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'dore_bible': "Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
}
COMMONS = {
    'singer_1851': dict(title='The Singer Machine, August 12, 1851', maker='unsigned wood engraving, Scientific American', year='1851',
                        pd_basis='Published in the United States in 1851, before 1931: public domain in the US. Commons licence field: Public domain.'),
    'dore_paradiso31': dict(title='Paradiso, Canto 31 (the Empyrean)', maker='Gustave Doré (designer); wood engraving', year='1868',
                            pd_basis='Published 1868; Doré died 1883: public domain in the US (before 1931) and worldwide. Commons licence field: Public domain.'),
    'dore_mariner_lonely': dict(title='"So lonely \'twas, that God himself / Scarce seemèd there to be" (The Rime of the Ancient Mariner)',
                                maker='Gustave Doré (designer); wood engraving', year='1876',
                                pd_basis='Published 1876; Doré died 1883: public domain in the US (before 1931) and worldwide. Commons licence field: Public domain.'),
}
USES = {
    'shade': "a soul's head: the shade cut at the chin (silhouette threshold .35, the largest component, cropped at 70 % of its height), "
             "set on a Yarrell eel body as a hybrid (build/lib/kit.py hybrid); an eye cut through; an iron hook drawn through the crown. "
             "Shades 1-12 are the twelve souls (in the order kit.SOUL_SHADES), shade 2 is also the Eelman's head, shade 13 is Number 13's; "
             "also printed small in the car windows (13 px; 24 px in the close road shots). Shade 13 (Number 13's head) is Number 13's mark: "
             "it is printed in the second, rust ink wherever Number 13 appears (its car window in every shot, its head on the eel in the held scene)",
    'eel_sharpnosed': "the souls' bodies (alternate souls) and the small staked eels of the field: silhouette of the levelled plate at .62, "
                      "head end (16 %) removed, turned cut-end up, inked darker (gamma 1.8) as cut steel",
    'eel_conger': "the souls' bodies (alternate souls), the field's staked eels, and the Eelman's body (horizontal, 15 % cut from the head end)",
    'eel_muraena': "Number 13's body (the spotted Muraena), with a swallowed hook and a frayed end of line drawn on",
    'eel_weir': "the Burden in 'rites': the vignette of eel-bucks on a weir, cut on the polygon (170,145)-(750,88)-(752,395)-(170,395), "
                "420 px wide, cropped to the polygon's box, let down on drawn chains until it lands on two cars' roofs (they sag 4 px; the river slows)",
    'vulture': "the Meteorite Vulture: cut along a drawn contour polygon (kit.VULT_POLY_Q x 4.04); the head and neck cut separately above "
               "row 307 so the head can nod, pitch and turn (mirrored, through edge-on) on a pivot; the lower mandible cut from the head along "
               "the line of the mouth so the bill opens on the voice; the body breathes and shrugs (scaled 1-7 % about the feet) and leans "
               "(rotated about the feet); 150-520 px tall, on drawn poles",
    'sky_day': "the day sky of every shot and close setup: plate 25's sky (Samson slaying the lion), box (95,245)-(1465,830) of page 115 at 200 dpi, "
               "levelled 1-99.5 %, gamma .85, 960 x 410 px (stretched to 518 px deep for the machine inserts), its ink taken at 80 %",
    'sky_dawn': "the dawn sky: plate 59's sky (the flight into Egypt), box (110,205)-(1480,600) of page 251, gamma .9, 960 x 380 px, ink at 85 %",
    'sky_night': "the night sky: plate 44's sky (Isaiah), box (105,230)-(1455,625) of page 191, 960 x 400 px; enlarged 4x (a 240 x 135 region) "
                 "behind the scar in the close insert",
    'ground': "the hill (in place of the builder's ruled hill) and the far plain in the close setups: the foreground plain of plate 59, box "
              "(105,1690)-(1470,1915) of page 251, 960 px wide, lightened to 30-100 % paper",

    'derrick': "the Control Tower's lattice: the right-hand derrick, cut as the trapezoid (150,15)-(325,15)-(391,1252)-(30,1252) so it keeps "
               "the plate's night inside the lattice; 176 px tall in the scene, 352 px in the panorama",
    'singer_1851': "the Sky Stitcher's body: the machine cut from its ground (box 0,0,500,470), its needle bar cut out (box 145,30,200,245) and "
                   "moved on its own at each stitch; 120 px wide in the scene, 360 px in the panorama",
    'dore_paradiso31': "what the torn hole shows: the region (110,190)-(690,650), 300 px tall, seen only through the hole; flares for ~1 s "
                       "at the unison (11.0 s), greys under ruled lines while the twelve are locked, returns after the release; lit from behind at night",
    'dore_mariner_lonely': "the Mechanical River: two sea regions, (310,430)-(560,530) and (312,330)-(470,430), mirrored and feather-joined "
                           "into a long strip (gamma .62) that slides under the cars; stretched to 184 px deep in the close road shots",
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j))
        use = USES['shade'] if key.startswith('shade_') else USES.get(key, '')
        if 'book' in m:
            bm = m['book_meta']
            out.append(dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                            publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                            fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole PDF; page rendered with pdftoppm)",
                            pdf_page=m['page'], dpi=m['dpi'], region_box_px=m['box'], kept_in=f'sources/plates/{key}' + ('.png' if key.startswith('shade_') else '.jpg'),
                            pd_basis=BOOK_BASIS[m['book']], used_as=use, transformations=PRINT))
        else:
            c = COMMONS[key]
            out.append(dict(key=key, kind='engraving', title=c['title'], maker=c['maker'], year=c['year'],
                            archive_id='Wikimedia Commons: ' + m['title'], url=m['page'], original=m['fetched'], original_size_px=m['original_size'],
                            kept_in=f'sources/plates/{key}.jpg (greyscale copy, from the earlier Ernst film\'s sources)',
                            pd_basis=c['pd_basis'], used_as=use, transformations=PRINT))
    return out


def recordings():
    base = dict(maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records', year='1924',
                pd_basis=('Public domain in the US: sound recording first published 1924; under the Music Modernization Act (17 U.S.C. sec. 1401) '
                          'recordings first published before 1925 entered the public domain on 1 January 2025 (the brief allows recordings published '
                          'before 1926). archive.org rights field: "Public domain. Sound recording first published 1924; statutory protection ended '
                          'per Music Modernization Act, 17 U.S.C. sec. 1401"; licence URL: Public Domain Mark 1.0.'),
                source_of_record='Library of Congress National Jukebox (digitised by the Packard Campus), mirrored on archive.org')
    jh = dict(base, key='john_henry', kind='sound recording', title='John Henry', credited_on_record='Gibbs and Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
              recorded='1924-09-12', matrix='140031/1', archive_id='loc-jukebox-674473-john-henry', url='https://archive.org/details/loc-jukebox-674473-john-henry',
              loc='https://www.loc.gov/item/jukebox-674473/', file='jukebox-674473_john-henry.mp3',
              kept_in='sources/sound/john-henry_002-036.m4a (seconds 2-36 of the recording, AAC 128k mono)',
              seconds_used=[dict(recording_s=[3.0, 22.5], where="'thirteen': Number 13's car leaves; Number 13's theme", how='high-passed 120 Hz, faded in 1 s and out 2.5 s, ducked under the lines (kept above 45 %)'),
                            dict(recording_s=[21.81, 22.71], where='the held scene at 18.0 s: one plucked note for the thirteenth climbing out', how='the strongest isolated onset in the excerpt (found by spectral flux), 0.9 s, exponential decay 0.35 s, tapered'),
                            dict(recording_s=[18.0, 29.0], where="'end': under the credits", how='high-passed 120 Hz, faded in 1.5 s and out 4 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given', 'mixed under the dialogue'])
    gr = dict(base, key='georgia_railroad', kind='sound recording', title='Georgia Railroad', credited_on_record='Tom Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
              recorded='1924-09-11', matrix='140019/1', archive_id='loc-jukebox-674449-georgia-railroad', url='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
              loc='https://www.loc.gov/item/jukebox-674449/', file='jukebox-674449_georgia-railroad.mp3',
              kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, AAC 128k mono)',
              seconds_used=[dict(recording_s=[22.0, 43.2], where="'dawn': the road's tune on a car radio", how='band-limited 280-3200 Hz with a slow wow (series/leitmotif.radio), low in the mix'),
                            dict(recording_s=[40.0, 57.0], where="'interlude': under the archive film", how='faded in 0.8 s and out 2 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])
    return [jh, gr]


def footage():
    led = {s['clip']: s for s in json.load(open(A_MOVIE))['sources']}
    out = []
    for key, start, d, label, off in R.INTERLUDE_CLIPS:
        s = led[key]; dd = d if d is not None else 17.0 - start
        t0 = s['trimmed_source_seconds'][0] + off
        out.append(dict(key=key, kind='film', title=s['title'], maker=s['maker'], year=s['year'], place=s['place'], as_filmed=s['as_filmed'],
                        archive_id=s['archive_id'], url=s['archive_url'], file=s['file'], loc_mirror=s.get('loc_mirror'), pd_basis=s['pd_basis'],
                        third_party_transformation=s.get('third_party_transformation'),
                        kept_in=f'sources/film/{key}.mp4 (the trim made for the A Movie film, copied with its provenance: {s["trimmed_clip"]} of paeleo/two-holes/a069-a-movie)',
                        source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, start + dd], label_printed=label.upper(),
                        transformations=['the A Movie trim: decoded, greyscale, scaled (see its ledger)', 'resampled to 24 fps and 560x420 (Lanczos)',
                                         'levels 3-98 %, gamma 1.1; toned to the film\'s one ink and one paper', 'a small gate flicker and 0-2 hairlines per frame',
                                         'set in a ruled frame with its place and year printed under it',
                                         'the last clip draws in to a 61x46 px square hung in a ruled sky (interlude 9.6-10.8 s); the film then cuts into the square, '
                                         'to the switchboard (own drawing); no Kingdom heading or year is printed over any archive frame']))
    return out


def main():
    T = R.timing()
    cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Part III · Faith in Industry (1996) · pilot',
        rights_summary=('Every outside picture is an engraving published 1789-[1890?] or a film published 1904-1906, public domain in the US by '
                        'publication before 1931; the two recordings were published in 1924 and are public domain under the Music Modernization Act. '
                        'The voices are synthesised with Kokoro (Apache-2.0). No CC-BY material is used. Nothing outside is presented as Druid Hill '
                        '(DeKalb County, Georgia), Atlanta or Ashton: the archive film is labelled with its own place and year, and no Kingdom heading '
                        'or year is printed over it. No WSB-TV, GPB or BooHoo Ramblers material. '
                        "Clark Ashton's sculptures were consulted from photographs only; none is reproduced, traced or pasted; he is never voiced or drawn."),
        fragments=plates() + footage(),
        sound=recordings(),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx 0.6.1 package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], fx=v['fx']) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised', "fx 'tin' (the Eelman): a 3.1 ms comb and a 120 Hz high-pass",
                                "fx 'line' (the Dogmatizer): band 320-3300 Hz, soft clip", 'room reverbs per shot (synthesised impulse responses)'],
                    note=('Pilot round 1: the Vulture is am_santa, the one American male voice used in no Cyberiad film script (am_onyx, its '
                          'round-0 voice, is Pugg in the Sixth Sally). am_michael (the Dogmatizer) is also heard in a Cyberiad film; it speaks '
                          'only through a telephone band here.')),
        words=dict(dialogue='written for this film (build/script.json; narration.txt)',
                   quoted_from_ashton=dict(source="Clark Ashton, the marker PSYCHIC UNITY MANUFACTURED, JULY 4, 1996, at the Mechanical Riverfront Kingdom (as transcribed in paeleo/kingdom/REFERENCE.md)",
                                           phrases=['psychic unity ... manufactured', 'the Bearing of the Burden', 'the Consecration of Commuters', 'a conduit between the known and the unknown'],
                                           basis='short quotation for commentary, credited in the end card; never voiced as Ashton'),
                   quoted_hymn=dict(title='The Royal Telephone', maker='F. M. Lehman', year='1919',
                                    words=["Central's never busy, always on the line (the interlude)",
                                           'Telephone to glory, oh what joy divine! I can feel the current moving on the line (the voice on the line in the held scene, repeated)'],
                                    basis='published 1919, before 1931: public domain in the US'),
                   ekphrasis='the PAE-10 ekphrasis (paeleo/two-holes/EKPHRASIS.txt), printed sentence by sentence in the caption strip during the held scene'),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, labels, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence (DejaVu changes public domain)', use='fallback only')],
        own_drawing=['the hill crest, grass ticks, stakes and chains (the skies and the hill are found: the Doré Bible Gallery)',
                     'the saw blade, poles, collars, the needle mast, cross-arm, needle and thread', 'the rusted tank on the derrick', 'the chandelier hook',
                     "the cars (1990s sedans, hatched)", "the souls' hooks and eye cuts; Number 13's swallowed hook and broken line; the Eelman's hat and barbs",
                     'the torn hole and its rim, the square: prick, knife line, flap, switchboard behind it, the five stitches and the scar',
                     'the switchboard jacks, and the switchboard close in the interlude (jacks, rails, cords, a shelf)', 'the numerals of the count',
                     "the consecration's rays and halos", "the Eelman's mouth (a wedge cut through the steel)",
                     'the year-card marker and the Faith in Industry emblem', 'the caption strip, plate rule, grain and vignette',
                     'the archive plate frame and the ruled sky of the interlude'],
        own_sound=['the river (filtered noise), the congregation chords, the Eelman glide, saw ring, derrick thump, needle ticks, the sequence under the machines',
                   'the held scene: strokes, rips, bell chord at 11.0 s, soul hums, knife, chain clicks, hook clunk, ratchet, five punches, snap, '
                   'fall, engine; the voice on the line is the Dogmatizer\'s Kokoro voice saying the hymn\'s words, band-limited 320-3000 Hz, repeated, low',
                   'crickets at night, the projector at 18 frames a second, the radio wow, the switchboard relays'],
        consulted_not_used=[dict(what="photographs of Clark Ashton's sculptures (reference only)", where='scratchpad ashton-ref (not in this folder)',
                                 how='looked at to learn the forms (souls as cut-steel eels with profile heads on hooks; saw on a pole; derrick with tank; needle mast); '
                                     'never copied, traced, pasted, committed or put in the film'),
                            dict(what='the PAE-10 score', where='paeleo/two-holes/score/two-holes-score.json', how='drives the held scene frame for frame; not an outside fragment')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
