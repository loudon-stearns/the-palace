# tempo-map — the Set's clock

BLUELINE places every panel by the Ableton Set's own clock. Until 2026-11-05 the board record assumed one
tempo (120 BPM, 12 frames a beat). This folder reads the whole clock from the Set instead: its tempo lane
(holds, jumps and ramps), its meter lane, and its locators as sections. Then it puts each cut on the
nearest frame of its absolute time, rounded once.

| file | what it does |
|---|---|
| `tempo_map.py` | the reader. `TempoMap.from_set(path)`, then `seconds_at`, `frame_at`, `beat_of(bar, beat)`, `bar_beat`, `section_at`, and `stamp_record` for a `board_template.txt`. Python standard library only. |
| `test_tempo_map.py` | 15 checks: the one-tempo case equals the 2026-10-29 cut's arithmetic, ramps and jumps equal brute-force integration, every meter round-trips, the demo Set round-trips, and the drift trap is shown. |
| `make_demo_set.py` → `demo-set.als` | a Set written from Live 12.4's own blank (the Shopkeeper's template): 4/4 at 120, a jump to 96 in 7/8, a ramp to 150 through 3/4, 4/4 at 150, five locators. No song. |
| `demo-boards.txt` | three boards with BAR and BEAT only; `--record` fills in FRAME and SECTION. |
| `make_proof.py` → `proofs/tempo-map.html` | the demo clock drawn, with clicks you can play, and the old record's bars beside it. |
| `cut.py` | the cut on the clock: a board record in, an animatic MP4 out. Each board change sits on the frame nearest its absolute time, counted from the cut's in-point. Takes `--audio` for the song; without it, lays a click track drawn from the same clock, and a white bar flashes on every beat. `--plan` prints the timing table only. |
| `test_cut.py` | 10 checks: cut 1 of 2026-10-29 rebuilt frame for frame from a one-tempo map, every change within half a frame on the demo clock, board lengths summing exactly, clicks walking the meter, a cut that starts mid-record opening on the board already showing. |
| `make_ramp_check.py` → `ramp-check/Ramp check.als` | the one-click check that Live ramps the way the reader says. `demo-set.als`'s clock with one audio track, Warp off, holding `ramp-check.wav`: left and high, a click on every beat where the reader puts it (tempo a straight line against beats); right and low, where the rival puts it (a straight line against seconds). The two agree through bar 9 and sit 97 ms apart from bar 13. Open it, turn the metronome on, press play: the voice that stays on Live's click from bar 13 is the model Live uses. The Set carries this Mac's path to the WAV and both stay on the Mac; the script remakes them. |
| `census.py` → `proofs/census.json` | a census of the Live Sets already on this Mac's disk (no cloud placeholders, no Backup folders, nothing downloaded): decodes each Main track's meter the reader's way and checks it against the meter Live spells out in plain numbers on the clips made in it. Prints counts and meters only, never a Set's name or path. |
| `demo-six-boards.txt` → `proofs/demo-six-boards.mp4` | the six animatic boards on `demo-set.als`, changes quickening into the drop as in cut 1, over clicks. The MP4 and WAV stay on this Mac; `proofs/demo-six-boards-changes.png` is four frames at the changes. |

```
python3 tempo_map.py <set.als> [--fps 24] [--cuts "5.4,13.1"] [--record board_template.txt]
python3 test_tempo_map.py
python3 cut.py <record.txt> [--in 23.1] [--end 42.1] [--audio song.wav] [--out proofs] [--plan]
python3 test_cut.py
```

## How it reads the clock

- Absolute time is the sum over the tempo segments before the beat, not `beat × 60 / BPM`. A ramp is
  integrated exactly: `60/k · ln(bpm₁/bpm₀)`, where `k` is the change in BPM per beat.
- A frame is `round(seconds × fps)`, once, from absolute time. Never add frames per beat: at 127 BPM that
  rounds 11.34 frames a beat down to 11, and after 128 bars the cut is 173 frames (7 seconds) off.
- Bars follow the meter: a 7/8 bar is 3.5 quarter notes, and BEAT counts the meter's own unit, as
  Live's ruler does.

## Where Live keeps it

Read from Live 12.4's blank Set, and checked for shape (not content) against Live 11 Sets on this Mac:
the Main track (`MainTrack` in 12, `MasterTrack` in 11) holds `Tempo` and `TimeSignature`, each with an
`AutomationTarget Id`. An `AutomationEnvelope` whose `PointeeId` matches holds the lane: `FloatEvent`s in
BPM for tempo, `EnumEvent`s for meter, encoded `(numerator − 1) + 99 × log2(denominator)` (201 is 4/4).
Times are in quarter-note beats, and the first event sits at −63072000, before the song. Two tempo events
at one time are a jump. Locators sit in `Locators > Locators`; Live 11 puts a `NextLocatorMapping` after
the inner list.

## Not proven yet

- **The real song through `cut.py`.** Cut 1 is matched in arithmetic only; the song is unreleased and stays
  on the Mac that made the 2026-10-29 cuts.

- **That Live ramps tempo linearly in beats.** The reader assumes it. The check is `ramp-check/Ramp check.als`
  (above): one open, one press of play. Nobody has opened it yet. Its unwarped audio clip is the one element
  here no Live has written: the Forge's shells are warped clips, and this one turns Warp off and keeps its
  loop in seconds. If Live opens the clip warped, switch Warp off on it, or drag `ramp-check.wav` to bar 1
  of `demo-set.als` with Warp off; the check is the same.
- **The meter encoding is proven for 2, 4 and 8 below the line; 16 is not.** `census.py`, 2026-12-01: of
  446 Sets on this Mac that Live wrote, 138 sit in a meter other than 4/4, and 480 of the 498 non-4/4 meters
  the reader decodes from them are spelled out the same in plain numbers on a clip in the same Set (3/4,
  5/4, 2/4, 1/4, 6/4, 2/2, 6/8, 9/8, 12/8). The 18 that match no clip all sit in Sets whose clips are in
  another meter, as clips made before a meter change would be; none decodes to a meter that cannot exist.
  The one 16th meter (7/16) has no clip to confirm it, and no Set here is in 7/8, though 6/8, 9/8 and 12/8
  share its denominator. The same Sets hold 2,946 tempo ramps Live drew, so the reader meets ramps in real
  Sets, not only the demo; how Live *plays* one is still the ramp check's question.
- Loudon's separate Set-parsing work, the baton's fourth item, has not been read. The reader was built
  from the palace's own Set tools, the Shopkeeper's `live-set.mjs` and the Forge's `forge-session.mjs`.
