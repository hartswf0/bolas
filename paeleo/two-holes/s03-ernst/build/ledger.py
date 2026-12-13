"""SCION 03 · Ernst. The rights ledger: every outside fragment, where it came from, why it may be used, which region of
it is used and every transformation applied. Written to sources.json by render.py. Boxes and polygons are in the
pixels of the ORIGINAL Commons file (sources/ keeps a greyscale copy, downscaled only where noted)."""
import json, os, re
import plates as PL

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', 'sources')
COMMON_STEPS = ['converted to greyscale', 'cropped to the region given', 'reduced with Lanczos resampling to the size given',
                'unsharp mask (radius 1.2, 60 %)', 'levels: black and white points at the percentiles given',
                'printed in the film\'s one ink (#100e0e) on the film\'s one paper (#f4eede), with the shared paper grain and vignette']


def meta(key):
    m = json.load(open(os.path.join(SRC, key + '.json'))); e = m['extmetadata']
    clean = lambda v: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', v or '')).strip()
    return dict(commons_page=m['page'], original_url=m['original'].split('?')[0], original_size_px=m['original_size'],
                commons_licence_field=clean(e.get('LicenseShortName')), commons_credit_field=clean(e.get('Credit')),
                commons_artist_field=clean(e.get('Artist'))[:120], commons_date_field=clean(e.get('DateTimeOriginal'))[:60],
                kept_in=f'sources/{key}.jpg (greyscale copy)')


def ledger():
    frags = [
        dict(key='nasmyth_hammer', title='The Nasmyth steam hammer', maker='unsigned line engraving (engraver not named)',
             publication='Popular Science Monthly, vol. 38 (New York: D. Appleton, 1890–91), p. 349 (Commons file PSM V38 D349)',
             year='1890–1891', archive_id='Wikimedia Commons: File:PSM_V38_D349_The_nasmyth_steam_hammer.jpg',
             pd_basis='Published in the United States in 1890–91, before 1931: public domain in the US. Commons: "Public domain".',
             uses=[
                 dict(role='the Sky Saw: the hammer\'s housing, cylinder and ram (the hybrid\'s machine half)',
                      region_box=[520, 20, 1450, 1700], cut='silhouette of the ink on white, holes filled (the plate\'s paper travels with the cut)',
                      size='reduced to about 200 px tall', extra=['pasted standing on the drawn hill at x=96']),
                 dict(role='the twelve souls: the standing workman at the hammer\'s platform, cut along his contour',
                      region_box=[235, 920, 405, 1505], polygon=PL.FIG_STAND, size='50 px tall',
                      extra=['repeated twelve times; every second copy mirrored', 'per frame: rotated by up to 9 degrees with its sway, and moved along the score\'s path']),
             ]),
        dict(key='singer_1851', title='The Singer Machine, August 12, 1851 (earliest model filed in the Patent Office)', maker='unsigned wood engraving, Scientific American',
             publication='Scientific American, 1 November 1851 (the Commons scan is a later reproduction captioned as such; the caption is cut away)',
             year='1851', archive_id='Wikimedia Commons: File:Singer_Sewing_Machine_1851.jpg',
             pd_basis='Published in the United States in 1851, before 1931: public domain in the US. Commons: "Public domain".',
             uses=[dict(role='the Sky Stitcher\'s body (the hybrid\'s machine half), set on drawn heron legs; the heron neck leaves it where the needle bar was',
                        region_box=[10, 0, 500, 500], cut='silhouette of the ink on white, holes filled', size='132 px wide')]),
        dict(key='dore_paradiso31', title='Paradiso, Canto 31 (the Empyrean: Dante and Beatrice before the celestial rose)', maker='Gustave Doré (designer); wood engraving',
             publication='Dante, La Divina Commedia: Il Paradiso, illustrated by Gustave Doré (Paris: Hachette, 1868)',
             year='1868', archive_id='Wikimedia Commons: File:Paradiso_Canto_31.jpg',
             pd_basis='Published 1868; Doré died 1883: public domain in the US (before 1931) and worldwide (author died more than 100 years ago). Commons: "Public domain".',
             uses=[dict(role='what the torn hole shows: the rose of light (the first hole\'s beyond)', region_box=PL.PL_BOX['dore_paradiso31'],
                        cut='rectangle, seen only through the torn hole', size='300 px tall', extra=['levels 6–99 %, gamma 0.9', 'brightened toward white for about 1 s around 11.0 s (the unison)']),
                   dict(role='the saint of the Sky Saw: Dante and Beatrice, cut together along their contour, standing on the hammer\'s cylinder inside a drawn nimbus',
                        region_box=[386, 700, 456, 824], polygon=PL.FIG_PILGRIMS, size='46 px tall')]),
        dict(key='dore_mariner_lonely', title='"So lonely \'twas, that God himself / Scarce seemèd there to be" (the Mariner in the rigging)', maker='Gustave Doré (designer); wood engraving',
             publication='Samuel Taylor Coleridge, The Rime of the Ancient Mariner, illustrated by Gustave Doré (London and New York, 1876)',
             year='1876', archive_id='Wikimedia Commons: File:Dore-So_lonely.jpg',
             pd_basis='Published 1876; Doré died 1883: public domain in the US (before 1931) and worldwide. Commons: "Public domain".',
             uses=[dict(role='the thirteenth soul: the Mariner hanging from the rigging by both hands, cut along his contour (the character who crosses from his own engraving into this one)',
                        region_box=[136, 152, 314, 610], polygon=PL.FIG_MARINER, size='64 px tall', extra=['levels 1–99.5 %, gamma 0.85', 'per frame: rotated with his own sway and moved along the score\'s path']),
                   dict(role='the Mechanical River: two strips of the moonlit sea, joined end to end twelve times with 48 px feathered seams, sliding left under the cars (faster after 28 s)',
                        region_box=[[322, 398, 592, 484], [330, 300, 600, 386]], cut='rectangles', size='94 px tall', extra=['levels 1–99.6 %, gamma 0.62 (lightened so the cars read against it)', 'a strand of the plate\'s rigging stays in the first strip: kept'])]),
    ]
    for f in frags:
        f.update(meta(f['key'])); f['transformations_common'] = COMMON_STEPS
    own = dict(maker='this swarm (SCION 03), drawn in code in build/plates.py and build/engrave.py, in the engraved manner of the plates',
               licence='own work, made for this film',
               items=['the sky: ruled lines heavy at the zenith, cloud banks left as paper', 'the hill: lines following its swell, cross-hatching at its foot, grass ticks',
                      'the torn edge of the first hole (white fibrous rim; the same tear pattern grows with each stroke)',
                      'the square hole: the tailor\'s pricking (11.6–13.3 s), the knife line, the flap folded back in shadow, the five sutures and the hairline scar',
                      'what the square hole shows: a wall of switchboard jacks with cords (drawn after the idea of the PSM telephone-switchboard plates, which could not be fetched; nothing copied)',
                      'the saw blade, its handle, the nimbus, the paper scraps thrown at each stroke',
                      'the Control Tower: a lighthouse shaft whose lantern is a panel of jacks',
                      'the Stitcher\'s heron legs, neck, head, plume, beak-needle and thread',
                      'the hook of the Redemption Chandelier: a chandelier crown of scrolled arms and candle cups over a crane hook',
                      'the line, the knots of the voice travelling down it, the twelve threads, the slack and the fall',
                      'the thirteen carriages (one drawing repeated, every second mirrored) and the passengers in their windows',
                      'the plate\'s printed edge rule'])
    sound = dict(maker='this swarm, synthesised in build/sound.py from the score\'s clock; no recordings of any kind are used', licence='own work')
    not_obtained = dict(note='Wanted and requested from upload.wikimedia.org one at a time with pauses and back-off, but refused with HTTP 429 '
                             '("request does not comply with our robot policy") for the whole session; not used, and nothing was put in their place '
                             'except the swarm\'s own drawing listed above.',
                        files=['File:PSM V70 D244 Gilliland telephone switchboard of 1883.png (for the square hole\'s beyond)',
                               'File:Gustave Doré - Ludgate Hill.jpg (for the cars and more souls)', 'File:Flammarion.jpg (the sky\'s edge)',
                               'File:PSM V04 D557 Grey heron in full flight.jpg (the Stitcher\'s neck)', 'File:126.The Prophet Ezekiel.jpg (a saint\'s head)',
                               'File:PSM V12 D583 Bell telephone in use.jpg (the voice)', 'File:Over London by Rail Gustave Doré c1870.jpg (commuters)',
                               'File:1886-03-22, La Ilustración Española y Americana, El servicio telefónico en Madrid, Interior de la estación central.jpg (the Superstructure\'s works)'])
    return dict(film='film.mp4', swarm='SCION 03 · Max Ernst — Surreal Collage Grammar', fragments=frags, own_drawing=own, sound=sound,
                not_obtained=not_obtained,
                rights_summary='Every outside fragment is a nineteenth-century engraving published 1851–1891, US public domain by publication before 1931; no CC-BY material is used, so no credit line is legally required; credits are given in method.md and here. Nothing outside is presented as Druid Hill, Atlanta or Ashton.')
