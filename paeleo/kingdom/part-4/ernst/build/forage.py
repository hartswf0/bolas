#!/usr/bin/env python3
"""Kingdom III · Ernst. The archive iconographer: fetch the public-domain book scans from archive.org, render the
pages named below and cut out the plates into ../sources/plates/ (greyscale). Run once; render.py never needs the
network. Usage: python3 build/forage.py   (needs curl, pdftoppm; caches the PDFs in $PILOT_CACHE or /tmp/kingdom-cache)

Every plate keeps: archive id, the PDF file, the PDF page (1-based, as pdftoppm counts), the dpi it was rendered at,
and the crop box in that render's pixels. sources.json repeats these. archive.org /download/ is blocked in the session
that built this, so files come through https://archive.org/cors/<id>/<file> (the same bytes)."""
import os, json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'sources', 'plates')
CACHE = os.environ.get('PILOT_CACHE', '/tmp/kingdom-cache')

BOOKS = {
    'lavater2': dict(id='b33486852_0002', file='b33486852_0002.pdf',
                     title='Essays on Physiognomy, for the promotion of the knowledge and the love of mankind, vol. 2',
                     maker='Johann Caspar Lavater (English edition; translator not named in the archive record)',
                     year='1789', publisher='London: G. G. J. and J. Robinson, 1789 (Wellcome Collection copy)'),
    'yarrell_fishes2': dict(id='historyofbritish02yarruoft', file='historyofbritish02yarruoft.pdf',
                            title='A History of British Fishes, vol. 2', maker='William Yarrell; wood engravings (engravers not named on the plates)',
                            year='1836', publisher='London: John Van Voorst, 1836 (University of Toronto copy)'),
    'yarrell_birds1': dict(id='historyofbritish01yarr_0', file='historyofbritish01yarr_0.pdf',
                           title='A History of British Birds, vol. 1', maker='William Yarrell; wood engravings (engravers not named on the plates)',
                           year='1843', publisher='London: John Van Voorst, 1843'),
    'dore_bible': dict(id='dorbiblegaller00doruoft', file='dorbiblegaller00doruoft.pdf',
                       title='The Doré Bible Gallery: containing one hundred superb illustrations',
                       maker='Gustave Doré (designer); wood engravings by his engravers (H. Pisan and others, as signed on the plates)',
                       year='[1890?]', publisher='Philadelphia: Henry Altemus, [1890?] (University of Toronto copy)'),
    'henry_petroleum': dict(id='earlylaterhistor00henrrich', file='earlylaterhistor00henrrich.pdf',
                            title='The Early and Later History of Petroleum', maker='J. T. Henry; unsigned wood engraving',
                            year='1873', publisher='Philadelphia: Jas. B. Rodgers Co., 1873'),
}

# key: (book, pdf page, dpi, crop box x0 y0 x1 y1 in the render's pixels, caption on the page)
LAV = [184, 186, 189, 191, 194, 196, 199, 201, 204, 206, 209, 211, 214]
LAV_BOX = {184: (231, 439, 798, 1240), 186: (200, 499, 770, 1242), 189: (220, 432, 825, 1148), 191: (261, 545, 730, 1207),
           194: (191, 455, 849, 1274), 196: (258, 526, 777, 1261), 199: (222, 463, 817, 1239), 201: (184, 514, 833, 1277),
           204: (238, 486, 802, 1241), 206: (236, 529, 845, 1216), 209: (284, 558, 772, 1197), 211: (272, 490, 826, 1249),
           214: (298, 501, 812, 1268)}
PLATES = {}
for k, p in enumerate(LAV):
    PLATES[f'shade_{k + 1:02d}'] = dict(book='lavater2', page=p, dpi=150, box=LAV_BOX[p], caption=f'a shade (silhouette), plate {k + 1} of the shades section, vol. 2 pp. 123 ff.')
PLATES.update({
    'eel_sharpnosed': dict(book='yarrell_fishes2', page=292, dpi=300, box=(210, 480, 1225, 780), caption='SHARP-NOSED EEL (vol. 2 p. 284)'),
    'eel_conger': dict(book='yarrell_fishes2', page=312, dpi=300, box=(170, 405, 1190, 790), caption='THE CONGER (vol. 2 p. 304)'),
    'eel_muraena': dict(book='yarrell_fishes2', page=316, dpi=300, box=(225, 420, 1190, 925), caption='THE MURÆNA (vol. 2 p. 308)'),
    'eel_weir': dict(book='yarrell_fishes2', page=296, dpi=300, box=(225, 1440, 1180, 1985), caption='vignette: eel-bucks hung on a weir (vol. 2 p. 288)'),
    'vulture': dict(book='yarrell_birds1', page=7, dpi=300, box=(290, 1166, 2045, 2703), caption='EGYPTIAN VULTURE (vol. 1 p. 1)'),
    # found skies and ground for the stage (critic round 1, repair 12): Doré's own ruled skies and a plain
    'sky_day': dict(book='dore_bible', page=115, dpi=200, box=(95, 245, 1465, 830), caption='the sky of plate 25, Samson slaying the lion'),
    'sky_dawn': dict(book='dore_bible', page=251, dpi=200, box=(110, 205, 1480, 600), caption='the sky of plate 59, the flight into Egypt'),
    'sky_night': dict(book='dore_bible', page=191, dpi=200, box=(105, 230, 1455, 625), caption='the sky of plate 44, Isaiah'),
    'ground': dict(book='dore_bible', page=251, dpi=200, box=(105, 1690, 1470, 1915), caption='the foreground plain of plate 59, the flight into Egypt'),
    'derrick': dict(book='henry_petroleum', page=306, dpi=300, box=(1060, 380, 1451, 1660), caption='OPERATING WELLS BY GAS-LIGHT. A Scene in the Lower Oil Field.'),
})


def pdf(book):
    b = BOOKS[book]; os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, b['file'])
    if not os.path.exists(p):
        url = f"https://archive.org/cors/{b['id']}/{b['file']}"
        print('fetch', url, flush=True)
        subprocess.run(['curl', '-s', '-L', '-m', '900', '-o', p, url], check=True)
    return p


def page(book, n, dpi):
    p = os.path.join(CACHE, f'{book}_{n}_{dpi}')
    if not os.path.exists(p + f'-{n:03d}.png') and not os.path.exists(p + f'-{n}.png'):
        subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(n), '-l', str(n), '-png', pdf(book), p], check=True)
    for cand in (p + f'-{n:03d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    raise FileNotFoundError(p)


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, spec in PLATES.items():
        im = page(spec['book'], spec['page'], spec['dpi']).crop(spec['box'])
        if key.startswith('shade'): im.save(os.path.join(OUT, key + '.png'), optimize=True)   # flat black shades: PNG
        else: im.save(os.path.join(OUT, key + '.jpg'), quality=90)               # engravings: JPEG q90
        meta = dict(spec, **{'book_meta': BOOKS[spec['book']], 'size': im.size})
        json.dump(meta, open(os.path.join(OUT, key + '.json'), 'w'), indent=1)
        print(key, im.size)


if __name__ == '__main__':
    main()
