# Part II · The Line (1993–1995)

A film of *The Mechanical Riverfront Kingdom* (`../SERIES.md`), on the model of the user's *Cyberiad* cinema (`../CYBERIAD.md`). It is the origin of the double act: the Eelman is born and the Meteorite Vulture takes its pole. It comes before the Part III pilot (`../part-3/`) in story order, and it is made after it, alongside Parts IV and V. The rules carried over from the pilot's reviews ("Carried over" in `../part-4/BRIEF.md`) apply in full.

## Ashton's, and this film's
- **Ashton's** (`../REFERENCE.md` and published accounts):
  - **The Eelman (1993):** a flat cut-steel eel with a human profile, sideburns, a pointed hat, an eye cut through and a barbed tail.
  - **Boundary (1994):** the wall that walls the yard off from the road.
  - **The vultures on their poles.**
  - **Kingdom Come, "a telephone line to heaven",** and a throne built for listening.
  - **In the series' own words:** "A line appears in the steel and introduces itself."
- **This film's proposal:**
  - The Eelman is the first figure that does not do exactly what it was made to do. It is drawn, cut exactly along the drawing, and set free, and then it moves by itself, away from where it was drawn, in silence.
  - **The law:** a line cut free does not have to follow its drawing.
  - This is the exception that every later part turns on. Number 13 is its descendant.
- **Ashton himself** appears only as the bible allows: as the hand at the bench, the soapstone line and the welder's arc. Use an engraved hand from a public-domain plate, never a likeness, and never voiced.

## The shape (3–5 min)

| passage | what happens |
|---|---|
| **Card** | II · THE LINE · 1993–1995 |
| **The workshop at night** (1993) | The bench, the plate, the forge glow. Adam and the Metal Men (Part I) stand outside facing the road, silent. Nobody on the hill talks yet. |
| **The held scene** | `part-2/EKPHRASIS.txt` and `part-2/score/kingdom-ii-score.json`, frame for frame, with no dialogue: 720 contiguous frames, start frame recorded. |
| **The meeting** | The first conversation in the series. The Eelman introduces itself ("A line appears in the steel and introduces itself"). The Vulture is unimpressed and says who it is and where it fell from. They are the series' double act from this moment, so their voices must be the ones the series keeps (see casting). |
| **Boundary** (1994) | The wall goes up between the yard and the river of cars. The Eelman asks what it keeps out. The Vulture asks what it keeps in. The vultures take their poles. |
| **Kingdom Come** | A telephone line strung up toward the sky, and a throne built for listening. The Eelman sits and calls up the line. There is a dial tone, and nobody answers, or something does: the swarm decides, and it must not be a voice of God. The Vulture has the last word. |
| **Interlude toward Part III** | 1995 → 1996, using public-domain film labelled with its own place and year. It ends on the card III · FAITH IN INDUSTRY · JULY 4, 1996. |

## Held still: the scene and how it is measured
- **The score:** `tools/score.py` → `score/kingdom-ii-score.json`. It includes the drawn path and its waypoint timing; the path may be moved and scaled, but its proportions must be kept.
- **The label values** are at the top of `tools/meter.py`.
- **Measuring:** use `Meter.frame(f - scene_start, lab)` and `sound_report(sc, <scene audio cut from the final film>)`.
- **Proof of the meter:** `tools/meter_check.py` → `meter-check.json`. The faithful version passes and each broken version fails.

| | invariant | measured |
|---|---|---|
| **K1** | The events land on time | ±0.25 s: drawn by 4.0, torch on at 5.0, the torch at each of the 9 waypoints, torch off at 15.0, the piece free at 15.5, the eye at 16.0, the hand gone at 16.5, the first move at 18.0, off the plate at 20.7, the vulture landing at 24.5 |
| **K2** | The torch follows the drawing | The flame is within 0.02 of the drawn line in ≥ 95 % of cutting frames. The cut only grows |
| **K3** | The line leaves its drawing | No hand after 16.6. Still until 18.0, then it moves by itself (≥ 0.3 of path by 24.0). It is off the plate after 21.5 and ≥ 0.06 away from its drawing in ≥ 90 % of frames |
| **K4** | The eye and the meeting | The eye is pierced at 16.0 and stays inside the eel. The vulture is absent before 23.0 and on the pole from 24.6. The eel is at the foot of the pole at the end |
| **K5** | Heard | The clang, the pierce and the wings are onsets. The torch hisses (2–8 kHz, ≥ 10 dB over the silence). **The line moves in silence:** no onset 17.6–23.8 above 0.4 of the clang |

The silence is the point: the machines and the hand make noise, and a thought does not.

## Music
- None of the 1924 recordings belongs here, except perhaps *Georgia Railroad* on the road beyond Boundary, filtered as if heard through the wall.
- The Eelman's leitmotif is introduced: a slow gliding tone, like a pedal steel.
- Kingdom Come's dial tone is part of the score.

## Rights
The rules are unchanged from Part IV's brief.
