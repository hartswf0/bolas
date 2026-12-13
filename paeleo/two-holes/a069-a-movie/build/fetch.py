#!/usr/bin/env python3
"""SCION 069 · the archive dramaturg's fetcher. Downloads each whole public-domain film ONCE from Wikimedia Commons into a cache
outside the project (FETCH_CACHE, default the session scratchpad), records the Commons metadata (licence / PD statement, author, date,
description) in build/commons_meta.json. archive.org item downloads are blocked in this session (data-node redirect), so the archive.org
identifiers are recorded as the cross-reference and Commons is the file actually fetched.

Polite: one request at a time, >= 3 s apart, descriptive User-Agent, honours Retry-After and backs off on 429.
Run once; render.py never touches the network (it reads the trimmed clips in sources/, made by trim.py)."""
import json, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('FETCH_CACHE', '/tmp/claude-0/s/829919379808/scratchpad/dl')
UA = 'bolas-paeleo-research/1.0 (animation research; static site)'
API = 'https://commons.wikimedia.org/w/api.php'
META = os.path.join(HERE, 'commons_meta.json')

FILES = {   # key: Commons file title
    'steam_hammer': 'File:Steam Hammer - Westinghouse Works.webm',
    'time_checks': 'File:Girls taking time checks, Westinghouse works -.webm',
    'big_ring': 'File:Welding the Big Ring - Westinghouse Works.webm',
    'coil_winding': 'File:Coil winding machines, Westinghouse works.webm',
    'guide_box': 'File:Casting a Guide Box - Westinghouse Works.webm',
    'generator': 'File:Assembling a Generator, Westinghouse Works.webm',
    'aisle': 'File:Panorama of Machine Co. Aisle Westinghouse Co. Works.webm',
}
EXTRA = json.load(open(os.path.join(HERE, 'extra_files.json'))) if os.path.exists(os.path.join(HERE, 'extra_files.json')) else {}
FILES.update(EXTRA)

_last = [0.0]
def get(url, binary=False, tries=12):
    for k in range(tries):
        wait = 3.2 - (time.time() - _last[0])
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read() if binary else json.loads(r.read())
        except urllib.error.HTTPError as e:
            ra = e.headers.get('Retry-After')
            d = float(ra) if ra and ra.isdigit() else 5 * 2 ** k
            print(f'  HTTP {e.code}; waiting {d:.0f}s', file=sys.stderr); time.sleep(d)
        except Exception as e:
            print(f'  {e}; retry', file=sys.stderr); time.sleep(5 * 2 ** k)
    raise RuntimeError('failed: ' + url)

def main(keys=None):
    os.makedirs(CACHE, exist_ok=True)
    meta = json.load(open(META)) if os.path.exists(META) else {}
    for key, title in FILES.items():
        if keys and key not in keys: continue
        if key not in meta:
            q = API + '?' + urllib.parse.urlencode(dict(action='query', format='json', prop='imageinfo', iiprop='url|size|extmetadata|mime', titles=title))
            d = get(q); p = next(iter(d['query']['pages'].values()))
            if 'imageinfo' not in p: print('missing', title); continue
            ii = p['imageinfo'][0]; em = ii.get('extmetadata', {})
            meta[key] = dict(title=p['title'], url=ii['url'].split('?')[0], page=ii['descriptionurl'], size=ii['size'],
                             **{k: em.get(k, {}).get('value') for k in ('LicenseShortName', 'UsageTerms', 'DateTimeOriginal', 'Artist', 'Credit', 'ImageDescription', 'Copyrighted', 'ObjectName')})
            json.dump(meta, open(META, 'w'), indent=1)
        dst = os.path.join(CACHE, key + os.path.splitext(meta[key]['url'])[1])
        if os.path.exists(dst) and os.path.getsize(dst) == meta[key]['size']: continue
        print('downloading', key, meta[key]['size'] // 1e6, 'MB')
        b = get(meta[key]['url'], binary=True); open(dst, 'wb').write(b)
    return meta

if __name__ == '__main__':
    main(sys.argv[1:] or None)
