# Method · Kingdom V · The Stoves (2007–2013)

SCION 03, Max Ernst, after Clark Ashton's *Mechanical Riverfront Kingdom* (Druid Hill, DeKalb County, Georgia). This is the third film of the series. It follows the Part III pilot. Part IV is being built at the same time by another swarm; this film looked at it only for continuity (car 7 and its lamp) and copies nothing from it.

- **Film:** `film.mp4`. 960×540, 24 fps, H.264 (CRF 27, `-tune grain`) with AAC stereo 160k. It runs 241.625 s: exactly 5799 frames. The file is 22.3 MB.
- **The held scene** starts at film frame **2864** (119.333 s) and runs 720 contiguous frames (score frames 0–719).
- **Rebuild:** `python3 build/render.py` rebuilds everything: the voices and sound, the timing, the picture, the measurements (`invariants.json`, `speech.json`, `checks.json`), the stills, `narration.txt` and `sources.json`. It takes about 13 minutes on 4 worker processes, plus Kokoro the first time. `build/forage.py` refetches every source from archive.org.

## Thesis

**The preventer does exactly what it was built to do. It shuts the line. It does not shut the ground.**

**The law** the double act takes in afterwards: a fire fed from the line dies with the line; a fire fed by hand keeps.

**The telling** follows the user's *Cyberiad* cinema (`../../CYBERIAD.md`), as Part III did. One score (`build/script.json`) drives the voices, the timing, the sound, the cutting and the picture. The Meteorite Vulture (lower, slower, measured) and the Eelman (quick, in love with every machine, the preventer included) argue the machines into view. The stoves are a **chorus that speaks only numbers**, each in its own voice, out of its iron box. A running caption prints every word along the panel edge as it is said.

**The picture** keeps Ernst's collage language: one paper and one ink, nineteenth-century engravings cut and joined into hybrid nouns. Part V adds hand-laid washes, as on a coloured plate. In *Une semaine de bonté* each day has its element and its own paper; Tuesday is Fire. So here the fire has one saturated ink, vermilion, used for nothing but fire. The iron takes a rust wash. The Vulture takes the grey-green of Ashton's cast Vulture in every passage. The eelMobile's band is blue. The faces look out of the iron doors, printed over their own flames, and they brighten when the fires flare.

**The shape** (`timing/kingdom.json`):

| frames | seconds | passage | what happens |
|---|---|---|---|
| 0–167 | 0.00–7.00 | card5 | The year card: V · THE STOVES · 2007 – 2013, an iron clank, a low draught chord. |
| 168–624 | 7.00–26.04 | bus | 2007. The eelMobile on the bare hill, *Georgia Railroad* on its radio. The Eelman christens it (a bottle swung on its cord, shards); "Get on! We are going somewhere!" "I am not getting on." (key; Eelman close) "It has no engine. Nothing on this hill goes anywhere. Things come up the hill, and they stay." |
| 625–1575 | 26.04–65.67 | stoves | The stoves are set down one by one, each lit as it lands except the seventh, and each says its number in its own voice; the counter runs No. 01 · 1 OF 99 to 12 OF 99. "One for every number, all the way up to ninety-nine!" Door closes: faces in the iron. "What do they burn?" "Whatever comes up the line." The pump starts; the fires flare with it. "Then it can stop feeding them, too." (key; Eelman close) |
| 1576–2211 | 65.67–92.17 | driver | Below the hill the Mechanical River; car 7's lamp keeps its own time. "Car seven! Number Thirteen handed its driver something, and the lamp lit by itself." The driver climbs the hill with an armful of sticks (*John Henry*). "The seventh stove is not on the line." "By hand. A stick at a time." The stick goes in; the seventh lights. Stove Seven: "Seven." |
| 2212–2863 | 92.17–119.33 | y2010 | 2010. Dusk; every fire burning; the eelMobile's radio, band-limited: the well in the Gulf, eleven workers killed, still flowing. Two seconds of nothing. The Blowout Preventer is lowered into the line in four pieces. "It is a Blowout Preventer. When the ground pushes, it shuts the line." "Then let us watch it do it." |
| **2864–3583** | **119.33–149.33** | scene | **The held scene**, Kingdom V score frames 0–719, no dialogue, the caption carrying the ekphrasis. |
| 3584–4422 | 149.33–184.29 | aftermath | Dark doors, one fire, the black ground spreading. "Stoves! Count off!" The count passes each dark door (a numeral over each); only the seventh answers: "Seven." "It shut the line. It did not shut the ground." (key; the Vulture looks down at the black; Eelman close) "Fed by hand. What is fed from the line dies with the line." "And what is fed by hand keeps." (the Eelman turns away; *John Henry*) "As long as somebody keeps feeding it." |
| 4423–5022 | 184.29–209.29 | bateman | 2012. The Bateman 5000 on its gantry throws its beam onto a steel screen. "Marching. Drill. Crowds." The film cuts into the screen: the archive as a plate, each labelled with its own title or place and year. "They do not know they are in a battle." "Neither do we." |
| 5023–5258 | 209.29–219.13 | furnaces | 55 Furnaces · 2013: furnaces appear up the hill behind the row, the count climbing 12 → 55 OF 99; the fifty-fifth's door lights as it says "Fifty-five." |
| 5259–5414 | 219.12–225.62 | card6 | The year card: VI · THE BATTLE OF DRUID HILL · 2014. |
| 5415–5798 | 225.62–241.62 | end | Two pages of credits: after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia; his work separated from the proposal; the Gulf fact; voices; sources. *John Henry*. |

## Made of

- **The stoves:** seven engraved stoves from Perry & Co.'s *Catalogue of Stoves*, Oriental Stove Works, Albany, 1868 (the "Russian", the "New Globe", a double-top, the "Superb", a base-burner, the "Aurora", a parlour cook). Each is cut along its contour above the engravers' names under its feet. Its firebox door is opened, and an engraved head from Lavater's *Essays on Physiognomy*, vol. 2 (London 1789) is set into it. Twelve heads; the seventh stove's is the gaunt one (face_03).
- **The fire:** the flames at the foot of Doré's *The Fiery Furnace* (Bible Gallery plate 50), used as the texture inside a drawn flame shape whose **area is the fire's strength** (the meter's rule), printed only in the fire ink.
- **The pump:** Ganot's condensing beam engine (Fig. 226, *Introductory Course of Natural Philosophy*, New York 1881). Its walking beam is cut out and rocked on its own pivot, with a drawn nodding head over the well.
- **The Blowout Preventer:** Ganot's hydraulic press (Fig. 85) on a drawn well-head spool. It is crowned with a drawn reliquary (a gabled, arcaded chasse with a cresting of finials) and has two drawn ram blocks that close across the line, plus a drawn gauge that climbs.
- **The driver of car 7:** Ganot's workman at the press's lever, mirrored; the lever's stub in his hands is his stick.
- **The eelMobile:** a short bus of the builder's own drawing (hatched coachwork, seven windows, a roof rack, spoked wheels, the blue band) whose nose is the head of Yarrell's Conger (1836). An earlier version laid the whole wavy eel out as a bus and did not read; it was replaced.
- **The Bateman 5000:** Ganot's projecting apparatus (Fig. 313), cut from its dark room and set on a drawn lattice gantry, throwing a beam onto a drawn steel screen.
- **The archive film** (Library of Congress, via the Internet Archive, public domain): *Parade of Marines, U.S. cruiser "Brooklyn"* (1898), *Gun drill by naval cadets at Newport Training School* (1900), *Market Street before parade*, San Francisco (1903). These are marching, drill and crowds that do not know they are in a battle. Each is labelled with its own title or place and year, and no Kingdom heading or year is printed over it.
- **Carried from Part III (copied):** Doré's skies (plates 25 and 59) and plain (plate 59, only above its signatures), Yarrell's Vulture, the Eelman (Lavater shade 2 on the Conger), the cars, the year card, the caption strip.
- **Music:** *Georgia Railroad* and *John Henry* (Gid Tanner and Riley Puckett, Columbia, 1924) keep their roles. *Georgia Railroad* is the road's tune, playing on the eelMobile's radio. *John Henry* is Number 13's theme carried by whoever refuses: here it plays under the driver of car 7, again after "And what is fed by hand keeps", and under the credits. The records keep their surface (a wide radio band; a 90 Hz high-pass only). I looked for the optional extra pre-1926 recording (a Georgia or Southern song about fire, work or a train) and found none on archive.org with a clear rights basis, so I left it out. The rest of the music is **the stoves' own**: their draught blown into tuned stovepipe chords (`draught_chord`, no onsets), their roar, and their iron.
- **Voices** (Kokoro-82M, Apache-2.0):
  - the Vulture is `am_adam` at speed 0.84, played two semitones lower;
  - the Eelman is `am_puck` at speed 1.18, one semitone up, with the 'tin' comb;
  - the radio is `af_river`, band-limited;
  - the stoves are twelve voices (`af_heart`, `am_eric`, `bf_emma`, `am_fenrir`, `af_bella`, `bm_daniel`, `bm_george` (Seven), `af_sarah`, `am_liam`, `bf_isabella`, `bm_fable`, `af_nicole`), through an iron-box effect;
  - Furnace Fifty-Five is `af_kore`.

  Every source, region, second and transformation is in `sources.json`.

## Measured

**The held scene** (Kingdom V meter, `part-5/tools/meter.py`, on the 720 label masks rendered with the frames, at half size, with the caption rows zeroed; sound on the scene's 30 s cut from the final film):

| | invariant | result | measured |
|---|---|---|---|
| K1 | events on time (±0.25 s) | pass | 37 events; largest error 0.042 s |
| K2 | the line's grip | pass | line-fed corr min 0.986 (≥ .6); hand-fed corr 0.080 (< .3); hand-fed alive 1.0 |
| K3 | the shut | pass | flow after 17.8 s: 0.0; far end first: True; relit max 0.0; hand-fed after 1.0, lit at end True; ram gap 0.048 |
| K4 | elsewhere | pass | absent before 21.5: True; present after 22.5: 1.0; growth 36.1×; away from preventer: True |
| K5 | heard | pass | 24 onsets, weakest 11.25× local median (≥ 3); pump grid 18–29 max 0.085 of median stroke (< .5) |

All K1–K5: **pass** (`invariants.json`). Start frame 2864; frames counted 5799 of 5799.

**Speech gate** (faster-whisper small.en on the final film; in-order recall; chorus lines scored on all their words, since they are numbers):

| speaker | words scored | recovered | recall |
|---|---|---|---|
| V | 58 | 57 | 0.983 |
| E | 87 | 81 | 0.931 |
| R | 15 | 15 | 1.0 |
| chorus | 16 | 16 | 1.0 |

Chorus by stove: S1 1/1, S2 1/1, S3 1/1, S4 1/1, S5 1/1, S6 1/1, S7 3/3, S8 1/1, S9 1/1, S10 1/1, S11 1/1, S12 1/1, F55 2/2. Gate (≥ 0.90 per speaker): **pass**.

**Casting gate** (YIN on every Vulture and Eelman line cut from the final film):

| | voice | median F0 | F0 IQR | words/s |
|---|---|---|---|---|
| Vulture | am_adam speed 0.84 shift -2 st, fx dry | 115.4 Hz | 25.4 Hz | 3.03 |
| Eelman | am_puck speed 1.18 shift 1 st, fx tin | 140.6 Hz | 37.0 Hz | 4.3 |

Vulture lower: True; range no wider: True; Eelman/Vulture rate 1.419 (≥ 1.3). Casting gate: **pass**.

**Level, frames, size, carried rules** (`invariants.json`, `checks.json`):

- **Loudness and true peak** (ffmpeg ebur128 on film.mp4): -17.3 LUFS integrated, true peak -2.4 dBTP: pass (−17 ± 2 LUFS, ≤ −1 dBTP).
- **Frames:** 5799 counted = 5799 expected (241.6250 s × 24). **Size:** 22.31 MB (< 45).
- **Listeners react:** 5 lines in two-shots; the listener's box moves at least 0.018 (≥ 0.01): pass.
- **Reaction close within 1.5 s after a key line:** "I am not getting on." +0.15 s; "Then it can stop feeding them, too." +0.15 s; "It shut the line. It did not shut the ground." +0.15 s: pass.
- **The Eelman shares the frame** with the machine he talks about: 14 lines, all in a setup with it in frame.
- By construction (stated in `checks.json`): the records keep their surface; whatever is named is wholly in frame; no engraver's signature; the Vulture grey-green; faces in iron; no Kingdom heading over archive film.

## Judged, not measured (what a critic should look at)

1. **Does the held scene read at 960×540?** The stoves are 60–150 px tall. Check that you can see the eleven fires flare a breath after each nod, the seventh keeping its own time, the rams closing, the fires going out from the far end back toward the preventer, and the black ground opening where nobody built anything. The meter proves the label masks, not legibility.
2. **The Gulf.** The radio says it plainly once: a well blew out under a drilling rig in the Gulf of Mexico, eleven workers were killed, the well is still flowing. Then 2 s of nothing. No one on the hill speaks about it. Judge whether that is grave enough, and whether any later line ("It does exactly what it was built to do") reads as comment on the real event. The brief's numbers also put **eleven line-fed fires** on the hill, and eleven people died on the rig. The film never draws that link (no line, picture or count joins them), but a critic should say whether a viewer will draw it, and whether that is a fault.
3. **The eelMobile:** is drawn coachwork with an engraved eel's head an honest Ernst hybrid, or too much the builder's own drawing?
4. **The pump** is Ganot's beam engine with a drawn horse-head. Does it read as an oil pump? Its reference letters (B, D, F …) are left in the plate as a seam.
5. **The faces in the doors:** in the closes the face prints over a vermilion flame; it can read as an orange slab with a face in it. In the wide shots the faces are a few pixels.
6. **The Vulture's voice** (`am_adam`, slowed two semitones): does it still sound like the Vulture of Part III? It was recast to pass the casting rule.
7. **The chorus:** are the twelve voices distinct, and is "Seven." alone in the aftermath count felt as an answer?
8. **The Bateman 5000** is a projector on a gantry, a screen, and the film as a plate. Does the archive stay clearly separate from the Kingdom? Does "Neither do we" over the crowds overstate?
9. **The ground and skies** are Doré's plates stretched to the frame. Near the crest the stretched rows show as horizontal streaks.
10. **The sound mix:** the roar beds, the 1924 records under speech, and the ram blows as the heaviest sounds in the series. Nobody in this run can hear; all sound was judged by measurement only.

## Known limits

- **Nobody heard the film.** All sound was judged by meters (onsets, loudness, true peak, recogniser recall, F0).
- **First full render failed two carried rules, and both were fixed before this film:** the true peak measured −0.7 dBTP on film.mp4 with the limiter at −2 dBTP (AAC overshoot), so the ceiling is now −3 dBTP; and three two-shots had a listener moving under 1 % (the Vulture at 0.3 % in the bus wide during the christening, the Eelman at 0.8–0.9 %), so listening is now gated on the other's line and the Vulture reacts to the bottle.
- **No zoom for the stage closes:** the seep close is a 1.6× enlargement of the page, so it is softer than the rest.
- **The skies do not carry Part III's scars** (the torn hole and the sewn square), which the series README asks for. Part V uses the dusk sky of plate 59 without them.
- **The beam engine keeps Ganot's reference letters.** This is a documented seam, not a signature.
- **Brief notes** (I did not edit the brief):
  - The ekphrasis says "The gauge climbs", but the meter has no gauge label. I drew a gauge on the preventer (12.0–15.2 s) that the meter does not measure.
  - The brief's eleven line-fed fires and the eleven killed on the rig coincide (see Judged, 2). A later part might break the coincidence.
- **Part IV continuity** rests on the brief's sentence: car 7's lamp lights on its own time, so here it pulses on its own 1.37 s period, out of step with the river. Part IV's own drawing of car 7 was not copied. The car is Part III's sedan with a drawn roof lamp.
- **The meter measures the masks,** not the pixels. The masks are painted from the same strokes as the picture (each fire label is the flame's own alpha above 0.5), but nothing checks pixel-against-mask beyond that.

## What the series reuses

See `build/series/README.md` ("What Part V added"):
- the casting gate (`series/pitch.py`, measured in `build/speech.py`);
- the true-peak limiter (`leitmotif.limit_tp`, `true_peak`);
- voice `shift`, and the `stove` and `radio` effects;
- the stoves' instruments (`draught_chord`, `iron_clank`, `glass`, `projector_run`);
- the hand-laid washes (`world.to_rgb5`);
- the hill of the stoves (`lib/stage.py`, `world.hill5`);
- the Part V hybrids (`lib/kit5.py`);
- the double act as an importable module with its grey-green mask and listening motion (`lib/act.py`);
- chorus gating.

**State of the Kingdom after 2013, for Part VI:**
- twelve stoves in a row with eleven dark, and the seventh burning by hand;
- the preventer standing in the dead line, the Vulture on its crown;
- the black ground spreading at the lower right;
- 55 furnaces, toward ninety-nine.
