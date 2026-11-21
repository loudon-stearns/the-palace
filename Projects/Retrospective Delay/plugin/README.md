# Retrospective Delay — the plugin

One measure of tape, always listening. While you play, the tape takes it in; when you
stop, it holds (silence keeps), so the last measure keeps coming back. Summon decides
how much of that past you hear. A VST3 and AU made with VST Template's shared machinery
(`Projects/VST Template/machinery`), installed under Plug-Ins → Loudon Live.

The sound is the portal's séance (`../stage-5-portal/portal.codebox`), ported line for
line: `reference/sketch.py` is the numpy sketch, `src/Algorithm.h` the plugin.

## Knobs

| knob | what it does |
|---|---|
| **Summon** (hero) | how loud the ghost comes back; turning it down hides the past without erasing it. Default 0.6, so it makes sound the moment it goes in. |
| **Lag** | how far behind the planchette the read head trails: a quarter, half or whole measure. A change fades between two read heads over 30 ms. |
| **Tempo** | the measure's length (4/4). Set it to the song's tempo; the plugin does not read Live's clock yet. |
| **Listen above** | the level that counts as playing. Below it the tape holds. |
| **Speed** | how fast the read head runs, from −2 to 2. At 1 it is the séance as it was. At 0.5 the ghost comes back slower and an octave down, at 2 faster and an octave up, below 0 backwards. A head that crosses the planchette fades out over the last 5 ms before it (that is where now meets a measure ago), and one that stalls near 0 fades rather than hums. Bring Speed home to 1 and the head fades back onto the lag in 30 ms, so the ghost lands on the beat again. Smoothed over 60 ms, so a turn sounds like tape speeding up or slowing down. |
| **Wear** | the dub tape loop. While the tape holds, every pass of the planchette re-records the measure through a little tape: a one-pole low-pass (16 kHz at the lightest wear, closing to 1280 Hz at full), a soft tanh saturation, and a loss of up to 0.72 dB. So a held ghost darkens and fades lap by lap; play again and the fresh phrase is written bright over the worn one. At 0 the held measure is kept exactly. At full, measured on one held bar at 120 bpm: −2.4 dB after one lap, −6.5 after four, −15.9 after twelve. Wear touches only what the tape is holding, so it does nothing while you play. |
| **On cue** | the delay's first ear for phrases. The tape keeps a coarse map of itself, 32 cells to the measure, each as loud as the loudest sample written there this lap, and the phrase begins at the cell just after the longest quiet stretch on the ring (quiet means under Listen above). With On cue set, a ghost summoned from zero waits shut until the read head reaches that cell, then opens over 5 ms: the past comes back on its first note, still on the beat, not halfway through a word. Summon below 2 % re-arms it. Off, nothing changes. |
| **Dry** | off for a send. |

## The CRT: the séance table

`ui/visualizer.js`. The measure is the ring round a table; the planchette (write head)
carries a candle, orange while the tape listens, blue while it holds. What you play
stands on the ring as columns of light, amber when fresh, violet as it waits. Summon lifts
a ghost ring above the table, and ectoplasm rises to it from the read head. A cat at the
table's edge sleeps at zero and wakes as you turn it up. Drag up or down on the screen to
turn Summon. When Speed is away from 1 the read head goes adrift: its glow and the
bright place on the ghost ring travel round on their own, the lag's arc reads "adrift",
and the ectoplasm is dragged the way it drifts. When Wear is up, each column the
planchette passes while the tape holds comes back shorter and more rust-brown, frayed at
its top, and the corner reads "tape wearing · worn N%"; fresh playing inks it amber again.
With On cue set, a gold crescent on the ring marks where the phrase begins, with the word
"begins". While a summoned ghost waits for it, the ghost ring hangs dim, no ectoplasm rises,
a dotted thread runs from the read head round to the crescent, and the corner reads "on cue ·
waiting for the first note"; when the head arrives the ghost comes in.

`python3 ui/preview.py --shots` plays a 16-second performance through the sketch and writes
`proofs/seance-table.html` (the picture and the sound together, standalone) and stills.
`python3 ui/preview.py --speed --shots` does the same for a Speed performance (one bar held,
summoned, slowed to half, turned backwards, raced at double, stalled, brought home):
`proofs/speed-table.html` and `proofs/speed-performance.wav`.
`python3 ui/preview.py --wear --shots` plays a 24-second Wear performance (one bar held,
summoned, worn at full for five laps, then a new phrase written over it):
`proofs/wear-table.html` and `proofs/wear-performance.wav`.

`python3 ui/preview.py --cue --shots` plays a 16-second On cue performance (a phrase that
starts on beat three and runs over the bar line, held; summoned with On cue off, so it comes
in mid-phrase; dismissed; summoned again with On cue set, so it waits 0.9 s and comes in on
its first note): `proofs/cue-table.html` and `proofs/cue-performance.wav`.

## Checks (2026-11-21, On cue)

`./plugin.sh all`, after On cue (version 0.4.0): seven paths, all gates pass. The cue path
matches the sketch to 6.3e-8 of peak in the engine; in the plugin the door opens on the same
sample as the sketch's, and the loudness gate is 2.5 dB for the same reason as the summon
path's: Summon's 20 ms smoothing trails a ramp where it leaves zero (3.5 s, at −57 dB, with
On cue off). The six older paths match as before, so On cue off changes nothing. On cue is
not in the host check: it needs a held phrase, and the host check plays a steady saw.

## Checks (2026-11-21, Wear)

`./plugin.sh all`, after Wear (version 0.3.0): six paths, all gates pass. The wear path
(one bar held, Wear raised to full, a new phrase played over it at 12 s) matches the
sketch to 6.4e-8 of peak in the engine and to 0.06 dB in the plugin; the five older paths
match as before, so Wear at 0 changes nothing. codesign, pluginval at strictness 5, auval
and the host check pass. Wear is not in `plugin.json`'s host check on purpose: that check
plays a steady saw for one second, so the tape never holds and Wear has nothing to wear.

## Checks (2026-11-03)

`./plugin.sh all`, after Speed: five paths, all gates pass. The speed path matches the sketch
sample for sample in the engine (6.4e-8 of peak); its plugin loudness gate is wide open
(17 dB) on purpose, because where a head sits is Speed summed over time, and Speed's
smoothing leaves the plugin's ghost a little behind the sketch's while it is away from 1.
Once home the two agree to a millionth of a dB (`reference/paths.py`). The ghost's spectral
centroid in the Speed performance: 674 Hz at 1, 277 at half, 1094 at double. Heads now read
between samples, linearly, so a lag that isn't a whole number of samples is no longer
rounded down.

Before Speed: `./plugin.sh all`: four paths (summon, relag, overwrite, tempo) match the sketch sample for
sample to under 8e-8 of peak; the real processBlock keeps the sketch's loudness (the summon
path's gate is 2 dB, not 0.5, because Summon's 20 ms smoothing trails a ramp where it leaves
zero — see `reference/paths.py`); codesign, pluginval at strictness 5, auval and the host
check pass. `./plugin.sh editor` returned no picture on this Mac (the same as Semantic
Delay's), so `proofs/editor-900x600.png` is the mock page with the template's feed.

## What the next build needs

- **Live's clock.** The measure should be Live's bar, with the planchette on the downbeat.
  The machinery hands the Algorithm no tempo or playhead yet.
- A stereo tape per side is already there; one ear (the louder side) decides listen or hold.
