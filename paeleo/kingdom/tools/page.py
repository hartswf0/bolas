"""Build paeleo/kingdom/index.html, the series page. python3 tools/page.py (from kingdom/)."""
import html, json, os, re, glob
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
PARTS = [
    ('Prologue', 'The Found Earthwork', '1845–1984', 'Before the iron, a red-clay rise beside a trail. The road arrives, and the river begins to run.', None),
    ('I', 'Adam', '1989', 'The first iron man faces the traffic. A figure is stolen; a voice on the telephone knows where it is.', None),
    ('II', 'The Line', '1993–1995', 'A line appears in the steel and introduces itself: the Eelman. The vultures take their poles.', None),
    ('III', 'Faith in Industry', '1996', 'Psychic unity is manufactured, exactly. Twelve souls rise. The thirteenth stays in its car.', 'part-3/ernst/'),
    ('IV', 'The Superstructure', '1997–2002', 'In the backyard, the other hole in the sky is built: the one that broadcasts.', None),
    ('V', 'The Stoves', '2007–2013', 'Iron bodies with fire in their bellies, numbered up toward ninety-nine.', None),
    ('VI', 'The Battle of Druid Hill', '2014', 'A battle nobody hears: thirteen hollow figures on the southern slope.', None),
    ('VII', 'The Battle for Druid Hill', '2017–2025', 'A fight over a name on a federal map.', None),
    ('VIII', 'The Foragers', 'after', 'The lines are down. Survivors gather discarded ideas out of the air.', None),
]

WATCH = {
    'Prologue': 'The star, before it fell, watches the hill drawn as a survey sheet: six contour rings to 997. A trail becomes a road, widened four times; each widening cuts higher into the foot of the hill while the traffic doubles, carriage to wagon to motor car. The top never moves. A lot line is ruled and staked.',
    'I': 'The Meteorite Vulture, still a star, narrates. Headlights find Adam and the Metal Men every night; one is stolen, a voice on the telephone knows where it is, and the light keeps crossing the empty place until a figure too big to carry is bolted down in it.',
    'II': 'A hand draws a line on a steel plate and a torch cuts it free: the Eelman, who introduces himself at dawn to a vulture that fell in the night. A wall rises, more vultures take the poles, and at dusk the Eelman calls up the line to the sky and hears his own voice answer.',
    'III': 'The Meteorite Vulture and the Eelman argue about the new machines: the Sky Saw, the Control Tower and the Sky Stitcher. Twelve souls rise and lock in step; the thirteenth refuses the hook, and Number 13\'s car goes home to John Henry.',
    'IV': 'The Superstructure, the hole in the sky that broadcasts, goes up year by year. The press stamps a number on every idea and the river\'s lamps light in time; an old man brings an idea with no number, the press stops short, and he hands it to car 7, whose lamp keeps its own time.',
    'V': 'Twelve stoves with faces burn what a line brings up out of the ground; the driver of car 7 feeds the seventh by hand. The Gulf well blows out in 2010, a preventer shuts the line, and only the hand-fed stove keeps burning.',
}
HOLD = {'V': 'Held back from this page while a repair is decided: the critic found that the eleven line-fed fires going out, after the radio states that eleven workers died in the 2010 Gulf blowout, read as a symbol of the dead. The series rule is that the Gulf is stated plainly and never dramatised.'}
def part_dir(n): return {'Prologue': 'part-0', 'I': 'part-1', 'II': 'part-2', 'III': 'part-3', 'IV': 'part-4', 'V': 'part-5'}.get(n)
def verdicts_of(d):
    out = []
    for r in sorted(glob.glob(os.path.join(K, d, 'ernst/reviews/round*.md'))):
        first = open(r).readline().strip('# \n'); out.append((os.path.relpath(r, K), first.split('·')[-1].strip()))
    return out
def rc(v): return v.get('recall', v) if isinstance(v, dict) else v
NAMES = {'V': 'Vulture', 'E': 'Eelman', 'D': 'Dogmatizer', 'N': 'Number 13', 'I': 'inspector', 'J': 'inspector'}
sections, cards = [], []
for n, t, y, d, _ in PARTS:
    pd = part_dir(n); film = pd and os.path.join(K, pd, 'ernst/film.mp4')
    live = bool(film and os.path.exists(film) and os.path.exists(os.path.join(K, pd, 'ernst/invariants.json')))
    vs = verdicts_of(pd) if pd else []
    tag = vs[-1][1] if vs else ('in review' if live else '')
    cards.append(f'<li class="{"live" if live else ""}"><span class="n">{e(n)}</span><span class="ti">{e(t)}</span><span class="y">{e(y)}</span><p>{e(d)}</p>'
                 + (f'<a href="#p{e(n)}">{"watch" if n not in HOLD else "notes"}</a> <em>{e(tag)}</em>' if live else '<em>to come</em>') + '</li>')
    if not live: continue
    E = os.path.join(K, pd, 'ernst'); inv = json.load(open(os.path.join(E, 'invariants.json'))); sp = json.load(open(os.path.join(E, 'speech.json')))
    rep = inv.get('report', {}); keys = [k for k in rep if isinstance(rep[k], dict) and 'ok' in rep[k]]
    meter = ' · '.join(f'{k} {"ok" if rep[k]["ok"] else "fails"}' for k in keys)
    rec = sp.get('per_speaker') or {}
    nm = dict(NAMES, **({'N': 'Star', 'C': 'Caller'} if n == 'I' else {}))
    speech = ' · '.join(f'{e(nm.get(k, k.title()))} {float(rc(v)):.2f}' for k, v in rec.items() if isinstance(rc(v), (int, float)) and k in ('V', 'E', 'STAR', 'star', 'S', 'caller', 'C') or (isinstance(rc(v), (int, float)) and len(rec) <= 3))
    lo = inv.get('loudness', {})
    stills = sorted(os.path.basename(p) for p in glob.glob(os.path.join(E, 'stills/still_*.jpg')))
    pick = [stills[round(i * (len(stills) - 1) / 5)] for i in range(6)] if len(stills) >= 6 else stills
    rel = f'{pd}/ernst'
    rows = ''.join(f'<tr><td>Independent critic</td><td><a href="{e(p)}">{e(v)}</a></td></tr>' for p, v in vs) or '<tr><td>Independent critic</td><td>under review</td></tr>'
    if os.path.exists(os.path.join(E, 'repairs.json')): rows += f'<tr><td>Repairs</td><td><a href="{rel}/repairs.json">repairs.json</a></td></tr>'
    media = (f'<p class="hold">{e(HOLD[n])} <a href="{vs[-1][0] if vs else "#"}">The review.</a></p>' if n in HOLD else
             f'<video controls preload="metadata" poster="{rel}/stills/{pick[2] if len(pick) > 2 else ""}" src="{rel}/film.mp4"></video>')
    sections.append(f"""<h2 id="p{e(n)}">{e(n)} · {e(t)} · {e(y)} <span class="mono">{int(inv.get('duration_s', 0) // 60)} min {inv.get('duration_s', 0) % 60:02.0f} s · {e(tag)}</span></h2>
{media}
<p>{e(WATCH.get(n) or d)}</p>
<div class="grid">{''.join(f'<img src="{rel}/stills/{s_}" alt="" loading="lazy">' for s_ in pick)}</div>
<table class="m"><tr><td>The held scene (720 frames, from {inv.get('scene_start_s', 0):.0f} s)</td><td>{meter}</td></tr>
<tr><td>Speech, recogniser on the film's audio</td><td>{speech or 'see speech.json'}</td></tr>
<tr><td>Loudness</td><td>{lo.get('integrated_lufs', '')} LUFS · true peak {lo.get('true_peak_dbtp', '')} dBTP</td></tr>
{rows}
<tr><td>Papers</td><td><a href="{pd}/BRIEF.md">brief</a> · <a href="{pd}/EKPHRASIS.txt">the held scene</a> · <a href="{rel}/narration.txt">script</a> · <a href="{rel}/method.md">method</a> · <a href="{rel}/sources.json">sources</a></td></tr></table>""")
parts = ''.join(cards)
T = os.path.join(K, 'titles')
titles = os.path.exists(os.path.join(T, 'titles.mp4'))
doc = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Mechanical Riverfront Kingdom · PAELEO</title>
<style>
:root{{--paper:#efe7d6;--ink:#2a241d;--mute:#7a6e5e;--rule:#cbbfa8;--rust:#8a4a2a}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 Georgia,serif}}
main{{max-width:1040px;margin:0 auto;padding:28px 18px 80px}}a{{color:var(--rust)}}
.mono{{font:12px/1.4 ui-monospace,Menlo,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}}
h1{{font-size:44px;line-height:1.05;margin:.2em 0 .1em;font-weight:normal}}h2{{font-weight:normal;font-size:26px;border-top:1px solid var(--ink);padding-top:10px;margin-top:48px}}
.lede{{font-size:20px;max-width:760px}}video{{width:100%;display:block;background:#000;border:1px solid var(--ink)}}
.parts{{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}}
.parts li{{border:1px solid var(--rule);padding:10px 12px;min-height:150px;opacity:.6}}.parts li.live{{opacity:1;border-color:var(--ink);background:#f7f1e4}}
.parts .n{{font:12px ui-monospace,monospace;color:var(--rust);margin-right:6px}}.parts .ti{{font-size:18px}}.parts .y{{display:block;font:12px ui-monospace,monospace;color:var(--mute)}}
.parts p{{font-size:14px;margin:.4em 0}}.parts em{{font:11px ui-monospace,monospace;color:var(--mute);text-transform:uppercase}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:8px}}.grid img{{width:100%;display:block;border:1px solid var(--rule)}}
table{{border-collapse:collapse;width:100%;font-size:15px}}td,th{{padding:4px 8px;vertical-align:top;border-bottom:1px solid var(--rule);text-align:left}}
td.t{{font:12px ui-monospace,monospace;color:var(--mute);white-space:nowrap}}td.who{{font:12px ui-monospace,monospace;text-transform:uppercase;white-space:nowrap}}tr.gap td{{border:0;height:8px}}
.cast td:first-child{{font-weight:bold;white-space:nowrap}}.note{{font-size:14px;color:var(--mute);max-width:760px}}
.script{{max-height:520px;overflow:auto;border:1px solid var(--rule)}}
.hold{{border:1px solid var(--rust);padding:12px 14px;background:#f7efe4;font-size:15px}}table.m{{margin-top:10px}}table.m td:first-child{{width:38%;color:var(--mute)}}
</style></head><body><main>
<div class="mono"><a href="../">PAELEO</a> · after <a href="../two-holes/">PAE-10</a> · a series</div>
<h1>The Mechanical Riverfront Kingdom</h1>
<p class="lede">An animated series after Clark Ashton's forty-year sculpture environment on Druid Hill, beside North Druid Hills Road in DeKalb County, Georgia. Every machine on the hill does exactly what it was built to do, and that is where each part begins.</p>
<p class="note">The Kingdom, its sculptures, their names and their mythology are Ashton's. This series is a proposal for an adaptation, not his work and not endorsed by him; it needs his blessing before it is shown as one. He is never voiced or drawn as a character. His sculptures were studied from published photographs and are not reproduced.</p>

<h2 id="titles">Main titles <span class="mono">69 s</span></h2>
{'<video controls preload="metadata" poster="titles/stills/06_title_with_credit.jpg" src="titles/titles.mp4"></video>' if titles else ''}
<p class="note">Cut from the parts in series order between cast-iron intertitles; the emblem draws itself and the marker is cast around the title. <i>Georgia Railroad</i> (1924) under it. <a href="titles/BRIEF.md">Brief</a> · <a href="titles/method.md">method</a> · each part's new card: {" · ".join(f'<a href="titles/cards/{os.path.basename(c)}">{os.path.basename(c)[:-4]}</a>' for c in sorted(glob.glob(os.path.join(T, "cards/*.mp4"))))}</p>

<h2>The parts</h2>
<ul class="parts">{parts}</ul>

{"".join(sections)}

<h2>The cast</h2>
<table class="cast">
<tr><td>The Meteorite Vulture</td><td>Half of the double act, the skeptic. A cast vulture that fell out of the sky (in Part I it narrates as the star it was) and never flies again. Kokoro <i>am_liam</i>, slow.</td></tr>
<tr><td>The Eelman</td><td>The other half, the enthusiast: a line cut out of a steel plate, an eel with a human profile, who believes in every machine. Kokoro <i>am_puck</i>, quick.</td></tr>
<tr><td>The souls</td><td>Cut-steel eels with human profile heads, hung on hooks. They want to rise.</td></tr>
<tr><td>Number 13</td><td>The one the machine did not count. He swallowed the hook and broke the line. His theme is <i>John Henry</i>; in Part IV, older, he says one thing: "On my porch."</td></tr>
<tr><td>The Super Dogmatizer</td><td>One voice on a telephone line. It cannot hear a refusal. Kokoro <i>am_michael</i>, band-limited.</td></tr>
<tr><td>The Stoves</td><td>Iron bodies with faces in their firebox doors. A chorus that speaks only as numbers.</td></tr>
<tr><td>The commuters</td><td>The Mechanical River, nose to tail. They do not know they are in the artwork.</td></tr>
</table>

<h2>How it is made</h2>
<p>On the model of the <i>Cyberiad</i> cinema, twenty-eight films after Lem in <span class="mono">2700-fa26 · Lab 7</span>. A double act carries the story in dialogue; each character has its own voice; one script of shots, rooms, cues and lines drives the voices, the timing, the sound and the picture. The picture is the SCION 03 Max Ernst collage language: public-domain engravings cut and joined to the forms of Ashton's actual sculptures. Every part holds one 30-second scene still, frame-locked to a state-machine score and measured by its own meter (K1–K5); the speech, the casting, the loudness and the carried-over rules are measured on the delivered film; and whether it is good is judged by an independent critic who sees only the film, the brief and the prompt. Stop at the first pass.</p>

<h2>Papers</h2>
<p><a href="SERIES.md">The series bible</a> · <a href="CYBERIAD.md">The model: the Cyberiad cinema</a> · <a href="REFERENCE.md">What the sculptures look like</a> · <a href="part-4/BRIEF.md">The carried-over rules (Part IV brief)</a></p>
<p class="note">Music: Gid Tanner and Riley Puckett, <i>Georgia Railroad</i> and <i>John Henry</i> (Columbia, 1924), public domain under the Music Modernization Act, from the Library of Congress National Jukebox via the Internet Archive. Archive film: public-domain films before 1931 (among them G. W. Bitzer's Westinghouse Works films, 1904), each labelled with its own place and year; every part lists its sources. Voices: Kokoro v1.0 (Apache-2.0). Short phrases quoted from Ashton's historical marker are credited in the film.</p>
</main></body></html>'''
open(os.path.join(K, 'index.html'), 'w').write(doc)
print('kingdom page', len(doc), 'sections', len(sections))
