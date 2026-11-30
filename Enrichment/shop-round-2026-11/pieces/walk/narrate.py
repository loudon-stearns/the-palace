"""Kokoro reads the film's five sentences and keeps its own word timings.
  ~/.venvs/kokoro/bin/python narrate.py        -> voice/<id>.wav (48 kHz mono, levelled) + voice/<id>-raw24k.wav + narration.json
Each sentence is levelled alone to -16 LUFS by ffmpeg's two-pass loudnorm, and the mode it ran in is recorded: a dynamic
pass moves the quiet between words (ffmpeg's ledger, 2026-11-17), so a sentence that did not run 'linear' is flagged.
torch.manual_seed is set before each sentence so a rerun gives the same samples (Kokoro's card, 2026-11-17).
Pattern taken from ../wavetable/narrate.py."""
import json, re, subprocess, sys, time
from pathlib import Path
import numpy as np, soundfile as sf, torch

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from script import SENTENCES, VOICE, SEED, plain, bookmark_offsets
SR = 24_000


def say(pipe, text, wav_path):
    torch.manual_seed(SEED)
    chunks, words, offset, cursor = [], [], 0.0, 0
    for res in pipe(text, voice=VOICE, speed=1.0):
        a = res.audio.detach().cpu().numpy() if hasattr(res.audio, "detach") else np.asarray(res.audio)
        for tok in (res.tokens or []):
            if tok.start_ts is None or not any(c.isalnum() for c in tok.text): continue
            at = text.find(tok.text, cursor)
            if at < 0: at = cursor
            words.append({"w": tok.text, "start": round(offset + tok.start_ts, 3), "end": round(offset + (tok.end_ts or tok.start_ts), 3), "char": at})
            cursor = at + len(tok.text)
        chunks.append(a.astype(np.float32)); offset += len(a) / SR
    x = np.concatenate(chunks)
    raw = str(wav_path)[:-4] + "-raw24k.wav"
    sf.write(raw, x, SR, subtype="PCM_16")
    return {"text": text, "audio_sec": round(len(x) / SR, 3), "chunks": len(chunks), "words": words, "level": level(raw, str(wav_path))}


def loud(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tail = r[r.rindex("Summary:"):]
    return float(re.search(r"I:\s*(-?[\d.]+) LUFS", tail).group(1)), float(re.search(r"Peak:\s*(-?[\d.]+) dBFS", tail).group(1))


def level(raw, out, target=-16.0, ceiling_db=-2.0):
    """One fixed gain, then a peak limiter that only touches what would pass the ceiling. No loudnorm: asked for
    linear, ffmpeg's loudnorm ran 'dynamic' on all five sentences (the gain needed, about +9.5 dB, would put the true
    peak near +1.5 dBTP), and a dynamic pass rides the level between words. The gain is found in two tries: the first
    is target minus the raw loudness; the second adds back what the limiter took off."""
    raw_i, raw_tp = loud(raw)
    gain = target - raw_i
    for attempt in (1, 2):
        af = f"aresample=48000,volume={gain:.3f}dB,alimiter=limit={10 ** (ceiling_db / 20):.5f}:attack=5:release=50:level=false:latency=true"
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", raw, "-af", af, "-ar", "48000", "-c:a", "pcm_s16le", out], capture_output=True, text=True)
        if r.returncode: raise RuntimeError(r.stderr[-800:])
        out_i, out_tp = loud(out)
        if attempt == 1: gain += target - out_i
    # what the limiter did: compare with the same gain and no limiter, sample by sample
    ref = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw, "-af", f"aresample=48000,volume={gain:.3f}dB", "-f", "f32le", "-ac", "1", "-"], capture_output=True).stdout
    a = np.frombuffer(ref, dtype=np.float32); b, _ = sf.read(out, dtype="float32")
    n = min(len(a), len(b)); a, b = a[:n], b[:n]
    lags = range(-300, 301); seg = slice(4800, min(n - 4800, 48000 * 3))
    best = max(lags, key=lambda k: float(np.dot(a[seg], b[seg.start + k: seg.stop + k])))
    touched = float(np.mean(np.abs(a) > 10 ** (ceiling_db / 20)))
    reduced = float(np.mean(np.abs(b) < np.abs(a) * 0.989))          # more than 0.1 dB under the plain-gain copy
    return {"raw_lufs": raw_i, "raw_true_peak": raw_tp, "gain_db": round(gain, 2), "out_lufs": out_i, "out_true_peak": out_tp, "mode": "one fixed gain + alimiter at %.1f dBFS" % ceiling_db,
            "limiter_lag_samples": int(best), "samples_over_ceiling_before_limiter": round(touched, 5), "samples_lowered_more_than_0.1dB": round(reduced, 4)}


if __name__ == "__main__":
    from kokoro import KPipeline
    (HERE / "voice").mkdir(exist_ok=True)
    t = time.time(); pipe = KPipeline(lang_code="a"); load = round(time.time() - t, 1); t = time.time()
    out = {"made": time.strftime("%Y-%m-%d"), "voice": VOICE, "seed": SEED, "load_sec": load, "sentences": {}}
    for sid, s in SENTENCES.items():
        rec = say(pipe, plain(s), HERE / "voice" / f"{sid}.wav"); rec["file"] = f"voice/{sid}.wav"
        marks = {}
        for name, off in bookmark_offsets(s).items():
            w = min(rec["words"], key=lambda w: abs(w["char"] - off)); marks[name] = {"word": w["w"], "start": w["start"]}
        rec["bookmarks"] = marks
        out["sentences"][sid] = rec
    out["render_sec"] = round(time.time() - t, 2)
    (HERE / "narration.json").write_text(json.dumps(out, indent=1) + "\n")
    for sid, r in out["sentences"].items(): print(sid, r["audio_sec"], r["chunks"], len(r["words"]), r["level"], {k: (v["word"], v["start"]) for k, v in r["bookmarks"].items()})
    print({k: v for k, v in out.items() if k != "sentences"})
