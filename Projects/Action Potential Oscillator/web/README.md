# Action Potential — the web instrument

The plugin, playable from a link. `action-potential.html` is the plugin's own editor, the same knobs and the same axon on its CRT, with the crowd running in the browser instead of in Live. Click **wake the crowd**, then play.

- **Keys:** the computer keys in Ableton's layout (A is C, W is C♯, … ; is E, ' is F), Z and X move the octave. A starts on C2, so H is A2, 110 Hz. The strip of keys takes the mouse, and slides between notes.
- **MIDI:** a MIDI keyboard plays it when the page is opened on its own in Chrome. Inside the rich face it can't, because MIDI there needs a line in `_ops/rich-face/grants.json`, which waits for Loudon's yes.
- **Open it from STIGMERGY**, or any local web server. Chrome won't run an audio worklet from a page double-clicked off the disk (file://); the button says so if you try.

## How it is made

`make.py` asks the VST Template for the plugin's editor as a browser page (`ui.py mock --clean`) and changes one thing: where the plugin hands the editor JUCE's bridge, it hands over a stand-in that keeps each knob's value and sends every change to an AudioWorklet. The worklet runs `engine.js`, a line-for-line port of `plugin/src/Algorithm.h`, smooths each knob over the plugin's own 20 ms, and sends the editor the same probes the plugin sends (agreement, the share spiking, the note, the envelope, and where 32 neurons sit in their cycles) 60 times a second. So the axon is drawn by the plugin's own `ui/visualizer.js` from the browser's crowd. The output goes out in stereo through a gentle compressor, as every palace piece does.

Rebuild after any change to the plugin's knobs, editor or engine: `python3 make.py`, then the two checks. The page is written by `make.py`; don't edit it by hand.

## What was checked (2026-11-29)

- **`check.py`:** the plugin's four test paths (`plugin/reference/paths.py`: the lock sweep, the single neuron, the spike changing shape, the swell) through `engine.js` in Node and through the Python sketch, sample for sample. Worst difference 1.6e-13 of peak, where the plugin's own gate is 1e-6. JavaScript and Python both compute in doubles, so the port is the sketch to within rounding. `check.json` holds the numbers.
- **`check-browser.mjs`:** the page in headless Chromium, served over http. It clicks wake, holds A2 from the H key, and reads the worklet's probes at three Coupling settings: agreement 0.18 at 0.1, 0.52 at 0.5 (the edge of the lock, as the knob promises), 0.97 at 0.9, the note at 110.0 Hz, 61 probe messages a second (the worklet keeps up in real time), silence after release, no page errors. `check-browser.json` holds the numbers and `playing.png` is the page mid-note at Coupling 0.62.
- **CPU, `engine.js` in Node on the M1 Max** (`cpu.txt`): 32 neurons take 1.7% of a core at 44.1 kHz, 64 take 3.7%, and 8.0% at 96 kHz. About twice the plugin's C++, and far inside a browser's budget.

Since 2026-11-29 the page carries the plugin's 0.2.1 engine: the 0.2.0 knobs, Gating among them, and Coupling's allowance for Na rise share. `check.py` passes on all five paths (1.6e-13 at worst) and `check-browser.mjs` still passes, agreement 0.52 at Coupling 0.5.

## Not checked

- Nobody has played it or listened to it.
- Only Chromium. Safari and Firefox run AudioWorklets too, but weren't tried.
- The headless browser's audio goes to no speaker, so the check reads the engine's own numbers, not the sound that reaches the ears.
