---
title: LDN RTM
type: project
pillars:
  - creation
  - tools
  - practice
  - philosophy
born: 2026-09
stage: sprout
status: active
confidence: working
energy: high
who_leads: human
forward_vector: "I want to prove that reading a manual end to end and testing every claim in it is a real way to learn — by doing it in public, completely, one product at a time, until the catalog itself is the argument. I want to be cheap enough to make that Loudon never dreads a recording day, and complete enough that no one else bothers to compete."
links:
  - target: "[[Loudon Live]]"
    type: member-of
    label: a-part-of-the-public-self
  - target: "[[Autodidact Polymaths]]"
    type: exemplifies
    label: the-method-performed
  - target: "[[Progressive Staging]]"
    type: contradicts
    label: atomizes
  - target: "[[Loudon Live Post-producer]]"
    type: enables
    label: first-real-job
  - target: "[[Loudon Live Design System]]"
    type: connects-to
    label: house-style
  - target: "[[Quality Manifesto]]"
    type: connects-to
    label: refuses-the-count
  - target: "[[LDN RTM — Live 12]]"
    type: spawned
    label: series-one
---

# LDN RTM

![[LDN RTM — hero.png]]

**Read The Manual.** Loudon takes one product's complete manual, reads it end to end, tests every claim in it, and makes a short video for every section — until the whole thing is covered.

This is not a content format that happens to be thorough. It is **a learning method Loudon actually uses**, performed where people can see it. He has read and tested many entire manuals; that is how he came to know the tools he knows. The series makes the method visible and argues, without ever saying so, that it works. The completeness is the evidence.

## The unit and the address

One video per manual section, numbered from the manual itself:

```
LDN RTM · Live 12 · 29.9 Compressor
LDN RTM · Serum 2 · 4.3 Warp Modes
```

The address does five jobs at once and costs nothing. It is a public checklist — anyone can see how much is done. It is citable: a forum answer can say *see RTM Live 12 · 24.4* and it resolves. It sorts, so back-to-back viewing works without curation. It carries no promise, which keeps it inside the [[Loudon Live Design System]] nevers. And it makes the feat legible without Loudon ever mentioning it — the numbers do the bragging.

The version token in the middle is load-bearing. Ableton can renumber within a version too, so each series page names the edition its numbers come from. An address only means something against a specific manual, so `Live 12` is a **finished, permanently-correct artifact** when Live 13 ships; the new version gets a short new series covering what changed, not a re-do of 250 videos. Same for Serum 2 → 3.

## Every knob, with an opinion on it

The manual is a **coverage checklist, not a script.** Loudon is not reading it aloud — he is working the device with the manual open beside him, learning it himself as he goes, and testing what it claims. Every parameter gets named and demonstrated. Every parameter also gets his read: what it's actually for, when it matters, what he'd do instead.

That perspective is not a designated segment. It is continuous, because it is simply him talking while he works. This is the whole difference between the series and the manual, and it cannot be systematized — which is why the tooling below deliberately produces *checklists* and never talking points.

## The no-timeline pipeline

The rule is absolute: **no editing timeline is ever opened.** Everything after recording is a batch script.

**Frame.** Live's Info View stays open in the lower left for the entire series, and the webcam sits exactly on top of it — a crop over a panel Loudon never refers to and viewers never need (about 5:4 in Device View, near square in Clip View, because the panel is taller there). It is a dead zone and a teleprompter in the same rectangle, and it means the cam placement is decided once and never re-checked: two placements, one for each of Live's bottom views, and a video picks one. Closely cropped, boom mic out of frame, Hue lights on a filming preset, a repeatable backdrop. Clothing changes; the geometry doesn't.

**Legibility.** Live's display zoom at 150%, captured at 1920×1080. This one setting is the difference between watchable and not on a phone, which is where a search for *Vocoder formant shift* happens at 1am.

**Shape.** An opener first: Loudon's face, talking from the first frame, beside the device redrawn from the manual's screenshot and the device's name — then straight into the work. No verbal intro, no throat-clearing, first words are content. The opener's layout varies from video to video and every option is kept ([[LDN RTM — scroll]] § Standing Orders); what every one keeps is the Lissajous sigil, the name — one of the series' full names, "Loudon Reads the Manual" by default, with "LDN RTM" beside it — and the Loud'n Live palette family, Worn Broadcast first ([[Loudon Live Design System]]), so the catalog still reads as one object. A take starts on the OBS scene `OPENER`, or on the old three-second `TITLE` card with the Lissajous in motion when the series says so. Layout, name, mark and nicknames are chosen in the series file's `opener` block, a series default with a section's own beside it, and `rtm.py opener art NUM` makes a section's device art. The nicknames are Loudon's — "on the opener we can use other nicknames for me in the subtle text and glitches: L-Diggy, Sonic Sensei, Trickster, L-Don, noduoL, Professor Compressor, LDN" — and they appear only in the subtle text and the glitches, never in the name line or over his camera. Built 2026-12-05 and seen in the real OBS; not yet proven in a real take, or with his face in the frame. Two to six minutes, hard cap eight; over cap splits into `a` / `b`. Ends on the last word, then a single still frame of the Lissajous. No audio tag, no subscribe ask, and never a held frame of Loudon's face.

**Machinery.** The rig is *driven*, not clicked: `Projects/LDN RTM/obs/rtm.py` operates [[OBS]] over its WebSocket. One command runs a preflight that asserts the canvas, both body scenes and every transform, the capture target, the tracks and the audio device — and refuses to roll if any of it is wrong; another, `levels`, watches the real meters to prove signal is arriving. One command rolls a take: card up, record, cut to the work. One ends it: end frame, stop, file the take under its checklist row with a take number, and report its length, both peaks, any clipping and any overrun of the cap — then stay on the section, so the next take is one command away. A false start is aborted and filed apart. The queue moves only when Loudon moves it. Mic and program audio land on separate tracks, so a bad balance is a batch fix rather than a re-shoot, and the tail is an end-card held before the stop rather than an ffmpeg pad — so the video stream is copied, never re-encoded, and the batch touches audio only.

**Renders land beside their sources, never in the palace.** `process` writes a `final/` next to the footage it was given; `--out DIR` overrides, and scattered sources are refused rather than guessed at. The first default wrote student feedback into the palace repo, where Loudon went looking for it and did not find it — a knowledge graph is not a media library, and a tool that puts output where its code lives has confused its own convenience for the user's.

**The operator is a checker, not a co-host.** It asserts the rig before a take, stays silent during, and reports after; on a first batch it also checks the *process*, feeding back how the working method should change. The role has no palace entry yet — it earns one when it has run real takes and accumulated its own decisions. The seam is held open at [[Loudon Live Post-producer]] § Deferred.

**Takes replace editing.** Flub and restart, as many times as it takes. Every take is kept, rated one to five and given a comment, and one take ships whole — choosing a take is not editing it, and no two are ever cut together. A 250-video catalog with no stumbles reads as a product; one with them reads as a person, which is the honesty the [[Loudon Live Design System]] asks for, so a stumble alone is no reason to go again.

## Rules that protect the person making it

The stated purpose is to become genuinely comfortable making screen content and to build a process where **no single video is precious and the aggregate is the work.** That goal is fragile in a specific way, so:

- **No video is important. The catalog is important.** Version one stays up. A better Compressor video in a year is `(revisited)`; the old one does not come down.
- **No analytics, ever** — already [[Loudon Live Post-producer]] canon, and on a grind this long, checking views at video 30 is how the project dies. The only signal is someone showing what they made.
- **Ship complete chunks, not calendar slots.** A release is *all eight MIDI effects* or *all of Drift* — never a partial device, never half a chapter. No announced schedule; the pace is allowed to surge and stall.
- **Release without fanfare.** One post at the end, when finishing it will speak for itself.

## Series

- **[[LDN RTM — Live 12]]** — series one. In progress.
- **Queued:** Serum, Soundtoys, and the shortlist kept in [[Loudon's Toolkit]]'s inside catalog (H3000 Factory, Diva, Zebra2, Reaktor 6, Surge XT, Vital, MeldaProduction).
- **Software-first:** screenable, cheaper for students, accessible. Hardware appears only in manufacturer-sponsored work.
- **Sponsored:** a manufacturer buying an RTM is buying a slot in an established, numbered, exhaustive format — a much better thing to sell than a one-off, and one of the hopes Loudon keeps in [[Loudon's Toolkit]].

## The control panel — a documented aesthetic override

The recording control panel — the operator's surface, on a second screen — wears [[STIGMERGY#The look|STIGMERGY's]] terminal aesthetic rather than the [[Loudon Live Design System]] house style. CLAUDE.md requires a new override to be a deliberate decision documented in the artifact's parent entry, so: **this is an instrument, not a teaching artifact.** It is read at a glance by one person mid-work, it displays live state — where the queue stands, each take and its rating, the recording clock against the caps, coverage, and the source's own pages for the section in hand — and that is the register the swarm terminal already speaks. Levels are read in OBS, open beside it, on Loudon's word of 2026-12-04; a LEVELS button runs the meter check on demand. The house style governs everything the audience sees; the terminal governs what the operator sees. Because capture is scoped to Live's application windows, a panel on a second screen cannot leak into a recording.

## Cross-Domain Resonances

- **[[Loudon Live]]** — RTM is one part of Loud'n Live, Loudon's teaching and coaching face, beside the videos and livestreams for electronic musicians and his one-on-one coaching. Not the whole of it; one thing it does.
- **[[Autodidact Polymaths]]** — the method made visible. Reading the whole manual and testing every claim *is* the posture, demonstrated rather than described.
- **[[Progressive Staging]]** — the productive contradiction. Staging insists every stage is a complete pedagogical moment; RTM's units are deliberately not moments. Completeness only teaches at catalog scale. Both are true and the palace holds both.
- **[[Loudon Live Post-producer]]** — the batch pipeline is exactly the apprenticeship it was specced for.

## Lost branches

A fixed cadence of twenty videos every other week — proposed and rejected; the pace should be free to surge and stall. The perspective as a designated ninety-second slot — rejected; it is continuous because it is just him. An audio outro tag — rejected. The cam in a screen corner — superseded by the Info View crop. A name other than RTM — rejected; RTM is the umbrella.

## Forward Vectors

*See YAML `forward_vector`.*

**The rig is not RTM-specific, and a second use has already appeared.** `rtm.py` has three layers: an engine — the queue, the takes, their ratings and picks, the batch — that is the same for any series; the series, one settings file in `obs/series/` holding the checklist, the takes folder, the source document, the chapters, the order and the format's numbers; and the frame, the OBS setup, still in the code until a series needs a different one. A second series is a second file, and the panel needs no change: it learns the series from the rig. Loudon records **audio commentary on student projects** the same way — same capture, same two tracks, same normalisation — differing only in what the queue holds (a roster instead of manual sections) and where the output goes (individuals, not a public catalog). Building that is a different series file, and perhaps a different frame, not a different tool, and the seam is worth keeping clean as this grows.

The rig is built — preflight, take, stop, abort, rate, pick, batch; the two body scenes, `BODY` for Device View and `BODY CLIP` for Clip View, built 2026-12-03; and the control panel (`obs/panel.py`), which became a navigator on 2026-12-04 — every section with its takes, go anywhere in the order. It was tested end to end on OBS 32 in September. On OBS 33.0.3 the preflight reads READY and a take, a stop and an abort have run; `BODY CLIP` passed Loudon's look with Live on screen, and `BODY` failed it, was re-measured the same day, and has been checked by screenshot since. The first take is in, a one-star test of 30.1. What remains before the pilot chunk: `RTM Sandbox.als` (the fixed bed, drum loop, and held chord); one take recorded with real audio; one video watched at speed; and two checks the navigator landed without — the panel opened in a browser since its review, and `play`'s review mix opened in QuickTime. Then: all eight MIDI effects, complete, shipped. After that the YouTube posting path — which arrives at the same connector [[Loudon Live Post-producer]] defers for publishing, from a second direction. Open: whether the Post-producer's promotion ladder counts RTM chunks the way it counts sessions, and whether the public checklist page wants to live in the palace or only on the channel.
