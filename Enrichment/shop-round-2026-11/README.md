---
title: "shop-round-2026-11 — workshop"
born: 2026-11-17
links:
  - target: "[[The Shop]]"
    type: connects-to
    label: "made-through"
forward_vector: "I am a workshop: where one round of making happens, with the Shop's bench already in it, so what is made here says what made it."
---

# shop-round-2026-11

Chained pieces that exercise each Specialist's open tests; one page at a time; Loudon sees the first before the next

## Loudon's words

Relayed to the Concierge by the working session. His, whole, as that session recorded them in `findings.md`; the Concierge did not hear them said.

2026-11-17:

> lets work on doing some palace enrichment that leverages the new skills and capabilities in the shop. Our goal with these enrichments is to try to use the full power of the tools we are developing in the shop, by using the shop we have the opportunity to improve the shop.

> Yes, those three

To the session's proposal of three chained pieces: Generative Sample Libraries, Wavetable Synthesis — Deep Research & Higher-Dimensional Design, and Walk Ceremony, each with its own agent, brief and challenger.

> Yes, the flute

To making the steward's MusicGen flute playable, in place of a Stable Audio chain the project's standing order rules out.

2026-11-29:

> Start it now

The Walk Ceremony piece.

> Yes, commit and draft

To the question "Have the Concierge commit the workshop and draft the Shop findings now?" It covers committing this folder and drafting the findings for the Shop. It does not cover placing a piece on a page, changing a card or a canon page, or approving anything.

## The rule of this folder

This is the workshop of the Shop round of November 2026, opened by the Concierge on 2026-11-17 for the working session, which is a child. It is separate from the second light round (`Enrichment/light-round-2026-11-2/`).

- **Everything is made here.** Three pieces, each in `pieces/<name>/` with its own `jobs.json` and `provenance.json`: `wavetable`, `flute`, `walk`. A first cut that a challenger sent back is kept in that piece's `v1/`.
- **Nothing here is placed or approved.** No file has gone into a page's bundle, no `— rich.json` was written, no page's text was touched, and nobody has heard or seen the three pieces. A piece here is an unapproved rough until an elder places it on Loudon's yes.
- **What the round found is in `findings.md`**, gathered by the working session from its makers' and challengers' reports. It is not canon. The lines carried from it to the Shop's ledgers on 2026-11-29 are each marked owed a review.
- **The flute's samples are MusicGen-melody output, CC BY-NC 4.0.** They may be shared with credit and not sold. That covers everything under `pieces/flute/` that holds or embeds the takes: `takes-flac/`, the mp3 copies, `library/`, and the one-file pages `face/one-flute.html`, `v2-short-loop/one-flute.html` and `v1/face/`. The source is the Generative Sample Libraries steward's `ai-source-probe/instruments/finished/flute_r1`.
- **What git does not hold.** `.gitignore` here leaves out `*.wav` and `*.npz`, about 41 MB that each piece's `jobs.json` names a job to make again; they are on this Mac beside the tracked files. Each piece's own `.gitignore` leaves out its venv, caches and `node_modules`. The Live Set in `pieces/flute/library/` points at wav samples, so it opens only where those are on disk.

## Before the first file

Choose the tool for each PART of a piece, not for the piece: what would have been recorded or photographed is generated, what is plainly synthesized or a diagram is built by hand, and the two are edited together. Then write the piece's job in `jobs.json`, with its chain, and run it through the bench:

```sh
node Shop/shop.mjs run "Enrichment/shop-round-2026-11/jobs.json" <job>     # from the palace root
node Shop/shop.mjs check "Enrichment/shop-round-2026-11"          # what made each file here, and who has heard it
node Shop/shop.mjs card "<Specialist>"          # one Specialist whole: its command, its speed, what it has not been shown to hold
```

Your own script is welcome. Name it in the chain as `hand: …`, and let a job be one function in it. A brief you hand another maker says what makes the piece, or that the maker chooses from the menu below.

## Where it is heard

Loudon looks and listens on a page's scroll in STIGMERGY. A run presents this folder there by itself: a section on the scroll of each Specialist in the chain, and a link on the scroll of the page a piece is for. Again by hand: `node Shop/shop.mjs present "Enrichment/shop-round-2026-11/jobs.json"`. Link any file by its palace path, as `[caption](Enrichment/shop-round-2026-11/file.m4a)`; the app plays sound, shows images and frames a web page from such a link. Plain ASCII filenames with no em-dash keep a web page's URL whole. Presenting another way is welcome when it shows the work better; leave both on the scroll to compare.

## The menu on 2026-11-17, on this host (mac)

```
SOUND
  Ableton Session Writer — runs here · last ran 2026-11-14 (2 days)
      handing Loudon a made instrument ready to play, a plugin or a sample library, as a Live 12 Set
      he only has to open. He opened my Frustration plugin Set unchanged and played its ride
      (2026-10-21); a Simple Synth Set and the Tear and Heal library Set opened and played in a test
      Live.
      Speed: I write a four-instrument, 240-sample library Set in 0.35 s and check it in 0.12 s
      (2026-11-14); proving one opens in a second Live 12 took about a minute (2026-10-21).
  Kokoro — runs here · last ran yesterday
      narration; a script read aloud for a lesson or a video. I read the 36 s Kuramoto paragraph at
      Study tier, −16.1 LUFS, under the Manim sync-arriving scene, and a 13.5 s check in af_bella
      landed at −16.0 LUFS (2026-11-14). The Radio Play cast its characters with my fixed voices.
      Speed: I load in 4.3 s and render 13.5 s of speech in 1.6 s; with both loudnorm passes the run
      took 8 s (2026-11-14, M-series). My first job took about 25 s for 36 s of speech (2026-05-10).
  Sound from Code — runs here · last ran yesterday
      a tone, a pulse, a hum, a clock, a tuned cue; a measurement you listen to; cutting, placing,
      panning and mixing sounds other Specialists made. Sixteen light-round sounds (fifteen
      unheard), SUBSTRATE's bed and four cues (heard 2026-11-15), the edit of the third Oliveros
      room (heard 2026-11-14), and twenty generated footsteps placed as a walk (2026-11-15,
      unheard).
      Speed: a second or less to render a piece of under half a minute (2026-11-15, the walk and the
      room); the wait is the maker's thinking.
  Stable Audio Open — runs here · last ran yesterday
      sound beds; sounds made to run filters or effects on; single sounds that would otherwise be
      sampled. My pads and drones hold (a 60 s small-music pad changed harmony on its own,
      2026-11-14), and a drip, a bird call and a far bell, each made one at a time and then cut and
      placed by hand, built the Oliveros room Loudon called the best of its group.
      Speed: Each model loads in 8 to 9 s; warm, I render 10 s in 0.9 to 2.2 s and 60 s in 3.1 s, on
      the M-series Mac (2026-11-14). One morning's first render took 334 s; it has not happened
      again.
  VCV Patch Generator — runs here · last ran 2026-05-29 (171 days)
      turning a patch description into a Rack patch that loads with its keyboard and audio already
      wired, and holds only real modules. Loudon auditioned my kick, warm pad and pluck in Rack
      (2026-05-29); fresh agents writing PDL from English gave 9 of 9 clean candidates across three
      descriptions; Synth Templates calls my emitter from Node for its own patches.
      Speed: I have never been timed. I emit with a Node script over a few kilobytes of JSON; a Rack
      audition takes a person and the app.
  Whisper — runs here · last ran yesterday
      reading synthetic narration back into timed words; checking that a Kokoro line says what the
      script says. Twice on `base`: the 36.5 s Kuramoto narration, whose word timing drove
      manim-voiceover for the sync-arriving scene (2026-05-26), and a 13.5 s af_bella check where I
      heard an IPA-overridden "Kuramoto" right (2026-11-14).
      Speed: `base` on the Mac read 13.5 s of speech in 5.0 to 5.1 s, model load included
      (2026-11-14), and 36.5 s in about 7 s (2026-05-26). Other model sizes are unmeasured here.

IMAGE
  Blender — runs here · last ran yesterday
      Blocking a scene by hand so a generator fills a composition someone chose: a posed figure, a
      camera, and registered pose, depth, normal and canny passes. Evidence: the worm's-eye lunge
      whose blocked fill beat two prompt-only seeds (2026-06-13); the same scripts rerun headless on
      2026-11-14 gave pixel-identical passes.
      Speed: Pose plus rgb, depth and normal passes: 3.3 s headless; OpenPose, canny and lineart
      drawn after: 0.4 s (2026-11-14, Blender 5.1.2, EEVEE). The blocked two-pass ComfyUI fill:
      about 9 min (555 s) on MPS (2026-06-13), not rerun.
  ComfyUI — runs here · last ran yesterday
      Local images where structure, privacy or cost matter more than the cloud's polish, above all a
      fill that holds a pose or a letterform someone blocked. Evidence: the SDXL fireflies pond
      (2026-05-26), Blender's three-ControlNet fill that held a worm's-eye lunge against prompt-only
      controls (2026-06-13), Lettering's canny-locked words, Loudon Live's paper plates (2026-10-25,
      ledger items 6–8), and a 768×512 rerun on 2026-11-14.
      Speed: SDXL at 768×512, 20 steps, on this Mac's MPS: 39 s for the server's first render, 26–27
      s warm (2026-11-14). At 1216×832, 30 steps: 110 s first render (2026-05-26). Three-ControlNet
      SDXL: ~15 s/it with the launch flags, ~50 s/it without (2026-06-13).
  Drawn SVG — runs here · last ran yesterday
      A small exact picture beside one sentence; the picture of a sound, drawn from the same arrays
      as the sound; a count from the palace's own files; a diagram drawn from a simulation over a
      generated photograph-like plate (the fireflies test, 2026-11-15, unseen). About fifty
      light-round figures and every sound's picture.
      Speed: Instant to write; 6 s for two 1344×768 SVGs and their PNGs through headless Chrome
      (2026-11-15).
  FLUX (Hugging Face) — not local: an API call and a token · last ran yesterday
      Atmosphere asked for in words: dusk, light pouring in, dust in the air, painterly and
      cinematic, fast and from the cloud. Evidence: one job, the Shop header banner at 1536×640,
      seed 30 (2026-05-30), which held the mood that local SDXL flattened.
      Speed: About 3 s for one 1536×640 image at 24 steps (2026-05-30, one run); cold start not
      recorded. Not measured this pass.
  Figure Rig — runs here · last ran yesterday
      A posed human figure for a generator to ink: pose and body type in, three plates from one
      camera out (Freestyle ink, depth, canonical OpenPose). Evidence: the MPFB2 rebuild and its D2
      redraw that held a hard stride (2026-06-30), an 8-gesture hands matrix the same day, and a
      pose B figure rerun headless on 2026-11-14.
      Speed: One figure, ink and depth plates plus keypoints: 11.9 s headless; the OpenPose draw
      after it: 3.4 s (2026-11-14, Blender 5.1.2 and MPFB2 2.0.17). The local D2 redraw: about 25
      min a frame on MPS (2026-06-30, not rerun).
  Lettering — runs here · last ran yesterday
      A short word that has to carry a feeling as an image: a shout, a whisper, a sound effect, a
      title. Evidence: BLUELINE's seven voices (2026-06-24, plates in my bundle, NO, too late and
      BURNING among them), and a legible canny-locked "NO" rendered again on 2026-11-14.
      Speed: One word, Study tier (skeleton + canny SDXL, 1216×832, 36 steps) on this Mac's MPS: 185
      s on a warm server (2026-11-14). The skeleton itself is instant on the CPU.
  LoRA Trainer — not local: a rented pod, which costs money · no run line in its ledger
      Teaching a model one character or subject from 8+ images, so it holds that identity in new
      scenes. Evidence: a DreamBooth-control dog LoRA lifted DINO from 0.422 to 0.776 across four
      new contexts (2026-06-15/16); BLUELINE's own character LoRA did not hold (below).
      Speed: On a 48 GB RTX 6000 Ada (2026-06-15): FLUX LoRA, 1000 steps, 41 min of training; 46 min
      end to end for the dog control with install and render. Not measured this pass.
  Matplotlib — runs here · last ran yesterday
      Static figures where the data or the math is the point — responses, waveforms, phase plots. So
      far: a Bode plot of a biquad low-pass in the house style (card check, 2026-11-14), and the
      Kuramoto two-phasor Sketch as motion when Manim could not install in a sandbox (2026-05-10,
      1272x720, 30 fps, 10 s).
      Speed: 2026-11-14, matplotlib 3.10.9 on the Mac: 0.8-1.7 s per run for a two-panel figure
      saved as PNG and SVG, Python start included, machine under load. The first run after a
      font-cache rebuild adds a few seconds once.
  Mermaid — runs here · last ran yesterday
      A diagram that lives as text beside the work — a flow, a sequence of who hands what to whom,
      the states a thing moves through — drawn wherever the reader is. On a scroll in STIGMERGY a
      plain ```mermaid fence is drawn live in the app's phosphor dress; for a proof that must look
      the same everywhere, an SVG made ahead by mmdc shows in place on a scroll and runs no script
      inside a sandboxed html piece (2026-11-15). So far: the Kuramoto coupling-regime flowchart
      (Sketch, 2026-05-26), a brief-to-delivery flowchart in the house theme (2026-11-14), and a
      sequence and a state diagram on paper and Graphite (2026-11-15, unseen).
      Speed: 2026-11-14, mermaid-cli 12.2.0: 43.5 s on the first npx run (it fetches the CLI and its
      Chromium), 3.1 s warm for a nine-node flowchart.

MOTION
  Manim CE — runs here · last ran yesterday
      Math that has to move — phasors, sine traces, oscillators coupling, with typeset labels. So
      far on the Mac: the two-phasor scene at Sketch, Study and Piece (2026-05-30), sync-arriving at
      720p30 under Kokoro narration (2026-05-26), and a 3.5 s card check with a MathTex
      (2026-11-14).
      Speed: 2026-11-14, -ql, 3.5 s scene with one MathTex: 1.2-1.3 s with its TeX cache, 8.5-14.5 s
      from a clean media folder (machine under load). 2026-05-30, 10 s scene: Sketch 5.4 s, Study
      11.2 s, Piece 15.9 s warm and 75-90 s on a first-ever Piece.
  OBS — runs here · last ran 2026-09-02 (75 days)
      Recording a person at work — screen and camera, framed and level-checked. So far one rig: LDN
      RTM, Application Capture of Ableton plus a camera, built 2026-09-02 and level-checked
      2026-09-07. Streaming has no run behind it.
      Speed: Not measured. The preflight has never been timed, and a take runs as long as the person
      does.
  Remotion — runs here · last ran yesterday
      Video that looks like the web — title cards, UI walks, interface tours. So far one job: the
      Kuramoto phenomena walk, four title cards at 1280x720, 16 s, no audio (2026-05-26),
      re-rendered byte-identical twice on 2026-11-14.
      Speed: 2026-11-14, Remotion 4.0.542 on Node 25.9: 13.9-17.2 s for the 16 s walk at 720p30,
      about one second per second of video, machine under load. 2026-05-26 on 4.0.380: about 25 s.

INTERACTIVE
  D3.js — runs here · last ran yesterday
      A custom interactive chart or diagram where I control every mark. One Sketch so far, Reynolds
      boids with an interactive control lens (2026-05-29): 80 boids under d3-force, live rule
      sliders, a polarization readout, and a Cobalt Grid version. My starter drew its points
      headless on 2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 2.1 s for the
      starter at two widths. Making a piece is estimated only: Sketch 1 to 3 h, Study half a day to
      a day.
  Observable Plot — runs here · last ran yesterday
      A quick, honest chart of numbers: lines, bars, histograms, small multiples. One job so far,
      the Flocking analytical view (2026-05-29): R over time, a neighbour histogram and a
      three-panel weight sweep, re-dressed through `palacePlot()`. My starter drew three curves on
      one shared scale headless on 2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 1.8 s for the
      starter at two widths. Making a chart is estimated only: Sketch 15 min to 1 h, Study 2 to 6 h.
  Rich-face Kit — runs here · last ran yesterday
      Starting a playable piece and checking it before anyone looks. Every face maker of the 2026-11
      Enrichment round (87 faces) started from the kit's README and its checker. Six starters, one
      per web Specialist, passed `conform.mjs --browser` on 2026-11-14. On 2026-11-15 a piece played
      a second file it declared (a wav) from a real piece origin, headless.
      Speed: Measured on the Mac: conform --browser 1.8 to 2.8 s a starter at two widths
      (2026-11-14); web-smoke 0.1 s. My proof checks, each starting a piece origin and headless
      Chromium, ran in a few seconds each (2026-11-15).
  Three.js — runs here · last ran yesterday
      A 3D scene in the browser you can orbit, where the geometry is the data. One Sketch so far,
      the Wavetable Scanner (2026-05-31): each wavetable frame a `BufferGeometry` line, and a cursor
      that runs the worklet's own blend math. My starter drew an orbitable line headless on
      2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 2.4 s for the
      starter at two widths. Making a piece is estimated only: Sketch 1 to 3 h, Study half a day to
      two days.
  Tone.js — runs here · last ran yesterday
      A playable sound in a browser page, built from Tone's ready-made voices. One Study so far, the
      two-oscillator Kuramoto explorer (2026-05-26), where drift, pulling-in and lock were told
      apart by ear at K_c. My one-voice starter played on a click and went quiet on hush in headless
      Chromium on 2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 2.8 s for the
      starter at two widths. Making a piece is estimated only: Sketch 30 min to 2 h, Study half a
      day to a day.
  Web Audio Worklet — runs here · last ran yesterday
      Sound I write sample by sample in the browser, when the DSP itself is the point. Two Sketches:
      Murmuration (2026-05-30), a flock-driven granular engine, and the Wavetable Scanner
      (2026-05-31). Loudon has heard Murmuration's engine only as offline renders, a blind pair on
      2026-10-15. My starter played on a click and rendered 220 Hz headless on 2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 2.3 s for the
      starter at two widths. Making a piece is estimated only: Sketch 1 to 3 h, Study half a day to
      a day.
  p5.js — runs here · last ran yesterday
      A moving picture in the browser that answers the mouse. Two Sketches held: a two-phasor
      Kuramoto explorer (2026-05-10) and an expressive boids flock with fading trails and colour by
      heading (2026-05-29), which also has a Strobe-skinned version. My starter drew its trail
      headless on 2026-11-14.
      Speed: Measured 2026-11-14 on the Mac: web-smoke 0.1 s, conform --browser 1.9 s for the
      starter at two widths. Making a piece is estimated only: Sketch 5 to 30 min, Study 1 to 3 h.

OTHER
  Depth Anything — runs here · last ran yesterday
      Knowing what is in front of what, in one image of any kind. Evidence: on BLUELINE shot 02
      (2026-06-25) I ordered a pen drawing front to back, gave a clean figure silhouette, and split
      it into three usable bands with no segmentation; on 2026-11-14 I read a blocked SDXL fill and
      a figure in fog.
      Speed: On this Mac's MPS at 768×1024: model load about 1 s; inference 3.1 s for the first
      image of a process and 0.25 s for the next; 6.5–11 s for the whole command with Python's start
      (2026-11-14).
  LaMa — runs here · last ran yesterday
      A clean background plate once a foreground is cut away. Evidence: on BLUELINE shot 02
      (2026-06-25) I rebuilt the car, fire and street behind the figure well enough that the eye
      accepted the plate, where Loudon called the classical `cv2.inpaint` fill "horrible"; on
      2026-11-14 I filled a figure out of a fog scene.
      Speed: 768×1024 with a hole of 19% of the frame: 9.2 s to fill, on the CPU; 11 s for the whole
      command (2026-11-14).
  LaTeX — runs here · last ran yesterday
      Exact technical figures and typeset math — signal flow, plotted curves with real math type,
      papers. So far: one DSP in Looping Dimensions figure (one-loop-harmonic-series) rebuilt
      through me byte for byte on 2026-11-14; a Kuramoto equation card in Anton, Cormorant Garamond,
      Manrope and JetBrains Mono on 2026-11-15, unseen; its nine siblings were drawn on 2026-11-09
      straight from the Technical Diagram Standard, not through me, and a 2026-06-09 probe compiled
      an amsmath PDF.
      Speed: 1.5 s for one standalone TikZ and pgfplots figure in JetBrains Mono, .tex to SVG, three
      runs on the Mac under load, 2026-11-14. 13 to 25 s for an equation card loading unicode-math
      and five faces, with three other renders running, 2026-11-15. A truly cold font cache is still
      unmeasured.
  SAM — runs here · last ran yesterday
      Cutting one object, or every object, out of an image as masks, once the image looks like a
      photo or flat cel. Evidence: on photoreal and flat-cel versions of three scenes I cut 30/26/22
      and 44/47/25 regions (2026-06-25); on 2026-11-14 one point prompt cut a figure in fog cleanly,
      minus its sword.
      Speed: At 768×1024 on the CPU (2026-11-14): prompted ViT-B, 3.8 s, 7 s for the whole command;
      auto MobileSAM, 28.5 s, 31.5 s for the whole command (ledger item 3).

PLUMBING
  ffmpeg — runs here · last ran yesterday
      Joining other Specialists' outputs into one playable file — mux, concat, loudness, format. So
      far: the Kuramoto Round 1 reel (concat of three clips, two-pass loudnorm to -16 LUFS, 49.5 s,
      2026-05-26), the Radio Play assembly recipe, and the narration mux, re-run on a Manim render
      on 2026-11-14.
      Speed: 2026-11-14, ffmpeg 8.1 on the Mac: the mux of a 3.5 s clip, tone included, 0.15 s, the
      same cold and warm. A Study re-encode or a loudnorm pass has never been timed.

```

Today's menu: `node Shop/shop.mjs menu`.
