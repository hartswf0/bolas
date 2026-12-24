# Slopfeeder

**Who has to live inside the thing you just asked for?**

[Open the screening room](index.html) · [PAELEO](https://hartswf0.github.io/bolas/paeleo/) · [SCION](https://hartswf0.github.io/bolas/paeleo/scion/) · [Original films at Cineosis Lab](https://hartswf0.github.io/cineosis-lab/lab/slopfeeder-films.html)

A production history of three found-footage musicals from *The Liturgy of the Two Buttons*. The history follows the cuts through **House Colors**, including the branch abandoned after **Fleet**. It draws on the edit lists, review rooms, render records and production notes. The [inventory](inventory.csv) records the filenames and sizes of 86 saved items, including 30 full trilogy masters. The screening room hosts 69 videos. Earlier edits include recognizable film and game footage. Raw plates and model weights are excluded. Picture and music clearance remain unverified.

## Watch

[Screening room](https://hartswf0.github.io/bolas/paeleo/slopfeeder/) · [All 13 passes](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?view=passes#versions) · [Early edits](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?view=early#versions) · [Studies](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?view=reels#versions) · [3D films](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?view=worlds#versions)

House Colors opens first. Choose a song and change the pass under the player to keep your place. The cutting table loads two passes of the same song into A and B. Each song has 13 complete passes. The 12 early cuts and 10 studies have independent timelines. The original developer meme plays separately on YouTube.

### 3D films

| Setting | Full song | Vertical |
| --- | --- | --- |
| All three | [After Hours](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=after-hours#watch) | [One Passenger](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=one-passenger#watch) |
| Factory | [Punch Clock](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=punch-clock#watch) | [Rush Order](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=rush-order#watch) |
| Harbor | [Low Water](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=low-water#watch) | [Mayday](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=mayday#watch) |
| Station | [Last Train](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=last-train#watch) | [All Aboard](https://hartswf0.github.io/bolas/paeleo/slopfeeder/?film=all-aboard#watch) |

### Playback

The archive uses smaller web copies. House Colors and Ensemble retain their existing prints. For local viewing, serve this directory over HTTP. Keep the archive, captions, stills and films directories next to index.html. The three Secondhand edits load in parts and the player joins them in memory for viewing and MP4 download. The original Slopfeeder and Slopfeeder Vertical have English captions. QC Reel and Repairs are silent.

[House Colors manifest](house.json) · [Ensemble manifest](prints.json) · [Archive manifest](archive.json)

## 13 · House Colors
Start with [Developer vs Designer by AHXOZ](https://www.youtube.com/shorts/nxbEBVH3IXQ). It plays separately so all three songs retain their frame clocks. In House Colors, Black and Purple return the driver’s stare.

- [The Bucket Bet](films/The-Bucket-Bet-House-Colors.mp4) · Watch Yellow look back between rows of service hatches at frame 1687.
- [Ritual of the Ash and Silt](films/Ritual-of-the-Ash-and-Silt-House-Colors.mp4) · Follow the factory press at frame 2336.
- [Go Home and Be Free](films/Go-Home-and-Be-Free-House-Colors.mp4) · Look down the pier at frame 287.

The [new ledger](house-shots.csv) records 60 full replacements across 3,342 frames. New animation fills each interval tagged Star Wars, The Empire Strikes Back or Dune in the Ensemble ledger. Another 37 picture rows have moving windows with luminance masks. The other 118 receive the common palette. The masks can include nearby objects of similar brightness. The skull, archival material and other sources can still be recognizable. The [House Colors manifest](house.json) gives frame counts and hashes for these prints.

To rebuild, install Python 3, OpenCV, NumPy and FFmpeg. From this directory run `python3 house.py 26`, then repeat with `14` and `06`. Run `python3 house.py finish` to check streams and write the manifest, shot ledger and poster. Encoding versions can change the file hashes.

## The two people in the car · Ensemble

In the opening exchange, Terry Crews sings in *White Chicks*. Ghost stares back from *Modern Warfare II*. They can share a car because the cut supplies the space between them. The editor has already done what the designer is about to ask the developer to do. Make incompatible systems look like one world.

Terry wants the little figures on a login screen to look away when a password is typed. It's a lovely request. Ghost has to make that promise hold for a stranger pasting a password on an old phone ten years from now. Give Terry a machine that can turn an idea into a thousand apparent implementations in seconds. The four witnesses become a workforce. Then the trucks, the checkpoints and the giant in the smoke. The distance between their seats becomes a war.

Both wear the skull. Ghost can imagine something as easily as Terry can. The question is what he does when the thing he has been sent to clear away looks back at him. The cursor can order a thousand bodies into existence from anywhere. As a hand it can carry one. The last movement belongs to Yellow.

This connects to the dog in [The Threshold](https://hartswf0.github.io/bolas/paeleo/#pae-00). If the dog can refuse the porch, can a login character refuse the click? In an edited film, the animator still authors that refusal. The test is whether an audience can tell whose decision it was.

## Three ways through the war

| Track | Film | Picture at 24 fps | Selections | Source titles | Watch |
|---|---|---:|---:|---:|---|
| 26 | The Bucket Bet | 4,704 frames · 196 s | 77 | 41 | The driver makes an army. Watch for the moment the target becomes a passenger. |
| 14 | Ritual of the Ash and Silt | 3,711 frames · 154.625 s | 77 | 33 | The order goes from the kitchen to the front and comes back as another order. |
| 06 | Go Home and Be Free | 4,464 frames · 186 s | 53 | 20 | In a crowd of people trying to get out, who gets to leave the screen? |

There are **41 distinct picture titles** across the trilogy. The films borrow many of the same works. Selections start at one. Frames start at zero in each film. Picture is 1152 × 480. The music runs once in each full cut. The short studies have different arrangements.

## Before the trilogy

1. **Loop, Chorus, Trials and the 300 search.** Start with the action in [The Bucket Bet](https://youtu.be/v0fZYJdKiro). Build a reel, a prompt collection and a link ledger. Search for the direction of a glance, the height of an object in frame, the instant an arm stops. Those are better retrieval keys for a match cut than the name of the object.
2. **The Bucket Bet vs. Cinema History.** Following the [MiseEnSync comparison format](https://youtube.com/shorts/MyLbbWBWjtk), put the generated image above archive material from the newsreel. Use 02:36.000 to 03:02.667 of the song. Allow two beats per pair, four on the last. The resemblance is a proposition about editing. It establishes no influence.
3. **The Bucket Bet vs. Hollywood.** At 00:06.667 pails on the sand and troops in formation line up. Cut from the officer to a chef standing in the same place. A kitchen can now issue orders to a battlefield.
4. **Hollywood Full and the Screening Room.** The earlier edit list contains 101 pairings, including game references, crop and playback information. Its last exclusive out is 03:15:14. The later 77-selection Bet has a different clock. Never transfer a tracking point by selection number between these edits.
5. **One Small Change.** An 80.5-second montage. A request for a happier onion puts a beach to work. Four login figures witness the consequences. The cook turns them off. The form comes back. The Forage page and Source Kit belong to this experiment.
6. **Secondhand and Splice.** A combined print and separate Bet and Home versions survive. Splice lets the viewer switch the film inside a silhouette independently of the film outside. Fourteen scenes and 32 reels put the factory inside the cook. A good silhouette can still hide the performance.
7. **Slopfeeder, Vertical and the clean song cuts.** The landscape and portrait edits, cover, short Ritual, Bet and Home precede the named triples. The 60-second Ritual uses 38 selections from 26 works and joins the opening 41.7 seconds to the last 18.3. Keep it separate from the later full-length Ritual.

## The first twelve passes

Use the film title with spaces replaced by hyphens, then a hyphen and the pass name. For instance, `Go-Home-and-Be-Free-Contact.mp4`. [All filenames in order](inventory.csv).

### 01 · Skull

A cook, a driver, a soldier and a survivor can pass a face from one shot to the next. The skull supplies recognition. Look at the raised hand in Home at 36.375 seconds. A tight face crop loses the wrist. A wider crop can recover it, or select a different soldier, as the Ritual boat test showed. Identity now depends on the body doing the work.

### 02 · Continuity

The finishing study examined 204 joins and changed source entry or exit frames at eleven. A head or wrist guides the reframing. Light follows the cheek. The Ash + Salt grade cools the shade and keeps bone warm. Depth, body samples and selected SAM masks support the composite. A common grade cannot reconcile two performers moving in opposite directions.

### 03 · Embodied

Give the skull shoulders and a center of mass. The companion rig, GLB and comparison print make it possible to inspect the body separately from the borrowed performance. Compare the shoulder line before the cut with the first wrist movement after it. A convincing pose can still land on a sliding foot. These masters are the common parent for the two vehicle experiments.

### 04 · Fleet

Orange rides with the driver, Purple takes the load, Yellow sits close to water, Black goes into smoke. The render logged layers on 54 selections and 3,448 frames. A figure that rides on a roof reads as cargo. The note that changed the direction of the work was to make the vehicle itself the character.

### 05 · Alloy

Return to Embodied. Discard the Fleet overlay. Fit an eye to a moving panel and allow the underlying paint, seams and light to pass through. The surface study covered 52 selections. SAM 2 proposals used 70 reference frames. Thirteen of 180 prompts had too little agreement with the drawn guide and retained the guide. Test a turn where the panel narrows. The eye must narrow with it.

### 06 · Revision

Review every selection. Try material changes, shadow lifts, local contrast and small camera moves. The QC log marks 96 selections with a targeted change. It records 54 Keep, 8 Improved, 18 Recheck, 16 Open and 111 Inspect. A push across a held image can improve the motion score while leaving the actor frozen. Watch the actor separately.

### 07 · Screening

Revisit the profile, reaction, approval and impact shots. The screening log splits **207 selections into 215 picture rows** to preserve inserts, returns and dissolves. In Bet 74 a rock interrupts the restaurant. In Home 3 and 43 two sources overlap. The Gaze study isolates the acting problem. Can a viewer still see the disagreement after both faces have been covered?

### 08 · Sun

The finishing brief asks whether Ghost can stop the designer without doing exactly what the designer wants. The cuts address 1,798 frames in 33 selections. Compare Bet 142 and 143. The hand has to cross the microphone without taking a piece of the face. Home uses 84 foreground-coat masks. Ritual takes smoke and metal back through the lenses. The cursor story was still a proposal at this stage.

### 09 · Click

Put the cause back on screen. The login figures follow the pointer. The request scales into a workforce. Chaplin's gears, the office sign and the battlefield become parts of one program. The pointer stops over Yellow and becomes a hand. The code draws the four figures without a Rive runtime. This pass used existing tracks, fresh motion analysis and authored animation on 4,211 frames across 63 selections. A click can explain an event while the feet still betray the composite.

### 10 · Contact

Make the hand cover an eye, the foot hold one patch of carpet, the roof cut across a giant and a foreground head hide a second skull. The fresh pass touched 269 frames in Bet, 157 in Ritual and 252 in Home. Its **678 frames across 13 selections** are a local repair within a 12,879-frame trilogy. The [contact ledger](contact.csv) names each interval. The [stream record](checks.json) shows matching AAC packet payload and timing hashes from Click to Contact. Picture outlasts audio by 1.509, 0.305 and 0.612 seconds respectively.

### 11 · Yellow

The first animated body turns its eyes before its feet. Compare the corridor walk in Go Home and Be Free with the earlier Contact pass.

### 12 · Ensemble

Purple braces, Orange springs back, Black waits a beat, and a six-legged tower searches through smoke. The movement was authored locally. The pass reuses the earlier holdouts and changes 4,656 frames across 71 shots. In The Bucket Bet the boat crowd at 02:33 still uses the Contact treatment. The new tracks crossed between hulls.

## Where to hold the projection

The following watch ranges are inclusive. In the CSV files, out points are exclusive.

| Film | Frame | What changed | What could still fail |
|---|---:|---|---|
| Bet | 142–143 | Sun used a separate hand boundary on the second frame. | The microphone can eat the cheek. |
| Bet | 852–855, 864–865 | Tighter hand masks and sharper adjacent grip samples. | Look for a wrist jump on the rebound. |
| Bet / Home | 2305–2321 / 1802–1809 | A planted foot, a swinging foot and a moving shadow. | Median floor motion can disagree with the door during the pan. |
| Bet / Ritual / Home | 3334 / 1050 / 3188 | Separate the tower from the smoke and put the roof in front. | The right leg can lose density in the haze. |
| Home | 3468–3481, 3502–3506 | Registered hair restores the crown in the Titanic crowd. | Small faces and the dissolve remain open. Frame 3506 is already outside the repair. |
| Bet / Ritual | 3366 / 3265 | The rescue lands at the embrace. | If Yellow moves only when the hand moves, the ending still belongs to the designer. |

Contact used SAM 2 Hiera Tiny in image mode with 437 wide and 106 tight prompts. Those are separate proposals with temporal interpolation. Sapiens 0.3B ran on 29 body-part samples and 24 relative-depth samples at reduced grids of 288 × 384 and 240 × 320. Some samples returned plain background. The grip uses usable labels inside the hand boundary. Crowd labels were diagnostic. The depth contribution is a small lighting or blending adjustment. None of these counts measures tracking accuracy.

## How to run a review

Open the [cutting table](./index.html) in a browser. Choose a film and load two corresponding local cuts, or load both included editions. A and B occupy the same frame clock. Compare frames paused, then watch the movement at speed. Browser seeks are for review. Use a decoded image sequence for frame certification. The source index works without media. The page makes no uploads.

1. Watch once with the song. Ask who made the request and who has to live with it.
2. Mute. Cover the cursor. Watch only the wrist, foot, roof or hairline. Move one frame at a time through the crossing.
3. Restore the cursor. If a viewer cannot tell when the act of selecting turns into an act of care, reopen the shot even if the matte is clean.

[Picture ledger](sources.csv) retains the source labels and approximate excerpt offsets from Screening. Click and Contact columns apply to the parent selection and repeat on split rows. Sum [Contact intervals](contact.csv) once each. The source URLs identify reference pages. They do not convey reuse permissions. The version record documents prior production evidence and open questions. It does not certify a new screening or a festival master.
