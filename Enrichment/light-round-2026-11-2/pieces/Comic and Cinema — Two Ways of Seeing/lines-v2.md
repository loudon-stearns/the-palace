# Comic and Cinema — Two Ways of Seeing — the clock, not motion (v2, the remake)

*The first version's words are in `lines.md`, and its files are `time-not-motion.*`, kept as they were. This is the one remake after `challenge.md`.*

**Title:** In the animatic, the clock crossed alone

**Caption:** BLUELINE is a music video told in comic panels, so its boards end up cut to a song. Read as storyboards, the six boards have no clock, and each lasts as long as the reader looks. In the project's first cut with sound, each board is held for a counted run of the song's beats: 16, 8, 4, 8, 16 and 16, chosen on the song's grid. The changes quicken, the fourth board holds one bar into the drop, and the fifth lands on it. No board moves. This is the project's animatic rung, between storyboard and motion, and there the clock crosses the seam without motion. A comic already draws time, as width; what changed in the cut is who holds the clock. The seam is the page's own idea. Reading this cut as "the clock, not motion" is mine, from how the cut was made.

**What is real and what is a choice**
- **The scope is this cut, not the project.**
  - The project's own ladder runs "storyboard, animatic, motion, impact, a cut locked to the beat" (`BLUELINE — scroll.md`, § Where this is going).
  - This cut sits on the animatic rung, and an animatic is stills plus timing.
  - Motion has met the song's clock elsewhere in the project. The M2 motion comic of 2026-06-17 (`proofs/m2-motion-comic/m2-report.md`) made held panels breathe, parallax and run their flow field as "a pure function of the song playhead". It did this on a synthetic eight-shot storyboard, not these six boards.
  - The clock reached these six boards before this cut. The animatic of 2026-06-23 (`proofs/animatic/animatic-report.md`) played them from a live Set, 8 beats a board.
  - I read all three myself. The challenger found them.
- **The holds are the script's, not the song's alone.** The song gave the grid, 127 BPM, and the drop at beat 132. Someone chose the run lengths on that grid when the cut was made. They are the beats written in `make_cuts.py`.
- **The times are derived two ways from one source.**
  - `make_v2.py` reads the beats, the tempo, the 24 fps rate and the beat-88 in-point out of the copied `make_cuts.py`, and places each cut by that script's rule.
  - It then places the same boards through `plan()` in the project's current instrument, `tempo-map/cut.py` with `tempo_map.py` (copied, @ 5426e608), on a one-tempo map. It asserts that the frames are equal: 0, 91, 272, 363, 408, 499, 680, 862 (`timing-v2.json`).
  - Holds: 3.792 s of black, then 7.542, 3.792, 1.875, 3.792, 7.542 and 7.583 s, 35.917 s in all, with the drop at 20.792 s.
  - Both routes read the beats from `make_cuts.py`. Nobody has measured the frame boundaries in the rendered cut, so these are the holds the script asks for.
- **"No board moves"** is read from `make_cuts.py`. It joins six stills and a black frame end to end, with a duration each. Its only video filters scale, pad, set the pixel format and set the frame rate: no zoom, pan or crossfade. I have not watched the cut; it stays on the Mac that made it.
- **The crops are mine.** They are centre crops, with shares from `timing-v2.json` (`kept_share`).
  - In the top tier, landscape boards 01 and 05 keep 55.7% of their width, and the four portrait boards keep 84.1% of their height.
  - In the bottom tier, 01 and 05 are whole. 02 and 04 keep 93% of their height. 03, the leap, keeps 53% of its width. 06 keeps the central 46.6% of its height.
  - The real cut showed every board whole on a 1920 × 1080 frame, pillarboxed in black. All six are narrower than 16:9, the landscape ones (1216 × 832) too.
- **The bottom tier draws time as width.** That is the comic's own device, borrowed to picture the cut: one second is 25.6 px of the 1000 px band for every board. It sits on a film strip so it is not read as panels of different widths: sprocket holes, no gutters, hairline cuts and a seconds ruler.
  - The top tier's panels are all one width with equal gutters, so no width there is a time.
  - These six boards were never laid on one page. "As storyboards" is the anchor's word. Laying them evenly is my choice.
- **Cut 1 is one of two, and it was chosen.** The picture says so on its label. The 2026-10-29 morning made two blind cuts, and BLUELINE's baton records that cut 1, on the Set's own grid, was picked.
  - Cut 2 held every board 4.0 s, the animatic's own 8 beats at 120 BPM. Its fifth board landed 1.0 s before the drop (frame-rounded, `timing-v2.json`).
  - In both cuts the clock holds every board, so the claim does not rest on the choice. Cut 1 is drawn because its holds vary, which shows the clock.
  - Neither cut is final. The baton plans one finish over the six boards and a new cut on the Set's tempo map.
- **The mute.** Every board has 30% paper laid over it, the same in both tiers (`MUTE`, up from 18% in v1), so the widths and the title lead.
- **What a reader sees in boards 05 and 06.** I looked at both at 1000 px.
  - Board 05: a man in a dark jacket crouches on littered pavement beside a woman lying on her back, eyes closed and one arm out. In the bottom tier, figures stand in the street behind them.
  - Board 06: her face, seen from above, with her head back, eyes closed, mouth open, hair spread and black ink spatter across it.
  - The board record's prompt for 06 asks for "drops of blood and sweat falling down toward her face" and calls her dying. I judge that nothing on the board reads plainly as blood, since it is all black ink. A reader who has just seen the body may read the spatter as blood.
- **Where the eye lands.** At 1000 px the eye goes first to the title, the largest type, with "clock" the only red. Board 06's face is still the loudest image, at the right end of both rows.
  - I weighed a different crop for 06 in the bottom row and kept the centre crop that every other board has. A crop chosen to hide the face would make one board unlike the rest without saying so, and the face is what the project's board shows.
  - The heavier mute lowers the face against the title. It does not make it quiet.
- **Words in the picture.** 41 words plus 14 numbers, 55 in all, counted by `make_v2.py`. That is over fifty if the numbers count.
- **Size.** The PNG is 2000 × 1196. At 375 px the title reads, and the widths survive as shapes; the labels do not.
- **No sound.** BLUELINE's baton, line 73: "Unreleased music stays off the palace. The repo is public: no song audio". The folder holds no audio.

**Leaking in:** [[BLUELINE — The Page]], line 38: "Time is externalized: panels arrive on the beat instead of the eye choosing when to move."
- That page maps the comic's gutter to a duration, where this piece removes the gutters and maps each board's width to its hold.
- Its point is also that the animatic "flattens" the page to one full-screen shot at a time, and that the project means to stop flattening it. The cut drawn here is that flattened form, the rung the project means to leave.

**Anchor:** "storyboards in the comic way"

**Made with:** the hand (BLUELINE's six boards; the beats and rule of its `make_cuts.py`, checked against its `tempo-map/cut.py`) → Drawn SVG (`make_v2.py` draws; `rasterize.mjs` sets it in IBM Plex Mono through Playwright's Chromium at 2×).

**Not for the bundle:** `project/`, `make.py`, `make_v2.py`, `rasterize.mjs`, `timing.json`, `timing-v2.json`, both SVGs, `time-not-motion.png` (v1), `jobs.json`, `provenance.json`, `challenge.md`, `lines.md`, this file. Only `clock-not-motion.png` travels, at about 1.4 MB.

**Offered for the page:**
- "It [[deepens]] [[Graphic Storytelling]]" is a link type typed as a wikilink.
- "a wider panel simply lasts longer" is the line Graphic Storytelling has corrected.
- The closing note waits on the McCloud taxonomy and Chion, which Graphic Storytelling now carries.
- The page treats cinema's motion and its duration as one, and this cut shows they can travel apart.

**Offered for BLUELINE:**
- Its timing note says "Board 05 holds through the one-bar breath (beats 128–131)". By its own table it is board 04 (beats 124–131), and its cut notes say "the plummet holds", which is board 04.
- The timing note says it is "rounded to the nearest frame". Its cut 1 rows are exact beat times; only the end row is frame-rounded. The largest gap is 13 ms, at board 06 (`timing-v2.json`). My v1 notes said 12 ms, which was wrong.
- In `make_cuts.py`'s docstring, "misses the drop by about 0.9 s" is 1.0 s by its own rule.
