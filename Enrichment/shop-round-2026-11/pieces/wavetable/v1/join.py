"""
ffmpeg joins picture and sound into one file at the house loudness.   python3 join.py cue | vo

  cue: Manim's silent render + soundtrack-cue.wav (sound.py mixed it from the cue sheet)
  vo:  Manim's render from the manim-voiceover route + the PCM mix Manim itself left beside it (Film.wav),
       so both routes get exactly one AAC encode.
The voice was already levelled to -16 LUFS sentence by sentence (narrate.py). Here the whole track is measured and given
ONE fixed gain toward -16 LUFS, as far as -1.5 dBTP allows: no dynamic loudnorm ever touches the bell or the loop.
(A first version ran two-pass loudnorm on the whole track; it fell to "dynamic" mode, which would have ridden the bell's decay.)
Video stream-copied; track padded to the picture's length; 48 kHz mono AAC.
Writes wavetable-bell-<route>.mp4 and join-<route>.json. Stdlib only.
"""
import json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).parent
route = sys.argv[1]
TIER = sys.argv[2] if len(sys.argv) > 2 else "720p30"
if route == "cue":
    video = HERE / f"_manim_media/videos/film/{TIER}/Film.mp4"; audio = HERE / "soundtrack-cue.wav"
else:
    video = HERE / f"_manim_media_vo/videos/film/{TIER}/Film.mp4"; audio = video.with_suffix(".wav")
out = HERE / f"wavetable-bell-{route}.mp4"


def run(args):
    return subprocess.run(args, capture_output=True, text=True)

def last_json(text):
    return json.loads(re.findall(r"\{[^{}]*\}", text)[-1])

dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]).stdout)
pre = f"apad,atrim=0:{dur},aresample=48000"
t0 = time.time()
p1 = last_json(run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(audio), "-af", f"{pre},loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr)
t1 = time.time()
# one fixed gain for the whole track, never a dynamic one: as much of the way to -16 LUFS as -1.5 dBTP allows
want = -16.0 - float(p1["input_i"]); room = -1.5 - float(p1["input_tp"]); gain = round(min(want, room), 2)
r = run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", str(video), "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "copy", "-af", f"{pre},volume={gain}dB", "-ar", "48000", "-ac", "1", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", str(out)])
if r.returncode: sys.exit(r.stderr[-2000:])
t2 = time.time()
eb = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(out), "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
summary = eb[eb.rfind("Summary:"):]
I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1)); TP = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", summary).group(1))
LRA = float(re.search(r"LRA:\s+(-?[\d.]+) LU", summary).group(1))
streams = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels,duration,bit_rate",
                          "-of", "json", str(out)]).stdout)["streams"]
rep = {"route": route, "made": time.strftime("%Y-%m-%d"), "video_in": str(video.relative_to(HERE)), "audio_in": str(audio.relative_to(HERE)),
       "out": out.name, "bytes": out.stat().st_size, "pass1_sec": round(t1 - t0, 2), "pass2_and_mux_sec": round(t2 - t1, 2),
       "in_lufs": float(p1["input_i"]), "in_true_peak": float(p1["input_tp"]), "gain_db_applied": gain, "gain_db_wanted": round(want, 2), "gain": "one fixed gain, no dynamics",
       "final_file_lufs": I, "final_file_true_peak_dbfs": TP, "final_file_lra": LRA, "streams": streams}
rep["status"] = "ok" if abs(I + 16) <= 0.5 and TP <= -1.0 else "spec_miss"
(HERE / f"join-{route}.json").write_text(json.dumps(rep, indent=2) + "\n"); print(json.dumps(rep, indent=1))
