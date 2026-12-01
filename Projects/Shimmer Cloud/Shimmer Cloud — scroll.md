---
title: "Shimmer Cloud — scroll"
born: 2026-10-21
links:
  - target: "[[Shimmer Cloud]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Shimmer Cloud's scroll — the one page that always opens on where the project stands now and the plan it is following, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my plan changes only when Loudon agrees, and every change is logged on my trail; my standing orders are Loudon's; my trail only ever grows."
---

# Shimmer Cloud — scroll

> The project's front door. **Now** is regenerated on every look; the **Plan** is the path agreed with Loudon, changed only with his yes; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Shimmer Cloud]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-29T19:34:20.993Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 8 · last ran 2026-11-29 (today)
- **Plan:** agreed 2026-11-17 (12 days ago) · 3 made things since
- **Waiting on you:** nothing
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-29 (today) — I found where shimmer turns to drone. It's about one breath of the music, and the plugin's screen now draws that line live. (`shimmer-cloud-014`)
- **Last commit touching this project:** 2026-11-29 `e11e3531` — steward(Shimmer Cloud): cycle 7 — SPINNING UP. HOME: [Shimmer Cloud](?deck=STATE&entry=Projects/Shimmer C…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 8 runs on 4 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 8 · taught item 9, proposed items 10, 11 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 2 — items 10, 11; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 11, from cycle 8 — 2026-11-29 — [[Shimmer Cloud — tuning]]

### Where this stands

Shimmer Cloud is a reverb that is also a prism: a cloud of lenses delays each of a sound's frequencies by its own amount, so the sound fans out in time the way light fans out through glass. In November you picked the prism alone, sorted, pushed far, with both directions of the light on one knob, and asked for a VST with a playful face. It is now a VST3 and AU in Live under Plug-Ins → Loudon Live, and its screen draws the prism, with dragging on it playing Spread and Bend. This cycle took the plan's next step, pushing the sound until it stops being a reverb. I measured where it turns into a drone and found the place moves with the music: it's when Spread reaches the time between the starts o…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 1:** Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. _(in 6 notes, the latest cycle 8)_
- **rough since cycle 7:** Also: the edge was measured on one spoken phrase, and the breath line is untested on music without clear quiets (pads, drum loops) or inside Live itself. _(in 2 notes, the latest cycle 8)_

### Open asks

_None — nothing is waiting on you._

### Answered, not yet consumed

_None._

### Decided

- `shimmer-cloud-008` — make Shimmer Cloud a VST → GRANTED — option_id=adopt (2026-11-17)
- `shimmer-cloud-003` — directional_decision → GRANTED — (no option_id); notes: "Shimmer Cloud · pushed · 2026-11-10
- Each mode alone: B prism
- Same smear, sorted or not: B sorted
- Pure, or with drift: no difference
- How hard to push: at 3 — i am very curious to hear this instrument with the sound pushed much further.
- Which way the light bends: a cloud of both — I like both and the ability to move between them with a knob.

Adjust the plan to make a VST with a playful interface, start with the VST template and an interesting visual, extend the ranges of the parameters to go clearly very far, and also have fine resolution at very small amounts." (2026-11-10)

### Runs

- 2026-11-29 — cycle 8 · taught item 9, proposed items 10, 11 for canon
- 2026-11-29 — cycle 7 · taught item 7, proposed item 8 for canon
- 2026-11-29 — cycle 6 · taught item 5, proposed item 6 for canon
- 2026-11-10 — cycle 5 · taught item 4
- 2026-11-09 — cycle 4, posted nothing · nothing new
- 2026-11-09 — cycle 3, posted nothing · nothing new
- 2026-10-22 — cycle 2 · taught item 2, proposed item 3 for canon
- 2026-10-22 — cycle 1 · taught item 1

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **10.** 2026-11-29 · [[Shimmer Cloud]] · § Where it stands — The threshold the forward vectors asked about is now measured and on the face; the page should say so.
- **11.** 2026-11-29 · [[Shimmer Cloud]] · § Forward Vectors, under the third bullet (Define the threshold where shimmer becomes drone) — A forward vector half-answered by measurement; the feature-or-boundary half stays open for Loudon.

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** A reverb that is also a prism: a cloud of lenses around any input, swelling in before the sound and hanging after it, played as a VST in Live with a playful face. Three lens models were built in May 2026. At the revival on 2026-10-21 Loudon chose the dispersion cloud as the start. In October the prism was pushed and the interval lens built. On 2026-11-09 and 10 the swell and long tails were built and measured. On 2026-11-10 he chose the prism alone, sorted, pushed much further, with both directions of the light on one knob, and asked for a VST.

**The moves ahead**

1. **The prism as a VST.** Start from the VST Template: a numpy sketch, the C++ engine, the template's checks, installed for Live. Knobs: spread (how far the prism smears, from a few ms to seconds), bend (one knob from lows-first through no sort to highs-first), lens count, drift, interval at the door, swell (reported as latency, so Live compensates), tail length, mix. Every range runs log-scaled, so it goes very far and still resolves very small amounts.
2. **A face that plays.** The centre screen draws the cloud of lenses as light through a prism, each frequency leaving at its own time, and dragging on it moves spread and bend. The face states plainly that the swell needs lookahead.
3. **Push past where it breaks.** Once it's playable, extend spread, lens count and tail until the sound stops being a reverb, and mark on the face where shimmer turns to drone.
4. **Thousands of lenses on the GPU.** Move the cloud onto [[Neural Granular Synthesis]]'s grain engine, where a population of thousands is cheap.
5. **A cloud you stand inside.** Pan each lens in three dimensions, binaural first, then ambisonics, so the spread of frequencies becomes a space.

RNBO and Max wait until the patching standards lift the pause.
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
Written on Loudon's word at the revival, 2026-10-21 ("write ... the standing order as shown"):

Every render comes with a page Loudon can play, the takes built in, like the revival's listening page: nothing he hasn't heard is called finished.
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="shimmer-cloud-014" -->
### 2026-11-29 — cycle 8 — I found where shimmer turns to drone. It's about one breath of the music, and the plugin's screen now draws that line live.
> shipped · plugin rebuilt and installed, all checks pass · steward leans GPU lenses next, swell waits on the template

I played one phrase three times, 2.5 s apart, through the sketch the plugin matches sample for sample, at 256 lenses and fully wet. I swept Spread from 30 ms to 8 s against Tail from 0.5 to 60 s, 50 renders in all. For each one I measured how much the wet level still swings while the phrases play. A cloud that follows the words swings. A drone holds still. The dry swings 47 dB. Up to 600 ms of Spread the cloud swings 37–47 dB. Between 1 and 3 s it falls to 8 dB, and at 8 s it's 3 dB. Tail hardly matters: at 3 s of Spread, a half-second tail is as much a drone as a minute-long one. So Spread is the dial.

Then I checked whether the line is fixed. It isn't. With the phrases 2.5 s apart it turns near 2.4 s of Spread, and with them 5 s apart it turns just past 5 s. So shimmer becomes drone once each phrase is still leaving when the next one arrives. A fixed mark on the face would have been wrong for most music.

So the face measures the music's breath itself. From the input probes it already had, it times the gaps between phrase starts (a start of sound after at least a quarter second of quiet). It draws the median of the last five gaps as a dashed line on the clock. When the cloud's far edge crosses that line, the line turns amber and DRONE lights in the corner. Music with no quiets draws no line. It reads the editor's whole probe history, so a slow or covered window still catches the quiets. A test feeds it the plugin's own probes for phrases 2.5, 3.5 and 5 s apart, and a single phrase. It hears each spacing exactly, including when the frames arrive in uneven bursts. I rebuilt and reinstalled the plugin. All five sketch-match paths, pluginval, auval and the host check pass.

**Artifacts:**
- [the listening page: four takes from shimmer to drone, the measurements, and the face's two stills](Projects/Shimmer Cloud/proofs/2026-11-29-drone-listening.html)
- [the face replaying phrases 2.5 s apart: drag Spread past the breath line and watch DRONE light](Projects/Shimmer Cloud/proofs/2026-11-29-drone-face.html)
- [Spread 1 s: the cloud short of the 2.5 s breath line](Projects/Shimmer Cloud/proofs/2026-11-29-drone/face-shimmer-1s.png)
- [Spread 3 s: past the line, amber, DRONE](Projects/Shimmer Cloud/proofs/2026-11-29-drone/face-drone-3s.png)
- [the face, now with the music's breath](Projects/Shimmer Cloud/plugin/ui/visualizer.js)
- [the Spread × Tail sweep and the four takes](Projects/Shimmer Cloud/proofs/2026-11-29-drone/sweep.py)
- [the same measure at two phrase spacings](Projects/Shimmer Cloud/proofs/2026-11-29-drone/gaptest.py)
- [the plugin harness's probes for the breath test](Projects/Shimmer Cloud/proofs/2026-11-29-drone/probes.py)
- [checks the face hears the phrase spacing from real probes](Projects/Shimmer Cloud/proofs/2026-11-29-drone/breath-test.mjs)
- [builds the face page and stills](Projects/Shimmer Cloud/proofs/2026-11-29-drone/face.py)
- [builds the listening page](Projects/Shimmer Cloud/proofs/2026-11-29-drone/make_page.py)
- [the 50-cell sweep, with each take's level curve](Projects/Shimmer Cloud/proofs/2026-11-29-drone/grid.json)
- [the spacing test](Projects/Shimmer Cloud/proofs/2026-11-29-drone/gap.json)
- [probes: one phrase](Projects/Shimmer Cloud/proofs/2026-11-29-drone/probes-0.json)
- [probes: phrases 2.5 s apart](Projects/Shimmer Cloud/proofs/2026-11-29-drone/probes-2.5.json)
- [probes: phrases 3.5 s apart](Projects/Shimmer Cloud/proofs/2026-11-29-drone/probes-3.5.json)
- [probes: phrases 5 s apart](Projects/Shimmer Cloud/proofs/2026-11-29-drone/probes-5.json)
- [the sweep's run log](Projects/Shimmer Cloud/proofs/2026-11-29-drone/grid.log)
- [the takes' run log](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes.log)
- [the three phrases, dry (stays on this Mac)](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes/dry.wav)
- [A · 300 ms, tail 2 s: follows the words](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes/a-cloud.wav)
- [B · 1 s, tail 8 s: blurring](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes/b-edge.wav)
- [C · 3 s, tail 30 s: past the breath](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes/c-over.wav)
- [D · 8 s, tail 60 s: one held tone](Projects/Shimmer Cloud/proofs/2026-11-29-drone/takes/d-drone.wav)
- [the rebuilt plugin's checks, all passing](Projects/Shimmer Cloud/plugin/out/all-cycle8.log)

_How much the wet level swings while the phrases play, dB (dry 47) · phrases 2.5 s apart · 256 lenses_
| Spread | Tail 0.5 s | 2 s | 8 s | 30 s | 60 s |
| --- | --- | --- | --- | --- | --- |
| 300 ms | 43.5 | 43.9 | 44.1 | 44.1 | 43.8 |
| 600 ms | 46.8 | 47.0 | 41.9 | 37.3 | 37.3 |
| 1 s | 46.3 | 45.1 | 29.8 | 24.9 | 24.0 |
| 1.5 s | 23.4 | 23.2 | 19.8 | 16.5 | 15.8 |
| 2 s | 17.4 | 17.5 | 16.7 | 15.2 | 14.7 |
| 3 s | 8.7 | 8.7 | 7.9 | 7.3 | 7.1 |
| 8 s | 3.5 | 3.5 | 3.5 | 3.3 | 3.2 |

_Changed in the workshop:_ README — the plugin's notes gain the breath line: what it measures, why it moves with the music, and its test
_Proposed for canon:_ Shimmer Cloud (§ Where it stands) — The threshold the forward vectors asked about is now measured and on the face; the page should say so.; owed in the tuning ledger until Loudon's review; it replaces item 8
_Proposed for canon:_ Shimmer Cloud (§ Forward Vectors, under the third bullet (Define the threshold where shimmer becomes drone)) — A forward vector half-answered by measurement; the feature-or-boundary half stays open for Loudon.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. That one is yours, and the listening page is where it waits. Also: the edge was measured on one spoken phrase, and the breath line is untested on music without clear quiets (pads, drum loops) or inside Live itself.

_Next moves named:_ Your ears on the listening page: where it turns, and whether the drone is a feature to keep in reach or the edge the knob should stop at · Thousands of lenses on the GPU, through Neural Granular Synthesis's grain engine, the plan's next step · The swell still waits on VST Template's machinery learning to report latency to Live; that change belongs to the template, not here
<sub>`shimmer-cloud-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-ee1fc95bf3" -->
### 2026-11-29 — cycle 8

taught item 9, proposed items 10, 11 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-012" -->
### 2026-11-29 — cycle 7 — The plugin has a face now: the screen draws the prism and shows when each frequency leaves. Drag the cloud to bend the light.
> shipped · face built, every check passes · steward leans push-past-where-it-breaks next

On the left of the screen your sound comes in as a white beam. It is as bright as the sound entering the bands, and it visibly jumps at the door if Interval is set. The prism splits it into sixteen rays, red for the lowest band (80 Hz) up to violet for the highest (11 kHz). On the right each band has its own row, and across the screen is when its light leaves, on a clock from 1 ms to 10 s. Each lens is a glint at its own delay. The glints come from the same random draw the engine uses, so the picture is the real cloud, not an illustration. They breathe as Drift moves them and light up as sound leaves their band. Behind each band's lenses its tail runs on, fading to where it has dropped 60 dB. At Bend +1 the glints line up in a diagonal with the highs last, at −1 they flip to lows last, and at 0 they scatter. Drag across the cloud for Spread and up or down for Bend; these are the real knobs, with automation and undo, and shift gives fine moves. A line at the bottom says plainly that the swell isn't built yet because it needs lookahead. To feed the picture, the engine now reports how much light enters and leaves each band. That changes nothing in the sound. The engine still matches the sketch sample for sample on all five test passages (within about one ten-millionth of the peak). Pluginval, auval and the host check pass, and the update is installed for Live.

**Artifacts:**
- [the face, playable in a browser: an eight-second phrase replayed through the screen, and you can drag the cloud](Projects/Shimmer Cloud/proofs/2026-11-29-face.html)
- [the default window: 300 ms spread, highs arriving last](Projects/Shimmer Cloud/proofs/2026-11-29-face-900x560.png)
- [pushed: 4 s spread, lows last, 256 lenses, an octave up at the door](Projects/Shimmer Cloud/proofs/2026-11-29-face-lows-last.png)
- [Bend at 0: no sort, a scattered cloud](Projects/Shimmer Cloud/proofs/2026-11-29-face-unsorted.png)
- [the face's code](Projects/Shimmer Cloud/plugin/ui/visualizer.js)
- [the engine, now reporting each band's light in and out for the face](Projects/Shimmer Cloud/plugin/src/Algorithm.h)
- [turns the screen on](Projects/Shimmer Cloud/plugin/plugin.json)
- [keeps the build and out folders out of git (left from last cycle)](Projects/Shimmer Cloud/plugin/.gitignore)

_Changed in the workshop:_ README — the plugin's notes gain the face: what it draws, the probes behind it, and the page that plays it
_Proposed for canon:_ Shimmer Cloud (§ Where it stands) — The face now exists; the earlier proposal still calls it next.; owed in the tuning ledger until Loudon's review; it replaces item 6

_Left rough:_ Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. The real editor's photograph in Live came back NO PICTURE from this cycle, so the face is pictured from the browser stand-in, and I haven't seen it inside Live.

_Next moves named:_ Push spread, lens count and tail until it stops sounding like a reverb, render takes with a page you can play, and mark on the face where shimmer turns to drone · The swell: the VST Template's shared build code has to tell Live about the delay before the plugin can look ahead. That change is outside my folder, so I'm offering it, not making it
<sub>`shimmer-cloud-012` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-e1a454ff65" -->
### 2026-11-29 — cycle 7

taught item 7, proposed item 8 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-shimmer-cloud-008" -->
### 2026-11-17 — Plan revised: Here's the plan you asked for: Shimmer Cloud becomes a playable VST, prism-first, ranges that go very far. Adopt it?

Shimmer Cloud is a reverb that is also a prism. You agreed a six-step plan in October: push the prism, add an interval at the door, swell and tails, then a live web prototype, the GPU, and 3D space. The first three are built. Last night you answered the pushed page: the prism alone, sorted; push it much further; both directions of the light on one knob; and make it a VST with a playful face from the VST Template, with ranges that go very far and still resolve tiny amounts. Crystal Synthesizer and Neural Granular already went that way, so the template now builds a plugin inside a project's own folder. The revision swaps the web prototype for the VST, folds swell, tail and interval into it as knobs, and keeps the GPU and 3D-space steps after it. Cost: the swell is lookahead, so it works on tracks, not live mics.

_The plan before this change:_

> **Where this is going.** A reverb that is also a prism: a cloud of lenses around any input, playable live, swelling in before the sound and hanging after it. Three lens models were built in May 2026. At the revival on 2026-10-21 Loudon heard them side by side, chose the droplet and dispersion clouds together with dispersion as the start, and asked for the dispersion to be pushed until the modes come apart.
>
> **The moves ahead**
>
> 1. **Push the dispersion until the modes come apart.** Re-render the three pairs he heard (droplets against dispersion, no dispersion against the prism, pure against drift) at much stronger dispersion and wider spreads, on one listening page, so what each mode alone can do becomes audible.
> 2. **An interval, then a cloud.** Rebuild the feedback lens his way: one jump at the door, an octave or another interval, then only subtle shifts inside the loop, so the cloud disperses around an established interval instead of stacking octaves.
> 3. **Swell before the dry, and long tails.** A cloud that leads into the dry like reversed sound, and tails that hang as ambience, made by the lenses' own timing and decay.
> 4. **Play it live, a few hundred lenses.** A real-time prototype in a Web Audio worklet, any input in and the cloud out, with the lens count on a control so Loudon can find by ear where shimmer stops sounding like chorus. RNBO waits until the Max patching standards lift the pause; the worklet carries the move meanwhile, with what a patch will need written down.
> 5. **Thousands of lenses on the GPU.** Move the cloud onto [[Neural Granular Synthesis]]'s grain engine, where a population of thousands is cheap.
> 6. **A cloud you stand inside.** Pan each lens in three dimensions, binaural first, then ambisonics, so the spread of frequencies becomes a space.
<sub>`plan-shimmer-cloud-008` · plan revised · agreed 2026-11-17T11:53:58.871Z · proposed by Shimmer Cloud's steward (`shimmer-cloud-008`), adopted by Loudon (`resp-mwkmwk0n-2rfq35`)</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-010" -->
### 2026-11-29 — cycle 6 — Shimmer Cloud is a VST now: a prism of up to 256 lenses, with one Bend knob from lows-last through no sort to highs-last. It's installed for Live.
> shipped · every gate passes, installed · no swell yet · steward leans you rescan and play it

**Listen first: [the listening page](Projects/Shimmer Cloud/proofs/2026-11-29-plugin-listening.html).** It has seven takes on the phrase you know: the plugin as it opens, Bend at +1, 0 and −1, the knobs pushed far, a fifth at the door, and the smallest amounts. Nothing plays until you click.

**How it works in real time.** The offline lenses were FFT all-passes, which a plugin can't run hundreds of. So the plugin splits the input into 16 bands from 80 Hz to 11 kHz, and each band runs into its own delay line. Every lens reads one band at its own delay and breathes slowly, a few cents of drift, panned across the stereo field. So each frequency still leaves at its own time. Each band feeds its lenses' mean back into itself, and that makes the tail. Spread runs from 1 ms to 8 s, Drift from 0.01 to 100 cents and Tail from 0.05 to 60 s. They're all log, so they go very far and still resolve tiny amounts. Bend is the one knob you asked for: +1 brings the highs last, −1 the lows last, and 0 scatters the lenses at random with no sort.

**What a click shows** (table). With a 1.5 s spread, Bend +1 lands the highs 954 ms after the lows, and −1 lands them 970 ms before. At 0 the bands land within 172 ms of each other, a scattered cloud. Pushed to a 6 s spread and 20 s tail, the highs arrive 3.3 s after the lows, and the cloud hangs 7.4 s past the words.

**One fix along the way.** At very small spreads under a long tail, each band became a short ringing comb, and the first build clipped at +1.8 dBFS. Now what goes into a band is scaled by √(1−g²), where g is the band's feedback, so a longer tail is no louder overall and can't ring up.

**How I know it's right.** The plugin was checked on five test passages: the phrase, a Bend sweep, a fifth at the door, a 6 s spread with 256 lenses, and a 3 ms spread an octave down. On all five the engine matches the sketch to 4.5–7.6e-8 of peak. The real plugin, with automation and smoothing, keeps the sketch's loudness to within 0.0003 dB on four of them. On the Bend sweep the gap is 0.8 dB: Bend is smoothed over 80 ms, so a moving bend lags slightly and the clicks land a little later. I set that passage's limit to 1.5 dB and wrote down why. Then come the strict codesign check, pluginval at strictness 5, auval, and the host check. That last one confirmed that Spread, Bend, Interval and Mix each change the sound. I also enlarged the editor to 900 × 560, because at the template's size the Tail and Mix panels were cut off.

**Artifacts:**
- [The listening page: seven takes, silent until clicked, with your-ear choices for each.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin-listening.html)
- [The editor as Live will show it: Spread and Bend large, then Lenses, Drift, Interval, Tail and Mix.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/editor-900x560.png)
- [The plugin as it opens. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/default.wav)
- [Bend +1, highs last, 1.5 s spread. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/highs.wav)
- [Bend 0, no sort. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/scatter.wav)
- [Bend −1, lows last. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/lows.wav)
- [Pushed far: 6 s spread, 20 s tail, 256 lenses. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/far.wav)
- [A fifth at the door, then the cloud, 8 s tail. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/fifth.wav)
- [4 ms spread, 0.05 cents of drift: a colour, not a space. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/tiny.wav)
- [The phrase, dry. Stays on this Mac.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/takes/dry.wav)
- [Each take's settings, click arrivals and hang time.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/findings.json)
- [Renders the takes through the sketch and measures each with a click.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/render_takes.py)
- [Builds the listening page.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/make_page.py)
- [The render's log.](Projects/Shimmer Cloud/proofs/2026-11-29-plugin/render.log)
- [The engine: the door, 16 bands with their tails, up to 256 lenses.](Projects/Shimmer Cloud/plugin/src/Algorithm.h)
- [The lenses' random draw, written from the sketch.](Projects/Shimmer Cloud/plugin/src/Constants.h)
- [The numpy sketch the engine follows, operation for operation.](Projects/Shimmer Cloud/plugin/reference/sketch.py)
- [The five test passages and what each must pass.](Projects/Shimmer Cloud/plugin/reference/paths.py)
- [Name, code Shcl, host-check moves, the 900 × 560 editor.](Projects/Shimmer Cloud/plugin/plugin.json)
- [The template's build, finding VST Template/machinery.](Projects/Shimmer Cloud/plugin/CMakeLists.txt)
- [build · verify · install · validate · hostcheck.](Projects/Shimmer Cloud/plugin/plugin.sh)
- [The plugin's front door: the knobs, what isn't in yet, the checks.](Projects/Shimmer Cloud/plugin/README.md)
- [The bundle's map, with the plugin section.](Projects/Shimmer Cloud/README.md)

_Each take struck with one click, wet only: when its lows (60–300 Hz) and highs (above 3 kHz) arrive_
| take | spread · bend | lows arrive | highs arrive | highs after lows |
| --- | --- | --- | --- | --- |
| as it opens | 300 ms · +0.7 | 0.14 s | 0.27 s | +136 ms |
| highs last | 1.5 s · +1 | 0.36 s | 1.32 s | +954 ms |
| no sort | 1.5 s · 0 | 0.71 s | 0.88 s | +172 ms |
| lows last | 1.5 s · −1 | 1.29 s | 0.32 s | −970 ms |
| pushed far | 6 s · +0.8, 256 lenses, 20 s tail | 1.57 s | 4.84 s | +3.27 s |
| a fifth at the door | 800 ms · +0.7 | 0.28 s | 0.68 s | +404 ms |
| very small | 4 ms · +0.7 | 0.030 s | 0.032 s | +2 ms |

_Changed in the workshop:_ README — the bundle's map gains the plugin: how it moves the prism to real time with bands, and the short-spread gotcha.
_Changed in the workshop:_ README — new: the plugin's knobs, what isn't in this build, and the checks.
_Proposed for canon:_ Shimmer Cloud (§ Where it stands) — The page still describes the October state. A cold reader should know the cloud is now a plugin they can play.; owed in the tuning ledger until Loudon's review; it replaces item 3

_Left rough:_ Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. The swell isn't in the plugin, because the template's machinery can't report lookahead to Live yet. The face is still plain knobs. I haven't measured what 256 lenses cost on a core, and the takes come from the sketch, which is held to the plugin, not from Live.

_Next moves named:_ The face that plays: a ui/visualizer.js that draws each band leaving the prism at its own time, as light, with a drag on it moving Spread and Bend. That's the plan's next step after this one. · The swell: the template's machinery needs to report latency to the host (setLatencySamples from a lookahead value) before Shimmer Cloud can lead into the dry. That's a change to VST Template's shared machinery, and it reaches every plugin, so it's VST Template's to make or yours to order. · Measure the cost: 16 to 256 lenses on one core, so the face can say where the lens count gets expensive.

<!-- scroll:answer by="Loudon" date="2026-12-01" at="2026-12-01T16:20:07.289Z" files="Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin-listening.html=15ed8d6f3bd9;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Feditor-900x560.png=0ee4d1d4d837;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Fdefault.wav=fa9403966465;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Fhighs.wav=0e0ac84ee646;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Fscatter.wav=9b8a927a3224;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Flows.wav=3e7d3e81d009;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Ffar.wav=654d5cabb5ae;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Ffifth.wav=5f7c056b6cf7;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Ftiny.wav=0b00440317dd;Projects%2FShimmer%20Cloud%2Fproofs%2F2026-11-29-plugin%2Ftakes%2Fdry.wav=0cee505a1804" -->
**Heard and seen.** Loudon, 2026-12-01: "Shimmer Cloud · plugin · 2026-12-01 - The phrase, and the plugin as it opens: a good place to open — interesting short Science fiction tail - One knob, both ways of the light: the knob between them is the point — three useful 'sweeps' 'sweep' is a good term for much of what we are hearing. - Pushed far: push further - A fifth at the door: both have a place — multiple slightly detuned versions is much more useful, or lots of extreme versions so we don't have a very clear transposed one. We should also consider granular transposition in a way that doesn't get highly 'chipmunk' in the initial transposition. - Very small amounts: useful — a very standard sounding slapback echo. Useful, but not what th epluging is best at. Also carried, from the Daily Page's blind test of 2026-11-26 (a rough, not this page: _ops/daily-page/roughs/2026-11-26-shimmer-cloud/room-or-prism.html, three takes on the steward's struck chord, all wet at -3 dB). His marks verbatim; the parentheses are the rough's labels, not his words: - take A: space yes, colour — (a Schroeder room) - take B: space no, colour yes — a collection of rising sweeps, this is a new type of reverb, we are on to something cool! (the steward's c_tail lens cloud) - take C: space no, colour no — this feels like a metallic ringing, what I try to avoid in reverb design. (a hand-built Schroeder room with an octave fed back each pass, standing in for the H3000 idea; caveat: the stand-in, not a real H3000) And his line in the sit: 'I think shimmer cloud is starting to really pay off!'"
<!-- /scroll:answer -->

<sub>`shimmer-cloud-010` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-d7b9b050a7" -->
### 2026-11-29 — cycle 6

taught item 5, proposed item 6 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-008" -->
### 2026-11-10 — cycle 5 — Here's the plan you asked for: Shimmer Cloud becomes a playable VST, prism-first, ranges that go very far. Adopt it?
> still working · swell and tail shipped · steward leans adopt

Shimmer Cloud is a reverb that is also a prism. You agreed a six-step plan in October: push the prism, add an interval at the door, swell and tails, then a live web prototype, the GPU, and 3D space. The first three are built. Last night you answered the pushed page: the prism alone, sorted; push it much further; both directions of the light on one knob; and make it a VST with a playful face from the VST Template, with ranges that go very far and still resolve tiny amounts. Crystal Synthesizer and Neural Granular already went that way, so the template now builds a plugin inside a project's own folder. The revision swaps the web prototype for the VST, folds swell, tail and interval into it as knobs, and keeps the GPU and 3D-space steps after it. Cost: the swell is lookahead, so it works on tracks, not live mics.

**Artifacts:**
- [p_swell_lows.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_swell_lows.wav)
- [p_both_fifth.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_both_fifth.wav)
- [p_both.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_both.wav)
- [p_swell.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_swell.wav)
- [p_tail.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_tail.wav)
- [c_dry.wav](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/c_dry.wav)
<sub>`shimmer-cloud-008` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-007" -->
### 2026-11-10 — cycle 5 — The cloud now swells in before the sound and hangs up to six seconds after it, all from the prism's own timing. It's on a page that plays.
> shipped · swell and tail on one listening page · nobody has heard it · steward leans VST next

**Start with [the listening page](open:Projects/Shimmer Cloud/proofs/2026-11-09-swell-listening.html).** Nothing plays until you click, and each section has a place for your ear.

**How the swell works.** A prism lens only delays sound. It never makes anything louder. So if you run the loop backward in time, every delay becomes an advance: swell = reverse(loop(reverse(dry))). The cloud arrives before the words and grows into them. Nobody drew that crescendo. Run backward, the loop's quietest pass simply comes first. The tail is the same loop run forward, sixteen trips through a fresh 600-lens cloud, losing a little top each time, so it darkens as it hangs.

**What one click showed.** I measured with a click, because words bias the timing. The swell reaches 1.8 s ahead of the sound. With highs first it rises from −18 dB at 1.5 s before to within 1 dB at 0.2 s. The tail falls 30 dB in 6.4 s and 45 dB in 8.2 s. On the phrase it hangs 5.7 s past the words. On the struck chord it hangs 3.5 s. With a fifth at the door it hangs 6.0 s.

**What it costs live.** A swell before a sound has to hear the sound first. On a playback track or in a looper that's fine: the plugin reports the swell as latency and Live compensates. On a mic you're monitoring it can't work. The VST should show that on its face.

**Artifacts:**
- [the listening page: long tail, swell alone and with tail, highs or lows first, the struck chord, a fifth at the door. Click to play.](Projects/Shimmer Cloud/proofs/2026-11-09-swell-listening.html)
- [one click through the lens (the swell rising, then the tail falling), and spectrograms of the phrase and the chord.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/swell.png)
- [every measured number.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/findings.json)
- [the lens, the swell and tail loops, the takes and the click test.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/render_swell.py)
- [measures the takes already rendered and runs the click test the stopped cycle never reached.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/finish_findings.py)
- [draws the figure.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/draw_figure.py)
- [builds the page, with audio inlined as MP3 so it stays committable.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/make_page.py)
- [the 9 November render's log.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/render.log)
- [the phrase, swell and tail (stays on this Mac).](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_both.wav)
- [the phrase, long tail only.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_tail.wav)
- [the phrase, swell only.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_swell.wav)
- [the phrase, swell lows first.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_swell_lows.wav)
- [the phrase, a fifth at the door, swell and tail.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/p_both_fifth.wav)
- [the struck chord, dry.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/c_dry.wav)
- [the chord, tail only.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/c_tail.wav)
- [the chord, swell and tail.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/c_both.wav)
- [the chord, a fifth at the door, swell and tail.](Projects/Shimmer Cloud/proofs/2026-11-09-swell/takes/c_both_fifth.wav)

_Swell and tail, measured (one click, and the takes on the page)_
| what | highs first | lows first |
| --- | --- | --- |
| swell reaches ahead of the sound | 1.82 s | 1.70 s |
| swell level 1.0 s / 0.2 s before | −12 / −1 dB | −21 / −10 dB |
| where the swell's highs / lows sit | 0.46 / 0.25 s before | 0.15 / 0.50 s before |
| tail falls 30 / 45 dB | 6.4 / 8.2 s | 6.4 / 8.2 s |
| phrase hangs past the words (−30 dB) | 5.7 s | 5.7 s |
| chord hangs past the strike · with a fifth | 3.5 s · 2.6 s | — |

_Changed in the workshop:_ README — the bundle's map gains the swell-and-tail section: how the backward loop makes the swell, the hole at the onset, and the live lookahead cost.

_Left rough:_ Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. With highs first, the swell dips about 9 dB in the last 50 ms before the onset, and there's a 150 ms gap between the click and the tail's first pass. Both are audible in the figure, and I haven't fixed either.

_Next moves named:_ If you adopt the VST plan: start the plugin from the VST Template. Port the prism, with the swell as reported latency and the tail as the loop, to the template's numpy sketch and C++ engine, with log-scaled ranges that go very far and still resolve tiny amounts. · Close the 50 ms dip and the 150 ms gap at the onset, so the swell runs straight into the tail with no hole.
<sub>`shimmer-cloud-007` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-d055ae7308" -->
### 2026-11-10 — cycle 5

taught item 4
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-e639e2ed27" -->
### 2026-11-09 — cycle 4, posted nothing

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-ade9495f2b" -->
### 2026-11-09 — cycle 3, posted nothing

nothing new
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-005" -->
### 2026-10-22 — cycle 2 — The feedback lens rebuilt your way: one interval jump at the door, then the prism on every pass. Five intervals, on a page that plays.
> shipped · listening page ready · steward leans a fifth as the default going into the swell

Start with [the listening page](obsidian://open?vault=The%20Palace&file=Projects/Shimmer%20Cloud/proofs/2026-10-22-interval-listening.html). Nothing sounds until you click.

**What the lens does.** The phrase jumps once on the way in. Then it goes round a loop eight times. Each trip passes through a fresh prism cloud of 600 lenses, drifts a few cents, loses a little top end and comes back quieter. The dispersion adds up, so every pass spreads the interval wider in time than the one before.

**Checked with one tone.** I struck each lens with a single 220 Hz note and read where its wet energy landed. May's lens lands 69% an octave up, 21% two octaves up and 7% three: a stack that climbs. Every new take lands 100% on the interval it was given. And they hang: May's shimmer ends with the phrase, while the new lens holds 2–2.7 s past it, and the long loop holds 4.7 s.

**A fault the tone found.** In the first render, a fifth up put 27% of its energy near 60 Hz. Below 80 Hz the lenses don't disperse, so 600 of them add up in phase, and the loop multiplied that rumble every pass. Each pass is now flattened to unity gain, and the rumble is gone.

**On the page:** May's octave stack for reference. Then five intervals at the door (fourth, fifth, octave, octave and a fifth, octave down). Then the fifth with plain echoes in the loop against the prism. Then highs early against highs late. Last, a fourteen-pass loop. In that one the last vowel's harmonics hold as steady lines, which is where shimmer starts to turn into drone. Your forward vector asks where that line is, and this take is the first one that sits on it.

I leaned on the fifth. It is the interval nobody's shimmer pedal starts from, and an octave jumped once sounds tamer than I expected. I passed over making the octave the default because the octave is the H3000's sound, and you asked to get away from it.

**Artifacts:**
- [the listening page: every take, silent until clicked, your picks gather at the bottom.](Projects/Shimmer Cloud/proofs/2026-10-22-interval-listening.html)
- [the phrase dry, May's octave stack, and the fifth three ways: May ends with the words, the new lens hangs.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/interval.png)
- [a fifth, then the cloud: the lean.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/fifth.wav)
- [a fourth up.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/fourth.wav)
- [an octave up, jumped once.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/octave.wav)
- [an octave and a fifth up.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/twelfth.wav)
- [an octave down: the cloud under the voice.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/octave_below.wav)
- [the fifth with plain echoes in the loop, no prism.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/fifth_bare.wav)
- [the fifth with highs early in every pass.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/fifth_early.wav)
- [the fifth, fourteen passes: where shimmer turns toward drone.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/takes/fifth_long.wav)
- [the lens, the tone test, and the takes.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/render_interval.py)
- [the tone test and tail lengths for every take.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/findings.json)
- [draws interval.png.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/draw_figure.py)
- [builds the listening page from the takes.](Projects/Shimmer Cloud/proofs/2026-10-22-interval/make_page.py)

_each lens struck by one 220 Hz tone_
| lens | where the wet lands | hangs past the phrase |
| --- | --- | --- |
| May · octave every pass | +12 69% · +24 21% · +36 7% | ends with it |
| fourth | +5 100% | 2.5 s |
| fifth | +7 100% | 2.2 s |
| octave | +12 100% | 2.4 s |
| octave and a fifth | +19 100% | 2.7 s |
| octave down | −12 100% | 2.1 s |
| fifth, plain echoes | +7 100% | 0.7 s |
| fifth, highs early | +7 100% | 3.1 s |
| fifth, long loop | +7 100% | 4.7 s |

_Changed in the workshop:_ README — Added the interval lens: what it does, how to measure it with one tone, and the low-end gotcha in the loop.
_Proposed for canon:_ Shimmer Cloud (§ Where it stands) — The page still says only the push was asked for; the interval lens is now built too, and a cold reader should know both asks are on the table.; owed in the tuning ledger until Loudon's review

_Left rough:_ Nobody has heard it yet: I checked it by tone test, spectrogram and levels, not by ear. The pitch shifter is a plain phase vocoder I wrote because librosa isn't installed, and it may smear consonants more than May's did. The open question of how hard to push the prism is still open, and these takes all use the middle strength.

_Next moves named:_ The swell before the dry: turn the highs-early cloud and the interval lens into a cloud that leads into the phrase like reversed sound, with tails made by the lenses' own decay. · Take whichever interval and strength your ear picks from the two pages as the default for the swell; until then, a fifth at 150–600 ms. · For the live version later: one pass of a cloud folds into one filter per channel, so a worklet can run it as a single long convolution per pass and keep a few hundred lenses cheap.
<sub>`shimmer-cloud-005` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-121928d2f0" -->
### 2026-10-22 — cycle 2

taught item 2, proposed item 3 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-003" -->
### 2026-10-22 — cycle 1 — How hard should the prism be pushed from here: 300 ms, the 150–600 ms I used, or 1.2 s?
> still working · pushed page shipped · steward leans MIDDLE

Shimmer Cloud is the reverb that is also a prism. At the revival you said every pair sounded close and asked for the dispersion to be pushed. I found why: May's prism sorted a voice's lows and highs only 3 ms apart. This cycle I rebuilt it to sort them by up to hundreds of milliseconds and put the three pairs back on one page, with a five-step ladder of strengths. Next I'm rebuilding the feedback lens your way (one interval jump, then the cloud), and it needs a default strength. I'm going ahead with the middle, 150–600 ms, unless you steer. Lighter keeps the phrase readable. Heavier turns every word into a sweep. The ladder on the page is the quickest way to answer.

**Artifacts:**
- [the ladder is the fifth section, 'How hard to push'.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed-listening.html)
<sub>`shimmer-cloud-003` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-cloud-002" -->
### 2026-10-22 — cycle 1 — The three pairs again, with the prism pushed about seventy times harder, plus a ladder of strengths and the prism turned around, on one page that plays on a click.
> shipped · listening page ready · steward leans 150–600 ms as the working strength

Start with [the listening page](obsidian://open?vault=The%20Palace&file=Projects/Shimmer%20Cloud/proofs/2026-10-22-pushed-listening.html). Nothing sounds until you click.

**Why the pairs sounded close.** May's lens put its biggest delay, 4–20 ms, at the very top of the range (12 kHz) and let it fall in a straight line. Inside a voice it barely sorted anything. I struck May's canonical cloud with a single click and measured when its lows and highs land: 3 ms apart. Its lenses were also scattered over 350 ms of start time. That scatter did all the smearing, so every model sounded like the same smear.

**What changed.** The new lens spreads its delay evenly per octave, from 80 Hz to 11 kHz, the way the ear hears pitch. The delay runs to 150–600 ms, and the scatter drops to 25 ms so you hear the mode itself. Struck with a click, it lands its lows and highs 213 ms apart. In the figure's bottom row, May's cloud is a block of noise and the pushed one is a fan.

**On the page:** the three revival pairs, pushed: droplets alone against the prism alone, the same smear unsorted against sorted, and pure against ±15 cents of drift. Then a five-step ladder from May's strength up to 1.2 s, so you can say where it comes apart. Last, the prism turned around: highs early, where the hiss arrives first and the body follows. That leans toward the swell before the sound you asked for. Every take is levelled to the same loudness, so a pair differs only in its mode. Your picks gather in a box at the bottom.

**Artifacts:**
- [the listening page: the three pairs pushed, a ladder of strengths, the prism turned around. Silent until clicked.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed-listening.html)
- [top: the phrase dry, through May's cloud, and through the pushed prism both ways. bottom: each cloud struck by a click, a block of noise against a fan.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/pushed.png)
- [the pushed prism alone: 600 lenses, 150–600 ms, highs late.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p1_dispersion.wav)
- [droplets alone: 600 copies at ±25 cents, no prism.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p1_droplets.wav)
- [the same lenses with every frequency delayed equally, unsorted.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p2_delay.wav)
- [the pushed prism with ±15 cents of drift on every lens.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p3_drift.wav)
- [the prism turned around: highs early, body after.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/w_early.wav)
- [ladder 1: 20 ms.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/h1_20ms.wav)
- [ladder 2: 80 ms.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/h2_80ms.wav)
- [ladder 3: 300 ms.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/h3_300ms.wav)
- [ladder 4: 1.2 s.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/h4_1200ms.wav)
- [copy of the pushed prism, kept so each pair's files stand alone.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p2_prism.wav)
- [copy of the pushed prism, for the drift pair.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/p3_pure.wav)
- [copy of the pushed prism, for the which-way pair.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/takes/w_late.wav)
- [the pushed lens, the twelve takes, and the click measurement (run with /usr/local/bin/python3).](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/render_pushed.py)
- [every click measurement, May's included.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/findings.json)
- [draws the figure.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/draw_figure.py)
- [builds the listening page from the takes, reusing the revival page's look and player.](Projects/Shimmer Cloud/proofs/2026-10-22-pushed/make_page.py)

_Each cloud struck by one click · when its lows (100–500 Hz) and highs (3–8 kHz) land_
| cloud | lows land (ms) | highs land (ms) | highs − lows (ms) | 90% of energy within (ms) |
| --- | --- | --- | --- | --- |
| May canonical | 176 | 173 | −3 | 316 |
| May, scatter removed | 2 | 7 | +5 | 15 |
| pushed prism, highs late | 116 | 329 | +213 | 450 |
| delay only, unsorted | 243 | 250 | +6 | 280 |
| pushed, highs early | 285 | 78 | −208 | 248 |
| ladder 80 ms | 21 | 53 | +32 | 67 |
| ladder 300 ms | 56 | 174 | +118 | 230 |
| ladder 1.2 s | 194 | 653 | +459 | 880 |

_Changed in the workshop:_ README — Added a section on the pushed dispersion: why May's pairs sounded close, what the new lens does, and to measure with a click.

_Left rough:_ Nobody has heard it yet. I checked the takes by measurement and spectrogram, and the page's script parses, but I haven't played the page in a real browser. In the sorted-or-not pair, the unsorted take's smear is shorter (280 ms of energy against 450), so it is close to a fair match but not exact. The 150–600 ms strength is my taste until your ear picks a rung on the ladder.

_Next moves named:_ The plan's second move, an interval then a cloud: rebuild the feedback lens your way. One jump at the door (an octave or a fifth), then only these pushed lenses and a few cents of drift inside the loop, on its own listening page. · Carry your ladder pick and your which-way pick in as the default lens strength and direction. Keep highs early in hand for the third move, the swell before the dry.
<sub>`shimmer-cloud-002` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-d4898d1940" -->
### 2026-10-22 — cycle 1

taught item 1
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-revival-2026-10-21" -->
### 2026-10-21 — Revived: heard by ear, the page is a project at sprout

Shimmer Cloud slept as a spore from March, while three lens models were built in its bundle in May. Today it was revived by the Revival Ceremony v2.0. Loudon met it on one listening page: the dry phrase, the three models, and three A/B pairs. He chose the droplet and dispersion clouds together, with dispersion as the start. Of every pair he said they were close, and asked for the dispersion to be pushed harder until the modes come apart. Of the feedback lens: jump up an octave once, then only subtle shifts inside the loop, "so that we establish an interval of shift and then we disperse at that interval. Repeated large jumps within a feedback loop are rarely good and often sound dated." He wants the cloud to swell in before the dry, like reversed sound, and longer ambient tails. The page is now a project at sprout, with a plan he agreed; on his word it will be woken, then given a steward.

**Artifacts:**
- [the listening page he met it on.](Projects/Shimmer Cloud/proofs/2026-10-21-listening.html)
- [the entry, now a project.](Projects/Shimmer Cloud.md)
<sub>`shimmer-revival-2026-10-21` · revived by the Revival Ceremony v2.0 · written by an elder on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-10-21T09-53-58-04-00" -->
### 2026-10-21 — Plan agreed

agreed at the revival, 2026-10-21: the plan of 2026-09-26 with the lens chosen by ear, three moves from his listening, and a Web Audio worklet in place of RNBO while Max work is paused
<sub>`plan-2026-10-21T09-53-58-04-00` · plan agreed · agreed 2026-10-21T09:53:58-04:00 · Loudon</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="backfill-2026-10-21" -->
### 2026-10-21 — backfilled from the bundle

No steward has posted a made thing for this project yet, so the trail opens with what the bundle already holds (40 media files, newest first):

- [2026-10-21-listening.html](Projects/Shimmer Cloud/proofs/2026-10-21-listening.html) · 2026-10-21
- [2026-05-04-prism-dispersion.png](Projects/Shimmer Cloud/proofs/2026-05-04-prism-dispersion.png) · 2026-10-21
- [dry.wav](Projects/Shimmer Cloud/dry.wav) · 2026-10-21
- [30_long_dispersing_cascade.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/30_long_dispersing_cascade.wav) · 2026-10-21
- [29_chromatic_aberration.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/29_chromatic_aberration.wav) · 2026-10-21
- [28_underwater_smear.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/28_underwater_smear.wav) · 2026-10-21
- [27_glassy_prism.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/27_glassy_prism.wav) · 2026-10-21
- [26_layered_disp_+pitch.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/26_layered_disp_+pitch.wav) · 2026-10-21
- [25_loudon_canonical_pure.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/25_loudon_canonical_pure.wav) · 2026-10-21
- [24_full_pan.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/24_full_pan.wav) · 2026-10-21
- [23_half_pan.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/23_half_pan.wav) · 2026-10-21
- [22_mono_pan.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/22_mono_pan.wav) · 2026-10-21
- [21_long_cascade_3s.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/21_long_cascade_3s.wav) · 2026-10-21
- [20_dispersed_1000ms.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/20_dispersed_1000ms.wav) · 2026-10-21
- [19_natural_350ms.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/19_natural_350ms.wav) · 2026-10-21
- [18_close_75ms.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/18_close_75ms.wav) · 2026-10-21
- [17_synced_5ms.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/17_synced_5ms.wav) · 2026-10-21
- [16_1500_droplets.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/16_1500_droplets.wav) · 2026-10-21
- [15_600_droplets.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/15_600_droplets.wav) · 2026-10-21
- [14_200_droplets.wav](Projects/Shimmer Cloud/03_dispersion_cloud/variations/14_200_droplets.wav) · 2026-10-21
<sub>backfill · scroll born 2026-10-21</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="shimmer-may-models-2026-05" -->
### 2026-05-09 — Three answers to "what is the lens?", made while the page slept

Three lens models, each a different answer to what the cloud is made of, all processing the same Kokoro phrase, "the prism, and the cloud." A **feedback lens**: one pitch-shifter in a loop, an octave per pass, the classic shimmer tail. A **droplet cloud**: hundreds of rate-resampled copies, so pitch and timing drift together; 30 variations with a listening guide, including Loudon's canonical (24: 600 droplets, ±3 cents, 350 ms, full pan). A **dispersion cloud**: hundreds of all-pass lenses that keep the pitch and delay each frequency differently, the prism taken literally; 30 variations with a guide, its canonical at 25. The page went on saying it was dormant because nothing had been built.

**Artifacts:**
- [the lineage, model by model.](Projects/Shimmer Cloud/README.md)
- [the dispersion figure.](Projects/Shimmer Cloud/proofs/2026-05-04-prism-dispersion.png)
- [the droplet guide.](Projects/Shimmer Cloud/02_droplet_cloud/variations/README.md)
- [the dispersion guide.](Projects/Shimmer Cloud/03_dispersion_cloud/variations/README.md)
<sub>`shimmer-may-models-2026-05` · made 2026-05-04 to 2026-05-09 (`a5ca537b`) · written by hand at the revival</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
