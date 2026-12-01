# Prediction, written before any render (2026-11-30)

Instrument: Projects/Wavetable Scanner/wavetable_scanner.html (the Sketch), as committed at HEAD.
Table: index 2, "AKWF — centroid-sorted (6 frames, dull → bright)".
Opening camera: position (8, 5, 12), lookAt (0, 0, 0), fov 35. No orbit input.

From the code (l.487–506, 525–527): frame f sits at z = -2 + 4·f/5; cursor plane z = -2 + 4·pos.

Predictions:
1. Position 0 -> cursor plane z = -2.0; Position 1 -> z = +2.0.
2. Distance from camera to plane centre: pos 0 = sqrt(8²+5²+14²) = 16.88; pos 1 = sqrt(8²+5²+10²) = 13.75.
   So at Position 1 the plane is NEARER the camera.
3. On screen (projected plane centre): pos 1 lies lower and further left than pos 0
   (nearer things in this view sit lower-left), and its projected area is larger.
4. Frame 5 (bitreduced_0040, accent colour, last index) is the ridge nearest the viewer;
   frame 0 (cheeze_0003, dim fg3) is the farthest. The page's "brightest at the back" is wrong for this view.
5. The cursor line at Position 0.5 equals 0.5·frame2 + 0.5·frame3 at every vertex (by construction).

Rule for judging the render by eye, set now: I look at the two stills (pos 0, pos 1) once each and record
which one shows the translucent plane larger and lower-left. If my eye or the measurement disagrees with 1–4,
I stop and report; I do not adjust the prediction.
Seeds: none (nothing random; the render is deterministic from fixed camera and state).
