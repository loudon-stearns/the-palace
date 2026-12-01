# Challenge — Steer the Generator, "Eight tests, one gap each" (`steer-the-generator.png`)

2026-11-30, one challenger (Opus), brief `challenge-v4.md`. Condensed by the working session from the challenger's report. Begun at HEAD 9ea8f06b; HEAD moved to 06011a44 while it worked; the BLUELINE proof folder and `consistency_ruler.py` are identical to fe9f4873 throughout. It wrote nothing in the palace.

**Verdict: remake.** The numbers are right and the craft is careful. The face says the wrong thing loudest.

**The page's gap, as read first:** the anchor bullet never says what seed-lock is (the same starting noise reused), what flow-warped noise is (that noise moved along the motion), or what "a 482 px jump" measures. It is a control losing to a simpler control, listed among prompting negatives. The page already names the measurement that caught the naive warp: "spatial autocorrelation (is the noise actually white?)".

**Read cold:** the eye lands first on the "naive warp" frame, saturated rainbow stripes. That is not the claim; it is the M3 method flaw (the noise was not white; m3.5-report calls it a method bug). Labelled only "naive warp", a stranger may take it for what warping does. Next the bold red counts beside "warp never beat seed-lock", which read as "the page is wrong". Stumbles: "482 px jump" and "fill" unexplained; frame A is a hooded figure from behind and the fills are front-facing with arms raised, so a stranger cannot tell the scores measure likeness to A across a pose change; every dot is warped minus seed-lock and no seed-lock frame is shown. Against the anchor: the record behind it, one side of each comparison.

**Every frame shown, at full size, each matched to its source by pixel difference:** frame A, a hooded cloaked figure from behind in fog; naive warp, no figure, rainbow stripes over grey polygons; fill 1, a front-facing clothed figure, arms up, an orb behind the head; fill 2, the same pose, a different face, a dark coat, clothed. Nothing shown is explicit. The two fills are visibly different people: the best thing in the picture, and words cannot give it back.

**The rule, applied before opening the maker's counts** (gaps from the four verdict JSONs, warped minus seed-lock):

| test | likeness | colour |
|---|---|---|
| naive warp, 482 px | −0.2359 | −0.3638 |
| fill 1, 482 px | −0.0353 | −0.0068 |
| fill 2, 482 px | −0.0041 | −0.0495 |
| 290 px | +0.0014 | −0.3819 |
| 169 px | −0.0276 | −0.5784 |
| 96 px | +0.0230 | +0.2280 |
| 48 px | −0.0347 | −0.0391 |
| six-frame chain (mean of five pairs) | −0.0489 | −0.1194 |

Likeness: 2 ahead, 6 behind; the two fills differ by 0.0312; four gaps within it, four beyond; **both leads are within it**. Colour: 1 ahead, 7 behind; fills differ by 0.0426; two within, six beyond; **the one lead (96 px) is beyond it**. The maker's check file agrees exactly.

**Recomputed:** its own scorer on the originals in the BLUELINE folder (cached ResNet18, nothing downloaded) returns every gap identical; a deterministic model on the same images is one witness repeated. All 35 files in `data/` byte-identical to their originals. The two fills' noise equal in 10,476 of 15,808 cells. Frame A has one sha256 across four sessions, each rendered fresh. **Not said by the maker:** the chain's s1 and s3 seed-lock frames are byte-identical to the sweep's 96 px and 290 px seed-lock frames, so the chain row is not independent of the sweep; all eight tests share one prompt, one starting noise and one pose pair. Lag-1 autocorrelation of the naive warp +0.058 horizontal, +0.195 vertical (mean 0.127, as m3.5-report says), against about 0.001 for the starting noise and the corrected warp. `make.py` run on a scratch copy reproduces SVG, PNG and check JSON byte for byte. **At 96 px, looked at:** the seed-lock frame lost the hood (a long-haired figure, a second behind); the warped frame kept a hooded cloaked figure like A. The one test where the warp led on both scores, and the eye agrees. That seed-lock frame is clothed.

**Leak test, with controls that failed as they should** (a planted path in a PNG text chunk; a planted EXIF path inside an SVG's JPEG): the PNG has IHDR, IDAT, IEND only; the SVG's one hit is the `xmlns` declaration; its four JPEGs carry APP0 only. Clean. No song audio, lyrics or title.

**Words:** the headline uses the half of the rule that carries least: a +0.001 is in bold red as "ahead", and the within/beyond result, what the yardstick was built for, is only in the caption without saying which gaps. "8 tests" includes a broken method and one test made twice, and shares seed-lock frames across rows; nothing owns that the naive warp was a bug. "Re-run" reads like re-rendering; "re-scored" is truer. The caption's "each is one render per side" is false for the chain. About 80 word tokens and 16 numbers on the face, where `lines.md` says about 61. The piece leans away from its page; BLUELINE's own reading (a tie within noise) is not beside the counts.

**What must change:**
1. Put the rule's second half on the face: on likeness both leads (+0.023, +0.001) are within the 0.031 the two fills moved it; on colour the one lead (96 px, +0.228) is beyond 0.043. Or give the sign counts less weight than this.
2. Take the eye off the bug: label the naive frame as the bug the next test fixed, or replace it with the 96 px trio (A, seed-lock, warp), which also puts a seed-lock frame on the face. Verified by eye, one render each.
3. "Re-scored"; fix "one render per side"; say on the face that all eight share one prompt, one starting noise and one pose pair; own in the lines the broken method and the shared seed-lock frames.
Not verified: that a reader understands the remade face better.

**Offers for the page:** "never beat" (line 70) is the project's reading, not the measurement: at 96 px the warp led on both scores, and m3.6-report itself calls the colour lead "one clear win" before reading it as single-sample noise. Truer: "never reliably beat (one render per test, one prompt, one pose pair)". The same "never" stands in `BLUELINE — Context.md`:51, `BLUELINE — Motion and Flow.md`:79, `The Flow Field is the Spine.md`:64, the M3 README, the m3.7 report and `blueline-m1-m4-lesson.html`; "added nothing" has the same scope. The bullet is a control-against-control negative among prompting negatives (a reading, not an error). 482.6 px is rounded two ways. In the record: m3.7-report's "holds one hooded figure cleanly" against a last frame with no hood; m3.6-report's mean likeness gap −0.009 recomputes to −0.008.

**Beyond the piece, for Loudon:** the bare-chested seed-lock frames this piece keeps off its face are already tracked in the public repository (`renders/`, `renders-gtf/`, `renders-sweep/B_t100_seedlock.png`, `renders-seq/B_s5_seedlock.png`, all the same bytes). Committing the piece's `data/` would duplicate them and expose nothing new.

**To the next maker:** when you write a rule before looking, let the half of it that carries the meaning stand where the eye lands. Check that the first thing the eye meets is the claim, not the most colourful frame in the folder.

## The maker's remake — 2026-11-30

`steer-the-generator-v2.png` (`make_v2.py`, job `one-clear-lead`); the first version is kept, its words as `lines-v1.md`. Three frames (frame A; at 96 px the seed-lock frame, "A's noise, reused", and the warped frame, "A's noise, moved with the pose", each with its colour match to A, 0.651 and 0.879) and one block of text led in red by "of 8 tests, the one lead bigger than a redraw". The rainbow frame is off the face, still counted, owned as a broken method. The maker upheld every point of the challenger's and widened one: by sha1 the chain's seed-lock s1, s3 and s5 are the sweep's 96, 290 and 482 px seed-lock frames. Two more files carry the "never" (`BLUELINE — scroll.md`:350; the archived Production Plan:110). Its own leak search caught the path string in its first draft of `lines.md`. Three lines on Drawn SVG's ledger in all. 72 word tokens, 13 numbers.

## Second verdict, on the remake — not a keep; do not place it as it stands

Same challenger, judging it as a new piece. HEAD 06011a44; the proof folder unchanged since fe9f4873.

- **Every change checks against the files.** Frames match their sources by pixel difference; every number matches the verdict JSONs and its own re-score; `make_v2.py` reproduces byte for byte; `shop check` matches both v2 files. All three shown frames are clothed, looked at full size with the seed-lock torso brightened. Leak test with its two planted controls caught: the v2 PNG, the v2 SVG and `lines.md` are clean. One word in the lines: m3.7's seed-lock frames show no hood from s1, not s2.
- **Read cold:** the eye lands on the three frames; the hooded figure in the warped frame is the punchline. The words call it the exception; the picture argues it as the case. The best new thing is the two definitions, which the page never gives.
- **Where the +0.228 colour lead lives, measured with the ruler's own HSV histogram under a mask (the challenger's method, three figure boxes):** inside the figure box the gap is −0.009, −0.035, −0.005, +0.010; outside it +0.36 to +0.47; top half +0.377, bottom half −0.011. **The whole colour lead is the sky and fog.** ResNet18 on crops (its own measurement, not BLUELINE's): on the figure, likeness to A is seed-lock 0.913 against warp 0.884; on the top crop 0.886 against 0.797. Restricted to the figure, neither score favours the warp. By eye the warp kept the hood and lost A's scene (the tree gone, the field a road with a centre line); seed-lock keeps the tree and the lamps.
- So the picture leans against its page about as far as the first leaned on the bug, and lends the exception a number that measured something else. The red 0.879 under the frame that kept the hood implies the score measured the hood; the lines say it does not, and the face travels alone.
- **"Bigger than a redraw"** means nothing to a stranger, and has a scope fault: the 0.043 was measured at 482 px, where about 34% of cells are fresh; at 96 px about 6.7% are. The caption has the same fault.
- About half of the 72 words earn their place.

**What it would change:** keep the three frames and the two definitions; replace the red block and the red 0.879 with the measured reading, something like "the warp's one clear lead (colour +0.228, one render) is in the fog, not the figure: on the figure alone the two match A about equally"; present the counts once; drop or scope "a redraw". The maker would first re-measure the figure-against-background split its own way, with the box or mask fixed before looking; that is a new claim of the maker's. Beside "never beat", the right piece is the warp's one clear lead dissolved by measurement, the page's own third move ("how a negative gets proven instead of argued"). Verified: the region numbers. Not verified: that a reader reads such a piece better. If the round allows no third verdict, retire it and carry the fog finding to the page as an offer.

**To the next maker:** when the picture shows the exception, the number beside it has to measure the thing the eye sees there. Check where in the frame a score comes from before you set it under a picture.

## Held by the working session — 2026-11-30

The round's process gives a piece one remake. This piece has had it and was not kept. The session did not order a second remake and did not retire the piece: it is held, unplaced, for Loudon's word, with the fog finding recorded here as an offer for the page and for BLUELINE's record either way. The session's own look at the remake had the same doubt (the exception drawn as the case) and put it to the challenger as a question; it had no measurement.

## The second remake — 2026-12-01, on the word "Second remake"

`steer-the-generator-v3.png` (`make_v3.py`, `regions.py`, job `where-the-lead-lives`); v1 and v2 are kept, v2's words as `lines-v2.md`. The maker wrote and hashed its region rule first (`preregistration-regions.md`, sha256 ee3a6de8…): halves at row 608, and a figure box drawn from each frame's pose skeleton, never from the rendered pixels. Controls: each frame against itself gives 0; two hybrids give the pattern built into them; the test with masks ignored fails as it should. Its halves agree with the challenger's (top +0.371, bottom −0.012). Inside its figure box it found +0.048, not level, so the face shows only the halves. The header gives seven behind and one ahead first; no score sits under a frame; "a redraw" is gone. 75 word tokens, 8 numbers. One more line on Drawn SVG's ledger, four in all.

The session's look, kept from the challenger: the loudest mark is the red +0.37; "head" sits on the top-half label; "(the split is mine)" does not say whose.

## Third verdict — keep, with one small fix in `lines.md`

Same challenger, read cold first.

- **Read cold:** the exception is named as the exception before the eye reaches the frames. The eye lands on the frames, then the red +0.37, which is the measured claim. It no longer leans against the page: it shows the exception and takes it apart. A stranger will not know "96 px" or "colour score", and may wonder how +0.37 and −0.01 make +0.228 (they are correlations per half and do not add).
- **Recomputed its own way:** top half +0.371, bottom −0.012, whole frame +0.228, 1 ahead and 7 behind. The frames match their sources; the hash matches; `make_v3.py` reproduces byte for byte. Leak test with planted controls: clean.
- **The count:** "behind in 7" is the colour score. On likeness, BLUELINE's primary score, it is 6 behind and 2 ahead; colour without the naive-warp bug and the test made twice is 5 behind, 1 ahead. The shape holds.
- **The figure box, plainly:** both numbers are right for their boxes, and it was wrong to call "the figure is level" robust. The sign turns on the box's bottom edge and width. Restated: the figure's gap is small and its sign depends on the box (about −0.04 to +0.12); the gap outside is large and keeps its sign (+0.26 to +0.47).
- **The labels:** "head" is in the top half in all three frames. The maker's line that the warped hood straddles the split was wrong: only frame A's hood is touched. The labels are partial (the bottom half also holds the lamps and, in seed-lock, a second figure).
- **Does the head matter:** no. With the head's columns masked the top half still leads by +0.27 to +0.40; sky alone, +0.63.

**Offer for the page, in its words:** "Flow-warped noise never reliably beat seed-lock (one render per test, one prompt, one pose pair). Its one clear lead, on colour at 96 px, sat in the sky and fog of the frame's top half, not in the figure's body."

**To the next maker:** when two people's boxes disagree, move the edges one at a time before saying who is right.

## The small fix, applied by the maker — 2026-12-01

Words only, in `lines.md`; the PNG untouched; no bench run. The piece that waits is `steer-the-generator-v3.png`; anchor "Flow-warped noise never beat seed-lock".

- The head sentence is corrected: the maker drew row 608 itself (`row608.png`) and the challenger holds.
- The box table reproduces exactly only when frame A is scored under the same box as the 96 px frames; with A's own pose box the four give +0.048, +0.008, +0.038, +0.052. So the sign also turns on how frame A's region is drawn (`box_check.py`). Neither claims "the figure is level".
- The head-masked check rerun by the maker: +0.337 and +0.354; sky alone +0.626.
- The likeness count is in the lines; the person's name is out of them; the challenger's page wording is among the offers.
