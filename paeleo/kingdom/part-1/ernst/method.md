# Kingdom I · Adam (1989) · Ernst · method

`film.mp4`: 960×540, 24 fps, 4379 frames (182.458 s), H.264 + AAC stereo, 21.4 MB. Rebuild everything with `python3 build/render.py` (deterministic: every random draw is seeded; `--workers 2` at most).

- **The held scene** starts at film frame **1796** (74.833 s) and runs 720 contiguous frames (score frames 0–719). The caller's five words are its only speech.

## Thesis

A collage novel in the manner of *Une semaine de bonté*: night pages made of nineteenth-century engravings, in which **light is the one motif and changes its function**. First the cars' lamps run along the road and nobody looks up (the hill is dark). Then the headlights thrown up the bank **see** the iron men, one sweep at a time. In the held scene the same beam **crosses an empty place** where a man was. At the end the star that has watched from the corner of every night page **comes down**. The narrator is that star: the Meteorite Vulture before it fell.

The hybrid nouns are Ashton's flat, riveted, rusted men made the Ernst way: **Albinus's anatomical men (Leiden 1747), cut out with scissors and printed in rust on riveted boiler plate (Appletons 1880)**. They wear a riveted breastplate and iron-strap arms ending in hooks, with a face cut through the iron. The giant that replaces the stolen man is **Albinus's skeleton in a boiler-plate work shirt, its arms a riveted cross-beam**. The props are engravings: the truck is Appletons' portable engine pulling a drawn wagon, the headlights are the locomotive head-lamp, and the telephone is Prescott's box telephone (1878), lifted by Prescott's engraved hand.

**Three beats** (the proof's demand):
1. **The making and the seeing** (forge → adam → men). Adam is riveted in the forge plate and carried out of it into the night. The first headlights find him, then the Metal Men are set down one by one.
2. **The theft** (the held scene). The beam crosses the empty place, a telephone rings in a pasted vignette, a voice says it knows where he is, and the new figure is bolted into the gap. Adam rings once.
3. **The consequence** (after → fall). "What can be carried away, will be": the hill fills with giants, cranes and derricks. The star decides to come down, and the grey-green bird it will be is glimpsed in its fire.

**The character crossing from one engraving into another.** Adam, in the forge plate, is pasted into the night sky as a framed vignette with a ruled double edge. He is carried out across its edge and set down on Doré's hill (shot `adam`, camera `cross`, 0–2.6 s). The seam is emphasised on purpose, and the plate fades once he has left it.

What would make it bland: figures that are just silhouettes, light that only decorates, a narrator who explains, and sound that never stops.

## Made of

- **One score:** `build/script.json` (CAST and SCRIPT: shots, rooms, cues, lines, cameras). `build_sound.py` speaks it, times it and writes `timing/kingdom.json` and the sound. `render.py` draws every frame from that timing.
- **The held scene:**
  - `lib/scene1.py` draws it frame for frame from `part-1/score/kingdom-i-score.json`, with the label mask drawn from what is drawn. The beam's label falls only on the hill and the figures; a figure's lit part takes its own label while the beam is on it.
  - `lib/scene_sound.py` makes its sound from the score's own events.
- **The night page:** `lib/night.py` (paper, rust, night wash, light).
- **The hybrids:** `lib/iron.py`.
- **The other shots:** `lib/shots1.py` (cameras cut 0.2 s before their lines).
- **The kit:** cards, captions and the interlude are the series kit.
- **Plates:** `build/forage.py` renders them from archive.org PDFs:
  - Albinus 1747;
  - Appletons' Cyclopaedia 1880, vols 1–2;
  - Prescott 1878.
  - The pilot's Doré night sky, Doré plain and Yarrell vulture were copied with their records.
- **Film:** three Westinghouse Works films (Bitzer, 1904), copied from the A069 trims with their provenance.
- **Music:**
  - *Georgia Railroad* (Tanner and Puckett, 1924) as the road:
    - faint, through a car radio's band, in `sky` (film 15.4–22.6 s);
    - 1.5 s from each of two passing cars in the held scene (sweeps 2 and 3);
    - under the interlude and the end credits.
  - No *John Henry*: its excerpt was removed from this part's sources.
  - Everything else is synthesis: the forge ostinato, rivets, the arc, cars, the call bell, the dial tone, bolts and Adam's iron ring.
- **Voices:** Kokoro-82M (Apache-2.0).
  - **The star** (`am_liam`, 0.8, dry) is the series' Vulture voice as Parts II and IV settled it.
  - **The caller** (`af_sarah`, 0.9, the `line` telephone band) is anonymous. It speaks once, at the score's VOICE: "I know where he is."
  - **Adam** never speaks. He rings once, at 29.48 s into the held scene, when the last headlights reach the new figure.
- **Every fragment and its rights:** `sources.json`.

**The shape:**

| shot | what happens |
|---|---|
| card | I · ADAM · 1989 |
| sky | the star, the hill seen from above, the river of cars |
| forge | the forge plate; Adam riveted; the arc |
| adam | the crossing; the first headlights; the engraved lamp's rays on him |
| men | five men set down one by one; a sweep; two shades rise behind the fourth |
| held scene | the theft, the call, the new figure |
| after | the giant in the gap; the hill fills with giants, cranes and derricks |
| fall | the star comes down |
| interlude | casting, steam hammer, the big ring (Westinghouse Works, Pittsburgh, 1904, labelled as such), drawing in to a square; then the telephone exchange (own drawing), 1990 → 1993 |
| card | II · THE LINE · 1993 – 1995 |
| end | the credits, with Ashton's work set apart from this proposal |

## Measured

All measured on the final `film.mp4` unless marked.

- **Frames:**
  - ffprobe counts **4379 frames**: duration × 24 = 182.458 × 24 = 4379 exactly.
  - Format: 960×540, 24/1, H.264, AAC 44.1 kHz stereo.
  - **Size:** 21,428,605 bytes (20.4 MiB), under 45 MB.
- **The held scene:** film frames 1796–2515, 74.833 s.
- **Kingdom I meter** (`invariants.json`): **all K1–K5 pass.** The meter ran on the 720 label masks drawn with the scene frames, at half resolution; rows under the caption strip and outside the printed rule are zeroed.
  - **K1:**
    - the 20 sweeps are each found +0.042 s late (one frame);
    - truck stops 0.000, truck gone −0.083, lifted +0.167, into the truck +0.033, rises +0.042 (all within ±0.25 s).
  - **K2:** every figure seen 1.00, left to right 1.00.
  - **K3:**
    - the taken figure stays gone, and the other five are present 1.00;
    - Adam's drift is 0.000;
    - the light crosses the empty place in 1.00 of the sweeps from 12.5 to 25.4;
    - the place stays empty.
  - **K4:**
    - the new figure is absent before 25.4 and present 1.00 after 28.6;
    - its height is 2.21× the taken figure's;
    - it stands in the empty place, on the ground;
    - no truck after 14.2.
  - **K5:** measured on the scene audio cut from the final film (`ffmpeg -ss 74.8333 -t 30`):

    | event | flux ratio (threshold 3) |
    |---|---|
    | slam | 8.43 |
    | answered | 10.75 |
    | hung up | 8.18 |
    | bolts | 11.35, 6.84, 12.35, 7.82 |
    | rings | 37.9 dB over the pause |
    | dial tone | 15.6 dB over the quiet |

- **Loudness** (ffmpeg `ebur128=peak=true` on the final AAC):
  - whole film **−17.2 LUFS, true peak −2.3 dBTP** (LRA 14.5 LU);
  - the held scene −18.9 LUFS, −2.3 dBTP.
- **Speech gate** (faster-whisper small.en on the film's audio, in-order recall of content words; `speech.json`):
  - **the star 0.976** (81/83);
  - **the caller 1.00** (2/2);
  - The two misses: "hill" heard as "hills", and "iron" dropped at the end of a line under the forge.
  - Inside the held scene the recogniser hears only "I know where he is."
- **The voices** (YIN F0 and words per second; `speech.json` → `casting`):
  - **The star (`am_liam` 0.8, dry):**
    - on the film, inside its 19 line windows: median F0 118.2 Hz (IQR 107.3–141.3, 34.0 Hz), 3.02 words/s over 56.6 s of speech;
    - on the voice alone: 117.2 Hz, IQR 35.2 Hz, 3.02 words/s.
  - **Reference: the series' Eelman** (`am_puck` 1.06, `tin`) saying the same 19 lines one by one: 123.0 Hz, IQR 32.7 Hz, 4.56 words/s.
  - **The casting rule against it:**
    - lower: **yes** (−5.8 Hz);
    - slower: **yes** (ratio 1.51 ≥ 1.3);
    - no wider: **no** (35.2 against 32.7 Hz, +2.5 Hz).
    - See Known limits.
  - **The caller (`af_sarah` 0.9, `line`):**
    - 4.15 words/s;
    - F0 258 Hz (IQR 94) measured before the telephone band;
    - on the film the band (320–3300 Hz) removes the fundamental, and YIN finds no voiced frames.
- **What is named is wholly in frame** (structurally verified from the drawing code; not measured):
  - Adam, whole, on "His name was Adam";
  - the six on "the Metal Men";
  - every tower inside the printed rule on "Every tower on that hill";
  - the star whenever it speaks of itself.

## Judged, not measured

Nobody here can hear, and no independent critic has seen this film yet (the caller asked for none). These are the builder's own judgements from still frames, and they are weak evidence.

**What a critic should look at:**
1. **The crossing** (`adam` 0–2.6 s, film 43.08–45.68 s): does Adam leaving the forge plate for the hill read as one figure crossing between two engravings, or as a cut-out sliding over the sky?
2. **The motif:** does the light read as changing its function (sees → crosses the empty place → watches and falls), or only as repeated lighting? Look at `men` (the sweep along the six), the held scene 14.5–16 s (the beam over the gap), and `fall`.
3. **The held scene at normal speed:**
   - Is the theft legible: the truck stops, two shades climb, he tilts, he is gone, the slam?
   - Is the telephone vignette read as "somewhere else"?
   - Do the bolts drive the giant up?
   - Is Adam's one ring (29.5 s, drawn arcs and an iron tone) noticed?
4. **The iron men:** do they look like Ashton's real figures (rusted, riveted, crowded, faces in iron), or like anatomy plates tinted red? Compare `forge`/`adam` (close, warm) with the night shots (small, dark).
5. **Sound:**
   - Is the radio's *Georgia Railroad* heard as "from a passing car" rather than as score?
   - Does the forge ostinato carry the forge shot?
   - Is the caller intelligible but plainly on a line?
6. **The fall:** the grey-green bird in the fireball is meant to be glimpsed, not seen. Too little, or too much?
7. **Seams:** the vignette's oval seam in the held scene and the forge vignette's ruled edge are emphasised on purpose. Every other seam (figures on the hill) should be concealed by the shared paper, ink and wash.
8. **Rights:**
   - No sculpture of Ashton's is shown or traced, and no hand or face of his is drawn.
   - The archive film carries only its own place and year.
   - The end card separates his work from this proposal.

## Known limits

1. **Nobody has watched it at speed.** The film was judged from stills and measured by meters. Its rhythm, the cutting, whether the forge reads as a forge, and whether the light motif lands are all unjudged. That is the first thing a critic should do.
2. **The casting rule fails on range by 2.5 Hz.**
   - The star uses the Vulture voice Parts II and IV settled (`am_liam` 0.8), as the caller asked.
   - On Part I's own lines its F0 IQR is 35.2 Hz against the Eelman reference's 32.7. It is lower and much slower, but not narrower.
   - `am_echo` 0.82 (107.8 Hz) is also wider on these lines (35.1).
   - On a 4-line audition `am_echo` was narrower (29.8 against 33.9), so the "no wider" test turns on the text. Part IV's method notes the same sensitivity to the mix.
   - **The brief may want a tolerance, or a fixed reference text for the IQR test.**
3. **The iron men are small and dark at night.**
   - Up close (forge, adam) they read as rusted, riveted plate: weathered, seamed, with faces cut through.
   - At the stage scale of the held scene (110–160 px) they read as dark red anatomical silhouettes more than as Ashton's crowded iron.
   - The hill is "crowded" only after the theft (`after`, `fall`).
4. **Few things move.**
   - The pages are held tableaux; only light, cars, sparks and one intrusion per shot move (the prompt's section 6 allows this).
   - The men are set down rather than carried in.
   - The giants of `after` rise by stretching in place, as the new figure does in the scene.
5. **The fall shows the star coming down, not landing.** The Vulture lands in Part II, so the impact is a flash beyond the crest.
6. **The telephone exchange of the interlude is the kit's drawn switchboard, not archive film.** No public-domain exchange film was in reach. The 1904 Westinghouse films carry the forges, the casting and the sledge on the big ring, each labelled with its own place and year.
7. **The theft's paraphrase** follows the brief's summary of Ashton's account (a figure stolen; a woman's voice telephoned to say where it was, and hung up). No published text of his was consulted in this session.
8. **K5 and beds.** The meter's onsets are spectral flux against a ±1 s local median. Any broadband bed under the scene (night air, tyre hiss) buries them: in this build it brought four of seven onsets under 3. The scene's bed is narrow in band (low air, tyre-less cars) for that reason. This is right for the meter, but it makes the held scene quieter in texture than the shots around it.
9. **Brief notes.**
   - The brief asks Adam to ring "once"; the cards' anvil strikes and the men's clanks are other iron, kept at other pitches.
   - The BRIEF and K3 are consistent with the score; nothing in them was found wrong. The casting rule's IQR clause is the only place it seems under-specified for a part without the Eelman (item 2).

## What the series reuses

- **The kit additions**, documented in `build/series/README.md` ("Added in Part I"):
  - `series/casting.py`;
  - the new leitmotifs (iron ring, rivet, anvil, forge sequence, car pass, call bell, dial tone, click);
  - `lib/night.py` (light as a layer that lifts a night wash);
  - `lib/iron.py` (the iron men, the giant, the truck, the props);
  - `forage.py` (plates from archive.org PDFs with records).
- **For Part II:**
  - **The star becomes the Vulture.** Its fall ends Part I, and the grey-green bird is glimpsed in the fire.
  - **The giant and the crowded hill of cranes and derricks** are the state Part II inherits.
  - **The empty place** stays filled by the giant.
- **The method library:**

| technique | conditions | proof | failure seen | repair | rejected |
|---|---|---|---|---|---|
| light as a layer that lifts the night wash | night pages, a motif of seeing | the held scene, `adam`, `men` | too dark, beam too thin | thinner wash on the sky, wider ruled cone | a grey overlay (kills the engraving) |
| anatomy plate + boiler plate = iron man | figures that must read as Ashton's flat riveted men | `forge`, `men` | flesh-coloured "tinted anatomy"; legs cut by the arm scissors | weathering (seams, black scale, rust runs); keep rows below the hips, then the largest component | solid rust silhouettes (lose the engraving) |
| a held-scene sound bed narrow in band | a meter that counts onsets against a local median | K5 | hiss buried 4 of 7 onsets | low-passed air, tyre-less cars | quieter hiss (did not help: log flux) |
| key words through the recogniser before render | a speech gate | "He wanted to be seen" → "sane" | — | rewrite the line | slowing the voice |
