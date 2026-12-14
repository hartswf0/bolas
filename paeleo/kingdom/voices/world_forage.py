"""Words to world, step 1: forage. For each archival sentence the Found Story of Part II speaks, the image its own words
name (not the series' line: the archive's words), looked up in the Library of Congress Prints & Photographs JSON API.
Only items dated before 1931 and marked "No known restrictions on publication" are kept (the series' sources rule for
images). Candidates are cached in $VOICES_SCRATCH/world/<key>/; choose.json records the one chosen by eye for each key,
with its crop box; world_cut.py cuts it out.

Usage: python3 world_forage.py            fetch candidates and write contact sheets (cand-<key>.jpg)"""
import os, sys, json, re, time, subprocess, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
SCR = os.environ.get('VOICES_SCRATCH', '/tmp/claude-0/s/829919379808/scratchpad/voices')
OUT = os.path.join(os.path.dirname(SCR), 'world'); os.makedirs(OUT, exist_ok=True)

# sentence id -> (key, what the archive's words name, LoC queries)
WORDS = {
    '2.1.0':  ('sun',       'Fine morning, good times.',          ['rising sun trademark', 'sunrise', 'sun rays trademark']),
    '2.1.1':  ('hand',      "Hey, that's for me.",                ['pointing hand trademark', 'hand pointing finger engraving']),
    '2.2.0':  ('eye',       'Yes, I see.',                        ['eye trademark', 'all seeing eye engraving']),
    '2.7.0':  ('balloon',   'Up, up, high in the air.',           ['balloon ascension engraving', 'balloon aeronaut']),
    '2.8.0':  ('thermo',    'We know not warmed up yet.',         ['thermometer trademark', 'thermometer']),
    '2.8.1':  ('steps',     'Every step of the way is hard going.', ['mountain climbing', 'alpine climbers', 'stairs']),
    '2.12.1': ('wreck',     'A lot has to be torn down, but right now a lot has to be fixed too.', ['demolition', 'tearing down building', 'scaffolding']),
    '2.13.0': ('telescope', 'I see right now.',                   ['telescope trademark', 'telescope engraving']),
    '2.17.1': ('notebook',  'Later, I put it in this notebook.',  ['open book trademark', 'book trademark', 'notebook']),
    '2.18.0': ('procession','We want them to go on with it, but the sake of this all they\'ve got to go on with it.', ['procession', 'parade', 'marching']),
    '2.22.1': ('general',   "That's the general idea.",           ['general uniform trademark', 'general officer', 'military officer uniform']),
    '2.29.0': ('letter',    "I've got an answer today.",          ['letter carrier', 'envelope trademark', 'letter']),
    '2.30.0': ('crier',     "Here's what happened.",              ['town crier', 'newsboy', 'newsboys']),
    '2.31.0': ('ear',       'You heard what I said.',             ['ear trumpet', 'ear trumpet trademark', 'ear']),
}


def year(d):
    m = re.search(r'(1[5-9]\d\d)', str(d or '')); return int(m.group(1)) if m else None


def search(q, n=50):
    u = 'https://www.loc.gov/photos/?' + urllib.parse.urlencode({'q': q, 'fo': 'json', 'c': n, 'fa': 'online-format:image'})
    for k in range(5):                                   # loc.gov fails now and then (a 525 from its CDN): retry with backoff
        r = subprocess.run(['curl', '-s', '--max-time', '40', u], capture_output=True, text=True)   # (a custom user-agent meets a bot challenge)
        try: return json.loads(r.stdout).get('results', [])
        except Exception: time.sleep(2 + 3 * k)
    return []


def fetch(url, fp):
    for k in range(6):
        subprocess.run(['curl', '-s', '--max-time', '60', '-o', fp, url])
        if os.path.exists(fp) and os.path.getsize(fp) > 2000 and open(fp, 'rb').read(2) == b'\xff\xd8': return True
        time.sleep(2 + 3 * k)
    if os.path.exists(fp): os.remove(fp)
    return False


def main():
    from PIL import Image, ImageDraw, ImageFont
    for sid, (key, said, qs) in WORDS.items():
        d = os.path.join(OUT, key); os.makedirs(d, exist_ok=True)
        mp = os.path.join(d, 'cands.json')
        if os.path.exists(mp) and json.load(open(mp)): cands = json.load(open(mp))
        else:
            cands, seen = [], set()
            for q in qs:
                for r in search(q):
                    y = year(r.get('date')); ra = str(r.get('rights_advisory') or (r.get('item') or {}).get('rights_advisory') or '')
                    img = [u for u in (r.get('image_url') or []) if 'v.jpg' in u or '/full/' in u]
                    if not img or y is None or y >= 1931 or 'No known restrictions' not in ra or r.get('id') in seen: continue
                    seen.add(r.get('id'))
                    cands.append(dict(q=q, id=r.get('id'), url=r.get('url'), title=r.get('title'), date=r.get('date'), year=y, rights=ra, image=img[-1].split('#')[0]))
                time.sleep(1.0)
            cands = cands[:12]
            for k, c in enumerate(cands):
                fp = os.path.join(d, f'{k:02d}.jpg')
                if not os.path.exists(fp): fetch(c['image'], fp); time.sleep(.5)
                c['file'] = fp
            json.dump(cands, open(mp, 'w'), indent=1)
        # contact sheet
        tiles = []
        for k, c in enumerate(cands):
            try: im = Image.open(c['file']).convert('RGB'); im.thumbnail((300, 300))
            except Exception: continue
            t = Image.new('RGB', (310, 340), 'white'); t.paste(im, (5, 5))
            ImageDraw.Draw(t).text((5, 310), f"{k:02d} {c['year']} {c['title'][:44]}", fill='black'); tiles.append(t)
        if tiles:
            cols = 4; rows = (len(tiles) + cols - 1) // cols
            sh = Image.new('RGB', (310 * cols, 340 * rows), 'white')
            for k, t in enumerate(tiles): sh.paste(t, ((k % cols) * 310, (k // cols) * 340))
            sh.save(os.path.join(OUT, f'cand-{key}.jpg'), quality=80)
        print(key, len(cands), 'candidates', flush=True)


if __name__ == '__main__':
    main()
