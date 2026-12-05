---
title: README
born: 2026-12-05
links:
  - target: "[[VST Template]]"
    type: connects-to
    label: plugin-of
forward_vector: "I am the front door of Transport Click, VST Template's worked example of following the host's playhead: a click on every beat that starts, stops and locates with the song."
---

# Transport Click

A click on every beat while the host plays, silent while it is stopped. It is the template's worked example of the playhead hook (`machinery/src/Playhead.h`), as Simple Synth is of MIDI notes.

- **Tempo** (40–240 bpm): the click's own beat, counted from the host's zero. It does not follow the host's tempo, so the host check can hear the knob move.
- **Level** (dB).
- **Accent**: the bar's first beat clicks an octave higher (2 kHz). The bar's length is the host's time signature.

How it follows the host: once a block it is handed the host's time and whether it is playing. Between those calls it counts its own time a sample at a time. A call resets its idea of the beat only when the host has jumped (by more than 1 ms) or just started, so a hair of difference between the two clocks never clicks twice. Landing exactly on a beat clicks at once, and landing between beats waits for the next one.

Its beat comes from the host's seconds and its own tempo, so under a host tempo that changes during the song it drifts from the host's bars. A plugin that has to stay on the host's bars should count from the host's beat position, which the playhead doesn't carry yet.

## Checked

`./plugin.sh verify`: five paths (plays from zero; stops and plays on; locates to 10.25 s; 3/4; jumps back exactly onto a beat), each matched sample for sample between the sketch and `Algorithm.h` (3e-8 of peak), and the real plugin to one 16-bit step. pluginval at strictness 5, auval, and the host check on the installed VST3 and AU, where the host check's transport playing from zero is what makes it sound. The picture of where each click lands is `proofs/2026-12-05-playhead/transport-click-paths.png`.
