# SCION-JOHN-WHITNEY · Harmonic Motion Orchestra. PAE-10, The two holes in the sky

**Film:** `film.mp4` (960×540, 24 fps, 720 frames, 30.0 s, H.264 + AAC stereo, 6.2 MB). **Rebuild:** `python3 build/render.py` (numpy, Pillow, scipy, ffmpeg; about 80 s). It rewrites the film, `invariants.json`, `stills/`, `phase.png`, `listen.json` and `sources.json`.

## Thesis
The souls are an oscillator bank, and the scene's law is a statement about phase: **unity may be passed through but never held.** Every moving thing is a point or a line driven by a frequency. The drama is the harmonic structure itself:

- **Differential rates.** The twelve hang in one column under the round hole. Each swings at the score's own rate, 0.50 + 0.03·i Hz, so the line through them is a pendulum wave. It coils one way, straightens, and coils the other way.
- **The single unison.** At 11.0 s the column is one straight line for an instant. Its trails, the hole's rim and its sound all answer. Nowhere else in free time does the bank agree in phase.
- **The forced lock.** From 15 to 16 s the voice's line puts strings on the twelve. Their colours drain to the voice's cold white, and the column swings as a rigid rod for 8.4 s: motion without development. Hollow **ghosts** in each soul's own colour keep swinging where it would be at its own rate, so the suppressed development stays visible next to the held body. The sky's rings, each at its own slow rate before, also turn at one rate while the voice holds.
- **The thirteenth** keeps 0.80 Hz against the lock's 0.50 Hz (8 : 5). It is amber, the only warm thing in that passage. The hook stops above it and cannot take it.

**What would make it bland:** twelve dots wobbling with no visible relation between them. The line through the column is what prevents that, because it makes the relation itself the figure.

**Defining passage:** 9.8–16 s. Approach, unison and departure, then the voice turns departure into a rigid hold.

## Made of (all own drawing and synthesis; `sources.json` is an empty list because nothing outside was used)

**Typed boundaries.** `build/oscillators.py` reads the score's per-frame phase, sway and out values and maps them to pixel coordinates. It is the motion mathematician's layer and does not draw. `picture.py` draws. `sound.py` synthesises. `render.py` assembles and measures. `listen.py` measures the audio.

**Restaging.** The stage is re-staged from `score.stage` in pixels:
- the round hole is at (330, 112) and the square hole at (680, 56), higher;
- the twelve hang in a column at x = 330, one row each, fastest nearest the hole;
- the thirteenth's station is (680, 302), under the line;
- the hook stops at y = 266, above the thirteenth's top (about y = 290).

**Picture: points and lines.** Everything is drawn at 2× and reduced to 960×540. Glow comes from a blurred emissive layer, and trails are line segments accumulated with 0.86 decay per frame.

- **The twelve:**
  - a body in its own hue;
  - a satellite point at its phase angle, so its rate can be seen;
  - a fan of threads to the hole;
  - the chord line through the twelve;
  - ghosts while they are held.
- **The round hole** is gold light with concentric rings of points, each ring rotating at its own rate. It grows with each stroke.
- **The square hole** is a raster scanned at the voice's 0.5 Hz. It is stitched shut from the Stitcher's side a fifth at a time with a red zigzag, which stays as a faint scar.
- **The Sky Saw** is a truss braced with a triangle wave. Its blade is a sawtooth wave that thrusts to the hole's rim at each stroke.
- **The Control Tower** is a rotating helix with a 13-place dial. Each stroke lights a place and moves the hand. At 9.2 s the hand steps to the 13th place and finds it empty. At the same moment the thirteenth soul brightens inside its car: it is kept. The 13th place lights amber at 18.0 s.
- **The Sky Stitcher** is a cross-stitch ladder with a telescoping boom and a needle that trails a thread.
- **The line** carries pulses down at the voice's rate. The hook has a seven-point chandelier crown.
- **The river** is rippling lines. The cars are dotted outlines with turning spokes and a headlight.
- **The hill** is dotted contours.
- **Text:** the title is on screen from 0 to 1.9 s, and a credit line from 28.4 s.

**Sound: the motion transposed nine octaves up (×512).** Pitches are read off the score's own phases, interpolated to audio rate.

- **The twelve** are partials at 256–425 Hz, panned left and right by their own sway. Each is plucked at its pitch every time its soul crosses the centre of its swing going right.
- **The unison at 11.0 s:** the twelve plucks coincide, and the first hole rings (512/1024/1536/2048 Hz). The ring is triggered by a rule on the oscillator bank: the twelve, all out and free, with phase coherence above 0.97. That rule fires once, at 11.000 s.
- **The lock:** all twelve partials glide to 256 Hz and pluck together every 2 s. Under them is the voice, a vowel-shaped 128 Hz tone that swells on its 0.5 Hz beat. This is one imposed pitch.
- **The thirteenth:** a 409.6 Hz partial with a metallic pluck at 0.8 Hz.
- **Strokes:** a noise burst, a metal ring, and a tone at the pitch of the soul being freed.
- **Stitches:** a needle click and a falling series of 1280, 1024, 768, 512 and 256 Hz, the voice's harmonics. Each stitch also cuts the voice and the square hole's hum by a fifth.
- **9.2 s:** a composed rest for the whole orchestra from 8.95 to 9.45 s. No plucks sound there; only the held tones continue.
- **Other events:**
  - the hook falls in a glide and stops with a clank;
  - the Stitcher reaches with a rising glide;
  - the line falls in a falling sweep and lands with a thud;
  - each soul lands home with a low pluck;
  - the river swells at 28 s.

## Measured (this film's own label masks and audio, `invariants.json`; all five hold)

**I1, every event within ±0.25 s, found in the picture: holds.**
- hole1 2.00→1.92;
- strokes 1–12 within +0.00 to +0.03 s;
- together 11.00→11.00;
- hole2 13.50→13.54, line 14.50→14.62, locked 15.71→15.71 (the reference is the score's own detector);
- hook down 17.50→17.50, thirteenth 18.00→18.00, hook stops 20.00→20.00;
- Stitcher reaches 21.50→21.67, the largest offset;
- stitches 1–5 within +0.00 to +0.03 s;
- line gone 25.00→25.00, all home 28.00→28.00, the river moves on 28.00→27.96.

**I2, unity passed through and not held: holds.** D at 11.0 = 0.000. Before = 0.59, after = 0.65, held = 0.027, released = 0.42. The score's own values are 0.00 / 0.97 / 0.64 / 0.026 / 0.90. Release is lower than the score's because the souls' sway shrinks with "out" as they come down to the cars.

**I3: holds.** The first hole is present in 100 % of frames from 2.6 s and in the last frame. The square hole is absent before 13.4 s and after 24.6 s, and it is above the first hole.

**I4: holds.** The thirteenth's sway correlates with the twelve's mean at −0.18, and the two are on average 0.90 amplitude apart. The hook is above it in 100 % of frames from 20.0 to 24.4 s. It does not appear before 17.75 s.

**I5: holds.** All 12 strokes and 5 stitches have onsets within 7 ms, each at least 9.98× its local median. At the 9.2 s slot, the peak is 0.085 of the median stroke and 1.13× the local median. The slot's level is −29.9 dB against −22.7 dB for the whole film.

**Listening by measurement (`listen.json`; nobody in this run can hear, and nothing here was heard):**
- **The held passage (17.0–19.4 s)** has one dominant spectral peak at 255.8 Hz. The next is 18 dB down. This is the lock as one pitch.
- **The refusal (19.6–21.9 s):** 256.1 Hz plus 409.6 Hz at −5.4 dB. The thirteenth is present against the lock.
- **Released (25–26 s):** the cluster returns (256, 271, 287, 302, 317 Hz …).
- **The unison:** its onset is 1.42× the median free pluck, and its level is +5.7 dB over it.
- **Stereo balance:** it ranges −0.82 to +0.47 while the twelve are held, as one sway, and −0.75 to −0.15 while they are free, where the sways cancel.
- **Loudness by passage:**

  | passage | dB |
  |---|---|
  | river alone | −43 |
  | strokes | −26 |
  | rest at 9.2 s | −33 |
  | free twelve | −27 |
  | lock | −23.5 |
  | refusal | −22 |
  | stitches | −22 |
  | descent | −27 |
  | river moves on | −33 |

**Phase visualiser (`phase.png`):** each soul's sway as a colour raster above D(t), measured against the score's. The free bands slope, converge at 11 s and slope away. The lock is a block of vertical bands. The thirteenth's row keeps its own stripes.

## Judged, not measured (for an independent critic, who has not yet seen this film)
These checks are for a fresh critic who watches at normal speed before reading any of this:

1. **The pendulum wave.** Does the line through the twelve read as approach, a single unison, and departure? Or is it only pretty?
2. **The lock.** Is it visibly wrong (rigid, colourless, strung, ghosted), or does the bright white column read as a triumphant climax?
3. **The ghosts.** Are the hollow rings legible at 960×540, and is it clear they are the souls' own rates?
4. **The empty 13th.** Is the empty 13th place on the dial, with the kept soul brightening in car 13 at 9.2 s, enough to make the missing stroke felt in the picture?
5. **The world.** Do the towers, river and hill belong to the same point-and-line language, or do they read as a diagram beside an abstraction?
6. **Accidental collisions.** Do any obscure the pattern? In particular: the strings passing near the Control Tower dial; souls rising across the dial and the hill; the column's top rows close to the hole.
7. **Sparse → dense → release.** Is there a progression, or does the first 2 s and the right half of the frame (empty until 13.5 s) feel unfinished?

**Falsifiable repair conditions a critic could use:** at 16.8 s, a viewer can name the colour change and the strings without being told. At 11.0 s, a viewer stopping the film sees a straight column, and at 12.8 s a curved one.

## Known limits
- **No independent critic round has been run on this film.** The prompt's tribunal, the blind rhythm comparison and the operator page are not made. The run lead's instructions kept the builder from judging its own work.
- **The sound has not been heard by anyone.**
  - **The free twelve** are partials 15.4 Hz apart (256–425 Hz), which probably beat roughly.
  - **The unison accent** is only +5.7 dB over a typical free pluck, because the twelve plucks share a few FFT bins and the analysis window is too coarse to separate them.
  - **The 9.2 s silence** is composed: the plucks are muted from 8.95 to 9.45 s. It does not emerge from the oscillators.
  - **The thirteenth's own pitch** (409.6 Hz = 512 × 0.80) equals soul 11's own pitch (i = 10, 0.80 Hz). They never sound together while soul 11 is held, but they coincide during the release.
- **The locked column glows nearly white,** because twelve overlapping glows add up. The intended cold-cyan tint survives only at the edges.
- **The towers are small,** and the Control Tower is mostly a counter. Ashton's towers are evoked only by function (strike, gather, suture), not by their form, which this session could not see.
- **The label mask** holds each soul's body disc. Trails, threads, strings and ghosts are drawn but unlabelled, so the meter measures the bodies only.
- **Determinism:** the noise in the sound is seeded, and the sky field's rotation is integrated frame by frame in order, so the build must render frames sequentially.
