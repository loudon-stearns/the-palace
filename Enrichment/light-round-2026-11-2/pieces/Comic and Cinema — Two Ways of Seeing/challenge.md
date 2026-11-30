# Challenge — Comic and Cinema, "What crossed into the cut was time, not motion"

2026-11-29, one challenger (Opus), brief `challenge-v3.md`. Condensed by the working session from the challenger's report.

**Verdict: remake the words. The picture can stay as it is.** The drawing is true to the project's script and reproduces byte for byte. One caption sentence is false of the project as a whole, and several lines in the notes are wrong or say too little.

**The gap is real:** the page treats cinema's motion and duration as one package and never says they could come apart. The piece shows they do.

**Read cold:**
- The eye lands first on the title, then on board 06's face, which appears twice in the brightest, largest slot at the right end of both rows, then on the black lead-in. The claim (unequal widths below, equal above) is visible at a glance and is not the loudest thing. The face is.
- A stranger stumbles on "the song" (neither page nor picture says BLUELINE is set to one), on "1 of 2, the one picked" (by whom, against what), and a little on "drop".
- The two boards at about 1000 px: board 05, a man crouched over a woman on her back in rubble, reads as a body, unconscious or dead; board 06, her face from above, eyes closed, mouth open, black spatter. `lines.md` says "Nothing reads as blood"; that is the maker's judgement. The board record's prompt asks for "drops of blood and sweat falling", and a reader who has just seen the body may read the spatter as blood.
- At 375 px only the title reads; the widths survive as shapes.

**Recomputed** from 60/127 s a beat, in-point at beat 88, 24 fps, the script's own rounding: frames 0, 91, 272, 363, 408, 499, 680, 862; holds 3.792 (black), 7.542, 3.792, 1.875, 3.792, 7.542, 7.583 s; total 35.917 s; the drop at frame 499, 20.792 s; beats 8, 16, 8, 4, 8, 16, 16. All matching. Cut 2: 4.0 s a board, board 05 landing 1.008 s before the drop. Words: 40 plus 14 numbers.
- One error in `lines.md`: the largest gap between exact and frame-rounded rows is 13 ms (board 06), not 12.
- **How independent the evidence is:** the challenger's code, the maker's, and the project's own `tempo-map/test_cut.py` agree, and all three read one source, `make_cuts.py`. Nobody has measured the rendered file's frame boundaries. The holds are what the script asks for, not what was measured in the cut.
- Reproduction: a scratch rerun gave `timing.json`, the SVG and the PNG byte-identical. The script only runs in place (the rasteriser finds the palace root by relative path).
- Copies match their git blobs. **No audio anywhere in the folder.** The song's name is in none of the piece's own files; it is in the copied project script's docstring, already tracked in the project.

**Does the claim hold against the script? For this cut, yes.** The script joins six stills and a black frame with a duration each; no zoom, pan, crossfade or pulse. True of cut 2 as well.

**"Crossed" claims more than one cut of stills can show, in three ways** (each verified by the challenger in the project's files):
- Motion has already met the song's clock elsewhere in the project: the M2 motion comic (2026-06-17, `proofs/m2-motion-comic/m2-report.md`), on the synthetic storyboard, not these six boards.
- Time reached these six boards before this cut: the animatic of 2026-06-23 played them on a beat-locked timeline.
- An animatic is, by definition, stills plus timing; the project's own ladder is storyboard, animatic, motion.
So the picture's title, "into the cut", is fine; `lines.md`'s title has lost its scope; and the caption's "only time has crossed so far" is false of the project. The honest framing: the cut is the animatic rung, where time crosses alone. That makes the claim stronger, because it rests on the project's own ladder.

**Smaller words:**
- "The song sets each hold": the song gave the grid and the drop; someone chose 16, 8, 4, 8, 16, 16 on it.
- "The changes quicken toward the drop": 16, 8, 4, then back to 8 as board 04 holds a bar into the drop.
- "I did not find that rule written down": it is at `Projects/BLUELINE/BLUELINE — baton.md` line 73.
- Crops understated: the top tier keeps about 56% of the width of the two landscape boards (01, 05); in the bottom row board 06 keeps about the central 47% of its height. Unsaid: in the real cut the four portrait boards appeared whole, pillarboxed in black.

**The bottom row** reads as film, more exactly as an editor's timeline, not as a comic tier. The real tension is in the argument: the page says a comic already draws time as width. What the cut changed is who holds the clock. The leaked sentence says it better than the title: "Time is externalized". Taste offer, untested: "the clock" for "time".

**The leak** is verbatim at `Projects/BLUELINE/BLUELINE — The Page.md` line 38, and its second half is used as it means. Lost from its context: that page maps the gutter to the duration, where the piece deletes gutters and maps width; and its point is that the animatic "flattens" the page, which the project means to stop doing. One honest-line sentence should say both.

**Specialist passed over? Partly.** The maker read `make_cuts.py` with regular expressions; the project's current instrument, `tempo-map/cut.py`, rebuilds cut 1 frame for frame and would have given the project work. A silent loop of the six boards changing on the grid, with a visual beat and no audio, would show "the clock is not yours" as time itself. Whether a silent loop loses too much without the song is not verified.

**Required, all words:**
1. Scope the claim: `lines.md`'s title to the picture's scope; replace "only time has crossed so far".
2. A clause saying BLUELINE is a music video told in comic panels, so "the song" arrives with a bridge.
3. "Each hold is counted in the song's beats"; quicken, then hold one bar into the drop.
4. Cite the baton's line for the no-audio rule; 13 ms.
5. Own in the honest line: the prompt's blood; the crop shares; the pillarboxing; the leak's gutter mapping and "flattening".

**Optional:** "ON THE PAGE" → the anchor's word, since these boards were never on one page; mute the boards further so the widths lead and the face less; "clock" for "time".

**Page offers:** `[[deepens]]` is a link type typed as a wikilink; "a wider panel simply lasts longer" is the line Graphic Storytelling has corrected; the closing note waits on what Graphic Storytelling now carries; "Frame Designer pushes a frame toward film" finds no support on Frame Designer's page (moderate confidence); the page could say its cinema has two parts that can travel separately. For BLUELINE: the timing note says board 05 holds through the one-bar breath, and it is board 04; its rows are exact beat times though it says frame-rounded; a docstring's "about 0.9 s" is 1.008 s.

**To the next maker:** scope the verb to the instance you drew. Before you write "so far" about a project, read its list of proofs. When a neighbour's sentence says your claim more exactly than your title does, let it.

## The maker checked the challenger's claims before remaking

2026-11-29. All held when the maker read the project's files itself: the ladder, the M2 motion comic, the 2026-06-23 animatic, baton line 73, 13 ms, the crop shares, the prompt's blood, the leak's context. One correction to the challenger: all six boards were pillarboxed in the real cut, not only the four portrait ones. The cut is now placed through `plan()` in the project's `tempo-map/cut.py` as a second route, with the note that both routes read their beats from one script, so it is one witness.

## Second verdict, on the remake (`clock-not-motion`) — keep, no fix needed

Same challenger, reading cold at 1000 px first.

- The eye still goes to the title, "clock" in red. Board 06's face is still the strongest picture and is no longer louder than the claim: the title states it plainly and the face's black is greyer. Keeping the centre crop is sound; the honest line states what the prompt asked for and what a reader may see.
- "The clock" reads without the caption: the top row's "each lasts as long as you look" sets the contrast, and beat counts, a seconds ruler and a film strip sit under the title.
- The heavier mute (30%) did not cost legibility; all six boards read.
- **Pillarboxing: the challenger was wrong and the maker right.** `make_cuts.py` scales each board to fit 1920×1080 and pads; a 1216×832 board scales to 1578×1080.
- The tempo-map route: the copied files match their git blobs; the assert passes; frames [0, 91, 272, 363, 408, 499, 680, 862].
- Scratch rerun byte-identical for `timing-v2.json`, the SVG and the PNG. `shop check`: 4 match; the 6 board copies in `project/` unaccounted, as before. No audio.
- 41 words and 14 numbers, counted from the image.
- No overclaim left that it could find.

Still true and owned: at phone width only the title and the widths survive; 55 tokens is a little over fifty. Not verified by anyone: the rendered cut itself.
