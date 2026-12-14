# Kingdom II · The Line · SCION 03 · critic round 2 · PASS (narrow)

The held scene now holds together from start to finish. The hand draws an Eelman, not a zigzag. The torch cuts along the drawing's top edge, and the piece that drops free at scene 15.5 is the drawing made solid: 92 % of the kerf lies within 3 px of the piece's edge. The eel then leaves its own hole, and at the end it turns, lifts its head toward the pole and shows the Vulture the cut eye. The Eelman's glide rises under that look (206 → 294 Hz, scene 26–29.5). The Vulture listens in every wide shot, and there are two listener close-ups. The answer down the line, "Us?" and "More vultures. One on every pole!" are all recognised. The chair is tipped toward the sky, and the faces sit in riveted rusted plates. The workshop no longer opens frozen.

All nine round-1 repairs pass their own tests or come within a hair of them. Three pass only narrowly:
- **3, the Vulture listens:** it moves, but as a constant twitch rather than in answer to what is said.
- **4, the reaction close-ups:** each holds the listener for 1.6–1.7 s, but only 0.93 s and 0.79 s of that overlaps the other's words, against the 1.0 s asked.
- **7, the chair:** it is tipped back about 35°, against the 30° asked.

Repair 6 is only partly met. The hat is now a pointed cone about as tall as it is wide, and the soapstone drawing, the hole and the piece all carry the same hat. But it is still a small cap perched on a brim, about 0.55 of the head's height. The pilot's hat rises from the brow at about 0.75. The pilot's body is also a finned conger where this one is a plain eel. I weigh this as a continuity drift, not a failure; see the hat note in section 4.

The pass is narrow because the double act's first conversation is still staged with the two facing away from each other. In the meeting wide the Eelman faces left, toward the plate, on every line, including "Who are you?". That comes right after a scene whose whole last beat is the Eelman turning to look up at the Vulture. And the casting gap in pitch is still small: 120 Hz against 130 Hz.

**What I looked at.** I read:
- `part-2/BRIEF.md`, `part-2/EKPHRASIS.txt` and `part-2/ernst/prompt.md`;
- `SERIES.md`, `CYBERIAD.md` and `REFERENCE.md`;
- the "Carried over" section of `part-4/BRIEF.md`;
- `part-2/ernst/reviews/round1.md`;
- `part-2/ernst/invariants.json`, `narration.txt` and the `stills/` listing;
- `part-3/ernst/reviews/round2.md`.

I did not open `method.md`, `repairs.json`, `checks.json`, `speech.json`, `sources.json`, `build/` or `timing/`.

From `film.mp4` (5291 frames, 960×540, 24 fps, 220.46 s, 19.98 MB) I extracted, with ffmpeg:
- contact sheets at one frame per 2 s over the whole film;
- a 4 fps sheet of the whole scene (32.0–62.0 s, from `scene_start_frame` 768);
- every frame of 46.0–49.0 s (scene 14.0–17.0) as PNG;
- a 1 fps sheet of the dialogue passages (62–186 s);
- 4 fps strips of the scene's last beat and of the throne call;
- 6 fps and 2 fps head strips of the Vulture and the Eelman in the meeting wide;
- about 40 full-resolution frames;
- phone-size (480×270) frames of six scene beats;
- 3× crops of the cut, the hole and the piece, the hats, the chair, the wall faces and the round-1 lettering spots.

For the bar I compared the pilot (Part III, `film.mp4`, frames at 16 s and 66 s) and pulled a 1-in-6 s sheet of `seventh-sally.mp4`, measuring its loudness (−16.6 LUFS, −0.7 dBTP).

I also measured:
- moving pixels per frame (240×135 and 480×270, threshold 12, caption rows dropped) over the whole film and inside each figure's box, with empty-ground control boxes (0.00–0.04 %);
- cuts and shot lengths;
- the kerf against the freed piece's edge, pixel by pixel;
- EBU R128 loudness and true peak (on the stereo AAC as delivered), whole and per passage;
- spectral-flux onsets and band levels in the scene;
- 300–3400 Hz levels around the answer;
- F0 per speaker by YIN;
- word rate from recogniser word spans.

**I cannot hear.** I judged speech by running faster-whisper (small.en, int8, CPU, one thread) myself on the film's audio, decoded with ffmpeg to 16 kHz mono. I judged sound only from spectra, onsets and levels. Times are film seconds. "Scene" means seconds from 32.0 s.

## The 9 round-1 repairs, tested again

The new cut is 2.25 s longer than round 1's. The scene still starts at 32.0 and the meeting at 62.0. Boundary and Kingdom Come have shifted by about +2.2 s, and I moved each test to the matching event.

| # | repair | result | evidence (film s) |
|---|---|---|---|
| 1 | The drawing, the cut and the piece are one line | **met** | The soapstone line now draws an Eelman outline: a hat point, a head, a long double-edged body and a barbed tail (36.0). At 480×270 (36.5) the line is 2–3 px wide at 150–177 grey against a plate of about 100. The kerf follows the outline's top edge (46.9). Of the 1599 kerf pixels at scene 15.4 (frame 1138), 92 % lie within 3 px of the freed piece's edge at scene 15.6 (frame 1142), and 78 % within 2 px. Column by column (x = 400, 450, 500, 560, 600), the piece runs from the kerf down to where the lower soapstone line was. K1–K5 report ok in `invariants.json`, and my onsets agree. |
| 2 | The eel looks up | **met** | The eel flips edge-on at 57.5–58.0 (scene 25.5–26.0), comes round to face the pole, and lifts its head and fore-body through 58.0–60.0. In the last frame (61.95) the cut eye is on the pole side of the head, about 35 px from the pole. Its head box moves 3.27 % at 56.6–60.0 and 1.49 % at 60.0–61.95. The longest whole-frame run under 0.1 % inside the scene is the deliberate pause (48.33, 1.71 s), and the next is 0.75 s (56.5). |
| 3 | The Vulture listens | **met, narrowly** | Moving pixels in its box during the Eelman's lines: 4.90 % (64.3–71.1), 5.27 % (73.0–75.8), 4.68 % (79.5–81.7), 5.89 % (97.4–99.7), 4.98 % (106.0–110.1), 4.26 % (120.1–123.1), 2.46 % (148.8–151.0) and 2.45 % (154.3–155.8). Head turns land within 0.5 s of "all by myself" and "Nobody drew that part" (73.97, 74.13, 74.63; 6 fps strip). But the head changes pose all the time, with 4.7–6.9 motion peaks a second in the meeting and Boundary wides. So a turn lands near every word, key or not, and it reads as a bird's twitch rather than an answer. |
| 4 | Reaction close-ups; the Eelman hears the answer | **met, narrowly** | There are two listener close-ups of the Eelman. The first runs 94.17–95.86 (1.69 s, moving 4.09 %) on "You look like an eel in a hat", which ends at 95.10. The second runs 176.71–178.29 (1.58 s, 2.52 %) on "Something did.", which runs 176.58–177.50. Overlap with the other's words is 0.93 s and 0.79 s, against 1.0 s asked. During the answer (171.45–174.7) the Eelman's head box moves 4.87 %, against a control of 0.00 %. His head tilts up toward the receiver and the line at 172.0–173.3 (3 fps strip). |
| 5 | The answer and "Us?" can be heard | **met** | The recogniser returns "Is anybody on the line?" at 171.54–172.44, "Us in here." at 126.02, and "More vultures, one on every pole." at 139.12. In 300–3400 Hz the answer sits at −21.4 dB against −61.3 dB in the gap before it, which is now silence. That is 40 dB over the gap, and 4.2 dB *louder* than the Eelman's own call (−25.6 dB). It is band-limited: −27.8 dB above 3.4 kHz against −18.8 dB for his voice. |
| 6 | The Eelman is the series' Eelman | **partly met** | The hat is now a pointed cone: about 61 × 57 px in the close-up at 95 s (ratio 1.07), 33 × 28 px in the hole and 27 × 25 px on the piece (56.6), and about 28 × 29 px in the soapstone drawing. So "at least as tall as its base is wide" holds everywhere, narrowly in the drawing, and the drawing, hole and piece share one hat. The side-by-side with the pilot does not match: see section 4. |
| 7 | Words and picture agree | **met** (the chair narrowly) | On "He has built a chair, and turned it to face the sky" (148.76–150.98) the chair is tipped back about 35°, its seat open to the upper right (148.5). In the throne close-up it is about 50°. On "There are faces in the iron!" (130.04–132.72) the faces are set in rust-orange riveted plates (135.0), which also meets rule 8's "faces look out of iron". |
| 8 | The workshop does not open frozen | **met** | The longest run under 0.1 % moving in 6–32 s is 0.71 s (31.29). The lowest 6 s window there averages 0.64 % (25.96). |
| 9 | Stray plate lettering | **met** | I found no letter-like marks at the top of the wall (121.5, x 340–620, y 240–320) or at the lower left of the Kingdom Come wide (147.5, x 60–300, y 370–440), at 3×. I found none in the wall close shot (135.0) either. |

**Whether the repairs read, not just pass.**
- **The cut (repair 1).** It now reads as one object. At phone size the sequence is: a pale eel-with-hat outline; a black kerf creeping along its back; a clang; then a solid figure filling exactly that outline. The piece is an engraved Lavater head with sideburn hair, the striped cone at the drawn hat point, a mottled Yarrell body and a black barb at the drawn tail. That is a collage transformation, and the clang covers the seam: line becomes engraving at the instant the steel comes free. The cost of the known constraint is visible if you look for it. The torch cuts only the top line, and the lower soapstone line simply vanishes in the same frame the piece appears (frames 1139 → 1140). A stranger sees "the drawing came free". A careful viewer sees half of it cut. I judge that it reads as drawn, cut and freed as one thing.
- **The look (repair 2).** It lands. The eel turns through an edge-on frame, cut-paper style (57.75), rises, and holds the eye toward the Vulture, while the glide rises about six semitones beneath it (206 Hz at 58.0 to 294 Hz at 61.5). The Vulture does not look back. It is still (0.01 % in its box) for the whole of 56.6–62, which suits a meteorite that "refuses to hurry". The picture now plays what round 1 said only the sound played.
- **The Vulture's listening (repair 3).** It passes on numbers, but it reads as nervous idling. In 4 s of the meeting wide (72.8–76.8, 6 fps strip) the head points right, up, left and right again about ten times. Klapaucius listens with one slow turn. The same twitch carries on while the Vulture itself is the subject, so it does not yet single out the Eelman.
- **The reaction close-ups (repair 4).** Both are real listener shots that hold across the end of the line and into the beat after it. The second, the Eelman hearing "Something did.", is the better of the two. He is small, black and unsure in a close-up, and that is the series' theme in one shot. The shortfall against the letter of the test is 0.07 s and 0.21 s.

## 1 · The held scene against the ekphrasis

`invariants.json` reports K1–K5 all ok on frames 768–1487.

My onsets agree:
- the clang at scene 15.494 (34.6× the median flux);
- the pierce at 15.993 (0.85 of the clang);
- the wings at 24.497 (0.70).

During 17.6–23.8 the largest onset is 0.22 of the clang, at 18.09: a faint low event, with its energy near 160 Hz, as the head first lifts. After it nothing rises above 0.034. Above 200 Hz the mix sits at −87 to −88 dBFS from 18.5 to 22.5, so the line moves in true silence. Round 1 had nothing over 0.009 at the lift. If the 18.09 sound is meant, as the line's first breath, it is apt. If not, it is the only dent in the silence. Below 200 Hz there is an infrasonic drift: a mean offset of 0.0086, about −41 dBFS, over 51–55 s. It is inaudible, but it makes a plain RMS meter read the silence at −40 dB.

| ekphrasis | on screen (scene s) | reads? |
|---|---|---|
| "A hand draws a line on it in soapstone: a profile with sideburns and a pointed hat, a long body, a barbed tail." | 0.25–4.0: the engraved hand draws a closed pale outline with a hat point, a head bulge, a long wavy body and a three-pronged tail (36.0). | **Yes**, as an eel in a hat. The "profile with sideburns" is not legible in the soapstone; it arrives with the piece. |
| "The torch comes on and follows the line exactly, corner to corner, hissing, throwing sparks." | 5.0–15.0: the flame walks the outline's back from the hat to the tail, and the black kerf grows behind it (46.9). | **Yes**, along the top edge. The underside is never cut. |
| "The torch goes out. The piece drops free with a clang." | 15.5: the outline becomes a solid engraved Eelman that fills it (92 % of the kerf within 3 px of its edge), and the lower soapstone line vanishes. | **Yes.** The drawing is what comes free. |
| "One last touch of the flame pierces an eye. The hand goes away." | 16.0: a white eye appears under the torch tip; the hand is gone by 16.25. | **Yes.** |
| "For a moment nothing moves. Then the line lifts its head by itself." | 16.33–18.04 still (1.71 s), then the head rises. | **Yes.** |
| "It slides off the plate, away from where it was drawn, in silence." | 18–20.7: the eel slides right and leaves its own Eelman-shaped hole, hat and all (51.5, 53.0). | **Yes, still the best image in the film.** |
| "It goes over the edge of the bench and up to the foot of a pole." | 20.7–23.0: it tips off the bench end and lies below the pole. | **Yes.** |
| "A vulture comes down out of the sky and settles on the pole." | 24.0–24.5: a rigid green cut-out drops in from the top right; the wing sound lands at 24.5. | **Yes, abruptly**, as in round 1. A meteorite falling suits it. |
| "The eel looks up at it through the eye that was cut." | 25.5–30.0: the eel turns to face the pole, lifts its head, and ends with the eye on the pole side (61.95); the glide rises under it. | **Yes.** |

**Does the law read?** Both halves now do.
- **Fidelity:** the piece is the drawing.
- **Departure:** the piece leaves the drawing behind as a hole and goes where nothing was drawn, to the foot of a pole, to look up.

"A line cut free does not have to follow its drawing" is visible without the caption.

## 2 · Storytelling and the double act

**The shape, in order:**
- card, 0–6;
- workshop, 6–32;
- held scene, 32–62;
- meeting, 62–104.17;
- Boundary, 104.17–146.38;
- Kingdom Come, 146.38–185.46;
- interlude, 185.46–200.46;
- card III, 200.46–206.46;
- credits, 206.46–220.46.

It is 3:40 long. Every passage in the brief is present, in order. The writing is unchanged, and it is still the best in the series.

**Staging has improved.** Listener close-ups now exist (94.17, 176.71). The Eelman reacts to the answer before he speaks. The Vulture moves in every wide.

**Staging is still cut to the speaker.** Seventeen of the 24 cuts in 62–185.5 land 0–0.6 s before a line starts. The median shot is 3.04 s. The Vulture close-ups are still one green plate in nearly one framing, eight times (71.33, 82.38, 89.88, 99.67, 123.83, 151.62, 176.29, 180.38).

**The new problem is the eyelines in the meeting.**
- The scene ends at 61.95 with the Eelman facing right, up at the Vulture.
- At the cut to morning (62.0) he lies on the other side of the pole facing left, toward the plate.
- He holds that facing on every line of the meeting wide (64.3–82.3, 2 fps head strip), including "And here I am, at the foot of your pole. Who are you?" (79.46–81.68).
- The Vulture, above him, mostly faces right.

The first conversation in the series is played with the two looking away from each other, immediately after a scene whose last beat was the look. In Boundary the staging is right (108.0: the Eelman faces left toward the Vulture on its pole).

**Dead time is gone.** After 6 s, the longest still run outside the archive interlude is 2.42 s (146.38, the Kingdom Come wide opening). The lowest 6 s windows in the dialogue passages average 0.38–0.40 %.

## 3 · Voices and sound (from the recogniser, spectra and levels; I cannot hear)

**Intelligibility.** Script words recovered in order on the final mix:

| speaker | recovered | rate |
|---|---|---|
| Eelman | 175 of 176 | 99.4 % |
| Vulture | 102 of 102 | 100 % |

There is one miss: "A wall!" comes back as "The wall". The recogniser also adds three words:
- "And I saw" (71.64);
- "Well, something did" (176.58);
- "A kingdom come" (156.60).

It hallucinates over the workshop ("I'll see you in the next video", 11.9–30.0) and over the scene's silence ("I'll see you next time", 52.3–54.5). Neither is dialogue.

**Casting (rule 1): met, narrowly on pitch, as in round 1.**

| speaker | F0 (YIN, pooled) | median of line medians | F0 IQR | IQR width | words/s (recogniser spans, pooled / median line) |
|---|---|---|---|---|---|
| Vulture (am_liam) | 120 Hz | 120 Hz | 109–147 Hz | 38 Hz | 2.73 / 2.98 |
| Eelman (am_puck) | 130 Hz | 131 Hz | 110–151 Hz | 41 Hz | 4.53 / 4.51 |

- The Vulture is lower, by about 1.4 semitones.
- Its range is narrower.
- The Eelman is 1.66× faster (1.51× by median line).

The pitch gap is small enough that a listener should confirm the Vulture reads as the lower voice.

**The mix (rule 5): met.** On the stereo AAC as delivered, integrated loudness is −16.9 LUFS (LRA 14.1) and true peak is −1.6 dBTP. The Seventh Sally measures −16.6 LUFS and −0.7 dBTP.

| passage | integrated |
|---|---|
| card | −26.2 LUFS |
| workshop | −23.8 LUFS |
| scene | −19.1 LUFS |
| meeting | −14.3 LUFS |
| Boundary | −15.1 LUFS |
| Kingdom Come | −16.2 LUFS |
| interlude | −22.3 LUFS |
| card III and credits | −23.2 LUFS |

**The answer.** The dial-tone bed now drops out before the answer:
- 170.25–171.45 is silence, at −61 dB in 300–3400 Hz;
- then "Is anybody on the line?" comes back band-limited;
- then the bed returns at 173.0 (−32 dB).

That is clear, and the recogniser gets it. But the echo is now 4 dB louder in the speech band than the call it echoes. The credits and the narration call it "late and thin". It is late, and it is thin in spectrum, but not in level. I cannot hear whether it reads as an echo or as a second, louder voice.

**The leitmotif** rises under the look at the end of the scene (206 → 294 Hz, 58.0–61.5), so the glide now plays a gesture the picture also makes.

## 4 · The Ernst language

**Collage is the drama in the scene.** The cut is now a real seam. A chalk line on a steel plate becomes, at the clang, an engraved Lavater head on a Yarrell body, and that figure fits the chalk exactly. The hole keeps the drawing's place through the whole meeting, pale by day (62–104), as evidence while he says "Last night I was drawn on that plate". The motif graph is unchanged: soapstone, kerf, free line, mason's line, wall, telephone line, and the line that answers.

**Repair 7 adds real hybrids.**
- **The faces in iron:** Lavater ovals set in rust-orange riveted plates in the rubble wall (135.0). They are better, and they meet rule 8. The wall still shows its mirror repeat at the centre.
- **The tipped Bishop's Chair** on its scaffold beside the telephone pole (148.5). It reads as turned toward the sky.

**Still thinner than the pilot.**
- The meeting and Kingdom Come grounds are soft horizontal ruling.
- Adam and the Metal Men (8.0) are flat brown builder silhouettes.
- The Vulture is a smooth green bird that reads, at a glance, as a crow (72.0).

**The hat, and continuity with the pilot.** The known constraint (nine waypoints on the top line) limits how tall the hat can be while the torch draws it, and I do not fail the film on that. The result:

| | Part II (95 s close-up) | Part III pilot (16 s) |
|---|---|---|
| hat height ÷ base width | ≈ 1.07 | ≈ 1.16 |
| hat height ÷ head height | ≈ 0.55 | ≈ 0.75 |
| where the hat sits | a small cone perched on a flat brim at the crown | rises from the brow across the whole head |
| body | thin eel, no fins, barbed tail | conger with pectoral and dorsal fins, barbed tail |

Identity survives: the black Lavater profile, the striped pointed cone, the eel body and the barb. A stranger would know it is the same character. A viewer watching II then III will see the hat roughly double in area and the body grow fins overnight. That is a mild continuity break, not a different figure. The rice-hat reading of round 1 is gone.

Two points are internal to this film:
- the hat on the free piece is about 20 % shorter than the hat in its own hole (27 px against 33 px at 56.6);
- the body could carry the pilot's fins without touching the score, because its lower edge is drawn, not cut.

## 5 · The carried-over series rules, tested

| # | rule | result | evidence |
|---|---|---|---|
| 1 | Casting | **met, narrowly on pitch** | F0 120 against 130 Hz; IQR 38 against 41 Hz; rate 1.66× (1.51× by median line); recall 99.4 % and 100 % |
| 2 | Listeners react | **met, narrowly** | the Vulture moves 2.45–5.89 % on every Eelman line in a wide; Eelman listener close-ups at 94.17 and 176.71; the Eelman moves 4.87 % while the line answers. The twitch reads as idling; see repair 3 above. |
| 3 | The Eelman shares the frame | **met** | the plate and hole through the meeting; the stakes, wall and faces 104–146; the pole and throne 146–185 |
| 4 | 1924 recordings sound like records | **met as briefed** | *Georgia Railroad* only, filtered under Boundary; not a character theme here |
| 5 | Peak and loudness | **met** | −16.9 LUFS, −1.6 dBTP |
| 6 | Named means wholly in frame | **met** | the chair is skyward on its line; the faces are in iron on theirs |
| 7 | No engraver's signature | **met** | no signature or plate lettering in the round-1 spots or in the corners I cropped |
| 8 | Ashton's real look | **met** | the Vulture is grey-green throughout; faces look out of riveted iron plates |
| 9 | Under 45 MB | **met** | 19.98 MB |

## 6 · The world and rights

Unchanged from round 1, and correct:
- **Ashton** appears only as the engraved catalogue hand, credited as such (212).
- **The answer** is the Eelman's own voice returned, and the credits say "no one else speaks".
- **The archive film** carries its own year and place: "1904 WESTINGHOUSE WORKS, PITTSBURGH" (185.5–) and "1921 NEW YORK" (to about 196).
- "THE KINGDOM 1996" appears only on the drawn Kingdom Come set.
- **The end card** says "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia", and says it is not his work and not endorsed by him.

The interlude still runs back to 1904–1921 to carry 1995 into 1996. That is rhetoric, not rights.

## 7 · Against the bar

**Against the pilot.** It is now at least the pilot's equal and in several ways stronger:
- its held scene is one object from chalk to look, as the pilot's twelve souls are;
- its casting runs the right way round;
- its listeners move and it has reaction shots, which the pilot does not;
- its true peak is clean;
- its motif ends by speaking.

The pilot is still stronger on two points:
- the crispness of its Doré grounds;
- the Eelman's own silhouette, which is the series' first and which this film's hat drifts from.

**Against the Seventh Sally.** The Cyberiad is still stronger on blocking:
- its constructors face each other and the box they argue about (1:48–2:06);
- one points while the other watches.

Here, in the meeting wide, the pair face away from each other. The Vulture's listening is a twitch, not a look.

On sound, intelligibility and loudness the two are level. On surface and on a central scene, this film is stronger.

## Strengths to preserve

- The chalk outline that becomes the engraved Eelman at the clang, fitting the kerf to within 3 px (scene 15.4 → 15.6).
- The hole that keeps the drawing's shape, hat and all, as the line leaves it (scene 18–22), and stays as evidence through the meeting.
- The measured silence while the line moves: −88 dBFS above 200 Hz, scene 18.5–22.5.
- The torch walking the drawing with hiss and sparks (scene 5–15), and the pierce (scene 16.0).
- The turn and the look up at the end, with the glide rising about six semitones under it (scene 25.5–30).
- The Eelman's reaction close-up on "Something did." (176.71–178.29).
- The answer arriving out of silence, band-limited, word for word (171.54).
- The naming exchange, and "Nobody goes up. Things come down." paid off by "Whatever goes up comes down. I did."
- "Every pole gets one. That is the arrangement." (141.80).
- The faces in riveted iron (127.5–137.3) and the tipped chair on its scaffold (146.4–).
- The mix at −16.9 LUFS and −1.6 dBTP.

## Largest gap

The scene now ends on a look, and the first conversation throws it away. From the cut to morning until Boundary, the Eelman faces the plate and the Vulture twitches on its pole, so the double act is born talking past each other. Next in weight is the Eelman's drift from the pilot's silhouette (a smaller hat on a brim, no fins). The score explains the hat. It does not explain the fins.

## Remaining repairs (each falsifiable)

1. **The meeting keeps the look.**
   - **Problem:** the scene ends with the Eelman facing the Vulture (61.95). From 62.0 he faces left, away from it, on every line of the meeting wide (64.3–82.3).
   - **Accept if:**
     - in the meeting wide the Eelman's profile and cut eye face the pole on "Who are you?" (79.46–81.68) and on at least one other of his lines there;
     - the first frame after 62.0 shows him facing the pole, or he turns to it within 2 s of the cut.
2. **The Vulture listens, not twitches.**
   - **Problem:** head pose changes 4.7–6.9 times a second (motion peaks in the head box) while the Eelman speaks (64.3–71.1, 73.0–75.8, 106.0–110.1).
   - **Accept if,** during each Eelman line in a wide:
     - the head box shows at most 1.5 peaks a second;
     - the box still moves at least 1 %;
     - at least one turn toward the Eelman lands within 0.5 s of "all by myself", "Nobody drew that part" or "What does it keep out?" and is held at least 1.0 s.
3. **The reaction close-ups meet the letter.**
   - **Accept if** the Eelman's listener close-ups overlap the Vulture's words by at least 1.0 s: "You look like an eel in a hat" ends at 95.10, so the cut comes by 94.10 (now 94.17, 0.93 s); "Something did." ends at 177.50, so the cut comes by 176.50 (now 176.71, 0.79 s).
4. **The Eelman matches the pilot where the score allows.**
   - **Accept if,** in a side-by-side of the 95 s close-up with Part III at 16 s:
     - the body carries the pilot's fins along the uncut lower edge;
     - the free piece's hat is as tall as the hat in its own hole (now 27 against 33 px).
   - **Or** the series kit records Part II's hat (height about 0.55 of the head, on a brim) as the Eelman's young form, and names the point where it reaches the pilot's (about 0.75), so that Parts IV and V can follow one rule.
5. **The answer is an echo, not a louder voice.**
   - **Accept if,** in 300–3400 Hz:
     - the answer at 171.5–172.45 is at least 3 dB *below* the Eelman's own "Is anybody on the line?" (168.8–170.16; now 4.2 dB above);
     - it is still at least 6 dB over the gap before it;
     - the recogniser still returns "anybody on the line" there.
   - **Or** a hearing listener confirms in writing that it reads as his own words coming back.
6. **Casting pitch (listener check).**
   - **Accept if** the Vulture's median F0 is at least 2 semitones below the Eelman's (now 120 against 130 Hz, 1.4 semitones), with recall still at least 90 % each.
   - **Or** a hearing listener confirms that am_liam reads as the lower, drier voice.
7. **Clean the silence.**
   - **Accept if,** at scene 17.6–23.8:
     - the mean sample value over any 1 s window is under 0.001 in magnitude (now 0.0086 at 51–55 s; a 20 Hz high-pass will do);
     - the level above 200 Hz stays at or below −80 dBFS from 18.5 to 22.5.
   - **And** the onset at scene 18.09 (0.22 of the clang) is either documented as intended (the lift's breath) or brought under 0.05 of the clang.
