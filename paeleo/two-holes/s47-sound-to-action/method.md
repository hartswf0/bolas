# SCION 47 · Sound-to-Action: Viseme and Gesture Swarm. PAE-10, *The two holes in the sky*

**Film:** `film.mp4` (960×540, 24 fps, 720 frames = 30.0 s, H.264 + AAC stereo, 3.7 MB).
**Rebuild:** `python3 build/render.py` (numpy, scipy, Pillow, ffmpeg; about 90 s; seeded, so the mix is bit-identical between runs).

**Nobody in this run can hear.** No builder and no critic listened to this film. Every claim about the sound below is measured (onsets by spectral flux, levels by RMS, spectra) or follows from how the code builds it ("by construction"). None of it says how the film sounds to a listener.

## Thesis

**The sound happens first; the picture is what the sound does to bodies.** A thing in the picture moves only when a sound tells it to:

- **The Saw's strokes.** Each struck stroke lifts one soul out of its car. Each soul calls its own number as it comes out ("one", "two" … "twelve"), the way a shape-note class calls the page before it sings.
- **The thirteenth stroke is a measured silence.** Every sound is gated to nothing from 8.98 to 9.5 s. The silence moves the picture too:
  - the blade draws back for a stroke that never comes, and holds there for a second;
  - the twelve shut their mouths, hold up their beating hands and look down at the thirteenth car;
  - the thirteenth, in its car (the oval portrait at top centre), keeps its mouth closed. Its silence is its first refusal.
- **The twelve sing.** Each sings its shape syllable (fa, sol, la, mi) on its own downbeat. The hand comes down on the beat, and the sway passes centre on it. So the twelve's own singing is what spreads them apart. At 11.0 s all twelve downbeats land at once: one chord, twelve hands down together, the first hole flares. Then they drift apart.
- **The voice on the line holds them.** The voice comes down a line from the square hole: one voice, band-limited like a telephone, reciting on one note, two seconds to the bar. Strings run down from the line to each of the twelve, and the twelve's own voices fade out. From then on their mouths take *the voice's* visemes, all twelve the same, and they stop blinking. Their syllables are gone.
- **The hook.** It comes down one ratchet click at a time. A heavy catch at 20.0 s stops it above the thirteenth. Then the twelve turn their eyes to the thirteenth.
- **The thirteenth refuses.** It climbs out late. First it breathes in (17.78 s), then it calls its own number, "thirteen". It sings "do" on its own 0.8 Hz beat. It never mouths the voice: its lips stay pressed while the voice sounds.
- **The stitches.** Each needle punch closes the square hole by a fifth, cuts the voice by a fifth, and makes the twelve flinch (blink). The fifth stitch cuts the voice in the middle of the word "line".
- **The release.** A falling twang drops the line. The twelve get their own syllables back and sing their way down to their cars. Each landing is a latch.
- **The end.** The engines rise and the river moves on. The first hole's high shimmer never stops.

**The defining passage is 8.6–11.0 s:** the last stroke, the silence that moves everyone, then the twelve singing apart until one chord.

**What would make it bland:**
- mouths that flap whenever anything is loud;
- a silence that is only an absence;
- a lock that is only a change of numbers and not a change of who is speaking.

## Made of

- **`build/sound_score.py` → `sound-score.json`. The sound, built first.** 189 events. Each has a time, a kind, who makes it, how it is made and the action it causes. The kinds:

  | kind | count | kind | count |
  |---|---|---|---|
  | stroke | 12 | line_click | 1 |
  | call (numbers) | 13 | voice (syllables) | 22 |
  | silence | 1 | lock | 1 |
  | syllable | 86 | ratchet | 25 |
  | unison | 1 | catch | 1 |
  | carrier (dial tone) | 1 | breath | 1 |
  | creak | 1 | stitch | 5 |
  | twang | 1 | thud | 1 |
  | landing | 13 | rev | 1 |
  | river | 1 | shimmer | 1 |

  It also holds:
  - each soul's **pulse**: its own phase in eighth-cycles, with every eighth pulse a sung downbeat;
  - the voice's viseme track at 24 fps.

  From the held-still score it takes only the stroke and stitch times, the souls' own frequencies, the voice frequency, the moment of unison and the river's crawl.
  - **The one place it departs from the score.** The score's pull into the voice's phase uses a wrap that jumps once for the fastest soul, at 15.58 s. Here the pull is taken by a fixed whole turn instead, so no soul teleports.
- **`build/voice.py`. Typed phoneme timing → audio and → visemes.**
  - **Synthesis:** harmonic plus formant envelope. Each harmonic of the glottal source is weighted by an F1/F2/F3 envelope that moves through the phonemes; band-noise fricatives and stop bursts are added.
  - **Visemes:** the sprite set is rest, M, F, TH, T, E, O, A and breath. The mouth leads the sound by 30 ms.
- **`build/sound.py`. The mix.** Struck iron (inharmonic bar partials and a crack) for the strokes, the numbers and syllables, a dial tone (350 + 440 Hz) that opens the square hole, a relay click, the voice on the line (300–3400 Hz, driven, crackle), ratchet clicks, a catch, a creak, needle punches, a falling plucked twang, a thud, latches, the river drone and the rev, wind, the first hole's shimmer, and a 1.6 s reverb send.
  - **Sonic perspective:** each sound is panned to where its maker stands.
- **`build/picture.py`. The picture.** It reads only `sound-score.json` and `build/stage.py`. Typed state per frame:
  - each soul's rise and descent (stroke and landing events), its phase from its pulses, its viseme, its gaze (the sound it attends to), its blinks and its beating hand;
  - the Saw's blade angle;
  - the holes;
  - the hook's notch;
  - the Stitcher's joint angles (two-link inverse kinematics to the needle).

  **The world:**
  - **Souls:** shape-note heads. The four shapes are triangle, oval, rectangle and diamond. The thirteenth is the seven-shape "do" (a house shape), the only soul outside the four.
  - **Towers and road:** lattice iron towers on a dark hill; thirteen cars on the road.
  - **The holes:** a torn, warm first hole that widens from the point where the blade strikes; a hard, cold square that closes like a mouth.
  - **The portrait:** an oval portrait of the thirteenth, top centre, from 7.3 to 28.3 s. It is the archived portrait of the swarm's proof scene, moved into this scene. It hands no labels to the Meter.
- **`gesture-map.json`:** each soul's viseme, hand, gaze, blink and phase at 4 Hz, sampled from the picture state.
- **The label mask:** every frame hands one to `Meter.frame()` at full resolution. No frame is skipped.

## Measured

From this film's own label masks and audio (`invariants.json`).

**All five invariants hold.**

- **I1. Every event at its time.** All 30 events are found within the tolerance.
  - The largest offsets are stitch_5 +0.10 s, river_moves_on −0.08 s and locked +0.08 s.
  - The twelve strokes are found at +0.00 to +0.03 s, and hook_stops, line_gone and all_home at 0.00.
- **I2. Unity passed through, not held.** Required values are in brackets.

  | window | measured | score's own value |
  |---|---|---|
  | near 11.0 s, minimum (< 0.2) | 0.017 | 0.00 |
  | 9.6–10.2 s (> 0.3) | 0.76 | 0.97 |
  | 12.2–13.2 s (> 0.3) | 0.64 | 0.64 |
  | 16.5–24.0 s (< 0.15) | 0.031 | 0.03 |
  | 26.3–27.6 s (> 0.3) | 0.72 | 0.90 |

- **I3. The first hole stays open; the second is shut.**
  - The first hole is present in 100 % of frames from 2.6 s and in the last frame.
  - The square hole is absent before 13.4 s and after 24.6 s, and it is above the first.
- **I4. The thirteenth never locks.**
  - Its correlation with the twelve is −0.23 and its mean distance is 0.85 amplitudes.
  - The hook is above it in 100 % of frames from 20.0 to 24.4 s.
  - It is absent before 17.75 s.
- **I5. The strokes are heard, the thirteenth is not.** Ratios are to the local median of spectral flux (required: at least 3×).
  - **Strokes:** 12.1× to 25.6×.
  - **Stitches:** 14.7× to 20.6×.
  - **The empty slot at 9.2 s:**
    - its peak is 0.0 % of the median stroke onset and 0.0× its local median;
    - its RMS is −118 dB in the film's decoded AAC (about −180 dB in the wav).

**Other sound measurements, on the film's audio:**
- **Spectral-flux onsets** (peak over the local median):
  - the unison chord at 11.0 s: 8.1× (the twelve downbeats landing together make one onset);
  - the catch at 20.0 s: 5.1×;
  - the thirteenth's "thirteen" at 18.3 s: 2.6×.
- **RMS by section:**

  | section | span (s) | RMS (dB) |
  |---|---|---|
  | river | 0–2 | −44.7 |
  | strokes | 2–8.9 | −25.2 |
  | silence | 9.0–9.5 | −118.3 |
  | the twelve singing | 9.6–13.4 | −24.8 |
  | the voice | 14.5–22 | −26.4 |
  | stitches | 22–24.4 | −29.6 |
  | going home | 25–28 | −25.8 |
  | the rev | 28–29.6 | −33.2 |

**Structurally verified, on the code's own state** (`gesture-map.json`, 1,102 soul samples):
- 572 samples have an open mouth.
- 420 of those are the twelve, while held, taking the voice's visemes.
- **0 samples have a mouth open with no sound of that soul's own at that moment.** No flapping in silence.
- **By construction:**
  - the voice's gain steps down a fifth at each stitch;
  - the twelve hold no syllable of their own between 16.0 and 24.4 s;
  - every hand-down is a sung downbeat while a soul sings.

## Judged, not measured

None of these has been judged yet; an independent viewer must judge them:
- whether the silence at 9.2 s reads as everyone holding their breath, or as a dropout;
- whether the twelve's identical lip-sync reads as *being spoken through*;
- whether the thirteenth's pressed lips and late "thirteen" read as refusal;
- whether the glance at 20.0 s reads as the twelve looking at the one the hook waits for;
- whether the oval portrait helps or distracts.

## What an independent critic should check (the builder is not the critic)

Watch at normal speed first. Then check the exact frames:

1. **The silence, frames 214–240 (8.9–10.0 s).** The blade is drawn back and held, the twelve's hands are up, their mouths are pressed, their eyes are down at car 13, and the portrait does not answer. Repair condition: if the hold reads as a freeze-frame rather than a held breath, the souls' sway must visibly continue while everything else holds. (It does continue in the code. Check that it reads.)
2. **The unison, frames 260–270 (10.8–11.25 s).** Do twelve hands down together and the first hole's flare read as "together, once"? Then frames 270–320: do they visibly drift apart?
3. **The lock, frames 360–390 (15–16.25 s).** The strings arrive one by one and the souls cool to the square's colour. Then frames 400–580: twelve identical mouths moving with the voice while the thirteenth's lips stay shut.
4. **The voice: can a listener make out any words?** Neither the voice nor the called numbers are verified as intelligible. This is the most likely failure. Repair condition: a listener can write down at least "telephone", "glory" and "line" from 14.5–24.4 s, and at least half of the numbers 1–12 from 2–9 s.
5. **The hook and the thirteenth, frames 470–590.** The hook stops above the thirteenth, the thirteenth sways at its own pace and sings "do" against the twelve's held stare.
6. **The stitches, frames 528–586.** Five needle punches, the square closing by fifths like lips, the twelve blinking on each. Then 586–600: the twang and the falling line.
7. **Staging.** The souls are small (heads about 26 px). Are their mouths readable at 960×540, or only in the portrait?
8. **Rights.** Check `sources.json`: no outside recording is in the film.

## Known limits

- **The intended voice is not in the film.** The Berge Sisters' *The Royal Telephone* (Rainbow 1058-B, archive.org item `78_the-royal-telephone_the-berge-sisters-f-m-lehman_gbia0438756b`) could not be downloaded: archive.org file downloads redirect to data-node hosts this session's network refuses.
  - Its label photograph was seen. It is undated, so the 1922 date rests on archive.org's catalogue alone.
  - The voice on the line is the swarm's own formant synthesis, reciting the refrain's 1919 words on one tone. It is not an archival voice, and its intelligibility is unknown.
- **The faces are small.** At full frame the twelve's visemes read mostly as open/closed/round. The full viseme set is legible only in the thirteenth's portrait.
- **No independent critic round was run in this session.** No verdict exists, and the acting choices are unverified.
- **Phase comes from the score.** The souls' timing is the score's phases (audio-driven in this film's sense: the beat list drives both the sound and the body). An actor-directed timing pass (anticipation before each downbeat, varied holds) was not tried, as section 6 of the prompt suggests.
- **Sonic perspective is thin.** It is panning and one reverb send; distance does not filter.
- **The towers are generic.** They are lattice iron of the swarm's own drawing, from Ashton's published descriptions of their functions only. They make no claim to resemble his sculptures.

## Method library (technique → conditions → proof → failures → repair → rejected)

- **Sound score as the only input to the picture.**
  - Conditions: a scene whose events are all audible.
  - Proof: I1 passes with every picture event caused by a score event.
  - Failure seen: phase interpolated between sparse sung beats made the lock late (found at 16.25 s against 15.71 s).
  - Repair: keep the pulse at eighth-cycles, so the beats are a subdivision of the phase. Lock was then found at 15.79 s.
  - Rejected: reading the score's x positions directly in the picture.
- **Measured silence.**
  - Conditions: an onset must be absent.
  - Proof: I5 gap 0.0×.
  - Repair pattern: gate everything (ambience, reverb tails) around the slot and bring it back slowly, squared over 0.5 s, so the return makes no onset.
  - Rejected: only leaving the stroke out. The ring of stroke 12 and the souls' calls then fill the slot.
- **Lip-sync as possession.**
  - Conditions: a lock whose meaning is "someone else is speaking through them".
  - Proof: the gesture map shows 420 samples of held souls with the voice's visemes and 0 open mouths without a sound.
  - Rejected: the twelve singing the voice's line aloud. That would be a choir, not one voice on a line.
