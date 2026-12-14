# CUTBASTARD-1 · THE FOUND CUT

CUTBASTARD-1 ONLINE. PATCH CARVING ACTIVE. O, A, B, E, F LIVE. C AND D LOCKED.

Film: found-cut.mp4 · 280.0 s · 6720 frames at 24 fps · 46 patches · programme starts 01:00:00:00.

---

# Matrix O



## Brutal Structural Diagnosis
- The cut is a strict two-stroke engine: 22 lines, each played as a collage patch (the series' picture, a borrowed voice) then an archive patch (the voice's own film, the same words again). Every pressure shift is a location swap; nothing else moves the structure.
- Patch law is breached by the sources, not the cut: 24 of 46 patches carry internal cuts. The collage patches inherit the series' shot/reverse coverage (vulture close / Eelman close / wide every 1.4-2 s); splitting them would make 1-3 s patches under the 6 s floor, so each is held as one patch and its cuts are logged.
- The voice is the only continuous entity across every pair. Picture never carries the handoff; sound does: the found sentence leaves the collage and is heard again at home one patch (6-8 s) later. Remove the subtitle and the A->B link is carried by the repeated words alone.
- Speaker identity is unstable by design: every line draws a different film, so a character changes voice on every line (the Eelman 11 voices, the Vulture 9, the Dogmatizer 2). Character continuity rests on the subtitle and the series picture, not on the voice.
- The archive patches answer by meaning, not by action: only P018 (boys running, for "There it runs.") shows the action of its line; elsewhere a hare bolts for "Always on the line" and a family dines for "Allow me". Any reconstruction that matches action to line is rebuilding a cut that does not exist.
- Archive windows overrun their source shot: measured cuts inside P002, P006, P024, P026, P028, P030, plus P010 and P020 by eye (soft transitions the detector misses). The source clips are single shots shorter than the 6 s floor plus lead; the window runs into the neighbouring shot.

## Olog Map
<The Found Cut> [is a] <diegetic field: the series yard and hill, opened onto the archive>
<diegetic field> [contains] <location: the collage world (yard, hill, road, rig, porch, steel cinema)>
<diegetic field> [contains] <location: the source films (22 films, 1940-1960)>
<entity: The Meteorite Vulture> [sits on] <pole or line, upper frame>
<entity: The Eelman> [lies at / rides on] <pole foot, throne, bus>
<entity: the found voice> [crosses] <threshold: the hard cut between collage and source>
<threshold: hard cut> [is marked by] <sound state: projector-gate ticks, last 0.4 s of every collage patch>
<action vector: the line> [travels] <collage patch -> archive patch>
<obstacle: shot length of the source clips> [forces] <archive windows to overrun their shot>
<obstacle: the series' own coverage> [forces] <internal cuts inside collage patches>
<camera relation: collage patches> [is] <mostly static frames with inherited cuts; P001 pushes in>
<camera relation: archive patches> [ranges] <static insert -> fairground ride with registration lost>
<light state: collage> [is] <sepia mid-key, luma 86-177>
<light state: archive> [is] <black-and-white low to mid key; colour in P004, P038, P044>
<sound state: collage patch> [is] <road bed + borrowed voice in room reverb>
<sound state: archive patch> [is] <source production sound, unaltered>
<beat> [is] <one line: collage patch + archive patch>
<macro unit> [is] <one series part: Prologue, Part II, Part III, Part IV, Part V>
<patch> [has duration] <6.00-8.00 s>
<patch trigger> [is always] <location change + sound-field swap>
<pressure shift> [is] <character speaks in borrowed voice -> voice reclaimed by its own film>
<reconstruction prompt> [must keep] <the repeated sentence across the pair>
<conform mapping> [is held in] <found-cut.json: rec_in/rec_out frames, source file, t_in/t_out>

## Structural Consequences
- Segmentation: macro unit = series part (5 units plus head and tail cards); beat = one line (alternating syntagma, collage/archive); patch = one side of the alternation.
- Primary patch trigger: location change with sound-field swap at every boundary (45 of 45 boundaries). Secondary triggers inside patches are logged, not cut on: inherited shot changes (collage) and shot overrun (archive).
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
    end_time: "01:00:06:00"
    location: "title card"
    entities_present: []
    action_summary: "cream card, set text: series name, \"The Found Cut\", count of lines and films"
    camera_relation: "locked frame"
    light_sound_state: "cream card, high-key (luma 227, contrast 21); bell chord"
    patch_trigger: "head of programme"
    rehydration_seed: "title card. cream card, set text: series name, \"The Found Cut\", count of lines and films. Camera: locked frame, no motion. Light: cream card, high-key (luma 227, contrast 21). Sound: bell chord."
  - patch_id: "P001"
    start_time: "01:00:06:00"
    end_time: "01:00:12:00"
    location: "Prologue · sheet: grey ground"
    entities_present: ["survey sheet", "brass telescope on tripod"]
    action_summary: "a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it"
    camera_relation: "slow push-in with upward drift; measured drift x-14 y+24 px (240 px frame)"
    light_sound_state: "sepia engraving collage, high-key (luma 177, contrast 70); road bed (low-passed river hum); found voice enters 1.60 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: card to collage world"
    rehydration_seed: "Prologue · sheet: grey ground. a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. Camera: slow push-in with upward drift. Light: sepia engraving collage, high-key (luma 177, contrast 70). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'They wrote it down, in numbers.'."
  - patch_id: "P002"
    start_time: "01:00:12:00"
    end_time: "01:00:18:00"
    location: "Singing Wires, 1951 · farmhouse room at night"
    entities_present: ["older man in apron (standing)", "young man (seated, writing)", "oil lamp", "notebook"]
    action_summary: "the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK"
    camera_relation: "static medium-wide; cut to insert close-up; measured drift x+85 y+0 px (240 px frame)"
    light_sound_state: "black-and-white, low-key (luma 51, contrast 63); source production sound only; the same sentence at 1.59 s for 2.82 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Singing Wires, 1951 · farmhouse room at night. the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK. Camera: static medium-wide; cut to insert close-up. Light: black-and-white, low-key (luma 51, contrast 63). Sound: source production sound only; the same sentence at 1.59 s for 2.82 s. Subtitle: 'I had all the facts and figures down in black and white.' / answers 'They wrote it down, in numbers.'."
    internal_cuts_s: [4.54, 5.88, 5.92, 5.96]
  - patch_id: "P003"
    start_time: "01:00:18:00"
    end_time: "01:00:24:00"
    location: "Part II · meeting: the yard at dawn"
    entities_present: ["The Meteorite Vulture", "The Eelman", "pole", "framed plate"]
    action_summary: "the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 131, contrast 27); road bed (low-passed river hum); found voice enters 1.60 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part II · meeting: the yard at dawn. the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. Camera: static wide. Light: sepia engraving collage, mid-key (luma 131, contrast 27). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Allow me.'."
  - patch_id: "P004"
    start_time: "01:00:24:00"
    end_time: "01:00:30:00"
    location: "Wheels of Progress, 1950 · dining room (colour)"
    entities_present: ["man", "woman", "three children", "dining table"]
    action_summary: "a family of five sits at a white-clothed table; the man at left speaks toward the table"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "colour, mid-key (luma 96, contrast 74); source production sound only; the same sentence at 0.45 s for 2.00 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Wheels of Progress, 1950 · dining room (colour). a family of five sits at a white-clothed table; the man at left speaks toward the table. Camera: static wide. Light: colour, mid-key (luma 96, contrast 74). Sound: source production sound only; the same sentence at 0.45 s for 2.00 s. Subtitle: \"Hey, that's for me.\" / answers 'Allow me.'."
  - patch_id: "P005"
    start_time: "01:00:30:00"
    end_time: "01:00:36:00"
    location: "Part II · meeting"
    entities_present: ["The Meteorite Vulture", "The Eelman", "pole"]
    action_summary: "the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch"
    camera_relation: "static wide, two internal cuts (1.4 s, 2.9 s); measured drift x-135 y+36 px (240 px frame)"
    light_sound_state: "sepia engraving collage, high-key (luma 141, contrast 29); road bed (low-passed river hum); found voice enters 1.60 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · meeting. the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch. Camera: static wide, two internal cuts (1.4 s, 2.9 s). Light: sepia engraving collage, high-key (luma 141, contrast 29). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'I saw.'."
    internal_cuts_s: [1.42, 2.88]
  - patch_id: "P006"
    start_time: "01:00:36:00"
    end_time: "01:00:42:00"
    location: "Going Steady?, 1951 · living room, patterned wallpaper"
    entities_present: ["young woman", "young man"]
    action_summary: "close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left"
    camera_relation: "static close-ups, one cut; measured drift x-70 y+9 px (240 px frame)"
    light_sound_state: "black-and-white, mid-key (luma 133, contrast 63); source production sound only; the same sentence at 2.35 s for 1.30 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Going Steady?, 1951 · living room, patterned wallpaper. close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left. Camera: static close-ups, one cut. Light: black-and-white, mid-key (luma 133, contrast 63). Sound: source production sound only; the same sentence at 2.35 s for 1.30 s. Subtitle: 'Yes, I see.' / answers 'I saw.'."
    internal_cuts_s: [0.75]
  - patch_id: "P007"
    start_time: "01:00:42:00"
    end_time: "01:00:48:00"
    location: "Part II · meeting"
    entities_present: ["The Meteorite Vulture", "The Eelman"]
    action_summary: "vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture"
    camera_relation: "static close shots, alternating (cuts 1.4 s, 3.9 s); no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 135, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · meeting. vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture. Camera: static close shots, alternating (cuts 1.4 s, 3.9 s). Light: sepia engraving collage, mid-key (luma 135, contrast 35). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Out of the sky!'."
    internal_cuts_s: [1.42, 3.88]
  - patch_id: "P008"
    start_time: "01:00:48:00"
    end_time: "01:00:54:00"
    location: "A Day at the Fair, 1947 · fairground"
    entities_present: ["children on a fairground ride", "ride structure", "sky"]
    action_summary: "children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky"
    camera_relation: "camera on the ride: violent lateral travel, registration lost; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 103, contrast 76); source production sound only; the same sentence at 1.98 s for 2.04 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "A Day at the Fair, 1947 · fairground. children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky. Camera: camera on the ride: violent lateral travel, registration lost. Light: black-and-white, mid-key (luma 103, contrast 76). Sound: source production sound only; the same sentence at 1.98 s for 2.04 s. Subtitle: 'Up, up, high in the air.' / answers 'Out of the sky!'."
  - patch_id: "P009"
    start_time: "01:00:54:00"
    end_time: "01:01:01:06"
    location: "Part II · meeting -> boundary yard"
    entities_present: ["The Meteorite Vulture", "poles", "wall line"]
    action_summary: "vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost"
    camera_relation: "static close, cut to static wide; measured drift x+39 y+31 px (240 px frame)"
    light_sound_state: "sepia engraving collage, high-key (luma 143, contrast 33); road bed (low-passed river hum); found voice enters 1.60 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · meeting -> boundary yard. vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost. Camera: static close, cut to static wide. Light: sepia engraving collage, high-key (luma 143, contrast 33). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Things come down.'."
    internal_cuts_s: [0.08, 4.58]
  - patch_id: "P010"
    start_time: "01:01:01:06"
    end_time: "01:01:07:21"
    location: "A Place to Live, 1948 · city street"
    entities_present: ["three boys", "boy in cap", "street traffic"]
    action_summary: "three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him"
    camera_relation: "static group shot, cut to close-up; traffic crosses background; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 108, contrast 63); source production sound only; the same sentence at 1.30 s for 4.04 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "A Place to Live, 1948 · city street. three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him. Camera: static group shot, cut to close-up; traffic crosses background. Light: black-and-white, mid-key (luma 108, contrast 63). Sound: source production sound only; the same sentence at 1.30 s for 4.04 s. Subtitle: 'A lot has to be torn down, but right now a lot has to be fixed too.' / answers 'Things come down.'."
  - patch_id: "P011"
    start_time: "01:01:07:21"
    end_time: "01:01:13:21"
    location: "Part II · kingdom: the yard at dusk"
    entities_present: ["The Eelman", "throne (Gothic chair)", "wire to the pole"]
    action_summary: "the Eelman sits in the throne facing right, the wire rising from it to upper right"
    camera_relation: "static wide; cuts at 3.5 s and 5.1 s (closer); measured drift x+23 y+22 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 88, contrast 22); road bed (low-passed river hum); found voice enters 1.60 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · kingdom: the yard at dusk. the Eelman sits in the throne facing right, the wire rising from it to upper right. Camera: static wide; cuts at 3.5 s and 5.1 s (closer). Light: sepia engraving collage, mid-key (luma 88, contrast 22). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Somebody answered!'."
    internal_cuts_s: [3.54, 5.12]
  - patch_id: "P012"
    start_time: "01:01:13:21"
    end_time: "01:01:19:21"
    location: "Machine: Master or Slave?, 1941 · parlour"
    entities_present: ["woman in apron", "window curtains", "mantel clock"]
    action_summary: "the woman stands at the window, turns her head right and raises a hand to her chin, listening"
    camera_relation: "static medium shot; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, low-key (luma 64, contrast 49); source production sound only; the same sentence at 2.84 s for 1.15 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Machine: Master or Slave?, 1941 · parlour. the woman stands at the window, turns her head right and raises a hand to her chin, listening. Camera: static medium shot. Light: black-and-white, low-key (luma 64, contrast 49). Sound: source production sound only; the same sentence at 2.84 s for 1.15 s. Subtitle: \"I've got an answer today.\" / answers 'Somebody answered!'."
  - patch_id: "P013"
    start_time: "01:01:19:21"
    end_time: "01:01:25:21"
    location: "Part II · kingdom"
    entities_present: ["The Eelman", "throne", "The Meteorite Vulture"]
    action_summary: "Eelman in the throne; cut to him closer; cut to the vulture close"
    camera_relation: "static, alternating (cuts 1.8 s, 3.4 s); measured drift x+74 y-34 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 87, contrast 21); road bed (low-passed river hum); found voice enters 1.60 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · kingdom. Eelman in the throne; cut to him closer; cut to the vulture close. Camera: static, alternating (cuts 1.8 s, 3.4 s). Light: sepia engraving collage, mid-key (luma 87, contrast 21). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Something did.'."
    internal_cuts_s: [1.83, 3.42]
  - patch_id: "P014"
    start_time: "01:01:25:21"
    end_time: "01:01:31:21"
    location: "Electronics at Work, 1943 · open sky"
    entities_present: ["twin-engine aircraft", "cloud"]
    action_summary: "an aircraft crosses grey cloud, banking away and shrinking toward frame right"
    camera_relation: "camera follows the aircraft; long lens; measured drift x-44 y-4 px (240 px frame)"
    light_sound_state: "black-and-white, mid-key (luma 84, contrast 35); source production sound only; the same sentence at 0.29 s for 1.36 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Electronics at Work, 1943 · open sky. an aircraft crosses grey cloud, banking away and shrinking toward frame right. Camera: camera follows the aircraft; long lens. Light: black-and-white, mid-key (luma 84, contrast 35). Sound: source production sound only; the same sentence at 0.29 s for 1.36 s. Subtitle: \"Here's what happened.\" / answers 'Something did.'."
  - patch_id: "P015"
    start_time: "01:01:31:21"
    end_time: "01:01:37:21"
    location: "Part II · kingdom"
    entities_present: ["The Eelman", "throne", "The Meteorite Vulture"]
    action_summary: "Eelman close; cut to the throne wide; the vulture close to end"
    camera_relation: "static, cut at 1.4 s; measured drift x+24 y-17 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 86, contrast 19); road bed (low-passed river hum); found voice enters 1.60 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part II · kingdom. Eelman close; cut to the throne wide; the vulture close to end. Camera: static, cut at 1.4 s. Light: sepia engraving collage, mid-key (luma 86, contrast 19). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'It said just what I said.'."
    internal_cuts_s: [1.42]
  - patch_id: "P016"
    start_time: "01:01:37:21"
    end_time: "01:01:43:21"
    location: "What to Do on a Date, 1950 · hallway"
    entities_present: ["teenage boy", "banister", "second figure"]
    action_summary: "the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right"
    camera_relation: "static medium shot; foreground wipe; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 135, contrast 69); source production sound only; the same sentence at 2.19 s for 1.61 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "What to Do on a Date, 1950 · hallway. the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right. Camera: static medium shot; foreground wipe. Light: black-and-white, mid-key (luma 135, contrast 69). Sound: source production sound only; the same sentence at 2.19 s for 1.61 s. Subtitle: 'You heard what I said.' / answers 'It said just what I said.'."
  - patch_id: "P017"
    start_time: "01:01:43:21"
    end_time: "01:01:49:21"
    location: "Part III · dawn: the hill"
    entities_present: ["The Meteorite Vulture", "The Eelman", "posts", "road of small cars"]
    action_summary: "vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 118, contrast 30); road bed (low-passed river hum); found voice enters 1.60 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part III · dawn: the hill. vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. Camera: static wide. Light: sepia engraving collage, mid-key (luma 118, contrast 30). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'There it runs.'."
  - patch_id: "P018"
    start_time: "01:01:49:21"
    end_time: "01:01:55:21"
    location: "Fun That Builds Good Health, 1950 · playing field"
    entities_present: ["boys playing a field game", "trees"]
    action_summary: "boys run and collide across the grass; the pack moves left to right"
    camera_relation: "camera pans with the play; registration lost to subject motion; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 109, contrast 76); source production sound only; the same sentence at 2.65 s for 0.70 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Fun That Builds Good Health, 1950 · playing field. boys run and collide across the grass; the pack moves left to right. Camera: camera pans with the play; registration lost to subject motion. Light: black-and-white, mid-key (luma 109, contrast 76). Sound: source production sound only; the same sentence at 2.65 s for 0.70 s. Subtitle: 'Look at them run.' / answers 'There it runs.'."
  - patch_id: "P019"
    start_time: "01:01:55:21"
    end_time: "01:02:01:21"
    location: "Part III · machines: the hill"
    entities_present: ["The Meteorite Vulture", "The Eelman", "water tower", "saw wheel"]
    action_summary: "wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both"
    camera_relation: "static, cuts 1.4 s, 3.3 s; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 137, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · machines: the hill. wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both. Camera: static, cuts 1.4 s, 3.3 s. Light: sepia engraving collage, mid-key (luma 137, contrast 44). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Exactly!'."
    internal_cuts_s: [1.42, 3.33]
  - patch_id: "P020"
    start_time: "01:02:01:21"
    end_time: "01:02:07:21"
    location: "Don't Be Afraid, 1953 · living room -> yard"
    entities_present: ["woman (back to lens)", "boy", "dog"]
    action_summary: "the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors"
    camera_relation: "static over-the-shoulder; cut to exterior; no measurable drift"
    light_sound_state: "black-and-white, low-key (luma 66, contrast 50); source production sound only; the same sentence at 1.83 s for 2.34 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Don't Be Afraid, 1953 · living room -> yard. the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors. Camera: static over-the-shoulder; cut to exterior. Light: black-and-white, low-key (luma 66, contrast 50). Sound: source production sound only; the same sentence at 1.83 s for 2.34 s. Subtitle: \"But that's a good example of exactly what I mean.\" / answers 'Exactly!'."
  - patch_id: "P021"
    start_time: "01:02:07:21"
    end_time: "01:02:13:21"
    location: "Part III · premise: the hill"
    entities_present: ["The Eelman", "The Meteorite Vulture"]
    action_summary: "Eelman close, cut to the vulture full figure, cut back to the Eelman"
    camera_relation: "static, alternating; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 135, contrast 46); road bed (low-passed river hum); found voice enters 1.60 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · premise: the hill. Eelman close, cut to the vulture full figure, cut back to the Eelman. Camera: static, alternating. Light: sepia engraving collage, mid-key (luma 135, contrast 46). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Exactly.'."
  - patch_id: "P022"
    start_time: "01:02:13:21"
    end_time: "01:02:19:21"
    location: "Speeding Speech, 1950 · animated chart"
    entities_present: ["animated map", "relay towers", "link lines"]
    action_summary: "over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right"
    camera_relation: "locked frame, animated lines; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 86, contrast 40); source production sound only; the same sentence at 2.60 s for 0.80 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Speeding Speech, 1950 · animated chart. over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right. Camera: locked frame, animated lines. Light: black-and-white, mid-key (luma 86, contrast 40). Sound: source production sound only; the same sentence at 2.60 s for 0.80 s. Subtitle: 'Just like that.' / answers 'Exactly.'."
  - patch_id: "P023"
    start_time: "01:02:19:21"
    end_time: "01:02:25:21"
    location: "Part III · aftermath: the hill"
    entities_present: ["The Eelman", "The Meteorite Vulture", "engraved machine in the sky"]
    action_summary: "Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right"
    camera_relation: "static, one cut; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 133, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · aftermath: the hill. Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right. Camera: static, one cut. Light: sepia engraving collage, mid-key (luma 133, contrast 45). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'A loose part.'."
    internal_cuts_s: [2.25]
  - patch_id: "P024"
    start_time: "01:02:25:21"
    end_time: "01:02:31:21"
    location: "Good Eating Habits, 1951 · dining room"
    entities_present: ["man", "woman", "children", "dining table"]
    action_summary: "a family at dinner; the man centre turns to the boy at right"
    camera_relation: "static medium-wide; measured drift x+72 y+0 px (240 px frame)"
    light_sound_state: "black-and-white, mid-key (luma 87, contrast 54); source production sound only; the same sentence at 2.34 s for 1.44 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Good Eating Habits, 1951 · dining room. a family at dinner; the man centre turns to the boy at right. Camera: static medium-wide. Light: black-and-white, mid-key (luma 87, contrast 54). Sound: source production sound only; the same sentence at 2.34 s for 1.44 s. Subtitle: 'Or rather part of it.' / answers 'A loose part.'."
    internal_cuts_s: [0.46, 0.5, 0.54]
  - patch_id: "P025"
    start_time: "01:02:31:21"
    end_time: "01:02:37:21"
    location: "Part III · interlude"
    entities_present: ["blank sheet", "switchboard of lamps", "crossing wires", "date board"]
    action_summary: "a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002"
    camera_relation: "locked frame, one cut (0.4 s); measured drift x-94 y+14 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 86, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part III · interlude. a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002. Camera: locked frame, one cut (0.4 s). Light: sepia engraving collage, mid-key (luma 86, contrast 35). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s. Subtitle: 'Always on the line.'."
    internal_cuts_s: [0.38]
  - patch_id: "P026"
    start_time: "01:02:37:21"
    end_time: "01:02:43:21"
    location: "The Hare and the Tortoise, 1947 · woodland"
    entities_present: ["hare", "pine undergrowth"]
    action_summary: "the hare bolts through the pine litter out of frame; the frame ends on empty ground"
    camera_relation: "camera tracks fast with the animal, then holds the vacated ground; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, low-key (luma 72, contrast 46); source production sound only; the same sentence at 2.10 s for 1.79 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "The Hare and the Tortoise, 1947 · woodland. the hare bolts through the pine litter out of frame; the frame ends on empty ground. Camera: camera tracks fast with the animal, then holds the vacated ground. Light: black-and-white, low-key (luma 72, contrast 46). Sound: source production sound only; the same sentence at 2.10 s for 1.79 s. Subtitle: 'Swiftly down toward the finish line.' / answers 'Always on the line.'."
    internal_cuts_s: [1.33, 1.67, 3.5, 4.38, 4.42]
  - patch_id: "P027"
    start_time: "01:02:43:21"
    end_time: "01:02:49:21"
    location: "Part IV · building: the hill"
    entities_present: ["The Meteorite Vulture", "The Superstructure rig", "date board 2002", "The Eelman"]
    action_summary: "vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture"
    camera_relation: "static, cuts 1.4 s, 3.2 s; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 138, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part IV · building: the hill. vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture. Camera: static, cuts 1.4 s, 3.2 s. Light: sepia engraving collage, mid-key (luma 138, contrast 44). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Finished!'."
    internal_cuts_s: [1.42, 3.21]
  - patch_id: "P028"
    start_time: "01:02:49:21"
    end_time: "01:02:55:21"
    location: "Working Together, 1951 · office"
    entities_present: ["man in work shirt", "man in suit", "desk", "window blinds"]
    action_summary: "close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks"
    camera_relation: "static, shot-reverse-shot; measured drift x-10 y-24 px (240 px frame)"
    light_sound_state: "black-and-white, low-key (luma 70, contrast 52); source production sound only; the same sentence at 3.04 s for 1.52 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Working Together, 1951 · office. close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks. Camera: static, shot-reverse-shot. Light: black-and-white, low-key (luma 70, contrast 52). Sound: source production sound only; the same sentence at 3.04 s for 1.52 s. Subtitle: \"No, I guess that's all for today.\" / answers 'Finished!'."
    internal_cuts_s: [5.96]
  - patch_id: "P029"
    start_time: "01:02:55:21"
    end_time: "01:03:01:21"
    location: "Part IV · road"
    entities_present: ["road of dated iron covers", "The Meteorite Vulture", "The Eelman", "rig"]
    action_summary: "the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close"
    camera_relation: "static, three cuts; measured drift x-40 y+12 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 140, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · road. the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close. Camera: static, three cuts. Light: sepia engraving collage, mid-key (luma 140, contrast 45). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'It keeps the road clean.'."
    internal_cuts_s: [1.42, 3.08, 5.71]
  - patch_id: "P030"
    start_time: "01:03:01:21"
    end_time: "01:03:07:21"
    location: "Ant City, 1949 · macro, inside a nest"
    entities_present: ["ant pupae", "ants", "soil"]
    action_summary: "ants move over a heap of pupae; cut at 4.4 s to a wider soil surface"
    camera_relation: "static macro; one cut; measured drift x-86 y+12 px (240 px frame)"
    light_sound_state: "black-and-white, low-key (luma 49, contrast 53); source production sound only; the same sentence at 1.95 s for 2.10 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Ant City, 1949 · macro, inside a nest. ants move over a heap of pupae; cut at 4.4 s to a wider soil surface. Camera: static macro; one cut. Light: black-and-white, low-key (luma 49, contrast 53). Sound: source production sound only; the same sentence at 1.95 s for 2.10 s. Subtitle: 'They are street cleaners inside the city.' / answers 'It keeps the road clean.'."
    internal_cuts_s: [4.38]
  - patch_id: "P031"
    start_time: "01:03:07:21"
    end_time: "01:03:13:21"
    location: "Part IV · machine"
    entities_present: ["The Eelman", "The Super Dogmatizer"]
    action_summary: "Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman"
    camera_relation: "static, cuts 0.3 s, 5.2 s; measured drift x+81 y-48 px (240 px frame)"
    light_sound_state: "sepia engraving collage, high-key (luma 152, contrast 68); road bed (low-passed river hum); found voice enters 1.60 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · machine. Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman. Camera: static, cuts 0.3 s, 5.2 s. Light: sepia engraving collage, high-key (luma 152, contrast 68). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s. Subtitle: 'Good morning.'."
    internal_cuts_s: [0.33, 5.21]
  - patch_id: "P032"
    start_time: "01:03:13:21"
    end_time: "01:03:19:21"
    location: "Valley Town, 1940 · river valley"
    entities_present: ["industrial valley", "steel truss bridge", "rooftops", "haze"]
    action_summary: "a steel bridge across a misted valley above rooftops; nothing moves but the haze"
    camera_relation: "slow pan, low contrast; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 80, contrast 57); source production sound only; the same sentence at 2.12 s for 1.76 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Valley Town, 1940 · river valley. a steel bridge across a misted valley above rooftops; nothing moves but the haze. Camera: slow pan, low contrast. Light: black-and-white, mid-key (luma 80, contrast 57). Sound: source production sound only; the same sentence at 2.12 s for 1.76 s. Subtitle: 'Fine morning, good times.' / answers 'Good morning.'."
  - patch_id: "P033"
    start_time: "01:03:19:21"
    end_time: "01:03:25:21"
    location: "Part IV · machine -> porch"
    entities_present: ["The Eelman", "house with porch"]
    action_summary: "Eelman close; cut at 5.0 s to an engraved house with a porch among trees"
    camera_relation: "static, one cut; measured drift x-31 y-14 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 132, contrast 48); road bed (low-passed river hum); found voice enters 1.60 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · machine -> porch. Eelman close; cut at 5.0 s to an engraved house with a porch among trees. Camera: static, one cut. Light: sepia engraving collage, mid-key (luma 132, contrast 48). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'We shall see.'."
    internal_cuts_s: [4.96]
  - patch_id: "P034"
    start_time: "01:03:25:21"
    end_time: "01:03:31:21"
    location: "Science in Action: The Flow of Heat, 1956 · bench"
    entities_present: ["hands", "metal rod", "paper strip"]
    action_summary: "two hands lift a paper strip off a metal rod and turn it to show a scorch line"
    camera_relation: "static insert close-up; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 103, contrast 54); source production sound only; the same sentence at 1.82 s for 2.35 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Science in Action: The Flow of Heat, 1956 · bench. two hands lift a paper strip off a metal rod and turn it to show a scorch line. Camera: static insert close-up. Light: black-and-white, mid-key (luma 103, contrast 54). Sound: source production sound only; the same sentence at 1.82 s for 2.35 s. Subtitle: \"Let's take the paper up and we see what happens.\" / answers 'We shall see.'."
  - patch_id: "P035"
    start_time: "01:03:31:21"
    end_time: "01:03:37:21"
    location: "Part IV · thirteen"
    entities_present: ["house with porch", "The Meteorite Vulture (small)", "Number Thirteen (orange paper head, hook)"]
    action_summary: "the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind"
    camera_relation: "static, one cut; measured drift x-81 y-9 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 119, contrast 58); road bed (low-passed river hum); found voice enters 1.60 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · thirteen. the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind. Camera: static, one cut. Light: sepia engraving collage, mid-key (luma 119, contrast 58). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'He sits on his porch.'."
    internal_cuts_s: [3.54]
  - patch_id: "P036"
    start_time: "01:03:37:21"
    end_time: "01:03:43:21"
    location: "Act Your Age, 1949 · classroom"
    entities_present: ["figure foreground (shoulder)", "boy at desk", "classroom desks"]
    action_summary: "a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing"
    camera_relation: "reframe from foreground shoulder to seated boy; registration lost (high subject or camera motion)"
    light_sound_state: "black-and-white, mid-key (luma 136, contrast 62); source production sound only; the same sentence at 2.19 s for 1.62 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Act Your Age, 1949 · classroom. a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing. Camera: reframe from foreground shoulder to seated boy. Light: black-and-white, mid-key (luma 136, contrast 62). Sound: source production sound only; the same sentence at 2.19 s for 1.62 s. Subtitle: 'He was sitting right there.' / answers 'He sits on his porch.'."
  - patch_id: "P037"
    start_time: "01:03:43:21"
    end_time: "01:03:49:21"
    location: "Part IV · thirteen"
    entities_present: ["Number Thirteen", "The Meteorite Vulture"]
    action_summary: "Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line"
    camera_relation: "static, one cut; measured drift x+94 y+23 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 129, contrast 56); road bed (low-passed river hum); found voice enters 1.60 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · thirteen. Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line. Camera: static, one cut. Light: sepia engraving collage, mid-key (luma 129, contrast 56). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'An idea.'."
    internal_cuts_s: [3.25]
  - patch_id: "P038"
    start_time: "01:03:49:21"
    end_time: "01:03:55:21"
    location: "Dating: Do's and Don'ts, 1949 · hallway (colour)"
    entities_present: ["young man in dark coat", "boy in white shirt", "stairs"]
    action_summary: "the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot"
    camera_relation: "camera follows right; registration lost to movement; registration lost (high subject or camera motion)"
    light_sound_state: "colour, mid-key (luma 97, contrast 59); source production sound only; the same sentence at 0.76 s for 1.50 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Dating: Do's and Don'ts, 1949 · hallway (colour). the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot. Camera: camera follows right; registration lost to movement. Light: colour, mid-key (luma 97, contrast 59). Sound: source production sound only; the same sentence at 0.76 s for 1.50 s. Subtitle: \"That's the general idea.\" / answers 'An idea.'."
  - patch_id: "P039"
    start_time: "01:03:55:21"
    end_time: "01:04:02:00"
    location: "Part IV · aftermath"
    entities_present: ["The Eelman", "rig", "The Meteorite Vulture", "road strip"]
    action_summary: "Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip"
    camera_relation: "static, cuts 1.4 s, 4.0 s; no measurable drift"
    light_sound_state: "sepia engraving collage, mid-key (luma 139, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part IV · aftermath. Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip. Camera: static, cuts 1.4 s, 4.0 s. Light: sepia engraving collage, mid-key (luma 139, contrast 42). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s. Subtitle: 'Slower.'."
    internal_cuts_s: [1.42, 4.0]
  - patch_id: "P040"
    start_time: "01:04:02:00"
    end_time: "01:04:08:00"
    location: "Typesetting: Linotype, 1960 · machine detail"
    entities_present: ["Linotype magazine", "brass matrix channels"]
    action_summary: "the vertical channels of the matrix magazine; mechanism moves behind them"
    camera_relation: "static close-up; no measurable drift"
    light_sound_state: "black-and-white, mid-key (luma 122, contrast 58); source production sound only; the same sentence at 0.18 s for 2.92 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Typesetting: Linotype, 1960 · machine detail. the vertical channels of the matrix magazine; mechanism moves behind them. Camera: static close-up. Light: black-and-white, mid-key (luma 122, contrast 58). Sound: source production sound only; the same sentence at 0.18 s for 2.92 s. Subtitle: \"Now we'll see the whole operation in slow motion.\" / answers 'Slower.'."
  - patch_id: "P041"
    start_time: "01:04:08:00"
    end_time: "01:04:14:00"
    location: "Part V · bus: the hill"
    entities_present: ["eelMobile bus", "The Eelman", "The Meteorite Vulture", "date board 2007"]
    action_summary: "the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it"
    camera_relation: "static, three cuts; measured drift x-57 y-21 px (240 px frame)"
    light_sound_state: "sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker and new part"
    rehydration_seed: "Part V · bus: the hill. the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it. Camera: static, three cuts. Light: sepia engraving collage, high-key (luma 143, contrast 42). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Get on!'."
    internal_cuts_s: [1.88, 4.0, 5.08]
  - patch_id: "P042"
    start_time: "01:04:14:00"
    end_time: "01:04:20:00"
    location: "Let's Go Bowling, 1955 · bowling-alley lounge"
    entities_present: ["two women", "two men", "bowling shoes"]
    action_summary: "four people sit in a row bent over, changing shoes"
    camera_relation: "static wide; no measurable drift"
    light_sound_state: "black-and-white, low-key (luma 70, contrast 43); source production sound only; the same sentence at 2.16 s for 1.68 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Let's Go Bowling, 1955 · bowling-alley lounge. four people sit in a row bent over, changing shoes. Camera: static wide. Light: black-and-white, low-key (luma 70, contrast 43). Sound: source production sound only; the same sentence at 2.16 s for 1.68 s. Subtitle: \"Hey, let's get a move on.\" / answers 'Get on!'."
  - patch_id: "P043"
    start_time: "01:04:20:00"
    end_time: "01:04:26:00"
    location: "Part V · bateman: the steel cinema"
    entities_present: ["The Meteorite Vulture", "date board 2012", "framed inner screen: marching band and troops"]
    action_summary: "the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens"
    camera_relation: "static, cuts 0.7 s, 2.4 s; measured drift x+73 y-3 px (240 px frame)"
    light_sound_state: "sepia engraving collage, mid-key (luma 116, contrast 51); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s"
    patch_trigger: "location change: hard cut from source footage back into the collage world; new line, new speaker"
    rehydration_seed: "Part V · bateman: the steel cinema. the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens. Camera: static, cuts 0.7 s, 2.4 s. Light: sepia engraving collage, mid-key (luma 116, contrast 51). Sound: road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s. Subtitle: 'Crowds.'."
    internal_cuts_s: [0.71, 2.42]
  - patch_id: "P044"
    start_time: "01:04:26:00"
    end_time: "01:04:32:00"
    location: "Man of Action, 1955 · animated (colour)"
    entities_present: ["TOWN HALL MEETING TONIGHT sign", "city silhouettes", "crowd mural"]
    action_summary: "the sign card; cut to stylised city silhouettes; cut to a painted crowd"
    camera_relation: "animated cards, cuts; registration lost (high subject or camera motion)"
    light_sound_state: "colour, mid-key (luma 89, contrast 60); source production sound only; the same sentence at 1.95 s for 2.10 s"
    patch_trigger: "location change: hard cut from collage world to source footage; sound field swaps from road bed to source production sound"
    rehydration_seed: "Man of Action, 1955 · animated (colour). the sign card; cut to stylised city silhouettes; cut to a painted crowd. Camera: animated cards, cuts. Light: colour, mid-key (luma 89, contrast 60). Sound: source production sound only; the same sentence at 1.95 s for 2.10 s. Subtitle: 'More groups, more organizations joining in.' / answers 'Crowds.'."
  - patch_id: "P045"
    start_time: "01:04:32:00"
    end_time: "01:04:40:00"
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
#### P001 - 01:00:06:00-01:00:12:00
- **Action**: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
- **Camera/Environment**: slow push-in with upward drift; measured drift x-14 y+24 px (240 px frame); sepia engraving collage, high-key (luma 177, contrast 70); road bed (low-passed river hum); found voice enters 1.60 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Prologue · sheet: grey ground; survey sheet, brass telescope on tripod; a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
#### P002 - 01:00:12:00-01:00:18:00
- **Action**: the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK.
- **Camera/Environment**: static medium-wide; cut to insert close-up; measured drift x+85 y+0 px (240 px frame); black-and-white, low-key (luma 51, contrast 63); source production sound only; the same sentence at 1.59 s for 2.82 s.
- **Pressure Shift**: the same words in their own room (Singing Wires, 1951) -> the line is closed; next line opens
- **Seed**: Singing Wires, 1951 · farmhouse room at night; older man in apron (standing), young man (seated, writing), oil lamp, notebook; the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK.

## U2 · Part II
### B2.1.1 · The Eelman: 'Allow me.'
#### P003 - 01:00:18:00-01:00:24:00
- **Action**: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 131, contrast 27); road bed (low-passed river hum); found voice enters 1.60 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting: the yard at dawn; The Meteorite Vulture, The Eelman, pole, framed plate; the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
#### P004 - 01:00:24:00-01:00:30:00
- **Action**: a family of five sits at a white-clothed table; the man at left speaks toward the table.
- **Camera/Environment**: static wide; no measurable drift; colour, mid-key (luma 96, contrast 74); source production sound only; the same sentence at 0.45 s for 2.00 s.
- **Pressure Shift**: the same words in their own room (Wheels of Progress, 1950) -> the line is closed; next line opens
- **Seed**: Wheels of Progress, 1950 · dining room (colour); man, woman, three children, dining table; a family of five sits at a white-clothed table; the man at left speaks toward the table.

### B2.2.0 · The Meteorite Vulture: 'I saw.'
#### P005 - 01:00:30:00-01:00:36:00
- **Action**: the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch.
- **Camera/Environment**: static wide, two internal cuts (1.4 s, 2.9 s); measured drift x-135 y+36 px (240 px frame); sepia engraving collage, high-key (luma 141, contrast 29); road bed (low-passed river hum); found voice enters 1.60 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting; The Meteorite Vulture, The Eelman, pole; the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch.
#### P006 - 01:00:36:00-01:00:42:00
- **Action**: close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left.
- **Camera/Environment**: static close-ups, one cut; measured drift x-70 y+9 px (240 px frame); black-and-white, mid-key (luma 133, contrast 63); source production sound only; the same sentence at 2.35 s for 1.30 s.
- **Pressure Shift**: the same words in their own room (Going Steady?, 1951) -> the line is closed; next line opens
- **Seed**: Going Steady?, 1951 · living room, patterned wallpaper; young woman, young man; close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left.

### B2.7.0 · The Eelman: 'Out of the sky!'
#### P007 - 01:00:42:00-01:00:48:00
- **Action**: vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture.
- **Camera/Environment**: static close shots, alternating (cuts 1.4 s, 3.9 s); no measurable drift; sepia engraving collage, mid-key (luma 135, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting; The Meteorite Vulture, The Eelman; vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture.
#### P008 - 01:00:48:00-01:00:54:00
- **Action**: children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky.
- **Camera/Environment**: camera on the ride: violent lateral travel, registration lost; registration lost (high subject or camera motion); black-and-white, mid-key (luma 103, contrast 76); source production sound only; the same sentence at 1.98 s for 2.04 s.
- **Pressure Shift**: the same words in their own room (Day At The Fair, A, 1947) -> the line is closed; next line opens
- **Seed**: A Day at the Fair, 1947 · fairground; children on a fairground ride, ride structure, sky; children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky.

### B2.12.1 · The Meteorite Vulture: 'Things come down.'
#### P009 - 01:00:54:00-01:01:01:06
- **Action**: vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost.
- **Camera/Environment**: static close, cut to static wide; measured drift x+39 y+31 px (240 px frame); sepia engraving collage, high-key (luma 143, contrast 33); road bed (low-passed river hum); found voice enters 1.60 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · meeting -> boundary yard; The Meteorite Vulture, poles, wall line; vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost.
#### P010 - 01:01:01:06-01:01:07:21
- **Action**: three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him.
- **Camera/Environment**: static group shot, cut to close-up; traffic crosses background; registration lost (high subject or camera motion); black-and-white, mid-key (luma 108, contrast 63); source production sound only; the same sentence at 1.30 s for 4.04 s.
- **Pressure Shift**: the same words in their own room (Place to Live, A, 1948) -> the line is closed; next line opens
- **Seed**: A Place to Live, 1948 · city street; three boys, boy in cap, street traffic; three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him.

### B2.29.0 · The Eelman: 'Somebody answered!'
#### P011 - 01:01:07:21-01:01:13:21
- **Action**: the Eelman sits in the throne facing right, the wire rising from it to upper right.
- **Camera/Environment**: static wide; cuts at 3.5 s and 5.1 s (closer); measured drift x+23 y+22 px (240 px frame); sepia engraving collage, mid-key (luma 88, contrast 22); road bed (low-passed river hum); found voice enters 1.60 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · kingdom: the yard at dusk; The Eelman, throne (Gothic chair), wire to the pole; the Eelman sits in the throne facing right, the wire rising from it to upper right.
#### P012 - 01:01:13:21-01:01:19:21
- **Action**: the woman stands at the window, turns her head right and raises a hand to her chin, listening.
- **Camera/Environment**: static medium shot; registration lost (high subject or camera motion); black-and-white, low-key (luma 64, contrast 49); source production sound only; the same sentence at 2.84 s for 1.15 s.
- **Pressure Shift**: the same words in their own room (Machine : Master or Slave?, 1941) -> the line is closed; next line opens
- **Seed**: Machine: Master or Slave?, 1941 · parlour; woman in apron, window curtains, mantel clock; the woman stands at the window, turns her head right and raises a hand to her chin, listening.

### B2.30.0 · The Meteorite Vulture: 'Something did.'
#### P013 - 01:01:19:21-01:01:25:21
- **Action**: Eelman in the throne; cut to him closer; cut to the vulture close.
- **Camera/Environment**: static, alternating (cuts 1.8 s, 3.4 s); measured drift x+74 y-34 px (240 px frame); sepia engraving collage, mid-key (luma 87, contrast 21); road bed (low-passed river hum); found voice enters 1.60 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · kingdom; The Eelman, throne, The Meteorite Vulture; Eelman in the throne; cut to him closer; cut to the vulture close.
#### P014 - 01:01:25:21-01:01:31:21
- **Action**: an aircraft crosses grey cloud, banking away and shrinking toward frame right.
- **Camera/Environment**: camera follows the aircraft; long lens; measured drift x-44 y-4 px (240 px frame); black-and-white, mid-key (luma 84, contrast 35); source production sound only; the same sentence at 0.29 s for 1.36 s.
- **Pressure Shift**: the same words in their own room (Electronics At Work, 1943) -> the line is closed; next line opens
- **Seed**: Electronics at Work, 1943 · open sky; twin-engine aircraft, cloud; an aircraft crosses grey cloud, banking away and shrinking toward frame right.

### B2.31.0 · The Eelman: 'It said just what I said.'
#### P015 - 01:01:31:21-01:01:37:21
- **Action**: Eelman close; cut to the throne wide; the vulture close to end.
- **Camera/Environment**: static, cut at 1.4 s; measured drift x+24 y-17 px (240 px frame); sepia engraving collage, mid-key (luma 86, contrast 19); road bed (low-passed river hum); found voice enters 1.60 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part II · kingdom; The Eelman, throne, The Meteorite Vulture; Eelman close; cut to the throne wide; the vulture close to end.
#### P016 - 01:01:37:21-01:01:43:21
- **Action**: the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right.
- **Camera/Environment**: static medium shot; foreground wipe; no measurable drift; black-and-white, mid-key (luma 135, contrast 69); source production sound only; the same sentence at 2.19 s for 1.61 s.
- **Pressure Shift**: the same words in their own room (What to Do on a Date, 1950) -> the line is closed; next line opens
- **Seed**: What to Do on a Date, 1950 · hallway; teenage boy, banister, second figure; the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right.

## U3 · Part III
### B3.1.0 · The Meteorite Vulture: 'There it runs.'
#### P017 - 01:01:43:21-01:01:49:21
- **Action**: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
- **Camera/Environment**: static wide; no measurable drift; sepia engraving collage, mid-key (luma 118, contrast 30); road bed (low-passed river hum); found voice enters 1.60 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · dawn: the hill; The Meteorite Vulture, The Eelman, posts, road of small cars; vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
#### P018 - 01:01:49:21-01:01:55:21
- **Action**: boys run and collide across the grass; the pack moves left to right.
- **Camera/Environment**: camera pans with the play; registration lost to subject motion; registration lost (high subject or camera motion); black-and-white, mid-key (luma 109, contrast 76); source production sound only; the same sentence at 2.65 s for 0.70 s.
- **Pressure Shift**: the same words in their own room (Fun That Builds Good Health, The, 1950) -> the line is closed; next line opens
- **Seed**: Fun That Builds Good Health, 1950 · playing field; boys playing a field game, trees; boys run and collide across the grass; the pack moves left to right.

### B3.12.0 · The Eelman: 'Exactly!'
#### P019 - 01:01:55:21-01:02:01:21
- **Action**: wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both.
- **Camera/Environment**: static, cuts 1.4 s, 3.3 s; no measurable drift; sepia engraving collage, mid-key (luma 137, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · machines: the hill; The Meteorite Vulture, The Eelman, water tower, saw wheel; wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both.
#### P020 - 01:02:01:21-01:02:07:21
- **Action**: the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors.
- **Camera/Environment**: static over-the-shoulder; cut to exterior; no measurable drift; black-and-white, low-key (luma 66, contrast 50); source production sound only; the same sentence at 1.83 s for 2.34 s.
- **Pressure Shift**: the same words in their own room (Don't Be Afraid, 1953) -> the line is closed; next line opens
- **Seed**: Don't Be Afraid, 1953 · living room -> yard; woman (back to lens), boy, dog; the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors.

### B3.14.2 · The Eelman: 'Exactly.'
#### P021 - 01:02:07:21-01:02:13:21
- **Action**: Eelman close, cut to the vulture full figure, cut back to the Eelman.
- **Camera/Environment**: static, alternating; no measurable drift; sepia engraving collage, mid-key (luma 135, contrast 46); road bed (low-passed river hum); found voice enters 1.60 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · premise: the hill; The Eelman, The Meteorite Vulture; Eelman close, cut to the vulture full figure, cut back to the Eelman.
#### P022 - 01:02:13:21-01:02:19:21
- **Action**: over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right.
- **Camera/Environment**: locked frame, animated lines; no measurable drift; black-and-white, mid-key (luma 86, contrast 40); source production sound only; the same sentence at 2.60 s for 0.80 s.
- **Pressure Shift**: the same words in their own room (Speeding Speech, 1950) -> the line is closed; next line opens
- **Seed**: Speeding Speech, 1950 · animated chart; animated map, relay towers, link lines; over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right.

### B3.27.1 · The Eelman: 'A loose part.'
#### P023 - 01:02:19:21-01:02:25:21
- **Action**: Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right.
- **Camera/Environment**: static, one cut; no measurable drift; sepia engraving collage, mid-key (luma 133, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · aftermath: the hill; The Eelman, The Meteorite Vulture, engraved machine in the sky; Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right.
#### P024 - 01:02:25:21-01:02:31:21
- **Action**: a family at dinner; the man centre turns to the boy at right.
- **Camera/Environment**: static medium-wide; measured drift x+72 y+0 px (240 px frame); black-and-white, mid-key (luma 87, contrast 54); source production sound only; the same sentence at 2.34 s for 1.44 s.
- **Pressure Shift**: the same words in their own room (Good Eating Habits, 1951) -> the line is closed; next line opens
- **Seed**: Good Eating Habits, 1951 · dining room; man, woman, children, dining table; a family at dinner; the man centre turns to the boy at right.

### B3.45.1 · The Super Dogmatizer: 'Always on the line.'
#### P025 - 01:02:31:21-01:02:37:21
- **Action**: a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002.
- **Camera/Environment**: locked frame, one cut (0.4 s); measured drift x-94 y+14 px (240 px frame); sepia engraving collage, mid-key (luma 86, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part III · interlude; blank sheet, switchboard of lamps, crossing wires, date board; a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002.
#### P026 - 01:02:37:21-01:02:43:21
- **Action**: the hare bolts through the pine litter out of frame; the frame ends on empty ground.
- **Camera/Environment**: camera tracks fast with the animal, then holds the vacated ground; registration lost (high subject or camera motion); black-and-white, low-key (luma 72, contrast 46); source production sound only; the same sentence at 2.10 s for 1.79 s.
- **Pressure Shift**: the same words in their own room (Hare and the Tortoise, The, 1947) -> the line is closed; next line opens
- **Seed**: The Hare and the Tortoise, 1947 · woodland; hare, pine undergrowth; the hare bolts through the pine litter out of frame; the frame ends on empty ground.

## U4 · Part IV
### B4.9.0 · The Eelman: 'Finished!'
#### P027 - 01:02:43:21-01:02:49:21
- **Action**: vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture.
- **Camera/Environment**: static, cuts 1.4 s, 3.2 s; no measurable drift; sepia engraving collage, mid-key (luma 138, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · building: the hill; The Meteorite Vulture, The Superstructure rig, date board 2002, The Eelman; vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture.
#### P028 - 01:02:49:21-01:02:55:21
- **Action**: close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks.
- **Camera/Environment**: static, shot-reverse-shot; measured drift x-10 y-24 px (240 px frame); black-and-white, low-key (luma 70, contrast 52); source production sound only; the same sentence at 3.04 s for 1.52 s.
- **Pressure Shift**: the same words in their own room (Working Together: A Case History in Labor-Management Cooperation, 1951) -> the line is closed; next line opens
- **Seed**: Working Together, 1951 · office; man in work shirt, man in suit, desk, window blinds; close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks.

### B4.14.0 · The Eelman: 'It keeps the road clean.'
#### P029 - 01:02:55:21-01:03:01:21
- **Action**: the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close.
- **Camera/Environment**: static, three cuts; measured drift x-40 y+12 px (240 px frame); sepia engraving collage, mid-key (luma 140, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · road; road of dated iron covers, The Meteorite Vulture, The Eelman, rig; the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close.
#### P030 - 01:03:01:21-01:03:07:21
- **Action**: ants move over a heap of pupae; cut at 4.4 s to a wider soil surface.
- **Camera/Environment**: static macro; one cut; measured drift x-86 y+12 px (240 px frame); black-and-white, low-key (luma 49, contrast 53); source production sound only; the same sentence at 1.95 s for 2.10 s.
- **Pressure Shift**: the same words in their own room (Ant City, 1949) -> the line is closed; next line opens
- **Seed**: Ant City, 1949 · macro, inside a nest; ant pupae, ants, soil; ants move over a heap of pupae; cut at 4.4 s to a wider soil surface.

### B4.26.1 · The Super Dogmatizer: 'Good morning.'
#### P031 - 01:03:07:21-01:03:13:21
- **Action**: Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman.
- **Camera/Environment**: static, cuts 0.3 s, 5.2 s; measured drift x+81 y-48 px (240 px frame); sepia engraving collage, high-key (luma 152, contrast 68); road bed (low-passed river hum); found voice enters 1.60 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · machine; The Eelman, The Super Dogmatizer; Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman.
#### P032 - 01:03:13:21-01:03:19:21
- **Action**: a steel bridge across a misted valley above rooftops; nothing moves but the haze.
- **Camera/Environment**: slow pan, low contrast; registration lost (high subject or camera motion); black-and-white, mid-key (luma 80, contrast 57); source production sound only; the same sentence at 2.12 s for 1.76 s.
- **Pressure Shift**: the same words in their own room (Valley Town, 1940) -> the line is closed; next line opens
- **Seed**: Valley Town, 1940 · river valley; industrial valley, steel truss bridge, rooftops, haze; a steel bridge across a misted valley above rooftops; nothing moves but the haze.

### B4.30.0 · The Meteorite Vulture: 'We shall see.'
#### P033 - 01:03:19:21-01:03:25:21
- **Action**: Eelman close; cut at 5.0 s to an engraved house with a porch among trees.
- **Camera/Environment**: static, one cut; measured drift x-31 y-14 px (240 px frame); sepia engraving collage, mid-key (luma 132, contrast 48); road bed (low-passed river hum); found voice enters 1.60 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · machine -> porch; The Eelman, house with porch; Eelman close; cut at 5.0 s to an engraved house with a porch among trees.
#### P034 - 01:03:25:21-01:03:31:21
- **Action**: two hands lift a paper strip off a metal rod and turn it to show a scorch line.
- **Camera/Environment**: static insert close-up; registration lost (high subject or camera motion); black-and-white, mid-key (luma 103, contrast 54); source production sound only; the same sentence at 1.82 s for 2.35 s.
- **Pressure Shift**: the same words in their own room (Science in Action: The Flow of Heat (Part I), 1956) -> the line is closed; next line opens
- **Seed**: Science in Action: The Flow of Heat, 1956 · bench; hands, metal rod, paper strip; two hands lift a paper strip off a metal rod and turn it to show a scorch line.

### B4.33.2 · The Meteorite Vulture: 'He sits on his porch.'
#### P035 - 01:03:31:21-01:03:37:21
- **Action**: the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind.
- **Camera/Environment**: static, one cut; measured drift x-81 y-9 px (240 px frame); sepia engraving collage, mid-key (luma 119, contrast 58); road bed (low-passed river hum); found voice enters 1.60 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · thirteen; house with porch, The Meteorite Vulture (small), Number Thirteen (orange paper head, hook); the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind.
#### P036 - 01:03:37:21-01:03:43:21
- **Action**: a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing.
- **Camera/Environment**: reframe from foreground shoulder to seated boy; registration lost (high subject or camera motion); black-and-white, mid-key (luma 136, contrast 62); source production sound only; the same sentence at 2.19 s for 1.62 s.
- **Pressure Shift**: the same words in their own room (Act Your Age, 1949) -> the line is closed; next line opens
- **Seed**: Act Your Age, 1949 · classroom; figure foreground (shoulder), boy at desk, classroom desks; a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing.

### B4.35.0 · The Meteorite Vulture: 'An idea.'
#### P037 - 01:03:43:21-01:03:49:21
- **Action**: Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line.
- **Camera/Environment**: static, one cut; measured drift x+94 y+23 px (240 px frame); sepia engraving collage, mid-key (luma 129, contrast 56); road bed (low-passed river hum); found voice enters 1.60 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · thirteen; Number Thirteen, The Meteorite Vulture; Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line.
#### P038 - 01:03:49:21-01:03:55:21
- **Action**: the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot.
- **Camera/Environment**: camera follows right; registration lost to movement; registration lost (high subject or camera motion); colour, mid-key (luma 97, contrast 59); source production sound only; the same sentence at 0.76 s for 1.50 s.
- **Pressure Shift**: the same words in their own room (Dating: Do's and Don'ts, 1949) -> the line is closed; next line opens
- **Seed**: Dating: Do's and Don'ts, 1949 · hallway (colour); young man in dark coat, boy in white shirt, stairs; the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot.

### B4.47.0 · The Meteorite Vulture: 'Slower.'
#### P039 - 01:03:55:21-01:04:02:00
- **Action**: Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip.
- **Camera/Environment**: static, cuts 1.4 s, 4.0 s; no measurable drift; sepia engraving collage, mid-key (luma 139, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part IV · aftermath; The Eelman, rig, The Meteorite Vulture, road strip; Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip.
#### P040 - 01:04:02:00-01:04:08:00
- **Action**: the vertical channels of the matrix magazine; mechanism moves behind them.
- **Camera/Environment**: static close-up; no measurable drift; black-and-white, mid-key (luma 122, contrast 58); source production sound only; the same sentence at 0.18 s for 2.92 s.
- **Pressure Shift**: the same words in their own room (Typesetting: Linotype (Part I), 1960) -> the line is closed; next line opens
- **Seed**: Typesetting: Linotype, 1960 · machine detail; Linotype magazine, brass matrix channels; the vertical channels of the matrix magazine; mechanism moves behind them.

## U5 · Part V
### B5.2.1 · The Eelman: 'Get on!'
#### P041 - 01:04:08:00-01:04:14:00
- **Action**: the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it.
- **Camera/Environment**: static, three cuts; measured drift x-57 y-21 px (240 px frame); sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part V · bus: the hill; eelMobile bus, The Eelman, The Meteorite Vulture, date board 2007; the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it.
#### P042 - 01:04:14:00-01:04:20:00
- **Action**: four people sit in a row bent over, changing shoes.
- **Camera/Environment**: static wide; no measurable drift; black-and-white, low-key (luma 70, contrast 43); source production sound only; the same sentence at 2.16 s for 1.68 s.
- **Pressure Shift**: the same words in their own room (Let's Go Bowling (Part I), 1955) -> the line is closed; next line opens
- **Seed**: Let's Go Bowling, 1955 · bowling-alley lounge; two women, two men, bowling shoes; four people sit in a row bent over, changing shoes.

### B5.51.2 · The Eelman: 'Crowds.'
#### P043 - 01:04:20:00-01:04:26:00
- **Action**: the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens.
- **Camera/Environment**: static, cuts 0.7 s, 2.4 s; measured drift x+73 y-3 px (240 px frame); sepia engraving collage, mid-key (luma 116, contrast 51); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s.
- **Pressure Shift**: line enters the collage in a borrowed voice -> gate ticks pull it toward its source
- **Seed**: Part V · bateman: the steel cinema; The Meteorite Vulture, date board 2012, framed inner screen: marching band and troops; the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens.
#### P044 - 01:04:26:00-01:04:32:00
- **Action**: the sign card; cut to stylised city silhouettes; cut to a painted crowd.
- **Camera/Environment**: animated cards, cuts; registration lost (high subject or camera motion); colour, mid-key (luma 89, contrast 60); source production sound only; the same sentence at 1.95 s for 2.10 s.
- **Pressure Shift**: the same words in their own room (Man of Action, 1955) -> the line is closed; next line opens
- **Seed**: Man of Action, 1955 · animated (colour); TOWN HALL MEETING TONIGHT sign, city silhouettes, crowd mural; the sign card; cut to stylised city silhouettes; cut to a painted crowd.

## U_TAIL
#### P045 - 01:04:32:00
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
    "when": "01:00:06:00-01:00:18:00, Prologue",
    "where": "Prologue · sheet: grey ground",
    "why": "enters the cut on its first line; nothing in frame opposes it",
    "how": "slow push-in with upward drift; borrowed voice at 1.60 s, left of centre; then static medium-wide; cut to insert close-up"
   },
   "Current_Scene": {
    "who": "The Meteorite Vulture, midway",
    "what": "says 'There it runs.' (P017); the voice is then heard at home in Fun That Builds Good Health, The (1950, P018)",
    "when": "01:01:43:21-01:01:55:21, Part III",
    "where": "Part III · dawn: the hill",
    "why": "keeps the line against a changed voice; the subtitle is the only constant",
    "how": "static wide; borrowed voice at 1.60 s, left of centre; then camera pans with the play; registration lost to subject motion"
   },
   "Update_Scene": {
    "who": "The Meteorite Vulture, last heard",
    "what": "says 'Slower.' (P039); the voice is then heard at home in Typesetting: Linotype (Part I) (1960, P040)",
    "when": "01:03:55:21-01:04:08:00, Part IV",
    "where": "Part IV · aftermath",
    "why": "last line before the end card; the cut stops, not the character",
    "how": "static, cuts 1.4 s, 4.0 s; borrowed voice at 1.60 s, left of centre; then static close-up"
   }
  },
  "The Eelman": {
   "Previous_Scene": {
    "who": "The Eelman, first heard (11 lines in all, each in a different archival voice)",
    "what": "says 'Allow me.' (P003); the voice is then heard at home in Wheels of Progress (1950, P004)",
    "when": "01:00:18:00-01:00:30:00, Part II",
    "where": "Part II · meeting: the yard at dawn",
    "why": "enters the cut on its first line; nothing in frame opposes it",
    "how": "static wide; borrowed voice at 1.60 s, right of centre; then static wide"
   },
   "Current_Scene": {
    "who": "The Eelman, midway",
    "what": "says 'Exactly.' (P021); the voice is then heard at home in Speeding Speech (1950, P022)",
    "when": "01:02:07:21-01:02:19:21, Part III",
    "where": "Part III · premise: the hill",
    "why": "keeps the line against a changed voice; the subtitle is the only constant",
    "how": "static, alternating; borrowed voice at 1.60 s, right of centre; then locked frame, animated lines"
   },
   "Update_Scene": {
    "who": "The Eelman, last heard",
    "what": "says 'Crowds.' (P043); the voice is then heard at home in Man of Action (1955, P044)",
    "when": "01:04:20:00-01:04:32:00, Part V",
    "where": "Part V · bateman: the steel cinema",
    "why": "last line before the end card; the cut stops, not the character",
    "how": "static, cuts 0.7 s, 2.4 s; borrowed voice at 1.60 s, right of centre; then animated cards, cuts"
   }
  },
  "The Super Dogmatizer": {
   "Previous_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Always on the line.'",
    "when": "01:02:31:21, Part III",
    "where": "Part III · interlude",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "locked frame, one cut (0.4 s)"
   },
   "Current_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Always on the line.'",
    "when": "01:02:31:21, Part III",
    "where": "Part III · interlude",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "locked frame, one cut (0.4 s)"
   },
   "Update_Scene": {
    "who": "The Super Dogmatizer, voiced from the archive",
    "what": "says 'Good morning.'",
    "when": "01:03:07:21, Part IV",
    "where": "Part IV · machine",
    "why": "a machine voice placed on the line it broadcasts",
    "how": "static, cuts 0.3 s, 5.2 s"
   }
  },
  "The found voice": {
   "Previous_Scene": {
    "who": "an archival speaker inside the collage",
    "what": "speaks 'I had all the facts and figures down in black and white.' for the The Meteorite Vulture",
    "when": "01:00:06:00",
    "where": "Prologue · sheet: grey ground",
    "why": "placed there by meaning match (carry 0.57)",
    "how": "room reverb, road bed beneath, gate ticks at exit"
   },
   "Current_Scene": {
    "who": "the same speaker at home",
    "what": "says it again in Singing Wires (1951)",
    "when": "01:00:12:00",
    "where": "Singing Wires, 1951 · farmhouse room at night",
    "why": "hard cut on the gate ticks",
    "how": "source production sound, untouched"
   },
   "Update_Scene": {
    "who": "the next speaker",
    "what": "a new voice takes the next line: 'Allow me.'",
    "when": "01:00:18:00",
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



## P000 — 01:00:00:00 to 01:00:06:00
- **Patch Event**: cream card, set text: series name, "The Found Cut", count of lines and films (6.00 s).
- **Base Patch Prompt**: title card: cream card, set text: series name, "The Found Cut", count of lines and films.
- **Clarified Prompt**: 6.00 s. Entities: no figures. cream card, set text: series name, "The Found Cut", count of lines and films. no internal cut. card text only.
- **Cinematic Prompt**: locked frame, no motion; cream card, high-key (luma 227, contrast 21); flat cream, serif type.
- **Director Prompt**: hold; let the sound carry.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 227±10, contrast 21±10; patch must stay inside 6-12 s.
- **Master Patch Prompt**: title card: cream card, set text: series name, "The Found Cut", count of lines and films. locked frame, no motion; cream card, high-key (luma 227, contrast 21); bell chord; no internal cut; card text only; 6.00 s, 01:00:00:00-01:00:06:00.

## P001 — 01:00:06:00 to 01:00:12:00
- **Patch Event**: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it (6.00 s).
- **Base Patch Prompt**: Prologue · sheet: grey ground: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it.
- **Clarified Prompt**: 6.00 s. Entities: survey sheet, brass telescope on tripod. a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. no internal cut. subtitle 'They wrote it down, in numbers.'.
- **Cinematic Prompt**: slow push-in with upward drift; sepia engraving collage, high-key (luma 177, contrast 70); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the survey sheet as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 177±10, contrast 70±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Prologue · sheet: grey ground: a blank survey sheet hangs centre, the telescope stands right; the frame closes on the sheet until its compass rose, title block and a pen nib fill it. slow push-in with upward drift; sepia engraving collage, high-key (luma 177, contrast 70); road bed (low-passed river hum); found voice enters 1.60 s, 2.82 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; no internal cut; subtitle 'They wrote it down, in numbers.'; 6.00 s, 01:00:06:00-01:00:12:00.

## P002 — 01:00:12:00 to 01:00:18:00
- **Patch Event**: the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK (6.00 s).
- **Base Patch Prompt**: Singing Wires, 1951 · farmhouse room at night: the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK.
- **Clarified Prompt**: 6.00 s. Entities: older man in apron (standing), young man (seated, writing), oil lamp, notebook. the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK. internal cuts at 4.54 s, 5.88 s, 5.92 s, 5.96 s. subtitle 'I had all the facts and figures down in black and white.', under it 'answers: They wrote it down, in numbers.'.
- **Cinematic Prompt**: static medium-wide; cut to insert close-up; black-and-white, low-key (luma 51, contrast 63); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.59 s before the sentence so the room is established; the sentence (2.82 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 4.54 s, 5.88 s, 5.92 s, 5.96 s; luma 51±10, contrast 63±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Singing Wires, 1951 · farmhouse room at night: the standing man looks down at the seated one writing under the lamp; cut at 4.5 s to an insert of a hand holding a notebook lettered VO-AG NOTEBOOK. static medium-wide; cut to insert close-up; black-and-white, low-key (luma 51, contrast 63); source production sound only; the same sentence at 1.59 s for 2.82 s; internal cuts at 4.54 s, 5.88 s, 5.92 s, 5.96 s; subtitle 'I had all the facts and figures down in black and white.', under it 'answers: They wrote it down, in numbers.'; 6.00 s, 01:00:12:00-01:00:18:00.

## P003 — 01:00:18:00 to 01:00:24:00
- **Patch Event**: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left (6.00 s).
- **Base Patch Prompt**: Part II · meeting: the yard at dawn: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Eelman, pole, framed plate. the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. no internal cut. subtitle 'Allow me.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 131, contrast 27); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 131±10, contrast 27±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting: the yard at dawn: the vulture sits on the pole top; the Eelman lies at the pole foot, head raised; the plate he was cut from hangs left. static wide; sepia engraving collage, mid-key (luma 131, contrast 27); road bed (low-passed river hum); found voice enters 1.60 s, 2.00 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; no internal cut; subtitle 'Allow me.'; 6.00 s, 01:00:18:00-01:00:24:00.

## P004 — 01:00:24:00 to 01:00:30:00
- **Patch Event**: a family of five sits at a white-clothed table; the man at left speaks toward the table (6.00 s).
- **Base Patch Prompt**: Wheels of Progress, 1950 · dining room (colour): a family of five sits at a white-clothed table; the man at left speaks toward the table.
- **Clarified Prompt**: 6.00 s. Entities: man, woman, three children, dining table. a family of five sits at a white-clothed table; the man at left speaks toward the table. no internal cut. subtitle "Hey, that's for me.", under it 'answers: Allow me.'.
- **Cinematic Prompt**: static wide; colour, mid-key (luma 96, contrast 74); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.45 s before the sentence so the room is established; the sentence (2.00 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 96±10, contrast 74±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Wheels of Progress, 1950 · dining room (colour): a family of five sits at a white-clothed table; the man at left speaks toward the table. static wide; colour, mid-key (luma 96, contrast 74); source production sound only; the same sentence at 0.45 s for 2.00 s; no internal cut; subtitle "Hey, that's for me.", under it 'answers: Allow me.'; 6.00 s, 01:00:24:00-01:00:30:00.

## P005 — 01:00:30:00 to 01:00:36:00
- **Patch Event**: the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch (6.00 s).
- **Base Patch Prompt**: Part II · meeting: the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Eelman, pole. the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch. internal cuts at 1.42 s, 2.88 s. subtitle 'I saw.'.
- **Cinematic Prompt**: static wide, two internal cuts (1.4 s, 2.9 s); sepia engraving collage, high-key (luma 141, contrast 29); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s, 2.88 s; luma 141±10, contrast 29±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting: the same yard: vulture on the pole, Eelman at its foot; the series coverage cuts twice inside the patch. static wide, two internal cuts (1.4 s, 2.9 s); sepia engraving collage, high-key (luma 141, contrast 29); road bed (low-passed river hum); found voice enters 1.60 s, 1.30 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 2.88 s; subtitle 'I saw.'; 6.00 s, 01:00:30:00-01:00:36:00.

## P006 — 01:00:36:00 to 01:00:42:00
- **Patch Event**: close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left (6.00 s).
- **Base Patch Prompt**: Going Steady?, 1951 · living room, patterned wallpaper: close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left.
- **Clarified Prompt**: 6.00 s. Entities: young woman, young man. close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left. internal cuts at 0.75 s. subtitle 'Yes, I see.', under it 'answers: I saw.'.
- **Cinematic Prompt**: static close-ups, one cut; black-and-white, mid-key (luma 133, contrast 63); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.35 s before the sentence so the room is established; the sentence (1.30 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 0.75 s; luma 133±10, contrast 63±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Going Steady?, 1951 · living room, patterned wallpaper: close-up of the woman smiling; cut at 0.75 s to the man in medium close-up, speaking, turning his head screen left. static close-ups, one cut; black-and-white, mid-key (luma 133, contrast 63); source production sound only; the same sentence at 2.35 s for 1.30 s; internal cuts at 0.75 s; subtitle 'Yes, I see.', under it 'answers: I saw.'; 6.00 s, 01:00:36:00-01:00:42:00.

## P007 — 01:00:42:00 to 01:00:48:00
- **Patch Event**: vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture (6.00 s).
- **Base Patch Prompt**: Part II · meeting: vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Eelman. vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture. internal cuts at 1.42 s, 3.88 s. subtitle 'Out of the sky!'.
- **Cinematic Prompt**: static close shots, alternating (cuts 1.4 s, 3.9 s); sepia engraving collage, mid-key (luma 135, contrast 35); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s, 3.88 s; luma 135±10, contrast 35±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting: vulture close; cut to the Eelman in profile, paper hat on, body trailing right; cut back to the vulture. static close shots, alternating (cuts 1.4 s, 3.9 s); sepia engraving collage, mid-key (luma 135, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 2.04 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 3.88 s; subtitle 'Out of the sky!'; 6.00 s, 01:00:42:00-01:00:48:00.

## P008 — 01:00:48:00 to 01:00:54:00
- **Patch Event**: children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky (6.00 s).
- **Base Patch Prompt**: A Day at the Fair, 1947 · fairground: children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky.
- **Clarified Prompt**: 6.00 s. Entities: children on a fairground ride, ride structure, sky. children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky. no internal cut. subtitle 'Up, up, high in the air.', under it 'answers: Out of the sky!'.
- **Cinematic Prompt**: camera on the ride: violent lateral travel, registration lost; black-and-white, mid-key (luma 103, contrast 76); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.98 s before the sentence so the room is established; the sentence (2.04 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 103±10, contrast 76±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: A Day at the Fair, 1947 · fairground: children seated in a ride car face the lens; the ride swings, the frame smears laterally and ends on streaking treetops and sky. camera on the ride: violent lateral travel, registration lost; black-and-white, mid-key (luma 103, contrast 76); source production sound only; the same sentence at 1.98 s for 2.04 s; no internal cut; subtitle 'Up, up, high in the air.', under it 'answers: Out of the sky!'; 6.00 s, 01:00:48:00-01:00:54:00.

## P009 — 01:00:54:00 to 01:01:01:06
- **Patch Event**: vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost (7.25 s).
- **Base Patch Prompt**: Part II · meeting -> boundary yard: vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost.
- **Clarified Prompt**: 7.25 s. Entities: The Meteorite Vulture, poles, wall line. vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost. internal cuts at 0.08 s, 4.58 s. subtitle 'Things come down.'.
- **Cinematic Prompt**: static close, cut to static wide; sepia engraving collage, high-key (luma 143, contrast 33); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 174 frames at 24 fps; internal cuts at 0.08 s, 4.58 s; luma 143±10, contrast 33±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · meeting -> boundary yard: vulture close; cut at 4.6 s to the wide yard: a row of poles, the vulture on the leftmost. static close, cut to static wide; sepia engraving collage, high-key (luma 143, contrast 33); road bed (low-passed river hum); found voice enters 1.60 s, 4.04 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 0.08 s, 4.58 s; subtitle 'Things come down.'; 7.25 s, 01:00:54:00-01:01:01:06.

## P010 — 01:01:01:06 to 01:01:07:21
- **Patch Event**: three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him (6.62 s).
- **Base Patch Prompt**: A Place to Live, 1948 · city street: three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him.
- **Clarified Prompt**: 6.62 s. Entities: three boys, boy in cap, street traffic. three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him. no internal cut. subtitle 'A lot has to be torn down, but right now a lot has to be fixed too.', under it 'answers: Things come down.'.
- **Cinematic Prompt**: static group shot, cut to close-up; traffic crosses background; black-and-white, mid-key (luma 108, contrast 63); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.30 s before the sentence so the room is established; the sentence (4.04 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 159 frames at 24 fps; no internal cut; luma 108±10, contrast 63±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: A Place to Live, 1948 · city street: three boys grouped, faces lit; cut to one boy in a cap in close-up, a street with passing vehicles behind him. static group shot, cut to close-up; traffic crosses background; black-and-white, mid-key (luma 108, contrast 63); source production sound only; the same sentence at 1.30 s for 4.04 s; no internal cut; subtitle 'A lot has to be torn down, but right now a lot has to be fixed too.', under it 'answers: Things come down.'; 6.62 s, 01:01:01:06-01:01:07:21.

## P011 — 01:01:07:21 to 01:01:13:21
- **Patch Event**: the Eelman sits in the throne facing right, the wire rising from it to upper right (6.00 s).
- **Base Patch Prompt**: Part II · kingdom: the yard at dusk: the Eelman sits in the throne facing right, the wire rising from it to upper right.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, throne (Gothic chair), wire to the pole. the Eelman sits in the throne facing right, the wire rising from it to upper right. internal cuts at 3.54 s, 5.12 s. subtitle 'Somebody answered!'.
- **Cinematic Prompt**: static wide; cuts at 3.5 s and 5.1 s (closer); sepia engraving collage, mid-key (luma 88, contrast 22); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 3.54 s, 5.12 s; luma 88±10, contrast 22±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · kingdom: the yard at dusk: the Eelman sits in the throne facing right, the wire rising from it to upper right. static wide; cuts at 3.5 s and 5.1 s (closer); sepia engraving collage, mid-key (luma 88, contrast 22); road bed (low-passed river hum); found voice enters 1.60 s, 1.15 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 3.54 s, 5.12 s; subtitle 'Somebody answered!'; 6.00 s, 01:01:07:21-01:01:13:21.

## P012 — 01:01:13:21 to 01:01:19:21
- **Patch Event**: the woman stands at the window, turns her head right and raises a hand to her chin, listening (6.00 s).
- **Base Patch Prompt**: Machine: Master or Slave?, 1941 · parlour: the woman stands at the window, turns her head right and raises a hand to her chin, listening.
- **Clarified Prompt**: 6.00 s. Entities: woman in apron, window curtains, mantel clock. the woman stands at the window, turns her head right and raises a hand to her chin, listening. no internal cut. subtitle "I've got an answer today.", under it 'answers: Somebody answered!'.
- **Cinematic Prompt**: static medium shot; black-and-white, low-key (luma 64, contrast 49); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.84 s before the sentence so the room is established; the sentence (1.15 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 64±10, contrast 49±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Machine: Master or Slave?, 1941 · parlour: the woman stands at the window, turns her head right and raises a hand to her chin, listening. static medium shot; black-and-white, low-key (luma 64, contrast 49); source production sound only; the same sentence at 2.84 s for 1.15 s; no internal cut; subtitle "I've got an answer today.", under it 'answers: Somebody answered!'; 6.00 s, 01:01:13:21-01:01:19:21.

## P013 — 01:01:19:21 to 01:01:25:21
- **Patch Event**: Eelman in the throne; cut to him closer; cut to the vulture close (6.00 s).
- **Base Patch Prompt**: Part II · kingdom: Eelman in the throne; cut to him closer; cut to the vulture close.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, throne, The Meteorite Vulture. Eelman in the throne; cut to him closer; cut to the vulture close. internal cuts at 1.83 s, 3.42 s. subtitle 'Something did.'.
- **Cinematic Prompt**: static, alternating (cuts 1.8 s, 3.4 s); sepia engraving collage, mid-key (luma 87, contrast 21); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.83 s, 3.42 s; luma 87±10, contrast 21±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · kingdom: Eelman in the throne; cut to him closer; cut to the vulture close. static, alternating (cuts 1.8 s, 3.4 s); sepia engraving collage, mid-key (luma 87, contrast 21); road bed (low-passed river hum); found voice enters 1.60 s, 1.36 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 1.83 s, 3.42 s; subtitle 'Something did.'; 6.00 s, 01:01:19:21-01:01:25:21.

## P014 — 01:01:25:21 to 01:01:31:21
- **Patch Event**: an aircraft crosses grey cloud, banking away and shrinking toward frame right (6.00 s).
- **Base Patch Prompt**: Electronics at Work, 1943 · open sky: an aircraft crosses grey cloud, banking away and shrinking toward frame right.
- **Clarified Prompt**: 6.00 s. Entities: twin-engine aircraft, cloud. an aircraft crosses grey cloud, banking away and shrinking toward frame right. no internal cut. subtitle "Here's what happened.", under it 'answers: Something did.'.
- **Cinematic Prompt**: camera follows the aircraft; long lens; black-and-white, mid-key (luma 84, contrast 35); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.29 s before the sentence so the room is established; the sentence (1.36 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 84±10, contrast 35±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Electronics at Work, 1943 · open sky: an aircraft crosses grey cloud, banking away and shrinking toward frame right. camera follows the aircraft; long lens; black-and-white, mid-key (luma 84, contrast 35); source production sound only; the same sentence at 0.29 s for 1.36 s; no internal cut; subtitle "Here's what happened.", under it 'answers: Something did.'; 6.00 s, 01:01:25:21-01:01:31:21.

## P015 — 01:01:31:21 to 01:01:37:21
- **Patch Event**: Eelman close; cut to the throne wide; the vulture close to end (6.00 s).
- **Base Patch Prompt**: Part II · kingdom: Eelman close; cut to the throne wide; the vulture close to end.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, throne, The Meteorite Vulture. Eelman close; cut to the throne wide; the vulture close to end. internal cuts at 1.42 s. subtitle 'It said just what I said.'.
- **Cinematic Prompt**: static, cut at 1.4 s; sepia engraving collage, mid-key (luma 86, contrast 19); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s; luma 86±10, contrast 19±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part II · kingdom: Eelman close; cut to the throne wide; the vulture close to end. static, cut at 1.4 s; sepia engraving collage, mid-key (luma 86, contrast 19); road bed (low-passed river hum); found voice enters 1.60 s, 1.61 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s; subtitle 'It said just what I said.'; 6.00 s, 01:01:31:21-01:01:37:21.

## P016 — 01:01:37:21 to 01:01:43:21
- **Patch Event**: the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right (6.00 s).
- **Base Patch Prompt**: What to Do on a Date, 1950 · hallway: the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right.
- **Clarified Prompt**: 6.00 s. Entities: teenage boy, banister, second figure. the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right. no internal cut. subtitle 'You heard what I said.', under it 'answers: It said just what I said.'.
- **Cinematic Prompt**: static medium shot; foreground wipe; black-and-white, mid-key (luma 135, contrast 69); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.19 s before the sentence so the room is established; the sentence (1.61 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 135±10, contrast 69±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: What to Do on a Date, 1950 · hallway: the boy leans on the banister, speaking off right; he turns away and a second figure crosses the foreground right. static medium shot; foreground wipe; black-and-white, mid-key (luma 135, contrast 69); source production sound only; the same sentence at 2.19 s for 1.61 s; no internal cut; subtitle 'You heard what I said.', under it 'answers: It said just what I said.'; 6.00 s, 01:01:37:21-01:01:43:21.

## P017 — 01:01:43:21 to 01:01:49:21
- **Patch Event**: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge (6.00 s).
- **Base Patch Prompt**: Part III · dawn: the hill: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Eelman, posts, road of small cars. vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. no internal cut. subtitle 'There it runs.'.
- **Cinematic Prompt**: static wide; sepia engraving collage, mid-key (luma 118, contrast 30); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 118±10, contrast 30±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · dawn: the hill: vulture on a post left, Eelman on a post right; the road strip of small cars runs along the bottom edge. static wide; sepia engraving collage, mid-key (luma 118, contrast 30); road bed (low-passed river hum); found voice enters 1.60 s, 0.70 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; no internal cut; subtitle 'There it runs.'; 6.00 s, 01:01:43:21-01:01:49:21.

## P018 — 01:01:49:21 to 01:01:55:21
- **Patch Event**: boys run and collide across the grass; the pack moves left to right (6.00 s).
- **Base Patch Prompt**: Fun That Builds Good Health, 1950 · playing field: boys run and collide across the grass; the pack moves left to right.
- **Clarified Prompt**: 6.00 s. Entities: boys playing a field game, trees. boys run and collide across the grass; the pack moves left to right. no internal cut. subtitle 'Look at them run.', under it 'answers: There it runs.'.
- **Cinematic Prompt**: camera pans with the play; registration lost to subject motion; black-and-white, mid-key (luma 109, contrast 76); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.65 s before the sentence so the room is established; the sentence (0.70 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 109±10, contrast 76±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Fun That Builds Good Health, 1950 · playing field: boys run and collide across the grass; the pack moves left to right. camera pans with the play; registration lost to subject motion; black-and-white, mid-key (luma 109, contrast 76); source production sound only; the same sentence at 2.65 s for 0.70 s; no internal cut; subtitle 'Look at them run.', under it 'answers: There it runs.'; 6.00 s, 01:01:49:21-01:01:55:21.

## P019 — 01:01:55:21 to 01:02:01:21
- **Patch Event**: wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both (6.00 s).
- **Base Patch Prompt**: Part III · machines: the hill: wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Eelman, water tower, saw wheel. wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both. internal cuts at 1.42 s, 3.33 s. subtitle 'Exactly!'.
- **Cinematic Prompt**: static, cuts 1.4 s, 3.3 s; sepia engraving collage, mid-key (luma 137, contrast 44); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s, 3.33 s; luma 137±10, contrast 44±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · machines: the hill: wide hill with the water tower and saw wheel, vulture left; cut to the Eelman close; cut to a wide with both. static, cuts 1.4 s, 3.3 s; sepia engraving collage, mid-key (luma 137, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 2.34 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 3.33 s; subtitle 'Exactly!'; 6.00 s, 01:01:55:21-01:02:01:21.

## P020 — 01:02:01:21 to 01:02:07:21
- **Patch Event**: the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors (6.00 s).
- **Base Patch Prompt**: Don't Be Afraid, 1953 · living room -> yard: the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors.
- **Clarified Prompt**: 6.00 s. Entities: woman (back to lens), boy, dog. the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors. no internal cut. subtitle "But that's a good example of exactly what I mean.", under it 'answers: Exactly!'.
- **Cinematic Prompt**: static over-the-shoulder; cut to exterior; black-and-white, low-key (luma 66, contrast 50); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.83 s before the sentence so the room is established; the sentence (2.34 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 66±10, contrast 50±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Don't Be Afraid, 1953 · living room -> yard: the boy faces the woman and speaks; the last frames are the boy hugging a dog in leaves outdoors. static over-the-shoulder; cut to exterior; black-and-white, low-key (luma 66, contrast 50); source production sound only; the same sentence at 1.83 s for 2.34 s; no internal cut; subtitle "But that's a good example of exactly what I mean.", under it 'answers: Exactly!'; 6.00 s, 01:02:01:21-01:02:07:21.

## P021 — 01:02:07:21 to 01:02:13:21
- **Patch Event**: Eelman close, cut to the vulture full figure, cut back to the Eelman (6.00 s).
- **Base Patch Prompt**: Part III · premise: the hill: Eelman close, cut to the vulture full figure, cut back to the Eelman.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, The Meteorite Vulture. Eelman close, cut to the vulture full figure, cut back to the Eelman. no internal cut. subtitle 'Exactly.'.
- **Cinematic Prompt**: static, alternating; sepia engraving collage, mid-key (luma 135, contrast 46); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 135±10, contrast 46±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · premise: the hill: Eelman close, cut to the vulture full figure, cut back to the Eelman. static, alternating; sepia engraving collage, mid-key (luma 135, contrast 46); road bed (low-passed river hum); found voice enters 1.60 s, 0.80 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; no internal cut; subtitle 'Exactly.'; 6.00 s, 01:02:07:21-01:02:13:21.

## P022 — 01:02:13:21 to 01:02:19:21
- **Patch Event**: over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right (6.00 s).
- **Base Patch Prompt**: Speeding Speech, 1950 · animated chart: over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right.
- **Clarified Prompt**: 6.00 s. Entities: animated map, relay towers, link lines. over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right. no internal cut. subtitle 'Just like that.', under it 'answers: Exactly.'.
- **Cinematic Prompt**: locked frame, animated lines; black-and-white, mid-key (luma 86, contrast 40); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.60 s before the sentence so the room is established; the sentence (0.80 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 86±10, contrast 40±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Speeding Speech, 1950 · animated chart: over an aerial photo, relay-tower icons are joined one to the next by drawn lines; an inset picture appears top right. locked frame, animated lines; black-and-white, mid-key (luma 86, contrast 40); source production sound only; the same sentence at 2.60 s for 0.80 s; no internal cut; subtitle 'Just like that.', under it 'answers: Exactly.'; 6.00 s, 01:02:13:21-01:02:19:21.

## P023 — 01:02:19:21 to 01:02:25:21
- **Patch Event**: Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right (6.00 s).
- **Base Patch Prompt**: Part III · aftermath: the hill: Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, The Meteorite Vulture, engraved machine in the sky. Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right. internal cuts at 2.25 s. subtitle 'A loose part.'.
- **Cinematic Prompt**: static, one cut; sepia engraving collage, mid-key (luma 133, contrast 45); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 2.25 s; luma 133±10, contrast 45±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · aftermath: the hill: Eelman close; cut at 2.25 s to the wide: vulture foreground left, the engraved machine floating above, Eelman right. static, one cut; sepia engraving collage, mid-key (luma 133, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 1.44 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 2.25 s; subtitle 'A loose part.'; 6.00 s, 01:02:19:21-01:02:25:21.

## P024 — 01:02:25:21 to 01:02:31:21
- **Patch Event**: a family at dinner; the man centre turns to the boy at right (6.00 s).
- **Base Patch Prompt**: Good Eating Habits, 1951 · dining room: a family at dinner; the man centre turns to the boy at right.
- **Clarified Prompt**: 6.00 s. Entities: man, woman, children, dining table. a family at dinner; the man centre turns to the boy at right. internal cuts at 0.46 s, 0.50 s, 0.54 s. subtitle 'Or rather part of it.', under it 'answers: A loose part.'.
- **Cinematic Prompt**: static medium-wide; black-and-white, mid-key (luma 87, contrast 54); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.34 s before the sentence so the room is established; the sentence (1.44 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 0.46 s, 0.50 s, 0.54 s; luma 87±10, contrast 54±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Good Eating Habits, 1951 · dining room: a family at dinner; the man centre turns to the boy at right. static medium-wide; black-and-white, mid-key (luma 87, contrast 54); source production sound only; the same sentence at 2.34 s for 1.44 s; internal cuts at 0.46 s, 0.50 s, 0.54 s; subtitle 'Or rather part of it.', under it 'answers: A loose part.'; 6.00 s, 01:02:25:21-01:02:31:21.

## P025 — 01:02:31:21 to 01:02:37:21
- **Patch Event**: a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002 (6.00 s).
- **Base Patch Prompt**: Part III · interlude: a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002.
- **Clarified Prompt**: 6.00 s. Entities: blank sheet, switchboard of lamps, crossing wires, date board. a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002. internal cuts at 0.38 s. subtitle 'Always on the line.'.
- **Cinematic Prompt**: locked frame, one cut (0.4 s); sepia engraving collage, mid-key (luma 86, contrast 35); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the blank sheet as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 0.38 s; luma 86±10, contrast 35±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part III · interlude: a cream sheet with a small inset; cut to a lamp grid with wires crossing it, one row of lamps lit, a board reading THE KINGDOM 2000 then 2002. locked frame, one cut (0.4 s); sepia engraving collage, mid-key (luma 86, contrast 35); road bed (low-passed river hum); found voice enters 1.60 s, 1.79 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s; internal cuts at 0.38 s; subtitle 'Always on the line.'; 6.00 s, 01:02:31:21-01:02:37:21.

## P026 — 01:02:37:21 to 01:02:43:21
- **Patch Event**: the hare bolts through the pine litter out of frame; the frame ends on empty ground (6.00 s).
- **Base Patch Prompt**: The Hare and the Tortoise, 1947 · woodland: the hare bolts through the pine litter out of frame; the frame ends on empty ground.
- **Clarified Prompt**: 6.00 s. Entities: hare, pine undergrowth. the hare bolts through the pine litter out of frame; the frame ends on empty ground. internal cuts at 1.33 s, 1.67 s, 3.50 s, 4.38 s, 4.42 s. subtitle 'Swiftly down toward the finish line.', under it 'answers: Always on the line.'.
- **Cinematic Prompt**: camera tracks fast with the animal, then holds the vacated ground; black-and-white, low-key (luma 72, contrast 46); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.10 s before the sentence so the room is established; the sentence (1.79 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.33 s, 1.67 s, 3.50 s, 4.38 s, 4.42 s; luma 72±10, contrast 46±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: The Hare and the Tortoise, 1947 · woodland: the hare bolts through the pine litter out of frame; the frame ends on empty ground. camera tracks fast with the animal, then holds the vacated ground; black-and-white, low-key (luma 72, contrast 46); source production sound only; the same sentence at 2.10 s for 1.79 s; internal cuts at 1.33 s, 1.67 s, 3.50 s, 4.38 s, 4.42 s; subtitle 'Swiftly down toward the finish line.', under it 'answers: Always on the line.'; 6.00 s, 01:02:37:21-01:02:43:21.

## P027 — 01:02:43:21 to 01:02:49:21
- **Patch Event**: vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture (6.00 s).
- **Base Patch Prompt**: Part IV · building: the hill: vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, The Superstructure rig, date board 2002, The Eelman. vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture. internal cuts at 1.42 s, 3.21 s. subtitle 'Finished!'.
- **Cinematic Prompt**: static, cuts 1.4 s, 3.2 s; sepia engraving collage, mid-key (luma 138, contrast 44); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s, 3.21 s; luma 138±10, contrast 44±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · building: the hill: vulture close; cut to the wide rig of booms, boiler and gears, the vulture small on the line; back to the vulture. static, cuts 1.4 s, 3.2 s; sepia engraving collage, mid-key (luma 138, contrast 44); road bed (low-passed river hum); found voice enters 1.60 s, 1.52 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 3.21 s; subtitle 'Finished!'; 6.00 s, 01:02:43:21-01:02:49:21.

## P028 — 01:02:49:21 to 01:02:55:21
- **Patch Event**: close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks (6.00 s).
- **Base Patch Prompt**: Working Together, 1951 · office: close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks.
- **Clarified Prompt**: 6.00 s. Entities: man in work shirt, man in suit, desk, window blinds. close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks. internal cuts at 5.96 s. subtitle "No, I guess that's all for today.", under it 'answers: Finished!'.
- **Cinematic Prompt**: static, shot-reverse-shot; black-and-white, low-key (luma 70, contrast 52); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 3.04 s before the sentence so the room is established; the sentence (1.52 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 5.96 s; luma 70±10, contrast 52±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Working Together, 1951 · office: close-up of the man in a work shirt looking off left; the man in the suit across the desk speaks. static, shot-reverse-shot; black-and-white, low-key (luma 70, contrast 52); source production sound only; the same sentence at 3.04 s for 1.52 s; internal cuts at 5.96 s; subtitle "No, I guess that's all for today.", under it 'answers: Finished!'; 6.00 s, 01:02:49:21-01:02:55:21.

## P029 — 01:02:55:21 to 01:03:01:21
- **Patch Event**: the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close (6.00 s).
- **Base Patch Prompt**: Part IV · road: the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close.
- **Clarified Prompt**: 6.00 s. Entities: road of dated iron covers, The Meteorite Vulture, The Eelman, rig. the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close. internal cuts at 1.42 s, 3.08 s, 5.71 s. subtitle 'It keeps the road clean.'.
- **Cinematic Prompt**: static, three cuts; sepia engraving collage, mid-key (luma 140, contrast 45); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the road of dated iron covers as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.42 s, 3.08 s, 5.71 s; luma 140±10, contrast 45±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · road: the road of covers dated 1997-2002 recedes to the rig, vulture left; cut to the Eelman close; cut to the rig close. static, three cuts; sepia engraving collage, mid-key (luma 140, contrast 45); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 3.08 s, 5.71 s; subtitle 'It keeps the road clean.'; 6.00 s, 01:02:55:21-01:03:01:21.

## P030 — 01:03:01:21 to 01:03:07:21
- **Patch Event**: ants move over a heap of pupae; cut at 4.4 s to a wider soil surface (6.00 s).
- **Base Patch Prompt**: Ant City, 1949 · macro, inside a nest: ants move over a heap of pupae; cut at 4.4 s to a wider soil surface.
- **Clarified Prompt**: 6.00 s. Entities: ant pupae, ants, soil. ants move over a heap of pupae; cut at 4.4 s to a wider soil surface. internal cuts at 4.38 s. subtitle 'They are street cleaners inside the city.', under it 'answers: It keeps the road clean.'.
- **Cinematic Prompt**: static macro; one cut; black-and-white, low-key (luma 49, contrast 53); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.95 s before the sentence so the room is established; the sentence (2.10 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 4.38 s; luma 49±10, contrast 53±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Ant City, 1949 · macro, inside a nest: ants move over a heap of pupae; cut at 4.4 s to a wider soil surface. static macro; one cut; black-and-white, low-key (luma 49, contrast 53); source production sound only; the same sentence at 1.95 s for 2.10 s; internal cuts at 4.38 s; subtitle 'They are street cleaners inside the city.', under it 'answers: It keeps the road clean.'; 6.00 s, 01:03:01:21-01:03:07:21.

## P031 — 01:03:07:21 to 01:03:13:21
- **Patch Event**: Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman (6.00 s).
- **Base Patch Prompt**: Part IV · machine: Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, The Super Dogmatizer. Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman. internal cuts at 0.33 s, 5.21 s. subtitle 'Good morning.'.
- **Cinematic Prompt**: static, cuts 0.3 s, 5.2 s; sepia engraving collage, high-key (luma 152, contrast 68); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 0.33 s, 5.21 s; luma 152±10, contrast 68±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · machine: Eelman close; cut to the Dogmatizer, a head whose face is a loudspeaker horn and a lens, on cream; back to the Eelman. static, cuts 0.3 s, 5.2 s; sepia engraving collage, high-key (luma 152, contrast 68); road bed (low-passed river hum); found voice enters 1.60 s, 1.76 s long, in room reverb, centre; projector-gate ticks in the last 0.4 s; internal cuts at 0.33 s, 5.21 s; subtitle 'Good morning.'; 6.00 s, 01:03:07:21-01:03:13:21.

## P032 — 01:03:13:21 to 01:03:19:21
- **Patch Event**: a steel bridge across a misted valley above rooftops; nothing moves but the haze (6.00 s).
- **Base Patch Prompt**: Valley Town, 1940 · river valley: a steel bridge across a misted valley above rooftops; nothing moves but the haze.
- **Clarified Prompt**: 6.00 s. Entities: industrial valley, steel truss bridge, rooftops, haze. a steel bridge across a misted valley above rooftops; nothing moves but the haze. no internal cut. subtitle 'Fine morning, good times.', under it 'answers: Good morning.'.
- **Cinematic Prompt**: slow pan, low contrast; black-and-white, mid-key (luma 80, contrast 57); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.12 s before the sentence so the room is established; the sentence (1.76 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 80±10, contrast 57±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Valley Town, 1940 · river valley: a steel bridge across a misted valley above rooftops; nothing moves but the haze. slow pan, low contrast; black-and-white, mid-key (luma 80, contrast 57); source production sound only; the same sentence at 2.12 s for 1.76 s; no internal cut; subtitle 'Fine morning, good times.', under it 'answers: Good morning.'; 6.00 s, 01:03:13:21-01:03:19:21.

## P033 — 01:03:19:21 to 01:03:25:21
- **Patch Event**: Eelman close; cut at 5.0 s to an engraved house with a porch among trees (6.00 s).
- **Base Patch Prompt**: Part IV · machine -> porch: Eelman close; cut at 5.0 s to an engraved house with a porch among trees.
- **Clarified Prompt**: 6.00 s. Entities: The Eelman, house with porch. Eelman close; cut at 5.0 s to an engraved house with a porch among trees. internal cuts at 4.96 s. subtitle 'We shall see.'.
- **Cinematic Prompt**: static, one cut; sepia engraving collage, mid-key (luma 132, contrast 48); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 4.96 s; luma 132±10, contrast 48±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · machine -> porch: Eelman close; cut at 5.0 s to an engraved house with a porch among trees. static, one cut; sepia engraving collage, mid-key (luma 132, contrast 48); road bed (low-passed river hum); found voice enters 1.60 s, 2.35 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 4.96 s; subtitle 'We shall see.'; 6.00 s, 01:03:19:21-01:03:25:21.

## P034 — 01:03:25:21 to 01:03:31:21
- **Patch Event**: two hands lift a paper strip off a metal rod and turn it to show a scorch line (6.00 s).
- **Base Patch Prompt**: Science in Action: The Flow of Heat, 1956 · bench: two hands lift a paper strip off a metal rod and turn it to show a scorch line.
- **Clarified Prompt**: 6.00 s. Entities: hands, metal rod, paper strip. two hands lift a paper strip off a metal rod and turn it to show a scorch line. no internal cut. subtitle "Let's take the paper up and we see what happens.", under it 'answers: We shall see.'.
- **Cinematic Prompt**: static insert close-up; black-and-white, mid-key (luma 103, contrast 54); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.82 s before the sentence so the room is established; the sentence (2.35 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 103±10, contrast 54±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Science in Action: The Flow of Heat, 1956 · bench: two hands lift a paper strip off a metal rod and turn it to show a scorch line. static insert close-up; black-and-white, mid-key (luma 103, contrast 54); source production sound only; the same sentence at 1.82 s for 2.35 s; no internal cut; subtitle "Let's take the paper up and we see what happens.", under it 'answers: We shall see.'; 6.00 s, 01:03:25:21-01:03:31:21.

## P035 — 01:03:31:21 to 01:03:37:21
- **Patch Event**: the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind (6.00 s).
- **Base Patch Prompt**: Part IV · thirteen: the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind.
- **Clarified Prompt**: 6.00 s. Entities: house with porch, The Meteorite Vulture (small), Number Thirteen (orange paper head, hook). the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind. internal cuts at 3.54 s. subtitle 'He sits on his porch.'.
- **Cinematic Prompt**: static, one cut; sepia engraving collage, mid-key (luma 119, contrast 58); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the house with porch as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 3.54 s; luma 119±10, contrast 58±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · thirteen: the porch house; cut at 3.5 s to Number Thirteen in a dark coat, orange head in profile, hook in hand, a tiled roof behind. static, one cut; sepia engraving collage, mid-key (luma 119, contrast 58); road bed (low-passed river hum); found voice enters 1.60 s, 1.62 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 3.54 s; subtitle 'He sits on his porch.'; 6.00 s, 01:03:31:21-01:03:37:21.

## P036 — 01:03:37:21 to 01:03:43:21
- **Patch Event**: a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing (6.00 s).
- **Base Patch Prompt**: Act Your Age, 1949 · classroom: a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing.
- **Clarified Prompt**: 6.00 s. Entities: figure foreground (shoulder), boy at desk, classroom desks. a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing. no internal cut. subtitle 'He was sitting right there.', under it 'answers: He sits on his porch.'.
- **Cinematic Prompt**: reframe from foreground shoulder to seated boy; black-and-white, mid-key (luma 136, contrast 62); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.19 s before the sentence so the room is established; the sentence (1.62 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 136±10, contrast 62±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Act Your Age, 1949 · classroom: a shoulder fills the right of frame over empty desks; the frame finds a boy seated writing. reframe from foreground shoulder to seated boy; black-and-white, mid-key (luma 136, contrast 62); source production sound only; the same sentence at 2.19 s for 1.62 s; no internal cut; subtitle 'He was sitting right there.', under it 'answers: He sits on his porch.'; 6.00 s, 01:03:37:21-01:03:43:21.

## P037 — 01:03:43:21 to 01:03:49:21
- **Patch Event**: Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line (6.00 s).
- **Base Patch Prompt**: Part IV · thirteen: Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line.
- **Clarified Prompt**: 6.00 s. Entities: Number Thirteen, The Meteorite Vulture. Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line. internal cuts at 3.25 s. subtitle 'An idea.'.
- **Cinematic Prompt**: static, one cut; sepia engraving collage, mid-key (luma 129, contrast 56); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the Number Thirteen as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 3.25 s; luma 129±10, contrast 56±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · thirteen: Number Thirteen in profile with the hook; cut at 3.25 s to the vulture full figure on the line. static, one cut; sepia engraving collage, mid-key (luma 129, contrast 56); road bed (low-passed river hum); found voice enters 1.60 s, 1.50 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 3.25 s; subtitle 'An idea.'; 6.00 s, 01:03:43:21-01:03:49:21.

## P038 — 01:03:49:21 to 01:03:55:21
- **Patch Event**: the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot (6.00 s).
- **Base Patch Prompt**: Dating: Do's and Don'ts, 1949 · hallway (colour): the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot.
- **Clarified Prompt**: 6.00 s. Entities: young man in dark coat, boy in white shirt, stairs. the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot. no internal cut. subtitle "That's the general idea.", under it 'answers: An idea.'.
- **Cinematic Prompt**: camera follows right; registration lost to movement; colour, mid-key (luma 97, contrast 59); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.76 s before the sentence so the room is established; the sentence (1.50 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 97±10, contrast 59±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Dating: Do's and Don'ts, 1949 · hallway (colour): the young man, head down, crosses right to the stairs; the boy in white enters and they meet at the stair foot. camera follows right; registration lost to movement; colour, mid-key (luma 97, contrast 59); source production sound only; the same sentence at 0.76 s for 1.50 s; no internal cut; subtitle "That's the general idea.", under it 'answers: An idea.'; 6.00 s, 01:03:49:21-01:03:55:21.

## P039 — 01:03:55:21 to 01:04:02:00
- **Patch Event**: Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip (6.12 s).
- **Base Patch Prompt**: Part IV · aftermath: Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip.
- **Clarified Prompt**: 6.12 s. Entities: The Eelman, rig, The Meteorite Vulture, road strip. Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip. internal cuts at 1.42 s, 4.00 s. subtitle 'Slower.'.
- **Cinematic Prompt**: static, cuts 1.4 s, 4.0 s; sepia engraving collage, mid-key (luma 139, contrast 42); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Eelman as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 147 frames at 24 fps; internal cuts at 1.42 s, 4.00 s; luma 139±10, contrast 42±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part IV · aftermath: Eelman close; cut to the rig wide with the vulture; cut to empty sky over the road strip. static, cuts 1.4 s, 4.0 s; sepia engraving collage, mid-key (luma 139, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 2.92 s long, in room reverb, panned left; projector-gate ticks in the last 0.4 s; internal cuts at 1.42 s, 4.00 s; subtitle 'Slower.'; 6.12 s, 01:03:55:21-01:04:02:00.

## P040 — 01:04:02:00 to 01:04:08:00
- **Patch Event**: the vertical channels of the matrix magazine; mechanism moves behind them (6.00 s).
- **Base Patch Prompt**: Typesetting: Linotype, 1960 · machine detail: the vertical channels of the matrix magazine; mechanism moves behind them.
- **Clarified Prompt**: 6.00 s. Entities: Linotype magazine, brass matrix channels. the vertical channels of the matrix magazine; mechanism moves behind them. no internal cut. subtitle "Now we'll see the whole operation in slow motion.", under it 'answers: Slower.'.
- **Cinematic Prompt**: static close-up; black-and-white, mid-key (luma 122, contrast 58); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 0.18 s before the sentence so the room is established; the sentence (2.92 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 122±10, contrast 58±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Typesetting: Linotype, 1960 · machine detail: the vertical channels of the matrix magazine; mechanism moves behind them. static close-up; black-and-white, mid-key (luma 122, contrast 58); source production sound only; the same sentence at 0.18 s for 2.92 s; no internal cut; subtitle "Now we'll see the whole operation in slow motion.", under it 'answers: Slower.'; 6.00 s, 01:04:02:00-01:04:08:00.

## P041 — 01:04:08:00 to 01:04:14:00
- **Patch Event**: the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it (6.00 s).
- **Base Patch Prompt**: Part V · bus: the hill: the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it.
- **Clarified Prompt**: 6.00 s. Entities: eelMobile bus, The Eelman, The Meteorite Vulture, date board 2007. the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it. internal cuts at 1.88 s, 4.00 s, 5.08 s. subtitle 'Get on!'.
- **Cinematic Prompt**: static, three cuts; sepia engraving collage, high-key (luma 143, contrast 42); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the eelMobile bus as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 1.88 s, 4.00 s, 5.08 s; luma 143±10, contrast 42±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part V · bus: the hill: the blue-and-white bus with an eel head for a bonnet, the Eelman above it; cut to the vulture close; cut back to the bus, the vulture beside it. static, three cuts; sepia engraving collage, high-key (luma 143, contrast 42); road bed (low-passed river hum); found voice enters 1.60 s, 1.68 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 1.88 s, 4.00 s, 5.08 s; subtitle 'Get on!'; 6.00 s, 01:04:08:00-01:04:14:00.

## P042 — 01:04:14:00 to 01:04:20:00
- **Patch Event**: four people sit in a row bent over, changing shoes (6.00 s).
- **Base Patch Prompt**: Let's Go Bowling, 1955 · bowling-alley lounge: four people sit in a row bent over, changing shoes.
- **Clarified Prompt**: 6.00 s. Entities: two women, two men, bowling shoes. four people sit in a row bent over, changing shoes. no internal cut. subtitle "Hey, let's get a move on.", under it 'answers: Get on!'.
- **Cinematic Prompt**: static wide; black-and-white, low-key (luma 70, contrast 43); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 2.16 s before the sentence so the room is established; the sentence (1.68 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 70±10, contrast 43±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Let's Go Bowling, 1955 · bowling-alley lounge: four people sit in a row bent over, changing shoes. static wide; black-and-white, low-key (luma 70, contrast 43); source production sound only; the same sentence at 2.16 s for 1.68 s; no internal cut; subtitle "Hey, let's get a move on.", under it 'answers: Get on!'; 6.00 s, 01:04:14:00-01:04:20:00.

## P043 — 01:04:20:00 to 01:04:26:00
- **Patch Event**: the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens (6.00 s).
- **Base Patch Prompt**: Part V · bateman: the steel cinema: the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens.
- **Clarified Prompt**: 6.00 s. Entities: The Meteorite Vulture, date board 2012, framed inner screen: marching band and troops. the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens. internal cuts at 0.71 s, 2.42 s. subtitle 'Crowds.'.
- **Cinematic Prompt**: static, cuts 0.7 s, 2.4 s; sepia engraving collage, mid-key (luma 116, contrast 51); flat paper planes, engraved hatching, no depth of field, no grain beyond the paper.
- **Director Prompt**: hold the The Meteorite Vulture as the frame's anchor; the borrowed voice lands at 1.60 s and nothing in picture reacts to it; leave the last 0.4 s to the gate ticks.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; internal cuts at 0.71 s, 2.42 s; luma 116±10, contrast 51±10; no new figure enters; no lip movement matched to the voice; voice level speech-matched, room reverb only; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Part V · bateman: the steel cinema: the vulture on the line; cut to the framed inner film: a band and ranks marching toward the lens. static, cuts 0.7 s, 2.4 s; sepia engraving collage, mid-key (luma 116, contrast 51); road bed (low-passed river hum); found voice enters 1.60 s, 2.10 s long, in room reverb, panned right; projector-gate ticks in the last 0.4 s; internal cuts at 0.71 s, 2.42 s; subtitle 'Crowds.'; 6.00 s, 01:04:20:00-01:04:26:00.

## P044 — 01:04:26:00 to 01:04:32:00
- **Patch Event**: the sign card; cut to stylised city silhouettes; cut to a painted crowd (6.00 s).
- **Base Patch Prompt**: Man of Action, 1955 · animated (colour): the sign card; cut to stylised city silhouettes; cut to a painted crowd.
- **Clarified Prompt**: 6.00 s. Entities: TOWN HALL MEETING TONIGHT sign, city silhouettes, crowd mural. the sign card; cut to stylised city silhouettes; cut to a painted crowd. no internal cut. subtitle 'More groups, more organizations joining in.', under it 'answers: Crowds.'.
- **Cinematic Prompt**: animated cards, cuts; colour, mid-key (luma 89, contrast 60); native film grain and gate weave of the source, 4:3 pillarboxed in 16:9.
- **Director Prompt**: start 1.95 s before the sentence so the room is established; the sentence (2.10 s) is the patch's centre; let the source's own action continue past it.
- **Stress-Test Prompt**: exactly 144 frames at 24 fps; no internal cut; luma 89±10, contrast 60±10; source picture and sound unaltered, not regraded, not stabilised; patch must stay inside 6-12 s.
- **Master Patch Prompt**: Man of Action, 1955 · animated (colour): the sign card; cut to stylised city silhouettes; cut to a painted crowd. animated cards, cuts; colour, mid-key (luma 89, contrast 60); source production sound only; the same sentence at 1.95 s for 2.10 s; no internal cut; subtitle 'More groups, more organizations joining in.', under it 'answers: Crowds.'; 6.00 s, 01:04:26:00-01:04:32:00.

## P045 — 01:04:32:00 to 01:04:40:00
- **Patch Event**: cream card listing the films used (8.00 s).
- **Base Patch Prompt**: end card: cream card listing the films used.
- **Clarified Prompt**: 8.00 s. Entities: end card. cream card listing the films used. no internal cut. card text only.
- **Cinematic Prompt**: locked frame, no motion; cream card, high-key (luma 224, contrast 19); flat cream, serif type.
- **Director Prompt**: hold; let the sound carry.
- **Stress-Test Prompt**: exactly 192 frames at 24 fps; no internal cut; luma 224±10, contrast 19±10; patch must stay inside 6-12 s.
- **Master Patch Prompt**: end card: cream card listing the films used. locked frame, no motion; cream card, high-key (luma 224, contrast 19); Eelman glide, then silence; no internal cut; card text only; 8.00 s, 01:04:32:00-01:04:40:00.

