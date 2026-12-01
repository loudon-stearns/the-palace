# Counting rule — written before the second artifact is counted

Written 2026-11-30, after Murmuration (7e2aa52b) was read and before Frustration's
review mock (VST Template proofs/2026-10-21-ui-directions/frustration-review.png) was counted.
Hashed with `shasum -a 256` into counting-rule.sha256 right after writing; not edited after.

One rule, applied to both artifacts.

## Review side: an input is a note box

- Count each box a reviewer can type a note into (a moment's textarea). One moment = one note box.
- Do not count the pins (◇/◆): a pin only opens its moment's note box.
- Do not count the panel's buttons (Copy for Claude, Download, Hide, Clear all, Send, the ◇ Review tab).
  They are reported beside the count, as a second number, never added into it.

## Artifact side: a control is a thing on the artifact's own page that a player sets

- Count each slider, knob, button, checkbox and toggle once.
- A segmented choice (several buttons for one setting, e.g. 40 / 64 / 96) counts once: it is one setting.
- Do not count the review layer's own tab, pins or panel.
- Do not count read-outs (value boxes beside a knob) unless they are also typed into; if they are, say so and do not add them.
- Gestures on a canvas (drag, click) are not controls under this rule. They are counted and stated
  beside the headline as a second number, so a reader can add them.

## Source of each count

- Murmuration: the HTML at git 7e2aa52b (the last version before deletion), read by script.
- Frustration: the parameter table and the editor engine at the commit that made
  frustration-review.png, read by script; checked by eye against that PNG.
