# Voices — one crowd per note (cycle 19, 2026-11-29)

Neural Granular 0.2.0 plays up to four crowds, one per held note. This folder is how that was checked.

- `mono_regression.py <old harness>` runs the four mono paths through the 0.1.0 harness (saved before the change) and the new one with Voices = 1, in engine and plugin modes. Every sample and every synchrony reading is identical.
- `voice_trace.py` prints each crowd's pitch, amplifier and agreement every 0.1 s on the chord and steal paths (`voices.json`). The steal path shows the oldest held note stolen at 0.6 s, a repeated G3 returning to its own releasing crowd at 1.0 s, the crowd released longest ago reused at 1.5 s, and the switch to one voice at 2.2 s releasing the held note.
- `bench_voices.cpp` is the cost per crowd size and voice count (`bench-2026-11-29.tsv`). Every crowd runs all the time, held or not, so the cost is set by the Voices choice, not by how many notes you hold.
- `chord_shots.py` photographs the editor fed by a chord: `proofs/chord-locked`, `-surging` and `-scattered`, and `proofs/chord-tunnel-crt.html`.
- `chord_audition.py` renders 14 s through the real plugin: an A minor seventh entering note by note while Tightness climbs from 0.4 to 1.8 (`proofs/chord-climb-plugin.wav`, numbers in `chord-climb.json`).

**What it found.** Tightness is coupling per unit of spread, and the pull scales with each crowd's own pitch, so the lock line (1/(1 − life)) is the same for every note. Four crowds of one size cross it together, near 1.1 with 10 % pacemakers. Below the line, from about 0.85, each crowd surges on its own, and their agreements wander apart (0.10 to 0.39 at 4.0 s). Above it, all four sit between 0.8 and 0.9. A chord of four sits about 4.5 dB louder than one note, and peaks at −4.3 dBFS, so the final tanh is barely touched.

**Fixed on the way.** A crowd woken from silence first glided in from its last pitch (110 Hz on a fresh instrument), so every chord note swooped up from A2. Now a crowd taken from silence lands on its note when Voices is above 1; a stolen or released crowd still glides. Mono is unchanged.

**Not done.** Nobody has listened yet. Crowds start from the same layout of phases, so two crowds woken at the same instant begin alike and part only by pitch. Nothing is shared between crowds. Two notes a fifth apart don't pull on each other.
