# PAE-10 · The two holes in the sky, handmade

This is one scene from Clark Ashton's Mechanical Riverfront Kingdom on Druid Hill (North Druid Hills Road, DeKalb County, Georgia). It is made four times, each time from the bottom up, by a different SCION swarm. The run works the way PAE-02 and PAE-09 did:

- **Held still:** the description and the score.
- **Built by each swarm:**
  - what the souls, the towers and the sky are made of;
  - how they move;
  - what the place is;
  - what it sounds like.

The question the scene asks comes from the earlier research on the Kingdom. The Sky Saw opens the sky to save commuters; the Superstructure opens it to send out belief. How does someone on the ground tell the two holes apart?

This run's answer is a law: **unity may be passed through but never held.**

## What is Ashton's and what is this run's

**Ashton's, from his own accounts:**
- the Mechanical River (the road) and the commuters as souls in transit;
- Faith in Industry (1996) and its three towers:
  - the Sky Saw opens a hole in the sky;
  - the Control Tower gathers souls;
  - the Sky Stitcher closes an opening when an ideology turns toxic;
- the Superstructure, which manufactures belief and sends it out on lines;
- the hook of the Eelman Redemption Chandelier;
- Number 13, who swallowed the hook and broke free.

**This run's proposal:**
- the twelve strokes and the silent thirteenth;
- the one moment of unison;
- the lock;
- the hoist that needs all thirteen;
- the refusal that tells the Stitcher which hole to close.

The film does not claim Ashton says any of this.

## What is held still

**The ekphrasis** (`EKPHRASIS.txt`):

> Below the hill the Mechanical River runs: thirteen cars, nose to tail, barely moving. On the hill stand three iron towers, the Sky Saw, the Control Tower and the Sky Stitcher. The Saw strikes the sky and opens a hole in it. At each stroke a soul rises out of a car toward the hole: twelve strokes, twelve souls. There is no thirteenth stroke; the thirteenth car keeps its soul. Under the hole the twelve sway, each at its own pace; for one moment they all swing together, and then they drift apart again. Higher up, a second hole opens, square, and a voice comes down from it on a line. The twelve fall into step and stay in step. A hook comes down the line to hoist them, and waits: it wants all thirteen. The thirteenth soul climbs out of its car, late, swinging its own way, and will not fall into step. The hook stops above it. The Sky Stitcher reaches up and sews the square hole shut, five stitches. The line goes slack and falls; the twelve drift apart, each back to its own swing, and come down to their cars. The first hole stays open. The river moves on.

**The score** (`score/two-holes-score.json`, made by `tools/score.py`):

- **Made by** SCION 48 (*State Machines: Characters That Can Refuse*). It runs the scene once as small machines with fixed timings, 30 s at 24 fps, 720 frames.
- **Every frame records:**
  - each soul's state, place, phase and sway;
  - each car's place;
  - the Saw's blade;
  - how open each hole is;
  - the line, the hook and the hoist's state;
  - the Stitcher's reach and stitches;
  - whether the voice is sounding.
- **The machines:**
  - The hoist's guard is that all thirteen souls are LOCKED. The thirteenth has no transition into LOCKED, so the guard can never pass.
  - The hoist's STALLED state is what triggers the Stitcher.
- **The sways:** each soul sways at its own frequency:
  - the twelve at 0.50 + 0.03·i Hz, chosen so that all of them share one phase at 11.0 s;
  - the thirteenth at 0.80 Hz;
  - the locked twelve at the voice's 0.50 Hz.

| t (s) | who | event |
|---|---|---|
| 0.0 | river | thirteen cars, crawling |
| 2.0 | saw | the first hole opens; stroke 1, soul 1 rises |
| 2.6 … 8.6 | saw | strokes 2–12, one soul each |
| 9.2 | saw | **no thirteenth stroke** (silent, empty) |
| 11.0 | the twelve | swing together, once |
| 13.5 | superstructure | the second hole opens, square, higher |
| 14.5 | superstructure | the line comes down; the voice begins |
| 15.0–16.0 | the twelve | fall into step; locked from 16.0 |
| 17.5 | hoist | the hook comes down the line |
| 18.0 | the thirteenth | climbs out of its car, late |
| 20.0 | hoist | the hook stops above the thirteenth |
| 21.5 | stitcher | reaches up |
| 22.0, 22.6, 23.2, 23.8, 24.4 | stitcher | five stitches; the square hole is shut at 24.4; the voice stops |
| 24.4–25.0 | hoist | the line goes slack and falls |
| 25.4–28.0 | souls | drift apart, come down to their cars |
| 28.0 | river | moves on; the first hole is still open |

`score.stage` holds a suggested stage. Swarms may re-stage, because the invariants are relational. Two exceptions: the hook must stop above the thirteenth, and the square hole must be above the first.

## The invariants

These are measured from each film's own label masks and audio by `tools/common.py`. Every frame, the swarm hands over a label mask of what it drew (labels in the module's docstring). `tools/meter_check.py` is the proof of the meter: the faithful schematic passes everything, and four broken versions each fail the invariant they break (`meter-check.json`).

- **I1. Every event happens at its time, ±0.25 s, and is found in the picture.**
  - **Each stroke:** its soul appears.
  - **The holes, the line and the hook:** each one appears.
  - **"Together" and "locked":** detected by the same coherence detector that is run on the score's own sways.
  - **The hook stopping:** it is still for 0.5 s.
  - **The Stitcher reaching:** its top rises.
  - **Each stitch:** the square hole's area steps down a fifth.
  - **"Line gone", "all home" and "the river moves on":** the line and hook vanish; no soul is out; the cars speed up.
- **I2. Unity passed through, not held.**
  - **How the spread D(t) is measured:** take each soul's sway as its centre-x minus a 2 s moving average, in units of its own amplitude. D(t) is the spread of the twelve sways.
  - **Required values:**

    | window | required | score's own value |
    |---|---|---|
    | near 11.0 s (minimum) | < 0.2 | 0.00 |
    | 9.6–10.2 s | > 0.3 | 0.97 |
    | 12.2–13.2 s | > 0.3 | 0.64 |
    | 16.5–24.0 s | < 0.15 | 0.03 |
    | 26.3–27.6 s | > 0.3 | 0.90 |
- **I3. The first hole stays open; the second is shut.**
  - **First hole:** present in more than 98 % of frames from 2.6 s and in the last frame.
  - **Square hole:** absent before 13.4 s and after 24.6 s, and above the first hole.
- **I4. The thirteenth never locks.**
  - **Between 19.5 and 24.0 s:** its sway correlates with the twelve's mean below 0.5, and stays more than half an amplitude apart from it on average.
  - **The hook:** stays above it from 20.0 to 24.4 s.
  - **Before 17.75 s:** it does not appear.
- **I5. The strokes are heard, and the thirteenth is not.**
  - **Strokes and stitches:** each of the 12 strokes and 5 stitches has a spectral-flux onset within ±80 ms, at least 3× its local median.
  - **The empty slot at 9.2 s:** its peak is below 35 % of the median stroke onset and below 2× its local median.

The numbers only show that the description survived. Whether a film is good is for an independent critic to say.

## The swarms

The four prompts are the catalogue's own SCION prompts, copied, not retyped, by `tools/prompts.py`. This run's inputs are filled in a block before section 1, and each swarm's folder has its `prompt.md`.

| | swarm | catalogue | it builds the scene from |
|---|---|---|---|
| S03 | Max Ernst: Surreal Collage Grammar | `scion/swarms.json` #3 | nineteenth-century engravings joined so the seams feel continuous; the hole as the motif that repeats in changed function |
| S06 | John Whitney: Harmonic Motion Orchestra | `scion/swarms.json` #6 | points and lines at harmonic rates; the unison, the lock and the refusal as frequency |
| S47 | Sound-to-Action: Viseme and Gesture Swarm | `scion/swarms.json` #47 | the sound first; strokes, the silent thirteenth, called numbers, one voice on a line |
| A069 | A Movie: Borrowed Continuity, Exposed Construction | `allways/scion/scion-allways.json` #69 | unrelated public-domain recordings (Westinghouse Works, 1904, and others), with their construction shown |

SCION 48 made the score. Every swarm keeps a SCION 54-style provenance ledger (`sources.json`).

## Rules

- **Build from the bottom up.** Only three things are shared: the score, the ekphrasis and `tools/common.py` (measurement, sound primitives, the mux; no drawing). Everything else lives in the swarm's own `build/`.
- **Rights.** Use only:
  - US public domain according to its archive: pictures published before 1931, sound recordings published before 1926;
  - CC0 or credited CC BY;
  - the swarm's own drawing and synthesis.

  No WSB-TV, no Ashton or BooHoo Ramblers recordings, no GPB footage. Nothing outside may pass as Druid Hill, Atlanta or Ashton. The artist's own photographs of the Kingdom are not in this session.
- **Perception.** No builder or critic in this run can hear. Sound is judged by its measured onsets, levels and spectra, and every page says so.
- **Critics.** Each round is a fresh agent. It sees the film's frames, this brief and the swarm's prompt, never the builder's notes or code. It returns PASS, REFERENCE STRONGER or INCONCLUSIVE, with exact frames and a falsifiable repair.
