# Part IV · The Superstructure (1997–2002)

The second film of *The Mechanical Riverfront Kingdom* (`../SERIES.md`), on the model of the user's *Cyberiad* cinema (`../CYBERIAD.md`). It follows the Part III pilot (`../part-3/`). The pilot passed narrowly at critic round 2; its open repairs are folded into **Carried over** below.

## Ashton's, and this film's
- **Ashton's:** the Superstructure, built in his backyard over five years with cranes and scaffolding and unveiled in 2002. Black angled booms lean together like crane jibs over a machine of boiler, gears and flywheels on a wheeled carriage (`../REFERENCE.md`).
- **Also Ashton's** (his own account, paraphrased and never voiced):
  - **The Sewer Brick Road** leads to the Superstructure, paved with municipal manhole covers.
  - **The Super Hoser** sprays the people outside on the road.
  - **Recruits** come to the gate hoping to become the ones holding the hose. Those who get in with the right credentials take over the hosing.
  - **The Super Dogmatizer** manufactures belief and beams instructions out through the **Idea Transmission Terminus**. His example was ruinous advice to put one's savings in a company's stock.
  - **Credit:** use these as "after Ashton's account", in short paraphrase only. Name no real school, company or person.
- **This film's proposal:**
  - The Dogmatizer *stamps a serial number on every idea*, and only stamped ideas can be broadcast.
  - Number 13, now older, arrives with an idea nobody sent him. It has no number, so the press cannot stamp it, the broadcast stops, and he hands it on to one car instead.
  - **The law:** a belief with no serial number cannot be broadcast, only handed on.
  - The seed is "The Last Independent Thought" in the research notes behind this series: an old man arrives with an idea that has never been transmitted to him; asked where he got it, he says he was sitting on his porch, and the facility goes into emergency.

## The premise, as in the Cyberiad
The machine does exactly what it was built to do. It stamps and sends whatever has a number. The thing it cannot do is the story.

## The shape (3–5 min)

| passage | what happens |
|---|---|
| **Card** | IV · THE SUPERSTRUCTURE · 1997–2002, using the series card. |
| **The building** | A year counter runs 1997 → 2002. Booms rise and scaffolding comes and goes; the Vulture sits on a different pole each year. The Eelman is thrilled: it is the other hole in the sky, the one that broadcasts. |
| **The road and the hose** | The Sewer Brick Road, its covers in the grass. The Super Hoser sprays the road. A queue at the gate holds diplomas, and the ones let in come out on the platform holding the hose. |
| **The machine** | The press stamps a number on every idea. The ideas go up the Terminus, and the lamps in the cars on the river light together. The Dogmatizer's voice comes on a telephone line with advice ("Put your savings in the company stock"). The Vulture asks what happens to an idea with no number. |
| **Number 13** | Seven years on, older, on a porch: a generic engraved porch, not Ashton's house. He has an idea. Nobody sent it. |
| **The held scene** | `part-4/EKPHRASIS.txt` and `part-4/score/kingdom-iv-score.json`, frame for frame, with no dialogue. 720 contiguous frames; record the start frame. |
| **Aftermath** | Inspectors' voices on the line ask, "Where did you get it?" Number 13 speaks his first and only line in the series so far: "On my porch." The double act takes in what it means: it cannot be broadcast, only handed on. The one car with its own lamp drives on. |
| **Interlude toward Part V** | Fire in a belly. Public-domain film of foundries, furnaces and stoves, labelled with its own place and year, ending on a face looking out of an iron door. |
| **Card** | V · THE STOVES · 2007–2013. |

## Held still: the scene and how it is measured
- **The score:** `tools/score.py` → `score/kingdom-iv-score.json`. This holds the events, every frame's state and a suggested stage. Builders may restage, but the measures are relational.
- **The label mask:** hand one to the meter with every scene frame. The values are documented at the top of `tools/meter.py`, e.g. 9 is Number 13, 30+i is car i and 50+i is lamp i (only while lit). Measure with `Meter.frame(f - scene_start, lab)` and `sound_report(sc, <scene audio cut from the final film>)`.
- **Proof of the meter:** `tools/meter_check.py` passes the faithful schematic and fails each broken one (`meter-check.json`).

| | invariant | measured |
|---|---|---|
| **K1** | The events land on time | ±0.25 s: 20 blows, 7 limping steps on the 7 covers, the gate, entering, the idea shown, the blow that stops short at 12.0, the lamps going dark, the alarm on and off, taking it back, the exit, the hand-on at 20.5, eleven lamps relighting at 21.4, and him gone by 26.0 |
| **K2** | The broadcast's grip | Before 12.0 every lamp follows the broadcast (corr ≥ 0.7). In the emergency (12.4–20.4) every lamp is dark (≤ 3 % lit). After 21.0 eleven follow again (corr ≥ 0.7). Lamp 7, handed the idea, does not (corr < 0.3); it is still alive (≥ 12 % lit) on its own steady period (1/0.62 s ± 0.25) |
| **K3** | The hose | It sprays while the broadcast runs (≥ 90 %), stops in the emergency (≤ 5 %), never passes the gate inward, and soaks Number 13 on the road (≥ 1 s of overlap) |
| **K4** | The idea | It appears only from 9.5 to 20.5. The press never lands on it (always above it, never covering it). He carries it out, and it ends inside car 7 |
| **K5** | Heard | Every blow and every step is an onset (≥ 3× local median, ±80 ms). The blow at 12.0 is silent (< 0.35 of the median blow, < 2× local). No blow is heard on the stopped grid 13–20 (< 0.5) |

**Sound in the scene:**
- The Dogmatizer's voice on the line may sound while the press runs.
- **The alarm** must not put onsets on the whole seconds 12–20: use a glide or a siren, not clicks on the grid.
- **The steps limp:** long, short, long… They are out of step with the press, and that should be heard.

## Carried over from the pilot (its open repairs, now series rules)
1. **Voice casting.** The Vulture must be lower and slower than the Eelman: median F0 below the Eelman's, a range no wider, and the Eelman at least 1.3× the Vulture's words per second. Measure F0 (e.g. YIN) and rate, report them, and keep the recogniser gate at ≥ 90 % per speaker. Recast if needed. Every speaker in Part IV must pass the gate, Number 13 included.
2. **Listeners react.** In two-shots, the listener moves (≥ 1 % moving pixels in their box) during the other's lines. A key line gets a reaction close-up within 1.5 s.
3. **The Eelman shares the frame** with the machines he talks about.
4. **The 1924 recordings must sound like the records:** keep the surface noise and strums when a recording is a character's theme.
5. **True peak ≤ −1.0 dBTP**, with integrated loudness −17 ± 2 LUFS.
6. **Whatever is named is wholly in frame** when it is named.
7. **No engraver's signature** ("G. Doré", "Quartley" …) is visible, unless it is used on purpose as a seam and documented.
8. **Ashton's real look:**
   - the Meteorite Vulture gets a grey-green cast-metal look in at least one passage;
   - faces look out of iron;
   - the Superstructure is built from the booms, boiler, gears and flywheels described in `../REFERENCE.md`, rusted and crowded rather than clean.
9. **The film stays under 45 MB:** compress harder, since GitHub warns at 50 MB.

## Rights (unchanged)
- **May be used:**
  - public-domain pictures and film published in the US before 1931;
  - public-domain sound recordings published before 1926;
  - CC0, or CC BY credited;
  - the swarm's own drawing and synthesis;
  - Kokoro voices (Apache-2.0).
- **Ashton:**
  - his sculptures are consulted from photographs, never reproduced;
  - he himself is never voiced, drawn or imitated.
- **Excluded:** no WSB-TV, GPB or BooHoo Ramblers material.
- **Nothing passes as Druid Hill, Atlanta or Ashton.** The end card credits "after Clark Ashton's Mechanical Riverfront Kingdom, Druid Hill, DeKalb County, Georgia" and separates his work from this film's proposal.
