# Kingdom V · The Stoves · SCION 03 · critic round 1 · PASS (narrow)

The held scene's law reads on screen at 960×540, and most of it reads at phone size:
- the line-fed fires flare on the pump's beat;
- the pump stops, and the rams can be seen closing;
- every line-fed fire goes out;
- one orange door stays lit beside the driver, who puts another stick in;
- a black pool grows at the far side of the frame, well away from the preventer.

The writing is the series' best so far: "Things come up the hill, and they stay", "Then it can stop feeding them, too", "As long as somebody keeps feeding it", "Neither do we". The mix, the file and the recogniser gate all pass. The fire motif carries Part IV's handed-on lamp into a hand-fed stove, which is the right inheritance.

The pass is narrow, and the film should not be shown until repairs 1 and 2 are settled, for three reasons:
- **Tact.** The radio says "Eleven workers were killed". Forty seconds later, eleven human faces in iron doors go dark one by one. Then the count-off shows grey numerals with no voice. Together these read as a figure for the dead.
- **Casting.** By timbre the Vulture is not the voice used in Parts II and IV, and the credits confirm it. The Eelman sits about four semitones above plain am_puck.
- **The double act.** It still takes turns, and now figures pop in and out of continuous shots to speak.

**What I looked at.** I read:
- `part-5/BRIEF.md`, `EKPHRASIS.txt` and `ernst/prompt.md`;
- `SERIES.md`, `CYBERIAD.md` and `REFERENCE.md`;
- the "Carried over" section of `part-4/BRIEF.md`;
- `ernst/invariants.json` and `ernst/narration.txt` (used only to attribute speakers);
- `part-3/ernst/reviews/round2.md`.

I listed `ernst/stills/` but worked from my own frames. I did not open method.md, checks.json, speech.json, sources.json, build/ or timing/.

From `film.mp4` (5799 frames, 960×540, 24 fps, 241.625 s, 23.4 MB; the scene runs from frame 2864, 119.333–149.333 s) I extracted with ffmpeg:
- a sheet of one frame every 2 s over the whole film;
- a 4 fps sheet of the whole scene;
- about 55 full-resolution frames;
- 2× to 5× crops of the stove row, the line under stove 7, the rams, the driver's sticks, the beam engine, the face plates and the ground;
- phone-size (480×270) frames of six scene beats and 17 two-shots.

I also measured:
- moving pixels per frame (240×135, threshold 12) over the whole film and inside the listeners' boxes;
- cuts and shot lengths;
- an orange-pixel area for each stove door in every scene frame, its spectrum, and motion in the pump and driver boxes;
- the area of the black seep;
- EBU R128 loudness and true peak;
- speech level over the preceding gaps;
- log-frequency spectrograms of the film, the scene, the radio passage, 0–30 s, 60–93 s and 185–241 s;
- F0 by YIN for each speaker.

**Casting continuity.** I synthesised the same lines with Kokoro in two forms:
- the series casting: am_liam at 0.8 and am_puck;
- the credited casting: am_adam, two semitones down.

I compared F0, duration and long-term average spectrum (LTAS) with the film's lines.

**The bar.** I pulled a 1-in-6 s sheet of the pilot (`part-3/ernst/film.mp4`) and measured its Eelman's F0 the same way. I also pulled a 1-in-8 s sheet of *The Seventh Sally* (189.5 s, −16.6 LUFS).

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) myself on 16 kHz mono decoded from the final mix. I judged sound only by spectra, levels and onsets. Times are film seconds. "Scene t" means seconds from 119.333.

## 1 · Storytelling

**The shape, in order:**
- card, 0–7;
- the eelMobile, 7–26;
- the stoves made and counted, 26–66;
- car 7 and its driver, 66–92;
- 2010, 92–119.3;
- the held scene, 119.3–149.3;
- aftermath, 149.3–184.3;
- the Bateman 5000 and the interlude, 184.3–209.3;
- 55 Furnaces, 209.3–219.1;
- card VI, 219.1–225.6;
- credits, 225.6–241.6.

Every passage in the brief's table is present, in order.

**A stranger can follow it.** Each argument is short and lands:
- **The premise** is set up as a quarrel. "What do they burn?" (50.70) / "Whatever comes up the line" / "Up out of the ground" / "Nothing to carry. It feeds itself!" / "Then it can stop feeding them, too" (60.28) / "Why would it stop?" (63.83). The last line hangs over the next 85 seconds.
- **The hand-fed stove is set up just as cleanly.** "The seventh stove is not on the line" (82.03) / "Then how will it burn?" / "By hand. A stick at a time." Then the driver pushes a stick into the door (88.5), and Stove Seven says its own number (89.83).
- **The law is spoken after it has been shown.** "It shut the line. It did not shut the ground" (168.40), then "What is fed from the line dies with the line" / "And what is fed by hand keeps" / "As long as somebody keeps feeding it" (173.4–183.2). The last line is the Vulture's best: it keeps the law from being a moral.

**Continuity with Part IV is shown, not told.** On the road (66–75) one car of eight has a lit lamp. The Eelman names it ("Car seven! Number Thirteen handed its driver something, and the lamp lit by itself", 70.56). A small figure then leaves that car and climbs the hill (75–80) and arrives as the driver at stove 7 (82). The lamp becomes a fire.

**Pacing:**
- **Cutting.** 39 cuts, with a median shot of 3.58 s over 7–219.
- **Dead time.** The two dead stretches are new to this series:
  - 152–158.6, during the count-off: 0.01–0.08 % moving per second, with only "Seven." spoken;
  - 210–219, the 55 Furnaces tableau: 0.00–0.02 %, nine seconds in which only the counter's digits change. This is the film's lowest 6 s window (0.00 % at 212.9). The pilot's lowest was 0.32 %.
- **The ending.** The 2010 passage, the scene and the aftermath run without a lull. The interlude ends well on "Neither do we" (207.34). After it, the film idles.

**What is told rather than shown.** That the seventh stove is off the line: see section 2.

## 2 · The held scene (scene t; film = +119.333)

One locked wide shot, with no cut in 720 frames. On the left are the beam engine (the pump) and a wellhead cross. Next is the preventer (a press with an arcaded reliquary roof) sitting on the line. Twelve stoves recede up the hill to the right, and the driver stands just past stove 7.

**Measured independently of `invariants.json`:**
- **The flare follows the pump.** I took the orange area in each door over scene 0–14. Stoves 1–6 and 9 peak at exactly 1.00 Hz, 59–70× the median of their spectrum. Stove 7 peaks at 0.57 Hz, only 5.5× its median: it does not follow.
- **The pump stops.** About 7 % of the pixels in the pump box move per frame until 14.5. After that it is at most 0.3 % to the end.
- **The fires go out.** The line-fed areas fall to 0 between 18.0 and 21.0, nearest stoves last. Stove 7 stays at 19–81 px to the last frame.
- **The seep.** It is absent through 21.5, then grows from 0 to about 10,700 px at 960 (22.0 → 29.5), in the lower right, away from the preventer.
- **The sticks.** They are visible at 3× (20.2–20.45 and 25.3–25.5) as a dark bar that crosses from the driver's hands into door 7. The driver's body never moves.
- **The rams.** Two hatched blocks on the line close over 15.2–17.6 (crop). The gauge needle climbs, and downstream the dashed line turns pale.

I agree with K1–K5.

**At 960×540 the law reads.** By scene 21 the only colour on the hill is the seventh door, beside the driver, and the black pool is unmistakable by scene 26.

**At 480×270 it reads, with three losses.** Frames at scene 0.5, 14.0, 17.7, 19.6, 22.5 and 29.9:
1. **"Far end first" is invisible.** Stoves 8–12 overlap in a clump (x ≈ 770–860), and their fires are 0–9 px of orange at 960, against 32–110 px for stoves 1–6. At phone size they are 0–2 px. The first five outs (18.0–19.2) happen to dots nobody can see, so the visible order is the six nearest going out at 19.5–21.0.
2. **The faces do the opposite of the ekphrasis.** At 960 a lit face is covered by its flame overlay (3× crop at scene 1.25: orange blobs). The faces only become legible once dark (scene 22.5). "The faces brighten" does not read; "the faces go dark" reads as faces *appearing*. At phone size there are no faces at all.
3. **The seventh stove is on the line, by the picture.** The line runs under stove 7 exactly as under the others, with a riser stub beneath it (5× crop of the line at scene 1.25 and 22.5). That it is hand-fed is carried by the words (82.03), the driver's position and its fire's off-beat timing. Nothing in the drawing separates it from the line.

The caption strip is about 9 px capitals at 960 and 4–5 px at phone size: it cannot be read on a phone.

**The preventer shuts the line, not the ground.** This reads at phone size because of the seep: a large black shape at the opposite corner from the preventer, growing while the line stays shut.

## 3 · Character: the double act

**The writing is a real double act.** The Eelman is delighted, credulous and commanding ("I christen you the eelMobile!", "Stoves! Count off!"). The Vulture refuses ("I am not getting on") and is dry ("Nothing on this hill goes anywhere. Things come up the hill, and they stay"). He has the last word on each argument.

**The staging is still two portraits taking turns, and worse than the pilot in one respect: figures appear and vanish inside continuous shots.**
- **The Eelman pops in for one line.** In the shot 81.83–92.17 he appears at 84.8 for his line "Then how will it burn?" (84.98) and is gone at 86.21. The dark-pixel fraction in his box goes 0.008 → 0.07 → 0.008 with no cut.
- **The Vulture vanishes.** In the shot 161.0–168.2 it sits on the preventer for its line (161.18–165.7) and vanishes from the preventer at 166.2, as the Eelman starts "And every fire on the line went out" (frames 165.6 / 166.0 / 166.3).
- **The Vulture is missing from wides while the Eelman speaks.** In the stove wides it is present at 30 but absent at 43, 57 and 64.5.

**Listener motion in the remaining two-shots:**

| window | listener | moving pixels |
|---|---|---|
| 9.4–15.3 | Vulture | 1.31 % |
| 18.78–24.64 | Eelman | 1.92 % |
| 70.6–74.2 | Vulture | 2.57 % |
| 161.2–165.7 | Eelman | 1.04 % |
| 67.3–69.9 | Eelman | 0.77 % |
| 28–41, the count | Eelman | 0.84 % |
| 28–41, the count | Vulture | 0.03 % |

**No listener reacts on a close-up** to the law. "What is fed from the line dies with the line" plays on a stove close-up (173.25–178.08). "As long as somebody keeps feeding it" plays on the Vulture itself (180.25–184.29), then the film cuts away.

**The one character who acts on the world is the driver,** and his act carries the law. He walks up from car 7, feeds stove 7 at 88.5, and puts sticks in at 122.8, 127.8, 133.8, 139.6 and 144.8. He is a static cut-out whose stick slides; there is no gesture. Still, it is the first deliberate act by a character in the series' held scenes, and it is right.

**The chorus works as the brief asks.** Twelve voices each say one number (28.0–41.4). My per-stove median F0 runs 152–287 Hz, so the voices are distinct. Stove Seven's "Seven" returns at 89.83 and 155.74.

## 4 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility: content words recovered in order on the final mix.**

| speaker | recovered | rate | misses |
|---|---|---|---|
| Vulture | 62 of 62 | 100 % | none ("Neither do we" is heard at 206.2; narration gives 207.34) |
| Eelman | 83 of 87 | 95.4 % | "Hold" → "Old" (9.08); "christen" → "christened"; "Stoves" → "Doves" (150.62); "Marching" → "Arching" (190.30) |
| Stoves (12 voices) | 14 of 14 | 100 % | |
| Radio | 13 of 13 | 100 % | |
| Furnace Fifty-Five | 1 of 1 | 100 % | |

"Doves count off" is the aftermath's cue line.

**The casting relation (carried rule 1) is met.** YIN on the final mix, rate as recognised words over first-to-last-word span:

| speaker | median F0 | IQR (width) | words/s |
|---|---|---|---|
| Vulture | 114 Hz | 99–125 (26) | 2.87 |
| Eelman | 144 Hz | 122–160 (37) | 4.21 |

The Vulture is lower, narrower and slower; the Eelman-to-Vulture rate ratio is 1.47.

**Series continuity is broken in both halves of the double act.** The end card (228) reads "The Meteorite Vulture: am_adam, slowed two semitones · The Eelman: am_puck". The brief for this run says Parts II and IV use am_liam at 0.8 for the Vulture.

| six Vulture lines | F0 | duration | LTAS distance to film |
|---|---|---|---|
| film | 114.0 | 10.06 s | — |
| am_liam 0.8 (series) | 117.9 | 12.15 s | 5.02 dB |
| am_adam −2 st (credited) | 113.9 | 9.08 s | 0.91 dB |
| am_adam 0.9, −2 st | 117.0 | 10.01 s | 0.77 dB |

By pitch alone the Vulture is close to the series voice. By spectral envelope it is a different speaker: the film's lines sit 0.8–0.9 dB from am_adam and 5.0 dB from am_liam. It is also about 17 % quicker than am_liam at 0.8 on the same words. This is the third Vulture voice in four films: am_santa in the pilot, am_liam in II and IV, am_adam here. Unless a listener says otherwise, it will not sound like the same bird.

**The Eelman is am_puck, raised.** On five matched lines his F0 is 152 Hz, against 120 Hz for plain am_puck synthesised at speed 1.0 or 1.1 (LTAS distance 3.2 dB). Per line:

| line | film | am_puck |
|---|---|---|
| 47.44 | 164 Hz | 137 Hz |
| 166.37 | 166 Hz | 108 Hz |
| 9.40 | 154 Hz | 119 Hz |
| 110.35 | 172 Hz | 139 Hz |

The pilot's am_puck Eelman, measured the same way on six of his lines, sits near 120–125 Hz. That is a shift of about +4 semitones that the credits do not declare. He is likely to sound like a younger or smaller Eelman.

**The mix:**
- integrated −17.3 LUFS, true peak −2.4 dBTP, LRA 13.0 LU;
- speech sits a median 14.2 dB over the gap just before it;
- the gaps of the eelMobile passage sit at about −41 dB RMS.

**The scene's sound:**
- **The pump strokes.** A pitched clank at about 300/700/1300/1700 Hz, once a second, up to scene 14 and never after.
- **The rams.** Scene 15.2–17.6: rising pitched blows over a 100 Hz boom, the heaviest low energy in the film's body.
- **The sticks.** Broadband knocks at scene 3.5, 8.5, 14.5, 20.3 and 25.5.
- **The fires going out.** Scene 18–21: no sting, no click on the grid, only the continuous bed.
- **The seep.** A low rumble grows under it (145.5–149.3: the 60–250 Hz band rises to −44 dB).

This is restrained, as it should be.

**The radio** (94.2–100.2) is band-limited to about 300–3500 Hz, has a generic female voice, and is followed by 6 s of near-silence before the Eelman speaks. That is the right register for the fact.

**The 1924 records.** The dense, multi-line band of a 1924 recording, with strums and harmonics from 250 to 4000 Hz, appears only under the credits (225.6–241.6). Under car 7 (66–77) there is a single clean melodic line at about 650–1000 Hz with a dip, the same shape as the pilot's synthetic *John Henry* phrase, with no strum onsets. If that is Number 13's theme handed on to car 7, it is not the record (carried rule 4). Under the eelMobile (7–25) there is only a thin line at 400–2000 Hz, not the *Georgia Railroad* ensemble.

## 5 · Carried-over series rules, tested

| # | rule | result | evidence (film s) |
|---|---|---|---|
| 1 | Vulture lower, slower, narrower; recall ≥ 90 % | **met** | 114 vs 144 Hz; IQR width 26 vs 37; rate 2.87 vs 4.21 w/s (ratio 1.47); recall 100 / 95.4 / 100 / 100 / 100 % |
| 2 | Listeners react (≥ 1 % in two-shots; reaction close-up within 1.5 s of a key line) | **not met** | Listeners at 0.77 % (67.3–69.9) and 0.03 % (Vulture, 28–41). Pop-ins at 84.8–86.2 and 166.2. No reaction shot after 177.5 or 183.2. The cut at 171.5 to the Eelman before "And the seventh?" counts, narrowly. |
| 3 | Eelman shares the frame with the machines | **met** | the bus 9–25; the stoves 28–45, 52–53, 56–60; the preventer 106–116; the Bateman 184–191 |
| 4 | 1924 recordings sound like the records | **not met / unverified** | record texture only at 225.6–241.6; the 66–77 phrase is a clean single line |
| 5 | ≤ −1.0 dBTP, −17 ± 2 LUFS | **met** | −2.4 dBTP, −17.3 LUFS |
| 6 | Whatever is named is wholly in frame | **mostly** | "Blue and white, with my name on its side" (11.87): the side carries no name, and the bus is cut by the left edge at 12–14. Everything else named is in frame when named; Number 13 is referred to, not shown. |
| 7 | No engraver's signature | **met** | No signature in the corners of the close-ups at 16, 46, 48.5, 54, 62, 90.5, 110, 174 and 180. But Ganot's figure-key letters (A, B, D, F, G, H, I, K, M, O, R, S, U, V, Y, Z) are legible on the beam engine at 54 (2× crop) and present in every wide; that is a source mark, not documented as a seam. |
| 8 | Ashton's real look | **partly** | The Vulture is grey-green in every shot. Faces look out of iron in the close-ups (46, 48.5, 54, 84–91, 173–178). The stoves are clean sepia catalogue parlour stoves, not rusted and not human-shaped beyond the face. |
| 9 | Under 45 MB | **met** | 23.4 MB |

## 6 · The Ernst language

**Where the collage is the drama:**
- **The stove with a face** is a found hybrid that works. Perry & Co. catalogue stoves with Lavater heads in the firebox doors read as bodies in the close-ups (46, 48.5), especially the pair at 48.5, where two faces rise to their eyes behind arched doors like people at windows.
- **The preventer** joins an engraved hydraulic press with an arcaded reliquary roof and sits literally on the line, so its function is its form.
- **A character crosses from one engraving into another,** as the prompt demands. The driver, a Ganot workman, leaves the road engraving (75–80) and arrives in the stove engraving (82).
- **Fire repeats in changed function:** in a belly (46–48.5), on a line (scene 0–18), by hand (88.5, scene 3.5–25.5), and as furnaces counting toward 99 (210–219). Part IV's lamp becomes this film's fire.

**Where it is unworked:**
- **The beam engine** sits on its own white paper rectangle (x ≈ 15–200, y ≈ 215–410 in every wide; around it at 54). Its key letters are legible. Neither is cut away, and neither is used as a seam.
- **The face plates** are pasted rectangles that do not fit their doors:
  - at 46 a disc whose square bottom spills below the round opening;
  - at 90.5 and 174 a round-topped rectangle laid over the arched door, its sides over the frame.

  Ernst would have hidden these seams. Here they are neither hidden nor stressed on purpose.
- **The ground plate** is magnified until it shows blocks: rectangles 4–16 px wide at 960 (3× crop at 84; behind the preventer in every scene frame). It reads as a digital enlargement, not an engraving.
- **The eelMobile** is the builder's clean line: a vector bus with ruled sides, rounded windows and blue mudguards, with a Yarrell conger head glued on as its nose (10.5, 13). Beside the stoves it reads as clip-art.
- **The Bateman 5000.** Its beam misses its blank screen (184–191). The archive never plays on the machine; it cuts to full frame (191.75). The machine and the film it "projects" never share a frame.

## 7 · Rights and tact

**Ashton:**
- he is neither voiced nor drawn ("the builder" is referred to, never shown);
- the end card (228) credits "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia";
- it separates "The Stoves, the eelMobile, the Blowout Preventers, the Bateman 5000 and 55 Furnaces, their names and their mythology are his" from "a proposal for an adaptation: the line, the pump, the seventh stove, the driver of car 7 and the law of the fires".

**Nothing passes as Druid Hill or Atlanta.** The hill is a generic plate. The interlude's footage carries its own labels: "Parade of Marines, U.S. cruiser Brooklyn · 1898", "Naval Training School, Newport, Rhode Island · 1900" and "Market Street, San Francisco, before a parade · 1903" (192–209).

**Names.** No company is named in the story. The credits cite the 1868 stove catalogue's publisher (Perry & Co., Albany) as a source. That is a citation of a nineteenth-century firm, not a character, and I treat it as allowed.

**The Gulf, as fact.** The radio's sentence is plain and generic, with no company, no rig name and no words put in anyone's mouth. Nothing of the rig, the water or the dead is shown, and no music marks it. The end card restates it and says the words are the film's own. As a statement of fact it is handled correctly.

**The Gulf, as figure.** I weighed this carefully, and I find that it reads as a symbol of the dead. Four things line up:
1. **The number is spoken.** "Eleven workers were killed" (97.70).
2. **The number is enacted.** The held scene's turn is eleven fires going out one by one at 0.3 s intervals (137.3–140.3), 40 s after the radio.
3. **The fires have faces.** Each fire sits in a door with a human face, and the faces become visible exactly as they go dark (scene 22.5 crop).
4. **The count-off is staged as a roll call.** "Stoves! Count off!" (150.93) is followed by grey numerals 1–6 that hang silent over the dark stoves and an orange 7 that answers (156). The picture then freezes for six seconds (152–158.6, about 0.03 % motion).

A viewer who has just heard the number will count eleven dark faces and a roll call that goes unanswered.

Part of this is structural. The brief's score fixes eleven line-fed fires, and the brief asks for the eleven deaths to be spoken. The film's own choices then close the gap: the faces darkening and the numerals at the roll call. Nothing is depicted, so this is not a re-enactment. But it makes the deaths the emotional engine of the scene, which "never dramatised" forbids in spirit.

A second, subtler problem is moral. In 2010 the preventer failed, and that failure is what killed people. Here the preventer works, and what "dies" is eleven fires. The fiction inverts the fact while borrowing its number.

## 8 · Against the pilot and the Cyberiad

**Where this film is stronger than the pilot:**
- the held scene is a clearer diagram of a law;
- the casting relation is right this time (it was inverted in the pilot);
- the true peak is legal;
- one character acts and the act carries the meaning;
- the writing is drier and sharper;
- the Part IV → V inheritance (the lamp becomes the fire) is shown in the picture.

**Where the pilot is stronger:**
- **Surface.** The pilot's Doré skies, sea and Paradiso hole give it a richer surface. Here the ground is a blocky grey plate, the bus is clip-art, and the paper rectangles are left behind the figures.
- **Motif.** The pilot's hole changed meaning five times and became the next part's machine. Here the Bateman never shows its own footage.
- **The double act.** It was turn-taking portraits in the pilot; here figures also pop in and out mid-shot.

**Against *The Seventh Sally*:**
- there the constructors share rooms with the box they argue about (104–112) and act on it with their hands;
- here the Vulture and Eelman never touch anything, and the driver is a sliding cut-out;
- the Sally's frames are always staged rooms, while this film has two near-frozen stretches (152–158.6, 210–219) the Sally does not;
- on loudness the two are level (−17.3 here against −16.6 LUFS).

## Strengths to preserve

- The quarrel 50.70–63.83 ("What do they burn?" … "Then it can stop feeding them, too" / "Why would it stop?").
- "I am not getting on" / "Nothing on this hill goes anywhere. Things come up the hill, and they stay" (15.5–24.6).
- The stove chorus: twelve distinct voices, one number each (28.0–41.4), with Seven's voice returning at 89.83 and 155.74.
- Car 7's lit lamp on the road and the driver climbing the hill (66–82).
- The driver feeding stove 7 (88.5) and the sticks in the scene.
- The pump-locked flare (1.00 Hz) against the off-beat seventh (0.57 Hz).
- The rams closing on the line, the gauge, and the line going pale (scene 15.2–17.6).
- The black seep in the far corner (scene 22–30).
- The restrained scene sound: no sting on the fires going out.
- The radio's register and the silence after it (94.2–106.7).
- "As long as somebody keeps feeding it" (180.44).
- "They do not know they are in a battle" / "Neither do we" (199.41, 207.34).
- The two faces at 48.5.
- The preventer as press and reliquary.
- The honest interlude labels and the end card's split between Ashton's work and this proposal.

## Largest gap

The film turns the eleven Gulf dead into its central figure: eleven faces going dark, then a roll call nobody answers. Meanwhile the two characters who should carry the story only appear when they speak, and in voices that are not the series' own.

## Repairs (each falsifiable)

1. **Tact: uncouple the eleven dead from the eleven fires. Blocking; needs the series lead.**
   - **Problem:** the radio says "Eleven workers were killed" (97.70). Eleven faces go dark at 137.3–140.3. Grey numerals 1–6 hang silent at the roll call (156).
   - **Accept if either:**
     - **(a)** the score is amended so that the number of line-fed fires is not eleven, and K1–K5 pass again on the new count. My suggestion: twelve on the line and the seventh by hand, thirteen stoves in all, which also serves the series' Thirteen.
     - **(b)** if the score must stay at eleven, all of the following hold, and the series lead signs off in writing that "never dramatised" is met:
       - the faces in the doors do not change when the fires go out (mean luminance of non-orange pixels inside each door changes by < 10 % between scene 17.5 and 21.5);
       - no numerals for the dark stoves appear at the count-off (150.9–158.6);
       - the radio's sentence with the toll is not followed by any figure in the film that counts to eleven.
2. **Series casting continuity. Blocking.**
   - **The Vulture.** Accept if it is cast as in Parts II and IV (am_liam at 0.8) and credited so. Test, on the six lines at 15.54, 45.51, 50.70, 60.28, 82.03 and 180.44 against a fresh am_liam 0.8 synthesis:
     - LTAS distance ≤ 1.5 dB (now 5.0);
     - median F0 within ±10 Hz;
     - total duration within ±10 % (now −17 %).
   - **The Eelman.** Accept if his median F0 on the lines at 9.40, 47.44, 110.35, 166.37 and 178.28 is within ±1 semitone of plain am_puck as used in II and IV (now about +4 st: 152 vs 120 Hz), or the shift is the series' documented Eelman effect and credited.
   - Rule 1 must still pass.
3. **No figure appears or vanishes inside a shot; listeners react.**
   - **Accept if:**
     - between cuts no figure's box changes its dark or green pixel fraction by more than 2 points without a cut (now the Eelman at 84.8 and 86.21; the Vulture at 166.2);
     - the Vulture stays in the stove wides while the Eelman speaks (43, 57, 64.5);
     - every two-shot listener box reaches ≥ 1 % moving pixels during the other's line, including 67.3–69.9 (now 0.77 %) and the Vulture during the count 28–41 (now 0.03 %);
     - a listener reaction close-up (on screen, not speaking) falls within 1.5 s after "What is fed from the line dies with the line" (177.5) and after "As long as somebody keeps feeding it" (183.2).
4. **The seventh stove visibly off the line.**
   - **Accept if,** in every scene frame, the line has no riser under stove 7 and visibly bypasses it: a gap or bend at least 8 px at 960, still visible at 480×270.
   - **And** lit faces are discernible at 960 while their fires burn: in a scene-1.0 crop, eyes and nose read through the flame, for example with the flame behind the face plate or at ≤ 50 % opacity over it.
5. **Far-end fires legible, so "far end first" reads.**
   - **Accept if** each of the eleven line-fed fires has at least 20 px of orange at 960 (at least 5 px at 480×270) throughout scene 1–14 (stoves 8–12 now 0–9 px).
   - **And** stoves 8–12 do not overlap one another (now a clump at x ≈ 770–860).
6. **Collage seams.**
   - **Accept if:**
     - the beam engine's white paper ground is cut away (no light rectangle at x 15–200, y 215–410 in the wide, nor at 54);
     - no figure-key letters are legible at 2× at 54;
     - each face plate is clipped to its door, with no straight plate edge outside the arch at 46, 48.5, 90.5 or 174;
     - a 3× crop of the ground at 84 s and behind the preventer in the scene shows engraved ruling, not pixel blocks.
7. **The eelMobile.**
   - **Accept if** the bus is made from an engraved vehicle, or carries engraved texture rather than a flat drawn line.
   - **And** its name is lettered on its side and wholly in frame during "Blue and white, with my name on its side" (11.87–15.4).
8. **The 1924 recordings in their own texture (carried rule 4).**
   - **Accept if** the cue under car 7 (66–77) shows the record's signature as at 228–238 (a multi-line band with strum onsets), or the credits name it as synthesis and it is not presented as *John Henry*.
   - **And** if *Georgia Railroad* is meant under the eelMobile (7–25), its ensemble band is present at least 6 dB under each line.
9. **Dead time.**
   - **Accept if** no 6 s window in 7–219 averages under 0.2 % moving pixels. Now 0.00 % at 210–216 (55 Furnaces) and about 0.03 % at 152–158.6 (the count-off).
   - For example, the furnaces light one by one, or smoke rises.
   - If the count-off's stillness is kept on purpose, it must survive repair 1.
10. **The Bateman projects.**
    - **Accept if** the archival film plays on the Bateman's screen, in the same frame as the lantern, for at least 2 s before it goes full frame, with the beam landing on the screen (now the beam misses and the screen stays blank, 184–191).
11. **Key words.**
    - **Accept if** the recogniser returns "stoves" at 150.9 (now "Doves") and "marching" at 190.2 (now "Arching"), with Eelman recall still at least 90 %.
