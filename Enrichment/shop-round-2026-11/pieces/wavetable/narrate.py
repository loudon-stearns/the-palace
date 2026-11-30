"""
Kokoro reads the film's sentences and keeps its own word timings (Manim CE ledger item 14).

  ~/.venvs/kokoro/bin/python narrate.py all                      -> voice/s1.wav ... + narration.json  (route B)
  ~/.venvs/kokoro/bin/python narrate.py one <text> <wav> <json>  -> one sentence, for the manim-voiceover service (route A)

Each sentence is saved twice: Kokoro's raw 24 kHz mono (<name>-raw24k.wav), and the one the film uses: 48 kHz, brought to
-16 LUFS / -1.5 dBTP by ffmpeg's two-pass loudnorm (Kokoro's card: "I hand on a WAV loudnormed to -16 LUFS").
The voice is levelled here, alone, so the join never has to run a dynamic loudnorm over the bell and the loop:
the tones reach the file at the level sound.py computed for them.
Each word carries its start in seconds and its character offset in the spoken text, so a bookmark can be looked up.
"""
import json, re, subprocess, sys, time
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).parent
SR = 24_000
_pipe = None


def pipe():
    global _pipe
    if _pipe is None:
        from kokoro import KPipeline
        _pipe = KPipeline(lang_code="a")
    return _pipe


def say(text, voice, wav_path):
    chunks, words, offset, cursor = [], [], 0.0, 0
    for res in pipe()(text, voice=voice, speed=1.0):
        a = res.audio.detach().cpu().numpy() if hasattr(res.audio, "detach") else np.asarray(res.audio)
        for tok in (res.tokens or []):
            if tok.start_ts is None or not any(c.isalnum() for c in tok.text): continue
            at = text.find(tok.text, cursor)
            if at < 0: at = cursor
            words.append({"w": tok.text, "start": round(offset + tok.start_ts, 3),
                          "end": round(offset + (tok.end_ts or tok.start_ts), 3), "char": at})
            cursor = at + len(tok.text)
        chunks.append(a.astype(np.float32)); offset += len(a) / SR
    x = np.concatenate(chunks)
    raw = str(wav_path)[:-4] + "-raw24k.wav"
    sf.write(raw, x, SR, subtype="PCM_16")
    return {"text": text, "voice": voice, "audio_sec": round(len(x) / SR, 3), "words": words, "level": level(raw, str(wav_path))}


def level(raw, out, target=-16.0, tp=-1.5):
    """Two-pass loudnorm of one sentence, 24 kHz -> 48 kHz. Returns what ffmpeg measured and which mode it used."""
    ln = f"loudnorm=I={target}:TP={tp}:LRA=11"
    grab = lambda text: json.loads(re.findall(r"\{[^{}]*\}", text)[-1])
    p1 = grab(subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", raw, "-af", ln + ":print_format=json", "-f", "null", "-"],
                             capture_output=True, text=True).stderr)
    af = (f"{ln}:measured_I={p1['input_i']}:measured_TP={p1['input_tp']}:measured_LRA={p1['input_lra']}"
          f":measured_thresh={p1['input_thresh']}:offset={p1['target_offset']}:linear=true:print_format=json,aresample=48000")
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", raw, "-af", af, "-ar", "48000", "-c:a", "pcm_s16le", out],
                       capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    p2 = grab(r.stderr)
    return {"raw_lufs": float(p1["input_i"]), "raw_true_peak": float(p1["input_tp"]), "out_lufs": float(p2["output_i"]),
            "out_true_peak": float(p2["output_tp"]), "mode": p2["normalization_type"]}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "one":
        t = time.time(); rec = say(sys.argv[2], sys.argv[5] if len(sys.argv) > 5 else "af_heart", sys.argv[3])
        rec["kokoro_sec"] = round(time.time() - t, 2)
        Path(sys.argv[4]).write_text(json.dumps(rec, indent=1) + "\n")
    elif mode == "all":
        sys.path.insert(0, str(HERE)); from script import SENTENCES, VOICE, plain
        (HERE / "voice").mkdir(exist_ok=True)
        t = time.time(); pipe(); load = round(time.time() - t, 1); t = time.time()
        out = {"made": time.strftime("%Y-%m-%d"), "voice": VOICE, "load_sec": load, "sentences": []}
        for i, s in enumerate(SENTENCES, 1):
            rec = say(plain(s), VOICE, HERE / "voice" / f"s{i}.wav"); rec["file"] = f"voice/s{i}.wav"
            out["sentences"].append(rec)
        out["render_sec"] = round(time.time() - t, 2)
        (HERE / "narration.json").write_text(json.dumps(out, indent=1) + "\n")
        print(json.dumps({k: v for k, v in out.items() if k != "sentences"}), [(s["file"], s["audio_sec"], len(s["words"]), s["level"]) for s in out["sentences"]])
    else:
        sys.exit("usage: narrate.py all | one <text> <wav> <json> [voice]")
