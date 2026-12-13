# SCION 03 · Max Ernst: Surreal Collage Grammar. PAE-10, *The two holes in the sky*

**Film:** `film.mp4` (960×540, 24 fps, 720 frames, 30.0 s, H.264 + AAC stereo).
**Rebuild:** `python3 build/render.py`. It needs numpy, Pillow, scipy and ffmpeg, and no network, because the plates are kept in `sources/`. It is deterministic. It writes `film.mp4`, `invariants.json`, `sources.json` and `stills/`.
**Re-forage:** `python3 build/forage.py` fetches the four plates listed in `build/FRAGMENTS.json` from Wikimedia Commons, one at a time with back-off.

## Thesis

One page of a collage novel, held for 30 s. Its plates are nineteenth-century engravings, cut and joined on one paper in one ink. Only the parts the score moves are animated: the cut figures, the blade, the neck, the line and the holes. Everything else is a held tableau (§6 of the prompt: "choose a held tableau and animate only one intrusion").

**The motif** is the hole. It appears three times, and each time its function changes:

1. **Torn.** The Sky Saw tears the sky open. Behind it is Doré's rose of light, so the first hole is a rescue.
2. **Cut.** The Superstructure cuts a square out of the same ruled sky. Behind it is a wall of switchboard jacks, so the second hole is a broadcast.
3. **Sewn.** The Sky Stitcher sews the square shut, and it stays as a scar of five sutures.

**The causal chain** (one hybrid image causes the next):

- **Each stroke:** the saw blade bites the tear's current edge, throws scraps of sky, and widens the tear one step. A soul leaves its car, and the passenger silhouette in that car's window is gone.
- **The unison at 11.0 s:** the rose of light flares.
- **After the flare:** the square is pricked out like a tailor's pattern (11.6–13.3 s), and only then cut (13.5 s). Its flap folds back to show the switchboard.
- **The voice:** a line drops from the square. The voice travels down it as knots, one every 2 s. Twelve threads run from a knot on the line to the twelve, so the lock is shown as marionette strings.
- **The hook** pays out faster and faster down the line and stops dead above the thirteenth.
- **The heron's attention.** The Stitcher's heron head turns down toward the thirteenth, the one who will not lock (20.2–20.9 s). Then its neck shoots up to the square.
- **The five stitches** pull the flap back up from the bottom, one band at a time. The fifth stitch closes the band the line hangs from and **severs it**. The line, its threads and the hook fall behind the hill. The twelve drift apart and come home.
- **After:** the river, a strip of Doré's sea, speeds up. The torn hole stays open. The sewn square stays as a scar.

**The hybrid nouns:**

- **Sky Saw:** Nasmyth's steam hammer, crowned by Doré's Dante and Beatrice in a drawn nimbus, driving a drawn saw blade upward. It is part steam hammer, part saint.
- **Control Tower:** a lighthouse whose lantern is a panel of switchboard jacks.
- **Sky Stitcher:** Singer's 1851 sewing machine standing on heron legs. A heron neck grows where the needle bar was, and its beak is the needle.
- **Souls:**
  - **The twelve:** one workman cut from the steam-hammer plate, repeated twelve times and mirrored. They are mass-produced copies, individual only in their sway.
  - **The thirteenth:** Doré's Ancient Mariner hanging in the rigging, cut from another plate at another scale and tone. He is the character who crosses from his own engraving into this one.
- **Hook:** the Redemption Chandelier's hook is drawn as a chandelier crown over a crane hook.

**What would make it bland:** a random scrapbook (pairings without consequence), seams that look like software compositing, or every part moving at once.

## Made of

**Found plates:** four plates, all US public domain, published 1851–1891. `sources.json` gives each one's region, polygon and transformations.

- Popular Science Monthly vol. 38 (1890–91), *The Nasmyth steam hammer*. It gives the Saw's housing and the twelve souls.
- Scientific American, 1 Nov 1851, *The Singer Machine*. It gives the Stitcher's body.
- Gustave Doré, *Paradiso* Canto 31 (1868). It gives what the torn hole shows, and the saint pair on the Saw.
- Gustave Doré, *The Rime of the Ancient Mariner*, "So lonely" (1876). It gives the thirteenth soul and the Mechanical River (two strips of sea, feathered together).

**Own drawing,** in the plates' engraved language (`build/plates.py`, `build/engrave.py`):

- the ruled sky, which is heavy at the zenith;
- the hill (lines that follow its swell);
- the torn rim;
- the pricking, the knife line, the flap and the sutures;
- the switchboard behind the square;
- the saw blade and the nimbus;
- the lighthouse;
- the heron legs and neck;
- the hook and chandelier;
- the line, the threads and the voice knots;
- the thirteen carriages (one drawing repeated, like a catalogue) and their passengers;
- the plate's edge rule.

Everything is printed in one ink on one paper with a shared grain, so a seam is a cut, never a change of paper.

**Sound:** all synthesised in `build/sound.py`. No recordings are used.

- **River:** a low rumble that drops out at the empty slot (8.9–9.45 s) and comes back slowly.
- **Strokes:** a steam-hammer clang (inharmonic iron partials) plus a paper rip, one per stroke.
- **Souls:** each soul out of its car hums its own pitch, and the hum swells with its own sway. The twelve swells meet at 11.0 s. Locked, they pulse at 0.5 Hz. The thirteenth is a reed at 0.8 Hz.
- **Square hole:** a knife.
- **Voice:** a band-limited formant voice (300–3400 Hz) on the line, swelling at 0.5 Hz, from 14.5 to 24.4 s.
- **Hook:** chain clicks while it pays out, a clunk when it stops, then a held tension tone.
- **Stitcher:** a ratchet as it reaches, then five needle punches with the thread drawn tight.
- **Line:** a snap when the fifth stitch severs it, then the falling cord.
- **River moves on:** an engine opening up.

**Swarm, as actually run.** One agent merged the archive iconographer, hybrid composer, seam/mat specialist, recurrence dramaturg and world builder roles. No independent critic was run in this session (see below). No other agents were simulated.

## Measured (`invariants.json`, from this film's own label masks at half resolution and its own audio)

**All five hold.**

- **I1, events on time: holds.** All 30 events are within ±0.083 s.
  - The strokes are found at +0.000 to +0.033 s.
  - together 11.000 (ref 11.0); hole2_opens +0.083; line_down +0.042; locked +0.042; hook_down 0.000; thirteenth_rises 0.000; hook_stops 0.000; stitcher_reaches +0.083.
  - The stitches are found at 0.000 to +0.033 s.
  - line_gone −0.042; all_home 0.000; river_moves_on −0.083.
- **I2, unity passed through, not held: holds.**

  | measure | this film | score |
  |---|---|---|
  | together_min | 0.032 | 0.00 |
  | before | 1.248 | 0.97 |
  | after | 0.637 | 0.64 |
  | held | 0.038 | 0.026 |
  | released | 1.393 | 0.90 |

- **I3, the first hole stays open and the second is shut: holds.**
  - The first hole is open in 100 % of frames from 2.6 s, and in the last frame.
  - The square is absent before 13.4 s and after 24.6 s, and it is above the first hole.
- **I4, the thirteenth never locks: holds.**
  - Correlation with the twelve: −0.27.
  - Mean distance apart: 0.75 amplitudes.
  - The hook is above it in 100 % of frames from 20.0 to 24.4 s.
  - It is absent before 17.75 s.
- **I5, the strokes are heard and the thirteenth is not: holds.**
  - The onset ratios of the 12 strokes and 5 stitches are 15.6–29.5× their local median.
  - At the empty slot (9.2 s), the peak is 0.017 of the median stroke onset and 1.0× the local median. The empty slot is also the quietest passage: −28.4 dB RMS, against −22.0 dB during the strokes.

**Sound,** analysed by numbers only; nobody in this run can hear.

- RMS by passage:
  - river alone: −27.2 dB
  - strokes: −22.0 dB
  - empty slot: −28.4 dB
  - unison: −26.3 dB
  - voice and lock: −24.9 dB
  - hook waiting: −24.6 dB
  - stitches: −23.1 dB
  - descent: −26.0 dB
  - river moves on: −22.3 dB
- Spectral centroid in the first 60 ms:
  - strokes: about 4.4 kHz (iron and paper);
  - stitches: about 2.1 kHz (needle thump);
  - voice: 775 Hz.

**Structurally verified:** every outside pixel comes from one of the four Commons files in `sources/`, through a crop or polygon recorded in `sources.json`.

## Judged, not measured

The builder cannot judge these, and an independent critic should check them on the film at normal speed before reading anything else:

1. **Seams.** Do the seams read as one continuous impossible world (one paper, one ink), or as compositing?
   - Look hardest at the Doré pilgrims on the hammer (throughout), the mariner against the drawn hill at 18–25 s, and the sea under the drawn carriages.
2. **Cause and effect.** Is the chain legible without notes?
   - blade bites → tear widens → soul rises (2.0–8.6 s);
   - flare at 11.0 s → pricking → cut;
   - heron looks at the thirteenth (20.2–21.5 s) → reaches;
   - fifth stitch → line severed and falls (24.4–25.0 s).
3. **The motif.** Does the hole read in three functions (torn, cut, sewn), and does the scar read as a scar?
4. **The two kinds of soul.** Do the twelve identical cut workmen and the one Doré Mariner read as souls in transit and as an outsider who refuses? Or are they too small (50–64 px)?
5. **Bias.** Is the switchboard behind the square (drawn, not found) clearly the Superstructure's works, and does it pull the film toward diagram?
6. **Purpose of the sound** as described above. A critic can only check it against the measured onsets.

The verdict asked of the critic is **PASS / REFERENCE STRONGER / INCONCLUSIVE**, with the exact frames, the largest gap, and a falsifiable repair condition.

## Known limits

- **Foraging was mostly blocked.** `upload.wikimedia.org` refused nearly every original with HTTP 429 ("does not comply with our robot policy"). Thumbnails are served from a host this session cannot reach. archive.org downloads were blocked.
  - Only four plates could be fetched. Eight more were requested (38 polite refusals, 18:52–19:20 UTC) and never obtained; they are listed in `sources.json` → `not_obtained`. They were the telephone switchboard and the Madrid exchange, Doré's Ludgate Hill and Over London by Rail, the Flammarion engraving, the PSM heron, Doré's Ezekiel and the Bell telephone.
  - As a result, the sky, the hill, the switchboard behind the square, the Control Tower, the heron neck, the hook and the cars are the swarm's own drawing. That is far more drawing than Ernst would use, and the cars and lighthouse look drawn, not found.
- **No independent critic ran.** The prompt's critic round (§5, doctrine 9) was not executed in this session. Nothing here has been independently judged.
- **The towers are not Ashton's.** They are built from the swarm's language and Ashton's published functions, not from his sculptures. Photographs of the actual work (a circular saw blade on a mast, a lattice derrick, a needle spire, eels with human heads) were not available to this run.
- **Scale and staging.** The scene is one wide, frontal tableau. Souls are 50–64 px tall, so faces do not read, and the twelve sway only ±11 px. The rows are re-staged into two tiers so their labels do not overlap.
- **Paradiso texture.** Inside the hole, Doré's dense angel hatching reduces to a grainy texture, which reads in places as rock rather than light. The flare at 11.0 s washes it out for about 1 s.
- **Aliasing.** The hill's long hatching lines alias into a slight woven moiré at 960×540, and H.264 softens the ruled sky.
- **The meter is not the film.** The invariants pass on the label masks. The meter does not judge whether the film is good.
