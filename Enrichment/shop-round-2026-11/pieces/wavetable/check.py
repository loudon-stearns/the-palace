"""
The checks a script can make on the finished film.   <pipx manim python> check.py   (ffmpeg, ffprobe, whisper on the path)

  1. the file: frames, rate, length; loudness and true peak measured on the saved file
  2. sound against the cue sheet: each voice line and each tone is found in the final track by cross-correlation
  3. picture against the cue sheet: for every tone, the first frame on which the picture changes, against the logged time
     (the scope for the bell; the spectrum for the rest). This is the "bars move when the sound changes" check.
  4. the one-change claim: bell and moved are compared as built (level over time, strike, per-partial envelopes)
  5. Whisper (base) reads the final track back; its words are compared with the script, word for word
  6. stills at full size and at 640 px wide, for an eye
Writes check-report.json, readback/, stills/. Nothing here can say how it sounds. Nobody has heard this file.
"""
import difflib, json, re, subprocess, sys, time
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, resample_poly

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); from script import SENTENCES, plain
SR = 48_000
f = HERE / "can-a-loop-hold-a-bell.mp4"
rep = {"made": time.strftime("%Y-%m-%d"), "file": f.name, "heard_by": None, "join": json.loads((HERE / "join.json").read_text())}
cues = json.loads((HERE / "cues.json").read_text())

def sh(*a): return subprocess.run(list(a), capture_output=True, text=True)
def load(path):
    r, x = wavfile.read(path); x = x.astype(np.float64) / 32768
    return resample_poly(x, SR // r, 1) if r != SR else x
def words(s): return re.findall(r"[a-z0-9']+", s.lower())

tmp = HERE / "_decoded.wav"
sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(f), "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s16le", str(tmp))
x = load(tmp); tmp.unlink()

# 2. sound against the cue sheet
sync = []
for ev in cues["events"]:
    clip = load(HERE / ev["file"]); clip = clip[:max(0, len(x) - int(ev["t"] * SR))] if int(ev["t"] * SR) + len(clip) > len(x) else clip
    a = max(0, int((ev["t"] - 0.5) * SR)); seg = x[a:int((ev["t"] + 0.5) * SR) + len(clip)]
    c = fftconvolve(seg, clip[::-1], mode="valid"); got = (a + int(np.argmax(np.abs(c)))) / SR
    sync.append({"what": ev["file"], "logged_sec": ev["t"], "found_sec": round(got, 4), "late_ms": round(1000 * (got - ev["t"]), 1)})
rep["sound_against_cues"] = sync; rep["sound_worst_ms"] = max(abs(s["late_ms"]) for s in sync)

# 3. picture against the cue sheet
fps = eval(rep["join"]["streams"][0]["r_frame_rate"]); w, h = 320, 180
rawv = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(f), "-vf", f"scale={w}:{h}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(rawv, dtype=np.uint8).reshape(-1, h, w).astype(np.int16)
top, low = fr[:, 18:64, :], fr[:, 72:135, :]                 # the scope; the spectrum above its baseline labels
pic = []
for ev in [e for e in cues["events"] if e["kind"] == "tone"]:
    region = top if ev["file"] == "bell.wav" else low
    ref = max(0, int(round((ev["t"] - 0.2) * fps)))
    d = np.abs(region[ref:ref + int(1.2 * fps)] - region[ref]).max(axis=(1, 2))
    k = ref + int(np.argmax(d > 14)) if (d > 14).any() else None
    pic.append({"tone": ev["file"], "logged_sec": ev["t"], "picture_first_changes_sec": None if k is None else round(k / fps, 4),
                "picture_minus_sound_ms": None if k is None else round(1000 * (k / fps - ev["t"]), 1)})
rep["picture_against_cues"] = pic
rep["picture"] = {"frames": int(len(fr)), "fps": fps, "frames_sec": round(len(fr) / fps, 4), "scene_clock_sec": cues["total_sec"]}
# seconds with neither a tone nor a voice line sounding, and the longest stretch with a voice but no tone
T = np.arange(0, cues["total_sec"], 0.05); tone_on = np.zeros(len(T), bool); voice_on = np.zeros(len(T), bool)
for ev in cues["events"]:
    dur = len(load(HERE / ev["file"])) / SR; m = (T >= ev["t"]) & (T < ev["t"] + dur)
    if ev["kind"] == "tone": tone_on |= m
    else: voice_on |= m
def longest(mask):
    best = run = 0
    for v in mask: run = run + 1 if v else 0; best = max(best, run)
    return round(best * 0.05, 2)
rep["coverage"] = {"seconds_with_a_tone_file_playing": round(float(tone_on.sum() * 0.05), 1), "seconds_with_voice": round(float(voice_on.sum() * 0.05), 1),
                   "seconds_with_neither": round(float((~tone_on & ~voice_on).sum() * 0.05), 1),
                   "longest_stretch_voice_without_tone_sec": longest(voice_on & ~tone_on), "longest_stretch_of_nothing_sec": longest(~tone_on & ~voice_on),
                   "note": "a tone file 'playing' includes the bell's quiet tail and the loop held under the voice"}
del fr, top, low

# 4. the one-change claim, on the saved files
a, b = load(HERE / "ab-bell.wav"), load(HERE / "ab-moved.wav"); n = len(a) // 2400 * 2400
ea = 10 * np.log10((a[:n].reshape(-1, 2400) ** 2).mean(1) + 1e-12); eb = 10 * np.log10((b[:n].reshape(-1, 2400) ** 2).mean(1) + 1e-12)
def partial_levels(sig, freqs, t0=0.3, t1=1.3):
    seg = sig[int(t0 * SR):int(t1 * SR)]; tt = np.arange(len(seg)) / SR; wv = np.hanning(len(seg))
    return [float(20 * np.log10(2 * abs((seg * wv * np.exp(-2j * np.pi * fq * tt)).sum()) / wv.sum() + 1e-12)) for fq in freqs]
num = json.loads((HERE / "numbers.json").read_text())
la = partial_levels(a, [p["hz"] for p in num["partials"]]); lb = partial_levels(b, [p["moved_hz"] for p in num["partials"]])
rep["bell_against_moved"] = {"length_samples": [len(a), len(b)], "peak": [round(float(abs(a).max()), 4), round(float(abs(b).max()), 4)],
    "rms_db": [round(float(10 * np.log10((a ** 2).mean())), 2), round(float(10 * np.log10((b ** 2).mean())), 2)],
    "level_over_time_50ms_windows_max_difference_db": round(float(np.abs(ea - eb).max()), 2),
    "level_over_time_median_difference_db": round(float(np.median(np.abs(ea - eb))), 2),
    "first_2ms_max_abs_difference": round(float(np.abs(a[:96] - b[:96]).max()), 4),
    "each_partial_level_db_bell": [round(v, 2) for v in la], "each_partial_level_db_moved": [round(v, 2) for v in lb],
    "each_partial_level_difference_db_max": round(float(np.abs(np.array(la) - np.array(lb)).max()), 2),
    "note": "the first 2 ms differ in waveform because four frequencies differ; strike noise, levels and decays are the same arrays"}

# 5. Whisper
(HERE / "readback").mkdir(exist_ok=True); wav = HERE / "readback" / "final.wav"
sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(f), "-ac", "1", "-ar", "16000", str(wav))
t = time.time()
sh("whisper", str(wav), "--model", "base", "--language", "en", "--word_timestamps", "True", "--output_format", "json", "--output_dir", str(HERE / "readback"), "--fp16", "False")
heard = json.loads((HERE / "readback" / "final.json").read_text()); wav.unlink()
sw = words(" ".join(plain(s) for s in SENTENCES)); hw = words(heard["text"])
sm = difflib.SequenceMatcher(a=sw, b=hw, autojunk=False)
rep["whisper"] = {"model": "base", "sec": round(time.time() - t, 1), "text": heard["text"].strip(), "script_words": len(sw), "heard_words": len(hw),
                  "mismatches": [{"op": op, "script": " ".join(sw[i1:i2]), "whisper": " ".join(hw[j1:j2])} for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]}

# 6. stills
(HERE / "stills").mkdir(exist_ok=True)
for t_ in (2.0, 6.5, 9.8, 11.5, 17.5, 23.0, 25.0, 26.6, 28.6, 36.0, 41.5, 44.2):
    sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t_), "-i", str(f), "-frames:v", "1", str(HERE / "stills" / f"{t_:04.1f}s.png"))
    sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t_), "-i", str(f), "-frames:v", "1", "-vf", "scale=640:-1", str(HERE / "stills" / f"{t_:04.1f}s-640.png"))
(HERE / "check-report.json").write_text(json.dumps(rep, indent=2) + "\n")
print(json.dumps(rep, indent=1))
