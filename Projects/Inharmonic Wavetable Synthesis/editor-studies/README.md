# editor-studies — the editor's front door

The plan's sixth move: build both ways into the Wavetable B editor as small studies, and let hands and ears choose. [[The Curve Is the Material]] argues the front door should be a library of physics families with a knob each, and freehand drawing the back room. This page puts both doors side by side and gives them a test.

`front-door.html` — one box, two tabs, one voice (24 partials at 220 Hz, 1/n levels, the lesson's strike):

- **draw the line**: drag across the box; smooth, flatten. Drawing starts from whatever line is there, so a family can be the first sketch.
- **pick the physics**: stiff string (B), log stretch (α, below zero it squeezes), drum membrane (depth, and Bessel order m = 0, 1, 2), free bar (depth). Each shows its formula twice, in symbols and in words.
- **the test**: pick a material (or one at random), hear it, match it by ear with either door, and log it. The log keeps the material, which door you used, how far off you ended (cents, weighted 1/n like the voice), the time, the edits and whether you looked at the target's line. It stays in the browser; "copy the log" puts it on the clipboard.

The four materials are measured, from `../trajectory-library/`: piano A2 and C6 (their fitted stiffness curves), the vibraphone and the bell (their modes filed by rank). Edit `front-door.template.html`, then run `python3 build_front_door.py`. `?tab=…&fam=…&v=0..1&m=…&target=1..4&show=1&score=1` opens a set state; that is how `shots/` were taken.

`render_tour.py` writes `family-tour.wav`, 24.5 s: the flat line, each family at a middle setting, then the bell beside the family closest to it.

## What the build measured (2026-12-07)

The best each family can do on each material, over its whole knob (weighted rms cents off; the flat line for scale):

| material | flat | string | log | membrane | bar |
|---|---|---|---|---|---|
| piano A2 | 11 | 0 | 6 | 8 | 11 |
| piano C6 | 263 | 0 | 147 | 176 | 112 |
| vibraphone, by rank | 780 | 780 | 665 | 393 | 780 |
| bell, by rank | 1086 | 1086 | 920 | 593 | 1086 |

- The string family matching the pianos to 0¢ is partly circular: those targets *are* stiffness fits. Against what was measured, the fit is off 2.2¢ rms on A2 (23 partials) and 5.2¢ on C6 (11 partials). The string family really does reach a piano.
- No family reaches the bell or the vibraphone. Filed by rank, both lines sit far below the flat line (the bell's slots 3 to 17 are 1050 to 1700¢ flat), and every physics family except the squeezed log bends up. The closest is the membrane at m = 2, full depth, still 593¢ off.
- The stretched display hides that gap: on the box, membrane m = 2 looks nearly on the bell. The score is the truth, not the picture.

So the library is a front door for strings, and drawing is the only door to the bell, as the families stand. Two ways to change that, not built: filing the bell by Nearest instead (its line then sits near the flat line, where a family could reach it), or adding a family whose modes crowd in, as a bell's do.

Not checked: nobody has listened to either door, and the matching test has never been run by a person. The page has run only in headless Chrome (drawing and scores, not sound). Wider than 600 and at 390 it lays out; Safari and Firefox are untried.
