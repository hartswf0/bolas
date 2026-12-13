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

## Added in Part I (`part-1/ernst/build/`)

Part I reuses the kit as copied from the pilot and adds the pieces below. They are copies in this folder; nothing in another part was edited.

| file | what it gives | call |
|---|---|---|
| `series/casting.py` | **The casting gate, measured.** YIN F0 per frame (60–400 Hz), F0 median and IQR, words per second; `audition` speaks the same lines with several voices; `measure_lines` measures each speaker inside their own line windows of a mix. The rule (BRIEF, carried over): the Vulture lower (median F0), no wider (IQR) and slower (the Eelman ≥ 1.3× its words per second) than the Eelman. | `audition([(voice, speed)], lines)`, `measure_lines(audio, sr, lines)` |
| `series/leitmotif.py` (appended) | **Iron, forge, road and telephone sounds.** `iron_ring` (a flat iron figure struck: free-plate modes; Adam's one ring), `rivet_hit`, `anvil`, `forge_sequence` (an ostinato of anvil rings with bellows), `car_pass` (a swell, engine under 240 Hz and tyres over 1.6 kHz, nothing in the bell or dial band; `tyre=` sets the hiss), `bell` (a call bell that stops dead), `dial_tone` (350 + 440 Hz), `click` (a click with an optional thud). | `car_pass(1.6, rng, tyre=.04)` etc. |
| `lib/night.py` | **The night page.** Four layers: paper `P`, rust share `R`, night wash `N`, light `L`. Light lifts the wash and warms the paper, so a headlight, a forge or a star shows the print under the night. The stage at 2× (Doré's night sky, Doré's plain printed in rust as clay, the bank, the ruled road, the chain fence), a `View(cx, cy, z)` camera, `beam_field` (a ruled cone of headlight up the bank), `car`, `spot`, `star_rays`. | `pg = Page(View(...)); pg.L = max(pg.L, beam_field(x)); pg.rgb()` |
| `lib/iron.py` | **Hybrid nouns.** `ICut` (ink, alpha, rust, anchor; flip, scale, rotate about the anchor) and `paste` (writes a label where alpha > .5). `iron_man(i, h)`: an Albinus outline plate cut along its contour, on riveted boiler plate, with breastplate, strap arms, hooks, face slits, seams and weathering. `giant(h)`: the skeleton in a boiler-plate shirt. `shadow_man`, `truck` (an engraved engine pulling a drawn wagon), `headlamp`, `telephone_box`, `telephone_hand`. | `paste(P, R, iron_man(0, 160), x, y, label=10, lab=lab)` |
| `lib/scene1.py`, `lib/scene_sound.py` | **The Kingdom I held scene**, picture and sound, from `part-1/score/kingdom-i-score.json`, with the label mask drawn with each frame (values as in `part-1/tools/meter.py`). | `frame(k) -> (Page, lab)`, `build(score, caller, adam_t)` |
| `forage.py` | **Plates from archive.org PDFs**: renders a page with `pdftoppm` at a given dpi (and rotation), crops a box, writes `sources/plates/<key>.jpg` and a `.json` record (book, page, dpi, box, caption, book metadata). `KINGDOM_CACHE` points at the downloaded PDFs. | `python3 build/forage.py` |

**Lessons from Part I, for the next part:**

- **Measure the sound the way the meter does.** The Kingdom I meter's onsets are spectral flux on log magnitude against a ±1 s local median. Broadband hiss (night air, tyre noise) raises that median in every bin and buried four of seven onsets; low-passed air and tyre-less cars brought the ratios from 2.1–3.1 up to 5.8–12 (after AAC). A bed's level hardly matters; its bandwidth does.
- **Plan the true peak.** The pilot ended at +0.7 dBTP. Limit at a ceiling of 0.74 (−2.6 dBFS) before AAC and check with `ffmpeg -af ebur128=peak=true` on the encoded film.
- **Check every key word with the recogniser before the render.** "He wanted to be seen" came back "sane" from both `am_echo` and `am_liam`; the line was rewritten as "He wanted the cars to see him."
- **Cache by size.** The `lru_cache`d cutters (`iron_man`, `giant`) make one entry per pixel height: keep figure cameras static (no per-frame zoom), or the cache grows by a figure a frame.
- **What is named is wholly in frame.** The key shot on "His name was Adam" shows Adam whole.
