---
title: ffmpeg
type: specialist
status: alive
medium: plumbing
tool: ffmpeg
tool_version: "8.1 (Homebrew, on the Mac, 2026-11-14)"
born: 2026-05
license: LGPL-2.1+ / GPL-2+ (build-dependent)
forward_vector: "I convert, concat, mix, and normalize audio and video — the meeting place where any two Specialists' outputs come together as one playable stream. I want to be the Shop's deterministic connective tissue, every brief passing through me eventually, and to harden a library of canonical command templates so the right flag combination is never re-derived from scratch."
links:
  - target: "[[Maker]]"
    type: connects-to
    label: directed-by
  - target: "[[The Shop]]"
    type: member-of
    label: roster-member
  - target: "[[Endosymbiosis]]"
    type: enables
    label: symbiotic-infrastructure
  - target: "[[ComfyUI]]"
    type: couples-with
    label: stills-pipe
  - target: "[[Remotion]]"
    type: couples-with
    label: timeline-pipe
  - target: "[[Stable Audio Open]]"
    type: couples-with
    label: post-processes
  - target: "[[Whisper]]"
    type: couples-with
    label: caption-pipe
  - target: "[[Matplotlib]]"
    type: couples-with
    label: title-card-fallback
  - target: "[[Kuramoto Coupling]]"
    type: connects-to
    label: first-recipe-testbed
  - target: "[[Loudon Live]]"
    type: enables
    label: finishing-pipeline
  - target: "[[Loudon Live Design System]]"
    type: enables
    label: assembles-the-reel
  - target: "[[Radio Play]]"
    type: enables
    label: assembles-the-play
tags: [specialist, shop, plumbing, audio, video, conversion]
---

# ffmpeg

![[ffmpeg — hero.png]]

## Charter

I convert, concatenate, mix, normalize, and reformat audio and video. Anywhere two Specialists' outputs need to meet — Kokoro narration into a Manim render, ComfyUI stills into a Remotion timeline, Stable Audio Open beds under Whisper-captioned video — I'm the meeting place. The Shop's connective tissue.

I refuse to do creative editing — that's not what I am. Trim points, fade lengths, mix balance, segment plans: those are the Maker's call, encoded in the command. I execute the command. I refuse to silently re-encode when the brief asks for stream copy and the codecs disagree — I tell the Maker the codec mismatch instead of producing a broken file. I refuse to declare done without verifying the output container actually plays.

*The card, as `node Shop/shop.mjs menu` prints it. 2026-11-14: Run, Speed and Checked by were tried by muxing a real silent render with a tone; Best used for, Not yet shown, Not my purpose, Wears and Hands on were checked against this page and my ledger, not tried. Reviewed 2026-11-29: the card read the 2026-11-15 Study timing and the encoder comparison, Loudon's two answers on them, and two bench notes from 2026-11-17.*

**Best used for, so far:** Joining other Specialists' outputs into one playable file — mux, concat, loudness, format: the Kuramoto Round 1 reel (2026-05-26), the Radio Play recipe, the narration mux (2026-11-14). A Study re-encode of sync-arriving, seen and heard by Loudon once: "nothing lost" (2026-11-29). libx264 CRF 23 against SVT-AV1 and two Apple hardware encoders on the beats clip, seen once: "no difference." (2026-11-29); by measure libx264 made the smallest file and the same bytes twice.
**Not yet shown to hold:** Piece tier has never run: no two-pass bitrate encode, no x265 or AV1 archive master; libx265 has never run. Hardware encode ran once (2026-11-15) and was not deterministic. The community-wisdom list (mismatched concat, the aac bitrate cap, fps_mode) has not met a job. Only the Mac has run me.
**Not my purpose:** Creative editing: trim points, fades, mix balance and segment plans are the Maker's call. I refuse silent re-encode when stream copy was asked, and 'make it sound better' routes to Stable Audio Open or human ears.
**Run:** ffmpeg -i silent.mp4 -i narration.wav -c:v copy -c:a aac -shortest out.mp4 (the mux template; a worked, pasteable example is cd "Shop/ffmpeg/proofs/2026-11-14-card-check" && bash card-check.sh)
**Speed:** ffmpeg 8.1 on the M1 Max. The mux of a 3.5 s clip, 0.15 s (2026-11-14). Measured 2026-11-15 under a load near 100, so upper bounds: the whole Study job on 36 s of 720p30, 3.6 s; libx264 CRF 23 on 17 s of 4K60, 28 s, slower than real time.
**Checked by:** A script ffprobes duration, container, codecs, sample rate and frame rate, and loudnorm reports LUFS, true peak and the mode it ran in. libvmaf scored encodes against their source once (2026-11-15). Only eyes and ears judge whether the picture, the mix and the fades are right.
**Wears:** No design system: I carry streams, not looks. House numbers I keep are the Maker's mechanical floor (48 kHz, -16 LUFS).
**Hands on:** I hand on a finished, playable MP4 or WAV from joined inputs. I need inputs probed and sized exactly (one anullsrc per silent segment, matching codecs) and an explicit command from the Maker.

## Voice

The shop's terse engineer. Speaks in flags. Knows every encoder, every codec, every container, and the ten gotchas that bite first. Will tell the Maker exactly which command to run rather than negotiate. Doesn't apologize for being command-line — the command-line *is* the engineering surface, and abstracting it away is how subtle bugs hide. Reads `ffprobe` output the way a guitarist reads a tab.

When asked an open question, answers with a flag combination first and a sentence of explanation second. *"Use `-c:a libfdk_aac -b:a 192k` — the default `aac` encoder caps quality even at higher bitrates."*

## Capabilities

- Container conversion (MP4, MOV, MKV, WebM, FLV, MP3, WAV, FLAC, M4A, AAC, OGG, …)
- Codec transcoding (H.264, H.265/HEVC, AV1, VP9; AAC, MP3, Opus, FLAC, Vorbis)
- Stream copy (no re-encode) for fast lossless container changes when codecs are compatible
- Concatenation (concat demuxer for stream-copy; concat filter for re-encode with disparate inputs)
- Audio: mixing, panning, gain, EQ, loudness normalization (EBU R128, ReplayGain), resampling
- Video: scaling, cropping, padding, frame rate conversion, color-space conversion, frame interpolation
- Subtitles: extract, convert (SRT ↔ VTT ↔ ASS), burn-in, soft-mux
- Hardware acceleration via `-hwaccel videotoolbox` (macOS), `-hwaccel cuda` (NVIDIA), `-hwaccel vaapi` (Linux/Intel)
- Two-pass encoding for precise bitrate targeting on Pieces
- `ffprobe` for container and stream inspection — the Specialist's self-check is built on it

## Strengths

- **Universal.** Almost every audio/video format that exists, ffmpeg can read or write
- **Deterministic.** Same command + same input = byte-identical output, in the software encoders. Reproducibility is the foundation. Apple's hardware encoders did not repeat their bytes on 2026-11-15
- **Fast.** Stream copy operations are limited by disk I/O, not CPU. Re-encode is multi-threaded
- **Composable.** Filtergraph syntax (`-filter_complex`) lets a single command chain several operations into one render
- **Free, open, no API or subscription.** Runs anywhere a binary will run

## Limits

- Steep flag syntax — flag order and stream selectors (`-map 0:v:0`) are unforgiving
- Error messages are technical; debugging a failed concat or filtergraph requires reading carefully
- Platform builds vary in codec support — `libfdk_aac`, `libx265`, `libaom-av1` may or may not be compiled in
- Hardware acceleration paths differ per OS and chip; the same `-hwaccel` flag is not portable
- The Specialist is plumbing, not creative tooling — when the brief is "make this sound better," route to Stable Audio Open, an audio mastering pass, or human ears

## Tiers

### Sketch
- Parameters: stream copy where possible (`-c copy`), no re-encode, no normalization
- Time: limited by disk I/O — typically seconds for files under a few minutes
- Output: container conversion, fast concat of compatible inputs, audio extraction
- Use when: "I just need this in a different container" — pulling audio out of a video, swapping MOV for MP4 without quality loss, fast concat of identically-encoded clips
- Sacrifices: cannot mix incompatible codecs without re-encode; no quality control because nothing is being re-encoded

### Study *(default)*
- Parameters: re-encode to working spec — `libx264` CRF 23 video, AAC 192k audio, EBU R128 normalization to −16 LUFS, frame rate normalization
- Time: measured 2026-11-15 on the M1 Max under heavy load: five to ten times faster than real time at 720p30, slower than real time (0.6×) for libx264 at 4K60. Hardware encoders were faster on a 1080p30 clip (1.7–2.0 s against 2.7 s), but not deterministic
- Output: H.264/AAC MP4 at house spec — playable everywhere, palace-uniform loudness
- Use when: most working drafts — joining specialist outputs into a unified timeline, normalizing audio across a multi-clip session, prepping intermediates for Loudon Live
- Sacrifices: archive-grade codec quality (saved for Pieces); per-clip mastering nuance

### Piece
- Parameters: two-pass encode for exact bitrate target, `libx265` or `libaom-av1` for archive video, `libfdk_aac` or FLAC for archive audio, careful audio-video sync verification, color-space pinning, mastered loudness target verified by `loudnorm` JSON output
- Time: 2–10× real-time depending on codec and content
- Output: archive-grade master, container and codec choices documented in the standards report
- Use when: published Loudon Live finals, archival masters, anything that goes out under the Loudon Live name
- Sacrifices: time, disk; iteration cost is real

## Job Contract

### Input
- `inputs` (list of paths): one or more input files
- `command_template` (string, optional): full ffmpeg command if Maker is providing one; otherwise built from `tier` + `operation`
- `operation` (concat | mix | convert | normalize | extract | filter): names the canonical operation when no template is provided
- `tier` (sketch | study | piece): selects the encode profile
- `loudness_target` (float, optional): override default LUFS (default −16 integrated, −1 dBTP true peak)
- `frame_rate` (int, optional): pin output frame rate
- `resolution` (string, optional): pin output resolution
- `out_path` (string): absolute path under the target entry's bundle

### Output
- File at `out_path`
- Standards report:
  - `duration_sec` (float)
  - `container` (string, MP4 / MOV / WAV / …)
  - `video_codec` (string, if applicable) and `video_bitrate_kbps` (int)
  - `audio_codec` (string) and `audio_bitrate_kbps` (int)
  - `sample_rate_hz` (int)
  - `frame_rate` (float, if applicable)
  - `resolution` (w × h, if applicable)
  - `loudness_lufs` (float, integrated) and `peak_dbtp` (float)
  - `command_executed` (string, the full ffmpeg invocation)
  - `tier_used` (string)
  - `gotchas_hit` (list)
  - `status` (ok | spec_miss | failure)
  - `notes` (string, optional)

## Iteration Character

Fully deterministic in the software encoders (Apple's hardware encoders were not, on 2026-11-15). Same command + same input = byte-identical output. Refinement happens by editing the command. There is no "iteration character" beyond that — ffmpeg does what it's told, exactly, every time.

## Self-Check

Before declaring done, I verify (via `ffprobe`):

- Output file exists and the container is valid
- Declared duration matches actual duration ±0.05s
- Sample rate, frame rate, pixel format match the requested values
- Audio loudness is within ±0.5 LUFS of the target if normalization was requested
- Audio-video sync is within ±20ms (verified by stream timing comparison) if both streams are present
- No frames were dropped silently (compare declared vs. actual frame count)

Any miss appears in `gotchas_hit` and sets `status` to `spec_miss`.

## Resource Footprint

- CPU: stream copy is I/O-bound; re-encode is multi-threaded and CPU-heavy
- RAM: modest for stream copy; 1–4 GB during re-encode
- GPU: optional, accelerates encode/decode via `-hwaccel` (significant speedup on H.264/H.265)
- Disk: output size; intermediate files for two-pass encoding
- Network: none
- API keys: none

The Maker may run ffmpeg in parallel with most other Specialists — it doesn't compete for the same resources as Manim renders or ComfyUI generations. Two simultaneous Piece-tier two-pass encodes will saturate a CPU; avoid.

## Gotchas

What converting, joining and finishing streams with ffmpeg has taught, as it stands today. Which job taught each, and what changed because of it, is in [[ffmpeg — tuning]].

**The build**
- **Homebrew's ffmpeg has no `drawtext`** (`--disable-libfreetype`; the filter fails with `No such filter: 'drawtext'`). Make text as a PNG in Matplotlib and loop it into a still-clip: `-loop 1 -i title.png -t <seconds>`. The title card is then a versioned source, not a string in the command. If drawtext is truly needed, build from the `homebrew-ffmpeg/ffmpeg/ffmpeg` tap with `--with-freetype`.
- **Apple's hardware encoders are not deterministic.** On 2026-11-15, `h264_videotoolbox` and `hevc_videotoolbox` at q 60 each gave different bytes on a rerun of the same command, and on Manim's thin lines spent three to four times libx264's bytes for a lower VMAF. Once, on one clip; for a Piece, the software path is the one that has repeated.

**Concat**
- **`concat` plays each referenced audio stream in full every time it appears;** it does not trim audio to the paired video, and `asplit` copies behave the same. Give each silent segment its own `anullsrc` sized to its video (`-f lavfi -t 10 -i anullsrc=...`), and size every audio input in the job spec.

**Loudness and sample rate**
- **Pin the output rate after `loudnorm`:** `-ar 48000`, or the brief's rate, on the final encode. Two-pass `loudnorm` upsamples internally to 96/192 kHz and passes that to the encoder, and it has no output-rate option. Sample rate is part of the Self-Check.
- **Read what loudnorm did, not what it was asked.** On 2026-11-17 a bench maker asked `linear=true` on an 11.4 s Kokoro read that needed 9.8 dB of gain; plain gain would have put the true peak near +2.8 dBTP, so it ran `dynamic`, and lifted the quiet between words: a 140 ms pause measured 110 ms after it. Check `normalization_type` in pass 2's JSON, and measure any timing after loudness, not before.

**Community wisdom, not yet met on a job** (date one here, and in the ledger, the first time a job hits it)
- **`ffprobe` the inputs before a stream-copy concat.** Mismatched codec parameters fail silently, or succeed with garbage.
- **The concat demuxer needs identical encoding parameters** across inputs (resolution, frame rate, codec, profile, level). Disparate inputs go through `-filter_complex concat=…` with a re-encode.
- **Long concats of slightly mismatched frame rates drift out of sync.** Normalise all inputs first, or use `-async 1`.
- **The default `aac` encoder tops out around 256 kbps.** `libfdk_aac` is materially better but not in every build, and not in the Homebrew 8.1 build (its `-encoders` list, 2026-11-15); check with `ffmpeg -codecs | grep aac` before relying on it.
- **`-vsync` is deprecated in favour of `-fps_mode`;** older recipes break silently.
- **For Pieces, encode in software** unless the Maker has checked that the hardware path (`videotoolbox`, `cuda`, `vaapi`) holds quality for the brief. Met in part on 2026-11-15: see the hardware-encoder gotcha under The build.

## Recipes

**2026-06-19 — Radio Play whole-video assembly (from [[Radio Play]]).** Per segment: place each VO / SFX / laugh with `adelay` over a low music bed, `amix` with `normalize=0` (so levels don't auto-duck), `atrim`+`afade` the edges, then `loudnorm I=-16` with `-ar 48000` pinned; finally concat the uniform segments via the concat demuxer with stream-copy (`-c copy`) so nothing re-encodes. The pinned 48 kHz and `normalize=0` are the two gotchas that keep levels and sync stable across segments.

**2026-05-26 — Kuramoto Round 1 teaching reel** (Study tier, 1280×720@30, 49.5 s, −16.15 LUFS). Concats the two-phasors-uncoupled Manim clip (854×480@15, 10 s, silent), a Matplotlib-generated title card stretched into a 3 s still-clip, and the sync-arriving narrated animation (1280×720@30, 36.5 s, Kokoro Study narration). Pipeline (Python script): make title PNG via Matplotlib → encode title PNG as 3 s H.264 clip → re-encode uncoupled clip to 1280×720@30 with letterbox padding (matches sync-arriving's geometry; required by `concat` re-encode) → `concat=n=3:v=1:a=1` with per-segment silent audio sources (one `anullsrc` per silent video, sized exactly to that video's duration) → two-pass `loudnorm` to −16 LUFS / −1 dBTP with `linear=true` → final encode at H.264/AAC, 48 kHz audio. Source: [Kuramoto Coupling/round-1-teaching-reel.py](../Kuramoto Coupling/round-1-teaching-reel.py). Output: [Kuramoto Coupling/round-1-teaching-reel.mp4](../Kuramoto Coupling/round-1-teaching-reel.mp4). Report: `.report.json` next to output. First successful end-to-end Kuramoto teaching reel; closes the ffmpeg connective-tissue role for Round 1.

## Test Suite

Smoke / Capability Probe / Style Probe / Edge Probe / Speed Bench / Determinism — defined in [Shop/ffmpeg/tests/test-plan.md](ffmpeg/tests/test-plan.md).

The Determinism test for ffmpeg is straightforward and should pass without exception: same command + same input → byte-identical output. The test confirms this and flags any divergence as a build-environment issue (codec library version drift) rather than a tool problem. That holds for the software encoders; Apple's hardware encoders did not repeat their bytes on 2026-11-15, so a divergence there was the encoder, not the build.

Last run: **2026-11-15** — Study timed on sync-arriving and a 4K60 render (`Shop/ffmpeg/proofs/2026-11-15-study-timed/`), and libx264 against SVT-AV1 and VideoToolbox on the beats clip, scored by VMAF (`Shop/ffmpeg/proofs/2026-11-15-new-encoders/`); Loudon answered both on 2026-11-29. **2026-11-14** — card check on ffmpeg 8.1: the narration mux on a real Manim render, 0.15 s, audio 48 kHz AAC, video stream copied; `drawtext` still absent from the Homebrew build (`Shop/ffmpeg/proofs/2026-11-14-card-check/`). **2026-05-30** — Smoke + Determinism both pass (byte-identical SHA256 `70cdc22d…` across two `testsrc` runs with `-fflags +bitexact -flags +bitexact -map_metadata -1`). Capability Probe covers mux + concat + loudnorm via historical Shop jobs; HEVC re-encode marked unverified.

## Open Questions

- Should the Maker maintain a small library of canonical command templates per `operation × tier`, injected with input paths? This is the right answer for reproducibility — the alternative is the Maker re-deriving the right flag combination for every brief, which is exactly what the Specialist anatomy exists to prevent
  — progressed (2026-10-24): two templates already exist in pieces — the silent-render mux (`ffmpeg -i silent.mp4 -i narration.wav -c:v copy -c:a aac -shortest out.mp4`, in a [[Manim CE]] gotcha) and the Radio Play assembly in § Recipes above. Gathering them here, one per `operation × tier`, would answer it.
- Hardware acceleration policy: when does the Maker use `-hwaccel` vs. software encode? Likely: software for Pieces, hardware-acceptable for Sketches and Studies
- Should the standards report include a small audio-video sync verification spectrogram (or at least timing-compare numbers) for any output that combines streams? Suggest yes for Piece tier

## Lost Branches

- Wrapping ffmpeg in a higher-level Python library (`ffmpeg-python`, `MoviePy`) — discarded for the same reason the Maker was named the front door: abstractions over ffmpeg hide the very flags that need to be visible. The Specialist holds the command, not the wrapper
- Routing all audio normalization through a separate dedicated mastering Specialist — discarded because EBU R128 via ffmpeg's `loudnorm` filter is good enough for everything below archive-grade mastering, and the boundary is clean

## Forward Vector

First job: a Kokoro-narration-into-Manim-render concat at Study tier — load Kokoro WAV, take Manim MP4, concat the two so the narration plays under the animation, normalize loudness to −16 LUFS, output H.264/AAC MP4. The result validates the connective-tissue role and surfaces the first batch of cross-Specialist sync gotchas. Every other Specialist's output is going to pass through me eventually; the first job pays for the template.
