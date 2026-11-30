"""ffmpeg finishes the file Remotion rendered: one fixed gain on the sound to bring the whole film to -16 LUFS, the
picture copied untouched, the sound encoded to AAC once. No loudnorm: a dynamic pass would ride the level between the
voice and the notes. The gain is the target minus what ebur128 measures on Remotion's own (uncompressed) track.
Run: python3 join.py        film/out/walk-remotion.mkv -> one-walk-through-the-palace.mp4, join.json"""
import json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; SRC = HERE / "film" / "out" / "walk-remotion.mkv"; OUT = HERE / "one-walk-through-the-palace.mp4"; TARGET = -16.0; CEILING = -1.0
def loud(p):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; t = r[r.rindex("Summary:"):]
    return float(re.search(r"I:\s*(-?[\d.]+) LUFS", t).group(1)), float(re.search(r"Peak:\s*(-?[\d.]+) dBFS", t).group(1))
i0, tp0 = loud(SRC); gain = round(TARGET - i0, 2)
if tp0 + gain > CEILING: gain = round(CEILING - tp0, 2)          # the ceiling wins over the target, and the report says so
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", str(SRC), "-c:v", "copy", "-af", f"volume={gain}dB", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(OUT)], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-1200:])
i1, tp1 = loud(OUT)
rec = {"from": "film/out/walk-remotion.mkv", "to": OUT.name, "remotion_track": {"integrated_lufs": i0, "true_peak_dbfs": tp0}, "fixed_gain_db": gain,
       "ceiling_held_the_gain_back": tp0 + (TARGET - i0) > CEILING, "final": {"integrated_lufs": i1, "true_peak_dbfs": tp1}, "video": "stream copy", "audio": "aac 192k, encoded once"}
(HERE / "join.json").write_text(json.dumps(rec, indent=1) + "\n"); print(json.dumps(rec))
