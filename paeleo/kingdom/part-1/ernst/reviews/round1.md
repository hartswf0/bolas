# Kingdom I · Adam · SCION 03 · critic round 1 · PASS (narrow)

The held scene does what the ekphrasis asks, and it reads at phone size. Six iron men stand on a red-clay rise. Each passing car's light turns each of them rust-orange in turn, left to right. A traction-engine wagon stops and two shadows take the fourth man, and from then on the light crosses a gap. A Bell box telephone rings twice in an oval vignette, and a band-limited woman's voice says "I know where he is." After that a boiler-plate cross on skeletal legs rises in the gap to twice the height of the man who was taken. Four sparks bolt it down, and Adam rings when the next car finds it. The light motif changes function as the brief wants: headlights that see, a beam over nothing, the star that watches, and the star falling as a grey-green vulture. The star narrator is the series' Vulture voice, and by measurement it is am_liam at 0.8. Rights are handled correctly. The pass is narrow for two reasons. First, the narrator is not sparse: the star speaks 17 lines (168 words) and fills 67 % of the run-up to the scene, about three times the Seventh Sally's narrator density, and many lines name what is already on screen. Second, the theft, which is the film's one act of violence, is its weakest image: the stolen man turns translucent and the shadows' hands meet in front of him instead of holding him.

**What I looked at.** I read `part-1/BRIEF.md`, `part-1/EKPHRASIS.txt`, `ernst/prompt.md`, `SERIES.md`, `CYBERIAD.md`, `REFERENCE.md`, "Carried over from the pilot" and "Rights" in `part-4/BRIEF.md`, `ernst/invariants.json`, `ernst/narration.txt`, the `ernst/stills/` listing, and `part-3/ernst/reviews/round2.md`. I did not open method.md, speech.json, sources.json, build/, timing/ or any other builder note.

From `film.mp4` (4379 frames, 960×540, 24 fps, 182.46 s, 21.4 MB, H.264 + AAC 44.1 kHz stereo) I extracted, with ffmpeg:
- a contact sheet of one frame every 2 s (0–182 s);
- a 4 fps sheet of the whole held scene (74.833–104.833 s, frames 1796–2515, from `scene_start_frame`);
- a 6 fps crop strip of the theft (scene 8.0–12.5);
- a 1 fps sheet of the aftermath (104–140 s) and a 4 fps strip of the fall (136–139.5 s);
- about 45 full-resolution frames, plus 3× crops of the carry, the forge blower, the telephone and all four corners of twelve frames (checking for signatures);
- phone-size (480×270) frames of twelve scene beats.

I also measured:
- moving pixels per frame (240×135, threshold 12, caption strip excluded), hard cuts, and the longest still runs;
- mean luma per passage, plus figure-against-sky luma in the scene;
- EBU R128 loudness and true peak, for the film and for the scene's 30 s;
- speech-versus-gap levels at 50 ms, and the caller's level in the 300–3400 Hz band;
- log-frequency spectrograms of the run-up, the scene and the aftermath, with zooms on the car radio and Adam's ring;
- F0 by YIN for the star and the caller;
- a reference for the casting gate: I synthesised three of the star's lines myself with kokoro-onnx am_liam at speeds 0.8, 0.9 and 1.0 and compared durations and F0.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) on the film's audio, decoded to 16 kHz mono. I judged music and sound only from spectra and levels. For the bar I took a 1-in-6 s sheet of the pilot and of `seventh-sally.mp4` (189.5 s), measured the Seventh Sally's loudness, and ran the recogniser on its first 150 s. Times are film seconds. "Scene t" means seconds from 74.833 s.

## The carried-over series rules (Part IV brief), as they apply here

| # | rule | result | evidence |
|---|---|---|---|
| 1 | Voice casting, recogniser ≥ 90 % | **met** (no Eelman yet; casting continuity checked instead) | Star: 166 of 168 words in order (98.8 %); the only misses are "iron" heard as "irons" and "hill" as "hills". Caller: 5 of 5. Star median F0 117.6 Hz (IQR 107–142); my am_liam 0.8 synthesis gives 115.1 Hz (IQR 105–133). Two lines' durations match speed 0.8, not 0.9 or 1.0: "Every night I watched…" 3.34 s in the film against 3.29 / 2.75 / 2.63 s, and "After that night…" 3.84 s against 3.74 / 2.98 / 2.80 s. The end card names am_liam for "the star (the Meteorite Vulture, before it fell)". This is consistent with Parts II and IV. |
| 2 | Listeners react | not applicable | There is no double act and no two-shot. The one key line ("I know where he is", 96.35) falls inside the held scene, where a reaction cut is not allowed. |
| 3 | Eelman shares the frame | not applicable | He has not been cut yet. |
| 4 | 1924 records sound like records | **met** | *Georgia Railroad* is heard as a car radio inside the swells: a band-limited 500–1500 Hz multi-line patch at 76.5–79.4 and at 19–20.5. Under the interlude and credits (140–158, 166–182) it is the record, with a broadband surface-noise floor; the recogniser picks up its lyric at 170–177. |
| 5 | True peak ≤ −1.0 dBTP, −17 ± 2 LUFS | **met** | Film −17.2 LUFS, LRA 14.5, true peak −2.3 dBTP. Scene −18.9 LUFS, true peak −2.3. The Seventh Sally measures −16.6 LUFS. |
| 6 | Named things wholly in frame | **met** | "His name was Adam" (39.6): head to feet in frame at 40.3. "The road" (12.1) and "the Metal Men" (60.2) are both in frame. |
| 7 | No engraver signature | **met** (one adjacent issue) | No signature in any corner of the twelve frames I checked, nor in the telephone vignette. However, the forge's blower carries legible maker's lettering, "P.H. & F.M. ROOT, CONNERSVILLE IND." (26–43 s, readable at 3×). It is not a signature, but it puts a real Indiana firm's name in "the builder's" forge, unmarked. |
| 8 | Ashton's real look | **met** for this part | The star falls as a grey-green vulture (137.25–138.5). Faces are only the anatomical heads of the iron men; no Superstructure belongs in this part. |
| 9 | Under 45 MB | **met** | 21.4 MB. |

## 1 · Storytelling

**The shape, in order:**
- card I · ADAM · 1989 on the emblem plate, 0–6;
- the sky and the star, 6–12; the road and the rise, 12–26;
- the forge, 26–43, with Adam forged, plated and riveted (a welder's arc flashes at his shoulder at 38);
- the forge plate framed on the night sky beside Adam on the hill, 43–50: he crosses from one engraving into another, as the prompt's proof demands;
- Adam alone with an engraved head-lamp at his feet, 50–58;
- the Metal Men arriving one by one, then a three-figure close-up, 58–74.8;
- the held scene, 74.83–104.83;
- the aftermath (the giant beside two men, cranes, five giants), 104.8–137;
- the star's fall, 136.3–139.4;
- the interlude (Westinghouse 1904, then a drawn switchboard counting 1990 → 1993), 139.5–159.5;
- card II · THE LINE · 1993–1995, 159.5–165.5;
- credits, 165.5–182.4.

**A stranger can follow it with the sound off.** The scene's four beats are visible: the figures are seen, one is stolen, a gap remains, and something bigger is bolted into the gap. The caption strip runs the ekphrasis word for word.

**But the narrator tells what the picture already shows.**
- Before the scene, the star speaks 45.0 of the 66.8 s after the card (67 %). Its longest silence there is 4.9 s (41.1–46.0).
- Several lines only name the frame: "Flat, and riveted, and the size of a man" (34.4, over a riveted man), "He was set up on the hill, facing the road" (45.9, over exactly that), "Then came the Metal Men, one by one" (60.2, as they appear one by one), "Each of them the size of a man" (65.5).
- The caption strip prints the same words again. So the run-up is image, voice and text all saying one thing.
- After the scene the law is spoken three ways in 13 s: "the builder made nothing a man could carry" (107.2), "What can be carried away, will be" (112.5), "So build it bigger than the hands that would take it" (115.7). The scene had just shown it.
- In the Seventh Sally, by contrast, the narrator speaks about 30 of the first 150 s, in three passages. The 33–86 s stretch has only two short dialogue lines while the terminal screen carries the story.

**The narration's best lines are very good.** "Before I fell, I was a star" (8.6), "Nobody on the road looked up at the hill" (21.05), "And anything the size of a man can be carried" (69.76, spoken on a 3.25 s still hold, 69.6–72.8, which is the right place for stillness), and "I wanted to see how it ends. / So I came down" (130.4, 132.0). They give the Vulture its series want ("wants to see how it ends") before it has a body.

**Pacing.**
- There are 9 hard cuts in 182 s; everything else is dissolves.
- The film's 6 s window with the least motion is 26.0–32.0 (0.10 % moving), the forge while "In 1989 the builder made a man out of iron" is spoken. The fire glows, but nothing is hammered on screen.
- The wide hill composition carries about 85 of the 133 s between 6 and 139.5. As a result, the held scene does not stand apart from its surroundings: its first 8 s (sweeps lighting figures) repeat what 58–74 already showed.

## 2 · Character

- **Adam** is right as written. He is the tallest, first on the left, and frontal to the road. He never moves (meter K3: 0.0). In the forge he is an Albinus muscle-man under riveted boiler plate with hook hands, the ecorché read as iron. He rings once at 104.3 (partials near 180, 500, 1000, 1800 and 2600 Hz), and concentric arcs are drawn around him at 104.4. "Wants to be seen" is the scene's whole action. "Refuses to be carried away" is passed on to the new figure, which is the right idea.
- **The stolen man** is marked out before the theft: he is the fourth, paler and ribbed (the skeletal plate), both in the scene and in the close-up at 70. That makes the theft legible.
- **The star** is a drawn sparkle at top left in every night wide, a constant witness. The reveal that it is the Vulture is one streak: the bird is on screen 137.25–138.5 (about 1.25 s), always moving, and gone behind the hill by 138.8. A first-time viewer learns that the narrator is a vulture only from that streak and the end card. That is acceptable as a bridge, since Part II owns the landing, but it is thin.
- **The caller** is generic and right. Kokoro af_sarah, median F0 about 256 Hz in-band (IQR 200–295), five words, then the hang-up.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility.**
- Star: 166/168 (98.8 %). Caller: 5/5.
- Every star line clears the gap after it by 11–24 dB (worst 11.1 dB, after "In 1989…", 27.3–37.3).
- The caller is quiet overall (−24.6 dBFS RMS, against about −14 for the star), because half of its band holds the car swells below 300 Hz. In the 300–3400 Hz band it stands 15–21 dB over the moments before and after it. That suits a voice on a line.

**The held scene's sound follows the score.**
- The cars are bell-shaped noise swells every 1.5 s, not clicks.
- The truck idles as a low drone (82.5–88.5), and the slam is a broadband line at 86.83.
- The two rings (about 440 Hz with partials near 1.1 and 2.2 kHz) play at 90.8–92.3 and 93.8–95.3.
- Then come the pick-up at 95.83, the caller's formant glides at 96.35–97.55, and the hang-up at 99.33.
- The dial tone (two steady lines at about 350 and 440 Hz) runs from 99.4 to the end of the scene.
- The four bolts are broadband strikes at 100.83, 101.43, 102.03 and 102.63.
- Adam's ring is inharmonic, at 104.3.
- My spectrogram agrees with K5 in `invariants.json`.

**Other cues.**
- The forge passage has a rhythm of pitched hammer and rivet blows (about 240 Hz and 1.1 kHz, 27–40).
- The star's fall is a single long descending glide from about 3 kHz to 100 Hz (134.5–138.5). It is the best sound idea outside the scene.

**The mix.** −17.2 LUFS, true peak −2.3 dBTP. LRA 14.5 is wide but follows the film's form: speech against quiet night.

## 4 · The Ernst language

**The hybrids are found nouns with meaning.**
- **The iron men** are Albinus/Wandelaar muscle plates (1747) under Appletons' boiler plate. Skinless men made iron is real associational friction.
- **The truck** is an Appletons' traction engine and wagon.
- **The telephone** is Prescott's 1878 box set in an oval vignette, with an engraved hand lifting the receiver (scene 21.0).
- **The sky** is Doré's night.
- **The answer** is a boiler-plate cross on skeletal legs with hook hands. It reads as a scarecrow, or as a crucifix bolted to the ground, which is a strong and unforced image for "too big to carry".

**The motif repeats in changed function, as the prompt asks.**
- Headlights see the figures (scene 0.5 onward).
- The beam crosses nothing (scene 12.5–25.4).
- The star watches (6–137).
- The star falls and becomes the vulture (137–138.5).
- In the interlude, the switchboard lamps light row by row toward *The Line*.

The crossing between engravings (the forge plate framed beside Adam on the hill, 43–50) meets the proof's third demand.

**Where it is still ornament or a seam.**
- **The headlights** are soft vertical shafts rising from each car into the sky, well above the figures' heads (for example scene 0.8 and 14.5). They read as light coming from below more than as headlights thrown up the bank, and they are drawn glow, not the "engraved lamps and rays" the prompt names. The engraved head-lamp appears only once, at 50–58.
- **The aftermath's giants** are one cut-out at three scales (128: left, centre and right are the same body with cross-arm and hooks). "Bigger and bigger" becomes "the same, repeated".
- **The Root blower's lettering** is an unmarked trade mark inside the forge (26–43).

## 5 · The held scene (scene t; film = t + 74.833)

All beats can be read at 480×270 (my phone sheet, still 06), except the carry:
- **0.5–1.0:** a car crosses left to right, and each figure turns rust-orange as the shaft passes (figure 4 rises from luma 46 to 70 at 960 px).
- **8.0:** the wagon has stopped, and two dark shadows stand at the bank.
- **8.5–9.5:** the shadows flank the fourth man, hands joined in front of him.
- **9.8–11.5: weak.** The stolen man tilts and drifts behind one shadow at about half opacity. By 10.5–11.0 he is a faint shape lying against the clay, invisible at 480×270, while the shadows stand on the wagon bed joining hands over nothing. "Lift him off his feet. They carry him down, he goes into the back" is not drawn as an act of carrying.
- **12.0:** the slam. The shadows fade (they never get in), and the truck leaves at 13.9.
- **12.5–25.4:** five figures and a gap, with the beam crossing it every 1.5 s. This reads, though the shaft is over the gap for only 2–3 frames per sweep.
- **15.5–28.2:** the telephone vignette, top right.
- **25.5–29.5:** the cross rises in the gap; four sparks at its feet (26.0–27.8); 2.2× the taken man's height (my pixel count agrees with K4's 2.21).
- **29.47:** the shaft reaches it. **29.5:** Adam rings, with arcs around him at 29.6.

**Night costs readability.** Mean luma in the scene is 58/255 (p95 96), against 136 in the pilot's scene. The figures still separate as silhouettes (about 30 against a sky of 67–82), and the lit figure separates by hue. On a phone in daylight the whole scene will be murky. I do not ask for daylight: the ekphrasis says night.

`invariants.json` reports K1–K5 all ok on frames 1796–2515, and what I see and measure agrees. The meter cannot see the carry's opacity.

## 6 · The world and rights

- **The forms follow `REFERENCE.md`:** flat riveted figures with hook hands; the chain fence between leaning stakes at the road edge; a grey-green vulture; cranes and derricks for the aftermath.
- **Rights are handled correctly.**
  - The end card (170) reads "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia … a proposal for an adaptation: it is not his work, it does not show his sculptures, and it is not endorsed by him."
  - The theft is credited: "The theft, after Clark Ashton's own account (paraphrased)", in two sentences.
  - The caller is "anonymous, a voice on a line", a stock Kokoro voice.
  - Ashton is never drawn or voiced. "The builder" appears only as the forge, the arc and the hand-less work.
  - Nothing on screen names the hill, Atlanta or the road. The archive is labelled "1904 WESTINGHOUSE WORKS, PITTSBURGH", and the second credits page cites Bitzer, the plates, the 1924 record and LoC.
- **Two rhetorical oddities (not rights issues).**
  - As in the pilot, the interlude carries 1990 → 1993 with footage from 1904.
  - Its telephone exchange is the drawn switchboard from Part III's interlude, not archival film, although the brief lists one. The Westinghouse shots differ from Part III's (casting, steam hammer and ring welding here; generators and coil winding there).

## 7 · Against the pilot and the Cyberiad bar

**Stronger than the pilot:**
- one clear held tableau with one intrusion;
- a cleaner law ("build it bigger than the hands that would take it");
- a narrator whose own fall ends the film and makes the bridge to the next part;
- a correct casting gate.

**Weaker than the pilot:**
- the pilot's characters have faces and acting, and this film's only performer is light;
- a much darker frame;
- a run-up that is told more than staged.

**Against the Seventh Sally.** The Sally's narrator is sparse and lets cutaways (terminal, corridor, crowd, the hand) carry the action. Its frames stay high-contrast ink at any size. This film's run-up is a lecture over slow dissolves. Its scene, however, is tighter and better scored than any 30 s of the Sally, and its collage has real friction where the Sally has clean line.

## Strengths to preserve

- The six figures with Adam first and tallest, and the fourth marked out as pale and ribbed.
- The lit figure turning rust-orange in each sweep (scene 0.5 onward).
- The gap the beam keeps crossing (scene 12.5–25.4).
- The Prescott telephone vignette and the engraved hand lifting the receiver (scene 15.5–28.2).
- The boiler-plate cross bolted with four sparks (scene 25.5–27.8), and Adam's single ring with arcs (scene 29.5).
- The car radio playing *Georgia Railroad* inside the swells (76.5–79.4).
- The forge plate framed on the night sky beside Adam on the hill (43–50).
- The star's falling glide and the grey-green vulture (134.5–138.5).
- The lines "Before I fell, I was a star", "And anything the size of a man can be carried", and "I wanted to see how it ends. / So I came down."
- The rights card.

## Largest gap

The star tells the film instead of witnessing it. Its 17 lines fill two-thirds of the run-up and name what is already on screen. Meanwhile the one act the law depends on, carrying a man away, is drawn as a fade rather than a theft.

## Repairs (each falsifiable)

1. **A sparse narrator.**
   - **Problem:** 17 star lines and 168 words. Narrator speech fills 67 % of 6.0–74.8 s, and the longest silence there is 4.9 s.
   - **Accept if,** by faster-whisper on the final mix:
     - the star has at most 9 lines and 90 words;
     - its speech is at most 40 % of 6.0–74.8 s;
     - there is at least one narration-free stretch of 8 s or more inside 26–74.8 s;
     - no star line only names what is in frame as it is spoken (cut or rewrite 34.4, 45.9, 60.2 and 65.5, and keep one statement of the law after the scene, not three);
     - recall stays at least 90 % per speaker;
     - the star's median F0 stays within ±10 Hz of am_liam at 0.8 (my reference: 115 Hz).
2. **The theft is a carry.**
   - **Accept if,** in 480×270 frames at scene 9.5, 10.5 and 11.3 (84.33, 85.33, 86.13 s):
     - the fourth figure is fully opaque: mean luma inside its silhouette within ±25 % of its own unlit value at scene 0.8 (about 46 at 960 px);
     - it touches a hand of each shadow;
     - it is seen going over the wagon side: part of it visible above the wagon bed for at least 0.5 s before 11.8;
     - K1 (lifted, into_the_truck) and K3 still pass.
3. **Headlights read as headlights.**
   - **Accept if,** at scene 0.75, 1.0 and 12.75:
     - the lit region is a wedge with its apex at the car's lamp, rising up the bank to the figures and ending no more than 30 px above the tallest figure's head (not a column to the top of the sky);
     - a 3× crop shows engraved ray hatching in it;
     - K2 and K3 (light crosses the empty place) stay at least 90 %.
4. **Bigger and bigger.**
   - **Accept if,** at 128 s:
     - the aftermath shows at least three visibly different giant forms (not one cut-out rescaled);
     - at least one stands at least 1.25× the height of the scene's new figure in the same shot.
5. **The narrator is seen to be the Vulture.**
   - **Accept if** the grey-green vulture is wholly in frame and readable at 480×270 for at least 2.0 s in total between 136 and the cut at 139.46 (now about 1.25 s, all in motion).
   - **Or** it is seen once earlier as a reflection or shape inside the star.
6. **A stillness that means something in the forge.**
   - **Accept if** the 6 s window 26–32 s (now 0.10 % moving) contains at least one visible strike, rivet or arc on Adam, synchronised within 2 frames to the hammer onsets already in the sound (about 27–40 s).
7. **Unmarked trade lettering.**
   - **Accept if** "P.H. & F.M. ROOT, CONNERSVILLE IND." cannot be read at 3× in any frame from 26 to 43 s.
   - **Or** it is used on purpose as a seam and named as such in the method.
8. **The interlude's exchange.**
   - **Accept if** the interlude contains at least one labelled public-domain shot of a telephone exchange or switchboard operators, with its own place and year, before the drawn switchboard. Keep the drawn 1990 → 1993 counter.
