# Method · Kingdom V · The Stoves (2007–2013)

SCION 03, Max Ernst, after Clark Ashton's *Mechanical Riverfront Kingdom* (Druid Hill, DeKalb County, Georgia). This is the third film of the series. It follows the Part III pilot. Part IV is being built at the same time by another swarm; this film looked at it only for continuity (car 7 and its lamp) and copies nothing from it.

- **Film:** `film.mp4`. 960×540, 24 fps, H.264 (CRF 27, `-tune grain`) with AAC stereo 160k. It runs @DUR@ s: exactly @NF@ frames. The file is @MB@ MB.
- **The held scene** starts at film frame **@F0@** (@S0@ s) and runs 720 contiguous frames (score frames 0–719).
- **Rebuild:** `python3 build/render.py` rebuilds everything: the voices and sound, the timing, the picture, the measurements (`invariants.json`, `speech.json`, `checks.json`), the stills, `narration.txt` and `sources.json`. It takes about @MIN@ minutes on 4 worker processes, plus Kokoro the first time. `build/forage.py` refetches every source from archive.org.

## Thesis

**The preventer does exactly what it was built to do. It shuts the line. It does not shut the ground.**

**The law** the double act takes in afterwards: a fire fed from the line dies with the line; a fire fed by hand keeps.

**The telling** follows the user's *Cyberiad* cinema (`../../CYBERIAD.md`), as Part III did. One score (`build/script.json`) drives the voices, the timing, the sound, the cutting and the picture. The Meteorite Vulture (lower, slower, measured) and the Eelman (quick, in love with every machine, the preventer included) argue the machines into view. The stoves are a **chorus that speaks only numbers**, each in its own voice, out of its iron box. A running caption prints every word along the panel edge as it is said.

**The picture** keeps Ernst's collage language: one paper and one ink, nineteenth-century engravings cut and joined into hybrid nouns. Part V adds hand-laid washes, as on a coloured plate. In *Une semaine de bonté* each day has its element and its own paper; Tuesday is Fire. So here the fire has one saturated ink, vermilion, used for nothing but fire. The iron takes a rust wash. The Vulture takes the grey-green of Ashton's cast Vulture in every passage. The eelMobile's band is blue. The faces look out of the iron doors, printed over their own flames, and they brighten when the fires flare.

**The shape** (`timing/kingdom.json`):

@SHAPE@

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

@KTABLE@

**Speech gate** (faster-whisper small.en on the final film; in-order recall; chorus lines scored on all their words, since they are numbers):

@SPEECH@

**Casting gate** (YIN on every Vulture and Eelman line cut from the final film):

@CAST@

**Level, frames, size, carried rules** (`invariants.json`, `checks.json`):

@CHECKS@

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
