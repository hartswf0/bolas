#!/usr/bin/env python3
"""Kingdom V · Ernst. The archive iconographer: fetch the public-domain sources from archive.org and cut the plates,
film clips and sound excerpts this part uses into ../sources/. Run once; render.py never needs the network.
Usage: python3 build/forage.py   (needs curl, pdftoppm, ffmpeg; caches downloads in $KINGDOM5_CACHE or
/tmp/kingdom5-cache). Files come through https://archive.org/cors/<id>/<file> (plain /download/ is blocked here).

Every plate keeps its archive id, file, page, dpi (or the scan's own pixels) and crop box, written beside it as JSON;
sources.json (ledger.py) repeats them. Plates reused unchanged from the Part III pilot (the Doré skies and plain, the
Yarrell vulture and conger, Lavater's shade 2, Doré's sea) are copied from ../../part-3/ernst/sources/plates/ with
their own JSON. The two 1924 recordings are the pilot's excerpts, copied the same way."""
import os, json, subprocess, shutil, zipfile, io
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(ROOT, 'sources', 'plates'); FILM = os.path.join(ROOT, 'sources', 'film'); SND = os.path.join(ROOT, 'sources', 'sound')
PILOT = os.path.abspath(os.path.join(ROOT, '..', '..', 'part-3', 'ernst', 'sources'))
CACHE = os.environ.get('KINGDOM5_CACHE', '/tmp/kingdom5-cache')
Image.MAX_IMAGE_PIXELS = None

BOOKS = {
    'oriental': dict(id='catalogueofstove00perr', file='catalogueofstove00perr_jp2.zip', kind='jp2zip',
                     title='Catalogue of stoves and hot air furnaces: Oriental Stove Works', maker='Perry & Co.; unsigned and signed trade wood engravings',
                     year='1868', publisher='Albany, N.Y.: Perry & Co., 1868 (Columbia University Libraries, Avery trade catalogues)'),
    'lavater2': dict(id='b33486852_0002', file='b33486852_0002.pdf', kind='pdf',
                     title='Essays on Physiognomy, for the promotion of the knowledge and the love of mankind, vol. 2',
                     maker='Johann Caspar Lavater (English edition); engraved portrait plates',
                     year='1789', publisher='London: G. G. J. and J. Robinson, 1789 (Wellcome Collection copy)'),
    'ganot': dict(id='introductorycou01ganogoog', file='introductorycou01ganogoog.pdf', kind='pdf',
                  title='Introductory course of natural philosophy for the use of high schools and academies (edited from Ganot\'s Popular Physics)',
                  maker='after Adolphe Ganot, ed. William G. Peck; unsigned wood engravings', year='1881',
                  publisher='New York: A. S. Barnes & Co., 1881 (Google scan of a university library copy)'),
    'dore_bible': dict(id='dorbiblegaller00doruoft', file='dorbiblegaller00doruoft.pdf', kind='pdf',
                       title='The Doré Bible Gallery: containing one hundred superb illustrations',
                       maker='Gustave Doré (designer); wood engravings by his engravers',
                       year='[1890?]', publisher='Philadelphia: Henry Altemus, [1890?] (University of Toronto copy)'),
}

# key: (book, page (pdf page or jp2 leaf), dpi (pdf only), crop box in that render's pixels, caption)
PLATES = {
    # the stoves: seven engraved cast-iron stoves from the 1868 catalogue (leaf = scan number)
    'stove_doubletop': dict(book='oriental', page=13, box=(887, 340, 1705, 2340), caption='The Improved Oriental Double Top Base Burning Coal Stove (p. 11)'),
    'stove_baseburner': dict(book='oriental', page=14, box=(863, 445, 1660, 2100), caption='The Improved Oriental Base Burning Coal Stove (p. 12)'),
    'stove_parlorcook': dict(book='oriental', page=15, box=(860, 340, 1677, 2020), caption='The Improved Oriental Parlor Cook Base Burning Coal Stove (p. 13)'),
    'stove_aurora': dict(book='oriental', page=29, box=(624, 318, 1821, 2650), caption='The "Aurora" Gas Burner (p. 27)'),
    'stove_russian': dict(book='oriental', page=30, box=(381, 362, 1536, 3140), caption='The Russian Coal Burner (p. 28)'),
    'stove_globe': dict(book='oriental', page=31, box=(631, 826, 1786, 2550), caption='The New Globe (p. 29)'),
    'stove_superb': dict(book='oriental', page=39, box=(902, 996, 1782, 2318), caption='The Superb Coal Burner (p. 37)'),
    # the hybrid machines: Ganot's press, beam engine and projecting apparatus; the workman at the press is the driver
    'press': dict(book='ganot', page=110, dpi=300, box=(480, 1060, 1210, 2040), caption='Fig. 85, the hydraulic press, in perspective (p. 93)'),
    'workman': dict(book='ganot', page=110, dpi=300, box=(205, 1320, 505, 2010), caption='Fig. 85: the workman at the pump lever (p. 93)'),
    'beam_engine': dict(book='ganot', page=306, dpi=300, box=(190, 880, 1215, 2010), caption='Fig. 226, mechanism of the condensing engine (p. 289)'),
    'projector': dict(book='ganot', page=407, dpi=300, box=(205, 975, 1215, 2040), caption='Fig. 313, the photo-electric microscope projecting on a screen (p. 390)'),
    # Doré's fire: the flames of the Fiery Furnace (plate 50, Daniel iii)
    'dore_furnace': dict(book='dore_bible', page=215, dpi=200, box=(0, 0, 0, 0), caption='plate 50, The Fiery Furnace (Daniel iii): the flames'),
}
# Lavater's engraved portrait heads (vol. 2): the faces that look out of the firebox doors. page: crop box at 300 dpi
FACES = {1: (96, (867, 1224, 1459, 1989)), 2: (98, (798, 1129, 1339, 1829)), 3: (106, (715, 1206, 1483, 2127)),
         4: (108, (689, 1165, 1309, 1884)), 5: (116, (749, 870, 1419, 1763)), 6: (149, (581, 1166, 1136, 1838)),
         7: (501, (604, 938, 1422, 1873)), 8: (111, (647, 968, 1501, 2188)), 9: (491, (514, 935, 1368, 1866)),
         10: (496, (596, 995, 1389, 1901)), 11: (113, (629, 1031, 1292, 1886)), 12: (369, (1152, 644, 1498, 1064))}
for k, (p, box) in FACES.items():
    PLATES[f'face_{k:02d}'] = dict(book='lavater2', page=p, dpi=300, box=box, caption=f'engraved portrait head, vol. 2 plate on pdf page {p}')

FILMS = {   # key: (archive id, file, title, year, place as labelled, rights, start s, length s)
    'marines_1898': ('loc-film-00694279-parade-of-marines-u-s-cruiser-brooklyn', '00048490.mp4', 'Parade of Marines, U.S. cruiser "Brooklyn"', 1898,
                     'Marines of the U.S. cruiser Brooklyn', 'Public domain: American film first published 1898-1903; LoC: no known restrictions. archive.org licence: Public Domain Mark 1.0', 20.0, 30.0),
    'gundrill_1900': ('loc-film-00694221-gun-drill-by-naval-cadets-at-newport-training-school', '01998883.mp4', 'Gun drill by naval cadets at Newport Training School', 1900,
                      'Naval Training School, Newport, Rhode Island', 'Public domain: American film first published 1891-1915; LoC: no known restrictions. archive.org licence: Public Domain Mark 1.0', 12.0, 30.0),
    'market_1903': ('loc-film-00694416-market-street-before-parade', '00045689.mp4', 'Market Street before parade', 1903,
                    'Market Street, San Francisco', 'Public domain: American film first published before 1926; LoC: no known restrictions. archive.org licence: Public Domain Mark 1.0', 20.0, 30.0),
}
COPY_PLATES = ['sky_day', 'sky_dawn', 'sky_night', 'ground', 'vulture', 'eel_conger', 'shade_02', 'dore_mariner_lonely']
COPY_SOUND = ['john-henry_002-036.m4a', 'georgia-railroad_018-066.m4a']


def fetch(ident, fn):
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, fn.replace('/', '_'))
    if not os.path.exists(p):
        url = f"https://archive.org/cors/{ident}/{fn}"; print('fetch', url, flush=True)
        subprocess.run(['curl', '-s', '-L', '-m', '1200', '-o', p, url.replace(' ', '%20')], check=True)
    return p


def page(book, n, dpi=None):
    b = BOOKS[book]; src = fetch(b['id'], b['file'])
    if b['kind'] == 'jp2zip':
        with zipfile.ZipFile(src) as z:
            name = f"{b['id']}_jp2/{b['id']}_{n:04d}.jp2"
            return Image.open(io.BytesIO(z.read(name))).convert('L')
    p = os.path.join(CACHE, f'{book}_{n}_{dpi}')
    for cand in (p + f'-{n:03d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(n), '-l', str(n), '-png', src, p], check=True)
    for cand in (p + f'-{n:03d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    raise FileNotFoundError(p)


def main():
    for d in (OUT, FILM, SND): os.makedirs(d, exist_ok=True)
    for key, spec in PLATES.items():
        im = page(spec['book'], spec['page'], spec.get('dpi'))
        box = spec['box']
        if key == 'dore_furnace':      # the plate's picture area, found by its dark frame; the signatures stay outside the crop
            a = np.asarray(im, np.float32); m = a < 110; ys, xs = np.nonzero(m[:, :])
            box = (int(np.percentile(xs, 1)) + 30, int(np.percentile(ys, 1)) + 30, int(np.percentile(xs, 99)) - 30, int(np.percentile(ys, 99)) - 120)
        im = im.crop(box); im.save(os.path.join(OUT, key + '.jpg'), quality=90)
        meta = dict(spec, box=list(box), book_meta=BOOKS[spec['book']], size=im.size)
        json.dump(meta, open(os.path.join(OUT, key + '.json'), 'w'), indent=1); print(key, im.size)
    for key in COPY_PLATES:
        for ext in ('.jpg', '.png', '.json'):
            s = os.path.join(PILOT, 'plates', key + ext)
            if os.path.exists(s): shutil.copy(s, OUT)
    for fn in COPY_SOUND: shutil.copy(os.path.join(PILOT, 'sound', fn), SND)
    for key, (ident, fn, title, year, place, rights, t0, d) in FILMS.items():
        src = fetch(ident, fn); out = os.path.join(FILM, key + '.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t0), '-t', str(d), '-i', src, '-an', '-vf',
                        'scale=640:-2,format=gray', '-c:v', 'libx264', '-crf', '26', '-preset', 'slow', out], check=True)
        json.dump(dict(archive_id=ident, file=fn, url=f'https://archive.org/details/{ident}', title=title, year=year, place=place,
                       rights=rights, excerpt_s=[t0, t0 + d], transformations=['cut', 'scaled to 640 wide', 'greyscale', 'no sound']),
                  open(os.path.join(FILM, key + '.json'), 'w'), indent=1)
        print(key, 'film')


if __name__ == '__main__':
    main()
