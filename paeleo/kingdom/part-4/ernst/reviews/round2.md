# Kingdom IV · The Superstructure · SCION 03 · critic round 2 · PASS (narrow)

The held scene now shows its law, and at phone size. A plate-in-plate in the sky, captioned as a technical figure ("Fig. 2 · the die and the bed"), lets every blow be seen landing. The die comes down on an idea-slip (an engraved lamp bulb) and prints a number on it, and the slip rides up the Terminus mast. At scene 12.0 the die comes down over the moth and stops about 64 px short. It hangs there for 4.4 s while a large red glow turns beside the booms. The ekphrasis' central image, "the press comes down on it and stops short", is now a picture, not a caption. All ten round-1 repairs pass their own tests. Repair 2 passes except for the 50 % lit clause, which conflicts with the score and with K2. Repair 3 passes only narrowly. The booms are opaque and dark. The count runs 1–7, a gap, then 8–11, with all twelve cars in frame. Number 13 keeps a rust-red head and gains a hook and broken line. The end card credits Ashton's whole account and names this film's proposal. The interlude adds a 1926 Ford furnace film, labelled. The pass is narrow for four reasons:
- "The lamps go dark" reads only as a rhythm that stops. A dark frame is identical to the frame between two flashes.
- Number 13's one line in the series is delivered by a small, soft figure in a 0.9 s shot that cuts away before the line ends.
- The Eelman "listens" with the same undulation he speaks with.
- Three shots are soft enlargements.

**What I looked at.** I read `part-4/BRIEF.md`, `part-4/EKPHRASIS.txt`, `part-4/ernst/prompt.md`, `SERIES.md`, `CYBERIAD.md`, `REFERENCE.md`, `part-4/ernst/reviews/round1.md`, `part-3/ernst/reviews/round2.md`, `part-4/ernst/invariants.json`, `part-4/ernst/narration.txt` and the stills list. I did not open method.md, repairs.json, checks.json, speech.json, sources.json, build/ or timing/.

**The cut I judged.** `film.mp4`: md5 e0cef9dd…, 5599 frames, 960×540, 24 fps, 233.29 s, 36,290,476 bytes (36.3 MB). `invariants.json` puts the scene at frames 3002–3721 (125.083–155.083 s). From it, with ffmpeg, I pulled:
- a contact sheet of one frame every 2 s and labelled 1 fps sheets of 6–196 s;
- a 4 fps sheet of the whole scene;
- about 60 full-resolution frames, including 24 scene beats;
- phone-size (480×270) frames of eight scene beats, set beside two pilot scene beats at the same size;
- 24 fps strips of the inset at a normal blow (scene 0.7–1.45) and across the stop (scene 10.6–12.35), and a 1:1 strip of the slip riding the Terminus;
- a 4 fps strip of the lamp row at 480 across the stop (scene 9–15), and a 3 fps strip of the carry and hand-on (scene 16.5–23.5);
- 5–6 fps strips of the two reaction close-ups, and 4 fps crops of the Vulture listening;
- crops of the booms (166 s), the figure label, the frame corners, the interlude labels and the end cards.

**I measured:**
- moving pixels per frame (240×135, threshold 12, caption strip excluded) over the whole film, and inside each speaker's box on every line of the eight two-shots;
- cuts and shot lengths;
- per-frame lamp-row luminance (full size and 480), the die's bottom edge in the inset, and the red alarm's area and width, over all 720 scene frames;
- boom against sky luminance at 166 s;
- Laplacian variance (sharpness) of the backgrounds;
- EBU R128 loudness and true peak;
- speech level against the 0.3 s before each line;
- spectral-flux onsets on the scene's audio;
- F0 by YIN (threshold 0.1, energy-gated) per speaker;
- words per second per line.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) myself on the film's audio, decoded with ffmpeg to 16 kHz mono float32. I judged sound only from onsets, levels and spectra. For the bar I compared the pilot's scene at phone size (`part-3/ernst/film.mp4`, scene from 97.875 s), and pulled a 1-in-8 s sheet of `seventh-sally.mp4` (189.5 s) from the Cyberiad folder. Times are film seconds. "Scene" means seconds from 125.083 s.

## The 10 round-1 repairs, tested again

Round 1 was written against a 230.83 s cut whose scene began at 123.375 s. I moved each test to the matching event in this cut.

| # | repair | result | evidence (film s; scene s) |
|---|---|---|---|
| 1 | Make the blow land, so the stop can be short | **met** | **The blows land.** In the "Fig. 2" inset (x 170–430, y 10–205) an idea-slip, an engraved lamp bulb on a stand, sits on the bed before every blow. At scene 0.96–1.04 the die's bottom edge comes down to the bulb's top, within about 4 px (3× crop). A "1" about 30 px tall is printed on the bulb (`inset_strip_normal.jpg`). At 1.0–1.6 the numbered bulb rides up the Terminus mast at the right with its "1" (about 11 px tall at 960; 1:1 strip), and at 1.5–1.8 the twelve lamps flash. The same happens on every blow from 1 to 11: the 10 and 11 slips are seen at 10.0 and 11.0. **The stop is short.** The die's bottom edge lands at y = 135 on every blow. At 12.0 it comes down only to y = 71 and stays there until 16.4, 64 px short, with the moth on the bed in the gap below (`inset_strip.jpg`). It lifts out at 16.5–16.75, before he takes the moth back at 17.0. |
| 2 | The scene's beats read at phone size | **met, except the 50 % clause** (the known conflict) | **The moth** is about 57 px across at 960 (about 28 px at 480) in the inset from scene 9.6 to 16.4. **The alarm** is a red glow 52–72 px wide at 960 (26–36 px at 480), blinking at 2 Hz from 12.5 to 19.5. **The lamp-row luminance** at 480 (rows 217–227) drops 22.7 levels between scene 11.6 (153.7) and 14.0 (131.0). **The lit fraction:** the lamps are lit 7 frames in 24 (29 %) on every beat before 12.0 and after 21.0. This is not ≥ 50 %, and it is set by the score and K2. **Whether "dark" reads:** see section 5. It reads as the flashing stopping, not as a darker river. At scene 1.0 the lamp row measures 131.1, and at 14.0 it measures 131.0. |
| 3 | Listeners react | **met, narrowly** | **The Vulture listening** (box motion during the Eelman's lines): 1997 wide 1.36 % (8.4–11.7); 1999 wide 1.08 % in a tight box (18.6–19.4; 0.61 % in the box that covers both of its poles); 2002 2.68 %; road 1.63 %; river 1.56 %; porch 1.82 %; aftermath 2.21 %. What moves is a head flip toward the speaker and back, 4 fps crops at 8.4–11.7. **The Eelman listening** runs 10.9–21.7 %, but he moves 11.9–22.2 % when he speaks. His listening is his undulation. **Reaction close-ups:** after "We shall see" (96.72–97.84) the Eelman's close-up returns at 97.46, holds, and at 99.12–99.46 he turns his whole body away (head box 24–30 % in those frames). That is 1.3 s after the line, a refusal to answer. After "On my porch" (160.53–161.75) the Eelman's close-up (161.21–165.0) shows his head rising and tilting back with the jaw open at 162.1–162.9 (`eel_head_porch.jpg`), a double take of about 0.8 s, 0.35 s after the line. Number 13 on the porch moves 1.3–1.6 % in his box. |
| 4 | Name only what is wholly in frame | **met** | **"Eleven. / Eleven. And one with no number."** (185.27–188.71) plays over twelve cars wholly in frame, numbered 1–7, then an unnumbered car, then 8, 9, 10, 11 (186.5). **"Five booms"** (20.34–25.12): the 2000 frame from 21.0 shows five, and the 1999 frame four. **"Every lamp on the river"** (75.13): all twelve cars are wholly in frame (76.5). **"They get to hold the hose!"** (55.70): the two eels on the gallows arm are wholly in frame (56.0), though the arm itself is cut by the top edge. |
| 5 | The Vulture's range | **met** | By YIN, energy-gated: **the Vulture** has a median F0 of 120 Hz and an IQR of 114–130 Hz (2.3 st; p10–p90 5.6 st). **The Eelman** has a median of 156 Hz and an IQR of 128–210 Hz (8.6 st). His gliding-tone bed may widen his figure, but the rule holds either way. **Word rate**, as the median per line with energy-trimmed spans: the Eelman 4.4 and the Vulture 2.7 words/s, a ratio of about 1.6. **Recall** (LCS against the script): the Eelman 159/166 (95.8 %), the Vulture 149/154 (96.8 %), the Dogmatizer 11/11 once "is this on" is counted at a segment boundary, the inspectors 6/6 and 5/5, Number 13 3/3. **The key lines:** "Why a number at all?" (68.31) and "An idea." (116.00) come back word for word. |
| 6 | The porch is alive, and Number 13 stays himself | **met** | **Motion:** the lowest 6 s window between 7 and 193.8 averages 0.42 % (137.3, inside the scene); none is under 0.3 %. The porch wide (100.1–113.4) averages 0.64 %, and its close-up 0.79 %. **The moth's box** in the close-up (113.4–117.6) moves 26.5 %: it flutters. **The rust-red head** is there in the porch wide (102), the close-up (115), every scene frame and the aftermath insert (160.8). **The eel traits:** in the close-up a black hook with a broken line hangs from his mouth (115), and at 160.8 the hook is at his face and a tail curls at his feet. |
| 7 | The Superstructure as iron | **met** | **The booms** at 166 are opaque brown-black bars with no sky texture through them. Pixels by colour mask average 72.7 levels against 127.8 for the sky ring around them (55 levels darker; the whole sky in the region averages 130.3). **The boiler and flywheels** are rust-tinted engravings. **The press plate** has no white rectangle: the press is cut to its silhouette (crops at 166 and 14.0 in the scene). |
| 8 | Credit the account completely | **met** | **The end card (221.3–227)** reads, under the Ashton credit: "After his account, paraphrased briefly: the Superstructure, the Super Dogmatizer and its press, the Idea Transmission Terminus, the Sewer Brick Road, the Super Hoser, the recruits who take over the hose, and the stock-advice example. This film's proposal, not his: the serial-number law, and Number 13 bringing an idea from his porch." |
| 9 | The year counter does not cover the hole | **met** | **The counter** sits at x 25–205, y 105–170 (8.0, 19.0, 21.5, 23.0, 30.5). **The torn hole** is at x 60–125, y 42–72, and **the square** at x 140–160, y 12–32. Nothing overlaps. |
| 10 | The interlude | **met** | **The new source** is "ARCHIVE FILM · 1926 · FORD, DEARBORN, MICHIGAN" (196.3–200.7), a furnace pour. It is credited as "Open Hearth Furnace / Scrapping a Ship · Ford Motor Company, 1926 · Ford Film Collection, National Archives". **The order:** it comes before the 1904 Westinghouse forge and furnace door (200.7–208.7) and before the stove plate with the face in its door (208.7–215.3). |
| + | Under 45 MB; loudness | **met** | 36.3 MB. −17.2 LUFS integrated, LRA 9.7 LU, true peak −1.5 dBTP. |

**Whether the repairs read, not just pass.**
- **The inset is the round's real achievement.**
  - **What it is:** a white plate with a black rule, set in the sky like a figure torn from a printers' manual, labelled as a figure. It sets the stamping beside the drama without cutting away, so the 720 frames stay contiguous.
  - **How it reads:** at 480×270 the stamped "1" and the hanging die are the clearest things in frame (`phone_pilot_vs_IV.png`, middle and bottom rows). The bulb as the idea-slip is the right found noun: an "idea" as a lit bulb, printed with a serial number. Set against it, the moth's wings are the unindustrial thing.
  - **Its flaw:** the label ("FIG. 2 · THE DIE AND THE BED", 165–345 × 210–222) is lost in the ruled sky and reads as "FIG 2 HE DIE AND THE BED" at 4× (`figlabel.png`).
- **The stop is a held image.** The die comes down at 12.0 and hangs 64 px over the moth for 4.4 s. The audio dips to −31 dB at scene 11.5–12.5, the quietest second of the scene, and then the siren comes on. For the first time in Part IV the turn is a change in the image the size of the pilot's.
- **The listeners.** The Vulture's numbers come from a real gesture, a head flip toward the speaker. The Eelman's come from the swim he never stops. The two reaction close-ups are good acting: the turn away after "We shall see", and the double take after "On my porch".

## 1 · Storytelling

**The shape, from cuts and content:**
- card IV, 0–6;
- the building, 1997–2002, 6–34.6;
- the road and the hose, 34.6–61.5;
- the machine and the Dogmatizer, 61.5–100.1;
- Number 13 on his porch, 100.1–125.1;
- the held scene, 125.083–155.083;
- the aftermath, 155.1–196.3;
- the interlude, 196.3–215.3;
- card V, 215.3–221.3;
- credits, 221.3–233.3.

**A stranger can follow it, now through the picture as well as the words.**
- **The premise** is said ("Every idea goes under the press, and comes out with a number", 62.70; "Only a numbered idea can be sent", 70.66) and then shown in the scene's first second: bulb, die, "1", up the mast, lamps.
- **The set-up** keeps its promise. "What happens to an idea with no number?" "There is no such thing." "We shall see." (91.17–97.84) Then the Eelman turns his back (99.2).
- **The turn** is a picture: the die hanging over the moth.
- **The law** is said in the aftermath ("It cannot be broadcast. It can only be handed on", 172.14) and shown in the count, 1–7, a gap, 8–11 (186.5). The last image is the moth in the car's window under its own lamp (191.0).

**What is still told rather than shown.**
- **The lamps going dark.** See section 5.
- **The recruits' diplomas** are still grey chips beside the eels' heads (56.0).
- **Number 13's line.** "On my porch" (160.53) plays in a 0.9 s shot (160.33–161.21). He is a 30 px head in an enlarged, soft frame of the river, and the cut to the Eelman comes before the last syllable (whisper: 160.62–161.56). It is his first and only line in the series. The Eelman's double take after it is good, but the line itself is thrown away.

**Pacing.** The median shot is 2.97 s (42 shots, 6–196.3). 28 of the 41 cuts fall within 0.6 s before a line starts: the film still cuts to whoever speaks. The porch passage is no longer dead (0.64 %, against 0.12 % in round 1).

## 2 · Character

**The Vulture.**
- It is grey-green in the building passage (12–34.6), on a different pole each year (x ≈ 20–130 in 1997, 180–310 in 1999, 270–390 in 2000, 140–260 in 2002).
- It flips its head toward the speaker while listening.
- It is lower, slower and flatter than the Eelman (rule 1). Its writing is still the film's best: "It keeps the people wet." "So the hosed become the hosers." "We shall see."
- Its close-ups are still the same plates over the same ground, about a dozen times.

**The Eelman.**
- **His arc is intact,** from "the other hole in the sky" (8.40) to "Good advice. It has a number" (89.06), "There is no such thing" (95.00) and "That is so slow!" (176.88).
- **Two acted reactions are new:** the turn away (99.1–99.5) and the double take (162.1–162.9).
- **Otherwise** he swims the same whether he speaks or listens (box motion 11.9–22.2 % speaking, 10.9–21.7 % listening).

**Number 13.**
- **One character throughout:** the rust-red head on the porch (102), in the close-up with the moth at his chest and the hook and broken line at his mouth (115), in the scene, and at the river (160.8).
- **The hook** answers round 1's worry that an old man on a porch might be taken for the builder. He is visibly the eel who swallowed the hook.
- **His acts carry the scene:** he limps up the covers, holds up the moth, takes it back and hands it in at car 7's window (scene 17–20.5, `handon.jpg`).
- **His close-up's head** is a flat rust-red fill without texture, pasted on a hatched engraving. Beside the cloak it looks like a cut-out label rather than a cast or cut-steel head.

**Is it a double act?** It is nearer to one than in round 1, by two reactions. It is still two portraits taking turns. Neither touches the machine they argue about. The Seventh Sally's Trurl and Klapaucius gesture at and hand over the box (1-in-8 s sheet, at 24 s and at 104–112 s).

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility is excellent** (table row 5). The recogniser's slips:
- "Is every year a different pole?" for "Every year, a different pole." (26.69): it adds a question;
- "Finish the superstructure" for "Finished!" (29.76);
- "with its ear on it" for "year" (39.98), as in round 1;
- "into the press" for "under" (62.70);
- "In every lamp" for "And every lamp" (75.13);
- "well we shall see" (96.72);
- "Then it is no number" for "has no number" (121.51), as in round 1;
- "one with no numbers" (186.40).

"Year" and "has no number" carry the motif, and they have now been misheard twice. "North." at 192.82–194.10 is a hallucination over the decay of the music (probability 0.07; the speech band is −56 dB).

**Casting** passes rule 1 by every measure (row 5). Number 13 (bm_fable) has a median of 170 Hz and speaks 3 words in 1.1 s. The inspectors (am_adam and bm_daniel) have medians of 126 and 151 Hz.

**The mix.**
- Loudness is −17.2 LUFS, with a true peak of −1.5 dBTP.
- Speech clears the 0.3 s before each line by a median 22.7 dB. The worst line is 13.8 dB ("Every year, higher!", 25.29).

**The scene's sound** is unchanged and good.
- **The blows:** onsets at 7.5–10.6× the local median.
- **The steps:** 3.6–5.3× and limping, per `invariants.json`, which my flux agrees with.
- **The stop:** the empty blow at 12.0 is 0.014 of the median blow and 1.4× local. The stopped grid 13–20 is at 0.013–0.019.
- **The silence:** a near-silence of −31/−32 dB at scene 11.5–12.5, then the siren held at about −19 dB (12.5–19.5).
- **The restart** at 21.0 is the loudest onset in the scene (34× local).

## 4 · The Ernst language

**Found hybrids that work.**
- **The press under the pulpit's sounding board,** as in round 1.
- **The diagram plate** set into the sky, the bulb as the idea and the moth as the thing without a number. The "figure" is a Victorian manual's way of showing a mechanism, used as a seam on purpose. That is in the spirit of the prompt's "deliberately emphasized" seams.
- **The two telephone receivers held to the face as the inspectors' heads** (155.1–160.3): the 1878 receiver now does the work of a face in iron.
- **The covers cast with years,** a soul on each (40).
- **The stove** with its year plate counting 2003 → 2007 and a face in its round door (208.7–215.3).

**Where it is still ornament or accident.**
- **Soft enlargements.** Laplacian variance of the background, against 2,900–11,000 for the full-size plates (the sky at 23.0 and 186.5, the road at 23.0):
  - the gate shot (56.0): 520 on the crane, 1,400 on the road;
  - the river insert of Number 13 (160.8): 530–1,100;
  - the porch close-up's roof (115.0): 540.

  These are magnifications, not engravings.
- **Number 13's head** is a flat colour fill on a hatched cloak.
- **The counter** on the Superstructure reads 80137 in 2002 (30.5) and in the aftermath (166), but the scene's counter starts at 00001. That is a small continuity slip for a film about numbers.
- **The drawn parts** (cars, lamps, shed, Terminus mast) are still the builder's clean line.

**The crossing** still works, and better. Number 13 goes from the Downing porch into the Superstructure plate, then into the river, and a second time into the enlarged river insert.

## 5 · The held scene (scene time; film = +125.083)

**At 480×270, each beat now reads:**
- **0.96–1.6:** the die lands on the bulb, a "1" is printed, the bulb rides up the mast, and the lamps flash.
- **1.5–7.2:** he limps up seven covers. He is a small dark figure, but he can be followed.
- **~4–6:** the hose soaks him.
- **8.0–9.0:** the gate opens and he goes in.
- **9.6–11.6:** the moth slides into the inset beside the bulb, the 11th blow stamps the bulb, and the moth is left alone on the bed.
- **12.0:** the die comes down and stops short over the moth, and the hose stops.
- **12.5–19.5:** the red glow, 26–36 px at phone size, blinks.
- **16.5–17.0:** the die lifts out and the moth leaves the inset.
- **18–20.5:** he carries the moth (pale wings, about 15–20 px at 960) down to the river and hands it in, and car 7's lamp lights alone.
- **21.0–21.5:** the press restarts and eleven lamps flash, but car 7's does not.
- **26:** he has gone.

`invariants.json` reports K1–K5 all ok on frames 3002–3721, and my measures agree on K2, K4 and K5.

**The lamps going dark.**
- **What I measured:** at 480 the lamp row is 153.5 when lit and 131.1 between flashes. In the emergency it is 131.0. Every flash is 7 frames, at 1.42–1.71 s into each second.
- **What can be seen:** in the 4 fps strip (`lamps_9to15_phone.png`) the eye sees flash, flash, flash, then nothing. At normal speed the river's 1 Hz pulse stops for 8 s, at the same moment as the hose and the siren, and starts again at 21.4 with one car silent. That reads: the broadcast stops.
- **What does not read:** "go dark" as a state. No frame in 12.4–20.4 differs from a between-flash frame before 12.0. A viewer who glances at the river sees the same river.
- **The conflict:** the 50 % clause of round 1's repair 2 cannot be met without breaking the score's 30 % pulse and K2. This review does not fail the film on that clause. The repair below asks for an unlabelled cue that the meter does not see.

**Against the pilot's scene at phone size** (`phone_pilot_vs_IV.png`):
- **The pilot's turn** is a hole a quarter of the frame across greying.
- **Part IV's turn** is a die hanging over a moth in a plate a sixth of the frame across, with a red glow. It is now of the same order.

## 6 · The world and rights

**Rights are handled correctly.**
- **The end card** carries "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia", that the sculptures, names and mythology are his, and that this is a proposal "not his work … not endorsed by him". It credits the whole account and separates this film's two proposals (row 8).
- **Ashton** is neither drawn nor voiced, and "the builder" stays off screen.
- **The places:**
  - The porch is Downing's 1842 cottage, credited.
  - No frame is labelled Druid Hill or Atlanta.
  - The archive frames carry their own year and place: "1926 FORD, DEARBORN, MICHIGAN" and "1904 WESTINGHOUSE WORKS, PITTSBURGH".
  - "THE KINGDOM 2003…2007" appears only on the engraved catalogue stove, in the series' convention for drawn plates.
- **The 1926 film** is US, published before 1931, and credited to the Ford collection at the National Archives.
- **No engraver's signature** is legible in the corners of 12 sampled frames (8–191 s).
- **Number 13 now carries the hook,** so he no longer risks being read as the builder.

**One matter of rhetoric, not rights.** The interlude still runs backward in time (1926, then 1904) on its way to 2007.

## 7 · Against the pilot and the Cyberiad

**Where Part IV is now stronger than the pilot.**
- **Its scene** shows its machine working, a stamp landing and a slip rising, before it shows it failing.
- **Its writing** is tighter.
- **Its motif** does four jobs: the stamp, the year on the covers, the count with its gap, and the stove's year plate.
- **Its casting** is the right way round.
- **Its two reaction close-ups** are the first acted listening in the series.

**Where the pilot is still as good or better.**
- **Its turn** is a single image, the greyed hole. Part IV's needs the eye to visit three places: the inset, the alarm and the river.
- **Its souls' release** spreads across the frame. Part IV's restart is a flash of eleven small discs.

**Where the Cyberiad is still stronger.**
- **Its constructors** handle the thing they argue about.
- **Its listeners** react as a habit, not twice.
- **Its frames** are crisp throughout. Part IV still has three soft magnifications.

**Equal.** Loudness and intelligibility are at the same level in all three.

## Strengths to preserve

- The "Fig. 2" plate: the bulb stamped "1", riding the mast; the die hanging 64 px over the moth (scene 0.96–1.6, 12.0–16.4).
- The near-silence at scene 11.5–12.5 before the siren.
- The red glow beside the booms.
- The hand-on into car 7's window, and car 7 silent among eleven (scene 18–21.5).
- The Eelman turning his back after "We shall see" (99.1–99.5), and his double take after "On my porch" (162.1–162.9).
- Number 13's hook and broken line in the porch close-up, and the fluttering moth (113.4–117.6).
- The count 1–7, a gap, 8–11, wholly in frame (185.3–188.7).
- The car with the moth under its own lamp (189.7–196.3).
- The receivers as the inspectors' heads (155.1–160.3).
- The dark, opaque booms. The covers cast with years.
- "It keeps the road clean. / It keeps the people wet." "So the hosed become the hosers." "Good advice. It has a number." "There is no such thing." / "We shall see." "Where it was going before."
- The full credit of Ashton's account and of this film's proposal.

## Largest gap

The broadcast's grip is still shown only as a flicker. The lamps are dark 71 % of every second before the stop, so "the lamps on the river go dark" is the absence of a flash, not a change of state. Around it, the scene's most human beat is thrown away: Number 13's one line in the series is a 0.9 s soft shot that cuts before he finishes.

## Remaining repairs (each falsifiable)

1. **"Dark" as a state, without touching the meter.**
   - **Problem:** at 480 the lamp row measures 131.1 between flashes before 12.0 (scene 1.0) and 131.0 in the emergency (14.0).
   - **Accept if** an unlabelled cue that is live while the broadcast runs and out in the emergency makes the car row (480×270, rows 205–235) at least 8 levels brighter at scene 11.0 (an unlit-phase frame) than at 14.0, and K1–K5 still pass. The cue could be:
     - a glow in the car windows;
     - lit lines from the Terminus to the cars;
     - an afterglow that decays over the beat rather than ending in a frame.
2. **Number 13's line is held.**
   - **Problem:** "On my porch" (160.53–161.75) plays in a 0.9 s shot (160.33–161.21), and the cut comes before the line ends.
   - **Accept if** a single shot holds Number 13 from at least 0.2 s before his line until at least 0.2 s after it ends.
   - **And** his head is at least 60 px tall at 960 in that shot.
   - **And** its background's Laplacian variance is at least 1,500 (now 530–1,100).
3. **No soft magnifications.**
   - **Problem:** the backgrounds' Laplacian variance (gray, 960) is 520 at 56.0 (gate, crane), 528 at 160.8 (river) and 542 at 115.0 (porch roof), against 2,900–11,000 in the full-size plates.
   - **Accept if** every shot from 6 to 196 measures at least 1,500 on its largest background region. A re-scan, a smaller crop, or a different plate will do.
4. **The Eelman listens in more than two places.**
   - **Problem:** his box moves 10.9–21.7 % while listening and 11.9–22.2 % while speaking. Only 99.1 and 162.1 show a gesture.
   - **Accept if,** in at least three of the two-shots (1997 wide, road, river, porch, aftermath), a 6 fps strip shows the Eelman's head turn toward the Vulture or his jaw open, while silent, within 1 s after a Vulture line ends. Candidates: "It looks like a crane" (12.4), "It keeps the people wet" (48.6), "All of them believing the same thing" (77.8), "He is older now" (107.4).
5. **The figure label reads.**
   - **Accept if** "FIG. 2 · THE DIE AND THE BED" is legible at 960, on a ground at least 60 levels lighter or darker than the letters, every letter present.
   - **Or** it is removed.
6. **The motif words are heard.**
   - **Problem:** "year" (39.98) comes back as "ear", and "has no number" (121.51) as "is no number", in both rounds.
   - **Accept if** the recogniser returns "year" and "has no number" word for word on the final mix, with recall per speaker still at least 90 %.
7. **The counter's continuity.**
   - **Accept if** the Superstructure's counter in 2002 (30.5) and in the aftermath (166) is consistent with the scene's count. For example, the scene starts from the 2002 number, or the 2002 counter is blank.
   - **Or** method.md states that the scene's count restarts, and why.
