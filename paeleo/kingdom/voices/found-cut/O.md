# Matrix O · Olog Structural Map

## Brutal Structural Diagnosis
- The cut is a strict two-stroke engine: 22 lines, each played as a collage patch (the series' picture, a borrowed voice) then an archive patch (the voice's own film, the same words again). Every pressure shift is a location swap; nothing else moves the structure.
- Patch law holds: 46 patches, each one unbroken shot (verified on the delivered film: no cut inside any patch), 6.00-10.00 s. The series cuts its dialogue every 1.5-4 s, so no collage patch sits on its line's own shot: each takes the nearest unbroken shot of 6 s or more that holds the speaker or the line's place. Picture and line are neighbours, not synchronous.
- The voice is the only continuous entity across every pair. Picture never carries the handoff; sound does: the found sentence leaves the collage and is heard again at home one patch (6-10 s) later. Remove the subtitle and the A->B link is carried by the repeated words alone.
- Speaker identity is unstable by design: every line draws a different film, so a character changes voice on every line (the Eelman 11 voices, the Vulture 9, the Dogmatizer 2). Character continuity rests on the subtitle and the series picture, not on the voice.
- The archive patches answer by meaning, not by action: only P018 (boys running, for "There it runs.") shows the action of its line; elsewhere a hare bolts for "Always on the line" and a family dines for "Allow me". Any reconstruction that matches action to line is rebuilding a cut that does not exist.
- The archive is cut tighter than the law: 4 sentences live in shots under 6 s (P014 2.7 s, P026 1.8 s, P028 and P006 under 6 s) and one voice runs over its source's cut (P032). The picture never leaves the sentence's shot: it holds a first or last frame while the source sound runs on (5 holds of 1 s or more). The holds are the scar of the floor.
- 15 patches carry an in-shot trigger the law would cut on (an entry, an exit, a light or date change). Each is logged in Matrix A (held_triggers), not split: a split would fall under the 6 s floor.

## Olog Map
<The Found Cut> [is a] <diegetic field: the series yard and hill, opened onto the archive>
<diegetic field> [contains] <location: the collage world (yard, hill, road, rig, porch, steel cinema)>
<diegetic field> [contains] <location: the source films (22 films, 1940-1960)>
<entity: The Meteorite Vulture> [sits on] <pole or line, upper frame>
<entity: The Eelman> [lies at / rides on] <pole foot, throne, bus>
<entity: the found voice> [crosses] <threshold: the hard cut between collage and source>
<threshold: hard cut> [is marked by] <sound state: projector-gate ticks, last 0.4 s of every collage patch>
<action vector: the line> [travels] <collage patch -> archive patch>
<obstacle: source shots under 6 s> [forces] <held first/last frames inside archive patches>
<obstacle: the series' own coverage (1.5-4 s shots)> [forces] <collage patches onto neighbouring long shots>
<camera relation: collage patches> [is] <static wide, one shot each; P001 pushes in>
<camera relation: archive patches> [ranges] <static insert -> fairground ride with registration lost>
<light state: collage> [is] <sepia mid-key, luma 82-168>
<light state: archive> [is] <black-and-white low to mid key; colour in P004, P038, P044>
<sound state: collage patch> [is] <road bed + borrowed voice in room reverb>
<sound state: archive patch> [is] <source production sound, unaltered>
<beat> [is] <one line: collage patch + archive patch>
<macro unit> [is] <one series part: Prologue, Part II, Part III, Part IV, Part V>
<patch> [has duration] <6.00-10.00 s>
<patch trigger> [is always] <location change + sound-field swap>
<pressure shift> [is] <character speaks in borrowed voice -> voice reclaimed by its own film>
<reconstruction prompt> [must keep] <the repeated sentence across the pair>
<conform mapping> [is held in] <found-cut.json: rec_in/rec_out frames, source file, t_in/t_out>

## Structural Consequences
- Segmentation: macro unit = series part (5 units plus head and tail cards); beat = one line (alternating syntagma, collage/archive); patch = one side of the alternation.
- Primary patch trigger: location change with sound-field swap at every boundary (45 of 45 boundaries). Secondary triggers inside a shot (entries, exits, light and date changes) are logged as held_triggers, never cut on: every split would fall under the 6 s floor.
- The pressure curve is flat by construction: every beat resolves the same way (the voice goes home). Escalation, if wanted, must come from ordering by carry score or by archive light/motion, not from the beats themselves.
