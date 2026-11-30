#!/usr/bin/env python3
"""route-notes.py — say what you hear while the Set plays; each steward gets its part.

Play "All eight plugins.als" from the top and talk as you listen: a voice memo on the
phone, QuickTime, or an audio track you arm in the Set itself. Then:

    python3 route-notes.py <recording>              the recording started with play at bar 1
    python3 route-notes.py <recording> --from-bar 150   …started when you pressed play at bar 150
    python3 route-notes.py --set                    read the takes you recorded in the saved Set

Wear headphones, or record on the phone across the room from quiet speakers: it finds
your words by the silence around them, so music in the mic would read as talk.
Whisper writes down what you said, each stretch of talk with the time you began it. Each one goes
to the plugin that was playing when you began it; one said in the rest between two
plugins goes to the one that just finished. Name a plugin out loud ("the crystal one…",
"Blood Compressor:") and that sentence goes to it, whatever was playing.

It writes notes/<date>/: one file per steward, each line with where in the Set you said
it and which section was playing, and index.md with a link to each steward's scroll.
It reads stretches.json (make-set.py writes it) and writes nothing outside notes/.
Nothing reaches the board from here: the notes are your words, waiting to be sent.
"""
import argparse
import gzip
import json
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAP = json.loads((HERE / "stretches.json").read_text())
SET = HERE / MAP["set"]
TEMPO, BPB = MAP["tempo"], MAP["beats_per_bar"]
STRETCHES = MAP["stretches"]

# What he might call each one out loud, lower-case; the plugin name and steward page count too.
SPOKEN = {
    "Shepard Tone": ["shepard", "shepherd"],
    "Neural Granular": ["neural"],
    "Action Potential": ["action potential", "neuron"],
    "Belief Cloud": ["belief", "bayesian"],
    "Crystal Synthesizer": ["crystal"],
    "Blood Compressor": ["blood", "compressor"],
    "Slime Mold Delay": ["slime", "mold", "mould"],
    "Retrospective Delay": ["retrospective"],
}


def clock(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def at(t):
    """The stretch playing at t seconds into the Set, or the one just finished in a rest."""
    last = None
    for s in STRETCHES:
        if t < s["start_s"]:
            return last or s
        last = s
        if t < s["end_s"]:
            return s
    return last


def section_at(s, t):
    """Which of the stretch's sections was playing: they run in order, so split by share of length."""
    secs = s["sections"] or [""]
    frac = (t - s["start_s"]) / max(1e-9, s["end_s"] - s["start_s"])
    return secs[min(len(secs) - 1, max(0, int(frac * len(secs))))]


def named(text):
    low = text.lower()
    for plugin, words in SPOKEN.items():
        if any(re.search(r"\b" + re.escape(w) + r"\b", low) for w in words):
            return next(s for s in STRETCHES if s["plugin"] == plugin)
    return None


def spoken_stretches(audio, floor_db):
    """Where in the recording you were talking: ffmpeg's silence detector, gaps under 1.5 s merged.

    Whisper alone hears "you" in every long silence and drifts its times by tens of seconds
    across them, so it only ever hears the stretches where someone spoke, each from its start.
    """
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(audio), "-af", f"silencedetect=noise={floor_db}dB:d=1.0",
                        "-f", "null", "-"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr).group(3)) + \
        60 * int(re.search(r"Duration: (\d+):(\d+)", r.stderr).group(2)) + \
        3600 * int(re.search(r"Duration: (\d+)", r.stderr).group(1))
    talk, at_ = [], 0.0
    for s0, e0 in zip(starts, ends + [dur]):
        if s0 - at_ > 0.3:
            talk.append([at_, s0])
        at_ = e0
    if dur - at_ > 0.3 and (not starts or at_ > starts[-1]):
        talk.append([at_, dur])
    merged = []
    for a, b in talk:
        if merged and a - merged[-1][1] < 1.5:
            merged[-1][1] = b
        else:
            merged.append([a, b])
    return merged


def transcribe(audio, floor_db):
    """[(seconds into the recording, what was said)], one per stretch of talk."""
    talk = spoken_stretches(audio, floor_db)
    if not talk:
        return []
    with tempfile.TemporaryDirectory() as d:
        cuts = []
        for i, (a, b) in enumerate(talk):
            c = Path(d) / f"{i:04d}.wav"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, a - 0.2):.2f}", "-to", f"{b + 0.2:.2f}",
                            "-i", str(audio), "-ar", "16000", "-ac", "1", str(c)], check=True)
            cuts.append(c)
        subprocess.run(["whisper", *map(str, cuts), "--model", "base", "--language", "en",
                        "--condition_on_previous_text", "False", "--output_format", "json",
                        "--output_dir", d, "--fp16", "False", "--verbose", "False"],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        said = []
        for (a, _), c in zip(talk, cuts):
            segs = json.loads((Path(d) / (c.stem + ".json")).read_text())["segments"]
            text = " ".join(x["text"].strip() for x in segs if x["no_speech_prob"] < 0.6).strip()
            if text and text.lower().strip(" .!") not in ("you", "thank you", "thanks"):
                said.append((a, text))
    return said


def takes_in_set():
    """Every audio clip in the saved Set: (file, its start in the Set in seconds, offset into the file)."""
    xml = gzip.decompress(SET.read_bytes()).decode("utf-8")
    takes = []
    for m in re.finditer(r'<AudioClip Id="\d+" Time="([^"]+)">([\s\S]*?)</AudioClip>', xml):
        body = m.group(2)
        path = re.search(r'<FileRef>[\s\S]*?<Path Value="([^"]+)" />', body)
        if not path or "drum-loop" in path.group(1):
            continue
        warped = re.search(r'<IsWarped Value="true" />', body) is not None
        loop_start = float(re.search(r'<LoopStart Value="([^"]+)" />', body).group(1))
        into = loop_start * 60 / TEMPO if warped else loop_start
        takes.append((Path(path.group(1)), float(m.group(1)) * 60 / TEMPO, into))
    return takes


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("recording", nargs="?")
    ap.add_argument("--from-bar", type=float, default=1, help="the bar you pressed play at (default 1)")
    ap.add_argument("--set", action="store_true", help="read the takes recorded in the saved Set")
    ap.add_argument("--quiet-below", type=float, default=-35, help="dB under which the recording counts as silence (default -35)")
    ap.add_argument("--out", default=None, help="folder to write (default notes/<today>)")
    a = ap.parse_args()

    if a.set:
        takes = takes_in_set()
        if not takes:
            sys.exit(f"no recorded takes in {SET.name}: arm an audio track, record while it plays, save, then run again")
    elif a.recording:
        takes = [(Path(a.recording), (a.from_bar - 1) * BPB * 60 / TEMPO, 0.0)]
    else:
        ap.error("give a recording, or --set")

    routed = []
    for audio, set_start, into in takes:
        for t, text in transcribe(audio, a.quiet_below):
            when = set_start + (t - into)
            if when < 0:
                continue
            by_name = named(text)
            s = by_name or at(when)
            routed.append(dict(steward=s["steward"], plugin=s["plugin"], set_s=round(when, 1),
                               bar=int(when * TEMPO / 60 / BPB + 1), section=section_at(s, when) if not by_name else "",
                               how="named" if by_name else "time", text=text, take=audio.name))

    out = Path(a.out) if a.out else HERE / "notes" / date.today().isoformat()
    out.mkdir(parents=True, exist_ok=True)
    (out / "routed.json").write_text(json.dumps(routed, indent=1) + "\n")
    by = {}
    for r in routed:
        by.setdefault(r["steward"], []).append(r)
    index = [f"# What you said while the Set played — {date.today().isoformat()}", "",
             "One file per steward. Each line is where in the Set you said it and what was playing.", ""]
    for s in STRETCHES:
        lines = by.get(s["steward"], [])
        if not lines:
            continue
        body = [f"# For {s['steward']} — what Loudon said while {s['plugin']} played", ""]
        for r in lines:
            where = f"{clock(r['set_s'])}, bar {r['bar']}"
            what = f" — during “{r['section']}”" if r["section"] else " — named it"
            body.append(f"- **{where}**{what}: {r['text']}")
        (out / f"{s['steward']}.md").write_text("\n".join(body) + "\n")
        index.append(f"- **{s['steward']}** ({s['plugin']}): {len(lines)} note{'s' * (len(lines) != 1)} · "
                     f"[its file]({s['steward']}.md) · [its scroll](?scroll={s['steward'].replace(' ', '%20')})")
    (out / "index.md").write_text("\n".join(index) + "\n")
    for s in STRETCHES:
        n = len(by.get(s["steward"], []))
        if n:
            print(f"  {s['steward']:<32} {n} note{'s' * (n != 1)}")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
