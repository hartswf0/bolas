# Kingdom Prologue · The Found Earthwork · SCION 03 · critic round 1 · PASS (narrow)

The law reads, on screen and at phone size. A pen draws six contour rings and a spot height of 997 on a survey sheet. A dotted trail appears below it. The road then climbs in four blows: the lowest ring is cut at the third, the second at the fourth. The 997 never moves. Along the road, engraved carriages become wagons, then motor cars, then a nose-to-tail stream. A lot line is ruled across the hill and staked. The film is told almost wholly in maps:
- a cartouche ("SURVEY OF A RISE / beside a trail / contours in feet, every four / SHEET I");
- hachures, a scale bar and a compass rose;
- cut-bank teeth along the road edge;
- a lettered section plate, "Fig. 2. The foot of the rise, cut", in which the red-clay bank is Gray's 1860 section of the skin.

Its best idea is the motif, made visible. On "First came a line that showed the hill. Then a line that cut it. Then a line that owns it" (68.9–74.1), the rings, then the road edge, then the lot line turn red, each on its own words. The star is the series Vulture voice, measured as am_liam at 0.8: nine lines, 99 words, every word recovered. Rights are handled correctly. Two things in particular are right: the credits call the survey and its numbers the film's own, and the archive carries its own place and year.

The pass is narrow for four reasons:
1. The cut reads as the road band rising over the bottom of the drawing (occlusion) more than as a bite into the hill. The second ring's cut is a few pixels at 480×270.
2. The run-up is a slideshow: 19 of the 20 s from 6 to 26 s are frozen (≤ 0.06 % moving), with a static star.
3. After the scene the star talks over 65 % of the river passage, so the river at full flow is never seen and heard alone for more than 3.6 s.
4. Cursive lettering, probably an engraver's signature, is legible at 3–4× in the corners of the Doré plate behind the instruments (20.3–28.6 s).

**What I looked at.** I read:
- `part-0/BRIEF.md` and `part-0/EKPHRASIS.txt`;
- `ernst/prompt.md`;
- `SERIES.md`, `CYBERIAD.md` and `REFERENCE.md`;
- "Carried over from the pilot" and "Rights" in `part-4/BRIEF.md`;
- `ernst/invariants.json`, `ernst/narration.txt` and the `ernst/stills/` listing;
- `part-3/ernst/reviews/round2.md` and `part-1/ernst/reviews/round1.md`.

I did not open method.md, checks.json, speech.json, sources.json, build/, timing/ or any other builder note.

From `film.mp4` (3178 frames, 960×540, 24 fps, 132.42 s, 18.6 MB, H.264 + AAC 44.1 kHz stereo) I extracted, with ffmpeg:
- contact sheets of one frame every 2 s (0–132 s);
- a 4 fps sheet of the whole held scene (28.625–58.625 s, frames 687–1406, from `scene_start_frame`);
- about 35 full-resolution key frames, including every widening state (scene 8.5, 12.5, 16.5, 20.5, 24.5) and the lot line (26.5, 29.5);
- 3–4× crops of the instruments, the vehicles, the clay bank and all four corners of twelve frames (checking for signatures);
- phone-size (480×270) frames of six scene beats and of the three-lines passage, plus a 2× crop of the rings' cut at phone size.

I also measured:
- moving pixels per frame (240×135, threshold 12, caption strip excluded), hard cuts and still runs;
- mean luma per passage;
- EBU R128 loudness and true peak, for the film and for each passage;
- speech-versus-gap levels at 50 ms;
- log-frequency spectrograms of the whole film, with zooms on the scene and on 37–44 s (the road theme);
- F0 by YIN for the star;
- a reference for the casting gate: I synthesised two of the star's lines with kokoro-onnx am_liam at speeds 0.8, 0.9 and 1.0 and compared their durations;
- vehicle heights in the road band by era;
- a mirror-symmetry test on the clay bank.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) on the film's audio, decoded to 16 kHz mono. I judged music and sound only from spectra and levels. For the Cyberiad bar I pulled a 1-in-6 s sheet of `architect-never-built.mp4` (419.8 s, Edifiction), measured its loudness and ran the recogniser on its first 150 s. Times are film seconds. "Scene t" means seconds from 28.625 s.

## The carried-over series rules (Part IV brief), as they apply here

| # | rule | result | evidence |
|---|---|---|---|
| 1 | Voice casting, recogniser ≥ 90 % | **met** (one speaker; casting continuity checked) | Star: 99 of 99 words recovered in order (100 %); the recogniser adds nothing in the interlude or credits. Median F0 123 Hz (IQR 113–148) against Part I's 117.6 Hz and the 115 Hz am_liam 0.8 reference. Durations match speed 0.8, not 0.9 or 1.0: "Now the river runs below it all night, nose to tail" is 3.54 s in the film against 3.73 / 3.08 / 2.83 s; "Each widening took a little more of the foot" is 2.76 s against 2.81 / 2.28 / 2.19 s. The credits name am_liam for "The Meteorite Vulture, before it fell". |
| 2 | Listeners react | not applicable | One speaker, no two-shot. |
| 3 | Eelman shares the frame | not applicable | |
| 4 | 1924 records sound like records | **unverified** | The credits cite *Georgia Railroad* (Columbia 1924, LoC Jukebox) "a few bars, far off, when the road first carries traffic". At 39.3–41.5 s (scene 10.7–12.9) there are faint note-shaped partials at about 500–800 Hz and 1.2–2 kHz under the traffic hiss. The hiss is broadband, so I cannot tell from the spectrum whether there is a record surface, nor whether the tune is recognisable. |
| 5 | True peak ≤ −1.0 dBTP, −17 ± 2 LUFS | **met** | −17.8 LUFS, LRA 13.6, true peak −3.4 dBTP. Scene −20.1 LUFS. By passage: run-up −15.6, river −15.3, interlude −26.5, credits −17.1. The Cyberiad bar film measures −16.5 LUFS (true peak +0.2). |
| 6 | Named things wholly in frame | **met, with one miss** | "this hill" (13.6), "red clay … a path for feet" (15.1–18.6), "the foot" (62–65, the bank section), "the top" (66.3, the crest close-up with 997), and the three lines (68.9–74.1, each highlighted) are all in frame. **Miss:** "Then men came, with a chain and a glass" (20.4–22.9) plays over a blank sheet with a level, a rod and a transit. No men and no chain are visible. |
| 7 | No engraver signature | **not met** | Cursive lettering in the Doré plate behind the instruments, 20.3–28.6 s: bottom right (x ≈ 850–955, y ≈ 460–525, partly behind the transit's tripod), reading as "Huy…" at 4×; bottom left (x ≈ 0–120) a second script fragment. At 1× they read as scribble, at 3× as a signature. No maker's name is visible on the instruments or the vehicles at 3×. |
| 8 | Ashton's real look | **met** for this part | The star is grey-green (the credits' "the star's patina"). The rest of the rule (faces in iron, the Superstructure) does not apply before the iron. |
| 9 | Under 45 MB | **met** | 18.6 MB. |

## 1 · Storytelling

**The shape, in order:**
- card PROLOGUE · THE FOUND EARTHWORK · 1845 – 1984 on the emblem plate, 0–6;
- the sky, the star and the rise from afar, 6–15; the rise close, with the dotted path, 15–20.3;
- the blank sheet on a dark ground between a level, a rod and a transit, 20.3–26; the push into the sheet, 26–28.6;
- the held scene, 28.625–58.625;
- the river, 58.6–93.4:
  - the section plate "Fig. 2", 58.6–62;
  - the bank close, 62–66;
  - the crest close-up, 66–68.9;
  - the plan with the three lines, 68.9–75.8;
  - the bank and the river, 75.8–81;
  - the section, 81–85.5;
  - the last hold, 85.5–93.4;
- the interlude (1904 Westinghouse Works, then the section under a counter THE KINGDOM 1985 → 1989), 93.4–107.6;
- card I · ADAM · 1989, 107.6–114.4;
- credits, 114.4–132.4.

**A stranger can follow it with the sound off.** It does what the bible asks: one hill, one road, one law, told in survey graphics. The caption strip prints the ekphrasis through the scene and the narration outside it (too small to read at 480×270, which suits small print on a panel edge).

**The law, as the brief states it, is legible:**
- **The road takes the foot.** The road band's top edge climbs from y ≈ 455 (scene 12.5) to 443 (16.5), 428 (20.5) and 403 (24.5) at 960 px. Cut-bank teeth appear along it from the third widening. At phone size the lowest ring's bottom arc is visibly truncated at scene 20.5. The second ring's truncation at 24.5 is a flattening a few pixels deep. It can be seen only if you are looking for it (`03_phone_cut_rings_2x.jpg`).
- **Never the top.** The 997 and its dot do not move through the whole scene, nor through the section shots (59–93), where 997 sits over the crest. "Never the top" is spoken on a 2 s still close-up of the crest (66.0–68.0). That is the right place for stillness.
- **The river begins and grows.** One carriage at scene 10.0, then pairs, then wagons and early motor cars, then a stream of about 15 vehicles across the frame by scene 22. The road is drawn as Doré's engraved sea (credited to *The Rime of the Ancient Mariner*), with the vehicles on it: the road *is* the Mechanical River. That is the series motif made literal, and it is the best hybrid in the film.
- **The hill becomes a lot.** A ruled dash-dot line is drawn by the pen across the sheet from lower left to upper right (scene 25.0–26.0), with ringed monuments at its stakes.

**Where the reading weakens:**
- **The cut is occlusion.** In plan, the road is a straight band that rises and covers the bottom of the drawing. Nothing between the ring and the road shows a bank. The red clay that makes the cut a wound exists only in the section plate after the scene. So the scene's own claim, that the road "bites into the foot", is told by the caption and the teeth more than by the drawing.
- **The vehicles shrink as the road widens.** Median vehicle height in the road band is 43 px after the second widening, 49 px after the third and 29 px after the fourth (960 px frame). "More" partly reads as "smaller". The fourth-era stream also rides only along the bottom of the band, leaving the widened upper part of the road empty.
- **The run-up is three stills with a voice.** Moving pixels are 0.04–0.06 % per second from 6 to 15 s and 0.00 % from 16 to 20 and from 21 to 26. The longest still runs are 5.2 s (15.04) and 5.7 s (20.29). Against this, Part I's critic flagged a 0.10 % window. The brief's "the star looks down. The pen finds the rise" is not staged: the star is absent from the sheet passage, and the pen appears only once the scene starts.
- **The river passage is narrated wall to wall.** See section 3.

## 2 · Character

There is one character, and it is barely on screen: the star.
- **As a figure.** It is a grey-green compass rose in the night sky (6–20, 58–66, 75–93). On the sheet it becomes the map's black north rose, in the same top-left position. That is a good, quiet hybrid: the witness is the sheet's orientation.
- **What it lacks.** It never twinkles, turns or reacts on its lines. In Part I the star at least sparkled. Its interest is in the writing:
  - "Before the iron. Before the road. I was already watching this hill." (8.6)
  - "Never the top." (66.3)
  - "Something will be built on it. I will watch, from up here." (84.0–89.8), the bridge to Part I's "Before I fell, I was a star".

The real performers are the pen, which draws each ring on its pen-scratch and finds the crest, the road and the vehicles. The pen is good: it is an engraved hand-tool, seen at work, and each ring is drawn on its own sound. In the Cyberiad sense, the machine here is the road, and it does exactly what it was built to do. The film does not dramatise anyone noticing, and the brief does not ask it to.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**The narrator.**
- **Count.** Sparse: nine lines and 99 words in 132 s, against the brief's "about a dozen" and Part I's 17 lines and 168 words.
- **Clarity.** Every line clears the bed by 7–14 dB, except the tail "it." at 74.1–74.7 (4.2 dB).
- **Density by passage.** Speech fills 58 % of the run-up (13.1 of 22.6 s) and 65 % of the river passage (22.0 of 33.9 s, 58.6–92.5). The river passage's longest silences are 3.5 s (58.6–62.1, the section's first look) and 3.6 s (89.8–93.4, the last hold). Between lines the gaps are 1.2–1.6 s.
- **What the lines do.**
  - Two name the frame: "A rise of red clay. Beside it, a path for feet" (15.1, over the red rise and dotted path, with the caption printing the same words) and "Then men came, with a chain and a glass" (over neither).
  - Two restate the scene just seen: "Each widening took a little more of the foot. / Never the top." That is one statement of the law, not three as in Part I, and the second line is the film's best.
  - "Now the river runs below it all night" plays over a grey day frame (luma 133).
- **Against the bar.** The Edifiction film I sampled is narrated almost continuously too (about 85 % of its first 150 s), so density alone is not a fault. But its every line advances a story with a joke in it. Here the brief's own picture ("the river at full flow, nose to tail, its hum steady") never gets the floor.

**The scene follows the score.**
- **The pen.** Six noise strokes at 29.6–34.4, one per ring.
- **The crest and the trail.** A tick at the crest (34.4), then near-silence to the first blow (35.1–37.6).
- **The widenings.** Four broadband blows at 37.6, 41.6, 45.6 and 49.6. The first has a pick's ring at about 1.2 and 3 kHz; the later ones have lower partials at about 400 Hz and 1.1 kHz, like a tamper or hammer. None is an explosion.
- **The staking.** A blow at 54.6.
- **The traffic.** It is a continuous broadband hiss with a low hum that grows. I cannot see discrete swells at four a second, which suits "nose to tail".

My spectrogram agrees with K5 in `invariants.json` (blows at ±10 ms; hum −31.7 → −21.2 dB). The scene's integrated loudness is −20.1 LUFS, quieter than the passages around it (−15.6 and −15.3), so the held scene drops back in the mix. That is defensible for a drawing scene.

**Elsewhere.**
- **The interlude.** Eight regular hammer strokes about 1.4 s apart, with partials at about 470 Hz and 1.1 kHz, at −26.5 LUFS. I did not test their sync to the steam hammer on screen.
- **Card I.** A chord at 113–120.
- **The credits.** The traffic bed at −17.1 LUFS.

## 4 · The Ernst language

**Where it is real collage, with friction:**
- **The bank as anatomy.** The red-clay bank is Gray's 1860 section of the skin, tinted clay-red. Its hair shafts rise into the hill section as stakes or roots, lettered "b. the cut", "c. the red clay" by the plate's own key. The land as a dissection plate is exactly the prompt's hybrid, and the textbook figure caption ("Fig. 2. The foot of the rise, cut. a. the turf b. the cut c. the red clay d. the road e. the lot line, staked") makes the plate's authority part of the joke.
- **The road as the sea.** Doré's Ancient Mariner sea is the road, and Hiscox's 1900 runabouts and Ware's 1875 coach sail on it. The river crosses from engraving to engraving in changing vehicles: carriage, wagon, motor car. That is the prompt's third proof demand.
- **The line repeats in changed function, and the film shows it.** Contour, road edge, lot line, each turning red on its own words (69.5, 71.6, 73.6; `05_phone_three_lines_69.5_71.6_73.6.jpg`).
- **The instruments.** Gurley's 1884 level, rod and transit stand round a blank sheet like witnesses round a table.

**Where it is ornament or an unintended seam:**
- **The bank is mirror-tiled.** In the bank close-up at 63 s, the Gray section repeats as mirror images joined at x = 235, 525 and 815. The correlation between each 40 px strip and its mirror across the join is 0.92–0.96. On screen it reads as a Rorschach wallpaper with three vertical seams (`06_film63_bank_mirror_seam_3x.jpg`). Nothing marks it as deliberate.
- **The rise in the run-up is the builder's fill.** At 6–20 s it is a smooth bell curve filled with evenly spaced vertical red stripes on a Doré sky. The film's first image of the red clay is therefore the least engraved thing in it, and the anatomical clay of 59 s would serve better.
- **Script lettering in the Doré plate** behind the instruments (rule 7).

## 5 · The held scene (scene t; film = t + 28.625)

Each beat can be read at 480×270 (`02_phone480_scene_beats.jpg`), except where noted:
- **1.0–5.0:** the pen draws six rings, outside in. Each ring takes its hachures and its number (976 … 996).
- **5.8:** a dot, and 997.
- **6.5:** a dotted double trail along the bottom.
- **9.0:** blow 1. The trail becomes a sea-band road.
- **10.0:** the first carriage, left to right.
- **13.0:** blow 2, wider. Wagons.
- **17.0:** blow 3. Early motor cars. The lowest ring's bottom arc goes under the road, and cut-bank teeth appear. This is readable at phone size.
- **21.0:** blow 4. The second ring is flattened at its bottom (**weak at phone size**). The vehicles shrink to about 60 % of their height and run nose to tail along the bottom of the band.
- **25.0–26.0:** the pen rules the lot line across the hill and sets its monuments.
- **29.75:** unchanged 997.

`invariants.json` reports K1–K5 all ok on frames 687–1406 (lowest ring keeps 0.742, second 0.895, upper rings 0.0 change, crest drift 0.0, cars 0.5/1/2/4 a second). What I see and measure agrees. The scene is bright (mean luma 201/255, against Part I's 58 and the pilot's 136), which makes it the most phone-legible held scene in the series so far.

## 6 · The world and rights

- **The survey numbers are the film's own:**
  - the sheet is "SURVEY OF A RISE / beside a trail", with no place, owner, road name or year on it;
  - the scale is in feet, the contours every four;
  - the credits say: "The hill, the trail, the road, the survey and its numbers are this film's own: no real plat or place is shown."
- **No real plat is copied.** The rings are regular nested ellipses with conventional hachures. Nothing in the drawing looks traced from a map.
- **Nothing passes as Druid Hill, Atlanta or Ashton.** No place is named on screen outside the credits. The end card reads "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia … This film is a proposal for an adaptation: it is not his work, it does not show his sculptures, and it is not endorsed by him." Ashton does not appear.
- **The archive is labelled with its own place and year:** "ARCHIVE FILM / 1904 / WESTINGHOUSE WORKS, PITTSBURGH" under each shot. The credits give "Welding the Big Ring · Steam Hammer", G. W. Bitzer for American Mutoscope & Biograph, 1904.
- **Engraver signatures:** see rule 7. **Maker names:** none visible on the Gurley instruments or the vehicles at 3×.
- **Two rhetorical oddities (not rights issues).**
  - **The interlude repeats Part I's footage.** Part I's critic describes its interlude as the same 1904 Westinghouse subjects ("casting, steam hammer and ring welding"). Here the interlude is Westinghouse ring welding and a steam hammer, so two consecutive films bridge with the same works. The brief also asks for roadwork, and there is none.
  - **The counter jumps ahead.** It reads "THE KINGDOM 1985" over the bare hill, four years before the Kingdom's ESTB 1989.

## 7 · Against the pilot, Part I and the Cyberiad bar

**Stronger than both:**
- the clearest law in the series so far: one image (the 997 that never moves) holds it;
- the brightest, most phone-legible held scene;
- the motif of the line shown, not just said;
- a narrator who keeps to nine lines and the right voice.

**Weaker than both:**
- no performer with a body;
- a run-up of three still images;
- a star who does not act.

The pilot's double act and Part I's iron men at least stand in the frame. Here the only gesture is the pen's.

**Against the Cyberiad.** The Edifiction film I sampled changes set and shot every few seconds. Its figures point, carry and gesture, and its narrator's every sentence turns the story. This Prologue is a diagram film: three compositions (sky, plan, section) recycled for 132 s. As a prologue to a series that is defensible, and as diagram it is handsome and exact. But its collage friction (skin as clay, sea as road) arrives only after the scene, and its opening 20 s give a stranger no reason to lean in.

## Strengths to preserve

- The survey sheet as stage: the cartouche, scale bar, north rose, hachures and contour ladder 976–996 with the 997 spot height.
- The pen drawing each ring on its own scratch (scene 1.0–5.0).
- The four blows, each a pick or tamper, never an explosion, and the cut-bank teeth.
- The road as Doré's sea, with the vehicles changing era on it.
- The 997 that never moves, and "Never the top" on the still crest close-up (66.0–68.0).
- "Fig. 2. The foot of the rise, cut", with the key a–e and Gray's skin as the red-clay bank.
- The three lines turning red on their words (69.5, 71.6, 73.6).
- The star as the map's north rose.
- "Before the iron. Before the road. I was already watching this hill" and "Something will be built on it. I will watch, from up here."
- The rights line in the credits, and the archive labels.

## Largest gap

The scene says the road bites into the foot of the hill, but in plan the road only rises over the bottom of the drawing: the red wound appears only after the scene, in the section. Around that scene, the film opens on 20 s of stills and closes its river passage under continuous talk.

## Repairs (each falsifiable)

1. **The cut is red, in plan, at phone size.**
   - **Problem:** at scene 20.5 and 24.5 the cut rings simply pass under the road band. Ring 2's cut is a few pixels deep at 480×270.
   - **Accept if,** in 480×270 frames at scene 20.5 and 24.5 (49.125 and 53.125 s):
     - a clay-red region (hue within ±15° of the bank at 63 s) lies between the road edge and the cut end of ring 1 (and at 24.5 also ring 2);
     - that region is at least 3 px tall at 480 wide;
     - its area at 24.5 is at least 1.5× its area at 20.5;
     - K2 still passes (lowest ring ≤ 0.90, second ≤ 0.97, rings 3–6 ≤ 5 %) and the 997 does not move.
2. **The river does not shrink as it grows.**
   - **Problem:** median vehicle height is 49 px after the third widening and 29 px after the fourth (960 px frame).
   - **Accept if:**
     - the fourth era's median vehicle height (scene 22–26) is at least 80 % of the third era's (scene 18–21);
     - in the fourth era, vehicles occupy at least two rows or the upper half of the road band, so the widened road carries the traffic;
     - K3 still passes (rates 0.5/1/2/4, left to right ≥ 0.9).
3. **The run-up moves, and its named things are there.**
   - **Problem:** 6–26 s is 0.00–0.06 % moving except at the two transitions. The star never moves. "Men … a chain" are not in frame.
   - **Accept if:**
     - every 4 s window in 6.0–26.0 s has at least 0.3 % moving pixels (240×135, threshold 12, caption excluded);
     - the star's box reaches at least 1 % moving pixels during each of its three opening lines;
     - the star is in frame over the sheet in 20.3–28.6 (the brief's "the star looks down");
     - a chain is wholly in frame during "with a chain and a glass" (20.4–22.9), or the line is rewritten to name only what is shown.
4. **Let the river run.**
   - **Problem:** narrator speech fills 65 % of 58.6–92.5 s; the longest narration-free stretch with the river in frame is 3.5 s.
   - **Accept if,** by faster-whisper on the final mix:
     - star speech is at most 50 % of 58.6–92.5 s;
     - there is at least one narration-free stretch of 6 s or more with the nose-to-tail river in frame and its hum at least 3 dB over the scene's pre-traffic quiet;
     - "all night" either plays over a night frame (mean luma ≤ 90 in 76–80 s) or is cut;
     - "Never the top" and the three-lines line are kept, each on its picture;
     - the star still has at most 12 lines, recall stays at least 90 %, and median F0 stays within ±10 Hz of 115 Hz.
   - **Suggested cut:** "A rise of red clay. Beside it, a path for feet" names the frame.
5. **No engraver's signature.**
   - **Accept if** no cursive lettering is legible at 3× in the bottom 70 px of any frame in 20.3–28.6 s. It is now at x ≈ 850–955 ("Huy…") and x ≈ 0–120, `08_film21_script_lettering_4x.jpg`.
   - **Or** the signature is used on purpose as a seam and named in the method.
6. **The bank's mirror seams.**
   - **Accept if,** in the bank shots (58.6–90 s), no vertical join has a mirror correlation of 0.8 or more between the 40 px strips either side of it (now 0.96 at x = 525, 0.92 at 235 and 0.79 at 815 in the 63 s frame).
   - **Or** the mirroring is made a deliberate, regular seam (for example every lot width, aligned with the stakes) and named in the method.
7. **The run-up's rise is engraved.**
   - **Accept if** the red rise at 6–20 s carries an engraved texture (the Gray section or engraved hachure) whose horizontal autocorrelation has no peak above 0.5 at any lag of 3–20 px. The even vertical stripes now fail that test by eye at 3×.
8. **An interlude of its own.**
   - **Accept if** the interlude (93.4–107.6 s) contains:
     - at least one labelled public-domain shot of road building or roadwork, with its own place and year;
     - no shot that also appears in Part I's interlude (no frame pair with SSIM of 0.9 or more).
   - **And** the counter does not call the hill "THE KINGDOM" before 1989, or does so on purpose with a reason in the method.
   - Keep the labels as they are.
9. **The road theme is the record.**
   - **Accept if,** in 38.6–42 s, the *Georgia Railroad* bars show the record's broadband surface floor and strum onsets in a gap at least 6 dB clear of the traffic hiss (for example by ducking the hiss for those bars).
   - **Or** a hearing listener confirms in writing that the bars are audible and recognisable.
