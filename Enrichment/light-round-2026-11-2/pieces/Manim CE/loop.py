"""
Order decides — three dials, one clock, one updater function, one render.

For the Manim CE page, § Gotchas, Animating: "in-place point changes to a
VMobject made from another mobject's updater never reach the render".

Left and middle arrows are changed in place by the SAME function, called from
the SAME foreign updater (on `driver`), on the SAME clock. The only difference
is where each arrow sits in the scene's list: left is added before `driver`,
middle after it. The right arrow is the page's fix, an `always_redraw` factory
calling the same function on a fresh Arrow from the same clock.

Manim CE 0.20.1. Render (from this folder):
  manim -qh --disable_caching --media_dir media -o order-decides loop.py OrderDecides
No randomness; no TeX. Graphite skin tokens from the Loudon Live Design System.
"""

from __future__ import annotations

import numpy as np
from manim import Arrow, Circle, Mobject, Scene, Text, always_redraw, config, ManimColor

# Graphite skin (as named on the Manim CE page, § Recipes, 2026-05-30 Study)
BG = ManimColor("#0a0a0f")
AXIS = ManimColor("#8a8aa0")
PRIMARY = ManimColor("#e8e8f0")
AMBER = ManimColor("#e8b84a")

FPS = 25
LOOP_S = 3.0                 # one full turn per loop, so the loop has no seam
OMEGA = 2 * np.pi / LOOP_S   # rad/s
W, H = 2000, 760

config.background_color = BG
config.frame_rate = FPS
config.pixel_width = W
config.pixel_height = H
config.frame_height = 8.0
config.frame_width = 8.0 * W / H

RADIUS = 1.4
XS = (-7.0, 0.0, 7.0)
Y = 0.25


def tip(cx: float, t: float) -> np.ndarray:
    a = np.pi / 2 - OMEGA * t     # starts at twelve o'clock, turns clockwise
    return np.array([cx + RADIUS * np.cos(a), Y + RADIUS * np.sin(a), 0.0])


def new_arrow(cx: float, t: float) -> Arrow:
    return Arrow(start=[cx, Y, 0], end=tip(cx, t), buff=0, color=AMBER,
                 stroke_width=12, max_tip_length_to_length_ratio=0.22)


def turn(arrow: Arrow, cx: float, t: float) -> None:
    """The one in-place change, used by the left and middle arrows alike."""
    arrow.put_start_and_end_on(np.array([cx, Y, 0.0]), tip(cx, t))


class OrderDecides(Scene):
    def construct(self) -> None:
        clock = {"t": 0.0}

        title = Text("Same updater, same clock: the order decides",
                     font="Georgia", font_size=60, color=PRIMARY).move_to([0, 3.3, 0])
        sub = Text("left and middle: moved in place by another mobject's updater, the driver",
                   font="Georgia", font_size=40, color=AXIS).move_to([0, 2.55, 0])
        labels = ["added before the driver", "added after the driver", "always_redraw"]
        for cx, words in zip(XS, labels):
            self.add(Circle(radius=RADIUS, color=AXIS, stroke_width=4).move_to([cx, Y, 0]))
            lab = Text(words, font="Georgia", font_size=44, color=PRIMARY)
            self.add(lab.move_to([cx, Y - RADIUS - 0.75, 0]))
        self.add(title, sub)

        left = new_arrow(XS[0], 0.0)
        middle = new_arrow(XS[1], 0.0)

        def drive(_mob: Mobject, dt: float) -> None:
            clock["t"] += dt
            turn(left, XS[0], clock["t"])
            turn(middle, XS[1], clock["t"])

        driver = Mobject()
        driver.add_updater(drive)

        # The scene's list, in order: left arrow, driver, middle arrow, right arrow.
        self.add(left)
        self.add(driver)
        self.add(middle)
        self.add(always_redraw(lambda: new_arrow(XS[2], clock["t"])))

        self.wait(LOOP_S)
