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

## An operative Cyberiad (the bigger framing)

Lem's *Cyberiad* is a shared world of short fables. Each one starts from a single machine, built by a *constructor*, and follows it to its consequence. Read that way, the Kingdom is a Cyberiad that was never written down as a book, because it was built instead. Each machine on the hill is one fable, welded rather than told. Ashton stands to the yard as Trurl stands to his inventions: the constructor whose machines manipulate myth, not just matter. The Sky Saw opens the sky; the Sky Stitcher sews it shut.

So the Kingdom is not a picture of fables but an **operative** Cyberiad: the fables are set running in the world.
- **The machines work.** Ashton's own markers report their results in the flat voice of a state historical marker: psychic unity "manufactured, July 4, 1996"; a psychic opening made by the Sky Saw; souls "harvested from chaos" by the Control Tower; openings "sealed" by the Sky Stitcher (REFERENCE.md). That is a Cyberiad narrator's voice, cast in metal by the road.
- **So it is not wholly unwritten.** The markers are its surviving written fragments: the Kingdom's own chronicle. The rest is written in steel, in the yard's layout and, by published accounts, in Ashton's appearances above the morning traffic, the "Mechanical River". The series reads those fragments and writes down the fables between them.
- **The audience is inside the fable.** The commuters are raw material ("raw materials acquired from the mechanical river"), consecrated without knowing it. This is the Seventh Sally's question, already the series' closest Lem story: a made kingdom whose subjects turn out to be real.

### What this changes for the series, and what it does not

1. **The constructor is Ashton, and he stays off screen.** The series rule holds: the minister is never voiced, drawn as a character or imitated. In the operative frame that rule is a form, not a gap. Lem tells his fables from the constructors' side; this series tells them **from the constructions' side**: the Seventh Sally from inside the box. The constructor appears only as his work appears to his creatures: the hand at the bench, a soapstone line on steel, the arc of a welder, a sculpture that was not there yesterday.
2. **The double act changes standing.** The Meteorite Vulture and the Eelman were first cast *as* Klapaucius and Trurl. In the operative frame they are not the constructors but two of his constructions, made things that talk back. The Eelman stands nearer Trurl's Electronic Bard: a machine made to speak, who turns out to have something of its own to say. They keep their parts as skeptic and enthusiast; they argue about the constructor's machines the way the Cyberiad's kings and creatures live with Trurl's.
3. **One machine, one fable, one part.** Each part already opens on the generation of figures it introduces (SERIES.md). Read operatively, each part is one *sally*: the machine is built, set running, and the part follows what it actually does. The Kingdom's own premise stays the series' premise: "Every machine does exactly what it was built to do, and that is where each story begins."
4. **The markers are canon.** Where a marker reports a result, the part shows that result happening, exactly as reported, and then what the marker does not say. In the PAE-10 scene that is the silent thirteenth stroke and the second hole. Short phrases only, credited; the texts are Ashton's.
5. **The film makes itself operative too, as the Cyberiad cinema's films do.** The Sixth Sally is printed on the Demon's tape. Here, the voice experiments (`voices/EXPERIMENTS.md`) are small Cyberiad machines built out of the archive:
   - **The Found Story:** the archive's voices are made to say the series' lines in their own words, and the characters are re-acted from those voices.
   - **Words to world:** a machine that brings into the picture whatever the archive names. It is Trurl's machine from "How the World Was Saved", which could make anything beginning with *n*. It does exactly what it was built to do, and that is the right warning for it as well: the archive names what it names, not what the story needs.

### Sources for this section
- The Lem side (constructors; the Seventh Sally; the Electronic Bard; the machine that makes anything beginning with *n*) is from *The Cyberiad* (1965; tr. Michael Kandel, 1974), as already used in the user's cinema (`hartswf0/2700-fa26`).
- The Kingdom side is from Ashton's markers and the field notes in `REFERENCE.md`. The "Mechanical River" as the traffic on North Druid Hills Road is Ashton's own term, from the markers and from published accounts (*Atlanta Magazine*, 2018; GPB, 2025; Atlas Obscura).
- Some claims made in the conversation that prompted this section are not used, because nothing here checks them: a count of "250" sculptures, and that the word *Cyberiada* occurs once in Lem's text. (Adam's 1989 already agrees with the arch, "ESTB 1989", and with SERIES.md Part I.) The Doctor Who "Cyberiad" is unrelated.
