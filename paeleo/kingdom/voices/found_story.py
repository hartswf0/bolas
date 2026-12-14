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
  voices/found-story/part-N.mp4         the film
  voices/found-story/part-N.json        every sentence: who says it in the film (archive film, year, clip, words,
                                         carry; or the Southern respelling and its IPA)
Usage: python3 found_story.py 2 [MIN] [LEVEL]"""
import os, sys, re, json, shutil, subprocess, importlib
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
PART = int(sys.argv[1]) if len(sys.argv) > 1 else 2
MIN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.45
LEVEL = sys.argv[3] if len(sys.argv) > 3 else 'light'
SRC = os.path.join(K, f'part-{PART}', 'ernst')
WORK = os.path.join(K, f'part-{PART}', 'ernst-found-story')      # beside the part, so its relative paths (../tools, ../../../two-holes) hold; git-ignored locally
OUTD = os.path.join(H, 'found-story'); os.makedirs(OUTD, exist_ok=True)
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
    S, pick = choose(); fd = os.path.join(WORK, 'found'); os.makedirs(fd); os.makedirs(os.path.join(WORK, 'stills'))
    meta = {}
    for sid, a in pick.items():
        x, t0, t1 = B.cut(a['clip'], a['p'], a['n'])
        x = B.level(x); np.save(os.path.join(fd, sid + '.npy'), (x / (np.abs(x).max() + 1e-9) * .9).astype(np.float32))
        meta[sid] = dict(said=a['said'], title=a['title'], year=a['year'], clip=a['clip'], video=a['video'],
                         clip_t0=round(t0, 3), clip_t1=round(t1, 3), carry=a['carry'])
    json.dump(dict(sentences=S, pick=meta), open(os.path.join(fd, 'pick.json'), 'w'))
    print(f'archive: {len(meta)} of {len(S)} sentences cut', flush=True)
    subprocess.run([sys.executable, __file__, str(PART), str(MIN), LEVEL, '--sound'], check=True)
    r = subprocess.run([sys.executable, 'render.py', '--no-sound'], cwd=os.path.join(WORK, 'build'))
    print('render exit', r.returncode, flush=True)
    film = os.path.join(WORK, 'film.mp4')
    if os.path.exists(film): shutil.copy(film, os.path.join(OUTD, f'part-{PART}.mp4'))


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
    record = []; cache = {}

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
        parts = []
        for s in sents: parts += [sentence(s, who, member, slower), np.zeros(int(GAP * SR), np.float32)]
        return np.concatenate(parts[:-1]).astype(np.float32)

    V.render_line = render_line
    os.chdir(os.path.join(WORK, 'build')); sys.argv = ['build_sound.py']
    BS = importlib.import_module('build_sound'); BS.main()
    n_arch = sum(r['voice'] == 'archive' for r in record)
    json.dump(dict(part=PART, min_carry=MIN, southern_level=LEVEL, sentences=len(record), archive=n_arch, record=record),
              open(os.path.join(OUTD, f'part-{PART}.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'voices: {n_arch} of {len(record)} sentences from the archive', flush=True)


if __name__ == '__main__':
    sound() if '--sound' in sys.argv else main()
