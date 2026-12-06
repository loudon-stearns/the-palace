#!/usr/bin/env python3
"""voice -- the LDN RTM rig's plugin host: one VST3 or AU plugin, its saved state,
and audio through it, wav to wav.

It runs only under uv, never the system python, so rtm.py stays standard-library
only and shells out to it (rtm.py's VOICE_HOST is the line):

  uv run --no-project --quiet --python 3.14 --with pedalboard==0.9.26 \\
      python -u voice.py ...

  voice.py edit <plugin> <state-file> [--play WAV [--out DEVICE] [--gain DB]
                [--label TEXT]] [--close-after SECONDS]
      Load the plugin, restore the state file if there is one, and open the
      plugin's own window. It blocks until the window is closed, then saves the
      plugin's state to the file (whole or not at all) and says what changed.
      --play loops WAV through the plugin to an output device while the window is
      open, so every knob is heard as it moves (Loop, below): to DEVICE, else the
      Mac's default output, GAIN dB applied after the plugin. A device that will
      not open is said, and the window opens silent as before.
      --close-after closes the window itself after SECONDS: the test of this path
      with nobody at the desk. --tee WAV writes what was played, for tests.

  voice.py render <plugin> <state-file> <in.wav> <out.wav> [<in.wav> <out.wav> ...]
      Load once, then every pair in turn, so one process serves a whole batch of
      takes and a plugin's load is paid once. Each file is streamed in chunks, so
      a ten-minute take never has to fit in memory, and the plugin is reset between
      files. The output is 32-bit float wav at the input's rate (rtm.py hands it
      48 kHz), the same length as the input and sample-aligned with it.

One plugin per process, on purpose. RX and Nectar both carry iZotope's core, and
loaded into one process the runtime warns that the duplicate classes "may cause
spurious casting failures and mysterious crashes" (seen 2026-12-04). A chain is a
run of these processes, wav to wav, stage by stage.

Alignment. A plugin that reports latency (RX De-clip reports 21,386 samples, and
23,184 once prepared at 48 kHz) delays what it hands back. With reset=False,
pedalboard compensates: it holds back the first `latency` samples of output, so the
first chunk comes back short, and the plugin still holds the last `latency` samples
when the input runs out. render feeds silence until the output is exactly as long
as the input, which flushes that tail. Measured 2026-12-04 by cross-correlation
over a whole 7:21 take: 0 samples of offset through De-clip, Voice De-noise and
Nectar 4, and every output exactly as long as its input. A plugin that
under-reports its latency would still shift the voice; that is the plugin's lie,
not something this file can see.
"""
import os
import queue
import sys
import threading
import time
from pathlib import Path

import numpy as np
from pedalboard import Compressor, load_plugin
from pedalboard.io import AudioFile, AudioStream, StreamResampler

CHUNK = 65536      # frames read per step: about 1.4 s at 48 kHz, ~0.5 MB of stereo float
BLOCK = 8192       # the block size the plugin is prepared for (pedalboard's default)
RATE = 48000       # the rig's rate: OBS records 48 kHz and rtm.py extracts at it
FLUSH_LIMIT = 60   # seconds of silence fed to drain a tail before calling it stuck
LOOP_CHUNK = 1024  # frames per step of the live loop: 21 ms at 48 kHz
LOOP_BUFFER = 2048 # the stream's buffer, device and FIFO alike: 43 ms between a knob
                   # and the ear, and room for a slow chunk before the device starves
LOOP_AHEAD = 8     # chunks the plugin works ahead of the device: 171 ms. Nectar's
                   # first call took 255 ms, and with no lead two slow calls mid-loop
                   # cost 107 ms of silence once (2026-12-05); a knob is heard about a
                   # quarter second after it moves
LOOP_FADE = 0.03   # seconds faded in and out at the loop point, so it does not click
LOOP_CEILING = -1.5  # dBFS: the safety ceiling after the listening gain
LOOP_HOT = 1.0     # dB over the ceiling that counts as the ceiling working: past it, a
                   # loud word is squashed by the ceiling, and that is heard as distortion


def say(*a):
    print(*a, flush=True)


def _skip_parameter_sweep():
    """pedalboard sweeps every parameter of a plugin through 1,000 values to guess its
    range: once when the plugin loads, and again the first time any attribute is set
    on it, `raw_state` included, because setting an attribute first asks whether it
    names a parameter. On Nectar's 819 parameters each sweep took 50 s (2026-12-04):
    a load and a state restore came to 101 s, of which Nectar's own work was 1.5 s.
    voice.py never uses the named parameters, so it skips the sweep at load and sets
    the state through the plugin's own property (load() below)."""
    try:
        from pedalboard._pedalboard import _PythonExternalPluginMixin as mixin
        orig = mixin.__set_initial_parameter_values__
        mixin.__set_initial_parameter_values__ = \
            lambda self, values=None: orig(self, values) if values else None
    except (ImportError, AttributeError):
        pass        # a pedalboard without the sweep, or a new shape: load as it says


_skip_parameter_sweep()


def load(plugin, state):
    """The plugin, its state restored if the file exists, and the seconds it took."""
    t = time.time()
    p = load_plugin(str(plugin))
    restored = None
    if state.is_file():
        restored = state.read_bytes()
        object.__setattr__(p, "raw_state", restored)   # the property, not a parameter hunt
    return p, time.time() - t, restored


def settle(p):
    """Run a little silence through the plugin so it takes up its parameters.

    A VST3 plugin applies a parameter change on its audio thread, so raw_state does
    not carry the change until the plugin has processed audio. Measured 2026-12-04 on
    RX 11 Voice De-noise: Reduction set to 7.5, the state saved at once, and a fresh
    process restored 12.0, the default; with one block processed first, 7.5 came
    back. The editor window runs no audio, so every save settles first."""
    p.process(np.zeros((2, 2 * BLOCK), dtype=np.float32), RATE, buffer_size=BLOCK,
              reset=True)
    p.reset()


def save_state(p, state):
    """The plugin's raw_state, settled, written whole or not at all."""
    settle(p)
    data = p.raw_state
    state.parent.mkdir(parents=True, exist_ok=True)
    tmp = state.with_name(f".{state.name}.{os.getpid()}.tmp")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, state)
    return data


def snapshot(p):
    """Every parameter as the plugin prints it: {index: (name, text)}. Read from the
    native parameters: pedalboard's `parameters` dict sweeps each one through 1,000
    values to guess its range, which took 51 s on Nectar's 819 (2026-12-04)."""
    out = {}
    for q in p._parameters:
        try:
            text, label = q.string_value, q.label
            out[q.index] = (q.name, f"{text} {label}".strip() if label else str(text))
        except Exception:
            continue
    return out


class Loop:
    """A take's excerpt, looped through the plugin to an output device on a thread of
    its own while the plugin's window is open, so every knob is heard as it moves.

    The window runs on the main thread and the audio on two of its own, the way a
    DAW splits them: show_editor releases the GIL, and a knob turned in the window
    reaches the next chunk the plugin processes. One thread runs chunks of
    LOOP_CHUNK frames through the plugin with reset=False, LOOP_AHEAD chunks ahead;
    the other writes them to an AudioStream, whose write() blocks until the device
    has room, so the device paces both. The lead is there because a plugin call can
    stall far longer than the device's buffer. The stream opens at the device's own
    rate, never asking it to change (the MiniFuse is Live's and OBS's too); a loop at
    another rate is resampled to it.

    The gain is applied after the plugin, not before: the plugin hears the mic at
    the level it will meet in `process`, and only the ear gets the level brought up.
    A ceiling at -1.5 dBFS follows it, a safety and nothing more: rtm.py sets the gain
    from what comes OUT of the plugin, so its peaks sit 3 dB under the ceiling. Set
    from what went in, it was too hot by the plugin's own make-up: Neutron with the
    LDN RTM preset raises t6's voice 8.4 dB, the +9.4 dB on top drove loud words to
    +9.2 dBFS, the ceiling pulled them down as much as 10.7 dB, and Loudon heard it as
    distortion on loud words (2026-12-05). The loop counts every chunk the ceiling
    pulls down past LOOP_HOT, and says so when the window closes.

    The ceiling is a compressor with no make-up gain, ratio 1000 and a 0.01 ms
    attack, not pedalboard's Limiter:
    that one is JUCE's, a 4:1 compressor from -10 dBFS with make-up gain, and on that
    excerpt it moved the level of 99.5% of the samples and raised it 4.1 dB -- a
    compressor of its own on top of the one being tuned. The ceiling moved 0.1% of
    them, by -0.01 dB overall (2026-12-05). AudioStream says nothing of
    underruns, so the loop counts the times its lead ran out; the tests measured the
    device's own output through a loopback device."""

    def __init__(self, p, wav, device=None, gain_db=0.0, tee=None):
        with AudioFile(str(wav)) as f:
            self.audio, self.src_rate = f.read(f.frames), int(f.samplerate)
        n = self.audio.shape[1]
        if 0 < n < LOOP_CHUNK:
            self.audio = np.tile(self.audio, (1, LOOP_CHUNK // n + 1))
            n = self.audio.shape[1]
        k = min(int(LOOP_FADE * self.src_rate), n // 4)
        if k:
            ramp = np.linspace(0.0, 1.0, k, dtype=np.float32)
            self.audio[:, :k] *= ramp
            self.audio[:, n - k:] *= ramp[::-1]
        self.p, self.gain = p, np.float32(10 ** (gain_db / 20))
        self.limit = Compressor(threshold_db=LOOP_CEILING, ratio=1000, attack_ms=0.01,
                                release_ms=100)
        self.device = device or AudioStream.default_output_device_name
        self.tee_path, self.error, self.rate, self.buffer = tee, None, None, None
        self.chunks, self.busy, self.worst, self.slow, self.frames, self.peak = 0, 0.0, 0.0, 0, 0, 0.0
        self.dry, self.hot = 0, 0
        self._stop, self._opened = threading.Event(), threading.Event()
        self._thread = threading.Thread(target=self._run, name="voice-loop", daemon=True)

    def start(self, timeout=10.0):
        """Open the device and start the loop. False, with self.error, if it would not."""
        if not self.audio.size:
            self.error = "the loop is empty"
            return False
        if self.device not in AudioStream.output_device_names:
            self.error = f"no output device named {self.device!r}"
            return False
        self._thread.start()
        if not self._opened.wait(timeout):
            self._stop.set()
            self.error = f"the device did not open in {timeout:g}s"
        return self.error is None

    def stop(self):
        """Stop at once: what is queued is dropped, the writer finishes the write it is
        in (one buffer, 43 ms at most), and the stream closes. False if it did not."""
        self._stop.set()
        if self._thread.is_alive():
            self._thread.join(timeout=3.0)
        return not self._thread.is_alive()

    def _run(self):
        try:
            with AudioStream(output_device_name=self.device, buffer_size=LOOP_BUFFER) as s:
                sr, x = int(s.sample_rate), self.audio
                if sr != self.src_rate:
                    r = StreamResampler(self.src_rate, sr, x.shape[0])
                    x = np.concatenate([r.process(x), r.process(None)], axis=1)
                self.rate, self.buffer, self.loop_len = sr, s.buffer_size, x.shape[1]
                self._opened.set()
                tee = (AudioFile(str(self.tee_path), "w", sr, x.shape[0], bit_depth=32)
                       if self.tee_path else None)
                q = queue.Queue(maxsize=LOOP_AHEAD)
                writer = threading.Thread(target=self._write, args=(s, q, sr),
                                          name="voice-loop-out", daemon=True)
                writer.start()
                try:
                    self._produce(q, x, sr, tee)
                finally:
                    self._stop.set()
                    writer.join(timeout=2.0)
                    if tee:
                        tee.close()
        except Exception as e:
            self.error = str(e) or type(e).__name__
        finally:
            self._opened.set()

    def _produce(self, q, x, sr, tee):
        """The plugin's side: chunk after chunk of the loop, LOOP_AHEAD ahead of the
        device. A full queue blocks here, so this thread never runs away."""
        n, pos, c = x.shape[1], 0, LOOP_CHUNK
        budget = c / sr
        while not self._stop.is_set():
            if pos + c <= n:
                chunk = x[:, pos:pos + c]
            else:
                chunk = np.concatenate([x[:, pos:], x[:, :pos + c - n]], axis=1)
            pos = (pos + c) % n
            t = time.perf_counter()
            y = self.p.process(chunk, sr, buffer_size=c, reset=False)
            took = time.perf_counter() - t
            self.chunks += 1
            self.busy += took
            self.worst = max(self.worst, took)
            self.slow += took > budget / 2
            if not y.shape[1]:
                continue                  # a plugin with latency holds its first chunks
            y = y * self.gain
            if float(np.max(np.abs(y))) > 10 ** ((LOOP_CEILING + LOOP_HOT) / 20):
                self.hot += 1             # the ceiling, not the plugin, shapes this chunk
            y = np.clip(self.limit.process(y, sr, buffer_size=c, reset=False), -1.0, 1.0)
            self.peak = max(self.peak, float(np.max(np.abs(y))))
            if tee:
                tee.write(y)
            while not self._stop.is_set():
                try:
                    q.put(y, timeout=0.1)
                    break
                except queue.Full:
                    pass

    def _write(self, s, q, sr):
        """The device's side: write() blocks until the device has room, so the device
        paces this thread. That write spins while it waits, so after a write that had
        to wait (the buffer is full) this rests most of a chunk instead."""
        rest, started = 0.75 * LOOP_CHUNK / sr, False
        t = time.perf_counter() + 2.0     # the lead is built before the first write
        while not q.full() and not self._stop.is_set() and time.perf_counter() < t:
            self._stop.wait(0.005)
        while not self._stop.is_set():
            if started and q.empty():
                self.dry += 1             # the lead ran out: the plugin fell behind
            try:
                y = q.get(timeout=0.1)
            except queue.Empty:
                continue
            started = True
            t = time.perf_counter()
            s.write(y, sr)
            self.frames += y.shape[1]
            if time.perf_counter() - t > 0.001:
                self._stop.wait(rest)

    def summary(self):
        if not self.rate or not self.chunks:
            return "nothing played"
        secs, budget = self.frames / self.rate, LOOP_CHUNK / self.rate
        peak = 20 * np.log10(self.peak) if self.peak > 0 else -np.inf
        return (f"played {secs // 60:.0f}:{secs % 60:04.1f} ({self.frames / self.loop_len:.1f} "
                f"passes) · the plugin took {1e3 * self.busy / self.chunks:.2f} ms a chunk, "
                f"{1e3 * self.worst:.2f} ms at worst, of a {1e3 * budget:.1f} ms budget"
                + (f" ({self.slow} over half of it)" if self.slow else "")
                + (f" · the lead ran out {self.dry} time{'s' if self.dry > 1 else ''}, "
                   f"which may have been heard as a dropout" if self.dry else
                   " · the lead never ran out")
                + f" · peak {peak:.1f} dBFS"
                + (f" · the safety ceiling pulled loud words down in {self.hot} chunk"
                   f"{'s' if self.hot > 1 else ''} ({self.hot * LOOP_CHUNK / self.rate:.1f} s):"
                   f" any distortion there was the ceiling, not the plugin -- the plugin's"
                   f" output got louder than the level set when the window opened"
                   if self.hot else "")
                + (f" · the loop stopped early: {self.error}" if self.error else ""))


EDIT_USAGE = ("edit <plugin> <state-file> [--play WAV [--out DEVICE] [--gain DB] "
              "[--label TEXT] [--tee WAV]] [--close-after SECONDS]")


def _options(args, names):
    """--name VALUE pairs out of args -> (rest, {name: value}), or None if one has
    no value."""
    rest, opts, i = [], {}, 0
    while i < len(args):
        if args[i] in names:
            if i + 1 >= len(args):
                return None
            opts[args[i]] = args[i + 1]
            i += 2
        else:
            rest.append(args[i])
            i += 1
    return rest, opts


def cmd_edit(args):
    got = _options(args, ("--close-after", "--play", "--out", "--gain", "--label", "--tee"))
    if got is None or len(got[0]) != 2:
        say(EDIT_USAGE)
        return 2
    args, opts = got
    try:
        close_after = float(opts["--close-after"]) if "--close-after" in opts else None
        gain = float(opts.get("--gain", 0.0))
    except ValueError:
        say("--close-after and --gain take numbers")
        return 2
    plugin, state = Path(args[0]), Path(args[1])
    name = plugin.stem
    try:
        p, took, restored = load(plugin, state)
    except Exception as e:
        say(f"  cannot load {plugin}: {e}")
        return 2
    say(f"  loaded {name} in {took:.1f}s · "
        + (f"restored {len(restored)} B from {state.name}" if restored is not None
           else "no saved state, so its defaults"))
    before = snapshot(p)
    loop = None
    if "--play" in opts:
        try:
            loop = Loop(p, Path(opts["--play"]), opts.get("--out"), gain, opts.get("--tee"))
            ok = loop.start()
        except Exception as e:          # never fail the edit over the sound
            ok, loop = False, loop
            why = str(e)
        else:
            why = loop.error
        if ok:
            say(f"  playing {opts.get('--label') or Path(opts['--play']).name} on a loop "
                f"through {name}, to {loop.device} -- close the window to stop and save")
        else:
            say(f"  no sound: the loop would not play ({why}) -- the window opens silent")
            if loop:
                loop.stop()
            loop = None
    ev = threading.Event()
    if close_after is not None:
        threading.Timer(close_after, ev.set).start()
        say(f"  window open -- it closes itself in {close_after:g}s")
    elif loop is None:
        say("  window open -- set it up, then close the window to save")
    try:
        p.show_editor(ev)
    except KeyboardInterrupt:
        say(f"  interrupted -- {name}'s window closed, nothing saved")
        return 130
    except Exception as e:
        say(f"  could not open {name}'s window: {e} -- nothing saved")
        return 1
    finally:
        ev.set()          # a pending --close-after timer has nothing left to close
        if loop:          # the sound stops with the window, before anything is saved
            if not loop.stop():
                say("  ! the loop did not stop within 3 s -- saving anyway")
            say(f"  {loop.summary()}")
    data = save_state(p, state)
    after = snapshot(p)
    changed = [(after[k][0], before[k][1], after[k][1])
               for k in after if k in before and before[k][1] != after[k][1]]
    same = restored is not None and data == restored
    say(f"  saved {name}: {len(data)} B -> {state}"
        + ("  (unchanged)" if same else ""))
    for nm, a, b in changed[:12]:
        say(f"    {nm}: {a} -> {b}")
    if len(changed) > 12:
        say(f"    ... and {len(changed) - 12} more parameters")
    if not changed and not same:
        say("    no parameter moved; the state changed inside the plugin "
            "(a preset or a setting it keeps to itself)" if restored is not None
            else "    no parameter moved from its default")
    return 0


def _write(out, y, room):
    """Write at most `room` frames of y; return how many were written."""
    k = min(y.shape[1], room)
    if k > 0:
        out.write(y[:, :k])
    return k


def render_one(p, src, dst):
    """Stream src through the plugin into dst. Returns (frames, rate, held back)."""
    p.reset()
    tmp = dst.with_name(f".{dst.stem}.{os.getpid()}.tmp{dst.suffix}")
    try:
        with AudioFile(str(src)) as f:
            sr, ch, n = f.samplerate, f.num_channels, f.frames
            with AudioFile(str(tmp), "w", sr, ch, bit_depth=32) as out:
                got = fed = 0
                while fed < n:
                    x = f.read(min(CHUNK, n - fed))
                    if x.shape[1] == 0:
                        break
                    fed += x.shape[1]
                    y = p.process(x, sr, buffer_size=BLOCK, reset=False)
                    got += _write(out, y, n - got)
                held = fed - got          # what the plugin still holds: its latency
                zeros, silence = 0, np.zeros((ch, CHUNK), dtype=np.float32)
                while got < n:
                    if zeros > FLUSH_LIMIT * sr:
                        raise RuntimeError(f"the plugin kept its last {n - got} samples "
                                           f"through {FLUSH_LIMIT}s of silence")
                    need = min(CHUNK, n - got)
                    y = p.process(silence[:, :need], sr, buffer_size=BLOCK, reset=False)
                    zeros += need
                    got += _write(out, y, n - got)
        os.replace(tmp, dst)
    finally:
        if tmp.exists():
            tmp.unlink()
    return n, sr, held


def cmd_render(args):
    if len(args) < 4 or len(args) % 2:
        say("render <plugin> <state-file> <in.wav> <out.wav> [<in.wav> <out.wav> ...]")
        return 2
    plugin, state = Path(args[0]), Path(args[1])
    pairs = [(Path(a), Path(b)) for a, b in zip(args[2::2], args[3::2])]
    name = plugin.stem
    try:
        p, took, restored = load(plugin, state)
    except Exception as e:
        say(f"  cannot load {plugin}: {e}")
        return 2
    say(f"  loaded {name} in {took:.1f}s · "
        + (f"state {len(restored)} B from {state.name}" if restored is not None
           else "NO saved state -- running on its defaults"))
    fail = 0
    for src, dst in pairs:
        t = time.time()
        try:
            n, sr, held = render_one(p, src, dst)
        except Exception as e:
            say(f"  FAILED {src.name}: {e}")
            fail += 1
            continue
        secs, took = n / sr, time.time() - t
        say(f"    {dst.name}  {secs:.1f}s of audio in {took:.1f}s "
            f"({secs / took if took else 0:.0f}x realtime)"
            + (f" · {held} samples of latency compensated" if held else ""))
    return 1 if fail else 0


def main(argv):
    cmds = {"edit": cmd_edit, "render": cmd_render}
    if not argv or argv[0] not in cmds:
        say(__doc__)
        return 2
    return cmds[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
