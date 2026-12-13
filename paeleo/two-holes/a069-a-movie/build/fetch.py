#!/usr/bin/env python3
"""SCION 069 · the archive dramaturg's fetcher. Downloads each whole public-domain film ONCE from archive.org into a cache outside
the project (FETCH_CACHE, default the session scratchpad) and records each item's archive.org metadata in build/archive_meta.json.

archive.org's /download/ path redirects to data-node hosts that this session's network refuses, so files are fetched from the
same item through archive.org's own /cors/<identifier>/<file> path, which serves the identical bytes (size checked against the
item's file list). Wikimedia Commons (upload.wikimedia.org) refused automated download in this session (HTTP 429, robot policy);
the Commons metadata fetched before that (build/commons_meta.json) is kept only as a cross-reference.

Run once; trim.py cuts the source seconds actually used into sources/, and render.py reads only those."""
import json, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('FETCH_CACHE', '/tmp/claude-0/s/829919379808/scratchpad/dl')
META = os.path.join(HERE, 'archive_meta.json')

ITEMS = {   # key: (archive.org identifier, file, Library of Congress mirror on archive.org with the LoC rights advisory, or None)
    'steam_hammer': ('SteamHammerWestinghouseWorks1904', 'Steam Hammer, Westinghouse Works 1904.mp4', 'loc-film-96521990-steam-hammer-westinghouse-works'),
    'time_checks': ('girls-taking-time-checks-1904', 'girls-taking-time-checks-1904.mp4', 'loc-film-96522103-girls-taking-time-checks-westinghouse-works'),
    'coil_winding': ('CoilWindingMachines1904', 'Coil Winding Machines 1904.mp4', 'loc-film-96522217-coil-winding-machines-westinghouse-works'),
    'aisle': ('PanoramaOfMachineCoAisle1904', 'Panorama-of-Machine-Co-Aisle-1904.mp4', 'loc-film-96522104-panorama-of-machine-co-aisle-westinghouse-co-works'),
    'generator': ('AssemblingAGenerator1904', 'Assembling a Generator 1904.mp4', 'loc-film-96521997-assembling-a-generator-westinghouse-works'),
    'big_ring': ('WeldingTheBigRing1904', 'Welding-the-Big-Ring-1904.mp4', None),
    'guide_box': ('CastingAGuideBox1904', 'Casting-a-Guide-Box-1904.mp4', 'loc-film-96521941-casting-a-guide-box-westinghouse-works'),
    'market_street': ('sanfran_hd_h264', 'sanfran_1080p_stabilized.mp4', 'loc-film-00694416-market-street-before-parade'),
    'manhatta': ('Manhatta', 'manhatta.ogv', None),
}
KEEP = ('title', 'creator', 'date', 'licenseurl', 'rights', 'description', 'source', 'publisher', 'subject', 'identifier')

def get(url, binary=False):
    for k in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'pd-film-research/1.0'})
            with urllib.request.urlopen(req, timeout=600) as r:
                b = r.read(); return b if binary else json.loads(b)
        except Exception as e:
            print('  ', e, '; retry', file=sys.stderr); time.sleep(4 * 2 ** k)
    raise RuntimeError(url)

def main(keys=None):
    os.makedirs(CACHE, exist_ok=True)
    meta = json.load(open(META)) if os.path.exists(META) else {}
    for key, (ident, fname, loc) in ITEMS.items():
        if keys and key not in keys: continue
        if key not in meta:
            d = get(f'https://archive.org/metadata/{ident}'); m = d.get('metadata', {})
            f = next(x for x in d['files'] if x['name'] == fname)
            rec = dict(identifier=ident, file=fname, size=int(f['size']), length=f.get('length'), width=f.get('width'), height=f.get('height'),
                       url=f'https://archive.org/download/{ident}/' + urllib.parse.quote(fname), item=f'https://archive.org/details/{ident}',
                       metadata={k: m.get(k) for k in KEEP if m.get(k)})
            if loc:
                lm = get(f'https://archive.org/metadata/{loc}').get('metadata', {})
                rec['loc_mirror'] = dict(identifier=loc, item=f'https://archive.org/details/{loc}', **{k: lm.get(k) for k in ('title', 'date', 'licenseurl', 'rights', 'source', 'description') if lm.get(k)})
            meta[key] = rec; json.dump(meta, open(META, 'w'), indent=1); time.sleep(1)
        dst = os.path.join(CACHE, key + os.path.splitext(fname)[1])
        if os.path.exists(dst) and os.path.getsize(dst) == meta[key]['size']: continue
        print('downloading', key, meta[key]['size'] // 1000000, 'MB', flush=True)
        b = get(f'https://archive.org/cors/{ident}/' + urllib.parse.quote(fname), binary=True)
        assert len(b) == meta[key]['size'], (key, len(b))
        open(dst, 'wb').write(b)
    return meta

if __name__ == '__main__':
    main(sys.argv[1:] or None)
