#!/usr/bin/env python3
"""CUTBASTARD-1 carving of THE FOUND CUT (found-cut.mp4): matrices O, A, B, E, F (C and D locked: not requested).
Sources: found-cut.json (patch list, record in/out, source in/out, voice placement), found-cut/measure.json (per patch,
measured on the delivered film: image drift by phase correlation, luminance, contrast, saturation, internal cuts),
and OBS below: what each patch shows, read off its first, middle and last frames. Nothing else is claimed.
Writes found-cut/O.md, A.yaml, B.md, E.json, F.md and CUTBASTARD.md (all five, in order).
usage: python3 found_cut_matrices.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, 'found-cut')
FPS = 24

# patch: (entities, place, observable action, camera as seen)
OBS = {
 'P000': ([], 'title card', 'cream card, set text: series name, "The Found Cut", count of lines and films', 'locked frame, no motion'),
 'P001': (['survey sheet', 'brass telescope on tripod'], 'Prologue · sheet: grey ground', 'a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it', 'slow push-in with upward drift'),
 'P002': (['older man in apron (standing)', 'young man (seated, writing)', 'oil lamp', 'notebook'], 'Singing Wires, 1951 · farmhouse room at night', 'the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK', 'static medium-wide; cut to insert close-up'),
 'P003': (['The Meteorite Vulture', 'The Eelman', 'pole', 'framed plate'], 'Part II · meeting: the yard at dawn', 'the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left', 'static wide'),
 'P004': (['man', 'woman', 'three children', 'dining table'], 'Wheels of Progress, 1950 · dining room (colour)', 'a family of five sits at a white-clothed table; the man at left speaks toward the table', 'static wide'),
 'P005': (['The Meteorite Vulture', 'The Eelman', 'pole'], 'Part II · meeting', 'the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch', 'static wide, two internal cuts (1.4 s, 2.9 s)'),
 'P006': (['young woman', 'young man'], 'Going Steady?, 1951 · living room, patterned wallpaper', 'close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left', 'static close-ups, one cut'),
 'P007': (['The Meteorite Vulture', 'The Eelman'], 'Part II · meeting', 'vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture', 'static close shots, alternating (cuts 1.4 s, 3.9 s)'),
 'P008': (['children on a fairground ride', 'ride structure', 'sky'], 'A Day at the Fair, 1947 · fairground', 'children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky', 'camera on the ride: violent lateral travel, registration lost'),
 'P009': (['The Meteorite Vulture', 'poles', 'wall line'], 'Part II · meeting -> boundary yard', 'vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost', 'static close, cut to static wide'),
 'P010': (['three boys', 'boy in cap', 'street traffic'], 'A Place to Live, 1948 · city street', 'three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him', 'static group shot, cut to close-up; traffic crosses background'),
 'P011': (['The Eelman', 'throne (Gothic chair)', 'wire to the pole'], 'Part II · kingdom: the yard at dusk', 'the Eelman sits in the throne facing right, the wire rising from it to upper right', 'static wide; cuts at 3.5 s and 5.1 s (closer)'),
 'P012': (['woman in apron', 'window curtains', 'mantel clock'], 'Machine: Master or Slave?, 1941 · parlour', 'the woman stands at the window, turns her head right and raises a hand to her chin, listening', 'static medium shot'),
 'P013': (['The Eelman', 'throne', 'The Meteorite Vulture'], 'Part II · kingdom', 'Eelman in the throne; cut to him closer; cut to the vulture close', 'static, alternating (cuts 1.8 s, 3.4 s)'),
 'P014': (['twin-engine aircraft', 'cloud'], 'Electronics at Work, 1943 · open sky', 'an aircraft crosses grey cloud, banking away and shrinking toward frame right', 'camera follows the aircraft; long lens'),
 'P015': (['The Eelman', 'throne', 'The Meteorite Vulture'], 'Part II · kingdom', 'Eelman close; cut to the throne wide; the vulture close to end', 'static, cut at 1.4 s'),
 'P016': (['teenage boy', 'banister', 'second figure'], 'What to Do on a Date, 1950 · hallway', 'the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right', 'static medium shot; foreground wipe'),
 'P017': (['The Meteorite Vulture', 'The Eelman', 'posts', 'road of small cars'], 'Part III · dawn: the hill', 'vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge', 'static wide'),
 'P018': (['boys playing a field game', 'trees'], 'Fun That Builds Good Health, 1950 · playing field', 'boys run and collide across the grass; the pack moves left to right', 'camera pans with the play; registration lost to subject motion'),
 'P019': (['The Meteorite Vulture', 'The Eelman', 'water tower', 'saw wheel'], 'Part III · machines: the hill', 'wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both', 'static, cuts 1.4 s, 3.3 s'),
 'P020': (['woman (back to lens)', 'boy', 'dog'], "Don't Be Afraid, 1953 · living room -> yard", 'the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors', 'static over-the-shoulder; cut to exterior'),
 'P021': (['The Eelman', 'The Meteorite Vulture'], 'Part III · premise: the hill', 'Eelman close, cut to the vulture full figure, cut back to the Eelman', 'static, alternating'),
 'P022': (['animated map', 'relay towers', 'link lines'], 'Speeding Speech, 1950 · animated chart', 'over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right', 'locked frame, animated lines'),
 'P023': (['The Eelman', 'The Meteorite Vulture', 'engraved machine in the sky'], 'Part III · aftermath: the hill', 'Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right', 'static, one cut'),
 'P024': (['man', 'woman', 'children', 'dining table'], 'Good Eating Habits, 1951 · dining room', 'a family at dinner; the man centre turns to the boy at right', 'static medium-wide'),
 'P025': (['blank sheet', 'switchboard of lamps', 'crossing wires', 'date board'], 'Part III · interlude', 'a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002', 'locked frame, one cut (0.4 s)'),
 'P026': (['hare', 'pine undergrowth'], 'The Hare and the Tortoise, 1947 · woodland', 'the hare bolts through the pine litter out of frame; the frame ends on empty ground', 'camera tracks fast with the animal, then holds the vacated ground'),
 'P027': (['The Meteorite Vulture', 'The Superstructure rig', 'date board 2002', 'The Eelman'], 'Part IV · building: the hill', 'vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture', 'static, cuts 1.4 s, 3.2 s'),
 'P028': (['man in work shirt', 'man in suit', 'desk', 'window blinds'], 'Working Together, 1951 · office', 'close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks', 'static, shot-reverse-shot'),
 'P029': (['road of dated iron covers', 'The Meteorite Vulture', 'The Eelman', 'rig'], 'Part IV · road', 'the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close', 'static, three cuts'),
 'P030': (['ant pupae', 'ants', 'soil'], 'Ant City, 1949 · macro, inside a nest', 'ants move over a heap of pupae; cut at 4.4 s to a wider soil surface', 'static macro; one cut'),
 'P031': (['The Eelman', 'The Super Dogmatizer'], 'Part IV · machine', 'Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman', 'static, cuts 0.3 s, 5.2 s'),
 'P032': (['industrial valley', 'steel truss bridge', 'rooftops', 'haze'], 'Valley Town, 1940 · river valley', 'a steel bridge across a misted valley above rooftops; nothing moves but the haze', 'slow pan, low contrast'),
 'P033': (['The Eelman', 'house with porch'], 'Part IV · machine -> porch', 'Eelman close; cut at 5.0 s to an engraved house with a porch among trees', 'static, one cut'),
 'P034': (['hands', 'metal rod', 'paper strip'], 'Science in Action: The Flow of Heat, 1956 · bench', 'two hands lift a paper strip off a metal rod and turn it to show a scorch line', 'static insert close-up'),
 'P035': (['house with porch', 'The Meteorite Vulture (small)', 'Number Thirteen (orange paper head, hook)'], 'Part IV · thirteen', 'the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind', 'static, one cut'),
 'P036': (['figure foreground (shoulder)', 'boy at desk', 'classroom desks'], 'Act Your Age, 1949 · classroom', 'a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing', 'reframe from foreground shoulder to seated boy'),
 'P037': (['Number Thirteen', 'The Meteorite Vulture'], 'Part IV · thirteen', 'Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line', 'static, one cut'),
 'P038': (['young man in dark coat', 'boy in white shirt', 'stairs'], "Dating: Do's and Don'ts, 1949 · hallway (colour)", 'the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot', 'camera follows right; registration lost to movement'),
 'P039': (['The Eelman', 'rig', 'The Meteorite Vulture', 'road strip'], 'Part IV · aftermath', 'Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip', 'static, cuts 1.4 s, 4.0 s'),
 'P040': (['Linotype magazine', 'brass matrix channels'], 'Typesetting: Linotype, 1960 · machine detail', 'the vertical channels of the matrix magazine; mechanism moves behind them', 'static close-up'),
 'P041': (['eelMobile bus', 'The Eelman', 'The Meteorite Vulture', 'date board 2007'], 'Part V · bus: the hill', 'the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it', 'static, three cuts'),
 'P042': (['two women', 'two men', 'bowling shoes'], "Let's Go Bowling, 1955 · bowling-alley lounge", 'four people sit in a row bent over, changing shoes', 'static wide'),
 'P043': (['The Meteorite Vulture', 'date board 2012', 'framed inner screen: marching band and troops'], 'Part V · bateman: the steel cinema', 'the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens', 'static, cuts 0.7 s, 2.4 s'),
 'P044': (['TOWN HALL MEETING TONIGHT sign', 'city silhouettes', 'crowd mural'], 'Man of Action, 1955 · animated (colour)', 'the sign card; cut to stylised city silhouettes; cut to a painted crowd', 'animated cards, cuts'),
 'P045': (['end card'], 'end card', 'cream card listing the films used', 'locked frame, no motion'),
}
NAMES = {'V': 'The Meteorite Vulture', 'E': 'The Eelman', 'D': 'The Super Dogmatizer'}
PARTS = ['Prologue', 'Part I', 'Part II', 'Part III', 'Part IV', 'Part V']

def tc(f):
    f += 60 * 60 * FPS; s, fr = divmod(f, FPS); m, s = divmod(s, 60); h, m = divmod(m, 60)
    return f'{h:02d}:{m:02d}:{s:02d}:{fr:02d}'

def cam(p, m):
    if p['kind'] == 'card': return 'locked frame'
    if m['corr'] < .4: drift = 'registration lost (high subject or camera motion)'
    elif abs(m['pan_px']) < 20 and abs(m['tilt_px']) < 20: drift = 'no measurable drift'
    else: drift = f"measured drift x{m['pan_px']:+d} y{m['tilt_px']:+d} px (240 px frame)"
    return f"{OBS[p['patch_id']][3]}; {drift}"

def light(p, m):
    key = 'low-key' if m['lum'] < 80 else 'high-key' if m['lum'] > 140 else 'mid-key'
    if p['kind'] == 'animation': tone = 'sepia engraving collage'
    elif p['kind'] == 'card': tone = 'cream card'
    else: tone = 'colour' if m['sat'] > 10 else 'black-and-white'
    return f"{tone}, {key} (luma {m['lum']}, contrast {m['con']})"

def sound(p):
    if p['kind'] == 'animation':
        return (f"road bed (low-passed river hum); found voice enters {p['voice_at']:.2f} s, {p['voice_s']:.2f} s long, in room reverb, "
                f"{'panned left' if p['who'] == 'V' else 'panned right' if p['who'] == 'E' else 'centre'}; projector-gate ticks in the last 0.4 s")
    if p['kind'] == 'archive':
        return f"source production sound only; the same sentence at {p['voice_at']:.2f} s for {p['voice_s']:.2f} s"
    return 'bell chord' if p['patch_id'] == 'P000' else 'Eelman glide, then silence'

def trigger(p, prev):
    if prev is None: return 'head of programme'
    if p['kind'] == 'archive': return 'location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound'
    if p['kind'] == 'animation' and prev['kind'] == 'archive':
        return 'location change: hard cut from source footage back into the collage world; new line, new speaker' + (' and new part' if prev['part'] != p['part'] else '')
    return 'location change: card to collage world' if p['kind'] == 'animation' else 'location change: footage to end card'

def main():
    C = json.load(open(os.path.join(H, 'found-cut.json'))); P = C['patches']; M = json.load(open(os.path.join(D, 'measure.json')))
    for p in P:
        p['tc_in'], p['tc_out'] = tc(p['rec_in']), tc(p['rec_out'])
        p['m'] = M[p['patch_id']]; p['ents'], p['place'], p['act'], _ = OBS[p['patch_id']]
    lines = [p for p in P if p['kind'] == 'animation']
    arch = {p['line']: p for p in P if p['kind'] == 'archive'}
    units = []
    for k in sorted({p['part'] for p in lines}):
        units.append((f'U{k}', PARTS[k], [p for p in lines if p['part'] == k]))
    n_internal = sum(1 for p in P if p['m']['cuts_s'])

    # ---------------------------------------------------------------- O
    O = ['# Matrix O · Olog Structural Map', '', '## Brutal Structural Diagnosis',
         f"- The cut is a strict two-stroke engine: {len(lines)} lines, each played as a collage patch (the series' picture, a borrowed voice) then an archive patch (the voice's own film, the same words again). Every pressure shift is a location swap; nothing else moves the structure.",
         f"- Patch law is breached by the sources, not the cut: {n_internal} of {len(P)} patches carry internal cuts. The collage patches inherit the series' shot/reverse coverage (vulture close / Eelman close / wide every 1.4-2 s); splitting them would make 1-3 s patches under the 6 s floor, so each is held as one patch and its cuts are logged.",
         '- The voice is the only continuous entity across every pair. Picture never carries the handoff; sound does: the found sentence leaves the collage and is heard again at home one patch (6-8 s) later. Remove the subtitle and the A->B link is carried by the repeated words alone.',
         f"- Speaker identity is unstable by design: every line draws a different film, so a character changes voice on every line (the Eelman {sum(p['who'] == 'E' for p in lines)} voices, the Vulture {sum(p['who'] == 'V' for p in lines)}, the Dogmatizer {sum(p['who'] == 'D' for p in lines)}). Character continuity rests on the subtitle and the series picture, not on the voice.",
         '- The archive patches answer by meaning, not by action: only P018 (boys running, for "There it runs.") shows the action of its line; elsewhere a hare bolts for "Always on the line" and a family dines for "Allow me". Any reconstruction that matches action to line is rebuilding a cut that does not exist.',
         f"- Archive windows overrun their source shot: measured cuts inside {', '.join(p['patch_id'] for p in arch.values() if p['m']['cuts_s'])}, plus P010 and P020 by eye (soft transitions the detector misses). The source clips are single shots shorter than the 6 s floor plus lead; the window runs into the neighbouring shot.",
         '', '## Olog Map',
         '<The Found Cut> [is a] <diegetic field: the series yard and hill, opened onto the archive>',
         '<diegetic field> [contains] <location: the collage world (yard, hill, road, rig, porch, steel cinema)>',
         f"<diegetic field> [contains] <location: the source films ({len({a['title'] for a in arch.values()})} films, {min(a['year'] for a in arch.values())}-{max(a['year'] for a in arch.values())})>",
         '<entity: The Meteorite Vulture> [sits on] <pole or line, upper frame>',
         '<entity: The Eelman> [lies at / rides on] <pole foot, throne, bus>',
         '<entity: the found voice> [crosses] <threshold: the hard cut between collage and source>',
         '<threshold: hard cut> [is marked by] <sound state: projector-gate ticks, last 0.4 s of every collage patch>',
         '<action vector: the line> [travels] <collage patch -> archive patch>',
         '<obstacle: shot length of the source clips> [forces] <archive windows to overrun their shot>',
         "<obstacle: the series' own coverage> [forces] <internal cuts inside collage patches>",
         '<camera relation: collage patches> [is] <mostly static frames with inherited cuts; P001 pushes in>',
         '<camera relation: archive patches> [ranges] <static insert -> fairground ride with registration lost>',
         f"<light state: collage> [is] <sepia mid-key, luma {min(p['m']['lum'] for p in lines)}-{max(p['m']['lum'] for p in lines)}>",
         '<light state: archive> [is] <black-and-white low to mid key; colour in P004, P038, P044>',
         '<sound state: collage patch> [is] <road bed + borrowed voice in room reverb>',
         '<sound state: archive patch> [is] <source production sound, unaltered>',
         '<beat> [is] <one line: collage patch + archive patch>',
         f'<macro unit> [is] <one series part: {", ".join(u[1] for u in units)}>',
         f"<patch> [has duration] <{min((p['rec_out'] - p['rec_in']) / FPS for p in P):.2f}-{max((p['rec_out'] - p['rec_in']) / FPS for p in P):.2f} s>",
         '<patch trigger> [is always] <location change + sound-field swap>',
         '<pressure shift> [is] <character speaks in borrowed voice -> voice reclaimed by its own film>',
         '<reconstruction prompt> [must keep] <the repeated sentence across the pair>',
         '<conform mapping> [is held in] <found-cut.json: rec_in/rec_out frames, source file, t_in/t_out>',
         '', '## Structural Consequences',
         '- Segmentation: macro unit = series part (5 units plus head and tail cards); beat = one line (alternating syntagma, collage/archive); patch = one side of the alternation.',
         f"- Primary patch trigger: location change with sound-field swap at every boundary ({len(P) - 1} of {len(P) - 1} boundaries). Secondary triggers inside patches are logged, not cut on: inherited shot changes (collage) and shot overrun (archive).",
         '- The pressure curve is flat by construction: every beat resolves the same way (the voice goes home). Escalation, if wanted, must come from ordering by carry score or by archive light/motion, not from the beats themselves.']
    open(os.path.join(D, 'O.md'), 'w').write('\n'.join(O) + '\n')

    # ---------------------------------------------------------------- A (YAML, written by hand: no dependency)
    q = lambda s: '"' + str(s).replace('\\', '\\\\').replace('"', '\\"') + '"'
    A = ['title: "The Found Cut"',
         f'seed: {q("Collage animals on a hill speak in borrowed archival voices; each line cuts to the 1940-1960 film the voice was taken from, which says it again.")}',
         'diegesis:', f'  premise: {q("A yard, hill and road built of engravings; a vulture and an eel-man speak lines; each spoken sentence is a real archival sentence whose source footage follows it.")}',
         '  world_rules:', '    - "Every line is heard twice: in the collage, then in its source film."',
         '    - "Collage sound is a road bed plus the borrowed voice; archive sound is untouched source sound."',
         '    - "A hard cut on projector-gate ticks is the only door between the two worlds."',
         '  core_entities: [' + ', '.join(q(x) for x in ['The Meteorite Vulture', 'The Eelman', 'The Super Dogmatizer', 'Number Thirteen', 'the found voice']) + ']',
         '  core_locations: [' + ', '.join(q(x) for x in ['the yard (Part II)', 'the hill (Parts III-V)', 'the road of iron covers', 'the Superstructure rig', 'the porch', 'the steel cinema', 'the source films']) + ']',
         'macro_structure:', '  - unit_id: "U_HEAD"', '    kind: "sequence"', '    function: "title card states the method"']
    for uid, name, ps in units:
        A += [f'  - unit_id: "{uid}"', '    kind: "sequence"', f'    function: {q(f"{name}: {len(ps)} line{"s" if len(ps) > 1 else ""} leave{"" if len(ps) > 1 else "s"} the collage and return{"" if len(ps) > 1 else "s"} to {"their sources" if len(ps) > 1 else "its source"}")}']
    A += ['  - unit_id: "U_TAIL"', '    kind: "sequence"', '    function: "end card lists the source films"', 'beat_structure:']
    for p in lines:
        b = arch[p['line']]
        A += [f'  - beat_id: "B{p["line"]}"', f'    parent_unit: "U{p["part"]}"', '    syntagma_type: "alternating"',
              f'    pressure_shift: {q(f"{NAMES.get(p["who"], p["who"])} says {p["say"]!r} in a borrowed voice -> {b["title"]} ({b["year"]}) says {b["said"]!r} at home")}']
    A.append('patch_timeline:')
    prev = None
    for p in P:
        m = p['m']
        seed = (f"{p['place']}. {p['act']}. Camera: {OBS[p['patch_id']][3]}. Light: {light(p, m)}. Sound: {sound(p)}."
                + (f" Subtitle: {p['say']!r}." if p['kind'] == 'animation' else f" Subtitle: {p['said']!r} / answers {p['say']!r}." if p['kind'] == 'archive' else ''))
        A += [f'  - patch_id: "{p["patch_id"]}"', f'    start_time: "{p["tc_in"]}"', f'    end_time: "{p["tc_out"]}"', f'    location: {q(p["place"])}',
              '    entities_present: [' + ', '.join(q(e) for e in p['ents']) + ']', f'    action_summary: {q(p["act"])}',
              f'    camera_relation: {q(cam(p, m))}', f'    light_sound_state: {q(light(p, m) + "; " + sound(p))}',
              f'    patch_trigger: {q(trigger(p, prev))}', f'    rehydration_seed: {q(seed)}']
        if m['cuts_s']: A.append(f'    internal_cuts_s: [{", ".join(str(x) for x in m["cuts_s"])}]')
        prev = p
    open(os.path.join(D, 'A.yaml'), 'w').write('\n'.join(A) + '\n')

    # ---------------------------------------------------------------- B
    B = ['# Diegesis', 'A yard, hill and road built from engravings (the series). A vulture and an eel-man speak; each sentence is spoken by a real '
         'archival voice, then the cut drops into the 1940-1960 film that voice came from and the sentence is heard again in place.', '', '# Macro Structure']
    by = {p['patch_id']: p for p in P}
    B += ['## U_HEAD', f"#### P000 - {by['P000']['tc_in']}", '- **Action**: title card.', '- **Camera/Environment**: locked frame; bell chord.', '- **Pressure Shift**: none -> the method is stated.', '- **Seed**: cream card, serif title "The Found Cut", line and film counts.', '']
    for uid, name, ps in units:
        B.append(f'## {uid} · {name}')
        for p in ps:
            b = arch[p['line']]
            B.append(f"### B{p['line']} · {NAMES.get(p['who'], p['who'])}: {p['say']!r}")
            for x in (p, b):
                B += [f"#### {x['patch_id']} - {x['tc_in']}-{x['tc_out']}", f"- **Action**: {x['act']}.",
                      f"- **Camera/Environment**: {cam(x, x['m'])}; {light(x, x['m'])}; {sound(x)}.",
                      f"- **Pressure Shift**: " + (f"line enters the collage in a borrowed voice -> gate ticks pull it toward its source" if x['kind'] == 'animation'
                                                   else f"the same words in their own room ({x['title']}, {x['year']}) -> the line is closed; next line opens"),
                      f"- **Seed**: {x['place']}; {', '.join(x['ents'])}; {x['act']}."]
            B.append('')
    B += ['## U_TAIL', f"#### {P[-1]['patch_id']} - {P[-1]['tc_in']}", '- **Action**: end card, the films listed.', '- **Camera/Environment**: locked frame; Eelman glide.', '- **Pressure Shift**: the sources are named -> end.', '- **Seed**: cream card, list of titles and years.']
    open(os.path.join(D, 'B.md'), 'w').write('\n'.join(B) + '\n')

    # ---------------------------------------------------------------- E
    def first_mid_last(who):
        ps = [p for p in lines if p['who'] == who]; return ps[0], ps[len(ps) // 2], ps[-1]
    E = {'Scene_Blueprint': {}}
    for who in ('V', 'E'):
        a, b, c = first_mid_last(who); n = sum(1 for p in lines if p['who'] == who)
        st = lambda p, role, why: dict(who=role, what=f"says {p['say']!r} ({p['patch_id']}); the voice is then heard at home in {arch[p['line']]['title']} ({arch[p['line']]['year']}, {arch[p['line']]['patch_id']})",
                                      when=f"{p['tc_in']}-{arch[p['line']]['tc_out']}, {PARTS[p['part']]}", where=p['place'], why=why,
                                      how=f"{OBS[p['patch_id']][3]}; borrowed voice at {p['voice_at']:.2f} s, {'left' if who == 'V' else 'right'} of centre; then {OBS[arch[p['line']]['patch_id']][3]}")
        nm = NAMES[who]
        E['Scene_Blueprint'][nm] = {
            'Previous_Scene': st(a, f'{nm}, first heard ({n} lines in all, each in a different archival voice)', 'enters the cut on its first line; nothing in frame opposes it'),
            'Current_Scene': st(b, f'{nm}, midway', 'keeps the line against a changed voice; the subtitle is the only constant'),
            'Update_Scene': st(c, f'{nm}, last heard', 'last line before the end card; the cut stops, not the character')}
    d = [p for p in lines if p['who'] == 'D']
    if d:
        E['Scene_Blueprint']['The Super Dogmatizer'] = {
            k: dict(who='The Super Dogmatizer, voiced from the archive', what=f"says {p['say']!r}", when=f"{p['tc_in']}, {PARTS[p['part']]}", where=p['place'],
                    why='a machine voice placed on the line it broadcasts', how=OBS[p['patch_id']][3]) for k, p in zip(('Previous_Scene', 'Current_Scene', 'Update_Scene'), (d[0], d[0], d[-1]))}
    fv = [arch[p['line']] for p in lines]
    E['Scene_Blueprint']['The found voice'] = {
        'Previous_Scene': dict(who='an archival speaker inside the collage', what=f"speaks {fv[0]['said']!r} for the {NAMES.get(lines[0]['who'])}", when=lines[0]['tc_in'], where=lines[0]['place'],
                               why='placed there by meaning match (carry %.2f)' % lines[0]['carry'], how='room reverb, road bed beneath, gate ticks at exit'),
        'Current_Scene': dict(who='the same speaker at home', what=f"says it again in {fv[0]['title']} ({fv[0]['year']})", when=fv[0]['tc_in'], where=fv[0]['place'],
                              why='hard cut on the gate ticks', how='source production sound, untouched'),
        'Update_Scene': dict(who='the next speaker', what=f"a new voice takes the next line: {lines[1]['say']!r}", when=lines[1]['tc_in'], where=lines[1]['place'],
                             why='every line draws a new voice; no speaker is used twice', how='hard cut back into the collage')}
    json.dump(E, open(os.path.join(D, 'E.json'), 'w'), indent=1, ensure_ascii=False)

    # ---------------------------------------------------------------- F
    F = ['# Matrix F · Patch Reforge Stack', '']
    for p in P:
        m = p['m']; ents = ', '.join(p['ents']) or 'no figures'; dur = (p['rec_out'] - p['rec_in']) / FPS
        line = (f"subtitle {p['say']!r}" if p['kind'] == 'animation' else f"subtitle {p['said']!r}, under it 'answers: {p['say']}'" if p['kind'] == 'archive' else 'card text only')
        cuts = f"internal cuts at {', '.join(f'{x:.2f} s' for x in m['cuts_s'])}" if m['cuts_s'] else 'no internal cut'
        base = f"{p['place']}: {p['act']}."
        F += [f"## {p['patch_id']} — {p['tc_in']} to {p['tc_out']}",
              f"- **Patch Event**: {p['act']} ({dur:.2f} s).",
              f"- **Base Patch Prompt**: {base}",
              f"- **Clarified Prompt**: {dur:.2f} s. Entities: {ents}. {p['act']}. {cuts}. {line}.",
              f"- **Cinematic Prompt**: {OBS[p['patch_id']][3]}; {light(p, m)}; " + ('flat paper planes, engraved hatching, no depth of field, no grain beyond the paper' if p['kind'] == 'animation' else 'native film grain and gate weave of the source, 4:3 pillarboxed in 16:9' if p['kind'] == 'archive' else 'flat cream, serif type') + '.',
              f"- **Director Prompt**: " + (f"hold the {ents.split(',')[0]} as the frame's anchor; the borrowed voice lands at {p['voice_at']:.2f} s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks." if p['kind'] == 'animation'
                                           else f"start {p['voice_at']:.2f} s before the sentence so the room is established; the sentence ({p['voice_s']:.2f} s) is the patch's centre; let the source's own action continue past it." if p['kind'] == 'archive' else 'hold; let the sound carry.'),
              f"- **Stress-Test Prompt**: exactly {int(p['rec_out'] - p['rec_in'])} frames at 24 fps; {cuts}; luma {m['lum']}±10, contrast {m['con']}±10; " + ('no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; ' if p['kind'] == 'animation' else 'source picture and sound unaltered, not regraded, not stabilised; ' if p['kind'] == 'archive' else '') + 'patch must stay inside 6-12 s.',
              f"- **Master Patch Prompt**: {base} {OBS[p['patch_id']][3]}; {light(p, m)}; {sound(p)}; {cuts}; {line}; {dur:.2f} s, {p['tc_in']}-{p['tc_out']}.", '']
    open(os.path.join(D, 'F.md'), 'w').write('\n'.join(F))

    allm = ['# CUTBASTARD-1 · THE FOUND CUT', '', 'CUTBASTARD-1 ONLINE. PATCH CARVING ACTIVE. O, A, B, E, F LIVE. C AND D LOCKED.', '',
            f"Film: found-cut.mp4 · {C['duration']} s · {C['frames']} frames at 24 fps · {len(P)} patches · programme starts 01:00:00:00.", '']
    for name, f, fence in (('Matrix O', 'O.md', None), ('Matrix A', 'A.yaml', 'yaml'), ('Matrix B', 'B.md', None), ('Matrix E', 'E.json', 'json'), ('Matrix F', 'F.md', None)):
        body = open(os.path.join(D, f)).read()
        allm += ['---', '', f'# {name}', ''] + ([f'```{fence}', body.rstrip(), '```'] if fence else [body.replace('# Matrix O · Olog Structural Map', '').replace('# Matrix F · Patch Reforge Stack', '')]) + ['']
    open(os.path.join(D, 'CUTBASTARD.md'), 'w').write('\n'.join(allm))
    print('wrote', [f for f in os.listdir(D)])

if __name__ == '__main__':
    main()
