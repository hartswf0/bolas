# Kingdom III pilot · SCION 03 · critic round 1 · REFERENCE STRONGER

The held scene is much better than the Ernst film the earlier critic reviewed. Seven of that critic's twelve repairs are met and three more are partly met. The souls and the Eelman are now Ashton's eels, made as true Ernst hybrids. The pilot around the scene does not reach the bar it was set: the user's Sixth Sally. The double act is two still cut-outs reading lines over long frozen tableaux; the Vulture never moves at all. The rites cannot be read from the picture. Number 13 changes place and colour between passages. The scar is invisible at the moment the dialogue names it. The interlude neither sets up Part IV nor keeps clear of passing off its footage. The mix sits 11.6 LU below the Cyberiad films.

**What I looked at.** I read `part-3/BRIEF.md` (Amendment 1 included), `ernst/prompt.md` (the inputs block and sections 1, 2, 4 and 5), `SERIES.md`, `CYBERIAD.md`, `REFERENCE.md`, `two-holes/EKPHRASIS.txt`, `two-holes/BRIEF.md`, `ernst/invariants.json`, `ernst/narration.txt`, `ernst/stills/contact.jpg` and the earlier critic's `two-holes/s03-ernst/reviews/round1.md`. I did not open method.md, sources.json, speech.json, build/ or timing/. With ffmpeg I extracted the following from `film.mp4` (5641 frames, 960×540, 24 fps, 235.04 s, 45.2 MB): contact sheets of one frame every 2 s; a 4 fps sheet of the whole scene (101.17–131.17 s); full-resolution frames at about 45 times; 3× and 4× crops of the emblem, the burden, the cars, the souls, Number 13, the stitches, the scar and the textures; 12 and 24 fps strips of the Saw, Number 13 and the stitching; phone-size (480×270) frames at 9.4, 11.0, 12.0, 16.0, 20.0, 21.0, 22.5 and 26.5 s of scene time and at 188.5 s. Numerically, I computed a per-second moving-pixel measure over the whole film and inside the two characters' boxes; a log-frequency spectrogram, RMS and EBU R128 loudness of the whole film; and spectral-flux onsets in the scene. **I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU) myself on the film's audio, decoded with ffmpeg to 16 kHz mono float32. I judged music and sound only from spectra and levels. For comparison I pulled 1-in-4 s sheets of `sixth-sally.mp4` (386 s), ran the same recogniser on it, and measured its loudness and cutting rate. I did not re-run the PAE-10 Meter, because I have no label masks. For I1–I4 I rely on `invariants.json` (all_ok true, 720 frames, 0 skipped) and on what I can see. Times below are film seconds unless marked "scene", which means seconds from 101.1667 s.

## 1 · Storytelling

**The shape is all there, in order.** Card 0–6.8 s; dawn with the double act 6.8–28 s; the three machines 28–51 s; the premise 51.5–82 s; the rites 82–101 s; the scene 101.17–131.17 s; the aftermath 131.2–157 s; Number 13's departure 157–176 s; the night scar 176–201 s; the interlude 201–218 s; card IV 218–224 s; credits 224–235 s. A stranger can follow the line of the argument, because the dialogue states it.

**The premise lands. It is the best-told minute.** At 67.6 s the Eelman says "Twelve souls. Twelve hooks. Twelve strokes of the saw". While the Vulture answers "I count thirteen cars" (71.6 s), numbers 1 to 13 appear over the cars, right to left, from about 70 to 74 s. The 13 is in rust red over a car whose soul is rust red (3× crop at 76 s). "The machine counts twelve. A machine does exactly what it was built to do. / That is what worries me" (74.2–80.9 s). This is told and shown at once, and it sets up the scene cleanly.

**Most of the rest is explained, not shown, over still pictures.**
- **The dawn (6.8–28 s) is one held shot for 21 s.** The moving-pixel fraction stays at 0.2–0.3 % except when the Eelman wiggles on his own lines (15–17 s and 21–23 s).
- **The machines (28–51 s) are shown one at a time on an empty sky, and the Eelman reads their forms aloud.** "The Sky Saw. A blade on a pole" over a blade on a pole (29.5 s). "A derrick with a tank on top" over a derrick with a tank (36.8 s). "A needle on a mast" over a needle on a mast (46.1 s). Each machine does demonstrate itself, and that part is good: the Saw spins and opens a small torn test hole at 30–36 s, an eel soul climbs inside the derrick at 39–44 s, and the Stitcher stitches a little square at 47–50 s.
- **The premise (51.5–82 s) is one held wide shot for 30 s.** The only events are the Vulture changing pole at 57 s and the numbers at 70–74 s.
- **The aftermath (131.2–157 s) is one held two-shot for 26 s.**
- **The night (177–201 s) is one held shot for 24 s.** The moving-pixel fraction is 0.00–0.02 % except for Eelman wiggles at 179, 186 and 192 s.
- **After Number 13's car leaves frame at about 163.5 s, the empty river is frozen for 11 s (165–176 s)** while three lines are spoken over it.

Overall the pilot's mean shot lasts 11.8 s, against 5.0 s in the Sixth Sally (same cut detector).

**The rites (82–101 s) cannot be read from the picture.** "First, the Bearing of the Burden" (83.3 s): a rectangle of photographic halftone, a coil-winding rack (3× crop at 90 s), comes down on two wires at 86–87 s. It then hangs over the horizon while the cars pan beneath it. It never touches a car. "The Consecration of Commuters" (90.3 s): ruled rays fan down over the cars at 92–96 s, and nothing in the cars changes. The Vulture's jokes ("They were already carrying it", "Nobody asked them") are good, but a stranger cannot say what was laid on whom.

**Number 13's thread breaks continuity.**
- **Premise (76 s):** car 13 is the leftmost car, with a rust-red soul.
- **Scene (113.17 s, scene 12.0):** the one car that keeps its soul is the rightmost car, and its soul is black.
- **Scene (119.2–126 s):** Number 13 is a large grey engraved eel with a black profile head.
- **Departure (157–164 s):** he is a rust-red blob in a car, trailing a broken line.

The broken line trailing from his car (crop at 160.5 s) is a fine image, and "He swallowed the hook, and he broke the line" (163.2 s) lands just as the car leaves frame. But a stranger has to work out that the left car, the right car, the eel and the red blob are one character.

**"He" means two people.** At 21–26 s and 191.8 s, "he" is the maker. At 150.0 s ("It did. And so did he") and 163.7 s, "he" is Number 13. The aftermath's punchline, "Built to do what? / To go home" (152.6–155.7 s), depends on the viewer making that switch with nothing on screen to help.

**The scar is invisible when it is named.** "Sewn shut. The sky keeps its scars" (187.65 s) plays over the night shot. There, the five-stitch square at the top (x ≈ 600–680, y ≈ 8–70) is dark on dark. In a 3× crop at 188.5 s it is barely there, and at 480×270 it is not there at all. The motif's last term (torn, then square, then sewn, then scar) is visible only in the daytime departure shot (157–176 s), where nobody mentions it.

**The interlude (201–218 s) carries time but not story.** It shows Market Street, San Francisco 1906 (201–205 s), Westinghouse generators (205–209 s), the coil-winding women (209–213 s) and a machine aisle (213–218 s), each over a large year from 1997 to 2002. Nothing in it is a citadel, a broadcast or a second hole. The only bridge to Part IV is one band-limited line, "Central's never busy. Always on the line" (212.0 s), from a voice we have never met.

## 2 · Character

**The Vulture is a voice, not a performer.** I measured moving pixels inside its box during its lines: 0.02 % at dawn (7–27 s), 0.04 % in the premise (57–81 s), 0.03 % in the aftermath (132–156 s) and 0.003 % at night (177–200 s). A 2 fps strip from 10 to 26 s shows 32 identical frames: no head turn, no beak, no breath. Its writing is the best thing in the film's dialogue. "The sky has done nothing to him" (33.4 s), "Drilling for souls" (42.5 s), "They were already carrying it" (87.5 s) and "I saw thirteen" (136.2 s) are dry and skeptical, exactly as the brief asks. Its changes of pole between cuts (x ≈ 100 at dawn, about 300 in the premise, the far left in the aftermath and at night) follow SERIES.md, and that is a good touch. But "attention, intention, gesture, resistance, changed state" happens nowhere in its body.

**The Eelman moves only by wiggling while he speaks.** His tail undulates (3.3 % moving pixels in his box at dawn; 4 fps strip 13–25 s). His head never turns and has no mouth. As written he is a tour guide: three of his eight pre-scene lines read out forms we can see. His "Exactly!" tic (56.0 s, 61.4 s), echoed by the Vulture's "Exactly how much?" (65.5 s), is a real verbal motif and should stay. His arc is small. He goes from "The thirteenth was a fault. A loose part" (138.6 s) to "Built to do what?" (152.6 s) and ends cheerfully: "Tomorrow he will build a bigger machine" (191.8 s). None of what SERIES.md gives him (wants to pierce into a mind, refuses to be owned) appears.

**Compared with Trurl and Klapaucius.** In the Sixth Sally the quarrel is a real disagreement about knowledge, and it drives a decision. Klapaucius at 18–31 s: "Would the drawing prove that it exists? Your shroud is a cosmic dump"; then "We will go there". The constructors also act: they make the demon and escape. Here the double act only comments. They are not on screen during the machines, the rites or the departure (28–51 s, 82–101 s, 157–176 s), and nothing they do changes anything.

**Number 13 is distinct, and good within the scene.** At scene 18.0–18.6 (119.2–119.8 s) he rises late from the right-hand car as a larger, grey, natural-history eel, unlike the twelve's black silhouettes. He swims diagonally up and lies horizontal under the hook, head turned away (right) from the twelve, with the hook hanging from his head. He rocks through scene 19.5–24.4 (4 fps strip). Outside the scene he is a red dot.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**The recogniser passes the gate.** On the final film, faster-whisper small.en recovers content words in order, with a strict match (numerals normalised; the homophone "soles" counted as a miss):
- Vulture: 66 of 70 (94.3 %);
- Eelman: 85 of 89 (95.5 %);
- Dogmatizer: 5 of 5;
- all: 95.1 %.

It finds no speech during the scene (101.17–131.17 s), as the brief requires.

**Its misses fall on load-bearing words:**
- "**I saw thirteen**" at 136.2 s comes back as "I saw a third". This is the counter-line of the whole film.
- "**The Sky Saw**" at 29.5 s, the first naming of the first machine, comes back as "This guy saw".
- "**Sewn shut**" at 187.65 s comes back as "The zone shut".
- "a soul" at 15.06 s comes back as "is sold", and "nose to tail" at 10.2 s as "knows to tail".

Three of these five are in the noisiest passages (see the mix).

**The two voices are distinct, and each suits its role.** Credits name am_onyx for the Vulture, am_puck for the Eelman and am_michael for the Dogmatizer. Measured median F0 is about 112 Hz for the Vulture and 140 Hz for the Eelman. Rate from word timings is 2.05 words/s for the Vulture against 3.53 for the Eelman. Slow and low against quick and bright, as cast. A gliding partial does sit under the Eelman's first line (about 14.6–16.6 s). Note that `CYBERIAD.md` gives am_onyx as Pugg's voice. A viewer of the user's cinema will hear the Sixth Sally's pirate in the Vulture.

**The turn-taking is metronomic.** Pauses between turns have a median of 1.00 s and an interquartile range of 0.84–1.22 s, against 0.62 s (0.44–0.98) in the Sixth Sally. No line interrupts or overlaps another. Together with the still picture, this reads as alternating recitation.

**The mix is quiet, and the bed is too high.**
- **Integrated loudness** is −28.4 LUFS (LRA 12.1 LU); the Sixth Sally measures −16.8 LUFS. In the user's cinema this film would play about 11.6 LU quieter than its neighbours.
- **At dawn the river hiss sits above the voices.** It is a broadband bed up to 8 kHz, at −31.2 dB RMS in the gap at 7.5–9.6 s. The speech under it estimates at about −35.9 dB, roughly 4.7 dB below the bed.
- **In the premise and the rites the bed ducks** (−40 and −35 dB in gaps), and those lines come back word for word.
- **The one near-full-scale peak** is −0.1 dBFS at 125.57 s (stitch five and the line falling), a single sample.

**The 1924 music lands where claimed, but only once each.**
- **157–176 s:** a monophonic, scooping, vibrato line at about 700–900 Hz, with harmonics, enters at about 158.3 s under the departure and runs to about 175 s. Its shape fits a filtered fiddle. Whether it is a recognisable *John Henry* I cannot judge without hearing; no guitar strums or surface-noise band show, so it has been filtered hard.
- **201–218 s:** a dense, band-limited (about 300–3000 Hz) ensemble with surface noise, consistent with an acoustic 1924 recording, presumably *Georgia Railroad*.
- **225–235 s:** a fiddle line again under the credits.
- **Missing:** nothing of either recording appears under the river at dawn (6.8–28 s is hiss and speech only), at Number 13's rise (119.2 s) or at "I saw thirteen" (136.2 s).

Used once each, these are cues, not leitmotifs.

**The sound is made from the score.**
- **In the scene,** strokes, stitches, the hook's ratchet and the empty slot all sit on their events (section 5).
- **Before the scene,** cues sit on picture events: a chime on the card at 0.7 s, a click train as the burden comes down (about 86.5–87.5 s), and tones on the stitch demo (about 45–47 s).
- **Apart from those cues,** the first 100 s are hiss and voices, with no music.

## 4 · The Ernst language

**The hybrids are now real Ernst nouns, and they are Ashton's forms.**
- **The Eelman** (15 s, 145 s) is a Lavater silhouette head with a white cut eye, joined to a Yarrell eel. He wears a hatched cone hat and hangs on two wires, like the sanctuary ceiling eels.
- **The souls** (3× crop at scene 12.0) are Lavater profile heads on ring hooks over eel bodies. There are at least four different heads, facing both ways, and two body kinds: black wavy silhouettes in the upper row and engraved eel bodies in the lower.
- **The hill's stakes** carry small eels, with chains slung between them (3× crop at scene 5.0), close to REFERENCE.md's road-edge fence and hung eels.
- **At night** the Eelman and the Vulture throw offset doubled shadows (190 s), as REFERENCE.md describes Ashton's cut figures doing.

All of this is the strongest work in the film.

**The motif repeats in changed function.** The hole is a torn test hole at 30–36 s, the torn Doré hole in the scene, the square switchboard cut at scene 13.5, a hole greyed by the lock at scene 15–24.4, the sewn square at scene 24.45, the scar by day at 157–176 s, and the torn hole glowing as "a conduit" at night (181 s). The tailoring chain still causes the next image: square, then line, then hook, then the Stitcher's cross-arm, then the stitches.

**The stage is still mostly the builder's own drawing.** The sky and hill are periodic horizontal ruling (3× crop at scene 5.0). The Saw's disc, the poles, the cars (clean hatched 1990s sedans), the strings, the hook, the mast, the stitches and the switchboard grid are drawn line. The found plates (Lavater, Yarrell, Henry's derrick, Singer's machine, Doré) are cut-outs set on that stage. By area at scene 16.0, found engraving is roughly the sea (about 15 %), the greyed hole (about 10 %) and a few percent of figures. The heron-necked sewing machine, which the earlier critic called the strongest Ernst moment, has been replaced by a drawn needle mast. That is truer to REFERENCE.md, but less a hybrid.

**The seams are deliberate, at least once.** The white torn rim of the Doré hole is kept. The photographic burden (86–100 s) is a different visual taxonomy pasted in as a hard rectangle, a good Ernst instinct, but it is unclear what it means (section 1).

**An unresolved collision.** At night the Vulture's head overlaps the left edge of the torn hole (177–200 s), so its beak sits inside the hole. If this is meant (the witness at the conduit), nothing marks it. If not, it is a composition accident in the film's last story image.

## 5 · The held scene

**Legibility, beat by beat (scene time, film time = +101.17):**
- **0–2.0:** the river holds still. Thirteen cars, each with a dark head.
- **2.0–8.6, the strokes:** clear. The Saw's pole swings the blade into the sky and back every 0.6 s (24 fps strip at 2.40–3.07). The torn hole grows, a soul leaves a car at each stroke, and several souls climb the Control Tower on the way up (2.5, 3.25, 5.0, 8.0).
- **8.6–10.2, the withheld stroke:** visible. The pole starts its swing at about 9.05 and holds part-way, tilted, until about 10.2 without striking (12 fps strip). At 480×270 the leaning pole reads at 9.4, and the one occupied car at the right end reads at 9.4, 11.0 and 12.0.
- **11.0, the unison:** it reads through the whole torn hole flashing pale (10.5–11.25). It barely reads in the souls, whose sway is a few pixels.
- **13.5, the square:** clear. The switchboard square appears at the top right. "Higher" passes narrowly (below).
- **14.5–16.0, line and lock:** clear. Strings fan from the Control Tower's top to the twelve, and the Doré light in the torn hole goes grey. That greying is a strong, simple way of showing the cost.
- **17.5–20.0, the hook:** it comes down the line, and its ratchet stops at 20.0 (flux 15.2× local median at 20.00).
- **18.0–18.6, Number 13:** clear and different (section 2).
- **21.5–24.4, the Stitcher:** the mast rises at 21.5–21.8 and its cross-arm reaches the square at about 21.96. Five bars close the square one by one, and at 24.45 empty sky with five stitches is left (6 fps strip).
- **24.45–25.0, the fall:** the line goes wavy and drops.
- **25.0–28.0, the return:** this misreads. The twelve spread only briefly (about 25.0–25.6). Then they **converge** on the top of the Control Tower (25.8–26.3), clump there, and pour down its side to the cars (26.5–27.3). The ekphrasis says they "drift apart, each back to its own swing". What we see is the twelve being gathered and drained. The Meter's "released" spread (6.40, against the score's 0.90) shows motion, not dispersion.
- **28.0–30.0, the end:** the torn hole stays and the cars move on.

**The caption strip carries the ekphrasis verbatim through the scene.** For example, "THERE IS NO THIRTEENTH STROKE; THE THIRTEENTH CAR KEEPS ITS SOUL" at scene 9.2–11.0. That is the Sixth Sally's convention, but in the scene it is the only verbal carrier. At 480×270 it is about 4 px tall and unreadable. The picture mostly does not need it, except at the release.

**The earlier critic's 12 repairs:**
1. **Withheld thirteenth visible: met.** The Saw stops short at 110.2–111.4 s (scene 9.05–10.2). The occupied rightmost car is visible at 480×270 at 113.17 s.
2. **Unison and drift in the souls: partly met.** The 2×6 grid is broken into two staggered, irregular rows (3× crop at 113.17 s). The sway is still about 3–8 px, under the 20 px asked, so the unison at 112.17 s reads only through the flash, and the drift apart at 113.4–114.4 s does not read.
3. **Twelve cloned figures: met.** At least four head profiles, two body kinds and mixed facing; no adjacent pair identical (3× crop at 113.17 s).
4. **Square higher: met, narrowly.** At 117.17 s the square spans y ≈ 8–72 and the torn hole's top is at y ≈ 80, so a line at y = 76 separates them. The square is offset far to the right, so "higher" is weak to the eye.
5. **Lock visibly wrong: met.** The torn hole greys at 116.2–125.6 s and restores at 125.6 s (stills at 113.17, 121.17 and 125.9 s).
6. **Thirteenth refuses: met.** Horizontal, head away from the twelve, not reaching (3× crop at 122.17 s). At 480×270 its lean differs from the twelve's at 120.67, 122.17 and 123.67 s.
7. **Control Tower acts: met.** Souls climb it at 103.7–109.2 s, strings issue from it at 116.2 s, and it is an engraved lattice derrick (Henry, 1873).
8. **Builder texture dominates: not met.** The sky and hill are still periodic ruling (3× crop at 106.17 s), and found engraving covers well under half the frame at 117.17 s.
9. **Found engravings act: partly met.** The found eels rise, swing and return. The derrick works as a conduit. The Singer machine does not move, and every machine action is done by drawn parts (pole, mast, cross-arm).
10. **The Saw's saint: met,** by following REFERENCE.md. The disc is the blade, and it strikes (103.17 s onward).
11. **Crossing a seam: met, narrowly.** Number 13 crosses the white surf edge between the sea plate and the ruled hill at about 119.3–119.5 s. The seam is not otherwise marked.
12. **Sound: partly met.**
   - At 112.17 s (scene 11.0): an onset 4.0× local median. Met.
   - At 119.23 s (scene 18.06): an onset 6.5× local median, off the 0.6 s grid. Met.
   - The empty slot at 110.37 s: 1.1× local median, so still empty. Kept.
   - The "voice on the line" at 115.7–125.6 s is still flat horizontal partials with no formant movement (zoomed spectrogram). Not met.

**Invariants.** `invariants.json` reports I1–I5 all ok on frames 2428–3147. My own flux check agrees on I5: strokes and stitches are strong, and 9.2 is 1.1× local median.

## 6 · The world, Druid Hill and rights

**The forms are close to REFERENCE.md:**
- the souls as eels with profile heads on hooks;
- the Eelman with a cut eye, a pointed cap, sideburns implied by the Lavater shade, and a barbed tail;
- the Sky Saw as a blade on a pole;
- the Control Tower as a lattice derrick with a tank and pointed cap;
- the Sky Stitcher as a needle mast with a cross-arm;
- the vulture on a pole;
- the chain fence and stakes;
- the doubled shadows at night;
- the emblem on the card (4× crop at 3 s: saw on a pole, derrick with tank, needle mast with cross-arm).

The Vulture is Yarrell's Egyptian vulture, which is neither mossy cast metal nor in any visible way "Meteorite". Faces in iron (stove doors, columns) do not appear, though the brief lists them; the Lavater shades do that work.

**Ashton is handled correctly in the credits.** The end card at 224–232 s separates his work from this proposal, credits the quoted marker phrases, and says it does not show his sculptures. He is never drawn or voiced. He is characterised by reference ("He is always finishing new machines", 24.4 s; "Tomorrow he will build a bigger machine", 191.8 s). That is a light, affectionate jab at a living artist's habits, and it belongs in what the series' approach to Ashton must clear with him.

**The interlude half passes off its footage.** The frames are honestly labelled (for example "ARCHIVE FILM · MARKET STREET, SAN FRANCISCO · 1906"). But each sits under a header reading "THE KINGDOM, MEANWHILE" over a large year from 1997 to 2002. Read at a glance, this says the footage is the Kingdom in 1997. The rule is that nothing outside may pass as Druid Hill.

**A small error in the credits.** The end card says "Druid Hill, Atlanta, Georgia". REFERENCE.md places it at a Decatur address in DeKalb County.

## 7 · As a pilot

**What a stranger learns:**
- **Recurring characters:** the two watchers on the hill.
- **The premise:** machines that do exactly what they are built for, and a thirteenth they did not count on.
- **The next part:** card IV names the Superstructure, and "a bigger machine" is promised (191.8 s).

**What they will not learn:**
- **What the Superstructure is.** It is "the other hole that broadcasts", and nothing between 201 and 218 s shows a broadcast or a second hole. The switchboard square from the scene, the obvious bridge, does not recur.
- **That the series is about a real place made by a real man.** Only the end card says so.
- **Whether Number 13 recurs.** He leaves and is not mentioned again.

The card system, the caption strip and the double act are visibly reusable. The leitmotifs, as used here once each, are not yet a system.

## 8 · Against the Sixth Sally

**Where the Sixth Sally is stronger:**
- **Staging.** It has shot and reverse shot: Pugg's face in close-up for his lines (1:16–1:44 and 2:12–2:28 in its contact sheets) and a two-shot for the constructors. The pilot has no close shot of a speaker.
- **Performance.** Trurl and Klapaucius gesture: they point, raise an arm and hand over the gold (0:20–0:36, 2:32–3:00). The Vulture never moves.
- **Escalation.** Its form enacts the story: the tape piles up over Pugg (5:04–6:16). The pilot's story beats are carried by the 30 s scene, while the 200 s around it are four still tableaux.
- **Character.** It has a third character with a will, whose lines are characterful and funny ("I am a pirate with a PhD", about 91–99 s). The pilot's antagonist, the machine and its Dogmatizer, has one line, in the interlude.
- **Rhythm and level.** Its mean shot lasts 5.0 s and the pilot's 11.8 s. Its integrated loudness is −16.8 LUFS and the pilot's −28.4.

**Where the pilot is stronger:**
- **Surface.** The collage is richer than the Sixth Sally's flat ink: the Eelman and the souls are genuine found hybrids.
- **The central scene.** It is tighter, and better scored in sound, than any 30 s of the Sixth Sally. The withheld stroke, the greyed hole, the ratchet's stop and the five stitches all land on their frames.
- **The Vulture's best lines.** They are as dry as Klapaucius's.

## Strengths to preserve

- The Eelman and the souls as Lavater-and-Yarrell hybrids on hooks (15 s, 113.17 s).
- The counting of 1 to 13 over the cars, in sync with "I count thirteen cars" (70–80 s).
- The Saw that stops short (110.2–111.4 s) and the silence at 110.37 s.
- The Doré light greying under the lock and returning (116.2–125.6 s).
- Number 13 horizontal and turned away under the waiting hook (119.5–125.6 s).
- The ratchet stopping at 121.17 s.
- The five stitches (123.17–125.57 s).
- The broken line trailing from Number 13's car (157–164 s).
- The doubled shadows at night (177–200 s).
- The Vulture's dry lines.
- The end card's separation of Ashton's work.

## Largest gap

The 200 s around the scene are a radio play over four still pictures. The Vulture never moves. The Eelman only wiggles and labels what we can see. The rites, Number 13's identity and the scar, which are the things the dialogue says, are not made visible when they are said.

## Repairs (each falsifiable)

1. **The Vulture does not act (10.2–26.2, 59–81, 136–155.7, 181–198.7 s).** Give it a head turn, a beak opening on its lines, and one change of posture on a turn of thought: at "I count thirteen cars" (71.6 s), at "I saw thirteen" (136.2 s) and at "To go home" (154.7 s). **Accept if** the moving-pixel fraction inside the Vulture's box (240×135 differencing, threshold 12) during each of its lines is at least 1 %, and stills 1 s apart on each of those three lines differ in head angle.
2. **Dead time and frozen tableaux (7–28, 51.5–82, 131.2–157, 165–176, 177–201 s).** **Accept if**, between 6.8 and 201 s, no stretch of 6 s or more has under 0.1 % moving pixels; the median shot in that span is at most 7 s; and at least one close shot of each speaker falls on a key line (71.6, 136.2, 154.7 s).
3. **The rites are unreadable (82–101 s).** Lay the burden on the commuters: the rack comes down onto the car roofs, and the cars sag or slow. In the consecration, the rays reach the souls in the cars and change them (lit, haloed). **Accept if** a still at 89 s shows the burden touching car roofs, and a still at 96 s shows the soul heads visibly changed from 85 s.
4. **Number 13 is not one character across passages (76, 113.17, 119.2–126, 157–164 s).** **Accept if** car 13 has the same position in the line at 76 s and at 113.17 s, and the same rust-red mark is on Number 13 in all three passages (stills at 76, 122 and 160 s).
5. **The scar is invisible when named (187.65 s).** **Accept if**, at 480×270, a frame at 188.5 s shows the five-stitch square with contrast at least that of the torn hole's rim (light the stitches, or move it lower and nearer).
6. **The interlude passes off its footage and does not set up Part IV (201–218 s).** Do not pair "THE KINGDOM, MEANWHILE" and a Kingdom year with footage of elsewhere; put the archive's own place and year as the large figure, or "ELSEWHERE". Show one image that bridges to the Superstructure: a telephone exchange, a broadcast mast, or the scene's switchboard square returning. **Accept if** no frame from 201 to 218 s pairs "Kingdom" with an archive frame, and at least one frame there repeats the switchboard grid of 114.7–125.6 s or shows a broadcast or telephone apparatus under the Dogmatizer's line.
7. **Key lines are misrecognised (15.06, 29.5, 136.2, 187.65 s).** **Accept if** faster-whisper small.en on the final audio returns "thirteen" or "13" at 136.2 s, "sky saw" at 29.5 s, "sewn" at 187.65 s and "soul" at 15.06 s. Duck the bed, pause before the key word, or rephrase.
8. **The mix is too quiet and the dawn bed too high.** **Accept if** integrated loudness is −17 ± 2 LUFS, and the bed under every line is at least 6 dB below the speech (measured gap-versus-line at 7.5–14 s and 163–171 s).
9. **The 1924 themes are cues, not leitmotifs (only 158–175 s and 201–218 s).** **Accept if** the same melodic contour as at 158–175 s also appears at Number 13's rise (about 119.2 s, keeping 110.37 s silent) or under "I saw thirteen" (136.2 s), and the *Georgia Railroad* band appears under the river at dawn (6.8–10 s). Check both by spectrogram.
10. **The release reads as gathering (126.9–128.5 s).** **Accept if** the twelve's horizontal spread at 126.5, 127.0 and 127.5 s is larger than at 125.0 s, and no frame between 125.6 and 128.2 s has eight or more souls overlapping the Control Tower.
11. **The sway is still too small for the unison and the drift (110.8–114.4 s, the earlier repair 2).** **Accept if**, at 480×270, frames at 111.17 and 113.67 s show mixed leans and 112.17 s shows all twelve leaning the same way, with a sway of at least 20 px at 960 wide.
12. **Builder texture dominates (the earlier repair 8).** **Accept if**, in a 3× crop at 106.17 s, neither sky nor hill shows periodic ruling, and found engraving covers more than half of the frame at 117.17 s.
13. **The voice on the line is a flat tone (115.7–125.6 s, the earlier repair 12).** **Accept if** the spectrogram there shows moving formant bands between 300 and 3000 Hz (for example, the *Royal Telephone* words, band-limited, at low level), while I5 still passes.
14. **The Eelman labels instead of arguing (29.5, 36.8, 46.1 s).** **Accept if** no Eelman line names a form that is on screen in the same shot ("a blade on a pole", "a derrick with a tank", "a needle on a mast"), and at least one Eelman line after the scene marks a changed state from "Exactly!" (56.0 s), with a body turn on it.
15. **"He" is ambiguous (150.0 and 163.7 s, against 21–26 and 191.8 s).** **Accept if** the lines at 150.0 and 163.7 s name Number 13 ("And so did Thirteen"), or the picture is on Number 13 when they are spoken.
