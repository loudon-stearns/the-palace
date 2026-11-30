"""
The checks a script can make on the two finished files.   python3 check.py   (ffmpeg, ffprobe and whisper on the path)

  1. the file: size, frames, rate, length; loudness and true peak, measured on the saved file
  2. sync: where each voice sentence and each tone really sits in the final audio (cross-correlation against the
     source WAVs), against the time the scene logged for it
  3. the two routes against each other: lag and level difference between the two final tracks
  4. Whisper (base) reads each final track back; its words are compared with the script, word for word
  5. stills, at the size the film is shown, for an eye
Needs numpy and scipy: run it with the pipx Manim Python. Writes check-report.json, readback/, stills/.
Nothing here can say how it sounds. Nobody has heard these files.
"""
import difflib, json, re, subprocess, sys, time
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, resample_poly

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); from script import SENTENCES, plain
SR = 48_000
rep = {"made": time.strftime("%Y-%m-%d"), "heard_by": None, "routes": {}}


def sh(*a): return subprocess.run(list(a), capture_output=True, text=True)

def decode(path, sr=SR):
    tmp = HERE / "_decoded.wav"
    sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path), "-ac", "1", "-ar", str(sr), "-c:a", "pcm_s16le", str(tmp))
    r, x = wavfile.read(tmp); tmp.unlink(); return x.astype(np.float64) / 32768

def load(path):
    r, x = wavfile.read(path); x = x.astype(np.float64) / 32768
    return resample_poly(x, SR // r, 1) if r != SR else x

def find(track, clip, near, span=0.5):
    """Start time of `clip` in `track`, searched within +-span s of `near`, by cross-correlation."""
    a = max(0, int((near - span) * SR)); b = min(len(track), int((near + span) * SR) + len(clip))
    seg = track[a:b]; c = fftconvolve(seg, clip[::-1], mode="valid")
    k = int(np.argmax(np.abs(c))); return (a + k) / SR

def words(s): return re.findall(r"[a-z0-9']+", s.lower())

script_words = words(" ".join(plain(s) for s in SENTENCES))
tracks = {}
(HERE / "readback").mkdir(exist_ok=True); (HERE / "stills").mkdir(exist_ok=True)
for route in ("cue", "vo"):
    f = HERE / f"wavetable-bell-{route}.mp4"
    if not f.exists(): continue
    R = {"file": f.name, "join": json.loads((HERE / f"join-{route}.json").read_text())}
    cues = json.loads((HERE / f"cues-{route}.json").read_text())
    x = decode(f); tracks[route] = x
    sync = []
    for ev in cues["events"]:
        src = Path(ev["file"]); src = src if src.is_absolute() else HERE / src
        got = find(x, load(src), ev["t"])
        sync.append({"what": ev["kind"] + (f" {ev['i']}" if "i" in ev else " " + Path(ev["file"]).stem), "logged_sec": ev["t"],
                     "found_sec": round(got, 4), "late_ms": round(1000 * (got - ev["t"]), 1)})
    R["sync"] = sync; R["worst_late_ms"] = max(abs(s["late_ms"]) for s in sync)
    # the picture itself: the frame where the scope first lights (the bell) and where the spectrum first moves (the snap),
    # against the times the scene logged. This catches a clock that has drifted from the frames.
    fps = eval(R["join"]["streams"][0]["r_frame_rate"]); w, h = 320, 180
    rawv = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(f), "-vf", f"scale={w}:{h}", "-pix_fmt", "gray",
                           "-f", "rawvideo", "-"], capture_output=True).stdout
    fr = np.frombuffer(rawv, dtype=np.uint8).reshape(-1, h, w).astype(np.int16)
    top, low = fr[:, 20:70, :], fr[:, 85:150, :]
    bell_frame = int(np.argmax(np.abs(top - top[0]).max(axis=(1, 2)) > 14))
    snap_t = next(e["bookmarks"]["snap"] for e in cues["events"] if "snap" in e.get("bookmarks", {}))
    ref = int((snap_t - 1.0) * fps); d = np.abs(low[ref:] - low[ref]).max(axis=(1, 2))
    snap_frame = ref + int(np.argmax(d > 14))
    bell_t = next(e["t"] for e in cues["events"] if e["file"].endswith("bell.wav"))
    R["picture"] = {"frames": int(len(fr)), "fps": fps, "frames_sec": round(len(fr) / fps, 4), "scene_clock_sec": cues["total_sec"],
                    "bell_first_frame_sec": round(bell_frame / fps, 4), "bell_logged_sec": bell_t,
                    "snap_first_changed_frame_sec": round(snap_frame / fps, 4), "snap_logged_sec": snap_t,
                    "snap_picture_minus_logged_ms": round(1000 * (snap_frame / fps - snap_t), 1)}
    del fr, top, low
    # Whisper
    wav = HERE / "readback" / f"{route}.wav"
    sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(f), "-ac", "1", "-ar", "16000", str(wav))
    t = time.time()
    w = sh("whisper", str(wav), "--model", "base", "--language", "en", "--word_timestamps", "True", "--output_format", "json",
           "--output_dir", str(HERE / "readback"), "--fp16", "False")
    R["whisper_sec"] = round(time.time() - t, 1)
    heard = json.loads((HERE / "readback" / f"{route}.json").read_text())
    hw = words(heard["text"])
    sm = difflib.SequenceMatcher(a=script_words, b=hw, autojunk=False)
    diffs = [{"op": op, "script": " ".join(script_words[i1:i2]), "whisper": " ".join(hw[j1:j2])} for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    R["whisper"] = {"model": "base", "text": heard["text"].strip(), "script_words": len(script_words), "heard_words": len(hw), "mismatches": diffs}
    # word timing: Whisper's start of the first word of each sentence against the logged sentence start
    allw = [dict(word=re.sub(r"[^a-z0-9']", "", q["word"].lower()), start=q["start"]) for s in heard["segments"] for q in s.get("words", [])]
    R["whisper_sentence_starts"] = []
    for ev in [e for e in cues["events"] if e["kind"] == "voice"]:
        first = words(plain(SENTENCES[ev["i"] - 1]))[0]
        cand = [q["start"] for q in allw if q["word"] == first and abs(q["start"] - ev["t"]) < 1.5]
        R["whisper_sentence_starts"].append({"sentence": ev["i"], "logged_start": ev["t"], "whisper_first_word": first, "whisper_start": cand[0] if cand else None})
    wav.unlink()
    for t_ in (1.5, 6.5, 9.8, 11.5, 13.5, 18.2, 24.0, 32.5):
        sh("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(t_), "-i", str(f), "-frames:v", "1", str(HERE / "stills" / f"{route}-{t_:04.1f}s.png"))
    rep["routes"][route] = R

if len(tracks) == 2:
    # Kokoro does not give the same samples twice, and pydub places a sound on whole milliseconds, so the two tracks are
    # compared as loudness over time (100 ms windows), not sample against sample.
    a, b = tracks["cue"], tracks["vo"]; n = min(len(a), len(b)) // 4800 * 4800
    ea = 10 * np.log10((a[:n].reshape(-1, 4800) ** 2).mean(1) + 1e-12); eb = 10 * np.log10((b[:n].reshape(-1, 4800) ** 2).mean(1) + 1e-12)
    both = (ea > -50) & (eb > -50); diff = np.abs(ea - eb)[both]
    rep["cue_against_vo"] = {"windows_100ms_compared": int(both.sum()), "windows_sounding_in_only_one": int(((ea > -50) ^ (eb > -50)).sum()),
                             "level_difference_db_median": round(float(np.median(diff)), 2), "level_difference_db_max": round(float(diff.max()), 2),
                             "frames": {r: rep["routes"][r]["join"]["streams"][0]["nb_frames"] for r in tracks},
                             "event_times_sec": {r: [e["t"] for e in json.loads((HERE / f"cues-{r}.json").read_text())["events"]] for r in tracks}}
(HERE / "check-report.json").write_text(json.dumps(rep, indent=2) + "\n")
print(json.dumps(rep, indent=1))
