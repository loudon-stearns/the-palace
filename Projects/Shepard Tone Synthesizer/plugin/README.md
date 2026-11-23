# Shepard Tone — the plugin

The endless staircase as a VST3/AU instrument for Live, built 2026-11-03 with [[VST Template]] (`new-plugin.py "Shepard Tone" Shpd --into …`). Code `Shpd`, Loudon Live. It holds what the four proofs settled, in one loop:

- **One glide on pitch, before the stack** (Theory § Stage 3). Ten voices a whole octave apart, C0 to C10, wrapping at the top.
- **The window on each voice**, a Gaussian in log-frequency (Theory § Stage 4): the **Window** knob is its centre, **Width** its spread in octaves.
- **Each voice's filter follows that voice**: cutoff = **Tone** × the voice's own frequency, sine or band-limited saw.
- **Climb** adds an endless drift in semitones per second: the Risset glissando, under one knob.
- **Interval** sets the distance between the voices in cents: 1200 is the octave. Widen it a few cents for a piano's stretch, or set 702 for fifths and 1902 for twelfths. The stack then repeats every interval, not every twelve keys. With sines the climb stays seamless at any interval; with Wave on saw, any interval but 1200 beats (`../proofs/stage5/README.md`).
- **Break it**: **Drift** gives each voice its own glide time (Stage 3's failure). **Track the note** wires the cutoff from the played note folded into one octave (Stage 4's failure), so the brightness steps once an octave. **Window on the mix** takes the window off the voices and puts it on the summed audio as a filter (Stage 4's third finding): a bank of third-octave bands from 8 Hz, each three two-pole band-passes deep (Q 3.4), weighted by the same Gaussian. With sines it sounds the same; with saws it weighs every overtone where it lands, so voices below hearing come in through their upper overtones and the wrapping voice arrives loud.

Play it: Live → Settings → Plug-Ins → Rescan, then Plug-Ins → Loudon Live → Shepard Tone. Play a chromatic scale upward and keep going; or hold one note and turn Climb. Or open `live/Shepard Tone play-through.als` and press play: six sections that walk the instrument and both ways to break it (`live/README.md`).

## The screen

`ui/visualizer.js` draws Shepard's pitch helix as a staircase: ten turns of twelve treads, one tread per semitone. The voices are beads on it, as bright as they are loud. The amber lamp is the window. The camera breathes between the side view, where the stair is finite and the top bead drops to the floor at the wrap (a red seam), and the view from above, where every turn lies on one circle of twelve steps: Escher's Ascending and Descending, which is what the ear hears. Drag up or down on the glass to move the window; drag sideways to turn the stair.

## Files

- `reference/sketch.py`: the sketch the plugin is checked against. `reference/paths.py`: five test paths.
- `src/Algorithm.h`: the port, line for line.
- `ui/visualizer.js`: the screen's picture.
- `demo/`: the plugin's own renders of the five paths (WAVs stay on this Mac), a picture of the editor and its mock page with the feed replayed.
- `./plugin.sh all` rebuilds, verifies, installs, validates and host-checks.

## Checked 2026-11-03

All five paths: the engine matches the sketch to 3.8e-8 to 5.6e-8 of peak, and the real plugin keeps every quarter second's loudness within 0.054 dB. Signatures verified strict; pluginval at strictness 5 and auval pass; the host check hears Window, Climb, Wave and Tone move the sound. `./plugin.sh editor` couldn't photograph the installed editor from this session ("NO PICTURE"); the editor picture in `demo/` is the mock page in Chrome, the same engine and layout.

## Checked 2026-11-23 (Interval added)

Interval goes last in the parameter list, so the play-through Set's automation still finds every knob. Six paths now, the new one `stretch` (Interval opening 1200 → 1260, then closing to 702 under a climb): the engine matches the sketch to 3.5e-8 of peak, and the plugin keeps each quarter second within 0.27 dB. pluginval and auval pass; the host check hears Interval move the sound. Installed while Live was open, so Live loads the new build only after a restart.

## Checked 2026-11-23 (Window on the mix added)

The switch goes last in the parameter list, after Interval, so older automation still lands. Seven paths now, the new one `break-on-mix` (a held C on Climb at 6 st/s, Tone 16: two seconds each of sine on the voices, sine on the mix, saw on the voices, saw on the mix): the engine matches the sketch to 5.3e-8 of peak, and the plugin keeps each quarter second within 0.041 dB. pluginval (strictness 5), auval and the host check pass. The bank can't be narrower than its own bands: within 1.2 dB of the Gaussian from Width 1.4 up, but 3 dB off at Width 1 and 14 dB off in the far skirts at 0.5.

Measured on the plugin's own render of that path: with sines, flipping the switch moves the loudness 0.0 dB and the brightness from 558 to 560 Hz. With saws it darkens the sound from 1125 to 620 Hz (the window now trims every audible voice's upper overtones too), and the 10 ms loudness jitter rises from 0.21 to 0.33 dB, the largest jump from 0.6 to 1.2 dB. From the voices' own spectra (the bank's real response, Tone 16): the bottom voice, near 16 Hz, sits at −54 dB of the sound with the window on the voice and −22.5 dB on the mix, so a wrapping voice arrives 31 dB louder. Stage 4's proof found −134 against −30 with eleven voices reaching 6 Hz; here the floor is C0, so the voices under 20 Hz carry about 0.6–0.9 % of the sound rather than 2 %. The break is real and smaller than Stage 4's; the clearest thing the ear gets is the darkening.

The screen follows: with the switch on and Wave on saw, a bead glows by what its overtones let through the lamp, so the bottom bead lights (`demo/2026-11-23-on-mix-screen.html`, photographed in `demo/2026-11-23-on-mix-screen.png`).
