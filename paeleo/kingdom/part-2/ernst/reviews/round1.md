# Kingdom II · The Line · SCION 03 · critic round 1 · REFERENCE STRONGER

This is close to passing, and nearly all of the repairs it needs are local. The writing is the best in the series so far. The Vulture names the Eelman ("You look like an eel in a hat." / "Then I am the Eelman!"), and its first claim pays off as the last word: "Nobody goes up. Things come down" becomes "Whatever goes up comes down. I did." The line motif changes function as the prompt asks: soapstone line, kerf, free eel, mason's line ("He is drawing a line again"), wall, telephone line, and finally a line that answers in the Eelman's own voice. That last choice is a good one for the rights, since no God speaks and nobody else speaks. The middle of the held scene reads at phone size: the eel lifts off and slides away while the dark Eelman-shaped hole stays behind in the plate, and it does so in measured silence. The mix and the file both meet the series rules.

The film still does not reach the bar, for four reasons:
- **The held scene's first hinge fails.** The hand draws, and the torch cuts, a nine-point zigzag. At scene 15.5 that zigzag is swapped for a finished Eelman whose outline does not follow the kerf. So "cut exactly along the drawing" is not seen, only the departure from it.
- **The last hinge is missing.** The eel ends facing away from the pole, and nothing moves for the last 5.5 s, so "The eel looks up at it through the eye that was cut" never happens.
- **The Vulture does not listen.** In every two-shot it is still while the Eelman speaks (0.02–0.97 % moving pixels), and there is no reaction close-up anywhere. That breaks carried-over rule 2.
- **The Eelman has lost the pilot's tall pointed hat** for a wide, shallow, striped cone. That breaks continuity with Part III, and the silhouette reads as a conical rice hat rather than Ashton's pointed cap.

The Cyberiad bar (the Seventh Sally) and the pilot are stronger on these points. This film is stronger than the pilot on casting, on sharing the frame and on the Eelman's own acting.

**What I looked at.** I read:
- `part-2/BRIEF.md`, `part-2/EKPHRASIS.txt` and `part-2/ernst/prompt.md`;
- `SERIES.md`, `CYBERIAD.md` and `REFERENCE.md`;
- the "Carried over" section of `part-4/BRIEF.md`;
- `part-2/ernst/invariants.json`, `narration.txt` and the `stills/` listing;
- `part-3/ernst/reviews/round2.md`.

I did not open `method.md`, `checks.json`, `speech.json`, `sources.json`, `build/`, `timing/` or `sources/`.

From `film.mp4` (5237 frames, 960×540, 24 fps, 218.21 s, 19.7 MB) I extracted, with ffmpeg:
- contact sheets at one frame per 2 s over the whole film;
- a 4 fps sheet of the held scene (32.0–62.0 s, from `scene_start_frame` 768);
- a 12 fps strip of the vulture's descent;
- 3 fps strips of the meeting wide and the throne close-up;
- a 2 fps sheet of the interlude;
- about 55 full-resolution frames;
- 13 phone-size (480×270) frames;
- 4× crops of plate textures, corners and suspected lettering.

I also measured:
- moving pixels per frame (240×135, threshold 12, caption rows dropped) over the whole film and inside each listener's box;
- cuts and shot lengths;
- EBU R128 loudness and true peak, for the whole film and per passage;
- log-frequency spectrograms of the whole film and of each passage;
- spectral-flux onsets in the scene;
- band levels;
- F0 per speaker by YIN, and word rate three ways.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) myself on the film's audio, decoded to 16 kHz mono. I judged sound only from spectra, onsets and levels. For the bar I pulled a 1-in-6 s sheet of `seventh-sally.mp4` (189.5 s) and measured its loudness, and I sampled four frames of the pilot. Times are film seconds. "Scene" means seconds from 32.0 s.

## 1 · The held scene against the ekphrasis

`invariants.json` reports K1–K5 all ok. My own measurements agree on K5:
- onsets at scene 15.50 (clang, 175× the median spectral flux), 16.00 (pierce, 122×) and 24.50 (wings, 174×);
- the largest onset during 17.6–23.8 is 0.009 of the clang;
- the torch's 2–8 kHz band sits at −48.5 dB against −104 dB while the line moves, and the whole mix drops to −70 dB there.

The silence is real, and it is the right silence. My judgment of each sentence:

| ekphrasis | on screen (scene s) | reads? |
|---|---|---|
| "A hand draws a line on it in soapstone: a profile with sideburns and a pointed hat, a long body, a barbed tail." | 0.25–4.0: an engraved hand draws a dotted pale zigzag. At 480×270 (film 36.0) it is a faint dotted thread. | **No.** It is a line, but not a profile, a hat, sideburns or a tail. The caption says "a profile with sideburns"; the picture shows a stick zigzag. |
| "The torch comes on and follows the line exactly, corner to corner, hissing, throwing sparks." | 5.0–15.0: the flame walks the nine waypoints, the kerf grows black behind it, and the hiss and spark pulses are in the spectrum. | **Yes**, and well timed (film 44.0). |
| "The torch goes out. The piece drops free with a clang." | 15.5: the zigzag kerf is replaced in one frame by a complete Eelman (Lavater head, striped hat, Yarrell body, barbed tail). The body runs nearly straight where the kerf dipped and rose (film 47.0 against 47.5). | **No.** The piece is not the cut. A stranger sees a substitution, not a release. |
| "One last touch of the flame pierces an eye. The hand goes away." | 16.0: the torch tip touches the head and a white eye appears; the hand leaves by 16.4. | **Yes**, a clean beat (film 48.0). |
| "For a moment nothing moves. Then the line lifts its head by itself." | 16.6–18.0 still, then the head rises. | **Yes.** |
| "It slides off the plate, away from where it was drawn, in silence." | 18–20.7: the eel slides right while a dark Eelman-shaped hole stays in the plate. For a moment two heads and two hats overlap (film 51.0, 52.7). | **Yes. This is the best image in the film**: the drawing stays, and the line leaves it. |
| "It goes over the edge of the bench and up to the foot of a pole." | 20.7–22.5: it tips off the bench end and lies with its body across the pole's foot, its tail running off the right edge. | **Yes.** |
| "A vulture comes down out of the sky and settles on the pole." | 24.0–24.5: a rigid green cut-out slides in from the top-right corner in about 0.5 s (12 fps strip, film 56.0–56.5). There is no wing pose; the wing sound lands at 24.5. | **Yes, abruptly.** As a meteorite that "fell out of that sky" the rigid fall is apt. |
| "The eel looks up at it through the eye that was cut." | 24.5–30.0: the eel's profile faces left, away from the pole, and the vulture faces right, away from the eel. Film 56.5–62.0 is 0.0 % moving in both figures' boxes; the whole frame is the film's second-longest still run (5.46 s). | **No.** The last beat is a frozen frame of two figures looking away from each other. The glide (the Eelman's leitmotif) enters here in the spectrum, so the sound plays the look that the picture omits. |

**Does the law read?** Half of it does. "A line cut free does not have to follow its drawing" needs two halves on screen:
- **fidelity:** the cut follows the drawing exactly;
- **departure:** the cut-free line goes somewhere the drawing did not.

The departure reads beautifully, because the hole holds the drawing's place while the line leaves. The fidelity does not read, because what was drawn and cut is not what comes free. Without it, the departure looks like magic rather than an exception.

## 2 · Storytelling and the double act

**The shape, in order:**
- card, 0–6;
- workshop, 6–32;
- held scene, 32–62;
- meeting, 62–104.2;
- Boundary, 104.2–144.1;
- Kingdom Come, 144.1–183.2;
- interlude, 183.2–204.2;
- card III, 204.2–210;
- credits, 210–218.2.

It is 3:38 long, inside 3–5 min. Every passage in the brief is present, in order.

**The writing works as a Cyberiad double act.** Dialogue carries the story once the pair exists:
- the Eelman introduces himself and the Vulture deflates him: "I saw." / "You were drawn to lie on that plate.";
- the Vulture gives its origin: "I fell out of that sky last night. Nobody drew me.";
- the naming joke: "You look like an eel in a hat.";
- Boundary as a quarrel: "What does it keep out?" / "What does it keep in?" / "Us?" / "Them. Look at the faces.";
- Kingdom Come's answer, read two ways: "Somebody answered!" / "Something did."

The Vulture's lines are as dry as Klapaucius's. "Every pole gets one. That is the arrangement" is the best line in the series.

**The characters act more than in the pilot:**
- the Eelman climbs onto the throne (158.4–160.4);
- he sits, faces up the line and calls (160.4–168);
- his head flips toward and away from the Vulture in the wides.

The Eelman shares the frame with everything he talks about: the plate with its hole through the whole meeting, the stakes and the wall, the vultures on their poles, the pole and the throne.

**Where it is still staged as portraits.** Twenty of the 24 interior cuts in the dialogue passages fall 0–0.6 s before a line starts; the film cuts to whoever speaks. The median shot is 3.1 s. Every close-up shows the speaker, and none shows a listener. The Vulture close-ups (71.3, 82.4, 89.9, 99.7, 123.8, 149.4, 174.0, 178.1) are the same green plate in nearly the same framing eight times.

Listener motion in two-shots, as moving pixels inside the listener's box:

| shot | speaker → listener | listener moving |
|---|---|---|
| meeting wide 64.6–71.1 | Eelman → Vulture | **0.12 %** |
| meeting wide 76.6–78.6 | Vulture → Eelman | 3.34 % |
| meeting wide 79.5–81.7 | Eelman → Vulture | **0.21 %** |
| meeting wide 93.2–95.1 | Vulture → Eelman | 3.43 % |
| meeting wide 97.4–98.8 | Eelman → Vulture | **0.24 %** |
| Boundary wide 106.4–110.1 | Eelman → Vulture | **0.93 %** |
| Boundary wide 110.9–114.7 | Vulture → Eelman | 3.86 % |
| Boundary wide 120.8–123.1 | Eelman → Vulture | **0.97 %** |
| wall 127.3–128.8, 133.3–136.4 | Vulture (off) → Eelman | 4.82 %, 5.08 % |
| poles wide 137.2–138.6 | Eelman → big Vulture | 1.70 % |
| Kingdom Come wide 146.5–148.8, 152.1–153.6 | Eelman → Vulture | **0.02 %**, **0.02 %** |
| Kingdom Come wide 154.4–156.2 | Vulture → Eelman | 1.93 % |
| throne 168.2–172.4 | the answer → Eelman | **0.11 %** |

The Eelman listens. His head flips about five times in 6 s (3 fps strip, 76.5–82.5). It registers, but it reads as a tic more than attention, because the flips do not land on the Vulture's words.

The Vulture never listens. It is a sticker while the Eelman speaks.

The worst moment is the climax of Kingdom Come. The Eelman's own words come back down the line at 169.2 and he does not react (0.11 %) until he speaks at 172.5.

**Dead time.** Two still runs stand out:
- **The workshop** opens on 7.83 s of 0.0 % motion (6.0–13.8: Adam and the Metal Men, caption only), then holds the bench still again at 24.9–27.0.
- **The scene** ends on 5.46 s of 0.0 % (56.5–62.0).

The rest is quiet but alive. Outside the scene, the lowest 6 s windows after 14 s are the opening of the meeting (62.0–68.0, 0.19 %) and the call from the throne (166.5–174.0, 0.20 %). The second is where the answer comes down the line.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility.** All words recovered in order on the final mix:

| speaker | recovered | rate |
|---|---|---|
| Eelman | 168 of 174 | 96.6 % |
| Vulture | 101 of 102 | 99.0 % |

Three of the misses matter:
- **"Us?" (126.18)** is not recovered. Isolated, the recogniser hears "Asi". It is the hinge of the best exchange in Boundary.
- **"More vultures. One on every pole!" (137.14)** comes back as "Where vultures went on every pole".
- **The answer down the line** ("Is anybody on the line?", 169.2) is not recognised in the mix. Isolated and normalised it comes back word for word, so it is there but buried. In 300–3400 Hz it sits at −31.2 dB, against −32.7 dB in the gap before it and −25.0 dB for the Eelman's own line. It is 1.5 dB over the dial-tone bed.

The recogniser hallucinates over the card and the scene ("This is the end of the video") and over the credits. Neither is dialogue.

**Casting (rule 1): met, narrowly on pitch.** The credits name am_liam for the Vulture and am_puck for the Eelman.

| speaker | F0 (YIN, pooled) | median of line medians | F0 IQR | IQR width |
|---|---|---|---|---|
| Vulture | 119 Hz | 119 Hz | 108–144 Hz | 36 Hz |
| Eelman | 130 Hz | 136 Hz | 107–152 Hz | 45 Hz |

The Vulture is lower by about 1.5–2.3 semitones and narrower in range. Word rate depends on how a line's span is measured:

| measure | Eelman | Vulture | ratio |
|---|---|---|---|
| median per line, energy span | 4.35 w/s | 2.72 w/s | 1.6× |
| pooled, energy span | 4.57 w/s | 2.19 w/s | 2.1× |
| pooled, recogniser word spans | 4.21 w/s | 3.33 w/s | 1.27× |

Two of three measures clear 1.3×. This fixes the pilot's inversion. The pitch gap is small enough that a listener should confirm the Vulture reads as the lower voice.

**The mix (rule 5): met.** Integrated loudness is −17.0 LUFS (LRA 14.1) and true peak is −1.6 dBTP. By passage:

| passage | integrated |
|---|---|
| card | −26.2 LUFS |
| workshop | −23.6 LUFS |
| scene | −19.0 LUFS |
| meeting | −14.3 LUFS |
| Boundary | −15.0 LUFS |
| Kingdom Come | −16.3 LUFS |
| interlude | −22.1 LUFS |
| credits | −23.1 LUFS |

The Seventh Sally measures −16.6 LUFS with a −0.7 dBTP true peak, so this film is cleaner on peaks.

**Sound design is good and purposeful:**
- **The scene:** soapstone strokes as twelve high-band pulses (0–4), a broadband hiss with spark ticks (5–15), the clang's ringing partials, the pierce, then silence, then wings.
- **Boundary:** 13 evenly spaced taps (every 0.38 s, 115.3–119.8) while the wall goes up. Under them is a faint harmonic band with its energy below 1 kHz (−66 dB at 50–200 Hz against −91 dB above 1 kHz). That is *Georgia Railroad* "heard through the wall", as the brief proposes. I cannot say whether it is recognisable.
- **Kingdom Come:** a steady two-tone dial tone at 158.5–163.5 and again under the answer at 168–172.
- **The leitmotif:** the Eelman's glide enters at the scene's end, returns on "Then I am the Eelman!" (95.9) and again at the throne (159–161). It is a real leitmotif, introduced where the brief asks.

## 4 · The Ernst language

**Where collage is the drama:**
- **The plate with the hole.** It keeps the Eelman's shape after he leaves: dark at night (58.0), pale by day through the whole meeting (66.0–104). It is the evidence in frame while he says "Last night I was drawn on that plate". It is a found image that causes the next one.
- **The motif graph:** soapstone line → kerf → free line → mason's line between two stakes (112.0, "He is drawing a line again") → the wall on that line → the telephone line climbing out of frame (146.0) → the line that answers. One image does cause the next.
- **Kingdom Come is a real hybrid** (146.0): Swan's Bishop's Chair on a scaffold with a ladder, beside Miller's telephone pole, with the wires leaving the top of the frame.

**Where it is thinner than the pilot:**
- **The grounds.** The meeting and Kingdom Come grounds (66–104, 144–183) are a soft, horizontally smeared ruling (72.0, 92.0, 176.0). Next to the pilot's crisp Doré plate (16 s), their mean vertical gradient is 16–17 against 26 grey levels, and on screen they read as a blurred texture rather than an engraving.
- **The workshop figures.** Adam and the Metal Men (8.0) are flat brown builder silhouettes with dot rivets, not engravings. They are faithful to "flat and riveted", but they are the least collage-like thing in the film.
- **The wall.** It is a tiled rubble-ashlar figure with visible mirror repeats (130.0). The faces set in it are Lavater ovals.
- **The Eelman has drifted from the pilot.** In Part III (16 s, 66 s) he has a tall striped pointed hat and a thick Yarrell conger body with fins. Here the hat is a wide, shallow cone, about 3:1 wide to tall, and the body is a thin eel. Since Part II comes first in story order, the same figure should look the same. The new hat also reads as an East Asian conical rice hat, which REFERENCE.md does not describe ("a pointed cap or crest").
- **The Vulture has drifted too.** It is now a smooth-headed green bird with a long straight bill (72.0) where the pilot had Yarrell's ruffed Egyptian vulture. The grey-green cast-metal tint answers rule 8, but to a stranger the silhouette reads as a crow.

## 5 · The carried-over series rules, tested

| # | rule | result | evidence |
|---|---|---|---|
| 1 | Casting | **met, narrowly on pitch** | F0 119 against 130–136 Hz; IQR 36 against 45; rate 1.6–2.1× (1.27× by recogniser spans); recall 96.6 % and 99.0 % |
| 2 | Listeners react | **not met** | Vulture listening at 0.02–0.97 % (table above); no reaction close-up anywhere; the Eelman still at 0.11 % while the line answers |
| 3 | The Eelman shares the frame | **met** | the plate in every meeting wide; the stakes and wall 104–144; the pole and throne 144–160 |
| 4 | 1924 recordings sound like records | **met as briefed** | *Georgia Railroad* only, filtered under Boundary (104–120); not a character theme here |
| 5 | Peak and loudness | **met** | −17.0 LUFS, −1.6 dBTP |
| 6 | Named means wholly in frame | **met, with two contradictions** | everything named is in frame. But "He has built a chair, and turned it to face the sky" (146.5) shows a chair facing the viewer, upright. "There are faces in the iron" (129.9) shows faces set in a stone wall. |
| 7 | No engraver's signature | **met, one check** | none in any corner I cropped (8 frames × 4 corners). Letter-like residue: at the top of the wall (120–122, "CTW", "Eimo", repeated with the tile) and at the lower left of the Kingdom Come wide (146.0, roughly "Sad G.Copp…"). Probably plate lettering; check against the sources. |
| 8 | Ashton's real look | **partly** | the Vulture is grey-green throughout. The faces look out of a stone wall, not out of iron. |
| 9 | Under 45 MB | **met** | 19.7 MB |

## 6 · The world and rights

**Rights are handled correctly:**
- **Ashton** appears only as the engraved catalogue hand at the bench, credited as such (206). He is never voiced or drawn.
- **The answer on the line** is the Eelman's own voice returned, and the credits say "no one else speaks". It is not a voice of God or of a real person.
- **The archive film** is labelled with its own place and year: "1904 WESTINGHOUSE WORKS, PITTSBURGH" (183.2–191.5) and "1921 NEW YORK" (*Manhatta*, 191.5–194). "THE KINGDOM 1996" appears only on the drawn Kingdom Come set (194–198).
- **Nothing passes as Druid Hill, Atlanta or Ashton.** The end card says "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia", that "it is not his work, it does not show his sculptures, and it is not endorsed by him", and which figures are his.

**Two small points:**
- **The interlude runs backward in time again** (1904, then 1921) to carry 1995 into 1996, as the pilot's did. The labels are honest, so this is rhetoric, not rights.
- **The 1921 label fades out as its frame shrinks** into the ruled field (192.5–194). At 194 the ruling also aliases into bands.

The years 1994 (Boundary) and 1995 (Kingdom Come) are never marked on screen. Only the opening card carries them.

## 7 · Against the bar

**The Seventh Sally is stronger on staging.** Its constructors share a two-shot with the box they argue about (1:48–2:06). One points at the kingdom while the other watches (0:24–0:30). Its object, the kingdom in a box, changes under them. Here only the Eelman acts on the world, and the Vulture never reacts.

**The pilot is stronger on surface and on the scene's integrity.** Its Doré grounds are crisp. Its twelve souls are the same objects from start to finish of its scene, whereas here the drawn line and the freed piece are different objects.

**This film is stronger than the pilot on:**
- casting, now the right way round;
- the frame shared with the machines;
- the Eelman's acting (he climbs, sits and calls);
- the true peak;
- the tightness of the dialogue;
- a motif that keeps changing function and speaks in the end.

## Strengths to preserve

- The dark Eelman-shaped hole left in the plate as the line slides away (scene 18–22; 51.0, 52.7). Keep it in the meeting as evidence (66–104).
- The measured silence while the line moves (scene 17.6–23.8, −70 dB, no onset over 0.009 of the clang).
- The torch walking the waypoints with hiss and sparks (scene 5–15).
- The pierce of the eye (scene 16.0).
- The naming exchange ("You look like an eel in a hat." / "Then I am the Eelman!", 93.2–96.7).
- "Nobody goes up. Things come down." paid off by "Whatever goes up comes down. I did." (99.8, 178.3).
- "He is drawing a line again" over the mason's line (106.4–112).
- "Every pole gets one. That is the arrangement." (139.6).
- The Kingdom Come wide: chair on its scaffold, pole, wires out of frame, Vulture on top (146.0).
- The Eelman calling from the throne, with the dial tone in the score (160.4–168).
- The answer as his own words, late and thin. It is the right idea; it only needs to be heard.
- The glide leitmotif at the look, the naming and the throne.
- The mix at −17.0 LUFS and −1.6 dBTP.

## Largest gap

The held scene's two hinges are not on screen. What the hand draws and the torch cuts is a zigzag, not the Eelman, so the piece that drops free is a substitution. And the eel never looks up at the Vulture: the scene ends on 5.5 frozen seconds of two figures facing away from each other. The departure in between is excellent.

## Repairs (each falsifiable)

1. **The drawing, the cut and the piece are one line.**
   - **Problem:** the soapstone line and kerf are a nine-point zigzag (film 36.0, 47.0). The piece that appears at scene 15.5 is a different shape (47.5).
   - **Accept if:**
     - at scene 4.0–15.0 the soapstone line and the growing kerf trace the Eelman: a profile with a hat point, a long body and a barbed tail. The score's path may be moved and scaled as the brief allows, and the profile and tail may be drawn around it, provided K2 still holds;
     - at 480×270, a frame at scene 4.5 shows the soapstone line at least 2 px wide and clearly lighter than the plate;
     - the freed piece's outline at scene 15.6 lies within 3 px (at 960 wide) of at least 80 % of the kerf pixels at scene 15.4;
     - K1–K5 still pass.
2. **The eel looks up.**
   - **Problem:** at scene 24.5–30.0 (56.5–62.0) both figures are at 0.0 % motion, the eel facing left, away from the pole.
   - **Accept if:**
     - after scene 24.6 the eel's head turns to face the pole and tilts up, with its cut eye on the pole side of the head in the last frame of the scene;
     - its head box moves at least 1 % during scene 24.6–28;
     - no run of the whole frame under 0.1 % moving is longer than 2.5 s inside the scene, apart from the deliberate pause at scene 16.6–18.0.
3. **The Vulture listens (rule 2).**
   - **Problem:** the Vulture moves 0.02–0.97 % in its box during the Eelman's lines in every wide.
   - **Accept if** the Vulture's box reaches at least 1 % moving pixels during each of 64.6–71.1, 79.5–81.7, 97.4–98.8, 106.4–110.1, 120.8–123.1, 146.5–148.8 and 152.1–153.6 (or their equivalents in the new cut).
   - **And** the motion is a response, not a loop: at least one head turn toward the Eelman lands within 0.5 s of a key word ("all by myself", "Nobody drew that part", "Us?", "Somebody answered").
4. **Reaction close-ups, and the Eelman hears the answer.**
   - **Problem:** every close-up shows the speaker (20 of 24 cuts land 0–0.6 s before a line). The Eelman is still (0.11 %) while the line answers at 168.2–172.4.
   - **Accept if** at least two close-ups show a listener for at least 1.0 s while the other speaks: one after "You look like an eel in a hat" (93.2) and one on "Something did." (174.2).
   - **And** the Eelman's box moves at least 1 % during the answer (169.2 until his next line), with his head turning up the line.
5. **The answer and "Us?" can be heard.**
   - **Accept if** faster-whisper small.en on the final mix:
     - returns "anybody on the line" inside the answer's window (now nothing);
     - returns "us" at the Eelman's line after "What does it keep in?" (now nothing; isolated, "Asi");
     - returns "more vultures" and "one on every pole" (now "Where vultures went on every pole").
   - **And** the answer sits at least 6 dB over the gap before it in 300–3400 Hz (now 1.5 dB). It may stay thin and band-limited.
6. **The Eelman is the series' Eelman.**
   - **Problem:** the hat is a wide shallow striped cone, about 3:1 wide to tall (130.0), and the body is a thin eel. The pilot has a tall pointed hat and a conger body (Part III, 16 s).
   - **Accept if,** in every frame the Eelman appears (and in the plate's hole):
     - the hat is at least as tall as its base is wide;
     - hat, head and body match the pilot's Eelman in a side-by-side with Part III at 16 s;
     - the soapstone drawing of repair 1 has the same hat.
7. **Words and picture agree.**
   - **The chair.** **Accept if,** on "He has built a chair, and turned it to face the sky" (146.5–148.8), the chair is visibly turned skyward: tipped back at least 30° or seat rotated toward the top of frame.
   - **The faces.** **Accept if,** on "There are faces in the iron" (129.9–132.4), the faces sit in iron: dark metal or rusted plates (also meeting rule 8's "faces look out of iron").
   - **Or** in either case the line is rewritten to match the picture and rule 8 is met elsewhere.
8. **The workshop does not open frozen.**
   - **Problem:** 6.0–13.8 is 0.0 % motion for 7.83 s, and 24.9–27.0 is still too.
   - **Accept if** no run under 0.1 % moving is longer than 3.0 s anywhere in 6–32 s, for example forge flicker, a shadow or the caption's own light on the figures.
9. **Stray plate lettering (rule 7 check).**
   - **Accept if** the letter-like marks at the top of the wall (120–122 s, x ≈ 380–560, y ≈ 275–300) and at the lower left of the Kingdom Come wide (146.0 s, x ≈ 120–240, y ≈ 400–420) are removed, or are shown in `sources.json` not to be engravers' signatures or plate lettering.
