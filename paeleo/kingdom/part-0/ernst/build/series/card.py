"""Series kit · the year card. Each part of the Kingdom opens on a card in the form of a roadside historical marker:
a grey cast plate with a rounded crest, raised capitals, and the Faith in Industry emblem at the top (a saw blade on a
pole, a lattice derrick with a tank, a needle mast with a cross-arm, in a ring reading FAITH IN INDUSTRY). The card is
this series' own; its words are the part's number, name and years, never Ashton's marker texts.

  card(numeral, name, date, sub, t, d) -> RGB uint8 960x540 at time t of a card lasting d seconds
Fonts: Liberation Serif Bold / DejaVu Serif (system fonts, SIL OFL / Bitstream-Vera licence)."""
import math, functools, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 960, 540
SERIF_B = ['/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']
SERIF = ['/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
MONO = ['/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf']


@functools.lru_cache(None)
def font(kind, size):
    for p in {'serif_b': SERIF_B, 'serif': SERIF, 'mono': MONO}[kind]:
        try: return ImageFont.truetype(p, size)
        except OSError: continue
    return ImageFont.load_default()


def emblem(d, cx, cy, r, col=40, w=3):
    """the Faith in Industry emblem, drawn in line: ring, lettering, the three machines"""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)
    d.ellipse([cx - r * .78, cy - r * .78, cx + r * .78, cy + r * .78], outline=col, width=max(1, w - 1))
    f = font('serif_b', max(8, int(r * .16)))
    text = 'FAITH IN INDUSTRY'
    span = math.radians(150); a0 = -math.pi / 2 - span / 2
    for k, ch in enumerate(text):
        a = a0 + span * (k + .5) / len(text); x, y = cx + r * .89 * math.cos(a), cy + r * .89 * math.sin(a)
        g = Image.new('L', (int(r * .3), int(r * .3)), 0); ImageDraw.Draw(g).text((r * .15, r * .15), ch, fill=255, font=f, anchor='mm')
        g = g.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        d._image.paste(col, (int(x - g.width / 2), int(y - g.height / 2)), g)
    base = cy + r * .55
    # the saw blade on a pole
    sx = cx - r * .42; sy = cy - r * .12; br = r * .17
    d.line([(sx, base), (sx, sy)], col, w)
    pts = []
    for k in range(32):
        a = 2 * math.pi * k / 32; rr = br if k % 2 == 0 else br * .8
        pts.append((sx + rr * math.cos(a), sy + rr * math.sin(a)))
    d.polygon(pts, outline=col, width=max(1, w - 1)); d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=col)
    # the lattice derrick with a tank and a pointed cap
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
    # the needle mast with a cross-arm
    nx = cx + r * .42; ntop = cy - r * .52
    d.line([(nx, base), (nx, ntop)], col, w)
    d.line([(nx - r * .16, ntop + r * .14), (nx + r * .08, ntop + r * .14)], col, w)
    d.line([(nx - r * .16, ntop + r * .14), (nx - r * .16, ntop + r * .26)], col, max(1, w - 1))
    d.ellipse([nx - 2, ntop + 2, nx + 2, ntop + 8], outline=col)
    d.line([(cx - r * .6, base), (cx + r * .6, base)], col, w)


def card(numeral, name, date, sub, t, d, paper=(241, 233, 214)):
    rng = np.random.default_rng(1996 + len(name))
    im = Image.new('RGB', (W, H), paper); dr = ImageDraw.Draw(im)
    # the marker: a cast plate with a rounded crest, on a post
    mx0, mx1, my0, my1 = 210, 750, 120, 470
    plate = Image.new('L', (W, H), 0); dp = ImageDraw.Draw(plate)
    dp.rectangle([mx0, my0, mx1, my1], 255); dp.ellipse([W / 2 - 110, my0 - 80, W / 2 + 110, my0 + 80], 255)
    dp.rectangle([W / 2 - 14, my1, W / 2 + 14, H], 255)
    M = np.asarray(plate, np.float32) / 255
    noise = np.asarray(Image.fromarray((rng.standard_normal((H // 3, W // 3)) * 40 + 128).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)
    grey = 120 + .18 * (noise - 128) - 18 * np.linspace(0, 1, H)[:, None]
    border = M - np.asarray(Image.fromarray((M * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)), np.float32) / 255
    metal = np.stack([grey * .98, grey * 1.0, grey * 1.04], -1) * (1 - .55 * border[..., None])
    base = np.asarray(im, np.float32)
    # shadow of the plate on the paper
    sh = np.asarray(Image.fromarray((M * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8)), np.float32)[..., None] / 255
    sh = np.roll(np.roll(sh, 7, 0), 7, 1); sh[:7] = 0; sh[:, :7] = 0
    base = base * (1 - .35 * sh)
    out = base * (1 - M[..., None]) + metal * M[..., None]
    # raised capitals: light face, dark lower-right edge (cast relief)
    txt = Image.new('L', (W, H), 0); dt = ImageDraw.Draw(txt)
    emb = Image.new('L', (W, H), 0); de = ImageDraw.Draw(emb)
    emblem(de, W / 2, my0 + 2, 66, col=255, w=3)
    nsz = 54
    while nsz > 30 and font('serif_b', nsz).getlength(numeral) > (mx1 - mx0) - 120: nsz -= 2
    dt.text((W / 2, my0 + 118), numeral, font=font('serif_b', nsz), fill=255, anchor='mm')
    size = 46 if len(name) < 20 else 38
    while size > 24 and font('serif_b', size).getlength(name) > (mx1 - mx0) - 50: size -= 2      # Prologue: the name fits the plate
    dt.text((W / 2, my0 + 186), name, font=font('serif_b', size), fill=255, anchor='mm')
    dt.text((W / 2, my0 + 244), date, font=font('serif_b', 32), fill=255, anchor='mm')
    dt.line([(W / 2 - 90, my0 + 276), (W / 2 + 90, my0 + 276)], fill=255, width=3)
    dt.text((W / 2, my0 + 308), sub, font=font('serif', 19), fill=255, anchor='mm')
    T = (np.asarray(txt, np.float32) + np.asarray(emb, np.float32)) / 255
    shadow = np.roll(np.roll(T, 2, 0), 2, 1) * (1 - T)
    light = np.clip(T - np.roll(np.roll(T, -1, 0), -1, 1), 0, 1)
    out = out * (1 - .45 * shadow[..., None]) + (np.array([226, 226, 222]) - out) * (T[..., None] * .78)
    out = out + 25 * light[..., None]
    # a light passing across the plate
    u = (t / max(d, 1e-3)) * 1.6 - .3
    sweep = np.exp(-((np.arange(W)[None, :] / W - u - (np.arange(H)[:, None] / H) * .3) / .08) ** 2) * M
    out = out + 22 * sweep[..., None]
    # fade in from paper and out to paper
    a = min(1, t / .6, max(0, (d - t) / .6))
    out = base * (1 - a) + out * a
    return np.clip(out, 0, 255).astype(np.uint8)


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
