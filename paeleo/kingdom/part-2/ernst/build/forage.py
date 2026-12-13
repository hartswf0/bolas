#!/usr/bin/env python3
"""Kingdom II · Ernst. The archive iconographer: fetch the public-domain scans from archive.org, render the pages named
below and cut the plates into ../sources/plates/ (greyscale). Run once; render.py never needs the network.
Usage: python3 build/forage.py   (needs curl and pdftoppm; caches the PDFs in $KINGDOM_CACHE or build/tmp/cache)

Every plate keeps its archive id, the PDF file, the PDF page (1-based, as pdftoppm counts), the dpi it was rendered at,
the crop box in that render's pixels and, where the cut is made with scissors, the scissor polygon. sources.json
repeats these. archive.org /download/ is blocked in this session, so files come through
https://archive.org/cors/<id>/<file> (the same bytes).

Seven plates were already cut for the Part III pilot (shade_02, eel_conger, vulture, sky_day, sky_dawn, sky_night,
ground): they are copied with their own records from ../../part-3/ernst/sources/plates and are listed in PILOT below,
so that this script can also cut them again from the same pages."""
import os, json, subprocess, urllib.parse
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'sources', 'plates')
CACHE = os.environ.get('KINGDOM_CACHE', os.path.join(HERE, 'tmp', 'cache'))

BOOKS = {
    # the pilot's books (Part III)
    'lavater2': dict(id='b33486852_0002', file='b33486852_0002.pdf',
                     title='Essays on Physiognomy, for the promotion of the knowledge and the love of mankind, vol. 2',
                     maker='Johann Caspar Lavater (English edition; engravers as in the volume)', year='1789',
                     publisher='London: G. G. J. and J. Robinson, 1789 (Wellcome Collection copy)'),
    'yarrell_fishes2': dict(id='historyofbritish02yarruoft', file='historyofbritish02yarruoft.pdf',
                            title='A History of British Fishes, vol. 2', maker='William Yarrell; wood engravings (engravers not named on the plates)',
                            year='1836', publisher='London: John Van Voorst, 1836 (University of Toronto copy)'),
    'yarrell_birds1': dict(id='historyofbritish01yarr_0', file='historyofbritish01yarr_0.pdf',
                           title='A History of British Birds, vol. 1', maker='William Yarrell; wood engravings (engravers not named on the plates)',
                           year='1843', publisher='London: John Van Voorst, 1843'),
    'dore_bible': dict(id='dorbiblegaller00doruoft', file='dorbiblegaller00doruoft.pdf',
                       title='The Doré Bible Gallery: containing one hundred superb illustrations',
                       maker='Gustave Doré (designer); wood engravings by his engravers', year='[1890?]',
                       publisher='Philadelphia: Henry Altemus, [1890?] (University of Toronto copy)'),
    # new for Part II: trade catalogues, a building manual, a telephone manual, a church-furniture catalogue
    'buffalo_forge': dict(id='buffalo-forge-blacksmith-tools-cat-78-a-1908', file='Buffalo Forge Blacksmith Tools Cat 78A 1908.pdf',
                          title='Buffalo Blacksmith Tools: Catalogue 78A', maker='Buffalo Forge Co., Buffalo, N.Y. (trade catalogue; illustrators not named)',
                          year='1908', publisher='Buffalo, N.Y.: Buffalo Forge Co., July 1908 (International Tool Catalog Library)'),
    'satterlee_welding': dict(id='united-states-welding-co-1920', file='United States Welding Co 1920.pdf',
                              title='U. S. Oxy-acetylene Light Welding and Lead Burning Outfits: 1920 (pages of the F. E. Satterlee Company catalogue)',
                              maker='F. E. Satterlee Company, Minneapolis (trade catalogue; illustrators not named)', year='1920',
                              publisher='Minneapolis: F. E. Satterlee Co., 1920 (International Tool Catalog Library)'),
    'smith_building': dict(id='notesonbuilding01smitgoog', file='notesonbuilding01smitgoog.pdf',
                           title='Notes on Building Construction, arranged to meet the requirements of the syllabus of the Science and Art Department (Part II)',
                           maker='[Rivington\'s Notes on Building Construction; archive record: P. G. L. Smith]; unsigned wood engravings', year='1876',
                           publisher='London: Rivingtons, 1876 (Google scan)'),
    'miller_telephone': dict(id='americantelepho02millgoog', file='americantelepho02millgoog.pdf',
                             title='American Telephone Practice', maker='Kempster B. Miller; unsigned line engravings', year='1899',
                             publisher='New York: American Electrician Co., 1899 (Google scan)'),
    'swan_church': dict(id='baxter-c.-swan-1887', file='Baxter C. Swan, 1887.pdf',
                        title="Baxter C. Swan's Illustrated Catalogue of Church Furniture", maker='Baxter C. Swan, Philadelphia (trade catalogue; engravers not named)',
                        year='1887', publisher='Philadelphia: Baxter C. Swan, 1887 (Building Technology Heritage Library)'),
}

# key: book, pdf page, dpi, crop box x0 y0 x1 y1 in the render's pixels, caption, optional scissor polygon (page pixels)
PILOT = {
    'shade_02': dict(book='lavater2', page=186, dpi=150, box=(200, 499, 770, 1242), caption='a shade (silhouette), plate 2 of the shades section, vol. 2 pp. 123 ff.'),
    'eel_conger': dict(book='yarrell_fishes2', page=312, dpi=300, box=(170, 405, 1190, 790), caption='THE CONGER (vol. 2 p. 304)'),
    'vulture': dict(book='yarrell_birds1', page=7, dpi=300, box=(290, 1166, 2045, 2703), caption='EGYPTIAN VULTURE (vol. 1 p. 1)'),
    'sky_day': dict(book='dore_bible', page=115, dpi=200, box=(95, 245, 1465, 830), caption='the sky of plate 25, Samson slaying the lion'),
    'sky_dawn': dict(book='dore_bible', page=251, dpi=200, box=(110, 205, 1480, 600), caption='the sky of plate 59, the flight into Egypt'),
    'sky_night': dict(book='dore_bible', page=191, dpi=200, box=(105, 230, 1455, 625), caption='the sky of plate 44, Isaiah'),
    'ground': dict(book='dore_bible', page=251, dpi=200, box=(105, 1690, 1470, 1915), caption='the foreground plain of plate 59, the flight into Egypt'),
}
HAND_POLY = [(310, 1050), (440, 984), (486, 840), (550, 710), (640, 610), (694, 596), (726, 640), (740, 730), (774, 800), (794, 870),
             (786, 930), (750, 964), (714, 984), (660, 1020), (600, 1056), (560, 1120), (550, 1180), (420, 1450), (320, 1260)]
PLATES = {
    'hand': dict(book='buffalo_forge', page=31, dpi=200, box=(250, 520, 1000, 1480), poly=HAND_POLY,
                 caption="the hand on the feed lever of the 'Buffalo Ball Bearing Drills No. 105' (catalogue p. 29); cut with scissors along "
                         "the cuff, the wrist and the fist, leaving the lever behind"),
    'forge': dict(book='buffalo_forge', page=15, dpi=200, box=(360, 690, 2420, 2470), caption="'Buffalo Blacksmiths' Forge No. 670 C' with its blower and hood (catalogue p. 13)"),
    'torch': dict(book='satterlee_welding', page=4, dpi=300, box=(250, 1840, 1480, 2260), caption="'U. S. Cutting Attachments', Fig. 32764B (catalogue p. 290): a cutting torch"),
    'wall': dict(book='smith_building', page=22, dpi=300, box=(765, 700, 1420, 1340), caption='Fig. 328, rubble ashlar (p. 211, Compound Walls)'),
    'pole': dict(book='miller_telephone', page=399, dpi=250, box=(240, 655, 490, 1360), caption='Fig. 296, Guy Stub and Anchor (p. 380): the pole with its four cross-arms'),
    'throne': dict(book='swan_church', page=19, dpi=300, box=(1500, 200, 2300, 1525), caption="'No. 11. Bishop's Chair, 5 ft. high' (catalogue p. 17)"),
    'face': dict(book='lavater2', page=116, dpi=200, box=(560, 640, 950, 1150), caption='plate IX (vol. 2 p. 89): an engraved head, full face; only the face is used'),
}


def pdf(book):
    b = BOOKS[book]; os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, b['file'])
    if not os.path.exists(p):
        url = f"https://archive.org/cors/{b['id']}/{urllib.parse.quote(b['file'])}"
        print('fetch', url, flush=True)
        subprocess.run(['curl', '-s', '-L', '-m', '1800', '-o', p, url], check=True)
    return p


def page(book, n, dpi):
    p = os.path.join(CACHE, f'{book}_{n}_{dpi}')
    for cand in (p + f'-{n:03d}.png', p + f'-{n:02d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(n), '-l', str(n), '-gray', '-png', pdf(book), p], check=True)
    for cand in (p + f'-{n:03d}.png', p + f'-{n:02d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    raise FileNotFoundError(p)


def main(which=None):
    os.makedirs(OUT, exist_ok=True)
    todo = dict(PLATES)
    if which == 'all': todo.update(PILOT)
    for key, spec in todo.items():
        im = page(spec['book'], spec['page'], spec['dpi']).crop(spec['box'])
        if key.startswith('shade'): im.save(os.path.join(OUT, key + '.png'), optimize=True)
        else: im.save(os.path.join(OUT, key + '.jpg'), quality=90)
        meta = dict(spec, **{'book_meta': BOOKS[spec['book']], 'size': im.size})
        json.dump(meta, open(os.path.join(OUT, key + '.json'), 'w'), indent=1)
        print(key, im.size)


if __name__ == '__main__':
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
