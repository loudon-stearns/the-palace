# Constellation study — 2026-11-29

Loudon, 2026-11-17: "look in the constellation for places where text collides and re-space and modify layout for clarity of all the information … show me a few versions of the constellation that try different solutions and I can pick one before we move forward with anything else."

The live page (`../rational-hearing.html`, 0.3.1) is untouched. Three study copies sit here, each the whole page with only the ladder changed.

- `constellation-a-tidy.html`: the handout's shape. Lines stop at each numeral's own box. Each interval label slides along its line to its clearest spot, and each note letter takes the clearest of eight spots around its number. Partial 6 moved up 10 units, off the -6 line. The prime columns have faint guide lines, and the ×2 ×3 ×5 heads are larger.
- `constellation-b-stars.html`: each partial is a disc with its note letter inside, under the number. The crowded places are opened up: 6 sits clear above the -6 line, 8 to 9 has room for M2, and 15 is lower so M7 and M2 leave 8 at different angles. It is taller (560 × 880).
- `constellation-c-wide.html`: A's layout on a wider canvas (720 × 820, columns 150 apart). The ladder panel grows to 600 px on wide screens.

The bracket names follow the labels' new heights, and two that would touch are nudged apart. Sizes come from Projector mode, and the ladder rebuilds when it toggles.

## Files

- `ladder-solver.js`: the shared ladder, the placement solver and the brackets. `build.mjs` writes the three versions from the live page and one config each.
- `collide.mjs <page> <name> [query]`: finds every place where text touches (closer than 4 screen px, a line within 3 px), measured on ink and not the em box, at 1440 wide, in normal and Projector mode. It also shoots the ladder panel.
- `check-taps.mjs`: each version still plays. It taps P5, adds 5, toggles Projector and taps M3.
- `compare.html` / `constellation-compare.png`: the four ladders side by side.

## What was measured (2026-11-29)

| version | touches, normal | touches, Projector | with A as fundamental |
|---|---|---|---|
| now (0.3.1) | 6 | 6 | — |
| A tidy | 0 | 0 | 0 / 0 |
| B stars | 0 | 0 | 0 / 0 |
| C wide | 0 | 0 | 0 / 0 |

The six on the live page: lines running into the note letters C (at 2), G (3), E (5), D (9) and B (15), and the -6 line grazing the -3 label.
