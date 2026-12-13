# The series kit (`build/series/`)

These are the parts of the Part III pilot that every later part of *The Mechanical Riverfront Kingdom* reuses, so that Parts I–VIII open, speak, sound and close the same way. A part is made like the Cyberiad films (`../../../../CYBERIAD.md`): one score drives the voices, the timing, the sound and the picture.

## How a part is made

1. **The score.** The part writes its own `build/script.json`, shaped like this pilot's. It holds:
   - a `CAST` of `{name, voice, speed, fx, pan}`;
   - a `SCRIPT` of shots. Each shot has a `room`, `cues` and `lines`.
     - Cues are `{k, at, to}`. Their times are given in seconds or relative to the lines: `'L2.t1+0.5'`, `'L0.t0'`, `'end'`.
     - Lines are `{who, pre | at, say}`, with an optional camera `cam` (the setup that cuts in 0.2 s before the line), `key: true` (a key line: the speaker is shown close, and acts it) and `line: true` (said slower). A shot may give its first camera as `cam0`, and a cue `{k: 'cut', at, cam}` cuts without a line. Since pilot round 1 every shot is cut: the median shot is under 7 s.
   - A shot with `held: true` keeps its own length. In Part III that is the PAE-10 scene, 720 frames.
2. **`build_sound.py`** (per part; this pilot's is the model).
   - It speaks every line with `voice.render_line`, measures it, and places it.
   - It rounds every shot to whole frames and resolves the cues.
   - It writes `timing/<part>.json`, which holds the frame start of every shot, the line times, the per-frame loudness envelope of every line, and the cue seconds.
   - It then lays the leitmotifs (`leitmotif.py`), the effects and the voices in their rooms, and writes one WAV.
3. **The picture reads the timing.** Each shot is a function of `(shot, t)`. No timing is set by hand. Speech moves the speakers through the line envelopes.
4. **`caption.py`** prints the running caption on the panel edge.
5. **`card.py`** opens and closes the part.
6. **`interlude.py`** carries time on to the next part.

## The modules

| file | what it gives | call |
|---|---|---|
| `card.py` | The **year card**: a cast-metal roadside marker with a crest, raised capitals and the Faith in Industry emblem (saw blade on a pole, lattice derrick with tank, needle mast with cross-arm, ringed by FAITH IN INDUSTRY). The words are the part's number, name and years, never Ashton's marker texts. Also `end_card(lines, t, d)`, a page of credits. | `card('III', 'FAITH IN INDUSTRY', 'JULY 4, 1996', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d)` |
| `voice.py` | **Voices** (Kokoro v1.0 ONNX via kokoro-onnx; Apache-2.0). Lines are cached by `voice\|speed\|text`. Effects: `dry`; `tin` (the Eelman, a 3.1 ms comb); `line` (the telephone band, for the Dogmatizer). Also the **speech gate**: in-order recall of content words per speaker, with numbers and ordinals read as words. | `render_line(text, CAST['V'])`, `gate(lines, words)` |
| `leitmotif.py` | **Leitmotifs**, all synthesised except the two 1924 recordings. Also the **level**: `lufs(x)` (BS.1770 integrated loudness, gated; checked against ffmpeg's ebur128) and `limit(x, ceiling)` (a 5 ms look-ahead peak limiter). A part's mix goes to −17 LUFS with the beds at least 10 dB under the speech of their own shot (the Cyberiad's level). | `river(d, rng)`, `congregation(d, root)`, `eelman_glide(d)`, `sequence(d, bpm, notes)`, `bell_chord(root)`, `recording('john_henry', t0, d)`, `radio(x)`, `reverb(x, rt, wet)`, `lufs(x)`, `limit(x)` |
| `caption.py` | **The running caption**: a paper strip at the foot of the frame. Each line is prefixed with its speaker and the words type out as they are spoken. Inside a held scene it carries the ekphrasis instead. | `Caption(entries).draw(rgb, t)`, `from_lines(lines, cast)` |
| `interlude.py` | **The archive interlude.** Public-domain film is toned into the one paper and one ink and set in a ruled frame, labelled large with its own place and year. It draws in to a small square in a ruled sky, and the film cuts into the square: a switchboard (own drawing), its jacks lighting row by row under the next part's voice. The Kingdom's heading and years are printed only over the switchboard, never over archive footage. | `Interlude([Clip(key, start, d, label, offset)], (y0, y1, t0, t1), shrink=(a, b), switch_at=b).frame(t, d)` |

**The leitmotifs:**
- `river`: the Mechanical River drone. It runs wider and louder in each part.
- `congregation`: the souls in open fourths and fifths, a few cents apart.
- `eelman_glide`: a pedal-steel glide.
- `sequence`: Artemyev's slow sequence, played on the machines' own sounds.
- `bell_chord`: the one soft consonant event.
- `recording`: a cut of a 1924 recording, taken by its seconds in the original.
- `radio`: a recording heard from a car.
- `reverb`: a room.

## What stays fixed across the parts

- **The double act and its voices** (recast in Part V after measuring them, see below):
  - the Meteorite Vulture: `am_adam`, speed 0.84, `shift: -2` (played two semitones lower and 12 % slower), dry, panned left. Part III's `am_santa` failed the casting rule on these lines; `am_onyx` is Pugg in the Sixth Sally: do not use it;
  - the Eelman: `am_puck`, speed 1.18, `shift: 1`, `tin`, panned right.
  - Check that the words a part leans on come back from the recogniser (in Part III: "thirteen", "Sky Saw", "sewn", "soul"); reword ("It was sewn shut", "a soul in it") rather than accept a miss.
- **Their figures** live in `../lib/kit.py` and `../lib/shots.py`:
  - **The Vulture** is cut from Yarrell's Egyptian Vulture (1843). It sits on a drawn pole. It acts (`shots.vpose`): its bill opens on its voice (the lower mandible is cut from the plate, `kit.vulture_parts`), its head nods, pitches and turns (mirrored through edge-on) on the key lines, it breathes, shrugs and leans to speak, and between close setups it hops to the other pole.
  - **The Eelman** is a Lavater shade on Yarrell's Conger, with a pointed hat and a barbed tail. It hangs on two wires. It has a mouth cut through the steel (`kit.eelman_mouth`) that opens on its voice; it swings and shivers when it speaks, leans in to argue, and can turn its whole body away (cue `turn`).
  - `shots.close(shot, t, kind, who)` gives either one large against Doré's sky; `shots.cam_at(shot, t)` reads the cut list.
- **The music roles:**
  - *John Henry* (Tanner and Puckett, 1924) belongs to Number 13 and whoever refuses.
  - *Georgia Railroad* (1924) is the road.
  - Both are public domain under the Music Modernization Act, and both are kept as short excerpts in `../../sources/sound/`.
- **The sky keeps its scars.** After Part III, every sky has the torn hole open and the sewn square scar. Use `scene.scar_only(P)` and `scene.hole1_masks(1.0)`.
- **The look:** one paper, one ink. A second ink, rust, is used only for Number 13, and always on the same mark: its head (Lavater's shade 13), in its car window and on its body.
- **The ground is found:** the skies are Doré's own (the Doré Bible Gallery: day plate 25, dawn plate 59, night plate 44: `world.sky`, `world.sky_dawn`, `world.sky_tall`), and so is the hill (plate 59's plain, `world.ground_v`). The builder draws no ruled sky or hill.

## Rules a part must keep

- **Sources:**
  - Use only outside material that is allowed: public domain before 1931 (sound before 1926), CC0, or CC BY with credit.
  - Every fragment goes into `sources.json`, with its region or seconds and its transformations.
- **Ashton:**
  - His sculptures may be consulted from photographs, never reproduced.
  - He is never voiced, drawn or imitated.
  - Short marker phrases may be quoted, with credit on the end card.
- **Places:** archive film is always labelled with its own place and year, and no Kingdom heading or year is printed over it. Nothing outside may pass as Druid Hill (DeKalb County, Georgia; not Atlanta).
- **Held scenes:** a held scene's frames are measured only by its own tool (for PAE-10, the Meter in `paeleo/two-holes/tools/common.py`), on the frames it was given. Nothing else is laid under its sound.


## What Part V added (Kingdom V · The Stoves)

| file | what it gives | call |
|---|---|---|
| `pitch.py` | **The casting gate** (Part IV's carried rule 1). YIN F0 per 512-sample hop; per-speaker median F0, its interquartile range and words per second; the gate: the Vulture lower, no wider, and the Eelman ≥ 1.3× as quick. Measure it on lines cut from the final film (`build/speech.py`). | `yin(x, sr)`, `voice_stats(chunks, sr, n_words, seconds)`, `casting(stats)` |
| `voice.py` | `shift` in a CAST member: a voice lowered (or raised) in semitones by rational resampling, pitch and pace together. Effects `stove` (a voice out of an iron box: 1.9 ms comb, hollow 380–900 Hz body) and `radio` (300–3400 Hz, soft clip, faint hiss: the series' own generic news voice). `num_words` now reads thousands ("Five Thousand"). | `CAST['V'] = {voice, speed, shift: -2, fx}` |
| `leitmotif.py` | **True-peak limiting**: `true_peak(x)` (BS.1770 annex 2, 4× oversampled) and `limit_tp(x, ceiling_db)` (look-ahead limiter on the oversampled envelope). Part III's sample-peak limiter left +0.7 dBTP; Part V mixes to −17 LUFS at a −3 dBTP ceiling: a −2 dBTP ceiling measured −0.7 dBTP after the AAC encode (about 1.3 dB of codec overshoot), so leave 2 dB of headroom below the −1 dBTP rule. **The stoves' instruments**: `draught_chord` (noise blown across tuned stovepipes; no onsets), `iron_clank` (an iron thing set down), `glass` (a christening bottle), `projector_run` (motor hum and an 18 fps shutter). | `limit_tp(mix, -3.0)`, `draught_chord(d, root, notes)` |
| `card.py` | Long part names (VI · THE BATTLE OF DRUID HILL) set smaller so they stay on the plate. | |
| `../lib/kit5.py` | Part V's hybrids: the **stoves** (Perry & Co.'s 1868 catalogue, each with a Lavater head in its door and a flame whose AREA is its strength, Doré's Fiery Furnace inside), the **pump** (Ganot's beam engine with its beam rocking), the **Blowout Preventer** (Ganot's press + drawn reliquary, spool, rams, gauge), the **driver of car 7** (Ganot's workman), the **eelMobile** (drawn coachwork with the Conger's head as its nose), the **Bateman 5000** (Ganot's projector). | `stove(i, h)`, `fire(w, h, strength, t)`, `engine_parts(h)`, `press(h)`, `driver(h)`, `eelmobile(L)`, `projector(h)` |
| `../lib/world.py` | **Hand-laid washes**: `to_rgb5(P, night, inks, glow)` prints one ink on one paper, then colours it where a mask says: `rust` (iron), `verd` (the Vulture's grey-green cast), `blue` (the eelMobile's band), `fire` (vermilion, only fire, printed bright over the paper); `glow` lightens the faces when the fires flare. `hill5(kind)`: the hill of the stoves (Doré's plain above its signatures, tilted up the hill). | `to_rgb5(P, .3, inks, glow)` |
| `../lib/act.py` | The double act, moved out of `shots.py` so a part's shots can import it. Part V: every paste of the Vulture is recorded in `MASK['verd']` (so it is printed grey-green), the Eelman's in `MASK['steel']`; both listeners move while the other speaks (`hearing(shot, who, t)` gates it on the line itself, not only on its loudness, with a slow and a faster sway: the Vulture's head follows the Eelman, the Eelman sways on its wires) so two-shots pass the listener rule (≥ 1 % moving pixels in the listener's box); a small Vulture in a wide also needs an event to react to (the bottle cue: it turns to watch, flinches, turns back). | `vulture(...)`, `eelman(...)`, `close(...)`, `cuts(shot)`, `cam_at(shot, t)` |

**What a later part should know.**
- **The stoves exist from 2008 on**, twelve in a row on the hill (`lib/stage.py`), stove 7 (index 6) hand-fed by the driver of car 7 and still burning; the other eleven dark since 2010; the black ground spreading at the lower right; the Blowout Preventer standing in the line with the Vulture perched on its crown; 55 furnaces by 2013 (`shots.FURN`).
- **Chorus voices**: a crowd that speaks only numbers is gated as one speaker scored on all its words (`one` is on the stop list); each member keeps its own Kokoro voice (`script.json` S1–S12, F55).
- **Bed loudness**: `build_sound.py` now measures the loudest 400 ms of bed with `uniform_filter1d` (Part III's `np.convolve` took minutes).
