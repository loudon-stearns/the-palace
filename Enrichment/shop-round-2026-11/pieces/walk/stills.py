"""Stills from the saved film at four moments, each at 1280 wide and at 640 wide (the size of a page embed), for an eye to check.
Run: python3 stills.py        -> stills/film-*.png"""
import json, subprocess
from pathlib import Path
HERE = Path(__file__).parent; FILM = HERE / "one-walk-through-the-palace.mp4"; cues = json.loads((HERE / "cues.json").read_text()); FPS = cues["fps"]
c = cues["crossings"]; ev = {p["what"]: p["frame"] for p in cues["picture"]}
MOMENTS = {"hook": cues["hook"][2] + 3, "walk": c[1] + cues["step_at"][1] + 4, "turned-up": ev["reading"] + 20, "end": cues["reprise"][3] + 45}
for name, frame in MOMENTS.items():
    for w in (1280, 640):
        out = HERE / "stills" / f"film-{name}-{w}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{frame / FPS:.4f}", "-i", str(FILM), "-frames:v", "1", "-vf", f"scale={w}:-2:flags=lanczos", str(out)], check=True)
        print(name, "frame", frame, w, out.name)
