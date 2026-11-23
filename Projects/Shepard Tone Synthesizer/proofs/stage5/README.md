# Stage 5 — the stretched octave, measured (2026-11-23)

Made by `../stage5_stretch_proof.py`. The question from the plan: make the interval between the ten voices adjustable, and find where the wrap stops being free.

**The wrap never stops being free.** At every interval tried (700 to 1902 cents), the stack one interval higher is the same sound: the spectra correlate at 1.000000, sine and saw alike. The voice that wraps drops ten intervals and lands exactly one interval below the bottom voice, so the stack stays the same shape. The page's guess that a stretched octave makes the dropped voice miss its pitch class, and the seam show, does not hold for this stack.

**Two other things break instead.**

1. **The keys.** The stack now repeats every interval, not every twelve keys. After twelve keys it sits (1200 mod interval) cents off where it began: 12 at 1212, 30 at 1230, 204 for the fifth. Twelve keys up no longer brings you back to the same sound (`keys-1230-saw.wav` against `keys-1200-saw.wav`).
2. **The fusion, but only with overtones.** Sine voices are equally smooth at every interval (roughness 0.0086 to 0.0048 from 1100 to 1300). Saw voices with harmonic overtones have a sharp notch at exactly 1200: roughness 0.053 there, 0.10 at 1205, 0.145 at 1212, 0.20 by 1230. Each voice's 2nd overtone beats against the voice above it, at 6 Hz at the window centre for a 12-cent stretch. Stretch the overtones to match the interval (partial n at n^(interval/1200)) and the notch is gone: 0.049 at 1212, 0.036 at 1260. The fifth is the exception: overtones stretched to fifths crowd together and are the roughest of all (0.97).

So the octave isn't what the illusion needs. It needs the timbre and the spacing to agree. Sines agree with any spacing. Harmonic saws agree only with 2:1.

| interval | cents off after 12 keys | roughness, sine | saw | saw, matched overtones | beat at 440 Hz |
|---|---|---|---|---|---|
| 1200 octave | 0 | 0.0064 | 0.053 | 0.053 | 0 |
| 1212 piano-like | 12 | 0.0062 | 0.145 | 0.049 | 6.1 Hz |
| 1230 | 30 | 0.0059 | 0.197 | 0.044 | 15.4 Hz |
| 1260 | 60 | 0.0054 | 0.204 | 0.036 | 31.0 Hz |
| 1140 | 60 | 0.0076 | 0.225 | 0.077 | 30.0 Hz |
| 702 fifth | 204 | 0.035 | 0.215 | 0.966 | 220 Hz |
| 1902 twelfth | 702 | 0.0010 | 0.033 | 0.0015 | 440 Hz |

Roughness is Plomp–Levelt in Sethares' fit, summed over every pair of partials and divided by the energy, averaged over one period of the climb. It is a model, not an ear. Renders: `climb-<cents>-<timbre>.wav`, an endless climb at 2 semitones a second for 9 s; `keys-*.wav`, C up 24 keys. Same stack as the plugin (window 440 Hz, 1.4 octaves, filter at 4× each voice). These renders are additive and made outside the plugin; the plugin's own render with Interval moving is `../../plugin/demo/2026-11-23-stretch.wav`.
