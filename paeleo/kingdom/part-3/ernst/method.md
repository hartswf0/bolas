# Method · Kingdom III · Faith in Industry (1996) · pilot

This is SCION 03, Max Ernst, after Clark Ashton's *Mechanical Riverfront Kingdom*.

- **Film:** `film.mp4`. 960×540, 24 fps, H.264 with AAC stereo. It runs 235.04 s (3 min 55 s): exactly 5641 frames, which is 235.0417 × 24. The file is 45.2 MB.
- **Rebuild:** `python3 build/render.py` rebuilds everything: sound, timing, picture, measurements, stills, ledger and narration. It takes about 4 minutes on 4 cores.

## Thesis

The machine does exactly what it was built to do. It manufactures unity, exactly twelve. The thirteenth is what it did not count on.

**The telling.** The film follows the user's *Cyberiad* cinema (`../../CYBERIAD.md`):
- a double act argues the machines into view:
  - the Meteorite Vulture, a skeptic who is dry and slow;
  - the Eelman, an enthusiast who is quick and believes in every machine;
- one score (`build/script.json`) drives the voices, the timing, the sound and the picture;
- a running caption prints the words along the panel edge as they are spoken.

**The picture** stays in the Ernst collage language:
- one paper and one ink;
- nineteenth-century engravings cut and joined into hybrid nouns;
- the hole as the motif that changes function across the film:
  - torn by the Saw, it opens onto Doré's Empyrean (rescue);
  - cut square by the Superstructure, it shows a switchboard (broadcast);
  - sewn by the Stitcher, it becomes a scar;
  - after the scene, every later sky keeps both: the torn hole open and the square scar.

**The shape:**

| frames | seconds | shot | what happens |
|---|---|---|---|
| 0–167 | 0–7.0 | card3 | The year card: a cast marker reading III · FAITH IN INDUSTRY · JULY 4, 1996, with the series emblem. |
| 168–676 | 7.0–28.2 | dawn | A low engraved sun over the hill. Thirteen cars nose to tail, each with a soul in its window. The Vulture is on its pole and the Eelman on his wires. *Georgia Railroad* plays on a car radio. |
| 677–1387 | 28.2–57.8 | machines | A panorama pans to each machine on its cue. The Sky Saw spins, strikes and tears the sky open onto Doré. A soul rises up through the Control Tower to the tank, again and again. The Sky Stitcher's needle bar jabs and a square is sewn shut stitch by stitch. The shot ends on the three machines small, in their places: the stage of the scene. |
| 1388–1974 | 57.8–82.3 | premise | "Twelve souls. Twelve hooks. Twelve strokes." "I count thirteen cars." The river stops for the count. Numerals print over the cars, 1 to 13, and the 13 is printed in rust over Number 13's car. |
| 1975–2427 | 82.3–101.2 | rites | Close on the road. **The Bearing of the Burden:** Yarrell's eel-bucks on a weir are let down on chains onto the roofs. **The Consecration of Commuters:** light is ruled down out of the sky and sparks fly at the roofs. Then "Hush": everything stops. |
| **2428–3147** | **101.17–131.17** | **scene** | **PAE-10, The two holes in the sky, held frame for frame (score frames 0–719).** There is no dialogue. The caption prints the ekphrasis sentence by sentence at its events. |
| 3148–3771 | 131.2–157.2 | aftermath | The argument under the open hole and the scar. "The thirteenth was a fault." "The thirteenth is why the hook stopped." Twelve cars. |
| 3772–4238 | 157.2–176.6 | thirteen | Under *John Henry*, Number 13's car pulls out of the stopped queue and leaves. His soul is in rust in the window, with the broken line trailing and flapping. |
| 4239–4824 | 176.6–201.0 | scar | Night. The torn hole is lit from behind, the scar shows, there are stars, and the double act casts doubled shadows. "Tomorrow he will build a bigger machine." "He will. And I will sit here, and see how it ends." |
| 4825–5232 | 201.0–218.0 | interlude | Archive film carries time forward:<br>– Market Street, San Francisco (1906);<br>– Westinghouse Works, Pittsburgh (1904): a crane hook, coil winding, a machine-shop aisle.<br>Each clip is labelled with its own place and year, and the Kingdom's years count 1997 → 2002 in the margin. The Super Dogmatizer speaks on a line: "Central's never busy. Always on the line." The last plate draws in to a small square hung in a ruled sky, the other hole, the one that broadcasts. |
| 5233–5376 | 218.0–224.0 | card4 | IV · THE SUPERSTRUCTURE · 1997–2002. |
| 5377–5640 | 224.0–235.0 | end | Two pages of credits under *John Henry*. |

## Made of

**Pictures.** Everything in the picture is either a public-domain engraving, cut and pasted, or the swarm's own drawing in the engraving's language. Every fragment is listed in `sources.json` with its box or polygon in plate pixels and its transformations. The engraving sources:

| source | what it gives the film |
|---|---|
| **Lavater**, *Essays on Physiognomy* vol. 2 (London 1789) | 13 shades: the heads of the twelve souls, Number 13 and the Eelman |
| **Yarrell**, *British Fishes* vol. 2 (1836) | – the eels: sharp-nosed, conger and Muraena (Number 13's body);<br>– the weir vignette (the Burden) |
| **Yarrell**, *British Birds* vol. 1 (1843) | the Egyptian Vulture, cut along its contour, with the head cut separately so it can nod |
| **J. T. Henry**, *Early and Later History of Petroleum* (1873) | a gas-lit derrick: the Control Tower's lattice, which keeps the plate's night inside it |
| **Singer** machine of 1851 (*Scientific American*) | the Stitcher's body; its needle bar is cut out and moves on its own |
| **Doré**, *Paradiso* 31 (1868) | what the torn hole shows |
| **Doré**, *Ancient Mariner* (1876) | the sea strip, which is the Mechanical River |

- **Own drawing** (listed in `sources.json`): ruled skies, hill contours, stakes and chains, saw blade, poles, needle mast, tank, hook, cars, the square and its stitches, switchboard, sun, card, caption and frames.
- **Archive film:** four clips from the A Movie trims, copied with their provenance into `sources/film/`. They are US public domain (1904 and 1906), toned to the paper and ink, and labelled.
- **Foraging:** Wikimedia Commons refused requests (HTTP 429), and archive.org data nodes were blocked. The books were fetched as whole PDFs through `archive.org/cors/` and their pages rendered with pdftoppm (`build/forage.py`).

**Words.**
- The dialogue is written for this film (`narration.txt`).
- Four short phrases from Ashton's marker PSYCHIC UNITY MANUFACTURED, JULY 4, 1996 are quoted and credited on the end card:
  - "psychic unity … manufactured";
  - "the Bearing of the Burden";
  - "the Consecration of Commuters";
  - "a conduit between the known and the unknown".
- Ashton is never voiced, drawn or imitated. "He" in the lines is the builder, offstage.
- The Dogmatizer's line comes from F. M. Lehman's hymn *The Royal Telephone* (1919, public domain).

**Voices.** Kokoro-82M v1.0 (Apache-2.0) through kokoro-onnx. The voices differ from the Cyberiad's:

| character | voice | speed | effect |
|---|---|---|---|
| the Vulture | am_onyx | 0.84 | dry, panned left |
| the Eelman | am_puck | 1.06 | tin: a 3.1 ms comb, panned right |
| the Super Dogmatizer | am_michael | 0.92 | telephone band |

**Sound.** `build/build_sound.py` makes all of it from the score:
- rooms are reverbs, cues are synthesised effects, and voices are ducked over the beds;
- the scene's own sound (`build/lib/scene_sound.py`) is laid in unchanged with nothing under it.

**Music.** The two 1924 Gid Tanner & Riley Puckett recordings (LoC National Jukebox, public domain under the Music Modernization Act) keep the roles they had in the earlier Ernst film:
- **_Georgia Railroad_** is the road:
  - on the car radio at dawn (recording s 22–43);
  - under the interlude (s 40–57).
- **_John Henry_** is Number 13:
  - a single plucked note at 18.0 s in the scene, as he climbs out (recording s 21.8);
  - his departure (s 3–22.5);
  - the end card (s 18–29).
- Everything else is synthesised:
  - the river drone;
  - the congregation chords in fourths and fifths;
  - the Eelman's glide;
  - Artemyev's slow sequence, played on the machines' own sounds (saw ring, derrick thump, needle tick) under the machines;
  - crickets at night;
  - the projector at 18 fps.

**Code.**
- `build/render.py` runs everything. It renders 12 segments on 4 processes and joins them with a stream copy.
- `build/lib/` holds this part's own code:
  - `scene.py`: the held scene;
  - `shots.py`: the other shots;
  - `kit.py`: the hybrid figures;
  - `frag.py`, `engrave.py`, `world.py` and `stage.py`.
- `build/series/` holds the reusable kit (see the last section and `build/series/README.md`).

## Measured

All of these were measured on the final `film.mp4` by `build/render.py`.

| measure | result |
|---|---|
| frame count | 5641 counted by `ffprobe -count_frames`; 5641 expected (235.0417 s × 24). **ok** |
| held scene | frames 2428–3147 of the film = score frames 0–719, 720 contiguous frames, start 101.1667 s (`invariants.json` → `scene_start_frame`) |
| **I1** (events) | ok: 30 of 30 events within tolerance |
| **I2** (unison) | ok:<br>– together_min 0.031; before 0.779; after 0.646;<br>– held (locked) 0.031;<br>– released 6.40 |
| **I3** (holes) | ok:<br>– hole 1 open 100 % after 2.6 s and on the last frame;<br>– hole 2 absent before 13.4 s and after 24.6 s;<br>– hole 2 above hole 1 |
| **I4** (Number 13) | ok:<br>– correlation with the twelve −0.21; mean apart 0.90;<br>– hook above it 100 %;<br>– absent before 17.75 s |
| **I5** (sound; `ffmpeg -ss 101.1667 -t 30` cut from film.mp4) | ok:<br>– 12 strokes and 5 stitches all within ±80 ms, ratios 15.6–31.7 × the local median;<br>– the 9.2 s slot: peak 0.014 of the median stroke, ratio 0.98 (empty);<br>– loudness: whole −24.8 dB, gap −32.4 dB |
| **all_ok** | **True** |
| critic repair 12 (same cut) | – a soft onset at 10.995 s, 7.8 × the local median (bell chord);<br>– an onset at 17.978 s, 15.8 × (the *John Henry* note for the thirteenth);<br>– 9.2 s only 1.2 × (nothing there) |
| speech gate (`speech.json`; faster-whisper small.en on the film's own audio; in-order recall of content words, ≥ 0.90 per speaker) | – Vulture 0.930 (66/71);<br>– Eelman 0.936 (88/94);<br>– Dogmatizer 1.0 (5/5);<br>– overall 0.935 (159/170).<br>**Passes.** Words recognised inside the held scene: none. |

The Meter was fed `lab[::2, ::2]` for the 720 scene frames only, with the label rows under the 18 px caption strip zeroed.

The speech-gate misses are homophones and swallowed first words:
- soul / sole / "is sold";
- "nose" heard as "knows";
- "sews" heard as "sows";
- "Sewn" heard as "zone";
- "thirteen" heard as "a third";
- "Where", "The first" and "Tomorrow" lost under the music.

## Judged, not measured

The builder cannot judge these. An independent critic should watch the film at normal speed, with sound, before reading anything else, and look at the following.

1. **Does the double act carry the story?**
   - Is the argument funny and clear at speaking pace?
   - Does the Vulture's slowness against the Eelman's quickness come through in the voices and in the figures? The head nods on a pivot; the Eelman shivers on his wires.
   - Is "It did. And so did he." / "To go home." earned?
2. **Does the premise land before the scene?** Is the count, with the rust 13 over Number 13's car, clear enough that the withheld 13th stroke at 9.2 s in the scene reads as the machine's blind spot?
3. **The held scene, against the twelve round-1 repairs.** Check each:
   - the Saw stopping half-way at 9.2 s;
   - the 13th car's passenger (13 px);
   - sway and the broken grid;
   - twelve different figures;
   - the square above the torn hole;
   - the lock costing the Empyrean its light and flattening the twelve, then reversing after 24.4 s;
   - Number 13 on its side with its back to the hook;
   - the Tower gathering the souls through its tank;
   - the Singer's needle bar acting;
   - the Saw spinning and striking;
   - the thirteenth crossing the torn river seam at 18.0–18.6 s;
   - the soft onset at 11.0 s.
4. **The other shots.**
   - Is the Burden (the weir let down on chains) legible as a burden?
   - Is the Consecration (light ruled down, sparks) legible as a blessing?
   - Is Number 13's departure under *John Henry* the emotional peak it should be?
5. **The collage.**
   - Do the found engravings read as found (Henry's derrick, Yarrell's vulture, Lavater's shades, the Singer)?
   - Or do the large ruled skies and the pale ruled hill dominate? This was round-1 repair 8; see Known limits.
6. **The caption strip.** Does typing out the words help or distract? Inside the scene, does the ekphrasis compete with the picture?
7. **The interlude.**
   - Does the 1904 and 1906 footage, clearly labelled, carry time to 1997–2002 without passing as the hill?
   - Does the closing square read as "the other hole, the one that broadcasts"?
8. **Rights and tone.**
   - Nothing should look like Ashton's actual sculptures copied from photographs.
   - The end card should separate his work from this film's proposal.

## Known limits

- **Large areas are still periodic ruling.** The sky and the hill are the swarm's own ruled lines. The hill is a pale band that is quite regular. In the panorama the wavy ruled sky turns marbled. Round-1 repair 8 (more found engraving, less periodic hatching) is met for the figures and machines, not for the ground.
- **The animation is cut-out animation.**
  - The speakers do not lip-sync; the speech envelope drives a nod and a shiver.
  - Most shots are a still composition with a few moving parts.
  - Shots are joined by hard cuts.
  - At 112 px the saw blade's engraved hatching prints pale.
- **The voices are American Kokoro voices.**
  - The Eelman's tin comb is subtle.
  - Recognition loses some homophones (soul/sole), though the gate passes per speaker.
  - The dialogue sits on beds. The beds are ducked, not stopped.
- **The archive film stands in for 1997–2002 only thematically:**
  - a road, a hook on a chain, wire being wound, an aisle of machines.
  - No public-domain film from the Kingdom's own years could be used.
- **The rendering is not the Cyberiad's.** The picture is Python/NumPy, not a browser canvas through Playwright, and there is no cinema page. The script is `script.json`, not `script.js`.
- **The rebuild leaves derived files behind.**
  - The voice cache and the mix are written to `build/tmp/`, which is not kept in the folder.
  - A rebuild re-synthesises the voices with Kokoro (deterministic for the same model files) and re-runs faster-whisper.
- **Not checked by an independent critic** (by instruction). All judgments above are open.

## What the series reuses

The series reuses `build/series/`, documented in `build/series/README.md`.

| module | what it gives |
|---|---|
| `card.py` | – the year card (a cast marker with the emblem);<br>– the end card |
| `voice.py` | – the Kokoro cast voices and their effects, with a cache;<br>– the per-speaker speech gate, with digits and ordinals read as words |
| `leitmotif.py` | – the river, the congregation, the Eelman's glide, the machine sequence and the bell chord;<br>– `recording()` cuts of the two 1924 recordings, by their seconds in the original;<br>– radio, reverb |
| `caption.py` | the running caption, typed as spoken, carrying the ekphrasis inside a held scene |
| `interlude.py` | toned, framed and labelled archive film, the story-year counter and the closing square |

Beyond the series kit, the series also keeps:
- **The apparatus itself:** `script.json` → `build_sound.py` → `timing/*.json` → a picture that reads the timing.
- **The double act's figures and voices:** `lib/kit.py` (`vulture`, `eelman`) and `lib/shots.py` (`vulture()`, `eelman()`).
- **The sky that keeps its scars:** `scene.scar_only`, `scene.hole1_masks(1.0)`.
- **The rights ledger pattern:** `build/ledger.py`.
