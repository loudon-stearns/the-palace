# Comic and Cinema — Two Ways of Seeing — time, not motion

**Title:** What crossed was time

**Caption:** BLUELINE's six boards, drawn two ways. As a comic strip they have no clock, and each lasts as long as the reader looks. In the project's first cut with sound, the song sets each board's hold: 16, 8, 4, 8, 16 and 16 beats, so the changes quicken toward the drop and the impact lands on it. But every board in that cut is still a still. What crossed the seam there was time, not motion. The move is the page's: the comic way is storyboarded, then pushed toward the cinematic. That only time has crossed so far is my reading of how the cut was made.

**What is real and what is a choice**
- **The boards are the project's, unchanged.** They are the six animatic boards, `Projects/BLUELINE/proofs/animatic/boards/01–06.png`, byte-identical to commit 2dbd5172 and copied into `project/boards/`. Each is shown in greyscale, centre-cropped to its slot, with 18% paper laid over it (`MUTE` in `make.py`) so the words lead. The mute is the same in both tiers. The crops are my choice: the top tier trims the edges of each board, and the bottom tier cuts each board to a vertical slice as wide as its hold. Board 03, the leap, keeps only a narrow band of the legs.
- **The times are derived, not typed.** `make.py` reads the beats, the tempo (127 BPM), the frame rate (24 fps) and the in-point (beat 88) out of the project's `make_cuts.py` (copied, from commit 4588d2d6). It places each cut by that script's own rule: frames from the in-point, rounded once to a whole frame. Results are in `timing.json`: holds of 3.792 s of black, then 7.542, 3.792, 1.875, 3.792, 7.542 and 7.583 s, for 35.917 s in all, with the drop (beat 132) at 20.792 s. Holds of equal beats differ by a frame (7.542 against 7.583 s) because each cut is rounded on its own.
- **The bottom tier draws time as width.** That is the comic's own device, borrowed to picture the film. One second is 25.6 px of the 1000 px band, the same for every board. To keep it from reading as panels of different widths, it sits on a film strip: sprocket holes, no gutters, hairline cuts, a seconds ruler under it and the beat counts above the ruler. The top tier's panels are all one width with equal gutters, so that no panel's width can be read as its time.
- **"Each board lasts as long as you look"** is the page's comic way ("you supply the motion, the time") put plainly. On a real page, a panel's shape and contents also pace the eye. These six were laid out evenly so that nothing on the page tier is a clock.
- **Cut 1 is one of two, and it was chosen.** The picture says so where the eye reads the tier ("1 OF 2, THE ONE PICKED"). The 2026-10-29 morning made two blind cuts, and the project's baton records that cut 1, on the Set's own grid, was the one picked. Cut 2 held every board 4.0 s (`timing.json`, `cut2_holds_s_for_comparison`). In cut 2 too, the clock sets every hold, so the claim does not depend on the choice. Cut 1 is drawn because its holds vary with the song, which makes the clock visible. Neither cut is final: BLUELINE's baton plans one finish over the six boards and a new cut on the Set's tempo map.
- **"The boards stay still"** is read from `make_cuts.py`. It concatenates the six PNGs with a duration each, and its only video filters scale, pad, set the pixel format and set the frame rate, so no board moves inside its hold. I have not watched the cut itself: it stays on the Mac that made it, because the song is unreleased.
- **"drop" and "black"** are my labels. The drop is beat 132, where the cut notes put it from the song's per-beat loudness and where `make.py` asserts board 05 lands. "black" is the cut's 8-beat lead-in before board 01.
- **No sound.** The piece carries none of the song. This follows the project's rule, as the coordinator gave it on 2026-11-29: its only public rule is its music, so no song audio. I did not find that rule written down myself.
- **What a reader sees in boards 05 and 06.** I looked at both at 1000 px.
  - Board 05: a man in a dark jacket crouches on cracked, littered pavement beside a woman who lies on her back, eyes closed and one arm out. In the bottom tier, figures stand in the street behind them.
  - Board 06: a woman's face, seen from above, fills the panel, with her head back, eyes closed, mouth open, hair spread and black ink spatter across it.
  - Nothing reads as blood, because it is all black ink. A reader sees a woman who is unconscious or dead. The project's prompts call her dying.
- **Where the eye lands.** At 1000 px, the first thing is the title, set largest with "time" the only red. The loudest image is board 06's face, at the right end of the film strip. A reader may land there first, then on the strip's widths, which are the claim drawn.
- **Words in the picture.** There are 40 words plus 14 numbers (54 tokens, counted by `make.py` into `timing.json`), a little over the fifty I aimed for if the numbers are counted.
- **Size.** The PNG is 2000 × 1196 for a 1000 px band, and everything reads there. At phone width (375 px) only the title reads; the labels and beat counts are too small.

**Leaking in:** [[BLUELINE — The Page]]: "Time is externalized: panels arrive on the beat instead of the eye choosing when to move." The boards and the cut are [[BLUELINE]]'s, from `proofs/animatic/` and `proofs/2026-10-29-daily-page/`.

**Anchor:** "storyboards in the comic way"

**Made with:** the hand (BLUELINE's six boards and the beats and rule of its `make_cuts.py`, read, not rerun) → Drawn SVG (`make.py` draws the two tiers, the strip and the ruler; `rasterize.mjs` sets them in IBM Plex Mono through Playwright's Chromium at 2×).

**Not for the bundle:** `project/` (copies of BLUELINE's files), `make.py`, `rasterize.mjs`, `timing.json`, `time-not-motion.svg` (it embeds the board crops; the PNG is the piece), `jobs.json`, this file. Only `time-not-motion.png` travels, at 1.4 MB.

**Offered for the page, from the reading (unchanged since 2026-11-17):**
- § Why it lives in the palace: "It [[deepens]] [[Graphic Storytelling]]" links to a page that does not exist; the link type was typed as a wikilink.
- § The comic way: "a wider panel simply lasts longer" is the strengthening that [[Graphic Storytelling]] has since corrected ("a wider panel can read as a longer moment, though he says a panel's contents set its time more than its shape").
- The closing note waits on the McCloud taxonomy and Chion. [[Graphic Storytelling]] now carries both, so the note may be stale.
- For BLUELINE, not this page: "BLUELINE — proof — 2026-10-29 timing" says every cut time is "rounded to the nearest frame". Its cut 1 rows are exact beat times (3.780 s, not 3.792 s). Only its end row (35.917 s) is frame-rounded (`timing.json`, `timing_table_check`). The difference is at most 12 ms.
