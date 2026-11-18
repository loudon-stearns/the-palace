# One clock, one cable, three departments

Workshop draft, not an entry. Loudon's note on the plan, 2026-11-18: "create a diagram that shows how
timecode is distributed from the playback computer to the Projection, sound, and lights departments and
describe how they use them." The diagram is `distribution.svg` (and `.png`), drawn by `distribution.py`.
This is the description.

## The path

**The playback computer.** Ableton Live running GoButton. The TIMECODE track writes LTC: a clip named
with a time sends that time, and a Pre-Roll clip right before it counts up into it. The same Live set
plays the tracks and the click. LTC leaves the audio interface on an output of its own, never one the
music shares.

**The distribution amp.** One balanced line in, one isolated copy out per department. Isolation is the
point: a ground fault or a hum on one desk stays on that desk, and unplugging one department does not
change the level the others see. Where there is no amp, a passive split works for two or three short
runs, but every reader then shares one ground.

**The departments.** The cable is the same to all three. What each does with the time is not.

## Lights fire moments

The lighting console takes LTC on an input of its own, or through a gateway box that turns it into
something the console understands. Its cues are stored in an event list, each at a time. When the clock
passes `01:00:12:08`, that cue goes. Between cues the console only waits, so a missed frame costs nothing
and a missed cue costs the look.

The settings that decide whether a cue lands: how many good frames before it trusts the clock, how long
it runs on alone (freewheel) when the clock goes quiet, and whether it adds the frame every reader is
late. In the chase room the lighting desk trusts after 3 frames and freewheels for a second, and that
second of freewheel fires song one's hit at `01:00:03:10` after the show has stopped.

## Projection chases a timeline

The media server reads LTC through an audio input or a timecode card. Its video sits on a timeline that
*is* the show's clock: the server finds the time it reads and plays in step, a frame of picture to a
frame of time. Unlike lights it never stops following. If the server drifts, the picture slides off the
music, so it keeps comparing its own place to the clock and nudges or jumps to match.

Two things it asks that lights do not. The frame rate of the clock and of the video must match: video
cut at 29.97 chased by a 30 fps clock walks 3.6 seconds an hour off it. And seeking into a file takes
time, so it wants the longest Pre-Roll of anyone. In the chase room the video server trusts only after
10 frames, and with no Pre-Roll its first cue is 11 frames late: when it finds its place, the
video starts that far in, and its first frames are never shown.

## Sound is where the clock lives

Sound mostly does not chase. The band plays to the tracks the clock comes from, so sound already is the
show's time. Sound's first job with LTC is to keep it out of the mix: never on the console's bus, never
in an in-ear. It is a harsh buzz and it bleeds into neighbouring channels.

Some sound gear does chase. A multitrack recorder (a DAW) stamps every take with show time, so the
recording lines up with the video record later; a cue system can fire effects from the clock. A DAW
shows the frame it read, so without an offset its every cue is a frame late, as the chase room's DAW is.

What sound owns for everyone else is the level and the path: a few dB above what each reader needs,
never clipped, and nothing on the line that thinks it is music. An EQ is the worst of it: one +12 dB
boost cost GoButton's reader 119 wrong frames in the hostile files.

## What the picture does not show

- **MIDI timecode.** Some lighting desks take MIDI timecode instead, from the same computer over MIDI or
  the network. Same time, different wire.
- **A backup computer.** Big shows run a second playback computer in step with the first and a switch
  that picks one. The desks never know which.
- **Video's own clock.** Projection systems often also lock to a video reference so their frames tick
  with the clock's frames. Timecode says which frame; the reference says when.

Not checked: any maker's manual. The kinds of desk are examples. The chase room's desk settings are not
any brand's numbers, and no real desk has chased this show.
