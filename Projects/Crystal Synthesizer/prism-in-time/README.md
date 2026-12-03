# The prism in time, from the phonon curve

Built 2026-12-03 (steward cycle 17), on the adopted plan's third move: make Fire a
dispersion stage from the real phonon dispersion relation, so a strike arrives
frequency by frequency the way a prism spreads colour.

Until now Fire delayed each mode by `log2(ratio)`: an even arpeggio, the same shape
for every mineral. Now the delay comes from the curve on the home entry, the chain's
`ω = ω_top |sin(ka/2)|`. Its group velocity is `v_g = √(1 − (ω/ω_top)²)`: steep near
the zone centre, flat at the zone boundary. Each mineral's top mode is placed at the
boundary, and a mode lags by `1 − v_g`, scaled so the fundamental lands first (0)
and the top mode last (1). The mineral's optical dispersion still sets how wide the
whole fan is; the phonons now set its order and spacing.

| file | what it is |
|---|---|
| `prism.py` | renders the comparison from the plugin's own sketch, old law against new |
| `prism.json` | every mode's arrival in ms at Fire 300, old and new, and its place on the curve |
| `prism.svg` | left: every mineral's modes on the curve; right: when each lands, old (hollow) and new (filled) |
| `prism.wav` | each mineral at A2, Fire 300: old law, then new. Diamond, fluorite, emerald, ruby, amethyst, topaz, labradorite |

## What it found

Arrival of the top mode, and of the mode before it, at Fire 300 ms:

| mineral | old law | new law |
|---|---|---|
| Diamond | 195, 217 | 184, **300** |
| Fluorite | 36, 63 | 10, 48 |
| Emerald | 115, 166 | 23, 96 |
| Ruby | 94, 121 | 50, 123 |
| Amethyst | 234, 271 | 29, 89 |
| Topaz | 216, 248 | 37, 96 |
| Labradorite | 306, 338 | 29, 82 |

- **Diamond is the only slow prism.** Its modes span 1 to 1.65, so all of them sit
  on the flat part of the curve and each lands well after the last: 0, 74, 133,
  184, 300 ms. The same compression the entry calls diamond's (the densest partial
  spectrum of the palette) is what makes it unfold.
- **Every other mineral lands almost at once, then its top mode drags.** Labradorite's
  first six modes arrive inside 13 ms, then two stragglers at 29 and 82. Amethyst's
  first six inside 9 ms. A wide spectrum puts most modes on the steep part of the
  curve, where they travel fast.
- It echoes the ring finding (only diamond is a bell): the mineral whose modes are
  crowded near the zone boundary is the one that both rings and unfolds.

## What this is not, yet

- One acoustic branch with the top mode at the zone boundary is a model, my choice.
  Most of the plugin's modes are optical or zone-boundary phonons from several
  branches (`../linewidths/README.md`), and a zone-centre optical mode barely travels
  at all. This uses the home entry's textbook chain to order the arrivals; it does
  not compute each mineral's own branches.
- Fire still delays each mode's strike. The strike's broadband click itself does not
  chirp through the curve yet; that is the other half of this move.

## Shown in the CRT (cycle 18, 2026-12-03)

The CRT's fan had kept the old law: it spread its rays by `log2(ratio)` while the
sound followed the curve. Now `plugin/ui/visualizer.js` carries the same `lag`, and
each ray leaves at the angle of its arrival: colour still says pitch (red the
fundamental, violet the top), angle now says *when*. Diamond's rays spread evenly
across the fan; labradorite's bunch beside the beam. Top left of the glass, the
curve itself, `ω = |sin(ka/2)|`, with each mode a bead where it sits, lit as its
strike lands: diamond's beads crowd the flat end, labradorite's climb the slope.

`crt/` holds the face at four moments of its demo: diamond 80 ms and 300 ms into a
strike at Fire 260 (the top ray not lit, then lit), labradorite 150 ms and 500 ms
at Fire 150. The face page had gone blank since VST Template's 2026-11-13 change
(the editor shows the CRT only if `window.editorVisualizer` exists when it lays
out); `plugin/ui/build_face.py` now hands it a stand-in. The real plugin was never
affected: `ui.py` names `CrystalScope` itself, and the rebuilt plugin's page
carries the new fan.

The three engines (`plugin/reference/sketch.py`, `plugin/src/Algorithm.h`,
`plugin/ui/crystal_engine.js`) carry the same `lag`, and agree to 3–5 × 10⁻⁸ of
peak on all five paths. The plugin builds and passes verify; it is not installed,
because Live was open.
