# Kingdom I · Adam (1989) · Ernst · method

`film.mp4`: 960×540, 24 fps, @FRAMES@ frames (@DUR@ s), H.264 + AAC stereo, @SIZE@ MB. Rebuild everything with `python3 build/render.py` (deterministic: every random draw is seeded; `--workers 2` at most).

- **The held scene** starts at film frame **@F0@** (@S0@ s) and runs 720 contiguous frames (score frames 0–719). The caller's five words are its only speech.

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
    - faint, through a car radio's band, in `sky` (film @RADIO@);
    - 1.5 s from each of two passing cars in the held scene (sweeps 2 and 3);
    - under the interlude and the end credits.
  - No *John Henry*: its excerpt was removed from this part's sources.
  - Everything else is synthesis: the forge ostinato, rivets, the arc, cars, the call bell, the dial tone, bolts and Adam's iron ring.
- **Voices:** Kokoro-82M (Apache-2.0).
  - **The star** (`am_liam`, 0.8, dry) is the series' Vulture voice as Parts II and IV settled it.
  - **The caller** (`af_sarah`, 0.9, the `line` telephone band) is anonymous. It speaks once, at the score's VOICE: "I know where he is."
  - **Adam** never speaks. He rings once, at @ADAMT@ s into the held scene, when the last headlights reach the new figure.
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

@MEASURED@

## Judged, not measured

Nobody here can hear, and no independent critic has seen this film yet (the caller asked for none). These are the builder's own judgements from still frames, and they are weak evidence.

**What a critic should look at:**
1. **The crossing** (`adam` 0–2.6 s, film @CROSS@): does Adam leaving the forge plate for the hill read as one figure crossing between two engravings, or as a cut-out sliding over the sky?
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

@LIMITS@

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
