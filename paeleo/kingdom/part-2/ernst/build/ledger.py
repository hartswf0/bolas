#!/usr/bin/env python3
"""Kingdom II · Ernst. Writes sources.json: every outside fragment in the film, with title, maker, year, archive id and
URL, the public-domain basis, the region or seconds used and the transformations; then the voices, the fonts, the
words, the swarm's own drawing and synthesis, and what was consulted but never used. (After the pilot's ledger.py.)"""
import os, sys, json, glob

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
sys.path[:0] = [os.path.join(HERE, 'lib'), os.path.join(HERE, 'series')]
import render as R

PLATES = os.path.join(ROOT, 'sources', 'plates')
FILMS = os.path.join(ROOT, 'sources', 'film', 'provenance.json')

PRINT = ["rendered from the archive PDF with pdftoppm at the dpi given, converted to greyscale",
         "cropped to the box given (pixels of that render)", "levels (black and white points at percentiles), gamma",
         "resampled with Lanczos to the size used", "printed in the film's one ink on its one paper, with the shared grain and vignette"]

PD = "Published {where} {year}: public domain in the US (published before 1931)."
BOOK_BASIS = {
    'lavater2': "Published London 1789: public domain in the US (published before 1931) and worldwide. archive.org rights: Public Domain Mark (Wellcome Collection copy).",
    'yarrell_fishes2': "Published London 1836; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'yarrell_birds1': "Published London 1843; Yarrell died 1856: public domain in the US (before 1931) and worldwide. archive.org possible-copyright-status: NOT_IN_COPYRIGHT.",
    'dore_bible': "Published Philadelphia [1890?]; Doré died 1883: public domain in the US (published before 1931) and worldwide.",
    'buffalo_forge': "A trade catalogue published Buffalo, N.Y., 1908: public domain in the US (published before 1931).",
    'satterlee_welding': "A trade catalogue published Minneapolis 1920: public domain in the US (published before 1931).",
    'smith_building': "Published London 1876: public domain in the US (published before 1931) and, as a work of 1876 with unsigned engravings, worldwide.",
    'miller_telephone': "Published New York 1899: public domain in the US (published before 1931).",
    'swan_church': "A trade catalogue published Philadelphia 1887: public domain in the US (published before 1931).",
}
USES = {
    'shade_02': "the Eelman's head (as in the pilot): the shade cut at the chin, turned to face left, solid black; under a drawn pointed hat; an eye cut through; a mouth cut as a wedge when it speaks",
    'eel_conger': "the Eelman's body: for each column of the plate the upper run of the fish (back to belly, before the tail curls under) is taken as a strip, and the strip is drawn along the held scene's line (the score's drawn path, from its third corner to the barbed tail), hanging straight down from it, deep at the nape and tapering (build/lib/kit2.py eelman_line)",
    'vulture': "the Meteorite Vulture (as in the pilot): cut along a drawn contour, head and lower mandible cut separately for acting; printed in the grey-green ink of cast metal; the held scene's Vulture (100 px), the close-ups (370-380 px), and four smaller vultures that take their poles in Boundary (64 px)",
    'sky_day': "the day sky of Boundary (plate 25)", 'sky_dawn': "the dawn sky of the meeting and the dusk of Kingdom Come (plate 59)",
    'sky_night': "the night sky of the workshop and the held scene (plate 44)",
    'ground': "the yard in every shot: the foreground plain of plate 59, its top 150-180 plate rows only (the bottom rows carry the engravers' signatures, G. Doré and Quartley, and are never printed). Round 2: a dark, letter-like knot of marks at the plate's top left (plate rows 0-40, cols 190-340; printed at the lower left of the Kingdom Come wide, which the critic read as \"Sad G.Copp\") is painted out with the plain's own hatching copied from beside it (cols 340-490), feathered; it is not a signature (the signatures are in the bottom rows), but it is no longer printed either",
    'hand': "the hand at the bench, Ashton's only presence: cut with scissors along the cuff, the wrist and the fist (the lever it held is left behind), mirrored top to bottom so the cuff comes in from above, 205 px tall; it holds the soapstone (own drawing) and then the torch",
    'forge': "the forge in the workshop and the held scene: its silhouette cut from the page (largest component), 250 px tall; the maker's cast names taken out: on the fire pan covered by a piece of the same pan's front cut from further left, on the blower's housing printed over in the housing's own dark tone (kit2.forge)",
    'torch': "the cutting torch: the largest component of the page region (the figure, without its caption), 150 px long, mirrored and turned 52 degrees so its nozzle meets the line",
    'wall': "Boundary: the front face of Fig. 328 sheared back to the level (a shear of 0.36 about x 230; the courses run level), cropped to the face below the cap stones, mirrored and feather-joined end to end into a long wall (the same plate laid again, as a mason repeats a course), revealed course by course as it rises. Round 2: printed opaque (round 1 only darkened what lay behind it, so the cars on the road showed through its pale stones as letter-like marks at its top, the critic's \"CTW\" and \"Eimo\": they were never in the plate)",
    'pole': "Kingdom Come's telephone pole: Fig. 296 with its four cross-arms; the guy wire leaving the top for the right and the figure's ground line scraped out; 330 px tall; the wires drawn from its arms up and out of the frame",
    'throne': "Kingdom Come's throne: the Bishop's Chair, cut from the page by its silhouette, 210 px (raised on a drawn dais, squashed to 90 %; round 2: rotated 32 degrees back about its rear foot onto a drawn timber wedge, so its seat faces the sky) and 520 px in the close-up (tipped back 28 degrees)",
    'face': "the faces in the iron of Boundary: plate IX's full-face head cut to an oval, its tones pushed dark with a raised rim, printed darker and partly in the rust ink, 30-96 px, crowded in the wall; round 2: each is cast in a drawn cast-iron plate (dark hatched metal, raised rim, four rivets, rust) set into the stone, so the faces are in the iron",
}


def plates():
    out = []
    for j in sorted(glob.glob(os.path.join(PLATES, '*.json'))):
        key = os.path.basename(j)[:-5]; m = json.load(open(j)); bm = m['book_meta']
        out.append(dict(key=key, kind='engraving', title=bm['title'], plate_caption=m['caption'], maker=bm['maker'], year=bm['year'],
                        publication=bm['publisher'], archive_id=bm['id'], url=f"https://archive.org/details/{bm['id']}",
                        fetched_via=f"https://archive.org/cors/{bm['id']}/{bm['file']} (whole PDF; page rendered with pdftoppm)",
                        pdf_page=m['page'], dpi=m['dpi'], region_box_px=m['box'], scissor_polygon_px=m.get('poly'),
                        kept_in=f'sources/plates/{key}' + ('.png' if key.startswith('shade_') else '.jpg'),
                        pd_basis=BOOK_BASIS[m['book']], used_as=USES.get(key, ''), transformations=PRINT))
    return out


def recordings():
    return [dict(key='georgia_railroad', kind='sound recording', title='Georgia Railroad', credited_on_record='Tom Watson [Gid Tanner]; Gid Tanner; Riley Puckett',
                 maker='Gid Tanner and Riley Puckett (fiddle, guitar, voices); Columbia Records', year='1924', recorded='1924-09-11', matrix='140019/1',
                 archive_id='loc-jukebox-674449-georgia-railroad', url='https://archive.org/details/loc-jukebox-674449-georgia-railroad',
                 loc='https://www.loc.gov/item/jukebox-674449/', source_of_record='Library of Congress National Jukebox, mirrored on archive.org',
                 pd_basis=('Public domain in the US: sound recording first published 1924; under the Music Modernization Act (17 U.S.C. sec. 1401) '
                           'recordings first published before 1925 entered the public domain on 1 January 2025 (the brief allows recordings published before 1926).'),
                 kept_in='sources/sound/georgia-railroad_018-066.m4a (seconds 18-66 of the recording, copied from the Part III pilot\'s sources)',
                 seconds_used=[dict(recording_s=[22.0, 61.7], where="Boundary only: a record playing somewhere on the road beyond the wall",
                                    how=('as a 78 (series/leitmotif.surface: band 100-5000 Hz, shellac hiss and crackle, the groove\'s swish once a revolution), '
                                         'then through the wall (series/leitmotif.through_wall): a lowpass that closes from 3600 Hz to 330 Hz as the wall rises, '
                                         'faded in 1 s and out 2 s, ducked under the lines'))],
                 transformations=['decoded to mono 44.1 kHz', 'cut to the seconds given', 'filtered and faded as given'])]


def footage():
    led = {s['clip']: s for s in json.load(open(FILMS))['sources']}
    out = []
    for key, start, d, label, off in R.INTERLUDE_CLIPS:
        s = led[key]; dd = d if d is not None else 6.8
        t0 = s['trimmed_source_seconds'][0] + off
        out.append(dict(key=key, kind='film', title=s['title'], maker=s['maker'], year=s['year'], place=s['place'], as_filmed=s['as_filmed'],
                        archive_id=s['archive_id'], url=s['archive_url'], file=s['file'], loc_mirror=s.get('loc_mirror'), pd_basis=s['pd_basis'],
                        third_party_transformation=s.get('third_party_transformation'),
                        kept_in=f'sources/film/{key}.mp4 (the trim made for the A Movie film, paeleo/two-holes/a069-a-movie, copied with its provenance into sources/film/provenance.json)',
                        source_seconds_used=[round(t0, 2), round(t0 + dd, 2)], interlude_seconds=[start, round(start + dd, 2)], label_printed=label.upper(),
                        transformations=['resampled to 24 fps and 560x420 (Lanczos), greyscale', "levels 3-98 %; toned to the film's one ink and one paper",
                                         'a small gate flicker and 0-2 hairlines per frame', 'set in a ruled frame with its own place and year printed under it',
                                         'the last clip draws in to a small square hung in a ruled sky; the film then cuts into the square, to Kingdom Come at '
                                         'night (own drawing and the plates above); the Kingdom\'s years 1995-1996 are printed only there, never over archive film']))
    return out


def main():
    T = R.timing()
    cast = T['cast']
    doc = dict(
        film='film.mp4 · The Mechanical Riverfront Kingdom · Part II · The Line (1993-1995)',
        rights_summary=('Every outside picture is an engraving published 1789-1920 or a film published 1904-1921, public domain in the US by '
                        'publication before 1931; the one recording was published in 1924 and is public domain under the Music Modernization Act. '
                        'The voices are synthesised with Kokoro (Apache-2.0). No CC-BY material is used. Nothing outside is presented as Druid Hill '
                        '(DeKalb County, Georgia), Atlanta or Ashton: the archive film is labelled with its own place and year, and no Kingdom heading '
                        'or year is printed over it. No WSB-TV, GPB or BooHoo Ramblers material. Clark Ashton appears only as a catalogue engraving of '
                        "a hand; his sculptures were consulted from photographs only, never reproduced, traced or pasted; he is never voiced. What answers "
                        "on Kingdom Come's line is the Eelman's own voice, returned: not a voice of God or of any real person."),
        fragments=plates() + footage(),
        sound=recordings(),
        voices=dict(engine='Kokoro-82M v1.0 (hexgrad), ONNX build kokoro-v1.0.onnx with voices-v1.0.bin, run with the kokoro-onnx package',
                    licence='Apache-2.0 (model and voice packs); kokoro-onnx: MIT', model_url='https://huggingface.co/hexgrad/Kokoro-82M',
                    cast={k: dict(name=v['name'], voice=v['voice'], speed=v['speed'], fx=v['fx']) for k, v in cast.items()},
                    processing=['resampled 24 kHz -> 44.1 kHz, silence trimmed, peak-normalised', "fx 'tin' (the Eelman): a 3.1 ms comb and a 120 Hz high-pass",
                                'room reverbs per shot (synthesised impulse responses)',
                                "the answer on the line: the Eelman's line 'Is anybody on the line?' again, band 500-2600 Hz, soft-clipped, with a long reverb, low"],
                    note=("Recast: the pilot's Vulture voice am_santa inverts the casting gate (it is higher and wider than the Eelman's am_puck). "
                          "On this film's own lines am_echo at 0.8 is lower but wider in range (IQR 42 Hz against the Eelman's 39), so it fails; "
                          "am_liam at 0.8 passes, and Part IV, made at the same time, settled on the same voice. The Eelman stays am_puck (1.08).")),
        words=dict(dialogue='written for this film (build/script.json; narration.txt)',
                   from_the_series='"A line appears in the steel and introduces itself" (SERIES.md / the brief) is acted, not quoted: the Eelman\'s first words are "I am a line."',
                   ekphrasis='part-2/EKPHRASIS.txt, printed sentence by sentence in the caption strip during the held scene'),
        fonts=[dict(name='Liberation Serif / Liberation Mono', licence='SIL Open Font License 1.1', use='cards, captions, labels, credits'),
               dict(name='DejaVu Serif / DejaVu Sans Mono (fallback)', licence='Bitstream Vera licence (DejaVu changes public domain)', use='fallback only')],
        own_drawing=['the plate of steel (ruled, mottled, bevelled), the soapstone line and its stick, the kerf and its glow, the flame, the sparks',
                     "the Eelman's hat, barbs and the fitting of shade and Conger to the score's line (kit2.eelman_line)",
                     'the bench, the iron poles, the yard\'s horizon and embankment, the cars\' headlights',
                     'Adam and the Metal Men (flat riveted silhouettes, from behind)',
                     "the mason's line and stakes, the wall's coping and joints, the rising courses",
                     "Kingdom Come's dais, steps, wires and the receiver horn; the light that runs down the wire",
                     'the year-card marker (series kit), the caption strip, grain and vignette, the archive frame and ruled sky of the interlude'],
        own_sound=['the held scene (lib/scene_sound2.py): room tone, forge, soapstone scratches, the torch\'s pop, hiss and sparks, the clang, '
                   'the pierce, silence, the Vulture\'s fall and landing, the Eelman\'s glide',
                   "the Eelman's leitmotif (a slow glide like a pedal steel, series/leitmotif.eelman_glide), introduced in the held scene and the meeting",
                   "Kingdom Come's dial tone (350 + 440 Hz, the North American dial tone) as the scene's chord; the glide resolves into it",
                   'crickets, wind, dawn birds, the road\'s hum and passing cars, trowel taps, cast-iron clanks, the throne\'s creak, the projector, the congregation chord under card III'],
        consulted_not_used=[dict(what="photographs of Clark Ashton's sculptures (reference only)", where='a scratch folder outside this repository',
                                 how='looked at to learn the forms (the Eelman: flat steel, profile, sideburns, pointed hat; the cast vultures on poles, '
                                     'grey-green and hunched; the throne on its dais; the walls with faces); never copied, traced, pasted, committed or put in the film'),
                            dict(what='the Kingdom II score', where='part-2/score/kingdom-ii-score.json', how='drives the held scene frame for frame; not an outside fragment'),
                            dict(what='Hammond, Rudiments of Practical Bricklaying; Spencerian penmanship plates; Wikimedia Commons', how='looked at and not used (diagrams only; a hand that could read as a likeness; Commons refused this session\'s requests)')],
    )
    json.dump(doc, open(os.path.join(ROOT, 'sources.json'), 'w'), indent=1, ensure_ascii=False)
    print('sources.json:', len(doc['fragments']), 'picture fragments,', len(doc['sound']), 'recordings')


if __name__ == '__main__':
    main()
