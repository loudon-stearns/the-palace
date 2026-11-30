"""check.py — what a script can stand behind about the finished film, measured on the saved file.
Nothing here asks the composition (film/src/Walk.tsx) what it meant to do. Expected values come from the plan
(cues.json: which sound at which frame) and from the source sounds themselves; what is measured comes from the mp4.

  1. the file: size, rate, frames, streams
  2. the mix: every source sound is found in the film's own track, by cross-correlation near its planned place, and
     its lag is reported; a second mix is built here in numpy from the same sources and compared with Remotion's
  3. the picture moves when the sound starts: for each sound, how much the picture changes on its frame, against
     the frame before; and where the sound's onset is in the track, measured from the samples
  4. the first two seconds and the last sound
  5. no frozen picture, no dead air: the longest still run of frames, the longest quiet, and whether they overlap
  6. loudness and true peak (ebur128)
  7. Whisper (base) reads the film's track back; its words against the script
  8. each note file holds the pitches it claims (expected pitches computed here, from A4 = 440 and equal temperament)
Run: python3 check.py [film.mp4]        -> check-report.json, readback/"""
import json, re, subprocess, sys, shutil
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).parent
FILM = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "one-walk-through-the-palace.mp4"
cues = json.loads((HERE / "cues.json").read_text()); FPS = cues["fps"]; SR = 48_000
PUB = HERE / "film" / "public"
rep = {"film": FILM.name, "checked": "2026-11-29"}
run = lambda *a, **k: subprocess.run(list(a), capture_output=True, **k)

# ---- 1. the file ----
pr = json.loads(run("ffprobe", "-v", "error", "-show_entries", "stream=codec_name,codec_type,width,height,r_frame_rate,nb_frames,sample_rate,channels,duration:format=duration,size", "-of", "json", str(FILM), text=True).stdout)
v = next(s for s in pr["streams"] if s["codec_type"] == "video"); a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
rep["file"] = {"bytes": int(pr["format"]["size"]), "duration_sec": float(pr["format"]["duration"]), "video": {k: v[k] for k in ("codec_name", "width", "height", "r_frame_rate", "nb_frames")},
               "audio": {k: a[k] for k in ("codec_name", "sample_rate", "channels")}, "frames_planned": cues["frames"], "frames_match_plan": int(v["nb_frames"]) == cues["frames"]}

# ---- the film's track, decoded ----
raw = run("ffmpeg", "-v", "error", "-i", str(FILM), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-").stdout
track = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
mono = track.mean(1)

def src(file):
    y, sr = sf.read(PUB / file, dtype="float64"); assert sr == SR, file
    return np.stack([y, y], 1) if y.ndim == 1 else y

# ---- 2a. a second mix, built here ----
ref = np.zeros_like(track)
for c in cues["audio"]:
    y = src(c["file"]) * c["volume"]; j = int(round(c["frame"] / FPS * SR)); m = min(len(y), len(ref) - j); ref[j:j + m] += y[:m]
refm = ref.mean(1)
def lag_of(x, y, around, half, span):
    """lag (samples) of x inside y near sample `around`: the shift of y that best matches x[: span]"""
    seg = x[:span]; best, at = -1e18, 0
    lo = max(0, around - half); win = y[lo: around + half + span]
    c = np.correlate(win, seg, "valid"); k = int(np.argmax(c)); return lo + k - around, float(c[k] / (np.linalg.norm(seg) * np.linalg.norm(win[k:k + span]) + 1e-12))
# whole-track gain and lag between the two mixes
N = min(len(mono), len(refm)); big = np.fft.irfft(np.fft.rfft(mono[:N], 2 * N) * np.conj(np.fft.rfft(refm[:N], 2 * N)))
k = int(np.argmax(big)); lag = k if k < N else k - 2 * N
sh = np.roll(ref, lag, axis=0)[:N]
gain = float((track[:N] * sh).sum() / (sh * sh).sum()); resid = track[:N] - gain * sh
rep["mix_against_a_second_mix"] = {"lag_samples": lag, "lag_ms": round(lag / SR * 1000, 2), "gain_of_film_over_second_mix": round(gain, 4), "gain_db": round(20 * np.log10(gain), 2),
                                   "residual_db_below_signal": round(float(10 * np.log10((track[:N] ** 2).sum() / (resid ** 2).sum())), 1),
                                   "left_right_gain": [round(float((track[:N, ch] * sh[:, ch]).sum() / (sh[:, ch] ** 2).sum()), 4) for ch in (0, 1)],
                                   "note": "the second mix copies a mono voice to both sides at full level; the film's gain over it says what Remotion did, plus any fixed gain applied after"}
# the same comparison on Remotion's own track, before ffmpeg touched it (uncompressed, so the residual is Remotion's and not AAC's)
RM = HERE / "film" / "out" / "walk-remotion.mkv"
if RM.exists():
    rr = np.frombuffer(run("ffmpeg", "-v", "error", "-i", str(RM), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-").stdout, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    M = min(len(rr), len(ref)); bigr = np.fft.irfft(np.fft.rfft(rr[:M].mean(1), 2 * M) * np.conj(np.fft.rfft(refm[:M], 2 * M))); kr = int(np.argmax(bigr)); lagr = kr if kr < M else kr - 2 * M
    shr = np.roll(ref, lagr, axis=0)[:M]; gr = float((rr[:M] * shr).sum() / (shr * shr).sum()); rs = rr[:M] - gr * shr
    rep["remotion_track_against_a_second_mix"] = {"file": "film/out/walk-remotion.mkv (pcm, not kept in git)", "lag_samples": lagr, "gain": round(gr, 5), "gain_db": round(20 * np.log10(gr), 3),
        "residual_db_below_signal": round(float(10 * np.log10((rr[:M] ** 2).sum() / max((rs ** 2).sum(), 1e-20))), 1), "largest_sample_difference": float(np.abs(rs).max()),
        "left_right_gain": [round(float((rr[:M, ch] * shr[:, ch]).sum() / (shr[:, ch] ** 2).sum()), 5) for ch in (0, 1)]}
# ---- 2b. every source, found where it was planned ----
placed = []
for c in cues["audio"]:
    y = src(c["file"]).mean(1); j = int(round(c["frame"] / FPS * SR)); span = min(len(y), int(0.4 * SR))
    d, score = lag_of(y, mono, j, int(0.25 * SR), span)
    placed.append({"kind": c["kind"], "file": c["file"], "frame": c["frame"], "planned_sec": round(c["frame"] / FPS, 4), "found_lag_ms": round(d / SR * 1000, 2), "match": round(score, 3)})
rep["sources_in_the_track"] = {"count": len(placed), "worst_lag_ms": max(abs(p["found_lag_ms"]) for p in placed), "lowest_match": min(p["match"] for p in placed), "each": placed}

# ---- the picture, decoded small and grey ----
W, H = 320, 180
rawv = run("ffmpeg", "-v", "error", "-i", str(FILM), "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-").stdout
frames = np.frombuffer(rawv, dtype=np.uint8).reshape(-1, H, W).astype(np.float32)
D = np.zeros(len(frames)); D[1:] = np.abs(frames[1:] - frames[:-1]).mean((1, 2))        # how much the picture changed arriving at frame n
changed_px = np.zeros(len(frames)); changed_px[1:] = (np.abs(frames[1:] - frames[:-1]) > 12).mean((1, 2))

# ---- 3. the picture moves when the sound starts ----
def onset_ms(c):
    """where the sound's energy first rises near its planned place: first 2 ms window more than 12 dB over the 60 ms before it, searched 80 ms either side"""
    j = int(round(c["frame"] / FPS * SR)); w = int(0.002 * SR); e = lambda i: float(np.sqrt((mono[i:i + w] ** 2).mean()) + 1e-9)
    if c["kind"] == "voice":      # a voice file opens on breath; the voice is first heard at the first 5 ms window above -35 dBFS in the film's own track
        w5 = int(0.005 * SR)
        for i in range(j, j + SR, w5 // 2):
            if np.sqrt((mono[i:i + w5] ** 2).mean()) > 10 ** (-35 / 20): return round(i / SR * 1000, 1)       # absolute, in ms
        return None
    for i in range(j - int(0.08 * SR), j + int(0.08 * SR), w // 2):
        before = float(np.sqrt((mono[max(0, i - int(0.06 * SR)):i] ** 2).mean()) + 1e-6) if i > 0 else 1e-6
        if e(i) > max(before * 4, 10 ** (-55 / 20)): return round((i - j) / SR * 1000, 1)
    return None
sync = []
for c in cues["audio"]:
    F = c["frame"]
    if c["kind"] == "voice":
        # found here, not read from the plan: the frame within a second of the file's start where the picture changes most
        heard_ms = onset_ms(c); big = int(F + np.argmax(changed_px[F:F + 30])); t_big = big / FPS * 1000
        sync.append({"kind": "voice", "id": c["id"], "file_starts_frame": F, "voice_first_heard_ms": heard_ms, "biggest_picture_change_frame": big, "that_frame_starts_ms": round(t_big, 1),
                     "voice_after_picture_ms": round(heard_ms - t_big, 1), "pixels_changed_pct": round(float(changed_px[big]) * 100, 2), "frame": big, "sound_onset_ms_from_frame_start": round(heard_ms - t_big, 1)})
        continue
    sync.append({"kind": c["kind"], "frame": F, "picture_change_on_this_frame": round(float(D[F]), 3), "on_the_frame_before": round(float(D[F - 1]), 3) if F > 0 else None,
                 "pixels_changed_pct": round(float(changed_px[F]) * 100, 2), "sound_onset_ms_from_frame_start": onset_ms(c)})
rep["picture_moves_with_sound"] = {
    "every_sound_frame_has_a_change": all(s["pixels_changed_pct"] > 0.02 for s in sync if s["frame"] > 0),
    "smallest_change_pct_of_pixels": min(s["pixels_changed_pct"] for s in sync if s["frame"] > 0),
    "sound_onsets_ms_from_frame_start": {"min": min(s["sound_onset_ms_from_frame_start"] for s in sync if s["sound_onset_ms_from_frame_start"] is not None),
                                         "max": max(s["sound_onset_ms_from_frame_start"] for s in sync if s["sound_onset_ms_from_frame_start"] is not None),
                                         "not_found": sum(1 for s in sync if s["sound_onset_ms_from_frame_start"] is None)},
    "one_frame_is_ms": round(1000 / FPS, 1), "each": sync,
    "note": "a change on the frame is necessary, not sufficient: a script sees that pixels changed on that frame, not that the right thing changed. Not watched as motion."}

# ---- 4. the first two seconds, and the last sound ----
env = np.sqrt(np.convolve(mono ** 2, np.ones(480) / 480, "same")); loud = np.where(env > 10 ** (-50 / 20))[0]
rep["first_two_seconds"] = {"frame_0_lit_pixels_pct": round(float((frames[0] > 40).mean()) * 100, 2), "first_sound_sec": round(float(loud[0] / SR), 3),
                            "picture_changes_in_first_60_frames": int((changed_px[1:61] > 0.0002).sum()), "sounds_starting_before_2s": sum(1 for c in cues["audio"] if c["frame"] < 60)}
rep["last_sound"] = {"last_above_minus50_dbfs_sec": round(float(loud[-1] / SR), 3), "film_ends_sec": round(len(mono) / SR, 3), "last_planned_sound": cues["audio"][-1]["file"],
                     "last_planned_sound_sec": cues["audio"][-1]["sec"], "level_at_the_last_half_second_dbfs": round(float(20 * np.log10(np.sqrt((mono[-SR // 2:] ** 2).mean()) + 1e-9)), 1)}

# ---- 4b. what the screen says while the song plays again: tesseract reads the band of words on the frame of each reprise note ----
def band_text(frame):
    png = HERE / "readback" / f"band-{frame}.png"; (HERE / "readback").mkdir(exist_ok=True)
    run("ffmpeg", "-v", "error", "-y", "-ss", f"{(frame + 0.5) / FPS:.4f}", "-i", str(FILM), "-frames:v", "1", "-vf", "crop=iw:ih*0.165:0:ih*0.772,negate", str(png))
    out = run("tesseract", str(png), "-", "--psm", "6", text=True).stdout; png.unlink()
    return " / ".join(l.strip() for l in out.splitlines() if l.strip())
if shutil.which("tesseract"):
    last_note = cues["reprise"][3]
    # the first frame after the last note where the band of words changes, found from the pixels (rows 139 to 168 of 180)
    band = frames[:, 139:168, :]; bd = np.abs(band[1:] - band[:-1]).mean((1, 2)); after = np.where(bd[last_note:] > 1.0)[0]
    cut = int(last_note + after[0] + 1) if len(after) else None
    rep["words_on_screen_during_the_song"] = {"at_each_reprise_note": [{"frame": f_, "sec": round(f_ / FPS, 3), "read": band_text(f_)} for f_ in cues["reprise"]],
        "band_next_changes_at_frame": cut, "that_is_sec_after_the_last_note_starts": round((cut - last_note) / FPS, 2) if cut else None, "read_after_the_change": band_text(cut + 2) if cut else None,
        "read_by": "tesseract, from the saved film; the change of the band is found from pixels, not from the plan"}

# ---- 5. frozen picture, dead air ----
still = changed_px < 0.0002
runs, s0 = [], None
for i, st in enumerate(still):
    if st and s0 is None: s0 = i
    if not st and s0 is not None: runs.append((s0, i)); s0 = None
if s0 is not None: runs.append((s0, len(still)))
runs.sort(key=lambda r: r[0] - r[1])
quiet = env < 10 ** (-45 / 20); qruns, s0 = [], None
for i in range(0, len(quiet), 480):
    q = bool(quiet[i:i + 480].all())
    if q and s0 is None: s0 = i
    if not q and s0 is not None: qruns.append((s0, i)); s0 = None
if s0 is not None: qruns.append((s0, len(quiet)))
qruns.sort(key=lambda r: r[0] - r[1])
def moving_share(a_s, b_s): fa, fb = int(a_s * FPS), int(b_s * FPS) + 1; return round(float((~still[fa:fb]).mean()), 2)
def sound_share(fa, fb): return round(float((~quiet[int(fa / FPS * SR): int(fb / FPS * SR)]).mean()), 2)
rep["frozen_or_dead"] = {
    "longest_still_runs": [{"from_frame": a_, "to_frame": b_, "sec": round((b_ - a_) / FPS, 2), "share_of_it_with_sound": sound_share(a_, b_)} for a_, b_ in runs[:5]],
    "longest_quiet_runs_under_minus45_dbfs": [{"from_sec": round(a_ / SR, 2), "to_sec": round(b_ / SR, 2), "sec": round((b_ - a_) / SR, 2), "share_of_frames_moving": moving_share(a_ / SR, b_ / SR)} for a_, b_ in qruns[:5]],
    "longest_run_with_neither_sec": round(max([0] + [len(list(g)) for k_, g in __import__("itertools").groupby([bool(still[i] and quiet[min(len(quiet) - 1, int(i / FPS * SR)): int((i + 1) / FPS * SR)].all()) for i in range(len(still))]) if k_]) / FPS, 2),
    "frames_with_neither_sound_nor_motion": int(sum(1 for i in range(len(still)) if still[i] and quiet[min(len(quiet) - 1, int(i / FPS * SR)): int((i + 1) / FPS * SR)].all())),
    "still_means": "fewer than 0.02% of pixels changed by more than 12 of 255, at 320x180"}

# ---- 6. loudness ----
r = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(FILM), "-af", "ebur128=peak=true", "-f", "null", "-", text=True).stderr; tail = r[r.rindex("Summary:"):]
rep["loudness"] = {"integrated_lufs": float(re.search(r"I:\s*(-?[\d.]+) LUFS", tail).group(1)), "lra": float(re.search(r"LRA:\s*(-?[\d.]+) LU", tail).group(1)),
                   "true_peak_dbfs": float(re.search(r"Peak:\s*(-?[\d.]+) dBFS", tail).group(1))}

# ---- 7. Whisper reads it back ----
rb = HERE / "readback"; rb.mkdir(exist_ok=True); wav = rb / "track.wav"; sf.write(wav, track, SR, subtype="PCM_16")
if shutil.which("whisper"):
    w = run("whisper", str(wav), "--model", "base", "--language", "en", "--word_timestamps", "True", "--output_format", "json", "--output_dir", str(rb), "--fp16", "False", text=True)
    heard = json.loads((rb / "track.json").read_text())
    norm = lambda s: re.findall(r"[a-z']+", s.lower().replace("90", "ninety"))
    said = [w for c in cues["audio"] if c["kind"] == "voice" for w in norm(c["text"])]; got = norm(heard["text"])
    import difflib
    sm = difflib.SequenceMatcher(a=said, b=got); diffs = [{"script": " ".join(said[i1:i2]), "whisper": " ".join(got[j1:j2])} for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal"]
    # where Whisper puts the first word of each sentence, against the plan
    words = [x for s in heard["segments"] for x in s.get("words", [])]
    starts = []
    pos = 0
    for c in [c for c in cues["audio"] if c["kind"] == "voice"]:
        first = norm(c["text"])[0]
        hit = next((x for x in words[pos:] if norm(x["word"]) and norm(x["word"])[0] == first and x["start"] >= c["sec"] - 0.5), None)
        if hit: pos = words.index(hit) + 1
        starts.append({"sentence": c["id"], "planned_sec": c["sec"], "whisper_first_word_sec": hit["start"] if hit else None})
    rep["whisper"] = {"model": "base", "text": heard["text"].strip(), "script_words": len(said), "whisper_words": len(got), "ratio": round(sm.ratio(), 4), "differences": diffs, "sentence_starts": starts,
                      "note": "Whisper's word times include Kokoro's own lead-in breath, so its first word sits a few tenths after the file starts"}
else:
    rep["whisper"] = {"error": "whisper not on the path"}

# ---- 8. the notes hold their pitches ----
A4 = 440.0; semi = lambda n: A4 * 2 ** (n / 12)
CLAIM = {"mirrors": [semi(0)], "connects-to": [semi(3)], "couples-with": [semi(7), semi(10)], "deepens": [semi(-12)]}     # the pitch each note is left ringing on
pitches = {}
for name, fs in CLAIM.items():
    y = src(f"audio/note-{name}.wav").mean(1); a0, b0 = int(0.6 * SR), int(1.3 * SR); seg = y[a0:b0] * np.hanning(b0 - a0)
    S = np.abs(np.fft.rfft(seg, 1 << 20)); fr = np.fft.rfftfreq(1 << 20, 1 / SR); out = []
    for e in fs:
        m = (fr > e * 0.97) & (fr < e * 1.03); pk = float(fr[m][np.argmax(S[m])]); out.append({"claimed_hz": round(e, 2), "found_hz": round(pk, 2), "cents_off": round(1200 * np.log2(pk / e), 1)})
    pitches[name] = out
rep["note_pitches"] = pitches

(HERE / "check-report.json").write_text(json.dumps(rep, indent=1) + "\n")
brief = {k: rep.get(k) for k in ("file", "words_on_screen_during_the_song", "remotion_track_against_a_second_mix", "mix_against_a_second_mix", "first_two_seconds", "last_sound", "frozen_or_dead", "loudness", "note_pitches")}
brief["sources"] = {k: rep["sources_in_the_track"][k] for k in ("count", "worst_lag_ms", "lowest_match")}
brief["sync"] = {k: rep["picture_moves_with_sound"][k] for k in ("every_sound_frame_has_a_change", "smallest_change_pct_of_pixels", "sound_onsets_ms_from_frame_start")}
brief["whisper"] = {k: rep["whisper"].get(k) for k in ("text", "ratio", "differences", "sentence_starts")}
print(json.dumps(brief, indent=1))
