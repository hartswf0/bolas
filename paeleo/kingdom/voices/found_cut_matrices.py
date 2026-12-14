#!/usr/bin/env python3
"""CUTBASTARD-1 carving of THE FOUND CUT (found-cut.mp4): matrices O, A, B, E, F (C and D locked: not requested).
Sources: found-cut.json (patch list, record in/out, source in/out, voice placement), found-cut/measure.json (per patch,
measured on the delivered film: image drift by phase correlation, luminance, contrast, saturation, change flags),
and OBS below: what each patch shows, read off its first, middle and last frames. Nothing else is claimed.
Writes found-cut/O.md, A.yaml, B.md, E.json, F.md and CUTBASTARD.md (all five, in order).
usage: python3 found_cut_matrices.py"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, 'found-cut')
FPS = 24

# patch: (entities, place, observable action, camera as seen) — read off the final film, first/middle/last frames
OBS = {
 'P000': ([], 'title card', 'cream card, set text: series name, "The Found Cut", count of lines and films', 'locked frame, no motion'),
 'P001': (['survey sheet', 'brass telescope on tripod', 'pen nib'], 'Prologue · sheet: grey ground', 'a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it', 'slow push-in with upward drift'),
 'P002': (['older man in apron (standing)', 'young man (seated, writing)', 'oil lamp'], 'Singing Wires, 1951 · farmhouse room at night', 'the standing man leans over the seated one, who writes under the lamp', 'static medium-wide, lamp-lit'),
 'P003': (['The Meteorite Vulture', 'The Eelman', 'pole', 'framed plate'], 'Part II · meeting: the yard at dawn', 'the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left', 'static wide'),
 'P004': (['man', 'woman', 'three children', 'dining table'], 'Wheels of Progress, 1950 · dining room (colour)', 'a family of five at a white-clothed table; the man at left reaches across to the plates', 'static wide'),
 'P005': (['The Meteorite Vulture', 'The Eelman', 'pole', 'framed plate'], 'Part II · meeting: second set-up', 'the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame', 'static wide'),
 'P006': (['young man'], 'Going Steady?, 1951 · living room, patterned wallpaper', 'the young man in medium close-up speaks, eyes down, then turns his head screen left', 'static medium close-up'),
 'P007': (['The Meteorite Vulture', 'poles', 'road of cars', 'The Eelman (at frame foot)'], 'Part II · boundary: the yard', 'the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line', 'static wide'),
 'P008': (['Ferris-wheel cars', 'riders', 'sky', 'treetops'], 'A Day at the Fair, 1947 · fairground', 'riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past', 'camera on the ride; registration lost'),
 'P009': (['The Meteorite Vulture', 'poles', 'stone wall with iron faces'], 'Part II · boundary: the wall rises', 'the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles', 'static wide; accumulative build'),
 'P010': (['boy in cap', 'street traffic'], 'A Place to Live, 1948 · city street', 'a boy in a cap in close-up, head down, then looking up; vehicles pass behind him', 'static close-up; held first frame 1.29 s'),
 'P011': (['The Eelman', 'throne (Gothic chair)', 'wire to the pole'], 'Part II · kingdom: the yard at dusk', 'the Eelman sits in the throne facing right, the wire rising from it to upper right', 'static wide'),
 'P012': (['woman in apron', 'window curtains', 'mantel clock'], 'Machine: Master or Slave?, 1941 · parlour', 'the woman turns from profile to the lens and raises a hand to her chin, listening', 'static medium shot'),
 'P013': (['The Meteorite Vulture', 'vultures on poles', 'stone wall with iron faces'], 'Part II · boundary: one vulture on every pole', 'the Vulture large at left; vultures settle on the poles above the wall, one by one', 'static wide; accumulative arrivals'),
 'P014': (['twin-engine aircraft', 'cloud'], 'Electronics at Work, 1943 · open sky', 'an aircraft banks away across grey cloud and shrinks; the last frame holds', 'camera follows the aircraft; held last frame 3.38 s'),
 'P015': (['The Eelman', 'throne', 'wire to the pole'], 'Part II · kingdom: after the answer', 'the Eelman in the throne, head turned up the wire', 'static wide'),
 'P016': (['teenage boy', 'banister', 'second boy (striped shirt)'], 'What to Do on a Date, 1950 · hallway', 'the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him', 'static medium shot; entry frame right'),
 'P017': (['The Meteorite Vulture', 'The Eelman', 'posts', 'road of small cars'], 'Part III · dawn: the hill', 'vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge', 'static wide'),
 'P018': (['boys playing a field game', 'ball', 'trees'], 'Fun That Builds Good Health, 1950 · playing field', 'boys run and scramble across the grass; a ball rises at the end', 'camera pans with the play; registration lost to subject motion'),
 'P019': (['water tower', 'saw wheel', 'throne', 'road of cars'], 'Part III · machines: the hill', 'the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below', 'static wide'),
 'P020': (['woman (back to lens)', 'boy'], "Don't Be Afraid, 1953 · living room", 'the boy faces the woman and speaks, mouth wide on the last words', 'static over-the-shoulder'),
 'P021': (['water tower', 'saw wheel', 'engraved machine', 'hooks'], 'Part III · the held scene: the machines at work', 'the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road', 'static wide; accumulative machine event'),
 'P022': (['animated map', 'relay towers', 'link lines'], 'Speeding Speech, 1950 · animated chart', 'over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end', 'locked frame; fade toward dark'),
 'P023': (['The Meteorite Vulture', 'road of cars', 'one red car'], 'Part III · thirteen: the road', 'the vulture large at left on a post; a line of cars on the road, one painted red', 'static wide'),
 'P024': (['boy', 'man', 'woman', 'girl', 'dining table'], 'Good Eating Habits, 1951 · dining room', 'a boy walks from the stairs behind the table to the far side; the family is at dinner', 'camera follows the boy left to right'),
 'P025': (['switchboard of lamps', 'crossing wires', 'date board'], 'Part III · interlude: the switchboard', 'rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002', 'locked frame; light and date changes inside'),
 'P026': (['pine undergrowth', 'hare'], 'The Hare and the Tortoise, 1947 · woodland path', 'the path holds empty; the hare streaks through; the path holds empty again', 'static; held first frame 1.42 s, held last frame 3.17 s'),
 'P027': (['The Superstructure rig', 'The Meteorite Vulture', 'The Eelman', 'date board'], 'Part IV · building: the rig', 'the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000', 'static wide; date change inside'),
 'P028': (['man in suit', 'second man (back to lens)', 'desk', 'window blinds'], 'Working Together, 1951 · office', 'the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end', 'static over-the-shoulder; held first frame 1.38 s'),
 'P029': (['road of dated iron covers', 'The Meteorite Vulture', 'The Eelman', 'figures on the road'], 'Part IV · the Sewer Brick Road', 'covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left', 'static wide'),
 'P030': (['ant pupae', 'ants'], 'Ant City, 1949 · macro, inside a nest', 'ants move over and between a heap of pupae', 'static macro'),
 'P031': (['the rig (the Dogmatizer\'s house)', 'press', 'signal lamps', 'The Eelman'], 'Part IV · machine: the rig close', 'the rig close: booms, press, signal lamps; the Eelman on the line at left', 'static'),
 'P032': (['industrial valley', 'steel truss bridges', 'rooftops', 'haze'], 'Valley Town, 1940 · river valley at morning', 'bridges emerge through haze over rooftops; the last frame holds while the narration finishes', 'slow pan right; held last frame 1.33 s'),
 'P033': (['The Meteorite Vulture', 'The Eelman', 'road of cars'], 'Part IV · the river of cars', 'the vulture at left on a post; the Eelman on the line above; cars below', 'static wide'),
 'P034': (['hands', 'metal rod', 'paper strip'], 'Science in Action: The Flow of Heat, 1956 · bench', 'two hands lift a paper strip off a metal rod and turn it to show a scorch line', 'static insert close-up'),
 'P035': (['house with porch', 'Number Thirteen (small, on the porch)', 'The Meteorite Vulture (small)'], 'Part IV · thirteen: the porch', 'an engraved house among trees; a small figure sits on the porch; the vulture at lower left', 'static wide'),
 'P036': (['figure in foreground (shoulder)', 'boy at desk', 'classroom desks'], 'Act Your Age, 1949 · classroom', 'a shoulder passes out of frame right, uncovering a boy seated at a desk, writing', 'static; foreground wipe'),
 'P037': (['house with porch', 'Number Thirteen (small, on the porch)'], 'Part IV · thirteen: the porch, held', 'the same porch, the figure seated; nothing crosses frame', 'static wide'),
 'P038': (['young man in dark coat', 'boy in white shirt', 'stairs'], "Dating: Do's and Don'ts, 1949 · hallway (colour)", 'the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot', 'camera follows right; registration lost to movement'),
 'P039': (['car', 'driver', 'road'], 'Part IV · one car on the road', 'a single car with a figure inside drives right across the frame and leaves it', 'static wide; subject exits right'),
 'P040': (['Linotype magazine', 'brass matrix channels'], 'Typesetting: Linotype, 1960 · machine detail', 'the vertical channels of the matrix magazine; mechanism moves behind them', 'static close-up'),
 'P041': (['eelMobile bus', 'The Eelman', 'The Meteorite Vulture', 'date board 2007'], 'Part V · bus: the hill', 'the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above', 'static wide'),
 'P042': (['two women', 'two men', 'bowling shoes'], "Let's Go Bowling, 1955 · bowling-alley lounge", 'four people sit in a row bent over, changing shoes', 'static wide'),
 'P043': (['framed inner screen', 'marching band and troops'], 'Part V · bateman: the steel cinema', 'on the framed inner screen, a band and ranks march toward the lens', 'static frame-within-frame'),
 'P044': (['NEIGHBORHOOD GROUPS ASK CITY PLAN sign', 'TONIGHT sign', 'city silhouettes'], 'Man of Action, 1955 · animated (colour)', 'painted signs tumble through frame, then stylised city silhouettes', 'animated, no cut; registration lost to animation'),
 'P045': (['end card'], 'end card', 'cream card listing the films used', 'locked frame, no motion'),
}
# triggers inside a patch that the law would cut on, held because the split would fall under the 6 s floor (logged, not hidden)
EVENTS = {
 'P009': 'accumulative entry: the wall rises course by course across the patch',
 'P010': 'hold: first frame held 1.29 s (the sentence starts before its shot)',
 'P013': 'accumulative entry: vultures land on the poles one by one',
 'P014': 'hold: last frame held 3.38 s (the shot is 2.7 s, under the floor); source frame jump at 1.33 s',
 'P016': 'entry: a second boy enters frame right at about 6 s',
 'P021': 'entry: the engraved machine enters the sky and lowers hooks (the held scene\'s own event)',
 'P022': 'light: the image falls toward black in the last second',
 'P025': 'light and time: lamp rows light in turn; the board steps 1997 -> 2000 -> 2002',
 'P026': 'hold: first frame held 1.42 s and last frame 3.17 s (the shot is 1.8 s, under the floor); the hare crosses between',
 'P027': 'time: the date board turns 1999 -> 2000',
 'P028': 'hold: first frame held 1.38 s; entry: a figure crosses the foreground at the end',
 'P032': 'hold: last frame held 1.33 s (the narration runs over the source\'s cut)',
 'P036': 'exit: the foreground figure leaves frame right',
 'P038': 'entry: the boy in white enters left at about 3.5 s',
 'P039': 'exit: the car leaves frame right',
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
    

    # ---------------------------------------------------------------- O
    O = ['# Matrix O · Olog Structural Map', '', '## Brutal Structural Diagnosis',
         f"- The cut is a strict two-stroke engine: {len(lines)} lines, each played as a collage patch (the series' picture, a borrowed voice) then an archive patch (the voice's own film, the same words again). Every pressure shift is a location swap; nothing else moves the structure.",
         f"- Patch law holds: {len(P)} patches, each one unbroken shot (verified on the delivered film: no cut inside any patch), {min((p['rec_out'] - p['rec_in']) / FPS for p in P):.2f}-{max((p['rec_out'] - p['rec_in']) / FPS for p in P):.2f} s. The series cuts its dialogue every 1.5-4 s, so no collage patch sits on its line's own shot: each takes the nearest unbroken shot of 6 s or more that holds the speaker or the line's place. Picture and line are neighbours, not synchronous.",
         '- The voice is the only continuous entity across every pair. Picture never carries the handoff; sound does: the found sentence leaves the collage and is heard again at home one patch (6-10 s) later. Remove the subtitle and the A->B link is carried by the repeated words alone.',
         f"- Speaker identity is unstable by design: every line draws a different film, so a character changes voice on every line (the Eelman {sum(p['who'] == 'E' for p in lines)} voices, the Vulture {sum(p['who'] == 'V' for p in lines)}, the Dogmatizer {sum(p['who'] == 'D' for p in lines)}). Character continuity rests on the subtitle and the series picture, not on the voice.",
         '- The archive patches answer by meaning, not by action: only P018 (boys running, for "There it runs.") shows the action of its line; elsewhere a hare bolts for "Always on the line" and a family dines for "Allow me". Any reconstruction that matches action to line is rebuilding a cut that does not exist.',
         f"- The archive is cut tighter than the law: 4 sentences live in shots under 6 s (P014 2.7 s, P026 1.8 s, P028 and P006 under 6 s) and one voice runs over its source's cut (P032). The picture never leaves the sentence's shot: it holds a first or last frame while the source sound runs on ({sum(1 for p in P if (p.get('hold_head_s') or 0) + (p.get('hold_tail_s') or 0) >= 1)} holds of 1 s or more). The holds are the scar of the floor.",
         f"- {len(EVENTS)} patches carry an in-shot trigger the law would cut on (an entry, an exit, a light or date change). Each is logged in Matrix A (held_triggers), not split: a split would fall under the 6 s floor.",
         '', '## Olog Map',
         '<The Found Cut> [is a] <diegetic field: the series yard and hill, opened onto the archive>',
         '<diegetic field> [contains] <location: the collage world (yard, hill, road, rig, porch, steel cinema)>',
         f"<diegetic field> [contains] <location: the source films ({len({a['title'] for a in arch.values()})} films, {min(a['year'] for a in arch.values())}-{max(a['year'] for a in arch.values())})>",
         '<entity: The Meteorite Vulture> [sits on] <pole or line, upper frame>',
         '<entity: The Eelman> [lies at / rides on] <pole foot, throne, bus>',
         '<entity: the found voice> [crosses] <threshold: the hard cut between collage and source>',
         '<threshold: hard cut> [is marked by] <sound state: projector-gate ticks, last 0.4 s of every collage patch>',
         '<action vector: the line> [travels] <collage patch -> archive patch>',
         '<obstacle: source shots under 6 s> [forces] <held first/last frames inside archive patches>',
         "<obstacle: the series' own coverage (1.5-4 s shots)> [forces] <collage patches onto neighbouring long shots>",
         '<camera relation: collage patches> [is] <static wide, one shot each; P001 pushes in>',
         '<camera relation: archive patches> [ranges] <static insert -> fairground ride with registration lost>',
         f"<light state: collage> [is] <sepia mid-key, luma {min(p['m']['lum'] for p in lines)}-{max(p['m']['lum'] for p in lines)}>",
         f"<light state: archive> [is] <black-and-white low to mid key; colour in {', '.join(p['patch_id'] for p in arch.values() if p['m']['sat'] > 12)}>",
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
         f"- Primary patch trigger: location change with sound-field swap at every boundary ({len(P) - 1} of {len(P) - 1} boundaries). Secondary triggers inside a shot (entries, exits, light and date changes) are logged as held_triggers, never cut on: every split would fall under the 6 s floor.",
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
        if p['patch_id'] in EVENTS: A.append(f'    held_triggers: {q(EVENTS[p["patch_id"]])}')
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
        cuts = 'one unbroken shot' + (f"; held trigger: {EVENTS[p['patch_id']]}" if p['patch_id'] in EVENTS else '')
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
            f"Film: found-cut.mp4 · {C['duration']} s · {C['frames']} frames at 24 fps · {len(P)} patches, one unbroken shot each · programme starts 01:00:00:00.",
            "Master: found-cut-master.m4a · -16.9 LUFS integrated · -1.9 dBTP · found-voice recall (faster-whisper small.en, on each sentence's span): "
            + ', '.join(f'{k} {v}' for k, v in json.load(open(os.path.join(D, 'recall.json')))['recall'].items()) + '.',
            'Matrices C (EDL) and D (OTIO): locked, not requested. Conform data for both: found-cut.json (rec_in/rec_out, source file, t_in/t_out per patch).', '']
    for name, f, fence in (('Matrix O', 'O.md', None), ('Matrix A', 'A.yaml', 'yaml'), ('Matrix B', 'B.md', None), ('Matrix E', 'E.json', 'json'), ('Matrix F', 'F.md', None)):
        body = open(os.path.join(D, f)).read()
        allm += ['---', '', f'# {name}', ''] + ([f'```{fence}', body.rstrip(), '```'] if fence else [body.replace('# Matrix O · Olog Structural Map', '').replace('# Matrix F · Patch Reforge Stack', '')]) + ['']
    open(os.path.join(D, 'CUTBASTARD.md'), 'w').write('\n'.join(allm))
    print('wrote', [f for f in os.listdir(D)])

if __name__ == '__main__':
    main()
