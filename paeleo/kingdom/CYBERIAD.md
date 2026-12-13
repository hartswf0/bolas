# The model: the user's *Cyberiad* cinema

Source: `hartswf0/2700-fa26`, `LAB 7 - CLASSES/cyberiad/` (the cinema page) and the film folders beside it, e.g. `sixth-sally/film-src/`. There are 28 films (2 hr 35 min): Lem's *Cyberiad* stories in book order, then *Non Serviam*, five films of *A History of Bitic Literature*, three after Calvino, three fables of Edifiction, and an afterword. The cinema has a title sequence cut from all the films, contents, a scrubber and a YouTube kit.

(An earlier draft of `SERIES.md` read the request as Konchalovsky's *Siberiade*. That was a misreading. The request meant this cinema.)

## What makes those films come alive

1. **One premise for the whole series.** Its blurb says: "Every machine does exactly what it was built to do, and that is where each story begins." Each film is one machine and its consequence.
2. **A double act.** Trurl and Klapaucius, one building and the other doubting, argue in nearly every film. Their quarrel carries the exposition, so the narrator needs to say little.
3. **A cast with voices.** Each film has 3–10 named characters. Each has a Kokoro voice, a speed and sometimes an effect (`CAST = {P: {name:'Pugg', voice:'am_onyx', speed:0.86, fx:'giant'}}`):
   - the narrator: `bf_emma` at 0.92;
   - Trurl: `bm_lewis`;
   - Klapaucius: `bm_george` at 0.9.

   Crowds are many voices at once (the Sixth Sally's flood of facts uses 18 voices).
4. **One script drives everything.** `script.js` is a list of shots. Each shot has a `room` (sets the reverb), `cues` (sound and motion events), and `lines`:
   - each line is `{who, pre, say, line}`, where `pre` is the silence before it and `line: true` marks a key line;
   - cue times are written relative to the lines, e.g. `'L1.t1+0.6'`.

   `build_sound.py` synthesises the voices, measures them, and writes `timing/*.json` (every line's t0/t1 and a speech envelope for mouths) plus `audio/*.m4a`. The picture reads the timing, so shots last as long as their speech and nothing is hand-synced.
5. **The sound is made in code from the same score.** Rooms are reverbs, cues are synthesised effects, and the story's idea is made audible. In the Sixth Sally, air is random clicks and meaning is a pitched tone; the Demon keeps only the tones.
6. **The film's own form enacts the story.** The Sixth Sally is printed on the Demon's paper tape, and at the end the tape is the one burying Pugg. The text runs along the panel edge as small print.
7. **The pictures:** ink drawing in a browser canvas (hatching, a wobble in the line, paper and ink palette), framed as panels. The whole film is rendered frame by frame with Playwright and piped to ffmpeg. Films run 3–8 minutes.
8. **Lines paraphrase the source,** credited ("Lines paraphrase Lem").

## The Kingdom on that model

- **The premise:** Ashton's machines do exactly what they were built to do. The Sky Saw cuts the sky. The Psychic Unity machine manufactures unity, exactly. The Super Dogmatizer makes everyone agree. That is where each part begins, and the thirteenth is what the machine did not count on.
- **The double act (a proposal, made of Ashton's figures, not of Ashton):**
  - **The Meteorite Vulture:** dry and patient, a skeptic like Klapaucius, who has watched the road for decades.
  - **The Eelman:** an enthusiast like Trurl, a line that wants to go into minds and believes in every machine.

  They watch from the hill and argue about what each machine is doing.
- **The closest Lem story is the Seventh Sally** (in the user's cinema as film 12, and in `kingdoms-in-a-box/`). Trurl builds a tyrant a kingdom in a box, and its tiny subjects turn out to be real. A made kingdom whose souls are real is the Mechanical Riverfront Kingdom's question.
- **Picture:** the Ernst collage language, which the user prefers, is kept for the image. The Cyberiad apparatus is taken over whole: the script, cast, rooms, cues, timing from speech, the running caption on the panel edge, Playwright rendering, the cinema page.
- **Voices:** Kokoro, as in the Cyberiad. Run in this session, a test line through faster-whisper came back word for word for `bm_george`, `bf_emma` and `am_puck`. `am_onyx` lost only punctuation.
- **Ashton is never voiced or drawn as a character.**
