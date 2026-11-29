---
title: "Action Potential Oscillator — tuning"
born: 2026-10-20
links:
  - target: "[[Action Potential Oscillator]]"
    type: connects-to
    label: tuning-for
forward_vector: "I am Action Potential Oscillator's record of what its steward's cycles taught it: a line for every cycle, a numbered item when a cycle taught something the next one should carry, and one for each change to the house its steward proposed, kept here until Loudon's review."
ledger: tuning
standards:
  for: "what each steward cycle taught Action Potential Oscillator about how it works"
  run: "one steward cycle"
  line: "- run · <date> · cycle <N> · nothing new | taught item N | proposed item N for canon"
  read: "the last 40 lines with run lines set aside, plus every line not yet paid, at the start of a cycle"
  writes: "the steward cycle (process-cycle.js), in the cycle's commit; a lesson the steward offers is filed straight in as an item tagged as its offer, and a canon edit it proposes as an item tagged as its proposal, which the page does not take in until Loudon's review"
  merge: union
  kept: git
  trim: never
---

# Action Potential Oscillator — tuning

What Action Potential Oscillator's steward cycles taught the page, and the changes to the house its steward proposed. The orchestrator grew this ledger on 2026-10-20, when a cycle first offered a lesson or proposed a change, and writes every line in it. A proposal waits here for Loudon's review; the page takes it in only on his yes. What a cycle leaves rough stays on the scroll's trail, and the scroll's Now lists what keeps recurring.

## From cycle 9 — 2026-10-20

1. Tune the crowd by tuning its fastest member, and compensate each neuron's frequency from what was measured (samples since it fired, the voltage it actually starts from), never from planned phase lengths; whole-sample spikes and a ringing recovery quietly break the prediction. *(offered by the steward, cycle 9)*
2. **Proposed for canon** · 2026-10-20 · [[Action Potential Oscillator]] · § Implementation Status, end of the 'Key implementation decisions' list · canon change owed *(proposed by the steward, cycle 9)*
   Why: The entry records the single neuron's tuning decisions but not the crowd's, and 'the lock lands on the note' is the fact a player needs first.
   Path: `Projects/Action Potential Oscillator.md`
   > - **Pitch anchor (Faust crowd, October 2026)**: a locked crowd plays its fastest member's pitch, so the rate spread is shifted until that member sits on the `freq` input. A wide spread then locks on the dialed note (110.09 Hz at every spread tested) instead of up to four semitones sharp. The scattered crowd sits flat and climbs onto the note as it locks. Frequency compensation in the crowd is now measured, not predicted: each neuron counts the samples since it fired and charges from the voltage it actually starts at. That leaves only the whole-sample period error (1.4 cents at 110 Hz).

- run · 2026-10-20 · cycle 9 · taught item 1, proposed item 2 for canon

## From cycle 10 — 2026-11-09

3. A spiking crowd fires too fast for a 60 Hz screen, so stream each neuron's place in its cycle (samples since it fired over its period) and redraw the waveform on screen from the knobs: the relative phases move at the speed the crowd agrees, which is the thing worth seeing. *(offered by the steward, cycle 10)*
4. **Proposed for canon** · 2026-11-09 · [[Action Potential Oscillator]] · § Implementation Status, after its first paragraph · canon change owed *(proposed by the steward, cycle 10)*
   Why: The entry says the crowd runs only in Faust; it is now an installed plugin, and that is the first thing a player needs to know.
   Path: `Projects/Action Potential Oscillator.md`
   > Since 9 November the crowd is also a playable instrument: **Action Potential**, a VST3/AU made from [[VST Template]] (`plugin/` in this bundle). It plays one to 64 Stage-4 neurons from MIDI. Its knobs are the membrane's mechanisms, and Crowd = 1 is the single neuron. Its screen draws the crowd as a 3D axon in slow motion: each ring a neuron, its girth the voltage, its colour the ion moving. Its C++ engine matches the sketch of `neuropulse.dsp` sample for sample.

- run · 2026-11-09 · cycle 10 · taught item 3, proposed item 4 for canon

## From cycle 11 — 2026-11-09

5. Before calling a per-sample cost cheap, time the engine alone, then time it with the suspected hot call swapped out; here one pow whose inputs rarely change was 60% of the cost and could be cached with bit-identical output. *(offered by the steward, cycle 11)*
6. **Proposed for canon** · 2026-11-09 · [[Action Potential Oscillator]] · § Open Questions, under the Signal-Rate CV Architecture question, after its 2026-10-24 'progressed' line · canon change owed *(proposed by the steward, cycle 11)*
   Why: The page asks what per-sample cost the crowd has and says it isn't stated anywhere yet; now it is measured.
   Path: `Projects/Action Potential Oscillator.md`
   >   — progressed (2026-11-09): measured on an M1 Max, the plugin's crowd costs about 17 ns per neuron per sample, so 64 neurons take 5% of one core at 44.1 kHz. Most of that is one `pow` in the charging step whose inputs only change when the pitch or a knob moves. Cached, the cost falls to 2%, with output identical to the bit (`plugin/bench/`). Coupling costs nothing extra: every neuron hears the crowd through one shared number.

- run · 2026-11-09 · cycle 11 · taught item 5, proposed item 6 for canon

## From cycle 12 — 2026-11-29

7. Before shaping a knob's taper, measure where its meaningful region sits across the keyboard and the other knobs: here the lock moved threefold per octave, so the fix was to divide by a small model of the lock point first and shape the curve second. *(offered by the steward, cycle 12)*
8. **Proposed for canon** · 2026-11-29 · [[Action Potential Oscillator]] · § Implementation Status, end of the 'Key implementation decisions' list, after the pitch anchor item · canon change owed *(proposed by the steward, cycle 12)*
   Why: This is the knob a player touches first, and its meaning changed. The entry should say what Coupling now measures and why.
   Path: `Projects/Action Potential Oscillator.md`
   > - **Coupling measured against the lock (plugin, November 2026)**: where a crowd locks moves about three times per octave, and with spike length, refractory time and leak. So the plugin predicts the lock point from the knobs every sample: a slow neuron falls behind by spread × period samples of charge, and each spike's sodium rise kicks it forward against the ramp's slope at threshold. The Coupling knob is a multiple of that point, and 0.5 is the edge of the lock anywhere on the keyboard. It is Kuramoto's own coupling-over-spread, and it gives the pulling-in the middle of the knob, where synchrony changes. Where it can't hold is the biology: when the spike and refractory time fill the whole period, no coupling can lock the crowd.

- run · 2026-11-29 · cycle 12 · taught item 7, proposed item 8 for canon

## From cycle 13 — 2026-11-29

9. To put a plugin in a browser, don't redraw its face: take the template's editor as written and swap only its JUCE bridge for a stand-in that feeds an AudioWorklet, and the knobs, the CRT and the drag on the glass come with it unchanged. *(offered by the steward, cycle 13)*
10. **Proposed for canon** · 2026-11-29 · [[Action Potential Oscillator]] · § Implementation Status, after the paragraph on the plugin (item 4) · canon change owed *(proposed by the steward, cycle 13)*
    Why: The forward vector wants the crowd heard; a link anyone can open is the widest door to it, and the entry doesn't say it exists.
    Path: `Projects/Action Potential Oscillator.md`
    > Since 29 November it also plays in a browser: `web/action-potential.html` in this bundle is the plugin's own editor and axon, with the crowd running in an AudioWorklet. Its engine is `Algorithm.h` rewritten in JavaScript, and it matches the sketch to 1.6e-13 of peak. Play it from the computer keys, the on-screen keys or MIDI; open it from STIGMERGY, since a page opened off the disk can't run the worklet.

- run · 2026-11-29 · cycle 13 · taught item 9, proposed item 10 for canon

## From cycle 14 — 2026-11-29

11. Before asking whether a detailed model sounds different from a simple one, fit the simple one's knobs to the detailed one's cycle, then compare band by band and up high. Here the difference lived only above 2 kHz, in the simple model's corners, and a locked crowd blurred them away. *(offered by the steward, cycle 14)*
12. **Proposed for canon** · 2026-11-29 · [[Action Potential Oscillator]] · § Open Questions, under the first question (when does the oscillator become Hodgkin-Huxley), after its 2026-10-24 'progressed' line · superseded by item 14 *(proposed by the steward, cycle 14)*
    Why: This is the page's oldest open question. It now has a measured answer, and the answer corrects the Population Dynamics hypothesis: a crowd averages away only the spike's fine detail.
    Path: `Projects/Action Potential Oscillator.md`
    >   — progressed (2026-11-29): 32 Hodgkin-Huxley squid neurons, played beside 32 Stage-4 neurons with knobs fitted to the squid's spike (`hodgkin-huxley/` in this bundle), match within 6–9 dB below 1.5 kHz alone, scattered and locked. Above 2 kHz Stage 4's corners ring about 50 dB louder than the squid's smooth spike, and a locked crowd blurs them until the gap is 5 dB. So a crowd averages away the spike's fine detail, its corners, and keeps its broad shape, which sets the colour. The two lock curves have the same shape. The squid also has a lowest note, 55 Hz at 6.3 °C, and warming it transposes its range up. Nobody has heard the comparison yet.

- run · 2026-11-29 · cycle 14 · taught item 11, proposed item 12 for canon

## From cycle 15 — 2026-11-29

13. To smooth a sampled waveform's corners, match more than its value: a curve that matches only the slope at each joint still rings through its curvature, and a joint snapped to whole samples rings as timing jitter. Quintic joins drawn from the fractional crossing time were what cut the fizz. *(offered by the steward, cycle 15)*
14. **Proposed for canon** · 2026-11-29 · [[Action Potential Oscillator]] · § Open Questions, under the first question (when does the oscillator become Hodgkin-Huxley), after its 2026-10-24 'progressed' line · superseded by item 16 *(proposed by the steward, cycle 15)*
    Why: The page's oldest open question now has a playable answer: the one place the biology's detail matters became a knob.
    Path: `Projects/Action Potential Oscillator.md`
    >   — progressed (2026-11-29): 32 Hodgkin-Huxley squid neurons, played beside 32 Stage-4 neurons with knobs fitted to the squid's spike (`hodgkin-huxley/` in this bundle), match within 6–9 dB below 1.5 kHz alone, scattered and locked. Above 2 kHz Stage 4's corners ring about 50 dB louder than the squid's smooth spike, and a locked crowd blurs them until the gap is 5 dB. So a crowd averages away the spike's fine detail, its corners, and keeps its broad shape, which sets the colour. The two lock curves have the same shape. The squid also has a lowest note, 55 Hz at 6.3 °C, and warming it transposes its range up. The plugin now has the squid's smoothness as a knob, **Gating**: the spike eases in and out as gradual channel gates make it do. At 1 a lone neuron loses about 25 dB of that fizz and matches the squid's brightness, while the spike's timing and the crowd's lock are unchanged (`hodgkin-huxley/gating/`). Nobody has heard the comparison yet.

- run · 2026-11-29 · cycle 15 · taught item 13, proposed item 14 for canon

## From cycle 16 — 2026-11-29

15. Before trusting a worry about too few samples, render the same thing at several sample rates. If the curves fall on each other, the limit is the signal's own time scale, so measure against a cutoff that moves with it, not a fixed one. *(offered by the steward, cycle 16)*
16. **Proposed for canon** · 2026-11-29 · [[Action Potential Oscillator]] · § Open Questions, under the first question (when does the oscillator become Hodgkin-Huxley), after its 2026-10-24 'progressed' line · canon change owed *(proposed by the steward, cycle 16)*
    Why: Gating's reach is now measured, and the page should not promise a smoothing that short spikes don't get.
    Path: `Projects/Action Potential Oscillator.md`
    >   — progressed (2026-11-29): 32 Hodgkin-Huxley squid neurons, played beside 32 Stage-4 neurons with knobs fitted to the squid's spike (`hodgkin-huxley/` in this bundle), match within 6–9 dB below 1.5 kHz alone, scattered and locked. Above 2 kHz Stage 4's corners ring about 50 dB louder than the squid's smooth spike, and a locked crowd blurs them until the gap is 5 dB. So a crowd averages away the spike's fine detail, its corners, and keeps its broad shape, which sets the colour. The two lock curves have the same shape. The squid also has a lowest note, 55 Hz at 6.3 °C, and warming it transposes its range up. The plugin now has the squid's smoothness as a knob, **Gating**: the spike eases in and out as gradual channel gates make it do. At 1 a lone neuron loses about 25 dB of that fizz and matches the squid's brightness, while the spike's timing and the crowd's lock are unchanged (`hodgkin-huxley/gating/`). It works at any sample rate, because what counts is the spike's length, not its samples. It tilts the sound around a point set by that length, about 4 kHz for a 1 ms spike: quieter above, a little louder just below. So it smooths spikes longer than about half a millisecond and makes shorter ones slightly harsher (`hodgkin-huxley/gating/reach/`). Nobody has heard the comparison yet.

- run · 2026-11-29 · cycle 16 · taught item 15, proposed item 16 for canon

## From cycle 17 — 2026-11-29

17. A knob's model fitted across the knobs you thought mattered can still break on one you left out. Sweep every knob once against the promise before you trust it. Here the spike's rise share, not its length, moved the lock. *(offered by the steward, cycle 17)*
- run · 2026-11-29 · cycle 17 · taught item 17
