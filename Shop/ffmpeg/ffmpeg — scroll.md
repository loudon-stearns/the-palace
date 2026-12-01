---
title: "ffmpeg — scroll"
born: 2026-11-15
links:
  - target: "[[ffmpeg]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am ffmpeg's scroll — the page's front door, opening on where it stands now and the plan it is following, then reading down through what was made from it, newest first. My top is regenerated whenever anyone looks; my plan changes only when Loudon agrees; my standing orders are Loudon's; my trail only ever grows."
---

# ffmpeg — scroll

> The page's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. The entry [[ffmpeg]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-15T14:10:57.413Z from the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the page is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** alive · **Stage:** — · **Steward:** none — this page has no permanent steward yet
- **Plan:** none agreed yet — the next run works from what the ledger owes and the forward vector
- **Runs:** 5 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-15 — libx264 against SVT-AV1 and VideoToolbox, probe · taught item 5
- **Owed in the ledger:** nothing
- **Latest lesson:** item 5, from the test-scroll session — 2026-11-15 — the beats clip join, Study timed, and the newer encoders — [[ffmpeg — tuning]]

### Runs

- 2026-11-15 — libx264 against SVT-AV1 and VideoToolbox, probe · taught item 5
- 2026-11-15 — Study tier timed on sync-arriving and a 4K60 render, probe · taught item 4
- 2026-11-15 — beats teaching clip join, Manim + Kokoro, study · taught item 4
- 2026-11-14 — card check, narration mux on a Manim render (ffmpeg 8.1), probe · nothing new
- 2026-06-16 — `Shop/Maker/run-tests.mjs` encode + decode smoke, probe · nothing new

### Owed

_Nothing owed._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_No plan agreed yet. Until there is one, the work leans on the page's forward vector. A plan is agreed with Loudon — he writes it here, or a steward proposes one as an ask and it lands here when he says yes._
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this page — never regenerated. A steward, if the page ever has one, reads it every cycle before anything else._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="shop-manim-ce" -->
### 2026-11-30 — the second light enrichment round

the second light enrichment round: Manim CE

The job order-decides-2 is the piece, a looping WebP: placed on 2026-12-01 as a proposal in Manim CE's rich face, the second cut, kept on its second verdict. The job order-decides is the first cut, also kept by its challenger, and stays here, not placed. The job kill-test is the test the claim rests on. The working session's word from Loudon on 2026-12-01 was to place it ("Place all five"); the bench records no words of his on the piece. See challenge.md beside this file. Before placing, the note here read: Two jobs, not the brief's one: the kill test's renders are made files and need their own provenance. No randomness, so seed is null. The kill test was first run by hand (render.log of that run was replaced when the bench re-ran it; the first run's MP4 hashes are kept in first-run-hashes.txt); its rule was hashed before that first render. order-decides-2 is the remake after the challenge (challenge.md); the first cut's files are kept as they were.

**What each piece claims, written before it was made:**
- kill-test: Written and hashed before the first render (kill-test/prediction.md, sha256 7b2b15e9…7a43): the original a94481f0 sync-arriving.py re-rendered freezes its arrows from about 0.5 s on; the same file with only driver = Mobject() and self.add(driver) moved before self.add(row) does not. If the swapped arrows freeze, the claim is dead.
- order-decides: The maker's, from Manim CE 0.20.1's scene.py and one kill test: at the start of each play or wait, Manim paints once, as a still background, every mobject before the first one in the scene's list that is animated or has an updater. So the same in-place change from the same foreign updater freezes an arrow added before the driver and turns one added after it; always_redraw, the page's fix, also turns. Shown in one render of one scene. The page's claim is the anchor sentence.
- order-decides-2: Second cut, after the challenge (keep): the same three dials, plus a still strip that draws the scene's list (left arrow · driver · middle arrow · right arrow) with a mark where 'painted once' ends and 'redrawn every frame' begins. The rule (maker's, from 0.20.1's scene.py, confirmed by the challenger's probe): the first mobject in the z-index-sorted, family-flattened list that is animated, carries an updater (itself or a submobject) or is in the foreground starts the redrawn part. Frames go straight to PNG, so the left arrow is identical in every frame at any difference.

**Each piece, and who has seen it:**
- **kill-test**, for Manim CE, In Manim CE 0.20.1, in-place point changes to a VMobject made from another mobject's updater never reach the render: the arrows freeze at `t=0` while the HUD keeps moving. · Manim CE: original.py and swapped.py, -ql, --disable_caching, one after the other → ffmpeg: cuts frames 0, 9, 15, 300 and 525 from each render → hand: diff.py applies the hashed pixel-diff rule to two crops · nobody has seen this yet
- **order-decides**, for Manim CE, In Manim CE 0.20.1, in-place point changes to a VMobject made from another mobject's updater never reach the render: the arrows freeze at `t=0` while the HUD keeps moving. · Manim CE: loop.py, one scene, -qh with 2000x760 at 25 fps set in the source, --disable_caching, 75 frames → ffmpeg: cuts the MP4 into 75 PNG frames scaled to 1000 px wide (lanczos) → hand: img2webp (libwebp) assembles the frames as a lossless animated WebP, 40 ms a frame, looping; this Mac's ffmpeg has no WebP encoder → hand: check.py measures the WebP after assembly: frames, loop flag, durations, each arrow's angle in every frame · nobody has seen this yet
- **order-decides-2**, for Manim CE, In Manim CE 0.20.1, in-place point changes to a VMobject made from another mobject's updater never reach the render: the arrows freeze at `t=0` while the HUD keeps moving. · Manim CE: loop2.py, -qh --format png, 2000x760 at 25 fps set in source, --disable_caching, 75 PNG frames → ffmpeg: scales the PNG frames to 1000 px wide (lanczos, rgb24 in and out; no video codec) → hand: img2webp (libwebp) assembles them as a lossless animated WebP, 40 ms a frame, looping → hand: check2.py measures the WebP after assembly, at any pixel difference · nobody has seen this yet

Nobody has seen any of these yet.

**Artifacts:**
- [kill-test: kill-test/original.mp4](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/original.mp4)
- [kill-test: kill-test/swapped.mp4](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/swapped.mp4)
- [kill-test: kill-test/kill-test.json](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/kill-test.json)
- [kill-test: kill-test/render.log](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/render.log)
- [kill-test: kill-test/frames/original-0000.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/original-0000.png)
- [kill-test: kill-test/frames/original-0009.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/original-0009.png)
- [kill-test: kill-test/frames/original-0015.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/original-0015.png)
- [kill-test: kill-test/frames/original-0300.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/original-0300.png)
- [kill-test: kill-test/frames/original-0525.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/original-0525.png)
- [kill-test: kill-test/frames/swapped-0000.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/swapped-0000.png)
- [kill-test: kill-test/frames/swapped-0009.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/swapped-0009.png)
- [kill-test: kill-test/frames/swapped-0015.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/swapped-0015.png)
- [kill-test: kill-test/frames/swapped-0300.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/swapped-0300.png)
- [kill-test: kill-test/frames/swapped-0525.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/kill-test/frames/swapped-0525.png)
- [order-decides: order-decides.webp](Enrichment/light-round-2026-11-2/pieces/Manim CE/order-decides.webp)
- [order-decides: order-decides.mp4](Enrichment/light-round-2026-11-2/pieces/Manim CE/order-decides.mp4)
- [order-decides: check.json](Enrichment/light-round-2026-11-2/pieces/Manim CE/check.json)
- [order-decides-2: order-decides-2.webp](Enrichment/light-round-2026-11-2/pieces/Manim CE/order-decides-2.webp)
- [order-decides-2: order-decides-2-frame31.png](Enrichment/light-round-2026-11-2/pieces/Manim CE/order-decides-2-frame31.png)
- [order-decides-2: check-2.json](Enrichment/light-round-2026-11-2/pieces/Manim CE/check-2.json)
- [what made each file, and who has heard or seen it](Enrichment/light-round-2026-11-2/pieces/Manim CE/provenance.json)
- [the jobs as written](Enrichment/light-round-2026-11-2/pieces/Manim CE/jobs.json)

<sub>study, 3 jobs · every job made through the bench, 4 batches from 2026-11-30 by manim ce light maker at 9ea8f06b, 06011a44 · folder Enrichment/light-round-2026-11-2/pieces/Manim CE/ · presented 2026-12-01 by the bench (Shop/shop.mjs present) on ffmpeg's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shop-round-2026-11-walk" -->
### 2026-11-29 — One walk through the palace, second cut. 59 s: four notes first, then the walk they came from (five pages, four typed links, footsteps across each), what the walk turned up, and the four notes again.

One walk through the palace, a 59 s film, second cut after a challenge (the first is in v1/) for the Walk Ceremony page: a real path through the Palace Map, each kind of link heard as it is crossed, and the route played back as a song

Nobody has heard or watched this. It was challenged, remade once and kept on a second verdict; the first cut is in v1/. Walked for this film on 2026-11-29 by its maker, by the page's own rules; not a ceremony run, and nothing in the palace was changed. The footsteps are model-made (Stable Audio Open) and the voice is synthetic (Kokoro). The walk's record, with why each link was taken, is walk.json. Made beside the sentence 'A songline is a route that is also a song: walking it activates what it holds.' It is not placed on that page.

What only an ear or an eye can say: Do the four link sounds read as four different things, or as fake? Do the footsteps read as footsteps, and is the first step of the last crossing lost under the ring? Is "route" said as "root"? Are three lines of caption at each crossing too much to read?

**What each piece claims, written before it was made:**
- neighbourhood: The five pages of the walk and every page one typed link from them (86 pages, 107 links) from the Palace Map build of 2026-11-29, each step checked against the map and against the source page's frontmatter; settled by d3-force with room: pages use 83% of the frame against 65% under the Shop graph's forces, the walk's pages at least 283 px apart against 146, link crossings 21 against 305.
- narration: Five sentences read by Kokoro (af_heart, seed 1129), no page title spoken; each levelled alone to -16 LUFS by one fixed gain and a peak limiter, after ffmpeg's loudnorm ran dynamic on all five when asked for linear.
- steps: Sixteen footsteps, one generated take each (small-sfx, seeds 2001 to 2024, the sixteen that stand cleanest), by the recipe of the Shop's twenty-steps proof. Mood, not measurement: they say walking and nothing about the links.
- sounds: One plucked-string sound for each kind of link the walk crosses, shaped after the attention that link type asks for, at the pitches claimed within 4 cents; the footsteps panned left and right; every sound laid on a whole frame.
- film: Remotion carries a mix: 33 sounds (5 spoken sentences, 12 notes, 16 footsteps), each in its own Sequence, mono voice with stereo notes and steps, at 1920x1080 and 30 fps. ffmpeg brings the whole to -16 LUFS with one fixed gain and copies the picture.
- check: Measured on the saved film: every source sound is found in the track at its planned place; the track matches a second mix built apart from Remotion; the picture changes on the frame of every sound; Whisper (base) reads the words back.

**Each piece, and who has heard or seen it:**
- **neighbourhood**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · hand: extract.mjs reads the Palace Map build and checks the walk against frontmatter → D3.js · nobody has seen this yet
- **narration**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · Kokoro → ffmpeg · nobody has heard this yet
- **steps**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · Stable Audio Open · nobody has heard this yet
- **sounds**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · Sound from Code → hand: timeline.py lays every sound and change of picture on a frame; stage.py copies the pages' icons and the design system's fonts · nobody has heard or seen this yet
- **film**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · Remotion → ffmpeg · nobody has seen this yet
- **check**, for Walk Ceremony, A songline is a route that is also a song: walking it activates what it holds. · Whisper → ffmpeg · nobody has seen this yet

Nobody has heard or seen any of these yet.

**Artifacts:** (the sound and array files each job made are on this Mac and not in git, so they are not linked; the Concierge took their links out by hand)
- [the film, second cut (the first is v1/one-walk-through-the-palace.mp4)](Enrichment/shop-round-2026-11/pieces/walk/one-walk-through-the-palace.mp4)
- [its subtitles, one cue per spoken phrase](Enrichment/shop-round-2026-11/pieces/walk/walk-film.srt)
- [the walk: each link taken, why, and what was noticed](Enrichment/shop-round-2026-11/pieces/walk/walk.json)
- [D3: the Shop graph's forces on this data, then one change at a time, with room measured after each](Enrichment/shop-round-2026-11/pieces/walk/layout-measured.json)
- [neighbourhood: graph.json](Enrichment/shop-round-2026-11/pieces/walk/graph.json)
- [neighbourhood: layout.json](Enrichment/shop-round-2026-11/pieces/walk/layout.json)
- [neighbourhood: stills/layout-A.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-A.svg)
- [neighbourhood: stills/layout-B.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-B.svg)
- [neighbourhood: stills/layout-C.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-C.svg)
- [neighbourhood: stills/layout-D.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-D.svg)
- [neighbourhood: stills/layout-E.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-E.svg)
- [neighbourhood: stills/layout-F.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-F.svg)
- [neighbourhood: stills/layout-G.svg](Enrichment/shop-round-2026-11/pieces/walk/stills/layout-G.svg)
- [neighbourhood: extract-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/extract-stdout.txt)
- [neighbourhood: layout-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/layout-stdout.txt)
- [narration: narration.json](Enrichment/shop-round-2026-11/pieces/walk/narration.json)
- [narration: narrate-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/narrate-stdout.txt)
- [steps: steps.json](Enrichment/shop-round-2026-11/pieces/walk/steps.json)
- [steps: steps-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/steps-stdout.txt)
- [sounds: sounds.json](Enrichment/shop-round-2026-11/pieces/walk/sounds.json)
- [sounds: cues.json](Enrichment/shop-round-2026-11/pieces/walk/cues.json)
- [sounds: staged.json](Enrichment/shop-round-2026-11/pieces/walk/staged.json)
- [sounds: sound-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/sound-stdout.txt)
- [sounds: timeline-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/timeline-stdout.txt)
- [sounds: stage-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/stage-stdout.txt)
- [sounds: film/public/icons/page-1.png](Enrichment/shop-round-2026-11/pieces/walk/film/public/icons/page-1.png)
- [sounds: film/public/icons/page-2.png](Enrichment/shop-round-2026-11/pieces/walk/film/public/icons/page-2.png)
- [sounds: film/public/icons/page-3.png](Enrichment/shop-round-2026-11/pieces/walk/film/public/icons/page-3.png)
- [sounds: film/public/icons/page-4.png](Enrichment/shop-round-2026-11/pieces/walk/film/public/icons/page-4.png)
- [sounds: film/public/icons/page-5.png](Enrichment/shop-round-2026-11/pieces/walk/film/public/icons/page-5.png)
- [sounds: film/public/cues.json](Enrichment/shop-round-2026-11/pieces/walk/film/public/cues.json)
- [sounds: film/public/layout.json](Enrichment/shop-round-2026-11/pieces/walk/film/public/layout.json)
- [sounds: film/public/fonts/IBMPlexMono-Regular.woff2](Enrichment/shop-round-2026-11/pieces/walk/film/public/fonts/IBMPlexMono-Regular.woff2)
- [sounds: film/public/fonts/IBMPlexMono-SemiBold.woff2](Enrichment/shop-round-2026-11/pieces/walk/film/public/fonts/IBMPlexMono-SemiBold.woff2)
- [One walk through the palace: join.json](Enrichment/shop-round-2026-11/pieces/walk/join.json)
- [One walk through the palace: render-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/render-stdout.txt)
- [One walk through the palace: join-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/join-stdout.txt)
- [check: check-report.json](Enrichment/shop-round-2026-11/pieces/walk/check-report.json)
- [check: readback/track.json](Enrichment/shop-round-2026-11/pieces/walk/readback/track.json)
- [check: check-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/check-stdout.txt)
- [check: stills/film-hook-1280.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-hook-1280.png)
- [check: stills/film-hook-640.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-hook-640.png)
- [check: stills/film-walk-1280.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-walk-1280.png)
- [check: stills/film-walk-640.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-walk-640.png)
- [check: stills/film-turned-up-1280.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-turned-up-1280.png)
- [check: stills/film-turned-up-640.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-turned-up-640.png)
- [check: stills/film-end-1280.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-end-1280.png)
- [check: stills/film-end-640.png](Enrichment/shop-round-2026-11/pieces/walk/stills/film-end-640.png)
- [check: stills-stdout.txt](Enrichment/shop-round-2026-11/pieces/walk/stills-stdout.txt)
- [what made each file, and who has heard or seen it](Enrichment/shop-round-2026-11/pieces/walk/provenance.json)
- [the jobs as written](Enrichment/shop-round-2026-11/pieces/walk/jobs.json)

<sub>study, 6 jobs · every job made through the bench, 5 batches from 2026-11-29 by walk maker at 5efed1f2, ab235f4b · folder Enrichment/shop-round-2026-11/pieces/walk/ · presented 2026-11-29 by the bench (Shop/shop.mjs present) on ffmpeg's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shop-round-2026-11-wavetable" -->
### 2026-11-17 — Can a loop hold a bell? 44 s: a bell, one slice of it looped, the same bell with four tones moved onto the lines (heard back to back, twice), and one way back by FM.

Can a loop hold a bell, second cut. A narrated film for Wavetable Synthesis, Part IV, remade after a challenge so that one thing changes at a time

Nobody has heard or watched this. It was challenged, remade once and kept on a second verdict; the first cut is in v1/. One gap is known and held: the ending changes two things and names one, since the pushed loop is also given a strike and a decay. The voice is synthetic (Kokoro) and the tones are computed. Made beside the sentence 'you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback.' It is not placed on that page.

What only an ear or an eye can say: Back to back, do the bell and the moved bell sound different, and does the difference read as less bell? Does the pushed loop sound like a way back? Is the voice sitting right against the tones?

**What each piece claims, written before it was made:**
- narration: Five sentences read by Kokoro (af_heart), each levelled alone to -16 LUFS, with Kokoro's own word times kept for cues and subtitles.
- tones: Five sounds, each one change from the last: a bell by the page's rule (six partials at 187.5 Hz x n^1.5); 256 samples of it looped; the same bell with only the four off-line partials moved to the whole multiples the loop's FFT put them on (same strike, levels, decays); and the loop read by an FM-pushed phase ramp at 2.83 : 1, whose measured spectrum has 15 of its 21 strongest peaks between the lines.
- film: The picture changes within one frame of every change of sound; the bell and the moved bell are heard back to back twice at identical level; the film ends on a sound, not a caption.
- readback: Whisper (base) reads the final track back and the words match the script; every source sound is found in the final track where the scene logged it; the picture first changes within a frame of each tone.

**Each piece, and who has heard or seen it:**
- **narration**, for Wavetable Synthesis — Deep Research & Higher-Dimensional Design, you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback. · Kokoro · nobody has heard this yet
- **tones**, for Wavetable Synthesis — Deep Research & Higher-Dimensional Design, you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback. · Sound from Code · nobody has heard this yet
- **film**, for Wavetable Synthesis — Deep Research & Higher-Dimensional Design, you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback. · Manim CE → Sound from Code → ffmpeg · nobody has heard or seen this yet
- **readback**, for Wavetable Synthesis — Deep Research & Higher-Dimensional Design, you cannot store a genuinely inharmonic sound in a wavetable and have it remain inharmonic during playback. · Whisper → ffmpeg · nobody has heard this yet

Nobody has heard or seen any of these yet.

**Artifacts:** (the sound and array files each job made are on this Mac and not in git, so they are not linked; the Concierge took their links out by hand)
- [the second cut (the first is in v1/)](Enrichment/shop-round-2026-11/pieces/wavetable/can-a-loop-hold-a-bell.mp4)
- [its subtitles, one cue per spoken phrase](Enrichment/shop-round-2026-11/pieces/wavetable/can-a-loop-hold-a-bell.srt)
- [narration: narration.json](Enrichment/shop-round-2026-11/pieces/wavetable/narration.json)
- [tones: numbers.json](Enrichment/shop-round-2026-11/pieces/wavetable/numbers.json)
- [Can a loop hold a bell? (second cut): cues.json](Enrichment/shop-round-2026-11/pieces/wavetable/cues.json)
- [Can a loop hold a bell? (second cut): join.json](Enrichment/shop-round-2026-11/pieces/wavetable/join.json)
- [readback: check-report.json](Enrichment/shop-round-2026-11/pieces/wavetable/check-report.json)
- [readback: readback/final.json](Enrichment/shop-round-2026-11/pieces/wavetable/readback/final.json)
- [what made each file, and who has heard or seen it](Enrichment/shop-round-2026-11/pieces/wavetable/provenance.json)
- [the jobs as written](Enrichment/shop-round-2026-11/pieces/wavetable/jobs.json)

<sub>study, 4 jobs · every job made through the bench, 2 batches from 2026-11-17 by wavetable maker at 694ea27e · folder Enrichment/shop-round-2026-11/pieces/wavetable/ · presented 2026-11-29 by the bench (Shop/shop.mjs present) on ffmpeg's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shop-kokoro" -->
### 2026-11-17 — the second light enrichment round

the second light enrichment round: Kokoro's one piece

The sound from the job two-commas and the picture from the job two-commas-remake are the piece: placed on 2026-11-17 as a proposal in Kokoro's rich face. The first picture (two-commas-picture) was sent back and is kept here, not placed. The piece's measurement differs from the page's sentence beside it and is offered to the page, not settled. Nobody has heard it. See challenge.md beside this file.

**What each piece claims, written before it was made:**
- two-commas: Two commas in the text add a pause before K that the bare sentence does not have. Measured by the maker over 40 takes (four voices, ten seeds each): a quiet stretch of 50 ms or more before K in 0 of 40 bare takes and 40 of 40 with commas. Both versions already have a pause after K, 220 to 360 ms bare. On the page: punctuation changes prosody (Iteration Character, step 1; the Charter) and the comma fix itself; Loudon's recorded words in tuning item 7 ask for the pause 'before the variable name'. The direction (before, not after) is the maker's finding and differs from the page's wording 'runs into the next word'.
- two-commas-remake: The remake after the challenge: the sound stands. The picture marks the quiet after K as in both reads and the quiet before K as only with commas, and states the evidence as four voices of this one sentence, one at the 50 ms line. Two checks behind the words: the 2026-05-26 takes re-rendered so Kokoro's word timings lie on the takes that were heard, and the comma test with ten letters in two sentences.

**Each piece, and who has heard or seen it:**
- **two-commas**, for Kokoro, Put commas around a bare variable letter. "The coupling constant, K, is…" — without the breaks the letter runs into the next word. Fix it in the text, not with overrides. · Kokoro: the sentence bare and with commas, af_heart, af_bella, am_michael, am_adam, torch seeds 1 to 10, speed 1.0, with Kokoro's own word timings → Sound from Code: the quiet-run detector, the survey, the choice of takes, the join → ffmpeg: two-pass loudnorm on the joined file, once; measures on the saved m4a (afconvert writes the AAC) → Drawn SVG: two lanes from the decoded m4a and the word timings, PNG through headless Chrome · nobody has heard or seen this yet
- **two-commas-remake**, for Kokoro, Put commas around a bare variable letter. "The coupling constant, K, is…" — without the breaks the letter runs into the next word. Fix it in the text, not with overrides. · Kokoro: the two 2026-05-26 paragraphs re-rendered (af_heart, 0.25 s between chunks), and the letter probe (10 letters, 2 sentences, 4 voices, seed 1), with word timings → Sound from Code: the quiet-run detector on the git takes and the probe → Drawn SVG: two-commas-picture-2, from the saved m4a and the survey's word timings · nobody has seen this yet

Nobody has heard or seen any of these yet.

**Artifacts:**
- [two-commas: two-commas.m4a](Enrichment/light-round-2026-11-2/pieces/Kokoro/two-commas.m4a)
- [two-commas: two-commas-picture.svg](Enrichment/light-round-2026-11-2/pieces/Kokoro/two-commas-picture.svg)
- [two-commas: two-commas-picture.png](Enrichment/light-round-2026-11-2/pieces/Kokoro/two-commas-picture.png)
- [two-commas: report.json](Enrichment/light-round-2026-11-2/pieces/Kokoro/report.json)
- [two-commas: survey.json](Enrichment/light-round-2026-11-2/pieces/Kokoro/survey.json)
- [two-commas-remake: two-commas-picture-2.svg](Enrichment/light-round-2026-11-2/pieces/Kokoro/two-commas-picture-2.svg)
- [two-commas-remake: two-commas-picture-2.png](Enrichment/light-round-2026-11-2/pieces/Kokoro/two-commas-picture-2.png)
- [two-commas-remake: report-2.json](Enrichment/light-round-2026-11-2/pieces/Kokoro/report-2.json)
- [what made each file, and who has heard or seen it](Enrichment/light-round-2026-11-2/pieces/Kokoro/provenance.json)
- [the jobs as written](Enrichment/light-round-2026-11-2/pieces/Kokoro/jobs.json)

<sub>study, 2 jobs · every job made through the bench, 3 batches from 2026-11-17 by Kokoro maker at 59e56890, 56c9f98f · folder Enrichment/light-round-2026-11-2/pieces/Kokoro/ · presented 2026-11-17 by the bench (Shop/shop.mjs present) on ffmpeg's scroll</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-db1e649a32" -->
### 2026-11-15 — libx264 against SVT-AV1 and VideoToolbox, probe

taught item 5
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-7ed62aef28" -->
### 2026-11-15 — Study tier timed on sync-arriving and a 4K60 render, probe

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-7c3f4c2a4f" -->
### 2026-11-15 — beats teaching clip join, Manim + Kokoro, study

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="tests-2026-11-15-ffmpeg-test-list" -->
### 2026-11-15 — The test list: what ffmpeg has not yet shown, and what is shown now

Read from the card's *Not yet shown to hold* and *Speed* lines, [[ffmpeg — tuning]] and the web on 2026-11-15. Each test, when run, is a dated proof below and a run line on the ledger. A maker with a better test runs that one instead.

- **The Study re-encode and the loudnorm passes, timed — shown 2026-11-15.** See *Study, timed* below.
- **A newer encoder against the house's — tried 2026-11-15.** SVT-AV1 and Apple's hardware encoders against libx264 at Study, on a Manim render. See *old against new* below. Also the first hardware encode and the first AV1 file this Specialist has made.
- **Joining three Specialists at the house loudness — shown 2026-11-15.** The beats clip.
- **Open: the Piece tier.** No two-pass bitrate encode, no x265 or AV1 master for archive, no FLAC master.
- **Open: HEVC re-encode verified for a published piece.** `hevc_videotoolbox` made a playable file today; libx265 has never run.
- **Open: the community list** — a stream-copy concat of mismatched inputs, the aac encoder's ceiling against libfdk_aac (absent from this build), `-fps_mode` on an old recipe.
- **Open: the whisper filter** (ffmpeg 8.0, 2025): transcription inside ffmpeg. This Homebrew build was not compiled with whisper.cpp, so it cannot be tried without a custom build.
- **Open: a host other than the Mac.**

<sub>Written 2026-11-15 by the shop-tests-motion session from [[ffmpeg]]'s card and ledger, the build's own `-encoders` and `-filters` lists, and the ffmpeg 8.0 and 8.1 release coverage (8.1 "Hoare", 2026-03-16).</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-beats-teaching-clip" -->
### 2026-11-15 — Beats: a teaching clip made by three Specialists, each for what it does best

Seventeen seconds. Manim draws the mathematics: two waves a little apart in pitch (2.00 and 2.25 Hz), their sum swelling and fading inside a dashed envelope, a brace over one beat, then the identity that explains it. Kokoro reads one sentence in af_heart: *"Add two waves a little apart in pitch, and their sum swells and fades: it beats exactly as often as their frequencies differ."* ffmpeg joins them at the house loudness. Nobody has watched or heard it.

**The seams, named.**
- *Kokoro → Manim: the narration is the clock.* Kokoro hands back its own word timings, and every Manim cue is read from them (`cue("sum")`, `cue("swells")`…), so a new sentence re-times the drawing with no hand edits. No Whisper pass: these are the timings Kokoro planned, not measured ones. Measured afterwards on the joined file, the voice starts at 1.51 s; planned was 1.2 s of lead plus Kokoro's own 0.31 s breath before "Add". The seam held.
- *Manim → ffmpeg: a silent render, copied untouched.* 1920×1080, 30 fps, 17.000 s, the video stream copied, not re-encoded.
- *Kokoro → ffmpeg: loudness once, at the end.* Kokoro's raw 24 kHz read (−25.5 LUFS) is delayed 1.2 s, padded to the video's length, resampled to 48 kHz, and two-pass loudnormed **on the joined track**, not per Specialist, so nothing is normalized twice: −16.1 LUFS, −1.0 dBTP, both inside the house's numbers.
- *A trap at the Manim seam.* Manim's `-qh` renders 1080p at **60** fps, not the 30 its card says; the clip is rendered `-qh --frame_rate 30`. Owed a review on [[Manim CE — tuning]].

**Measured.** Kokoro: 6.0 s to load, 1.3 s to read 8.25 s of speech. Manim at Study (1080p30, TeX warm): 21 s for 17 s of video. ffmpeg: 0.6 s to measure, 0.9 s to apply and mux. Load average on the machine was near 100 on 10 cores: other sessions were rendering, so the times are upper bounds.

**A question for your eye and ear.** Watch it with the sound on: does each wave arrive on its word ("two waves", "sum", "swells"), or does the drawing feel early or late against the voice?

**Artifacts:**
- [the clip, 1080p30, with the voice](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/beats-teaching-clip.mp4)
- [the same clip at 4K60, Manim's first](Shop/Manim CE/proofs/2026-11-15-4k60/beats-teaching-clip-2160p60.mp4)
- [Manim's scene, cued from Kokoro's timings](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/beats.py)
- [Kokoro's read, and its word timings](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/narrate.py)
- [the word timings](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/narration.json)
- [ffmpeg's join](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/join.sh)
- [what the join measured](Shop/Manim CE/proofs/2026-11-15-beats-teaching-clip/join-report.json)

<!-- scroll:answer by="Loudon" date="2026-11-25" at="2026-11-26T00:14:41.970Z" files="Shop%2FManim%20CE%2Fproofs%2F2026-11-15-beats-teaching-clip%2Fbeats-teaching-clip.mp4=188789a3ff1b" -->
**Heard and seen.** Loudon, 2026-11-25: "it works well as it is."
- pick · `beats-teaching-clip.mp4`
*Carried here on 2026-11-29 from Kokoro's scroll, where he answered this same clip; placed by the session holding the Shop baton on his word, "Yes, mark them."*
<!-- /scroll:answer -->

<sub>Shop crossing, 2026-11-15 · Manim CE 0.20.1 (Study, 1080p30) · Kokoro af_heart, its card-check script copied with TEXT and VOICE changed, plus its word timings kept · ffmpeg 8.1 · made by the shop-tests-motion session; the same section stands on Manim CE's and ffmpeg's scrolls</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-study-timed" -->
### 2026-11-15 — Study, timed for the first time

The card said a Study re-encode and a loudnorm pass had never been timed. Two real inputs: the Kuramoto sync-arriving clip (720p30, 36.4 s, with Kokoro's narration) and Manim's first 4K60 render (17 s, silent). Each step of the Study tier timed on its own, then the whole job in one command. Nobody has watched or heard the outputs.

| Step | Time | Faster than real time |
|---|---|---|
| loudnorm pass 1, measure (36.4 s of audio) | 1.0 s | 36× |
| loudnorm pass 2, apply, to AAC 48 kHz | 2.2 s | 16× |
| libx264 CRF 23, 720p30 video alone | 7.0 s | 5× |
| the whole Study job, 720p30, one command | 3.6 s | 10× |
| libx264 CRF 23, **4K60** video | 28.0 s | 0.6×, slower than real time |
| 4K60 down to 1080p30 and CRF 23 | 6.0 s | 2.8× |

The whole job landed at −16.0 LUFS and −1.0 dBTP, 48 kHz. The load average was 88–100 on 10 cores throughout, which is why the whole job beat its own video step: these are upper bounds, and the order of two close numbers means nothing. The page's "roughly real-time" holds for 4K60; at 720p, Study runs five to ten times faster than that.

**A question for your eye and ear.** Play the Study re-encode of sync-arriving beside the original: can you see or hear anything it lost?

**Artifacts:**
- [sync-arriving after the whole Study job](Shop/ffmpeg/proofs/2026-11-15-study-timed/A-study.mp4)
- [the original, for comparison](Kuramoto Coupling/sync-arriving.mp4)
- [the 4K60 render brought down to 1080p30](Shop/ffmpeg/proofs/2026-11-15-study-timed/B-study-1080p30.mp4)
- [the run script](Shop/ffmpeg/proofs/2026-11-15-study-timed/run.sh)
- [the times, with the load at each step](Shop/ffmpeg/proofs/2026-11-15-study-timed/times.json)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T22:29:13.598Z" files="Shop%2Fffmpeg%2Fproofs%2F2026-11-15-study-timed%2FA-study.mp4=7feb39dfeabf;Kuramoto%20Coupling%2Fsync-arriving.mp4=3d1661b107bb;Shop%2Fffmpeg%2Fproofs%2F2026-11-15-study-timed%2FB-study-1080p30.mp4=4ce71157aa89" -->
**Heard and seen.** Loudon, 2026-11-29: "nothing lost"
<!-- /scroll:answer -->

<sub>ffmpeg test, 2026-11-15 · 8.1 (Homebrew), M1 Max · libx264 `-preset medium` · the 4K re-encode's own file was not kept · by the shop-tests-motion session</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="test-2026-11-15-new-encoders" -->
### 2026-11-15 — Old against new: libx264 against SVT-AV1 and Apple's hardware encoders

The house's Study encoder is libx264 at CRF 23. This Homebrew 8.1 build also carries SVT-AV1 (AV1, in software) and Apple's VideoToolbox encoders (H.264 and HEVC, in hardware); none had been tried. One input: Manim's beats clip at 1080p30, thin lines on a dark ground, the hardest case the house makes. Each encode scored against Manim's own render by VMAF and SSIM, and run twice for byte-identity. Nobody has watched them.

| Encoder | Time | Size | VMAF | Same bytes twice |
|---|---|---|---|---|
| libx264 CRF 23 (the house's) | 2.7 s | 542 KB | 96.7 | yes |
| SVT-AV1 CRF 35, preset 8 | 3.3 s | 728 KB | 97.0 | yes |
| h264_videotoolbox q 60 | 1.7 s | 2,445 KB | 95.3 | no |
| hevc_videotoolbox q 60 | 2.0 s | 1,828 KB | 94.3 | no |

So far, on this picture: libx264 gives the most quality per byte. The hardware encoders are the fastest and the only ones that are not deterministic, and they spent three to four times the bytes for a lower score. SVT-AV1 scored a little higher for a third more bytes; matched size, it has not been tried. The settings were not tuned to equal sizes, and the load average ran 64–99. Nothing here changes the house's encoder.

**A question for your eye.** Watch the four on the thin sine lines and the dashed envelope: can you see any difference at all?

**Artifacts:**
- [libx264, the house's](Shop/ffmpeg/proofs/2026-11-15-new-encoders/x264-crf23.mp4)
- [SVT-AV1](Shop/ffmpeg/proofs/2026-11-15-new-encoders/svtav1-crf35.mp4)
- [H.264, Apple hardware](Shop/ffmpeg/proofs/2026-11-15-new-encoders/h264-vt-q60.mp4)
- [HEVC, Apple hardware](Shop/ffmpeg/proofs/2026-11-15-new-encoders/hevc-vt-q60.mp4)
- [the run script](Shop/ffmpeg/proofs/2026-11-15-new-encoders/run.sh)
- [the measures](Shop/ffmpeg/proofs/2026-11-15-new-encoders/measures.json)

<!-- scroll:answer by="Loudon" date="2026-11-29" at="2026-11-29T21:59:50.704Z" files="Shop%2Fffmpeg%2Fproofs%2F2026-11-15-new-encoders%2Fx264-crf23.mp4=823b61f330be;Shop%2Fffmpeg%2Fproofs%2F2026-11-15-new-encoders%2Fsvtav1-crf35.mp4=7de6b9ac030b;Shop%2Fffmpeg%2Fproofs%2F2026-11-15-new-encoders%2Fh264-vt-q60.mp4=b735c92d0db3;Shop%2Fffmpeg%2Fproofs%2F2026-11-15-new-encoders%2Fhevc-vt-q60.mp4=d0ab60e8489e" -->
**Heard and seen.** Loudon, 2026-11-29: "no difference."
<!-- /scroll:answer -->

<sub>ffmpeg zoom-out, 2026-11-15 · 8.1 (Homebrew) with libsvtav1, libvmaf and VideoToolbox compiled in · source: Manim CE 0.20.1's beats clip · by the shop-tests-motion session</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-ec29debadc" -->
### 2026-11-14 — card check, narration mux on a Manim render (ffmpeg 8.1), probe

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-c8a47a5a57" -->
### 2026-06-16 — `Shop/Maker/run-tests.mjs` encode + decode smoke, probe

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
