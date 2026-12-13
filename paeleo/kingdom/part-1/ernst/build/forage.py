#!/usr/bin/env python3
"""Kingdom I · Ernst. The archive iconographer: fetch the public-domain book scans from archive.org, render the pages
named below and cut out the plates into ../sources/plates/ (greyscale). Run once; render.py never needs the network.
Usage: python3 build/forage.py   (needs curl, pdftoppm; caches the PDFs in $KINGDOM_CACHE or /tmp/kingdom-i-cache)

Every plate keeps: archive id, the PDF file, the PDF page (1-based, as pdftoppm counts), the dpi it was rendered at,
the crop box in that render's pixels and any rotation. sources.json repeats these. archive.org /download/ is blocked in
the session that built this, so files come through https://archive.org/cors/<id>/<file> (the same bytes).
The skies, the plain and the Egyptian Vulture are the pilot's plates (part-3/ernst/sources/plates), copied with their
own json; forage.py does not refetch them."""
import os, json, subprocess
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'sources', 'plates')
CACHE = os.environ.get('KINGDOM_CACHE', '/tmp/kingdom-i-cache')

BOOKS = {
    'albinus': dict(id='b33543963', file='b33543963.pdf', title='Tabulae sceleti et musculorum corporis humani',
                    maker='Bernhard Siegfried Albinus; plates engraved by Jan Wandelaar', year='1747',
                    publisher='Leiden: J. & H. Verbeek, 1747 (Wellcome Collection copy)'),
    'appletons1': dict(id='appletonscyclopa01dapp', file='appletonscyclopa01dapp.pdf', title="Appletons' Cyclopaedia of Applied Mechanics, vol. 1",
                       maker='Park Benjamin (ed.); unsigned wood engravings', year='1880', publisher='New York: D. Appleton and Company, 1880'),
    'appletons2': dict(id='appletonscyclopa02dapp', file='appletonscyclopa02dapp.pdf', title="Appletons' Cyclopaedia of Applied Mechanics, vol. 2",
                       maker='Park Benjamin (ed.); unsigned wood engravings', year='1880', publisher='New York: D. Appleton and Company, 1880'),
    'prescott': dict(id='speakingtelepho01presgoog', file='speakingtelepho01presgoog.pdf',
                     title='The Speaking Telephone, Talking Phonograph, and Other Novelties', maker='George B. Prescott; unsigned wood engravings',
                     year='1878', publisher='New York: D. Appleton and Company, 1878'),
}

# key: (book, pdf page, dpi, crop box in the render's pixels, rotation applied before cropping, caption)
PLATES = {
    # Albinus's outline plates ('tabulae' in outline, printed to key the shaded plates): clean contours, cut with scissors
    'alb_adam': dict(book='albinus', page=37, dpi=60, box=(60, 170, 1180, 1730), caption='Tabula I musculorum, the outline plate (a man, front)'),
    'alb_m2': dict(book='albinus', page=44, dpi=60, box=(60, 170, 1180, 1730), caption='Tabula II musculorum, the outline plate (front)'),
    'alb_m3': dict(book='albinus', page=50, dpi=60, box=(60, 170, 1180, 1730), caption='Tabula III musculorum, the outline plate (front)'),
    'alb_m4': dict(book='albinus', page=56, dpi=60, box=(60, 170, 1180, 1730), caption='Tabula IV musculorum, the outline plate (front)'),
    'alb_skel': dict(book='albinus', page=20, dpi=60, box=(60, 120, 1180, 1730), caption='Tabula I sceleti, the outline plate (the skeleton, front)'),
    'rivet_plate': dict(book='appletons2', page=703, dpi=300, box=(285, 1760, 1590, 2300), caption='riveted plates planed through the rivets (Fig. 3681), vol. 2 p. 671'),
    'headlamp': dict(book='appletons2', page=320, dpi=300, rot=270, box=(1930, 380, 2180, 760), caption="the head-light of 'The American Locomotive' (plate facing vol. 2 p. 304)"),
    'forge': dict(book='appletons1', page=844, dpi=300, box=(310, 1690, 2100, 3060), caption='a forge with anvil and fan blower (Fig. 1711), vol. 1 p. 818'),
    'engine': dict(book='appletons1', page=695, dpi=300, box=(1300, 640, 2140, 1430), caption="Whitman & Burrell's portable engine on four wheels (Fig. 1427), vol. 1 p. 673"),
    'crane': dict(book='appletons1', page=435, dpi=300, box=(300, 380, 2380, 1490), caption='a wrought-iron jib crane on a truck (Fig. 922), vol. 1 p. 419'),
    'derrick': dict(book='appletons1', page=441, dpi=300, box=(250, 380, 2100, 3060), caption='a derrick: mast, boom and guys (Fig. 935), vol. 1 p. 425'),
    'telephone_box': dict(book='prescott', page=36, dpi=300, box=(356, 900, 1586, 1822), caption='the box telephone with its call bell (Fig. 11), p. 24'),
    'telephone_hand': dict(book='prescott', page=35, dpi=300, box=(643, 964, 1209, 1700), caption="a hand holding Phelps's telephone (Fig. 10), p. 23"),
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
    for cand in (p + f'-{n:03d}.png', p + f'-{n:04d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    subprocess.run(['pdftoppm', '-r', str(dpi), '-f', str(n), '-l', str(n), '-gray', '-png', pdf(book), p], check=True)
    for cand in (p + f'-{n:03d}.png', p + f'-{n:04d}.png', p + f'-{n}.png'):
        if os.path.exists(cand): return Image.open(cand).convert('L')
    raise FileNotFoundError(p)


def main():
    os.makedirs(OUT, exist_ok=True)
    for key, spec in PLATES.items():
        if os.path.exists(os.path.join(OUT, key + '.json')): continue
        im = page(spec['book'], spec['page'], spec['dpi'])
        if spec.get('rot') == 270: im = im.transpose(Image.ROTATE_270)
        im = im.crop(spec['box'])
        im.save(os.path.join(OUT, key + '.jpg'), quality=90)
        meta = dict(spec, **{'book_meta': BOOKS[spec['book']], 'size': im.size})
        json.dump(meta, open(os.path.join(OUT, key + '.json'), 'w'), indent=1)
        print(key, im.size, flush=True)


if __name__ == '__main__':
    main()
