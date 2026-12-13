# Kingdom IV · The Superstructure · SCION 03 · critic round 1 · REFERENCE STRONGER

Part IV tells a clear story in its dialogue, and its best ideas are better than the pilot's. "It keeps the road clean. / It keeps the people wet." "So the hosed become the hosers." "There is no such thing. / We will see." The number motif changes its job as the prompt asked: it is first the stamp, then the year cast into each cover of the Sewer Brick Road, then the count of the cars, 1 to 7, a gap, 8, 9, 10. The last image, one car carrying the moth with its own lamp lit above it, lands. The mix is at the series level (−17.2 LUFS, −1.6 dBTP), the file is 34.6 MB, and every speaker passes the recogniser gate. But the defining passage does not show its law. In the held scene, every blow of the press stops in mid-air at the same height. The blow that "stops short" at 12.0 stops exactly where the other nineteen stop, and no blow is ever seen to land on anything. The idea is a moth about 15 px wide at 960. The lamps that "go dark" only flash for about 0.3 s per beat, so dark is barely different from between flashes. The red alarm is an 11 px dot. At phone size only the hose stopping and a tiny figure walking can be read. The pilot's held scene, by contrast, reads beat by beat at 480×270. Of the carried-over rules, four fail by measurement: listeners still idle (0.0–0.8 %), "Eleven" is said over a row that shows only 1–10, "five booms" is said over two, and the Vulture's pitch range is wider than the Eelman's. The pilot's own passing scene, and the Sixth Sally's acting, are stronger than this film's centre. The repairs are concrete and mostly about staging, not story.

**What I looked at.** I read `part-4/BRIEF.md`, `part-4/EKPHRASIS.txt`, `part-4/ernst/prompt.md`, `SERIES.md`, `CYBERIAD.md`, `REFERENCE.md`, `part-3/ernst/reviews/round2.md`, `part-4/ernst/invariants.json`, `part-4/ernst/narration.txt` and `part-4/ernst/stills/`. I did not open method.md, checks.json, speech.json, sources.json, timing/ or build/. There is one exception, made at the orchestrator's request: I watched the last line of `build/tmp/render.log` to know when the final render had finished. Its few progress lines did not enter my judgment.

**Which cut I judged.** My first measurements were made on a cut of 231.25 s with the scene at frame 2971. It was re-rendered while I worked. Everything below is measured on the final file: `film.mp4`, md5 400262ab…, 230.83 s, 5540 frames, 960×540, 24 fps, 34,632,608 bytes. Its scene is frames 2961–3680 (123.375–153.375 s), as `invariants.json` gives it. The two cuts differ by a few tenths of a second in timing and not visibly in picture.

**From the film, with ffmpeg, I pulled:**
- a contact sheet of one frame every 2 s;
- a 4 fps sheet of the whole scene;
- about 70 full-resolution frames, including 21 scene beats;
- phone-size (480×270) frames of twelve scene beats, set beside two pilot scene beats at the same size;
- 2–4× crops of:
  - the press at a normal blow and at the stopped blow;
  - the car lamps across a blow;
  - the red alarm;
  - the hand-on to car 7;
  - the count row;
  - the Superstructure and the Terminus;
  - the frame corners, to look for signatures;
- 6 fps strips of the two reaction close-ups and 2 fps strips of the drive-on.

**I measured:**
- moving pixels per frame (240×135, threshold 12, caption strip excluded) over the whole film, and inside each speaker's box on every line of the eight two-shots;
- cuts and shot lengths;
- EBU R128 loudness and true peak;
- speech level over the gaps between lines;
- log-frequency spectrograms of the whole film, and zooms on the road, the porch, the Dogmatizer, the scene and the interlude;
- the 4–10 kHz noise floor of the music cues;
- F0 by YIN (threshold 0.1) for each speaker, over the word spans the recogniser aligned to each scripted line;
- words per second over the same spans.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) myself on the film's audio, decoded with ffmpeg to 16 kHz mono float32. I judged music and sound only from spectra and levels. For the bar I pulled 1-in-6 s and 1-in-4 s sheets of `sixth-sally.mp4` (386 s, from the 2700-fa26 checkout) and of the pilot (`part-3/ernst/film.mp4`), and measured the Sixth Sally's loudness myself (−16.8 LUFS, true peak −1.3 dBTP). Times below are film seconds. "Scene" means seconds from 123.375 s.

## The carried-over repairs, tested

The pilot's round 2 left ten repairs. BRIEF.md folds them into nine series rules and adds the size limit. I test each pilot repair as Part IV's equivalent.

| # | rule | result | evidence (film s) |
|---|---|---|---|
| 1 | **Voice casting** | **not met (narrowly)** | Median F0: the Vulture 123 Hz, the Eelman 150 Hz, so the Vulture is lower (**met**). Interquartile range: the Vulture 110–148 Hz (5.1 semitones) against the Eelman's 127–160 Hz (4.0 st); p10–p90 is 11.9 st against 7.7. The Vulture's range is **wider (not met)**. The spectrogram confirms real arches, not octave errors: "We will see" (96.24) sweeps about 95 → 195 → 100 Hz, and "And the ones who get in?" (53.43) has a median of 183 Hz. Word rate: 4.58 against 3.04 words/s over the aligned spans, a ratio of 1.51; an energy-based estimate gives about 1.65 (**met**). Recogniser recall: the Vulture 142/151 (94.0 %; content words 92.6 %), the Eelman 162/166 (97.6 %), the Dogmatizer 11/11, the inspectors 6/6 and 5/5, Number 13 3/3 (**met**). But the Vulture's key short line "Why a number?" (68.31) comes back as "Zuaya numbers" in both cuts, and "An idea" (114.66) as "Rene ideas". |
| 2 | **Listeners react** | **not met** | Listener boxes during the other's lines (two-shots): 1997 wide 0.44 % (Vulture, 8.4–11.7); 1999 wide 0.00 % (Vulture, 18.6–19.4) and 0.43 % (Eelman, 20.3–24.6); road 0.66, 0.08 and 0.63 %; river 0.10 and 0.45 %; porch 0.34, 0.16 and 0.49 %, with Number 13 at 0.00 % through all three lines; aftermath wide 0.76 and 0.31 %, and 0.47 % at 177.1–179.4. Only one window clears 1 %: the Vulture at 1.79 % during the 1.1 s "Finished! The Superstructure!" (29.76). Reaction close-ups: an Eelman close-up with no line follows "So the hosed become the hosers" at 60.29 (0.4 s after); he undulates as he always does and does nothing particular. After "On my porch" (158.82) the cut to the Eelman comes 0.9 s later and he speaks 0.47 s after that. 28 of the 40 cuts between 6 and 194 s fall within 0.6 s before a line starts: the film still cuts to whoever speaks. |
| 3 | **The Eelman shares the frame with the machines** | **met** | He is in frame with the Superstructure as it rises (6–12.2, 18.4–25.1, 29.6–31.4), the road and hose (34.6–46.75), the gate (51.0–57.4), the press and Terminus (61.5–74.5), the river (74.5–81.4) and the finished machine in the aftermath (162.5–169.5, 176.9–179.5). |
| 4 | **The 1924 recordings sound like the records** | **met, narrowly** | In the porch gap (110.3–113.2) the theme has a broadband 4–10 kHz floor 15.4 dB under the full band, with regular strum-like stripes. That is at least as noisy as the interlude (−18.8 dB) and the credits (−20.0 dB). Under the dialogue (98.8–100.4, 120.7–123.3) the same phrase is a clean line near 700 Hz with the pilot's dip, its high band 25–29 dB down. The record is the record only in the 3 s where nobody speaks. |
| 5 | **Road theme on the road** | **met** | A dense multi-line band at 500–1000 Hz runs under the whole road and hose passage (36–60), below the speech, with the hose's hiss above it. Speech clears the gaps by a median 16.0 dB; the worst lines are 100.55 (5.4 dB, porch theme) and 119.79 (5.6 dB). |
| 6 | **True peak and loudness** | **met** | −17.2 LUFS integrated, LRA 10.0 LU, true peak −1.6 dBTP (the Sixth Sally: −16.8 LUFS, −1.3 dBTP). |
| 7 | **Whatever is named is wholly in frame** | **not met** | "Eleven. / Eleven. And one with no number." (182.81–187.2) plays over a row whose numbers read 1–7, (gap), 8, 9, 10. The eleventh car is off the right edge (184.5). "Five booms, leaning on each other" (23.0–24.6) is said in the 2000 frame, which has two booms; five appear only at 2002 (29.6). "Every lamp on the river" (74.64) has the right-hand car cut by the frame edge. "They get to hold the hose!" (55.70): the eels on the hose are cut by the top edge. |
| 8 | **Small things legible at phone size** | **not met** | At 480×270 the idea (a moth, about 15×10 px at 960) is 7–8 px, and indistinguishable on the white platform (scene 9.7–17.1). The red alarm is an 11 px disc at 960 (96 px area). The car lamps are lit only 1.5–1.7 s into each beat. The pair scene 11.6 / 14.0 differs, to the eye at phone size, only in the hose (`01_phone_pilot_vs_IV_scene.jpg`). |
| 9 | **No engraver's signature** | **met** | No signature is legible in the bottom corners of 15 sampled frames (8–210 s). The marks at the bottom right of the road shot (40) are figures in the Doré plain, not lettering. |
| 10 | **Meteorite Vulture, faces in iron, Ashton's look** | **partly met** | The Vulture is tinted grey-green throughout the building passage (12.2–34.6, close-ups and wides): **met**. Faces in iron: four rust heads in octagonal iron frames on the Terminus (61.5–74.5 and the scene), and a rust head in the stove's round door at the end of the interlude (206.3–212.8). They are flat drawn silhouettes rather than cast faces: **met, narrowly**. The Superstructure has a boiler, gears, flywheels and booms, but the booms are translucent sepia line drawings of Appletons' cranes, with the sky visible through them (166, crop). They do not read as REFERENCE.md's "black angled booms", and they are not "rusted and crowded": **not met**. |
| + | **Under 45 MB** | **met** | 34.6 MB. |

## 1 · Storytelling

**The shape follows the brief.** From cuts and content:
- card IV, 0–6;
- the building, with a year counter from 1997 to 2002, 6–34.6;
- the road and the hose, 34.6–61.5;
- the machine, 61.5–98.75;
- Number 13 on his porch, 98.75–123.375;
- the held scene, 123.375–153.375;
- the aftermath, 153.375–193.83;
- the interlude, 193.83–212.83;
- card V, 212.83–218.83;
- credits, 218.83–230.83.

**A stranger can follow it, mostly through the words.**
- **The premise.** It arrives as an exchange of beats, the Cyberiad way: "Inside is the Super Dogmatizer. Every idea goes under the press, and comes out with a number" (62.70). "Why a number?" "Only a numbered idea can be sent" (70.17). "And every lamp on the river lights up at once!" "All of them believing the same thing, at the same moment" (77.32).
- **The Dogmatizer.** "Is this on? Good morning. Put your savings in company stock" (83.71) comes on a band-limited line (about 250–3500 Hz) under a hand holding an 1878 receiver. "Good advice. It has a number" (88.57) is the best joke in the film.
- **The set-up.** "What happens to an idea with no number?" "There is no such thing." "We will see." (90.69–96.24) It is an exact promise, and the scene keeps it.
- **The aftermath says the law plainly.** "Nobody sent it, so it had no number. The press could not stamp it" (162.72). "It cannot be broadcast. It can only be handed on" (169.69). "Slower. On its own time" (177.10).
- **The count shows the law.** The cars are numbered 1–7, then a gap over the car with the moth, then 8, 9, 10 (180–187). This is the third function of the number, the missing one, as the prompt demanded.
- **The ending.** The car with its own lamp drives off right, its lamp pulsing on a slower period (186–193.8). "Where is it going?" "Where it was going before" (188.74) echoes the pilot's "Where he was going before". The series has a refrain now.

**What the picture does not carry.**
- **The scene's turn (section 5).** The idea's arrival, the stop, the lamps going dark and the alarm are carried by the caption strip and the later dialogue, not by the image.
- **The recruits.** "They come to the gate with their diplomas" (51.22): the diplomas are grey chips a few pixels wide beside the eels' heads (56.5), and "the ones let in come out on the platform holding the hose" is cut off by the top edge.
- **The porch.** 98.75–116.33 is the deadest stretch in the series so far. The lowest 6 s window of the film is 105.6–111.6 at 0.12 % moving pixels; the pilot's worst was 0.32 %. The close-up of Number 13 with his moth (112.04–116.33) moves 0.04 %. It is a still for 4.3 s, under the line that introduces the idea: "What has he got?" "An idea." The moth does not move.

**Pacing elsewhere is brisk.** The median shot is 2.79 s (40 shots, 6–194), quicker than the pilot's 3.33 s. Turns come quickly and every line clears the bed.

## 2 · Character

**The Vulture.**
- **What works:**
  - It sits on a different pole each year (1997 far left, 1999 at x≈230, 2000 at x≈330, 2002 at x≈190), as SERIES.md asks.
  - It is grey-green in the building passage.
  - It carries the dry lines: "It looks like a crane." "And already rusting." "It keeps the people wet." "We will see."
- **What doesn't:**
  - Its close-ups are the same Yarrell plate on the same Doré ground, left or right, about a dozen times (12.2, 16.25, 26.5, 31.4, 48.4, 57.4, 68.1, 90.5, 96.0, 117.7, 169.5…).
  - In the head-flip close-ups (59.5) the head faces left on a right-facing body, with a visible collar.

**The Eelman.**
- **His arc is good:** "the other hole in the sky" (8.40), "Good advice. It has a number" (88.57), "There is no such thing" (94.51), then "On his porch?" (161.26) and "That is so slow!" (174.43). The enthusiast meets something his machine cannot count, and complains about its speed.
- **His acting:** his jaw opens on his lines (161.3). He undulates the same way whether he speaks, listens or reacts.

**Number 13.**
- **Continuity holds through his rust-red head:**
  - on the porch (102);
  - in the scene (the rust-red head on a brown cloak, scene 9.7–20.6);
  - turning to show it on "On my porch" (159.6).
- **His speech:** his one line is clear (recall 3/3, F0 170 Hz).
- **What breaks:** in his only close-up (112–116.3) his head is a black Lavater profile of a balding older man, cut off square at the chin. Nothing of the eel, the hook or the broken line remains anywhere in Part IV.

**Is it a double act?** Not yet, in the Cyberiad sense. The two speak in turn, each still while the other talks (rule 2). Neither does anything to the world.

**The Sixth Sally is still the bar for acting.**
- **The constructors** point, carry and hand things to Pugg's porthole.
- **The tape** piles up until it buries Pugg.
- **Here** the only acted deed is Number 13's: he walks in, holds up the moth, takes it back and hands it in.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility is excellent overall.** Per speaker it is 94–100 %, as in the table above. The losses cluster on the Vulture's two- and three-word lines:
- "Why a number?" (68.31);
- "An idea." (114.66);
- "We will see." (96.24, heard as "we will say");
- "Nobody." (117.90, heard as "Nobody's").

These are the hinges of the premise. Elsewhere:
- "with its year on it" is heard as "ear" (39.98);
- "has no number" as "is no number" (119.79).

**Casting.** The Vulture is now lower and slower, as SERIES.md asks, which fixes the pilot's inversion. Its intonation still swings wider than the Eelman's (rule 1). The credits name am_liam for the Vulture, am_puck for the Eelman, am_michael for the Dogmatizer, am_adam and bm_daniel for the inspectors, and bm_fable for Number 13. A hearing listener should still confirm that am_liam reads as dry.

**The scene's sound is well designed.**
- **The press:** each blow is a 300 Hz knock with a 750 Hz chirp.
- **The steps:** they are pitched clanks on a limping 1.2 / 0.7 s rhythm, audibly out of step with the press (124.9–130.6).
- **The hose:** its broadband hiss stops at scene 12.0.
- **The alarm:** a two-voice siren gliding 300–1600 Hz (136.0–144.0) with no clicks on the whole seconds.
- **The exit:** footfalls fall off the grid (141.0, 142.1, 143.0).
- **The restart:** the press returns at 144.4.

`invariants.json` reports K1–K5 all ok on frames 2961–3680, and my spectrogram agrees on K5. The empty blow at 12.0 is silent, and the stopped grid is clean.

**The leitmotifs.**
- **The road theme** sits under the road (rule 5).
- **The *John Henry* phrase** returns on the porch (rule 4). It keeps its surface only where nobody speaks.
- **The interlude and the credits** carry full ensemble recordings with broadband surface noise.

The recogniser hallucinates lyrics over the interlude (195–212) and the credits (226–230). That is expected on music, but it means the recogniser cannot tell me whether the tune is recognisable.

## 4 · The Ernst language

**Found hybrids that work.**
- **The press-pulpit.** Hansard's 1825 Columbian press sits under a pulpit's sounding board with a cross (61.5–74.5 and the scene). It is the strongest hybrid in the film, and exactly the prompt's.
- **The Super Hoser.** It is a gallows whose hose sprays from its arm, beside a fire engine (34.6–46.75).
- **The Sewer Brick Road.** Its cast covers are stamped 1996–2002, and an eel soul stands on each (40). The number becomes the year and the road becomes a calendar, which is good recurrence.
- **The idea.** Newman's 1869 moth is small and unindustrial, and it is not stamped, as the prompt asked. The image of the moth in the car window under the car's own lamp (190.5) is the film's best.
- **Series continuity.** The pilot's torn hole and its sewn square stay in the sky at the top left of every wide shot: "the sky keeps its scars".

**Where it is still ornament or accident.**
- **The press plate** keeps its white paper rectangle, a hard-edged card pasted on the sky (166, zoom). Nothing marks it as a seam.
- **The booms** are pale, translucent line. They do not read as iron.
- **The year counter** sits on top of the torn hole (8–28): "1997" is printed over the white cut-out.
- **The enlargements are soft:**
  - the gate shot (51–57.4) enlarges Appletons' crane until it blurs;
  - the porch close-up (112–116) enlarges the Downing cottage until it is out of focus behind a crisp moth.
- **The drawn parts:** the cars, the stamping block, the hatched shed, the Terminus column and the lamps are the builder's clean line, as in the pilot.

**The crossing.** The prompt asks for a character crossing from one engraving into another. Number 13 does it, from the Downing porch (98.75–123.4) into the Superstructure plate (the scene) and then into the river. The rust-red head carries the continuity. It reads.

## 5 · The held scene (scene time; film = +123.375)

**At full resolution, with the caption to guide the eye, the events are there:**
- 1.5–7.2: he limps up seven covers;
- 4–6: he is soaked;
- 8.0: the gate opens;
- 9.7: the moth is raised above his head;
- 11.6: the moth sits on the platform under the press;
- 12.0: the block hangs above it;
- 12.6–20: the red lamp blinks at about 2.5 Hz;
- 14: the hose is off;
- 17.1: he takes it back;
- 19.0–20.5: he carries it down and drops it into car 7's window (`04_handoff…`);
- 21.5: the lamps flash again, and car 7's does not;
- 23.0: he walks off right.

**At normal viewing, three beats do not read.**
1. **"Stops short" does not read.**
   - **Every blow stops in the same place.** At 1.0 and 11.0 the numbering block's bottom edge stops about 30 px above the platform. At 12.0 it stops in the same place (`02_press_normal_blow_vs_no_stamp.jpg`).
   - **Nothing is ever stamped.** No idea is seen under the press on a normal blow, and nothing rises up the Terminus or goes out along a line. The counter digits change and the lamps flash.
   - **The press stays down.** From 12.0 it simply stays where it has been landing all along.
   - **The result:** the ekphrasis' central image, "The press comes down on it and stops short. The blow does not land", has nothing on screen to contrast with. No earlier blow is seen to land.
2. **"The lamps on the river go dark" barely reads.**
   - **The lamps only flash.** Before 12.0 each lamp lights for about 0.3 s per beat (lit at 1.5–1.67, dark by 1.83), so for most of every second the river already looks as it does in the emergency.
   - **The relighting is the same.** The return of eleven at 21.4, and the one that does not, read only as flashes.
3. **The idea and the alarm are too small.**
   - **The moth** is about 15×10 px on a white platform at 960, and 7–8 px at phone size.
   - **The alarm** is a blinking 11 px dot.
   - **The pilot's turn**, by contrast, is a hole the size of a quarter of the frame, greying.

**The one change readable at phone size is the hose.** Its spray vanishes from 12.0 to 21.0. So the broadcast halting reads; the reason for it does not.

## 6 · The world and rights

**Rights are handled correctly.**
- **The end card (220)** reads "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia. The sculptures, their names and their mythology are his. This film is a proposal for an adaptation: it is not his work, it does not show his sculptures, and it is not endorsed by him."
- **The places:** the porch is A. J. Downing's 1842 cottage, credited. No place is labelled Druid Hill or Atlanta, and the archive film is labelled "1904 WESTINGHOUSE WORKS, PITTSBURGH".
- **Ashton** is neither voiced nor drawn.
- **No signature** is legible.

**Two cautions.**
- **The paraphrase credit is incomplete.** It names only "the Superstructure, the Sewer Brick Road and the Super Hoser". Ashton's account also gives the Super Dogmatizer, the Idea Transmission Terminus, the recruits taking over the hose, and the stock-advice example, which the Dogmatizer speaks at 83.71. The card does not say that the serial-number law and Number 13's porch are this film's proposal, as BRIEF.md asks.
- **Number 13 could be mistaken for the builder.** In close-up he is an old man's profile on a porch beside the Kingdom's road, while the dialogue keeps mentioning "the builder" (8.40). He is named Number 13 at every turn, so the risk is small. Keeping an eel or hook trait visible would remove it.

**The interlude.**
- **Its source** is the 1904 Westinghouse footage again, the source the pilot's interlude already used. It is labelled honestly.
- **The stoves** are present: a stove plate with a year counter from 2003 to 2007, and the face in its door.
- **Against the brief:** "foundries, furnaces and stoves" is thin. There is one film and one plate.

## 7 · Against the pilot and the Sixth Sally

**Where Part IV is stronger than the pilot.**
- **Its writing** is tighter and funnier.
- **Its motif** does three distinct jobs (stamp, year, missing number) and ends on an image.
- **Its double act** has the right casting direction for the first time.
- **Its scene's sound** is cleaner.

**Where the pilot is stronger.**
- **Its held scene reads at phone size, beat by beat.** This one does not (`01_phone_pilot_vs_IV_scene.jpg`: pilot scene 11.0 and 20.5 above, Part IV scene 12.3 and 14.0 below).
- **Its turn is a large change in the image.** This one is a change in the caption.

**Where the Sixth Sally is stronger.**
- **Its characters act on the world**, and listeners react.
- **Its machine's output is visible and accumulates** (the tape). Here the broadcast's output is a 0.3 s flash per lamp, and the stamped "ideas" are never seen.

**Equal.** On loudness and intelligibility the three are now at the same level.

## Strengths to preserve

- "It keeps the road clean. / It keeps the people wet." (46.95–48.6)
- "So the hosed become the hosers." (57.59)
- "Is this on? … Put your savings in company stock." "Good advice. It has a number." (83.7–88.6)
- "There is no such thing." "We will see." (94.5–96.2)
- The covers cast with years, with a soul on each (40).
- The press under the pulpit's sounding board.
- The Vulture on a different pole each year, grey-green.
- The count 1–7, a gap, 8, 9… (180–187).
- The car with the moth and its own lamp, pulsing slower (186–193.8).
- "Where it was going before", the series refrain.
- The pilot's torn hole and sewn square kept in the sky.
- The scene's sound design: the limp, the siren with no grid onsets, the hiss stopping.
- The hand-on into car 7's window (scene 19.75–20.5).

## Largest gap

The held scene's law is not on screen. Every blow stops in mid-air in the same place, so the blow that "stops short" looks like the others. The idea is a 15 px moth, and the lamps flash too briefly for their darkness to register. The film tells the scene in the caption and the aftermath rather than showing it. Meanwhile the double act still idles while the other speaks.

## Repairs (each falsifiable)

1. **Make the blow land, so the stop can be short.**
   - **Problem:** at scene 1.0 and 11.0 the block's bottom edge stops about 30 px above the platform, the same height as at 12.0. Nothing is stamped.
   - **Accept if:**
     - on at least three blows before 12.0, a visible idea-slip sits under the press, the block's bottom edge reaches it (within 4 px), and the slip leaves carrying a printed number that can be seen (≥ 10 px tall at 960) going up the Terminus;
     - from 12.0 to 20.4 the block's bottom edge stays at least 25 px above that landing height, with the moth visible in the gap.
2. **The scene's beats read at phone size.**
   - **Accept if,** at 480×270:
     - the moth is at least 12 px across in some frame between scene 9.5 and 12.4 (by restaging closer, or by a cut-in that keeps the 720 frames contiguous and measured);
     - the alarm is at least 10 px across;
     - each car lamp stays lit for at least 50 % of every second before 12.0 and after 21.0 (except lamp 7), so that dark reads as a change;
     - the lamp row's mean luminance at 480 drops by at least 15 levels between scene 11.6 and 14.0.
   - **And** K1–K5 still pass.
3. **Listeners react** (carried rule 2).
   - **Accept if** in each two-shot (6.0–12.2, 18.4–25.1, 34.6–46.75, 74.5–81.4, 98.75–112.0, 162.5–169.5, 176.9–179.5) the listener's box reaches at least 1 % moving pixels during at least one of the other's lines. The current values are 0.00–0.76 %.
   - **And** a close-up of the listener, not speaking and visibly changing pose (a head turn or the beak or jaw opening, not the idle undulation), lasts at least 0.75 s within 1.5 s after "We will see" (96.24) and after "On my porch" (158.82).
4. **Name only what is wholly in frame** (carried rule 6).
   - **Accept if:**
     - during 182.8–187.2, eleven numbered cars and the unnumbered car are wholly inside the frame, numbers included;
     - during "Five booms" (23.0–24.6) five booms are in frame, or the line moves to the 2002 shot;
     - during 74.6–76.5 all twelve cars are wholly in frame;
     - during "They get to hold the hose!" (55.7–57.4) the eels holding the hose are wholly in frame.
5. **The Vulture's range** (carried rule 1).
   - **Accept if,** by YIN on the final mix, the Vulture's F0 IQR in semitones is no wider than the Eelman's (now 5.1 against 4.0).
   - **And** its median stays below his (now 123 against 150 Hz), the rate ratio stays at least 1.3 (now about 1.5), and recall stays at least 90 % per speaker.
   - **And** the recogniser returns "why a number" (68.31) and "an idea" (114.66) word for word.
6. **The porch is alive, and Number 13 stays himself.**
   - **Accept if:**
     - no 6 s window between 7 and 193.8 s averages under 0.3 % moving pixels (now 0.12 % at 105.6);
     - in the close-up at 112–116.3 the moth's box moves at least 1 %;
     - Number 13's head is rust-red in every shot he appears in, including the close-up, where it is now black;
     - at least one shot shows an eel trait (a tail, the hook, the broken line).
7. **The Superstructure as iron.**
   - **Accept if,** at 166 s, the booms are opaque (no sky texture visible through the lattice) and on average at least 40 levels darker than the sky behind them, and the boiler and flywheels carry a rust tint.
   - **Also,** the press plate's white paper rectangle is either cut away or used on purpose as a seam and documented.
8. **Credit the account completely.**
   - **Accept if** the end card names, as after Ashton's account, the Super Dogmatizer, the Idea Transmission Terminus, the recruits taking over the hose and the stock-advice example.
   - **And** it states that the serial-number law and Number 13's idea from his porch are this film's proposal.
9. **The year counter does not cover the hole.**
   - **Accept if** during 6–34.6 the counter's box and digits do not overlap the torn-hole cut-out at the top left.
10. **The interlude.**
    - **Accept if** it uses at least one archive source not used by the pilot, showing a furnace or a stove, labelled with its own place and year, before the face in the iron door.
