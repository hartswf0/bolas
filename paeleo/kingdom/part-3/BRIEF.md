# Part III · Faith in Industry (1996) · pilot

The pilot of *The Mechanical Riverfront Kingdom* (see `../SERIES.md`). It runs 90 s, made by SCION 03 Max Ernst, the user's choice of language, rebuilt from what Ashton's sculptures actually look like (`../REFERENCE.md`). It also has a narrator, music and characters.

## The shape (90.0 s, 24 fps, 2160 frames)

| t (s) | passage | what happens |
|---|---|---|
| 0.0–6.0 | **Year card** | A cast-metal historical marker, with the Faith in Industry emblem at the top (saw blade on a pole, lattice derrick with tank, needle mast), reading III · FAITH IN INDUSTRY · JULY 4, 1996. |
| 6.0–24.0 | **The Bearing of the Burden; the Consecration of Commuters** | Dawn on the Mechanical River. Cars nose to tail; in each car, a cut-steel eel soul. The hill, the derrick, the eels on their stakes, the vulture on its pole. The narrator (the Meteorite Vulture) begins. Something is laid on the commuters and blessed. These are Ashton's ritual names, from his marker; how they look is the swarm's. |
| 24.0–54.0 | **The scene (PAE-10, held still)** | Exactly the PAE-10 ekphrasis and score, frame for frame, offset by 24.0 s: twelve strokes, the silent thirteenth, the unison, the square hole and its voice, the lock, the hook, Number 13's refusal, five stitches, the release, the river. Little or no narration here; the sound score carries it. |
| 54.0–78.0 | **Aftermath** | The first hole stays open; the sewn square is a scar in the sky. The twelve back in their cars. Number 13's car pulls away on its own; his theme (*John Henry*, 1924) comes up. The vulture says one more thing. |
| 78.0–90.0 | **Interlude, toward Part IV** | Archival film carries time forward to 1997–2002: the backyard citadel, the other hole that broadcasts. It ends on the next card, IV · THE SUPERSTRUCTURE. Public-domain footage only, labelled with place and year; nothing passes as Druid Hill. |

## Held still
- **`../../two-holes/EKPHRASIS.txt` and `../../two-holes/score/two-holes-score.json`** for 24.0–54.0 s.
- **The five PAE-10 invariants**, measured on that passage alone:
  - Hand the Meter frame indices relative to 24.0 s (pilot frames 576–1295 → score frames 0–719).
  - Run `sound_report` on the passage's own audio, cut from the final film with `ffmpeg -ss 24 -t 30`.
- **The forms of the things,** from `../REFERENCE.md`:
  - the souls are cut-steel eels with human profile heads, on hooks;
  - the Sky Saw is a circular saw blade on a pole;
  - the Control Tower is a lattice derrick with a tank;
  - the Sky Stitcher is a needle mast with a cross-arm;
  - the vulture sits on a pole;
  - faces look out of iron.

## New in the pilot
- **Narration.** The Meteorite Vulture, a witness, in the present tense. At most about 110 words in the whole film, mostly in 6–24 s and 54–78 s. Written for this film, never in Ashton's voice. Short phrases from his markers ("psychic unity was manufactured", "Bearing of the Burden", "Consecration of Commuters", "a conduit between the known and the unknown") may be quoted, and are credited in the end card.
  - **Voice:** Piper, a local neural text-to-speech engine. Install with `pip install piper-tts`; voices are at https://huggingface.co/rhasspy/piper-voices, e.g. en_US-joe-medium or en_US-norman-medium for a low witness. Shape the pacing with length-scale and pauses, with a slight room or none.
  - **Intelligibility gate (measured):** `faster-whisper` (small.en, int8, CPU) transcribing the final film's audio must recover at least 90 % of the narration's content words, in order.
- **Music.** A score in the spirit of Eduard Artemyev's for *Siberiade*: synthesised drones and slow sequences made from the machines' own sounds (saw, derrick, sewing needle), set against public-domain Georgia recordings published before 1926:
  - *John Henry*: Gid Tanner and Riley Puckett, Columbia, 1924. Archive item `loc-jukebox-674473-john-henry`; this is Number 13's theme.
  - *Georgia Railroad*: the same musicians, 1924. Archive item `loc-jukebox-674449-georgia-railroad`; the road.
  - **Fetching them:** `https://archive.org/cors/<id>/<file>`. Ordinary archive.org downloads are blocked here.
  - Copies already fetched for this session are in the run lead's scratchpad (path in the task).
  - **Record the PD basis:** their archive records carry the LoC statement that 1924 sound recordings are public domain under the Music Modernization Act.
  - Recordings may be cut, filtered and slowed, but stay recognisable where they are a character's theme.
- **Characters with intention** (SCION 48):
  - each soul is an eel that wants to rise;
  - Number 13 wants his car;
  - the vulture wants to see how it ends;
  - the Dogmatizer cannot hear a refusal.

  Their acting is attention → intention → gesture → resistance → changed state, with timing.
- **A series.** The card system, the narrator's voice, the leitmotifs and the interlude are built to be reused by Parts I–VIII. Put the reusable parts in `ernst/build/series/` and document them.

## Rights
- **Pictures:** public-domain engravings and footage (published before 1931), and the swarm's own drawing.
- **Ashton's sculptures:** consulted from photographs; never pasted in.
- **Sounds:** public-domain recordings published before 1926, CC0 or credited CC BY, and synthesis.
- **Ashton:** never voiced or drawn as a character. The end card credits "after Clark Ashton's Mechanical Riverfront Kingdom" and separates his work from this film's proposal.
- **Excluded:** no WSB-TV, no GPB, no BooHoo Ramblers.

---

## Amendment 1: the *Cyberiad* model (supersedes where it conflicts)

The user's reference was their own *Cyberiad* cinema (`/home/user/2700-fa26/LAB 7 - CLASSES/cyberiad/` and the film folders beside it), not *Siberiade*. Read `../CYBERIAD.md` first. Then study one film's source whole: `/home/user/2700-fa26/LAB 7 - CLASSES/sixth-sally/film-src/` (`script.js`, `build_sound.py`, `ps.js`, `render.js`, `timing/ps.json`), and the finished `sixth-sally.mp4`. Also look at `seventh-sally/` and `kingdoms-in-a-box/`, Lem's made kingdom whose subjects are real.

### What changes
- **Length:** 3–5 minutes, not 90 s, as the Cyberiad films run.
  - The PAE-10 scene stays inside, unchanged: 720 contiguous frames from the score.
  - Record its start frame in `invariants.json`, and measure the invariants on that passage only.
- **Story, told by a double act:**
  - **The Meteorite Vulture:** the skeptic, dry and slow.
  - **The Eelman:** the enthusiast, quick, who believes in every machine.

  They watch from the hill and argue, and the dialogue carries the exposition. The narrator says little or nothing.
- **The premise:** the machine does exactly what it was built to do, and that is where the story begins. The Psychic Unity machine manufactures unity, exactly: twelve. The thirteenth is what it did not count on.
- **Within the 30 s scene, no dialogue:**
  - The voice on the line (in the ekphrasis) may sound, band-limited like a telephone.
  - Keep the 9.2 s slot and its surroundings quiet enough for I5.
  - The double act speaks before and after the scene.
- **Shape:** year card → dawn on the river, the double act on the hill → the new machines and what they are for (the Bearing of the Burden, the Consecration of Commuters) → the scene → the aftermath argument → Number 13's car leaves under *John Henry* → the sewn scar → an archival interlude toward Part IV.
- **Apparatus, taken from the Cyberiad:**
  - a `script.js`-style score of shots (`room`, `cues`, `lines` of `{who, pre, say, line}`, cue times relative to lines);
  - a `CAST` with a voice, speed and fx for each character;
  - `build_sound.py` synthesises the voices, writes `timing/*.json`, and makes all sound in code from the same score;
  - the picture reads the timing;
  - the running caption along the panel edge, as in the Sixth Sally.
  - The picture may be drawn in Python, or in a browser canvas rendered with Playwright as in the Cyberiad, whichever serves the Ernst collage better.
- **Voices: Kokoro, not Piper.** `pip install kokoro-onnx`; the model files are already in `/root/kokoro/` (`kokoro-v1.0.onnx`, `voices-v1.0.bin`), from the kokoro-onnx GitHub release model-files-v1.0.
  - These voices passed the recogniser: `bm_george`, `bf_emma`, `am_puck`, `am_onyx`.
  - The Cyberiad used `bm_lewis` (Trurl), `bm_george` (Klapaucius) and `bf_emma` (narrator). Choose voices distinct from the Cyberiad's double act, so the Kingdom has its own.
  - Record the Kokoro licence (Apache-2.0 model) in `sources.json`.
- **The speech gate** now covers all dialogue: at least 90 % of content words recovered in order, per character.
- **Still held:**
  - the real forms from `../REFERENCE.md`;
  - the 1924 recordings and their leitmotif roles;
  - the rights rules;
  - Ashton is never voiced or drawn.
- **Delivery:** frame count = duration × 24 exactly, under about 60 MB. Write `script.js` (or `script.json`) and `narration.txt` as the full dialogue, with speakers.
