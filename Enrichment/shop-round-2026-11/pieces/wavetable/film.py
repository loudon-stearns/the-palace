"""
Can a loop hold a bell?  Second cut, 2026-11-17, for "Wavetable Synthesis - Deep Research & Higher-Dimensional Design", Part IV.
The first cut is in v1/. This one changes one thing at a time, and moves the picture at the instant the sound changes.

  manim -qm --disable_caching --media_dir _manim_media film.py Film      (pipx Manim 0.20.1 as it is; no TeX, no venv)

Route: the cue sheet (v1 showed it and manim-voiceover give the same frames). narrate.py ran first; each drawing is cued
from Kokoro's own word times in narration.json; the scene logs when every voice line and tone begins to cues.json;
sound.py mixes the track from that; ffmpeg joins. Keep --disable_caching: a cached rerun's clock leaves its frames (v1).

Every curve is drawn from arrays.npz, the arrays the sounds were saved from; every number is read from numbers.json.
Colour: ink is a sound as it was built, red is a spectrum that was measured. Nothing else is red.
Dress: Drafting Table, paper ground, one lit scope. Type is sized to be read at 640 px wide.
"""
import json, sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import (BOLD, DOWN, LEFT, RIGHT, UP, GrowFromEdge, Line, ManimColor, Polygon, Rectangle, Scene, Text, Transform,
                   VGroup, VMobject, config)

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from script import SENTENCES, bookmark_offsets

NARR = json.loads((HERE / "narration.json").read_text())["sentences"]
A = np.load(HERE / "arrays.npz")
NUM = json.loads((HERE / "numbers.json").read_text())
SR, N, F1 = NUM["sample_rate"], NUM["table_samples"], NUM["f1_hz"]
P = NUM["partials"]

PAPER, INK, INK2, INK3, RULE, RED = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a"
SCOPE_BG, PHOS, PHOS_TEXT, PHOS_DIM = "#050a06", "#33ff66", "#d7f6dc", "#1f8a3c"
FONT = "JetBrains Mono"
config.background_color = ManimColor(PAPER)

SX0, SX1, SY0, SY1 = -6.5, 6.5, 1.0, 3.2
TX0, TX1 = SX0 + 0.1, SX1 - 0.1
TMID, TAMP = SY0 + 0.85, 0.74                      # traces sit under the scope's label line
BASE, HMAX = -2.15, 2.35
FX0, FSPAN, FMAX = -6.0, 12.0, 3000.0              # one grid step (187.5 Hz) is 0.75
AMAX = max(float(A["amp_at_slice"].max()), float(A["spec"][1:17].max()))
LOOP_SCROLL = 0.8                                   # seconds for the drawn loop to travel one copy (slowed)


def fx(hz): return FX0 + FSPAN * hz / FMAX
def txt(s, size, color=INK, bold=False): return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else "NORMAL")
def bar(hz, amp, color, width=9, scale=AMAX): return Line([fx(hz), BASE, 0], [fx(hz), BASE + max(HMAX * amp / scale, 0.015), 0], color=color, stroke_width=width)
def num(v): return str(int(round(v))) if abs(v - round(v)) < 1e-9 else f"{v:.1f}"


class Film(Scene):
    def now(self): return float(self.renderer.time)

    def hold(self, until):
        if until - self.now() > 1 / config.frame_rate: self.wait(until - self.now())

    @contextmanager
    def say(self, i):
        s = NARR[i]; start = self.now()
        self._marks = {name: start + next(w["start"] for w in s["words"] if w["char"] >= off) for name, off in bookmark_offsets(SENTENCES[i]).items()}
        self.events.append({"kind": "voice", "i": i + 1, "t": round(start, 4), "sec": s["audio_sec"], "file": s["file"],
                            "bookmarks": {k: round(v, 4) for k, v in self._marks.items()}})
        yield
        self.hold(start + s["audio_sec"])

    def mark(self, name): self.hold(self._marks[name])

    def tone(self, file): self.events.append({"kind": "tone", "t": round(self.now(), 4), "file": file})

    def cut(self, old, new):
        """A cut, not a fade: one thing leaves and another is there on the same frame."""
        if old is not None: self.remove(old)
        if new is not None: self.add(new)
        return new

    def construct(self):
        self.events = []
        title = txt("CAN A LOOP HOLD A BELL?", 34, INK, bold=True).move_to([SX0, 3.62, 0], aligned_edge=LEFT)
        tier = txt("STUDY · WAVETABLE SYNTHESIS, PART IV", 17, INK3).move_to([SX1, 3.62, 0], aligned_edge=RIGHT)
        scope = Rectangle(width=SX1 - SX0, height=SY1 - SY0, stroke_color=INK, stroke_width=3, fill_color=SCOPE_BG, fill_opacity=1).move_to([0, (SY0 + SY1) / 2, 0])
        base = Line([FX0 - 0.3, BASE, 0], [FX0 + FSPAN + 0.3, BASE, 0], color=INK, stroke_width=3)
        legend = VGroup(txt("INK: AS BUILT", 18, INK), txt("RED: MEASURED", 18, RED)).arrange(RIGHT, buff=0.5).move_to([SX1, 0.62, 0], aligned_edge=RIGHT)
        grid = VGroup(*[Line([fx(k * F1), BASE, 0], [fx(k * F1), BASE + HMAX + 0.12, 0], color=RULE, stroke_width=1.5) for k in range(1, 17)])
        gl = VGroup(*[txt(f"{k}×", 20, INK2).move_to([fx(k * F1), BASE - 0.3, 0]) for k in range(1, 17)])

        def slabel(s): return txt(s, 22, PHOS_TEXT, bold=True).move_to([SX0 + 0.2, SY1 - 0.27, 0], aligned_edge=LEFT)
        def caption(s, y=BASE - 0.95, size=26, bold=True, color=INK): return txt(s, size, color, bold).move_to([FX0 - 0.3, y, 0], aligned_edge=LEFT)

        def shape(arr, x0=TX0, x1=TX1, peak=None, cols=520):
            """A whole sound as its lowest and highest sample per column, from the saved array."""
            per = len(arr) // cols; b = arr[:cols * per].reshape(cols, per); peak = peak or float(np.abs(arr).max())
            xs = np.linspace(x0, x1, cols)
            top = [[x, TMID + TAMP * v / peak, 0] for x, v in zip(xs, b.max(1))]
            bot = [[x, TMID + TAMP * v / peak, 0] for x, v in zip(xs, b.min(1))]
            return Polygon(*top, *bot[::-1], stroke_color=PHOS, stroke_width=1, fill_color=PHOS, fill_opacity=0.9)

        def sweep(x0, x1, seconds):
            """A cover that uncovers x0..x1 in real time, with a playhead on its edge. It runs on by itself across plays."""
            full = x1 - x0; state = {"t": 0.0}
            cover = Rectangle(width=full, height=2 * TAMP + 0.3, stroke_width=0, fill_color=SCOPE_BG, fill_opacity=1).move_to([(x0 + x1) / 2, TMID, 0])
            head = Line([x0, TMID - TAMP - 0.12, 0], [x0, TMID + TAMP + 0.12, 0], color=PHOS_TEXT, stroke_width=2)
            def step(m, dt):
                state["t"] += dt; f = min(1.0, state["t"] / seconds); w = max(full * (1 - f), 0.001)
                m.stretch_to_fit_width(w).move_to([x1 - w / 2, TMID, 0]); head.set_x(x1 - w)
                if f >= 1.0: m.set_fill(opacity=0); head.set_stroke(opacity=0)
            cover.add_updater(step)
            return VGroup(cover, head)

        bell_bars = lambda: VGroup(*[bar(p["hz"], p["amp_at_slice"], INK) for p in P])
        moved_bars = lambda: VGroup(*[bar(p["moved_hz"], p["amp_at_slice"], INK) for p in P])
        spec = A["spec"]; on = [p["moved_to_multiple"] for p in P]
        loop_main = lambda: VGroup(*[bar(k * F1, float(spec[k]), RED) for k in on])
        loop_spill = lambda: VGroup(*[bar(k * F1, float(spec[k]), RED) for k in range(1, 17) if k not in on])
        ghosts = VGroup(*[Line([fx(p["hz"]), BASE, 0], [fx(p["hz"]), BASE + HMAX * p["amp_at_slice"] / AMAX, 0], color=INK3, stroke_width=3)
                          for p in P if not p["on_a_line_already"]])
        between = NUM["tones_between_the_lines"]; tones = NUM["tones"]

        self.add(title, tier, scope, base)
        self.wait(0.3)

        # 0. hook: the bell alone, ringing out. Its tones appear as it is struck.
        bars = bell_bars()
        d_bell = VGroup(shape(A["bell"]), sweep(TX0, TX1, NUM["bell_sec"]), slabel("BELL"))
        self.add(d_bell); self.tone("bell.wav")
        self.play(*[GrowFromEdge(l, DOWN) for l in bars], run_time=0.25)
        self.wait(3.35)

        # 1. four of six between the lines
        cap = None
        with self.say(0):
            self.mark("grid")
            self.add(grid, gl, legend); self.bring_to_back(grid)
            cap = self.cut(cap, caption(f"{between} OF {tones} TONES SIT BETWEEN THE LINES"))

        # 2. one slice, looped. The bars move on the frame the loop begins.
        x_t0 = TX0 + (TX1 - TX0) * (int(A["t0"]) / SR) / NUM["bell_sec"]
        tag_t = txt(f"ONE SLICE: {NUM['slice_ms']:.1f} ms", 20, INK, bold=True)
        tag = VGroup(Rectangle(width=tag_t.width + 0.3, height=tag_t.height + 0.26, stroke_color=INK, stroke_width=2, fill_color=PAPER, fill_opacity=1), tag_t)
        tag.move_to([x_t0 + 0.35, TMID - TAMP + 0.1, 0], aligned_edge=LEFT)
        hair = Rectangle(width=0.05, height=2 * TAMP + 0.2, stroke_color=PHOS_TEXT, stroke_width=3).move_to([x_t0, TMID, 0])
        with self.say(1):
            self.mark("slice")
            self.add(hair, tag)
        self.wait(0.05)

        cycle = A["cycle"]; span = 4 * N; idx = np.arange(span); cpeak = float(np.abs(cycle).max()); zx = np.linspace(TX0, TX1, span)
        phi = {"v": 0.0, "run": True}
        def trace(off): return VMobject(stroke_color=PHOS, stroke_width=3).set_points_as_corners(
            [[x, TMID + TAMP * y / cpeak, 0] for x, y in zip(zx, cycle[(idx + off) % N])])
        tiles = trace(0)
        seams = VGroup(*[Line([0, TMID - TAMP - 0.1, 0], [0, TMID + TAMP + 0.1, 0], color=PHOS_DIM, stroke_width=2) for _ in range(4)])
        def place(m):
            for j, s in enumerate(m): s.set_x(TX0 + (TX1 - TX0) * (((-phi["v"]) % N) + j * N) / (span - 1))
        def roll(m, dt):
            if phi["run"]: phi["v"] += dt * N / LOOP_SCROLL
            m.become(trace(int(round(phi["v"]))))
        place(seams); tiles.add_updater(roll); seams.add_updater(place)
        d_loop = VGroup(seams, tiles, slabel(f"ONE SLICE, LOOPED · {num(F1)} TIMES A SECOND (DRAWN SLOWED)"))
        self.remove(d_bell, hair, tag); self.add(d_loop); self.tone("loop.wav")
        spill = loop_spill()
        cap = self.cut(cap, caption("THE LOOP, MEASURED: ALL OF IT ON THE LINES"))
        self.play(*[Transform(a, b) for a, b in zip(bars, loop_main())], *[GrowFromEdge(s, DOWN) for s in spill], run_time=0.25)
        self.wait(NUM["loop_alone_sec"] - 0.25 + 0.05)

        # 3. two things changed (the loop goes on, quiet, under the words)
        note = None
        with self.say(2):
            self.mark("freeze")
            note = self.cut(note, caption("1  IT CANNOT DIE AWAY", y=BASE - 1.42, size=22, bold=False, color=INK2))
            self.mark("jump")
            note = self.cut(note, caption(f"1  IT CANNOT DIE AWAY     2  {between} TONES JUMPED ONTO THE LINES", y=BASE - 1.42, size=22, bold=False, color=INK2))
        self.hold(self.events[-2]["t"] + NUM["loop_sec"])                       # until the loop's own fade is over
        phi["run"] = False

        # 4. one change only: the two bells side by side, same strike, same decay
        half = (TX1 - TX0) / 2 - 0.15; LX = (TX0, TX0 + half); RX = (TX1 - half, TX1)
        pk = float(max(np.abs(A["ab_bell"]).max(), np.abs(A["ab_moved"]).max()))
        sh_a, sh_b = shape(A["ab_bell"], *LX, peak=pk, cols=260), shape(A["ab_moved"], *RX, peak=pk, cols=260)
        la = txt("BELL", 22, PHOS_TEXT, bold=True).move_to([LX[0] + 0.1, SY1 - 0.27, 0], aligned_edge=LEFT)
        lb = txt(f"SAME BELL, {between} TONES MOVED", 22, PHOS_TEXT, bold=True).move_to([RX[0] + 0.1, SY1 - 0.27, 0], aligned_edge=LEFT)
        def dim(x): return Rectangle(width=x[1] - x[0] + 0.1, height=SY1 - SY0 - 0.12, stroke_width=0, fill_color=SCOPE_BG, fill_opacity=0.72).move_to([(x[0] + x[1]) / 2, (SY0 + SY1) / 2, 0])
        tiles.clear_updaters(); seams.clear_updaters()
        with self.say(3):
            self.remove(d_loop, note, *spill); cap = self.cut(cap, None)
            self.play(*[Transform(a, b) for a, b in zip(bars, bell_bars())], run_time=0.25)
            self.mark("same")
            self.add(sh_a, sh_b, la, lb)
            cap = self.cut(cap, caption(f"ONE CHANGE ONLY: {between} TONES MOVED ONTO THE LINES"))
            self.wait(1.9)
            self.add(ghosts); self.bring_to_back(ghosts); self.bring_to_back(grid)
            self.play(*[Transform(a, b) for a, b in zip(bars, moved_bars())], run_time=0.5)
        self.wait(0.15)

        veil = None; head = None
        for k in range(4):                                                     # bell, moved, bell, moved
            is_bell = k % 2 == 0
            if head is not None: self.remove(head)
            veil = self.cut(veil, dim(RX if is_bell else LX))
            head = sweep(*(LX if is_bell else RX), NUM["ab_sec"]); self.add(head)
            self.tone("ab-bell.wav" if is_bell else "ab-moved.wav")
            self.play(*[Transform(a, b) for a, b in zip(bars, bell_bars() if is_bell else moved_bars())], run_time=0.2)
            self.wait(NUM["ab_sec"] + 0.2 - 0.2)
        self.remove(head, veil, sh_a, sh_b, la, lb, *ghosts)

        # 5. one way back: the same loop, pushed by a second oscillator. It is still sounding, quietly, when the push comes.
        B = NUM["bent"]
        phi["run"] = True; tiles.add_updater(roll); seams.add_updater(place)
        d_loop2 = VGroup(seams, tiles, slabel("THE LOOP AGAIN"))
        self.add(d_loop2); self.tone("loop-under.wav")
        cap = self.cut(cap, caption("THE LOOP, MEASURED: ALL OF IT ON THE LINES"))
        spill = loop_spill()
        self.play(*[Transform(a, b) for a, b in zip(bars, loop_main())], *[GrowFromEdge(s, DOWN) for s in spill], run_time=0.25)
        with self.say(4):
            pass
        self.hold(self.events[-2]["t"] + NUM["loop_under_sec"])
        tiles.clear_updaters(); seams.clear_updaters()
        pkb = [(h, a) for h, a in A["bent_peaks"] if a > max(A["bent_peaks"][:, 1]) / 10]
        top = max(a for _, a in pkb)
        bent_bars = VGroup(*[bar(h, a, RED, width=7, scale=top / 0.92) for h, a in pkb])
        d_bent = VGroup(shape(A["bent"]), sweep(TX0, TX1, B["sec"]), slabel(f"THE LOOP, PUSHED BY A 2ND OSCILLATOR · FM {B['ratio']:.2f} : 1"))
        self.remove(d_loop2, *bars, *spill); self.add(d_bent); self.tone("bent.wav")
        cap = self.cut(cap, caption(f"PUSHED, MEASURED: {B['peaks_within_20_db_between_the_lines']} OF {B['peaks_within_20_db']} TONES BETWEEN THE LINES"))
        self.add(caption("PART IV: 4 OF ITS 7 METHODS LEAVE THE LINES. THIS IS NO. 2, FM.", y=BASE - 1.42, size=22, bold=False, color=INK2))
        self.play(*[GrowFromEdge(b, DOWN) for b in bent_bars], run_time=0.25)
        self.wait(B["sec"] - 0.25 + 0.3)

        (HERE / "cues.json").write_text(json.dumps({"fps": config.frame_rate, "total_sec": round(self.now(), 4), "events": self.events}, indent=1) + "\n")
