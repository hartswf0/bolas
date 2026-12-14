# Voice tryouts · The Mechanical Riverfront Kingdom

The user says the voices "are not fitting the vibe". This folder holds ten castings of the same short script, side by side, to listen to and choose from:
- idea 1: other synthetic voices;
- idea 2: found voices cut from archival film, after the Found Odyssey.

Open `index.html` to listen. Each tryout has its recipe, its casting-gate numbers, what the recogniser heard line by line and, for the found ones, every fragment with its film, year and URL.

**I cannot hear these files.** Every judgement below comes from measurements on the delivered `.m4a`:
- F0 and rate, from the series' `casting.py`;
- the spectrum;
- recall from faster-whisper small.en.

Treat the recommendation as a shortlist for your ears, not a verdict.

## The script (the same in every tryout)

| | |
|---|---|
| Eelman | Good morning! Allow me. I am a line, a steel line. |
| Vulture | You look like an eel in a hat. |
| Eelman | Then I am the Eelman! |
| Eelman | It is the one that broadcasts! |
| Vulture | It looks like a crane. |
| Vulture | Whatever goes up comes down. I did. |
| Star (the Vulture narrating) | Before I fell, I was a star. Every night I watched this hill, and the road below it. |

The lines are from Part II (the meeting) and Part IV (the Superstructure). In every tryout:
- lines are 0.6 s apart;
- the file is AAC at 96k, at −17.0 ± 0.1 LUFS, with true peak between −1.6 and −3.4 dBTP (measured on each file with ffmpeg ebur128).

## What in crisp modern TTS fights this world

The rest of the Kingdom is all found and old:
- the pictures are engravings cut from plates;
- the score is two 1924 acoustic records and open-air shape-note singing.

Only the voices are new, close-miked and clean. Measured the same way (energy of the louder half of the frames):

| | energy above 3.5 kHz | energy below 250 Hz |
|---|---|---|
| *John Henry*, Tanner and Puckett, 1924 (the series' excerpt) | −21.5 dB | **−32.7 dB** |
| *Georgia Railroad*, 1924 | −19.1 dB | **−33.5 dB** |
| the current Kokoro casting (tryout 0) | −16.0 dB | **−4.1 dB** |
| tryout 2, Kokoro through the 78 treatment | −28.2 dB | −13.2 dB |

The plainest mismatch is the low end:
- the 1924 records have almost nothing under 250 Hz;
- modern TTS puts a close, chesty proximity bass there, which is a 1990s-microphone sound;
- modern TTS is also roomless, noiseless, evenly paced and neutral in accent.

The period treatment closes about two-thirds of that gap: −13 dB, against the records' −33 dB. A steeper cut (300 Hz) would close more.

## The casting gate (series rule)

The rule has three parts:
- the Vulture's median F0 is below the Eelman's;
- its F0 range (IQR, in semitones) is no wider;
- the Eelman speaks at least 1.3× the Vulture's words per second.

How it is measured:
- with `part-4/ernst/build/series/casting.py`, as the critic does: YIN at threshold 0.1 over the recogniser's word spans of each line;
- words per second are counted over the lines;
- the star's line is measured but is not part of the gate.

| tryout | gate | median F0 V / E (Hz) | F0 IQR V / E (st), margin | words/s V / E (ratio) | recall V / E / star | >3.5 kHz / <250 Hz (dB) |
|---|---|---|---|---|---|---|
| 0-baseline-kokoro | **fails** (range) | 134.5 / 150.2 | 4.23 / 3.71 (−0.52) | 2.93 / 4.61 (×1.57) | 1.00 / 0.75 / 1.00 | −16.0 / −4.1 |
| 1-emigre-and-huckster-kokoro | pass | 110.8 / 167.3 | 1.93 / 4.37 (+2.44) | 2.81 / 4.62 (×1.65) | 1.00 / 1.00 / 1.00 | −19.0 / −3.2 |
| 2-parlour-78-kokoro | pass | 119.8 / 221.2* | 2.13 / 10.26* (+8.13) | 2.57 / 3.50 (×1.36) | 1.00 / 0.88 / 1.00 | −28.2 / −13.2 |
| 3-wireless-kokoro | pass | 130.7 / 185.2 | 1.60 / 3.69 (+2.09) | 2.62 / 4.05 (×1.54) | 1.00 / 0.88 / 1.00 | −26.0 / −8.6 |
| 4-arctic-and-librivox-piper | pass | 100.5 / 146.7 | 2.02 / 4.47 (+2.45) | 2.78 / 5.35 (×1.92) | 1.00 / 0.50 / 0.89 | −15.2 / −4.1 |
| 5-gloomy-and-northern-piper | pass | 104.2 / 133.2 | 1.71 / 2.64 (+0.93) | 2.58 / 4.59 (×1.78) | 1.00 / 0.38 / 1.00 | −19.8 / −3.0 |
| 6-baritone-and-reader-78-piper | pass | 104.3 / 136.9 | 0.82 / 7.12 (+6.30) | 2.78 / 5.10 (×1.84) | 1.00 / 0.88 / 1.00 | −22.2 / −15.6 |
| 7-found-collage-cast | fails (range) | 137.7 / 182.4 | 2.71 / 0.82 (−1.89) | 2.29 / 2.98 (×1.30) | 0.18 / 0.00 / 0.22 | −19.6 / −5.4 |
| 8-found-collage-open | fails (rate) | 132.7 / 249.1 | 2.72 / 10.26 (+7.54) | 2.95 / 2.52 (×0.85) | 0.36 / 0.38 / 0.33 | −23.5 / −7.6 |
| 9-found-answers | fails (range, as the baseline) | 134.7 / 151.1 | 4.29 / 3.68 (−0.61) | 2.93 / 4.61 (×1.57) | 1.00 / 0.75 / 1.00; answers 0.97 | −15.6 / −4.2 |

\* On band-limited, noisy audio, YIN makes octave errors. Read F0 on the 78 tryouts (2, 6) and on the found ones (7, 8) as rough.

What the table shows:
- **The baseline fails this script.** The Vulture's range is 4.23 st against the Eelman's 3.71. Part IV passed on its own lines; on these, `am_liam` with flattening (α 0.62) is still wider than `am_puck`.
- **The Eelman's recall drops on two words.** Whisper hears "line" as "lion" (E1), and the made-up word "Eelman" as "human" or "yeoman" (E2, whose only content word is "Eelman"). Every Vulture line in every synthetic tryout is recovered whole.
- **The rate rule is thinnest on tryout 2** (×1.36).

## The tryouts

### Idea 1: synthetic voices

These use Kokoro v1.0 (Apache-2.0) and Piper. Blends mix Kokoro style vectors, e.g. 0.6·a + 0.4·b. `am_onyx` and `bm_lewis` are never used, not even in a blend.

0. **Baseline** (`0-baseline-kokoro.m4a`). The current casting, as in Part IV:
   - the Vulture is `am_liam` at 0.8, PSOLA-flattened (α 0.62 toward 120 Hz), dry;
   - the Eelman is `am_puck` at 1.0, played 8 % fast, through the tin comb.
1. **The émigré and the huckster** (`1-emigre-and-huckster-kokoro.m4a`). A small room.
   - The Vulture is `im_nicola` at 0.78: Kokoro's Italian voice reading English, low and level. It is the Lem-ish Continental deadpan.
   - The Eelman is the blend 0.6·`am_fenrir` + 0.4·`am_puck` at 1.12, through the tin comb: a bright American salesman.
   - This is the widest F0 gap of any pair (110 against 167 Hz) and the only perfect recall.
2. **Parlour record, 78 rpm** (`2-parlour-78-kokoro.m4a`).
   - The Vulture is 0.6·`im_nicola` + 0.4·`bm_daniel` at 0.74, flattened α 0.8: a blended baritone that has lost its accent.
   - The Eelman is 0.6·`bm_fable` + 0.4·`am_santa` at 1.2: fable's sing-song lift, brightened.
   - Cut to an acoustic 78:
     - carbon-button grit;
     - a 0.45 s room;
     - a 250–3500 Hz horn band (8th-order low cut) with a 1.1 kHz resonance;
     - 0.55 Hz wow and 6.5 Hz flutter;
     - surface hiss at −30 dB swishing at 78 rpm, and crackle;
     - mono.
3. **The wireless, 1930s** (`3-wireless-kokoro.m4a`).
   - The Vulture is 0.6·`bm_daniel` + 0.4·`am_echo` at 0.8, flattened α 0.7 toward 118 Hz: a dry announcer.
   - The Eelman is 0.5·`am_santa` + 0.5·`am_puck` at 1.15: a high, quick talker.
   - The treatment: a carbon microphone in a 0.55 s studio, 200–4000 Hz, faint hiss, mono. It is lighter than the 78.
4. **Piper: a CMU Arctic baritone and a LibriVox talker** (`4-arctic-and-librivox-piper.m4a`). A small room.
   - The Vulture is Arctic `rms` at length 1.2: the deepest and levelest voice measured here. Its licence is CMU's, any use.
   - The Eelman is LibriTTS-R reader 176 at 0.8, played 6 % fast, through the tin comb: an amateur LibriVox reader with a wide lilt. CC BY 4.0.
   - It has the biggest rate contrast (×1.92), but the Eelman's recall is 0.50.
5. **Piper: the gloomy Englishman and the northerner** (`5-gloomy-and-northern-piper.m4a`). A small room.
   - The Vulture is SEMAINE `obadiah` at 1.1, flattened α 0.8. Obadiah was recorded acting gloom for an emotion corpus, so it is the only voice here made to be deadpan.
   - The Eelman is `en_GB-northern_english_male` at 0.8, ×1.04, through the tin comb. CC BY-SA 4.0.
   - **Obadiah is CC BY-NC-SA 4.0: non-commercial only.**
   - The range margin is the thinnest of the passing pairs (+0.93 st), and the Eelman's recall is the lowest (0.38).
6. **Piper on a 78: the baritone and the reader** (`6-baritone-and-reader-78-piper.m4a`).
   - The Vulture is Arctic `rms` at 1.2.
   - The Eelman is LibriTTS-R reader 2404 at 0.75, ×1.06, a reader who swoops.
   - Both go through the 78 treatment. This is the Piper-plus-period variant.

Piper was fetched from huggingface.co (rhasspy/piper-voices). Nothing was refused. Piper's VITS noise is redrawn on every run, so `build.py` writes seeded copies of each model (fixed seeds on its two RandomNormalLike nodes) and loads them fresh for each line. That makes every render reproducible.

Measured, but not cast:
- `en_US-norman`, `en_US-john`, `en_US-joe`, `en_US-ryan-low`, `en_US-kusal`, `en_GB-alan-low`, the `en_US-arctic` speakers awb, bdl, jmk and ksp, `semaine` spike, and about 60 LibriTTS-R readers.
- The reasons:
  - `en_US-joe` is creaky: YIN finds too few voiced frames to measure it.
  - `ryan` is CC BY-NC-SA.
  - `alan` is all rights reserved.
  - `lessac` has a restrictive licence.
  - The LibriTTS readers tried as the Vulture were too wide and too quick.

The licences are listed in `sources.json`.

### Idea 2: found voices (the Found Odyssey's method)

The source is the Cineosis Lab's Odyssey collection: `cineosis-lab/lab/odyssey/transcripts.json`, 2,960 clips with timed words. Each word ends where the next word begins.

The cuts:
- every cut moves to the quietest 10 ms near the transcript's boundary (a valley between words);
- each word is capped at a generous estimate of its own length, so music after it is not carried along;
- 12 ms fades, then the level is matched;
- a light room is laid over the whole.

The tryouts:

7. **The word collage, cast** (`7-found-collage-cast.m4a`). Each line is assembled left to right from the longest runs of its own words actually said in one clip. Each character has its own films:
   - **Eelman:** films from 1940–1959 whose titles are industrial, communications, building or booster subjects, with a clip speaking rate of at least 3.5 words/s.
   - **Vulture and star:** clips from 1930–1949 at no more than 3.2 words/s (slower, older documentary narration).
   - A second tier relaxes the year and keeps only the rate. A third tier is any allowed clip.
   - A fragment is refused if the voice around it in its clip measures outside the character's range (YIN: Vulture 75–145 Hz, Eelman 125–205 Hz), or cannot be measured.
   - Films whose voice has measured inside the character's band are preferred after that.
   - Words the archive never says (1930–1963) are cut from a word it does say: "eel" from the tail of "steel", "star" from "start", "allow" from "allowed". Otherwise they are left as a short silence: "broadcasts", "crane", "fell", "below" and others.
   - The Vulture's words are set 0.14 s apart and the Eelman's are run together.
   - In all: 53 fragments from 28 films.
8. **The word collage, open** (`8-found-collage-open.m4a`). This is the Odyssey's own method, unconstrained: the longest runs from any allowed clip, whoever says them. It is included to show the trade-off: open is about twice as intelligible (0.36 against 0.14) but is no character at all, with pitches swinging between men's, women's and children's voices.
9. **The archive answers** (`9-found-answers.m4a`). Each line is said in the current Kokoro casting, then answered by a whole sentence that a real person said on film. The answer is chosen by its words and themes, from the speaker's films and pitch range. The answers:
   - "Good morning!…" → *"Fine morning, good times."* (Valley Town, 1940)
   - "You look like an eel in a hat." → *"You all know what he looks like."* (Man of Action, 1955)
   - "Then I am the Eelman!" → *"But these are man-made."* (A Place to Live, 1948)
   - "It is the one that broadcasts!" → *"…engineers [raise] the antenna on top of the truck from which the program will be broadcast."* (RCA Presentation: Television, 1939)
   - "It looks like a crane." → *"The rotation of the cam lifts the end of the frame."* (Typesetting: Linotype, 1960)
   - "Whatever goes up comes down. I did." → *"You see, he didn't get up when father first called him."* (Good Eating Habits, 1951)
   - the star → *"It cannot see over a hillside or beyond the haze of distance."* (The Story of Television, 1956)

**Recall per line, found collages.** Choppy is the aesthetic, but these are mostly not intelligible to the recogniser:

| line | 7 cast | 8 open |
|---|---|---|
| E1 Good morning! Allow me… | 0.00 | 0.50 |
| V1 You look like an eel in a hat. | 0.25 | 0.50 |
| E2 Then I am the Eelman! | 0.00 | 0.00 |
| E3 It is the one that broadcasts! | 0.00 | 0.00 |
| V2 It looks like a crane. | 0.33 | 0.67 |
| V3 Whatever goes up comes down. I did. | 0.00 | 0.25 |
| N1 Before I fell, I was a star… | 0.22 | 0.33 |

What lowers the cast collage's recall and its gate numbers:
- most of its runs are single words from different films, about two words per second, all in different rooms;
- E3 also has a gap where "broadcasts" should be, and the collage has nothing to make "Eelman" from but "steel" and "man";
- on 1940s optical soundtracks under music, YIN at the series' threshold finds few voiced frames, so the gate numbers for 7 and 8 are rough.

The pitch rule did keep the two voices apart: Vulture 138 Hz, Eelman 182 Hz. But each character's range is made of many people.

## Recommendation (by the measures, for your ears)

1. **`1-emigre-and-huckster-kokoro`** is the strongest. It has:
   - the widest margins on every gate rule: F0 110 against 167 Hz, range +2.44 st, rate ×1.65;
   - perfect recall on every line, including "line" and "Eelman";
   - a Vulture that is low, narrow and foreign-tinged: the Lem/Klapaucius register without anyone's Cyberiad voice.
2. **`2-parlour-78-kokoro`** is the one that sits with the score. It passes the gate, and its recall is 0.96, with only "Eelman" missed. Its spectrum is the closest to the 1924 records: −28 dB above 3.5 kHz, a low end cut from −4 to −13 dB, and mono. If the voices should sound as if they came off the same shellac as *John Henry*, start here.
   - The rate margin is thin (×1.36).
   - The treatment could equally go on tryout 1's pair; `build.py` makes that a one-line change.
3. **`9-found-answers`**, if the found idea appeals. It is the found idea at its most intelligible: answers recall 0.97, all seven answers real 1937–1960 sentences, and a call-and-response like the Odyssey's. It keeps the baseline Kokoro lines, so it inherits the baseline's gate failure. Swapping in tryout 1's voices would fix that.

Also strong by the numbers:
- `3-wireless-kokoro` passes with good margins and has recall 0.96;
- `6-baritone-and-reader-78-piper` is the best Piper option: margins +6.3 st and ×1.84, recall 0.96.

The word collages (7, 8) I would not use for dialogue that must carry the story. Their sound may suit a held scene or an interlude (the Foragers, Part VIII, "gathering fragments of discarded ideas out of the air").

## Rights (read before adopting any found voice)

- **The series rule today allows only films before 1931 and sound recordings before 1926.** Every found fragment here is from a 1930–1963 film (the corpus is almost all 1935–1965). Adopting found voices would mean changing that rule, e.g. to *"public-domain archival films, verified per clip, as the Cineosis Lab uses"*.
- No clip is verified here. These are Moving Image Archive clips the Lab gathered, many of them Prelinger-type ephemeral films, which are usually public domain through lack of notice or renewal. That has to be checked per film.
- **Named public figures:** none is used. The build blocks titles with named public figures speaking:
  - astronauts (Friendship 7, Freedom 7, Apollo);
  - Lowell Thomas;
  - the Henry Ford film;
  - NBC and radio revues;
  - newsreels;
  - feature films with stars, such as *Back-Room Boy* (Arthur Askey) and *Broadway Limited*;
  - an unverifiable studio short, *Street of Memory*.
- One fragment is flagged `verify` in `sources.json`: *RCA Presentation: Television* (1939). The sentence used is the film's anonymous narrator, but David Sarnoff also speaks in that film.
- **No WSB-TV, GPB or BooHoo Ramblers material.** The build blocks those strings in titles and URLs. Ashton is never voiced.
- **Synthetic voice licences:**
  - Kokoro: Apache-2.0.
  - Piper Arctic `rms`: CMU licence, any use.
  - LibriTTS-R readers: CC BY 4.0 (credit needed).
  - `northern_english_male`: CC BY-SA 4.0.
  - **SEMAINE `obadiah` (tryout 5): CC BY-NC-SA 4.0, non-commercial.**
- `sources.json` records, for every fragment: its film title, year, clip URL, seconds, words, tier, measured F0 and transformations.

## How it was built (`build.py`)

To rebuild:

    nice -n 10 python3 build.py

This takes about 6 minutes on one worker.

- **Deterministic.** Two complete rebuilds from an empty synthesis cache gave byte-identical `.m4a` files. The reasons:
  - Kokoro runs single-threaded;
  - Piper uses the seeded models;
  - the period noise is seeded;
  - AAC is encoded bit-exact;
  - Whisper is greedy at temperature 0.
- **The found tryouts replay `selection.json`**, the fragments a search chose, so a rebuild fetches only the 62 clips actually used, one at a time, into the scratch cache. `build.py --search` searches the archive again; that cold search reads 191 clips to test their pitch.
  - Disclosure: while I tuned the pitch filters, 340 clips (about 100 MB) were fetched into the scratch directory, more than the "only the clips you use" rule intends.
- **Recogniser.** faster-whisper small.en decodes each line's window (±0.25 s) on its own. The recogniser is told where the lines are, never what they say. One long decode of the found collage lost its timestamps and stopped, so every tryout is measured this way.
  - Recall is the series' in-order recall of content words.
  - "eel man" heard as two words counts as "Eelman".
- **Outputs.** `results.json` holds every number above. The scratch cache is `/tmp/claude-0/s/829919379808/scratchpad/voices/` (Piper models, clips, synthesis); `VOICES_SCRATCH` moves it.
- **Nothing outside this folder is written.** The series kit (`casting.py`, `voice.py`, `leitmotif.py`) is imported from Part IV without bytecode.
