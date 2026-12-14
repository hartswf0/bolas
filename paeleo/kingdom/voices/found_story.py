"""The Found Story: a part of the series told again in the archive's voices, re-acted, through the part's own pipeline.

Nothing in the part's story, staging, cameras, cues, music or held scene is changed. Only who speaks:
  every sentence of every line goes to the archive when a found sentence carries its meaning (found-answers.json,
  cross-encoder carry >= MIN, each archival sentence used once, the known bad transcripts and excluded films left out);
  otherwise the series' own Kokoro voice says it, respelled Southern (southern.py, level LEVEL).
The part's build_sound.py then times every shot from those voices and takes each line's loudness envelope from them,
so the bills, jaws, nods, turns and cuts of render.py are driven by the archive's voices (the series' rule: the
picture reads the timing; nothing is hand-synced). The archive's voice keeps its own room and noise; the part's
rooms are laid on top, as for any voice in the Kingdom.

It runs on a copy of the part (WORK), never on the part itself, and writes:
  voices/found-story/part-N.mp4         the film, and a closing card naming who speaks in this version
  voices/found-story/part-N.json        every sentence: who says it in the film (archive film, year, clip, words,
                                         carry; or the Southern respelling and its IPA)
With --world, the words-to-world pass (words_world.py) is laid into the picture: the thing each found sentence names
comes in while it is said; its files are then part-N-world.mp4 and part-N-world.json. With --prep, only the cuts and
the sound are made (to probe placements: build/render.py --probe in WORK).
Usage: python3 found_story.py 2 [MIN] [LEVEL] [--world] [--prep]"""
import os, sys, re, json, shutil, subprocess, importlib
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 2
MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.45
LEVEL = sys.argv[3] if len(sys.argv) > 3 else 'light'
SRC = os.path.join(K, f'part-{PART}', 'ernst')
WORK = os.path.join(K, f'part-{PART}', 'ernst-found-story')      # beside the part, so its relative paths (../tools, ../../../two-holes) hold; git-ignored locally
OUTD = os.path.join(H, 'found-story'); os.makedirs(OUTD, exist_ok=True)
WORLD = '--world' in sys.argv
TAG = f'part-{PART}' + ('-world' if WORLD else '')
GAP = .22                                   # between two sentences of one line
BAD = ("There's no it said mr.", "Let's get in the No, Miss Mary.", "Look out, Mr.", "I'll hear it.")   # wrong or unintelligible transcripts (heard)
EXCLUDE_FILMS = ('All My Babies', 'Alphabet Conspiracy')                                         # a private person; credited actors


def choose():
    """sentence id -> the archive's answer, greedy by carry, each archival sentence once"""
    D = json.load(open(os.path.join(H, 'found-answers.json')))
    S = [s for s in D['sentences'] if s['part'] == PART]
    cand = sorted(((a['carry'], s['id'], k) for s in S for k, a in enumerate(s['answers'])), reverse=True)
    used, pick = set(), {}
    byid = {s['id']: s for s in S}
    for c, sid, k in cand:
        if c < MIN or sid in pick: continue
        a = byid[sid]['answers'][k]; key = (a['clip'], a['p'])
        said = a['said'].strip()
        broken = not re.search(r'[.!?]$', said) or re.search(r'(^|\s)-\w', said)    # cut off, or a word lost ('-eyed')
        if key in used or said in BAD or broken or any(f in (a['title'] or '') for f in EXCLUDE_FILMS): continue
        used.add(key); pick[sid] = a
    return S, pick


def main():
    """phase 1, in its own interpreter: the archive's sentences cut to files (voices/build.py has its own 'voice' and
    'leitmotif' modules, which must not meet the part's)"""
    import numpy as np
    sys.path.insert(0, H); import build as B
    if os.path.exists(WORK): shutil.rmtree(WORK)
    shutil.copytree(SRC, WORK, ignore=shutil.ignore_patterns('film.mp4', 'tmp', 'stills'))
    if WORLD: hook_world()
    S, pick = choose(); fd = os.path.join(WORK, 'found'); os.makedirs(fd); os.makedirs(os.path.join(WORK, 'stills'))
    meta = {}
    for sid, a in pick.items():
        x, t0, t1 = B.cut_whole(a["clip"], a["p"], a["n"])
        x = B.level(x); np.save(os.path.join(fd, sid + '.npy'), (x / (np.abs(x).max() + 1e-9) * .9).astype(np.float32))
        meta[sid] = dict(said=a['said'], title=a['title'], year=a['year'], clip=a['clip'], video=a['video'],
                         clip_t0=round(t0, 3), clip_t1=round(t1, 3), carry=a['carry'])
    json.dump(dict(sentences=S, pick=meta), open(os.path.join(fd, 'pick.json'), 'w'))
    print(f'archive: {len(meta)} of {len(S)} sentences cut', flush=True)
    subprocess.run([sys.executable, __file__, str(PART), str(MIN), LEVEL, '--sound'] + (['--world'] if WORLD else []), check=True)
    if '--prep' in sys.argv: return
    r = subprocess.run([sys.executable, 'render.py', '--no-sound'], cwd=os.path.join(WORK, 'build'))
    print('render exit', r.returncode, flush=True)
    if os.path.exists(os.path.join(WORK, 'film.mp4')): finish()


def hook_world():
    """the work copy's render.py gets the inserts, drawn after the shot and before its caption (the caption stays on top)"""
    fp = os.path.join(WORK, 'build', 'render.py'); src = open(fp).read()
    a = "_STATE = {}\n"; b = "    cap = st['caps'].get(name)\n"
    assert src.count(a) == 1 and src.count(b) == 1, 'render.py changed: the words-to-world hook needs a new anchor'
    load = (a + "# words to world (inserted by voices/found_story.py --world)\n"
            f"sys.path.insert(0, {H!r}); import words_world as _WW\n"
            f"_INS = _WW.Inserts({os.path.join(OUTD, TAG + '.json')!r}, json.load(open({os.path.join(H, 'world', f'place-{PART}.json')!r})))\n")
    src = src.replace(a, load).replace(b, "    if name not in ('scene', 'interlude'): rgb = _INS.draw(rgb, f)\n" + b)
    open(fp, 'w').write(src)


def finish():
    """the part's film, then an 8 s card naming who speaks in this version (the part's own credits still name only
    Kokoro): -> voices/found-story/part-N.mp4"""
    import numpy as np
    sys.path.insert(0, H)
    import found_cut as FC
    from audition import W, HH, FPS, SERIF, MONO
    d = json.load(open(os.path.join(OUTD, TAG + '.json')))
    films = sorted({(r['title'].replace(', A', ''), r['year']) for r in d['record'] if r['voice'] == 'archive'}, key=lambda x: (x[1], x[0]))
    yrs = [y for _, y in films]
    fr = FC.card([('VOICES IN THIS VERSION', MONO, 16, (138, 74, 42), 60),
                  (f"{d['archive']} of the {d['sentences']} sentences are said by voices from the archive, in these films:", SERIF, 19, (80, 70, 58), 74),
                  (' · '.join(f'{t}, {y}' for t, y in films), SERIF, 15, (80, 70, 58), 104),
                  (f"The other {d['sentences'] - d['archive']} are the series' Kokoro voices (Apache-2.0), respelled toward Georgia speech in their phonemes (southern.py). "
                   "The captions keep the series' lines: the story. The archive says it in its own words.", SERIF, 15, (80, 70, 58), 104),
                  (f"Films of {min(yrs)}-{max(yrs)}: outside the series' sources rule (before 1931); a tryout, not for release.", MONO, 12, (122, 110, 94), 120)], 8.0)
    card = os.path.join(WORK, 'build', 'tmp', 'voices-card.mp4')
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{HH}', '-r', str(FPS), '-i', '-',
                          '-f', 'lavfi', '-t', '8', '-i', 'anullsrc=r=48000:cl=stereo', '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', card], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f)
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', os.path.join(WORK, 'film.mp4'), '-i', card, '-filter_complex',
                    '[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '24', '-preset', 'medium',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', os.path.join(OUTD, TAG + '.mp4')], check=True)


def sound():
    """phase 2: the part's own build_sound.py, its voice function routed to the archive or the Southern voice"""
    import numpy as np
    sys.path[:0] = [os.path.join(WORK, 'build'), os.path.join(WORK, 'build', 'lib'), os.path.join(WORK, 'build', 'series'), H]
    import voice as V                                    # the part's own voice module (Kokoro, fx chains)
    import southern as SO                                # (imports 'voice': the module above, already loaded)
    from scipy.signal import resample_poly
    SR = V.SR; fd = os.path.join(WORK, 'found')
    P = json.load(open(os.path.join(fd, 'pick.json'))); S, pick = P['sentences'], P['pick']
    say2id = {}
    for s in S: say2id.setdefault((s['who'], s['line']), []).append(s)
    script = json.load(open(os.path.join(WORK, 'build', 'script.json'))); CAST = script['CAST']
    queue = {}; li = 0
    for sh in script['SCRIPT']:
        for l in sh.get('lines', []):
            li += 1; queue.setdefault((l['who'], l['say']), []).append(li)
    record = []; cache = {}; where = {}

    def kokoro_southern(text, member, slower):
        a, ipa = SO.say(text, member['voice'], round(member['speed'] * (.95 if slower else 1.0), 3), LEVEL)
        a = a.astype(np.float32); p = member.get('pitch', 1.0)
        if p != 1.0:
            from fractions import Fraction
            r = Fraction(p).limit_denominator(40); a = resample_poly(a, r.denominator, r.numerator).astype(np.float32)
        return V.fx_chain(a, member.get('fx', 'dry')), ipa

    def sentence(s, who, member, slower):
        if s['id'] in cache: return cache[s['id']]
        if s['id'] in pick:
            x = np.load(os.path.join(fd, s['id'] + '.npy'))
            record.append(dict(id=s['id'], who=who, say=s['say'], voice='archive', **pick[s['id']]))
        else:
            x, ipa = kokoro_southern(s['say'], member, slower)
            record.append(dict(id=s['id'], who=who, say=s['say'], voice=f'kokoro {member["voice"]}, southern {LEVEL}', ipa=ipa))
        cache[s['id']] = x; return x

    orig = V.render_line

    def render_line(text, member, slower=False):
        who = next((w for w, c in CAST.items() if c == member), None)
        q = queue.get((who, text))
        if q:
            li = q.pop(0) if len(q) > 1 else q[0]; sents = say2id.get((who, li))
        else:                                             # a sentence said again (the answer down the line): the same voice as before
            sents = [s for s in S if s['who'] == who and s['say'] == text.strip()][:1]
        if not sents: return orig(text, member, slower)   # a speaker left out of the matching (stoves, radio)
        parts = []; off = 0.0; at = []
        for s in sents:
            x = sentence(s, who, member, slower); at.append((s['id'], off, len(x) / SR)); off += len(x) / SR + GAP
            parts += [x, np.zeros(int(GAP * SR), np.float32)]
        where.setdefault((who, text.strip()), at)
        return np.concatenate(parts[:-1]).astype(np.float32)

    V.render_line = render_line
    os.chdir(os.path.join(WORK, 'build')); sys.argv = ['build_sound.py']
    BS = importlib.import_module('build_sound'); BS.main()
    n_arch = sum(r['voice'] == 'archive' for r in record)
    T = json.load(open(os.path.join(WORK, 'timing', 'kingdom.json'))); fps = T['fps']; byid = {r['id']: r for r in record}
    for sh in T['shots']:                                 # where each sentence falls in the film: frames f0..f1 of its voice
        for l in sh.get('lines', []):
            for sid, off, dur in where.get((l['who'], l['say'].strip()), []):
                if sid in byid and 'f0' not in byid[sid]:
                    byid[sid].update(f0=sh['f0'] + int(round((l['t0'] + off) * fps)), f1=sh['f0'] + int(round((l['t0'] + off + dur) * fps)), shot=sh['shot'])
    json.dump(dict(part=PART, min_carry=MIN, southern_level=LEVEL, sentences=len(record), archive=n_arch, record=record),
              open(os.path.join(OUTD, TAG + '.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'voices: {n_arch} of {len(record)} sentences from the archive', flush=True)


if __name__ == '__main__':
    sound() if '--sound' in sys.argv else finish() if '--finish' in sys.argv else main()
