# Kingdom III pilot · SCION 03 · critic round 2 · PASS (narrow)

The repaired pilot now tells its story on screen. All fifteen round-1 repairs pass their own tests. Four pass only narrowly: 3 (the rites), 9 (the leitmotifs), 12 (the found ground) and, on its wide shots, 1 (the Vulture's acting). The premise is clear, and the turn lands: "built to do what? / to go home". Number 13 is one character from start to finish, in the rightmost car with a rust-red head. The scar can be seen when it is named. The interlude no longer passes off its footage, and it bridges to Part IV through a switchboard. The mix sits at the Cyberiad's level. The pilot does not beat the Sixth Sally on character. Its double act is staged as alternating portraits, and each figure moves only while it speaks. By measurement the Vulture's new voice is higher and more sing-song than the Eelman's, which inverts the casting. I cannot hear, so this needs a listener. The pass is narrow for these reasons.

**What I looked at.** I read `part-3/BRIEF.md` (with Amendment 1), `ernst/prompt.md` (the inputs block and sections 4–5), `SERIES.md`, `CYBERIAD.md`, `REFERENCE.md`, `two-holes/EKPHRASIS.txt`, `two-holes/BRIEF.md`, `ernst/invariants.json`, `ernst/narration.txt`, `ernst/stills/contact.jpg` and `reviews/round1.md`. I did not open method.md, repairs.json, sources.json, speech.json, build/ or timing/.

From `film.mp4` (5602 frames, 960×540, 24 fps, 233.42 s, 53.0 MB) I extracted, with ffmpeg:
- contact sheets of one frame every 2 s;
- a 4 fps sheet of the whole scene (97.875–127.875 s, frame 2349 onward, from `scene_start_frame`);
- a 12 fps strip of the souls at the unison;
- a 2 fps sheet of the rites and a 1 fps sheet of the departure and the interlude;
- about 70 full-resolution frames;
- 3× crops of the rites, the textures, the departure and the credits;
- head crops of the Vulture 1 s apart on its three key lines;
- phone-size (480×270) frames of the rites, the scar and twelve scene beats.

I also measured:
- per-frame moving pixels (240×135, threshold 12) over the whole film and inside each speaker's box on every line;
- cuts and shot lengths;
- turn gaps;
- EBU R128 loudness and true peak;
- speech-versus-gap levels at 50 ms;
- log-frequency spectrograms of the whole film, with zooms on the dawn, the scene, the aftermath, the departure, the interlude and the credits;
- F0 by YIN for each speaker.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU) myself on the film's audio, decoded with ffmpeg to 16 kHz mono float32. I judged music and sound only from spectra and levels. For the bar I pulled a 1-in-6 s sheet of `sixth-sally.mp4` (386 s) and measured its loudness and motion. Times are film seconds. "Scene" means seconds from 97.875 s.

## The 15 round-1 repairs, tested again

Round 1 was written against a 235.04 s cut whose scene began at 101.17 s. I moved each test to the matching event in this cut.

| # | repair | result | evidence (film s) |
|---|---|---|---|
| 1 | The Vulture acts | **met** (narrowly on wides) | In tight boxes, moving pixels during each of its 22 lines run 1.2–5.0 %. Close-ups run 2.5–5.0 %. The two wide-shot lines are the low ones: 9.8–14.5 at 1.23 % (median 0.88 %) and 47.6–51.4 at 1.29 %; with the pole in the box they fall to 0.80 % and 0.79 %. Head angle 1 s apart: 131.9 → 132.9, the head swings from facing right to facing left; 152.8 → 153.8, it flips and tilts up with the beak open. At 65.6 → 66.6 there is only a small tilt and the beak opens. |
| 2 | Dead time, frozen tableaux | **met** | Between 7 and 199 s, the lowest 6 s window averages 0.32 % (7.3–13.3). The longest run under 0.1 % is 1.25 s (170.96). The median shot is 3.33 s (47 shots, 7.0–199.4). "I count thirteen cars" (65.34), "I saw thirteen" (131.84) and "To go home" (152.76) each play on a Vulture close-up. |
| 3 | Rites unreadable | **met, narrowly** | The rack comes down at 81.5–83.0 and sits on the car roofs at 83.6–84.0, and the soul heads under it are pressed flat (3× crop). The consecration rays fan out at 88.5–92, with thin halo rings over the souls in the cars at 90.0–93.2. At 480×270 the haloes are rings a few pixels across. The burden is still a photograph of a coil-winding rack, so "burden" comes only from the words. |
| 4 | Number 13 one character | **met** | He is the rightmost car with a rust-red head throughout: under the rust-red "13" at 74.5, at scene 12.0 (109.875), as the rust-red-headed eel at 116.5–124.2, and as the rust-red head in the car that pulls away at 158–165. |
| 5 | Scar invisible when named | **met** | At 480×270, the insert at 181.0 and 183.0 makes the five stitched bars the brightest thing in frame, with the Vulture turned toward them on "It was sewn shut" (180.56). In the wide night shots (172.8, 194.0), however, the square is cut off by the top edge. |
| 6 | Interlude passes off footage | **met** | The archive frames carry their own year and place: "1906 MARKET STREET, SAN FRANCISCO" (199–203) and "1904 WESTINGHOUSE WORKS, PITTSBURGH" (203–209). "THE KINGDOM 1997…2002" appears only on the drawn switchboard (209.6–216), where lamps light row by row under "Central's never busy. Always on the line" (210.32). |
| 7 | Key words misrecognised | **met** | The recogniser returns "the sky saw" (28.16), "I saw 13" (131.84), "sewn shut" (180.56) and "has a soul" (15.20). Its only content-word miss in the film is "nose", heard as "knows" (12.96). |
| 8 | Mix too quiet, bed too high | **met** | Integrated loudness is −17.4 LUFS (LRA 12.8; the Sixth Sally measures −16.8). Speech sits 13.8 dB over the gaps at 7.5–14.5 and 15.5 dB over them at 158–171; every line clears 6 dB, the worst at 7.0 dB (56.66). **New fault:** true peak is **+0.7 dBTP** (sample peak −0.1 dBFS at 105.27 s, stroke 10). |
| 9 | 1924 themes only cues | **met, narrowly** | One melodic shape plays at 133.3–136.0, just after "I saw thirteen", and again at 158.3–161.0 under the departure: a held note near 700 Hz with a dip (134.4 / 159.2), a step to about 1050 Hz, then a rising arc (135.5 / 160.4). Its tail returns at 168.6–170. At dawn (7.0–9.5) there is only a thin line: notes near 400 and 800 Hz and a glide at 1.0–1.3 kHz (8.5–9.0). The dense band of *Georgia Railroad* (199–209) is not there. The *John Henry* phrase is a clean tone with no record-surface noise, unlike the 1924 record under the credits (222.5–233). I cannot tell whether it is still recognisable. |
| 10 | Release reads as gathering | **met** | The twelve spread out: x ≈ 190–540 px at 121.71 (scene 23.83); 40–620 at 123.21; 20–640 at 123.71; 0–650 at 124.21. At most two souls overlap the tower at any time in 122.33–124.93. They come down to their cars at 124.1–125.1. |
| 11 | Sway too small | **met** | At 108.875 (scene 11.0) all twelve lean the same way, readable at 480×270. At 107.875 and 110.375 the leans are mixed. Heads move about 20 px (at 960 wide) between 108.875 and 109.375. |
| 12 | Builder texture dominates | **met, narrowly** | The sky and the plain are now Doré plates: the credits at 229.5 say so, and the engravers' signatures "G. Doré" and "Quartley" show in the corners at 15.5, 19.5 and 25 s. At 3× (102.875) the sky's ruling is irregular. My vertical autocorrelation peak is 0.35–0.44, with no alignment between columns, so it is not machine-periodic. Plates cover well over half of the frame at scene 16.0. But the hill at 3× is a soft, blurred magnification, and horizontal ruling still sets the look of every shot. |
| 13 | Voice on the line a flat tone | **met** | The recogniser hears *The Royal Telephone* at 112.38–122.36: "Telephone to glory, oh what joy divine / I can feel the current moving on the line". It starts at scene 14.5 and ends at scene 24.4, with moving formant bands at about 400–2500 Hz. I5 still holds: the empty slot is 0.9× its local median and 0.016 of the median stroke. |
| 14 | Eelman labels forms | **met** | No Eelman line describes a form on screen. His machine lines are about function: "It opens the sky and lets the souls out", "Nothing is wasted". On "Then it was not exactly twelve" (155.12) his whole body flips to face right (155.2, 6 fps strip), away from the "Exactly!" of 51.75. |
| 15 | "He" ambiguous | **met** | The lines now read "And so did Number Thirteen" (147.82) and "Number Thirteen swallowed the hook" (161.38). Every "he" meaning the maker follows an explicit "the builder" (20.86, 191.73). |

**Whether the repairs read, not just pass.**
- **The souls' lean.** The lean leads the sway by a quarter step, so the twelve line up at the unison. On screen this reads as a school of eels swimming the same way for one beat, at the instant the torn hole flashes pale (108.6–109.1). It is not a visible cheat: an eel leans into its motion. But it is not tension either. Nothing gathers toward the moment, nothing reacts to it, and it is signalled twice (flash and lean) for about a quarter of a second. It reads as a click of coincidence, which is literally what the ekphrasis asks for, and no more.
- **The Vulture's head turns.** They are a hard mirror flip, a two-state cut-paper hinge with a visible collar seam. That suits cut steel, and the flips land on the right words: it turns away on "I saw thirteen" and lifts its head on "To go home". But its whole range is tilt, beak, flip. Every close-up is the same Yarrell plate in nearly the same framing, about fifteen times.
- **Repair 2's numbers.** They are passed mostly by cutting. 33 of the 48 cuts fall within 0.6 s before a line starts: the film cuts to whoever speaks. The listener is almost still: 0.54 % in the Eelman's box during the Vulture's line at 9.8–14.4, 0.60 % in the Vulture's during 20.9–24.2, 0.39 % during 128.8–131.0, 0.56 % in the Eelman's during 138.8–143.9. The figures act on their own lines and idle on the other's.
- **Repair 3.** It reads as weight on the cars. It does not yet read as a rite done to them.

## 1 · Storytelling

**The shape, in order:**
- card, 0–7;
- dawn with the double act, 7–28;
- the machines, each demonstrating itself (Saw 28–35, Tower 35.5–43, Stitcher 43.6–47.4), then all three in one wide shot, 47.4–51.6;
- the premise and the count, 51.6–79;
- the rites, 79.5–97.9;
- the scene, 97.875–127.875;
- the aftermath argument, 128–158;
- Number 13's departure, 158–170.6;
- night, the conduit and the scar, 170.6–199.4;
- the interlude, 199.4–216.4;
- card IV, 216.4–222.4;
- credits, 222.4–233.4.

**A stranger can follow it.**
- **The premise.** It is stated and shown at 62.24–79. The Eelman says "Twelve souls. Twelve hooks. Twelve strokes of the Saw". The Vulture answers "I count thirteen cars" on its close-up (65.34), and numbers 1 to 13 appear over the cars, the 13 in rust red over the rust-red head (68–75).
- **The turn.** It is a real joke with a real idea. "Then the machine worked. It did exactly what it was built to do" (144.56). "It did. And so did Number Thirteen" (147.82). "Built to do what?" (151.38). "To go home" (152.76). "Then it was not exactly twelve" (155.12). The premise turns over on its own word.
- **The aftermath two-shot.** At 138.6–144.3 the evidence stays in frame behind the speakers while the Vulture explains: the restored torn hole and the five bars of the sewn square.

**What is still told rather than shown.**
- **The Eelman's wish.** "I wanted to go up the line, just once. To hear the voice in the square" (185.0) is the most characterful line in the film. Nothing shows it. He is off screen during the scene, and at 184.96–191.5 his close-up looks at nothing in particular.
- **The rite's meaning** is likewise carried by the words; the picture shows a rack on the cars and rings over the heads.

**Pacing is no longer dead.** The worst stretch is the dawn wide (7.0–14.9 s, 0.2–0.44 % moving), which carries the opening line. After that the cutting is quick, more so than the Sixth Sally's. Turn gaps now have a median of 0.63 s, with four small overlaps (−0.34 to −0.40 s), against the Sixth Sally's 0.62 s. The metronome of round 1 is gone from the timing. It survives in the editing: line, cut, line, cut.

**The departure is clean.** Car 13 opens a gap and pulls away to the right (158–165), trailing its broken red line (3× crop at 162.5). It leaves frame at about 165. The empty river holds for only 1.5 s (169.1–170.6) before the night.

## 2 · Character

**Two distinct figures, each half alive.**
- **The Vulture.** It has a profile, a beak that opens on its lines, a slow bob, a head that swings, and a change of pole between cuts, as SERIES.md asks. Its writing is still the best thing here: "The sky has done nothing to him" (32.46), "Drilling for souls" (39.72), "They were already carrying it" (84.16), "Where he was going before" (166.46).
- **The Eelman.** He has a cut jaw that opens and closes on his lines (15.2–17.2, 6 fps strip), an undulating tail, and one whole-body turn (155.2). He has more of an arc than in round 1: from "Exactly!" (51.75), through "a fault, a loose part" (135.76), to "not exactly twelve" (155.12), to the confession at 185.0, to "Tomorrow the builder will make a bigger machine" (191.72). That is the enthusiast losing his certainty and keeping his appetite, which is good writing.

**Screen time.** The Eelman is on screen in 41 of 81 two-second samples of the dialogue passages (7–97.9 and 128–199.4), about 50 %. That is enough to be half of a double act. But he is absent from the whole machine tour (28–47.4, except a small figure at the top right at 48–50) and from the departure (158–165). Those are the two passages where an enthusiast has most to react to.

**Not yet a double act in the Cyberiad sense.** They speak in turn, each framed alone over the same Doré ground, and the one not speaking does nothing. Neither does anything to the world. Number 13 is distinct and consistent, and he has the only acted refusal in the film: horizontal, head turned away, under the hook (118.9–122.3).

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility: excellent.** Content words recovered in order on the final mix:

| speaker | recovered | rate |
|---|---|---|
| Vulture | 80 of 81 | 98.8 % |
| Eelman | 108 of 108 | 100 % |
| Dogmatizer | 5 of 5 | 100 % |
| all | 193 of 194 | 99.5 % |

The recogniser finds no dialogue inside the scene, only the band-limited hymn (112.38–122.36). It hallucinates a line over the credits music ("Never be the enemy", 226.0).

**The casting looks inverted.** The credits (224 s) name am_santa for the Vulture, am_puck for the Eelman and am_michael for the Dogmatizer. Measured with YIN:

| speaker | median F0 | F0 IQR | word rate |
|---|---|---|---|
| Vulture | about 200 Hz | 142–276 Hz | 2.19 words/s |
| Eelman | about 125 Hz | 107–144 Hz | 2.42 words/s |

The spectrogram agrees. The Vulture's harmonics climb and fall in large arches on each syllable and wobble at about 4 Hz on "Every morning, nose to tail" (13.0–14.4). The Eelman's lie flatter and lower (15–18, 128.6–131, 155.3–156.6). SERIES.md asks for the reverse: the Vulture "slow, low … dry", the Eelman "quick, bright". Round 1 measured 112 Hz against 140 Hz and 2.05 against 3.53 words/s, which fitted. Changing voice moved the Vulture away from Pugg's am_onyx, as round 1 asked, but by these numbers it lost the dry register. A listener must confirm before this pilot is shown.

**The mix.**
- −17.4 LUFS.
- Speech clears the bed by at least 7 dB on every line.
- The card drone, the scene's strokes and stitches, the silence at 107.0–108.0 (scene 9.2) and the formant-moving hymn all sit where they should.
- True peak is +0.7 dBTP (sample peak −0.1 dBFS at 105.27 and about 121.7 s), which will clip on some decoders.

**Leitmotifs.**
- *John Henry* recurs as one shape in two functions: Number 13 remembered (133.3–136.0) and Number 13 leaving (158.3–161.0, 168.6–170). That is the start of a leitmotif.
- *Georgia Railroad* is a faint line at dawn (7.0–9.5) and the full ensemble under the archive street (199–209), so the road theme sits on road images.
- The Number 13 phrase has the spectrum of a pure synthetic line, not of a 1924 acoustic record. Whether it is still recognisably *John Henry*, as the brief requires, I cannot judge.

**The voice on the line** is now words, and the right words: Lehman's 1919 hymn, band-limited, starting on the line's descent and ending on the fifth stitch. It is the best sound idea added in this round.

## 4 · The Ernst language

**Collage is now the drama, mostly.**
- **The torn hole opens on Doré's Paradiso, canto 31** (the credits). The Saw cuts the sky open onto Dante's celestial rose. That is real associational friction, and greying that light under the lock (112.4–122.3) is the cost made visible.
- **The hybrids are found nouns:**
  - Lavater shades on Yarrell eels for the Eelman and the souls;
  - Henry's 1873 derrick for the Tower;
  - Singer's 1851 sewing machine under a needle mast for the Stitcher (44–47 s, and every wide shot), which brings back the strongest hybrid round 1 missed;
  - Yarrell's Egyptian vulture.
- **The hole repeats in changed function, and one image causes the next.** It runs through the test hole (30–34), the torn Paradiso (scene 2.0 on), the square switchboard (scene 13.5), the greyed hole under the lock, the five bars (scene 24.4), the scar by day (158–170, top right), the scar insert at night (180.5–185) and the conduit (171–198). Then the switchboard grows into the telephone exchange of the interlude (209.6–216), lamps lighting row by row: the square hole becomes the Superstructure. That is the best motif work in the film.

**Where it is still ornament.**
- **Drawn parts.** The cars, haloes, rays, hook and stitches are the builder's clean line.
- **The burden** is a photograph whose meaning is not in its image.
- **The close-ups** set one plate on one ground again and again.
- **The engravers' signatures** ("G. Doré", "Quartley") sit in the lower corners of the close-ups (for example at 15.5, 19.5 and 25 s). Ernst hid the joins in *Une semaine de bonté*. Here nothing marks the signatures as a deliberate seam, so they read as an accident.

## 5 · The held scene (scene time; film = +97.875)

Each beat is legible at 480×270:
- **5.0:** the Saw's pole swings, and souls rise and climb the Tower.
- **9.4:** the pole is held part-way, and the rust-red head in the rightmost car can just be seen.
- **11.0:** the hole flashes, and all twelve lean one way.
- **14.0:** the square appears at the top right, higher than the torn hole.
- **16.0:** the hole has greyed, with strings from the Tower.
- **18.6:** Number 13 rises late, rust-red and different from the twelve.
- **20.5:** the hook stops over his head.
- **22.5:** the Stitcher's arm reaches the square.
- **24.6:** five bars, the Paradiso light back, the line slack.
- **26.0:** the twelve spread across the hill.
- **27.2:** they drop to the cars.
- **29.0:** the river moves on, and the hole stays.

`invariants.json` reports I1–I5 all ok on frames 2349–3068, and my spectrum agrees on I5. Two quibbles:
- **The square** reads as a dark panel of dots (a switchboard) more than as an opening. The interlude makes that a strength.
- **The sewn result** is five parallel bars with arrowheads. It reads as a barred window, not a seam. That is fine as an image, but "sewn" is carried by the stitch sounds and the words.

## 6 · The world and rights

**The forms follow REFERENCE.md:**
- the eels with profile heads on hooks;
- the Saw as a blade on a pole;
- the derrick with its tank and cap;
- the needle mast with its cross-arm;
- the vulture on poles;
- the chain fence with hung eels;
- the doubled shadows at night;
- the emblem on both cards.

**What is missing.** The Vulture is still Yarrell's printed bird, not a mossy, cast-metal "Meteorite" vulture. No face looks out of iron anywhere: no stove door, no cast column.

**Rights are handled correctly.**
- The end card (224) says "Druid Hill, DeKalb County, Georgia" (fixed since round 1).
- It separates Ashton's work from this proposal.
- It credits the quoted marker phrases and the 1919 hymn.
- Ashton is neither drawn nor voiced.
- Archive frames are labelled honestly.

**One oddity in the interlude.** It is meant to carry time forward to 1997–2002, but its footage runs backward to 1904–1906. The labels are honest, so this is a matter of rhetoric, not rights.

## 7 · As a pilot

It works.

**What a stranger learns:**
- the recurring pair and their quarrel;
- the series' premise, as a joke that turns;
- a character (Number 13) and his theme;
- a running motif (the hole and its scar);
- a cliff into Part IV: the switchboard, "Always on the line", card IV.

**What is visibly reusable:**
- the card system;
- the caption strip;
- the close-up grammar;
- the *John Henry* phrase.

**What they will not learn:**
- that the Kingdom is a real place made by a real man (only the end card says so);
- whether Number 13 returns.

## 8 · Against the Sixth Sally

**Where the Sixth Sally is still stronger.**
- **Its characters act on the world.** The constructors draw, point and hand things over (0:18–0:30, 2:42–3:00). The Demon is built, and the tape piles up and buries Pugg (5:00–6:12): the form enacts the escalation.
- **Its listeners react, and its speakers share the frame** with the thing they argue about (the constructors beside Pugg's porthole, 1:12–1:24, 2:36–3:00).
- **The pilot's double act** watches and comments in separate portraits. Its listeners idle at 0.4–0.6 % motion.
- **The Sixth Sally's voices** fit their roles as cast. The pilot's Vulture, by measurement, does not.

**Where the pilot is stronger.**
- **The surface.** It is genuine collage with found hybrids, against the Sixth Sally's flat ink.
- **The central scene.** It is tighter and better scored than any 30 s of the Sixth Sally.
- **Motif carried across passages.** The Sixth Sally's tape is one escalating object. The pilot's hole changes meaning five times and becomes the next part's machine.
- **Its best lines** are as dry as Klapaucius's.

On the level of the whole mix (−17.4 against −16.8 LUFS) and on intelligibility, they are now equal.

## Strengths to preserve

- The count of 1 to 13 over the cars, with the rust-red 13 (68–75).
- The rust-red Number 13 carried through every passage (74.5, 109.9, 116.5–124.2, 158–165).
- "Built to do what? / To go home / Then it was not exactly twelve" (151.4–156.6), with the Eelman's turn.
- *The Royal Telephone* on the line (112.4–122.4).
- The Paradiso light greying under the lock and returning (112.4–122.3).
- The release spreading across the hill (122.3–125.1).
- The switchboard returning as the telephone exchange (209.6–216).
- The *John Henry* phrase recurring (133.3, 158.3).
- The broken red line trailing from car 13 (162.5).
- The scar insert (180.5–185).
- The Singer machine under the Stitcher's mast.
- The Vulture's dry lines.

## Largest gap

The double act is drawn and written as two characters but staged as two portraits taking turns. Each moves only on its own line, neither touches what it argues about, and by measurement the skeptic now has the higher, more melodic voice of the two.

## Remaining repairs (each falsifiable)

1. **Voice casting (Vulture against Eelman).**
   - **Problem:** the Vulture's median F0 is about 200 Hz (IQR 142–276) against the Eelman's 125 Hz (IQR 107–144). Their rates are 2.19 and 2.42 words/s.
   - **Accept if,** by YIN on the final mix:
     - the Vulture's median F0 is below the Eelman's;
     - its F0 interquartile range is no wider than the Eelman's;
     - the Eelman-to-Vulture word-rate ratio is at least 1.3;
     - recall stays at least 90 % per speaker.
   - **Or** a hearing listener confirms in writing that am_santa reads as dry and slow.
2. **Listeners react.**
   - **Problem:** listeners run 0.39–0.60 % motion during the other's lines.
   - **Accept if,** in each two-shot (7–14.9, 20.7–24.2, 128–131.6, 138.6–144.3, 170.6–173.9, 191.5–199.4), the listener's box reaches at least 1 % moving pixels during at least one of the other's lines.
   - **And** at least one reaction close-up (listener on screen, not speaking) falls within 1.5 s after "I saw thirteen" (131.84) and after "To go home" (152.76).
3. **The Eelman beside the machines and the line.**
   - **Accept if** the Eelman is in frame with each machine at least once during 28–47.4 s.
   - **And** a frame at 185–188.5 s shows him with the scar or the line, his head turned toward it.
4. **The *John Henry* phrase must be the recording.**
   - **Accept if** the cue at 158.3–170 shows the 1924 record's own signature: a broadband surface-noise floor and guitar-strum onsets on the beat, as at 222.5–233.
   - **Or** a hearing listener confirms it is recognisably *John Henry*. Keep the 133.3 recurrence.
5. **The road theme at dawn.**
   - **Accept if** the dense multi-line band of 199–209 is present in the speech gaps at 7.0–14.9 s, at least 6 dB under every line there.
6. **True peak.**
   - **Accept if** the true peak is at most −1.0 dBTP (now +0.7 dBTP), with integrated loudness still −17 ± 2 LUFS.
7. **The scar in the wide night shots.**
   - **Accept if** the five-bar square is wholly inside the frame, not cut by the top edge, at 172.8 s and 194.0 s.
8. **Haloes at phone size.**
   - **Accept if,** at 480×270, a frame at 91 s shows a halo on at least three souls, each ring at least 2 px thick and at least as bright as the rays.
9. **Plate signatures.**
   - **Accept if** no engraver's signature ("G. Doré", "Quartley") is visible in any frame from 7 to 199.4 s, or the same signature is used on purpose as a seam in every close-up and named in the method.
10. **The Meteorite Vulture and faces in iron.**
    - **Accept if** the Vulture carries a grey-green cast-metal tint or texture that tells it apart from the printed plate in at least one passage.
    - **And** at least one face looks out of iron (a stove door or a cast column) somewhere from 7 to 199.4 s, as REFERENCE.md and the prompt list.
