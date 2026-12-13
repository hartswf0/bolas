# A069 · A Movie: Borrowed Continuity, Exposed Construction. PAE-10, The two holes in the sky

- **Film:** `film.mp4`: 960×540, 24 fps, 720 frames (30.0 s), H.264 + AAC stereo, 6.7 MB.
- **Alternate interruption cut:** `alt/film_alt.mp4`. It is identical except at 9.04–9.42 s, where it has plain grey leader instead of the smith as filmed.
- **Rebuild:** `python3 build/render.py`, then `python3 build/render.py --alt`. The build uses numpy, Pillow, scipy and ffmpeg, and reads only `sources/`.
- **Rebuild from the archive:** `python3 build/fetch.py && python3 build/trim.py`.
- **Revision:** r1, 2026-12-13. `film.mp4` sha256 begins `12dca141e636c6dd`; `alt/film_alt.mp4` sha256 begins `4e796d310a097276`.
- **Critic verdict:** pending. No independent critic has seen this film, so acceptance is pending.
- **Hearing:** nobody in this run can hear, including the builder. All sound claims below come from measured onsets, levels and spectra.

## Thesis

The scene is put together, in plain view, from films that have nothing to do with each other or with Druid Hill. The chain of cause it seems to show is made by the edit, and the film shows where.

- **The rhythm comes from the splicing.** The Sky Saw is a smith swinging a sledge on a weld in *Welding the Big Ring* (Pittsburgh, 1904).
  - He swings about once a second.
  - The scene needs a stroke every 0.6 s, so twelve pieces are cut from five of his blows (A B C E, three times), each cut so the sledge lands on a stroke.
  - Each splice is marked in red on its first frame.
  - A synthesised forge blow sounds on each landing, and a worker from *Girls Taking Time Checks* rises out of a frame of *A Trip Down Market Street* (San Francisco, 1906).
  - The chain blow → sound → soul is built to be believed.
- **The empty slot unsettles it.** At the place of the thirteenth stroke (9.04–9.42 s) the film cuts away from the scene to the same smith *as filmed*, full frame, at his own speed.
  - His next blow lands at 9.2 s. Nothing is heard but the projector motor, and nothing rises.
  - In the scene, the Saw has frozen after its twelfth blow.
  - This is the consequential disagreement between sound and image: the picture strikes and the track does not. What looked like the hammer's cause was the track's.
- **Unity is made by the edit and taken back by it.**
  - **For one moment at 11.0 s** (4 frames), all twelve windows show one and the same frame of the time-clock line.
  - **In step:** from 15 s, one by one, they switch to one common frame and stay copies of each other.
  - **Released:** from 25.4 s they return one by one to their own time offsets.
  - **The thirteenth** is a man walking down Market Street in 1906, slowed. His gait is observed; that it is a refusal is ours.
- **The end shows the source again.** The register (28.67–30 s) shows the smith at rest as filmed, beside where each fragment came from. The motor runs down and stops.

**What the film must not become:** a handsome collage of old industrial footage that passes as the Kingdom, or as one historical event. Every fragment carries its title, place and year on screen. The river's film strip carries a scrolling edge print: "NOT NORTH DRUID HILLS ROAD · NOT ATLANTA".

## Made of

Provenance is shown by colour: sepia is Pittsburgh 1904, blue is San Francisco 1906, silver is New York 1921, and red is drawn here.

| element | source (as filmed) | how |
|---|---|---|
| Sky Saw | *Welding the Big Ring*, 1904: a smith with a sledge | crop strip; twelve splices onto the strokes; freeze after the twelfth |
| Control Tower | *Steam Hammer*, 1904: a billet under the hammer | crop strip, looped |
| Sky Stitcher | *Coil Winding Machines*, 1904: a winder at her machine | crop strip that grows upward when it reaches (more of the source frame shows); red drawn arm and needle |
| first hole | *Panorama of Machine Co. Aisle*, 1904: travelling view | red-rimmed ellipse matte that opens with the score |
| square hole | *Casting a Guide Box*, 1904: ladle pouring | red-rimmed square matte; sewn shut from the top by five red seams |
| line | drawn | red, 2 px |
| hook | *Assembling a Generator*, 1904: a crane shackle on its chain | tracked crop; descends at ×1.2; freeze frame from 20.0 s |
| the twelve | *Girls Taking Time Checks*, 1904 | 12 crops at own offsets; one common frame when together / in step |
| the thirteenth | *A Trip Down Market Street*, 1906: a man walking ahead of the cable car | tracked crop, ×0.5, looped |
| river (13 cars) | *A Trip Down Market Street*, 1906 | 13 frames of a drawn film strip (sprockets, edge print); ×3 after 28 s |
| sky | *Manhatta* (Strand & Sheeler), 1921: sunset clouds over the harbour | crop, ping-pong |
| hill | drawn | red contour lines on near-black: no footage of any hill is used |

**Cards and inserts** (passed to the Meter with `skip=True`):

| time | what |
|---|---|
| 0.29–0.88 s | title card |
| 0.88–1.75 s | card naming the places and years, "none of it was filmed on Druid Hill or in Atlanta", "what is red is drawn here · every sound is made here" |
| 9.04–9.42 s | the smith as filmed |
| 28.67–30.0 s | the register |

**Sound**, all synthesised in `build/sound.py`; no recording is used:

- **Projector motor**, the residual mechanical sound: 55 Hz plus a 24-per-second shutter flutter, from the first frame to the run-down.
- **Forge blows** on the 12 strokes.
- **Wood ticks** at each soul's sway crest: from 9.6 s, again during the release, and damped while in step.
- **A bell at 0.80 Hz** for the thirteenth.
- **A formant buzz voice** (98 Hz) from 14.5 s, swelling at the locked 0.5 Hz.
- **A chain** that pays out and stops at 20.0 s.
- **A scrape** as the Stitcher reaches.
- **Five needle punches.** Each one also low-passes the voice one step: 7000 → 2600 → 1300 → 650 → 330 Hz, then stops.
- **A falling whistle** for the line.
- **Low settles**, one as each soul reaches its car.
- **The motor** speeds up ×1.5 at 28.0 s, then runs down and stops; the last 0.15 s is silent.

The full counterpoint score is in `counterpoint.json`: each sound event, what it agrees with on screen, and the one place it disagrees.

**Working objects:**

| file | what it holds |
|---|---|
| `edl.json` | the cut, the function chain cue/action/reaction/aftermath, every layer run with film in/out, source and source seconds, transforms, and the splice table |
| `edges.json` | 23 apparent causal edges, each marked observed, fictional or editorial |
| `sources.json` | every source: title, maker, year, place, archive id and URL, PD basis, seconds used, every transformation |
| `build/frames.json` | per frame, the source second of every layer |

## Measured (`invariants.json`, from this film's label masks and audio by `tools/common.py`)

Measured frames: 644 of 720. The 76 skipped frames are the two cards, the 9-frame insert and the register.

- **I1 holds.** All 31 events are found within ±0.25 s.
  - Strokes 1–12: dt 0.000–0.033 s.
  - hole1 −0.042; together 0.000; hole2 +0.042; line +0.042; locked +0.042; hook down 0.000; thirteenth rises 0.000.
  - hook stops −0.167; Stitcher reaches +0.125.
  - Stitches 1–5: 0.000–0.033.
  - line gone 0.000; all home 0.000; river moves on −0.083.
- **I2 holds.** D(t) = 0.017 at the minimum near 11.0, 0.629 before, 0.651 after, 0.027 held and 0.668 released. The score's own values are 0.000 / 0.971 / 0.643 / 0.026 / 0.901.
- **I3 holds.** The first hole is open in 100 % of measured frames from 2.6 s and in the last measured frame. The square hole is absent before 13.4 s and after 24.6 s, and above the first.
- **I4 holds.** From 19.5 to 24 s the thirteenth's sway correlates with the twelve's mean at −0.24, and stays a mean 0.83 amplitudes apart from it. The hook is above it in 100 % of frames from 20.0 to 24.4 s. It is absent before 17.75 s.
- **I5 holds.**
  - All 12 strokes and 5 stitches are found as onsets within 8 ms of their times. Each is at least 27× its local median.
  - **The empty slot at 9.2 s:** its peak is 0.026 of the median stroke onset and 1.22× its local median.
  - **Levels:** −26.3 dB RMS over the whole track; −34.1 dB in the slot, which holds the motor only.
- **The alternate cut** (`alt/invariants_alt.json`) passes I1–I5 as well.

**Measured sound, besides I5:**

- **RMS by second:**
  - −42 dB before the first stroke;
  - −20 to −22 dB through the strokes;
  - −35 to −40 dB from 9 to 14 s;
  - −33 dB under the voice;
  - −28 dB at the stitches;
  - −37 to −44 dB at the end;
  - −56 dB over the last 0.3 s.
- **Band energy** (fractions of total):
  - **Strokes:** broadband, 0.39 below 150 Hz and 0.14–0.16 in each higher band.
  - **The slot:** 0.91 below 600 Hz, 0.001 above 2 kHz.
  - **The voice:** 0.89 below 600 Hz.
  - **The stitches:** 0.59 above 2 kHz.

## Judged, not measured

For an independent critic, who should see the film before this page:

1. **The induced inference.** Does the opening chain (smith's blow → heard stroke → soul rising out of a car) produce a legible expectation of a thirteenth, without claiming documentary continuity? Where exactly is the assumption induced? We propose 2.0–8.6 s.
2. **The interruption.**
   - Does the cut at 9.04 s to the smith as filmed read as a precise reversal, and not as a playback failure?
   - Is 0.375 s long enough to see the blow land? Compare with the grey-leader alternate, `alt/film_alt.mp4`.
   - Does the picture's unheard blow tell the viewer that the strokes were the track's? Or does it read as a "thirteenth stroke" that contradicts the scene?
3. **The wider views.** Do the insert and the register (the smith at rest, the list of where each fragment was filmed) change what the earlier relations meant?
4. **Exposure.** Is the construction encounterable, or is it lecture?
   - On screen: slates, edge print, red-is-drawn, cards, register.
   - The opening card has two lines of explanation. The prompt's repair (§6) suggests keeping only identifiers if it reads as a lecture.
5. **Legibility of the twelve.** At 960×540 the souls are 29×51 px windows.
   - Is "in step = identical copies" readable?
   - Is the 4-frame unison at 11.0 s visible at all at normal speed?
   - Is the thirteenth's difference (blue, a man walking, his own gait) readable?
6. **Whole-work rhythm.** After 9.4 s the layout never changes until the register.
   - Is 19 s of one composition monotonous?
   - Does the stitching sequence carry it?
7. **Sound** (by measurement only). Does the sound make an independent argument (the silent slot; the voice losing band per stitch)? Or does it mostly illustrate?
8. **Responsibility.** Does any juxtaposition imply something about the 1904 workers, or the 1906 man, that their sources cannot support? Examples: women clocking in as "souls hoisted by belief", or a passer-by as "the one who refuses".

The critic should return pass / reference stronger / inconclusive, with timecodes, the largest gap, a falsifiable repair and a strength to protect.

## Known limits

- **No independent critique has happened.** Execution and acceptance are pending. This page is the builder's account, not a review.
- **Nobody can hear the film.** The sound is checked only by onsets, levels and band spectra. The "voice" is a formant buzz, and whether it reads as a voice is unknown.
- **The splice table was read off frame strips by eye.** Each landing is accurate to about ±1 frame at 24 fps (`build/stage.py`, `IMPACTS`), and the insert's blow lands at about 9.17–9.2 s. The smith's motion is blurred at 15 fps, so "the sledge lands" is a judgement of the frames, not a measured contact.
- **The souls and the thirteenth are rectangular crops, not mattes of figures.**
  - The tracked crops (thirteenth, hook) follow hand keyframes. The figure drifts inside its window, and the thirteenth's loop jumps back every 7.2 s.
  - The label masks are the windows, so the Meter measures the windows' motion, which is the score's. The footage inside each window has its own motion, and that motion is not measured.
- **The hook is a 1904 crane shackle (a ring), not a hook.** It is named in the register.
- **Lineage was not viewed.** *A MOVIE* (1958) was not viewed; the operator's lineage is from text descriptions only (the research record in `prompt.md`). No claim of formal fidelity to Conner is made.
- **Source caveats:**
  - **Archive copies carry uploader title cards.** The Westinghouse copies on archive.org (Bitzer-named items) have uploader title cards at their heads. None are used: all segments are taken well inside the films.
  - **The Market Street file was altered by someone else.** It is a third party's stabilised encode (marked CC0 by its uploader), so the removed camera shake is someone else's edit.
  - **No LoC identifier for *Welding the Big Ring*.** It has no Library of Congress mirror on archive.org, and its LoC identifier was not verified (loc.gov is unreachable).
  - **Manhatta has no date in its archive item.** The year 1921 comes from the film's documented first showing.
- **Downloads came via archive.org's /cors/ path.** Files were fetched as `https://archive.org/cors/<id>/<file>`, which serves the same bytes; sizes were checked against the item file lists. The `/download/` path redirects to data nodes this network blocks, and Wikimedia Commons refused downloads (HTTP 429, robot policy). The Commons metadata fetched before that is kept as a cross-reference only.
- **The prompt's 60–75 s proof was not made.** It is replaced by this scene, as the run's inputs say. Section 8's "several expectation systems" is reduced to one, plus its reversal, within 30 s.
