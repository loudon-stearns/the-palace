"""
Can a loop hold a bell?  A short narrated film for "Wavetable Synthesis - Deep Research & Higher-Dimensional Design", Part IV.

One scene, two routes to its sound, chosen by the ROUTE environment variable:

  ROUTE=vo   manim-voiceover drives it: each sentence is a `with self.voiceover(...)` block spoken by Kokoro through
             kokoro_service.py, bookmarks cue the drawings, tones go in with add_sound, Manim writes the audio itself.
             Needs the local venv:   .venvs/vo/bin/python -m manim -qm --disable_caching --media_dir _manim_media film.py Film
  ROUTE=cue  the Shop's known recipe: narrate.py ran first; cues are read from narration.json (Kokoro's own word times);
             Manim renders silent and writes cues-cue.json; sound.py mixes the track from it; ffmpeg joins.
             Runs on the pipx Manim as it is:   manim -qm --disable_caching --media_dir _manim_media film.py Film

Render with --disable_caching. A cached animation advances Manim's clock by the time asked for, a fresh one by whole
frames, so a cached rerun logs different cue times than the frames it shows (measured at -ql: 105 ms apart, 505 frames
against 502). With caching off the clock and the frames agree, and the cue sheet is true to the picture.

Either way the scene is the clock. Every curve is drawn from arrays.npz, the arrays the two tones were saved from,
and every number on screen is read from numbers.json. No TeX: all type is Pango text, so tex-env.sh is not needed.
Dress: Drafting Table, paper ground, with the one lit scope window.
"""
import json, os
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import (BOLD, DOWN, LEFT, RIGHT, UP, DashedLine, FadeIn, FadeOut, GrowFromEdge, LaggedStart, Line, ManimColor,
                   Polygon, Rectangle, Scene, Text, Transform, ValueTracker, VGroup, VMobject, config, linear, smooth)

HERE = Path(__file__).parent
ROUTE = os.environ.get("ROUTE", "cue")
import sys; sys.path.insert(0, str(HERE))
from script import SENTENCES, VOICE, bookmark_offsets, plain

if ROUTE == "vo":
    from manim_voiceover import VoiceoverScene as Base
    from kokoro_service import KokoroService
else:
    Base = Scene
    NARR = json.loads((HERE / "narration.json").read_text())["sentences"]

A = np.load(HERE / "arrays.npz")
NUM = json.loads((HERE / "numbers.json").read_text())
SR, N, F1 = NUM["sample_rate"], NUM["table_samples"], NUM["f1_hz"]
T0 = int(A["t0"])

# Drafting Table tokens (paper ground; the scope keeps its phosphor), copied values
PAPER, INK, INK2, INK3, RULE, RED = "#f0eee5", "#1a1916", "#3a3a35", "#6a6862", "#b8b09a", "#c8261a"
SCOPE_BG, PHOS, PHOS_TEXT, PHOS_DIM = "#050a06", "#33ff66", "#d7f6dc", "#1f8a3c"
FONT = "JetBrains Mono"
config.background_color = ManimColor(PAPER)

# layout, in Manim units (frame 14.22 x 8)
SX0, SX1, SY0, SY1 = -6.5, 6.5, 0.85, 3.2          # scope window
TX0, TX1 = SX0 + 0.1, SX1 - 0.1                    # trace runs inside it
SMID, SAMP = (SY0 + SY1) / 2, (SY1 - SY0) / 2 - 0.22
BASE, HMAX = -2.55, 2.35                            # spectrum baseline and tallest line
FX0, FSPAN, FMAX = -6.0, 12.0, 3000.0              # 0..3000 Hz across 12 units: one grid step is 0.75
AMAX = max(float(A["amp_at_slice"].max()), float(A["spec"][1:17].max()))
LOOP_SCROLL = 0.8                                   # seconds for the drawn loop to travel one copy (slowed; said on screen)


def fx(hz): return FX0 + FSPAN * hz / FMAX
def hh(amp): return HMAX * amp / AMAX
def txt(s, size, color=INK, bold=False): return Text(s, font=FONT, font_size=size, color=color, weight=BOLD if bold else "NORMAL")
def bar(hz, amp, color, width=7): return Line([fx(hz), BASE, 0], [fx(hz), BASE + max(hh(amp), 0.012), 0], color=color, stroke_width=width)
def num(v): return f"{v:.1f}".rstrip("0").rstrip(".") if abs(v - round(v)) < 1e-9 else f"{v:.1f}"


class Film(Base):
    # ---- the two routes, behind four small verbs -------------------------------------------------------------
    def now(self): return float(self.renderer.time)

    def hold(self, until):
        if until - self.now() > 1 / config.frame_rate: self.wait(until - self.now())

    @contextmanager
    def say(self, i):
        if ROUTE == "vo":
            with self.voiceover(text=SENTENCES[i]) as tr:
                self.events.append({"kind": "voice", "i": i + 1, "t": round(tr.start_t, 4), "sec": round(tr.duration, 3),
                                    "file": str(Path(self.speech_service.cache_dir) / tr.data["final_audio"]),
                                    "bookmarks": {k: round(v, 4) for k, v in getattr(tr, "bookmark_times", {}).items()}})
                yield
        else:
            s = NARR[i]; start = self.now()
            marks = {}
            for name, off in bookmark_offsets(SENTENCES[i]).items():
                marks[name] = start + next(w["start"] for w in s["words"] if w["char"] >= off)
            self._marks = marks
            self.events.append({"kind": "voice", "i": i + 1, "t": round(start, 4), "sec": s["audio_sec"], "file": s["file"],
                                "bookmarks": {k: round(v, 4) for k, v in marks.items()}})
            yield
            self.hold(start + s["audio_sec"])

    def mark(self, name):
        if ROUTE == "vo": self.wait_until_bookmark(name)
        else: self.hold(self._marks[name])

    def tone(self, file):
        self.events.append({"kind": "tone", "t": round(self.now(), 4), "file": file})
        if ROUTE == "vo":
            # Scene.add_sound returns without a word while renderer.skip_animations is True, and it stays True after any
            # animation that was served from the cache. manim-voiceover resets it before adding a voice; a tone needs the same.
            # (Without this line a second render had the voice and no bell: found 2026-11-17 by measuring Manim's own mix.)
            self.renderer.skip_animations = self.renderer._original_skipping_status
            self.add_sound(str(HERE / file))

    # ---- the film ---------------------------------------------------------------------------------------------
    def construct(self):
        self.events = []
        if ROUTE == "vo": self.set_speech_service(KokoroService(voice=VOICE))

        title = txt("CAN A LOOP HOLD A BELL?", 34, INK, bold=True).move_to([SX0, 3.62, 0], aligned_edge=LEFT)
        where = txt("WAVETABLE SYNTHESIS · PART IV", 15, INK3).move_to([SX1, 3.62, 0], aligned_edge=RIGHT)
        scope = Rectangle(width=SX1 - SX0, height=SY1 - SY0, stroke_color=INK, stroke_width=3, fill_color=SCOPE_BG, fill_opacity=1).move_to([0, SMID, 0])
        base = Line([FX0 - 0.3, BASE, 0], [FX0 + FSPAN + 0.3, BASE, 0], color=INK, stroke_width=3)
        hz_lab = txt("Hz", 13, INK3).move_to([FX0 + FSPAN + 0.5, BASE - 0.25, 0])

        def scope_label(s, color=PHOS_TEXT):
            return txt(s, 15, color).move_to([SX0 + 0.18, SY1 - 0.2, 0], aligned_edge=LEFT)

        # the whole bell, 3 s: per column, the lowest and highest sample (drawn from the saved array)
        bell = A["bell"]; cols = 640; per = len(bell) // cols
        b = bell[:cols * per].reshape(cols, per); peak = float(np.abs(bell).max())
        xs = np.linspace(TX0, TX1, cols)
        top = [[x, SMID - 0.14 + (SAMP - 0.14) * v / peak, 0] for x, v in zip(xs, b.max(1))]
        bot = [[x, SMID - 0.14 + (SAMP - 0.14) * v / peak, 0] for x, v in zip(xs, b.min(1))]
        bell_shape = Polygon(*top, *bot[::-1], stroke_color=PHOS, stroke_width=1, fill_color=PHOS, fill_opacity=0.9)
        cover = Rectangle(width=TX1 - TX0, height=SY1 - SY0 - 0.1, stroke_width=0, fill_color=SCOPE_BG, fill_opacity=1).move_to([0, SMID, 0])
        head = Line([TX0, SY0 + 0.05, 0], [TX0, SY1 - 0.05, 0], color=PHOS_TEXT, stroke_width=2)
        head.add_updater(lambda m: m.move_to([cover.get_left()[0], SMID, 0]))
        lab_bell = scope_label(f"BELL · {num(NUM['bell_sec'])} s · {len(NUM['partials'])} tones, each dying at its own rate")

        # spectrum: the bell's tones as ink lines, at their height when the slice is taken
        P = NUM["partials"]
        bars = VGroup(*[bar(p["hz"], p["amp_at_slice"], INK) for p in P])
        labs = VGroup(*[txt(num(p["hz"]), 15, INK).next_to(l, UP, buff=0.1) for p, l in zip(P, bars)])
        cap_y, sub_y = BASE - 0.78, BASE - 1.13
        def caption(s, color=INK2, y=cap_y, size=18, bold=False):
            return txt(s, size, color, bold).move_to([FX0 - 0.3, y, 0], aligned_edge=LEFT)

        self.add(title, where, scope, base, hz_lab)
        self.wait(0.3)

        # hook: the bell, alone
        self.add(bell_shape, cover, head, lab_bell)
        self.tone("bell.wav")
        end = cover.copy().stretch_to_fit_width(0.001).move_to([TX1, SMID, 0], aligned_edge=RIGHT)
        self.play(Transform(cover, end, rate_func=linear, run_time=NUM["bell_sec"]),
                  LaggedStart(*[GrowFromEdge(l, DOWN) for l in bars], lag_ratio=0.12, run_time=0.7),
                  FadeIn(labs, run_time=0.9))
        head.clear_updaters(); self.remove(head, cover)

        # 1. uneven steps
        grid = VGroup(*[DashedLine([fx(k * F1), BASE, 0], [fx(k * F1), BASE + HMAX + 0.1, 0], color=RULE, stroke_width=2, dash_length=0.06) for k in range(1, 17)])
        gl = VGroup(*[txt(f"{k}×", 13, INK3).move_to([fx(k * F1), BASE - 0.25, 0]) for k in range(1, 17)])
        cap1 = caption(f"the grid: whole multiples of {num(F1)} Hz.  the bell: {num(F1)} Hz × n^1.5, between the lines")
        with self.say(0):
            self.mark("grid")
            self.bring_to_back(grid)
            self.play(LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.05, run_time=1.0), FadeIn(gl, run_time=1.0), FadeIn(cap1, run_time=1.0))

        # 2. cut one slice, play it over and over
        x_t0 = TX0 + (TX1 - TX0) * (T0 / SR) / NUM["bell_sec"]
        hair = Rectangle(width=max((TX1 - TX0) * (N / SR) / NUM["bell_sec"], 0.03), height=SY1 - SY0 - 0.5, stroke_color=RED, stroke_width=3).move_to([x_t0, SMID - 0.1, 0])
        hair_lab = txt(f"one slice: {N} samples = {NUM['slice_ms']:.2f} ms", 15, RED, bold=True).next_to(hair, RIGHT, buff=0.25).shift(DOWN * 0.72)
        back = Rectangle(width=hair_lab.width + 0.24, height=hair_lab.height + 0.2, stroke_color=RED, stroke_width=2, fill_color=PAPER, fill_opacity=1).move_to(hair_lab)
        W0, W1 = T0 - 384, T0 + 640                               # 1024 samples: the slice and its neighbours
        raw = A["raw"]; zpeak = float(np.abs(raw[W0:W1]).max())
        zx = np.linspace(TX0, TX1, W1 - W0)
        def trace(v): return VMobject(stroke_color=PHOS, stroke_width=3).set_points_as_corners([[x, SMID - 0.1 + (SAMP - 0.12) * y / zpeak, 0] for x, y in zip(zx, v)])
        zoom = trace(raw[W0:W1])
        sx0, sx1 = zx[384], zx[640 - 1]
        box = Rectangle(width=sx1 - sx0, height=SY1 - SY0 - 0.5, stroke_color=RED, stroke_width=3).move_to([(sx0 + sx1) / 2, SMID - 0.1, 0])
        lab_zoom = scope_label(f"ZOOM · {1000 * (W1 - W0) / SR:.1f} ms of the bell · the slice is boxed")
        cycle = A["cycle"]; idx = np.arange(W1 - W0) - 384
        tiled = trace(cycle[idx % N])
        with self.say(1):
            self.mark("slice")
            self.play(FadeIn(hair), FadeIn(back), FadeIn(hair_lab), run_time=0.4)
            self.mark("again")
            self.play(FadeOut(bell_shape), FadeOut(lab_bell), FadeOut(hair_lab), FadeOut(back), Transform(hair, box), FadeIn(zoom), FadeIn(lab_zoom), run_time=0.9)

        lab_loop = scope_label(f"LOOP · the same {N} samples, {num(F1)} times a second (drawn slowed)")
        seams = VGroup(*[DashedLine([0, SY0 + 0.12, 0], [0, SY1 - 0.45, 0], color=PHOS_DIM, stroke_width=2, dash_length=0.07) for _ in range(5)])
        phi = ValueTracker(0.0)
        def place_seams(m):
            for j, s in enumerate(m):
                i = (384 - phi.get_value()) % N + j * N           # sample index in the window where a copy starts
                s.set_x(TX0 + (TX1 - TX0) * i / (W1 - W0 - 1)).set_opacity(1.0 if i <= W1 - W0 - 1 else 0.0)
        place_seams(seams)
        self.play(Transform(zoom, tiled), FadeOut(lab_zoom), FadeIn(lab_loop), FadeIn(seams), FadeOut(hair), run_time=0.7)
        zoom.add_updater(lambda m: m.become(trace(cycle[(idx + int(round(phi.get_value()))) % N])))
        seams.add_updater(place_seams)
        self.tone("loop.wav")
        self.play(phi.animate(rate_func=linear, run_time=NUM["loop_sec"]).set_value(N * NUM["loop_sec"] / LOOP_SCROLL))
        zoom.clear_updaters(); seams.clear_updaters()

        # 3. every tone pulled onto the grid
        ghosts = VGroup(*[DashedLine(l.get_start(), l.get_end(), color=INK3, stroke_width=2, dash_length=0.05) for l in bars])
        moved = VGroup(*[bar(p["nearest_hz"], p["amp_at_slice"], RED) for p in P])
        new_labs = VGroup(*[txt(num(p["nearest_hz"]), 15, RED).next_to(m, UP, buff=0.1) for p, m in zip(P, moved)])
        spec = A["spec"]
        final = VGroup(*[bar(p["nearest_hz"], float(spec[p["nearest_multiple"]]), RED) for p in P])
        others = [k for k in range(1, 17) if k not in [p["nearest_multiple"] for p in P]]
        spill = VGroup(*[bar(k * F1, float(spec[k]), RED) for k in others])
        cap2 = caption(f"the loop, measured (FFT of its {N} samples): only whole multiples of {num(F1)} Hz")
        cap3 = caption("repeats exactly  →  whole multiples of one pitch, and nothing between", RED, y=sub_y)
        with self.say(2):
            self.mark("snap")
            self.add(ghosts)
            self.play(*[Transform(l, m) for l, m in zip(bars, moved)],
                      *[lab.animate.set_color(INK3).shift(UP * 0.27) for lab in labs], FadeIn(new_labs), run_time=1.1)
            self.play(*[Transform(l, f) for l, f in zip(bars, final)],
                      *[nl.animate.next_to(f, UP, buff=0.1) for nl, f in zip(new_labs, final)],
                      *[lab.animate.shift(UP * (f.get_end()[1] - m.get_end()[1])) for lab, f, m in zip(labs, final, moved)],
                      LaggedStart(*[GrowFromEdge(s, DOWN) for s in spill], lag_ratio=0.05),
                      FadeOut(cap1), FadeIn(cap2), run_time=0.9)
            self.mark("why")
            self.play(FadeIn(cap3), run_time=0.6)

        # 4. a wavetable is a loop
        end1 = caption("A WAVETABLE IS A LOOP.", INK, size=24, bold=True)
        end2 = txt("SO IT CANNOT HOLD A BELL.", 24, RED, bold=True).next_to(end1, RIGHT, buff=0.3)
        end3 = caption("to get one back, bend the loop while it plays: Part IV lists seven ways", INK2, y=sub_y)
        with self.say(3):
            self.play(FadeOut(cap2), FadeOut(cap3), FadeIn(end1), run_time=0.5)
            self.mark("cannot")
            self.play(FadeIn(end2), run_time=0.4)
            self.mark("bend")
            self.play(FadeIn(end3), run_time=0.5)
        self.wait(1.2)

        out = {"route": ROUTE, "fps": config.frame_rate, "total_sec": round(self.now(), 4), "events": self.events}
        if ROUTE == "vo": out["kokoro_calls"] = self.speech_service.log
        (HERE / f"cues-{ROUTE}.json").write_text(json.dumps(out, indent=1) + "\n")
