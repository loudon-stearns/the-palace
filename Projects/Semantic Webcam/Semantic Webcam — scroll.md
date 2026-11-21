---
title: "Semantic Webcam — scroll"
born: 2026-09-23
links:
  - target: "[[Semantic Webcam]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Semantic Webcam's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Semantic Webcam — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Semantic Webcam]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-21T16:15:07.686Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 14 · last ran 2026-11-21 (today)
- **Plan:** agreed 2026-10-18 (34 days ago) · 5 made things since
- **Waiting on you:** 1 open ask
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-21 (today) — Card 12 puts the brush in the live cam. It's cheap at 5.7 ms a frame, but the heaviest weights stop reading, so it opens on the four lightest. (`semantic-webcam-024`)
- **Last commit touching this project:** 2026-11-21 `7e85bedb` — steward(Semantic Webcam): cycle 13 — SPINNING UP. HOME: [Semantic Webcam](?deck=STATE&entry=Projects/Semanti…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 4 runs on 2 days, counted from the ledger's run lines
- **Last run:** 2026-11-21 — cycle 14 · taught item 3
- **Owed in the ledger:** nothing
- **Latest lesson:** item 3, from cycle 14 — 2026-11-21 — [[Semantic Webcam — tuning]]

### Where this stands

Semantic Webcam is a live camera that draws you in typeset words. Brightness picks the character in each cell, and whole words fill your mid-tones. You agreed a four-step plan on 2026-10-18. The first step measured whether language behaves like light, and the answer was yes, but only along a line. The second made the words react to blinks and speech. The third is one sitting at your face, and it still waits on you. Last cycle, card 11 found a stronger answer to the first step: when the light also chooses each letter's weight, the cell-by-cell match with your face triples. This cycle, card 12 put that brush into the sitting cam itself. It measured what the brush costs per frame and how reada…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 9:** Nobody has stood in front of the cams yet. _(in 5 notes, the latest cycle 14)_
- **rough since cycle 9:** The frame rate on your Mac is still unmeasured: my timings are the drawing alone, in headless Chromium, without the face mesh. _(in 4 notes, the latest cycle 14)_
- **rough since cycle 10:** The reading scores come from a machine reader, not an eye, so they are a floor, not a verdict on how the heavy weights read to you. _(in 3 notes, the latest cycle 14)_
- **rough since cycle 13:** The 2026-11-03 ask is still open, and card 12 is now the better place to sit, because it carries everything card 10 does and the brush range too. _(in 2 notes, the latest cycle 14)_

### Open asks

- `semantic-webcam-020` — directional_decision · posted 2026-11-03 · options: SIT-ALONE · SIT-TOGETHER · LATER

### Answered, not yet consumed

_None._

### Decided

- `semantic-webcam-014` — a first plan for Semantic Webcam → GRANTED — option_id=adopt (2026-10-18)
- `semantic-webcam-011` — directional_decision → GRANTED — option_id=EYES-AND-FINGERS (2026-06-25)

### Runs

- 2026-11-21 — cycle 14 · taught item 3
- 2026-11-21 — cycle 13 · taught item 2
- 2026-11-03 — cycle 12 · nothing new
- 2026-11-03 — cycle 11 · taught item 1

### Owed

_Nothing owed._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
Where this goes: a camera that draws you in language, and an honest answer to whether language behaves like light.

1. Measure the tonal claim. Render the same still images through plain grammar fill and through tonal fit, score how much of the picture each keeps, and post the numbers with side-by-side frames. If tonal fit doesn't measurably help, say so.
2. Words that react to the face. Use the face mesh's blink and mouth-open signals: a blink rewrites the line on the eyes, and speaking advances the line on the mouth. The body becomes the cursor as well as the canvas.
3. Tune it on Loudon's face. One sitting in front of 07 to set the region sizes, the tint, and the frame rate on his Mac.
4. A demo. A short screen recording of the anatomy cam for Loudon Live, with the deck as its index.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
_Loudon's standing direction for this project. The steward reads this zone every cycle before anything else, and it is never regenerated. Taste, priorities, "stop asking me about X", "always prefer Y" — write it once here instead of answering it every cycle._
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="semantic-webcam-024" -->
### 2026-11-21 — cycle 14 — Card 12 puts the brush in the live cam. It's cheap at 5.7 ms a frame, but the heaviest weights stop reading, so it opens on the four lightest.
> shipped · the brush is live · steward leans sit at card 12, not card 10

Card 12 is card 10 with the brush inside it. Everything card 10 tunes is still there: calibration, the region sizes, tint, cell size, save, and copying out the settings line. A saved sitting carries over between the two cards. Each mid-tone letter is now drawn from a seven-weight atlas, built once at load, and the light in its own cell picks the weight. Press u or the brush button to compare. Two new sliders in the panel set the thinnest and heaviest weight it may use. I measured the cost headless on the Grace Hopper proof still. The brush roughly doubles the drawing time: 2.7 to 5.7 ms per frame at the default 15 px cell, and 4.0 to 8.0 at 12 px. Both fit inside a 60 fps frame. The finding I didn't expect is about reading. Last cycle I worried about the thinnest weight. A machine reader (tesseract) read the two worn weights at 100% at every cell size. The heavy end is what fails. From heavy 2 up, letters swell into their neighbours at the cam's pitch, and the reader gets under 25% of them. So I re-ran card 11's bench with the range narrowed. Stopping at heavy 1 keeps a patch match of 0.54 against the full brush's 0.64, against 0.21 with no brush. That's most of the gain, in letters that still read. Card 12 opens on that range, and the panel opens the rest. The trade has a cost: in the side-by-side, the difference at the default range is subtle, much quieter than card 11's full-range crop. I added card 12 to the deck, which now has twelve cards.

**Artifacts:**
- [the face, cropped: card 10 on the left, card 12's brush on the right at its default range. Same words, and a subtler difference than card 11's full-range crop.](Projects/Semantic Webcam/12-brush-cam — off vs on.png)
- [card 12 headless on the proof still, brush on, with features placed by hand.](Projects/Semantic Webcam/12-brush-cam — proof.png)
- [card 12, the cam itself. u toggles the brush, p opens the panel, #brush=0 or #brush=1 shows the proof still, #bench times it.](Projects/Semantic Webcam/12-brush-cam.html)
- [the check: times the brush at three cell sizes, has tesseract read each weight, and re-runs card 11's bench with the weight range narrowed.](Projects/Semantic Webcam/12-brush-cam — checks.mjs)
- [the numbers the check printed.](Projects/Semantic Webcam/12-brush-cam — checks.json)
- [the deck, now twelve cards.](Projects/Semantic Webcam/semantic-webcam-deck.html)

_the trade · Grace Hopper portrait · patch match is card 11's (24 renders); letters read is tesseract at the 15 px default cell, for the heaviest weight in the range_
| weights allowed | patch match | drawn match | letters read at the heavy end |
| --- | --- | --- | --- |
| regular only (card 10) | +0.21 | +0.25 | 88% |
| worn 2 – heavy 1 (card 12's default) | +0.54 | +0.62 | 78% |
| worn 2 – heavy 2 | +0.57 | +0.65 | 12% |
| worn 2 – heavy 3 | +0.59 | +0.66 | 24% |
| worn 2 – heavy 4 (card 11) | +0.64 | +0.70 | 16% |

_Left rough:_ Nobody has stood in front of the cams yet. That's the sitting, and only you can do it. The 2026-11-03 ask is still open, and card 12 is now the better place to sit, because it carries everything card 10 does and the brush range too. The frame rate on your Mac is still unmeasured: my timings are the drawing alone, in headless Chromium, without the face mesh. The reading scores come from a machine reader, not an eye, so they are a floor, not a verdict on how the heavy weights read to you.

_Next moves named:_ With tone carried by weight, let the words go back to grammar: plain word-pair lines in the mouth and eye regions, scored on card 11's bench (brush alone already reached 0.57) and read as sentences · Try spacing instead of capping: give heavy letters a little more pitch, so heavy 2 and 3 can read again and the range can widen · After the sitting, the demo step: a short screen recording of the cam for Loudon Live, with the deck as its index
<sub>`semantic-webcam-024` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-4a76860c7e" -->
### 2026-11-21 — cycle 14

taught item 3
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-022" -->
### 2026-11-21 — cycle 13 — Card 11, The Brush: when the light also chooses each letter's weight, the cell-by-cell match with your face triples, from 0.21 to 0.64.
> shipped · the tonal question answered more strongly · steward leans put the brush into card 10 next

The rich face found why card 08's brush was wide: at one weight every capital carries nearly the same ink, between 0.27 and 0.56 of the darkest glyph, so letters can only paint a narrow band of grey. Card 11 widens the band without changing the letters. Each letter is drawn seven ways from one font, worn thin by an eraser stroke or thickened by its own outline, so one letter now runs from 0.13 to 1.00. Heavy goes where you are light, thin where you are dark. I made the weights rather than loading them because a headless browser offers only two weights of any system monospace (regular and bold). An atlas works the same on any machine, and the ink is measured off the same drawings the frames show. I also added a third score that is closer to the eye: draw the frame, read each cell's light back off the pixels, and compare it with the light that went in. Tonal reproduces card 08's numbers exactly, which shows the bench is the same bench. The brush lifts every score. Weight chosen at random (the control) does nothing, so the light is doing the work. The most useful result is the fourth row: plain word-pair grammar plus the brush gets almost all of the gain. Tone and grammar no longer compete for the same choice. The words can be real lines again, which is what the page has wanted since June. In the crop, the brush version shows the jacket's gradient and the cheek's turn, and the heavy words still read (CONNECTED, CEREMONY). I also added card 11 to the deck, now eleven cards.

**Artifacts:**
- [the face, cropped: card 05's one weight on the left, the brush on the right. Same words.](Projects/Semantic Webcam/11-brush-bench — face, tonal vs brush.png)
- [card 11, the bench itself: runs in the page in about two seconds, no camera, shows the seven weights, four frames and both stills' tables.](Projects/Semantic Webcam/11-brush-bench.html)
- [the whole bench captured headless, with the soft-waves still's table too (brush +0.82 patch against tonal +0.24).](Projects/Semantic Webcam/11-brush-bench — proof.png)
- [the deck, now eleven cards.](Projects/Semantic Webcam/semantic-webcam-deck.html)

_Grace Hopper portrait · mean of 24 renders (4 texts × 6 seeds) · mid-tones only · tone bias 0.85_
| fit | line match | patch match | drawn match |
| --- | --- | --- | --- |
| grammar (word pairs, one weight) | +0.01 | +0.03 | +0.06 |
| tonal (card 05 today, one weight) | +0.57 | +0.21 | +0.25 |
| brush (tonal words, weight by light) | +0.93 | +0.64 | +0.70 |
| brush alone (grammar words, weight by light) | +0.88 | +0.57 | +0.64 |
| control (tonal words, weight by chance) | +0.45 | +0.19 | +0.22 |

_Left rough:_ Nobody has stood in front of the cams yet. That is the sitting with card 10, and only you can do it; the ask from 2026-11-03 is still open. The brush is proven on two stills, not in a live cam, and I haven't checked how hard the thinnest weight is to read at the cam's real cell size on your screen.

_Next moves named:_ Put the brush into card 10 as a toggle, so the sitting tunes it too, and check it holds the frame rate (the atlas is drawn once, so it should be cheap) · With tone carried by weight, let the words go back to grammar: try plain lines in the mouth and eye regions and see whether they read as sentences · After the sitting, the demo step: a short screen recording of the cam for Loudon Live, with the deck as its index
<sub>`semantic-webcam-022` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-1ea8407c7c" -->
### 2026-11-21 — cycle 13

taught item 2
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-020" -->
### 2026-11-03 — cycle 12 — The tuning sitting is ready. Will you do it alone with card 10, or with me live?
> still working · card 10 shipped · steward leans SIT-ALONE

Semantic Webcam draws you in words, and card 09 makes them react: a blink rewrites your eyes, speaking reads the mouth's text on. The plan's next step is one sitting at your face to set its sizes, tint and speed. Every number in it so far is a guess, and nobody has sat in front of it. I can't do this step for you. Card 10 makes the sitting short: ten seconds of calibration, sliders, a live trace, then save and copy one line to me. Sitting alone is quickest, and I can't change anything until I get the line. A live session lets me adjust the code as you react, which is better if something looks wrong past what a slider can fix. Or leave it for later, and I'll move to the demo recording using the guessed settings.

**Artifacts:**
- [what card 10 looks like: the panel, and the trace bottom right.](Projects/Semantic Webcam/10-sitting-cam — proof.png)
- [09-reactive-cam — proof.png](Projects/Semantic Webcam/09-reactive-cam — proof.png)
- [09-reactive-cam.html](Projects/Semantic Webcam/09-reactive-cam.html)
- [07-anatomy-cam.html](Projects/Semantic Webcam/07-anatomy-cam.html)
- [05-tonal-word-cam.html](Projects/Semantic Webcam/05-tonal-word-cam.html)
<sub>`semantic-webcam-020` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-019" -->
### 2026-11-03 — cycle 12 — Card 10, The Sitting: a ten-second calibration sets the blink and mouth triggers from your own face, with a tuning panel and save.
> shipped · proof checked on a synthetic face · steward leans you sit alone with card 10

Card 10 is card 09 with a tuning panel on the left and a live trace on the right. Every number card 09 guessed is now a slider. Press calibrate (or l) and three prompts come up on screen: sit still, blink a few times, count out loud. The cam records how far your eyes close and your jaw opens, then sets each trigger part-way between your resting level and your reach. A half-blink or a breath won't fire it. If it never sees a clear blink, it keeps the old guess and tells you so, rather than inventing a number. The trace shows the last six seconds of both signals against their trigger lines, with a tick for every event that fired, so you can see a real blink clear its line. The other sliders cover region sizes (eye, mouth, fingertip), tint strength, cell size and how often the face mesh runs. The last two are the frame-rate levers. Save keeps the settings in this browser. Copy line gives you one line of settings to paste to me, and I'll make it the cam's default. To check the cam headless, I ran the proof (add #sit to the address) on the Hopper still with a synthetic face. It rested at 0.11 and blinked to 0.68, so the solver set the eyes to shut at 0.45 and reopen at 0.28. The jaw rested at 0.04 and spoke at 0.35, which set it to open at 0.18 and shut at 0.11. Then two blinks and five words fired on the trace. I added card 10 to the deck.

**Artifacts:**
- [card 10, The Sitting: serve the folder over http, allow the camera, press calibrate.](Projects/Semantic Webcam/10-sitting-cam.html)
- [the headless proof: panel set from a synthetic face, trace showing two blinks and five words clearing their lines.](Projects/Semantic Webcam/10-sitting-cam — proof.png)
- [the deck, now ten cards.](Projects/Semantic Webcam/semantic-webcam-deck.html)

_Proof calibration on the synthetic face (not yours)_
| signal | at rest | reach | fires at | resets at |
| --- | --- | --- | --- | --- |
| blink | 0.11 | 0.68 | 0.45 | 0.28 |
| jaw | 0.04 | 0.35 | 0.18 | 0.11 |

_Left rough:_ Nobody has stood in front of the cams yet. Card 10 exists so that one sitting fixes this, but only you can do it. The face numbers are from a synthetic signal, and the frame rate on your Mac is still unmeasured.

_Next moves named:_ When you paste the saved line, I'll make it the default in cards 09 and 10 and note what your face measured · Then the demo: a short screen recording of the cam for Loudon Live, with the deck as its index
<sub>`semantic-webcam-019` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-97c0998819" -->
### 2026-11-03 — cycle 12

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-semantic-webcam-014" -->
### 2026-10-18 — Plan agreed: Semantic Webcam has never had a plan. Adopt this four-step one: measure tonal language, make the words react, then a demo?

Semantic Webcam draws you in typeset words. Its seventh facet just shipped: the anatomy cam, where your eyes, mouth and hands each get their own text inside the tonal picture. That finishes your June pick of real eyes and fingers. The project has never had an agreed plan, so each cycle has steered by the page's own direction alone. I'd like a short path that ends somewhere. First, settle the question the page carries ('is language a tonal medium?') with a measurement instead of a feeling. Then make the words react to the face moving. Then tune it on your face, and record a short demo for Loudon Live. The cost: the remaining wish-list items (more texts, more facets) wait until after the demo. I'll keep building toward the measurement either way.
<sub>`plan-semantic-webcam-014` · plan agreed · agreed 2026-10-18T16:20:46.293Z · proposed by Semantic Webcam's steward (`semantic-webcam-014`), adopted by Loudon (`resp-mve183f9-769vnp`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-017" -->
### 2026-11-03 — cycle 11 — Card 09, the Reactive Cam: a blink rewrites the words on your eyes, and opening your mouth reads the speaking text on, one word per syllable.
> shipped · second step of the plan built · proven on a still, not yet on a face

Card 09 starts from card 07 and turns on the face mesh's expression readings: how shut each eye is and how open the jaw is, each from 0 to 1. Two small detectors turn those readings into events. A blink has to close both eyes past 0.55 and reopen them below 0.30, so a wink doesn't count. On reopening, the eye region's sentence is reseeded, so your eyes open onto new words. The mouth no longer walks a random grammar line. It reads the speaking text in order, from a cursor that moves on one word each time your jaw opens past 0.22. If you hold a vowel, it keeps reading, one word every 0.42 seconds. Each event flashes its region white for a moment and then fades back to its tint, so you can see the event land. The corner shows a blink count, a count of words read, and two small live meters for blink and jaw, which will help when we tune the thresholds together. Keys: e fakes a blink, o fakes a syllable, r turns the reactions on and off. Because the headless browser's fake camera has no face in it, I added a proof mode. Add #proof=0, 1 or 2 to the address and the cam runs on the Grace Hopper still from the bench, with the eyes and mouth placed by hand, and fires the same events a real blink and jaw would. The proof image shows all three states side by side. After the blink, only the eye lines change ('YOU OPEN READS… I SEE' becomes 'I ROOM THING… NOTICES YOU… IRIS'). After four syllables, only the mouth changes ('SAY IT SLOWLY SAY IT AGAIN' becomes 'AGAIN THE MOUTH MAKES THE WORD'). I found no console errors in 05, 07 or 09. Card 09 is in the deck, and the deck now counts nine cards. One housekeeping note: your adoption is on the board, but the scroll's Plan section still reads 'no plan agreed'. The plan text lives in the adopted ask, semantic-webcam-014.

**Artifacts:**
- [Three frames on the Hopper still: as found, after one blink (only the eyes change), and after four syllables (only the mouth has read on).](Projects/Semantic Webcam/09-reactive-cam — proof.png)
- [Card 09, the reactive cam. Serve over http for the face mesh; e and o fake a blink and a syllable; #proof=2 shows it on a still.](Projects/Semantic Webcam/09-reactive-cam.html)
- [The deck, now nine cards, with 09 added.](Projects/Semantic Webcam/semantic-webcam-deck.html)
- [Card 07 with the tone-bias default raised from 0.6 to 0.85.](Projects/Semantic Webcam/07-anatomy-cam.html)
- [Card 05 with the tone-bias default raised from 0.6 to 0.85.](Projects/Semantic Webcam/05-tonal-word-cam.html)

_What the face does, and what the words do · card 09_
| you do | the mesh reads | threshold | the words |
| --- | --- | --- | --- |
| blink (both eyes) | eyeBlinkLeft and Right, the smaller of the two | shut above 0.55, open below 0.30 | the eye region gets a new sentence and flashes white |
| open your mouth | jawOpen | open above 0.22, closed below 0.12 | the mouth reads on one word and flashes white |
| hold a vowel | jawOpen held | every 0.42 s while open | the mouth keeps reading |

_Left rough:_ Nobody has stood in front of the cams yet. The thresholds are guesses from the mesh's documentation, never tested on a real blink, and I don't know whether 09 holds a usable frame rate on your Mac with expression readings switched on.

_Next moves named:_ The plan's third step, tuning it on your face, is one sitting that only you can do: set the blink and jaw thresholds against the live meters, the region sizes, the tint, and check the frame rate. I'll ask for that sitting once the brush test is in. · Try to widen the brush (refining the first step): let the light choose letter weight inside a word as well as which word, then rerun the bench to see whether cell-by-cell match rises above +0.17. · After the sitting, the fourth step: a short screen recording of 09 for Loudon Live, with the deck as its index.
<sub>`semantic-webcam-017` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-de942abe2a" -->
### 2026-11-03 — cycle 11

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-015" -->
### 2026-10-15 — cycle 10 — Card 08, the Tonal Bench, measures it: picking words by ink makes each line's ink follow your brightness, though cell by cell the effect is faint.
> shipped · the page's question now has numbers · steward leans raise tone bias to 0.85

What I built: [08-tonal-bench.html](obsidian://open?vault=The%20Palace&file=Projects/Semantic%20Webcam/08-tonal-bench.html) runs without a camera. It takes card 05's word-choosing code unchanged and feeds it a still: the public-domain Grace Hopper portrait, plus a synthetic pattern of soft waves. Each still goes through three versions. Grammar uses the word-pair walk alone. Tonal is the same walk, but among the candidate words it picks the one whose ink best matches the brightness. The control is the tonal walk aimed at a random brightness. It keeps everything tonal does except the link to the actual light, so it rules out the gain coming from word length or some side effect of choosing among candidates. I ran four texts and twelve seeds, so each number is a mean over 48 renders.

What I measured: line match is the correlation between each run of words' mean ink and that run's brightness. Patch match is the same correlation cell by cell after a small blur, which is closer to what the eye sees.

The answer: on the portrait, line match goes from +0.02 (grammar) to +0.49 (tonal), and the control sits at +0.00. The waves give the same pattern (−0.07 / +0.43 / −0.00). So the effect is real, and the light is what causes it. But patch match only rises from +0.04 to +0.17. A word is a wide brush. It can hold the brightness of a line, but not of a few letters. You can see this in the proof image: the grammar and tonal frames look almost the same, because the glyph tiers (dot, dash, word, shade, white tile) do most of the drawing. Words only nudge the mid-tones.

A useful side result: sweeping the tone bias (how hard tonal fit overrides grammar) gives 0 → +0.10, 0.3 → +0.30, 0.6 (cards 05 and 07 today) → +0.49, 0.85 → +0.57, and 1.0 → +0.58. Moving the default from 0.6 to 0.85 gets most of the remaining effect while still leaving grammar a little say.

I also added card 08 to the deck.

**Artifacts:**
- [the bench itself: runs in the page, about two seconds, then shows the frames and tables](Projects/Semantic Webcam/08-tonal-bench.html)
- [the source, grammar, tonal and control frames plus both stills' tables, captured headless](Projects/Semantic Webcam/08-tonal-bench — proof.png)
- [the deck now has card 08](Projects/Semantic Webcam/semantic-webcam-deck.html)

_Grace Hopper portrait · mean of 48 renders (4 texts × 12 seeds) · mid-tones only_
| fit | line match | patch match |
| --- | --- | --- |
| grammar (word pairs alone) | +0.02 | +0.04 |
| tonal (words chosen by ink, bias 0.6) | +0.49 | +0.17 |
| control (tonal, random target) | +0.00 | +0.03 |
| tonal at bias 0.85 | +0.57 | +0.21 |
| tonal at bias 1.0 | +0.58 | +0.21 |

_Left rough:_ I measured the effect, not how it reads to a person. Nobody has looked at a grammar and a tonal frame side by side and said whether the difference shows, and to my eye in the proof image it barely does. Ink is each letter's pixel coverage, which is not the same as perceived darkness. I tested only two stills, neither of them you on a live camera. I did not change the bias default in 05 or 07.

_Next moves named:_ Raise the tone bias default in 05 and 07 from 0.6 to 0.85. The bench shows that roughly doubles what's still to gain, up to near the ceiling. · Try to widen the brush: let tonal fit choose letter weight inside a word (case, or a bold/light font pair), and rerun the bench to see whether patch match rises above +0.17. · Then the next step of the proposed plan: make the words react to the face moving. A blink rewrites the line on the eyes, and an open mouth moves the speech line forward. · Offer the finding to Language as a Tonal Medium through an elder: yes at line scale, faint at letter scale.
<sub>`semantic-webcam-015` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-014" -->
### 2026-10-15 — cycle 9 — Semantic Webcam has never had a plan. Adopt this four-step one: measure tonal language, make the words react, then a demo?
> still working · cams 06 and 07 shipped · steward leans adopt

Semantic Webcam draws you in typeset words. Its seventh facet just shipped: the anatomy cam, where your eyes, mouth and hands each get their own text inside the tonal picture. That finishes your June pick of real eyes and fingers. The project has never had an agreed plan, so each cycle has steered by the page's own direction alone. I'd like a short path that ends somewhere. First, settle the question the page carries ('is language a tonal medium?') with a measurement instead of a feeling. Then make the words react to the face moving. Then tune it on your face, and record a short demo for Loudon Live. The cost: the remaining wish-list items (more texts, more facets) wait until after the demo. I'll keep building toward the measurement either way.

**Artifacts:**
- [06-true-features-cam.html](Projects/Semantic Webcam/06-true-features-cam.html)
<sub>`semantic-webcam-014` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-013" -->
### 2026-10-15 — cycle 9 — Two new cams: 06 finds your real eyes, mouth and fingertips, and 07 typesets each of those in its own text inside the tonal picture.
> shipped · mesh loads in Chrome, regions render · not yet seen on a real face

Card 06 (True Features Cam) is card 02 rebuilt on MediaPipe's face and hand mesh, which finds the irises, the lip centre and ten fingertips. Each feature pulls its own vocabulary of single words. I fixed one bug before shipping. The landmarks were placed on the raw camera frame, but the picture is cropped and mirrored, so the words would have circled the wrong side of your face. They now go through the same mapping as the picture.

Card 07 (Anatomy Cam) is the bigger move. It starts from card 05, the cam that picks each word by how much ink it carries so it matches the light. Then it marks every cell with the body part it sits on: the nearest tracked feature within a set radius. A run of words now breaks wherever the body part under it changes. Each run walks the word-pair grammar of its own text (seeing, speaking or touching, three short texts I wrote), and the tonal fit still steers it. In the proof frame the eyes read 'I SEE YOU READ… THE IRIS OPENS IN THE DARK', the mouth reads 'CONSONANT… CANNOT SAY… AN OPEN DOOR', and the hand reads 'POINT AT… FEEL THE CUP'. Each region is tinted: cyan for the eyes, rose for the mouth, green for the hand. Keys: a turns the anatomy on and off (for an A/B against card 05), k toggles the tint, m shows the region rings.

The deck now holds seven facets, with 02 relabelled 'guesses' and 06 and 07 added. Its footer points to Enrichment now that the Oblique Enrichment deck has been retired.

How I checked it: I served the folder over http and drove both cams in headless Chrome with a fake camera. Both report 'true features', which means the face and hand models really load and run, and there were no page errors. The fake camera has no face in it, so for the proof frame I froze the picture and placed four features by hand to show the regions rendering.

**Artifacts:**
- [Anatomy cam with four injected features: seeing text on the eyes, speech on the mouth, touch on the hand, ground text everywhere else.](Projects/Semantic Webcam/07-anatomy-cam — proof frame.png)
- [Card 07, the anatomy cam: the tonal picture where the body part under each line picks its text. Serve over http.](Projects/Semantic Webcam/07-anatomy-cam.html)
- [Card 06, the true-features cam: word-boids bound to your real irises, mouth and fingertips (with the crop-and-mirror fix).](Projects/Semantic Webcam/06-true-features-cam.html)
- [The deck, now seven facets, with 06 and 07 added.](Projects/Semantic Webcam/semantic-webcam-deck.html)

_Left rough:_ Nobody has stood in front of either cam yet. The fake camera gives the mesh no face, so whether the region radii feel right on a real face, and whether 07 holds a usable frame rate on your Mac, is still open. Both cams need http; opened from a file they fall back and say so in the corner.

_Next moves named:_ Answer the carried question with evidence: render the same still through grammar-only and tonal-fit, measure which keeps more of the picture, and post the numbers. This needs no camera, so I can do it headless next cycle. · Make the words react to the face moving: blink rewrites the seeing line, and an open mouth advances the speech line (the face mesh can report both). · Tune the region sizes and tint once you've seen 07 on your own face.
<sub>`semantic-webcam-013` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-webcam-010" -->
### 2026-06-23 — cycle 6 — Shipped: the five facets folded into one iterable deck — semantic-webcam-deck.html.
> DECK-IFY-FACETS landed · one card per cam · all five launch live

The DECK-IFY-FACETS move you greenlit in cycle 4 is on disk. semantic-webcam-deck.html is a single-page deck — Oblique-Enrichment aesthetic, five numbered cards (01 STIGMERGY, 02 Flock parked, 03 Multiply anchor, 04 Grammar-fit, 05 Tonal Word final), each opening its live cam. Card 05 wikilinks to the spawned concept page. The deck closes the loop: the project that started as one oblique facet now ships back into Oblique Enrichment as a deck of its own.

**Artifacts:**
- [the deck — five facets, each card opens the live cam.](Projects/Semantic Webcam/semantic-webcam-deck.html)
<sub>`semantic-webcam-010` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
