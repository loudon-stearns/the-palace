# Folder source — recordings in, an SFZ out, by pitch alone

The plan's folder step: give the interview a folder of recorded notes and get back a playable instrument. The June scaffold (`_ops/sample-libraries/local-wav-folder/generate.py`) was never run on a real folder. On 2026-11-21 (cycle 41) it was, and running it rewrote it as `folder_source.py`, here in the project's own folder.

## The test

Xfer's Serum 2 ships 140 multisampled instruments as plain folders of FLAC with an SFZ beside each (`/Library/Audio/Presets/Xfer Records/Serum 2 Presets/Multisamples/Factory/`). That is a real recorded library with its maker's own answer key: every sample's true pitch is its `pitch_keycenter` less its `tune`, and every velocity layer has its range. So the folder source builds each instrument blind, never reading the filenames or the maker's SFZ, and `check_against.py` grades the result against the key.

Seven folders were used to build the method (flute, marimba, cello, tenor sax, bass pluck, piano, choir). Seven more were run once, afterwards, with no changes (glockenspiel, horns, trumpet, charango, clav, cello pizzicato, gamelan). A five-string bass found a crash at 88.2 kHz, which was fixed, so it sits between the two sets.

The samples are Xfer's and are not copied: each built SFZ points at them where they live. These builds are tests, not instruments to share.

## Results (`runs/*/check.json`, `runs/heldout/*/check.json`)

| folder | files | right pitch (within 50 cents of the maker) | octave errors | median cents from the maker | velocity order, pairs agreeing |
|---|---|---|---|---|---|
| flute | 15 | 15 | 0 | 2.5 | — |
| marimba | 51 | 51 | 0 | 12.3 | 51/51 |
| cello | 14 | 14 | 0 | 1.1 | — |
| tenor sax | 22 | 22 | 0 | 1.8 | 11/11 |
| bass pluck | 21 | 21 | 0 | 8.5 | 11/11 |
| piano | 110 | 103 | 0 | 5.4 | 156/162 |
| choir (ah, graded) | 18 of 53 | 18 | 0 | 1.3 | — |
| five-string bass | 30 | 30 | 0 | 3.5 | 27/30 |
| *held out:* glockenspiel | 81 | 77 | 0 | 2.9 | 70/74 |
| horns | 31 | 31 | 0 | 3.4 | 7/16 |
| trumpet | 27 | 27 | 0 | 2.0 | 12/12 |
| charango | 18 | 16 | 2 | 2.0 | — |
| clav | 52 | 45 | 2 | 12.1 | 64/65 |
| cello pizzicato | 12 | 12 | 0 | 3.7 | — |
| gamelan | 28 | 0 | 17 | — | 12/14 |

## What running it taught

- **The loudest peak is often not the note.** A flute's low C is loudest at its third harmonic, and a recorded cello's low C has almost no fundamental. The note is the spacing of the strong peaks. `spectral_guess` tries the loudest peak divided by 1–8, scores each by how many strong peaks it explains as whole multiples, takes half a point off for each missing multiple in between (so an octave or a fifth below loses), and only then lets pYIN measure the cents in a band around it.
- **Read a struck note just after the strike.** A high marimba bar is gone 120 ms in, where a held note is only settling. Reading it late handed the answer to room rumble.
- **pYIN's default resolution is 10 cents.** Every marimba read came out on a 10-cent grid until `resolution=0.02`.
- **The names are one octave off, consistently.** Every folder names its notes with middle C as C3 (Yamaha's way); wherever pitch read a note right, in all fifteen folders, it found the name exactly one octave low, without being told. A filename-reading source would have to guess the convention; this one doesn't.
- **A levelled library hides its dynamics.** The sax's soft and hard takes sit within 3 dB, and ranking by loudness got 3 of 11 pairs right. Ranking by brightness (spectral centroid over the pitch) got 11 of 11. The rule: rank by loudness unless a note's files mostly sit within 3 dB, then by brightness. The horns break it: their layers differ by about 4 dB and loudness ranks them backwards (7/16).
- **Some disagreements are the maker's choice, not an error.** The marimba reads 12 cents sharp throughout, which is a bar tuned near A = 442; the maker plays it as recorded, and `tune=` would pull it to A = 440. The piano's top C reads 50–60 cents sharp: that is the stretch a piano is tuned with, and correcting it would be wrong. The SFZ writer corrects everything to equal temperament today; for pianos and mallets that should become a question in the interview.

## Where it fails

- **The piano's bottom minor third** (A0 to D#1, four files): very low strings with weak fundamentals and stretched partials. One mis-read file then takes a key of its own across every velocity, which the piano A/B makes audible.
- **The charango** reads two notes an octave up: its courses are strung in octaves, so the octave is genuinely ambiguous.
- **The gamelan** fails outright: bronze partials and a tuning that isn't equal temperament. Its maker places the notes by name and octave, and pitch puts them two or three octaves away. Without listening it can't be said which is right.
- ~~**A folder holding several articulations**~~ — split since cycle 42, below.

## A folder of several instruments (cycle 42, 2026-11-21)

Five of Serum's pitched folders hold more than one articulation: the choir's three vowels, each sung by a low and a high section, and the double bass's long, short, orchestral pizzicato and jazz pizzicato. The first runs made each of them one instrument, with vowels or bowings sorted into velocity layers.

The folder source now splits a folder by what the filenames say each file *is*, never what note it is: it removes the note name and any dynamics or take marks (`01`, `V1`, `vl3`, `pp`, `rr2`) and groups what is left. A range word (low, high, upper, lower) marks a section, and the sections of one articulation are stacked: each covers only its own range, so where the choir's men and women overlap both sing, the way Xfer built theirs. Each articulation becomes its own SFZ, and all of them also go into one keyswitched SFZ (the bottom keys, C-1 upward, pick the articulation). `--together` builds the old way.

| folder | articulations found | files in the right one | right pitch | zones matching the maker's (key × 3 velocities) |
|---|---|---|---|---|
| choir: Ah | low + high, stacked | 18/18 | 18/18 | 384/384 |
| choir: O | low + high, stacked | 17/17 | 17/17 | 375/384 (the maker has one high note we don't use) |
| choir: Oo | low + high, stacked | 18/18 | 18/18 | 384/384 |
| *held out:* double bass, long | — | 25/25 | 23/25 | 369/384 |
| double bass, short | — | 25/25 | 21/25 | 334/384 |
| double bass, pizz orch | — | 13/13 | 10/13 | 279/384 |
| double bass, pizz jazz | — | 12/12 (one more not in the maker's map) | 12/12 | 375/384 |

The double bass was not looked at before its run. Every pitch miss is in its bottom fifth (C, E♭ and G♭ below the open E, on an extension) plus one short A read an octave low. Those low notes show almost nothing at their fundamental. One fix came of it: a candidate below the loudest peak may now stand on its 2nd and 3rd harmonics, both within 20 dB, because the 3rd is a peak the octave above can't explain. That brought the long bowing's low Cs right. Allowing any two neighbouring harmonics brought in a pizzicato A a twelfth low, so it is the 2nd and 3rd only. The G♭s show their 2nd and 4th and not their 3rd; on the spectrum alone they *are* an octave up, and only the maker knows what was played. `regress.py` rebuilt all fifteen earlier folders with the fix: every one grades exactly as before.

The other three folders (bolon hits, paracho and its `p` takes, an organ's one click file) split the same way; they have not been graded.

**Tuning is now a choice.** `--tuning correct` (the default) pulls each note to A = 440; `--tuning keep` plays each file at the pitch it was recorded at, for a piano's stretch or a bar cut to 442. Which to use is a question for the interview.

## Files

- `folder_source.py` — the folder source. `--src`, `--name`, `--out`, `--tuning correct|keep`, `--together`; writes one SFZ per articulation (plus a keyswitched one when there are several) and `mapping.json`.
- `check_against.py` — grades a mapping against a maker's SFZ; writes `check.json`.
- `audition.py` — plays one tune through the maker's mapping, then through the blind one. A tiny SFZ player, no loops, so only the sample choice and tuning can differ.
- `regress.py` — rebuilds every graded folder with the current code and prints before and after. Run it after any change to how pitch is read.
- `cello_AB.wav`, `sax_AB.wav`, `piano_low_AB.wav`, `choir_ah_AB.wav`, `double_bass_long_AB.wav` — the A/Bs: maker first, a second of silence, then blind. The player now sums every region a key reaches, so stacked sections sound together.
- `choir_vowels.wav` — the blind choir, the same tune on ah, then o, then oo. `double_bass_four.wav` — the blind double bass, long, short, orchestral pizzicato, jazz pizzicato.

Run with `.venvs/gsl-probe/bin/python` (it has librosa).
