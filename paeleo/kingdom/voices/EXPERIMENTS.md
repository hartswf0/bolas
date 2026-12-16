# Voice experiments · lab notebook

*The Mechanical Riverfront Kingdom* is an animated series after Clark Ashton's sculpture environment on Druid Hill, DeKalb County, GA, made with the PAELEO / SCION method. This notebook records every voice experiment in order:
- what it set out to do;
- what it is made from;
- the exact command that rebuilds it;
- what was measured;
- what the director said about it.

Use it to reproduce the work, or to take the method into your own project. Newest experiments are at the bottom; the page (`index.html`) shows the films.

## How this came about

The series' first voices were Kokoro text-to-speech, with one voice per character, as in the *Cyberiad* films it is modelled on (`../CYBERIAD.md`). The director heard them and said they "are not fitting the vibe": the pictures are 19th-century engravings and the score is 1924 Georgia records, and the voices were the only clean, modern thing in the film.

Two ideas followed:
1. **Other synthetic voices.**
2. **Found voices:** sentences said by real people in archival films, in the manner of the *Found Odyssey* (`hartswf0/cineosis-lab`, `lab/odyssey`).

The found voices became the main line of work. The question they keep asking is how far a voice that was never meant for this story can carry it.

Then the director turned the work in three directions (14 Dec 2026):
- "the voice matters more than the world, but you can't leave the world behind";
- let the archive's sound lead, so that new SCION passes build the world from its words;
- make the voices more Southern, and look for Clark Ashton's own voice.

## The shared materials

| What | Where | Rights |
|---|---|---|
| The series' scripts | `../part-*/ernst/build/script.json` | own work |
| The series' films (picture for the audition and the Found Cut) | `../part-*/ernst/film.mp4` | own work; plates are public-domain engravings, every one listed in `../part-*/ernst/sources.json` |
| The Part II drawing kit (sky, plain, pole, the Vulture, the Eelman) | `../part-2/ernst/build/lib/` | own drawing on public-domain plates |
| The archive: 2,960 clips from 636 films (1930s–2000s), each with word-start timestamps | `hartswf0/cineosis-lab: lab/odyssey/transcripts.json` (md5 `71f828730ab1…`); clips are fetched from the URLs in it and cached | films of 1930–1963 are used. **They are outside the series' sources rule (films before 1931), and that is flagged on every page.** |
| Kokoro-82M v1.0 (ONNX) | `/root/kokoro/kokoro-v1.0.onnx`, `voices-v1.0.bin`; kokoro-onnx 0.6.1 | Apache-2.0 |

**Exclusions everywhere:**
- *All My Babies* (a private person) and *Alphabet Conspiracy* (credited actors);
- transcripts the archive got wrong ("There's no it said mr.", "Let's get in the No, Miss Mary.", "Look out, Mr.") and "I'll hear it." (unintelligible);
- anything from WSB-TV, GPB or the BooHoo Ramblers;
- Clark Ashton is never voiced, drawn or imitated (`../SERIES.md`).

**Software:** Python 3.13, numpy 2.5, scipy 1.18, Pillow 13, ffmpeg 6.1, faster-whisper 1.2.1 (small.en, int8, CPU), sentence-transformers 6.3 (all-mpnet-base-v2; cross-encoder/stsb-roberta-large), torch 2.15. The machine is 4 shared CPU cores; every long job runs under `nice -n 10`. Clips are cached in `$VOICES_SCRATCH/clips` (see `build.py`).

**Measures used throughout (the evidence labels follow SCION doctrine 14: *measured*, *perceptually judged*, *unknown*):**
- **Loudness:** BS.1770 integrated loudness (target −17 LUFS) and true peak (ceiling −2 dBTP before AAC), measured with ffmpeg `ebur128=peak=true` on the delivered file.
- **Recall:** faster-whisper small.en transcribes each sentence's own span, and recall is the share of the intended words it hears. Long windows are not used: Whisper skips later sentences.
- **Frame count:** counted by ffprobe, and must equal the json.
- **Listening:** none of this has been listened to by the builder. Every "sounds like" here is a measurement or the director's ear.

## The experiments

### 1 · Ten tryouts, and the audition film — `build.py`, `audition.py`
- **Made from:** the same seven lines cast ten ways: Kokoro castings and blends, Piper, period treatments (a 78, a wireless) and found voices.
- **Measured:** the series casting gate. The Vulture's F0 must be below the Eelman's, its F0 range no wider, and the Eelman at least 1.3× faster. Also loudness and recall. All results are in `results.json` and `README.md`.
- **Rebuild:** `python3 build.py` then `python3 audition.py` → `tryout/*.m4a`, `audition.mp4` (5:09).

### 2 · Found answers by meaning — `found_answers.py`, `found_reel.py`
- **Idea:** for each of the series' 296 sentences, find a *whole* sentence that a real person said in one film and that means the same.
- **Method:**
  - Archive sentences come from films of 1930–1963: 3–25 words, 1–9 s, capital letter to full stop, no digits.
  - all-mpnet-base-v2 retrieves the 60 nearest by cosine.
  - A cross-encoder scores **carry**, how well the found sentence carries ours (0–1). The best 8 are kept, one per film.
- **Result (measured):** 29 of 296 sentences are carried at ≥ 0.55. No single film can carry a character: the best film covers 4 of 136.
- **Rebuild:** `python3 found_answers.py` → `found-answers.json`, then `python3 found_reel.py` → `found-reel.mp4` (2:16; 46 answers at carry ≥ 0.5, each archival sentence used once; −17.6 LUFS, −1.5 dBTP, recall 0.966).

### 3 · The Found Cut — `found_cut.py`, `found_cut_matrices.py`
- **Idea:** each line twice. First the series' own shot with the archive's voice in the Kingdom's room, then the archive's own shot, in the film it was really said in.
- **Patch law (from the CUTBASTARD-1 prompt):**
  - One patch is one unbroken shot, 8–10 s target, 6–12 s hard limits.
  - SMPTE from 01:00:00:00.
  - Matrices O, A, B, E, F are written; C (EDL) and D (OTIO) are locked.
- **Made from:** 22 lines at carry ≥ 0.55, minus the exclusions; a hand-chosen unbroken series shot per line (`ANIM` in the script); and a shot detector for the archive clips (luma and histogram jumps, decoded at 24 fps, because the clips run at 29.97 or 25).
- **Measured:** 46 patches, 5:48, 8353 frames; −16.9 LUFS, −1.9 dBTP; recall on each sentence's span 0.943 (animation) and 0.965 (archive); no cuts inside any patch.
- **Rebuild:** `python3 found_cut.py && python3 found_cut_matrices.py` → `found-cut.mp4`, `found-cut-master.m4a`, `found-cut/` (O.md, A.yaml, B.md, E.json, F.md, CUTBASTARD.md).

### 4 · The Driven Cut — `found_driven.py` (**rejected**)
- **Idea:** only the archive's sound, with the Part II collage redrawn each frame and moved by that sound:
  - the voice band opens the mouths;
  - low frequencies shake the wires and the camera;
  - hiss lights the lamp;
  - loudness runs the river.
- **Measured:** 2:56, 4215 frames, −16.9 LUFS, −2.0 dBTP, recall 0.964.
- **Director's verdict:** not what was asked. The picture was moved by the sound but told no story: one generic yard for every part, and mechanical motion standing in for acting. **Lesson:** sound should drive *what happens*, not decoration. The story the series already tells must stay the spine.
- **Rebuild:** `python3 found_driven.py` (kept for the record).

### 5 · Southern voices — `southern.py`, `SOUTHERN-VOICES.md`, `ASHTON-VOICE.md`
- **Idea:** Kokoro speaks IPA, so the series' voices can be respelled toward Georgia speech in the phonemes rather than by misspelling the words. espeak-ng gives General American; the rewrite rules are drawn from the dialect literature:
  - the glide lost from the I vowel before voiced sounds ("line" → "lahn");
  - fronted MOUTH, lowered FACE and fronted GOAT vowels;
  - "pen" said like "pin";
  - -in for -ing;
  - a drawl on the stressed short a;
  - lengthened back vowels;
  - r dropped (old level only);
  - tempo × 0.88.
- **Levels:** standard, light, georgia, old (non-rhotic).
- **Repair (round 2):** round 1 also broke the stressed short e and i. Whisper then heard "fell" as "fail" and "hill" as "heel", so those two rules were dropped.
- **Measured:** recall per line, in `southern/southern.json`. At the Georgia level every line is understood word for word, except that "line" is heard as "land" (the Georgia vowel) and "hat" as "Hyatt" (the drawl).
- **Unknown:** whether it sounds Southern to a Southern ear.
- **Research:**
  - Public-domain Georgia speech: the best lead is Tanner and Puckett's comic dialogue "The Arkansaw Traveler" (1924).
  - Clark Ashton's own voice: about 10 recordings exist (his own films, TV segments, WABE radio). None is public domain, and by the series' rule his voice comes in only with his permission. Nothing is used.
- **Rebuild:** `python3 southern.py` → `southern/{standard,light,georgia,old}.m4a`, `southern/southern.json`. Print the IPA at each level with `python3 southern.py "any text"`.

### 6 · The Found Story — `found_story.py`
- **Idea:** tell a part's story *again*, through the part's own pipeline (its script, staging, cameras, cues, music and held scene), with every sentence spoken by whoever can carry it:
  - the archive, when a found sentence carries it at carry ≥ MIN (each archival sentence used once);
  - otherwise the series' Kokoro voice, respelled Southern.

  The part's `build_sound.py` then times every shot from these voices and takes every line's loudness envelope from them, so the bills, jaws, nods, turns and cuts follow the archive's voices.
- **Isolation:** it runs on a copy beside the part (`part-N/ernst-found-story/`, git-ignored), never on the part itself.
- **Part II (The Line):** MIN 0.45, Georgia level.
- **Voices (measured):** 14 of 58 sentences from the archive, from 12 films of 1940–1955; the other 44 are the Georgia-respelled series voices.
- **Transcript filter:** two answers were broken in the archive's transcript, one apparently cut off ("…they've got to") and one with a word lost ("Here, -eyed sentries…"). The filter now drops sentences without final punctuation, and words that begin with a hyphen. On a closer look the first one was complete, and it stays in.
- **Picture (structurally verified):** Part II's whole story, every shot and the held scene, retimed by the new voices and re-acted from their loudness envelopes.
- **Length and sound (measured):** 260.6 s instead of 220.5 s, because the found voices take longer. 6255 frames, all present; −16.9 LUFS, −1.8 dBTP. Part II's own checks pass (listeners, reactions, patina, size).
- **Words (measured):**
  - Part II's own speech gate fails, as it must: it scores the *script's* words (0.724 against 0.9), and the archive says its own.
  - Measured on each archive sentence's own span, Whisper recovers 0.92 of the archive's words. Two short sentences had read as 0 inside their whole line's window, and were heard whole on their own spans.
  - "Yes, I see." is heard as "Yes, I s-": the cut may be tight.
- **Gate failures (measured):** the series casting gate fails, because the archive's voices do not keep the Vulture lower and slower than the Eelman. Repair R5 fails, because "line" is heard as "land" and "on" as "in".
- **Credits:** the part's credits still name only Kokoro, so an 8 s card at the end names who speaks in this version.
- **Rebuild:** `python3 found_story.py 2 0.45 georgia` → `found-story/part-2.mp4` (4:28) and `found-story/part-2.json`. The json gives every sentence: who says it, from which film and clip span, or the IPA it was given.
- **Known fault, fixed in 7:** the archive's sentences were cut short: their last word clipped (see 7).
- **Next (proposed):**
  1. **Words to world.** Done in 7.
  2. **A Georgia found voice.** Tanner and Puckett's 1924 "Arkansaw Traveler", once verified.
  3. **More of the archive.** Lower MIN, with a listening pass for each answer below 0.45.

### 7 · Words to world, and whole sentences — `words_world.py`, `world_forage.py`, `build.py: cut_whole`
- **Request:** "Do the words to world SCION passes for Part II. But also know all the archival lines are cut short."
- **Whole sentences.** The archive's transcripts give only word *starts*, so every cut ended at a guess.
  - `cut_whole()` re-hears a window around each found sentence with faster-whisper (small.en, word timestamps), finds its first and last words, and cuts at the quiet just after the last one: 10 ms in, 50 ms out.
  - On Part II's 14 found sentences, Whisper hears the last word in 14 of 14 (12 of 14 before), and recall on the cut rises from 0.939 to 0.961.
  - The cuts are 0.08 s longer at the head and 0.19 s longer at the tail on average.
  - One sentence ("I've got an answer today.") is not found in the re-heard window and keeps the old cut.
  - `found_story.py` and `found_cut.py` now use it.
- **Words to world.** Each found sentence says the series' line in other words. This pass takes those other words at their word: the thing a found sentence names comes into the shot while it is said, as a cut-out engraving in the Kingdom's ink. That is SCION 03, Max Ernst: collage from catalogues and trade plates. The story, staging, captions and cameras are untouched. The insert is drawn under the running caption.

  | Found words | Plate | Act |
  |---|---|---|
  | "Fine morning, good times." | rising sun, trade mark, 1908 | rises off the horizon |
  | "Hey, that's for me." | pointing hand, stencil trade mark, 1910 | slides in and points at the Eelman |
  | "Yes, I see." | eye study no. 7, 1840 | opens |
  | "Up, up, high in the air." | balloon, *Direction des ballons*, 1871 | goes up |
  | "We know not warmed up yet." | clinical thermometer, trade mark, 1890 | hangs, swaying |
  | "Every step of the way is hard going." | step ladder, trade mark, 1907 | shakes |
  | "A lot has to be torn down, but right now a lot has to be fixed too." | dome under scaffolding, section, 1863 | sinks and leans, then stands again |
  | "I see right now." | telescope, trade mark, 1906 | draws out |
  | "Later, I put it in this notebook." | scrap book, trade mark, 1902 | opens |
  | "We want them to go on with it…" | a procession, engraving, 1847 | goes on, across the sky |
  | "That's the general idea." | an officer's hat, colour print, 1870 (the hat only) | waves |
  | "I've got an answer today." | envelope, trade mark, 1888 | arrives from the right, under the wire |
  | "Here's what happened." | a town crier, caricature, 1814 | calls |
  | "You heard what I said." | ear study no. 1, 1840 | listens |
- **Sources.** All 14 plates come from the Library of Congress Prints & Photographs online catalogue (`world_forage.py`, its JSON API). Each is dated before 1931 and its rights statement reads "No known restrictions on publication."
  - Every plate is cropped to the thing alone: no signature, name, address, handwriting, postage head or real person's face. The officer is cut to his hat, the dome to its scaffold, and the envelope loses its stamp.
  - `world/plates.json` records, for each plate: the LoC item, image URL, title, date, rights statement and search query, the crop box (as fractions and as pixels), the options and the ink treatment.
  - Contact sheet: `world/plates.jpg`.
- **Ink treatment.**
  - Greyscale. Paper is the 88th percentile of the crop and ink its 1.5th; alpha = ((paper − grey)/(paper − ink))^1.15, and values below 0.10 are cleared.
  - Colour is the Kingdom's ink (22, 17, 15). Whole scenes get an elliptical feather.
  - Each plate keeps its paper, cut along its outline: the inked area closed, holes filled and grown 3 px; open drawings get paper only under their lines. The paper is laid a little lighter than the ground it lands on (×1.30 + 22, capped at the Kingdom's paper). This was added after the first probe: the plates were too faint on the dark grounds of *The Kingdom*.
- **Timing.** The sound phase now records where each sentence falls inside its line: the offset from the line's start (sentences joined with 0.22 s gaps) plus the line's `t0` in `timing/kingdom.json` gives frames f0–f1 in `found-story/part-2-world.json`.
  - The plate comes in 4 frames before the first sound (an 8-frame ease) and leaves over the 8 frames after the last.
  - Its act runs over the sentence: 0 at its first sound, 1 at its last.
- **Placement.** `world/place-2.json` holds a centre and a height for each plate. They were chosen by probing the frame at each sentence's middle (`build/render.py --probe`) and putting the plate in the shot's empty sky or ground, clear of the Vulture and the Eelman.
- **Rebuild:**
  - `python3 world_forage.py` gathers the candidates (cached).
  - `python3 words_world.py cut` makes the plates.
  - `python3 found_story.py 2 0.45 georgia --world` writes `found-story/part-2-world.mp4` and `part-2-world.json`.
  - `--prep` stops after the sound, for probing.
- **Results (measured):**
  - `found-story/part-2-world.mp4`, 4:32: 6344 frames + the 192-frame voices card, all present.
  - −16.9 LUFS, −1.7 dBTP. Part II's own checks pass (listeners, reactions, patina, size).
  - On each found sentence's own span in the finished film (`world_heard.py` → `found-story/part-2-world-heard.json`), Whisper recovers 0.959 of the archive's words. Every last word is heard: 13 of 14 exactly, and "good times" is heard as "good time". "Yes, I see.", heard before as "Yes, I s-", is now whole.
  - Part II's speech gate fails as before (0.73 of the script's words), and so do the casting gate and repair R5 ("line" is heard as "land", "on" as "in"). These failures are the archive's own words and voices, not faults of the cut.
  - Contact sheet of the 14 inserts, taken from the finished film: `world/part-2-world-contact.jpg`.
- **Fixed on the way (observed):**
  - The first probe drew the plates as ink alone, and on *The Kingdom*'s dark grounds they nearly vanished. Each plate now keeps its paper.
  - In the first full render, the sun's and the ladder's paper filled the gaps between the rays and the rungs, and the sun read as a paper fan. Open drawings now keep paper only under their lines (grown 1 px), and the film was rendered again.

### 8 · Sirens — `sirens.py`
- **Request:** three siren voices, given as written briefs: Morwenna ("a low, patient female siren croon, deep and tidal, unhurried and resonant"), Thessaly ("a honeyed, drifting siren, warm and coaxing, each phrase stretched like a slow …") and Vesca ("a breathy, whispered siren lure, close and soft, intimate and murmuring").
- **Source of the briefs:** they follow the descriptions on a commercial voice library's page (morphic.com, "siren voices"). This session's network could not open that page, so its voices, engine and terms were not seen and nothing from it is used. The sirens are built from the words alone.
- **Base voices, by measurement:** the median f0 and periodicity of 15 Kokoro female voices on one line at speed 0.9.
  - Morwenna: `af_kore`, the lowest (148.8 Hz).
  - Thessaly: `af_bella`, the smoothest (periodicity 0.81).
  - Vesca: `af_nicole`, the breathiest (periodicity 0.56).
- **Treatments:**
  - **Morwenna:** −2.5 semitones by resampling, so the formants go down too. Kokoro speed is raised so the tempo is 0.78. Then a tidal swell (±22 % loudness over 8 s), a low shelf, and a 2.6 s sea-cave room.
  - **Thessaly:** stressed and phrase-final vowels lengthened with the IPA length mark, at speed 0.84. A pitch drift of ±14 cents at 0.23 Hz, with a 19 ms double drifting against it. Then warmth (low shelf, tanh saturation, 7 kHz roll-off) and a 1.4 s room.
  - **Vesca:** a whisper made from her own voice: the STFT magnitude smoothed across ~200 Hz so no harmonics remain, given random phase, and made to follow the voice's loudness. Mixed 60/40 with the voice. Low lift and air, no room.
- **Fixed on the way (measured):** in the first take, Thessaly's stretched "river" (ɹˈɪːvɚ) was heard as "reaver" (recall 0.78), because a held lax vowel becomes another vowel. The stretch now leaves ɪ ʊ ɛ short, and the line comes back word for word.
- **Results (measured):**
  - All six lines (a shared line, then each siren's own) are recovered word for word by faster-whisper small.en (recall 1.00).
  - Median pitch: Morwenna 137–143 Hz, Thessaly 208–211 Hz, Vesca 155–159 Hz.
  - Periodicity: Morwenna 0.60, Thessaly 0.70–0.72, Vesca 0.27–0.31 (breath over tone).
  - Loudness: −17.5 / −16.9 / −17.7 LUFS each; −16.8 LUFS and −2.0 dBTP together.
- **Not tested:** whether they sound like sirens to a listener. The lines are a proposal (sirens of the Mechanical River; Vesca as Part I's woman on the telephone), not part of any part's script yet.
- **Rebuild:** `python3 sirens.py` → `sirens/{morwenna,thessaly,vesca,sirens}.m4a`, `sirens/sirens.json`.

## Reproducibility index

| Output | Script | Inputs | Parameters | Seeds |
|---|---|---|---|---|
| `found-answers.json` | `found_answers.py` | transcripts.json; scripts | 1930–1963; 3–25 words; top-60 retrieval; keep 8 per sentence | none (deterministic models) |
| `found-reel.mp4` | `found_reel.py` | found-answers.json | carry ≥ 0.5; greedy, each sentence once | — |
| `found-cut.mp4` | `found_cut.py` | found-answers.json; series films; clips | MIN 0.55; `DROP`; `ANIM` windows; patch 8–10 s | rng 2026 (river bed) |
| `found-driven.mp4` | `found_driven.py` | found-cut.json; clips | bands 300–3000 / 30–160 / 4000–10000 Hz | per-frame rng(i) for camera shake |
| `southern/*.m4a` | `southern.py` | Kokoro; the seven tryout lines | levels; speed × 0.88 | none |
| `found-story/part-N.mp4` | `found_story.py N MIN LEVEL` | found-answers.json; part N; Kokoro | MIN, LEVEL, 0.22 s between sentences | the part's own seeds |
| `world/plates/*.png`, `plates.json` | `world_forage.py`, `words_world.py cut` | LoC P&P JSON API (pre-1931, no known restrictions) | `PLATES`: candidate, crop box, options | none |
| `sirens/*.m4a`, `sirens.json` | `sirens.py` | Kokoro (`af_kore`, `af_bella`, `af_nicole`) | the treatments in the docstring | rng 7 (room, whisper phase) |
| `found-story/part-N-world.mp4` | `found_story.py N MIN LEVEL --world` | as above + plates + `world/place-N.json` | lead 4 f, tail 8 f; acts in `Inserts.draw` | the part's own seeds |

## Prompts

The work was directed in plain requests. The ones that shaped it, in order (lightly cleaned):
1. "Show audio audition with the audio video combo."
2. "Find full best archive answers where we get best lines from single films [that] can carry the translation."
3. "Make the film animations with the lines and the original footage and make a master new cut audio." This came with the CUTBASTARD-1 POML prompt: hostile extraction, the patch law, SMPTE, Olog relations, matrices O, A, B, E, F live and C, D locked.
4. "Make a version with just audio from the clips and reanimated according to it, so the archival audio drives the animations: see the vision, hear the force." → the Driven Cut, rejected.
5. "Actually tell the story… by following the archival sound, we can reanimate, do new SCION passes based off of those words to world… consider how to make the voices sound more Southern… look for original audio of Clark Ashton's actual voice… the voice matters more than the world, but you can't leave the world behind… keep updating these experiments on the GitHub page, with documentation of how they were made, what from, the prompts, and reproducibility indexes."
6. "Do the words to world SCION passes for Part II. But also know all the archival lines are cut short." → experiment 7.
7. Three siren briefs: "Morwenna: a low, patient female siren croon, deep and tidal, unhurried and resonant. Thessaly: a honeyed, drifting siren, warm and coaxing, each phrase stretched like a slow … Vesca: a breathy, whispered siren lure, close and soft, intimate and murmuring." → experiment 8.

To reuse the method in your own project:
- Swap in your own script for `our_sentences()` in `found_answers.py`, and your own archive for `transcripts.json`. The archive needs word-start times, which any ASR with word timestamps gives.
- Everything else reads those two.
