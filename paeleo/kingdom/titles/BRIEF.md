# Titles · The Mechanical Riverfront Kingdom

The series has no main-title sequence. Each part opens on a still grey marker plate on a blank cream ground for 7 s (`part-3/ernst/build/series/card.py`). This brief replaces that with:

1. **A main-title sequence** for the series, standing beside the Cyberiad cinema's (`hartswf0/2700-fa26`, `LAB 7 - CLASSES/cyberiad-titles/`: 84 s; shots cut from all the films between black intertitles that build one sentence, then the title). It plays before the parts on the series page, and at the head of the complete cut.
2. **A part card that moves**, as a drop-in replacement for `card.py`, for every part's next render.
3. **A short sting** (8–12 s): the title's last beat, for the head of each part.

## 1 · Main titles (60–80 s)

**The model:** the Cyberiad titles. Look at the film itself: `ffmpeg` sheets of `/home/user/2700-fa26/LAB 7 - CLASSES/cyberiad-titles/cyberiad-titles.mp4`. Read `src/build.py`, `src/shotlist.json` and `src/narrate.py` for how it was made. Take its grammar, not its look:
- shots cut from the films themselves, in series order;
- phrase intertitles that build one sentence across the cut;
- the premise as the payoff line;
- the title card last.

**The Kingdom's own look:** an engraved Ernst collage, the grey cast-iron marker, the Faith in Industry emblem, the river of cars, and red clay. It is not the Cyberiad's ink on black.

**The sentence (a proposal; keep it this short):**
> Beside a road, a hill. / On the hill, machines / built to open the sky. / A vulture that fell. / An eel cut from steel. / Every machine does exactly / what it was built to do.

- Set the intertitles as raised letters on cast iron, lit by a passing headlight. They are not white type on black.
- Between the intertitles, cut 1.5–3 s shots from the parts, in order:
  - Prologue: the survey sheet and the road cutting the hill;
  - I: Adam in the headlights;
  - II: the torch on the line and the eel lifting off the plate;
  - III: the souls in the congregation and the Sky Saw;
  - IV: the Superstructure broadcasting, lamps lighting on the river, and car 7 with the moth;
  - V: the stoves.
- Each phrase should land on a shot that shows it: "a vulture that fell" on the Vulture, "an eel cut from steel" on the Eelman.

**The title** forms from the emblem: the FAITH IN INDUSTRY ring draws itself, the three machines rise in it, and the marker plate is cast around it.
- It reads **THE MECHANICAL RIVERFRONT KINGDOM**, with *a Cyberiad of Druid Hill* below it.
- Then, small: *after the sculpture environment of Clark Ashton*.
- Ashton is credited in text only. He is never drawn or voiced (the bible's rule).

**Sound:**
- *Georgia Railroad* (Gid Tanner and Riley Puckett, Columbia, 11 Sept 1924; public domain; the file is in `part-3/ernst/sources/sound/georgia-railroad_018-066.m4a`) carries the sequence. Cut to its phrases.
- The river's traffic swell rises under it.
- One blow (a press, a stamp) lands with each intertitle.
- Over the title, the double act speaks one exchange, in the series voices:
  - the Vulture is `am_liam` at speed 0.8;
  - the Eelman is `am_puck` at speed 1.0, played at `pitch` 1.08;
  - see `part-4/ernst/build/series/voice.py` and `README.md`;
  - never `am_onyx` (Pugg) or `bm_lewis` (Trurl).
  - The exchange, as a proposal:
    > V: "And what does it make?"
    > E: "Exactly what it was built to."

**Gates:**
- −17±2 LUFS integrated;
- true peak ≤ −1 dBTP;
- faster-whisper small.en recall ≥ 0.9 per speaker;
- the casting gate as in the series (Vulture F0 below the Eelman's, its range no wider; the Eelman's rate ≥ 1.3× the Vulture's), or report the margins if the lines are too short for it;
- 960×540, 24 fps, H.264 + AAC, under 20 MB.

**Deliverables** (in `titles/`):
- `titles.mp4`;
- `stills/` and `contact.jpg`;
- `shotlist.json`, which names each shot as (part, film time, duration), so the cut can be rebuilt as parts are re-rendered;
- `build/build.py`, deterministic: `python3 titles/build/build.py` rebuilds it from whatever part films exist. It skips any part whose film is missing and says so;
- `method.md`;
- `sources.json`.

## 2 · The part card (6–8 s)

A drop-in replacement for `card(numeral, name, date, sub, t, d)` in the series kit, written as `titles/build/series/card.py`. Same signature, same 960×540 RGB uint8 output. Document it in `titles/build/series/README.md`.
- **The marker in its place:** it stands at the roadside at night or dusk, on its post, above the river of cars in engraving. It is not floating on cream.
- **The light:** a headlight sweeps across it, and the raised capitals catch the light letter by letter. The numeral and the name read first, then the years.
- **The emblem** at the top turns once, like a wheel.
- **It ends** with the plate held still, fully legible at phone size (480×270).
- Keep the series rule: the words are the part's number, name and years only, never Ashton's marker texts.
- Render one example for each of: PROLOGUE · THE FOUND EARTHWORK · 1845–1984, I · ADAM · 1989, II · THE LINE · 1993–1995, III · FAITH IN INDUSTRY · JULY 4, 1996, IV · THE SUPERSTRUCTURE · 1997–2002, V · THE STOVES · 2007–2013. Put them as `titles/cards/*.mp4`, each with the ring cue.

## 3 · The sting (8–12 s)

The title's last beat: the emblem ring, the plate and the series title, then a cut to the part card. Deliver it as `titles/sting.mp4` and as a function in the kit.

## Rules
- The rights rules of `SERIES.md` and the carried-over rules in `part-4/BRIEF.md` apply.
- Everything is either cut from the series' own films or made from public-domain engravings (pre-1931) or the kit.
- No WSB-TV, GPB or BooHoo Ramblers material.
- No engraver signatures visible.
- Nothing passes as Druid Hill, Atlanta or Ashton.
