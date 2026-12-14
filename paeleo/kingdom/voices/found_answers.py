"""The series spoken by the archive: every sentence of every part answered by one whole sentence an archival person
really said, in one breath, from one film, chosen because it can carry our sentence's meaning (our words then ride
along as the subtitle: the translation). After the Found Odyssey's echoes, but matched by meaning, not by shared words.

  1. The archive's whole sentences: from every clip in the allowed pool (build.pools: 1930-1963, no named public figures,
     no features, no excluded archives), sentence-shaped (capital to full stop, 3-25 words, 1-9 s), no figures in them.
  2. Our sentences: every line of parts 0-5 split into sentences (the stoves' numerals and the radio left out).
  3. Meaning: all-mpnet-base-v2 retrieves the 60 nearest archival sentences for each of ours; a semantic-similarity
     cross-encoder (stsb-roberta-large, 0-1) re-reads each pair. That is the carry score.
  4. Single films: for each character, the films whose one voice can carry the most of that character's sentences
     (carry >= CARRY), so a character can be cast as one found person, not a patchwork.
Writes found-answers.json (every sentence: its best answers, each with film, clip, seconds, carry) and prints a summary.
usage: python3 found_answers.py"""
import os, sys, re, json, collections, glob
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
sys.path.insert(0, H)
import numpy as np
import build as B

CARRY = 0.55       # a found sentence carries ours when the cross-encoder scores it at least this
TOPK = 60
SKIP = re.compile(r'^(S\d+|F\d+|R)$')

def film_of(v): return re.search(r'sources/([^/]+)/', v['video']).group(1)

def archive_sentences(P):
    d = B.transcripts(); out = []
    for cid in sorted(P):
        ws = d[cid]['words']; a = 0
        for k in range(len(ws)):
            gap = ws[k + 1][1] - ws[k][1] if k + 1 < len(ws) else 9
            if not (re.search(r'[.!?]$', ws[k][0]) or gap > 1.2): continue
            b = k + 1; txt = ' '.join(w[0] for w in ws[a:b])
            begins = ws[a][0][:1].isupper() and (a > 0 or ws[a][1] > .25)          # not clipped at the clip's head
            ends = bool(re.search(r'[.!?]$', ws[b - 1][0])) and b < len(ws)       # nor at its tail
            t1 = ws[b][1] if b < len(ws) else ws[b - 1][1] + .6
            dur = t1 - ws[a][1]
            if begins and ends and 3 <= b - a <= 25 and 1.0 <= dur <= 9.0 and not re.search(r'\d', txt):
                out.append(dict(clip=cid, film=film_of(d[cid]), p=a, n=b - a, t0=round(ws[a][1], 2), t1=round(t1, 2), said=txt))
            a = b
    return out

def our_sentences():
    out = []
    for f in sorted(glob.glob(os.path.join(K, 'part-*', 'ernst', 'build', 'script.json'))):
        part = int(re.search(r'part-(\d)', f).group(1)); S = json.load(open(f)); li = 0
        for sh in S['SCRIPT']:
            for l in sh.get('lines', []):
                li += 1
                if SKIP.match(l['who']): continue
                for j, s in enumerate(re.findall(r'[^.!?]+[.!?]*', l['say'])):
                    s = s.strip()
                    if len(re.findall(r"[A-Za-z']+", s)) >= 1:
                        out.append(dict(id=f'{part}.{li}.{j}', part=part, line=li, who=l['who'], say=s))
    return out

def main():
    from sentence_transformers import SentenceTransformer, CrossEncoder
    P, R = B.pools()
    pool = {k for k in P['A']}
    A = archive_sentences(pool); O = our_sentences()
    d = B.transcripts()
    print(len(A), 'archival sentences from', len({a['film'] for a in A}), 'films ·', len(O), 'of our sentences', flush=True)
    em = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
    EA = em.encode([a['said'] for a in A], batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    EO = em.encode([o['say'] for o in O], batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    C = EO @ EA.T
    ce = CrossEncoder('cross-encoder/stsb-roberta-large')
    for i, o in enumerate(O):
        top = np.argsort(-C[i])[:TOPK]
        sc = ce.predict([(o['say'], A[j]['said']) for j in top], batch_size=32, show_progress_bar=False)
        ranked = sorted(zip(sc, top), key=lambda x: -x[0])
        o['answers'] = []; seen = set()
        for s, j in ranked:
            a = A[j]
            if a['film'] in seen: continue                 # one answer per film in the list, so the list shows choices
            seen.add(a['film'])
            o['answers'].append(dict(a, carry=round(float(s), 3), cos=round(float(C[i, j]), 3), rate=R.get(a['clip']),
                                     title=d[a['clip']]['title'], year=d[a['clip']]['year'], video=d[a['clip']]['video']))
            if len(o['answers']) >= 8: break
        o['carry'] = o['answers'][0]['carry'] if o['answers'] else 0
        if i % 40 == 0: print(i, o['say'][:50], '→', o['answers'][0]['said'][:60], o['carry'], flush=True)
    # single films: which film carries the most of one character's sentences
    films = {}
    for who in sorted({o['who'] for o in O}):
        mine = [o for o in O if o['who'] == who]; tally = collections.defaultdict(list)
        for o in mine:
            for a in o['answers']:
                if a['carry'] >= CARRY: tally[a['film']].append((o['id'], a['carry']))
        best = sorted(tally.items(), key=lambda kv: (-len(kv[1]), -sum(c for _, c in kv[1])))[:8]
        films[who] = [dict(film=f, n=len(v), of=len(mine), mean=round(sum(c for _, c in v) / len(v), 3),
                           title=next(a['title'] for o in mine for a in o['answers'] if a['film'] == f), lines=[x for x, _ in v]) for f, v in best]
    json.dump(dict(carry=CARRY, sentences=O, films=films), open(os.path.join(H, 'found-answers.json'), 'w'), indent=1)
    cs = [o['carry'] for o in O]
    print('carried (>= %.2f):' % CARRY, sum(c >= CARRY for c in cs), 'of', len(cs), '· mean best', round(float(np.mean(cs)), 3))
    for who, fl in films.items():
        print(who, [(f['title'][:30], f['n'], f['of']) for f in fl[:3]])

if __name__ == '__main__':
    main()
