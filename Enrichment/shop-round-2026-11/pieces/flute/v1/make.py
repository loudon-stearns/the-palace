#!/usr/bin/env python3
"""make.py - the flute piece's own hand. One function per bench job.

  python3 make.py borrow    copy the steward's finished flute (read-only there) into library/
  python3 make.py samples   Sound from Code + ffmpeg: one small mp3 per take for the browser,
                            tuning baked in, tail faded; then decode each and measure it
  python3 make.py piece     write face/one-flute.html from piece.template.html, the Drafting
                            Table tokens, and the steward's own per-key data

Run from this folder (the bench does). The palace root is SHOP_PALACE, or four folders up.
Nothing here writes outside this folder.
"""
import hashlib, json, os, re, shutil, subprocess, sys, wave
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

HERE = Path(__file__).resolve().parent
PALACE = Path(os.environ.get("SHOP_PALACE") or HERE.parents[3])
PROBE = PALACE / "Projects/Generative Sample Libraries/ai-source-probe/instruments"
SRC = PROBE / "finished/flute_r1"            # the current finished build: finishing pass + redo round 1
PICKS = PROBE / "redo/r1/flute"              # where each take came from, and each key's pitch check
LIB = HERE / "library"
FACE = HERE / "face"
WEB = FACE / "flute-samples"
NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
SR = 32000


def note_name(m):
    return f"{NAMES[m % 12]}{m // 12 - 1}"


def web_name(m):                                  # no '#': it would cut a URL in two
    return note_name(m).replace("#", "s")


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- borrow
def borrow():
    """Copy, never move. The steward's folder is not touched."""
    (LIB / "samples").mkdir(parents=True, exist_ok=True)
    (LIB / "data").mkdir(parents=True, exist_ok=True)
    copied = {}

    def cp(src, dst):
        shutil.copy2(src, dst)
        assert sha(src) == sha(dst)
        copied[str(dst.relative_to(HERE))] = {"from": str(src.relative_to(PALACE)), "sha256": sha(dst)}

    cp(SRC / "MusicGen Flute.sfz", LIB / "MusicGen Flute.sfz")
    for w in sorted((SRC / "samples").glob("*.wav")):
        cp(w, LIB / "samples" / w.name)
    for f in ["finishing.json", "redo.json", "README.md"]:
        cp(SRC / f, LIB / "data" / f)
    for f in ["picks.json", "keycheck.json"]:
        cp(PICKS / f, LIB / "data" / f)
    (HERE / "borrowed.json").write_text(json.dumps({
        "what": "the steward's finished flute, copied unchanged",
        "build": "finished/flute_r1 (finishing pass + redo round 1, gsl-steward-081/082/084)",
        "files": copied}, indent=1) + "\n")
    print(f"borrowed {len(copied)} files into library/")


# ---------------------------------------------------------------- the SFZ, read
def read_sfz():
    txt = (LIB / "MusicGen Flute.sfz").read_text()
    regions = []
    for line in txt.splitlines():
        if not line.startswith("<region>"):
            continue
        kv = dict(re.findall(r"(\w+)=(\S+)", line))
        regions.append({"sample": kv["sample"], "lokey": int(kv["lokey"]), "hikey": int(kv["hikey"]),
                        "root": int(kv["pitch_keycenter"]), "tune": int(kv.get("tune", 0)),
                        "loop_start": int(kv["loop_start"]), "loop_end": int(kv["loop_end"])})
    glob = dict(re.findall(r"(\w+)=(\S+)", txt.split("<global>")[1].split("<group>")[0]))
    return regions, glob


def read_wav(p):
    with wave.open(str(p)) as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2, p
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    return x, sr


def write_wav(p, x, sr):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767.0).round().astype("<i2").tobytes())


def spectrum(x, sr):
    n = len(x)
    S = np.abs(np.fft.rfft((x - x.mean()) * np.hanning(n), 4 * n))
    return S, np.fft.rfftfreq(4 * n, 1 / sr)


def peak_near(S, fr, f, cents=60):
    """The tallest spectral peak within `cents` of f: (Hz, dB)."""
    m = np.where((fr > f * 2 ** (-cents / 1200)) & (fr < f * 2 ** (cents / 1200)))[0]
    i = m[np.argmax(S[m])]
    a, b, c = np.log(S[i - 1] + 1e-20), np.log(S[i] + 1e-20), np.log(S[i + 1] + 1e-20)
    return fr[i] + (fr[1] - fr[0]) * 0.5 * (a - c) / (a - 2 * b + c), 20 * np.log10(S[i] + 1e-20)


def pitch(x, sr, target):
    """Pitch and octave balance, read from the spectrum. An autocorrelation picked the octave above
    on D4, whose second harmonic is 16 dB over its fundamental; so the pitch is read from whichever
    of the first two harmonics is taller, and the balance between them is reported beside it.
    Returns (Hz, h2 minus h1 in dB, the octave below minus the taller harmonic in dB)."""
    S, fr = spectrum(x, sr)
    f1, d1 = peak_near(S, fr, target)
    f2, d2 = peak_near(S, fr, 2 * target)
    _, dsub = peak_near(S, fr, target / 2)
    return (f1 if d1 >= d2 else f2 / 2), d2 - d1, dsub - max(d1, d2)


def db(v):
    return 20 * np.log10(max(v, 1e-12))


def decode(p, sr=SR):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0


# ---------------------------------------------------------------- samples
FADE_S = 0.25
BITRATE = "64k"


def samples():
    regions, _ = read_sfz()
    WEB.mkdir(parents=True, exist_ok=True)
    for old in WEB.glob("*.mp3"):
        old.unlink()
    tmp = HERE / "tmp"
    tmp.mkdir(exist_ok=True)
    rows = []
    for r in regions:
        x, sr = read_wav(LIB / "samples" / r["sample"])
        assert sr == SR
        # Sound from Code: bake the SFZ's tune (cents) into the samples, since Tone.Sampler has no per-sample tune.
        # tune=+14 means "play me 14 cents higher", so the baked file is shorter by that ratio.
        ratio = Fraction(2 ** (r["tune"] / 1200)).limit_denominator(4000)
        y = resample_poly(x, ratio.denominator, ratio.numerator) if r["tune"] else x.copy()
        baked_cents = 1200 * np.log2(ratio.numerator / ratio.denominator)
        # the browser plays the take once through, no loop: fade the tail so the end is not a cut
        nf = int(FADE_S * sr)
        y[-nf:] *= 0.5 * (1 + np.cos(np.linspace(0, np.pi, nf)))
        name = web_name(r["root"])
        w = tmp / f"{name}.wav"
        write_wav(w, y, sr)
        out = WEB / f"{name}.mp3"
        # ffmpeg: the encode. 32 kHz mono in, 32 kHz mono out, constant 64 kb/s.
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(w), "-c:a", "libmp3lame", "-b:a", BITRATE,
                        "-ar", str(sr), "-ac", "1", "-map_metadata", "-1", "-write_xing", "1", str(out)], check=True)
        # measure what the browser will be given: decode the mp3 and read it
        d = decode(out)
        mid = d[int(0.6 * sr):int(3.0 * sr)]
        src_mid = y[int(0.6 * sr):int(3.0 * sr)]
        got, h2h1, sub = pitch(mid, sr, hz(r["root"]))
        cents = 1200 * np.log2(got / hz(r["root"]))
        src_hz, _, _ = pitch(x[int(0.6 * sr):int(3.0 * sr)], sr, hz(r["root"]) * 2 ** (-r["tune"] / 1200))
        # what the mp3 lost up high: energy above 8 kHz, before and after
        def hf(z):
            S = np.abs(np.fft.rfft(z * np.hanning(len(z)))) ** 2
            f = np.fft.rfftfreq(len(z), 1 / sr)
            return 10 * np.log10(S[f > 8000].sum() / S.sum() + 1e-20)
        rows.append({
            "key": note_name(r["root"]), "midi": r["root"], "lokey": r["lokey"], "hikey": r["hikey"],
            "file": f"flute-samples/{out.name}", "bytes": out.stat().st_size,
            "wav": r["sample"], "sfz_tune_cents": r["tune"], "baked_cents": round(baked_cents, 2),
            "seconds": round(len(d) / sr, 3),
            "target_hz": round(hz(r["root"]), 3),
            "wav_hz": round(src_hz, 3), "wav_cents_before_tune": round(1200 * np.log2(src_hz / hz(r["root"])), 2),
            "mp3_hz": round(got, 3), "mp3_cents": round(cents, 2),
            "h2_minus_h1_db": round(h2h1, 1), "octave_below_db": round(sub, 1),
            "mp3_rms_db": round(db(np.sqrt((mid ** 2).mean())), 2),
            "wav_rms_db": round(db(np.sqrt((src_mid ** 2).mean())), 2),
            "mp3_peak_db": round(db(np.abs(d).max()), 2),
            "above_8k_db_wav": round(hf(src_mid), 1), "above_8k_db_mp3": round(hf(mid[:len(src_mid)]), 1),
        })
        print(f'{rows[-1]["key"]:4} {out.name:9} {rows[-1]["bytes"]:6} B  {rows[-1]["mp3_cents"]:+6.2f} c  '
              f'{rows[-1]["mp3_rms_db"]:6.2f} dB rms  h2-h1 {rows[-1]["h2_minus_h1_db"]:+6.1f}  sub {rows[-1]["octave_below_db"]:+6.1f}  (wav {rows[-1]["wav_cents_before_tune"]:+6.2f} c before tune {r["tune"]:+d})')
    shutil.rmtree(tmp)
    total = sum(r["bytes"] for r in rows)
    cents = [abs(r["mp3_cents"]) for r in rows]
    rms = [r["mp3_rms_db"] for r in rows]
    summary = {
        "samples": len(rows), "codec": f"mp3 (libmp3lame) {BITRATE} constant, 32 kHz mono", "fade_out_s": FADE_S,
        "total_bytes": total, "total_mb": round(total / 1e6, 3),
        "wav_total_bytes": sum((LIB / "samples" / r["wav"]).stat().st_size for r in rows),
        "worst_abs_cents": max(cents), "worst_cents_key": rows[int(np.argmax(cents))]["key"],
        "rms_db_min": min(rms), "rms_db_max": max(rms), "rms_spread_db": round(max(rms) - min(rms), 2),
        "measured_over": "0.6 s to 3.0 s of each decoded mp3; pitch from the taller of the first two harmonics",
        "octave_louder_than_note": [r["key"] for r in rows if r["h2_minus_h1_db"] > 6],
        "octave_below_within_20db": [r["key"] for r in rows if r["octave_below_db"] > -20],
        "note": "numbers, not ears: nobody has heard these files",
    }
    (HERE / "samples.measured.json").write_text(json.dumps({"summary": summary, "samples": rows}, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


# ---------------------------------------------------------------- piece
TOKENS = PALACE / "_ops/drafting-table/design-system/colors_and_type.css"
TONE = "https://cdn.jsdelivr.net/npm/tone@15.0.4/build/Tone.js"


def piece():
    regions, glob = read_sfz()
    picks = json.loads((LIB / "data/picks.json").read_text())
    keycheck = json.loads((LIB / "data/keycheck.json").read_text())
    finishing = json.loads((LIB / "data/finishing.json").read_text())
    meas = json.loads((HERE / "samples.measured.json").read_text())
    by_root_pick = {p["pitch_keycenter"]: p for p in picks["regions"]}
    by_key_fin = {s["key"]: s for s in finishing["samples_detail"]}
    by_root_meas = {s["midi"]: s for s in meas["samples"]}
    takes = []
    for r in regions:
        p, f, m = by_root_pick[r["root"]], by_key_fin[note_name(r["root"])], by_root_meas[r["root"]]
        assert p["sample"] == f["from"], (p["sample"], f["from"])
        takes.append({
            "key": note_name(r["root"]), "midi": r["root"], "lo": r["lokey"], "hi": r["hikey"],
            "file": m["file"], "asked": p["asked_for"], "run": p["run"], "seed": p["seed"],
            "grade": p["grade"], "fresh": p["run"].startswith("flute_r1"),
            "level_change_db": f["level_change_db"], "cents": m["mp3_cents"], "rms_db": m["mp3_rms_db"],
            "h2_minus_h1_db": m["h2_minus_h1_db"], "octave_below_db": m["octave_below_db"],
            "seconds": m["seconds"],
        })
    keys = [{"midi": k["key"], "note": k["note"], "shift": k["shift_semitones"], "cents": k["cents_err"]}
            for k in keycheck["keys"]]
    assert len(keys) == 38 and keys[0]["midi"] == 60 and keys[-1]["midi"] == 97
    data = {
        "takes": takes, "keys": keys,
        "sfz": {"attack_soft": float(glob["ampeg_attack"]),
                "attack_full": round(float(glob["ampeg_attack"]) + float(glob["ampeg_vel2attack"]), 3),
                "release": float(glob["ampeg_release"])},
        "counts": {
            "takes": len(takes), "keys": len(keys),
            "other_octave": sum(1 for t in takes if t["asked"] != t["key"]),
            "fresh": sum(1 for t in takes if t["fresh"]),
            "stretched_keys": sum(1 for k in keys if k["shift"] != 0),
        },
        "weight_mb": meas["summary"]["total_mb"],
        "worst_cents": meas["summary"]["worst_abs_cents"], "worst_cents_key": meas["summary"]["worst_cents_key"],
        "seconds_typical": float(np.median([t["seconds"] for t in takes])),
        "steward_worst_cents": keycheck["worst_abs_cents_on_target"],
    }
    css = TOKENS.read_text()
    # only the two grounds' colour tokens and the root scale: the first three rule blocks of the file
    blocks = re.findall(r"(?:^|\n)((?::root, \[data-theme=\"paper\"\]|\[data-theme=\"phosphor\"\]|:root) \{.*?\n\})", css, flags=re.S)
    assert len(blocks) == 3, len(blocks)
    tokens = "\n".join(blocks)
    libs = json.loads((PALACE / "_ops/rich-face/libs.json").read_text())
    pin = None

    def walk(o):
        nonlocal pin
        if isinstance(o, dict):
            if o.get("url") == TONE:
                pin = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(libs)
    assert pin and pin.get("integrity"), "tone 15.0.4 is not on the shelf"
    tpl = (HERE / "piece.template.html").read_text()
    tpl = tpl.replace("/*__TOKENS__*/", tokens)
    tpl = tpl.replace("__TONE_URL__", pin["url"]).replace("__TONE_SRI__", pin["integrity"])
    tpl = tpl.replace("/*__DATA__*/null", json.dumps(data, separators=(",", ":")))
    tpl = tpl.replace("__TOKENS_DATE__", "2026-11-17")
    FACE.mkdir(exist_ok=True)
    # Two ways to carry the takes. Same page, same code.
    #   one-flute.html         declares its folder of 21 mp3s (piece:files) and fetches them: the kit's second-file road
    #   one-flute-single.html  carries the same 21 files inside itself as base64: one file, opens from disk
    import base64
    folder = tpl.replace("__PIECE_META__", '<!-- needs its own takes: the 21 mp3 files in the folder beside it -->\n<meta name="piece:needs" content="">\n<meta name="piece:files" content="flute-samples/">')
    folder = folder.replace("/*__SAMPLES__*/null", "null")
    emb = {t["file"]: base64.b64encode((FACE / t["file"]).read_bytes()).decode() for t in takes}
    single = tpl.replace("__PIECE_META__", '<!-- needs nothing of its host: the 21 takes are inside this file -->\n<meta name="piece:needs" content="">')
    single = single.replace("/*__SAMPLES__*/null", json.dumps(emb, separators=(",", ":")))
    for name, html in [("one-flute.html", folder), ("one-flute-single.html", single)]:
        assert "__PIECE_META__" not in html and "/*__" not in html, name
        (FACE / name).write_text(html)
        print(f"face/{name}  {len(html.encode())} B")
    (HERE / "piece.data.json").write_text(json.dumps(data, indent=1) + "\n")
    print("counts", data["counts"])


if __name__ == "__main__":
    {"borrow": borrow, "samples": samples, "piece": piece}[sys.argv[1]]()
