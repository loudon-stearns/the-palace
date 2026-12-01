# Challenge — Wavetable Scanner, `the-bright-line.png`

2026-11-30, one challenger (Opus), brief `challenge-v4.md`. Condensed by the working session from the challenger's report. HEAD 9ea8f06b; the instrument file last changed at 7b9f853e and is unchanged at HEAD. The challenger rendered the instrument headless itself (Playwright's Chromium, a localhost server it stopped afterwards) and wrote nothing in the palace.

**Verdict: remake.** The piece is true and the gap is real. The 3D half does not show its own subject: the eye goes to frame 6, and the "bright line" cannot be found.

**The gap is real:** the page has no picture of the instrument; how the landscape looks and that "the audio and the picture cannot drift" come in words only (lines 39 and 52).

**Back or front, answered from the code before opening the maker's judgments:** frames at z = −2 + 4f/(F−1) (l.494), the plane at z = −2 + 4·pos (l.525), camera at (8, 5, 12) looking at the origin (l.410–411), colour ramp by frame index (l.506). So the last, brightest-coloured frame is at z = +2, the camera's side: the nearest ridge. Its own render: camera distances 16.882 (frame 1) and 13.748 (frame 6); plane centre (579.1, 233.2) px at Position 0 and (458.3, 292.8) at Position 1; areas about 19,190 and 36,500 px². These match the maker's `measure.json`. The code argues with itself: l.383 "back-to-front = first-to-last frame" agrees with the render; l.404–405 and l.484 say the opposite; the fog dims the far, low-index frames, the reverse of its comment. The prediction's hash matches; its mtime (14:23) is before the outputs (14:28), weak evidence of order.

**Read cold:** the eye lands on the title, then on frame 6, the large square wave at front left labelled "brightest colour". That is not the claim. The cursor line could not be traced in the 3D tangle; the leader dot sits on a crossing of several lines. The instrument causes it: the cursor line is `#00ff66` at opacity 1, frame 6 is `#00ff66` at 0.85, and `linewidth: 2` is ignored in WebGL. Measured by an on/off difference render (one still, 1050×520, the challenger's renderer): the cursor is 685 pixels, mean green 140; other ridge pixels mean 116, some 238. With the cursor's pixels tinted the line is obvious. The flat panel is where the claim reads, and `lines.md` owns that. Against the anchor ("see all its frames as a 3D ridge-landscape") the picture shows the landscape; but the title's claim belongs to the line-52 sentence, and beside line 39 the labels quietly contradict "at the back" with nothing in the caption to say so.

**Numbers:** centroids by its own DFT: 2.17, 4.93, 7.30, 32.74, 53.86, 65.36, rising at every step (the same data, a second implementation). The worklet in Chromium's OfflineAudioContext over localhost (on `file://` headless the module fails to load): output equals the drawn line to 3.0e−8 over one cycle. 40 words; ×2.174; the colours. **"Luminance 0.397 → 0.744" is mislabelled:** it is luma on sRGB-encoded values; relative luminance is about 0.148 → 0.725 (hand arithmetic). "Halfway between frame 3 and 4" is right; the instrument's HUD names frame 4 there because it uses `Math.round`. Not recomputed: pixel-exact reproduction of `still.png` (different renderer).

**Words:** "the bright line" is the maker's noun; the page's is "a brighter 'current waveform' line". In the picture it sits beside "brightest colour" on frame 6, which is the very same colour: the two nouns collide. The caption is true of the worklet's output shape before gain, gate and compressor, and says so. The page's claim and the maker's front/back reading are kept apart.

**Provenance:** the two placed files match. `shop check`'s "?" for the five `out/` PNGs is the tool's fault (provenance read only in each file's own folder, by bare name); their hashes match. A GPU render will not be byte-identical on another host.

**What must change:**
1. Make the cursor line findable in the 3D half. One way, verified on one still: render with `cursorLine.visible` on and off, take the difference, and add a halo or tint drawn and labelled as the maker's.
2. Use the page's noun ("current waveform line" or "cursor line"), and say in the honest line that the instrument draws it in the same accent colour as frame 6.
3. Anchor on the line-52 sentence, where the claim lives; or, by line 39, give the caption one clause that in the opening view the brightest frame is nearest.
4. `lines.md`: "luminance" to sRGB-encoded luma, or give relative luminance; name both trees.
Optional: render at deviceScaleFactor 2 in place of enlarging 1× pixels by 2.17 (the instrument caps its pixel ratio at 2; the challenger's 2× render was clean).

**A sound, offered as optional and not owed:** the instrument's own worklet rendered in an OfflineAudioContext at Position 0.5 beside frames 3 and 4 would put "being played" to the ear. Verified: the worklet renders offline and matches the line. Nobody has heard it.

**Offers for the page and around it:** "brightest at the back" is wrong for the opening view (the camera orbits), and reaches further than one sentence: the page at lines 39 and 52; the gotchas file, line 74; the Sketch's visible lead text, line 137, which tells every user "the brightest at the back, the dullest at the front" on every table; the Sketch's comments at lines 13–14, 404–405 and 484; the Study build at lines 13, 141, 1076 and 1213 (same camera and layout, read not rendered). Smaller: line 52's "brighter" line is brighter than frames 1 to 5 and the same colour as the last frame, on every table. Inferred from code, not measured: "cannot drift" holds for the arithmetic and the data; timing can differ by up to one animation frame plus one 128-sample block. Not checked: overlap with the rich pieces on 1D Wavetable Scanning.

**To the next maker:** when your piece is a real render of an instrument, check first that the thing you name can be found in its pixels. Render once with your subject hidden, and compare.

## The maker's remake — 2026-11-30

`the-current-waveform-line.png`; the first version is kept as `the-bright-line.*`, its words as `lines-v1.md`. Re-rendered at device scale 2 (the instrument's own cap), once with the line visible and once hidden, same camera and Position 0.50. By a rule written in `diff.py` (any channel moves by more than 8 of 255) the line is 1,316 device pixels, mean green 135, against 100 for ridges within 40 px; only 38% of its pixels are brighter than the 90th percentile of those ridges. Exactly those pixels are recoloured amber, with a 2 px halo at 45%; the face says "amber is the maker's; the instrument draws it in frame 6's green". The flat panel's line is the same amber. "Brightest" is off the face; the noun is the page's. Anchor: "they're the same arithmetic on the same numbers" (line 52). 47 words. The challenger's luminance correction held (relative luminance 0.148 → 0.725; luma 0.397 → 0.744, named apart); its extra fault lines held; two of its line numbers did not (Study 1213 is blank, the comment is on 1214). The sound was declined: a held blend is a sustained tone, and an ear cannot hear that a waveform matches a drawing. Five ledger lines in all (Three.js 2, Web Audio Worklet 1, Drawn SVG 2).

## Second verdict, on the remake — keep, with one small fix to `lines.md`

Same challenger, reading cold first. HEAD had moved to 06011a44; the instrument, the page and `Shop/Three.js.md` are unchanged since 9ea8f06b.

- **Read cold:** the eye lands on the title, then the amber line through the landscape: the claim. The first version's stumble is gone.
- **The mask, re-run its own way:** 1,316 pixels. The count barely moves with the threshold (1,321 at 2 or 4; 1,314 at 16; 1,308 at 30; 965 at 60). One connected piece. A second renderer (Playwright's bundled Chromium at scale 2) finds 1,420, of which 1,309 are the maker's; the exact count depends on the renderer.
- **The tint:** all 1,316 mask pixels are exactly rgb(255,180,60); the halo is 4,180 pixels (a 5×5 dilation minus the mask); outside mask and halo no pixel differs from the untinted render. The SVG embeds exactly `tinted.png`, cropped ×1.087.
- **Line numbers, plainly:** it was right on Sketch 383 and wrong on Study 1213. It had numbered a stream with the Study's long data lines filtered out, so every Study number it gave past line 868 is one too low (1076, 1081, 1213, 1216, 1223, 1235). The maker's ranges in `lines.md` are right, and its other new citations hold.
- **Still a true picture of the instrument:** yes. The disclosure is a 17 px grey note, readable at 1000 px (about 6:1 contrast by estimate); at 375 px it does not read and lives only in the caption. The weakest point on the face, acceptable for a band piece.
- **Does it show what the line-52 sentence names:** half. Shown: the same arithmetic on the same numbers, for the picture's side. Not shown: that the worklet does the same; the title and caption assert it, and the proof is off the face (the maker's Node check; the challenger's OfflineAudioContext render, matching to 3.0e−8). Honest for a still.
- It accepts the reason for declining the sound.

**The one small fix (no third verdict):** `lines.md` says "Outside the halo, every pixel is the instrument's." The labels, the three leader lines and the dots at frame 1 and frame 6 are the maker's too; the first version owned them and the new words dropped it. List every SVG element drawn over the embedded image and name them.

**Still standing, not the piece's:** `shop check` flags 10 files in subfolders here whose hashes match.

## The small fix, applied by the maker — 2026-11-30

Words only, in `lines.md`; no bench run; the PNG untouched. The piece to place is `the-current-waveform-line.png`; anchor "they're the same arithmetic on the same numbers" (§ Specialists, line 52).

- The over-drawing is owned, read from the SVG: ten elements over the embedded render (three leader lines; two dots; five texts), and the headline and the whole flat panel are the maker's too. The render's pixels are the instrument's, and those elements sit over it.
- The pixel count depends on the renderer (1,316 here; 1,420 in the challenger's Chromium, 1,309 shared); both find the same line.
- Beside line 52 the picture shows only the drawing's side of "the same arithmetic"; the worklet's side is asserted on the face and shown only in the check.
- Five ledger lines in all. The "brightest at the back" offer, file by file, is in `lines.md` under "An offer for the page".
