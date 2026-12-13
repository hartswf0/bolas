"""Writes the PAE-10 page (index.html) from the swarms' own files: prompt, method, invariants, stills, sources and critic rounds."""
import json, os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); PAE = os.path.join(ROOT, '..')
head = open(os.path.join(PAE, 'handmade', 'index.html')).read().split('<div class="wrap">\n<p class="crumbs">')[0]
TITLE = 'The two holes in the sky'
TAG = ('One scene from Clark Ashton\'s Mechanical Riverfront Kingdom, held still as a description and a score. The Sky Saw opens the sky '
       'from the ground; the Superstructure opens it by broadcast. Four SCION swarms build the scene from the bottom up. Can you tell the two holes apart?')
head = re.sub(r'<title>.*?</title>', f'<title>PAE-10 · {TITLE} · CRASH LAB</title>', head)
head = re.sub(r'content="Hold the description[^"]*"', f'content="{html.escape(TAG)}"', head)
head = head.replace('paeleo/handmade/', 'paeleo/two-holes/').replace('PAE-02 · The threshold, handmade', f'PAE-10 · {TITLE}').replace('53-civic-footage/stills/scene_28.00s.jpg', 'poster.jpg')
S = [('s03-ernst', '03', 'Max Ernst', 'Surreal collage grammar', 'Engravings joined so the seams feel continuous; the hole repeats in changed function.'),
     ('s06-whitney', '06', 'John Whitney', 'Harmonic motion', 'Every soul a frequency: the unison passed through, the lock imposed, the thirteenth at its own rate.'),
     ('s47-sound-to-action', '47', 'Sound-to-Action', 'Sound first', 'Nothing moves that a sound did not cause; the thirteenth stroke is a measured silence.'),
     ('a069-a-movie', '069', 'A Movie (Bruce Conner)', 'Borrowed continuity, exposed', 'Unrelated recordings made to look continuous, and then shown to be made.')]
def md_inline(s): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'\*([^*]+)\*', r'<i>\1</i>', re.sub(r'`([^`]+)`', r'<code>\1</code>', html.escape(s))))
def section(md, name):
    m = re.search(r'## ' + name + r'.*?\n(.*?)(?=\n## |\Z)', md, re.S); return m.group(1).strip() if m else ''
def bullets(txt):
    items = [l.strip()[2:] for l in txt.splitlines() if l.strip().startswith('- ')]
    if not items: return f'<p>{md_inline(txt)}</p>' if txt else ''
    return '<ul>' + ''.join(f'<li>{md_inline(i)}</li>' for i in items) + '</ul>'
def verdict_of(md):
    v = md.splitlines()[0].split('·')[-1].strip(); cls = 'pass' if v.startswith('PASS') else ('fail' if 'REFERENCE' in v or 'NOT' in v else 'part'); return v, cls
def yes(b): return 'holds' if b else 'fails'
rows, boxes = [], []
for slug, code, name, kind, q in S:
    d = os.path.join(ROOT, slug)
    if not os.path.exists(os.path.join(d, 'film.mp4')): continue
    inv = json.load(open(os.path.join(d, 'invariants.json'))); meth = open(os.path.join(d, 'method.md')).read()
    rv = os.path.join(d, 'reviews'); revs = sorted(f for f in os.listdir(rv) if re.match(r'round\d+\.md$', f)) if os.path.isdir(rv) else []
    last = verdict_of(open(os.path.join(rv, revs[-1])).read()) if revs else ('not yet reviewed', 'part')
    keys = ('I1', 'I2', 'I3', 'I4', 'I5'); n_ok = sum(bool(inv.get(k, {}).get('ok')) for k in keys)
    rows.append(f'<tr><td><a href="#{slug}">SCION {code} · {html.escape(name)}</a></td><td>{html.escape(q)}</td><td>{"all five hold" if n_ok == 5 else f"{n_ok} of five hold"}</td><td><span class="verdict {last[1]}">{html.escape(last[0])}</span>{f" (round {len(revs)})" if revs else ""}</td></tr>')
    stills = sorted(f for f in os.listdir(os.path.join(d, 'stills')) if f.startswith('still_'))
    pick = [s for s in stills if any(k in s for k in ('07.0', '11.0', '16.8', '20.6', '23.9', '29.2'))]
    sheets = ''.join(f'<figure><img src="{slug}/stills/{s}" alt="SCION {code}, {s[6:-5]} s" loading="lazy"><figcaption>{s[6:-5].lstrip("0")} s</figcaption></figure>' for s in pick)
    facts = ''.join(f'<span>{e["what"].replace("_", " ")} <b>{e["t"]:.2f} → {e["found_at"]:.2f} s</b></span>' if e['found_at'] is not None else f'<span>{e["what"].replace("_", " ")} <b>{e["t"]:.2f} → not found</b></span>' for e in inv['I1']['events'])
    i2, i3, i4, i5 = inv['I2'], inv['I3'], inv['I4'], inv.get('I5', {})
    meas = (f'<li><b>Unity passed through, not held.</b> It {yes(i2["ok"])}. The spread of the twelve sways is {i2["before"]:.2f} before 11 s, '
            f'{i2["together_min"]:.2f} at 11 s, {i2["after"]:.2f} after it, {i2["held"]:.2f} while the voice holds them and {i2["released"]:.2f} once released. '
            f'The score\'s own values are {i2["reference"]["before"]:.2f}, {i2["reference"]["together_min"]:.2f}, {i2["reference"]["after"]:.2f}, {i2["reference"]["held"]:.2f} and {i2["reference"]["released"]:.2f}.</li>'
            f'<li><b>The first hole stays open; the second is shut.</b> It {yes(i3["ok"])}. The first hole is open in {i3["hole1_open_after_2_6"]:.0%} of frames from 2.6 s; the square hole is gone after 24.6 s: {i3["hole2_absent_after_24_6"]}.</li>'
            f'<li><b>The thirteenth never locks.</b> It {yes(i4["ok"])}. Its sway correlates with the twelve at r = {i4["corr_with_the_twelve"]:.2f}, it stays {i4["mean_apart"]:.2f} amplitudes apart, and the hook is above it in {i4["hook_above_it"]:.0%} of frames.</li>')
    if i5:
        g = i5['no_thirteenth_stroke']; heard = sum(h['ok'] for h in i5['onsets'])
        meas += f'<li><b>The strokes are heard, and the thirteenth is not.</b> It {yes(i5["ok"])}. {heard} of 17 strokes and stitches have a clear onset; the empty slot at 9.2 s peaks at {g["peak_vs_median_stroke"]:.0%} of a stroke. Measured, not heard: nobody in this run can hear.</li>'
    if inv.get('skipped_frames'): meas += f'<li><b>Measured on the master.</b> {inv["measured_frames"]} of 720 frames; {inv["skipped_frames"]} cards and inserts are recorded and not measured.</li>'
    crit = ''.join(f'<details><summary>Critic round {i + 1} · <span class="verdict {verdict_of(open(os.path.join(rv, r)).read())[1]}">{html.escape(verdict_of(open(os.path.join(rv, r)).read())[0])}</span></summary><pre class="prompt">{html.escape(open(os.path.join(rv, r)).read())}</pre></details>' for i, r in enumerate(revs))
    src = os.path.join(d, 'sources.json'); nsrc = len(json.load(open(src))) if os.path.exists(src) else 0
    links = [f'<a href="{slug}/prompt.md">The SCION prompt</a>', f'<a href="{slug}/method.md">Method</a>', f'<a href="{slug}/invariants.json">Invariants</a>', f'<a href="{slug}/build/">Build</a>']
    if nsrc: links.append(f'<a href="{slug}/sources.json">Sources ({nsrc})</a>')
    for extra in ('edl.json', 'edges.json', 'sound-score.json'):
        if os.path.exists(os.path.join(d, extra)): links.append(f'<a href="{slug}/{extra}">{extra[:-5].replace("-", " ").capitalize()}</a>')
    poster = next((s for s in stills if '20.6' in s), stills[len(stills) // 2])
    boxes.append(f'''<section class="box" id="{slug}">
  <div class="boxhead"><div class="row"><span class="code">SCION {code}</span><span class="lbl">{kind} · 30 s · <span class="verdict {last[1]}">{html.escape(last[0])}</span></span></div>
    <h2>{html.escape(name)}</h2><p class="q">{html.escape(q)}</p></div>
  <div class="hero">
    <figure class="film" data-src="{slug}/film.mp4" data-seg="1.5,26" data-len="0:30"><div class="screen"><video muted playsinline preload="metadata" poster="{slug}/stills/{poster}"></video></div><figcaption class="cap">The scene on the score, frame for frame.</figcaption></figure>
    <div class="trick"><span class="lbl">Thesis</span>{bullets(section(meth, "Thesis"))}<span class="lbl">Made of</span>{bullets(section(meth, "Made of"))}</div>
  </div>
  <div class="part"><h3>The sheets</h3><div class="sheets">{sheets}</div></div>
  <div class="cols">
    <div class="part"><h3>Did the description survive?</h3><p>Measured from this swarm's own label masks and audio by <code>tools/common.py</code>. For each event, the score's time and the time it is found on screen.</p><div class="facts">{facts}</div><ul>{meas}</ul>
      <p class="note"><b>Known limits.</b> {md_inline(section(meth, "Known limits"))}</p></div>
    <div class="part"><h3>The critics</h3><p>Each round is a fresh agent. It sees the film's frames, a spectrogram, the brief and this swarm's SCION prompt, never the builder's notes or code.</p>{crit or "<p>Not yet reviewed.</p>"}
      <p>{" · ".join(links)}</p></div>
  </div>
</section>''')
body = f'''<div class="wrap">
<p class="crumbs"><a href="../../">CRASH LAB</a> / <a href="../../paeleo/">PAELEO</a> / PAE-10</p>
<header class="lockup"><div class="l"><span class="lbl">PAE-10 · Druid Hill, DeKalb County · one scene, four operations</span><h1 style="font-size:clamp(48px,8vw,104px)">{TITLE}</h1>
  <p class="tag">{html.escape(TAG)}</p>
  <p>Clark Ashton's Mechanical Riverfront Kingdom stands beside North Druid Hills Road. He calls the road the Mechanical River and the commuters souls in transit. His three towers of <i>Faith in Industry</i> (1996) work on them: the Sky Saw opens a hole in the sky, the Control Tower gathers souls, and the Sky Stitcher closes an opening when an ideology turns toxic. In his backyard, the Superstructure manufactures belief and sends it out on lines. Number 13 swallowed the Redemption Chandelier's hook and broke free.</p>
  <p>Both salvation and domination cut holes in the sky. PAE-10 proposes a way to tell them apart, which is this project's and not Ashton's: <b>unity may be passed through but never held.</b> The first hole is opened by strokes from the ground. The twelve souls under it swing together once and drift apart again. The second hole is opened by broadcast and holds them in step. Its hoist needs all thirteen; the thirteenth will not lock, and that refusal tells the Stitcher which hole to close.</p>
  <p>The <a href="EKPHRASIS.txt">description</a> and the <a href="score/two-holes-score.json">score</a> are held still. The score is a SCION 48 state machine (<i>Characters That Can Refuse</i>): 32 events in 30 s. Four swarms build the scene from the catalogue's own SCION prompts, run as written.</p>
  <p><a class="btn" href="#cohort">The swarms</a> <a class="btn" href="BRIEF.md">The brief</a> <a class="btn" href="swarms.json">The four prompts</a> <a class="btn" href="meter-check.json">The meter's own proof</a></p></div>
  <div class="r"><span class="lbl">Held still, then let go</span><dl class="letters"><dt>P</dt><dd>the prompts: SCION 03, 06, 47 and ALLWAYS 069, copied from the catalogue, with this run's inputs filled in</dd><dt>E</dt><dd>the ekphrasis and the score: twelve strokes and a silent thirteenth, one unison, a lock, a refusal, five stitches; 720 frames</dd><dt>O</dt><dd>the operation: entirely the swarm's</dd></dl>
  <p class="lbl">The invariants are measured from each film's own label masks and its own audio. Nobody in this run can hear: the sound is judged by its onsets, levels and spectra. Ashton's sculptures appear only as each swarm's own drawing from his published descriptions; the artist's photographs were not in this session.</p></div></header>
<section class="sec" id="cohort"><div class="sechead"><h2>The swarms</h2><p>Four operators from the SCION catalogues, as far apart as possible in what they build with: engravings, frequencies, sound, borrowed footage.</p></div>
  <div class="tw"><table class="names"><thead><tr><th>Swarm</th><th>The scene is</th><th>Invariants</th><th>Critic</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>
  <p class="note">The five invariants: every event within ¼ s; the twelve pass through unison and are then held in step only while the voice sounds; the first hole stays open and the square one is sewn shut; the thirteenth never locks and the hook stops above it; every stroke and stitch is an onset, and the thirteenth stroke's slot is silent.</p>
</section>
{"".join(boxes)}
<footer>
  <span>PAELEO · a research program of CRASH LAB · Bolas · Watson Hartsoe, with Claude.</span>
  <span>The Mechanical Riverfront Kingdom, its towers and their names are Clark Ashton's. SCION prompts are new operational prompts inspired by documented work; they are not claims that the people named wrote or endorsed them. Outside pictures and sounds are public domain or CC-licensed according to their archives and are listed in each swarm's sources.</span>
</footer>
</div>
'''
script = open(os.path.join(PAE, 'handmade', 'index.html')).read(); script = script[script.rindex('<script>'):]
open(os.path.join(ROOT, 'index.html'), 'w').write(head + body + script)
print('page written', len(head + body + script), 'films:', len(boxes))
