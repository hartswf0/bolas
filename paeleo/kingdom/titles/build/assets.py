"""Titles · the card's found ground, cut from the public-domain plates in ../sources/plates/ into
series/card_assets/ (greyscale PNG, levelled). Deterministic. Listed in ../sources.json with these regions."""
import os, numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'sources', 'plates'); OUT = os.path.join(HERE, 'series', 'card_assets')

# key: (plate file, crop box in the plate file's pixels, levels lo/hi percentiles, gamma, what it is)
CUTS = {
    'sky_night': ('sky_night.jpg', None, 1.0, 99.5, 1.0, "Doré's night sky (Bible Gallery plate 44, the sky band only)"),
    'river': ('dore_mariner_lonely.jpg', (310, 430, 560, 530), 1.0, 99.6, .62, "Doré's sea from 'So lonely' (Rime of the Ancient Mariner, 1876): the Mechanical River"),
    'clay': ('ground.jpg', (0, 0, 1365, 140), 1.0, 99.5, 1.0, "the foreground plain of Doré's plate 59, rows 0-140 only: above the signatures 'G. Doré' and 'Quartley' (rows 175-225), so neither is visible"),
}


def build():
    os.makedirs(OUT, exist_ok=True)
    for key, (fn, box, lo, hi, g, _) in CUTS.items():
        im = Image.open(os.path.join(SRC, fn)).convert('L')
        if box: im = im.crop(box)
        a = np.asarray(im, np.float32) / 255
        l, h = np.percentile(a, lo), np.percentile(a, hi)
        v = np.clip((a - l) / max(1e-3, h - l), 0, 1) ** g
        Image.fromarray((v * 255).astype(np.uint8)).save(os.path.join(OUT, key + '.png'), optimize=True)
    return OUT


if __name__ == '__main__':
    print(build())
