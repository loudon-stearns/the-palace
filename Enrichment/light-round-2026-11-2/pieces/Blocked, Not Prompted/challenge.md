# Challenge — Blocked, Not Prompted, `blocked-not-prompted.png`

2026-11-29, one challenger (Opus), brief `challenge-v3.md`. Condensed by the working session from the challenger's report. The challenger rendered nothing; it read the files.

**Verdict: remake.** The gap is real (the page asserts and never shows either side) and the strip is the right thing to fill it. The picture credits the block with something the block never asked for.

**Read cold:** the eye lands on "dramatic low angle" in large red, then on words-only seed 7, which does look like a low angle (the maker's own note calls it the most heroic of the ten, horizon at the shins). So the red words set up a test the left frame visibly passes. The picture's labels make the contrast about facing. What the eye lands on is not the claim and works slightly against it.

**The main finding: the block never asked for "behind".** From the June scene script, `Shop/Blender/tests/blocking/pose_and_emit.py`: the figure faces −Y, toward the camera (line 36); the camera offset is (0.95, −0.95, −0.5), in front, to the figure's left, and below (lines 120–122). The projected skeleton agrees: in `kept/pose_keypoints.json` the right shoulder is on the viewer's left, a front-facing figure by OpenPose convention. So the block authored a figure facing the camera, three-quarter, seen from below and in front. The fill turned it around. Therefore:
- "Behind" is a departure from the block, the same kind as the sword.
- The caption is wrong where it says the camera went below and behind and that this is the page's claim.
- The honest line is wrong where it says the pose's line and the camera came through.
- "Frontal" cannot separate words from block; the authored block would itself score frontal.
- The one contrast the block really made is **seen from beneath**: 0 of 10 words-only, and the blocked fill yes.
- June's verdicts ("over-the-shoulder", "the orientation carried through", "OTS") are wrong on this too. The piece corrects their sword and repeats their orientation error.

**Recomputed against the files:**
- Same prompt, negative prompt, seed and steps: read from every PNG's own metadata; holds. The three ControlNets: openpose 0.9, depth 0.7, canny 0.45 releasing at 0.5; holds.
- Today's blocked fill equals June's in decoded pixels; today's seed 42 is byte-identical to June's.
- Seed 7: 88.64% of pixels changed by more than 16; holds. The three seed-7 files are byte-identical; that they came from three server starts cannot be told from the files.
- The kept June files match their commits. Render times as stated.
- 48 words in the picture, not 49.
- Preregistration: hashes to the recorded value; written about a second before the first render began. It says seeds 7 and 42 are "not counted as new" and the caption counts them in "ten of ten"; all ten are drawn, so nothing was picked, but it is a wording drift.

**The challenger's own judging, done before opening `judgments.json`:** 4 low and 6 unreadable against the maker's 3 and 7, differing only on seed 3. Agreed: 10 of 10 frontal, 10 of 10 centred, 0 of 10 from below, none eye-level; the blocked fill worm's-eye, not frontal, from below. The fog-line call is fair, disclosed, and needed. The maker's bounding-box centres look as if swords or cloaks were included, against its own rule; no count changes.

**Scope:** the good scoping sentence (one prompt, one model, one block, one pose) is in the honest line, not the caption. "Ten of ten seeds still turned the figure to face the camera" has no scope.

**The sword:** owned in the caption, truly. The skeleton has no bone for that shin (the ankle projects off-frame under the confidence cut), which fits; mechanism unverified. A stranger without the caption reads the blade as authored.

**Made with:** Blender as a hand step is honest. Blender reruns these passes headless in about 3 s, so running it was cheap.

**Provenance:** the two files to be placed match. Two inputs of the strip's job (`render.py`, `rerun_blocked.py`) were edited 21 seconds after the job was recorded, so their hashes are stale. The ComfyUI ledger lines say "nothing new", and the piece found a same-graph frame that does not reproduce, which is new.

**Readability:** reads at 1000 px; at 375 px only the red phrase. The clay panel is the full pass squeezed, stretched about 10% and showing a little the fill never saw.

**What must change:**
1. Caption and honest line: the block put the camera below and in front of a figure facing it. The fill turned the figure away and drew a leg as a blade; both are departures.
2. The strip's contrast should be what the block did: seen from beneath. "All face the camera" may stay as a fact about the words, not as the contrast.
3. The red phrase: use the page's word, "worm's-eye", or say on the frame that seed 7 is a mild low angle.
4. 48 words; refresh the stale hashes; optionally draw the clay cropped as the ControlNet saw it.

**A better piece, offered:** a small top-down diagram of the authored camera from the script's own vector, so the strip says what the block held (camera below) and what it did not (which way the figure faced, one limb). Verified: the script values and the keypoint facing. Not verified: whether a block re-emitted with the camera actually behind, or a Figure Rig body, would hold facing; both need renders.

**June's seed 7:** still unexplained. An unverified guess: a server started with different attention flags that day.

**Page offers:** the opening claim has no scope and says "portrait" of full figures; the passes listed are not the passes fed (pose, depth, canny); "reliable at filling a given structure" is too strong for a test whose fill departed in facing and a limb; "put the camera at the worm's-eye" where the authored camera sits about 20° below the figure (computed from the offset; exact height after auto-fit unverified); the hero was asked for a worm's-eye and came out level (one render, model unrecorded), and a hero made by blocking would be the page practising itself. Neighbours: the gotchas file and the toyxyz recipe describe the fill, not the block.

**To the next maker:** read the script that made the block, not the verdict written about its output.

## The maker checked the challenger's finding before remaking

2026-11-29. It holds. The maker read the script and the keypoints itself, then re-ran copies of the June scripts headless in Blender in its own folder: the passes and keypoints came out identical to the kept ones. Read back from the saved scene: camera 0.436 m above the ground (head at 1.55 m), pitched up 20.41°, a 61.9° vertical field. A low three-quarter view from the front, milder than "worm's-eye". ComfyUI's centre-crop read from source (rows 53 to 1162).

## Second verdict, on the remake (`blocked-not-prompted-v2`) — keep, with one small fix to the caption

Same challenger; it did not start ComfyUI.

- **Read cold:** the eye lands on the red "seen from beneath", which is now the claim. "A mild low angle" under the words-only frame defuses the first version's trap. One stumble: the side view reads once the three dotted lines are seen as the camera's view.
- **The re-emitted Blender scene is the June scene:** copied scripts identical by diff; rgb, depth and normal pixel-identical; openpose, canny and lineart byte-identical; keypoints equal. The camera numbers check out from `blender/authored_camera.json`. "Shin height" is fair (between knee and ankle).
- **The side view is drawn truly:** an orthographic projection onto the plane through the camera's horizontal line of sight, pitch and view edges from the scene's numbers, the facing arrow drawn at its 0.71 share along that line. What it cannot show is that the camera is also 45° to the figure's left; read alone it suggests a dead-on front view. The lines file says so. A refinement, not an error; "faces the camera, three-quarter" would close it, not required.
- **"Seen from beneath"** is fair where it sits: it describes the fill, which shows the underside with an overhang; the side panel states the milder thing the block authored. In `lines.md`, "not a flat worm's-eye" should read "not a steep worm's-eye".
- **"None from beneath"** is a judgement by the rule written before rendering; the lines say so, and the challenger's separate judging agreed on 0 of 10.
- **Dropping the seed numbers** loses only traceability: a reader cannot find the three "mildly low" frames the caption mentions.
- The clay as ComfyUI saw it is pixel-identical to the kept pass's rows 53 to 1162. 48 words. Every hash in `provenance.json` matches, all five jobs. `shop check` ✓ for the v2 PNG and SVG. Blender ran today, so naming it is honest. ComfyUI's ledger carries the non-reproducing frame.

**The one small fix (no third verdict), caption text only:** "the one thing the block authored that the fill kept" is too strong; the fill also kept the block's silhouette and placement (the arm bar, the trailing leg, the figure's position). Say that the camera is what matters here, not that it is the only thing kept.

**To the next maker:** when a challenger's claim is overturned or upheld, rebuild the evidence: run the source again and read the numbers out of it. Do not argue from the picture.

## The caption fix, applied by the maker — 2026-11-29

Words only, in `lines.md`; no bench run. The placed PNG is unchanged (sha256 begins `0317636a`, as provenance records).

- The maker mapped the block's keypoints into the fill's frame through ComfyUI's centre crop: the reaching arm's bar, the trailing leg and the head are where the fill drew them, and the blade lies along the leading leg. So the fill kept the silhouette and its placement as well as the camera, and "the one thing" is gone from the caption.
- "Flat worm's-eye" now reads "steep".
- The side view's folded-away 45° is named in the notes. The three mildly low seeds are named (1, 4 and 7; in the row of nine, the first and the fourth).
- Eight ledger lines in all from this piece: ComfyUI 4 (one the lesson), Drawn SVG 2, Blender 1.
