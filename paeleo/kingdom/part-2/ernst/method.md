# Method · Kingdom II · The Line (1993–1995)

SCION 03, Max Ernst, after Clark Ashton's *Mechanical Riverfront Kingdom* (Druid Hill, DeKalb County, Georgia). Part II is the origin of the double act: the Eelman is cut out of a plate and the Meteorite Vulture takes its pole. It is made after the Part III pilot and alongside Parts IV and V. The pilot's kit is copied into `build/series/` and `build/lib/` and extended. Nothing in another part was edited, and nothing here depends on Parts IV or V at run time.

- **Film:** `film.mp4`. 960×540, 24 fps, H.264 (CRF 27, preset slow, tune grain) with AAC stereo 160 kb/s. It runs 220.46 s (3 min 40 s): exactly 5291 frames. The file is 20.0 MB (19,983,376 bytes).
- **Rebuild:** `python3 build/render.py` rebuilds everything from the plates in `sources/`: the voices, timing and sound (`build_sound.py`), the picture (one worker process, 16 segments; round 2 renders under `nice -n 10` on a shared machine), the measurements (`invariants.json`, `speech.json`, `checks.json`, and in round 2 `repairs.json`), the stills, the ledger (`sources.json`) and `narration.txt`. Kokoro is needed the first time; after that the voices come from a cache in `build/tmp/`.

## Round 2

The round-1 film was judged REFERENCE STRONGER (`reviews/round1.md`). Round 2 makes each repair the review asks for, each against its own test, measured on the final film by `build/repairs.py` → `repairs.json` (one entry per repair: the test, the measured result, pass or fail).

| repair | what changed | measured (repairs.json) |
|---|---|---|
| R1 the drawing, the cut and the piece are one line | `lib/line2.py`: a curve through the nine waypoints that is the Eelman's outline; the soapstone draws the whole outline (5 px, pale), the torch cuts its top line, the piece is what the outline encloses | soapstone 2.4 px wide at 480×270 and lighter than the plate (146 vs 100); 0.995 of the kerf within 3 px of the piece's outline; K1–K5 pass |
| R2 the eel looks up | after the Vulture lands the eel turns over (flat steel, edge-on), slides back from the pole and raises its head 20°; the eye ends on the pole side | eye on the pole side, 57 px above the body's centre; head box 8.4 % moving in 24.6–28; longest still run in the scene 1.7 s (16.4–18.1, the brief's "nothing moves") |
| R3 the Vulture listens | `shots2.vpose`: head cock, bob, lean, a weight shift from foot to foot while the Eelman talks; "And then I got up, all by myself" is played in the two-shot and the Vulture, looking away since "I saw.", snaps round to him on "all by myself" (word time from the recogniser) and dips its head on "Nobody drew"; the Kingdom Come Vulture is larger (92 → 118 px) | box 1.8–5.5 % moving in every Eelman line of the two-shots (critic's measure); the turn lands 0.0 s from "all" as heard |
| R4 reaction close-ups | cut to the Eelman 1.3 s before the end of "You look like an eel in a hat." and 0.22 s into "Something did."; the Eelman looks up while the Vulture talks; on the answer he startles and turns his head up the wire | 1.25 s and 1.25 s of the listener; the Eelman's box 2.9 % moving during the answer, his head 51 px higher 1.2 s after it |
| R5 recognition | the answer in the telephone band on the voice buffer, out of a quiet (beds ducked, the dial tone held back); "Us? In here?"; the clanks before "More vultures" short, lower and 0.5 s clear of it | "Is anybody on the line?" heard inside the answer; "Us in here"; "More vultures, one on every pole"; the answer 41.7 dB over the gap before it (300–3400 Hz) |
| R6 the series' Eelman | the same outline everywhere; the body deeper and even (Conger taper); the hat as tall as K1 allows (see Known limits) | cone 28.9 px tall on a 27.6 px base (1.05); the hat is 0.5 of the head's height; `stills/r6_part2_meeting_vs_part3_16s.jpg` |
| R7 words and picture | the chair tipped back 32° on a timber wedge (28° in the close); every face cast in a riveted, rusted iron plate | plates 46–52 grey levels darker than the stone around them |
| R8 the workshop opens moving | the pan runs the whole road shot (6.4–26.7 s), half linear | longest still run in 6–32 s: 0.62 s |
| R9 stray lettering | the wall is opaque (the marks were cars on the road showing through its pale stones); a letter-like knot at the top left of Doré's plain painted out with its own hatching | judged on the frames; noted in `sources.json` |

`check.py` adds the critic's listener measure (240×135, > 12 grey levels, wherever the listener is in the frame while the other speaks, close-ups included). The picture renders with one worker under `nice -n 10`.

## Thesis

**A line cut free does not have to follow its drawing.** Everything in the Kingdom before this film does exactly what it was made to do. The Eelman is drawn, cut exactly along the drawing, set free, and then it moves by itself, in silence. Every later part turns on that exception, and Number 13 of Part III is its descendant.

The viewer's central experience is the held scene's silence: after a minute of noise from the forge, the soapstone, the torch's hiss and the clang, nothing moves, and then the line lifts its head with no sound at all. The defining passage is that scene, 32.0–62.0 s. What would make the film bland: a scene in which the cut-out *looks* like an animation of an eel (the line must stay the drawn line); a meeting in which the two characters explain the scene; and a Kingdom Come in which God answers.

**The telling** follows the user's *Cyberiad* cinema (`../../CYBERIAD.md`):
- The double act argues the Kingdom into view. The Eelman is new, quick and believes in everything; the Vulture fell out of the sky last night and is not impressed.
- One score (`build/script.json`) drives the voices, the timing, the sound, the picture and the cutting. Each line names its camera. Cues ("rise", "others", "sit", "tone", "answer") are written against the lines (`L4.t1+2.2`) and resolved to seconds by `build_sound.py`.
- A running caption prints the words along the bottom edge as they are spoken. In the held scene it prints `EKPHRASIS.txt` sentence by sentence.

**The picture** stays in the Ernst collage language: one paper, one ink, and three further inks used for one thing each. Rust is cut steel (the kerf, the faces in the iron). Lamp is lit paper (the forge, the torch, the eye). **Verd, new in Part II, is grey-green cast metal: the Vulture and its poles' birds**, after Ashton's grey-green cast vultures.

**The Eelman of Part II is one line** (round 2, `lib/line2.py`). The score fixes nine waypoints and when the torch is at each. Through them runs a smooth curve that is the Eelman's own top outline: the hat's brim and point (w0–w2), the back of the head and the nape, the back of the body rising and sagging like an eel's (w3–w7), a notch and the upper barb (w8). The soapstone draws the whole closed outline (that top line, then back along the barbs, the belly, the chin and Lavater's profile with sideburns); the torch cuts the top line, at each waypoint exactly at the score's time; the piece that drops free is the region inside the drawn outline, so its top edge is the kerf (0.995 of the kerf's pixels lie within 3 px of the piece's outline). The Conger's texture fills the body (Yarrell), shade 2 is the head, the cone of the hat is hatched, the eye is the hole the flame pierced. The same outline is the hole left in the plate, and the Eelman of every later shot. Round 1 drew and cut a nine-point zigzag and then swapped in a finished Eelman; the critic saw a substitution, not a release.

**The shape** (frames from `timing/kingdom.json`):

| frames | seconds | shot | what happens |
|---|---|---|---|
| 0–143 | 0–6.0 | card2 | II · THE LINE · 1993–1995, with the series marker. |
| 144–767 | 6.0–32.0 | workshop | Night, Doré's night sky (Bible Gallery plate 44). Adam and the Metal Men (own drawing, flat riveted silhouettes) stand at the edge of the yard from behind, facing the road and its headlights. Nobody talks: the caption says *1993. The yard at night, and the road beyond it. Adam and the Metal Men stand at the edge of the yard, facing the road. Nobody on the hill talks yet.* The camera pans the whole shot (round 2: 6.4–26.7 s; round 1 held still for 7.8 s first) to the workshop: the forge glow, the bench, the plate. At 21 s it cuts to the bench and pushes out to the held scene's framing. |
| **768–1487** | **32.0–62.0** | **scene** | **The held scene: score frames 0–719, frame for frame, no dialogue.** The hand (a catalogue engraving) draws the line in soapstone. The torch follows it corner to corner. The piece drops free with a clang, the flame pierces the eye, and the hand goes. Then nothing, and then the line lifts its head and slides off the plate, over the bench, to the foot of the pole, in silence. A Vulture falls out of the sky onto the pole. The Eelman's glide is heard for the first time as it looks up. |
| 1488–2499 | 62.0–104.2 | meeting | Dawn (plate 59). The first conversation in the series, cut between a two-shot (the bench with the eel-shaped hole in its plate, the pole, the two of them) and closes. "Good morning! Allow me. I am a line, a steel line. Last night I was drawn on that plate, and then I was cut out of it." / "I saw." … "The Vulture. I fell out of that sky last night. Nobody drew me." … "You look like an eel in a hat." / "Then I am the Eelman!" … "Nobody goes up. Things come down." |
| 2500–3512 | 104.2–146.4 | boundary | Day (plate 25). A mason's line between two stakes along the road; the wall (a building-construction plate, de-skewed and laid again course by course) rises during the Vulture's "He means to build a wall on it". "What does it keep out?" / "What does it keep in?" / "Us? In here?" / "Them. Look at the faces." Faces in the iron (Lavater heads, each cast in a riveted, rusted iron plate set into the stone). Four more vultures fall onto their poles: "More vultures. One on every pole!" / "Every pole gets one. That is the arrangement." *Georgia Railroad* plays on the road beyond the wall as a 78, filtered darker as each course goes up. |
| 3513–4450 | 146.4–185.5 | kingdom | Dusk. A telephone pole (1899 practice manual) strung up out of the frame, a Bishop's chair (1887 church-furniture catalogue) on a drawn dais, tipped back 32° on a timber wedge so its seat faces the sky. The Eelman climbs into it and calls: "Hello? Hello, up there! This is the Eelman, down in the yard. Is anybody on the line?" A dial tone (350 + 440 Hz). Then a light runs down the wire and his own words come back, thin and late. "Somebody answered!" / "Something did." / "It said just what I said." / "Whatever goes up comes down. I did." |
| 4451–4810 | 185.5–200.5 | interlude | Archive film, each clip labelled with its own year and place only: *Girls Taking Time Checks* and *Steam Hammer* (Westinghouse Works, Pittsburgh, 1904); Strand and Sheeler's *Manhatta* clouds (New York, 1921). The frame draws in to a square at 8.5–11 s; inside it is Kingdom Come at night, and only there does the margin run THE KINGDOM 1995 → 1996. |
| 4811–4954 | 200.5–206.5 | card3 | III · FAITH IN INDUSTRY · JULY 4, 1996. |
| 4955–5290 | 206.5–220.5 | end | Two pages of credits. |

**What answers on the line.** The brief leaves it to the swarm, and forbids a voice of God. What comes back down the wire is the Eelman's own last words, "Is anybody on the line?", in the telephone band (300–3400 Hz), lightly soft-clipped, with a short reverb: an echo of the line. Round 2: it is laid with the voices (round 1 laid it on the bed, whose gain is set 10 dB under the speech, so it sat 1.5 dB over the dial tone and the recogniser missed it), it comes out of the quiet after his call (the beds duck, and the dial tone stops until it has passed), and the Eelman's head turns up the wire as it comes. The Eelman hears an answer; the Vulture hears "Something", and has the last word: what goes up comes down, and the Vulture itself is the proof.

## Made of

**Pictures.** Everything in the picture is either a public-domain engraving or film, cut and pasted, or the swarm's own drawing in the engraving's language. Every fragment is in `sources.json` with its archive id, page, dpi, box in plate pixels, transformations, public-domain basis and use.

| source | what it gives the film |
|---|---|
| **Yarrell**, *British Fishes* vol. 2 (1836) | the Conger: the Eelman's body, fitted to the score's line |
| **Yarrell**, *British Birds* vol. 1 (1843) | the Vulture (as in the pilot: head and mandible cut separately), printed in verd |
| **Lavater**, *Essays on Physiognomy* vol. 2 (1789) | shade 2, the Eelman's profile (as in the pilot); plate IX's head, the faces in the iron |
| **Buffalo Forge Co.**, *Blacksmith Tools* catalogue 78A (1908) | the forge (its cast maker's names covered: a patch of the same pan, and the housing's own tone); **the hand** at the bench, the film's only trace of Ashton: a catalogue hand cut at the cuff, the lever it held left behind |
| **U.S. oxy-acetylene outfits** catalogue (1920) | the cutting torch |
| ***Notes on Building Construction*** (1876), Fig. 328 | Boundary's wall: the front face sheared level (0.36), mirrored and feather-joined, laid course by course |
| ***American Telephone Practice*** (1899), Fig. 296 | Kingdom Come's pole, its guy wire scraped out |
| **Baxter C. Swan**, *Church Furniture* catalogue (1887) | the throne: the Bishop's Chair |
| **Doré**, *The Doré Bible Gallery* ([1890?]) | the skies: night (plate 44), dawn and dusk (plate 59), day (plate 25); the yard: plate 59's plain, its top rows only (the bottom rows carry the engravers' signatures and are never printed) |
| **Archive film** (US public domain, published before 1931) | *Girls Taking Time Checks* and *Steam Hammer* (Bitzer, Biograph, Westinghouse Works, 1904); *Manhatta* (Strand and Sheeler, 1921): copied with provenance from the series' A Movie trims into `sources/film/` |

- **Own drawing** (listed in `sources.json`): the plate of steel, the soapstone line, the kerf and its glow, the flame and sparks; the Eelman's hat and barbs and the fitting; the bench, the poles, the yard's horizon, the cars' headlights; Adam and the Metal Men; the mason's line, stakes, coping and rising courses; Kingdom Come's dais, steps, wires and receiver horn, and the light down the wire; card, caption, frames.
- `build/forage.py` fetched and cut the new plates from archive.org PDFs (page renders with `pdftoppm`); Wikimedia Commons refused this session's requests and was not used.
- **The reference photographs of Ashton's work** were looked at to learn the forms only (the Eelman, DSC_7068; the vultures on poles; the throne; the arch and wall). Nothing was copied, traced or pasted, and none of them is in this folder or the film.

**Words.**
- The dialogue is written for this film (`narration.txt`). The series' "A line appears in the steel and introduces itself" is acted, not quoted: the Eelman's first words are "Good morning! Allow me. I am a line."
- Load-bearing words were reworded until the recogniser returns them: "I am a line, a steel line" (the bare "I am a line" was heard as "I am aligned"), "Cold, at first. Then hard.", "More vultures. One on every pole!", "It said just what I said.", and in round 2 "Us? In here?" (a lone "Us?" was heard as "Asi")
- The maker is always "he", offstage, as in the pilot's "the builder". He is never named, drawn or voiced; his hand is a catalogue engraving.

**Voices.** Kokoro-82M v1.0 (Apache-2.0) through kokoro-onnx.

| character | voice | speed | effect |
|---|---|---|---|
| the Vulture | **am_liam** (recast) | 0.80 | dry, panned left |
| the Eelman | am_puck (as in the pilot) | 1.08 (pilot 1.06) | tin: a 3.1 ms comb and a 120 Hz high-pass, panned right |

**The recast, stated plainly: the Vulture's voice is am_liam at speed 0.80, not the pilot's am_santa.** The casting rule (Part IV's brief, carried over) asks for the Vulture lower and slower than the Eelman, and measured. On this film's lines am_santa inverts it: it is higher and wider in pitch than am_puck. am_echo at 0.80 is lower (median 110 Hz) but its pitch range (IQR 42 Hz) is wider than the Eelman's, so it fails "measured". am_adam is not lower. am_liam at 0.80 passes all three parts of the gate (below). Part IV's swarm reached the same voice (am_liam 0.8) independently; this film uses the same voice so the double act sounds the same across the parts. The Eelman keeps the pilot's am_puck; its speed rises from 1.06 to 1.08 to keep the words-per-second ratio clear of the gate. Parts III, IV and V should use am_liam 0.80 for the Vulture.

**Sound.** `build/build_sound.py` makes all of it from the score.
- The held scene (`lib/scene_sound2.py`, all synthesised): room tone; the forge; the soapstone's scratches; the torch's pop, its hiss (2–8 kHz) and sparks; the clang; the pierce; then silence while the line moves; the air of the Vulture's fall and its landing; and the Eelman's glide as it looks up. It is laid alone at −19 LUFS.
- Beds per shot (crickets, wind, dawn birds, the road's hum and passing cars, trowel taps, cast-iron clanks, the throne's creak, the projector) sit at least 10 dB under the speech.
- The talk is levelled to −16.8 LUFS. The whole mix goes through a 4× oversampled true-peak limiter at −2 dBTP (`leitmotif.limit_tp`, new), so the AAC as delivered stays under −1 dBTP.

**Music.**
- **_Georgia Railroad_** (Gid Tanner and Riley Puckett, Columbia, 1924; Library of Congress National Jukebox) is used **only in Boundary**, as the brief suggests: the road beyond the wall plays it as a worn 78 (surface noise, `leitmotif.surface`). Through the rising wall it goes darker, its low-pass sliding from 3600 to 330 Hz as the courses go up (`leitmotif.through_wall`). It is not used anywhere else. *John Henry* is not used.
- **The Eelman's leitmotif**, a slow gliding tone like a pedal steel (`leitmotif.eelman_glide`): introduced in the held scene at 25.3 s, when the eel looks up at the Vulture; again before its first words in the meeting and under "Then I am the Eelman!", when it names itself; in Kingdom Come it glides into the dial tone; and under the end card.
- **Kingdom Come's dial tone** (350 + 440 Hz, `leitmotif.dial_tone`) is the passage's chord, twice: after "Then I will sit on it, and call", and after the call.
- The congregation chord (series kit) under the interlude's last seconds and card III.

**Code** (`build/`).
- `render.py` runs everything; `build_sound.py` the voices, timing and sound; `speech.py` the speech and casting gates; `ledger.py` the rights ledger; `check.py` the series rules.
- `lib/stage2.py`: the score's geometry read from `part-2/tools/score.py` and `part-2/score/kingdom-ii-score.json` (read only): the path, plate and bench, the pole, the timings, where the torch is, how far the eel has moved.
- `lib/scene2.py`: the held scene. Each frame returns the picture layers and the label mask of exactly what was drawn (plate 1, drawn 2, kerf 3, hand and tool 4, flame 5, freed Eelman 6, eye 7, pole 8, vulture 9).
- `lib/kit2.py`: the Eelman fitted to the line, its poses; the hand, soapstone, torch, forge, wall, telephone pole, throne, iron faces, Metal Men.
- `lib/shots2.py`: the cutting and acting of every shot but the held scene.
- `lib/world.py`: the found skies and yard; the inks (verd and lamp are new).

## Measured

Everything here was measured by `build/render.py` on the final `film.mp4`, except K1–K4, which are measured on the label masks rendered with the scene's frames.

| measure | result |
|---|---|
| frame count | 5291 counted by `ffprobe -count_frames`; 5291 expected (220.46 s × 24). **ok** |
| held scene | film frames 768–1487 = score frames 0–719, 720 contiguous frames, start 32.000 s (`invariants.json` → `scene_start_frame` 768) |
| **K1** (events, ±0.25 s) | ok: 18 of 18. Drawn −0.083 s; torch on 0; the torch at the nine waypoints 0, +0.125, −0.208, −0.083, −0.208, −0.042, +0.042, +0.042, −0.042 (round 2: along the Eelman's curved outline, not a zigzag); torch off 0; drops free 0; eye pierced 0; hand gone −0.125; first move +0.125; off the plate 0; the Vulture lands 0 |
| **K2** (the torch follows the drawing) | ok: torch on the drawing 1.00 of cutting frames; the cut only grows 1.00 |
| **K3** (the line leaves its drawing) | ok: no hand after 16.6 s; still before it moves (movement 0.0 before 18.0 s); moved by itself 0.575 of the path by 24.0 s; off the plate 1.00 after 21.5 s; away from its drawing 1.00 |
| **K4** (the eye and the meeting) | ok: the eye after the pierce 1.00 and inside the eel 1.00; the Vulture on its pole 1.00 from 24.6 s, absent before 23.0 s; the eel at the foot of the pole at the end |
| **K5** (heard; `ffmpeg -ss 32.0 -t 30` from film.mp4) | ok: onsets at the clang 15.494 s (33.6× the local median), the pierce 15.993 s (53.1×), the landing 24.497 s (45.0×); **the line moves in silence**: largest onset 17.6–23.8 s is 0.213 of the clang (< 0.4); the hiss is 47.7 dB over the silence (2–8 kHz) |
| **all_ok** (K1–K5) | **True** |
| loudness | −16.9 LUFS integrated; true peak −1.6 dBTP (ffmpeg `ebur128=peak=true` on the AAC as delivered) |
| size | 20.0 MB (< 45 MB) |

The Meter was fed `lab[::2, ::2]` for the 720 scene frames, the label mask of exactly what is drawn in each frame, with the rows under the caption strip zeroed. `sound_report` was given `ffmpeg -ss 32.0 -t 30` cut from `film.mp4`.

**Speech gate** (faster-whisper small.en on the film's own audio, each line cut out with its timing, ≥ 0.90 of words per speaker; `speech.json`):
| speaker | content words recovered | recall |
|---|---|---|
| the Vulture | 51 / 51 | **1.000** |
| the Eelman | 72 / 72 | **1.000** |
| overall | 123 / 123 | 1.000 |

**Passes** (≥ 0.90 each), every content word in order. The named lines are recovered: "Us in here" at "Us? In here?", "More vultures, one on every pole", and the answer down the line, "Is anybody on the line?", inside its own window (171.46–172.65 s). Inside the held scene (52–54 s, under the scene's sound) the recogniser hallucinates "I'll see you next time.": there is no voice there; it is Whisper's known hallucination on non-speech, recorded in `speech.json` → `words_heard_inside_held_scene`. Every word heard, with its times, is in `speech.json` → `words`.

**Casting gate** (`series/casting.py`: YIN pitch on each speaker's voiced frames in the film's audio, and words per second of speech; `speech.json` → `casting`):
| speaker | median F0 | F0 IQR | words per second |
|---|---|---|---|
| the Vulture (am_liam 0.80) | 119.7 Hz | 35.7 Hz | 2.71 |
| the Eelman (am_puck 1.08) | 131.8 Hz | 39.6 Hz | 4.43 |

**Passes:** the Vulture is lower (119.7 < 131.8 Hz), no wider (35.7 ≤ 39.6 Hz) and slower (the Eelman speaks 1.63× as many words per second; ≥ 1.3 asked).

**Series rules** (`build/check.py` → `checks.json`):
| rule | result |
|---|---|
| listeners react (in the two-shots, during each line, ≥ 1 % of the other's box moves, > 6 grey levels at 960×540) | ok, 14 lines: the Vulture listening 9.0–14.7 %, the Eelman 9.0–12.0 % |
| listeners, by the critic's measure (240×135, > 12 grey levels, wherever the listener is in frame, close-ups included; new in round 2) | ok, 17 lines: the Vulture 1.8–5.6 %, the Eelman 2.6–6.7 % |
| reactions (each key line followed within 1.5 s by a cut to the listener's close-up) | ok, 4 key lines: cuts at 0.35, 0.50, 0.40, 0.50 s |
| the Eelman shares the frame with what he names (plate, pole, string, wall, faces, iron, vultures, chair, sky) | ok, 9 lines, the Eelman in frame 1.00 of each |
| patina (G − R on the film over the Vulture's own pixels, median > 4) | ok: meeting 22.5, Boundary 21.4, Kingdom Come 20.7 (bounding-box dark pixels, for reference: 6.2, 4.1, 4.9; ordinary ink prints −5) |
| level | −16.9 LUFS, true peak −1.6 dBTP |
| size | 20.0 MB |
| repairs (round 2, `repairs.json`) | all nine pass their own tests |

**The numeric invariant** this film protects above all is K3/K5 together: the line is still until 18.0 s and then moves by itself (0.575 of its path by 24.0 s, off the plate after 21.5 s, away from its drawing in 100 % of frames), while no onset between 17.6 and 23.8 s rises above 0.4 of the clang (largest 0.213).

## Judged, not measured

**The artistic achievement judged only by viewing:** whether the silent minute of the held scene reads as a thought. The torch's noise stops, the hand leaves, and the cut line lifts its head and slides away from its drawing with no sound. Does that feel like the moment something decides for itself? No number above can say so.

The builder cannot judge these. An independent critic (none was run, by instruction) should watch at normal speed, with sound, before reading anything else, and look at:

1. **The Eelman's design.** Is the figure fitted to the score's line legible as Ashton's Eelman (flat cut steel, a human profile with sideburns, a pointed hat, an eye cut through, a barbed tail) and as the same character as the pilot's? Does the Conger's back hanging from the line read as *cut steel* or as a stuffed fish? Does it read at phone size in the wide shots?
2. **The held scene.** Does the line lift its head by itself, or does it look pushed? Does the Vulture's fall read as falling out of the sky?
3. **The cuts.** Are the push-out from the bench to the scene's framing (27–32 s) and the cut from the held scene to the meeting's two-shot clear about place: the same bench, the same plate, now with the eel-shaped hole?
4. **The listeners.** Does the Vulture's head-bob while the Eelman talks read as listening, or as a tic? Does the Eelman's undulation while the Vulture talks read as reacting?
5. **"Named is wholly in frame".** When the Eelman says "plate", "pole", "string", "wall", "faces", "chair", "sky", is the thing he names fully in frame with him? `check.py` measures only that he is in frame while saying it.
6. **The Metal Men.** They are deliberately crude, flat riveted cut-outs, from behind. Do they read as Ashton's Adam and the Metal Men, or as clip-art?
7. **The wall and the faces.** Does the repeated plate read as rubble masonry going up, and the Lavater heads as faces *in the iron*, crowded and rusted (Ashton's look), or as portraits pasted on a wall? Are they too pink, too clean, too regular?
8. **Verd.** Does the Vulture read as grey-green cast metal next to everything else in one ink? Is it too green?
9. **Kingdom Come.** Do the dial tone, the light down the wire and the echo read as "something answered, and it was his own voice"? Is the Vulture's last line earned?
10. **Sound.** Is *Georgia Railroad* legible through the wall as the courses go up, and does its darkening read as the wall closing the road off? Is the glide recognisable as a leitmotif when it returns?
11. **Rights.** No engraver's signature or maker's name should print anywhere (the plain's bottom rows are never used; the forge's cast names are covered; the guy wire and figure lines are scraped). Nothing should look like a photograph of Ashton's sculptures.

## Known limits

- **The hat is as tall as the meter allows, and no taller** (round 2). The hat is part of the cut line (w0–w1–w2 of the score). The meter (`tools/meter.py`, K1, not edited) finds the torch at waypoint k when the kerf covers the score's straight-line share of the whole cut, within ±0.25 s. A curve through the waypoints passes only if each segment of the curve stays near its share of the straight polyline; the score's hat corner is low (its apex 27 px over w0, 16 px over w2, a 108° angle), so the point can rise only by the length the other segments lend it. With the point 10 px past w1 and the extra length balanced by the shape itself (the back's undulation, the nape, the notch before the barb), K1 passes with its largest error 0.21 s; at 15 px it failed (−0.42 s). The cone is about as tall as its base, but about half the head's height, where the pilot's hat is about the head's height. The torch's speed was not shaped to fool the meter, and the meter was not changed: this is reported, not bent.
- **Only the top line is cut.** The score's path is the top line; the soapstone draws the rest of the outline (barbs, belly, chin, profile), but the torch does not cut it, so the piece comes free along a drawn but uncut lower edge. A score with waypoints around the whole outline would close this.
- **The undulation** is a travelling wave along the line, not a bend of steel.
- **Cut-out acting.** As in the pilot: the Vulture's head turns by mirroring, the bill opens on loudness, the Eelman's mouth is a wedge. Round 2: the Vulture listens with a head cock (about 12° at 0.8 Hz and 9° at 2.6 Hz), a bob, a lean toward the Eelman and a weight shift from foot to foot, all scaled by whether the Eelman is speaking; it snaps its head round to him on "all by myself" (timed from the recogniser's word times on the isolated line) and dips it on "Nobody drew". It is still a rule, not a performance.
- **The brief's line vs the score's path.** `EKPHRASIS.txt` says the soapstone line is "a profile with sideburns and a pointed hat, a long body, a barbed tail". Round 2: the hand draws all of it (the profile is the last stretch of the soapstone's outline), but only the top line is the score's path, and only it is cut.
- **Recognition.** "I am a line" alone was heard as "I am aligned", so it became "I am a line, a steel line". Round 1's "Where vultures went…" was the clanks of the falling vultures lying on the line: round 2 opens a 2.4 s gap before it and makes the clanks short and lower.
- **Archive film stands in for 1995 → 1996 only thematically** (industry, shift change, the forge, clouds). Nothing is presented as Druid Hill.
- **The wall is one plate laid again**: mirrored and feather-joined, so its repeat is visible on a long look.
- **Stretched skies.** The close-ups enlarge Doré's skies; their ruling goes soft at the Vulture's 370 px close.
- **The patina check** measures over the Vulture's own pixels, found by redrawing the sampled frames (the build is deterministic), and reads the colour from the film. An earlier version measured the dark pixels of the Vulture's bounding box, which mostly hold the pole, the ground and the sky; that failed although the Vulture itself printed G − R ≈ 13. The verd ink was then also made greener (ink (44, 68, 56), paper (140, 166, 142)), so the Vulture now prints G − R ≈ 21–23. The box figure is still reported for reference.
- **The rebuild leaves derived files in `build/tmp/`** (voice cache, mix, boxes, labels); they were deleted at the end of this run. `check.py` and `repairs.py` need `build/tmp/boxes.json`, which only a render writes. `build_sound.py` uses faster-whisper (one thread) on the isolated lines marked `turn` in the score, to time the Vulture's head turn to the word.
- **Not checked by an independent critic** (by instruction). Every judgment above is open.

## What the series reuses

`build/series/` is documented in `build/series/README.md` ("What Part II added").

| module | what it gives |
|---|---|
| `card.py`, `caption.py`, `voice.py` | as in the pilot (year card and end card, running caption, Kokoro voices and the speech gate) |
| `casting.py` | **new:** the casting gate: YIN pitch median and IQR per speaker on the film's audio and words per second; `gate(V, E)` (V lower, IQR no wider, E ≥ 1.3× words/s) |
| `leitmotif.py` | **new:** `surface()` (78 surface noise), `through_wall(x, cutoff)` (a time-varying low-pass by cross-fading a low-pass bank), `dial_tone()` (350 + 440 Hz), `limit_tp()` (4× oversampled true-peak limiter, the −1 dBTP rule) |
| `interlude.py` | **new:** `inside=`: any callable (t, t_on) → RGB to cut into the square instead of the switchboard |

Beyond the kit:
- **The Eelman of the series' origin:** `kit2.eelman_line(scale, eye, wave, phase)` and `kit2.eelman_pose(...)`, the Eelman as the cut line (Parts III–V can paste the same figure: it carries its own `pts`, `eye`, `mouth`, `head_h`).
- **The verd ink** in `world.to_rgb(..., verd=mask)` for the Vulture and any cast metal; **lamp** (`light=`) for lit paper that the night does not darken.
- **The listeners** (`shots2.vpose`'s bob to the other's loudness, `shots2.eelman`'s undulation) and **the label-mask pattern** for a held scene (`scene2.render` returns the labels from exactly the layers drawn).
- **New plates** in `sources/plates/` with their `.json`: the catalogue hand, forge, torch, rubble wall, telephone pole, Bishop's chair, Lavater face.
- **The rights ledger pattern** (`build/ledger.py`) and **`check.py`**, the carried-over rules measured on the film: listeners, reactions, the Eelman in frame with what it names, patina, level, size.
