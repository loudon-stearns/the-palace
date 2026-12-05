#!/usr/bin/env python3
"""voice -- the LDN RTM rig's plugin host: one VST3 or AU plugin, its saved state,
and audio through it, wav to wav.

It runs only under uv, never the system python, so rtm.py stays standard-library
only and shells out to it (rtm.py's VOICE_HOST is the line):

  uv run --no-project --quiet --python 3.14 --with pedalboard==0.9.26 \\
      python -u voice.py ...

  voice.py edit <plugin> <state-file> [--close-after SECONDS]
      Load the plugin, restore the state file if there is one, and open the
      plugin's own window. It blocks until the window is closed, then saves the
      plugin's state to the file (whole or not at all) and says what changed.
      --close-after closes the window itself after SECONDS: the test of this path
      with nobody at the desk.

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
import sys
import threading
import time
from pathlib import Path

import numpy as np
from pedalboard import load_plugin
from pedalboard.io import AudioFile

CHUNK = 65536      # frames read per step: about 1.4 s at 48 kHz, ~0.5 MB of stereo float
BLOCK = 8192       # the block size the plugin is prepared for (pedalboard's default)
RATE = 48000       # the rig's rate: OBS records 48 kHz and rtm.py extracts at it
FLUSH_LIMIT = 60   # seconds of silence fed to drain a tail before calling it stuck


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


def cmd_edit(args):
    close_after = None
    if "--close-after" in args:
        i = args.index("--close-after")
        try:
            close_after = float(args[i + 1])
        except (IndexError, ValueError):
            say("--close-after needs a number of seconds")
            return 2
        args = args[:i] + args[i + 2:]
    if len(args) != 2:
        say("edit <plugin> <state-file> [--close-after SECONDS]")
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
    ev = threading.Event()
    if close_after is not None:
        threading.Timer(close_after, ev.set).start()
        say(f"  window open -- it closes itself in {close_after:g}s")
    else:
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
