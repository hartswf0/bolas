# Part V · The Stoves (2007–2013)

The third film of *The Mechanical Riverfront Kingdom* (`../SERIES.md`), on the model of the user's *Cyberiad* cinema (`../CYBERIAD.md`). It follows Part III (`../part-3/`, passed narrowly in round 2) and Part IV (`../part-4/`, being built alongside this one). Part IV's rules carry over in full; see "Carried over" in `../part-4/BRIEF.md`.

## Ashton's, and this film's
- **Ashton's** (`../REFERENCE.md` and his published accounts):
  - **The Stoves** (from 2007): rusted, numbered, human-shaped iron wood-burning stoves on legs, with faces looking out of their firebox doors. They are built to burn with real fire in their bellies, and the plan counts toward ninety-nine.
  - **The eelMobile** (2007): a blue-and-white bus.
  - **The Blowout Preventers** (2010): made after oil came up out of the Gulf of Mexico that year.
  - **The Bateman 5000** (2012): an outdoor steel cinema machine.
  - **55 Furnaces** (2013).
- **This film's proposal:**
  - Eleven stoves burn what a line brings up out of the ground, and flare in time with the pump.
  - The seventh stove is fed by hand, by the driver of car 7. In Part IV that driver was handed Number 13's idea, and their lamp lit on its own time. The thing handed on is now a fire.
  - The Blowout Preventer does exactly what it was built to do and shuts the line. Every fire on the line goes out. The hand-fed one does not. The pressure comes up somewhere else, where nobody built anything.
  - **The law:** a fire fed from the line dies with the line; a fire fed by hand keeps.
- **The Gulf:** treat the 2010 Gulf blowout as the grave public fact it is (eleven people died on the rig), spoken plainly and briefly. Do not show the rig's dead, put words in anyone's mouth about it, or name a company.

## The premise
The preventer does exactly what it was built to do. It shuts the line. It does not shut the ground.

## The shape (3–5 min)

| passage | what happens |
|---|---|
| **Card** | V · THE STOVES · 2007–2013 |
| **The eelMobile** | It is christened (2007). The Eelman is delighted and the Vulture is not getting on. |
| **The stoves** | They are made and numbered one by one, with a counter rising toward ninety-nine. **The Stoves are a chorus that speak only as numbers:** each says its own, as the Cyberiad's crowds speak in many voices. Faces look out of iron doors. The double act asks what they burn, and the answer is the line from the ground. |
| **The driver of car 7** | Comes up the hill (continuity from Part IV) and feeds the seventh stove by hand. |
| **2010** | The news reaches the hill as a band-limited radio voice, generic and clearly the series' own: the well in the Gulf is still flowing. A Blowout Preventer is built on the hill. |
| **The held scene** | `part-5/EKPHRASIS.txt` and `part-5/score/kingdom-v-score.json`, frame for frame, with no dialogue: 720 contiguous frames, start frame recorded. |
| **Aftermath** | Dark doors and dark faces, and one stove still burning. The black ground spreads. The chorus counts again, and only one number answers: "Seven." The double act takes in the law. |
| **The Bateman 5000** (2012) | The steel cinema machine projects the interlude toward Part VI. The footage is public domain (pre-1931) and labelled with its own place and year: marching, drill, crowds that do not know they are in a battle. It ends on a count: 55 Furnaces (2013), toward ninety-nine. |
| **Card** | VI · THE BATTLE OF DRUID HILL · 2014 |

## Held still: the scene and how it is measured
- **The score:** `tools/score.py` → `score/kingdom-v-score.json`, holding the events, every frame's state and a suggested stage.
- **The label values** are at the top of `tools/meter.py`. The area of a fire label is its strength.
- **Measuring:** use `Meter.frame(f - scene_start, lab)` and `sound_report(sc, <scene audio cut from the final film>)`.
- **Proof of the meter:** `tools/meter_check.py` → `meter-check.json`. The faithful version passes and each broken version fails.

| | invariant | measured |
|---|---|---|
| **K1** | The events land on time | ±0.25 s: 14 pump strokes, 5 ram blows, 5 sticks, the flow stopping at 17.6, eleven fires out (18.0 + 0.3k, far end first), the seep at 22.0 |
| **K2** | The line's grip | Before 14.5, every line-fed fire's area follows the pump (corr ≥ 0.6). The hand-fed fire does not (< 0.3), and it is alive in ≥ 95 % of the frames |
| **K3** | The shut | No flow after 17.8. The eleven go out far end first and stay out. The hand-fed fire burns on (≥ 95 %, and in the last frame). The rams are shut (gap ≤ 10 %) |
| **K4** | Elsewhere | The seep is absent before 21.5, present after 22.5, grows at least 3×, and is never near the preventer |
| **K5** | Heard | Every stroke, blow and stick is an onset (≥ 3× local median, ±80 ms). The pump is never heard again on its grid 18–29 (< 0.5) |

**Sound:**
- The fires can breathe and roar, but keep them continuous, with no clicks on the whole seconds 18–29.
- A stick is a knock of wood on iron.
- The rams are the heaviest blows in the series.

## Music
- *Georgia Railroad* and *John Henry* (1924) keep their roles.
- One more public-domain recording before 1926 may join, if it can be fetched via `archive.org/cors` and its rights basis recorded: a Georgia or Southern recording about fire, work or a train.
- Otherwise, synthesis from the stoves' own draught and roar.

## Rights
The rules are unchanged from Part IV's brief. One addition: no material about the real 2010 disaster beyond a plain spoken fact.
