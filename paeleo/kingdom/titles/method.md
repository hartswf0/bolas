# Titles · method

*The Mechanical Riverfront Kingdom*: the main titles (`titles.mp4`), the part card that moves (`build/series/card.py`, `cards/*.mp4`), and the sting (`build/series/sting.py`, `sting.mp4`). Built to `BRIEF.md`.

## Rebuild

```
nice -n 10 python3 titles/build/build.py            # cards, sting, titles, gates, stills, contact sheet
python3 titles/build/build.py --check                # only: which part films exist, and where each shot lands
python3 titles/build/listen.py                       # sound judged by numbers: levels, onsets, the stop, spectrum
```

- **One worker.** ffmpeg runs with one thread. It takes about 10 minutes on one shared core.
- **Deterministic.** Every random draw is seeded. The record's beats are tracked by the build itself, from the same file each time.

## The model, and what was taken from it

The Cyberiad titles (84 s) have four parts:
1. black and the author's name;
2. 26 shots cut from the films, in book order, between intertitles in ink on black that build one sentence;
3. a hard stop;
4. the title, one struck tone and a narrator's line.

Here we keep the grammar and drop the look:
- **Shots** are cut from the Kingdom's own films, in series order.
- **Seven phrase intertitles** build one sentence. The premise is the payoff line.
- **The title comes last**, after a hard stop.

The look is the Kingdom's:
- **Intertitles** are raised capitals cast in a bolted iron plate, rusted toward its edges, lit by a passing car's headlight. Each phrase lands with a blow.
- **The title** forms from the Faith in Industry emblem. The ring draws itself in hot iron, the three machines rise in it, and the grey cast-iron marker is cast around it, cooling from orange.
- **The roadside** comes up around it: Doré's night sky, a red-clay bank, and the river of cars in engraving.

## The sentence

> Beside a road, a hill. / On the hill, a man of iron, / a vulture that fell, / an eel cut from steel, / and machines built to open the sky. / Every machine does exactly / what it was built to do.

This changes the brief's proposal on purpose. Its phrases are kept, but put in the order of the parts. The shots must run in series order, and each phrase must land on a shot that shows it. In the films:
- the Vulture falls at the end of Part I;
- the Eelman is cut in Part II;
- the Sky Saw is Part III's.

So "built to open the sky" cannot come before the Vulture and the Eel. "Machines", which in the brief's version would have landed on nothing, becomes "a man of iron": Adam, Part I.

The sentence is now one list (a man of iron, a vulture, an eel, machines) and then the premise:

| phrase | lands on |
|---|---|
| Beside a road, a hill. | Prologue: the survey sheet, the road cutting the hill |
| On the hill, a man of iron, | I: Adam in the headlights |
| a vulture that fell, | I: the Vulture falling as a star (fallback: II, the Vulture saying "I fell out of that sky") |
| an eel cut from steel, | II: the torch on the line; the eel lifting off the plate |
| and machines built to open the sky. | III: the Sky Saw; the souls rising in step |
| Every machine does exactly | IV: the Superstructure; the broadcast and the lamps on the river; car 7 with the moth |
| what it was built to do. | V: the stoves in a row with fire in their bellies; a face in a stove's door |

## The cut is anchored in each part's own story

`shotlist.json` names every shot as (part, film time, duration).

The build does not store film times as the truth. For each shot it stores an anchor in the part's own `timing/kingdom.json`: a shot by name, then one of a cue, a line, or a second inside that shot. For example:
- `('fall', 'cue', 'fall', +0.6)` for the Vulture;
- `('aftermath', 'line', 11, +0.05)` for car 7.

When a part is re-rendered with new timing, the build cuts it at the same moment of its story. Each shot also keeps the film time it had when its frames were looked at (`picked`). If a part's timing file and its film disagree by more than 0.5 s (a re-render half done), that time is used instead.

**Which films are used:**
- **Missing film:** the part is skipped and the build says so. Its slots are filled with the titles' own roadside (`card.scene`), so the record's phrases and the sentence keep their places.
- **Interim film:** a film that exists while its `build/tmp/render.log` does not end on `done in` is used, but marked `[interim film]`.
- **Part I missing:** "a vulture that fell" takes its alternate, the Vulture in Part II.
- **Prologue, not yet seen:** its two shots are found by words in its timing (survey, sheet, map, contour… / road, cut, widen…). A sheet of each pick's window is written to `build/tmp/pick-*.jpg`. These two picks need checking by eye once the Prologue lands.

**How the picks were made:**
- 2 s ffmpeg sheets of every film, then 0.3–0.6 s sheets around the candidates, and single frames at full size.
- Part IV and Part I were picked again from their re-renders (Part IV: 230.83 s, finished; Part I: 182.46 s, which was being re-rendered again at the last build and is marked interim).
- In Part IV the brief's "lamps lighting on the river" is taken from the held scene at the moment the eleven lamps relight (scene +20.9 s). That wide also holds the Superstructure, the hose and the Terminus. The `machine` shot's own river close has lamps too small to read at this size.
- The films' running caption is cropped off the foot of every shot.

## Sound

- ***Georgia Railroad*** (Tanner and Puckett, 1924) carries the cut:
  - **Excerpt:** the series' 48 s excerpt, as recorded, unfiltered, surface noise kept.
  - **Beats:** the build tracks its beats with a dynamic-programming tracker on spectral flux. The median beat is about 0.36 s, roughly 165 bpm (`shotlist.json` → `record.beat_s`).
  - **Repeat:** a chroma self-similarity peaks at lags of 18 and 36 beats, so the half-strain is 18 beats. To carry the whole cut, the record jumps back one half-strain once, at the beat where the two passages match best on chroma. This happens inside the instrumental stretch, with 12 ms crossfades on the beat.
  - **The grid:** every cut is on a beat. The intro is 8 beats. Each intertitle is 8 beats (about 3.0 s). The shots are 6 beats (about 2.2 s), and the last one is 5.
  - **The stop:** the title is paced so that the plate is cast on the record's last beat. The record stops dead there (55.44 s in the current cut). The jump is at 20.09 s of the excerpt, back to 13.57 s, with a chroma match of 0.93.
- **The river's traffic swell** (`leitmotif.river`) rises from silence under the whole montage. It falls back under the title. Its level was set by stems: it sits about 6 dB under the record at its full swell.
- **One blow per intertitle** lands on the card's first frame, with a car passing on the road below (band noise panned left to right) while its lamp crosses the iron.
- **The title:**
  - a saw ring as the emblem's ring begins to draw;
  - the blow and the 196 Hz ring as the plate is cast;
  - the souls' open fifths (`congregation`, low) under the hold;
  - then the double act, with every bed ducked 12 dB under the lines:
    - the Vulture, `am_liam` at 0.8, dry, left: "What does it make?"
    - the Eelman, `am_puck` at 1.0, pitch 1.08, tin, right: "Exactly what it was built to."
- **The Vulture's line is changed.** The brief proposed "And what does it make?". Tested on the voice alone, Kokoro speaks its "And" at about 173 Hz against the line's 105–120 Hz, which made the Vulture's F0 range five times the Eelman's, against the casting rule. "What does it make?" keeps the question and passes.
- **Level:** −17 LUFS through Part IV's look-ahead limiter at 0.70 (four passes). True peak is measured on the AAC as delivered.

Nothing could be heard. Sound was judged by `listen.py`: median level per passage, the blow's onset at each intertitle (flux peak over local median), the stop's onset, and the band shares of the spectrum. The results are in `build/tmp/listen.json` and summarised in `gates.json`.

## The card and the sting

See `build/series/README.md`.

**The card:**
- The marker stands in its place on its post at night, above the river of cars.
- A car's headlight sweeps the numeral and the name, letter by letter. A second, lower car's sweeps the years.
- The emblem turns once on the ring cue.
- The plate ends held still and legible at 480×270 (`stills/09_card_IV_held_480x270.png`).

**The sting:**
- It is the title's last beat (9 s), then a match cut to the part's card. The plate stays in the same place and only its words change.
- Its record is the excerpt's last phrase, ending on the beat at recording 63.64 s.

## Rules kept

- **Sources:** everything is cut from the series' films, made from pre-1931 public-domain engravings (Doré), or drawn by the kit. See `sources.json`.
- **No signatures:** the ground plate is cut at row 140, above "G. Doré" and "Quartley".
- **Ashton:** credited in text only, small, under the title. He is never drawn or voiced, and none of his marker texts is used.
- **No excluded archives:** no WSB-TV, GPB or BooHoo Ramblers material.
- **Place:** the roadside is a generic engraved one and is not presented as Druid Hill.
- **Voices:** never `am_onyx` or `bm_lewis`.

## Honest limits

- **Casting gate:**
  - **Series measure:** the series' own measure (`casting.speaker_stats`, YIN 2048/256 at 16 kHz) finds too few voiced frames in two short lines to give a median, so on its own it cannot rule.
  - **Finer measure:** the same YIN with a finer hop (1024/64) on the same windows of the film's audio passes. The margins are in `gates.json`, and the IQR margin is narrow (about 3 Hz).
- **Prologue:** no Prologue frames have been seen. Its slots are filled with the roadside until its film lands, and its auto-picked shots must then be checked by eye.
- **No critic:** no independent critic was run, as the brief asked.
