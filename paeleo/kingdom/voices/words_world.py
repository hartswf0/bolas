"""Words to world: a SCION pass driven by the archive's own words.

In the Found Story every found sentence says the series' line in other words ("Out of the sky!" is said as
"Up, up, high in the air."). This pass takes those other words at their word: the thing a found sentence names comes
into the picture while it is said, as a cut-out engraving in the series' one ink (SCION 03 · Max Ernst: collage from
catalogues and trade plates). It enters on the sentence's first sound, acts what the words say, and leaves when the
voice stops. The story, staging, captions and cameras of the part are not touched.

Sources: Library of Congress Prints & Photographs, items dated before 1931 whose rights statement reads "No known
restrictions on publication" (world_forage.py gathers the candidates). The trade-mark registrations are United States
government records; the drawings are old enough to be in the public domain. No signature, name, address or
handwriting is kept: each plate is cropped to the thing alone (the crop boxes below), and every plate's source,
crop and treatment are written to world/plates.json.

  python3 words_world.py cut      crop and ink every plate -> world/plates/<key>.png, world/plates.json, world/plates.jpg
  (render)                        import words_world; W = words_world.Inserts(record_json); rgb = W.draw(rgb, f)
"""
import os, sys, json
import numpy as np

H = os.path.dirname(os.path.abspath(__file__))
SCR = '/tmp/claude-0/s/829919379808/scratchpad/world'          # world_forage.py's candidates (not kept: the plates are)
PD = os.path.join(H, 'world', 'plates')
INK = np.array([22, 17, 15], np.float32)                         # the Kingdom's ink and paper (part-2/ernst/build/lib/world.py)
PAPER = np.array([241, 233, 214], np.float32)
FPS = 24

# sentence -> (plate key, candidate no., crop box as fractions x0 y0 x1 y1, act, what the found words name[, options])
# options: floor, gamma (the ink curve); tight (paper only under the lines, for open drawings); vig (an elliptical feather, as a fraction of the plate, for whole scenes);
#          mask (boxes, as fractions of the crop, cleared: a stamp's head, a margin's notes)
PLATES = {
    '2.1.0':  ('sun',        9, (.25, .405, .75, .60), 'rise',    'Fine morning, good times.', dict(tight=True)),
    '2.1.1':  ('hand',       2, (.40, .445, .62, .53), 'point',   "Hey, that's for me."),
    '2.2.0':  ('eye',        1, (.13, .13, .95, .66), 'open',    'Yes, I see.', dict(vig=.25)),
    '2.7.0':  ('balloon',    1, (.70, .185, .935, .72), 'ascend', 'Up, up, high in the air.'),
    '2.8.0':  ('thermo',     2, (.19, .425, .83, .49), 'hang',    'We know not warmed up yet.'),
    '2.8.1':  ('steps',      4, (.30, .29, .66, .525), 'climb',   'Every step of the way is hard going.', dict(tight=True)),
    '2.12.1': ('wreck',      9, (.12, .04, .89, .87), 'down_up',  'A lot has to be torn down, but right now a lot has to be fixed too.', dict(mask=[(0, .3, .22, 1)])),
    '2.13.0': ('telescope',  5, (.11, .405, .92, .495), 'extend',  'I see right now.'),
    '2.17.1': ('notebook',   3, (.14, .19, .80, .48), 'open',    'Later, I put it in this notebook.'),
    '2.18.0': ('procession', 0, (.18, .13, .80, .68), 'pass',    "We want them to go on with it, but the sake of this all they've got to go on with it.", dict(vig=.18)),
    '2.22.1': ('general',    1, (.03, .02, .33, .20), 'wave',    "That's the general idea.", dict(floor=.42, gamma=1.6)),
    '2.29.0': ('letter',     4, (.27, .39, .76, .63), 'arrive',  "I've got an answer today.", dict(mask=[(.44, 0, .68, .30)])),
    '2.30.0': ('crier',      7, (.34, .265, .82, .515), 'call',    "Here's what happened.", dict(vig=.30, mask=[(0, 0, 1, .12)])),
    '2.31.0': ('ear',       11, (.17, .05, .86, .66), 'listen',  'You heard what I said.', dict(vig=.15)),
}


def ink(im, gamma=1.15, floor=.10, vig=0.0, mask=()):
    """an engraving -> alpha of the series' ink: paper level and darkest ink measured on the crop itself"""
    g = np.asarray(im.convert('L'), np.float32)
    paper, dark = np.percentile(g, 88), np.percentile(g, 1.5)
    a = np.clip((paper - g) / max(paper - dark, 1.0), 0, 1) ** gamma
    a[a < floor] = 0
    h, w = a.shape
    for x0, y0, x1, y1 in mask: a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 0
    if vig:
        yy, xx = np.mgrid[0:h, 0:w]; r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2))
        a *= np.clip((1 - r) / vig, 0, 1) ** .8
    return a


def paper_of(a, tight=False):
    """the paper the engraving is printed on, cut along its outline (a cut-out keeps its paper): the inked area closed,
    its holes filled, grown by 3 px (tight: the lines alone, grown by 1 px), its edge softened by one pixel"""
    from scipy import ndimage as nd
    if tight: m = a > .15                                       # an open drawing (rays, rungs): paper only under the lines
    else: m = nd.binary_fill_holes(nd.binary_closing(a > .15, iterations=4))
    m = nd.binary_dilation(m, iterations=1 if tight else 3)
    return np.clip(nd.gaussian_filter(m.astype(np.float32), .8), 0, 1)


def cut():
    from PIL import Image
    os.makedirs(PD, exist_ok=True); prov = {}; tiles = []
    for sid, (key, i, box, act, said, *opt) in PLATES.items():
        opt = opt[0] if opt else {}
        c = json.load(open(os.path.join(SCR, key, 'cands.json')))[i]
        im = Image.open(c['file']).convert('RGB'); W, Hh = im.size
        bx = (int(box[0] * W), int(box[1] * Hh), int(box[2] * W), int(box[3] * Hh))
        a = ink(im.crop(bx), **{k: v for k, v in opt.items() if k != 'tight'})
        ys, xs = np.nonzero(a > .2)                                  # trim to the drawing
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        a = a[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4]
        rgba = np.zeros(a.shape + (4,), np.uint8); rgba[..., :3] = INK.astype(np.uint8); rgba[..., 3] = (a * 255).astype(np.uint8)
        Image.fromarray(rgba, 'RGBA').save(os.path.join(PD, f'{key}.png'), optimize=True)
        Image.fromarray((paper_of(a, opt.get('tight', False)) * 255).astype(np.uint8), 'L').save(os.path.join(PD, f'{key}-paper.png'), optimize=True)
        prov[sid] = dict(key=key, found_words=said, act=act, plate=f'world/plates/{key}.png', size=list(a.shape[::-1]),
                         source=dict(title=c['title'], date=c['date'], year=c['year'], loc_item=c['url'] or c['id'], image=c['image'],
                                     rights=c['rights'], query=c['q']),
                         crop_fraction=list(box), crop_px=list(bx), options=opt,
                         treatment='greyscale; paper = 88th percentile, ink = 1.5th percentile of the crop; '
                                   'alpha = ((paper - grey)/(paper - ink))^gamma (1.15), below floor (0.10) cleared; masks cleared; feathered if vig; '
                                   'colour = the Kingdom ink (22,17,15); trimmed. Its paper (<key>-paper.png): the inked area closed, '
                                   'holes filled, grown 3 px; laid under the ink in a paper tone a little lighter than the ground it lands on')
        t = Image.new('RGB', (300, 260), (241, 233, 214)); p = Image.fromarray(rgba, 'RGBA'); p.thumbnail((290, 220))
        t.paste(p, ((300 - p.width) // 2, 5 + (220 - p.height) // 2), p)
        from PIL import ImageDraw
        ImageDraw.Draw(t).text((6, 232), f"{sid} {key} {c['year']}: {said[:36]}", fill=(80, 70, 58)); tiles.append(t)
    json.dump(prov, open(os.path.join(H, 'world', 'plates.json'), 'w'), indent=1, ensure_ascii=False)
    cols = 5; rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (300 * cols, 260 * rows), (241, 233, 214))
    for k, t in enumerate(tiles): sh.paste(t, ((k % cols) * 300, (k // cols) * 260))
    sh.save(os.path.join(H, 'world', 'plates.jpg'), quality=82)
    print(len(prov), 'plates')


# ------------------------------------------------------------------ the inserts, in the picture
def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


class Inserts:
    """record_json: voices/found-story/part-N.json after found_story.py --sound has written each archive sentence's
    frames (f0, f1). PLACE: where each plate acts in the 960x540 frame (centre x, y, height px), chosen by probing."""
    PLACE = {}

    def __init__(self, record_json, place=None):
        from PIL import Image
        R = json.load(open(record_json))['record']
        self.ev = []
        prov = json.load(open(os.path.join(H, 'world', 'plates.json')))
        place = place or self.PLACE
        for r in R:
            if r.get('voice') != 'archive' or r['id'] not in prov or 'f0' not in r or r['id'] not in place: continue
            p = prov[r['id']]
            im = np.asarray(Image.open(os.path.join(H, p['plate'])), np.float32).copy()
            pa = np.asarray(Image.open(os.path.join(H, p['plate'].replace('.png', '-paper.png'))), np.float32)
            im = np.dstack([im, pa])                              # RGBA (ink) + paper
            self.ev.append(dict(id=r['id'], act=p['act'], f0=r['f0'], f1=r['f1'], plate=im, **place[r['id']]))

    @staticmethod
    def _scaled(plate, h, sx=1.0, sy=1.0, rot=0.0):
        from PIL import Image
        ph, pw = plate.shape[:2]; s = h / ph
        w2, h2 = max(1, int(pw * s * sx)), max(1, int(ph * s * sy))
        out = []
        for ch in (plate[..., 3], plate[..., 4]):                  # ink alpha, paper alpha
            im = Image.fromarray(ch.astype(np.uint8), 'L').resize((w2, h2), Image.LANCZOS)
            if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
            out.append(np.asarray(im, np.float32) / 255.0)
        return np.dstack(out)

    @staticmethod
    def _paste(rgb, sp, cx, cy, op):
        h, w = sp.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(rgb.shape[1], x0 + w), min(rgb.shape[0], y0 + h)
        if X1 <= X0 or Y1 <= Y0: return
        s = sp[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; a = s[..., 0:1] * op; pa = s[..., 1:2] * op
        reg = rgb[Y0:Y1, X0:X1].astype(np.float32)
        paper = np.minimum(PAPER, reg.reshape(-1, 3).mean(0) * 1.30 + 22)   # a little lighter than the ground under it
        reg = reg * (1 - pa) + paper * pa
        rgb[Y0:Y1, X0:X1] = (reg * (1 - a) + INK * a).astype(np.uint8)

    def draw(self, rgb, f):
        for e in self.ev:
            lead, tail = 4, 8                                        # in a little before the first sound; out after the last
            if not (e['f0'] - lead <= f < e['f1'] + tail): continue
            n = e['f1'] - e['f0']; u = (f - e['f0']) / max(n, 1)      # 0 .. 1 over the found sentence
            inn = ease((f - (e['f0'] - lead)) / 8.0); out = 1 - ease((f - (e['f1'] - 2)) / (tail + 2))
            op = min(inn, out)
            cx, cy, h = e['x'], e['y'], e['h']; sx = sy = 1.0; rot = 0.0; act = e['act']
            if act == 'rise':      cy += (1 - ease(u * 1.6)) * h * .9
            elif act == 'point':   cx += (1 - ease(u * 2.5)) * -h * 2.5 + np.sin(u * 18) * 3
            elif act == 'open':    sy = .08 + .92 * ease(u * 3)
            elif act == 'ascend':  cy -= u * h * .9; cx += np.sin(u * 5) * 6
            elif act == 'hang':    cy += (ease(u * 2) - 1) * h * 1.5 + np.sin(u * 9) * 2; rot = np.sin(u * 6) * 4
            elif act == 'climb':   cy += np.sin(u * 30) * 2.5; cx += u * 30
            elif act == 'down_up':                                    # torn down (first half) ... fixed too (second)
                k = ease(u * 2.2) - ease((u - .55) * 2.4); cy += k * h * .55; rot = k * 14; sy = 1 - .35 * k
            elif act == 'extend':  sx = .25 + .75 * ease(u * 2.5)
            elif act == 'pass':    cx += (u - .5) * 260
            elif act == 'wave':    rot = np.sin(u * 14) * 18
            elif act == 'arrive':  cx += (1 - ease(u * 2)) * 520; rot = (1 - ease(u * 2)) * -10
            elif act == 'call':    sx = sy = 1 + .04 * np.sin(u * 40)
            elif act == 'listen':  sx = sy = .96 + .06 * ease(u * 2)
            sp = self._scaled(e['plate'], h, sx, sy, rot)
            self._paste(rgb, sp, cx, cy, op)
        return rgb


if __name__ == '__main__':
    if sys.argv[1:2] == ['cut']: cut()
