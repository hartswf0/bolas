# The titles' additions to the series kit (`titles/build/series/`)

Three things the titles brief asks of every part's next render: the **part card that moves** (`card.py`, a drop-in for the pilot's), the **sting** (`sting.py`), and the **series title** they both come from. `voice.py`, `casting.py` and `leitmotif.py` here are unchanged copies of Part IV's kit, kept so the titles build on their own.

## Dropping it in

Copy `card.py`, `sting.py` and the folder `card_assets/` into a part's `build/series/`, replacing `card.py`. Nothing else changes:

```python
CD.card('IV', 'THE SUPERSTRUCTURE', '1997 – 2002', 'THE MECHANICAL RIVERFRONT KINGDOM', t, d)   # same call, same 960x540 RGB uint8
CD.end_card(pages, t, d)                                                                          # unchanged
```

`font`, `emblem`, `W`, `H` are still there, so `interlude.py` and `caption.py` keep working. If `card_assets/` is missing, `card.py` looks for the titles' own copy up the tree (`titles/build/series/card_assets/`) or in `$KINGDOM_CARD_ASSETS`. If it finds none, it draws a ruled sky and water of its own, so the render never fails.

## `card(numeral, name, date, sub, t, d)`: the marker in its place (6–8 s)

- **The place:** the grey cast-iron marker stands on its post on a red-clay bank at night. Behind it are Doré's night sky (Bible Gallery plate 44) and a dark far hill. Below it runs the river of cars: Doré's sea from *The Rime of the Ancient Mariner* (1876), with two lanes of the series' engraved sedans, their headlights and tail lamps lit, moving at their own speeds. The bank is the foreground of Doré's plate 59, cut above the engravers' signatures, printed in a red-clay ink.
- **The light:** a car on the road below sweeps its headlight across the plate (`card_timing(d)['s1']`). The relief is lit as raised iron: surface normals come from the letters' height map, and the light comes from the moving lamp. The numeral and the name catch the light letter by letter as the lamp passes each one, and hold it (the paint is reflective, like a road sign's). A second car, lower down (`s2`), then catches the years and the series line.
- **The emblem:** on the ring cue (0.6 s, where the parts already lay `saw_ring(196) + blow`), the FAITH IN INDUSTRY emblem turns once, like a wheel, easing in and out over about 2.4 s.
- **The end:** from about 4.5 s (scaled to `d`), a steady raking light from the river holds the whole plate. Nothing on it moves; only the traffic below does. It reads at 480×270: see `titles/stills/09_card_IV_held_480x270.png`.
- **Timing:** it fades in from black over 0.5 s, with no fade out. The words are the part's number, name and years, and `sub`, never Ashton's marker texts.
- **Cost:** about 0.3 s a frame on one core.

## `sting.py`: the title's last beat (9 s), then the card

```python
import sting as ST
ST.frame(t)        # 0 <= t < ST.D (9.0): RGB uint8
ST.audio()         # stereo float32 at leitmotif.SR, ST.D seconds, -17 LUFS, limited at 0.70
ST.ring_cue(d)     # the card's own sound: ring + blow at 0.6 s, the two cars passing, the river
```

1. The FAITH IN INDUSTRY ring draws itself in hot iron, clockwise from the top. The three machines rise inside it.
2. On the last beat of *Georgia Railroad* (recording 63.64 s), the plate is cast around the emblem: one blow, the saw ring, and the record stops dead. The iron cools from orange to grey outward from the emblem.
3. The roadside comes up out of the dark, and a headlight reads THE MECHANICAL RIVERFRONT KINGDOM, then *a Cyberiad of Druid Hill*.
4. At 4.9 s the credit comes in small, in text only: *after the sculpture environment of Clark Ashton*.

At 9.0 s the part cuts to its card. The card's marker stands in exactly the same place, so the cut is a match cut: the plate stays and only its words change.

A part's head is: `sting` (9 s), then `card` (its usual 6–7 s, with its ring cue). `titles/sting.mp4` shows this with 2.5 s of the III card.

## `title_frame(t, d, pace, credit_at, fade_out)` and `iron_words(text, t, d)`

- `title_frame` is the series title forming, as the main titles use it (pace 1.16, there 17 s with the double act's exchange and a fade). The sting is the same function at pace 0.62.
- `iron_words` gives the main titles' intertitles. The phrase is set in raised capitals cast in a bolted iron plate that fills the frame, rusted toward its edges. A car's lamp passes left to right across it over the card's length. `blow=` sets the time of the jolt as the phrase is struck.
