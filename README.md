# CRASH LAB

Bolas · department of dramaturgical crash testing. Experiments in authored motion. Figures keyed by hand in a rig, measured like crash-test dummies, and set into archive film.

Live: https://hartswf0.github.io/bolas/

| Program | |
|---|---|
| [The Crash-Test Family](family/) | Three test dummies in a measured bay. Every touch, step and fall is scored for where the weight is, whether the feet hold and whether a hand lands where it was sent. |
| [CINEOSIS](cineosis/) | The crash-test family performs the 45 signs of Deleuze's cinema books, after David Deamer's taxonomy: first in the measured bay, then inside real archive film, then by hand, and finally as a making-of with a blindfolded Critic. |
| [The Found Odyssey](found-odyssey/) | Homer's lines are asked by the CALL track and answered by archive speech; a drawn cast acts in graded archive plates. Each episode runs one formal experiment. |
| [Afterlight](afterlight/) | Films about what light leaves behind, a film concept by Sosuke & Watson. Twenty-one versions in order (an instrument, an essay, a story, five trailers and ten sample studies), each shown with the note that produced it. |
| [WYGWYL](wygwyl/) | The poet as a jointed paper cut-out made from his own photographs, set over the cineosis-lab cel cuts with the reading on the soundtrack. Every patch is built from the lab's cel database. |
| [Celluloid Cities](cities/) | All of Bolas as seven cities built of film: each of its 434 videos is a tower whose windows are that film's own frames. In ALLWAYS · ARGON, the 97 cuts that kept an edit list each have a street: their archive sources stand along it, and jellyfish carry each shot, one a bar, from its source tower to the cut's own tower, which lights floor by floor until the cut is whole. Fourteen further cities hold the Cineosis Lab archive, one per WYGWYL poem. Touch a floor to read its address. Songs, species and fonts are read from the contaminant-jelly site; source thumbnails from the Cineosis Lab site. |
| [Worlds](worlds/) | Every world of the orchestra on one wall, with a still of each and a door into it: twelve paints and prints (stencil, poster, spray, ink on film, wet ink, watercolour, ink wash, thick paint, woodblock, cyanotype, risograph, glass), twelve experiments, six places (library, data center, video store, film depot, wet collection, orbit), all walkable, any of them seen through any paint, the celluloid cities, and seventeen builders. A cast of four singing jellyfish (a physical voice model, CHIMERA, MIT) sings the title of each song, in English, Mandarin, Amharic, Spanish or Portuguese. |

- [This Side Up](this-side-up/): case studies of the cardboard cut-out films, each with a full case page of versions, prompts, critic rounds and sheets
- [PAELEO](paeleo/): Promptable Augmented Environments Lab · Ekphrastic Operations. One research program at three scales (AEL, PEO, PAELEO); its films are made with the SCION swarms, all 54 of which are written up and shown through the same paper dog at [paeleo/scion/](paeleo/scion/); six of them make the same scene from the bottom up at [paeleo/handmade/](paeleo/handmade/); PAE-04, [The Burning of the Abominable House](paeleo/abominable-house/), is Calvino's burned house as flour-sack films, with a film bank that plays any of its 12^12 stories
- [Slopfeeder](paeleo/slopfeeder/) · Three found-footage musicals through ten passes. [Cutting table](https://hartswf0.github.io/bolas/paeleo/slopfeeder/#table) with 207 selections and a local A/B viewer.
- [ALLWAYS](paeleo/allways/): Cinema from the rest of the frame. The studio philosophy and [59 new cinema, documentary and interactive SCION prompts, 055–113](paeleo/allways/operator.html), with source notes and proposed proof scenes.
- [ALLWAYS / SOL](allways-sol/): Watch the first 23 completed archive adaptations, 16 comparison edits and the full critic records for operators 055–078. 058 remains an unfinished source study.
- [Characters](characters/) · [Films](films/) (26) · [Process](process/) · [Docs and prompts](docs/)
- Lab pages: [Bolas Pencil Test](lab/pencil-test/) · [Bolas Range Test](lab/range-test/) · [The Physical](lab/the-physical/) · [Dramaturgy Crash Lab](lab/crash-lab/)

## How the site is built

The site is generated from one catalog. `catalog.json` is its published form: programs, characters, films (with loglines,
running times, thumbnails) and process stages. Pages, thumbnails and the sitemap are generated from it; adding a film is one
catalog entry plus its file under `media/films/`. Every film gets a test number (FAM-03, CIN-05, ODY-E7, WYG-01) from its
program and its order in the catalog.

## The cast around the films

The characters that sit on cards, peek over players and talk to the viewer are sprite strips in `media/cameo/`, rendered
from the rig at one shared scale (`cameos.json` records each strip's frame size and its anchor: soles, seat or hands).
`site/cameo.py` says who appears around which program's films and what they say; `assets/cameo.js` places them, animates
them and has them react to the player (they sit down and turn to watch on play, turn back on pause, cheer at the end).
A new character is a set of sprites plus one entry for its size and lines. The poet is a real person: he appears but never speaks.

