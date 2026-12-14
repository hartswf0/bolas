# CUTBASTARD-1 · THE FOUND CUT

CUTBASTARD-1 ONLINE. PATCH CARVING ACTIVE. O, A, B, E, F LIVE. C AND D LOCKED.

Film: found-cut.mp4 · 348.042 s · 8353 frames at 24 fps · 46 patches, one unbroken shot each · programme starts 01:00:00:00.
Master: found-cut-master.m4a · -16.9 LUFS integrated · -1.9 dBTP · found-voice recall (faster-whisper small.en, on each sentence's span): animation 0.943, archive 0.965.
Matrices C (EDL) and D (OTIO): locked, not requested. Conform data for both: found-cut.json (rec_in/rec_out, source file, t_in/t_out per patch).

---

# Matrix O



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


---

# Matrix A

```yaml
title: "The Found Cut"
seed: "Collage animals on a hill speak in borrowed archival voices; each line cuts to the 1940-1960 film the voice was taken from, which says it again."
diegesis:
  premise: "A yard, hill and road built of engravings; a vulture and an eel-man speak lines; each spoken sentence is a real archival sentence whose source footage follows it."
  world_rules:
    - "Every line is heard twice: in the collage, then in its source film."
    - "Collage sound is a road bed plus the borrowed voice; archive sound is untouched source sound."
    - "A hard cut on projector-gate ticks is the only door between the two worlds."
  core_entities: ["The Meteorite Vulture", "The Eelman", "The Super Dogmatizer", "Number Thirteen", "the found voice"]
  core_locations: ["the yard (Part II)", "the hill (Parts III-V)", "the road of iron covers", "the Superstructure rig", "the porch", "the steel cinema", "the source films"]
macro_structure:
  - unit_id: "U_HEAD"
    kind: "sequence"
    function: "title card states the method"
  - unit_id: "U0"
    kind: "sequence"
    function: "Prologue: 1 line leaves the collage and returns to its source"
  - unit_id: "U2"
    kind: "sequence"
    function: "Part II: 7 lines leave the collage and return to their sources"
  - unit_id: "U3"
    kind: "sequence"
    function: "Part III: 5 lines leave the collage and return to their sources"
  - unit_id: "U4"
    kind: "sequence"
    function: "Part IV: 7 lines leave the collage and return to their sources"
  - unit_id: "U5"
    kind: "sequence"
    function: "Part V: 2 lines leave the collage and return to their sources"
  - unit_id: "U_TAIL"
    kind: "sequence"
    function: "end card lists the source films"
beat_structure:
  - beat_id: "B0.3.1"
    parent_unit: "U0"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'They wrote it down, in numbers.' in a borrowed voice -> Singing Wires (1951) says 'I had all the facts and figures down in black and white.' at home"
  - beat_id: "B2.1.1"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Allow me.' in a borrowed voice -> Wheels of Progress (1950) says \"Hey, that's for me.\" at home"
  - beat_id: "B2.2.0"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'I saw.' in a borrowed voice -> Going Steady? (1951) says 'Yes, I see.' at home"
  - beat_id: "B2.7.0"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Out of the sky!' in a borrowed voice -> Day At The Fair, A (1947) says 'Up, up, high in the air.' at home"
  - beat_id: "B2.12.1"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'Things come down.' in a borrowed voice -> Place to Live, A (1948) says 'A lot has to be torn down, but right now a lot has to be fixed too.' at home"
  - beat_id: "B2.29.0"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Somebody answered!' in a borrowed voice -> Machine : Master or Slave? (1941) says \"I've got an answer today.\" at home"
  - beat_id: "B2.30.0"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'Something did.' in a borrowed voice -> Electronics At Work (1943) says \"Here's what happened.\" at home"
  - beat_id: "B2.31.0"
    parent_unit: "U2"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'It said just what I said.' in a borrowed voice -> What to Do on a Date (1950) says 'You heard what I said.' at home"
  - beat_id: "B3.1.0"
    parent_unit: "U3"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'There it runs.' in a borrowed voice -> Fun That Builds Good Health, The (1950) says 'Look at them run.' at home"
  - beat_id: "B3.12.0"
    parent_unit: "U3"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Exactly!' in a borrowed voice -> Don't Be Afraid (1953) says \"But that's a good example of exactly what I mean.\" at home"
  - beat_id: "B3.14.2"
    parent_unit: "U3"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Exactly.' in a borrowed voice -> Speeding Speech (1950) says 'Just like that.' at home"
  - beat_id: "B3.27.1"
    parent_unit: "U3"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'A loose part.' in a borrowed voice -> Good Eating Habits (1951) says 'Or rather part of it.' at home"
  - beat_id: "B3.45.1"
    parent_unit: "U3"
    syntagma_type: "alternating"
    pressure_shift: "The Super Dogmatizer says 'Always on the line.' in a borrowed voice -> Hare and the Tortoise, The (1947) says 'Swiftly down toward the finish line.' at home"
  - beat_id: "B4.9.0"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Finished!' in a borrowed voice -> Working Together: A Case History in Labor-Management Cooperation (1951) says \"No, I guess that's all for today.\" at home"
  - beat_id: "B4.14.0"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'It keeps the road clean.' in a borrowed voice -> Ant City (1949) says 'They are street cleaners inside the city.' at home"
  - beat_id: "B4.26.1"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Super Dogmatizer says 'Good morning.' in a borrowed voice -> Valley Town (1940) says 'Fine morning, good times.' at home"
  - beat_id: "B4.30.0"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'We shall see.' in a borrowed voice -> Science in Action: The Flow of Heat (Part I) (1956) says \"Let's take the paper up and we see what happens.\" at home"
  - beat_id: "B4.33.2"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'He sits on his porch.' in a borrowed voice -> Act Your Age (1949) says 'He was sitting right there.' at home"
  - beat_id: "B4.35.0"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'An idea.' in a borrowed voice -> Dating: Do's and Don'ts (1949) says \"That's the general idea.\" at home"
  - beat_id: "B4.47.0"
    parent_unit: "U4"
    syntagma_type: "alternating"
    pressure_shift: "The Meteorite Vulture says 'Slower.' in a borrowed voice -> Typesetting: Linotype (Part I) (1960) says \"Now we'll see the whole operation in slow motion.\" at home"
  - beat_id: "B5.2.1"
    parent_unit: "U5"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Get on!' in a borrowed voice -> Let's Go Bowling (Part I) (1955) says \"Hey, let's get a move on.\" at home"
  - beat_id: "B5.51.2"
    parent_unit: "U5"
    syntagma_type: "alternating"
    pressure_shift: "The Eelman says 'Crowds.' in a borrowed voice -> Man of Action (1955) says 'More groups, more organizations joining in.' at home"
patch_timeline:
  - patch_id: "P000"
    start_time: "01:00:00:00"
    end_time: "01:00:08:00"
    location: "title card"
    entities_present: []
    action_summary: "cream card, set text: series name, \"The Found Cut\", count of lines and films"
    camera_relation: "locked frame"
    light_sound_state: "cream card, high-key (luma 227, contrast 21); bell chord"
    patch_trigger: "head of programme"
    rehydration_seed: "title card. cream card, set text: series name, \"The Found Cut\", count of lines and films. Camera: locked frame, no motion. Light: cream card, high-key (luma 227, contrast 21). Sound: bell chord."
  - patch_id: "P001"
    start_time: "01:00:08:00"
    end_time: "01:00:16:02"
    location: "Prologue · sheet: grey ground"
    entities_present: ["survey sheet", "brass telescope on tripod", "pen nib"]
    action_summary: "a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it"
    camera_relation: "slow push-in with upward drift; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 168, contrast 73); road bed (low-passed river hum); found voice enters 1.95 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: card to collage world"
    rehydration_seed: "Prologue · sheet: grey ground. a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. Camera: slow push-in with upward drift. Light: sepia engraving collage, high-key (luma 168, contrast 73). Sound: road bed (low-passed river hum); found voice enters 1.95 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'They wrote it down, in numbers.'."
  - patch_id: "P002"
    start_time: "01:00:16:02"
    end_time: "01:00:24:02"
    location: "Singing Wires, 1951 · farmhouse room at night"
    entities_present: ["older man in apron (standing)", "young man (seated, writing)", "oil lamp"]
    action_summary: "the standing man leans over the seated one, who writes under the lamp"
    camera_relation: "static medium-wide, lamp-lit; no measurable drift"
    light_sound_state: "black-and-white, low-key (luma 57, contrast 61); source production sound only; the same sentence at 4.88 s for 2.82 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Singing Wires, 1951 · farmhouse room at night. the standing man leans over the seated one, who writes under the lamp. Camera: static medium-wide, lamp-lit. Light: black-and-white, low-key (luma 57, contrast 61). Sound: source production sound only; the same sentence at 4.88 s for 2.82 s. Subtitle: 'I had all the facts and figures down in black and white.' / answers 'They wrote it down, in numbers.'."
  - patch_id: "P003"
    start_time: "01:00:24:02"
    end_time: "01:00:33:04"
    location: "Part II · meeting: the yard at dawn"
    entities_present: ["The Meteorite Vulture", "The Eelman", "pole", "framed plate"]
    action_summary: "the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 130, contrast 27); road bed (low-passed river hum); found voice enters 2.67 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part II · meeting: the yard at dawn. the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. Camera: static wide. Light: sepia engraving collage, mid-key (luma 130, contrast 27). Sound: road bed (low-passed river hum); found voice enters 2.67 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Allow me.'."
  - patch_id: "P004"
    start_time: "01:00:33:04"
    end_time: "01:00:41:04"
    location: "Wheels of Progress, 1950 · dining room (colour)"
    entities_present: ["man", "woman", "three children", "dining table"]
    action_summary: "a family of five at a white-clothed table; the man at left reaches across to the plates"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "colour, mid-key (luma 127, contrast 68); source production sound only; the same sentence at 0.45 s for 2.00 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Wheels of Progress, 1950 · dining room (colour). a family of five at a white-clothed table; the man at left reaches across to the plates. Camera: static wide. Light: colour, mid-key (luma 127, contrast 68). Sound: source production sound only; the same sentence at 0.45 s for 2.00 s. Subtitle: \"Hey, that's for me.\" / answers 'Allow me.'."
  - patch_id: "P005"
    start_time: "01:00:41:04"
    end_time: "01:00:50:14"
    location: "Part II · meeting: second set-up"
    entities_present: ["The Meteorite Vulture", "The Eelman", "pole", "framed plate"]
    action_summary: "the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 143, contrast 28); road bed (low-passed river hum); found voice enters 3.09 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · meeting: second set-up. the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame. Camera: static wide. Light: sepia engraving collage, high-key (luma 143, contrast 28). Sound: road bed (low-passed river hum); found voice enters 3.09 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'I saw.'."
  - patch_id: "P006"
    start_time: "01:00:50:14"
    end_time: "01:00:56:14"
    location: "Going Steady?, 1951 · living room, patterned wallpaper"
    entities_present: ["young man"]
    action_summary: "the young man in medium close-up speaks, eyes down, then turns his head screen left"
    camera_relation: "static medium close-up; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 137, contrast 51); source production sound only; the same sentence at 1.88 s for 1.30 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Going Steady?, 1951 · living room, patterned wallpaper. the young man in medium close-up speaks, eyes down, then turns his head screen left. Camera: static medium close-up. Light: black-and-white, mid-key (luma 137, contrast 51). Sound: source production sound only; the same sentence at 1.88 s for 1.30 s. Subtitle: 'Yes, I see.' / answers 'I saw.'."
  - patch_id: "P007"
    start_time: "01:00:56:14"
    end_time: "01:01:06:02"
    location: "Part II · boundary: the yard"
    entities_present: ["The Meteorite Vulture", "poles", "road of cars", "The Eelman (at frame foot)"]
    action_summary: "the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 148, contrast 35); road bed (low-passed river hum); found voice enters 2.83 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · boundary: the yard. the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line. Camera: static wide. Light: sepia engraving collage, high-key (luma 148, contrast 35). Sound: road bed (low-passed river hum); found voice enters 2.83 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Out of the sky!'."
  - patch_id: "P008"
    start_time: "01:01:06:02"
    end_time: "01:01:14:02"
    location: "A Day at the Fair, 1947 · fairground"
    entities_present: ["Ferris-wheel cars", "riders", "sky", "treetops"]
    action_summary: "riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past"
    camera_relation: "camera on the ride; registration lost; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 110, contrast 72); source production sound only; the same sentence at 0.68 s for 2.04 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "A Day at the Fair, 1947 · fairground. riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past. Camera: camera on the ride; registration lost. Light: black-and-white, mid-key (luma 110, contrast 72). Sound: source production sound only; the same sentence at 0.68 s for 2.04 s. Subtitle: 'Up, up, high in the air.' / answers 'Out of the sky!'."
  - patch_id: "P009"
    start_time: "01:01:14:02"
    end_time: "01:01:23:21"
    location: "Part II · boundary: the wall rises"
    entities_present: ["The Meteorite Vulture", "poles", "stone wall with iron faces"]
    action_summary: "the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles"
    camera_relation: "static wide; accumulative build; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 149, contrast 37); road bed (low-passed river hum); found voice enters 2.14 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · boundary: the wall rises. the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles. Camera: static wide; accumulative build. Light: sepia engraving collage, high-key (luma 149, contrast 37). Sound: road bed (low-passed river hum); found voice enters 2.14 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Things come down.'."
    held_triggers: "accumulative entry: the wall rises course by course across the patch"
  - patch_id: "P010"
    start_time: "01:01:23:21"
    end_time: "01:01:32:22"
    location: "A Place to Live, 1948 · city street"
    entities_present: ["boy in cap", "street traffic"]
    action_summary: "a boy in a cap in close-up, head down, then looking up; vehicles pass behind him"
    camera_relation: "static close-up; held first frame 1.29 s; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 124, contrast 48); source production sound only; the same sentence at 0.30 s for 4.04 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "A Place to Live, 1948 · city street. a boy in a cap in close-up, head down, then looking up; vehicles pass behind him. Camera: static close-up; held first frame 1.29 s. Light: black-and-white, mid-key (luma 124, contrast 48). Sound: source production sound only; the same sentence at 0.30 s for 4.04 s. Subtitle: 'A lot has to be torn down, but right now a lot has to be fixed too.' / answers 'Things come down.'."
    held_triggers: "hold: first frame held 1.29 s (the sentence starts before its shot)"
  - patch_id: "P011"
    start_time: "01:01:32:22"
    end_time: "01:01:39:12"
    location: "Part II · kingdom: the yard at dusk"
    entities_present: ["The Eelman", "throne (Gothic chair)", "wire to the pole"]
    action_summary: "the Eelman sits in the throne facing right, the wire rising from it to upper right"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 99, contrast 24); road bed (low-passed river hum); found voice enters 2.01 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · kingdom: the yard at dusk. the Eelman sits in the throne facing right, the wire rising from it to upper right. Camera: static wide. Light: sepia engraving collage, mid-key (luma 99, contrast 24). Sound: road bed (low-passed river hum); found voice enters 2.01 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Somebody answered!'."
  - patch_id: "P012"
    start_time: "01:01:39:12"
    end_time: "01:01:47:12"
    location: "Machine: Master or Slave?, 1941 · parlour"
    entities_present: ["woman in apron", "window curtains", "mantel clock"]
    action_summary: "the woman turns from profile to the lens and raises a hand to her chin, listening"
    camera_relation: "static medium shot; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, low-key (luma 71, contrast 46); source production sound only; the same sentence at 4.85 s for 1.15 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Machine: Master or Slave?, 1941 · parlour. the woman turns from profile to the lens and raises a hand to her chin, listening. Camera: static medium shot. Light: black-and-white, low-key (luma 71, contrast 46). Sound: source production sound only; the same sentence at 4.85 s for 1.15 s. Subtitle: \"I've got an answer today.\" / answers 'Somebody answered!'."
  - patch_id: "P013"
    start_time: "01:01:47:12"
    end_time: "01:01:56:10"
    location: "Part II · boundary: one vulture on every pole"
    entities_present: ["The Meteorite Vulture", "vultures on poles", "stone wall with iron faces"]
    action_summary: "the Vulture large at left; vultures settle on the poles above the wall, one by one"
    camera_relation: "static wide; accumulative arrivals; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 148, contrast 41); road bed (low-passed river hum); found voice enters 2.86 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · boundary: one vulture on every pole. the Vulture large at left; vultures settle on the poles above the wall, one by one. Camera: static wide; accumulative arrivals. Light: sepia engraving collage, high-key (luma 148, contrast 41). Sound: road bed (low-passed river hum); found voice enters 2.86 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Something did.'."
    held_triggers: "accumulative entry: vultures land on the poles one by one"
  - patch_id: "P014"
    start_time: "01:01:56:10"
    end_time: "01:02:02:10"
    location: "Electronics at Work, 1943 · open sky"
    entities_present: ["twin-engine aircraft", "cloud"]
    action_summary: "an aircraft banks away across grey cloud and shrinks; the last frame holds"
    camera_relation: "camera follows the aircraft; held last frame 3.38 s; measured drift x-31 y-2 px (240 px frame)"
    light_sound_state: "black-and-white, mid-key (luma 94, contrast 18); source production sound only; the same sentence at 0.29 s for 1.36 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Electronics at Work, 1943 · open sky. an aircraft banks away across grey cloud and shrinks; the last frame holds. Camera: camera follows the aircraft; held last frame 3.38 s. Light: black-and-white, mid-key (luma 94, contrast 18). Sound: source production sound only; the same sentence at 0.29 s for 1.36 s. Subtitle: \"Here's what happened.\" / answers 'Something did.'."
    held_triggers: "hold: last frame held 3.38 s (the shot is 2.7 s, under the floor); source frame jump at 1.33 s"
  - patch_id: "P015"
    start_time: "01:02:02:10"
    end_time: "01:02:09:00"
    location: "Part II · kingdom: after the answer"
    entities_present: ["The Eelman", "throne", "wire to the pole"]
    action_summary: "the Eelman in the throne, head turned up the wire"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 92, contrast 22); road bed (low-passed river hum); found voice enters 1.83 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · kingdom: after the answer. the Eelman in the throne, head turned up the wire. Camera: static wide. Light: sepia engraving collage, mid-key (luma 92, contrast 22). Sound: road bed (low-passed river hum); found voice enters 1.83 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'It said just what I said.'."
  - patch_id: "P016"
    start_time: "01:02:09:00"
    end_time: "01:02:17:00"
    location: "What to Do on a Date, 1950 · hallway"
    entities_present: ["teenage boy", "banister", "second boy (striped shirt)"]
    action_summary: "the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him"
    camera_relation: "static medium shot; entry frame right; no measurable drift"
    light_sound_state: "black-and-white, high-key (luma 152, contrast 54); source production sound only; the same sentence at 2.55 s for 1.61 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "What to Do on a Date, 1950 · hallway. the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him. Camera: static medium shot; entry frame right. Light: black-and-white, high-key (luma 152, contrast 54). Sound: source production sound only; the same sentence at 2.55 s for 1.61 s. Subtitle: 'You heard what I said.' / answers 'It said just what I said.'."
    held_triggers: "entry: a second boy enters frame right at about 6 s"
  - patch_id: "P017"
    start_time: "01:02:17:00"
    end_time: "01:02:24:17"
    location: "Part III · dawn: the hill"
    entities_present: ["The Meteorite Vulture", "The Eelman", "posts", "road of small cars"]
    action_summary: "vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 116, contrast 30); road bed (low-passed river hum); found voice enters 2.64 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part III · dawn: the hill. vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. Camera: static wide. Light: sepia engraving collage, mid-key (luma 116, contrast 30). Sound: road bed (low-passed river hum); found voice enters 2.64 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'There it runs.'."
  - patch_id: "P018"
    start_time: "01:02:24:17"
    end_time: "01:02:32:17"
    location: "Fun That Builds Good Health, 1950 · playing field"
    entities_present: ["boys playing a field game", "ball", "trees"]
    action_summary: "boys run and scramble across the grass; a ball rises at the end"
    camera_relation: "camera pans with the play; registration lost to subject motion; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 127, contrast 69); source production sound only; the same sentence at 2.92 s for 0.70 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Fun That Builds Good Health, 1950 · playing field. boys run and scramble across the grass; a ball rises at the end. Camera: camera pans with the play; registration lost to subject motion. Light: black-and-white, mid-key (luma 127, contrast 69). Sound: source production sound only; the same sentence at 2.92 s for 0.70 s. Subtitle: 'Look at them run.' / answers 'There it runs.'."
  - patch_id: "P019"
    start_time: "01:02:32:17"
    end_time: "01:02:39:17"
    location: "Part III · machines: the hill"
    entities_present: ["water tower", "saw wheel", "throne", "road of cars"]
    action_summary: "the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 147, contrast 34); road bed (low-passed river hum); found voice enters 1.70 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · machines: the hill. the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below. Camera: static wide. Light: sepia engraving collage, high-key (luma 147, contrast 34). Sound: road bed (low-passed river hum); found voice enters 1.70 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Exactly!'."
  - patch_id: "P020"
    start_time: "01:02:39:17"
    end_time: "01:02:47:17"
    location: "Don't Be Afraid, 1953 · living room"
    entities_present: ["woman (back to lens)", "boy"]
    action_summary: "the boy faces the woman and speaks, mouth wide on the last words"
    camera_relation: "static over-the-shoulder; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 88, contrast 45); source production sound only; the same sentence at 5.07 s for 2.34 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Don't Be Afraid, 1953 · living room. the boy faces the woman and speaks, mouth wide on the last words. Camera: static over-the-shoulder. Light: black-and-white, mid-key (luma 88, contrast 45). Sound: source production sound only; the same sentence at 5.07 s for 2.34 s. Subtitle: \"But that's a good example of exactly what I mean.\" / answers 'Exactly!'."
  - patch_id: "P021"
    start_time: "01:02:47:17"
    end_time: "01:02:57:15"
    location: "Part III · the held scene: the machines at work"
    entities_present: ["water tower", "saw wheel", "engraved machine", "hooks"]
    action_summary: "the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road"
    camera_relation: "static wide; accumulative machine event; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 144, contrast 36); road bed (low-passed river hum); found voice enters 3.49 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · the held scene: the machines at work. the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road. Camera: static wide; accumulative machine event. Light: sepia engraving collage, high-key (luma 144, contrast 36). Sound: road bed (low-passed river hum); found voice enters 3.49 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Exactly.'."
    held_triggers: "entry: the engraved machine enters the sky and lowers hooks (the held scene's own event)"
  - patch_id: "P022"
    start_time: "01:02:57:15"
    end_time: "01:03:05:15"
    location: "Speeding Speech, 1950 · animated chart"
    entities_present: ["animated map", "relay towers", "link lines"]
    action_summary: "over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end"
    camera_relation: "locked frame; fade toward dark; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 82, contrast 32); source production sound only; the same sentence at 2.88 s for 0.80 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Speeding Speech, 1950 · animated chart. over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end. Camera: locked frame; fade toward dark. Light: black-and-white, mid-key (luma 82, contrast 32). Sound: source production sound only; the same sentence at 2.88 s for 0.80 s. Subtitle: 'Just like that.' / answers 'Exactly.'."
    held_triggers: "light: the image falls toward black in the last second"
  - patch_id: "P023"
    start_time: "01:03:05:15"
    end_time: "01:03:12:22"
    location: "Part III · thirteen: the road"
    entities_present: ["The Meteorite Vulture", "road of cars", "one red car"]
    action_summary: "the vulture large at left on a post; a line of cars on the road, one painted red"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 141, contrast 37); road bed (low-passed river hum); found voice enters 2.18 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · thirteen: the road. the vulture large at left on a post; a line of cars on the road, one painted red. Camera: static wide. Light: sepia engraving collage, high-key (luma 141, contrast 37). Sound: road bed (low-passed river hum); found voice enters 2.18 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'A loose part.'."
  - patch_id: "P024"
    start_time: "01:03:12:22"
    end_time: "01:03:19:15"
    location: "Good Eating Habits, 1951 · dining room"
    entities_present: ["boy", "man", "woman", "girl", "dining table"]
    action_summary: "a boy walks from the stairs behind the table to the far side; the family is at dinner"
    camera_relation: "camera follows the boy left to right; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 103, contrast 50); source production sound only; the same sentence at 3.07 s for 1.44 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Good Eating Habits, 1951 · dining room. a boy walks from the stairs behind the table to the far side; the family is at dinner. Camera: camera follows the boy left to right. Light: black-and-white, mid-key (luma 103, contrast 50). Sound: source production sound only; the same sentence at 3.07 s for 1.44 s. Subtitle: 'Or rather part of it.' / answers 'A loose part.'."
  - patch_id: "P025"
    start_time: "01:03:19:15"
    end_time: "01:03:25:15"
    location: "Part III · interlude: the switchboard"
    entities_present: ["switchboard of lamps", "crossing wires", "date board"]
    action_summary: "rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002"
    camera_relation: "locked frame; light and date changes inside; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 82, contrast 30); road bed (low-passed river hum); found voice enters 1.52 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · interlude: the switchboard. rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002. Camera: locked frame; light and date changes inside. Light: sepia engraving collage, mid-key (luma 82, contrast 30). Sound: road bed (low-passed river hum); found voice enters 1.52 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s. Subtitle: 'Always on the line.'."
    held_triggers: "light and time: lamp rows light in turn; the board steps 1997 -> 2000 -> 2002"
  - patch_id: "P026"
    start_time: "01:03:25:15"
    end_time: "01:03:31:15"
    location: "The Hare and the Tortoise, 1947 · woodland path"
    entities_present: ["pine undergrowth", "hare"]
    action_summary: "the path holds empty; the hare streaks through; the path holds empty again"
    camera_relation: "static; held first frame 1.42 s, held last frame 3.17 s; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 88, contrast 39); source production sound only; the same sentence at 1.68 s for 1.79 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "The Hare and the Tortoise, 1947 · woodland path. the path holds empty; the hare streaks through; the path holds empty again. Camera: static; held first frame 1.42 s, held last frame 3.17 s. Light: black-and-white, mid-key (luma 88, contrast 39). Sound: source production sound only; the same sentence at 1.68 s for 1.79 s. Subtitle: 'Swiftly down toward the finish line.' / answers 'Always on the line.'."
    held_triggers: "hold: first frame held 1.42 s and last frame 3.17 s (the shot is 1.8 s, under the floor); the hare crosses between"
  - patch_id: "P027"
    start_time: "01:03:31:15"
    end_time: "01:03:38:03"
    location: "Part IV · building: the rig"
    entities_present: ["The Superstructure rig", "The Meteorite Vulture", "The Eelman", "date board"]
    action_summary: "the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000"
    camera_relation: "static wide; date change inside; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 141, contrast 40); road bed (low-passed river hum); found voice enters 1.83 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part IV · building: the rig. the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000. Camera: static wide; date change inside. Light: sepia engraving collage, high-key (luma 141, contrast 40). Sound: road bed (low-passed river hum); found voice enters 1.83 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Finished!'."
    held_triggers: "time: the date board turns 1999 -> 2000"
  - patch_id: "P028"
    start_time: "01:03:38:03"
    end_time: "01:03:44:03"
    location: "Working Together, 1951 · office"
    entities_present: ["man in suit", "second man (back to lens)", "desk", "window blinds"]
    action_summary: "the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end"
    camera_relation: "static over-the-shoulder; held first frame 1.38 s; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 94, contrast 48); source production sound only; the same sentence at 3.04 s for 1.52 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Working Together, 1951 · office. the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end. Camera: static over-the-shoulder; held first frame 1.38 s. Light: black-and-white, mid-key (luma 94, contrast 48). Sound: source production sound only; the same sentence at 3.04 s for 1.52 s. Subtitle: \"No, I guess that's all for today.\" / answers 'Finished!'."
    held_triggers: "hold: first frame held 1.38 s; entry: a figure crosses the foreground at the end"
  - patch_id: "P029"
    start_time: "01:03:44:03"
    end_time: "01:03:54:03"
    location: "Part IV · the Sewer Brick Road"
    entities_present: ["road of dated iron covers", "The Meteorite Vulture", "The Eelman", "figures on the road"]
    action_summary: "covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 3.00 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · the Sewer Brick Road. covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left. Camera: static wide. Light: sepia engraving collage, high-key (luma 143, contrast 42). Sound: road bed (low-passed river hum); found voice enters 3.00 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'It keeps the road clean.'."
  - patch_id: "P030"
    start_time: "01:03:54:03"
    end_time: "01:04:00:14"
    location: "Ant City, 1949 · macro, inside a nest"
    entities_present: ["ant pupae", "ants"]
    action_summary: "ants move over and between a heap of pupae"
    camera_relation: "static macro; no measurable drift"
    light_sound_state: "black-and-white, low-key (luma 43, contrast 47); source production sound only; the same sentence at 4.05 s for 2.10 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Ant City, 1949 · macro, inside a nest. ants move over and between a heap of pupae. Camera: static macro. Light: black-and-white, low-key (luma 43, contrast 47). Sound: source production sound only; the same sentence at 4.05 s for 2.10 s. Subtitle: 'They are street cleaners inside the city.' / answers 'It keeps the road clean.'."
  - patch_id: "P031"
    start_time: "01:04:00:14"
    end_time: "01:04:07:00"
    location: "Part IV · machine: the rig close"
    entities_present: ["the rig (the Dogmatizer's house)", "press", "signal lamps", "The Eelman"]
    action_summary: "the rig close: booms, press, signal lamps; the Eelman on the line at left"
    camera_relation: "static; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 134, contrast 46); road bed (low-passed river hum); found voice enters 1.70 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · machine: the rig close. the rig close: booms, press, signal lamps; the Eelman on the line at left. Camera: static. Light: sepia engraving collage, mid-key (luma 134, contrast 46). Sound: road bed (low-passed river hum); found voice enters 1.70 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s. Subtitle: 'Good morning.'."
  - patch_id: "P032"
    start_time: "01:04:07:00"
    end_time: "01:04:15:00"
    location: "Valley Town, 1940 · river valley at morning"
    entities_present: ["industrial valley", "steel truss bridges", "rooftops", "haze"]
    action_summary: "bridges emerge through haze over rooftops; the last frame holds while the narration finishes"
    camera_relation: "slow pan right; held last frame 1.33 s; measured drift x+132 y+0 px (240 px frame)"
    light_sound_state: "black-and-white, mid-key (luma 96, contrast 57); source production sound only; the same sentence at 5.93 s for 1.76 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Valley Town, 1940 · river valley at morning. bridges emerge through haze over rooftops; the last frame holds while the narration finishes. Camera: slow pan right; held last frame 1.33 s. Light: black-and-white, mid-key (luma 96, contrast 57). Sound: source production sound only; the same sentence at 5.93 s for 1.76 s. Subtitle: 'Fine morning, good times.' / answers 'Good morning.'."
    held_triggers: "hold: last frame held 1.33 s (the narration runs over the source's cut)"
  - patch_id: "P033"
    start_time: "01:04:15:00"
    end_time: "01:04:21:17"
    location: "Part IV · the river of cars"
    entities_present: ["The Meteorite Vulture", "The Eelman", "road of cars"]
    action_summary: "the vulture at left on a post; the Eelman on the line above; cars below"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 145, contrast 37); road bed (low-passed river hum); found voice enters 1.58 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · the river of cars. the vulture at left on a post; the Eelman on the line above; cars below. Camera: static wide. Light: sepia engraving collage, high-key (luma 145, contrast 37). Sound: road bed (low-passed river hum); found voice enters 1.58 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'We shall see.'."
  - patch_id: "P034"
    start_time: "01:04:21:17"
    end_time: "01:04:29:17"
    location: "Science in Action: The Flow of Heat, 1956 · bench"
    entities_present: ["hands", "metal rod", "paper strip"]
    action_summary: "two hands lift a paper strip off a metal rod and turn it to show a scorch line"
    camera_relation: "static insert close-up; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 119, contrast 43); source production sound only; the same sentence at 2.26 s for 2.35 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Science in Action: The Flow of Heat, 1956 · bench. two hands lift a paper strip off a metal rod and turn it to show a scorch line. Camera: static insert close-up. Light: black-and-white, mid-key (luma 119, contrast 43). Sound: source production sound only; the same sentence at 2.26 s for 2.35 s. Subtitle: \"Let's take the paper up and we see what happens.\" / answers 'We shall see.'."
  - patch_id: "P035"
    start_time: "01:04:29:17"
    end_time: "01:04:36:05"
    location: "Part IV · thirteen: the porch"
    entities_present: ["house with porch", "Number Thirteen (small, on the porch)", "The Meteorite Vulture (small)"]
    action_summary: "an engraved house among trees; a small figure sits on the porch; the vulture at lower left"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.79 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · thirteen: the porch. an engraved house among trees; a small figure sits on the porch; the vulture at lower left. Camera: static wide. Light: sepia engraving collage, mid-key (luma 118, contrast 55). Sound: road bed (low-passed river hum); found voice enters 1.79 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'He sits on his porch.'."
  - patch_id: "P036"
    start_time: "01:04:36:05"
    end_time: "01:04:44:05"
    location: "Act Your Age, 1949 · classroom"
    entities_present: ["figure in foreground (shoulder)", "boy at desk", "classroom desks"]
    action_summary: "a shoulder passes out of frame right, uncovering a boy seated at a desk, writing"
    camera_relation: "static; foreground wipe; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 140, contrast 41); source production sound only; the same sentence at 2.55 s for 1.62 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Act Your Age, 1949 · classroom. a shoulder passes out of frame right, uncovering a boy seated at a desk, writing. Camera: static; foreground wipe. Light: black-and-white, mid-key (luma 140, contrast 41). Sound: source production sound only; the same sentence at 2.55 s for 1.62 s. Subtitle: 'He was sitting right there.' / answers 'He sits on his porch.'."
    held_triggers: "exit: the foreground figure leaves frame right"
  - patch_id: "P037"
    start_time: "01:04:44:05"
    end_time: "01:04:50:17"
    location: "Part IV · thirteen: the porch, held"
    entities_present: ["house with porch", "Number Thirteen (small, on the porch)"]
    action_summary: "the same porch, the figure seated; nothing crosses frame"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.84 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · thirteen: the porch, held. the same porch, the figure seated; nothing crosses frame. Camera: static wide. Light: sepia engraving collage, mid-key (luma 118, contrast 55). Sound: road bed (low-passed river hum); found voice enters 1.84 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'An idea.'."
  - patch_id: "P038"
    start_time: "01:04:50:17"
    end_time: "01:04:58:17"
    location: "Dating: Do's and Don'ts, 1949 · hallway (colour)"
    entities_present: ["young man in dark coat", "boy in white shirt", "stairs"]
    action_summary: "the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot"
    camera_relation: "camera follows right; registration lost to movement; registration lost (high subject or camera motion)"
    light_sound_state: "colour, mid-key (luma 108, contrast 52); source production sound only; the same sentence at 0.76 s for 1.50 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Dating: Do's and Don'ts, 1949 · hallway (colour). the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot. Camera: camera follows right; registration lost to movement. Light: colour, mid-key (luma 108, contrast 52). Sound: source production sound only; the same sentence at 0.76 s for 1.50 s. Subtitle: \"That's the general idea.\" / answers 'An idea.'."
    held_triggers: "entry: the boy in white enters left at about 3.5 s"
  - patch_id: "P039"
    start_time: "01:04:58:17"
    end_time: "01:05:05:03"
    location: "Part IV · one car on the road"
    entities_present: ["car", "driver", "road"]
    action_summary: "a single car with a figure inside drives right across the frame and leaves it"
    camera_relation: "static wide; subject exits right; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 148, contrast 37); road bed (low-passed river hum); found voice enters 1.24 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · one car on the road. a single car with a figure inside drives right across the frame and leaves it. Camera: static wide; subject exits right. Light: sepia engraving collage, high-key (luma 148, contrast 37). Sound: road bed (low-passed river hum); found voice enters 1.24 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Slower.'."
    held_triggers: "exit: the car leaves frame right"
  - patch_id: "P040"
    start_time: "01:05:05:03"
    end_time: "01:05:11:04"
    location: "Typesetting: Linotype, 1960 · machine detail"
    entities_present: ["Linotype magazine", "brass matrix channels"]
    action_summary: "the vertical channels of the matrix magazine; mechanism moves behind them"
    camera_relation: "static close-up; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 131, contrast 42); source production sound only; the same sentence at 0.18 s for 2.92 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Typesetting: Linotype, 1960 · machine detail. the vertical channels of the matrix magazine; mechanism moves behind them. Camera: static close-up. Light: black-and-white, mid-key (luma 131, contrast 42). Sound: source production sound only; the same sentence at 0.18 s for 2.92 s. Subtitle: \"Now we'll see the whole operation in slow motion.\" / answers 'Slower.'."
  - patch_id: "P041"
    start_time: "01:05:11:04"
    end_time: "01:05:18:09"
    location: "Part V · bus: the hill"
    entities_present: ["eelMobile bus", "The Eelman", "The Meteorite Vulture", "date board 2007"]
    action_summary: "the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, high-key (luma 147, contrast 44); road bed (low-passed river hum); found voice enters 2.05 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part V · bus: the hill. the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above. Camera: static wide. Light: sepia engraving collage, high-key (luma 147, contrast 44). Sound: road bed (low-passed river hum); found voice enters 2.05 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Get on!'."
  - patch_id: "P042"
    start_time: "01:05:18:09"
    end_time: "01:05:25:18"
    location: "Let's Go Bowling, 1955 · bowling-alley lounge"
    entities_present: ["two women", "two men", "bowling shoes"]
    action_summary: "four people sit in a row bent over, changing shoes"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "black-and-white, low-key (luma 74, contrast 40); source production sound only; the same sentence at 3.31 s for 1.68 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Let's Go Bowling, 1955 · bowling-alley lounge. four people sit in a row bent over, changing shoes. Camera: static wide. Light: black-and-white, low-key (luma 74, contrast 40). Sound: source production sound only; the same sentence at 3.31 s for 1.68 s. Subtitle: \"Hey, let's get a move on.\" / answers 'Get on!'."
  - patch_id: "P043"
    start_time: "01:05:25:18"
    end_time: "01:05:32:01"
    location: "Part V · bateman: the steel cinema"
    entities_present: ["framed inner screen", "marching band and troops"]
    action_summary: "on the framed inner screen, a band and ranks march toward the lens"
    camera_relation: "static frame-within-frame; registration lost (high subject or camera motion)"
    light_sound_state: "sepia engraving collage, mid-key (luma 125, contrast 59); road bed (low-passed river hum); found voice enters 1.52 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part V · bateman: the steel cinema. on the framed inner screen, a band and ranks march toward the lens. Camera: static frame-within-frame. Light: sepia engraving collage, mid-key (luma 125, contrast 59). Sound: road bed (low-passed river hum); found voice enters 1.52 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Crowds.'."
  - patch_id: "P044"
    start_time: "01:05:32:01"
    end_time: "01:05:40:01"
    location: "Man of Action, 1955 · animated (colour)"
    entities_present: ["NEIGHBORHOOD GROUPS ASK CITY PLAN sign", "TONIGHT sign", "city silhouettes"]
    action_summary: "painted signs tumble through frame, then stylised city silhouettes"
    camera_relation: "animated, no cut; registration lost to animation; measured drift x-224 y+99 px (240 px frame)"
    light_sound_state: "colour, mid-key (luma 111, contrast 59); source production sound only; the same sentence at 4.62 s for 2.10 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Man of Action, 1955 · animated (colour). painted signs tumble through frame, then stylised city silhouettes. Camera: animated, no cut; registration lost to animation. Light: colour, mid-key (luma 111, contrast 59). Sound: source production sound only; the same sentence at 4.62 s for 2.10 s. Subtitle: 'More groups, more organizations joining in.' / answers 'Crowds.'."
  - patch_id: "P045"
    start_time: "01:05:40:01"
    end_time: "01:05:48:01"
    location: "end card"
    entities_present: ["end card"]
    action_summary: "cream card listing the films used"
    camera_relation: "locked frame"
    light_sound_state: "cream card, high-key (luma 224, contrast 19); Eelman glide, then silence"
    patch_trigger: "location change: footage to end card"
    rehydration_seed: "end card. cream card listing the films used. Camera: locked frame, no motion. Light: cream card, high-key (luma 224, contrast 19). Sound: Eelman glide, then silence."
```

---

# Matrix B

# Diegesis
A yard, hill and road built from engravings (the series). A vulture and an eel-man speak; each sentence is spoken by a real archival voice, then the cut drops into the 1940-1960 film that voice came from and the sentence is heard again in place.

# Macro Structure
## U_HEAD
#### P000 - 01:00:00:00
- **Action**: title card.
- **Camera/Environment**: locked frame; bell chord.
- **Pressure Shift**: none -> the method is stated.
- **Seed**: cream card, serif title "The Found Cut", line and film counts.

## U0 · Prologue
### B0.3.1 · The Meteorite Vulture: 'They wrote it down, in numbers.'
#### P001 - 01:00:08:00-01:00:16:02
- **Action**: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
- **Camera/Environment**: slow push-in with upward drift; no measurable drift; sepia engraving collage, high-key (luma 168, contrast 73); road bed (low-passed river hum); found voice enters 1.95 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Prologue · sheet: grey ground; survey sheet, brass telescope on tripod, pen nib; a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
#### P002 - 01:00:16:02-01:00:24:02
- **Action**: the standing man leans over the seated one, who writes under the lamp.
- **Camera/Environment**: static medium-wide, lamp-lit; no measurable drift; black-and-white, low-key (luma 57, contrast 61); source production sound only; the same sentence at 4.88 s for 2.82 s.
- **Pressure Shift**: the same words in their own room (Singing Wires, 1951) -> the line is closed; next line opens
- **Seed**: Singing Wires, 1951 · farmhouse room at night; older man in apron (standing), young man (seated, writing), oil lamp; the standing man leans over the seated one, who writes under the lamp.

## U2 · Part II
### B2.1.1 · The Eelman: 'Allow me.'
#### P003 - 01:00:24:02-01:00:33:04
- **Action**: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 130, contrast 27); road bed (low-passed river hum); found voice enters 2.67 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting: the yard at dawn; The Meteorite Vulture, The Eelman, pole, framed plate; the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
#### P004 - 01:00:33:04-01:00:41:04
- **Action**: a family of five at a white-clothed table; the man at left reaches across to the plates.
- **Camera/Environment**: static wide; no measurable drift; colour, mid-key (luma 127, contrast 68); source production sound only; the same sentence at 0.45 s for 2.00 s.
- **Pressure Shift**: the same words in their own room (Wheels of Progress, 1950) -> the line is closed; next line opens
- **Seed**: Wheels of Progress, 1950 · dining room (colour); man, woman, three children, dining table; a family of five at a white-clothed table; the man at left reaches across to the plates.

### B2.2.0 · The Meteorite Vulture: 'I saw.'
#### P005 - 01:00:41:04-01:00:50:14
- **Action**: the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 143, contrast 28); road bed (low-passed river hum); found voice enters 3.09 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting: second set-up; The Meteorite Vulture, The Eelman, pole, framed plate; the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame.
#### P006 - 01:00:50:14-01:00:56:14
- **Action**: the young man in medium close-up speaks, eyes down, then turns his head screen left.
- **Camera/Environment**: static medium close-up; no measurable drift; black-and-white, mid-key (luma 137, contrast 51); source production sound only; the same sentence at 1.88 s for 1.30 s.
- **Pressure Shift**: the same words in their own room (Going Steady?, 1951) -> the line is closed; next line opens
- **Seed**: Going Steady?, 1951 · living room, patterned wallpaper; young man; the young man in medium close-up speaks, eyes down, then turns his head screen left.

### B2.7.0 · The Eelman: 'Out of the sky!'
#### P007 - 01:00:56:14-01:01:06:02
- **Action**: the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 148, contrast 35); road bed (low-passed river hum); found voice enters 2.83 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · boundary: the yard; The Meteorite Vulture, poles, road of cars, The Eelman (at frame foot); the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line.
#### P008 - 01:01:06:02-01:01:14:02
- **Action**: riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past.
- **Camera/Environment**: camera on the ride; registration lost; registration lost (high subject or camera motion); black-and-white, mid-key (luma 110, contrast 72); source production sound only; the same sentence at 0.68 s for 2.04 s.
- **Pressure Shift**: the same words in their own room (Day At The Fair, A, 1947) -> the line is closed; next line opens
- **Seed**: A Day at the Fair, 1947 · fairground; Ferris-wheel cars, riders, sky, treetops; riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past.

### B2.12.1 · The Meteorite Vulture: 'Things come down.'
#### P009 - 01:01:14:02-01:01:23:21
- **Action**: the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles.
- **Camera/Environment**: static wide; accumulative build; no measurable drift; sepia engraving collage, high-key (luma 149, contrast 37); road bed (low-passed river hum); found voice enters 2.14 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · boundary: the wall rises; The Meteorite Vulture, poles, stone wall with iron faces; the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles.
#### P010 - 01:01:23:21-01:01:32:22
- **Action**: a boy in a cap in close-up, head down, then looking up; vehicles pass behind him.
- **Camera/Environment**: static close-up; held first frame 1.29 s; registration lost (high subject or camera motion); black-and-white, mid-key (luma 124, contrast 48); source production sound only; the same sentence at 0.30 s for 4.04 s.
- **Pressure Shift**: the same words in their own room (Place to Live, A, 1948) -> the line is closed; next line opens
- **Seed**: A Place to Live, 1948 · city street; boy in cap, street traffic; a boy in a cap in close-up, head down, then looking up; vehicles pass behind him.

### B2.29.0 · The Eelman: 'Somebody answered!'
#### P011 - 01:01:32:22-01:01:39:12
- **Action**: the Eelman sits in the throne facing right, the wire rising from it to upper right.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 99, contrast 24); road bed (low-passed river hum); found voice enters 2.01 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · kingdom: the yard at dusk; The Eelman, throne (Gothic chair), wire to the pole; the Eelman sits in the throne facing right, the wire rising from it to upper right.
#### P012 - 01:01:39:12-01:01:47:12
- **Action**: the woman turns from profile to the lens and raises a hand to her chin, listening.
- **Camera/Environment**: static medium shot; registration lost (high subject or camera motion); black-and-white, low-key (luma 71, contrast 46); source production sound only; the same sentence at 4.85 s for 1.15 s.
- **Pressure Shift**: the same words in their own room (Machine : Master or Slave?, 1941) -> the line is closed; next line opens
- **Seed**: Machine: Master or Slave?, 1941 · parlour; woman in apron, window curtains, mantel clock; the woman turns from profile to the lens and raises a hand to her chin, listening.

### B2.30.0 · The Meteorite Vulture: 'Something did.'
#### P013 - 01:01:47:12-01:01:56:10
- **Action**: the Vulture large at left; vultures settle on the poles above the wall, one by one.
- **Camera/Environment**: static wide; accumulative arrivals; no measurable drift; sepia engraving collage, high-key (luma 148, contrast 41); road bed (low-passed river hum); found voice enters 2.86 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · boundary: one vulture on every pole; The Meteorite Vulture, vultures on poles, stone wall with iron faces; the Vulture large at left; vultures settle on the poles above the wall, one by one.
#### P014 - 01:01:56:10-01:02:02:10
- **Action**: an aircraft banks away across grey cloud and shrinks; the last frame holds.
- **Camera/Environment**: camera follows the aircraft; held last frame 3.38 s; measured drift x-31 y-2 px (240 px frame); black-and-white, mid-key (luma 94, contrast 18); source production sound only; the same sentence at 0.29 s for 1.36 s.
- **Pressure Shift**: the same words in their own room (Electronics At Work, 1943) -> the line is closed; next line opens
- **Seed**: Electronics at Work, 1943 · open sky; twin-engine aircraft, cloud; an aircraft banks away across grey cloud and shrinks; the last frame holds.

### B2.31.0 · The Eelman: 'It said just what I said.'
#### P015 - 01:02:02:10-01:02:09:00
- **Action**: the Eelman in the throne, head turned up the wire.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 92, contrast 22); road bed (low-passed river hum); found voice enters 1.83 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · kingdom: after the answer; The Eelman, throne, wire to the pole; the Eelman in the throne, head turned up the wire.
#### P016 - 01:02:09:00-01:02:17:00
- **Action**: the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him.
- **Camera/Environment**: static medium shot; entry frame right; no measurable drift; black-and-white, high-key (luma 152, contrast 54); source production sound only; the same sentence at 2.55 s for 1.61 s.
- **Pressure Shift**: the same words in their own room (What to Do on a Date, 1950) -> the line is closed; next line opens
- **Seed**: What to Do on a Date, 1950 · hallway; teenage boy, banister, second boy (striped shirt); the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him.

## U3 · Part III
### B3.1.0 · The Meteorite Vulture: 'There it runs.'
#### P017 - 01:02:17:00-01:02:24:17
- **Action**: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 116, contrast 30); road bed (low-passed river hum); found voice enters 2.64 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · dawn: the hill; The Meteorite Vulture, The Eelman, posts, road of small cars; vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
#### P018 - 01:02:24:17-01:02:32:17
- **Action**: boys run and scramble across the grass; a ball rises at the end.
- **Camera/Environment**: camera pans with the play; registration lost to subject motion; registration lost (high subject or camera motion); black-and-white, mid-key (luma 127, contrast 69); source production sound only; the same sentence at 2.92 s for 0.70 s.
- **Pressure Shift**: the same words in their own room (Fun That Builds Good Health, The, 1950) -> the line is closed; next line opens
- **Seed**: Fun That Builds Good Health, 1950 · playing field; boys playing a field game, ball, trees; boys run and scramble across the grass; a ball rises at the end.

### B3.12.0 · The Eelman: 'Exactly!'
#### P019 - 01:02:32:17-01:02:39:17
- **Action**: the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 147, contrast 34); road bed (low-passed river hum); found voice enters 1.70 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · machines: the hill; water tower, saw wheel, throne, road of cars; the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below.
#### P020 - 01:02:39:17-01:02:47:17
- **Action**: the boy faces the woman and speaks, mouth wide on the last words.
- **Camera/Environment**: static over-the-shoulder; no measurable drift; black-and-white, mid-key (luma 88, contrast 45); source production sound only; the same sentence at 5.07 s for 2.34 s.
- **Pressure Shift**: the same words in their own room (Don't Be Afraid, 1953) -> the line is closed; next line opens
- **Seed**: Don't Be Afraid, 1953 · living room; woman (back to lens), boy; the boy faces the woman and speaks, mouth wide on the last words.

### B3.14.2 · The Eelman: 'Exactly.'
#### P021 - 01:02:47:17-01:02:57:15
- **Action**: the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road.
- **Camera/Environment**: static wide; accumulative machine event; no measurable drift; sepia engraving collage, high-key (luma 144, contrast 36); road bed (low-passed river hum); found voice enters 3.49 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · the held scene: the machines at work; water tower, saw wheel, engraved machine, hooks; the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road.
#### P022 - 01:02:57:15-01:03:05:15
- **Action**: over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end.
- **Camera/Environment**: locked frame; fade toward dark; no measurable drift; black-and-white, mid-key (luma 82, contrast 32); source production sound only; the same sentence at 2.88 s for 0.80 s.
- **Pressure Shift**: the same words in their own room (Speeding Speech, 1950) -> the line is closed; next line opens
- **Seed**: Speeding Speech, 1950 · animated chart; animated map, relay towers, link lines; over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end.

### B3.27.1 · The Eelman: 'A loose part.'
#### P023 - 01:03:05:15-01:03:12:22
- **Action**: the vulture large at left on a post; a line of cars on the road, one painted red.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 141, contrast 37); road bed (low-passed river hum); found voice enters 2.18 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · thirteen: the road; The Meteorite Vulture, road of cars, one red car; the vulture large at left on a post; a line of cars on the road, one painted red.
#### P024 - 01:03:12:22-01:03:19:15
- **Action**: a boy walks from the stairs behind the table to the far side; the family is at dinner.
- **Camera/Environment**: camera follows the boy left to right; registration lost (high subject or camera motion); black-and-white, mid-key (luma 103, contrast 50); source production sound only; the same sentence at 3.07 s for 1.44 s.
- **Pressure Shift**: the same words in their own room (Good Eating Habits, 1951) -> the line is closed; next line opens
- **Seed**: Good Eating Habits, 1951 · dining room; boy, man, woman, girl, dining table; a boy walks from the stairs behind the table to the far side; the family is at dinner.

### B3.45.1 · The Super Dogmatizer: 'Always on the line.'
#### P025 - 01:03:19:15-01:03:25:15
- **Action**: rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002.
- **Camera/Environment**: locked frame; light and date changes inside; no measurable drift; sepia engraving collage, mid-key (luma 82, contrast 30); road bed (low-passed river hum); found voice enters 1.52 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · interlude: the switchboard; switchboard of lamps, crossing wires, date board; rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002.
#### P026 - 01:03:25:15-01:03:31:15
- **Action**: the path holds empty; the hare streaks through; the path holds empty again.
- **Camera/Environment**: static; held first frame 1.42 s, held last frame 3.17 s; no measurable drift; black-and-white, mid-key (luma 88, contrast 39); source production sound only; the same sentence at 1.68 s for 1.79 s.
- **Pressure Shift**: the same words in their own room (Hare and the Tortoise, The, 1947) -> the line is closed; next line opens
- **Seed**: The Hare and the Tortoise, 1947 · woodland path; pine undergrowth, hare; the path holds empty; the hare streaks through; the path holds empty again.

## U4 · Part IV
### B4.9.0 · The Eelman: 'Finished!'
#### P027 - 01:03:31:15-01:03:38:03
- **Action**: the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000.
- **Camera/Environment**: static wide; date change inside; no measurable drift; sepia engraving collage, high-key (luma 141, contrast 40); road bed (low-passed river hum); found voice enters 1.83 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · building: the rig; The Superstructure rig, The Meteorite Vulture, The Eelman, date board; the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000.
#### P028 - 01:03:38:03-01:03:44:03
- **Action**: the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end.
- **Camera/Environment**: static over-the-shoulder; held first frame 1.38 s; no measurable drift; black-and-white, mid-key (luma 94, contrast 48); source production sound only; the same sentence at 3.04 s for 1.52 s.
- **Pressure Shift**: the same words in their own room (Working Together: A Case History in Labor-Management Cooperation, 1951) -> the line is closed; next line opens
- **Seed**: Working Together, 1951 · office; man in suit, second man (back to lens), desk, window blinds; the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end.

### B4.14.0 · The Eelman: 'It keeps the road clean.'
#### P029 - 01:03:44:03-01:03:54:03
- **Action**: covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 3.00 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · the Sewer Brick Road; road of dated iron covers, The Meteorite Vulture, The Eelman, figures on the road; covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left.
#### P030 - 01:03:54:03-01:04:00:14
- **Action**: ants move over and between a heap of pupae.
- **Camera/Environment**: static macro; no measurable drift; black-and-white, low-key (luma 43, contrast 47); source production sound only; the same sentence at 4.05 s for 2.10 s.
- **Pressure Shift**: the same words in their own room (Ant City, 1949) -> the line is closed; next line opens
- **Seed**: Ant City, 1949 · macro, inside a nest; ant pupae, ants; ants move over and between a heap of pupae.

### B4.26.1 · The Super Dogmatizer: 'Good morning.'
#### P031 - 01:04:00:14-01:04:07:00
- **Action**: the rig close: booms, press, signal lamps; the Eelman on the line at left.
- **Camera/Environment**: static; no measurable drift; sepia engraving collage, mid-key (luma 134, contrast 46); road bed (low-passed river hum); found voice enters 1.70 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · machine: the rig close; the rig (the Dogmatizer's house), press, signal lamps, The Eelman; the rig close: booms, press, signal lamps; the Eelman on the line at left.
#### P032 - 01:04:07:00-01:04:15:00
- **Action**: bridges emerge through haze over rooftops; the last frame holds while the narration finishes.
- **Camera/Environment**: slow pan right; held last frame 1.33 s; measured drift x+132 y+0 px (240 px frame); black-and-white, mid-key (luma 96, contrast 57); source production sound only; the same sentence at 5.93 s for 1.76 s.
- **Pressure Shift**: the same words in their own room (Valley Town, 1940) -> the line is closed; next line opens
- **Seed**: Valley Town, 1940 · river valley at morning; industrial valley, steel truss bridges, rooftops, haze; bridges emerge through haze over rooftops; the last frame holds while the narration finishes.

### B4.30.0 · The Meteorite Vulture: 'We shall see.'
#### P033 - 01:04:15:00-01:04:21:17
- **Action**: the vulture at left on a post; the Eelman on the line above; cars below.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 145, contrast 37); road bed (low-passed river hum); found voice enters 1.58 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · the river of cars; The Meteorite Vulture, The Eelman, road of cars; the vulture at left on a post; the Eelman on the line above; cars below.
#### P034 - 01:04:21:17-01:04:29:17
- **Action**: two hands lift a paper strip off a metal rod and turn it to show a scorch line.
- **Camera/Environment**: static insert close-up; registration lost (high subject or camera motion); black-and-white, mid-key (luma 119, contrast 43); source production sound only; the same sentence at 2.26 s for 2.35 s.
- **Pressure Shift**: the same words in their own room (Science in Action: The Flow of Heat (Part I), 1956) -> the line is closed; next line opens
- **Seed**: Science in Action: The Flow of Heat, 1956 · bench; hands, metal rod, paper strip; two hands lift a paper strip off a metal rod and turn it to show a scorch line.

### B4.33.2 · The Meteorite Vulture: 'He sits on his porch.'
#### P035 - 01:04:29:17-01:04:36:05
- **Action**: an engraved house among trees; a small figure sits on the porch; the vulture at lower left.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.79 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · thirteen: the porch; house with porch, Number Thirteen (small, on the porch), The Meteorite Vulture (small); an engraved house among trees; a small figure sits on the porch; the vulture at lower left.
#### P036 - 01:04:36:05-01:04:44:05
- **Action**: a shoulder passes out of frame right, uncovering a boy seated at a desk, writing.
- **Camera/Environment**: static; foreground wipe; no measurable drift; black-and-white, mid-key (luma 140, contrast 41); source production sound only; the same sentence at 2.55 s for 1.62 s.
- **Pressure Shift**: the same words in their own room (Act Your Age, 1949) -> the line is closed; next line opens
- **Seed**: Act Your Age, 1949 · classroom; figure in foreground (shoulder), boy at desk, classroom desks; a shoulder passes out of frame right, uncovering a boy seated at a desk, writing.

### B4.35.0 · The Meteorite Vulture: 'An idea.'
#### P037 - 01:04:44:05-01:04:50:17
- **Action**: the same porch, the figure seated; nothing crosses frame.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.84 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · thirteen: the porch, held; house with porch, Number Thirteen (small, on the porch); the same porch, the figure seated; nothing crosses frame.
#### P038 - 01:04:50:17-01:04:58:17
- **Action**: the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot.
- **Camera/Environment**: camera follows right; registration lost to movement; registration lost (high subject or camera motion); colour, mid-key (luma 108, contrast 52); source production sound only; the same sentence at 0.76 s for 1.50 s.
- **Pressure Shift**: the same words in their own room (Dating: Do's and Don'ts, 1949) -> the line is closed; next line opens
- **Seed**: Dating: Do's and Don'ts, 1949 · hallway (colour); young man in dark coat, boy in white shirt, stairs; the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot.

### B4.47.0 · The Meteorite Vulture: 'Slower.'
#### P039 - 01:04:58:17-01:05:05:03
- **Action**: a single car with a figure inside drives right across the frame and leaves it.
- **Camera/Environment**: static wide; subject exits right; no measurable drift; sepia engraving collage, high-key (luma 148, contrast 37); road bed (low-passed river hum); found voice enters 1.24 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · one car on the road; car, driver, road; a single car with a figure inside drives right across the frame and leaves it.
#### P040 - 01:05:05:03-01:05:11:04
- **Action**: the vertical channels of the matrix magazine; mechanism moves behind them.
- **Camera/Environment**: static close-up; no measurable drift; black-and-white, mid-key (luma 131, contrast 42); source production sound only; the same sentence at 0.18 s for 2.92 s.
- **Pressure Shift**: the same words in their own room (Typesetting: Linotype (Part I), 1960) -> the line is closed; next line opens
- **Seed**: Typesetting: Linotype, 1960 · machine detail; Linotype magazine, brass matrix channels; the vertical channels of the matrix magazine; mechanism moves behind them.

## U5 · Part V
### B5.2.1 · The Eelman: 'Get on!'
#### P041 - 01:05:11:04-01:05:18:09
- **Action**: the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, high-key (luma 147, contrast 44); road bed (low-passed river hum); found voice enters 2.05 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part V · bus: the hill; eelMobile bus, The Eelman, The Meteorite Vulture, date board 2007; the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above.
#### P042 - 01:05:18:09-01:05:25:18
- **Action**: four people sit in a row bent over, changing shoes.
- **Camera/Environment**: static wide; no measurable drift; black-and-white, low-key (luma 74, contrast 40); source production sound only; the same sentence at 3.31 s for 1.68 s.
- **Pressure Shift**: the same words in their own room (Let's Go Bowling (Part I), 1955) -> the line is closed; next line opens
- **Seed**: Let's Go Bowling, 1955 · bowling-alley lounge; two women, two men, bowling shoes; four people sit in a row bent over, changing shoes.

### B5.51.2 · The Eelman: 'Crowds.'
#### P043 - 01:05:25:18-01:05:32:01
- **Action**: on the framed inner screen, a band and ranks march toward the lens.
- **Camera/Environment**: static frame-within-frame; registration lost (high subject or camera motion); sepia engraving collage, mid-key (luma 125, contrast 59); road bed (low-passed river hum); found voice enters 1.52 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part V · bateman: the steel cinema; framed inner screen, marching band and troops; on the framed inner screen, a band and ranks march toward the lens.
#### P044 - 01:05:32:01-01:05:40:01
- **Action**: painted signs tumble through frame, then stylised city silhouettes.
- **Camera/Environment**: animated, no cut; registration lost to animation; measured drift x-224 y+99 px (240 px frame); colour, mid-key (luma 111, contrast 59); source production sound only; the same sentence at 4.62 s for 2.10 s.
- **Pressure Shift**: the same words in their own room (Man of Action, 1955) -> the line is closed; next line opens
- **Seed**: Man of Action, 1955 · animated (colour); NEIGHBORHOOD GROUPS ASK CITY PLAN sign, TONIGHT sign, city silhouettes; painted signs tumble through frame, then stylised city silhouettes.

## U_TAIL
#### P045 - 01:05:40:01
- **Action**: end card, the films listed.
- **Camera/Environment**: locked frame; Eelman glide.
- **Pressure Shift**: the sources are named -> end.
- **Seed**: cream card, list of titles and years.


---

# Matrix E

```json
{
 "Scene_Blueprint": {
  "The Meteorite Vulture": {
   "Previous_Scene": {
    "who": "The Meteorite Vulture, first heard (9 lines in all, each in a different archival voice)",
    "what": "says 'They wrote it down, in numbers.' (P001); the voice is then heard at home in Singing Wires (1951, P002)",
    "when": "01:00:08:00-01:00:24:02, Prologue",
    "where": "Prologue · sheet: grey ground",
    "why": "enters the cut on its first line; nothing in frame opposes it",
    "how": "slow push-in with upward drift; borrowed voice at 1.95 s, left of centre; then static medium-wide, lamp-lit"
   },
   "Current_Scene": {
    "who": "The Meteorite Vulture, midway",
    "what": "says 'There it runs.' (P017); the voice is then heard at home in Fun That Builds Good Health, The (1950, P018)",
    "when": "01:02:17:00-01:02:32:17, Part III",
    "where": "Part III · dawn: the hill",
    "why": "keeps the line against a changed voice; the subtitle is the only constant",
    "how": "static wide; borrowed voice at 2.64 s, left of centre; then camera pans with the play; registration lost to subject motion"
   },
   "Update_Scene": {
    "who": "The Meteorite Vulture, last heard",
    "what": "says 'Slower.' (P039); the voice is then heard at home in Typesetting: Linotype (Part I) (1960, P040)",
    "when": "01:04:58:17-01:05:11:04, Part IV",
    "where": "Part IV · one car on the road",
    "why": "last line before the end card; the cut stops, not the character",
    "how": "static wide; subject exits right; borrowed voice at 1.24 s, left of centre; then static close-up"
   }
  },
  "The Eelman": {
   "Previous_Scene": {
    "who": "The Eelman, first heard (11 lines in all, each in a different archival voice)",
    "what": "says 'Allow me.' (P003); the voice is then heard at home in Wheels of Progress (1950, P004)",
    "when": "01:00:24:02-01:00:41:04, Part II",
    "where": "Part II · meeting: the yard at dawn",
    "why": "enters the cut on its first line; nothing in frame opposes it",
    "how": "static wide; borrowed voice at 2.67 s, right of centre; then static wide"
   },
   "Current_Scene": {
    "who": "The Eelman, midway",
    "what": "says 'Exactly.' (P021); the voice is then heard at home in Speeding Speech (1950, P022)",
    "when": "01:02:47:17-01:03:05:15, Part III",
    "where": "Part III · the held scene: the machines at work",
    "why": "keeps the line against a changed voice; the subtitle is the only constant",
    "how": "static wide; accumulative machine event; borrowed voice at 3.49 s, right of centre; then locked frame; fade toward dark"
   },
   "Update_Scene": {
    "who": "The Eelman, last heard",
    "what": "says 'Crowds.' (P043); the voice is then heard at home in Man of Action (1955, P044)",
    "when": "01:05:25:18-01:05:40:01, Part V",
    "where": "Part V · bateman: the steel cinema",
    "why": "last line before the end card; the cut stops, not the character",
    "how": "static frame-within-frame; borrowed voice at 1.52 s, right of centre; then animated, no cut; registration lost to animation"
   }
  },
  "The Super Dogmatizer": {
   "Previous_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Always on the line.'",
    "when": "01:03:19:15, Part III",
    "where": "Part III · interlude: the switchboard",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "locked frame; light and date changes inside"
   },
   "Current_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Always on the line.'",
    "when": "01:03:19:15, Part III",
    "where": "Part III · interlude: the switchboard",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "locked frame; light and date changes inside"
   },
   "Update_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Good morning.'",
    "when": "01:04:00:14, Part IV",
    "where": "Part IV · machine: the rig close",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "static"
   }
  },
  "The found voice": {
   "Previous_Scene": {
    "who": "an archival speaker inside the collage",
    "what": "speaks 'I had all the facts and figures down in black and white.' for the The Meteorite Vulture",
    "when": "01:00:08:00",
    "where": "Prologue · sheet: grey ground",
    "why": "placed there by meaning match (carry 0.57)",
    "how": "room reverb, road bed beneath, gate ticks at exit"
   },
   "Current_Scene": {
    "who": "the same speaker at home",
    "what": "says it again in Singing Wires (1951)",
    "when": "01:00:16:02",
    "where": "Singing Wires, 1951 · farmhouse room at night",
    "why": "hard cut on the gate ticks",
    "how": "source production sound, untouched"
   },
   "Update_Scene": {
    "who": "the next speaker",
    "what": "a new voice takes the next line: 'Allow me.'",
    "when": "01:00:24:02",
    "where": "Part II · meeting: the yard at dawn",
    "why": "every line draws a new voice; no speaker is used twice",
    "how": "hard cut back into the collage"
   }
  }
 }
}
```

---

# Matrix F



## P000 — 01:00:00:00 to 01:00:08:00
- **Patch Event**: cream card, set text: series name, "The Found Cut", count of lines and films (8.00 s).
- **Base Patch Prompt**: title card: cream card, set text: series name, "The Found Cut", count of lines and films.
- **Clarified Prompt**: 8.00 s. Entities: no figures. cream card, set text: series name, "The Found Cut", count of lines and films. one unbroken shot. card text only.
- **Cinematic Prompt**: locked frame, no motion; cream card, high-key (luma 227, contrast 21); flat cream, serif type.
- **Director Prompt**: hold; let the sound carry.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 227±10, contrast 21±10; patch must stay inside 6-12 s.
- **Master Patch Prompt**: title card: cream card, set text: series name, "The Found Cut", count of lines and films. locked frame, no motion; cream card, high-key (luma 227, contrast 21); bell chord; one unbroken shot; card text only; 8.00 s, 01:00:00:00-01:00:08:00.

## P001 — 01:00:08:00 to 01:00:16:02
- **Patch Event**: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it (8.08 s).
- **Base Patch Prompt**: Prologue · sheet: grey ground: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
- **Clarified Prompt**: 8.08 s. Entities: survey sheet, brass telescope on tripod, pen nib. a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. one unbroken shot. subtitle 'They wrote it down, in numbers.'.
- **Cinematic Prompt**: slow push-in with upward drift; sepia engraving collage, high-key (luma 168, contrast 73); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the survey sheet as the frame's anchor; the borrowed voice lands at 1.95 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 194 frames at 24 fps; one unbroken shot; luma 168±10, contrast 73±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Prologue · sheet: grey ground: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. slow push-in with upward drift; sepia engraving collage, high-key (luma 168, contrast 73); road bed (low-passed river hum); found voice enters 1.95 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'They wrote it down, in numbers.'; 8.08 s, 01:00:08:00-01:00:16:02.

## P002 — 01:00:16:02 to 01:00:24:02
- **Patch Event**: the standing man leans over the seated one, who writes under the lamp (8.00 s).
- **Base Patch Prompt**: Singing Wires, 1951 · farmhouse room at night: the standing man leans over the seated one, who writes under the lamp.
- **Clarified Prompt**: 8.00 s. Entities: older man in apron (standing), young man (seated, writing), oil lamp. the standing man leans over the seated one, who writes under the lamp. one unbroken shot. subtitle 'I had all the facts and figures down in black and white.', under it 'answers: They wrote it down, in numbers.'.
- **Cinematic Prompt**: static medium-wide, lamp-lit; black-and-white, low-key (luma 57, contrast 61); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 4.88 s before the sentence so the room is established; the sentence (2.82 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 57±10, contrast 61±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Singing Wires, 1951 · farmhouse room at night: the standing man leans over the seated one, who writes under the lamp. static medium-wide, lamp-lit; black-and-white, low-key (luma 57, contrast 61); source production sound only; the same sentence at 4.88 s for 2.82 s; one unbroken shot; subtitle 'I had all the facts and figures down in black and white.', under it 'answers: They wrote it down, in numbers.'; 8.00 s, 01:00:16:02-01:00:24:02.

## P003 — 01:00:24:02 to 01:00:33:04
- **Patch Event**: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left (9.08 s).
- **Base Patch Prompt**: Part II · meeting: the yard at dawn: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
- **Clarified Prompt**: 9.08 s. Entities: The Meteorite Vulture, The Eelman, pole, framed plate. the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. one unbroken shot. subtitle 'Allow me.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 130, contrast 27); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.67 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 218 frames at 24 fps; one unbroken shot; luma 130±10, contrast 27±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting: the yard at dawn: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. static wide; sepia engraving collage, mid-key (luma 130, contrast 27); road bed (low-passed river hum); found voice enters 2.67 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Allow me.'; 9.08 s, 01:00:24:02-01:00:33:04.

## P004 — 01:00:33:04 to 01:00:41:04
- **Patch Event**: a family of five at a white-clothed table; the man at left reaches across to the plates (8.00 s).
- **Base Patch Prompt**: Wheels of Progress, 1950 · dining room (colour): a family of five at a white-clothed table; the man at left reaches across to the plates.
- **Clarified Prompt**: 8.00 s. Entities: man, woman, three children, dining table. a family of five at a white-clothed table; the man at left reaches across to the plates. one unbroken shot. subtitle "Hey, that's for me.", under it 'answers: Allow me.'.
- **Cinematic Prompt**: static wide; colour, mid-key (luma 127, contrast 68); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.45 s before the sentence so the room is established; the sentence (2.00 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 127±10, contrast 68±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Wheels of Progress, 1950 · dining room (colour): a family of five at a white-clothed table; the man at left reaches across to the plates. static wide; colour, mid-key (luma 127, contrast 68); source production sound only; the same sentence at 0.45 s for 2.00 s; one unbroken shot; subtitle "Hey, that's for me.", under it 'answers: Allow me.'; 8.00 s, 01:00:33:04-01:00:41:04.

## P005 — 01:00:41:04 to 01:00:50:14
- **Patch Event**: the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame (9.42 s).
- **Base Patch Prompt**: Part II · meeting: second set-up: the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame.
- **Clarified Prompt**: 9.42 s. Entities: The Meteorite Vulture, The Eelman, pole, framed plate. the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame. one unbroken shot. subtitle 'I saw.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 143, contrast 28); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 3.09 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 226 frames at 24 fps; one unbroken shot; luma 143±10, contrast 28±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting: second set-up: the same yard, the vulture on the pole, the Eelman at its foot; nothing crosses frame. static wide; sepia engraving collage, high-key (luma 143, contrast 28); road bed (low-passed river hum); found voice enters 3.09 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'I saw.'; 9.42 s, 01:00:41:04-01:00:50:14.

## P006 — 01:00:50:14 to 01:00:56:14
- **Patch Event**: the young man in medium close-up speaks, eyes down, then turns his head screen left (6.00 s).
- **Base Patch Prompt**: Going Steady?, 1951 · living room, patterned wallpaper: the young man in medium close-up speaks, eyes down, then turns his head screen left.
- **Clarified Prompt**: 6.00 s. Entities: young man. the young man in medium close-up speaks, eyes down, then turns his head screen left. one unbroken shot. subtitle 'Yes, I see.', under it 'answers: I saw.'.
- **Cinematic Prompt**: static medium close-up; black-and-white, mid-key (luma 137, contrast 51); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.88 s before the sentence so the room is established; the sentence (1.30 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; one unbroken shot; luma 137±10, contrast 51±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Going Steady?, 1951 · living room, patterned wallpaper: the young man in medium close-up speaks, eyes down, then turns his head screen left. static medium close-up; black-and-white, mid-key (luma 137, contrast 51); source production sound only; the same sentence at 1.88 s for 1.30 s; one unbroken shot; subtitle 'Yes, I see.', under it 'answers: I saw.'; 6.00 s, 01:00:50:14-01:00:56:14.

## P007 — 01:00:56:14 to 01:01:06:02
- **Patch Event**: the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line (9.50 s).
- **Base Patch Prompt**: Part II · boundary: the yard: the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line.
- **Clarified Prompt**: 9.50 s. Entities: The Meteorite Vulture, poles, road of cars, The Eelman (at frame foot). the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line. one unbroken shot. subtitle 'Out of the sky!'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 148, contrast 35); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.83 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 228 frames at 24 fps; one unbroken shot; luma 148±10, contrast 35±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · boundary: the yard: the vulture on the leftmost pole; four bare poles; small cars run along the road behind the wall line. static wide; sepia engraving collage, high-key (luma 148, contrast 35); road bed (low-passed river hum); found voice enters 2.83 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Out of the sky!'; 9.50 s, 01:00:56:14-01:01:06:02.

## P008 — 01:01:06:02 to 01:01:14:02
- **Patch Event**: riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past (8.00 s).
- **Base Patch Prompt**: A Day at the Fair, 1947 · fairground: riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past.
- **Clarified Prompt**: 8.00 s. Entities: Ferris-wheel cars, riders, sky, treetops. riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past. one unbroken shot. subtitle 'Up, up, high in the air.', under it 'answers: Out of the sky!'.
- **Cinematic Prompt**: camera on the ride; registration lost; black-and-white, mid-key (luma 110, contrast 72); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.68 s before the sentence so the room is established; the sentence (2.04 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 110±10, contrast 72±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: A Day at the Fair, 1947 · fairground: riders in a wheel car; the camera rides the wheel: sky and treetops swing through frame, then the structure smears past. camera on the ride; registration lost; black-and-white, mid-key (luma 110, contrast 72); source production sound only; the same sentence at 0.68 s for 2.04 s; one unbroken shot; subtitle 'Up, up, high in the air.', under it 'answers: Out of the sky!'; 8.00 s, 01:01:06:02-01:01:14:02.

## P009 — 01:01:14:02 to 01:01:23:21
- **Patch Event**: the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles (9.79 s).
- **Base Patch Prompt**: Part II · boundary: the wall rises: the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles.
- **Clarified Prompt**: 9.79 s. Entities: The Meteorite Vulture, poles, stone wall with iron faces. the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles. one unbroken shot; held trigger: accumulative entry: the wall rises course by course across the patch. subtitle 'Things come down.'.
- **Cinematic Prompt**: static wide; accumulative build; sepia engraving collage, high-key (luma 149, contrast 37); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.14 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 235 frames at 24 fps; one unbroken shot; held trigger: accumulative entry: the wall rises course by course across the patch; luma 149±10, contrast 37±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · boundary: the wall rises: the vulture on the leftmost pole; a stone wall set with iron faces rises course by course behind the poles. static wide; accumulative build; sepia engraving collage, high-key (luma 149, contrast 37); road bed (low-passed river hum); found voice enters 2.14 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: accumulative entry: the wall rises course by course across the patch; subtitle 'Things come down.'; 9.79 s, 01:01:14:02-01:01:23:21.

## P010 — 01:01:23:21 to 01:01:32:22
- **Patch Event**: a boy in a cap in close-up, head down, then looking up; vehicles pass behind him (9.04 s).
- **Base Patch Prompt**: A Place to Live, 1948 · city street: a boy in a cap in close-up, head down, then looking up; vehicles pass behind him.
- **Clarified Prompt**: 9.04 s. Entities: boy in cap, street traffic. a boy in a cap in close-up, head down, then looking up; vehicles pass behind him. one unbroken shot; held trigger: hold: first frame held 1.29 s (the sentence starts before its shot). subtitle 'A lot has to be torn down, but right now a lot has to be fixed too.', under it 'answers: Things come down.'.
- **Cinematic Prompt**: static close-up; held first frame 1.29 s; black-and-white, mid-key (luma 124, contrast 48); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.30 s before the sentence so the room is established; the sentence (4.04 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 217 frames at 24 fps; one unbroken shot; held trigger: hold: first frame held 1.29 s (the sentence starts before its shot); luma 124±10, contrast 48±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: A Place to Live, 1948 · city street: a boy in a cap in close-up, head down, then looking up; vehicles pass behind him. static close-up; held first frame 1.29 s; black-and-white, mid-key (luma 124, contrast 48); source production sound only; the same sentence at 0.30 s for 4.04 s; one unbroken shot; held trigger: hold: first frame held 1.29 s (the sentence starts before its shot); subtitle 'A lot has to be torn down, but right now a lot has to be fixed too.', under it 'answers: Things come down.'; 9.04 s, 01:01:23:21-01:01:32:22.

## P011 — 01:01:32:22 to 01:01:39:12
- **Patch Event**: the Eelman sits in the throne facing right, the wire rising from it to upper right (6.58 s).
- **Base Patch Prompt**: Part II · kingdom: the yard at dusk: the Eelman sits in the throne facing right, the wire rising from it to upper right.
- **Clarified Prompt**: 6.58 s. Entities: The Eelman, throne (Gothic chair), wire to the pole. the Eelman sits in the throne facing right, the wire rising from it to upper right. one unbroken shot. subtitle 'Somebody answered!'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 99, contrast 24); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 2.01 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 158 frames at 24 fps; one unbroken shot; luma 99±10, contrast 24±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · kingdom: the yard at dusk: the Eelman sits in the throne facing right, the wire rising from it to upper right. static wide; sepia engraving collage, mid-key (luma 99, contrast 24); road bed (low-passed river hum); found voice enters 2.01 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Somebody answered!'; 6.58 s, 01:01:32:22-01:01:39:12.

## P012 — 01:01:39:12 to 01:01:47:12
- **Patch Event**: the woman turns from profile to the lens and raises a hand to her chin, listening (8.00 s).
- **Base Patch Prompt**: Machine: Master or Slave?, 1941 · parlour: the woman turns from profile to the lens and raises a hand to her chin, listening.
- **Clarified Prompt**: 8.00 s. Entities: woman in apron, window curtains, mantel clock. the woman turns from profile to the lens and raises a hand to her chin, listening. one unbroken shot. subtitle "I've got an answer today.", under it 'answers: Somebody answered!'.
- **Cinematic Prompt**: static medium shot; black-and-white, low-key (luma 71, contrast 46); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 4.85 s before the sentence so the room is established; the sentence (1.15 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 71±10, contrast 46±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Machine: Master or Slave?, 1941 · parlour: the woman turns from profile to the lens and raises a hand to her chin, listening. static medium shot; black-and-white, low-key (luma 71, contrast 46); source production sound only; the same sentence at 4.85 s for 1.15 s; one unbroken shot; subtitle "I've got an answer today.", under it 'answers: Somebody answered!'; 8.00 s, 01:01:39:12-01:01:47:12.

## P013 — 01:01:47:12 to 01:01:56:10
- **Patch Event**: the Vulture large at left; vultures settle on the poles above the wall, one by one (8.92 s).
- **Base Patch Prompt**: Part II · boundary: one vulture on every pole: the Vulture large at left; vultures settle on the poles above the wall, one by one.
- **Clarified Prompt**: 8.92 s. Entities: The Meteorite Vulture, vultures on poles, stone wall with iron faces. the Vulture large at left; vultures settle on the poles above the wall, one by one. one unbroken shot; held trigger: accumulative entry: vultures land on the poles one by one. subtitle 'Something did.'.
- **Cinematic Prompt**: static wide; accumulative arrivals; sepia engraving collage, high-key (luma 148, contrast 41); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.86 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 214 frames at 24 fps; one unbroken shot; held trigger: accumulative entry: vultures land on the poles one by one; luma 148±10, contrast 41±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · boundary: one vulture on every pole: the Vulture large at left; vultures settle on the poles above the wall, one by one. static wide; accumulative arrivals; sepia engraving collage, high-key (luma 148, contrast 41); road bed (low-passed river hum); found voice enters 2.86 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: accumulative entry: vultures land on the poles one by one; subtitle 'Something did.'; 8.92 s, 01:01:47:12-01:01:56:10.

## P014 — 01:01:56:10 to 01:02:02:10
- **Patch Event**: an aircraft banks away across grey cloud and shrinks; the last frame holds (6.00 s).
- **Base Patch Prompt**: Electronics at Work, 1943 · open sky: an aircraft banks away across grey cloud and shrinks; the last frame holds.
- **Clarified Prompt**: 6.00 s. Entities: twin-engine aircraft, cloud. an aircraft banks away across grey cloud and shrinks; the last frame holds. one unbroken shot; held trigger: hold: last frame held 3.38 s (the shot is 2.7 s, under the floor); source frame jump at 1.33 s. subtitle "Here's what happened.", under it 'answers: Something did.'.
- **Cinematic Prompt**: camera follows the aircraft; held last frame 3.38 s; black-and-white, mid-key (luma 94, contrast 18); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.29 s before the sentence so the room is established; the sentence (1.36 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; one unbroken shot; held trigger: hold: last frame held 3.38 s (the shot is 2.7 s, under the floor); source frame jump at 1.33 s; luma 94±10, contrast 18±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Electronics at Work, 1943 · open sky: an aircraft banks away across grey cloud and shrinks; the last frame holds. camera follows the aircraft; held last frame 3.38 s; black-and-white, mid-key (luma 94, contrast 18); source production sound only; the same sentence at 0.29 s for 1.36 s; one unbroken shot; held trigger: hold: last frame held 3.38 s (the shot is 2.7 s, under the floor); source frame jump at 1.33 s; subtitle "Here's what happened.", under it 'answers: Something did.'; 6.00 s, 01:01:56:10-01:02:02:10.

## P015 — 01:02:02:10 to 01:02:09:00
- **Patch Event**: the Eelman in the throne, head turned up the wire (6.58 s).
- **Base Patch Prompt**: Part II · kingdom: after the answer: the Eelman in the throne, head turned up the wire.
- **Clarified Prompt**: 6.58 s. Entities: The Eelman, throne, wire to the pole. the Eelman in the throne, head turned up the wire. one unbroken shot. subtitle 'It said just what I said.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 92, contrast 22); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.83 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 158 frames at 24 fps; one unbroken shot; luma 92±10, contrast 22±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · kingdom: after the answer: the Eelman in the throne, head turned up the wire. static wide; sepia engraving collage, mid-key (luma 92, contrast 22); road bed (low-passed river hum); found voice enters 1.83 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'It said just what I said.'; 6.58 s, 01:02:02:10-01:02:09:00.

## P016 — 01:02:09:00 to 01:02:17:00
- **Patch Event**: the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him (8.00 s).
- **Base Patch Prompt**: What to Do on a Date, 1950 · hallway: the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him.
- **Clarified Prompt**: 8.00 s. Entities: teenage boy, banister, second boy (striped shirt). the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him. one unbroken shot; held trigger: entry: a second boy enters frame right at about 6 s. subtitle 'You heard what I said.', under it 'answers: It said just what I said.'.
- **Cinematic Prompt**: static medium shot; entry frame right; black-and-white, high-key (luma 152, contrast 54); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.55 s before the sentence so the room is established; the sentence (1.61 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; held trigger: entry: a second boy enters frame right at about 6 s; luma 152±10, contrast 54±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: What to Do on a Date, 1950 · hallway: the boy leans on the banister speaking off right; a second boy enters frame right; the first stands to meet him. static medium shot; entry frame right; black-and-white, high-key (luma 152, contrast 54); source production sound only; the same sentence at 2.55 s for 1.61 s; one unbroken shot; held trigger: entry: a second boy enters frame right at about 6 s; subtitle 'You heard what I said.', under it 'answers: It said just what I said.'; 8.00 s, 01:02:09:00-01:02:17:00.

## P017 — 01:02:17:00 to 01:02:24:17
- **Patch Event**: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge (7.71 s).
- **Base Patch Prompt**: Part III · dawn: the hill: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
- **Clarified Prompt**: 7.71 s. Entities: The Meteorite Vulture, The Eelman, posts, road of small cars. vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. one unbroken shot. subtitle 'There it runs.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 116, contrast 30); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.64 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 185 frames at 24 fps; one unbroken shot; luma 116±10, contrast 30±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · dawn: the hill: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. static wide; sepia engraving collage, mid-key (luma 116, contrast 30); road bed (low-passed river hum); found voice enters 2.64 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'There it runs.'; 7.71 s, 01:02:17:00-01:02:24:17.

## P018 — 01:02:24:17 to 01:02:32:17
- **Patch Event**: boys run and scramble across the grass; a ball rises at the end (8.00 s).
- **Base Patch Prompt**: Fun That Builds Good Health, 1950 · playing field: boys run and scramble across the grass; a ball rises at the end.
- **Clarified Prompt**: 8.00 s. Entities: boys playing a field game, ball, trees. boys run and scramble across the grass; a ball rises at the end. one unbroken shot. subtitle 'Look at them run.', under it 'answers: There it runs.'.
- **Cinematic Prompt**: camera pans with the play; registration lost to subject motion; black-and-white, mid-key (luma 127, contrast 69); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.92 s before the sentence so the room is established; the sentence (0.70 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 127±10, contrast 69±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Fun That Builds Good Health, 1950 · playing field: boys run and scramble across the grass; a ball rises at the end. camera pans with the play; registration lost to subject motion; black-and-white, mid-key (luma 127, contrast 69); source production sound only; the same sentence at 2.92 s for 0.70 s; one unbroken shot; subtitle 'Look at them run.', under it 'answers: There it runs.'; 8.00 s, 01:02:24:17-01:02:32:17.

## P019 — 01:02:32:17 to 01:02:39:17
- **Patch Event**: the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below (7.00 s).
- **Base Patch Prompt**: Part III · machines: the hill: the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below.
- **Clarified Prompt**: 7.00 s. Entities: water tower, saw wheel, throne, road of cars. the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below. one unbroken shot. subtitle 'Exactly!'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 147, contrast 34); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the water tower as the frame's anchor; the borrowed voice lands at 1.70 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 168 frames at 24 fps; one unbroken shot; luma 147±10, contrast 34±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · machines: the hill: the hill with the water tower, the saw wheel on its pole and the throne; the road of cars below. static wide; sepia engraving collage, high-key (luma 147, contrast 34); road bed (low-passed river hum); found voice enters 1.70 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Exactly!'; 7.00 s, 01:02:32:17-01:02:39:17.

## P020 — 01:02:39:17 to 01:02:47:17
- **Patch Event**: the boy faces the woman and speaks, mouth wide on the last words (8.00 s).
- **Base Patch Prompt**: Don't Be Afraid, 1953 · living room: the boy faces the woman and speaks, mouth wide on the last words.
- **Clarified Prompt**: 8.00 s. Entities: woman (back to lens), boy. the boy faces the woman and speaks, mouth wide on the last words. one unbroken shot. subtitle "But that's a good example of exactly what I mean.", under it 'answers: Exactly!'.
- **Cinematic Prompt**: static over-the-shoulder; black-and-white, mid-key (luma 88, contrast 45); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 5.07 s before the sentence so the room is established; the sentence (2.34 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 88±10, contrast 45±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Don't Be Afraid, 1953 · living room: the boy faces the woman and speaks, mouth wide on the last words. static over-the-shoulder; black-and-white, mid-key (luma 88, contrast 45); source production sound only; the same sentence at 5.07 s for 2.34 s; one unbroken shot; subtitle "But that's a good example of exactly what I mean.", under it 'answers: Exactly!'; 8.00 s, 01:02:39:17-01:02:47:17.

## P021 — 01:02:47:17 to 01:02:57:15
- **Patch Event**: the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road (9.92 s).
- **Base Patch Prompt**: Part III · the held scene: the machines at work: the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road.
- **Clarified Prompt**: 9.92 s. Entities: water tower, saw wheel, engraved machine, hooks. the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road. one unbroken shot; held trigger: entry: the engraved machine enters the sky and lowers hooks (the held scene's own event). subtitle 'Exactly.'.
- **Cinematic Prompt**: static wide; accumulative machine event; sepia engraving collage, high-key (luma 144, contrast 36); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the water tower as the frame's anchor; the borrowed voice lands at 3.49 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 238 frames at 24 fps; one unbroken shot; held trigger: entry: the engraved machine enters the sky and lowers hooks (the held scene's own event); luma 144±10, contrast 36±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · the held scene: the machines at work: the saw wheel spins; the engraved machine crosses the sky and lowers a rank of hooks over the road. static wide; accumulative machine event; sepia engraving collage, high-key (luma 144, contrast 36); road bed (low-passed river hum); found voice enters 3.49 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: entry: the engraved machine enters the sky and lowers hooks (the held scene's own event); subtitle 'Exactly.'; 9.92 s, 01:02:47:17-01:02:57:15.

## P022 — 01:02:57:15 to 01:03:05:15
- **Patch Event**: over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end (8.00 s).
- **Base Patch Prompt**: Speeding Speech, 1950 · animated chart: over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end.
- **Clarified Prompt**: 8.00 s. Entities: animated map, relay towers, link lines. over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end. one unbroken shot; held trigger: light: the image falls toward black in the last second. subtitle 'Just like that.', under it 'answers: Exactly.'.
- **Cinematic Prompt**: locked frame; fade toward dark; black-and-white, mid-key (luma 82, contrast 32); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.88 s before the sentence so the room is established; the sentence (0.80 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; held trigger: light: the image falls toward black in the last second; luma 82±10, contrast 32±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Speeding Speech, 1950 · animated chart: over an aerial photo, relay-tower icons are joined by drawn lines; the image darkens to near black at the end. locked frame; fade toward dark; black-and-white, mid-key (luma 82, contrast 32); source production sound only; the same sentence at 2.88 s for 0.80 s; one unbroken shot; held trigger: light: the image falls toward black in the last second; subtitle 'Just like that.', under it 'answers: Exactly.'; 8.00 s, 01:02:57:15-01:03:05:15.

## P023 — 01:03:05:15 to 01:03:12:22
- **Patch Event**: the vulture large at left on a post; a line of cars on the road, one painted red (7.29 s).
- **Base Patch Prompt**: Part III · thirteen: the road: the vulture large at left on a post; a line of cars on the road, one painted red.
- **Clarified Prompt**: 7.29 s. Entities: The Meteorite Vulture, road of cars, one red car. the vulture large at left on a post; a line of cars on the road, one painted red. one unbroken shot. subtitle 'A loose part.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 141, contrast 37); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 2.18 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 175 frames at 24 fps; one unbroken shot; luma 141±10, contrast 37±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · thirteen: the road: the vulture large at left on a post; a line of cars on the road, one painted red. static wide; sepia engraving collage, high-key (luma 141, contrast 37); road bed (low-passed river hum); found voice enters 2.18 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'A loose part.'; 7.29 s, 01:03:05:15-01:03:12:22.

## P024 — 01:03:12:22 to 01:03:19:15
- **Patch Event**: a boy walks from the stairs behind the table to the far side; the family is at dinner (6.71 s).
- **Base Patch Prompt**: Good Eating Habits, 1951 · dining room: a boy walks from the stairs behind the table to the far side; the family is at dinner.
- **Clarified Prompt**: 6.71 s. Entities: boy, man, woman, girl, dining table. a boy walks from the stairs behind the table to the far side; the family is at dinner. one unbroken shot. subtitle 'Or rather part of it.', under it 'answers: A loose part.'.
- **Cinematic Prompt**: camera follows the boy left to right; black-and-white, mid-key (luma 103, contrast 50); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 3.07 s before the sentence so the room is established; the sentence (1.44 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 161 frames at 24 fps; one unbroken shot; luma 103±10, contrast 50±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Good Eating Habits, 1951 · dining room: a boy walks from the stairs behind the table to the far side; the family is at dinner. camera follows the boy left to right; black-and-white, mid-key (luma 103, contrast 50); source production sound only; the same sentence at 3.07 s for 1.44 s; one unbroken shot; subtitle 'Or rather part of it.', under it 'answers: A loose part.'; 6.71 s, 01:03:12:22-01:03:19:15.

## P025 — 01:03:19:15 to 01:03:25:15
- **Patch Event**: rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002 (6.00 s).
- **Base Patch Prompt**: Part III · interlude: the switchboard: rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002.
- **Clarified Prompt**: 6.00 s. Entities: switchboard of lamps, crossing wires, date board. rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002. one unbroken shot; held trigger: light and time: lamp rows light in turn; the board steps 1997 -> 2000 -> 2002. subtitle 'Always on the line.'.
- **Cinematic Prompt**: locked frame; light and date changes inside; sepia engraving collage, mid-key (luma 82, contrast 30); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the switchboard of lamps as the frame's anchor; the borrowed voice lands at 1.52 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; one unbroken shot; held trigger: light and time: lamp rows light in turn; the board steps 1997 -> 2000 -> 2002; luma 82±10, contrast 30±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · interlude: the switchboard: rows of lamps on a wired grid; one row lights at a time while the board counts THE KINGDOM 1997, 2000, 2002. locked frame; light and date changes inside; sepia engraving collage, mid-key (luma 82, contrast 30); road bed (low-passed river hum); found voice enters 1.52 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: light and time: lamp rows light in turn; the board steps 1997 -> 2000 -> 2002; subtitle 'Always on the line.'; 6.00 s, 01:03:19:15-01:03:25:15.

## P026 — 01:03:25:15 to 01:03:31:15
- **Patch Event**: the path holds empty; the hare streaks through; the path holds empty again (6.00 s).
- **Base Patch Prompt**: The Hare and the Tortoise, 1947 · woodland path: the path holds empty; the hare streaks through; the path holds empty again.
- **Clarified Prompt**: 6.00 s. Entities: pine undergrowth, hare. the path holds empty; the hare streaks through; the path holds empty again. one unbroken shot; held trigger: hold: first frame held 1.42 s and last frame 3.17 s (the shot is 1.8 s, under the floor); the hare crosses between. subtitle 'Swiftly down toward the finish line.', under it 'answers: Always on the line.'.
- **Cinematic Prompt**: static; held first frame 1.42 s, held last frame 3.17 s; black-and-white, mid-key (luma 88, contrast 39); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.68 s before the sentence so the room is established; the sentence (1.79 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; one unbroken shot; held trigger: hold: first frame held 1.42 s and last frame 3.17 s (the shot is 1.8 s, under the floor); the hare crosses between; luma 88±10, contrast 39±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: The Hare and the Tortoise, 1947 · woodland path: the path holds empty; the hare streaks through; the path holds empty again. static; held first frame 1.42 s, held last frame 3.17 s; black-and-white, mid-key (luma 88, contrast 39); source production sound only; the same sentence at 1.68 s for 1.79 s; one unbroken shot; held trigger: hold: first frame held 1.42 s and last frame 3.17 s (the shot is 1.8 s, under the floor); the hare crosses between; subtitle 'Swiftly down toward the finish line.', under it 'answers: Always on the line.'; 6.00 s, 01:03:25:15-01:03:31:15.

## P027 — 01:03:31:15 to 01:03:38:03
- **Patch Event**: the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000 (6.50 s).
- **Base Patch Prompt**: Part IV · building: the rig: the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000.
- **Clarified Prompt**: 6.50 s. Entities: The Superstructure rig, The Meteorite Vulture, The Eelman, date board. the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000. one unbroken shot; held trigger: time: the date board turns 1999 -> 2000. subtitle 'Finished!'.
- **Cinematic Prompt**: static wide; date change inside; sepia engraving collage, high-key (luma 141, contrast 40); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Superstructure rig as the frame's anchor; the borrowed voice lands at 1.83 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 156 frames at 24 fps; one unbroken shot; held trigger: time: the date board turns 1999 -> 2000; luma 141±10, contrast 40±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · building: the rig: the rig of booms, boiler and gears; the vulture on the line; the board turns from 1999 to 2000. static wide; date change inside; sepia engraving collage, high-key (luma 141, contrast 40); road bed (low-passed river hum); found voice enters 1.83 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: time: the date board turns 1999 -> 2000; subtitle 'Finished!'; 6.50 s, 01:03:31:15-01:03:38:03.

## P028 — 01:03:38:03 to 01:03:44:03
- **Patch Event**: the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end (6.00 s).
- **Base Patch Prompt**: Working Together, 1951 · office: the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end.
- **Clarified Prompt**: 6.00 s. Entities: man in suit, second man (back to lens), desk, window blinds. the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end. one unbroken shot; held trigger: hold: first frame held 1.38 s; entry: a figure crosses the foreground at the end. subtitle "No, I guess that's all for today.", under it 'answers: Finished!'.
- **Cinematic Prompt**: static over-the-shoulder; held first frame 1.38 s; black-and-white, mid-key (luma 94, contrast 48); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 3.04 s before the sentence so the room is established; the sentence (1.52 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; one unbroken shot; held trigger: hold: first frame held 1.38 s; entry: a figure crosses the foreground at the end; luma 94±10, contrast 48±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Working Together, 1951 · office: the man in the suit across the desk speaks to the man in the foreground; a figure crosses foreground at the end. static over-the-shoulder; held first frame 1.38 s; black-and-white, mid-key (luma 94, contrast 48); source production sound only; the same sentence at 3.04 s for 1.52 s; one unbroken shot; held trigger: hold: first frame held 1.38 s; entry: a figure crosses the foreground at the end; subtitle "No, I guess that's all for today.", under it 'answers: Finished!'; 6.00 s, 01:03:38:03-01:03:44:03.

## P029 — 01:03:44:03 to 01:03:54:03
- **Patch Event**: covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left (10.00 s).
- **Base Patch Prompt**: Part IV · the Sewer Brick Road: covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left.
- **Clarified Prompt**: 10.00 s. Entities: road of dated iron covers, The Meteorite Vulture, The Eelman, figures on the road. covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left. one unbroken shot. subtitle 'It keeps the road clean.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 143, contrast 42); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the road of dated iron covers as the frame's anchor; the borrowed voice lands at 3.00 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 240 frames at 24 fps; one unbroken shot; luma 143±10, contrast 42±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · the Sewer Brick Road: covers dated 1997-2002 recede to the rig; small figures walk the road; the vulture on its post at left. static wide; sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 3.00 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'It keeps the road clean.'; 10.00 s, 01:03:44:03-01:03:54:03.

## P030 — 01:03:54:03 to 01:04:00:14
- **Patch Event**: ants move over and between a heap of pupae (6.46 s).
- **Base Patch Prompt**: Ant City, 1949 · macro, inside a nest: ants move over and between a heap of pupae.
- **Clarified Prompt**: 6.46 s. Entities: ant pupae, ants. ants move over and between a heap of pupae. one unbroken shot. subtitle 'They are street cleaners inside the city.', under it 'answers: It keeps the road clean.'.
- **Cinematic Prompt**: static macro; black-and-white, low-key (luma 43, contrast 47); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 4.05 s before the sentence so the room is established; the sentence (2.10 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 155 frames at 24 fps; one unbroken shot; luma 43±10, contrast 47±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Ant City, 1949 · macro, inside a nest: ants move over and between a heap of pupae. static macro; black-and-white, low-key (luma 43, contrast 47); source production sound only; the same sentence at 4.05 s for 2.10 s; one unbroken shot; subtitle 'They are street cleaners inside the city.', under it 'answers: It keeps the road clean.'; 6.46 s, 01:03:54:03-01:04:00:14.

## P031 — 01:04:00:14 to 01:04:07:00
- **Patch Event**: the rig close: booms, press, signal lamps; the Eelman on the line at left (6.42 s).
- **Base Patch Prompt**: Part IV · machine: the rig close: the rig close: booms, press, signal lamps; the Eelman on the line at left.
- **Clarified Prompt**: 6.42 s. Entities: the rig (the Dogmatizer's house), press, signal lamps, The Eelman. the rig close: booms, press, signal lamps; the Eelman on the line at left. one unbroken shot. subtitle 'Good morning.'.
- **Cinematic Prompt**: static; sepia engraving collage, mid-key (luma 134, contrast 46); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the the rig (the Dogmatizer's house) as the frame's anchor; the borrowed voice lands at 1.70 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 154 frames at 24 fps; one unbroken shot; luma 134±10, contrast 46±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · machine: the rig close: the rig close: booms, press, signal lamps; the Eelman on the line at left. static; sepia engraving collage, mid-key (luma 134, contrast 46); road bed (low-passed river hum); found voice enters 1.70 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Good morning.'; 6.42 s, 01:04:00:14-01:04:07:00.

## P032 — 01:04:07:00 to 01:04:15:00
- **Patch Event**: bridges emerge through haze over rooftops; the last frame holds while the narration finishes (8.00 s).
- **Base Patch Prompt**: Valley Town, 1940 · river valley at morning: bridges emerge through haze over rooftops; the last frame holds while the narration finishes.
- **Clarified Prompt**: 8.00 s. Entities: industrial valley, steel truss bridges, rooftops, haze. bridges emerge through haze over rooftops; the last frame holds while the narration finishes. one unbroken shot; held trigger: hold: last frame held 1.33 s (the narration runs over the source's cut). subtitle 'Fine morning, good times.', under it 'answers: Good morning.'.
- **Cinematic Prompt**: slow pan right; held last frame 1.33 s; black-and-white, mid-key (luma 96, contrast 57); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 5.93 s before the sentence so the room is established; the sentence (1.76 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; held trigger: hold: last frame held 1.33 s (the narration runs over the source's cut); luma 96±10, contrast 57±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Valley Town, 1940 · river valley at morning: bridges emerge through haze over rooftops; the last frame holds while the narration finishes. slow pan right; held last frame 1.33 s; black-and-white, mid-key (luma 96, contrast 57); source production sound only; the same sentence at 5.93 s for 1.76 s; one unbroken shot; held trigger: hold: last frame held 1.33 s (the narration runs over the source's cut); subtitle 'Fine morning, good times.', under it 'answers: Good morning.'; 8.00 s, 01:04:07:00-01:04:15:00.

## P033 — 01:04:15:00 to 01:04:21:17
- **Patch Event**: the vulture at left on a post; the Eelman on the line above; cars below (6.71 s).
- **Base Patch Prompt**: Part IV · the river of cars: the vulture at left on a post; the Eelman on the line above; cars below.
- **Clarified Prompt**: 6.71 s. Entities: The Meteorite Vulture, The Eelman, road of cars. the vulture at left on a post; the Eelman on the line above; cars below. one unbroken shot. subtitle 'We shall see.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 145, contrast 37); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.58 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 161 frames at 24 fps; one unbroken shot; luma 145±10, contrast 37±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · the river of cars: the vulture at left on a post; the Eelman on the line above; cars below. static wide; sepia engraving collage, high-key (luma 145, contrast 37); road bed (low-passed river hum); found voice enters 1.58 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'We shall see.'; 6.71 s, 01:04:15:00-01:04:21:17.

## P034 — 01:04:21:17 to 01:04:29:17
- **Patch Event**: two hands lift a paper strip off a metal rod and turn it to show a scorch line (8.00 s).
- **Base Patch Prompt**: Science in Action: The Flow of Heat, 1956 · bench: two hands lift a paper strip off a metal rod and turn it to show a scorch line.
- **Clarified Prompt**: 8.00 s. Entities: hands, metal rod, paper strip. two hands lift a paper strip off a metal rod and turn it to show a scorch line. one unbroken shot. subtitle "Let's take the paper up and we see what happens.", under it 'answers: We shall see.'.
- **Cinematic Prompt**: static insert close-up; black-and-white, mid-key (luma 119, contrast 43); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.26 s before the sentence so the room is established; the sentence (2.35 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 119±10, contrast 43±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Science in Action: The Flow of Heat, 1956 · bench: two hands lift a paper strip off a metal rod and turn it to show a scorch line. static insert close-up; black-and-white, mid-key (luma 119, contrast 43); source production sound only; the same sentence at 2.26 s for 2.35 s; one unbroken shot; subtitle "Let's take the paper up and we see what happens.", under it 'answers: We shall see.'; 8.00 s, 01:04:21:17-01:04:29:17.

## P035 — 01:04:29:17 to 01:04:36:05
- **Patch Event**: an engraved house among trees; a small figure sits on the porch; the vulture at lower left (6.50 s).
- **Base Patch Prompt**: Part IV · thirteen: the porch: an engraved house among trees; a small figure sits on the porch; the vulture at lower left.
- **Clarified Prompt**: 6.50 s. Entities: house with porch, Number Thirteen (small, on the porch), The Meteorite Vulture (small). an engraved house among trees; a small figure sits on the porch; the vulture at lower left. one unbroken shot. subtitle 'He sits on his porch.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 118, contrast 55); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the house with porch as the frame's anchor; the borrowed voice lands at 1.79 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 156 frames at 24 fps; one unbroken shot; luma 118±10, contrast 55±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · thirteen: the porch: an engraved house among trees; a small figure sits on the porch; the vulture at lower left. static wide; sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.79 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'He sits on his porch.'; 6.50 s, 01:04:29:17-01:04:36:05.

## P036 — 01:04:36:05 to 01:04:44:05
- **Patch Event**: a shoulder passes out of frame right, uncovering a boy seated at a desk, writing (8.00 s).
- **Base Patch Prompt**: Act Your Age, 1949 · classroom: a shoulder passes out of frame right, uncovering a boy seated at a desk, writing.
- **Clarified Prompt**: 8.00 s. Entities: figure in foreground (shoulder), boy at desk, classroom desks. a shoulder passes out of frame right, uncovering a boy seated at a desk, writing. one unbroken shot; held trigger: exit: the foreground figure leaves frame right. subtitle 'He was sitting right there.', under it 'answers: He sits on his porch.'.
- **Cinematic Prompt**: static; foreground wipe; black-and-white, mid-key (luma 140, contrast 41); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.55 s before the sentence so the room is established; the sentence (1.62 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; held trigger: exit: the foreground figure leaves frame right; luma 140±10, contrast 41±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Act Your Age, 1949 · classroom: a shoulder passes out of frame right, uncovering a boy seated at a desk, writing. static; foreground wipe; black-and-white, mid-key (luma 140, contrast 41); source production sound only; the same sentence at 2.55 s for 1.62 s; one unbroken shot; held trigger: exit: the foreground figure leaves frame right; subtitle 'He was sitting right there.', under it 'answers: He sits on his porch.'; 8.00 s, 01:04:36:05-01:04:44:05.

## P037 — 01:04:44:05 to 01:04:50:17
- **Patch Event**: the same porch, the figure seated; nothing crosses frame (6.50 s).
- **Base Patch Prompt**: Part IV · thirteen: the porch, held: the same porch, the figure seated; nothing crosses frame.
- **Clarified Prompt**: 6.50 s. Entities: house with porch, Number Thirteen (small, on the porch). the same porch, the figure seated; nothing crosses frame. one unbroken shot. subtitle 'An idea.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 118, contrast 55); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the house with porch as the frame's anchor; the borrowed voice lands at 1.84 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 156 frames at 24 fps; one unbroken shot; luma 118±10, contrast 55±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · thirteen: the porch, held: the same porch, the figure seated; nothing crosses frame. static wide; sepia engraving collage, mid-key (luma 118, contrast 55); road bed (low-passed river hum); found voice enters 1.84 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'An idea.'; 6.50 s, 01:04:44:05-01:04:50:17.

## P038 — 01:04:50:17 to 01:04:58:17
- **Patch Event**: the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot (8.00 s).
- **Base Patch Prompt**: Dating: Do's and Don'ts, 1949 · hallway (colour): the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot.
- **Clarified Prompt**: 8.00 s. Entities: young man in dark coat, boy in white shirt, stairs. the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot. one unbroken shot; held trigger: entry: the boy in white enters left at about 3.5 s. subtitle "That's the general idea.", under it 'answers: An idea.'.
- **Cinematic Prompt**: camera follows right; registration lost to movement; colour, mid-key (luma 108, contrast 52); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.76 s before the sentence so the room is established; the sentence (1.50 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; held trigger: entry: the boy in white enters left at about 3.5 s; luma 108±10, contrast 52±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Dating: Do's and Don'ts, 1949 · hallway (colour): the young man, head down, crosses right to the stairs; the boy in white enters left; they meet at the stair foot. camera follows right; registration lost to movement; colour, mid-key (luma 108, contrast 52); source production sound only; the same sentence at 0.76 s for 1.50 s; one unbroken shot; held trigger: entry: the boy in white enters left at about 3.5 s; subtitle "That's the general idea.", under it 'answers: An idea.'; 8.00 s, 01:04:50:17-01:04:58:17.

## P039 — 01:04:58:17 to 01:05:05:03
- **Patch Event**: a single car with a figure inside drives right across the frame and leaves it (6.42 s).
- **Base Patch Prompt**: Part IV · one car on the road: a single car with a figure inside drives right across the frame and leaves it.
- **Clarified Prompt**: 6.42 s. Entities: car, driver, road. a single car with a figure inside drives right across the frame and leaves it. one unbroken shot; held trigger: exit: the car leaves frame right. subtitle 'Slower.'.
- **Cinematic Prompt**: static wide; subject exits right; sepia engraving collage, high-key (luma 148, contrast 37); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the car as the frame's anchor; the borrowed voice lands at 1.24 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 154 frames at 24 fps; one unbroken shot; held trigger: exit: the car leaves frame right; luma 148±10, contrast 37±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · one car on the road: a single car with a figure inside drives right across the frame and leaves it. static wide; subject exits right; sepia engraving collage, high-key (luma 148, contrast 37); road bed (low-passed river hum); found voice enters 1.24 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; one unbroken shot; held trigger: exit: the car leaves frame right; subtitle 'Slower.'; 6.42 s, 01:04:58:17-01:05:05:03.

## P040 — 01:05:05:03 to 01:05:11:04
- **Patch Event**: the vertical channels of the matrix magazine; mechanism moves behind them (6.04 s).
- **Base Patch Prompt**: Typesetting: Linotype, 1960 · machine detail: the vertical channels of the matrix magazine; mechanism moves behind them.
- **Clarified Prompt**: 6.04 s. Entities: Linotype magazine, brass matrix channels. the vertical channels of the matrix magazine; mechanism moves behind them. one unbroken shot. subtitle "Now we'll see the whole operation in slow motion.", under it 'answers: Slower.'.
- **Cinematic Prompt**: static close-up; black-and-white, mid-key (luma 131, contrast 42); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.18 s before the sentence so the room is established; the sentence (2.92 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 145 frames at 24 fps; one unbroken shot; luma 131±10, contrast 42±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Typesetting: Linotype, 1960 · machine detail: the vertical channels of the matrix magazine; mechanism moves behind them. static close-up; black-and-white, mid-key (luma 131, contrast 42); source production sound only; the same sentence at 0.18 s for 2.92 s; one unbroken shot; subtitle "Now we'll see the whole operation in slow motion.", under it 'answers: Slower.'; 6.04 s, 01:05:05:03-01:05:11:04.

## P041 — 01:05:11:04 to 01:05:18:09
- **Patch Event**: the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above (7.21 s).
- **Base Patch Prompt**: Part V · bus: the hill: the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above.
- **Clarified Prompt**: 7.21 s. Entities: eelMobile bus, The Eelman, The Meteorite Vulture, date board 2007. the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above. one unbroken shot. subtitle 'Get on!'.
- **Cinematic Prompt**: static wide; sepia engraving collage, high-key (luma 147, contrast 44); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the eelMobile bus as the frame's anchor; the borrowed voice lands at 2.05 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 173 frames at 24 fps; one unbroken shot; luma 147±10, contrast 44±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part V · bus: the hill: the blue-and-white bus with an eel head for a bonnet; the vulture at its back; the Eelman above. static wide; sepia engraving collage, high-key (luma 147, contrast 44); road bed (low-passed river hum); found voice enters 2.05 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Get on!'; 7.21 s, 01:05:11:04-01:05:18:09.

## P042 — 01:05:18:09 to 01:05:25:18
- **Patch Event**: four people sit in a row bent over, changing shoes (7.38 s).
- **Base Patch Prompt**: Let's Go Bowling, 1955 · bowling-alley lounge: four people sit in a row bent over, changing shoes.
- **Clarified Prompt**: 7.38 s. Entities: two women, two men, bowling shoes. four people sit in a row bent over, changing shoes. one unbroken shot. subtitle "Hey, let's get a move on.", under it 'answers: Get on!'.
- **Cinematic Prompt**: static wide; black-and-white, low-key (luma 74, contrast 40); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 3.31 s before the sentence so the room is established; the sentence (1.68 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 177 frames at 24 fps; one unbroken shot; luma 74±10, contrast 40±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Let's Go Bowling, 1955 · bowling-alley lounge: four people sit in a row bent over, changing shoes. static wide; black-and-white, low-key (luma 74, contrast 40); source production sound only; the same sentence at 3.31 s for 1.68 s; one unbroken shot; subtitle "Hey, let's get a move on.", under it 'answers: Get on!'; 7.38 s, 01:05:18:09-01:05:25:18.

## P043 — 01:05:25:18 to 01:05:32:01
- **Patch Event**: on the framed inner screen, a band and ranks march toward the lens (6.29 s).
- **Base Patch Prompt**: Part V · bateman: the steel cinema: on the framed inner screen, a band and ranks march toward the lens.
- **Clarified Prompt**: 6.29 s. Entities: framed inner screen, marching band and troops. on the framed inner screen, a band and ranks march toward the lens. one unbroken shot. subtitle 'Crowds.'.
- **Cinematic Prompt**: static frame-within-frame; sepia engraving collage, mid-key (luma 125, contrast 59); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the framed inner screen as the frame's anchor; the borrowed voice lands at 1.52 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 151 frames at 24 fps; one unbroken shot; luma 125±10, contrast 59±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part V · bateman: the steel cinema: on the framed inner screen, a band and ranks march toward the lens. static frame-within-frame; sepia engraving collage, mid-key (luma 125, contrast 59); road bed (low-passed river hum); found voice enters 1.52 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; one unbroken shot; subtitle 'Crowds.'; 6.29 s, 01:05:25:18-01:05:32:01.

## P044 — 01:05:32:01 to 01:05:40:01
- **Patch Event**: painted signs tumble through frame, then stylised city silhouettes (8.00 s).
- **Base Patch Prompt**: Man of Action, 1955 · animated (colour): painted signs tumble through frame, then stylised city silhouettes.
- **Clarified Prompt**: 8.00 s. Entities: NEIGHBORHOOD GROUPS ASK CITY PLAN sign, TONIGHT sign, city silhouettes. painted signs tumble through frame, then stylised city silhouettes. one unbroken shot. subtitle 'More groups, more organizations joining in.', under it 'answers: Crowds.'.
- **Cinematic Prompt**: animated, no cut; registration lost to animation; colour, mid-key (luma 111, contrast 59); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 4.62 s before the sentence so the room is established; the sentence (2.10 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 111±10, contrast 59±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Man of Action, 1955 · animated (colour): painted signs tumble through frame, then stylised city silhouettes. animated, no cut; registration lost to animation; colour, mid-key (luma 111, contrast 59); source production sound only; the same sentence at 4.62 s for 2.10 s; one unbroken shot; subtitle 'More groups, more organizations joining in.', under it 'answers: Crowds.'; 8.00 s, 01:05:32:01-01:05:40:01.

## P045 — 01:05:40:01 to 01:05:48:01
- **Patch Event**: cream card listing the films used (8.00 s).
- **Base Patch Prompt**: end card: cream card listing the films used.
- **Clarified Prompt**: 8.00 s. Entities: end card. cream card listing the films used. one unbroken shot. card text only.
- **Cinematic Prompt**: locked frame, no motion; cream card, high-key (luma 224, contrast 19); flat cream, serif type.
- **Director Prompt**: hold; let the sound carry.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; one unbroken shot; luma 224±10, contrast 19±10; patch must stay inside 6-12 s.
- **Master Patch Prompt**: end card: cream card listing the films used. locked frame, no motion; cream card, high-key (luma 224, contrast 19); Eelman glide, then silence; one unbroken shot; card text only; 8.00 s, 01:05:40:01-01:05:48:01.

