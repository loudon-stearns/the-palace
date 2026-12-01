# Preregistration — Steer the Generator

Written 2026-11-30, before the ruler is re-run and before any plot is drawn.
I have already read every number in the four verdict JSONs, in Part one. This rule is written before the
re-run and the plot, not before I saw the numbers. Anyone reading this should hold me to that.

## What is compared

Each test's gap is the warped frame's score minus the seed-lock frame's score, on the same comparison
the BLUELINE script made:

| row | test | warped frame | seed-lock frame | what each is scored against |
|---|---|---|---|---|
| 1 | M3, 482 px, naive warp | renders/B_warped.png | renders/B_seedlock.png | renders/A.png |
| 2 | M3.5, 482 px, corrected warp, fill 1 | renders-gtf/B_warped_gtf.png | renders-gtf/B_seedlock.png | renders-gtf/A.png |
| 3 | M3.6, 482 px, corrected warp, fill 2 | renders-sweep/B_t100_warped.png | renders-sweep/B_t100_seedlock.png | renders-sweep/A.png |
| 4–7 | M3.6 at 290, 169, 96, 48 px | renders-sweep/B_t{060,035,020,010}_warped.png | ..._seedlock.png | renders-sweep/A.png |
| 8 | M3.7, six-frame chain | mean over the 5 neighbour pairs, warped row | same, seed-lock row | each frame's neighbour |

Primary score: embed_cos (consistency_ruler.py, ResNet18). Second score: color_corr (same file).

## The yardstick

Rows 2 and 3 are the same test: the same 482 px pose, the same prompt and the same seed-lock frame
(byte-identical). The warp is also the same, by the same function on the same N_A and flow. They differ
only in the fresh random fill of the cells no source reached. The yardstick is the size of that one
difference, on each score: |gap(row 3) − gap(row 2)|, as measured in my re-run (or, if the ruler cannot
be re-run without a download, from the verdict JSONs).

It is one measured difference between two fills. It is not an error bar, a spread or a noise floor, and
it will not be drawn as a band. It will be drawn as the two dots of rows 2 and 3, joined.

## The rule

- A gap is **ahead** if it is > 0 and **behind** if it is < 0. Nothing is called a tie by sign.
- A gap is **within the fill difference** if |gap| ≤ the yardstick on that score, and **beyond** it if |gap| > the yardstick.
- Row 3's own gap is counted like the others. Rows 2 and 3 are both counted, as two tests, and the caption says they are one test made twice.
- I count on embed_cos first. On color_corr I count by the same rule with color_corr's own yardstick, and I report both counts.
- I report every row. I drop none and add none.
- The six-frame chain (row 8) is a different kind of comparison, neighbour to neighbour rather than to frame A. It is shown and labelled as that, and it is counted with the rest.
