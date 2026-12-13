# SCION-JOHN-WHITNEY · Harmonic Motion Orchestra. PAE-10, The two holes in the sky

**Film:** `film.mp4` (960×540, 24 fps, 720 frames, 30.0 s, H.264 + AAC stereo, 6.7 MB). **Rebuild:** `python3 build/render.py` (numpy, Pillow, scipy, ffmpeg; about 90 s). It rewrites:
- the film;
- `invariants.json`, `listen.json` and `repairs.json`;
- `stills/` and `phase.png`;
- `sources.json`.

## Thesis
The souls are an oscillator bank, and the scene's law is a statement about phase: **unity may be passed through but never held.** Every moving thing is a point or a line driven by a frequency. The drama is the harmonic structure itself:

- **Differential rates.** The twelve hang in one column under the round hole. Each swings at the score's own rate, 0.50 + 0.03·i Hz, so the line through them is a pendulum wave. It coils one way, straightens, and coils the other way.
- **The single unison.** At 11.0 s the column is one straight rainbow line for an instant. The hole's rim and the sound both answer. Nowhere else in free time does the bank agree in phase.
- **The forced lock.** From 15 to 16 s the voice's line puts strings on the twelve. The held column is grey, small and haloless, and it swings as a rigid rod for 8.4 s: motion without development. Beside it, large bright **ghost** rings in each soul's own colour keep swinging where the soul would be at its own rate. The development is still there, held off the body.
- **The thirteenth** keeps 0.80 Hz against the lock's 0.50 Hz (8 : 5). The hook comes for it and stops above it. An empty ring hangs from the hook on a string, swinging in step with the held twelve, just short of the thirteenth, which swings its own way underneath. The refusal then runs as a red pulse up the hook's line into the square hole, and on to the Stitcher's needle.

**What would make it bland:** twelve dots wobbling with no visible relation between them. The line through the column is what prevents that, because it makes the relation itself the figure.

**Defining passage:** 9.8–16 s. Approach, unison and departure, then the voice turns departure into a rigid hold.

## Made of (all own drawing and synthesis; `sources.json` is an empty list because nothing outside was used)

**Typed boundaries:**
- `build/oscillators.py` reads the score's per-frame phase, sway and out values and maps them to pixel coordinates. It is the motion mathematician's layer and does not draw.
- `picture.py` draws.
- `sound.py` synthesises.
- `render.py` assembles and measures.
- `listen.py` measures the audio.
- `checks.py` measures the critic's repair conditions.

**A waveform for each maker:**
- the souls swing in **sines**;
- the Sky Saw's disc is a **sawtooth** in polar form, and the first hole's rim is sawn with the same teeth;
- the Superstructure's citadel is built of **square waves** (its battlements), and its hole is square;
- the Sky Stitcher's mast bracing and its stitches are **triangle waves** (zigzags).

**The stage (pixels):**
- The round hole is at (300, 140), with its top at y 90. The square hole is at (760, 42), with its bottom at y 78, which is higher.
- The twelve hang in a column at x = 300, one row each, 13 px apart, fastest nearest the hole.
- The thirteenth's station is (610, 300). The hook stops with its tip at y 258, directly above it.

**Picture.** Everything is drawn at 2× and reduced to 960×540. Glow comes from a blurred emissive layer, and trails are line segments accumulated with 0.86 decay per frame.

- **The twelve.** Each has a body in its own hue and a satellite at its phase angle, so its rate can be seen. A fan of threads runs to the hole, and a chord line runs through the twelve.
  - While held, the bodies are grey, small and haloless. The ghosts are 16 px rings in their own hues.
  - When released, the souls drift apart toward the sky above their own cars, still at their own rates, and drop home.
- **The Sky Saw** is a braced mast with a toothed disc on a thrusting arm. The disc spins up and is driven into the hole's rim at each stroke.
- **The Control Tower** gathers souls. It has a stem, a funnel of rotating rings open to the sky, and a 13-place dial for an eye (56 px across).
  - A beam runs from each soul's place on the dial to the soul as it is drawn up.
  - A place is lit while its soul is out.
  - At 9.2 s the hand steps to the empty 13th place, which flashes white. At the same moment the thirteenth soul flares in its car, with a 40 px amber ring: it is kept.
- **The Superstructure's citadel** stands on the ground: a wall, two towers and a keep, with windows scanned at the voice's rate. From 12.9 s a feed line rises from its spire into the square hole, carrying pulses up. The voice's line comes down out of that hole toward the twelve.
- **The hook** of the Redemption Chandelier is 40 px tall: a crown of seven drops, a shank and a barbed J. It rides the voice's line out of the square hole, then drops on its own cable toward the thirteenth.
- **The Sky Stitcher** is a cross-braced mast with a spool and a telescoping needle arm. It sews the square shut from its own side, a fifth at a time.
- **The river and the land:** the river is rippling lines; the cars are dotted outlines with turning spokes; the hill is dotted contours.
- **Text:** the title is large enough to read on a phone (0–1.9 s). The credit sits in the sky at top left (from 28.4 s).

**Sound: the motion transposed nine octaves up (×512).** Pitches are read off the score's own phases, interpolated to audio rate.

- **The twelve** are partials at 256–425 Hz, panned left and right by their own sway. Each is plucked every time its soul crosses the centre of its swing going right.
- **The unison at 11.0 s:** the twelve plucks coincide, and the first hole rings (512–2048 Hz). The ring is triggered by a rule on the oscillator bank: the twelve, all out and free, with phase coherence above 0.97. That rule fires only at 11.000 s.
- **The lock:** all twelve partials glide to 256 Hz, thinner and quieter, and pluck together every 2 s. Under them is a quiet, vowel-shaped 128 Hz voice: one imposed pitch.
- **The thirteenth:** a 409.6 Hz partial with a metallic pluck at 0.8 Hz.
- **The refusal:** the thirteenth's pitch glides up to the first stitch's pitch (409.6 → 1280 Hz) over 20.5–21.4 s, with the red pulse.
- **Strokes:** a noise burst, a metal ring, and a tone at the pitch of the soul being freed.
- **Stitches:** a needle click and a falling series of 1280, 1024, 768, 512 and 256 Hz. Each stitch also cuts the voice and the square hole's hum by a fifth.
- **9.2 s:** a composed rest for the whole orchestra from 8.95 to 9.45 s. No plucks sound there.

## Measured (this film's own label masks and audio, `invariants.json`; all five hold)

**I1, every event within ±0.25 s, found in the picture: holds.**
- hole1 2.00→1.92;
- strokes 1–12 within +0.00 to +0.03 s;
- together 11.00→11.00;
- hole2 13.50→13.54, line 14.50→14.54, locked 15.71→15.71 (the reference is the score's own detector);
- hook down 17.50→17.50, thirteenth 18.00→18.00, hook stops 20.00→20.00;
- Stitcher reaches 21.50→21.67, the largest offset;
- stitches 1–5 within +0.00 to +0.03 s;
- line gone 25.00→25.00, all home 28.00→28.00, the river moves on 28.00→27.96.

**I2, unity passed through and not held: holds.** D at 11.0 = 0.000. Before = 0.44, after = 0.65, held = 0.027, released = 0.72. The score's own values are 0.00 / 0.97 / 0.64 / 0.026 / 0.90.

**I3: holds.** The first hole is present in 100 % of frames from 2.6 s and in the last frame. The square hole is absent before 13.4 s and after 24.6 s, and it is above the first hole.

**I4: holds.** The thirteenth's sway correlates with the twelve's mean at −0.19, and the two are on average 0.91 amplitude apart. The hook is above it in 100 % of frames from 20.0 to 24.4 s. It does not appear before 17.75 s.

**I5: holds.** All 12 strokes and 5 stitches have onsets within 7 ms, each at least 10.06× its local median. At the 9.2 s slot, the peak is 0.086 of the median stroke and 1.15× the local median. The slot's level is −30.0 dB against −24.2 dB for the whole film.

**Listening by measurement (`listen.json`; nobody in this run can hear, and nothing here was heard):**
- **The held passage (17.0–19.4 s):** the dominant peak is 255.8 Hz. The next, 410 Hz, is 13 dB down.
- **The refusal (19.6–21.9 s):** 409.6 Hz and 256.1 Hz within 1.2 dB of each other. The thirteenth stands level with the lock.
- **Released (25–26 s):** the cluster returns (256, 271, 287 Hz …).
- **The unison:** its onset is 1.41× the median free pluck, and its level is +5.7 dB over it.
- **Stereo balance:** it ranges −0.68 to +0.75 while the twelve are held, as one sway, and −0.79 to −0.17 while they are free, where the sways cancel.
- **Loudness by passage:**

  | passage | dB |
  |---|---|
  | river alone | −43 |
  | strokes | −26 |
  | rest at 9.2 s | −33 |
  | free twelve | −27 |
  | lock | −29 |
  | refusal | −25 |
  | stitches | −25 |
  | release and descent | −26 |
  | river moves on | −33 |

**Phase visualiser (`phase.png`):** each soul's sway as a colour raster above D(t), measured against the score's.

## Repairs after critic round 1 (verdict REFERENCE STRONGER; `reviews/round1.md`)
The critic's measurable conditions are measured again in `repairs.json` (`build/checks.py`). Each line below says what changed and why.

1. **The lock read as a climax. Done.**
   - **Cause:** I had drawn the held twelve as the brightest, haloed white objects, and the lock was the loudest held passage.
   - **Picture now:** held souls are grey, small and haloless. Their median peak luminance at 17.0 s is 168, against 255 for the souls at 11.0 s. The ghosts are 16 px rings in their own hues at ring luminance 226, brighter than the held bodies, joined by their own wave line. The strings were dimmed.
   - **Sound now:** the held partials are 60 % thinner, the twelve lock plucks are divided by 4, and the voice and hum are halved. RMS is −25.1 dB at 16.2–17.4 s against −22.1 dB at 10.6–11.4 s. The lock passage overall is −29 dB.
   - **Also:** the sky field's rings turn at one rate while the voice holds.
2. **The hook did not want the thirteenth. Done.**
   - **Cause:** the hook hung on the twelve's line, offset from the thirteenth, with no gesture toward it.
   - **Now:** from 17.5 to 18.2 s it rides the voice's line out of the square hole to a branch above the thirteenth's station. From 18.2 s it drops on its own cable straight toward the thirteenth and stops hard at 20.0 s, its x at the centre of the thirteenth's swing (offset 0 px).
   - **The slot:** an empty ring on a string hangs from its tip. It swings in step with the held twelve and stays about 9 px short of the thirteenth. This is the hoist's place for the thirteenth, unfilled.
3. **The refusal did not send the Stitcher. Done.**
   - **Picture:** at 20.5 s the empty ring flashes red. A red pulse with a tail then runs from the thirteenth up the hook, its cable and the voice's line. At 21.15 s the square hole's outline flashes red (this hole). The pulse arrives at the Stitcher's needle at 21.4 s with a ring, and the boom rises at 21.5 s (score).
   - **Sound:** the thirteenth's 409.6 Hz glides up to the first stitch's 1280 Hz over the same window.
   - **Phone check:** the pulse can be seen on the line in the 480×270 frame at 21.0 s.
4. **The twelve hardly drifted apart. Done to the run lead's constraint; partly disagree with the critic's condition.**
   - **Cause:** each soul's sway shrank with "out" as it came down, and the souls went straight down.
   - **Now:** each soul keeps its full swing at its own rate through the score's descent. Released from 24.4 s (colours back by 24.7 s, strings gone), each drifts apart from the column toward the sky above its own car. It drops into the car only at the end of the score's own descent window. Released D is now 0.72 (was 0.42; the critic asked for ≥ 0.7; the score's is 0.90).
   - **Disagreement:** the critic asked that the twelve stay under the first hole until 26.8 s. The score starts the descents at 25.5 + 0.09·i s and the score is held still. I read "drift apart" as a spread in space as well as in phase, so the twelve leave the column at once, as a widening wave across the sky.
   - **About the measure:** the measured D also counts this spatial drift, as the score's own 0.90 does, because D detrends with a 2 s moving average. The phase alone gives about 0.6–0.78 in that window.
5. **The empty beat was masked. Done.**
   - **Cause:** soul 12's slow climb crossed the dial at 9.2 s.
   - **Now:** the twelve are drawn up within 0.38 s of their stroke (the last arrives at 8.98 s), and a flight leaves only a faint streak. No soul is in flight between 9.0 and 9.6 s.
   - **At 9.2 s:** the thirteenth soul in car 13 flares with a 40 px amber ring, and the dial's empty 13th place flashes white. Both can be seen in the 480×270 frame.
   - **Unchanged:** the score's 1.2 s "out" ramp still governs only the growth of the sway, not the climb.
6. **The square hole was not "higher". Done.** The re-stage puts the square's bottom at y 78 and the round hole's top at y 90.
7. **Collisions. Done.**
   - **The falling line and hook** now go slack and are drawn back down into the citadel they came from. The smallest gap to the thirteenth's halo after 24.4 s is 32 px; 20 px was required.
   - **The credit** is in the sky at top left, not over the road band.
8. **The world was generic. Done, to be judged.** The three towers were rebuilt to their jobs, and the Superstructure was given ground presence. Everything is made from Ashton's functions (strike, gather, suture, manufacture and send belief on lines), not from his forms, which this session could not see:
   - **the Sky Saw** is a mast with a spinning toothed disc;
   - **the Control Tower** is a gathering funnel with the dial as its eye, with beams to each soul it gathers;
   - **the Sky Stitcher** is a cross-stitch mast with a spool and a needle arm;
   - **the citadel** is built of square waves on the hill. The square hole's feed line rises from its spire, and the line and hook fall back into it.
   - **Disagreement:** I kept the rainbow coding. Hue encodes swing rate in order, which is the argument of the free passage.
9. **Small signs at phone size. Done, checked by eye on 480×270 frames at 1.0, 9.2, 11.0, 17.0, 20.0, 21.0 and 24.0 s.**
   - the title is 26 px tall at 960 wide;
   - the dial is 56 px across with 9 px places;
   - the ghosts are 16 px rings;
   - the hook is 40 px with a crown.

   **Also:** the dial now empties as souls go home, so it no longer contradicts the ending.

## Judged, not measured (for the next independent critic)
These checks are for a fresh critic who watches at normal speed before reading any of this:

1. **The lock.** Does the held passage now read as imposed and wrong (grey rod, strings, bright ghosts of the own rates beside it), or is it confusing to have two sets of twelve?
2. **The slot ring and the red refusal pulse.** Do they make "it wants all thirteen" and "the refusal tells the Stitcher which hole" legible, or are they diagrammatic arrows?
3. **The release.** Does the spread across the sky read as each soul going back to its own swing? Or does the critic still want the S-curve held under the hole? (See repair 4.)
4. **The world.** Do the citadel and the rebuilt towers read as an assembled kingdom in point-and-line, or still as a diagram?
5. **Collisions.** The released twelve's widening wave passes over the Control Tower's dial at about 26.3 s.

## Known limits
- **Not yet seen by a critic.** Round 2 has not been run on this film. The operator page and blind rhythm comparison from the prompt are not made.
- **The sound has not been heard by anyone.**
  - **The free twelve** are partials 15.4 Hz apart, which probably beat roughly.
  - **The unison accent** is +5.7 dB over a typical free pluck.
  - **The 9.2 s silence** is composed: the plucks are muted from 8.95 to 9.45 s. It does not emerge from the oscillators.
  - **The thirteenth's pitch** equals soul 11's own pitch (0.80 Hz × 512). They coincide only after the release.
- **"Before" D (9.6–10.2 s) fell from 0.59 to 0.44** because the souls now arrive faster: there are fewer residuals of the climb in the 2 s detrend. It still passes.
- **The label mask** holds the souls' body discs only. Trails, threads, strings, ghosts, the slot ring, the cue pulse and the citadel's feed line are drawn but unlabelled.
- **Determinism:** the sky field and the Saw's spin are integrated frame by frame, so frames must be rendered in order. The checkpoint before these repairs was saved outside the project, in session scratch space only.
