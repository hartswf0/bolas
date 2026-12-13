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

- **The double act and its voices** (as settled in Part II, under the casting rule of `../../../part-4/BRIEF.md`):
  - the Meteorite Vulture: **`am_liam`, speed 0.8**, dry, panned left. **Recast.** The pilot's `am_santa` (0.86) inverts the casting gate: it is higher and far wider in pitch than the Eelman. `am_echo` (0.8), the first recast, is lower but wider in range on these lines (F0 IQR 42 Hz against the Eelman's 39), so it fails "no wider". `am_liam` at 0.8 passes, and Part IV settled on the same voice. Do not use `am_onyx` (Pugg's voice in the Sixth Sally).
  - the Eelman: `am_puck`, speed **1.08**, `tin`, panned right.
  - Measure the casting gate on the film's own audio with `casting.py` (it is in `speech.json`): a recast that passes on dry test lines can fail under the beds.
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

## What Part II added (`part-2/ernst/build/`)

| where | what | call |
|---|---|---|
| `series/casting.py` | **The casting gate**: YIN F0 per speaker inside its own line windows on the film's audio; words per second; the gate (Vulture lower, no wider, Eelman at least 1.3x faster). | `speaker_stats(audio, sr, lines)`, `gate(stats)` |
| `series/leitmotif.py` | **`limit_tp(x, ceiling_db=-2)`**: a true-peak limiter (peaks found on the signal oversampled 4x, as ebur128 finds them), so the delivered AAC stays under -1 dBTP; the pilot's `limit` is a sample-peak limiter and let +0.7 dBTP through. **`surface(x)`**: a 1924 recording heard as a 78 (band 100-5000 Hz, shellac hiss and crackle, the groove's swish) - carried-over rule 4. **`through_wall(x, cutoff)`**: a recording heard through a wall that rises (a time-varying lowpass). **`dial_tone(d)`**: the North American dial tone (350 + 440 Hz), Kingdom Come's chord. | |
| `series/interlude.py` | **`inside=`**: the interlude's last image, inside the square, is now the part's own (a function `(t, t_on) -> RGB`); without it, the pilot's switchboard. | `Interlude(..., inside=f)` |
| `lib/world.py` | **`to_rgb(P, night, rust, light, verd)`**: two more inks. `light` prints lit paper, warm and unaffected by the night (a forge, a torch, a lit eye, a light running down a wire); `verd` prints ink and paper grey-green (cast metal: the Vulture, carried-over rule 8). **`ground_clean(w, h)`**: Doré's plain without its bottom rows, where the engravers signed (G. Doré, Quartley) - rule 7. | |
| `lib/kit2.py` | **The Part II Eelman, `eelman_line(scale)` / `eelman_pose(scale, mouth, rot, flip, wave, eye, phase)`**: the series' Eelman (shade 2, the Conger, the pointed hat, the barbs, the eye) built on the Kingdom II score's drawn line: the line is its back, its first three corners the hat. The Conger's engraving is drawn along the line as a strip, so the body can run in a wave (`wave`, `phase`). The pilot's Eelman (`kit.eelman`) is a straight Conger: later parts may use either, but this one is the one that was cut. Also the Part II objects, each cut from a public-domain trade catalogue or manual: `hand` (Buffalo Forge 1908), `torch` (Satterlee 1920), `forge` (Buffalo Forge 1908), `wall_face_strip` (Fig. 328, Rivington's Notes, 1876), `tpole` (Fig. 296, Miller 1899), `throne` (Baxter C. Swan 1887), `iron_face` (Lavater plate IX), and `metal_man` (Adam and the Metal Men, own drawing). | |
| `lib/scene2.py` | The held scene, drawn layer by layer with **its label mask built from exactly what is drawn** (the meter's labels 1-9 from the same alphas that are pasted), so `Meter.frame` measures the picture, not a stand-in. | `render(f) -> P, light, verd, rust, labels` |
| `check.py` | The carried-over rules measured on the film (listeners, reaction close-ups, the Eelman in the frame with what he names, the Vulture's patina, level, size), after Part IV's. | |

**The line, as a motif** (Part II's, for the parts after it): drawn in soapstone, cut, set free (the Eelman), stretched as a mason's line along the wall's courses (Boundary), strung up out of the frame toward the sky (Kingdom Come). In Part III the line the Dogmatizer speaks down is the same wire.
