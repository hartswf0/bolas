# Prologue · The Found Earthwork (1845 – 1984) · SCION Ernst · method

`film.mp4`: 132.42 s, 3178 frames at 24 fps, 960×540, H.264 + AAC stereo 192k, 18.6 MB. `python3 build/render.py` rebuilds everything in about 5 minutes with one worker under `nice -n 5`.

## Thesis

The hill is told as a map, and the map is what takes it. The same instrument that describes the rise (the drawing pen on a survey sheet) also draws the road that cuts it and the line that sells it. The film's one motif is **the line**, repeating in changed function:
1. the contour, which shows the hill;
2. the road's edge, which cuts it;
3. the lot line, which owns it.

The narrator, a star (the Meteorite Vulture before it fell), names the three lines in one sentence over the plan, and each is re-inked in clay as it is named.

**Ernst's hybrid** is the land as an anatomy plate. The bank the road leaves is Gray's *Sectional View of the Skin* (1860), set into an engraved elevation as "Fig. 2. The foot of the rise, cut", with a key (a. the turf, b. the cut, c. the red clay, d. the road, e. the lot line, staked).

**The crossing between engravings** is the river: Luqueer's horse drawing Ware's coach (1875), then Luqueer's express wagon (1890), then Hiscox's motor trap and runabout (1900). They all run on one lane, in one direction, on one sliding strip of Doré's sea. The same river changes its vehicles from one engraving to the next.

**Three beats:**
1. The sheet: night, the rise, the table and instruments, the push into the blank sheet.
2. The held scene: the pen, the road, the river, the stakes.
3. The river: Fig. 2, the plan, the star.

An interlude (Westinghouse Works, 1904) carries the years from 1984 to 1989 and ends on the card I · ADAM · 1989.

**What would make it bland:** a map that only illustrates, with the road drawn as a road and the cars pasted as cars. The friction here is that the survey's own marks (contour, hachure, straightedge, stake symbol) do the cutting, and that a dissection plate stands in for the ground.

## Made of

**Score and timing**
- One script, `build/script.json`: the cast (V: `am_liam` at 0.8, dry) and the shots with their lines, cameras and cues.
- `build/build_sound.py` speaks the nine lines, places them, rounds every shot to whole frames and resolves the cues. It writes `timing/kingdom.json` (scene start frame **687**, 28.625 s) and `build/tmp/kingdom.wav`.
- The key line's three sentences are found in its own audio, at its two longest pauses (`phrases`). The plan's three re-inkings follow the words as spoken, not hand times.

**The held scene** (`build/lib/scene.py`, 720 frames, from `part-0/score/kingdom-p-score.json` frame for frame)
- A survey sheet: double border, cartouche ("SURVEY OF A RISE / beside a trail / contours in feet, every four / SHEET I"), scale bar and north star.
- Six contour rings, 976–996, drawn by Gurley's drawing pen No. 424 (1884). The pen's nib follows each ring, then dots the crest at 997.
- Hachures heavier on the shaded side.
- A dotted trail.
- The road band. It is surfaced with the sea strip, and its top edge steps up at each blow, cutting the lowest ring and then the second (cut ticks along the edge where it runs inside a ring).
- Traffic from the score's launches, at the score's speeds.
- The lot line, drawn along a straightedge at 24.95–26.25 and staked with four circle-dot symbols at 26.0.
- The star twinkles in the corner in a second ink (patina).
- Every mark that the meter labels is drawn with its label mask. The meter reads the masks at half resolution, with the caption rows zeroed.

**The camera worlds** (`build/lib/shots.py`): each passage is one 2× world (1920×1080) seen through camera rectangles. A push is an interpolated rectangle, a cut is a new one, and every setup drifts in slightly.
- **Night:** Doré's plate-44 sky, the rise hatched in clay, the star in light patina.
- **Table:** Gurley's transit (its tripod legs drawn), level, rod and chain around the blank sheet. The blank sheet is the held scene's frame 0 without the pen. The push ends on the sheet's exact rectangle, with the pen at the first ring's tip, so the cut into the held scene is a match cut.
- **Fig. 2:** the elevation with datum lines and heights, ghost contours, the skin as a bank (tiled with its seams shown, in clay), the stakes and the lot line, the letters a–e, and traffic nose to tail.
- **Plan:** the held scene's last frame, with the traffic nose to tail.

**Inks:** one paper and one ink, as in the series, plus two second printings:
- clay, for the cut bank and the lines as named;
- patina, for the star.

**Sound**
- **Held scene** (`lib/scene_sound.py`): the hill's drone (30.9 Hz) and the pen on paper for each ring. One blow per widening (pick, tamper, steam hammer, heavier steam hammer). A river hum in 60–300 Hz that steps up at each widening. A smooth swell for each vessel, all normalised to the same in-band energy. *Georgia Railroad* (Tanner and Puckett, 1924): 2.9 s, far off, when the road first carries traffic. The pen along the straightedge, and a mallet on the stake.
- **Elsewhere:**
  - the night drone and wind, a bell for the star, the chain laid down;
  - the river at full flow, ducked under the narrator;
  - a projector gate and forge blows under the archive film;
  - synthesis only under the credits.

**Level**
- The talk and the beds go to −17 LUFS with a 5 ms look-ahead limiter (0.70).
- The held scene goes to −20 LUFS on its own, through a new true-peak limiter (`limit_tp`, 4× oversampled, −4.0 dBTP).
- The whole mix goes through the true-peak limiter once more.

**Sources** (`sources.json`; all public domain by US publication before 1931, signatures cropped or painted out per plate)
- **Engravings:**
  - Gurley 1884: transit, level, rod, chain, pen;
  - Gray 1860: skin;
  - Luqueer [1890]: horse, wagon;
  - Ware 1875: coach;
  - Hiscox 1900: trap, runabout;
  - Doré: Bible Gallery sky and plain, and the *Mariner* sea.
- **Archive film:** Westinghouse Works 1904, *Welding the Big Ring* and *Steam Hammer*. It is labelled "1904 · WESTINGHOUSE WORKS, PITTSBURGH" under the plate. The Kingdom heading and years are printed only inside the square, over the film's own Fig. 2 at night.
- **Recording:** *Georgia Railroad* (1924).
- **Voice:** Kokoro.

## Measured

All measured on the delivered `film.mp4` unless noted (`invariants.json`, `speech.json`, `checks.json`).

| gate | result |
|---|---|
| **K1** events on time (±0.25 s) | pass. Rings dt 0.10–0.13 s, crest 0.033, trail 0.083, the four widenings 0.042 each, first car 0.125, staked 0.000 |
| **K2** the foot, never the top | pass. The road only climbs; lowest ring keeps 0.742, second 0.895; rings 3–6 change 0.0 |
| **K3** the river runs | pass. Cars per second by era 0.5 / 1 / 2 / 4; left to right 0.973; on the road 1.0 |
| **K4** crest holds, hill becomes a lot | pass. Crest drift 0.0, present 1.0; lot absent before 24.9, present from 26.0; span 0.771; straightness residual 0.0034 |
| **K5** heard (sound_report on the scene cut from the film) | pass. Onsets at the blows and the staking, at 107 / 28 / 21 / 27 / 25 times the local median flux. Hum by era −31.7 / −28.4 / −24.8 / −21.2 dB; steps 3.3 / 3.6 / 3.6 dB (10.5 over all four); 9.2 dB over the quiet |
| frame count | 3178 counted by ffprobe = 132.4167 s × 24 |
| loudness | −17.8 LUFS integrated |
| true peak | −3.4 dBTP (ffmpeg ebur128, peak=true, on the AAC as delivered) |
| size | 18,573,729 bytes (17.7 MiB) |
| speech gate | narrator recall **0.98** (49 / 50 content words; faster-whisper small.en int8). The one miss is the first "before", spoken 9.4 s into the film just before the line window |
| narrator | F0 median 119.2 Hz, IQR 23.5 Hz (184 voiced frames on the film), 3.00 words per second, 9 lines |
| casting rule, against a reference | pass, against the series Eelman rendered alone (`am_puck` 1.0, pitch 1.08, `tin`, all 24 of his Part IV lines: 148.5 Hz, IQR 24.9 Hz, 4.13 words/s). Lower: yes. Range no wider: 23.5 ≤ 24.9 (narrow margin). Rate ratio 1.38 ≥ 1.3 |
| series rules (`checks.json`) | pass. No year box over any archive frame, and the box present in every frame of the square. One speaker, `am_liam` 0.8, 9 lines of ≤ 20 words. No narration and no recognised words inside the held scene. 720 contiguous frames from 687 |
| determinism | two runs of `build_sound.py` give a bit-identical WAV. The picture is a pure function of frame and timing (fixed seeds) |

## Judged, not measured

- **Looked at by the builder in stills and probes (33 stills, `stills/contact.jpg`), not at normal speed.** Nobody here can hear, and no independent critic has seen it; that review is done separately.
- **The match cut** from the table push into the held scene: same sheet, same pen position.
- **Fig. 2 reads as a dissection plate of the ground.** The clay band carries the skin's papillae and ducts. Whether that reads as anatomy or as texture is for the critic.
- **The plan's three re-inkings make the motif legible:** rings, then road edge, then lot line, each in clay while named.
- **Signatures:** the transit's is below the crop, the level's and the horse's are painted out, and Gray's lettering is outside the crop. Checked by eye on the plates and stills.
- **Nothing passes as Druid Hill or Atlanta.** The hill, road and survey are unnamed and drawn, and their numbers are the film's own. The archive film carries its own place and year.
- **The ekphrasis caption:** its traffic paragraph is set where the traffic happens (between the widenings), not after them. This is a choice for picture–caption sync, and it reorders the text.

## Known limits

- **The casting rule is a two-voice rule, and the Prologue has one voice.** It is checked against a rendered Eelman reference. The range condition passes by 1.4 Hz, which is within the noise of this statistic. Getting there took rewording the lines into short sentences, as Part IV's Vulture speaks. Measured first: the original comma-chained lines gave IQR 32–38 Hz on the voice alone. The reference itself is choice-dependent: twelve of the Eelman's lines gave IQR 36.6 Hz; his whole part gives 24.9 Hz, and the whole part is what is used.
- **The bed is ducked to −17 dB under the lines,** deeper than the series' −10 dB rule requires. At −10 dB the beds hid the narrator's voicing from YIN (63 voiced frames against 197 on the stem).
- **The true-peak margin depended on encoder framing** until `limit_tp` was added. The film is now at −3.4 dBTP.
- **The traffic in the held scene is the score's.** At full flow the 30 px motor cars repeat two engravings nose to tail; they read as a stream, not as individuals.
- **The archive interlude reuses the two Westinghouse 1904 clips** that Part IV also uses (forges, iron). Nothing in the public domain shows 1984–1989 roadwork without passing for a real place.
- **The end credits follow card I** (as in the series), although the brief's table ends on the card.
- **The judgement above is the builder's own, from stills.** The film has not been watched at speed by anyone.

## What the series reuses

Documented in `build/series/README.md`, "What the Prologue added":
- `card.py` fits long names;
- the casting check against a rendered reference for one-voice parts;
- `phrases()` drives cues from a key line's own pauses;
- `world.py` adds the inks CLAY and PATINA;
- `cuts.py`: the river's vessels by era (coach, wagon, trap, runabout, each with a meter label) and the surveyor's instruments;
- `shots.py`: 2× camera worlds, and `render.fit` keeps a moving rectangle inside its world;
- the held scene's frames reused as table and plan;
- `scene_sound.py`: vessels normalised in band, the river hum, the blows;
- `leitmotif.limit_tp` / `true_peak`;
- deeper ducking under a narrator;
- `render.py` keeps the held scene in one segment.
