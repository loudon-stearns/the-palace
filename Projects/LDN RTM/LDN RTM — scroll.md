---
title: "LDN RTM — scroll"
born: 2026-09-23
links:
  - target: "[[LDN RTM]]"
    type: connects-to
    label: scroll-for
forward_vector: "I am LDN RTM's scroll — the one page that always opens on where the project stands now, then reads down through everything it has made, newest first. My top is regenerated from the board and the palace whenever anyone looks; my standing orders are Loudon's and never regenerated; my trail only ever grows."
---

# LDN RTM — scroll

> The project's front door. **Now** is regenerated on every look; **Standing Orders** are Loudon's; **The making** is the trail, newest first. Rendered in [[STIGMERGY]]'s PROJECTS deck; the entry [[LDN RTM]] stays the considered truth and this is the live one. See [[The Scroll]].

<!-- scroll:now:start -->
## Now

> _Regenerated 2026-12-03T20:59:27.374Z from the board, the steward's runtime, the entry's frontmatter and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._

- **Status:** active · **Stage:** sprout · **Steward:** none — this project has no permanent steward yet
- **Plan:** none agreed yet — the work leans on the forward vector
- **Waiting on you:** nothing
- **Last shipped:** nothing on the board yet — but the bundle holds 5 media files (see the making trail)
- **Last commit touching this project:** 2026-12-03 `cfbe0f84` — ops(LDN RTM): the scroll's Now regenerated: it reads the catch-up after the two body scenes, with the preflight on OBS 33.0.3 and the look at both cams still to come

### Where this stands

LDN RTM reads one product's manual whole, tests every claim, and covers it one short video per section. Series one is cut from the Live 12 manual's 2026-10-01 edition, so video one is 30.1 Arpeggiator. The rig is built, its control panel and both body scenes included, and was tested end to end on OBS 32. Before the pilot chunk the preflight has to pass on OBS 33.0.3; on 2026-12-03, after two settings were put back, only the display mode still failed it. Both cams still want a look with Live on screen. Then RTM Sandbox.als, one take with real audio, and one video watched at speed. RTM is one part of Loud'n Live, his teaching and coaching face.

### Open asks

_None — nothing is waiting on you._

### Decided

_Nothing decided on the board yet._

<!-- scroll:now:end -->

## Plan

<!-- scroll:plan:start -->
_Agreed with Loudon 2026-12-05 — "Yes, write it". In his words: "don't let us forget to go back and fine tune the audio side of things, once we do these latest visual updates, I will use them in the creation of another arpeggiator take and then we can use that take to fine tune the audio side of things."_

1. **Finish the visual updates.** Both are in progress.
   - A new opener in a Loud'n Live look — Worn Broadcast first, with a weirder wild card beside it: his face, talking from the first frame, the device redrawn from the manual's screenshot, and the device's name. Built as an OBS browser source, filled from its URL.
   - A ZOOM scene that fills the frame with the device in Live's Detail View, with BODY / ZOOM cuts from the panel.
2. **Record a new Arpeggiator take (30.1)** with them.
3. **Use that take to fine-tune the audio.**
   - Set the voice chain's presets — RX 11 Voice De-noise, then Nectar 4, landed 2026-12-04 (`d316438d`) — with `rtm.py voice edit` or the panel's EDIT, and judge them with HEAR VOICE. Neither plugin has a saved state yet, so `process` refuses until both do, or runs with `--raw-voice`.
   - Bring the MiniFuse mic gain down. Takes 1, 2 and 4 of 30.1 peaked at 0 dBFS: clipping at the preamp, which no plugin undoes. RX 11 De-clip may rescue the takes already made.
   - Decide whether delivery should land on −14 LUFS exactly. It sits about 1 dB under, from single-pass loudnorm; a measuring pass and a trim would close the gap. The 48 kHz, −1.5 dBFS limiter fix landed 2026-12-04 (`4f9fb84e`).
   - Check that Live's audio engine is on before a take. On 2026-12-05 Live's status bar read "The audio engine is off".
<!-- scroll:plan:end -->

## Standing Orders

<!-- scroll:orders:start -->
- **Vary the openers, and keep every option** (Loudon, 2026-12-05). On choosing the Worn Broadcast split layout for 30.1 Arpeggiator: "opener-wb-split is best for this one, we don't want to stay perfectly consistent throughout these, so save options, and we should remember to iterate and vary as we make more an dmore." Each video gets the opener that suits it; the ones not chosen are kept, not deleted; and new ones keep being made as the catalog grows. The first set is in `workshop/opener-proofs-2026-12-05/`.
- **Say the name in full as well as RTM** (Loudon, 2026-12-05): "oh, but we can't assume the audience will know what 'RTM' means" — then — "so we need to say 'Loudon Reads the Manual' or something like that on the page instead of always abreviating, a little of both in full and abbreviated will help the audience make the connection over time." On the opener frame, show the name written out as well as "RTM", so viewers learn over time what the letters stand for. The series has a family of names, all valid. In his words, later the same day: "loudon live or "loud n' live" or "loud 'n' live" or other variants is my general public face. "loudon reads the manual" "LDN RTM" "Loudon Live: Reads the Manual" "Loudon Reads the Manual" and other variants are all ways to refer to this series." Loudon Live, in any of its spellings, is the umbrella; this series is one of its shows. What holds is one full form on the frame with "LDN RTM" beside it, so viewers connect the two over time. **"Loudon Reads the Manual"** is the default — his "keep the name" of 2026-12-05 — and 30.1 uses it.
- **His live image stays clean** (Loudon, 2026-12-05): "don't have the grainy film overlay on my live camera feed, I want my image to stay clean, but we can have a vignette on the area where my live camera feed is, this way I still fit into the world of the opening frame." In every opener, no grain, film or other texture goes over his live camera feed. A vignette on its area is allowed, so he still sits in the opener's world.
<!-- scroll:orders:end -->

## The making

<!-- scroll:making:start -->
<!-- scroll:entry id="backfill-2026-09-23" -->
### 2026-09-23 — backfilled from the bundle

No steward has posted a made thing for this project yet, so the trail opens with what the bundle already holds (5 media files, newest first):

- [end-card.png](Projects/LDN RTM/obs/end-card.png) · 2026-09-23
- [sigil-lissajous.png](Projects/LDN RTM/obs/sigil-lissajous.png) · 2026-09-23
- [sigil-title-300.png](Projects/LDN RTM/obs/sigil-title-300.png) · 2026-09-23
- [title-preview.png](Projects/LDN RTM/obs/title-preview.png) · 2026-09-23
- [watermark-lissajous.png](Projects/LDN RTM/obs/watermark-lissajous.png) · 2026-09-23
<sub>backfill · scroll born 2026-09-23</sub>
<!-- /scroll:entry -->
<!-- scroll:making:end -->
