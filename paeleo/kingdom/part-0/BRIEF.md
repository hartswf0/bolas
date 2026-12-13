# Prologue · The Found Earthwork (1845–1984)

A film of *The Mechanical Riverfront Kingdom* (`../SERIES.md`), on the model of the user's *Cyberiad* cinema (`../CYBERIAD.md`). It comes before Part I: the hill itself, before any iron. The rules carried over from the pilot's reviews ("Carried over" in `../part-4/BRIEF.md`) apply in full.

## The bible's, and this film's
- **The bible's** (`../SERIES.md`): before the iron there is a red-clay rise beside a trail. The road arrives and widens, and the river begins to run. It is told only in maps, survey lines and the land's contour numbers.
- **This film's proposal:**
  - The hill is drawn as a survey sheet: six contour rings and a spot height at the crest.
  - A trail appears below it and is widened four times into a road. Every widening cuts higher into the foot of the hill, so the lowest ring is cut, then the second.
  - The top never moves.
  - Along the road the traffic begins, and its flow doubles with every widening. This is the Mechanical River of the series, beginning to run.
  - Last, a lot line is ruled across the hill and staked. The hill is property now, and what the road left of it is a found earthwork, ready for Part I.
  - **The law:** the road takes the foot of the hill, never the top. What it leaves is the ground the Kingdom is built on.
- **The numbers are the film's own.** The contour heights (976–996) and the crest's 997 are the survey sheet's, drawn for this film. They are not a claim about the real hill's elevations, lot or road history. State no historical date, road name, owner or event beyond the bible's span (1845–1984) unless you verify it from a public source and cite it in `sources.json`. When in doubt, leave the year off the sheet.
- **Who tells it.** As in Part I, the **Meteorite Vulture narrates from the sky, as a star, before it fell**. Use the series Vulture voice as Part IV recast it (`am_liam` at speed 0.8; never `am_onyx`, which is Pugg in the Sixth Sally, nor `bm_lewis`, which is Trurl), under the casting rule, and use it sparingly: at most about a dozen short lines in the whole film. The star has watched the hill since before the road; it does not yet know it will fall. There is no other speaker.
- **Ashton** is not in this film at all. It ends the night before his first figure.

## The shape (2–3 min)

| passage | what happens |
|---|---|
| **Card** | PROLOGUE · THE FOUND EARTHWORK · 1845–1984 |
| **The sheet** | A blank survey sheet in the night sky's light: the star looks down. The pen finds the rise. |
| **The held scene** | `part-0/EKPHRASIS.txt` and `part-0/score/kingdom-p-score.json`, frame for frame: 720 contiguous frames, start frame recorded. No speech in it. |
| **The river** | After the scene, the river at full flow, nose to tail, its hum steady; the lot line's stakes; the cut foot of the hill as a red-clay bank. The star's last lines. |
| **Interlude toward Part I** | 1984 → 1989, with public-domain film or engraving labelled with its own place and year (forges, iron, roadwork; nothing that passes as Atlanta or Druid Hill). It ends on the card I · ADAM · 1989. |

## Held still: the scene and how it is measured
- **The score:** `tools/score.py` → `score/kingdom-p-score.json`. It suggests a stage (ellipse rings, road band, lot line); any staging that keeps the events and the laws below will do.
- **The label values** are at the top of `tools/meter.py`.
- **Measuring:** use `Meter.frame(f - scene_start, lab)` and `sound_report(sc, <scene audio cut from the final film>)`.
- **Proof of the meter:** `tools/meter_check.py` → `meter-check.json`. The faithful version passes and each broken version fails: top_gets_cut, road_never_widens, flow_never_rises, cars_run_backwards, crest_moves, no_blows.

| | invariant | measured |
|---|---|---|
| **K1** | The events land on time | ±0.25 s: six rings at 1.0 + 0.8k; the crest at 5.8; the trail at 6.5; the road's top edge climbs in exactly four steps, at 9, 13, 17 and 21; the first car at 10.0; the lot line complete at 26.0 |
| **K2** | The road takes the foot, never the top | The road's top edge only climbs. The lowest ring keeps ≤ 90 % of its pixels after the cuts; the second keeps ≤ 97 %. Rings 3–6 change by ≤ 5 % from the crest to the lot line |
| **K3** | The river runs | Cars counted as they come on at the left: the rate rises at least 1.5× with every widening (the score has 0.5, 1, 2, 4 a second). They move left to right, on the road |
| **K4** | The crest holds; the hill becomes a lot | The crest marker never moves (≤ 0.005) and never vanishes. The lot line is absent before 24.9 and present from 26.0, straight, spanning at least half the frame |
| **K5** | Heard | The four widenings and the staking are blows (onsets). The traffic hum (60–300 Hz) rises ≥ 2 dB with every widening and ≥ 7 dB over all four, and stands ≥ 3 dB over the quiet before the first car |

**Sound:**
- The pen on paper while the rings are drawn.
- Each widening is a single blow: a pick, a tamper or a steam hammer, never an explosion.
- The traffic is swells, not clicks; its hum is the river and must grow.

## Music
- *Georgia Railroad* (1924) is the road theme of the series: here, a few bars at most, distant, when the road first carries traffic. Use only a recording published before 1926, and cite it.
- Otherwise synthesis: a low drone for the hill, the pen, the hum.

## Rights
The rules are unchanged from Part IV's brief. No real map, plat or survey of Druid Hill, DeKalb County or Atlanta is copied or imitated as such. Public-domain survey engravings or maps may supply texture, ruling and lettering, but must not pass as this hill.
