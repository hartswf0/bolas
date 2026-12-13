# Part I · Adam (1989)

A film of *The Mechanical Riverfront Kingdom* (`../SERIES.md`), on the model of the user's *Cyberiad* cinema (`../CYBERIAD.md`). It is the first part after the Prologue: the first iron figures on the hill, before the double act exists. It is made alongside Parts II, IV and V. The rules carried over from the pilot's reviews ("Carried over" in `../part-4/BRIEF.md`) apply in full.

## Ashton's, and this film's
- **Ashton's** (`../REFERENCE.md`, `../SERIES.md` and his published accounts):
  - **Adam** (1989), the first life-sized iron man, flat and riveted, facing the road, and then the Metal Men.
  - **The theft:** one of the early figures was stolen, and a woman's voice telephoned to say she knew where it was, then hung up.
  - **What followed:** afterwards everything was built too big to carry away.
  - Use these as "after Ashton's account", in short paraphrase only. The caller is anonymous: never identify, imitate or invent a real person.
- **This film's proposal:**
  - The figures want to be seen. Every passing car's headlights sweep them, and that is how the road sees them.
  - The theft leaves an empty place the light still crosses.
  - In that place the answer is built: a figure twice as tall, bolted down.
  - **The law:** what can be carried away will be; build it bigger than the hands that would take it.
  - This is where the Kingdom's scale comes from. Every tower in Parts III–V descends from this night.
- **Who tells it.** The double act does not exist yet: the Eelman is cut in 1993 and the Vulture lands in Part II. So, as a proposal, the **Meteorite Vulture narrates Part I from the sky, before it fell**: a star that watches the hill every night. It uses the series' Vulture voice, under the casting rule, and only a little, in the Cyberiad's narrator manner.
  - **Adam never speaks.** He rings like iron when struck.
  - **The caller** speaks a few words on a band-limited line.
  - **The commuters** are the river.
- **Ashton himself** is not voiced or drawn. If needed, he appears only as the bible allows: an engraved hand, the forge glow, a welder's arc.

## The shape (3–5 min)

| passage | what happens |
|---|---|
| **Card** | I · ADAM · 1989 |
| **The road and the rise** | The red-clay rise above the road, the cars at night, seen from the sky. The star-narrator begins. |
| **Adam** | Forged and riveted, he is set up facing the road. The first headlights find him. Then the Metal Men, one by one, all life-sized. |
| **The held scene** | `part-1/EKPHRASIS.txt` and `part-1/score/kingdom-i-score.json`, frame for frame: 720 contiguous frames, start frame recorded. The caller's few words are the only speech in it. |
| **Aftermath** | Bigger and bigger: the first booms, the first cranes, figures too big to carry. The star watches and decides to come down: the bridge to Part II, where it lands. |
| **Interlude toward Part II** | 1990 → 1993, using public-domain film labelled with its own place and year: forges, rivets, a telephone exchange. It ends on the card II · THE LINE · 1993–1995. |

## Held still: the scene and how it is measured
- **The score:** `tools/score.py` → `score/kingdom-i-score.json`.
- **The label values** are at the top of `tools/meter.py`. A figure's lit part is labelled separately while the beam is on it.
- **Measuring:** use `Meter.frame(f - scene_start, lab)` and `sound_report(sc, <scene audio cut from the final film>)`.
- **Proof of the meter:** `tools/meter_check.py` → `meter-check.json`. The faithful version passes and each broken version fails.

| | invariant | measured |
|---|---|---|
| **K1** | The events land on time | ±0.25 s: 20 headlight sweeps, the truck stopping at 8.0 and gone at 14.0, the figure lifted at 8.5 and in the truck at 11.8, the new figure rising at 25.5 |
| **K2** | Seen | Every sweep lights every figure standing there (≥ 90 % of sweeps), left to right |
| **K3** | The theft, Adam, the empty place | The taken figure stays gone after 12.0 and the others never leave. **Adam never moves** (≤ 0.005). The beam crosses the empty place in ≥ 90 % of sweeps from 12.5 to 25.4, and the place stays empty until the new figure |
| **K4** | Too big to carry | The new figure is absent before 25.4, then present. It is at least 2× the taken figure's height, standing on the ground in the empty place. The truck is gone |
| **K5** | Heard | The slam, the answer, the hang-up and four bolts are onsets. Two rings (380–520 Hz, ≥ 8 dB over the pause between them). The dial tone after the bolts (330–460 Hz, ≥ 8 dB over the quiet before the rings) |

**Sound:**
- The passing cars are swells, not clicks.
- Adam rings once, at the end, when the next headlights find the new figure; the swarm places it.
- The speech gate covers the caller's words.

## Music
- *Georgia Railroad* (1924) is the road, as in the pilot, here heard faint, as if from a passing car's radio.
- No *John Henry* yet: Number 13 has not been born.
- Synthesis from forge and rivet.

## Rights
The rules are unchanged from Part IV's brief. The caller is anonymous and generic.
