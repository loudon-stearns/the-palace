# The test that can kill the claim — written before any render

Written 2026-11-30, before either render below was run. Its SHA-256 is recorded in `prediction.sha256` and printed in the run log.

## The claim under test (mine, from reading Manim CE 0.20.1's `scene/scene.py`, `get_moving_mobjects` and `begin_animations`)

At the start of each play or wait, Manim paints once, as a still background, every mobject that comes in the scene's list before the first one that is animated or carries an updater. Only from that one onward is redrawn each frame. So in the original a94481f0 `sync-arriving.py`, the arrows (`row`, added before `driver`) and the R arrow (added before the HUD) were painted into the still and froze; the order, not "a foreign updater" as such, froze them.

## The two renders

- `original.py`: `git show a94481f0:"Kuramoto Coupling/sync-arriving.py"`, byte for byte (SHA-256 628c9b8c…2b36).
- `swapped.py`: the same file with one change of order only: `driver = Mobject()` and `self.add(driver)` are moved to just before `self.add(row)`, so the driver is first among the dials in the scene's list. `driver.add_updater(update_all)` stays where it was. Nothing else changes (`diff original.py swapped.py` is printed in the log).

Both rendered with the installed Manim CE 0.20.1, `-ql` (854×480, 15 fps), `--disable_caching`, one after the other, no TeX (the script has none).

## The pixel-diff rule

Frames taken by exact index at 15 fps: n = 0 (0.0 s), 9 (0.6 s), 15 (1.0 s), 300 (20.0 s), 525 (35.0 s).

Two crops, in 854×480 pixels (60 px per scene unit, origin at (427, 240)):
- **row**: the eight dials, x 105–750, y 168–240.
- **R**: the order-parameter dial, x 355–500, y 300–444.

A pixel has changed if any RGB channel differs by more than 16 (of 255). For a pair of frames, f = changed pixels / crop pixels.
- **frozen** if f < 0.001
- **moving** if f > 0.01
- **inconclusive** otherwise

## Prediction

| render | crop | 1 s ↔ 20 s | 20 s ↔ 35 s | 0 s ↔ 0.6 s | 0.6 s ↔ 1 s |
|---|---|---|---|---|---|
| original | row | frozen | frozen | moving | frozen |
| original | R | frozen | frozen | moving | frozen |
| swapped | row | moving | moving | moving | moving |
| swapped | R | moving | moving | moving | moving |

The 0 s ↔ 0.6 s column is a second, smaller claim: the original's 0.5 s FadeIn animates the title, first in the list, so everything was redrawn during it, and the freeze began near 0.5 s, not at t = 0.

## What kills the claim

If **swapped, row** reads frozen (or inconclusive) on 1 s ↔ 20 s or 20 s ↔ 35 s, the claim is dead: the order is not what froze the arrows. Then I stop, build no loop, and report.

If **original, row** does not read frozen on those two pairs, the re-render does not reproduce the recorded bug, and the test says nothing; I stop and report that too.
