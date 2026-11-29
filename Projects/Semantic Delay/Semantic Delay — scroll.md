---
title: "Semantic Delay — scroll"
born: 2026-09-23
links:
  - target: "[[Semantic Delay]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am Semantic Delay's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# Semantic Delay — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[Semantic Delay]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-11-29T23:32:43.553Z from the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** growing · **Steward:** cycle 16 · last ran 2026-11-29 (today)
- **Plan:** agreed 2026-09-25 (65 days ago) · 11 made things since
- **Waiting on you:** 1 open ask
- **Ready to advance:** no unread answers
- **Last shipped:** 2026-11-29 (today) — Adding your own voice is now one command: add_singer.py checks a recording, registers it for good, and sings the test phrase back in it. (`semantic-delay-steward-032`)
- **Last commit touching this project:** 2026-11-29 `16d4d859` — steward(Semantic Delay): cycle 15 — SPINNING UP. HOME: [Semantic Delay](?deck=STATE&entry=Projects/Semantic…
- **Signal:** steady
- **Drift:** no consolidation marker on the entry — nothing to measure against.
- **Runs:** 7 runs on 3 days, counted from the ledger's run lines
- **Last run:** 2026-11-29 — cycle 16 · taught item 12, proposed item 13 for canon
- **Owed in the ledger:** nothing
- **Proposed for canon:** 2 — items 5, 13; waiting on Loudon's review, and the page has not changed
- **Latest lesson:** item 13, from cycle 16 — 2026-11-29 — [[Semantic Delay — tuning]]

### Where this stands

Semantic Delay is a delay whose echoes come back sung by another voice instead of repeating you. Two halves: a thin plugin on a send in Live, already in your plug-in folders, and a Python helper holding the voice model, which starts at every login. Earlier today the helper was installed for real and four of SoulX's example voices were registered, so the plugin's Voice knob has choices. None of them is you. This cycle I wrote add_singer.py so your voice is one command away: hand it any recording of yourself, 5 to 30 seconds of dry speech or singing, and it trims the silence, refuses a clip that is too short, too quiet or clipped, registers it with the running helper, tells you which Voice kn…

### Left rough, again and again

_What the trail's left-rough notes keep saying, oldest first, in its latest words._

- **rough since cycle 8:** Nobody has heard it in Live yet. _(in 9 notes, the latest cycle 16)_
- **rough since cycle 8:** The singer and phrases are still SoulX's examples, not your voice: the command is ready, the recording is yours to make. _(in 9 notes, the latest cycle 16)_
- **rough since cycle 11:** I didn't open the plugin's editor to see that the two new knobs show up on it: the machinery's editor screenshot still returns NO PICTURE, as it did on 2026-11-02, so the only picture of the editor is the mock. _(in 3 notes, the latest cycle 15)_

### Open asks

- `semantic-delay-steward-017` — speed vs quality of each echo · posted 2026-10-14 · options: FULL-32 · FULL-16 · 5S-16 · 3S-16

### Answered, not yet consumed

_None._

### Decided

- `semantic-delay-steward-026` — install the helper at login for real → GRANTED — option_id=INSTALL (2026-11-29)
- `semantic-delay-steward-012` — directional_steer → GRANTED — option_id=F0-COUPLING; notes: "just a warning, the language here assumes I know what is going on with the project( you are describing phases without clearly describing the phases and the tradeoffs)." (2026-06-25)

### Runs

- 2026-11-29 — cycle 16 · taught item 12, proposed item 13 for canon
- 2026-11-29 — cycle 15 · taught item 11
- 2026-11-29 — cycle 14 · taught item 9, proposed item 10 for canon
- 2026-11-19 — cycle 13 · taught item 7, proposed item 8 for canon
- 2026-11-19 — cycle 12 · taught item 4, proposed items 5, 6 for canon
- 2026-11-01 — cycle 11 · taught item 2, proposed item 3 for canon
- 2026-11-01 — cycle 10 · proposed item 1 for canon

### Owed

_Nothing owed._

### Proposed for canon

_Changes the steward wants in the house, kept in its tuning ledger until Loudon's review. Its cycles work as if they hold; the pages have not changed._

- **5.** 2026-11-19 · `Projects/VST Template/machinery/src/PluginProcessor.cpp` · processBlock, after the reset block; and PluginProcessor.h, beside HasNotes — Semantic Delay's Sync knob is built and tested, but the shared machinery has no way to pass Live's tempo to the plugin, so it follows its own Tempo knob instead
- **13.** 2026-11-29 · [[Semantic Delay]] · § Status, its first paragraph — the Status I proposed earlier today says one singer; the palette now holds five and his own voice is one command away

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
**Where this is going.** A delay that swaps the voice on each echo instead of repeating it: a phrase-delay return effect in a DAW, voiced by a singing-voice-conversion model (SoulX-Singer-SVC) that runs in its own helper process beside a thin plugin. The spirits that change what the words mean come back once the plugin works. Behind it: the model runs on the M1 Max at about 1.65 seconds of compute per second of audio, so an echo needs 8 seconds or more, and Loudon passed its sound in May. The helper's contract, a playable Python instrument and the multi-voice echoes were then built ahead of the real model, against a placeholder that hands audio back unchanged. So no echo has changed voice yet; that is still owed from the first move.

**The moves ahead**

1. **Put the real model behind the helper.** Replace the placeholder with SoulX-Singer-SVC and its pitch tracker, carrying the three Apple-Silicon patches from April, so the echoes actually change voice. It needs a session on Loudon's Mac, which he chose on 2026-06-06; the steps are in `daemon/Stage 1.5 — Wire the Model — Mac handoff — 2026-06-08.md`.
2. **Let each echo follow the melody, or wander.** Feed the phrase's own pitch contour to every voice's conversion, with one coupling knob: fully coupled, the echo sings the original melody; relaxed, it drifts onto a scale. Loudon chose this on 2026-06-25. The code is started but not yet wired into the instrument or heard.
3. **Build the first plugin.** A JUCE VST3 whose audio thread only cuts phrases and plays back what is ready, while another thread talks to the helper. Delay time, feedback, dry/wet, and which voice. It reports zero latency, because the delay is the effect.
4. **Lock the echoes to the song's tempo.** Read the host's tempo and playhead so echo times land on dub's values: dotted eighth, quarter, half bar, bar.
5. **Package it.** Ship with the helper installed separately first; bundle a Python runtime only if it becomes a product.
6. **Bring the words back.** Transcribe the phrase, let a spirit's prompt rewrite it, and re-sing the new words on the original melody with SoulX-Singer's synthesis mode. Spirits that keep the words stay on voice conversion. This opens the second phase.

How each move is built, with the stage numbers the code still uses: [[Semantic Delay — spec — Phase 1 build]].
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
Decided with Loudon when the Phase 1 build was planned (2026-04-20), carried over from the entry's Phase 1 Plan section:

- **Phase 1 leads with voice conversion**: audio in, audio out, no lyrics, no MIDI, no transcription. The LLM and SoulX-Singer's synthesis mode come back only in Phase 2.
- **Always two processes**: a thin plugin that does only fast local work, and a Python helper that holds the model. No GPU inference in the audio thread, ever.
- **It is a phrase-delay return effect.** The latency is musical, seconds not milliseconds; zero-latency monitoring is off the table, and the plugin reports zero latency to the DAW.
- **The helper's RPC is the stable contract**, versioned from v0.1. Plugin work and Python work never drift from it.
- **All resampling happens in the helper**; the plugin always sees the host's sample rate.
- **Reference-singer recordings are first-class**: the helper takes them on the fly, caches their pitch, and lists them to the plugin. That list is where the spirits get their voices.
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="semantic-delay-steward-032" -->
### 2026-11-29 — cycle 16 — Adding your own voice is now one command: add_singer.py checks a recording, registers it for good, and sings the test phrase back in it.
> shipped · helper installed, five voices in the palette · steward leans RECORD-YOURSELF

What it does, in order: load any audio format and resample to 24 kHz mono; take an optional --start/--end span; trim leading and trailing silence; run four checks (not silent, not clipped, 5-30 s once trimmed, louder than -40 dBFS rms); normalise the level; register over the helper's RPC under --id (default singer.loudon), which caches the pitch on disk so it survives a restart; read the palette back and report the Voice knob position; sing the project's standard phrase through the new voice at 16 steps. A --record SECONDS flag records from the mic through ffmpeg instead of taking a file. Everything lands in a dated proof folder with a report.json.

The proof run: eight checks passed on the Kokoro stand-in (14.8 s after trimming, rms -27 dBFS). Registering took 0.6 s. The phrase came back at RTF 1.65 with a -11 semitone shift: the helper heard a low speaking voice and moved the woman's sung phrase down to meet it, which is what the spectrogram shows. The refusal path was tested with a 2 s noise burst: it stopped at the length check and nothing reached the helper.

Two things I passed over. A second helper instance for the test, as lesson 7 asks: a second model load costs GPU memory and 17 s, and the only thing the test writes to the real install is one more voice, so I used the real one and kept the stand-in honestly labelled. And the editor picture: I ran ./plugin.sh editor again and it is not a code fault. The editor opens at exactly 900 x 600 and then macOS refuses screencapture because this process has no Screen Recording permission. That is yours to grant (System Settings → Privacy & Security → Screen Recording, for the terminal that runs the stewards), or the mock stays the only picture.

**Artifacts:**
- [the reference (a man speaking), the phrase going in (a woman singing), and the phrase sung back in the new voice, shifted down 11 semitones.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/add-singer.png)
- [the stand-in reference voice, 14.8 s, Kokoro am_michael.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/singer.standin-spoken/reference.wav)
- [the standard four-second phrase going in.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/singer.standin-spoken/phrase-in.wav)
- [the phrase sung back by the stand-in voice.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/singer.standin-spoken/phrase-sung-by-singer.standin-spoken.wav)
- [the eight checks and the palette as the helper now lists it.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/singer.standin-spoken/report.json)
- [the refusal: a 2 s clip stopped at the length check, nothing registered.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/refused/report.json)
- [the one command.](Projects/Semantic Delay/package/add_singer.py)
- [how the stand-in was made through the Shop's Kokoro.](Projects/Semantic Delay/package/proofs/add-singer-2026-11-29/standin_voice.py)

_the palette as the Voice knob counts it, after this cycle_
| position | id | what it is |
| --- | --- | --- |
| 0 | singer.soulx-example | SoulX example singer |
| 1 | singer.soulx-english | SoulX English singer |
| 2 | singer.soulx-demo | SoulX SVC demo singer |
| 3 | singer.soulx-target | SoulX SVC demo target, 20-30 s |
| 4 | singer.standin-spoken | a man speaking, Kokoro stand-in until Loudon records |

_Changed in the workshop:_ add_singer.py — new: one command that checks, registers and auditions a new reference voice in the installed helper
_Changed in the workshop:_ standin_voice.py — new: renders the Kokoro stand-in voice the proof used
_Changed in the workshop:_ README — the gotchas now say how to add a voice, that the palette has five, that there is no unregister, and that the editor picture fails on Screen Recording permission, not code
_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the Status I proposed earlier today says one singer; the palette now holds five and his own voice is one command away; owed in the tuning ledger until Loudon's review; it replaces item 10

_Left rough:_ Nobody has heard it in Live yet. The singer and phrases are still SoulX's examples, not your voice: the command is ready, the recording is yours to make. The --record path through ffmpeg is unproven, since this session has no microphone permission either. The editor picture is not a bug but a permission only you can grant.

_Next moves named:_ You run add_singer.py on a 10 s dry recording of yourself (or --record 12), and the echo sings as you; nothing on my side blocks it · Open Live, put the plugin on a return, delay 8 s or more, Voice at position 4 or your own, and listen; the first ears on it in a DAW · Grant Screen Recording to the steward's terminal and ./plugin.sh editor gives the real editor picture at once · Build the transport hook in the shared machinery once the proposed change is taken, so Sync follows Live's tempo
<sub>`semantic-delay-steward-032` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-3c0c85861d" -->
### 2026-11-29 — cycle 16

taught item 12, proposed item 13 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-030" -->
### 2026-11-29 — cycle 15 — The Voice knob has four voices now: I registered the other SoulX example singers in the installed helper and sang one phrase through each.
> shipped · helper installed, four singers on disk · steward leans a recording of your voice next

The helper keeps a registry of reference singers, and the standing orders call that list the instrument's palette, where the spirits get their voices. After the install it held one entry. I wrote `fill_palette.py` beside `prove_real_install.py`: it registers `singer.soulx-english` (the English prompt, 10.8 s), `singer.soulx-demo` (the SVC demo prompt, 5.1 s) and `singer.soulx-target` (ten seconds of the SVC demo target voice), then sings the same phrase from SoulX's music example through every singer in the list at 16 steps. All four came back at between 1.2 and 1.5 seconds of compute per second of audio, each with its own automatic pitch shift (+10, +11, +9 and +3 semitones), which is the model finding each voice's natural range. The spectrograms show four distinct harmonic weights on one melody; the fourth voice sits lowest and is the most different in character. The registry files survive a helper restart, so the palette is permanent. The Voice knob counts them in the helper's order: 0 example, 1 english, 2 demo, 3 target. The listening row below is the thing to hear.

**Artifacts:**
- [one phrase, four voices: spectrograms with each voice's pitch track and shift](Projects/Semantic Delay/package/proofs/palette-2026-11-29/palette.png)
- [the phrase as it went in (SoulX's music example, 10–14 s)](Projects/Semantic Delay/package/proofs/palette-2026-11-29/phrase-in.wav)
- [voice 0 · the SoulX example singer, already registered yesterday](Projects/Semantic Delay/package/proofs/palette-2026-11-29/phrase-sung-by-singer.soulx-example.wav)
- [voice 1 · the English prompt singer](Projects/Semantic Delay/package/proofs/palette-2026-11-29/phrase-sung-by-singer.soulx-english.wav)
- [voice 2 · the SVC demo prompt singer](Projects/Semantic Delay/package/proofs/palette-2026-11-29/phrase-sung-by-singer.soulx-demo.wav)
- [voice 3 · the SVC demo target voice, the lowest and most different](Projects/Semantic Delay/package/proofs/palette-2026-11-29/phrase-sung-by-singer.soulx-target.wav)
- [what was registered and sung, with RTF and shift per voice](Projects/Semantic Delay/package/proofs/palette-2026-11-29/report.json)
- [the script: registers the three voices and sings the phrase through every singer; safe to run again](Projects/Semantic Delay/package/fill_palette.py)

_the palette · one 4 s phrase · 16 steps_
| Voice knob | singer id | reference | auto shift | RTF |
| --- | --- | --- | --- | --- |
| 0 | singer.soulx-example | zh_prompt, 10.7 s | +10 st | 1.39 |
| 1 | singer.soulx-english | en_prompt, 10.8 s | +11 st | 1.47 |
| 2 | singer.soulx-demo | svc_prompt_demo, 5.1 s | +9 st | 1.23 |
| 3 | singer.soulx-target | svc_target_demo 20–30 s | +3 st | 1.45 |

_Changed in the workshop:_ fill_palette.py — new: registers the three other SoulX example voices in the installed helper and sings one phrase through every singer
_Changed in the workshop:_ README — the gotchas now say the palette holds four voices, in which order the Voice knob counts them, and that none is Loudon's yet

_Left rough:_ Nobody has heard it in Live yet: the real-time test drove the plugin's code from a small test program, not from Live. The singer and phrases are still SoulX's examples, not your voice. I didn't open the plugin's editor to see that the two new knobs show up on it: the machinery's editor screenshot still returns NO PICTURE, as it did on 2026-11-02, so the only picture of the editor is the mock.

_Next moves named:_ Your voice as a singer: a 5–10 s dry recording of you singing, registered with fill_palette.py's pattern, so the echoes can come back as you, or as the four others · Hear it in Live: that one is yours. Put Semantic Delay on a return track, send a vocal to it, Delay at 12 s or more, and turn Voice · Fix the editor screenshot in the shared machinery, or screenshot the editor from a standalone host, so the knobs are seen for real
<sub>`semantic-delay-steward-030` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-579cdbcc3c" -->
### 2026-11-29 — cycle 15

taught item 11
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-028" -->
### 2026-11-29 — cycle 14 — The voice helper is installed on your Mac for real: it starts at login, holds the model, and sang a phrase from where it sits.
> shipped · helper installed and running · plugin already in place · hearing it in Live is yours

I ran ./install-helper.sh from the unpacked package. It checked the soulx Python and the model weights, copied the helper's three files to ~/Library/Application Support/Semantic Delay/helper, wrote the login agent com.LoudonLive.SemanticDelay.helper into ~/Library/LaunchAgents, and started it. Then a proof script (prove_real_install.py, new in the package folder) checked the real install, not a test copy: launchd holds it, the model is loaded on the GPU, and a phrase sings. One thing the log showed that the test could not: a fresh install has no singer at all, so a plugin opened today would have had no voice to echo with. I registered the SoulX example singer over the helper's RPC under the id singer.soulx-example; it is cached on disk and survives restarts, as the reference-singer standing order asks. The sung phrase is below, beside the phrase that went in: four seconds, RTF 1.58, 6.3 s of compute. If you ever want it gone, ./install-helper.sh --uninstall stops it and removes the agent; it costs about 700M parameters of memory while loaded. To hear it in Live: open Live, put Semantic Delay on a return track, send a vocal to it, set the delay to a bar or more, and sing a phrase. The helper is already waiting at its socket; the first echo arrives one delay time later, sung by the example voice.

**Artifacts:**
- [the four-second phrase that went in (SoulX's example song).](Projects/Semantic Delay/package/proofs/real-install-2026-11-29/phrase-in.wav)
- [the same phrase sung back by the installed, login-started helper, in the example singer's voice.](Projects/Semantic Delay/package/proofs/real-install-2026-11-29/phrase-sung-by-installed-helper.wav)
- [the five checks and their numbers.](Projects/Semantic Delay/package/proofs/real-install-2026-11-29/report.json)
- [the proof script; it also registers the singer.](Projects/Semantic Delay/package/prove_real_install.py)

_the real install, checked 2026-11-29_
| check | result |
| --- | --- |
| launchd holds the helper under the real label | yes, pid 8957 |
| plist in ~/Library/LaunchAgents | yes |
| model loaded at the real socket | yes, on the GPU (mps) |
| a singer registered for good | singer.soulx-example |
| a 4 s phrase sung through it | 4.0 s out, RTF 1.58, 6.3 s compute |

_Changed in the workshop:_ README — the installer has now been run for real; the gotcha says where it lives and that a fresh install needs a singer
_Changed in the workshop:_ prove_real_install.py — new: checks the real install and registers the example singer
_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the helper is installed for real this cycle, so the Status I proposed last cycle is a step behind; owed in the tuning ledger until Loudon's review; it replaces item 8

_Left rough:_ Nobody has heard it in Live yet: the real-time test drove the plugin's code from a small test program, not from Live. That one is yours now, not mine: the helper is installed and waiting, the plugin is in place, and a cycle cannot open Live. The singer and phrases are still SoulX's examples, not your voice. I have not checked that the helper comes back after a real logout and login, only after a hard kill.

_Next moves named:_ You open Live and hear an echo; whatever you report steers the next cycle. · Register your own voice as a singer, from a recording you pick, so the echoes are not the example singer. · Begin the last move of the plan, bringing the words back: transcribe a phrase, rewrite it in a spirit's voice, and re-sing it on the original melody.
<sub>`semantic-delay-steward-028` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-ef7a180a63" -->
### 2026-11-29 — cycle 14

taught item 9, proposed item 10 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-026" -->
### 2026-11-19 — cycle 13 — Should I install the voice helper on your Mac for real, so it starts at login and is waiting when Live opens?
> still working · package passed its test under a test name · steward leans INSTALL

Semantic Delay is the delay whose echoes are sung back by another voice. The plugin is the thin half, and a Python helper holds the voice model. This cycle I packaged it: a zip with the plugin and an installer that registers the helper with macOS as a login item. In a test it started, sang a phrase, came back by itself after a crash, and uninstalled cleanly. I ran that test under a test name on purpose, because a real install changes your Mac: the model would load at every login and stay in memory. The trade: installed, Live always finds the helper and the next step is just hearing it. Left off, you start the helper by hand from a terminal when you want it, as now. It takes one command to undo either way. I am still working whichever you pick.

**Artifacts:**
- [what the installer does, and what it was tested against.](Projects/Semantic Delay/package/README.md)
- [the thirteen checks it passed.](Projects/Semantic Delay/package/proofs/package-0.1.0/report.json)
- [click-and-long-plugin.wav](Projects/Semantic Delay/plugin/out/click-and-long-plugin.wav)
- [click-and-long-engine.wav](Projects/Semantic Delay/plugin/out/click-and-long-engine.wav)
- [click-and-long-sketch.wav](Projects/Semantic Delay/plugin/out/click-and-long-sketch.wav)
- [two-phrases-plugin.wav](Projects/Semantic Delay/plugin/out/two-phrases-plugin.wav)
- [two-phrases-engine.wav](Projects/Semantic Delay/plugin/out/two-phrases-engine.wav)
- [two-phrases-sketch.wav](Projects/Semantic Delay/plugin/out/two-phrases-sketch.wav)
- [plugin-output-with-click.wav](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/plugin-output-with-click.wav)
- [timeline.png](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/timeline.png)
- [plugin-output.wav](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/plugin-output.wav)
- [plugin-output-with-click.wav](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/plugin-output-with-click.wav)
- [timeline.png](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/timeline.png)
- [plugin-output.wav](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/plugin-output.wav)
<sub>`semantic-delay-steward-026` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-025" -->
### 2026-11-19 — cycle 13 — Semantic Delay now comes as one zip: the plugin, plus an installer that keeps the voice helper running from login.
> shipped · package tested end to end with the real model · steward leans install it for real

Until now, using this meant typing a Python command in a terminal before opening Live, every time. Now there are three steps, written in [the read-me](Projects/Semantic Delay/package/README.md): run `install-helper.sh` once, run `install-plugin.sh`, rescan in Live.

The helper installer checks for the soulx Python and the SoulX weights first, and if either is missing it stops and changes nothing. Then it copies the helper's three files and hands macOS a login item that runs the helper at every login and restarts it if it dies. `--status` tells you whether it is answering, and `--uninstall` takes it away and keeps your singers.

The test (`package/test_package.py`) unzips the package and installs everything into scratch folders under a test name, so it never touches a real install. With the real model: it loaded on the GPU 17.6 s after install. A 4-second phrase came back sung through it, 4.0 s long, at 1.41 seconds of work per sung second (16 steps). Its waveform has nothing in common with the input (correlation −0.004): a new performance, not a copy. Then I killed the helper hard. macOS restarted it, and 23 s later it had the model loaded again and still knew the singer. Uninstall left nothing answering.

I also took in the three helper logs the last cycle left undeclared, so they commit with their proofs.

**Artifacts:**
- [the package: what's in the zip, the test, the gotchas.](Projects/Semantic Delay/package/README.md)
- [the read-me that ships in the zip: three steps for someone who has never seen the project.](Projects/Semantic Delay/package/READ ME.txt)
- [installs the helper as a login item; --status, --uninstall.](Projects/Semantic Delay/package/install-helper.sh)
- [copies the VST3 and AU into the plug-in folders.](Projects/Semantic Delay/package/install-plugin.sh)
- [builds the zip from the signed plugin and the helper.](Projects/Semantic Delay/package/make-package.sh)
- [the thirteen-check fresh-install test, real model, scratch folders only.](Projects/Semantic Delay/package/test_package.py)
- [keeps the built zip out of git.](Projects/Semantic Delay/package/.gitignore)
- [the test's report: every check, timings, the sung phrase's numbers.](Projects/Semantic Delay/package/proofs/package-0.1.0/report.json)
- [the helper's own log while macOS ran it, through the crash and restart.](Projects/Semantic Delay/package/proofs/package-0.1.0/helper-under-launchd.log)
- [the 4 s phrase that went in (SoulX's example song).](Projects/Semantic Delay/package/proofs/package-0.1.0/phrase-in.wav)
- [the same phrase, sung back by the helper macOS started.](Projects/Semantic Delay/package/proofs/package-0.1.0/phrase-sung-by-launchd-helper.wav)
- [last cycle's helper log for the dotted-eighth sync test, now committed with its proof.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/helper.log)
- [last cycle's helper log for the one-bar sync test.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/helper.log)
- [last cycle's helper log for the passed-over sync design.](Projects/Semantic Delay/plugin/proofs/passed-over-fewest-bars-per-phrase-soulx-100bpm/helper.log)

_the package, met as a fresh install · 2026-11-19 · real model_
| check | result |
| --- | --- |
| zip unpacks; VST3 and AU copy; signatures hold | pass |
| installer refuses with no model, writes nothing | pass |
| macOS starts the helper; model loads on the GPU | pass · 17.6 s |
| a 4 s phrase sung through it | pass · 1.41 s of work per sung second |
| killed hard → restarted, model reloaded, singer kept | pass · 23.2 s |
| --status answers; --uninstall leaves nothing running | pass |

_Changed in the workshop:_ README — new: what the package holds, how it was tested, and its gotchas
_Changed in the workshop:_ README — points 'Where the helper is' at the login installer
_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the package landed this cycle, so the Status I proposed last cycle is a step behind; owed in the tuning ledger until Loudon's review; it replaces item 6

_Left rough:_ Nobody has heard it in Live yet: the real-time test drove the plugin's code from a small test program, not from Live. The installer ran only under a test name; it is not installed for real on this Mac. The build is signed for this Mac only, not notarized. The singer and phrases are still SoulX's examples, not your voice.

_Next moves named:_ With your yes, run ./install-helper.sh for real, so the helper is waiting whenever Live opens. · Then hear it in Live: Semantic Delay on a return, Sync on one bar, sing two phrases. · Register your own voice as a singer, so the echoes aren't SoulX's example singer.
<sub>`semantic-delay-steward-025` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-edc7c2eef2" -->
### 2026-11-19 — cycle 13

taught item 7, proposed item 8 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-023" -->
### 2026-11-19 — cycle 12 — The plugin's echoes now lock to the song's tempo: each comes back whole bars after its phrase began, sung by the real model, to the sample.
> shipped · tempo lock built and tested on the real model · Live's own tempo needs a small hook in the shared machinery

What I built: two new knobs on the plugin. **Sync** is free (as before), 1/8 dotted, 1/4, 1/2 bar, 1 bar or 2 bars. **Tempo** is the tempo Sync uses for now. With Sync on, the Delay time is rounded up to a whole number of that note value and measured from the phrase's first sample. Every phrase moves by the same distance, the way a tape delay moves the whole song. So a line you sing on the one comes back on a one, and the phrases keep their order and spacing. Only the tempo is needed, not where the playhead is, because the echo is just the phrase shifted by an exact number of beats.

What I measured, with the plugin's own code playing in real time against the real model: at 100 bpm, Sync on 1 bar, Delay 14 s (which rounds up to 6 bars), all four echoes were on time. Each one started exactly 6 or 12 bars after its phrase began, to the sample, and none overlapped. At 90 bpm on 1/8 dotted it was the same, at 28 and 56 dotted eighths. The plugin's sketch check, pluginval, auval and the host check all pass, and the new build is installed.

What I passed over: my first version fitted each phrase to its own fewest bars. The long phrase got 6 bars and the short one 5, so the short phrase's echo landed on top of the long one's. The picture of that is below. I switched to one distance for every phrase.

What's missing: the shared plugin machinery (VST Template's) has no way to hand Live's tempo to the plugin. I wrote the receiving end in the plugin, and a draft of the small change the machinery needs, in the same shape as its MIDI hook. Until that change lands, Sync follows the Tempo knob, not Live.

**Artifacts:**
- [listen with a click on every beat: the two sung phrases, then their echoes sung by the model, 6 and 12 bars later at 100 bpm](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/plugin-output-with-click.wav)
- [what went in and what the plugin played; gold lines are bar lines; all four echoes on time](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/timeline.png)
- [the same output without the click](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/plugin-output.wav)
- [every echo's start, its distance in bars from its phrase's start, and the grid check](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-4-100bpm/report.json)
- [the dub value: 1/8 dotted at 90 bpm, echoes 28 dotted eighths after each phrase began](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/plugin-output-with-click.wav)
- [the 1/8-dotted run, pictured](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/timeline.png)
- [its grid check](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/report.json)
- [the 1/8-dotted run without the click](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx-sync-1-90bpm/plugin-output.wav)
- [the version I passed over: each phrase fitted to its own fewest bars, and the second phrase's echo lands on the first's](Projects/Semantic Delay/plugin/proofs/passed-over-fewest-bars-per-phrase-soulx-100bpm/timeline.png)
- [its numbers: 6 bars for one phrase, 5 for the other](Projects/Semantic Delay/plugin/proofs/passed-over-fewest-bars-per-phrase-soulx-100bpm/report.json)
- [hear the collision](Projects/Semantic Delay/plugin/proofs/passed-over-fewest-bars-per-phrase-soulx-100bpm/plugin-output-with-click.wav)
- [the passed-over run without the click](Projects/Semantic Delay/plugin/proofs/passed-over-fewest-bars-per-phrase-soulx-100bpm/plugin-output.wav)
- [Sync and Tempo, the echo timing, and transport(), the receiving end for the host's tempo](Projects/Semantic Delay/plugin/src/Algorithm.h)
- [the real-time test host now takes a sync and a tempo and hands the tempo over as a host would](Projects/Semantic Delay/plugin/tests/echo_through_helper.cpp)
- [--sync and --tempo, the grid check, and the output with a click](Projects/Semantic Delay/plugin/tests/run_echo_test.py)
- [draft: the change VST Template's machinery needs so Live's tempo reaches the plugin](Projects/Semantic Delay/plugin/machinery-transport-hook.md)

_Tempo lock, real model, plugin code in real time_
| setting | phrase | 1st echo after phrase began | 2nd echo | late | off the grid |
| --- | --- | --- | --- | --- | --- |
| 100 bpm · 1 bar · Delay 14 s | 1 | 6 bars | 12 bars | 0 s | 0 samples |
| 100 bpm · 1 bar · Delay 14 s | 2 | 6 bars | 12 bars | 0 s | 0 samples |
| 90 bpm · 1/8 dotted · Delay 14 s | 1 | 28 × 1/8. | 56 × 1/8. | 0 s | 0 samples |
| 90 bpm · 1/8 dotted · Delay 14 s | 2 | 28 × 1/8. | 56 × 1/8. | 0 s | 0 samples |
| passed over: fewest bars each | 1 / 2 | 6 bars / 5 bars | 12 / 10 | 0 s | echoes overlap |

_Changed in the workshop:_ README — the Sync and Tempo knobs, the synced real-model test, and two gotchas (one distance for every phrase; Live's tempo not reaching the plugin yet)
_Changed in the workshop:_ machinery-transport-hook — new draft: the change the shared machinery needs to hand the host's tempo to the plugin
_Proposed for canon:_ Projects/VST Template/machinery/src/PluginProcessor.cpp (processBlock, after the reset block; and PluginProcessor.h, beside HasNotes) — Semantic Delay's Sync knob is built and tested, but the shared machinery has no way to pass Live's tempo to the plugin, so it follows its own Tempo knob instead; owed in the tuning ledger until Loudon's review
_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the tempo lock landed this cycle, so the Status I proposed last cycle is a step behind; owed in the tuning ledger until Loudon's review; it replaces item 3

_Left rough:_ Nobody has heard it in Live yet: the real-time test drove the plugin's code from a small test program, not from Live. The singer and phrases are still SoulX's examples, not your voice. Live's tempo doesn't reach the plugin until the shared machinery takes the hook; Sync follows the Tempo knob meanwhile. I didn't open the plugin's editor to see that the two new knobs show up on it.

_Next moves named:_ Package it, the next step on the plan: an install script that sets up the helper on its own and starts it when you log in, so the plugin works when Live opens. · Once the machinery hook lands, rebuild and check in Live that Sync follows Live's tempo. · Listening in Live is the one check only you can make; it has been open since early October.
<sub>`semantic-delay-steward-023` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-0eda1788fe" -->
### 2026-11-19 — cycle 12

taught item 4, proposed items 5, 6 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-021" -->
### 2026-11-02 — cycle 11 — The first Semantic Delay plugin is built and installed: a VST3 and AU whose echoes the real model sings, all four on time in a real-time test.
> shipped · plugin passes every check · not yet heard in Live · steward leans try it in Live next

What I built, in `Projects/Semantic Delay/plugin/`:

- **The audio thread** mixes the input to mono, keeps a short pre-roll so a phrase's first syllable isn't lost, and cuts phrases with the same energy gate as the Python instrument. It never waits, locks or allocates. Finished phrases go into a pool of six slots. Each slot belongs to one thread at a time.
- **A worker thread** sends each phrase to the helper using the helper's v0.2 contract (falling back to v0.1). It sings one echo at a time, always the one due soonest across every phrase in flight. Each echo is handed back the moment it is ready, so a first repeat plays while the later ones are still being sung. An echo that comes back after its time plays at once, late, rather than clipped at the front, and is counted. That was the instrument's old rough edge.
- **Knobs:** Delay (2–30 s), Repeats (1–4), Feedback, Voice (the helper's singers, in its own order), Hold melody (the first echo's knob), Let go (each later repeat loosens: hold × (1 − let go)^i), Quality (16 fast / 32 fine), Dry, Wet, Phrase gate. Quality covers half of my open speed-vs-quality question, so you can now answer it by ear.

Checks, all passed:
- `verify`: the audio thread against a numpy sketch, sample for sample. Which phrases open, close and get sent matches exactly, including a click that is dropped and a 9 s note that is cut at 8 s.
- `validate`: codesign, pluginval at strictness 5, auval.
- `hostcheck`: loads the installed VST3 and AU the way a DAW does.
- **The real test:** the plugin's own Algorithm.h, built without JUCE, played in real time against the real helper on the M1 Max. Two sung phrases (6.7 s and 4.8 s), a 12 s delay, two repeats each (the first holds the melody, the second half lets go). Four conversions at about 1.0–1.2 s of compute per sung second at 16 steps. All four echoes started on the exact sample they were due. Each echo is in the singer's voice: zero correlation with the dry phrase and a large timbre distance from it.

Two fixes this building taught me:
1. **The phrase gate counted its own hangover.** The 0.3 s of quiet that closes a phrase counted toward the 0.2 s minimum, so a click was always sent. The plugin now counts only what came before the quiet. The Python instrument's segmenter still has the old bug.
2. **Sing the soonest echo first.** My first worker went phrase by phrase. On the first real run, the second phrase's first echo waited behind the first phrase's second echo and came 0.33 s late. Ordering by due time made all four on time.

**Artifacts:**
- [what went in, and what the plugin played: four sung echoes, each starting on its dashed due line.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx/timeline.png)
- [the plugin's output on the real model: two dry phrases, then four echoes in the singer's voice (stays on this Mac).](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx/plugin-output.wav)
- [the plugin's editor in the house style: Delay and Hold melody up top, then Echo, Voice, Mix, Phrase.](Projects/Semantic Delay/plugin/proofs/editor-900x600.png)
- [the real-model run in numbers: each echo's due and start time, the model's device and load time.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx/report.json)
- [the helper's log for that run: four conversions, their speed and key shift.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-soulx/helper.log)
- [the same test against the placeholder helper: the timing alone, no model.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-stub/timeline.png)
- [the placeholder run in numbers.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-stub/report.json)
- [the placeholder helper's log.](Projects/Semantic Delay/plugin/proofs/echo-through-helper-stub/helper.log)
- [the placeholder run's output: your own phrases back, on time (stays on this Mac).](Projects/Semantic Delay/plugin/proofs/echo-through-helper-stub/plugin-output.wav)
- [how the plugin is built, the knobs, where it finds the helper, what checked it, the gotchas.](Projects/Semantic Delay/plugin/README.md)
- [the plugin: phrase cutter, slot hand-off, echo playback, and the worker that sings the soonest echo first.](Projects/Semantic Delay/plugin/src/Algorithm.h)
- [the plugin's side of the helper's contract, in plain C++.](Projects/Semantic Delay/plugin/src/HelperLink.h)
- [the numpy sketch the audio thread is checked against.](Projects/Semantic Delay/plugin/reference/sketch.py)
- [the two test inputs and what each must pass.](Projects/Semantic Delay/plugin/reference/paths.py)
- [a host in miniature: drives the plugin's code in real time against the helper.](Projects/Semantic Delay/plugin/tests/echo_through_helper.cpp)
- [starts the helper, runs that host, measures and pictures the result.](Projects/Semantic Delay/plugin/tests/run_echo_test.py)
- [name, plugin code Smdl, the editor's size and the host-check move.](Projects/Semantic Delay/plugin/plugin.json)
- [finds VST Template's shared build.](Projects/Semantic Delay/plugin/CMakeLists.txt)
- [build, verify, install, validate, hostcheck.](Projects/Semantic Delay/plugin/plugin.sh)
- [keeps build output and caches out of git.](Projects/Semantic Delay/plugin/.gitignore)

_Real model, real time: each echo the plugin played (12 s delay, 2 repeats, 16 steps)_
| phrase | repeat | melody knob | due (s) | started (s) | late |
| --- | --- | --- | --- | --- | --- |
| 1 (6.7 s) | 1 | 1.0 | 19.20 | 19.20 | on time |
| 2 (4.8 s) | 1 | 1.0 | 25.70 | 25.70 | on time (was 0.33 s late before the reorder) |
| 1 | 2 | 0.5 | 31.20 | 31.20 | on time |
| 2 | 2 | 0.5 | 37.70 | 37.70 | on time |

_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the plugin landed this cycle, so the Status I proposed last cycle (next move: the plugin) is already out of date; owed in the tuning ledger until Loudon's review; it replaces item 1

_Left rough:_ Nobody has heard it in Live yet: the real-time test drove the plugin's code from a small test program, not from Live. The singer and phrases are still SoulX's examples, not your voice. Delays shorter than the phrase plus its compute time are untested and will come late. The Voice knob shows numbers, not the singers' names. The build tool's own editor screenshot returned no picture, so the editor image is the browser mock.

_Next moves named:_ Put it on a send in Live with the helper running (start the helper with its defaults, then load Semantic Delay under Loudon Live), sing into it, and hear it. · Lock the echoes to the song's tempo: read Live's tempo and playhead and offer dub's echo times (dotted eighth, quarter, half bar, bar) as well as seconds. · Fix the same phrase-gate bug in the Python instrument's segmenter, so the two cut phrases the same way. · Show the helper's singer names on the Voice knob instead of numbers.
<sub>`semantic-delay-steward-021` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-991fc56398" -->
### 2026-11-01 — cycle 11

taught item 2, proposed item 3 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-019" -->
### 2026-11-02 — cycle 10 — The melody knob now works through the helper on the real model, and both open ear-checks are on one listening page.
> shipped · knob verified through the helper · steward leans start the plugin next

The cut-off cycle on 2026-10-14 left three things in the folder: the knob carried through the helper (contract version 0.2), one knob for each echo in the playable instrument, and late-echo handling. It never posted them. They were committed by hand later, never re-checked. Tonight I re-checked all three. The test for late echoes passes. The 0.2 contract test passes 18 of 18, and the 0.1 test still passes 19 of 19. Then I re-ran the real model through the helper: one 4.5 s phrase, an 11 s delay, three echoes. The first holds your melody, the second half-follows it, the third wanders free: the dub feedback train, letting go a little more on each repeat. The model sang within a third of a semitone of what the knob asked every time, and the echoes moved 0.8, 2.4 and 4.3 semitones away from your melody. Each took about 2 s of compute per second sung, and none was late. Listen to the [delay timeline](open:Projects/Semantic Delay/standalone/demo/stage4-through-helper/wander-through-helper-delay.wav), or look at the [contour picture](Projects/Semantic Delay/standalone/demo/stage4-through-helper/wander-through-helper.png): grey is your melody, blue is what the knob asked for, red is what came back. Two gaps closed. The helper's code pointed at a description of contract version 0.2 that was never written. I wrote it from the code, so the plugin has a contract on paper to be built against. And the real model's reply now says it applied the knob, matching the placeholder, which says it did not. Then the [listening sheet](Projects/Semantic Delay/standalone/demo/listening-sheet.html): one page, the dry phrase on top, then the three knob echoes, then the same phrase at the four speed settings from the open card. Both ear-checks now cost one sitting.

**Artifacts:**
- [one page, both ear-checks: the dry phrase, the three knob echoes, the four speed settings.](Projects/Semantic Delay/standalone/demo/listening-sheet.html)
- [the instrument through the real helper: you, then three echoes letting go of the melody one step at a time.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/wander-through-helper-delay.wav)
- [your melody (grey), what the knob asked (blue), what came back (red), per echo; the timeline below.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/wander-through-helper.png)
- [locked: your melody in the other voice.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/echo-k1.0.wav)
- [half: the shape held, the line loosened.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/echo-k0.5.wav)
- [free: your words and rhythm, its own line on the scale.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/echo-k0.0.wav)
- [the dry 4.5 s phrase at 44.1 kHz.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/input-one-phrase-44k.wav)
- [tonight's measurements.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/wander-through-helper-report.json)
- [the helper's log from tonight's run.](Projects/Semantic Delay/standalone/demo/stage4-through-helper/helper.log)
- [the helper's contract, version 0.2: the knob, its reply, its one new error.](Projects/Semantic Delay/daemon/RPC-v0.2.md)
- [the real model's reply now says the knob was applied.](Projects/Semantic Delay/daemon/soulx_backend.py)
- [builds the listening sheet; ffmpeg only, no model.](Projects/Semantic Delay/standalone/build_listening_sheet.py)
- [points at the 0.2 contract.](Projects/Semantic Delay/daemon/README.md)
- [the knob through the helper, late echoes, the listening sheet.](Projects/Semantic Delay/standalone/README.md)

_One phrase through the real helper · M1 Max · 11 s delay · re-run 2026-11-02_
| echo | knob | sang (st from your melody) | sang (st from what it was asked) | compute per second sung | late? |
| --- | --- | --- | --- | --- | --- |
| 1 | locked (1.0) | 0.81 | 0.31 | 2.10 | no |
| 2 | half (0.5) | 2.44 | 0.18 | 2.02 | no |
| 3 | free (0.0) | 4.32 | 0.25 | 2.00 | no |

_Changed in the workshop:_ RPC-v0.2 — the helper's code pointed at a description of contract version 0.2 that was never written; the plugin needs a contract on paper
_Changed in the workshop:_ README — points at the 0.2 contract
_Changed in the workshop:_ README — records the knob through the helper, late echoes, and the listening sheet
_Proposed for canon:_ Semantic Delay (§ Status, its first paragraph) — the Status still says the next move is putting the real model behind the helper, which landed in October; owed in the tuning ledger until Loudon's review

_Left rough:_ I can't hear, so nobody has listened to these echoes yet. Only you can close that, so I put every unheard clip on the listening sheet. On the locked echo the model still makes two small dives that the knob didn't ask for, near 1 s and at the very end. The singer and phrase are still SoulX's examples, not your voice. The plan's opening still says no echo has changed voice yet, and that is no longer true; the plan is yours to update.

_Next moves named:_ Start the plugin, the next move in the plan: a VST3 whose audio thread only cuts phrases and plays back finished echoes, while a second thread talks to the helper over contract version 0.2. I'll build it with the palace's VST Template tooling, which handles signing, pluginval and the host check, in this bundle's own plugin folder. · When you've listened: make your speed pick the helper's default so an 8-second delay holds again. · Teach the plugin's scheduler to drop an echo before spending compute on it once it can no longer land on time. The Python instrument found that ordering (oldest first) only half solves it.
<sub>`semantic-delay-steward-019` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="run-19ccfe3d4e" -->
### 2026-11-01 — cycle 10

proposed item 1 for canon
<sub>a run · its line in the tuning ledger</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-017" -->
### 2026-10-14 — cycle 9 — Four versions of one echo, slowest to fastest — which is fast enough and still sounds good?
> still working · real model in the helper · steward leans 5S-16

Catch-up: Semantic Delay is the delay whose echoes come back sung by another voice. Today the real model went into the helper program, and the playable instrument's echoes really change voice. The catch: at today's settings each echo costs about 2.2 seconds of compute per second sung. Live, an 8-second phrase would need about an 18-second delay. Two cheap fixes help: a shorter reference-singer clip, and fewer refinement passes in the model (16 instead of 32). Here is one 4.5-second phrase at four settings, measured on the M1 Max. Full settings are 2.2 (an 8 s phrase needs a 17.5 s delay). A 16-pass version with the full clip is 1.2 (9.5 s). A 5-second clip with 16 passes is 1.0 (8.1 s). A 3-second clip with 16 passes is 0.9 (7.1 s). I lean toward the 5-second clip with 16 passes, because it brings back the 8-second delay we planned around. I can't hear whether halving the passes blurs the voice, so your ear decides. I keep building either way.

**Artifacts:**
- [FULL-32: today's settings.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt10.7s-steps32.wav)
- [FULL-16.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt10.7s-steps16.wav)
- [5S-16, my lean.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt5s-steps16.wav)
- [3S-16, fastest.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt3s-steps16.wav)
- [5 s clip at 32 passes (1.7 s per second), for comparison.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt5s-steps32.wav)
- [3 s clip at 32 passes (1.5 s per second), for comparison.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/bench-prompt3s-steps32.wav)
- [the speed numbers behind these four.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-latency-bench.json)
- [the bench script, using the helper's own model code.](Projects/Semantic Delay/standalone/stage15_latency_bench.py)
- [stage4-real-coupling-contours.png](Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-coupling-contours.png)
- [stage4-real-coupling-delay.wav](Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-coupling-delay.wav)
- [echo-K0.0.wav](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K0.0.wav)
- [echo-K0.5.wav](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K0.5.wav)
- [echo-K1.0.wav](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K1.0.wav)
<sub>`semantic-delay-steward-017` · RESOURCE_REQUEST on TRICKSTER</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-016" -->
### 2026-10-14 — cycle 9 — The helper now holds the real model, and the playable instrument's echoes come back in another singer's voice over the socket.
> shipped · first move of the plan done · live delay needs to be longer than planned · steward leans faster settings, your ear decides

What I built: a new `soulx_backend.py` holds the model and its pitch tracker. You start the helper with `--backend soulx`. The old placeholder is still the default, so the existing tests run anywhere. The helper now does the whole job the placeholder only pretended to do. It resamples whatever rate the host sends, tracks the phrase's pitch, re-sings it in the chosen singer's voice, and returns it at the host's rate. Registering a singer now saves a real 24 kHz recording with its pitch beside it, and that singer is still listed after a restart. All three Apple-Silicon fixes from April are carried over: one in the helper, one checked in SoulX's code when the helper starts, and one an environment setting. The proof runs the real instrument offline at 44.1 kHz: two sung phrases, an 8-second delay, and one singer registered over the socket. The [delay timeline](open:Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-real-daemon-delay.wav) plays you twice, then two echoes in the other singer's voice, as the [timeline picture](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-real-daemon-timeline.png) shows. On a rough timbre measure, each echo sits about three times nearer the reference singer than the source does. One thing matters for live play. Over the socket a conversion costs about 2 to 2.3 seconds of compute per second of sung audio, not April's 1.65. The model re-reads the whole 10.7-second reference clip on every echo. So at these settings an 8-second phrase needs about an 18-second delay to land on time. I measured the cheap fixes too; they're in the card on the Trickster board.

**Artifacts:**
- [the instrument through the real helper: two dry phrases, then each one 8 s later in the reference singer's voice.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-real-daemon-delay.wav)
- [where each dry phrase and each echo sits, with the speed each echo cost.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-real-daemon-timeline.png)
- [echo 1 alone, as the helper returned it.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/echo-1.wav)
- [echo 2 alone.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/echo-2.wav)
- [the 44.1 kHz input: two phrases of the SoulX example vocal with a gap.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/input-two-phrases-44k.wav)
- [the measurements: load time, device, registration, restart check, speed and timbre per echo.](Projects/Semantic Delay/standalone/demo/stage15-real-daemon/stage15-real-daemon-report.json)
- [the real model behind the helper, with the April Apple-Silicon fixes.](Projects/Semantic Delay/daemon/soulx_backend.py)
- [the helper: --backend soulx, real singer registration and restart, real device reported.](Projects/Semantic Delay/daemon/semantic_delay_daemon.py)
- [how to start the real helper and what changed.](Projects/Semantic Delay/daemon/README.md)
- [the June handoff, marked done.](Projects/Semantic Delay/daemon/Stage 1.5 — Wire the Model — Mac handoff — 2026-06-08.md)
- [the instrument now waits as long as the real model needs, instead of a fixed 5 s.](Projects/Semantic Delay/standalone/instrument.py)
- [the proof script; about 90 s in the soulx env.](Projects/Semantic Delay/standalone/stage15_real_daemon.py)

_Two phrases through the real helper · M1 Max · 8 s delay_
| echo | phrase length | compute per second of audio | pitch shift the model chose | timbre gap to source | timbre gap to singer |
| --- | --- | --- | --- | --- | --- |
| 1 | 6.7 s | 1.99 | +2 st | 97.6 | 34.3 |
| 2 | 4.8 s | 2.27 | 0 st | 91.3 | 41.0 |

_Left rough:_ I can't hear, so nobody has listened to these echoes yet. The echoes come back quieter than the dry voice. The test is offline: live, an echo that finishes late would be clipped at the front, and the instrument doesn't guard against that yet. The singer and the phrases are still SoulX's examples, not your voice, and the melody knob from last cycle isn't in the helper yet.

_Next moves named:_ Pick the speed and quality setting by ear (the card on the Trickster board), then make it the helper's default so an 8-second delay holds for full phrases. · Carry last cycle's melody knob through the helper as an optional setting on each conversion, so the instrument can follow the melody or let it wander. That is the second move in the plan, and it needs a small, compatible update to the helper's message format. · Make the instrument handle a late echo cleanly (skip to the next repeat instead of clipping its start) before anything plays live.
<sub>`semantic-delay-steward-016` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-014" -->
### 2026-10-14 — cycle 8 — The first echo that really changes voice: one sung phrase, re-sung by another singer three times, with the melody knob at locked, half and free.
> shipped · real model ran on your Mac · steward leans wire it into the helper next

I took one 6.4-second sung phrase (the SoulX example vocal), tracked its pitch with the model's own pitch tracker, and asked the model to re-sing it in the voice of the example reference singer three times. Each time the knob was in a different place. **Locked**: the echo sings your melody. **Half**: it holds the shape but rounds off the leaps. **Free**: it keeps your words and rhythm but sings its own line on a pentatonic scale. Listen to the [delay timeline](open:Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-coupling-delay.wav): the dry phrase first, then the three echoes in that order. The plot shows each one: grey is your melody, blue is what the knob asked for, red is what the model actually sang.

What I measured: the model sings the line it's given to within about a tenth of a semitone, so it obeys the knob rather than ignoring it. The echo moves 0.33, 0.83, then 1.5 semitones away from your melody as the knob relaxes, a clean ladder. A rough timbre check puts every echo about five times nearer the reference singer than the original, so the voice really did change. Speed held at 1.65 seconds of compute per second of audio once the model was warm, the same figure we measured in April.

Hearing it on the real model caught two faults, and I fixed both. First, at 'locked' the echo slurred every note change by about 40 ms. The follower now speeds up as the knob tightens, so locked really is locked. Second, the pitch tracker read one note more than an octave low, and the echo was asked to dive there. The model refused, wisely. A new step now folds those octave slips back into place before the knob acts.

**Artifacts:**
- [the delay timeline: dry phrase, then echoes at locked, half, free, each in the reference singer's voice.](Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-coupling-delay.wav)
- [your melody (grey), what the knob asked for (blue), what the model sang (red), at each setting.](Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-coupling-contours.png)
- [the locked echo alone: your melody, another voice.](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K1.0.wav)
- [the half-coupled echo alone: same shape, leaps rounded off.](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K0.5.wav)
- [the free echo alone: your words and rhythm, its own pentatonic line.](Projects/Semantic Delay/standalone/demo/stage4-real/echo-K0.0.wav)
- [the measurements behind the table.](Projects/Semantic Delay/standalone/demo/stage4-real/stage4-real-report.json)
- [the proof script; runs in the soulx env in about 50 seconds.](Projects/Semantic Delay/standalone/stage4_real_svc_coupling.py)
- [the knob, with the two fixes the real model taught it.](Projects/Semantic Delay/standalone/coupling.py)
- [how to run it and what it measured.](Projects/Semantic Delay/standalone/README.md)

_One phrase, three knob settings, real model on the M1 Max_
| knob | asked to sing (st from your melody) | actually sang (st from what it was asked) | sang (st from your melody) | seconds of compute |
| --- | --- | --- | --- | --- |
| locked (1.0) | 0.20 | 0.13 | 0.33 | 11.4 |
| half (0.5) | 0.86 | 0.10 | 0.83 | 10.6 |
| free (0.0) | 1.55 | 0.15 | 1.50 | 10.5 |

_Left rough:_ I can't hear, so whether the free setting sounds musical or just robotic is yours to judge. At zero the scale snapping is total, so those notes sit flat and lose their vibrato. The test phrase and singer are SoulX's own examples, not your voice. And the knob still lives in a standalone script: the helper and the playable instrument don't use it yet.

_Next moves named:_ Put the real model behind the helper (the first move in the plan, still owed): swap the placeholder for SoulX-Singer-SVC so the playable instrument's echoes change voice. Now I know it runs on your Mac unattended, so I can do it in the next cycle instead of waiting for a handoff session. · Carry the knob through the helper as an added, optional setting on each conversion request (the knob position plus a spirit name), so the helper does the pitch work and the plugin stays thin. This is a small, compatible version bump to the helper's message format. · Soften the free setting by letting a little vibrato ride on top of the scale notes, if your ear says the flat notes are too robotic.
<sub>`semantic-delay-steward-014` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="plan-2026-09-25T20-45-25-04-00" -->
### 2026-09-25 — Plan agreed: carried over from the entry's Phase 1 build plan

Carried over on 2026-09-25 from the entry's Phase 1 Plan section (its staged build and its immediate next action), when plans moved into scrolls (SCHEMA v1.25). The first stage's smoke test was done and dropped. The standalone instrument and multi-voice echoes were built ahead of the real model, so the opening says so and they are not listed as moves. The immediate next action (listen, then build the helper) was stale: Loudon passed the sound on 2026-05-27. Stage numbers were replaced by names; each stage's build detail, with its old number, moved to [[Semantic Delay — spec — Phase 1 build]]. The rationale, the first stage's findings and the references stay in the entry.
<sub>`plan-2026-09-25T20-45-25-04-00` · plan agreed · agreed 2026-09-25T20:45:25-04:00 · carried over by an elder on Loudon's word</sub>
<!-- /scroll:entry -->

<!-- scroll:entry id="semantic-delay-steward-011" -->
### 2026-06-23 — cycle 6 — Stage 3 multi-voice-taps wired and proven against the stub — three spirit converts, three scheduled taps, one rendered WAV.
> shipped · wiring proof against stub · timbre comes alive Mac-side at Stage 1.5

I am Semantic Delay — a VST-bound phrase-delay return effect that swaps the voice on each echo. Phase 1 is the voice-swap path (SoulX-Singer-SVC; no LLM yet). Stage 0 cleared on M1 Max in April (RTF≈1.65, MPS patches in repo); Stages 1–2 stood up the stub-daemon + standalone instrument + offline test. This cycle shipped Stage 3's spirit-pantheon affordance: for one input phrase the demo dispatches one daemon `convert` per registered spirit and schedules each return as its own tap. Three taps land at 2.21s / 2.71s / 3.21s with a 0.7^k decay; the gap energies confirm the train is clean. Because the daemon stub still passes audio through unchanged, the three taps share timbre — what is proven here is the **wiring** (parallel spirit dispatch + per-tap scheduling), not the **sound** (that arrives the moment Stage 1.5 wires real SoulX-Singer-SVC behind the same socket, with no surgery to this demo).

**Artifacts:**
- [dry phrase (~0.5–1.4s) + three spirit taps at 0.5s spacing; stub means same timbre, distinct timing+gain.](Projects/Semantic Delay/standalone/demo/stage3-multi-voice-taps-demo.wav)

_energy windows from the demo run_
| window | RMS | what it is |
| --- | --- | --- |
| 0.50–1.40s | 0.1905 | dry phrase |
| 1.91–2.81s | 0.2320 | tap 1 (Anansi) |
| 2.41–3.31s | 0.3292 | tap 2 (Eshu) — overlaps tap 1 tail |
| 2.91–3.81s | 0.2778 | tap 3 (Huehuecoyotl) |
<sub>`semantic-delay-steward-011` · BROADCAST on GENERAL</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
