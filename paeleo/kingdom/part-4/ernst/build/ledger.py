#!/usr/bin/env python3
"""Kingdom IV · Ernst (copied from the Part III pilot and rewritten). Writes sources.json: every outside fragment in the film, with title, maker, year, archive id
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
    'appletons1': "Published New York 1880 (D. Appleton): public domain in the US (published in the US before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'appletons2': "Published New York 1880 (D. Appleton): public domain in the US (published in the US before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'typographia': "Published London 1825; Hansard died 1833, the engraver Mary Byfield 1871: public domain in the US (published before 1931) and worldwide. archive.org rights field: Public Domain Mark 1.0 (Wellcome Collection copy).",
    'newman_moths': "Published London 1869; Newman died 1876: public domain in the US (published before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'downing_cottages': "Published New York 1842 (Wiley and Putnam): public domain in the US (published in the US before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'prescott_telephone': "Published New York 1878 (D. Appleton): public domain in the US (published in the US before 1931). archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'dore_bible': "Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
}
COMMONS = {
    'dore_mariner_lonely': dict(title='"So lonely \'twas, that God himself / Scarce seemèd there to be" (The Rime of the Ancient Mariner)',
                                maker='Gustave Doré (designer); wood engraving', year='1876',
                                pd_basis='Published 1876; Doré died 1883: public domain in the US (before 1931) and worldwide. Commons licence field: Public domain.'),
}
USES = {
    'shade': "Lavater's shades (cut silhouettes of profile heads), copied with the Part III kit: the souls' heads on the queue at the gate (kit.soul: "
             "shade on a Yarrell eel; diploma drawn under the fin); the drivers in every car window (13-16 px; car 7's driver is shade 9, 84 px "
             "in the close); the Eelman's head (shade 2); four faces looking out of the Terminus's iron portholes (shades 3, 6, 9, 11, 12 px, "
             "printed in rust); Number 13's head (shade 13, turned to face right, printed in rust over Amos's hood); the face in the stove's "
             "firebox door at the end of the interlude (shade 5, in rust)",
    'eel_sharpnosed': "the souls' bodies (alternate souls), as in Part III (kit.hybrid)",
    'eel_conger': "the souls' bodies (alternate souls) and the Eelman's body, as in Part III",
    'vulture': "the Meteorite Vulture, cut and jointed as in Part III (kit.vulture_parts); in the building passage printed in a second, "
               "grey-green ink over its own (its patina, growing year by year: Ashton's cast-metal Vulture)",
    'sky_day': "the day sky of every shot: plate 25's sky (Samson slaying the lion), as in Part III; stretched to 300-360 rows in the road and river setups",
    'ground': "the ground under the Superstructure and the road (world.hill_ink), as in Part III",
    'dore_mariner_lonely': "the Mechanical River: the sea strip of Part III (world.sea_strip), sliding under the cars",
    'traction': "the Superstructure's boiler, flywheel and gears: the traction engine cut from its ground (silhouette at .8), 110 px wide, on the "
                "arcade roof; printed wholly in rust (round 2, repair 7)",
    'fire_engine': "the Super Hoser's engine at the foot of the gallows: the steam fire engine cut from its ground, 74 px (scene) and 170 px (road) wide",
    'pump_bulb': "the stamped ideas: the pump's section, which reads as a lamp bulb, cut from its ground and closed along its globe's hull, "
                 "widened 1.45x, 30 px tall in the scene (66 px in its Fig. 2 inset); blank until the die lands on it, then its serial "
                 "printed black on the pale globe (digits 15-18 px tall); sent up the Terminus",
    'crane': "the Superstructure's booms: four lattice pieces of the floating crane (the mast, the jib, the A-frame on a polygon, the strut on a "
             "polygon), closed and filled so they print as opaque dark iron (round 2, repair 7: no sky through them), the A-frame as two legs "
             "and four ties, 150-300 px, leaning on each other at -18..+14 degrees, five standing by 2000; the winding drums (silhouette) as "
             "extra flywheels; booms printed 30 % in rust, drums wholly",
    'columbian': "the Super Dogmatizer's press: the Columbian press with its eagle, cut from its ground along its silhouette (round 2, repair 7: "
                 "the white paper rectangle and the frisket's paper are cut away), 116 px wide, hung under a drawn sounding board over a drawn pulpit (the press-pulpit hybrid). The engraver's signature is below the crop",
    'stove': "the last image of the interlude (toward Part V): the stove cut from its ground, 470-526 px wide, with a drawn iron firebox door, a round "
             "window and a face (shade 5) looking out",
    'telephone': "the Dogmatizer's line and the inspectors' line: the hand holding the receiver cut from its ground (silhouette at .86), 380-470 px; "
                 "mirrored for the first inspector; it swells 2-3 % with the voice. The engraver's initials are outside the crop",
    'porch': "Number 13's porch: the whole cottage plate, 860 px wide, as a pasted rectangle; enlarged 3x (a 320 x 180 region) behind him in the "
             "close. The engraver's monogram is outside the crop",
    'moth': "the idea: the Swallow-tailed Moth cut from its ground (silhouette at .85), 15-150 px wide (46 px, flapping, in the scene's Fig. 2 "
            "inset), its wings opening and closing; on the porch printed darker so it reads as it circles: it is never stamped",
    'amos': "Number 13's body: Doré's Amos cut along a polygon (forage.AMOS_POLY) from his ground, 52 px (scene), 150 px (porch, bank) and 1100 px "
            "(the close on his hands); shade 13 over his hood in rust, his head rust-red in every shot (round 2, repair 6); a swallowed hook with "
            "its broken line at his mouth and an eel's tail under his hem (he is a loose soul, not the builder); he walks with a lift on alternate steps (the limp)",
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j))
        use = USES['shade'] if key.startswith('shade_') else USES.get(key, '')
        if key.startswith('shade_') and key != 'shade_01':
            out[-1].setdefault('also_cut', []).append(dict(key=key, pdf_page=m['page'], region_box_px=m['box'])); continue
        if 'book' in m:
            bm = m['book_meta']
            out.append(dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                            publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                            fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole PDF; page rendered with pdftoppm)",
                            pdf_page=m['page'], dpi=m['dpi'], region_box_px=m['box'],
                            kept_in=f'sources/plates/{key}' + ('.png' if (key.startswith('shade_') or 'poly' in m) else '.jpg'),
                            **({'scissor_polygon_px': m['poly']} if 'poly' in m else {}),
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
              seconds_used=[dict(recording_s=[3.0, 28.5], where="'thirteen': Number 13's theme, on the porch", how='unfiltered (surface noise and strums kept), faded in 1 s and out 1.5 s, ducked under the lines (kept above 45 %)'),
                            dict(recording_s=[27.0, 36.0], where="'aftermath': car 7 drives on", how='unfiltered, faded in 0.8 s, out 2 s, ducked under the lines'),
                            dict(recording_s=[12.0, 31.0], where="'interlude': under the foundries (the steel-driving man under the steam hammer)", how='unfiltered, faded in 0.8 s and out 2.5 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given', 'mixed under the dialogue'])
    gr = dict(base, key='georgia_railroad', kind='sound recording', title='Georgia Railroad', credited_on_record='Tom Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
              recorded='1924-09-11', matrix='140019/1', archive_id='loc-jukebox-674449-georgia-railroad', url='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
              loc='https://www.loc.gov/item/jukebox-674449/', file='jukebox-674449_georgia-railroad.mp3',
              kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, AAC 128k mono)',
              seconds_used=[dict(recording_s=[20.0, 48.6], where="'road': the road's tune, under the Sewer Brick Road", how='unfiltered (surface noise and strums kept), faded in 0.8 s and out 1.5 s, ducked under the lines'),
                            dict(recording_s=[50.0, 62.0], where="'end': under the credits", how='unfiltered, faded in 1 s and out 3.5 s')],
              transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])
    return [jh, gr]


OWN_FILM = {   # round 2 (repair 10): a furnace, not used by the pilot, fetched and trimmed for this film
    'open_hearth': dict(
        title='Open Hearth Furnace / Scrapping a Ship', maker='Ford Motor Company (film department); Ford Film Collection, National Archives',
        year=1926, place=('a Ford plant; not stated in the record. Labelled Dearborn, Michigan by inference: in 1925-27 Ford scrapped the '
                          "Shipping Board's ships (part b of this reel) and opened its open-hearth steel mill at the River Rouge plant, Dearborn"),
        as_filmed=('part a: molten metal flowing from the furnace into a huge ladle, the ladle moving away, molten metal showering sparks '
                   '(the catalog description provided by Ford, quoted on archive.org)'),
        archive_id='fc-fc-1063a-b', archive_url='https://archive.org/details/fc-fc-1063a-b', file='fc-fc-1063a-b.mp4',
        catalog='National Archives catalog 7419242 (https://catalog.archives.gov/id/7419242; not reachable from this build machine, so its '
                'use-restriction field was not read)',
        pd_basis=('Produced by the Ford Motor Company in 1926 and given by Ford to the National Archives with its film collection (1963) for '
                  'public use; distributed on archive.org in FedFlix (US government holdings). As a US film of 1926 it is public domain if '
                  'published; if never published, Ford\'s gift to the public is the basis.'),
        kept_in='sources/film/open_hearth.mp4 (trimmed for this film: source seconds 142.8-148.8 of fc-fc-1063a-b.mp4)',
        trim_s=142.8,
        trim=['decoded from the 720x480 archive.org derivative', 'cropped 528x396 at (60, 0): a 4:3 frame that leaves out the burned-in '
              'timecode at the bottom of the transfer', 'resampled to 24 fps', 'H.264 CRF 20, no sound']),
}


def footage():
    led = {s['clip']: s for s in json.load(open(A_MOVIE))['sources']}
    out = []
    for key, start, d, label, off in R.INTERLUDE_CLIPS:
        dd = d if d is not None else 11.0 - start
        if key in OWN_FILM:
            o = OWN_FILM[key]; t0 = o['trim_s'] + off
            out.append(dict(key=key, kind='film', title=o['title'], maker=o['maker'], year=o['year'], place=o['place'], as_filmed=o['as_filmed'],
                            archive_id=o['archive_id'], url=o['archive_url'], file=o['file'], catalog=o['catalog'], pd_basis=o['pd_basis'],
                            third_party_transformation='the National Archives transfer (with its burned-in timecode, cropped away here)',
                            kept_in=o['kept_in'], source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, start + dd],
                            label_printed=label.upper(),
                            transformations=o['trim'] + ['resampled to 560x420 (Lanczos)', 'levels 3-98 %, gamma 1.1; toned to the film\'s one ink and one paper',
                                                         'a small gate flicker and 0-2 hairlines per frame', 'set in a ruled frame with its place and year printed under it']))
            continue
        s = led[key]
        t0 = s['trimmed_source_seconds'][0] + off
        out.append(dict(key=key, kind='film', title=s['title'], maker=s['maker'], year=s['year'], place=s['place'], as_filmed=s['as_filmed'],
                        archive_id=s['archive_id'], url=s['archive_url'], file=s['file'], loc_mirror=s.get('loc_mirror'), pd_basis=s['pd_basis'],
                        third_party_transformation=s.get('third_party_transformation'),
                        kept_in=f'sources/film/{key}.mp4 (the trim made for the A Movie film, copied with its provenance: {s["trimmed_clip"]} of paeleo/two-holes/a069-a-movie)',
                        source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, start + dd], label_printed=label.upper(),
                        transformations=['the A Movie trim: decoded, greyscale, scaled (see its ledger)', 'resampled to 24 fps and 560x420 (Lanczos)',
                                         'levels 3-98 %, gamma 1.1; toned to the film\'s one ink and one paper', 'a small gate flicker and 0-2 hairlines per frame',
                                         'set in a ruled frame with its place and year printed under it',
                                         'the last clip draws in to a 61x46 px square hung in a ruled sky (interlude 11.0-12.4 s); the film then cuts into the square, '
                                         'to the stove with a face at its door (Appletons 1880, own drawing); no Kingdom heading or year is printed over any archive frame']))
    return out


def main():
    T = R.timing()
    cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Part IV · The Superstructure (1997-2002) · SCION 03 Ernst',
        rights_summary=('Every outside picture is an engraving published 1789-[1890?], a film published in 1904, or a Ford film of 1926 '
                        'in the National Archives (see its entry), public domain in the US by publication before 1931 (the engravings published in London are public domain in the US on the same rule, as in the '
                        'Part III pilot); the two recordings were published in 1924 and are public domain under the Music Modernization Act. '
                        'The voices are synthesised with Kokoro (Apache-2.0). No CC-BY material is used. Nothing outside is presented as Druid Hill '
                        '(DeKalb County, Georgia), Atlanta or Ashton: the archive film is labelled with its own place and year, and no Kingdom heading '
                        'or year is printed over it. No WSB-TV, GPB or BooHoo Ramblers material. No real school, company or person is named in the film. '
                        "Clark Ashton's sculptures were consulted from photographs only; none is reproduced, traced or pasted; he is never voiced, drawn or imitated."),
        fragments=plates() + footage(),
        sound=recordings(),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx 0.6.1 package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], fx=v['fx'], **{x: v[x] for x in ('pitch', 'flatten', 'flatten_median') if x in v}) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised', "fx 'tin' (the Eelman): a 3.1 ms comb and a 120 Hz high-pass",
                                "fx 'line' (the Dogmatizer, the inspectors): band 320-3300 Hz, soft clip", 'room reverbs per shot (synthesised impulse responses)',
                                "round 2, the Vulture only: its pitch contour flattened by TD-PSOLA (series/voice.flatten): F0 pulled toward 120 Hz in log "
                                'frequency, f -> 120 (f / 120)^0.62, so its intonation is narrower than the Eelman\'s (casting gate); timbre and timing kept'],
                    note=('Part IV recasts the Vulture as am_liam at 0.8x: the pilot\'s am_santa measured ABOVE the Eelman in F0 (235 Hz against 118 Hz), '
                          'which inverted the casting gate; am_echo (tried first) was lower but its pitch range was wider than the Eelman\'s. The Eelman '
                          'stays am_puck, now spoken at 1.0x and played back 1.08x faster like tape (pitch 1.08: a little higher, quicker, wider), so that '
                          'on the film the Vulture is lower and narrower (series/casting.py; speech.json). am_onyx (Pugg) and bm_lewis (Trurl) are avoided. bm_lewis is avoided (Trurl in the Cyberiad).')),
        words=dict(dialogue='written for this film (build/script.json; narration.txt)',
                   paraphrased_from_ashton=dict(source=("Clark Ashton's account (as summarised in paeleo/kingdom/REFERENCE.md and part-4/BRIEF.md): the "
                                                        'Superstructure, the Super Dogmatizer and its press, the Idea Transmission Terminus, the Sewer Brick Road, '
                                                        'the Super Hoser, the recruits who take over the hose, and the stock-advice example'),
                                                how=('paraphrased briefly in the dialogue (the hosed become the hosers; the Superstructure as the other hole '
                                                     'that broadcasts; "Put your savings in company stock"); all named on the end card; never voiced as Ashton'),
                                                this_films_proposal='the serial-number law (an idea with no number cannot be stamped or broadcast, only handed on), '
                                                                    'and Number 13 bringing an idea from his porch: stated on the end card as this film\'s, not his'),
                   ekphrasis='the Kingdom IV ekphrasis (part-4/EKPHRASIS.txt), printed sentence by sentence in the caption strip during the held scene'),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, labels, numerals, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence (DejaVu changes public domain)', use='fallback only')],
        own_drawing=['the iron arcade, its gate leaves, the pulpit (tub, panels, column, stair, ledge) and its sounding board, the screw',
                     'the numbering die and its number wheels; the numbers on the bulbs; the year plate and its numerals; the count numerals',
                     'the Terminus: shaft, gear, portholes, speaking horn, insulators, and its flare',
                     'the gallows, the hose, the platform and the brass nozzle; the spray and its drops',
                     'the manhole covers of the Sewer Brick Road, with their cast years; the brick road', 'the collection plate on its pole',
                     'the alarm beacon and its red (the only red in the film)', 'the lamps on the car roofs, lit and unlit',
                     "the cars (Part III's 1990s sedans)", 'the diplomas', "the stove's firebox door and its round window",
                     "Part III's two holes, far off: the torn hole and the square sewn shut", 'the poles; the caption strip, plate rule, grain and vignette',
                     'the year cards (series/card.py) and the archive plate frame and ruled sky of the interlude'],
        own_sound=['the held scene (lib/scene_sound.py): boiler roar, press blows, broadcast chirps, the seven covers as a scale under the limp, '
                   "the spray's hiss, the siren glide, soft steps out, the felt chime of the hand-off and car 7's own chime; the Dogmatizer's "
                   'sentence down the line, band-limited, low, only while the press runs',
                   'the river, the congregation chords, the rivets of the building, the press under the machine talk, the line hum, the count ticks, '
                   "car 7's engine, the fire behind the stove door, the projector at 18 frames a second"],
        consulted_not_used=[dict(what="photographs of Clark Ashton's sculptures (reference only): the Superstructure, the manhole covers, the stoves with faces, the column of faces",
                                 where='scratchpad ashton-ref (not in this folder)',
                                 how='looked at to learn the forms (booms, boiler, gears and flywheels, rusted and crowded; faces in iron); '
                                     'never copied, traced, pasted, committed or put in the film'),
                            dict(what='the Kingdom IV score', where='part-4/score/kingdom-iv-score.json', how='drives the held scene frame for frame; not an outside fragment'),
                            dict(what="Parker's Glossary of Architecture (1845), for a pulpit", where='archive.org b33487546_0001',
                                 how='download abandoned (slow); the pulpit is the swarm\'s own drawing')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
