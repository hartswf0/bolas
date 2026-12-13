# Method · Kingdom III · Faith in Industry (1996) · pilot

This is SCION 03, Max Ernst, after Clark Ashton's *Mechanical Riverfront Kingdom* (Druid Hill, DeKalb County, Georgia). This is repair round 1, made after the independent critic's review `reviews/round1.md`, which said REFERENCE STRONGER. All fifteen of its repairs are taken, and each acceptance test is measured on the final film (`repairs.json`, written by `build/check.py`).

- **Film:** `film.mp4`. 960×540, 24 fps, H.264 (CRF 21) with AAC stereo. It runs 233.42 s (3 min 53 s): exactly 5602 frames, which is 233.4167 × 24. The file is 53.1 MB.
- **Rebuild:** `python3 build/render.py` rebuilds everything: sound, timing, picture, measurements, stills, ledger, narration and the fifteen checks. It takes about 5 minutes on 4 cores, plus Kokoro the first time.

## Thesis

The machine does exactly what it was built to do. It manufactures unity, exactly twelve. The thirteenth is what it did not count on.

**The telling.** The film follows the user's *Cyberiad* cinema (`../../CYBERIAD.md`):
- A double act argues the machines into view:
  - the Meteorite Vulture, a skeptic who is dry and slow;
  - the Eelman, an enthusiast who is quick and believes in every machine.
- One score (`build/script.json`) drives the voices, the timing, the sound and the picture. Since this round it also drives the cutting: each line names its camera.
- A running caption prints the words along the panel edge as they are spoken.

**The picture** stays in the Ernst collage language:
- one paper and one ink, with a second ink, rust, used only for Number 13's mark;
- nineteenth-century engravings cut and joined into hybrid nouns, set now on found ground: Doré's own skies and plain;
- the hole as the motif that changes function:
  - torn by the Saw, it opens onto Doré's Empyrean (rescue);
  - cut square by the Superstructure, it shows a switchboard (broadcast);
  - sewn by the Stitcher, it becomes a scar;
  - after the scene, every later sky keeps both. At night the scar's thread catches the light, and the interlude cuts into the square: the switchboard of Part IV.

**The shape:**

| frames | seconds | shot | what happens |
|---|---|---|---|
| 0–167 | 0–7.0 | card3 | The year card: III · FAITH IN INDUSTRY · JULY 4, 1996, with the series emblem. |
| 168–664 | 7.0–27.7 | dawn | Doré's dawn sky (Bible Gallery plate 59). Thirteen cars nose to tail, Number 13 at the front with its rust head in the window. *Georgia Railroad* plays on a car radio from the first frame. The shot cuts wide → Eelman close → Vulture close → two-shot → Vulture close → wide. |
| 665–1283 | 27.7–53.5 | machines | Three inserts, cut, not panned. **The Saw** spins, strikes and tears the sky, and souls rise out of the tear. **The Tower** draws a soul up to its tank, again and again. **The Stitcher** sews a cut flap of sky shut. The Vulture's close-ups come between the inserts. The shot ends on the stage, the scene's own layout, with the double act small in it. The Eelman says what each machine is for, never what it looks like. |
| 1284–1873 | 53.5–78.1 | premise | Two-shot, then closes. "Twelve souls. Twelve hooks. Twelve strokes of the Saw." "I count thirteen cars" (Vulture close; it looks down and bobs once per car). The river stops with every car where the held scene will have it. Numerals print 1 to 13 **from the left**; 13 is in rust, over the rightmost car, whose soul is Number 13's rust head. |
| 1874–2348 | 78.1–97.9 | rites | Close on the road, with the Vulture in the foreground on its pole. **The Bearing of the Burden:** Yarrell's weir comes down on chains and lands on two roofs; those cars sag 4 px and the river slows from 11 to 4 px/s. **The Consecration of Commuters:** light is ruled down onto the windows, and each soul gets a halo that stays. Then "Hush": the river stops. |
| **2349–3068** | **97.875–127.875** | **scene** | **PAE-10, The two holes in the sky, held frame for frame (score frames 0–719).** There is no dialogue. The caption prints the ekphrasis. The voice on the line now says Lehman's *Royal Telephone* words, band-limited and low. |
| 3069–3795 | 127.9–158.2 | aftermath | The argument, cut between the two-shot and closes. "I saw thirteen": the Vulture shrugs and turns its head away, and *John Henry*'s departure phrase answers in the pause. "It did. And so did Number Thirteen." "Built to do what?" "To go home" (the Vulture turns away and looks up). The Eelman turns its whole body away: "Then it was not exactly twelve." |
| 3796–4094 | 158.2–170.6 | thirteen | Under *John Henry*, Number 13's car (rust head in the window, broken line trailing) pulls out from the front of the queue and leaves while the Vulture, in the foreground, says "Number Thirteen swallowed the hook, and broke the line." Closes. The rest of the river moves on. |
| 4095–4785 | 170.6–199.4 | scar | Night under Doré's night sky (plate 44). The torn hole is lit from behind; the scar's five stitches are lit thread. Closes, a two-shot, and the **scar insert**: the square enlarged 4×, the Vulture under it looking up, on "It was sewn shut. The sky keeps its scars." |
| 4786–5193 | 199.4–216.4 | interlude | Archive film, each clip labelled large with its own year and place, and no Kingdom heading: Market Street, San Francisco 1906; Westinghouse Works, Pittsburgh 1904 (a hook, coil winding). At 9.6 s the plate draws in to a small square in a ruled sky. At 10.8 s the film cuts into the square: **a switchboard** (own drawing), its jacks lighting row by row under the Super Dogmatizer's "Central's never busy. Always on the line." Only here does the margin run THE KINGDOM 1997 → 2002. |
| 5194–5337 | 216.4–222.4 | card4 | IV · THE SUPERSTRUCTURE · 1997–2002. |
| 5338–5601 | 222.4–233.4 | end | Two pages of credits under *John Henry*. |

## Made of

**Pictures.** Everything in the picture is either a public-domain engraving, cut and pasted, or the swarm's own drawing in the engraving's language. Every fragment is listed in `sources.json` with its box or polygon in plate pixels and its transformations.

| source | what it gives the film |
|---|---|
| **Lavater**, *Essays on Physiognomy* vol. 2 (London 1789) | 13 shades: the heads of the twelve souls, Number 13 (its head is the rust mark) and the Eelman |
| **Yarrell**, *British Fishes* vol. 2 (1836) | the eels (sharp-nosed, conger, the Muraena for Number 13); the weir vignette (the Burden) |
| **Yarrell**, *British Birds* vol. 1 (1843) | the Egyptian Vulture. It is cut along its contour; the head is cut separately and the lower mandible is cut from the head, so it can turn, nod and open its bill |
| **J. T. Henry**, *Early and Later History of Petroleum* (1873) | the derrick: the Control Tower's lattice |
| **Singer** machine of 1851 (*Scientific American*) | the Stitcher's body and needle bar |
| **Doré**, *Paradiso* 31 (1868) | what the torn hole shows |
| **Doré**, *Ancient Mariner* (1876) | the sea strip: the Mechanical River |
| **Doré**, *The Doré Bible Gallery* (Philadelphia, Henry Altemus, [1890?]; archive.org `dorbiblegaller00doruoft`, NOT_IN_COPYRIGHT) | **new this round:** the day sky (plate 25), the dawn sky (plate 59), the night sky (plate 44) and the hill (plate 59's plain), replacing the builder's ruled sky and hill |

- **Own drawing** (listed in `sources.json`): the hill crest and grass ticks, stakes and chains, saw blade, poles, needle mast, tank, hook, cars, numerals, the square and its stitches, the switchboard (in the square and close in the interlude), rays and halos, the Eelman's hat, barbs and mouth, the card, caption and frames.
- **Archive film:** three clips from the A Movie trims, copied with their provenance into `sources/film/`. They are US public domain (1904 and 1906). The fourth clip (the machine aisle) is no longer used and was removed.

**Words.**
- The dialogue is written for this film (`narration.txt`). It was rewritten this round:
  - The Eelman argues what each machine is *for* ("It opens the sky and lets the souls out"); it no longer names what is on screen.
  - The maker is always "the builder", offstage.
  - Number 13 is always named where "he" would be ambiguous. "He" is the builder only in the dawn and night lines, and Number 13 only in "Where is he going? / Where he was going before", straight after he is named.
  - Load-bearing words were reworded until the recogniser returns them: "I saw thirteen", "the Sky Saw", "It was sewn shut", "a soul in it".
- Four short phrases from Ashton's marker are quoted and credited on the end card. Ashton is never voiced, drawn or imitated.
- F. M. Lehman's hymn *The Royal Telephone* (1919, public domain) gives the Dogmatizer's line and the words on the line in the held scene.

**Voices.** Kokoro-82M v1.0 (Apache-2.0) through kokoro-onnx.

| character | voice | speed | effect |
|---|---|---|---|
| the Vulture | **am_santa** (was am_onyx, which is Pugg's voice in the Sixth Sally; am_santa is the one American male voice used in no Cyberiad script) | 0.86 | dry, panned left |
| the Eelman | am_puck | 1.06 | tin: a 3.1 ms comb, panned right |
| the Super Dogmatizer | am_michael | 0.92 | telephone band |

**Sound.** `build/build_sound.py` makes all of it from the score. The stems are beds and effects, voices, and the held scene.
- In each shot the bed is scaled so that its loudest 400 ms sits at least 10 dB under the median line.
- Beds and voices go to −17 LUFS integrated (BS.1770, `leitmotif.lufs`, checked against ffmpeg's ebur128) through a 5 ms look-ahead limiter at −1 dBFS.
- The held scene is laid alone at −20 LUFS through the same limiter. Its onsets keep ratios of 12.7–24.8× (I5).

**Music.**
- **_Georgia Railroad_** (Tanner & Puckett, 1924) is the road. It plays on the car radio from the first frame of the dawn (recording s 22–43) and under the interlude.
- **_John Henry_** (1924) is Number 13:
  - one plucked note at 18.0 s in the scene;
  - **new:** its departure phrase (recording s 3.0–7.5) in the pause after "I saw thirteen". The 9.2 s slot stays silent.
  - the departure;
  - the end card.
- Everything else is synthesised. New this round: the switchboard's relay clicks, one per row of jacks.

**Code.**
- `build/render.py` runs everything.
- `build/lib/shots.py` is the cutting and acting:
  - `cuts`, `cam_at` (the camera list read from the timing);
  - `vpose` (the Vulture's acting from its lines), `vulture`, `eelman`;
  - `close` (the close setups);
  - the shots.
- `build/lib/kit.py` adds `vulture_parts` / `vulture_head` (bill and turn) and `eelman_mouth`.
- `build/lib/world.py` lays the found skies and hill.
- `build/lib/scene.py` holds the held scene. New this round:
  - the lean leading the swing;
  - the rust mark;
  - the lit scar.
- `build/lib/stage.py` holds the geography, now with the release drift.
- `build/check.py` holds the fifteen acceptance tests.

## Measured

Everything here was measured on the final `film.mp4` by `build/render.py`.

| measure | result |
|---|---|
| frame count | 5602 counted by `ffprobe -count_frames`; 5602 expected (233.4167 s × 24). **ok** |
| held scene | frames 2349–3068 = score frames 0–719, 720 contiguous frames, start 97.875 s (`invariants.json` → `scene_start_frame` 2349) |
| **I1** (events) | ok: 30 of 30 within ±0.25 s. The largest offset is 0.083 s. |
| **I2** (unison) | ok:<br>– together_min 0.018;<br>– before 0.558, after 0.647;<br>– held 0.036;<br>– released 0.614 |
| **I3** (holes) | ok:<br>– hole 1 open 100 % after 2.6 s and on the last frame;<br>– hole 2 absent before 13.4 s and after 24.6 s;<br>– hole 2 above hole 1 |
| **I4** (Number 13) | ok:<br>– correlation with the twelve −0.21, mean apart 0.91;<br>– hook above it 100 %;<br>– absent before 17.75 s |
| **I5** (sound; `ffmpeg -ss 97.875 -t 30` from film.mp4) | ok:<br>– 12 strokes and 5 stitches, ratios 12.7–24.8× the local median;<br>– the 9.2 s slot: 0.016 of the median stroke, ratio 0.90 (empty) |
| **all_ok** | **True** |
| speech gate (faster-whisper small.en on the film's audio, ≥ 0.90 per speaker) | – Vulture 0.974 (75/77);<br>– Eelman 0.990 (101/102);<br>– Dogmatizer 1.0 (5/5);<br>– overall 0.984.<br>**Passes.** No words are recognised inside the held scene: the voice on the line is band-limited and low. |
| loudness | −17.5 LUFS integrated; scene −20.1 LUFS; peak −0.1 dBFS after AAC |
| turn-taking | median pause between speakers 0.50 s (IQR 0.45–0.60), against 1.00 s in round 0 and 0.62 s in the Sixth Sally |

The Meter was fed `lab[::2, ::2]` for the 720 scene frames only, with the label rows under the caption strip zeroed.

**The fifteen repairs**, each measured by `build/check.py` (`repairs.json`). Times map the critic's round-0 times to this timing by what happens there.

| # | repair | measured | |
|---|---|---|---|
| 1 | The Vulture acts | Moving pixels in its box (240×135, threshold 12) during each of its 22 lines: at least 1.3 %, at most 7.1 %. It is on screen for all 22. Key stills 1 s apart: "I count thirteen" head −20.5° → −14.2° (it bobs as it counts); "I saw thirteen" faces right → left (turned away, 174°); "To go home" right → left, looking up. | ok |
| 2 | Pacing | Over 7.0–199.4 s: longest stretch under 0.1 % moving pixels 1 s; median shot 3.25 s (51 setups, from the edit list), 3.33 s (46 cuts, by detector); mean 3.8 s. All three key lines are in a Vulture close-up. | ok |
| 3 | Rites readable | The weir lands at 83.2 s and is fully down on two roofs (still at 84.0 s). Those cars sag 4 px; the river slows from 11 to 4 px/s. Consecrated still at 92.1 s against the pre-rites still at 81.4 s: mean change in the halo zone 39–57 grey levels on all five cars in frame. | ok |
| 4 | Number 13 continuity | The count's 13 is over car 12, the 13th from the left. In the scene at 12.0 s the only car keeping its soul is car 12, 13th from the left. Rust-ink pixels: premise 296, scene 12.0 s 112, scene 20.83 s 724, departure 440. The mark is the same throughout: Number 13's head, Lavater's shade 13. | ok |
| 5 | Scar at night | At 480×270, at 183.0 s ("It was sewn shut", scar insert), the five-stitch square has contrast 109 grey levels against 67 for the torn hole's rim. In the night wide shot the scar alone is 88. | ok |
| 6 | Interlude | The archive runs 199.4–210.2 s with only its own year and place. The Kingdom heading and years appear only from 210.2 s, over the switchboard (210.2–216.4 s). The Dogmatizer's line (210.4–213.3 s) is under the switchboard. | ok |
| 7 | Recognition | "saw 13"; "First, the sky saw, it opens the sky…"; "It was sewn shut. The sky keeps its scars"; "…why the square was sewn shut"; "And every car has a soul in it". | ok |
| 8 | Mix | −17.5 LUFS integrated. Speech minus bed: dawn lines 13.5 dB, departure lines 18.4 dB. | ok |
| 9 | Leitmotifs | Centred-chroma match with the recording, aligned against shifted: *John Henry* after "I saw thirteen" (133.5 s) 0.354 vs 0.169; at the departure 0.391 vs 0.178; *Georgia Railroad* under the dawn river (from 7.0 s) 0.736 vs 0.449. The 9.2 s slot is untouched (I5). | ok |
| 10 | Release spreads | Spread of the twelve: 327 px at 23.83, then 528, 575 and 656 px at 25.33, 25.83 and 26.33. At most 3 souls overlap the Control Tower in 24.43–27.03. | ok |
| 11 | Sway | Lean at 480×270 is the lower half's x minus the upper half's, less each soul's own rest shape. Scene 10.0: mixed (5 one way, 6 the other, 1 upright). 11.0: all twelve the same way. 12.5: mixed (4 one way, 8 the other). The lean leads each soul's swing by an eighth of its period, so it unifies exactly at the unison. Sway amplitude 25.9–26.0 px at 960. | ok |
| 12 | Found engraving | Regular ruling, as the vertical spectral peak against the median, in the scene 5.0 s frame: sky 1.7 (round 0: 16.2), hill 1.6 (round 0: 9.5). At scene 16.0, found engraving is 91 % of the frame, even counting all of the Tower and Stitcher as drawn. | ok |
| 13 | Voice on the line | It is Lehman's words in the Dogmatizer's voice, band 320–3000 Hz, repeated. The mix's 300–3000 Hz log spectrum correlates with the laid voice at 0.787, against 0.474 shifted. The voice's centroid moves between 617 and 1035 Hz (p10–p90). Spectrogram: `stills/spectrogram_line_voice.png`. I5 ok. | ok |
| 14 | The Eelman argues | No Eelman line names blade, pole, derrick, tank, needle or mast. After the scene, its body turns at 153.7 s and then it says "Then it was not exactly twelve." (154.2 s), against its own "Exactly!" | ok |
| 15 | "He" | "It did. And so did Number Thirteen." (heard "…so did number 13"); "Number Thirteen swallowed the hook, and broke the line." (heard "Number 13 swallowed the hook…"). | ok |

`check.py` compares with round 0 (repairs 12 and 13) using a round-0 frame and the round-0 scene audio kept in the session scratchpad. Without them those two comparisons are left out. It reads `build/tmp/boxes.json`, the double act's box in every frame, which only a render writes.

## Judged, not measured

The builder cannot judge these. An independent critic should watch at normal speed, with sound, before reading anything else.

1. **The acting.**
   - Does the Vulture now read as a performer? Look for the bill opening on its words, the head turns on "I saw thirteen" and "To go home", the shrugs, the counting bobs, and the hop between poles from one close-up to the next.
   - The head turn is a mirrored cut through edge-on (a collage move, not a 3-D turn). Does it read as turning, or as a jump?
   - The Eelman's mouth is a wedge cut through the black shade. Is it visible at phone size? Does its lunge and its last-line turn read as a change of mind?
2. **The cutting.** The median shot is now 3.3 s. Is it too busy now? Do the close-ups on Doré's sky feel like the same world as the stage?
3. **The rites.** Does the weir landing on the roofs, with the sag and the slowing, read as a burden *laid on* the commuters? Do the halos read as a consecration that the Vulture's "Nobody asked them" can mock?
4. **Number 13.**
   - Does the rust head connect, for a stranger, the 13th car in the count, the car that keeps its soul, the rust-headed eel under the hook, and the car that leaves?
   - Number 13's car is now at the front (right) in every passage. Is that legible as one character?
5. **The release.** Do the twelve now drift apart and come home on their own paths?
6. **The scar insert** (183 s). Does the enlarged night sky read as engraved, or as blurred? Is the Vulture looking up at it the image the line needs?
7. **The interlude.** Does cutting into the square, to the switchboard under the voice, point at Part IV without needing explanation?
8. **The ground.** With Doré's skies and plain everywhere, is the stage now dominated by found engraving? Or do the stretched skies in the close setups and machine inserts look like enlargements?
9. **Sound** (spectra only, as before):
   - Is the voice on the line now visible as speech in a spectrogram of the scene?
   - Is *John Henry*'s phrase after "I saw thirteen" legible?
   - Does the mix at −17.5 LUFS keep the beds clear of the words?
10. **Rights and tone.** Nothing should look like Ashton's actual sculptures. The end card separates his work from this proposal, and the credits say Druid Hill, DeKalb County, Georgia.

## Known limits

- **The acting is cut-out acting.**
  - The head turns by mirroring.
  - The bill opens on loudness, not on phonemes.
  - The Eelman's mouth is a wedge.
  - The Vulture's movement inside its box during its wide-shot lines is 1.3–1.5 %, just over the 1 % asked: at that size it acts mostly with its head.
- **The close setups stretch Doré's skies.** In the machine inserts the day sky is stretched vertically 1.26× to reach the low horizon. The scar insert enlarges a 240×135 region of the night sky 4×, so its ruling is soft there.
- **The release paths** now bow outward. Two or three souls still pass in front of the Tower on their way to the cars on its right.
- **Recognition:**
  - "nose to tail" still comes back as "knows to tail";
  - "Exactly how much?" loses its first word;
  - "Number Thirteen was a fault" is heard as "13 was a fault".
  - The gate passes per speaker (0.974, 0.990, 1.0).
- **The film is 53 MB** at CRF 21. The cutting and the found skies cost bits.
- **The archive film stands in for 1997–2002 only thematically.** It is now shorter (10.8 s), and the bridge to Part IV is carried by the switchboard.
- **The rendering is not the Cyberiad's.** It is Python/NumPy, not a browser canvas, and the script is `script.json`, not `script.js`.
- **The rebuild leaves derived files in `build/tmp/`** (voice cache, mix, box log). They are not kept in the folder.
- **Not checked by an independent critic** (by instruction). Every judgment above is open.

## What the series reuses

`build/series/` is documented in `build/series/README.md`.

| module | what it gives |
|---|---|
| `card.py` | the year card; the end card |
| `voice.py` | the Kokoro cast voices and effects, with a cache; the per-speaker speech gate |
| `leitmotif.py` | – the leitmotifs;<br>– `recording()` cuts of the two 1924 recordings;<br>– radio, reverb;<br>– **`lufs()`** and **`limit()`** for the −17 LUFS mix |
| `caption.py` | the running caption |
| `interlude.py` | – toned, framed archive film labelled with its own year and place;<br>– the draw-in to the square;<br>– **the cut into the switchboard**, the only place the Kingdom's heading and years are printed |

Beyond the kit, the series keeps:
- **The apparatus:** `script.json` (with `cam`, `key` and `cut` cues) → `build_sound.py` → `timing/*.json` → a picture that reads the timing and cuts on it.
- **The double act as performers:** `kit.vulture_parts`, `kit.eelman_mouth`, `shots.vpose`, `shots.vulture`, `shots.eelman`, `shots.close`.
- **The found ground:** `world.sky`, `world.sky_dawn`, `world.sky_tall`, `world.ground_v`.
- **The sky that keeps its scars:** `scene.scar_only(P, lit=…)`, `scene.hole1_masks(1.0)`.
- **The checks:** `build/check.py`, the pattern for measuring a critic's acceptance tests on the final film.
- **The rights ledger pattern:** `build/ledger.py`.
