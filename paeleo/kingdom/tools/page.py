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
pilot = os.path.join(K, 'part-3/ernst')
inv = json.load(open(os.path.join(pilot, 'invariants.json')))
sp = json.load(open(os.path.join(pilot, 'speech.json')))
rep = inv.get('report', {})
def ok(k): return 'ok' if rep.get(k, {}).get('ok') else 'fails'
rev = sorted(glob.glob(os.path.join(pilot, 'reviews/round*.md')))
verdicts = []
for r in rev:
    first = open(r).readline().strip('# \n')
    verdicts.append((os.path.relpath(r, K), first.split('·')[-1].strip()))
narr = open(os.path.join(pilot, 'narration.txt')).read().split('\n', 2)[2]
lines = []
for l in narr.splitlines():
    m = re.match(r'\[\s*([\d.]+) s\]\s+([^:]+):\s*(.*)', l)
    if m: lines.append(f'<tr><td class="t">{float(m[1]):.0f}s</td><td class="who">{e(m[2].title())}</td><td>{e(m[3])}</td></tr>')
    elif not l.strip(): lines.append('<tr class="gap"><td colspan="3"></td></tr>')
stills = sorted(os.path.basename(p) for p in glob.glob(os.path.join(pilot, 'stills/still_*.jpg')))
pick = [s for s in stills if any(k in s for k in ('dawn_16', 'machines_21', 'premise_17', 'rites_12', 'scene_11', 'scene_20.8', 'thirteen_08', 'scar_06', 'interlude_10'))]
recall = sp.get('per_speaker') or sp.get('speakers') or {}
def rc(v): return v.get('recall', v) if isinstance(v, dict) else v
NAMES = {'V': 'Vulture', 'E': 'Eelman', 'D': 'Dogmatizer', 'N': 'Narrator'}
speech = ' · '.join(f'{e(NAMES.get(k, k.title()))} {float(rc(v)):.2f}' for k, v in recall.items() if isinstance(rc(v), (int, float)))
parts = ''.join(
    f'<li class="{"live" if href else ""}"><span class="n">{e(n)}</span><span class="ti">{e(t)}</span><span class="y">{e(y)}</span><p>{e(d)}</p>'
    + (f'<a href="#film">watch the pilot</a>' if href else '<em>to come</em>') + '</li>'
    for n, t, y, d, href in PARTS)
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
</style></head><body><main>
<div class="mono"><a href="../">PAELEO</a> · after <a href="../two-holes/">PAE-10</a> · a series</div>
<h1>The Mechanical Riverfront Kingdom</h1>
<p class="lede">An animated series after Clark Ashton's forty-year sculpture environment on Druid Hill, beside North Druid Hills Road in DeKalb County, Georgia. Every machine on the hill does exactly what it was built to do, and that is where each part begins.</p>
<p class="note">The Kingdom, its sculptures, their names and their mythology are Ashton's. This series is a proposal for an adaptation, not his work and not endorsed by him; it needs his blessing before it is shown as one. He is never voiced or drawn as a character. His sculptures were studied from published photographs and are not reproduced.</p>

<h2 id="film">Part III · Faith in Industry · 1996 <span class="mono">pilot · {inv.get("duration_s", 0):.0f} s</span></h2>
<video controls preload="metadata" poster="part-3/ernst/stills/{pick[3] if len(pick)>3 else stills[0]}" src="part-3/ernst/film.mp4"></video>
<p>The Meteorite Vulture and the Eelman watch the river from the hill and argue about the new machines: the Sky Saw, the Control Tower and the Sky Stitcher. At {inv.get("scene_start_s", 0):.0f} s the PAE-10 scene plays, frame for frame and without a word. Twelve souls rise and lock in step; the thirteenth refuses the hook, and the second hole is sewn shut. Afterwards Number 13's car goes home to <i>John Henry</i> (Tanner and Puckett, 1924), and archival film counts the years toward Part IV.</p>
<div class="grid">{"".join(f'<img src="part-3/ernst/stills/{s}" alt="" loading="lazy">' for s in pick)}</div>

<h2>The parts</h2>
<ul class="parts">{parts}</ul>

<h2>The cast</h2>
<table class="cast">
<tr><td>The Meteorite Vulture</td><td>Half of the double act, the skeptic. A cast vulture on a pole that has watched the road for decades and never flies. Kokoro <i>am_onyx</i>.</td></tr>
<tr><td>The Eelman</td><td>The other half, the enthusiast: a cut-steel eel with a human profile who believes in every machine. Kokoro <i>am_puck</i>.</td></tr>
<tr><td>The souls</td><td>Cut-steel eels with human profile heads, hung on hooks. They want to rise.</td></tr>
<tr><td>Number 13</td><td>The one the machine did not count. He swallowed the hook and broke the line. No voice; his theme is <i>John Henry</i>.</td></tr>
<tr><td>The Super Dogmatizer</td><td>One voice on a telephone line. It cannot hear a refusal. Kokoro <i>am_michael</i>, band-limited.</td></tr>
<tr><td>The commuters</td><td>The Mechanical River, nose to tail. They do not know they are in the artwork.</td></tr>
</table>

<h2>How it is made</h2>
<p>On the model of the <i>Cyberiad</i> cinema, twenty-eight films after Lem in <span class="mono">2700-fa26 · Lab 7</span>. A double act carries the story in dialogue; each character has its own voice; and one script of shots, rooms, cues and lines drives the voices, the timing, the sound and the picture. The picture is the SCION 03 Max Ernst collage language: public-domain engravings (Lavater's shades, Yarrell's eels and vulture, Henry's derrick, the 1851 Singer machine, Doré), cut and joined to the forms of Ashton's actual sculptures. The reusable kit (year card, voices and speech gate, leitmotifs, running caption, archival interlude) is in <span class="mono">part-3/ernst/build/series/</span>.</p>
<table>
<tr><th>Measured</th><th>Result</th></tr>
<tr><td>The held PAE-10 scene (720 frames)</td><td>I1 events {ok("I1")} · I2 unity passed through, not held {ok("I2")} · I3 holes {ok("I3")} · I4 thirteenth never locks {ok("I4")} · I5 strokes heard, thirteenth not {ok("I5")}</td></tr>
<tr><td>Speech, recogniser on the film's own audio</td><td>{speech or "see speech.json"}</td></tr>
<tr><td>Frames</td><td>{inv.get("frames_counted")} of {inv.get("frames_expected")}</td></tr>
{"".join(f'<tr><td>Independent critic</td><td><a href="{e(p)}">{e(v)}</a></td></tr>' for p, v in verdicts) or '<tr><td>Independent critic</td><td>under review</td></tr>'}
</table>

<h2>The script</h2>
<div class="script"><table>{"".join(lines)}</table></div>

<h2>Papers</h2>
<p><a href="SERIES.md">The series bible</a> · <a href="CYBERIAD.md">The model: the Cyberiad cinema</a> · <a href="REFERENCE.md">What the sculptures look like</a> · <a href="part-3/BRIEF.md">The Part III brief</a> · <a href="part-3/ernst/method.md">The builder's method</a> · <a href="part-3/ernst/sources.json">Every source, its licence and transformation</a></p>
<p class="note">Music: Gid Tanner and Riley Puckett, <i>Georgia Railroad</i> and <i>John Henry</i> (Columbia, 1924), public domain under the Music Modernization Act, from the Library of Congress National Jukebox via the Internet Archive. Archive film: <i>A Trip Down Market Street</i> (1906) and G. W. Bitzer's Westinghouse Works films (1904), labelled with their own place and year. Voices: Kokoro v1.0 (Apache-2.0). Short phrases quoted from Ashton's historical marker are credited in the film.</p>
</main></body></html>'''
open(os.path.join(K, 'index.html'), 'w').write(doc)
print('kingdom page', len(doc), 'stills', len(pick), 'reviews', verdicts, 'speech', speech)
