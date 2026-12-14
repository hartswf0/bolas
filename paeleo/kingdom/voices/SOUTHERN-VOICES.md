# Southern voices: sources, rights, and what the series does

Researched 14 Dec 2026, from web search. The catalogue pages (DAHR, Michigan State's Vincent Voice Library, loc.gov, the Linguistic Atlas Project) could not be opened from the session, so the rights statements below are **as reported in search results** and must be re-checked on the live pages before any use. Nothing was downloaded.

## The rules that decide it
- US sound recordings **published before 1926** are public domain (Music Modernization Act). Those published in 1926 become public domain on 1 Jan 2027.
- **Unpublished** pre-1972 recordings (field recordings, oral histories) are generally protected until 2067, unless they are federal works.
- Georgia recognises a post-mortem right of publicity, so a recognisable real person is not a character voice, whatever the copyright.
- The series makes no private individual into a character, and uses nothing from WSB-TV, GPB or the BooHoo Ramblers.

## Candidates

| Recording | Speakers | Rights (reported) | Verdict |
|---|---|---|---|
| **"The Arkansaw Traveler"**, Columbia 15017-D, rec. 12 Sep 1924 | Gid Tanner (Gwinnett Co., GA) and Riley Puckett (Alpharetta, GA): comic dialogue over fiddle and guitar | published 1924–25, so US public domain; DAHR lists it as comic dialogue | **Best lead.** Real north-Georgia speech, by recording artists the series already uses (*John Henry*, *Georgia Railroad*). Talk is over music, not clean. Check the routine's content first. |
| Woodrow Wilson, 1912 Victor campaign speeches | Wilson (raised in Augusta, GA) | public domain (1912) | formal oratory, not everyday DeKalb speech; reference only |
| Jimmy Carter's presidential addresses, 1977–80 | Carter (Plains, GA) | federal works | clean Georgian speech, but recognisable, with post-mortem publicity rights: **accent reference only**, never a voice |
| Booker T. Washington, Atlanta Exposition address (rec. 1908) | Washington | public domain | **not to be repurposed** as a cartoon voice |
| Rev. J. M. Gates sermons (Atlanta, 1926) | Gates and congregation | public domain from 1 Jan 2027 | **not to be repurposed** (Black religious expression; congregation members are private people) |
| Lomax field recordings; CAL dialect recordings; DARE; LAGS/DASS; IDEA; SLAAP; CORAAL (Atlanta) | private individuals | restricted, non-commercial, paid or password-only | **not usable** |
| Mozilla Common Voice | anonymous volunteers | CC0 | only for training an accent model in aggregate; few Southern-labelled speakers |

Not found: talk on Fiddlin' John Carson's or Uncle Dave Macon's 1923–25 sides. Two later candidates have no talk confirmed yet:
- Herschel Brown, "Corn shucking party in Georgia" (1928): public domain from 2029.
- The Skillet Lickers' "Corn Licker Still in Georgia" skits (1927 on): public domain from 2028.

## Accent models (open)
No open text-to-speech model has a well-documented Southern US accent. Some have weaker claims:
- **Accent described in text:** Maya1 (Apache-2.0) and Hurston-1 (a Maya1 fine-tune, gated, only secondary sources) take written accent descriptions. Both are unverified.
- **Cloning:** Chatterbox (MIT) and Zonos (Apache-2.0) clone the accent of a reference recording. That needs a cleared reference, such as a consenting Georgia-born voice actor.
- **Non-commercial:** Vevo is CC-BY-NC.

## What the series does now: `southern.py`
The series' own Kokoro voices are respelled in IPA, the phonemes Kokoro actually speaks. The rules are drawn from the dialect literature, and every rule, round of repairs and measurement is in the script and in `southern/southern.json`.
- **Vowels and endings:** "I" said without the glide before voiced sounds ("line" → "lahn"); fronted MOUTH; lowered FACE; fronted GOAT; pin-pen; -in for -ing.
- **The drawl:** the stressed short a is broken, and stressed back vowels are lengthened.
- **The old level only:** r is dropped.
- **Tempo:** speed × 0.88.

Round 1 also broke the stressed short e and i, and Whisper heard "fell" as "fail" and "hill" as "heel". Round 2 dropped those two rules.

Recall by faster-whisper small.en, round 2, Georgia level: every line is understood word for word except that "line" is heard as "land" (that is the Georgia vowel) and "hat" as "Hyatt" (the drawl). "Eelman" scores 0 at every level, the standard voice included, because Whisper writes it "Eel Man". These voices are the series' characters, made Southern. They are **not** an imitation of Clark Ashton or of anyone else (see `ASHTON-VOICE.md`).

## Next, if wanted
1. Verify "The Arkansaw Traveler" on DAHR or the National Jukebox, then cut its spoken phrases as found Georgia voices, the way the Found Cut cuts the 1940s films.
2. Record a consenting Georgia-born voice actor under a written licence, as the reference for a cloning model.
