#!/usr/bin/env python3
"""Kingdom Prologue · Ernst. The archive iconographer (after Part IV's forage.py): fetch the public-domain book scans
from archive.org, render the pages named below and cut the plates into ../sources/plates/ (greyscale). Run once;
render.py never needs the network.  Usage: python3 build/forage.py [key ...]   (needs curl, pdftoppm)
PDFs are cached in $P0_CACHE (default: build/tmp/forage).

Every plate keeps: archive id, the PDF file, the PDF page (1-based, as pdftoppm counts), the dpi it was rendered at,
an optional rotation (degrees, PIL convention, applied to the rendered page before cropping), the crop box in that
render's pixels, and any `erase` boxes (signature or lettering painted out to paper, documented in sources.json).
archive.org /download/ is blocked in the session that built this, so files come through
https://archive.org/cors/<id>/<file> (the same bytes).

The plates carried over from Parts III-IV (Doré's night and day skies, his plain, the Ancient Mariner's sea) are
copied from ../../part-4/ernst/sources/plates and ../../part-3/ernst/sources/plates with their own .json."""
import os, json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'sources', 'plates')
CACHE = os.environ.get('P0_CACHE', os.path.join(HERE, 'tmp', 'forage'))
Image.MAX_IMAGE_PIXELS = None

BOOKS = {
    'gurley': dict(id='manualofprincipa00wleg_4', file='manualofprincipa00wleg_4.pdf',
                   title='A manual of the principal instruments used in American engineering and surveying (25th edition)',
                   maker='W. & L. E. Gurley; wood engravings (the transit signed by its engraver: painted out)', year='1884',
                   publisher='Troy, N.Y.: W. & L. E. Gurley, 1884 (University of Illinois copy)'),
    'gray': dict(id='b20386424', file='b20386424.pdf', title='Anatomy, descriptive and surgical (2nd edition)',
                 maker='Henry Gray; drawings by H. V. Carter; wood engravings (unsigned at this figure)', year='1860',
                 publisher='London: J. W. Parker, 1860 (Wellcome Collection copy; Public Domain Mark)'),
    'luqueer': dict(id='illustratedcatal00rslu', file='illustratedcatal00rslu.pdf',
                    title='Illustrated catalogue & price list of harness and every article necessary for the horse, stable & carriage',
                    maker='R. S. Luqueer & Co.; unsigned wood engravings (an engraver\'s mark under the horse painted out)', year='1890',
                    publisher='New York: R. S. Luqueer & Co., [1890] (Smithsonian Libraries copy)'),
    'coachmaker': dict(id='gri_33125000005005', file='gri_33125000005005.pdf',
                       title="The coach-makers' illustrated hand-book", maker='Isaac D. Ware; scale drafts engraved for the book',
                       year='1875', publisher='Philadelphia: I. D. Ware, 1875 (Getty Research Institute copy)'),
    'hiscox': dict(id='horselessvehicle00hiscrich', file='horselessvehicle00hiscrich.pdf',
                   title='Horseless vehicles, automobiles, motor cycles operated by steam, hydro-carbon, electric and pneumatic motors',
                   maker='Gardner D. Hiscox; line engravings (makers not named)', year='1900',
                   publisher='New York: N. W. Henley & Co., 1900 (University of California copy)'),
}

# key: (book, pdf page, dpi, crop box x0 y0 x1 y1 in the render's pixels (after `rot`), caption on the page)
PLATES = {
    'transit': dict(book='gurley', page=33, dpi=300, box=(190, 500, 1110, 1425),
                    caption="Fig. 1, the Engineers' Transit, cut above the tripod (the engraver's signature on the tripod is below the crop; the legs are the film's own drawing)"),
    'level': dict(book='gurley', page=183, dpi=300, box=(20, 230, 1195, 862), erase=[[(698, 515), (748, 515), (748, 645), (698, 645)]],
                  caption="Fig. 45, the Architects' Level, with tripod (the engraver's signature on a tripod leg painted out)"),
    'rod': dict(book='gurley', page=189, dpi=300, box=(80, 230, 235, 1790), caption='Fig. 48, the Philadelphia levelling rod'),
    'chain': dict(book='gurley', page=217, dpi=300, box=(100, 520, 1140, 800), caption="Fig. 68, Grumman's patent chain links"),
    'pen': dict(book='gurley', page=231, dpi=300, box=(650, 1190, 712, 1625), caption='No. 424, a drawing pen (Swiss drawing instruments)'),
    'skin': dict(book='gray', page=618, dpi=400, box=(820, 1360, 1565, 2560),
                 caption='Fig. 297, A Sectional View of the Skin (magnified); the side lettering is outside the crop'),
    'horse': dict(book='luqueer', page=21, dpi=200, box=(80, 90, 1690, 1250), erase=[[(1290, 1120), (1500, 1120), (1500, 1200), (1290, 1200)]],
                  caption='a horse in single buggy harness, p. 11'),
    'wagon': dict(book='luqueer', page=57, dpi=200, box=(770, 655, 1740, 1210), caption='No. IX, express wagon, p. 47'),
    'coach': dict(book='coachmaker', page=43, dpi=200, rot=90, box=(255, 300, 1525, 1000), caption='Diagram No. 9, half-inch scale: a coach in elevation (scale drafting)'),
    'trap': dict(book='hiscox', page=245, dpi=300, box=(60, 780, 1300, 1680), caption='Fig. 178, the Mueller Trap'),
    'runabout': dict(book='hiscox', page=248, dpi=300, box=(240, 730, 1370, 1690), caption='Fig. 181, the Hertel Motor Carriage'),
}


def pdf(book):
    b = BOOKS[book]; os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, b['file'])
    if not os.path.exists(p):
        url = f"https://archive.org/cors/{b['id']}/{b['file']}"
        print('fetch', url, flush=True)
        subprocess.run(['curl', '-s', '-L', '-m', '1800', '-o', p, url], check=True)
    return p


def page(book, n, dpi):
    p = os.path.join(CACHE, f'{book}_{n}_{dpi}')
    for cand in [p + f'-{n:0{k}d}.png' for k in (4, 3, 2, 1)]:
        if os.path.exists(cand): return Image.open(cand).convert('L')
    subprocess.run(['nice', '-n', '5', 'pdftoppm', '-r', str(dpi), '-f', str(n), '-l', str(n), '-gray', '-png', pdf(book), p], check=True)
    for cand in [p + f'-{n:0{k}d}.png' for k in (4, 3, 2, 1)]:
        if os.path.exists(cand): return Image.open(cand).convert('L')
    raise FileNotFoundError(p)


def main():
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    for key, spec in PLATES.items():
        if only and key not in only: continue
        pg = page(spec['book'], spec['page'], spec['dpi'])
        if spec.get('rot'): pg = pg.rotate(spec['rot'], expand=True)
        paper = int(np.percentile(np.asarray(pg.crop(spec['box'])), 80))   # the page's own paper tone
        for poly in spec.get('erase', []):             # an engraver's signature painted out to paper
            ImageDraw.Draw(pg).polygon([tuple(p) for p in poly], fill=paper)
        im = pg.crop(spec['box']); im.save(os.path.join(OUT, key + '.jpg'), quality=92)
        meta = dict(spec, **{'book_meta': BOOKS[spec['book']], 'size': im.size})
        json.dump(meta, open(os.path.join(OUT, key + '.json'), 'w'), indent=1)
        print(key, im.size)


if __name__ == '__main__':
    main()
