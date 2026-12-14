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

- **The double act and its voices:**
  - the Meteorite Vulture: `am_santa`, speed 0.86, dry, panned left (until pilot round 1 it was `am_onyx`, which is Pugg's voice in the Sixth Sally: do not use it);
  - the Eelman: `am_puck`, speed 1.06, `tin`, panned right.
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

## What Part IV added to the kit (and what changed)

- **`casting.py` (new): the casting gate, measured.** `yin(x, sr)` is a NumPy YIN pitch tracker; `f0_stats` gives the median and inter-quartile range of F0; `speaker_stats(audio, sr, lines)` measures each speaker inside their own line windows (F0, words, seconds of speech, words per second); `gate(stats, 'V', 'E', 1.3)` checks the series rule: the Vulture's median F0 below the Eelman's, its range no wider, the Eelman/Vulture rate at least 1.3. `speech.py` now writes this into `speech.json` under `casting`, measured on the film's own audio.
- **The Vulture is recast: `am_liam`, speed 0.8; the Eelman stays `am_puck`, now spoken at 1.0 and played back at `pitch` 1.08.** `voice.render_line` takes an optional `pitch` in the CAST member: the voice is resampled like tape, so its pitch, its pitch range in Hz and its tempo all scale by that factor. The pilot's `am_santa` measures *above* the Eelman (235 Hz) and fails the gate. `am_echo` (first choice) is lower (114 Hz) but its range is wider than the Eelman's. `am_liam` at 0.8 passed on the voices alone (IQR 21 against 22 Hz) but failed on the film (21 against 17): the beds under the lines took voiced frames from the Eelman's quiet phrase-ends and narrowed his measured range. Two fixes, both kept: the river bed and the press's blows are now ducked under every line like the recordings (the Eelman's voiced frames on the film rose from 262 to 390); and the Eelman, the quick enthusiast, is played 8 % fast, which widens his range in Hz. Tried and rejected on the film: `am_liam` at 0.72, or lowered by `pitch` 0.8-0.85 (wider still); `bm_george`, `am_fenrir`, `am_eric`, `bm_fable`, `am_adam`, `bm_daniel`, `am_michael` (wider than the Eelman, or higher). `am_onyx` passes easily (92 Hz, IQR 11) but it is Pugg in the Sixth Sally, and `bm_lewis` (85 Hz) is Trurl: do not use either. Cast with a margin and measure on the film: `speech.json` also gives the gate on the voices alone (`casting.voices_alone`), for comparison.
- **`interlude.py`: `inner=` callback.** `Interlude(..., inner=f)` draws `f(t, t_on) -> RGB float` inside the square instead of the Part III switchboard. Part IV ends on a stove with a face at its iron door (toward Part V).
- **`world.to_rgb(P, night, rust, tints=())`**: a list of `(mask, rgb)` second printings over the first. Part IV uses two: the Vulture's grey-green patina (building passage) and the alarm's red (the held scene's emergency only).
- **Level and true peak.** `build_sound.py` limits at `CEIL = 0.70` (-3.1 dBFS sample peak; 0.75 gave -0.8 dBTP after AAC) so the AAC in the film stays under -1 dBTP; `render.loudness(film)` measures integrated LUFS and true peak with ffmpeg `ebur128=peak=true` on the film as delivered and writes them into `invariants.json`.
- **The bed-under-speech gain** in `build_sound.py` now uses a running mean (`scipy.ndimage.uniform_filter1d`): the pilot's `np.convolve` with a 0.4 s window took many minutes on 30-40 s shots.
- **Recordings as themes are unfiltered** in Part IV (no 120 Hz high-pass, no radio band): their surface noise and strums are kept, as the series rule asks.
- **New nouns in `../lib/iron.py`** (Part IV's, reusable): the Superstructure by year (`superstructure(stage)`), the press-pulpit (`columbian`, `pulpit`, `die`), the Terminus (column of shades in iron portholes), the gallows and nozzle, the manhole covers with cast years (`cover_cut`), the moth (`moth`), stamped bulbs (`bulb`), Number 13 older (`number13`: Doré's Amos with shade 13), the porch, the receiver, the stove. `../lib/scene.py` has `running(t, ...)`: the works at a virtual clock for the shots around a held scene.
- **Round 2: `voice.flatten(x, sr, alpha, ref)`**: TD-PSOLA that pulls a voice's F0 toward a fixed median in log frequency, f -> ref (f / ref)^alpha, keeping timbre and timing. A cast member takes `"flatten": alpha, "flatten_median": Hz`. Part IV gives the Vulture (am_liam 0.8) alpha 0.62 at 120 Hz, which narrows its intonation under the Eelman's without recasting.
- **Round 2: the casting gate measures as the critic does**: YIN at threshold 0.1 over the recogniser's word spans of each line, IQR and p10-p90 in semitones (`casting.f0_stats`, `speaker_stats(..., spans=)`); the gate compares semitone IQRs and reports the margins.
- **Round 2: motion checks at the critic's scale** (`../check.py`): 240x135 area, grey, > 12 levels, caption excluded; listeners per two-shot, listener close-ups after named lines, and no 6 s window under 0.3 % (`alive`).
- **Round 2 picture nouns** (`../lib/`): a die that lands on a numbered bulb and visibly stops short over an unstamped thing; a "Fig. 2" detail inset at 2.2x (`scene.detail`) that keeps a small event legible at phone size without a cut; car windows that go black (`kit.car(i, w, dark)`); a large turning beacon; booms filled to read as opaque iron (`iron.boom`); the Columbian cut along its silhouette (no paper rectangle); Number 13 with the swallowed hook, broken line and eel tail.
- **Car 7's driver (for Part V):** the soul of car 7 as the pilot mapped it, `kit.SOUL_SHADES[7]` = Lavater shade 9, a black profile facing right (the way the river drives), in the car's window; since Part IV the Swallow-tailed Moth sits beside him and his roof lamp lights on its own time (0.35 s every 1/0.62 s). Close: `shots.car7`.
