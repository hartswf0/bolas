"""Series kit · the part card that moves (titles brief, part 2). A drop-in replacement for the pilot's card.py.

The marker stands in its place: a grey cast-iron plate with a rounded crest, on its post, at the roadside at night,
above the river of cars in engraving (Doré's night sky, plate 44; Doré's sea from *The Rime of the Ancient Mariner*,
1876, for the river; the red-clay bank cut from the foreground of Doré's plate 59, above the engravers' signatures).
A headlight sweeps across the plate and the raised capitals catch the light letter by letter: the numeral and the name
first, then (a second car, lower) the years. The Faith in Industry emblem in the crest turns once, like a wheel, on
the ring cue. The card ends with the plate held still and fully legible (checked at 480x270).

  card(numeral, name, date, sub, t, d) -> RGB uint8 960x540 at time t of a card lasting d seconds (6-8 s)
  end_card(lines, t, d)               -> the credits page (unchanged from the pilot)
  title_frame(t, d, credit=True)      -> the series title forming from the emblem (the titles' last beat; the sting)
  iron_words(text, t, d)              -> a phrase as raised letters on cast iron, lit by a passing headlight
  emblem(d, cx, cy, r, col, w), font(kind, size), W, H   (as in the pilot)

The words on a card are the part's number, name and years only (and the series name as `sub`), never Ashton's
marker texts. Fonts: Liberation Serif (SIL OFL), DejaVu Serif fallback.
Assets: card_assets/*.png beside this file (crops of the public-domain plates, made by titles/build/build.py from
titles/sources/plates/); set KINGDOM_CARD_ASSETS to point elsewhere. If they are missing the card draws a ruled sky
and water of its own instead (engraving language), so it never fails to render."""
import os, math, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

W, H = 960, 540
HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = ['/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']
SERIF = ['/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
SERIF_I = ['/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf', '/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf']
MONO = ['/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf']
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


@functools.lru_cache(None)
def font(kind, size):
    for p in {'serif_b': SERIF_B, 'serif': SERIF, 'serif_i': SERIF_I, 'mono': MONO}[kind]:
        try: return ImageFont.truetype(p, size)
        except OSError: continue
    return ImageFont.load_default()


def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


# ------------------------------------------------------------------ the emblem (the pilot's drawing, unchanged)
def emblem(d, cx, cy, r, col=40, w=3, parts=('ring', 'letters', 'saw', 'derrick', 'needle', 'base')):
    """the Faith in Industry emblem, drawn in line: ring, lettering, the three machines"""
    if 'ring' in parts:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
        d.ellipse([cx - r * .78, cy - r * .78, cx + r * .78, cy + r * .78], outline=col, width=max(1, w - 1))
    if 'letters' in parts:
        f = font('serif_b', max(8, int(r * .16)))
        text = 'FAITH IN INDUSTRY'
        span = math.radians(150); a0 = -math.pi / 2 - span / 2
        for k, ch in enumerate(text):
            a = a0 + span * (k + .5) / len(text); x, y = cx + r * .89 * math.cos(a), cy + r * .89 * math.sin(a)
            g = Image.new('L', (int(r * .3), int(r * .3)), 0); ImageDraw.Draw(g).text((r * .15, r * .15), ch, fill=255, font=f, anchor='mm')
            g = g.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
            d._image.paste(col, (int(x - g.width / 2), int(y - g.height / 2)), g)
    base = cy + r * .55
    if 'saw' in parts:          # the saw blade on a pole
        sx = cx - r * .42; sy = cy - r * .12; br = r * .17
        d.line([(sx, base), (sx, sy)], col, w)
        pts = []
        for k in range(32):
            a = 2 * math.pi * k / 32; rr = br if k % 2 == 0 else br * .8
            pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
        d.polygon(pts, outline=col, width=max(1, w - 1)); d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=col)
    if 'derrick' in parts:      # the lattice derrick with a tank and a pointed cap
        dx = cx; top = cy - r * .30; hw0, hw1 = r * .22, r * .07
        d.line([(dx - hw0, base), (dx - hw1, top)], col, w); d.line([(dx + hw0, base), (dx + hw1, top)], col, w)
        n = 6
        for k in range(n):
            y0 = base - (base - top) * k / n; y1 = base - (base - top) * (k + 1) / n
            h0 = hw0 - (hw0 - hw1) * k / n; h1 = hw0 - (hw0 - hw1) * (k + 1) / n
            d.line([(dx - h0, y0), (dx + h1, y1)], col, max(1, w - 1)); d.line([(dx + h0, y0), (dx - h1, y1)], col, max(1, w - 1))
            d.line([(dx - h1, y1), (dx + h1, y1)], col, max(1, w - 1))
        tw = r * .11; d.rectangle([dx - tw, top - r * .2, dx + tw, top], outline=col, width=w)
        d.polygon([(dx - tw - 3, top - r * .2), (dx, top - r * .36), (dx + tw + 3, top - r * .2)], outline=col, width=max(1, w - 1))
    if 'needle' in parts:       # the needle mast with a cross-arm
        nx = cx + r * .42; ntop = cy - r * .52
        d.line([(nx, base), (nx, ntop)], col, w)
        d.line([(nx - r * .16, ntop + r * .14), (nx + r * .08, ntop + r * .14)], col, w)
        d.line([(nx - r * .16, ntop + r * .14), (nx - r * .16, ntop + r * .26)], col, max(1, w - 1))
        d.ellipse([nx - 2, ntop + 2, nx + 2, ntop + 8], outline=col)
    if 'base' in parts:
        d.line([(cx - r * .6, base), (cx + r * .6, base)], col, w)


@functools.lru_cache(None)
def emblem_patch(r, parts=('ring', 'letters', 'saw', 'derrick', 'needle', 'base'), ss=3):
    """the emblem as a float mask (0..1) on a square patch of side 2r+8, drawn at ss x and reduced"""
    n = int(2 * r + 8); im = Image.new('L', (n * ss, n * ss), 0)
    emblem(ImageDraw.Draw(im), n * ss / 2, n * ss / 2, r * ss, col=255, w=3 * ss, parts=parts)
    return np.asarray(im.resize((n, n), Image.LANCZOS), np.float32) / 255


# ------------------------------------------------------------------ found ground: sky, river, red clay
def _asset_dirs():
    out = [os.environ.get('KINGDOM_CARD_ASSETS', ''), os.path.join(HERE, 'card_assets')]
    p = HERE                    # also look for the titles' own copy, wherever this file was dropped in the repo
    for _ in range(6):
        out.append(os.path.join(p, 'titles', 'build', 'series', 'card_assets')); p = os.path.dirname(p)
    return [d for d in out if d]


@functools.lru_cache(None)
def asset(key):
    for d in _asset_dirs():
        f = os.path.join(d, key + '.png')
        if os.path.exists(f): return np.asarray(Image.open(f).convert('L'), np.float32) / 255
    return None


def _ruled(h, w, spacing=3.0, width=1.0, seed=1):
    yy = np.arange(h, dtype=np.float32)[:, None] + 1.5 * np.sin(np.arange(w)[None, :] / 83.0 + seed)
    ph = (yy / spacing) % 1.0; d = np.minimum(ph, 1 - ph) * spacing
    return 1 - np.clip(width / 2 + .5 - d, 0, 1)


@functools.lru_cache(None)
def sky_v(rows=430):
    """Doré's night sky (plate 44) as paper brightness (1 = paper), stretched to `rows`"""
    a = asset('sky_night')
    if a is None: a = _ruled(200, W, 3.0, 1.4)
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((W, rows), Image.LANCZOS), np.float32) / 255


@functools.lru_cache(None)
def river_v(rows):
    """Doré's sea (the Mariner's 'So lonely', 1876), tiled mirror-wise into a long strip: the Mechanical River"""
    a = asset('river')
    if a is None: a = _ruled(100, 260, 2.6, 1.0, 3)
    t = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((int(a.shape[1] * rows / a.shape[0]), rows), Image.LANCZOS), np.float32) / 255
    pieces = [t, t[:, ::-1]] * 8; ov = 30; ramp = np.linspace(0, 1, ov)[None, :]; s = pieces[0]
    for q in pieces[1:]:
        s = np.concatenate([s[:, :-ov], s[:, -ov:] * (1 - ramp) + q[:, :ov] * ramp, q[:, ov:]], 1)
    return s


@functools.lru_cache(None)
def clay_v(rows):
    """the red-clay bank: the foreground of Doré's plate 59, cut above the signatures"""
    a = asset('clay')
    if a is None: a = _ruled(60, W, 2.4, 1.3, 5)
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((W, rows), Image.LANCZOS), np.float32) / 255


PAPER = np.array([241, 233, 214], np.float32); INK = np.array([22, 17, 15], np.float32)
NIGHT_PAPER = np.array([78, 86, 112], np.float32)
CLAY = np.array([150, 70, 42], np.float32)
LAMP = np.array([255, 226, 170], np.float32)


# ------------------------------------------------------------------ the river of cars (own drawing, engraved manner)
@functools.lru_cache(None)
def car_cut(w, seed, facing=1):
    """a commuter's car in profile: hatched body, dark glass, two wheels. Returns (ink 0..1, alpha), h x w"""
    s = 3; h = int(w * .46); Wd, Hd = w * s, h * s
    m = Image.new('L', (Wd, Hd), 0); d = ImageDraw.Draw(m)
    d.polygon([(2 * s, Hd * .52), (Wd * .20, Hd * .42), (Wd * .32, Hd * .12), (Wd * .70, Hd * .10), (Wd * .84, Hd * .40),
               (Wd - 2 * s, Hd * .48), (Wd - 1 * s, Hd * .78), (2 * s, Hd * .80)], 255)
    for wx in (Wd * .22, Wd * .78):
        r = Hd * .21; d.ellipse([wx - r, Hd * .77 - r, wx + r, Hd * .77 + r], 255)
    M = np.asarray(m, np.float32) / 255
    yy, xx = np.mgrid[0:Hd, 0:Wd].astype(np.float32)
    rng = np.random.default_rng(seed)
    ph = (yy + xx * .05) % (2.4 * s); dd = np.minimum(ph, 2.4 * s - ph)
    tone = .55 + .3 * yy / Hd + rng.uniform(-.1, .1)
    ink = np.clip(tone * 2.4 * s * .9 / 2 + .5 - dd, 0, 1) * M
    g = Image.new('L', (Wd, Hd), 0); dg = ImageDraw.Draw(g)
    dg.polygon([(Wd * .34, Hd * .16), (Wd * .50, Hd * .15), (Wd * .50, Hd * .40), (Wd * .26, Hd * .41)], 255)
    dg.polygon([(Wd * .53, Hd * .15), (Wd * .68, Hd * .14), (Wd * .79, Hd * .40), (Wd * .53, Hd * .40)], 255)
    G = np.asarray(g, np.float32) / 255
    ink = np.maximum(ink, G * .95)
    edge = M - ndimage.binary_erosion(M > .5, iterations=s).astype(np.float32); ink = np.maximum(ink, edge)
    for wx in (Wd * .22, Wd * .78):
        rr = np.hypot(xx - wx, yy - Hd * .77); ink[rr < Hd * .21] = 1; ink[rr < Hd * .09] = .3
    im = Image.fromarray((ink * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    am = Image.fromarray((M * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    a, b = np.asarray(im, np.float32) / 255, np.asarray(am, np.float32) / 255
    if facing < 0: a, b = a[:, ::-1], b[:, ::-1]
    return a.copy(), b.copy()


# lanes: (y of the road line, car width, speed px/s, direction, spacing px, phase px)
LANES = ((486, 46, 70.0, -1, 165, 40), (532, 74, 120.0, 1, 250, 0))


def cars_at(t, lanes=LANES):
    """positions of the cars on the river at time t: [(x_left, y_top, w, h, dir, seed, lane)]"""
    out = []
    for li, (y, w, v, dr, sp, ph) in enumerate(lanes):
        h = int(w * .46); span = W + 2 * sp
        for k in range(int(span // sp) + 1):
            x = (ph + k * sp + dr * v * t) % span - sp
            out.append((x, y - h, w, h, dr, 7 * li + k % 5, li))
    return out


# ------------------------------------------------------------------ the scene: roadside at night
RIVER_TOP = 452
BANK = 404


@functools.lru_cache(None)
def static_scene():
    """paper brightness of sky and bank, as RGB float (night printing): the parts that never move"""
    sky = np.empty((H, W), np.float32); sky[:RIVER_TOP] = sky_v(RIVER_TOP); sky[RIVER_TOP:] = sky[RIVER_TOP - 1]
    out = INK + (NIGHT_PAPER - INK) * (sky[..., None] ** 1.15)
    # the far hill beyond the road: a dark line of trees and poles (own drawing)
    ridge = 372 + 10 * np.sin(XX[0] / 70.0) + 6 * np.sin(XX[0] / 23.0 + 1)
    far = (YY >= ridge[None, :]) & (YY < RIVER_TOP)
    out[far] = out[far] * .55
    # the red-clay bank the marker stands on, rising toward the post, cut by the road (Prologue's cut foot)
    top = BANK + 26 * ((XX[0] - W / 2) / (W / 2)) ** 2
    bank = (YY >= top[None, :]) & (YY < RIVER_TOP)
    cv = clay_v(RIVER_TOP - BANK + 30)
    rows = np.clip((YY - BANK).astype(int), 0, cv.shape[0] - 1)
    v = cv[rows, XX.astype(int)]
    clay = INK + (CLAY * .55 - INK) * (v[..., None] ** .9)
    out[bank] = clay[bank]
    # the cut face of the bank at the road: a torn pale seam, as the films tear the river from the hill
    seam = (np.abs(YY - (RIVER_TOP - 2 + 1.2 * np.sin(XX / 11.0))) < 1.4)
    out[seam] = CLAY * .8
    return out.astype(np.float32)


def scene(t, glow=1.0):
    """the roadside at time t: sky, bank, river with its cars and their lamps (RGB float). Returns (rgb, light)
    where light is the headlights' glow field (0..1) for the caller's own use."""
    out = static_scene().copy()
    rh = H - RIVER_TOP; rv = river_v(rh)
    off = int(40 + t * 26) % (rv.shape[1] - W - 2)
    water = INK + (NIGHT_PAPER * .9 - INK) * (rv[:, off:off + W][..., None] ** 1.1)
    out[RIVER_TOP:] = water
    light = np.zeros((H, W), np.float32)
    for x, y, w, h, dr, seed, li in cars_at(t):
        x0, y0 = int(round(x)), int(round(y))
        ink, a = car_cut(w, seed, dr)
        xa, xb = max(0, x0), min(W, x0 + w); ya, yb = max(0, y0), min(H, y0 + h)
        if xb <= xa or yb <= ya: continue
        ci, ca = ink[ya - y0:yb - y0, xa - x0:xb - x0], a[ya - y0:yb - y0, xa - x0:xb - x0]
        body = NIGHT_PAPER * .55 + (INK - NIGHT_PAPER * .55) * ci[..., None]
        out[ya:yb, xa:xb] = out[ya:yb, xa:xb] * (1 - ca[..., None]) + body * ca[..., None]
        # the lamps: a headlight at the front, a tail lamp at the back, and the beam on the road ahead
        fx = x0 + (w - 2 if dr > 0 else 2); bx = x0 + (2 if dr > 0 else w - 2); ly = y0 + h * .52
        light = np.maximum(light, np.exp(-((XX - fx) ** 2 + (YY - ly) ** 2) / (2 * (2.2 + li) ** 2)))
        cone = np.exp(-((YY - (ly + 4)) / (5 + 3 * li)) ** 2) * np.clip(1 - dr * (fx - XX) / -(70 + 50 * li) * -1, 0, 1)
        ahead = (dr * (XX - fx) > 0) & (dr * (XX - fx) < 80 + 60 * li)
        light = np.maximum(light, .35 * cone * ahead * np.exp(-np.abs(XX - fx) / (40 + 30 * li)))
        tail = np.exp(-((XX - bx) ** 2 + (YY - ly) ** 2) / (2 * 1.6 ** 2))
        out += (np.array([200, 40, 30], np.float32) * tail[..., None] * .8)
    out += LAMP * (light[..., None] * glow)
    return out, light


# ------------------------------------------------------------------ relief: raised capitals in cast iron
def normals(hm, k=2.2):
    """surface normals of a height map (0..1, blurred), with relief strength k"""
    gy, gx = np.gradient(hm)
    nx, ny = -gx * k, -gy * k; nz = np.ones_like(hm)
    n = np.sqrt(nx * nx + ny * ny + 1)
    return nx / n, ny / n, nz / n


@functools.lru_cache(None)
def iron_texture(h, w, seed=1924):
    """cast-iron grain and pitting, 0-centred"""
    rng = np.random.default_rng(seed)
    a = ndimage.gaussian_filter(rng.standard_normal((h, w)).astype(np.float32), 1.2)
    b = ndimage.zoom(rng.standard_normal((h // 24 + 2, w // 24 + 2)).astype(np.float32), 24, order=3)[:h, :w]
    pits = (ndimage.gaussian_filter(rng.random((h, w)).astype(np.float32), .7) > .62).astype(np.float32)
    return (a * .5 + b * .35 - pits * .6).astype(np.float32)


def text_layer(lines, size=(W, H)):
    """lines: [(text, kind, px, cx, cy, row)] -> (L mask float, letters [(x0, y0, x1, y1, row)], label map)"""
    im = Image.new('L', size, 0); d = ImageDraw.Draw(im); lab = np.zeros((size[1], size[0]), np.int32); letters = []
    for text, kind, px, cx, cy, row in lines:
        f = font(kind, px); tw = d.textlength(text, font=f); x = cx - tw / 2
        for ch in text:
            cw = d.textlength(ch, font=f)
            if ch.strip():
                g = Image.new('L', size, 0); ImageDraw.Draw(g).text((x, cy), ch, font=f, fill=255, anchor='lm')
                ga = np.asarray(g); bb = g.getbbox()
                if bb:
                    letters.append((bb[0], bb[1], bb[2], bb[3], row)); lab[ga > 40] = len(letters)
                d.text((x, cy), ch, font=f, fill=255, anchor='lm')
            x += cw
    lab = ndimage.grey_dilation(lab, size=(5, 5))
    return np.asarray(im, np.float32) / 255, letters, lab


def fit(text, kind, px, maxw):
    d = ImageDraw.Draw(Image.new('L', (4, 4)))
    while px > 10 and d.textlength(text, font=font(kind, px)) > maxw: px -= 1
    return px


def smooth_catch(t, ti, rise=.28):
    return np.clip((t - ti) / rise, 0, 1) ** 1.5


# ------------------------------------------------------------------ the marker
class Marker:
    """a cast plate with a rounded crest on a post, at (cx, top), with raised lines of text and the emblem in the crest.
    lines: [(text, kind, px, dy, row)] with dy measured from the plate's top edge"""
    X0, X1, TOP, BOT = 196, 764, 104, 392
    CREST = (480, 104, 108, 78)          # crest ellipse: cx, cy, rx, ry
    POST = (468, 492)
    EMB = (480, 92, 58)                  # emblem cx, cy, r

    def __init__(self, lines):
        self.lines = lines
        m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m)
        cx, cy, rx, ry = self.CREST
        dm.rectangle([self.X0, self.TOP, self.X1, self.BOT], 255); dm.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], 255)
        self.plate = np.asarray(m.filter(ImageFilter.GaussianBlur(.6)), np.float32) / 255
        p = Image.new('L', (W, H), 0); ImageDraw.Draw(p).rectangle([self.POST[0], self.BOT - 4, self.POST[1], RIVER_TOP + 6], 255)
        self.post = np.asarray(p.filter(ImageFilter.GaussianBlur(.6)), np.float32) / 255 * (1 - self.plate)
        # the bevelled border: a raised rim inset from the edge
        er = ndimage.binary_erosion(self.plate > .5, iterations=7); er2 = ndimage.binary_erosion(self.plate > .5, iterations=12)
        rim = (er & ~er2).astype(np.float32)
        maxw = self.X1 - self.X0 - 60
        spec = [(s, k, fit(s, k, px, maxw), W / 2, self.TOP + dy, row) for s, k, px, dy, row in lines]
        self.text, self.letters, self.lab = text_layer(spec)
        self.rows = [r for *_, r in self.letters]
        hm = ndimage.gaussian_filter(np.maximum(self.text, rim * .8), 1.3) + ndimage.gaussian_filter(self.plate, 2.5) * .6
        self.nx, self.ny, self.nz = normals(hm, 9.0)
        tex = iron_texture(H, W)
        self.albedo = (.50 + .045 * tex) * self.plate
        self.lx = np.array([(a + c) / 2 for a, b, c, d_, r in self.letters], np.float32)
        self.ly = np.array([(b + d_) / 2 for a, b, c, d_, r in self.letters], np.float32)
        self.textsoft = ndimage.gaussian_filter(self.text, .5)

    def emblem_mask(self, angle=0.0, parts=('ring', 'letters', 'saw', 'derrick', 'needle', 'base'), clip_rise=None):
        cx, cy, r = self.EMB
        pm = emblem_patch(r, parts)
        im = Image.fromarray((pm * 255).astype(np.uint8))
        if angle: im = im.rotate(-angle, resample=Image.BICUBIC)
        a = np.asarray(im, np.float32) / 255
        out = np.zeros((H, W), np.float32); n = a.shape[0]; x0, y0 = int(cx - n / 2), int(cy - n / 2)
        out[y0:y0 + n, x0:x0 + n] = a
        return out

    def light(self, t, sweeps, catch, ambient=.30, hold=0.0, emblem_angle=0.0, emblem=None, heat=None, extra=None):
        """the plate lit at time t.
        sweeps: [(t0, t1, y, x_from, x_to, strength)] a headlight's patch moving across the plate
        catch:  per-letter catch times (array): the letter holds the light from then on
        hold:   0..1, a steady raking light from the river below (the end of the card)
        heat:   optional (mask, amount) of hot iron glowing orange (the casting)"""
        # the headlight patches and their source position (on the road below, in front of the plate)
        beam = np.zeros((H, W), np.float32); sx_list = []
        for t0, t1, y, xa, xb, s in sweeps:
            if t < t0 - .4 or t > t1 + .4: continue
            u = (t - t0) / max(1e-3, t1 - t0); bx = xa + (xb - xa) * u
            fade = min(1, max(0, (t - t0 + .4) / .4), max(0, (t1 + .4 - t) / .4))
            beam += s * fade * np.exp(-((XX - bx) / 150) ** 2 - ((YY - y) / 120) ** 2)
            sx_list.append((bx, s * fade))
        if sx_list:
            sx = sum(b * w for b, w in sx_list) / max(1e-3, sum(w for _, w in sx_list))
        else: sx = W / 2
        # light direction: from the road (below, toward the viewer), raking across the relief
        lvx, lvy, lvz = (sx - XX) / 600.0, (620 - YY) / 600.0, .55
        ln = np.sqrt(lvx ** 2 + lvy ** 2 + lvz ** 2); lvx, lvy, lvz = lvx / ln, lvy / ln, lvz / ln
        diff = np.clip(self.nx * lvx + self.ny * lvy + self.nz * lvz, 0, 1)
        # the steady light at the end: from the river below and a little left
        hvx, hvy, hvz = -.25, .75, .6; hn = math.sqrt(hvx ** 2 + hvy ** 2 + hvz ** 2)
        hdiff = np.clip((self.nx * hvx + self.ny * hvy + self.nz * hvz) / hn, 0, 1)
        lit = self.albedo * (ambient + 1.6 * beam * diff + .95 * hold * hdiff)
        # the raised capitals: painted, they catch the light and hold it
        c = np.concatenate([[0.0], catch]).astype(np.float32)
        cw = c[self.lab] * (self.lab > 0)
        letters = self.textsoft * (.06 + .80 * cw + .5 * beam * diff + .25 * hold)
        spec = (np.clip(diff, 0, 1) ** 18) * beam * (self.textsoft + .3 * self.plate) * 1.4
        v = lit + letters * .9 + spec
        rgb = np.stack([v * 235, v * 232, v * 226], -1)
        warm = np.clip(beam * self.plate, 0, 1)[..., None]           # the headlight is warmer than the night
        rgb = rgb * (1 - .25 * warm) + rgb * np.array([1.12, 1.0, .78], np.float32) * .25 * warm
        if emblem is not None:
            em = emblem
            ev = (.12 + .9 * np.clip(hold + catch.max() if len(catch) else hold, 0, 1)) * em
            rgb = rgb * (1 - em[..., None] * .8) + np.stack([ev * 236, ev * 232, ev * 222], -1)
        if heat is not None:
            hm, amt = heat
            hot = np.clip(hm * amt, 0, 1)[..., None]
            glow = np.array([255, 120, 40], np.float32) * (.6 + .4 * hot)
            rgb = rgb * (1 - hot) + glow * hot
        return rgb, self.plate, beam

    def post_rgb(self, t, beam):
        v = .22 + .1 * np.clip(beam, 0, 1)
        return np.stack([v * 200, v * 200, v * 205], -1)

    def compose(self, base, t, **kw):
        rgb, a, beam = self.light(t, **kw)
        # the plate's shadow on nothing (it stands in the air): a dark halo to set it off the sky
        out = base * (1 - .5 * ndimage.gaussian_filter(self.plate, 6)[..., None] * (1 - self.plate[..., None]))
        out = out * (1 - self.post[..., None]) + self.post_rgb(t, beam) * self.post[..., None]
        out = out * (1 - a[..., None]) + rgb * a[..., None]
        return out


# ------------------------------------------------------------------ the part card
@functools.lru_cache(8)
def _marker(numeral, name, date, sub):
    return Marker([(numeral, 'serif_b', 56, 84, 0), (name, 'serif_b', 46, 146, 1), (date, 'serif_b', 34, 200, 2),
                   (sub, 'serif', 17, 262, 3)])


def card_timing(d):
    """the card's beats, scaled to its length d (6-8 s): (ring, sweep1, sweep2, hold)"""
    k = min(1.0, d / 7.0)
    return dict(ring=.6, turn=(.6, .6 + 2.4 * k), s1=(.8, .8 + 2.3 * k), s2=(.9 + 2.3 * k, .9 + 3.7 * k), hold=(.9 + 3.6 * k, .9 + 4.3 * k))


def card(numeral, name, date, sub, t, d, paper=None):
    M = _marker(numeral, name, date, sub)
    T = card_timing(d)
    # the light: one car's lamp sweeps the numeral and name, a second car's (lower) the years and the series line
    s1, s2 = T['s1'], T['s2']
    sweeps = [(s1[0], s1[1], M.TOP + 120, M.X0 - 80, M.X1 + 80, 1.0), (s2[0], s2[1], M.TOP + 230, M.X0 - 80, M.X1 + 80, .9)]
    catch = []
    for (x0, y0, x1, y1, row), lx in zip(M.letters, M.lx):
        a, b = (s1 if row <= 1 else s2)
        u = (lx - (M.X0 - 80)) / ((M.X1 + 80) - (M.X0 - 80))
        catch.append(smooth_catch(t, a + (b - a) * u))
    catch = np.array(catch, np.float32)
    hold = ease((t - T['hold'][0]) / max(.1, T['hold'][1] - T['hold'][0]))
    ang = 360.0 * ease((t - T['turn'][0]) / (T['turn'][1] - T['turn'][0]))
    em = M.emblem_mask(ang)
    base, light = scene(t)
    out = M.compose(base, t, sweeps=sweeps, catch=catch, hold=hold, emblem=em)
    a = min(1.0, t / .5)                       # out of the dark
    return np.clip(out * a, 0, 255).astype(np.uint8)


def end_card(lines, t, d, paper=(241, 233, 214)):
    im = Image.new('RGB', (W, H), paper); dr = ImageDraw.Draw(im)
    y = 46
    for k, (kind, s) in enumerate(lines):
        f = {'title': font('serif_b', 26), 'head': font('serif_b', 15), 'body': font('serif', 14), 'small': font('mono', 11)}[kind]
        dr.text((W / 2, y), s, font=f, fill=(30, 24, 20), anchor='mt')
        y += {'title': 38, 'head': 24, 'body': 19, 'small': 16}[kind]
    a = min(1, t / .8, max(0, (d - t) / 1.2))
    arr = np.asarray(im, np.float32); base = np.full_like(arr, paper)
    return np.clip(base * (1 - a) + arr * a, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ the series title, forming from the emblem
TITLE_LINES = [('THE MECHANICAL', 'serif_b', 50, 92, 0), ('RIVERFRONT KINGDOM', 'serif_b', 50, 152, 0),
               ('a Cyberiad of Druid Hill', 'serif_i', 32, 218, 1)]
CREDIT = 'after the sculpture environment of Clark Ashton'


@functools.lru_cache(2)
def _title_marker():
    return Marker(TITLE_LINES)


def title_timing(pace=1.0):
    """the title's beats (seconds from its start); pace < 1 runs them faster (the sting)"""
    k = pace
    return dict(ring=(0.0, 1.4 * k), rise=(1.1 * k, 2.5 * k), cast=(2.6 * k, 3.5 * k), scene=(3.2 * k, 4.8 * k),
                s1=(3.6 * k, 5.0 * k), s2=(4.7 * k, 5.6 * k), hold=(5.4 * k, 6.4 * k))


def _angle_from_top(cx, cy):
    return (np.degrees(np.arctan2(XX - cx, -(YY - cy))) + 360) % 360       # 0 at the top, clockwise


@functools.lru_cache(2)
def _cast_geometry():
    M = _title_marker(); cx, cy, r = M.EMB
    ang = _angle_from_top(cx, cy)
    dist = np.hypot(XX - cx, YY - cy)
    return ang, dist


def title_frame(t, d, pace=1.0, credit_at=None, fade_out=None):
    """the title: the FAITH IN INDUSTRY ring draws itself (hot iron, clockwise from the top), the three machines rise
    in it, the marker plate is cast around it (a blow; the iron cools from orange to grey), the roadside comes up out
    of the dark, and a headlight reads THE MECHANICAL RIVERFRONT KINGDOM, then 'a Cyberiad of Druid Hill'.
    credit_at: when the small credit line comes in (None: never). fade_out: (t0, t1) to black, or None."""
    M = _title_marker(); T = title_timing(pace); cx, cy, r = M.EMB
    ang, dist = _cast_geometry()
    # the ring and its lettering, drawn by an arc of heat
    th = 360.0 * ease((t - T['ring'][0]) / (T['ring'][1] - T['ring'][0])) if t > T['ring'][0] else 0.0
    ring = M.emblem_mask(0, ('ring', 'letters')) * (ang <= th)
    # the machines rise inside the inner ring
    u = ease((t - T['rise'][0]) / (T['rise'][1] - T['rise'][0]))
    mach = M.emblem_mask(0, ('saw', 'derrick', 'needle', 'base'))
    sh = int(round((1 - u) * r * 1.1))
    if sh: mach = np.roll(mach, sh, 0)
    mach = mach * (dist < r * .78) * (u > 0)
    em = np.maximum(ring, mach)
    # the plate is cast around it, outward from the emblem
    rad = 30 + 640 * ease((t - T['cast'][0]) / (T['cast'][1] - T['cast'][0])) if t >= T['cast'][0] else 0.0
    shown = np.clip((rad - dist) / 25.0, 0, 1)
    t_rev = T['cast'][0] + (T['cast'][1] - T['cast'][0]) * np.clip((dist - 30) / 640, 0, 1)
    heat = np.clip(np.exp(-np.maximum(0, t - t_rev) / (.55 * pace + .15)), 0, 1) * shown
    # the light on the letters
    s1, s2 = T['s1'], T['s2']
    sweeps = [(s1[0], s1[1], M.TOP + 120, M.X0 - 80, M.X1 + 80, 1.0), (s2[0], s2[1], M.TOP + 215, M.X0 - 80, M.X1 + 80, .8)]
    catch = []
    for (x0, y0, x1, y1, row), lx in zip(M.letters, M.lx):
        a, b = (s1 if row == 0 else s2); uu = (lx - (M.X0 - 80)) / ((M.X1 + 80) - (M.X0 - 80))
        catch.append(smooth_catch(t, a + (b - a) * uu))
    catch = np.array(catch, np.float32)
    hold = ease((t - T['hold'][0]) / (T['hold'][1] - T['hold'][0]))
    # the roadside, coming up out of the dark
    sc = ease((t - T['scene'][0]) / (T['scene'][1] - T['scene'][0]))
    base, _ = scene(t)
    base = base * sc
    if rad > 0:
        rgb, a, beam = M.light(t, sweeps=sweeps, catch=catch, hold=hold, emblem=None)
        a = a * shown
        hot = np.clip(heat, 0, 1)[..., None]
        rgb = rgb * (1 - hot) + np.array([255, 110, 30], np.float32) * (.35 + .65 * hot) * hot
        post = M.post * np.clip((rad - 330) / 60, 0, 1)
        out = base * (1 - .5 * ndimage.gaussian_filter(M.plate * shown, 6)[..., None] * (1 - a[..., None]))
        out = out * (1 - post[..., None]) + M.post_rgb(t, beam) * post[..., None]
        out = out * (1 - a[..., None]) + rgb * a[..., None]
    else:
        out = base
    # the emblem: hot while it is drawn and rises, cooling to the plate's raised white iron once the plate is cast
    cool = ease((t - T['cast'][1]) / (1.2 * pace + .2))
    hotc = np.array([255, 150, 60], np.float32) * (1 - cool) + np.array([236, 232, 222], np.float32) * cool
    glow = ndimage.gaussian_filter(em, 3) * (1 - cool) * .8
    out = out * (1 - em[..., None] * .9) + hotc * em[..., None] * .95 + np.array([255, 110, 30], np.float32) * glow[..., None]
    if credit_at is not None and t > credit_at:
        ca = ease((t - credit_at) / 1.2)
        im = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(im)
        dd.text((W / 2, 513), CREDIT, font=font('serif_i', 19), fill=255, anchor='mm')
        cm = np.asarray(im, np.float32) / 255 * ca
        band = np.clip(1 - np.abs(YY - 513) / 26, 0, 1) * ca * .6
        out = out * (1 - band[..., None]) + np.array([236, 228, 206], np.float32) * cm[..., None]
    if fade_out is not None and t > fade_out[0]:
        out = out * (1 - ease((t - fade_out[0]) / (fade_out[1] - fade_out[0])))
    return np.clip(out, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ a phrase on cast iron
@functools.lru_cache(16)
def _iron(text):
    """the plate for one phrase: raised capitals cast in a bolted iron plate filling the frame"""
    words = text.upper().split(); lines = [text.upper()]
    d = ImageDraw.Draw(Image.new('L', (4, 4)))
    if d.textlength(text.upper(), font=font('serif_b', 64)) > 700:      # two lines, balanced
        best = None
        for k in range(1, len(words)):
            a, b = ' '.join(words[:k]), ' '.join(words[k:])
            w_ = max(d.textlength(a, font=font('serif_b', 64)), d.textlength(b, font=font('serif_b', 64)))
            w_ = w_ * (.8 if a.endswith(',') else 1.0)                # a break after a comma reads as the phrase does
            if best is None or w_ < best[0]: best = (w_, [a, b])
        lines = best[1]
    px = min(fit(l, 'serif_b', 72, 740) for l in lines)
    gap = px * 1.25; y0 = H / 2 - gap * (len(lines) - 1) / 2
    spec = [(l, 'serif_b', px, W / 2, y0 + i * gap, i) for i, l in enumerate(lines)]
    txt, letters, lab = text_layer(spec)
    # the plate: inset border, bolts at the corners and along the edges, a cast rim
    m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m)
    dm.rectangle([34, 30, W - 35, H - 31], 255)
    rim = np.asarray(m, np.float32) / 255
    rim = rim - ndimage.binary_erosion(rim > .5, iterations=9).astype(np.float32)
    bolts = np.zeros((H, W), np.float32)
    for bx in np.linspace(62, W - 63, 9):
        for by in (58, H - 59):
            bolts = np.maximum(bolts, np.clip(1 - np.hypot(XX - bx, YY - by) / 9, 0, 1) ** .6)
    for by in np.linspace(58, H - 59, 5)[1:-1]:
        for bx in (62, W - 63):
            bolts = np.maximum(bolts, np.clip(1 - np.hypot(XX - bx, YY - by) / 9, 0, 1) ** .6)
    hm = ndimage.gaussian_filter(txt, 1.6) + ndimage.gaussian_filter(rim, 1.5) * .7 + bolts * .8
    nx, ny, nz = normals(hm, 10.0)
    tex = iron_texture(H, W, 1996)
    rng = np.random.default_rng(13)
    rust = ndimage.gaussian_filter(rng.random((H, W)).astype(np.float32), 18)
    rust = np.clip((rust - rust.mean()) / (rust.std() + 1e-6) * .5 - .2, 0, 1)
    edge = np.clip(1 - np.minimum(np.minimum(XX, W - XX), np.minimum(YY, H - YY)) / 90, 0, 1)
    rust = np.clip(rust + edge * .6, 0, 1)
    soft = ndimage.gaussian_filter(txt, .5)
    alb = .34 + .05 * tex + .34 * soft
    return dict(nx=nx, ny=ny, nz=nz, alb=alb, rust=rust * (1 - .8 * soft), soft=soft, bolts=bolts, rim=rim)


def iron_words(text, t, d, blow=0.0):
    """a phrase as raised capitals on cast iron, lit by a headlight passing left to right over the d seconds;
    struck at t=blow (a jolt and a flash of dust)"""
    P = _iron(text)
    u = t / max(d, 1e-3)
    sx = -260 + (W + 520) * u                       # the car passes on the road below, its lamp raking the plate
    lvx, lvy, lvz = (sx - XX) / 520.0, (700 - YY) / 520.0, .5
    ln = np.sqrt(lvx ** 2 + lvy ** 2 + lvz ** 2)
    diff = np.clip((P['nx'] * lvx + P['ny'] * lvy + P['nz'] * lvz) / ln, 0, 1)
    beam = np.exp(-((XX - sx) / 330) ** 2 - ((YY - 330) / 330) ** 2)
    amb = np.clip((P['nx'] * -.2 + P['ny'] * .5 + P['nz'] * .8) / 0.98, 0, 1)
    v = P['alb'] * (.42 * amb + 1.25 * beam * diff) + (diff ** 16) * beam * (P['soft'] + P['bolts'] + P['rim'] * .5) * .9
    grey = np.stack([v * 232, v * 228, v * 222], -1)
    rustc = np.stack([v * 205, v * 112, v * 70], -1)
    rgb = grey * (1 - P['rust'][..., None] * .7) + rustc * P['rust'][..., None] * .7
    warm = beam[..., None]
    rgb = rgb * (1 + warm * np.array([.10, .02, -.12], np.float32))
    k = max(0.0, t - blow)
    if k < .25:                                     # the blow: the plate jolts, dust flies off it
        j = int(round(5 * math.exp(-k / .06) * math.cos(k * 70)))
        rgb = np.roll(rgb, j, 0)
        rgb = rgb * (1 + .35 * math.exp(-k / .05))
    return np.clip(rgb, 0, 255).astype(np.uint8)
