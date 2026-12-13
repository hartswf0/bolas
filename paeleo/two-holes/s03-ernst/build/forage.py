#!/usr/bin/env python3
"""Archive iconographer. Fetches each Commons file named in FRAGMENTS.json once (scaled to <= MAXW px wide), keeps its
Commons metadata beside it, and never fetches again (sources/ is the cache). Polite: one request at a time, a pause,
Retry-After honoured, exponential back-off on 429. Run: python3 build/forage.py"""
import json, os, sys, time, urllib.request, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', 'sources')
CACHE = os.environ.get('FORAGE_CACHE')
UA = {'User-Agent': 'bolas-paeleo-research/1.0 (animation research; python urllib)'}
def get(url, binary=False):
    for k in range(7):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                b = r.read(); return b if binary else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code == 429: w = int(e.headers.get('Retry-After') or 0) or 5 * 2 ** k; print('429, wait', w); time.sleep(w); continue
            raise
    raise RuntimeError('gave up ' + url)
def fetch(key, title, maxw=2000):
    img = os.path.join(SRC, key + '.jpg'); meta = os.path.join(SRC, key + '.json')
    if os.path.exists(img) and os.path.exists(meta): return
    q = dict(action='query', titles=title, prop='imageinfo', iiprop='url|size|extmetadata', iiurlwidth=maxw, format='json')
    r = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(q)); time.sleep(3)
    p = next(iter(r['query']['pages'].values())); ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
    url = ii['url'].split('?')[0]          # the original (Commons thumbnails are served from a host this session cannot reach)
    name = url.rsplit('/', 1)[1]; cached = os.path.join(CACHE, urllib.parse.unquote(name)) if CACHE else None
    data = open(cached, 'rb').read() if cached and os.path.exists(cached) else get(url, binary=True); time.sleep(3)
    from PIL import Image; import io
    Image.MAX_IMAGE_PIXELS = None
    im = Image.open(io.BytesIO(data)).convert('L')
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(img, quality=90)            # kept: a greyscale copy, downscaled (the cut boxes are written in original pixels)
    keep = {k: m.get(k, {}).get('value') for k in ('ObjectName', 'ImageDescription', 'Artist', 'DateTimeOriginal', 'Credit', 'LicenseShortName', 'UsageTerms', 'Copyrighted', 'Restrictions')}
    json.dump(dict(key=key, title=p['title'], page=ii['descriptionurl'], original=ii['url'], original_size=[ii['width'], ii['height']], fetched=url, extmetadata=keep), open(meta, 'w'), indent=1)
    print('got', key, p['title'])
if __name__ == '__main__':
    os.makedirs(SRC, exist_ok=True)
    for key, (title, maxw) in json.load(open(os.path.join(HERE, 'FRAGMENTS.json'))).items(): fetch(key, title, maxw)
