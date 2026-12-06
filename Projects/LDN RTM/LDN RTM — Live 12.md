---
title: LDN RTM — Live 12
born: 2026-09-02
links:
  - target: "[[LDN RTM]]"
    type: connects-to
    label: series-of
forward_vector: "I am series one, and my end state is every in-scope section of the Live 12 manual covered and numbered. I want to stay a plain running ledger — what is done, what is next — so the format entry never has to carry my state."
---

# LDN RTM — Live 12

Series one. Source: the Ableton Live 12 reference manual, **the edition dated 2026-10-01** — titled *Ableton Reference Manual Version 12*, 1039 pages, 43 chapters; Ableton names no point release in it, and the date is the one in Ableton's own address for the file: `https://cdn-resources.ableton.com/resources/pdfs/live-manual/12/2026-10-01/live12-manual-en.pdf`, SHA-256 `14adfbfed52dbd10a77f7f950b39ba6f51971a2452f1d995040bec22b5ff1fd0`. The copy on the recording Mac is `~/Downloads/Live 12 manual 2026-10-01/live12-manual-en.pdf`.

**In scope:** chapters 2–31, 34, 37–42. **302 top-level sections**, 440 subsections beneath them. Batched to roughly **250 videos** — some sections merge (the nine User Library folder subsections are one video), some split (Wavetable wants five).

**Out of scope:** ch. 32–33 Max for Live, ch. 35–36 Push 1 and 2, ch. 1 Welcome, ch. 43 Credits.

The mass is in two chapters: **29 Audio Effects** (42 devices, 85 subsections) and **31 Instruments** (13 instruments, 93 subsections — Drift, Wavetable, Meld, Operator, and Sampler each sprawl).

Full section list with page spans: `LDN RTM — Live 12 checklist.tsv`, cut from this edition's bookmarks. **Re-cut 2026-12-03 on Loudon's "Current manual"**, before any video was recorded: the first cut, of 2026-09-02, was against an earlier edition of 42 chapters and stays in git. This edition gives Using Plug-Ins a chapter of its own, 24, so every chapter from 24 on sits one higher than in that cut.

## Proposed order

Not a schedule. Easiest units first, so the pipeline gets built on simple material and the hardest chapters arrive after the muscle exists.

1. **ch. 30 MIDI Effects** — eight devices, all small, all self-contained. The pilot chunk.
2. **ch. 29 Audio Effects** — the big one, ~70 videos. Classics first.
3. **ch. 31 Instruments** — ~70 videos, and where deep synthesis knowledge is a genuine edge.
4. **The workflow chapters** — 3–11, conceptually sprawling and hardest to unitize.
5. **The odds** — 12 MPE, 13 Audio→MIDI, 14 Grooves, 15 Tuning, 21 Comping, 22 Stem Separation, 28 Video, 34, 37–42.

**Release order is recording order; the playlist and the numbering hold manual order.** That frees every recording day to take whatever is easiest, which is a real asset in month four.

## Standing setup

`RTM Sandbox.als` — one template Live Set carrying the series' fixed test material: one 8-bar musical bed, one drum loop, one held chord. Every recording day opens it. Zero per-video decisions, no copyright exposure, and by video 40 the bed is a signature.

Live's Info View stays open, display zoom fixed, dark theme fixed, cam crop unchanged. The catalog should look like one object, and its sameness lives in what every opener keeps: the Lissajous sigil, the name — one of the series' full names, "Loudon Reads the Manual" by default, with "LDN RTM" beside it — and the Loud'n Live palette family, Worn Broadcast first ([[Loudon Live Design System]]). The opener's layout varies from video to video, and every option is kept — Loudon's standing order of 2026-12-05 in [[LDN RTM — scroll]] § Standing Orders; the opener itself is in [[LDN RTM]] § Shape.

### The frame — measured 2026-09-02, Device View re-measured 2026-12-04, locked

Machine: 16" MacBook Pro M1 Max, panel 3456×2234, desktop at 2056×1392 points.

| | |
|---|---|
| Live window | **1920×1080 points** at (0, 38) — y clamps to 38, the notched menu-bar height |
| Backing capture | **3840×2160 px**, verified — a clean 2:1 downscale to 1080p, no resampling |
| Live display zoom | **150%** (`Cmd ,` → Display & Input → Display) |
| OBS source | **Application Capture** on `com.ableton.live`, canvas and output both 1920×1080 |
| Cam | **two scenes**, one per bottom view (below): `BODY` **347×284** at (13, 741), `BODY CLIP` **347×337** at (13, 688), in output points — each sized to cover the whole Info View widget in its view |

**Why application capture, not display or window.** Display capture is out twice over: the desktop's aspect is ~1.48 against 16:9, so a full-screen grab must letterbox or crop and you re-decide what to lose every session — and cropping it to Live's region is *not* isolation, because anything overlapping that region records too (OBS's own window did, on the first test). Window capture isolates correctly but binds to a window id that changes between launches. Application capture targets the bundle id, isolates Live's windows from whatever sits on top, and survives a relaunch mid-session. *(Corrected 2026-09-02 — this section said "window capture" until a screenshot showed the occlusion.)*

**The Info View is nearly square, and it is taller than it looks** — measured off the running app by colour-matching its fill: a border at y=688, a lighter title strip 690–714, the body 716–1023, all spanning x 14–359. So the widget is **346×335**, not the 346×256 first eyeballed, and the Clip View cam is 347×337 to cover it with a point to spare. The first attempt covered only the lower two-thirds, leaving the title and the first wrapped line of hover text visible above Loudon's head — a label changing with every mouse move, caught in the first real recording rather than in any inspection. A 16:9 camera fills this near-square box by cropping its sides, which is the right trade for a close head shot.

**The Info View height changes with Live's bottom view, so no single cam size is right.** Found 2026-09-02 while recording: Live's bottom panel is taller in **Clip View** than in **Device / Effects View**, and the Info View sits inside it, so the panel's *top edge* moves while its bottom stays put.

| Live's bottom view | Info View panel (output points) |
|---|---|
| **Clip View** | top **688**, bottom 1023 — height **335** |
| **Device / Effects View** | top **742**, bottom 1023 — height **281** — re-measured 2026-12-04 |

Both span x 14–359. The two demands conflict: a cam sized for Clip View (347×337 at 13,688) **overflows into the device row by ~54 points when Effects is showing**; a cam sized for Device View (top at 741) **leaves the Info View's title and first wrapped line visible above Loudon's head in Clip View**, which is how the problem was first seen.

**Two scenes, and Loudon switches** — decided 2026-09-02, built 2026-12-03 on his "build the two camera scenes". `BODY` carries the **Device / Effects** cam, **347×284 at (13, 741)**, and is the default, because a clip view can be opened *above* the effects panel with a different key command when he only needs a glance. `BODY CLIP` carries the taller cam, **347×337 at (13, 688)**, for a video whose whole subject is audio editing or clip properties. He chooses per video, not per moment: `rtm.py take` cuts to `BODY`, `rtm.py take clip` to `BODY CLIP`, and the panel has a button for each. `rtm.py scenes` builds or repairs `BODY CLIP` from `BODY` over the socket — the same sources in the same order, the mics included — then sets each cam's box; it removes nothing and is safe to run again. The preflight checks both scenes.

**`BODY`'s box is 347×284 at (13, 741), re-measured 2026-12-04.** Loudon looked at both scenes with Live on screen that day: "The Body clip scene looks correct, the body one has the incorrect size." The 767 of 2026-09-02 was the top of the Info View's body, not of the widget — in Device View its title strip runs 742–766 — so the title showed above the cam. Measured from OBS's own capture of Live 12.4.16 at 150%, put through `BODY`'s crop and scale. The box starts a point above the strip and keeps the Clip View box's left, right and bottom edges, as the 347×258 of Loudon's yes of 2026-12-03 did. The preflight reads READY, and `BODY`'s screenshot shows the Info View covered with neither the Tuning row nor the Arpeggiator touched; the commit records no look of Loudon's since.

This keeps the constant-frame property that makes the Info View trick work: the frame is fixed *for the length of a video*, which is the unit that matters, rather than fixed forever. Rejected: driving the cam transform from Live's current view, which would move the frame mid-take. **The two measurements above are the ground truth; do not re-derive them.**

**The trick, stated once:** the cam exists only in OBS. On the physical screen the Info View stays fully readable, so the same rectangle is dead space for the viewer and a teleprompter for Loudon. It also fixes the cam's two positions for the life of the series — the only framing decision is which scene, once per video.

**The rig is driven, not clicked.** `Projects/LDN RTM/obs/rtm.py` operates OBS over its WebSocket — preflight, roll, stop and file the take, move through the queue, batch — so no setting is ever hand-entered and every one can be read back. Editing OBS's config files instead produced three silent failures in one afternoon; see [[OBS]] § Gotchas.

**The window is set by script, not by hand** — `osascript … set {position, size} to {{0, 38}, {1920, 1080}}` — so the frame is reproducible rather than eyeballed. Requires Accessibility permission for the host app (granted to `Claude.app`, 2026-09-02). The 136 points to the right and 274 below are where OBS, the manual PDF, and notes live, permanently off-camera.

**Audio, set 2026-09-02.** Loopback trimmed at the Arturia interface so the wire arrives near **−12 dBFS**, with the OBS fader at unity — nothing attenuated inside OBS, so what the meter shows is what records. Boom mic likewise at unity, peaking around −13 while speaking. The earlier arrangement (a hot −1 dBFS input pulled down 20 dB by the OBS fader) looked fine on the meter and was one loud moment from clipping before OBS ever saw it. **Trim at the source; leave the OBS faders alone.** `rtm.py levels` reports both taps and an `active %` so a quiet window is not mistaken for a quiet source.

**Sound, verified 2026-09-02 on the first real take.** Two-stage normalisation, because the stages answer different questions. Stage one sets the **balance** — mic to −16 LUFS, program to −20, so the voice sits 4 LU above whatever Live is playing. Stage two sets the **delivered level** — the mix to −14 LUFS, which is YouTube's own normalisation target, with a −1.0 dBTP ceiling and a limiter behind it. A single-stage pass left delivery to wherever the sum happened to land: −16.7 LUFS on the test, about 3 dB under target, which would have played quieter than every other video a viewer had open. Measured result: **−14.6 LUFS, LRA 3.8**. The video stream is copied, never re-encoded — an 18.9-second take processed in 1.9 seconds.

**Escape hatch if text reads soft after the pilot:** output 2160p from the same window — a pure 1:1 grab, no other change, nothing re-shot. YouTube's higher bitrate tier does the rest. Costs upload time across 250 videos, which is why 1080p is the default.

*These numbers are valid for this window size, this zoom, this display mode, and the browser hidden. Change any one and re-measure before trusting the cam crop.*

## Running state

Nothing recorded yet. This section becomes the ledger: chunk shipped, date, sections covered.
