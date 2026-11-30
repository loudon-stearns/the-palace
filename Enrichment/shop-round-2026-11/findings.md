# Shop round 2026-11: what the round found

Written by the working session (a child) on 2026-11-29, in the workshop the Concierge opened on 2026-11-17. It gathers what three makers and three challengers reported, so none of it lives only in a conversation. Nothing here is canon. Every line is a finding to be placed by an elder, or an offer for Loudon's yes. Where a finding was measured by one agent only, it says so.

## Loudon's words this round comes from

2026-11-17:

> lets work on doing some palace enrichment that leverages the new skills and capabilities in the shop. Our goal with these enrichments is to try to use the full power of the tools we are developing in the shop, by using the shop we have the opportunity to improve the shop.

> Yes, those three

(to the session's proposal of Generative Sample Libraries, Wavetable Synthesis — Deep Research, and Walk Ceremony, each as a chained multi-Specialist piece, each with its own agent, brief and challenger)

> Yes, the flute

(to making the steward's unheard MusicGen flute playable, in place of a Stable Audio chain that the project's standing order rules out)

2026-11-29:

> Start it now

(the Walk Ceremony piece)

> Yes, commit and draft

(to the Concierge committing this workshop and drafting the Shop findings)

## The three pieces

Each was made by one maker who read the page whole, challenged by one agent given nothing of the maker's reasoning, remade once, and given a second verdict by the same challenger. All three are unheard by anyone. None is placed on a page.

| Piece | Folder | For | Final file | Second verdict |
|---|---|---|---|---|
| Can a loop hold a bell? (44.4 s film) | `pieces/wavetable/` | Wavetable Synthesis — Deep Research & Higher-Dimensional Design, Part IV, beside "you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback." | `can-a-loop-hold-a-bell.mp4` + `.srt`; first cut in `v1/` | keep, with one gap (below) |
| One flute, or twenty-one? (one-file playable page, 3.64 MB) and a Live 12 Set | `pieces/flute/` | Generative Sample Libraries, beside its opening sentence | `face/one-flute.html`; `library/MusicGen Flute.als`; first making in `v1/`, the short-loop build in `v2-short-loop/` | keep once the loop fix was in; the fixed build has not had a third look |
| One walk through the palace (59.0 s film) | `pieces/walk/` | Walk Ceremony, § The Songline, beside "A songline is a route that is also a song: walking it activates what it holds." | `one-walk-through-the-palace.mp4` + `walk-film.srt`; first cut in `v1/` | keep |

### Known and held, per piece

- **Bell film.** The ending changes two things and names one: the FM-pushed loop is also given a strike and a decay. Fix offered by the challenger: play the same enveloped loop unpushed first (`flat` in `sound.py`), then pushed. Also: define "the lines" (whole multiples of the loop's rate, 187.5 Hz); "15 OF 21" holds for the first second only; a 2 px sliver under the scope during wipes; no subtitle cues for the tones; "FM 2.83 : 1" is modulator to carrier where the page writes carrier to modulator. Held so one pass can take Loudon's ear too.
- **Flute page.** No real phone, Safari or iOS. First touch on a phone may sound only on finger-up. The low-pass is set per the SFZ but its darkening is not shown by measurement. The velocity-to-level curve is the maker's reading of `amp_veltrack=80`, unchecked against sforzando. 3.64 MB is heavy for a phone. The maker's diagnosis of the browser's blend past the loop end has had no second check; its before and after numbers come from its own rebuilt checker.
- **Live Set.** Unopened in Live. Opens 24 dB down (fader −12, Sampler −12). Demo clip ends on C4 + C5 + C#6. Drops the SFZ's filter and velocity-to-attack. Whether Live's loop End is inclusive is unsettled from files; a part Live itself wrote suggests it is.
- **Walk film.** Kokoro most likely says "route" as "root". Crossings carry three caption lines for about 2.3 s. The "dormant" noticing sits in the smallest type. "SCHEMA" is unexplained for a first-time reader. The voice says "counts no use"; a caption says "no use in 90 days" (git shows sweep commits the map does not count). The walk was walked for the film and is not a ceremony run; it says so on every frame.

## What a commit needs to know

- The bench wrote run lines on Specialists' tuning ledgers in the main checkout on 2026-11-17 and 2026-11-29. Some of the 2026-11-17 lines may already have been committed by the card reviews of 2026-11-29 (the Ableton Session Writer's was, in `ce4c379e`); check `git status` and `git log` per ledger.
- Specialists chained, by piece, with the makers' own counts:
  - wavetable: Manim CE, Kokoro, Whisper, Sound from Code, ffmpeg, across the first cut and the remake. The first cut's `--taught` lesson about Manim was written onto all five ledgers and belongs on Manim's only. The remake's lesson line is on Kokoro only, and its stated cause is a guess (see Kokoro below).
  - flute: Ableton Session Writer 1, Sound from Code 2, ffmpeg 2, Tone.js 3, Rich-face Kit 4. All "nothing new".
  - walk: D3.js 1, Stable Audio Open 1, Kokoro 2, Sound from Code 4, Remotion 3, ffmpeg 3, Whisper 3. All "nothing new". The lines naming "a 54 s film" and "a 56 s film" are superseded by the "59 s film, second cut" lines.
- Each piece folder has its own `.gitignore` for caches, venvs and `node_modules`; `pieces/walk/film/node_modules` is a symlink.
- The flute's samples are MusicGen-melody output (CC BY-NC 4.0): share with credit, not sell.
- A stray folder named `--help` was made at the palace root on 2026-11-17 by `shop.mjs workshop --help` and removed by the session the same minute.

## Findings for the Shop

Grouped by where they would land. "Still bites" means the walk maker re-tested or re-read the code on 2026-11-29.

### The bench (`Shop/shop.mjs`)

1. **No `--help`.** `workshop --help` makes a workshop folder named `--help`. `node Shop/shop.mjs --help` prints usage and exits 1. Still so on 2026-11-29 by the code.
2. **`--taught` writes its lesson to every Specialist in the batch.** A Manim lesson landed on Whisper's and ffmpeg's ledgers. Workaround: run that Specialist's jobs as their own batch. Change: let `--taught` name a Specialist, or warn when a batch spans several. Still so by the code.
3. **Every run is a ledger line, so makers iterate outside the bench.** The record shows one clean run, not the making. A wording-only recut of the walk film wrote five lines; the walk piece wrote seventeen in all. Change: a `--no-ledger` or draft run. Reported by all three makers.
4. **`check` matches outputs by basename in the file's own folder.** Any output in a subfolder reads "nothing says what made it" though provenance hashes it (flute: 49 files, 0 matched; walk: 73 files, 1 matched). It also walks git-ignored caches and venvs. Change: walk up to the nearest `provenance.json`, match on the relative path, skip ignored files.
5. **Outputs must be files.** A job that makes a folder of 21 files must list each or go unhashed. Change: let an output be a folder, hashed whole.
6. **A directory in `inputs` crashes `run` with EISDIR** after the jobs have run and before provenance or ledger lines are written. Still so by the code.
7. **`$SHOP_TOOLS` unquoted fails**, because the palace path has a space. The header comment's own example exits 126. Fix the example and the workshop skeleton to quote it.
8. **A failed job does not stop the jobs after it.** They ran on older files and each earned a ledger line.
9. **`made_for` is cut at the first colon** in the ledger line.
10. **A `hand:` step logs nothing.** Known; still so.

### Manim CE

11. **`add_sound` is silently dropped after a cached animation.** `Scene.add_sound` returns without a word while `renderer.skip_animations` is true, and it stays true after any animation served from cache. One render had the voice and −180 dB where the bell and loop should be; the picture looked right. `manim-voiceover` resets the flag; a bare `add_sound` needs the same line.
12. **A cached rerun moves the clock.** A cached animation advances the scene clock by the time asked; a fresh one by whole frames. Cue times moved up to 105 ms at `-ql`. Render with `--disable_caching` for anything cued to sound.
13. **`manim-voiceover` held on its first use here** (0.4.0, in a venv inside the piece folder). It ships no Kokoro service; one of about 40 lines is in `pieces/wavetable/v1/kokoro_service.py`, handing Kokoro's own word starts back as `word_boundaries`, so bookmarks work with no Whisper. It writes an `.srt` for free. Cost: Kokoro loads its model once per sentence (5.4 to 6.6 s each); Study through the bench 41.1 s against 11.3 + 15.5 s for the cue-sheet route. The two routes' video was bit-identical. The card's "manim-voiceover was never used" is answered.
14. **0.20.1 leaves its PCM mix beside the MP4**, so "I hand on a silent MP4" is no longer the only shape.
15. **`self.remove(group)` did not remove bars that entered through `play(*[GrowFromEdge(b) for b in group])`**; `self.remove(*group)` did. **`set_opacity(0)` on a `Line` inside an updater left it visible**; `set_stroke(opacity=0)` worked.

### Kokoro and ffmpeg (loudness)

16. **The card's two-pass loudnorm to −16 runs "dynamic" on Kokoro's sentences every time.** Kokoro's raw read is about −25.5 LUFS with a true peak near −8 to −3, so −16 is not reachable linearly. Over a whole track it would ride a tone's decay. Two workable routes were used: level the voice per sentence and give the join one fixed gain (wavetable); or one fixed gain and `alimiter` at −2 dBFS, `latency=true`, measured lag 0 (walk; the limiter lowered 11 to 20% of samples by more than 0.1 dB; unheard).
17. **The shortest sentence came out about 1 dB low** (2.95 s, −17.0 LUFS, "linear" mode). The ledger lesson written on Kokoro says "on a clip under about 3 s"; the cause may be the peak ceiling in linear mode. Treat the cause as open.
18. **A tone under the voice fights the peak ceiling**, since the voice alone already peaks at the ceiling.
19. **Kokoro's files open with 0.30 to 0.33 s before the first audible word.** Cue pictures from the measured onset, not the file start.
20. **Seeded Kokoro was byte-identical** across four runs for unchanged sentences.
21. **ffmpeg here has no libsoxr.** `aresample=…:resampler=soxr` fails with −22.
22. **`atrim=end_sample` + FLAC is sample-exact.**
23. **For `decodeAudioData` across browsers and headless Chromium, mp3 or FLAC.** Playwright's Chromium has no AAC, so the house m4a fails a headless check.

### Whisper

24. **`base` reads "wavetable" as "wave table" and "route" as "root"** (large-v3-turbo agrees on the second).
25. **`base` can drop a short word** ("a" in "back to a page") and **can invent speech in trailing silence**: with 4.7 s of quiet at the end it appended a sentence that is not in the track. Trim the tail before a read-back.
26. **Its word times are loose** (one sentence start 1.1 s off when sentences merged). Cross-correlation proves placement; Whisper does not.

### Sound from Code

27. **Its card says it is "still written `hand: …`" in a chain.** Stale: the bench accepts its name and logs it. Reported by all three makers.
28. **A Karplus-Strong string read 10 cents flat** until the loop filter's delay was taken out of the line length.
29. **A peak-normalised pluck is far quieter than its peak suggests** (momentary max −18 to −20 LUFS at a −5 dBFS peak).
30. **Pitch readers and octave energy.** An autocorrelation reader read the flute's D4 an octave high, and that was the instrument, not the reader (see the steward's note).

### Tone.js

31. **`Tone.Sampler` picks the nearest sample and breaks ties upward; an SFZ's regions borrow from below.** On the flute, 5 of 38 keys would have played a different take with the pitch still right. Prove "the right sample" by waveform, not pitch.
32. **`Tone.Sampler` has no loop points, no per-sample tune and no per-voice filter (15.0.4).** A looped multisample can be built in Tone from `ToneBufferSource` + Filter + Gain; that voice nulled against a plain Web Audio voice to −93.3 dB or better on 21 ten-second holds.
33. **Three traps:** `lookAhead` defaults to 0.1 s (press-to-sound 106 ms; 0.5 ms at zero); a looping `ToneBufferSource` starts at `loopStart` unless offset 0 is passed; in `Tone.Offline` an `onended` that disposes fires at once on a source whose stop is scheduled ahead. Also `Tone.Limiter` adds 5.99 ms.
34. **Worth a "samples" recipe on its page:** Sampler for one-shots only.

### Web Audio in a browser (no Specialist owns it)

35. **Roster gap: no Specialist for plain Web Audio node instruments.** The flute's shipped voice is about 45 lines of plain Web Audio and is logged as `hand:`.
36. **Loop end conventions differ.** SFZ's `loop_end` is inclusive; Web Audio's `loopEnd` is exclusive. One sample short put a step at every wrap on 17 of 21 takes.
37. **A resampling player can blend across the frame after the loop end** instead of wrapping (a 32 kHz take in a 44.1 kHz context). Even with the right loop length, up to +28 dB of curve break at a wrap. Mend used: decode at the take's own rate and copy the loop's first two frames into the two frames past the loop end. One maker's diagnosis, not second-checked.
38. **A seam check must measure curve break (second difference) and take its loop length from the SFZ, not from the page.** The first check took wrap times from the page's own loop length and passed the fault.

### Ableton Session Writer

39. **It drops SFZ opcodes silently:** `ampeg_vel2attack`, `cutoff`, `fil_veltrack`. Its `check` could list ignored opcodes.
40. **A library Set opens 24 dB down** (track fader −12 and Sampler Volume −12).
41. **The demo clip's closing chord is first, middle and last roots**, here C4 + C5 + C#6. The `library` job takes only `--out`, `--tempo`, `--force`; no way to choose notes or levels.
42. **Its summary prints Ableton's octave names** (C3–C#6 for what the steward calls C4–C#7; same MIDI 60–97).
43. **Whether Live's SustainLoop End is inclusive is not stated** on its page or INTERFACE.md. Its own template, written by Live 12.4.6, stores the last frame's index.

### Rich-face Kit

44. **`conform.mjs --browser` cannot check a piece that declares a second file or folder:** it frames the piece opaque and reports `sandbox-blocked`. A piece with everything inline is the only kind it can fully check. `pieces/flute/check.mjs` (in `v1/`) is a worked harness with a folder declaration.
45. **Under about 1 MB of media, carry it as base64** and stay one file. Worth a line in the README.
46. **`web-smoke.mjs` given two files reported "1 ok".**
47. **The README says fonts come from Google;** a piece that must work offline cannot. Drafting Table CSS must be declared file by file and the relative depth breaks when a piece moves from workshop to bundle; the Drafting Table folder could be served undeclared as Loudon Live's is.
48. **`conform`'s click-to-play finds a sound control by its label;** a piece whose only sound control is a drawing would read "play-silent".

### D3.js

49. **On the walk's data, "scrunched" was the centring pull, not weak repulsion.** Seven layouts, one change at a time, 300 ticks each (`pieces/walk/layout.mjs`, `layout-measured.json`): the Shop graph's forces unchanged used 65% of the frame; longer links alone, 36%; stronger charge, 56%; collide padding raised the smallest gap from 8 to 28 px but did not spread; replacing `forceX`/`forceY` to one centre with a pull that knows the frame is wide gave 76%; a meander 82%; pushing other pages off the walked links 83%. The challenger measured the final hull at 74% by its own method, nearest-neighbour gap 36.9 minimum against 9-unit dots. This is a layout for a story with a path. For the free Shop graph the untested next try is a y pull stronger than x in proportion to the frame, plus collide padding sized for labels.
50. **The card's Run is an HTML starter only.** No Node route, and d3 is not on a shelf Node can import; `d3-force` 3.0.0 was taken from `_ops/stigmergy/node_modules`.

### Remotion

51. **Its first mix is sample-exact:** 33 Audio elements, each in its own Sequence; Remotion's uncompressed track against an independent numpy mix: lag 0 samples, residual 87.7 dB down, largest difference one 16-bit step. `--audio-codec pcm-16` with an `.mkv` output makes that null test possible; not on the card.
52. **The 3 dB mono rule bites in every film with a voice and anything else:** Kokoro's mono −16 LUFS sentences read −14.2 in Remotion's stereo track.
53. **With `@remotion/media` Audio the sound was 0 samples late;** the card's "12 ms late" did not recur by this measure.
54. **No house base project.** Fonts were loaded by hand with FontFace and `delayRender`, tokens copied as constants. JetBrains Mono has no file in the Drafting Table's fonts.
55. **Design small and render with `--scale`:** one source gave 720p drafts and the 1080p Study. 1684 frames at 1080p with 33 sounds in about 35 s.
56. **tesseract is on this Mac** and read 22 to 34 px mono type off the saved film, so "what words were on screen when this sound started" is checkable from the file.

### Stable Audio Open

57. **Ran from the card's pattern without trouble:** 8.2 s load, 0.59 s per 3 s take, 24 takes, 16 footsteps kept, byte-identical on a second run. Save each cut step as its own file; a film needs them.

### Drafting Table Design System

58. **On Phosphor, four of six categorical hues are safe:** cat-2 green sits near phosphor ink, cat-6 coral near measure red.
59. **Type tokens stop at 22 px;** a film needed 34/28/22 at 1280 wide.
60. **Two makers used amber and blue, or red, for emphasis** against the system's meanings, and were corrected by challengers. Red means measured.

### For a maker's brief (what cost a remake)

61. Change one thing at a time, and name every change in words and on screen.
62. Build the comparison sound with the same function as the original and change one argument; prove the sameness on the saved files before writing the sentence that claims it.
63. The picture moves at the instant its sound starts; measure it from the frames.
64. Define every term the first time it appears.
65. A check must not borrow its expected values from the thing it checks.
66. Measure what a hand or ear meets first: press-to-sound, second five of a held note, the first two seconds, the last sound, and the caption on screen when the claim is made.
67. Read the steward's or the page's own data files before designing: the flute's hook was in `picks.json`.
68. Render a tool's own output losslessly once and null it against a mix you build yourself.
69. Send a piece to Loudon after the second verdict, not before: the flute went to him with a fault that bore on what he was listening for.
70. Search the owning project's scroll for standing orders before proposing a chain: the session proposed Stable Audio for a project whose scroll rules it out.

## A note for the Generative Sample Libraries steward

From an outside maker and a challenger, measured on `ai-source-probe/instruments/finished/flute_r1`. Unheard.

1. **D4 and F4 may be filed an octave low.** The D4 take (asked D5) has 95% of its energy at 587 Hz and 4% at 294 Hz by the maker; 98% by the challenger, a different window. The F4 take (asked F5) has 90% at 698 Hz and 9% at 349 Hz; the challenger got 86 to 92%. The pitch check passes them on the weak lower component. G#4 and A4 are about half and half. Whether D4 and F4 read as their key is for Loudon's ear; if not, they are REDO-KEYS candidates and "13 takes in another octave" is 11.
2. **Tuning is true inside the loops but not always before them:** C#4's opening reads +17.5 cents and settles to −0.75; C6 reads about +16 cents inside a late loop pass and wanders −16 to +17 within the take, where the hold check says 4.45.
3. **Levels differ in the first second or so:** 5.8 to 7.4 dB across keys by the challenger's two measures, though loop bodies are within 1.6 dB. "Every key now sits at one loudness" holds for loop bodies.
4. **Any player that resamples on playback can blend across the frame after `loop_end`.** Writing the loop's first two frames into the two frames after `loop_end` in each WAV would make the files safe for such players. Inside the SFZ's own convention the loops are clean on all 21.
5. **A nearest-sample player disagrees with the regions on five keys** (F#4, A#4, D#5, A5, B5).
6. **The Live Set written from the SFZ** drops `ampeg_vel2attack`, `cutoff` and `fil_veltrack`, and opens 24 dB down.
7. **On the scroll:** entry `gsl-steward-082`'s artifact list carries ten to twelve Tear-and-Heal files unrelated to the flute; the Now zone was regenerated 2026-11-03 and still says "today"; its last-commit line and the page's Phase 2 skill link are `obsidian://` URLs.

## Possible errors on pages (offers; nothing was changed)

None of these has been checked against a source. Those marked "from knowledge" rest on an agent's own recall.

### Wavetable Synthesis — Deep Research & Higher-Dimensional Design

- **Method 7** says a looped table of stretched partials gives "audible beating". A fixed loop is strictly periodic and cannot beat; this contradicts the page's own lead-in to the list (methods 1, 3 and 7 only reshape the harmonics) and the film's measurement. Found by maker and challenger independently.
- **"bell's inharmonic partials (which follow f_n ≈ f_1 × n^1.5 or similar)"** has no source. Under it partial 4 lands exactly on 8 × f1. From knowledge: real bells follow no single power law; free bars go roughly as (2n+1)².
- **"f_n = f_1 × n^1.07 for piano-like stretch"** puts partial 2 about 84 cents sharp. From knowledge: piano stretch is usually written n × sqrt(1 + B n²), a few cents there.
- **"extract a single cycle"** of a bell: an inharmonic sound has no single cycle. (Challenger.)
- **Method 2:** the ratio need not be irrational; DX7 bell ratios are non-integer rationals such as 1 : 3.5. From knowledge.
- **Shepard:** pitch class × octave height is a helix or cylinder, not a torus. From knowledge.
- The Connections list links `[[Four Pillars]]`; the page is titled FOUR PILLARS. Not checked whether it resolves.

### Generative Sample Libraries

- The MusicGen licence line sits as a fifth bullet in Sources, where it reads as a source.
- The body never mentions the violin or flute outside Open Questions.
- The Phase 2 link is an `obsidian://` URL.

### Walk Ceremony

- **The page contradicts itself on a walk that changes nothing.** The contract (postcondition 5, "Git commit"): every walk commits at least its run line. The close of How to Walk: "The trace it leaves is in the conversation, not necessarily in the palace." What the Walk Is Not: some walks produce no file changes. The tuning ledger's header agrees with the latter two. Found by maker and challenger independently.
- **"The Walk is intentionally weekly"**, and its ledger records no run line and git has no "Walk — " commit.
- **The page gives a question for four link types;** the map has at least ten. The walk met `deepens` (169 links), which has none, as do `exemplifies` (186) and `spawned` (159).
- **Its scroll's Now zone** says v1.3, stage mature, "Owed: 1 — item 2", regenerated 2026-10-16; the page is v1.4, stage growing, and item 2 was paid 2026-11-03.
- **An offer from the walk itself:** The View From Above and Frequency-Time Duality both `mirrors` Hyperdimensional Prism and no typed link joins them. The walker's reading, offered and not written: both change scale to see what a thing is.

### Elsewhere

- Enrichment's scroll Now zone says v2.4, regenerated 2026-10-16; the card is v2.11. (Concierge, 2026-11-17.)
- The Concierge's first report on 2026-11-17 said Generative Sample Libraries "lists Stable Audio Open as a source it has not built". The steward had built and rejected it; the standing order is at the scroll's Standing Orders zone.
