#!/usr/bin/env python3
"""rtm — the recording-day driver for LDN RTM.

Drives OBS over its WebSocket so a take is one command and OBS is never touched
by hand. The series file names the queue; the cursor lives in .rtm-state.json.

  python3 rtm.py check           preflight — verify the whole rig, change nothing
  python3 rtm.py setup           size + place the Live window, then check
  python3 rtm.py scenes          build or repair the two body scenes, ZOOM and OPENER,
                                 then check
  python3 rtm.py show            what's queued, with its takes
  python3 rtm.py map [--json]    every section: what is done, what is left
  python3 rtm.py goto 29.3       jump to a section (29.3a for a part of one)
  python3 rtm.py prev | next     one section back or on, in manual order
  python3 rtm.py next-undone     the next section with no chosen take, in the
                                 series' proposed order
  python3 rtm.py part a|whole    record the queued section in parts (over the cap)
  python3 rtm.py skip            mark the section skipped on purpose, move on;
                                 again on a skipped section unmarks it
  python3 rtm.py take [clip]     roll on OPENER and talk from the first frame; cut to
                                 the body yourself (B). A series whose opener `start` is
                                 "title" gets the old way: card up, roll, cut to Live.
                                 `clip` makes the body BODY CLIP, the cam sized for
                                 Live's Clip View
  python3 rtm.py stop            end frame, stop, file the take, report on it — and
                                 stay, so the next take is one TAKE away
  python3 rtm.py abort           stop and file the take as a false start; stay
  python3 rtm.py cut zoom|body|clip|opener|end
                                 cut to ZOOM, BODY, BODY CLIP, OPENER or END -- never TITLE. In
                                 a take, logged as [seconds from start, scene] and
                                 written to the take's sidecar as `cuts` at STOP
  python3 rtm.py zoom [left|right|up|down|wider|narrower|reset]
                                 this section's ZOOM box -- the device it fills the
                                 frame with: show it, or move it a tenth of itself and
                                 put it on ZOOM; reset gives the section the default
                                 again. One box per section, its parts sharing it, kept
                                 in the state file and put on ZOOM at every cursor move
                                 and at TAKE. Refused while ZOOM is on air in a take
  python3 rtm.py opener [NUM] [--layout L] [--json]
                                 the opening frame for a section: its layout (the
                                 series file's "opener", per section), its device art
                                 and the page's URL; `opener scene` builds OPENER;
                                 `opener art NUM` makes a section's device art
  python3 rtm.py adopt           file takes named the old way ({slug}.mov, no -tN)
                                 as their section's next take, measured
  python3 rtm.py rate 30.1 2 4   rate take 2 of 30.1, 1–5 stars (0 clears)
  python3 rtm.py comment 30.1 2 "missed Retrigger"
  python3 rtm.py pick 30.1 2     this take ships, whatever the stars say. A keeper:
                                 the Set Live has open is saved and a copy kept
                                 beside it in its Project, named as the take is,
                                 noted in the take's sidecar as `live_set`. Pick
                                 right after the take, before the Set moves on
  python3 rtm.py unpick 30.1     back to the best-rated take
  python3 rtm.py play 30.1 2     open a take in QuickTime, both tracks heard
  python3 rtm.py delete STEM     throw a take away, named by its file stem: logged
                                 in takes/.deleted.jsonl, then to the Trash with its
                                 sidecar and review mix; its number is never reused
  python3 rtm.py levels [secs]   watch real meters — proves signal is arriving
  python3 rtm.py process [--out DIR] [--raw-voice] [FILES...]
                                 normalise + finish. With no files, the chosen takes
                                 not yet rendered, into a final/ beside the takes;
                                 --out overrides. The mic runs through the voice
                                 chain first, unless --raw-voice
  python3 rtm.py voice           the voice chain: Loudon's plugins on the mic, in
                                 order, each with its saved state
  python3 rtm.py voice edit [N] [--take STEM] [--from SEC] [--seconds N] [--out DEVICE]
                                 open plugin N's window (each in turn without N);
                                 its state is saved when the window closes. While
                                 it is open a take's mic plays on a loop through
                                 it, after the plugins before it: the newest take
                                 of this section unless named, from 30 s for 60 s,
                                 to the default output unless --out
  python3 rtm.py voice add NAME  append a plugin, by name or .vst3/.component path
  python3 rtm.py voice remove N  take plugin N out; its saved state stays
  python3 rtm.py voice audition STEM [--from SEC] [--seconds N]
                                 a take's mic, raw then through the chain, both at
                                 the delivered loudness, into takes/.review/
  python3 rtm.py remaining       coverage by chapter
  python3 rtm.py series [ID]     list the series; with an id, switch to it

The commands that move the cursor (goto, prev, next, next-undone, part, skip, and
series ID), and adopt, refuse while OBS is recording. A take address names a part with a letter:
`rate 29.9a 1 4` is take 1 of part a of 29.9.

Three layers. The ENGINE is the queue and the takes -- the cursor, take numbers,
ratings and picks, what counts as done -- and is the same for any series. The SERIES
is a json in series/ (live-12.json): its name and file prefix, its checklist of
units, its takes folder, its source document, chapters and proposed order, and the
format's numbers. The FRAME is the OBS profile -- scenes, cam boxes, audio sources,
the Live window -- still in code under its own heading below, until a series needs a
different one. The series is chosen by RTM_SERIES (an id or a path to a json), else
the state file's `active`, else live-12; the state keeps one cursor per series.

Many takes per video, each rated and commented; one take per video (or per part)
ships. The files decide what is recorded: a take is a video in takes/ named from
its checklist row, and the sidecar .json beside it only annotates it -- rating,
comment, a hand pick, and the report `stop` wrote. Lose the state file and you lose
only the cursor.

The tail is an END frame held for a beat before the recording stops, not an ffmpeg
pad — so the video stream is never re-encoded and `process` only touches audio.

Test hooks: RTM_TAKES and RTM_STATE point the takes folder and the state file at a
throwaway place; RTM_NO_OPEN=1 makes `play` and `voice audition` build their file
but not open QuickTime. RTM_VOICE_CLOSE_AFTER=SECONDS makes `voice edit` close each plugin window itself.
"""
import datetime
import gzip
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import quote, unquote, urlencode, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from obs import Obs, ObsError  # noqa: E402

HERE = Path(__file__).resolve().parent
SERIES_DIR = HERE / "series"
DEFAULT_SERIES = "live-12"
# RTM_TAKES and RTM_STATE exist so the rig can be tested against a throwaway folder
# without touching a real day's takes or moving the real cursor.
STATE = Path(os.environ.get("RTM_STATE") or HERE / ".rtm-state.json")


_said = []


def _state_file():
    """The whole state file: {active, cursors: {series id: {index, part, rolling?}},
    zoom?: {series id: {section: box}}}.
    The old flat shape ({index, part?, recorded?}) was live-12's cursor, and reads
    as it; it is written in the new shape the first time the cursor moves. A file
    that will not read is said once and read as empty: losing the cursor is better
    than a rig where no command runs, `stop` included."""
    raw = {}
    if STATE.exists():
        try:
            raw = json.loads(STATE.read_text())
        except (OSError, ValueError) as e:
            if not _said:
                _said.append(1)
                print(f"rtm: {STATE} will not read ({e}) — reading it as empty; the "
                      f"cursor starts over", file=sys.stderr)
    if not isinstance(raw, dict):
        raw = {}
    if "cursors" not in raw:
        flat = {k: raw[k] for k in ("index", "part", "rolling") if k in raw}
        raw = ({"active": DEFAULT_SERIES, "cursors": {DEFAULT_SERIES: flat}}
               if flat else {"cursors": {}})
    elif not isinstance(raw["cursors"], dict):
        raw["cursors"] = {}
    return raw


# ── the series ─────────────────────────────────────────────────────────────
def _series_path(sel):
    """An id names series/<id>.json; anything with a slash or ending .json is a path."""
    if "/" in sel or sel.endswith(".json"):
        return Path(sel).expanduser().absolute()
    return SERIES_DIR / f"{sel}.json"


def _selected():
    if os.environ.get("RTM_SERIES"):
        return os.environ["RTM_SERIES"]
    try:
        a = _state_file().get("active")
        return a if isinstance(a, str) and a else DEFAULT_SERIES
    except Exception:
        return DEFAULT_SERIES


SERIES_PATH = _series_path(_selected())
try:
    SERIES = json.loads(SERIES_PATH.read_text(encoding="utf-8"))
except (OSError, ValueError) as e:
    sys.exit(f"rtm: cannot load the series at {SERIES_PATH}: {e}")


def _at(p):
    """A path the series file names: relative to the file, ~ expanded. Not resolved
    through links, so a takes/ that is a link to a drive keeps its final/ here."""
    return Path(os.path.normpath(SERIES_PATH.parent / Path(p).expanduser()))


SERIES_ID = SERIES["id"]
SERIES_NAME = SERIES["name"]              # the card's subtitle
FILE_PREFIX = SERIES["file_prefix"]       # every take's name starts with it
CHECKLIST = _at(SERIES["units"])          # the queue: one row per unit, TSV with
UNIT_LEVEL = str(SERIES.get("unit_level", "1"))   # num title chapter pdf_page pages level
TAKES = Path(os.environ.get("RTM_TAKES") or _at(SERIES["takes"]))
FINAL = TAKES.parent / "final"         # what `process` makes from the chosen takes
FALSE_STARTS = TAKES / "false-starts"  # what ABORT files; never a take
MARKS = TAKES / "marks.json"           # sections skipped on purpose. Series data, so
                                       # it lives with the takes and travels with them
SOURCE = SERIES.get("source") or None  # the document the series reads; optional
MANUAL = Path(SOURCE["pdf"]).expanduser() if SOURCE and SOURCE.get("pdf") else None
MANUAL_PAGES = (SOURCE or {}).get("pages")
# Chapter keys are opaque strings, in the series file's order; each maps to
# [title, first page]. A unit's page span stops at the next chapter's first page.
CHAPTERS = {str(k): v for k, v in (SERIES.get("chapters") or {}).items()}
PROPOSED = [str(c) for c in SERIES.get("order") or []]   # chapters, recording order

# The format's numbers. These are the defaults; a series' "format" overrides any.
FORMAT = {
    "end_hold": 1.2,        # seconds of sigil after the last word
    "cap_soft": 6 * 60,     # the format's two-to-six minutes,
    "cap_hard": 8 * 60,     # hard cap eight
    "auto_pick": 3,         # stars a take needs to be chosen without a hand pick
    "mic_lufs": -16.0,      # stage 1: the voice anchor
    "program_gap": 16.0,    # stage 1: how far under the voice the program sits, in LU.
                            # 16 chosen by ear over a 12/16/20 A/B on real material,
                            # 2026-09-02: at 20 the music a critique is *about* goes too
                            # quiet to hear. Background music would want a wider gap;
                            # program you are discussing is content, not a bed.
    "deliver_lufs": -14.0,  # stage 2: delivered level -- YouTube's own target
}
FORMAT.update(SERIES.get("format") or {})
END_HOLD = FORMAT["end_hold"]
CAP_SOFT, CAP_HARD = FORMAT["cap_soft"], FORMAT["cap_hard"]
AUTO_PICK = FORMAT["auto_pick"]
MIC_LUFS, PROGRAM_GAP, DELIVER_LUFS = (FORMAT["mic_lufs"], FORMAT["program_gap"],
                                       FORMAT["deliver_lufs"])
PROGRAM_LUFS = MIC_LUFS - PROGRAM_GAP

# The end of every delivered mix, after the last loudnorm. loudnorm works at 192 kHz
# and hands that rate on, so the delivery came out as 96 kHz AAC until aresample
# brought it back; and alimiter's `level` (on by default) scales its output back UP
# to 0 dBFS after limiting, so peaks landed at 0 and the AAC encoder pushed them over
# (+1.0 dBFS on 30.1 t2, 2026-12-04). Limit at the delivery rate, level off, with
# headroom for the encoder's own overshoot.
LIMIT_DBFS = -1.5
DELIVER_TAIL = f"aresample=48000,alimiter=limit={10 ** (LIMIT_DBFS / 20):.4f}:level=0"

VIDEO = (".mov", ".mp4", ".mkv")
CLIP_DB = -1.0         # a track peaking at or above this may have clipped
SILENT_DB = -50.0      # a mic track peaking under this had no voice on it
# No default output folder inside the palace. Renders land beside their sources —
# a `final/` next to the footage — because that is where a person goes looking for
# them. The first student batch was written into the palace repo and had to be
# hunted for (2026-09-02); a knowledge graph is not a media library.


# ── the engine: the queue ──────────────────────────────────────────────────
ADDR = re.compile(r"(\d+(?:\.\d+)*)([a-z]?)")


def _int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def _float(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _chnum(k):
    """A chapter key as the map shows it: a number when it is one, else the key."""
    return int(k) if str(k).isdigit() else k


def all_rows():
    out = []
    with open(CHECKLIST, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) == len(head):
                out.append(dict(zip(head, p)))
    return out


def _chapter_end(ch):
    """The first page past chapter `ch`: the next chapter's first, or the source's end."""
    keys = list(CHAPTERS)
    if ch in CHAPTERS and keys.index(ch) + 1 < len(keys):
        return _int(CHAPTERS[keys[keys.index(ch) + 1]][1])
    return MANUAL_PAGES + 1 if MANUAL_PAGES else None


def rows(every=None):
    """The top-level sections -- the queue. Each carries its true page span: the
    checklist's `pages` stops at a section's first subsection, so Drift reads one
    page when it runs eight. A span ends at the next section or the next chapter."""
    every = every if every is not None else all_rows()
    out = [r for r in every if r["level"] == UNIT_LEVEL]
    for r, nxt in zip(out, out[1:] + [None]):
        start, end = _int(r.get("pdf_page")), _chapter_end(r["chapter"])
        np = _int(nxt.get("pdf_page")) if nxt else None
        if np is not None and (end is None or np < end):
            end = np
        r["span"] = (max(end - start, 1) if start is not None and end is not None
                     else 1 if start is not None else None)
    return out


def subsections(r, every=None):
    every = every if every is not None else all_rows()
    return [x for x in every if x["level"] != UNIT_LEVEL and x["num"].startswith(r["num"] + ".")]


def _write(path, text):
    """Write whole or not at all -- the panel reads these files while they change."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")   # one per writer: a shell
    tmp.write_text(text)                                       # and the panel can overlap
    os.replace(tmp, path)


def state():
    """The active series' cursor: {index, part, rolling?}. `rolling` is the take OBS
    is recording -- its section, part, scene and start -- set by TAKE, cleared by
    STOP and ABORT."""
    s = _state_file()["cursors"].get(SERIES_ID)
    s = dict(s) if isinstance(s, dict) else {}
    # `recorded` was the old record of what was done; the takes on disk are now.
    s.pop("recorded", None)
    # whatever the file says, an index is a count and a part is a letter or nothing:
    # both end up in file names and on the card
    i = _int(s.get("index"))
    s["index"] = i if i is not None and i >= 0 else 0
    p = s.get("part")
    s["part"] = p if isinstance(p, str) and re.fullmatch(r"[a-z]?", p) else ""
    if not isinstance(s.get("rolling"), dict):
        s.pop("rolling", None)
    return s


def save(s):
    raw = _state_file()
    raw.setdefault("active", DEFAULT_SERIES)
    raw["cursors"][SERIES_ID] = s
    _write(STATE, json.dumps(raw, indent=2))


def current():
    s, rs = state(), rows()
    return s, rs, rs[min(s["index"], len(rs) - 1)]


def slug(r):
    t = re.sub(r"[^A-Za-z0-9]+", "-", r["title"]).strip("-")
    return f"{FILE_PREFIX}-{r['num'].replace('.', '-')}-{t}"


def take_stem(r, part, n):
    return f"{slug(r)}{'-' + part if part else ''}-t{n}"


def marks():
    try:
        m = json.loads(MARKS.read_text())
    except Exception:
        m = {}
    if not isinstance(m, dict):
        m = {}
    if not isinstance(m.get("skipped"), list):
        m["skipped"] = []
    return m


def save_marks(m):
    _write(MARKS, json.dumps(m, indent=2))


def sidecar(video):
    try:
        d = json.loads(video.with_suffix(".json").read_text())
    except Exception:
        return {}
    return d if isinstance(d, dict) else {}


TAKE = re.compile(r"(.+)-t(\d+)")


def scan(rs):
    """Every take on disk, by section number. A video counts if its name parses back
    to a checklist row; its sidecar only annotates it."""
    by_slug = {slug(r): r["num"] for r in rs}
    out = {}
    if not TAKES.is_dir():
        return out
    for p in TAKES.iterdir():
        m = TAKE.fullmatch(p.stem)
        if p.suffix.lower() not in VIDEO or not m:
            continue
        stem, part = m[1], ""
        num = by_slug.get(stem)
        if num is None and re.search(r"-[a-z]$", stem):
            stem, part = stem[:-2], stem[-1]
            num = by_slug.get(stem)
        if num is None:
            continue
        meta = sidecar(p)
        stars = _int(meta.get("rating"))     # a hand-edited "4" or 9 must not break the map
        out.setdefault(num, []).append({
            "take": int(m[2]), "part": part, "file": p.name,
            "seconds": _float(meta.get("seconds")),
            "rating": stars if stars and 1 <= stars <= 5 else None,
            "comment": meta.get("comment", ""), "pick": bool(meta.get("pick")),
            "scene": meta.get("scene"), "recorded_at": meta.get("recorded_at"),
            "mic_peak": meta.get("mic_peak"), "program_peak": meta.get("program_peak"),
            "bytes": p.stat().st_size,
            "processed": (FINAL / (p.stem + ".mp4")).exists(),
        })
    for ts in out.values():
        ts.sort(key=lambda t: (t["part"], t["take"]))
    return out


def legacy(rs):
    """Takes recorded under the old naming: `{slug}.{ext}`, no take number. scan()
    does not see them; `rtm.py adopt` files each as its section's next take."""
    by_slug = {slug(r): r for r in rs}
    if not TAKES.is_dir():
        return []
    return sorted(((p, by_slug[p.stem]) for p in TAKES.iterdir()
                   if p.suffix.lower() in VIDEO and p.stem in by_slug),
                  key=lambda x: x[0].name)


def chosen(takes):
    """The take that ships, of one part's takes: the one picked by hand; else the
    best-rated take with AUTO_PICK stars or more, a tie going to the later take;
    else none. A take rated 1 or 2 is never chosen on its own, so rating a bad take
    cannot quietly mark a section done."""
    picked = [t for t in takes if t["pick"]]
    if picked:
        return picked[-1]
    good = [t for t in takes if (t["rating"] or 0) >= AUTO_PICK]
    return max(good, key=lambda t: (t["rating"], t["take"])) if good else None


def status(num, takes, skipped):
    """todo · takes (recorded, nothing chosen) · done (a take chosen for every part)
    · processed (every chosen take rendered) · skipped (on purpose, no takes).
    Once a section is split into parts, its whole-section takes stop counting."""
    lettered = sorted({t["part"] for t in takes if t["part"]})
    need = lettered or ([""] if takes else [])
    picks = {p: chosen([t for t in takes if t["part"] == p]) for p in need}
    for t in takes:
        t["chosen"] = picks.get(t["part"]) is t
    if not takes:
        return ("skipped" if num in skipped else "todo"), lettered
    if all(picks.values()):
        return ("processed" if all(c["processed"] for c in picks.values()) else "done"), lettered
    return "takes", lettered


DELETED = TAKES / ".deleted.jsonl"   # one line per take `delete` threw away, written
                                     # before anything moves
TRASH = "/usr/bin/trash"             # macOS 15 and later; `delete` never falls back to rm


def deleted():
    """Every line of the deletion log, oldest first. A line that will not read is
    passed over, not fatal: the log only ever holds numbers back."""
    try:
        lines = DELETED.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    out = []
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if isinstance(d, dict) and isinstance(d.get("stem"), str):
            out.append(d)
    return out


def next_take(r, part):
    """One past the highest number this section and part has used, on disk or in the
    deletion log. A deleted take's number is never handed out again, so a new take
    cannot be mistaken for it through an old review mix or a note that names it."""
    stem = re.escape(f"{slug(r)}{'-' + part if part else ''}") + r"-t(\d+)"
    pat, gone = re.compile(stem + r"\.\w+"), re.compile(stem)
    ns = [int(m[1]) for p in TAKES.iterdir() if (m := pat.fullmatch(p.name))] \
        if TAKES.is_dir() else []
    ns += [int(m[1]) for d in deleted() if (m := gone.fullmatch(d["stem"]))]
    return max(ns, default=0) + 1


def _clock(sec):
    if sec is None:
        return "?:??"
    sec = int(round(sec))
    return f"{sec // 60}:{sec % 60:02d}"


def _stars(n):
    return "★" * (n or 0) + "☆" * (5 - (n or 0))


def build_map():
    """Everything the navigator shows, in one read. No OBS: this works with OBS shut."""
    every = all_rows()
    s, rs = state(), rows(every)
    i = min(s["index"], len(rs) - 1)
    cur, part = rs[i], s["part"]
    takes, skipped = scan(rs), set(marks()["skipped"])
    chapters, secs = {}, {}
    for r in rs:
        ts = takes.get(r["num"], [])
        st, lettered = status(r["num"], ts, skipped)
        rated = [t["rating"] for t in ts if t["rating"]]
        sec = {"num": r["num"], "title": r["title"], "chapter": _chnum(r["chapter"]),
               "page": _int(r.get("pdf_page")), "span": r["span"], "status": st,
               "takes": len(ts), "best": max(rated) if rated else None, "parts": lettered}
        secs[r["num"]] = sec
        ch = r["chapter"]
        c = chapters.setdefault(ch, {"num": _chnum(ch), "title": CHAPTERS.get(ch, ["?"])[0],
                                     "sections": [], "done": 0})
        c["sections"].append(sec)
        c["done"] += st in ("done", "processed")
    all_takes = [t for ts in takes.values() for t in ts]
    timed = [t for t in all_takes if t["seconds"]]
    rate = (sum(t["bytes"] for t in timed) / sum(t["seconds"] for t in timed)
            if timed else 45e6 / 60)     # 45 MB a minute, measured on the first false starts
    rate = max(rate, 20e6 / 60)         # never under 20 MB a minute: tiny test files are
                                        # not takes, and real ones run about 47
    probe = TAKES
    while not probe.exists():
        probe = probe.parent
    free = shutil.disk_usage(probe).free
    ts = takes.get(cur["num"], [])
    nxt = rs[i + 1] if i + 1 < len(rs) else None
    order = {k: n for n, k in enumerate(CHAPTERS)}     # the series file's order; a
                                                        # chapter it omits comes after
    zown = _zoom_own(cur["num"])                        # the section's ZOOM box
    zb = zown or ZOOM_BOX
    return {
        "series": {"id": SERIES_ID, "name": SERIES_NAME,
                   "source": {"title": SOURCE.get("title"), "label": SOURCE.get("label"),
                              "pdf": str(MANUAL) if MANUAL and MANUAL.exists() else None,
                              "pages": SOURCE.get("pages")} if SOURCE else None},
        "now": {"num": cur["num"], "part": part, "title": cur["title"],
                "chapter": _chnum(cur["chapter"]), "page": _int(cur.get("pdf_page")),
                "span": cur["span"], "status": secs[cur["num"]]["status"],
                "parts": secs[cur["num"]]["parts"],
                "next_take": next_take(cur, part),
                "subsections": [{"num": x["num"], "title": x["title"],
                                 "page": _int(x.get("pdf_page"))}
                                for x in subsections(cur, every)],
                "takes": [{k: v for k, v in t.items() if k != "bytes"} for t in ts],
                "next": {"num": nxt["num"], "title": nxt["title"]} if nxt else None},
        "chapters": [chapters[k] for k in sorted(chapters, key=lambda k: order.get(k, len(order)))],
        "totals": {"done": sum(c["done"] for c in chapters.values()), "sections": len(rs),
                   "takes": len(all_takes),
                   "seconds": round(sum(t["seconds"] or 0 for t in all_takes)),
                   "skipped": sum(1 for x in secs.values() if x["status"] == "skipped")},
        "disk": {"free_gb": round(free / 1e9, 1), "hours_left": round(free / rate / 3600)},
        "cap": {"soft": CAP_SOFT, "hard": CAP_HARD},
        "legacy": len(legacy(rs)),
        "voice": voice_map(),       # the chain `process` runs the mic through
        # the scene the rolling take began on, so the panel's BODY goes back to it
        "rolling": {"scene": s["rolling"].get("scene")} if s.get("rolling") else None,
        # the cursor's section's ZOOM box: its own, or the default when `own` is false
        "zoom": {"box": list(zb), "factor": round(zoom_layout(zb)["factor"], 2),
                 "own": zown is not None, "section": cur["num"]},
    }


# ── the engine: moving, and reading a take ────────────────────────────────
GLYPH = {"todo": "○", "takes": "●", "done": "◆", "processed": "✓", "skipped": "–"}


def _find(num, rs):
    return next((i for i, r in enumerate(rs) if r["num"] == num), None)


def _addr(a, rs):
    """'30.1' or '29.9a' -> (index, part), or None having said why not."""
    m = ADDR.fullmatch(a or "")
    if not m:
        print(f"{a!r} is not a section — e.g. 30.1, or 29.9a for part a of 29.9")
        return None
    i = _find(m[1], rs)
    if i is None:
        parent = next((r for r in rs if m[1].startswith(r["num"] + ".")), None)
        if parent and any(x["num"] == m[1] for x in all_rows()):
            print(f"{m[1]} is a subsection; its video is {parent['num']}'s — goto {parent['num']}")
        else:
            print(f"no section {m[1]} in scope")
        return None
    return i, m[2]


def _recording():
    """Is OBS recording? Unreachable counts as no: a shut OBS records nothing, and the
    cursor should move on a day it is closed."""
    try:
        with Obs(timeout=2) as o:
            return bool(o.call("GetRecordStatus")["outputActive"])
    except Exception:
        return False


def _busy():
    if _recording():
        print("OBS is recording — `rtm.py stop` or `rtm.py abort` first; "
              "nothing moves mid-take")
        return True
    return False


def _landing_part(ts):
    """Where a move lands in a section: no parts, the whole; else its first part with
    no chosen take, or its last part when every part has one."""
    lettered = sorted({t["part"] for t in ts if t["part"]})
    for p in lettered:
        if not chosen([t for t in ts if t["part"] == p]):
            return p
    return lettered[-1] if lettered else ""


def _land(s, rs, i, part=None):
    """Every move of the cursor ends here: save it, write the card, put the section's
    ZOOM box on ZOOM and its opener on OPENER (quietly, unless one is on air and so keeps
    the old one)."""
    r = rs[i]
    if part is None:
        part = _landing_part(scan(rs).get(r["num"], []))
    s["index"], s["part"] = i, part
    save(s)
    rc = cmd_show(None)
    z = _zoom_follow()
    if z == "on air" or z.startswith("failed"):
        print(f"    {ZOOM} keeps the box it shows" +
              (" — it is on air; TAKE puts this section's on" if z == "on air"
               else f" ({z}); TAKE tries again"))
    z = _opener_follow()
    if z == "on air" or z.startswith("failed"):
        print(f"    {OPENER} keeps the section it shows" +
              (" — it is on air; TAKE puts this section's on" if z == "on air"
               else f" ({z}); TAKE tries again"))
    return rc


def _proposed(rs):
    """Section indices in recording order: by chapter rank in the series' order (a
    chapter it does not list comes after), then manual order."""
    rank = {c: k for k, c in enumerate(PROPOSED)}
    return sorted(range(len(rs)), key=lambda i: (rank.get(rs[i]["chapter"], len(rank)), i))


def _next_undone(rs, cur):
    """The next section with no chosen take after `cur`, in recording order, wrapping
    round; never `cur` itself. None when nothing is left."""
    takes, skipped = scan(rs), set(marks()["skipped"])
    order = _proposed(rs)
    pos = order.index(cur)
    for k in range(1, len(order)):
        j = order[(pos + k) % len(order)]
        if status(rs[j]["num"], takes.get(rs[j]["num"], []), skipped)[0] in ("todo", "takes"):
            return j
    return None


def _chlabel(num):
    return f"ch{num:>3}" if isinstance(num, int) else str(num)


def _pages(page, span):
    if page is None:
        return ""
    if not span or span == 1:
        return f"p.{page}" + (" (1 p)" if span == 1 else "")
    return f"p.{page}–{page + span - 1} ({span} pp)"


def _db(v):
    return "?" if v is None else f"{v:.1f}".replace("-", "−")


def _take_line(num, t, aside=False, full=False):
    """One take: ◆ when it is the one that ships."""
    line = (f"    {'◆' if t.get('chosen') else ' '} {num}{t['part']} t{t['take']}  "
            f"{_clock(t['seconds'])}  {_stars(t['rating'])}")
    if t["pick"]:
        line += "  picked"
    if t["comment"]:
        c = t["comment"]
        line += f'  "{c if full or len(c) <= 72 else c[:71] + "…"}"'
    if aside:
        line += "  (whole; set aside, the section is in parts)"
    return line


def _ships(r, part, ts, lettered):
    addr = f"{r['num']}{part}"
    if lettered and not part:
        return (f"    ships for {r['num']}: by part ({', '.join(lettered)}); "
                f"whole takes are set aside")
    c = next((t for t in ts if t["part"] == part and t.get("chosen")), None)
    if c is None:
        return f"    ships for {addr}: nothing yet — rate a take {AUTO_PICK}★ or more, or pick one"
    why = "picked by hand" if c["pick"] else f"best rated, {_stars(c['rating'])}"
    return f"    ships for {addr}: t{c['take']} ({why})"


def _report(rs, r, part, n):
    """The take's line after a change, and which take now ships for its part."""
    ts = scan(rs).get(r["num"], [])
    _st, lettered = status(r["num"], ts, set(marks()["skipped"]))
    t = next((x for x in ts if x["part"] == part and x["take"] == n), None)
    if t:
        print(_take_line(r["num"], t, aside=bool(lettered) and not part, full=True))
    print(_ships(r, part, ts, lettered))


def _video(r, part, n):
    stem = take_stem(r, part, n)
    return next((p for p in sorted(TAKES.glob(stem + ".*")) if p.suffix.lower() in VIDEO),
                None) if TAKES.is_dir() else None


def _locate(a, usage):
    """ADDR N from the arguments -> (rows, row, part, n, video), or None having said why."""
    if len(a) < 2 or not a[1].isdigit():
        print(usage)
        return None
    rs = rows()
    got = _addr(a[0], rs)
    if not got:
        return None
    (i, part), n = got, int(a[1])
    video = _video(rs[i], part, n)
    if video is None:
        print(f"no take {n} of {rs[i]['num']}{part} in {TAKES}")
        return None
    return rs, rs[i], part, n, video


def _blank(r, part, n):
    return {"section": r["num"], "part": part, "title": r["title"], "take": n,
            "recorded_at": None, "scene": None, "seconds": None, "mic_peak": None,
            "program_peak": None, "rating": None, "comment": "", "pick": False}


def _annotate(video, r, part, n, **kv):
    """Change a take's sidecar, creating it if it is missing."""
    meta = {**_blank(r, part, n), **sidecar(video)}
    meta.update(kv)
    _write(video.with_suffix(".json"), json.dumps(meta, indent=2))


def _now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def _probe(path):
    """Duration, audio-track count and video codec, in one ffprobe."""
    try:
        p = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration:stream=codec_type,codec_name",
                            "-of", "json", str(path)], capture_output=True, text=True)
        d = json.loads(p.stdout or "{}")
    except (OSError, ValueError):
        d = {}
    st = d.get("streams") or []
    return {"seconds": _float((d.get("format") or {}).get("duration")),
            "audio": sum(1 for x in st if x.get("codec_type") == "audio"),
            "vcodec": next((x.get("codec_name") for x in st if x.get("codec_type") == "video"),
                           None)}


def _peaks(path, audio):
    """Peak dBFS of the mic (a:0) and of Live (a:1, the loopback), in one ffmpeg pass
    that decodes only the audio."""
    if audio < 1:
        return None, None
    fc, maps = "[0:a:0]volumedetect[m]", ["-map", "[m]"]
    if audio >= 2:
        fc, maps = fc + ";[0:a:1]volumedetect[p]", maps + ["-map", "[p]"]
    try:
        p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
                            "-filter_complex", fc, *maps, "-f", "null", "-"],
                           capture_output=True, text=True)
    except OSError:
        return None, None
    got = {}
    for m in re.finditer(r"Parsed_volumedetect_(\d+)[^\]]*\]\s*max_volume:\s*(\S+) dB", p.stderr):
        v = _float(m[2])
        got[int(m[1])] = round(v, 1) if v is not None and math.isfinite(v) else None
    return got.get(0), got.get(1)


def _closed(o, out, wait=10.0):
    """Wait until OBS has finished the file StopRecord named: the output goes idle,
    then the file stops growing. StopRecord can answer before the muxer closes it."""
    end = time.time() + wait
    try:
        while time.time() < end and o.call("GetRecordStatus")["outputActive"]:
            time.sleep(0.2)
    except Exception:
        pass        # OBS has the stop already; a lost socket must not lose the filing
    last = -1
    while out and time.time() < end:
        try:
            size = Path(out).stat().st_size
        except OSError:
            size = -1
        if size == last and size > 0:
            return
        last = size
        time.sleep(0.25)


def _file(out, dest, what):
    """Move OBS's file to `dest`, or say where it still is. Never leaves a partial copy
    under a take's name: if the move fails, the file OBS wrote is the one to trust."""
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(out, dest)
        return True
    except OSError as e:
        if Path(out).exists() and dest.exists():
            dest.unlink()
        print(f"recording stopped, but filing it failed ({e})\n  the {what} is still at "
              f"{out}\n  it belongs at {dest}")
        return False


def _rolling(s, rs):
    """The section and part a take files under: the one that was rolling, else the cursor's."""
    roll = s.get("rolling") or {}
    i = _find(roll.get("num"), rs)
    if i is not None:
        p = roll.get("part") or ""
        return rs[i], p if isinstance(p, str) and re.fullmatch(r"[a-z]?", p) else ""
    return rs[min(s["index"], len(rs) - 1)], s["part"]


# ── the frame profile (OBS) ────────────────────────────────────────────────
# Everything below this heading and above the commands is the FRAME: how this rig's
# OBS is built and what a take looks like on screen -- the canvas, the scenes, the
# cam boxes, the audio sources and their tracks, the Live window. It stays in code
# for now; the day a series needs a different frame, this block becomes a second
# config beside the series file.
WINDOW = (0, 38, 1920, 1080)
AUDIO_DEVICE_HINT = "MiniFuse"   # substring the production interface must match
MIC_SOURCE = "Boom Mic"                  # records on track 1 (a:0)
PROGRAM_SOURCE = "Minifuse LoopBack"     # Live, records on track 2 (a:1)

# Two body scenes, because Live's Info View is not one size. Its top edge moves with
# Live's bottom view while its bottom stays put (measured 2026-09-02; the table is in
# "LDN RTM — Live 12" § The frame). The cam covers it in either view, and the choice
# is made per video, never mid-take: BODY is the default, BODY CLIP is for a video
# whose subject is clip editing. Both boxes share their left, right and bottom edges
# (the Clip View box's, set with a point to spare); only the top moves.
# BODY's top re-measured 2026-12-04 on Live 12.4.16 at 150%: in Device View the Info
# View's title strip starts at y 742 (body 767-1023, x 13-359), so the box starts a
# point above it. The 767 of 2026-09-02 was the body's top, which left the title
# strip showing above the cam.
BODIES = {
    "BODY":      dict(view="Device / Effects", pos=(13, 741), bounds=(347, 284)),
    "BODY CLIP": dict(view="Clip",             pos=(13, 688), bounds=(347, 337)),
}
DEFAULT_BODY = "BODY"

EXPECT = {
    "canvas": (1920, 1080),
    "scenes": {"END", *BODIES},          # TITLE retired 2026-12-05: a take opens on OPENER
    "screen": dict(scale=0.5, crop=(0, 76, 272, 422), pos=(0, 0), source=(4112, 2658)),
}

# ZOOM: Live's screen cropped to one box -- the device being taught -- run the full
# width of the frame along the top, with the cam large in the band under it (Loudon,
# 2026-12-05: "modify Zoom so the device section goes all the way across the screen and
# my image is bigger ... choose a width that could work with the bulk of ableton
# devices, it is ok if there is grey ableton space to the right of the device"). A take is cut to it and
# back mid-sentence (`rtm.py cut zoom`, `cut body`), so it carries the same sources
# as BODY, the mics included: they are scene items, not global audio, and a scene
# without them is silence (OBS has no global audio set, checked 2026-12-05). It is
# not a body: a missing or misbuilt ZOOM is a warning, never a reason to refuse a take.
# The box is in BODY's canvas pixels -- what a frame of BODY shows. Each section has
# its own, since each section teaches a different device; one it has not been given is
# the default, ZOOM_BOX. They live in the state file, so they hold across takes and
# sessions; `rtm.py zoom` moves the cursor's section's box, and every cursor move and
# TAKE puts the section's box on ZOOM -- never while ZOOM is on air or OBS records.
ZOOM = "ZOOM"
# One box for most devices, so ZOOM needs no change from section to section: from the
# left edge of the chain's first device, 1100 of BODY's pixels across, Live's grey to
# the right of a narrow one. The device row, Live 12 at 150%, measured on the capture
# 2026-12-05: the Arpeggiator's panel is x 374-921 (547 wide), y 742-1024. 1100 is twice
# that; most of Live's effects and MIDI devices should fit, by their size at this zoom,
# not measured one by one. The really big ones (Wavetable, Sampler, Meld and the like)
# get a box of their own with `rtm.py zoom wider`. At 1100 the picture is 0.87x the
# capture's own pixels: sharp.
ZOOM_BOX = (374, 742, 1474, 1024)
ZOOM_STEP = 0.10            # a nudge moves or resizes the box by a tenth of itself
ZOOM_MIN = (96, 54)         # the smallest box, in BODY's pixels
ZOOM_CAM_SHAPE = 347 / 284  # BODY's cam shape, so the cut between them keeps his framing
ZOOM_CAM_MIN = 284          # the band under the picture is never less than BODY's cam height
# Beside the cam in that band, Live's whole screen, as BODY shows it, small: so a quick
# move in Live off the device can still be followed (Loudon, 2026-12-05: "put the entire
# ableton screen next to my live camera ... if I do something in ableton quickly the
# audience can still follow, not precisely but they won't be confused", and "I'm trying
# to use up the black space"). It is a scene of its own holding only BODY's Screen --
# no cam, no mics, so nesting it in ZOOM adds no sound -- and ZOOM carries it as one
# item. The cam widens to fill what the screen leaves, from BODY's shape up to the
# camera's own 16:9, so the band has no black in it but the margins.
ZOOM_LIVE = "ZOOM LIVE"
ZOOM_MARGIN = 13            # BODY's cam sits 13 px in from the left; ZOOM's too
ZOOM_MOVES = ("left", "right", "up", "down", "wider", "narrower", "reset")
CUTS = {"body": "BODY", "clip": "BODY CLIP", "zoom": ZOOM,    # what `cut` may go to:
        "opener": "OPENER", "end": "END"}                    # never TITLE (retired)
# what SetSceneItemTransform accepts; the rest of a read-back transform is derived
SETTABLE = ("positionX", "positionY", "rotation", "scaleX", "scaleY", "alignment",
            "boundsType", "boundsAlignment", "boundsWidth", "boundsHeight",
            "cropLeft", "cropRight", "cropTop", "cropBottom", "cropToBounds")


def _near(a, b, tol=1.0):
    return abs(a - b) <= tol


def _items(o, scene):
    """Source names in a scene, bottom to top."""
    its = o.call("GetSceneItemList", {"sceneName": scene})["sceneItems"]
    return [i["sourceName"] for i in sorted(its, key=lambda i: i["sceneItemIndex"])]


def _zoom_boxes(raw):
    """The state file's `zoom` in its shape now: {series id: {section: box}}, a box for
    each section, kept per series as the cursors are, because section numbers are the
    series' own. The first ZOOM kept one bare list for everything; it was set on 30.1,
    the Arpeggiator, so it reads as live-12's 30.1."""
    z = raw.get("zoom")
    if isinstance(z, list):
        return {DEFAULT_SERIES: {"30.1": z}}
    if not isinstance(z, dict):
        return {}
    return {k: dict(v) for k, v in z.items() if isinstance(v, dict)}


def _zoom_own(num=None):
    """Section `num`'s own box -- the cursor's section when none is named -- as
    (x0, y0, x1, y1) in BODY's pixels, or None when it has none, or what is kept will
    not read as a box on the canvas. A part has no box of its own: it shares its
    section's, because a part is more of the same device."""
    if num is None:
        num = current()[2]["num"]
    z = _zoom_boxes(_state_file()).get(SERIES_ID, {}).get(num)
    W, H = EXPECT["canvas"]
    if isinstance(z, list) and len(z) == 4 \
            and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in z):
        x0, y0, x1, y1 = (int(round(v)) for v in z)
        if 0 <= x0 < x1 <= W and 0 <= y0 < y1 <= H \
                and x1 - x0 >= ZOOM_MIN[0] and y1 - y0 >= ZOOM_MIN[1]:
            return x0, y0, x1, y1
    return None


def zoom_box(num=None):
    """The ZOOM box for section `num`, the cursor's when none is named: its own, else
    the default, ZOOM_BOX."""
    return _zoom_own(num) or ZOOM_BOX


def _zoom_save(num, box):
    """Keep `box` as section `num`'s own; None forgets it, so the default is back."""
    raw = _state_file()
    z = _zoom_boxes(raw)
    mine = z.setdefault(SERIES_ID, {})
    if box is None:
        mine.pop(num, None)
    else:
        mine[num] = list(box)
    raw["zoom"] = {k: v for k, v in z.items() if v}
    _write(STATE, json.dumps(raw, indent=2))


def _zoom_moved(box, how):
    """The box after one nudge: a tenth of its width (or height) at a time, kept on
    the canvas and no smaller than ZOOM_MIN. Wider and narrower keep the left edge,
    because a device starts at the left of its box; a box already at the right edge
    grows leftwards instead."""
    if how == "reset":
        return ZOOM_BOX
    W, H = EXPECT["canvas"]
    x0, y0, x1, y1 = box
    dx = max(1, round((x1 - x0) * ZOOM_STEP))
    dy = max(1, round((y1 - y0) * ZOOM_STEP))
    if how == "left":
        x0, x1 = x0 - dx, x1 - dx
    elif how == "right":
        x0, x1 = x0 + dx, x1 + dx
    elif how == "up":
        y0, y1 = y0 - dy, y1 - dy
    elif how == "down":
        y0, y1 = y0 + dy, y1 + dy
    elif how == "wider":
        x1 += dx
    elif how == "narrower":
        x1 = max(x0 + ZOOM_MIN[0], x1 - dx)
    if x0 < 0:                               # back onto the canvas, keeping the size
        x0, x1 = 0, x1 - x0
    if x1 > W:
        x0, x1 = max(0, x0 - (x1 - W)), W
    if y0 < 0:
        y0, y1 = 0, y1 - y0
    if y1 > H:
        y0, y1 = max(0, y0 - (y1 - H)), H
    return x0, y0, x1, y1


def zoom_layout(box):
    """Where ZOOM puts things for a box: the crop on the Screen source, its scale and
    place on the canvas, the cam's box, and the zoom over BODY. The picture keeps its
    shape and runs the full width along the top. The band under it holds the cam in
    BODY's corner (bottom left) and Live's whole screen beside it, both the band's full
    height: the screen at BODY's 16:9, the cam as wide as what is left -- never narrower
    than BODY's shape (the screen gives way, shrinking and centred) nor wider than the
    camera's own 16:9. A box so tall that the full width would leave the band under
    ZOOM_CAM_MIN is scaled down to leave it that, and centred."""
    W, H = EXPECT["canvas"]
    sc = EXPECT["screen"]
    k0, (cl, ct, _cr, _cb), (SW, SH) = sc["scale"], sc["crop"], sc["source"]
    x0, y0, x1, y1 = box
    crop = (round(cl + x0 / k0), round(ct + y0 / k0),
            SW - round(cl + x1 / k0), SH - round(ct + y1 / k0))
    sw, sh = SW - crop[0] - crop[2], SH - crop[1] - crop[3]
    m = ZOOM_MARGIN
    k = min(W / sw, (H - ZOOM_CAM_MIN - 2 * m) / sh)
    w, h = sw * k, sh * k
    x, y = (W - w) / 2, 0.0
    top = round(y + h + m)
    bh = H - m - top
    shape = W / H                                   # Live's whole screen, as BODY shows it
    lw = bh * shape
    cw = W - 3 * m - lw
    if cw < bh * ZOOM_CAM_SHAPE:
        cw = bh * ZOOM_CAM_SHAPE
        lw = W - 3 * m - cw
    cw = min(cw, bh * 16 / 9)
    lh = lw / shape
    return {"crop": crop, "scale": k, "pos": (round(x), round(y)), "size": (w, h),
            "cam": (m, top, round(cw), bh),
            "live": (round(m + cw + m), round(top + (bh - lh) / 2), round(lw), round(lh)),
            "factor": k / k0}


def _zoom_line(box, lay):
    x0, y0, x1, y1 = box
    return (f"box ({x0},{y0})–({x1},{y1}), {x1 - x0}x{y1 - y0} of BODY's pixels · "
            f"{lay['factor']:.2f}x BODY, {lay['scale']:.2f}x the capture's own pixels"
            + ("" if lay["scale"] <= 1.0 else " (past native-sharp)"))


def _zoom_apply(o, box):
    """Put the box on ZOOM: the Screen item's crop, scale and place, and the cam's box.
    Both are ZOOM's own scene items -- no source and no other scene is touched."""
    lay = zoom_layout(box)
    (l, t, r, b), (x, y), k = lay["crop"], lay["pos"], lay["scale"]
    o.set_transform(ZOOM, "Screen", positionX=x, positionY=y, alignment=5, rotation=0.0,
                    scaleX=k, scaleY=k, boundsType="OBS_BOUNDS_NONE",
                    cropLeft=l, cropTop=t, cropRight=r, cropBottom=b, cropToBounds=False)
    cx, cy, cw, ch = lay["cam"]
    o.set_transform(ZOOM, "Webcam", positionX=cx, positionY=cy, alignment=5,
                    boundsType="OBS_BOUNDS_SCALE_OUTER", boundsAlignment=0,
                    boundsWidth=cw, boundsHeight=ch, cropToBounds=True)
    if ZOOM_LIVE in _items(o, ZOOM):
        lx, ly, lw, lh = lay["live"]
        o.set_transform(ZOOM, ZOOM_LIVE, positionX=lx, positionY=ly, alignment=5,
                        boundsType="OBS_BOUNDS_SCALE_INNER", boundsAlignment=0,
                        boundsWidth=lw, boundsHeight=lh, cropToBounds=False)
    return lay


def _zoom_shows(o, lay):
    """Does ZOOM's Screen show this layout now? The crop and scale decide the rest."""
    st = o.transform(ZOOM, "Screen")
    c = (st["cropLeft"], st["cropTop"], st["cropRight"], st["cropBottom"])
    return c == lay["crop"] and _near(st["scaleX"], lay["scale"], 0.001), c


def _zoom_follow(o=None):
    """Put the cursor's section's box on ZOOM: after every move of the cursor, and at
    TAKE once the title card is up. Only while OBS is not recording and ZOOM is not the
    program scene, so a box never jumps on air; it writes only ZOOM's own three items,
    and only when they show something else. Never raises: a move or a take must not
    fail on ZOOM. Says what happened -- "on", "shows", "on air", "recording", "no
    scene", "unreachable", or "failed: why" -- and leaves the saying to its caller."""
    mine = o is None
    try:
        if mine:
            try:
                o = Obs(timeout=2)
            except ObsError:
                return "unreachable"
        if o.call("GetRecordStatus")["outputActive"]:
            return "recording"
        sl = o.call("GetSceneList")
        if ZOOM not in {x["sceneName"] for x in sl["scenes"]}:
            return "no scene"
        if sl.get("currentProgramSceneName") == ZOOM:
            return "on air"
        box = zoom_box()
        if _zoom_shows(o, zoom_layout(box))[0]:
            return "shows"
        _zoom_apply(o, box)
        return "on"
    except Exception as e:
        return f"failed: {e}"
    finally:
        if mine and o is not None:
            o.close()


def _silent(o, scene):
    """Why a cut to `scene` would lose sound, or None: the mic and Live are scene items,
    so each must be in the scene, switched on, and the very source BODY carries."""
    its = {i["sourceName"]: i for i in
           o.call("GetSceneItemList", {"sceneName": scene})["sceneItems"]}
    body = {i["sourceName"]: i for i in
            o.call("GetSceneItemList", {"sceneName": DEFAULT_BODY})["sceneItems"]}
    for name in (MIC_SOURCE, PROGRAM_SOURCE):
        it = its.get(name)
        if it is None:
            return f"{scene} has no {name} — a cut to it would drop that track"
        if not it["sceneItemEnabled"]:
            return f"{name} is switched off in {scene} — a cut to it would drop that track"
        if name in body and it.get("sourceUuid") != body[name].get("sourceUuid"):
            return f"{scene}'s {name} is not the source BODY records"
    return None


def _zoom_silent(o):
    return _silent(o, ZOOM)


def _zoom_check(o, scenes, note, box_follows=False):
    """ZOOM's problems, as warnings: a take never waits on ZOOM. `box_follows` is TAKE,
    which puts the section's box on ZOOM itself once the card is up, so a box ZOOM does
    not show yet is not one to warn of."""
    if ZOOM not in scenes:
        return [f"no {ZOOM} scene — `rtm.py scenes` builds it; takes roll without it"]
    warn = []
    want = _items(o, DEFAULT_BODY) if DEFAULT_BODY in scenes else []
    got = _items(o, ZOOM)
    if ZOOM_LIVE not in got:
        warn.append(f"{ZOOM} has no whole-screen view of Live beside the cam — "
                    f"`rtm.py scenes` builds it")
    got = [n for n in got if n != ZOOM_LIVE]
    if got != want:
        warn.append(f"{ZOOM} carries {got}, expected {want} (the same sources as "
                    f"{DEFAULT_BODY}, in order) — `rtm.py scenes` repairs it")
    silent = _zoom_silent(o) if DEFAULT_BODY in scenes else None
    if silent:
        warn.append(silent + " — `rtm.py cut zoom` refuses until `rtm.py scenes` repairs it")
    if "Screen" not in got or "Webcam" not in got:
        return warn
    box = zoom_box()
    lay = zoom_layout(box)
    W, H = EXPECT["canvas"]
    st = o.transform(ZOOM, "Screen")
    c = (st["cropLeft"], st["cropTop"], st["cropRight"], st["cropBottom"])
    if not box_follows and (c != lay["crop"] or not _near(st["scaleX"], lay["scale"], 0.001)):
        warn.append(f"{ZOOM}'s Screen is crop{c} scale {st['scaleX']:.3f}, not this "
                    f"section's box, crop{lay['crop']} scale {lay['scale']:.3f} — TAKE "
                    f"puts it on, or a nudge")
    if not _near(st["scaleX"], st["scaleY"], 0.001):
        warn.append(f"{ZOOM}'s Screen is stretched ({st['scaleX']:.3f} x "
                    f"{st['scaleY']:.3f}) — `rtm.py zoom` puts it back")
    # the read-back width and height are the uncropped source times the scale
    px, py = st["positionX"], st["positionY"]
    pw = (st["sourceWidth"] - c[0] - c[2]) * st["scaleX"]
    ph = (st["sourceHeight"] - c[1] - c[3]) * st["scaleY"]
    if pw < ZOOM_MIN[0] or ph < ZOOM_MIN[1] or px < -1 or py < -1 \
            or px + pw > W + 1 or py + ph > H + 1:
        warn.append(f"{ZOOM}'s picture is {pw:.0f}x{ph:.0f} at ({px:.0f},{py:.0f}) — "
                    f"not inside the {W}x{H} frame")
    wt = o.transform(ZOOM, "Webcam")
    wx, wy, ww, wh = wt["positionX"], wt["positionY"], wt["boundsWidth"], wt["boundsHeight"]
    if wx < 0 or wy < 0 or wx + ww > W or wy + wh > H:
        warn.append(f"{ZOOM}'s Webcam {ww:.0f}x{wh:.0f} at ({wx:.0f},{wy:.0f}) is not "
                    f"inside the frame")
    if wt["boundsType"] != "OBS_BOUNDS_SCALE_OUTER" or not wt["cropToBounds"]:
        warn.append(f"{ZOOM}'s Webcam is not cropped to its box — it will spill")
    if wt["scaleX"] < 0:
        warn.append(f"{ZOOM}'s Webcam is mirrored — the LDN cap will read backwards")
    if px < wx + ww and wx < px + pw and py < wy + wh and wy < py + ph:
        warn.append(f"{ZOOM}'s Webcam covers part of the picture — `rtm.py zoom` puts "
                    f"it back")
    note(f"  {ZOOM:9s}  Screen  {_zoom_line(box, lay)}")
    note(f"  {ZOOM:9s}  Webcam  {ww:.0f}x{wh:.0f} at ({wx:.0f},{wy:.0f})")
    if ZOOM_LIVE in _items(o, ZOOM):
        lt = o.transform(ZOOM, ZOOM_LIVE)
        note(f"  {ZOOM:9s}  Live    {lt['boundsWidth']:.0f}x{lt['boundsHeight']:.0f} at "
             f"({lt['positionX']:.0f},{lt['positionY']:.0f}), the whole screen")
    return warn


# OPENER: the opening frame, and where a take starts, so Loudon talks from the first frame
# (2026-12-05): his face in a Loud'n Live look, the device he is about to read redrawn
# beside it, the device's name for a title. It is opener/opener.html as a browser source
# over the Webcam, with the mic and Live as scene items, as in every scene a take can be
# on. The page's header is its spec; its layouts block holds each layout's camera
# rectangle, which the Webcam item is given, so a rectangle lives in one place. OBS reads
# the page from disk through its own local-file scheme (http://absolute/<path>?<query>),
# so it needs no server and no network, and the panel being down never blanks it.
#
# Which layout a section wears is the series' choice, kept in the series file's "opener":
# a default, and a section's own under "sections" (Loudon, 2026-12-05: "we don't want to
# stay perfectly consistent throughout these, so save options"). A take always starts on
# OPENER (Loudon, 2026-12-05: "I don't see the need for the Title page anymore, we just
# jump right to the opener"). Like ZOOM it warns and never refuses: a missing or silent
# OPENER starts the take on its body, and says so. A section with no device art gets its layout without
# the device, and `rtm.py opener art NUM` makes the art.
#
# The series file's "opener", every key optional:
#   name      the series' name in full, the eyebrow ("Loudon Reads the Manual · Live 12")
#   mark      its abbreviation, beside it ("LDN RTM"); its letters are lit in the name
#   nicknames Loudon's other names, for the subtle text and the glitches only -- the ghost
#             burn, the board's maker mark, the cam window's tag, a word in a tear -- never
#             over the camera; which goes where is fixed per section
#   versions  the umbrella name's versions ("Loud’n Live", "Loudon Live", "LDN LVE"): with
#             the nicknames, what the glitches mess up, a different way every glitch
#             (Loudon, 2026-12-06: "every time it glitches it "messes up" the name")
#   layout    "split" | "field" | "night" -- the layouts in opener.html
#   glitches  "both" | "tear" | "scramble" | "off" -- never over the camera, whichever
#   kinds     {chapter: the line's word for what a section is, "midi effect"}; a chapter
#             without one says its own title
#   sections  {NUM: any of name, mark, nicknames, layout, glitches, and the device's own
#             bpm (its pattern's tempo) and strip ("A|B|C", night's settings strip)}
OPENER = "OPENER"
OPENER_SOURCE = "RTM Opener"               # the browser source in it
OPENER_DIR = HERE / "opener"
OPENER_PAGE = OPENER_DIR / "opener.html"
OPENER_ART = OPENER_DIR / "device"          # NUM-SLUG-trace.svg; NUM-SLUG-neon-trace.svg for night
OPENER_GLITCHES = ("both", "tear", "scramble", "off")
OPENER_LOAD = 1.2      # seconds a re-pointed page gets to load before its scene goes on air
OPENER_ITEMS = ("Webcam", OPENER_SOURCE, MIC_SOURCE, PROGRAM_SOURCE)   # bottom to top

# END: the frame a take closes on, and a cut of its own (Loudon, 2026-12-05: "we need ... a
# general ending card to cut to for ending", and "the end card we have now uses the old
# loud'n live look. lets make one that matches our new vibe"). It is the opener's page with
# &card=end, over the Webcam, with the mic and Live in the scene, so he can talk over it;
# STOP still cuts there and holds it END_HOLD before it stops. General: the same for every
# section, its words the series file's "end" block, its name, mark, nicknames and glitches
# the opener's unless "end" says otherwise. The old Loud'n Live image card (cards.py) stays
# in the scene, switched off, under the rest.
END = "END"
END_SOURCE = "RTM End"                     # the browser source in it
END_OLD = "RTM End Card"                   # the old image card, kept, off
END_ITEMS = ("Webcam", END_SOURCE, MIC_SOURCE, PROGRAM_SOURCE)          # bottom to top
END_WORDS = {"label": "END", "title": "Loud\u2019n Live", "line": "see you on the next page"}


def _opener_cfg():
    c = SERIES.get("opener")
    return c if isinstance(c, dict) else {}


def _opener_layouts():
    """{layout: {cam, sigil, device}} from the page's own layouts block; {} if it will not read."""
    try:
        m = re.search(r'<script type="application/json" id="layouts">(.*?)</script>',
                      OPENER_PAGE.read_text(encoding="utf-8"), re.S)
        lays = json.loads(m.group(1)) if m else {}
        return {k: v for k, v in lays.items() if isinstance(v, dict) and len(v.get("cam") or []) == 4}
    except (OSError, ValueError):
        return {}


def _opener_art(num, layout):
    """The section's device art for a layout -- night wears the neon trace -- or None."""
    if not OPENER_ART.is_dir():
        return None
    neon = layout == "night"
    for p in sorted(OPENER_ART.glob(f"{num}-*trace.svg")):
        if p.name.endswith("-neon-trace.svg") == neon:
            return p
    return None


def _art_cmd(num):
    return f"python3 rtm.py opener art {num}"


def opener_spec(r, part="", layout=None):
    """What OPENER shows for section `r`: its layout, start, glitches and device art, the
    camera rectangle, and the page's URL. A section's own choice in the series file wins
    over the series default; `layout` overrides both (for a look at another one)."""
    cfg = _opener_cfg()
    own = (cfg.get("sections") or {}).get(r["num"])
    own = own if isinstance(own, dict) else {}
    pick = lambda k, d: own.get(k, cfg.get(k, d))           # noqa: E731
    lays, warn = _opener_layouts(), []
    lay = layout or pick("layout", "split")
    if lay not in lays:
        warn.append(f"no opener layout {lay!r} (there are {', '.join(lays) or 'none: the page will not read'}) — split instead")
        lay = "split"
    gl = pick("glitches", "both")
    if gl not in OPENER_GLITCHES:
        warn.append(f"opener glitches {gl!r} is not one of {', '.join(OPENER_GLITCHES)} — both instead")
        gl = "both"
    art = _opener_art(r["num"], lay)
    ch = r["chapter"]
    kind = (cfg.get("kinds") or {}).get(ch) or str(CHAPTERS.get(ch, [""])[0]).lower()
    # the series' name in full and its mark: one full form and the abbreviation on every
    # frame, so viewers connect the two over time. Either may vary by section (Loudon,
    # 2026-12-05: "loudon reads the manual" "LDN RTM" "Loudon Live: Reads the Manual"
    # "Loudon Reads the Manual" and other variants are all ways to refer to this series).
    name, mark = pick("name", "") or SERIES_NAME, pick("mark", "")
    params = {"layout": lay, "num": f"{r['num']}{part}", "title": r["title"], "series": name}
    if mark:
        params["mark"] = mark
    else:
        warn.append("the opener has no mark beside the name in full — set \"mark\" in the series' opener")
    params.update(kind=kind, page=r.get("pdf_page") or "", glitches=gl)
    # his other names, for the subtle text and the glitches (Loudon, 2026-12-05: "on the
    # opener we can use other nicknames for me in the subtle text and glitches"); kept as
    # written -- noduoL is Loudon backwards. The page shuffles them by the section's number.
    nk = pick("nicknames", [])
    if not isinstance(nk, list):
        warn.append("opener nicknames is not a list — none used")
        nk = []
    nicks = [str(x).replace("|", " ").strip() for x in nk if str(x).replace("|", " ").strip()]
    if nicks:
        params["nicks"] = "|".join(nicks)
    versions = _names(pick("versions", []))
    if versions:
        params["versions"] = "|".join(versions)
    if art:
        params["device"] = art.relative_to(OPENER_DIR).as_posix()
    for k in ("bpm", "strip"):          # the device's own: its tempo, night's strip of settings
        if own.get(k) not in (None, ""):
            params[k] = str(own[k])
    query = urlencode(params, quote_via=quote)
    return {"num": r["num"], "part": part, "title": r["title"], "layout": lay,
            "glitches": gl, "name": name, "mark": mark, "nicknames": nicks, "versions": versions,
            "art": str(art) if art else None,
            "art_cmd": None if art else _art_cmd(r["num"]),
            "cam": (lays.get(lay) or {}).get("cam"), "page": str(OPENER_PAGE), "query": query,
            "url": "http://absolute" + quote(str(OPENER_PAGE)) + "?" + query, "warn": warn}


def _names(v):
    """A series-file list of names, as the page reads one: strings, no "|", none empty."""
    return [s for s in (str(x).replace("|", " ").strip() for x in (v if isinstance(v, list) else [])) if s]


def _opener_line(sp):
    """One line on what OPENER shows for a section."""
    art = ("device art" if sp["art"] else
           f"no device art — the layout without the device; `{sp['art_cmd']}` makes it")
    return f"OPENER {sp['layout']} · {sp['name']} [{sp['mark']}] · {art}"


def _opener_apply(o, sp, scene=OPENER, source=OPENER_SOURCE):
    """Put a section's opener on OPENER: the page's URL on the browser source, the layout's
    camera rectangle on OPENER's Webcam item. Writes only what differs; True when the page
    was re-pointed (and so is loading). END's card goes on END the same way."""
    cur = o.call("GetInputSettings", {"inputName": source})["inputSettings"]
    moved = cur.get("url") != sp["url"]
    if moved:
        o.call("SetInputSettings", {"inputName": source, "inputSettings": {"url": sp["url"]}})
    x, y, w, h = sp["cam"]
    wt = o.transform(scene, "Webcam")
    if not (_near(wt["positionX"], x) and _near(wt["positionY"], y) and _near(wt["boundsWidth"], w)
            and _near(wt["boundsHeight"], h) and wt["boundsType"] == "OBS_BOUNDS_SCALE_OUTER"
            and wt["cropToBounds"] and wt["alignment"] == 5 and wt["boundsAlignment"] == 0):
        o.set_transform(scene, "Webcam", positionX=x, positionY=y, alignment=5, rotation=0.0,
                        boundsType="OBS_BOUNDS_SCALE_OUTER", boundsAlignment=0,
                        boundsWidth=w, boundsHeight=h, cropToBounds=True)
    return moved


def _end_cfg():
    c = SERIES.get("end")
    return c if isinstance(c, dict) else {}


def end_spec():
    """What END shows: the end card, general -- no section in it. The series' "end" block
    wins over its opener block for the layout, name, mark, nicknames, versions and glitches."""
    cfg, oc = _end_cfg(), _opener_cfg()
    pick = lambda k, d: cfg.get(k, oc.get(k, d))            # noqa: E731
    lays, warn = _opener_layouts(), []
    lay = pick("layout", "split")
    if lay not in lays:
        warn.append(f"no layout {lay!r} for the end card — split instead")
        lay = "split"
    gl = pick("glitches", "both")
    if gl not in OPENER_GLITCHES:
        warn.append(f"end glitches {gl!r} is not one of {', '.join(OPENER_GLITCHES)} — both instead")
        gl = "both"
    name, mark = pick("name", "") or SERIES_NAME, pick("mark", "")
    words = {k: str(cfg.get(k, d)) for k, d in END_WORDS.items()}
    params = {"layout": lay, "card": "end", "num": words["label"], "title": words["title"],
              "line": words["line"], "series": name}
    if mark:
        params["mark"] = mark
    params["glitches"] = gl
    nk = pick("nicknames", [])
    nicks = [str(x).replace("|", " ").strip() for x in (nk if isinstance(nk, list) else [])
             if str(x).replace("|", " ").strip()]
    if nicks:
        params["nicks"] = "|".join(nicks)
    versions = _names(pick("versions", []))
    if versions:
        params["versions"] = "|".join(versions)
    query = urlencode(params, quote_via=quote)
    return {"layout": lay, "glitches": gl, "name": name, "mark": mark, "nicknames": nicks,
            "versions": versions, "words": words, "cam": (lays.get(lay) or {}).get("cam"), "query": query,
            "url": "http://absolute" + quote(str(OPENER_PAGE)) + "?" + query, "warn": warn}


def _end_line(sp):
    w = sp["words"]
    return (f"END {sp['layout']} · [{w['label']}] {w['title']} · \"{w['line']}\" · "
            f"{sp['name']} [{sp['mark']}]")


def _end_unusable(o, scenes):
    """Why END would not be the end card with sound, or None. STOP cuts there regardless."""
    if END not in scenes:
        return f"no {END} scene — `rtm.py scenes` builds it"
    got = _items(o, END)
    missing = [n for n in ("Webcam", END_SOURCE) if n not in got]
    if missing:
        return f"{END} is still the old card (no {' or '.join(missing)}) — `rtm.py scenes` builds the new one"
    return _silent(o, END)


def _end_check(o, scenes, note):
    sp = end_spec()
    warn = list(sp["warn"])
    why = _end_unusable(o, scenes)
    if why:
        warn.append(why)
    elif o.transform(END, "Webcam")["scaleX"] < 0:
        warn.append(f"{END}'s Webcam is mirrored — the LDN cap will read backwards")
    note(f"  {END:9s}  {_end_line(sp)}")
    return warn


def _end_build(o):
    """Build or repair END as the end card. Its items, bottom to top: the old image card if
    it is there (kept, switched off), the Webcam, the page, the mic, Live -- the very
    sources BODY carries, the mic and Live on as BODY has them. Adds what is missing,
    resets what drifted, removes nothing; touches no other scene."""
    scenes = {x["sceneName"] for x in o.call("GetSceneList")["scenes"]}
    if END not in scenes:
        o.call("CreateScene", {"sceneName": END})
        print(f"  + scene {END}")
    sp = end_spec()
    W, H = EXPECT["canvas"]
    page = {"url": sp["url"], "width": W, "height": H, "fps_custom": False, "reroute_audio": False,
            "shutdown": False, "restart_when_active": False}
    kinds = {i["inputName"]: i["inputKind"] for i in o.call("GetInputList")["inputs"]}
    if END_SOURCE not in kinds:
        o.call("CreateInput", {"sceneName": END, "inputName": END_SOURCE,
                               "inputKind": "browser_source", "inputSettings": page,
                               "sceneItemEnabled": True})
        print(f"  + {END}: {END_SOURCE} (browser source, {W}x{H})")
    elif kinds[END_SOURCE] != "browser_source":
        print(f"  ! {END_SOURCE} is a {kinds[END_SOURCE]}, not a browser source — rename it in OBS")
        return 1
    else:
        o.call("SetInputSettings", {"inputName": END_SOURCE, "inputSettings": page})
    body = {i["sourceName"]: i for i in
            o.call("GetSceneItemList", {"sceneName": DEFAULT_BODY})["sceneItems"]}
    for name in END_ITEMS:
        if name not in _items(o, END):
            o.call("CreateSceneItem", {"sceneName": END, "sourceName": name})
            print(f"  + {END}: {name}")
    o.set_transform(END, END_SOURCE, positionX=0, positionY=0, alignment=5, rotation=0.0,
                    scaleX=1.0, scaleY=1.0, boundsType="OBS_BOUNDS_NONE",
                    cropLeft=0, cropTop=0, cropRight=0, cropBottom=0)
    base = 0
    if END_OLD in _items(o, END):
        iid = o.item_id(END, END_OLD)
        o.call("SetSceneItemEnabled", {"sceneName": END, "sceneItemId": iid, "sceneItemEnabled": False})
        o.call("SetSceneItemIndex", {"sceneName": END, "sceneItemId": iid, "sceneItemIndex": 0})
        base = 1
    for k, name in enumerate(END_ITEMS):
        iid = o.item_id(END, name)
        on = body[name]["sceneItemEnabled"] if name in body else True
        o.call("SetSceneItemEnabled", {"sceneName": END, "sceneItemId": iid, "sceneItemEnabled": on})
        o.call("SetSceneItemIndex", {"sceneName": END, "sceneItemId": iid, "sceneItemIndex": base + k})
    _opener_apply(o, sp, END, END_SOURCE)
    extra = [n for n in _items(o, END) if n not in END_ITEMS and n != END_OLD]
    if extra:
        print(f"  ! {END} also carries {extra} -- left alone")
    x, y, w, h = sp["cam"]
    print(f"  {END:9s}  the end card · {sp['layout']} · Webcam {w}x{h} at ({x},{y})"
          + (f" · {END_OLD} kept, off" if base else ""))
    print(f"  {END:9s}  {_end_line(sp)}")
    why = _end_unusable(o, scenes | {END})
    if why:
        print(f"  ! {why}")
    return 1 if why else 0


def _opener_follow(o=None, force=False):
    """Put the cursor's section's opener on OPENER: after every move of the cursor, and at
    TAKE before the roll. Never while OBS records; never while OPENER is on air unless
    `force` (TAKE, before it rolls, and an idle cut to OPENER). Never raises. Says what
    happened -- "on" (re-pointed, loading), "shows", "on air", "recording", "no scene",
    "unreachable", or "failed: why"."""
    mine = o is None
    try:
        if mine:
            try:
                o = Obs(timeout=2)
            except ObsError:
                return "unreachable"
        if o.call("GetRecordStatus")["outputActive"]:
            return "recording"
        sl = o.call("GetSceneList")
        if OPENER not in {x["sceneName"] for x in sl["scenes"]}:
            return "no scene"
        if sl.get("currentProgramSceneName") == OPENER and not force:
            return "on air"
        s, _rs, r = current()
        return "on" if _opener_apply(o, opener_spec(r, s["part"])) else "shows"
    except Exception as e:
        return f"failed: {e}"
    finally:
        if mine and o is not None:
            o.close()


def _opener_unusable(o, scenes):
    """Why a take cannot start on OPENER, or None."""
    if OPENER not in scenes:
        return f"no {OPENER} scene — `rtm.py opener scene` builds it"
    got = _items(o, OPENER)
    missing = [n for n in ("Webcam", OPENER_SOURCE) if n not in got]
    if missing:
        return f"{OPENER} has no {' or '.join(missing)} — `rtm.py opener scene` repairs it"
    return _silent(o, OPENER)


def _opener_check(o, scenes, note):
    """OPENER's problems, as warnings: a take never waits on it, it starts on its body instead."""
    s, _rs, r = current()
    sp = opener_spec(r, s["part"])
    warn = list(sp["warn"])
    why = _opener_unusable(o, scenes)
    if why:
        warn.append(f"{why}; until then a take starts on its body")
    if OPENER in scenes and "Webcam" in _items(o, OPENER):
        if o.transform(OPENER, "Webcam")["scaleX"] < 0:
            warn.append(f"{OPENER}'s Webcam is mirrored — the LDN cap will read backwards")
    note(f"  {OPENER:9s}  {_opener_line(sp)}")
    return warn


def _opener_build(o):
    """Build or repair OPENER and put the cursor's section on it. Its items, bottom to top:
    the Webcam, the page, the mic, Live -- the very sources BODY carries for the three it
    shares, the mic and Live switched on as BODY has them. Adds what is missing, resets
    what drifted, removes nothing; touches no other scene."""
    scenes = {x["sceneName"] for x in o.call("GetSceneList")["scenes"]}
    if OPENER not in scenes:
        o.call("CreateScene", {"sceneName": OPENER})
        print(f"  + scene {OPENER}")
    s, _rs, r = current()
    sp = opener_spec(r, s["part"])
    W, H = EXPECT["canvas"]
    page = {"url": sp["url"], "width": W, "height": H, "fps_custom": False, "reroute_audio": False,
            # kept loaded while off air, so a take's first frame is the page, not its loading
            "shutdown": False, "restart_when_active": False}
    kinds = {i["inputName"]: i["inputKind"] for i in o.call("GetInputList")["inputs"]}
    if OPENER_SOURCE not in kinds:
        o.call("CreateInput", {"sceneName": OPENER, "inputName": OPENER_SOURCE,
                               "inputKind": "browser_source", "inputSettings": page,
                               "sceneItemEnabled": True})
        print(f"  + {OPENER}: {OPENER_SOURCE} (browser source, {W}x{H})")
    elif kinds[OPENER_SOURCE] != "browser_source":
        print(f"  ! {OPENER_SOURCE} is a {kinds[OPENER_SOURCE]}, not a browser source — rename it in OBS")
        return 1
    else:
        o.call("SetInputSettings", {"inputName": OPENER_SOURCE, "inputSettings": page})
    body = {i["sourceName"]: i for i in
            o.call("GetSceneItemList", {"sceneName": DEFAULT_BODY})["sceneItems"]}
    for name in OPENER_ITEMS:
        if name not in _items(o, OPENER):
            o.call("CreateSceneItem", {"sceneName": OPENER, "sourceName": name})
            print(f"  + {OPENER}: {name}")
    o.set_transform(OPENER, OPENER_SOURCE, positionX=0, positionY=0, alignment=5, rotation=0.0,
                    scaleX=1.0, scaleY=1.0, boundsType="OBS_BOUNDS_NONE",
                    cropLeft=0, cropTop=0, cropRight=0, cropBottom=0)
    for k, name in enumerate(OPENER_ITEMS):
        iid = o.item_id(OPENER, name)
        on = body[name]["sceneItemEnabled"] if name in body else True
        o.call("SetSceneItemEnabled", {"sceneName": OPENER, "sceneItemId": iid, "sceneItemEnabled": on})
        o.call("SetSceneItemIndex", {"sceneName": OPENER, "sceneItemId": iid, "sceneItemIndex": k})
    _opener_apply(o, sp)
    extra = [n for n in _items(o, OPENER) if n not in OPENER_ITEMS]
    if extra:
        print(f"  ! {OPENER} also carries {extra} -- left alone")
    x, y, w, h = sp["cam"]
    print(f"  {OPENER:9s}  {sp['num']}{sp['part']} {sp['title']} · {sp['layout']} · Webcam {w}x{h} at ({x},{y})")
    print(f"  {OPENER:9s}  {_opener_line(sp)}")
    why = _opener_unusable(o, scenes | {OPENER})
    if why:
        print(f"  ! {why}")
    return 1 if why else 0


def check(o=None, quiet=False, box_follows=False):
    """Verify the rig. Returns a list of problems; empty means ready. `box_follows`: the
    caller (TAKE) puts the section's box on ZOOM itself, after this."""
    bad, note = [], (lambda m: None if quiet else print(m))
    own = o is None
    if own:
        o = Obs()
    try:
        v = o.call("GetVersion")
        note(f"  OBS {v['obsVersion']} · websocket {v['obsWebSocketVersion']}")

        vs = o.call("GetVideoSettings")
        got = (vs["baseWidth"], vs["baseHeight"])
        out = (vs["outputWidth"], vs["outputHeight"])
        if got != EXPECT["canvas"] or out != EXPECT["canvas"]:
            bad.append(f"canvas is {got} / output {out}, expected {EXPECT['canvas']}")
        note(f"  canvas {got[0]}x{got[1]} · output {out[0]}x{out[1]} · "
             f"{vs['fpsNumerator']//vs['fpsDenominator']}fps")

        scenes = {s["sceneName"] for s in o.call("GetSceneList")["scenes"]}
        missing = EXPECT["scenes"] - scenes
        if missing:
            bad.append(f"missing scenes: {sorted(missing)} — `rtm.py scenes` builds them")

        si = o.call("GetInputSettings", {"inputName": "Screen"})["inputSettings"]
        if si.get("type") != 2 or si.get("application") != "com.ableton.live":
            bad.append("Screen is not Application Capture on com.ableton.live "
                       "— other windows will record on top of Live")

        # every body scene carries the same sources -- the mics included, or a cut
        # to BODY CLIP would cut the voice with it
        want_items = _items(o, DEFAULT_BODY) if DEFAULT_BODY in scenes else []
        for body, spec in BODIES.items():
            if body not in scenes:
                continue
            got_items = _items(o, body)
            if got_items != want_items:
                bad.append(f"{body} carries {got_items}, expected {want_items} "
                           f"(the same sources as {DEFAULT_BODY}, in order)")

            st = o.transform(body, "Screen")
            c = (st["cropLeft"], st["cropTop"], st["cropRight"], st["cropBottom"])
            if c != EXPECT["screen"]["crop"]:
                bad.append(f"{body}: Screen crop {c}, expected {EXPECT['screen']['crop']}")
            if not _near(st["scaleX"], 0.5, 0.001):
                bad.append(f"{body}: Screen scale {st['scaleX']:.4f}, expected 0.5")
            if (st["positionX"], st["positionY"]) != EXPECT["screen"]["pos"]:
                bad.append(f"{body}: Screen at ({st['positionX']:.0f},{st['positionY']:.0f}), "
                           f"expected {EXPECT['screen']['pos']}")
            msg = (f"Screen source {st['sourceWidth']:.0f}x{st['sourceHeight']:.0f} "
                   f"— display mode changed; re-measure the frame")
            if (st["sourceWidth"], st["sourceHeight"]) != EXPECT["screen"]["source"] \
                    and msg not in bad:
                bad.append(msg)       # one source, so one line, however many bodies
            note(f"  {body:9s}  Screen  crop{c} scale {st['scaleX']:.3f} src "
                 f"{st['sourceWidth']:.0f}x{st['sourceHeight']:.0f}")

            wt = o.transform(body, "Webcam")
            (px, py), (bw, bh) = spec["pos"], spec["bounds"]
            if not (_near(wt["positionX"], px) and _near(wt["positionY"], py)
                    and _near(wt["boundsWidth"], bw) and _near(wt["boundsHeight"], bh)):
                bad.append(f"{body}: Webcam {wt['boundsWidth']:.0f}x{wt['boundsHeight']:.0f} "
                           f"at ({wt['positionX']:.0f},{wt['positionY']:.0f}), expected "
                           f"{bw}x{bh} at ({px},{py}) — the Info View in {spec['view']} "
                           f"View would show past the cam")
            if wt["boundsType"] != "OBS_BOUNDS_SCALE_OUTER":
                bad.append(f"{body}: Webcam bounds type {wt['boundsType']}, "
                           f"expected OBS_BOUNDS_SCALE_OUTER")
            if not wt["cropToBounds"]:
                bad.append(f"{body}: Webcam cropToBounds is off — the cam will spill past its box")
            if wt["scaleX"] < 0:
                bad.append(f"{body}: Webcam is mirrored — the LDN cap will read backwards")
            note(f"  {body:9s}  Webcam  {wt['boundsWidth']:.0f}x{wt['boundsHeight']:.0f} "
                 f"at ({wt['positionX']:.0f},{wt['positionY']:.0f})  "
                 f"for Live's {spec['view']} View")

        # ZOOM warns and never refuses. A missing one is said only when asked; a
        # broken one is said even to TAKE, because it bites at the cut, mid-take.
        for w in _zoom_check(o, scenes, note, box_follows):
            if not quiet or ZOOM in scenes:
                print(f"  ! warning: {w}")
        # OPENER likewise: a broken one is said to TAKE, which then starts on its body
        for w in _opener_check(o, scenes, note):
            if not quiet or OPENER in scenes:
                print(f"  ! warning: {w}")
        # END likewise: STOP cuts there whatever it is; the warning says what it would lack
        if END in scenes:
            for w in _end_check(o, scenes, note):
                print(f"  ! warning: {w}")

        for name, want_track in ((MIC_SOURCE, 1), (PROGRAM_SOURCE, 2)):
            r = o.call("GetInputAudioTracks", {"inputName": name}, tolerate=True)
            if r:
                on = [int(k) for k, v in r["inputAudioTracks"].items() if v]
                if on != [want_track]:
                    bad.append(f"{name} records on tracks {on}, expected [{want_track}]")
            # the device itself, not just the routing — a missing interface is silent,
            # and silence is only discovered after the day is recorded
            si = o.call("GetInputSettings", {"inputName": name}, tolerate=True)
            dev = (si or {}).get("inputSettings", {}).get("device_id", "")
            if AUDIO_DEVICE_HINT.lower() not in dev.lower():
                bad.append(f"{name} is on device {dev!r}, expected one matching "
                           f"{AUDIO_DEVICE_HINT!r} — is the interface connected?")
            note(f"  {name:18s} track {on}  device {dev.split(':')[1] if ':' in dev else dev}")

        if o.call("GetRecordStatus")["outputActive"]:
            bad.append("OBS is already recording")

        # TAKE points OBS at the rig's own staging folder before it rolls, so OBS's
        # folder is reported, not required: a missing one is what dropped every take
        # on 2026-12-04 ("bad output path", when ~/Movies/Second Class/ went away).
        folder, there = _record_dir(o)
        ours = bool(folder) and Path(folder) == _staging()
        note(f"  recording into {folder}" + ("" if ours else
             f"  (TAKE points OBS at {_staging()})"))

        # Exeldro's Record Rename plugin asks for a filename when a recording stops.
        # Here STOP names the take, and an answer typed before STOP's move can rename
        # the file out from under it, so the take goes unfiled. Switched off for this
        # profile on 2026-12-04; a warning, not a refusal, because it only bites if
        # answered fast. Printed even when quiet, so TAKE says it too.
        rr = o.call("GetProfileParameter", {"parameterCategory": "RecordRename",
                                            "parameterName": "RenameRecord"}, tolerate=True)
        rr = rr or {}
        # a profile that never saved the setting gets the plugin's default, which is on
        if (rr.get("parameterValue") or rr.get("defaultParameterValue")) == "true":
            print("  ! warning: OBS's Record Rename plugin will ask for a filename at STOP "
                  "-- the rig names takes itself; untick Tools → Record Rename → Record")

        note("  Live display zoom must be 150% (Cmd , → Display & Input)")
    finally:
        if own:
            o.close()

    if not quiet:
        print("\n  READY" if not bad else "\n  NOT READY:")
        for b in bad:
            print(f"    ! {b}")
    return bad


def _staging():
    """Where OBS writes a take while it rolls: a hidden folder inside the series' takes,
    set on OBS at every TAKE. Nothing outside the rig can go missing, STOP's move
    stays on one drive, and a series whose takes live on another drive records there
    with no second setting. `scan` reads only the files at the top of TAKES, so a
    take is never counted while it is still being written."""
    return TAKES / ".recording"


def _record_dir(o):
    """OBS's record folder, and whether it is there. A missing folder makes StartRecord
    answer success and then fail ("bad output path") with an error box in OBS."""
    d = (o.call("GetRecordDirectory", tolerate=True) or {}).get("recordDirectory") or ""
    return d, bool(d) and Path(d).is_dir()


def cmd_check(_):
    print("preflight:")
    return 1 if check() else 0


def cmd_scenes(_):
    """Build or repair the body scenes, ZOOM and OPENER over the socket, then check.

    BODY is the source of truth for what a body scene carries: every other body, and
    ZOOM, is given the same sources in the same order (the mics included), each
    item's transform, visibility and lock copied from BODY, and then every body's cam
    is set to its own box from BODIES and ZOOM is set to the zoom box. Safe to run
    again: it adds what is missing and resets what drifted, and removes nothing -- an
    extra source is reported, not deleted. Never hand-edit the scene JSON instead
    ([[OBS]] § Gotchas).
    """
    with Obs() as o:
        if o.call("GetRecordStatus")["outputActive"]:
            print("OBS is recording -- not touching scenes mid-take")
            return 1
        scenes = {s["sceneName"] for s in o.call("GetSceneList")["scenes"]}
        if DEFAULT_BODY not in scenes:
            print(f"no {DEFAULT_BODY} scene to build from")
            return 1
        src = sorted(o.call("GetSceneItemList", {"sceneName": DEFAULT_BODY})["sceneItems"],
                     key=lambda i: i["sceneItemIndex"])
        names = [i["sourceName"] for i in src]
        for body in [*BODIES, ZOOM]:
            if body == DEFAULT_BODY:
                continue
            _like_body(o, body, scenes, src, names)
        for body, spec in BODIES.items():
            (px, py), (bw, bh) = spec["pos"], spec["bounds"]
            o.set_transform(body, "Webcam", positionX=px, positionY=py,
                            boundsType="OBS_BOUNDS_SCALE_OUTER",
                            boundsWidth=bw, boundsHeight=bh, cropToBounds=True)
            print(f"  {body:9s}  Webcam {bw}x{bh} at ({px},{py})  for Live's {spec['view']} View")
        _zoom_live_build(o, scenes)
        box = zoom_box()
        lay = _zoom_apply(o, box)
        cx, cy, cw, ch = lay["cam"]
        lx, ly, lw, lh = lay["live"]
        print(f"  {ZOOM:9s}  Screen {_zoom_line(box, lay)}")
        print(f"  {ZOOM:9s}  Webcam {cw}x{ch} at ({cx},{cy}), clear of the picture")
        print(f"  {ZOOM:9s}  Live   {lw}x{lh} at ({lx},{ly}), the whole screen beside the cam")
        _opener_build(o)
        _end_build(o)
        print("preflight:")
        return 1 if check(o) else 0


def _like_body(o, scene, scenes, src, names):
    """Give `scene` BODY's sources in BODY's order -- the very sources, not copies --
    each with BODY's transform, visibility and lock; create the scene if it is not in
    `scenes`. `src` is BODY's item list, `names` its source names. Removes nothing."""
    if scene not in scenes:
        o.call("CreateScene", {"sceneName": scene})
        print(f"  + scene {scene}")
    for it in src:
        name = it["sourceName"]
        if name not in _items(o, scene):
            o.call("CreateSceneItem", {"sceneName": scene, "sourceName": name})
            print(f"  + {scene}: {name}")
        tf = o.transform(DEFAULT_BODY, name)
        keep = {k: tf[k] for k in SETTABLE if k in tf}
        if tf.get("boundsType") == "OBS_BOUNDS_NONE":
            keep.pop("boundsWidth", None)     # the socket refuses a 0 box
            keep.pop("boundsHeight", None)
        o.set_transform(scene, name, **keep)
        iid = o.item_id(scene, name)
        o.call("SetSceneItemEnabled", {"sceneName": scene, "sceneItemId": iid,
                                       "sceneItemEnabled": it["sceneItemEnabled"]})
        o.call("SetSceneItemLocked", {"sceneName": scene, "sceneItemId": iid,
                                      "sceneItemLocked": it["sceneItemLocked"]})
        o.call("SetSceneItemIndex", {"sceneName": scene, "sceneItemId": iid,
                                     "sceneItemIndex": it["sceneItemIndex"]})
    extra = [n for n in _items(o, scene) if n not in names
             and not (scene == ZOOM and n == ZOOM_LIVE)]
    if extra:
        print(f"  ! {scene} also carries {extra} -- left alone")


def _zoom_live_build(o, scenes):
    """ZOOM_LIVE, and ZOOM carrying it: a scene holding BODY's Screen and nothing else,
    with BODY's transform, so it shows what BODY shows; ZOOM carries it just above its
    own Screen, and _zoom_apply places it. Removes nothing."""
    if ZOOM_LIVE not in scenes:
        o.call("CreateScene", {"sceneName": ZOOM_LIVE})
        print(f"  + scene {ZOOM_LIVE}")
    if "Screen" not in _items(o, ZOOM_LIVE):
        o.call("CreateSceneItem", {"sceneName": ZOOM_LIVE, "sourceName": "Screen"})
        print(f"  + {ZOOM_LIVE}: Screen")
    tf = o.transform(DEFAULT_BODY, "Screen")
    keep = {k: tf[k] for k in SETTABLE if k in tf}
    if tf.get("boundsType") == "OBS_BOUNDS_NONE":
        keep.pop("boundsWidth", None)
        keep.pop("boundsHeight", None)
    o.set_transform(ZOOM_LIVE, "Screen", **keep)
    extra = [n for n in _items(o, ZOOM_LIVE) if n != "Screen"]
    if extra:
        print(f"  ! {ZOOM_LIVE} also carries {extra} -- left alone")
    if ZOOM_LIVE not in _items(o, ZOOM):
        o.call("CreateSceneItem", {"sceneName": ZOOM, "sourceName": ZOOM_LIVE})
        print(f"  + {ZOOM}: {ZOOM_LIVE}")
    o.call("SetSceneItemIndex", {"sceneName": ZOOM, "sceneItemId": o.item_id(ZOOM, ZOOM_LIVE),
                                 "sceneItemIndex": 1})


def cmd_zoom(a):
    """No argument: the cursor's section's box -- its own, or the default when it has
    none -- what ZOOM makes of it, and whether ZOOM shows it. A move nudges that box,
    keeps it as the section's own in the state file and puts it on ZOOM; `reset`
    forgets the section's own, so it has the default again. A part shares its
    section's box. Refused while ZOOM is on air in a take, where every step would be
    recorded as a jump: cut to the body, move it, cut back. With OBS shut the box is
    only saved."""
    if len(a) > 1 or (a and a[0] not in ZOOM_MOVES):
        print("zoom [" + " | ".join(ZOOM_MOVES) + "] — this section's ZOOM box; "
              "no argument shows it")
        return 1
    num = current()[2]["num"]
    own = _zoom_own(num)
    box = own or ZOOM_BOX
    try:
        o = Obs(timeout=2)
    except ObsError:
        o = None
    try:
        there = rec = on_air = False
        if o:
            sl = o.call("GetSceneList")
            there = ZOOM in {x["sceneName"] for x in sl["scenes"]}
            on_air = sl.get("currentProgramSceneName") == ZOOM
            rec = o.call("GetRecordStatus")["outputActive"]
        if not a:
            lay = zoom_layout(box)
            print(f"zoom {num}: " + ("its own box" if own else
                                     f"the default box — {num} has none of its own")
                  + f", {lay['factor']:.2f}x BODY")
            print(f"  {_zoom_line(box, lay)}")
            print(f"  crop on the Screen source (left, top, right, bottom): {lay['crop']}")
            if not o:
                print("  OBS is not running")
            elif not there:
                print(f"  no {ZOOM} scene yet — `rtm.py scenes` builds it with this box")
            else:
                shows, c = _zoom_shows(o, lay)
                if shows:
                    print(f"  {ZOOM} shows it" + (", on air now" if on_air else ""))
                else:
                    print(f"  {ZOOM} shows crop{c} instead — " +
                          ("it is on air, so it keeps that until TAKE or a nudge"
                           if on_air else "TAKE puts this box on it, or a nudge"))
            return 0
        if rec and on_air:
            print(f"{ZOOM} is on air in a take — the move would be recorded. "
                  f"`rtm.py cut body`, move the box, `rtm.py cut zoom`")
            return 1
        new = _zoom_moved(box, a[0])
        if new == box and a[0] != "reset":
            print(f"zoom {a[0]}: the box is at the edge of the screen, or as small as it "
                  f"goes — nothing moved")
            return 0
        _zoom_save(num, None if a[0] == "reset" else new)
        lay = _zoom_apply(o, new) if o and there else zoom_layout(new)
        print(f"zoom {a[0]} on {num}: {_zoom_line(new, lay)}"
              + (" — the default" if a[0] == "reset" else ""))
        if o and there:
            print(f"  on {ZOOM}" + (", on air" if on_air else ""))
        elif not o:
            print(f"  saved; OBS is not running — it goes on {ZOOM} at the next move "
                  f"or TAKE")
        else:
            print(f"  saved; no {ZOOM} scene yet — `rtm.py scenes` builds it with this box")
        return 0
    finally:
        if o:
            o.close()


OPENER_USAGE = """opener [NUM] [--layout split|field|night] [--json]
                         what OPENER shows for a section, the cursor's when none
                         is named: layout, start, device art, the camera's box,
                         and the page's URL
opener scene             build or repair OPENER, then put the cursor's section on it
opener art [NUM] [--out DIR] [--force]
                         a section's device art, from the screenshot that opens
                         its pages in the manual: the Worn Broadcast trace and
                         Night Signal's neon one, into opener/device/"""


def cmd_opener(a):
    """The opening frame: show a section's, build the scene, or make a section's device art."""
    a = list(a)
    sub = a.pop(0) if a and a[0] in ("scene", "art") else None
    flags = {f for f in a if f in ("--json", "--force")}
    opt = {}
    for k in ("--layout", "--out"):
        if k in a:
            i = a.index(k)
            if i + 1 >= len(a):
                print(OPENER_USAGE)
                return 1
            opt[k] = a[i + 1]
            del a[i:i + 2]
    rest = [x for x in a if x not in flags]
    if len(rest) > 1 or (sub == "scene" and (rest or flags or opt)) \
            or (sub != "art" and ("--out" in opt or "--force" in flags)) \
            or (sub is not None and ("--json" in flags or "--layout" in opt)):
        print(OPENER_USAGE)
        return 1
    s, rs = state(), rows()
    if rest:
        got = _addr(rest[0], rs)
        if not got:
            return 1
        r, part = rs[got[0]], got[1]
    else:
        r, part = rs[min(s["index"], len(rs) - 1)], s["part"]

    if sub == "scene":
        with Obs() as o:
            if o.call("GetRecordStatus")["outputActive"]:
                print("OBS is recording -- not touching scenes mid-take")
                return 1
            return _opener_build(o)

    if sub == "art":
        if _busy():
            return 1
        if not MANUAL or not MANUAL.exists():
            print(f"no source document on disk ({MANUAL}) — the art is cut from its screenshots")
            return 1
        out = Path(opt["--out"]).expanduser() if "--out" in opt else OPENER_ART
        have = [p.name for p in sorted(out.glob(f"{r['num']}-*trace.svg"))] if out.is_dir() else []
        if have and "--force" not in flags:
            print(f"{r['num']} has its art already: {', '.join(have)} — --force makes it again")
            return 0
        page = _int(r.get("pdf_page"))
        if page is None:
            print(f"{r['num']} has no page in the checklist — no screenshot to start from")
            return 1
        cmd = [sys.executable, str(OPENER_DIR / "art.py"), "--pdf", str(MANUAL), "--num", r["num"],
               "--title", r["title"], "--page", str(page), "--pages", str(r["span"] or 1),
               "--out", str(out)]
        print(f"device art for {r['num']}  {r['title']}, from page {page} on ({r['span'] or 1} pages)",
              flush=True)
        return subprocess.run(cmd).returncode

    sp = opener_spec(r, part, opt.get("--layout"))
    if "--json" in flags:
        print(json.dumps(sp, indent=2))
        return 0
    print(f"{r['num']}{part}  {r['title']}")
    print(f"    {_opener_line(sp)}")
    for w in sp["warn"]:
        print(f"    ! {w}")
    x, y, w, h = sp["cam"]
    print(f"    camera {w}x{h} at ({x},{y}) · glitches {sp['glitches']}")
    print(f"    {sp['url']}")
    st = _opener_follow() if not rest and "--layout" not in opt else None
    if st in ("on", "shows"):
        print(f"    {OPENER} shows it" + (" (re-pointed just now)" if st == "on" else ""))
    elif st:
        print(f"    {OPENER}: {st}")
    return 0


def cmd_setup(_):
    """Size and place Live's main window.

    Not `window 1` — AppleScript's window order is not stable, and Live keeps small
    floating palettes that can sort first (a 66x20 one did, and got resized instead
    of the main window on the rig's first real use). Pick by largest area.
    """
    x, y, w, h = WINDOW
    script = f'''tell application "Live" to activate
delay 0.5
tell application "System Events" to tell process "Live"
    set best to missing value
    set bestArea to 0
    repeat with win in windows
        set sz to size of win
        set a to (item 1 of sz) * (item 2 of sz)
        if a > bestArea then
            set bestArea to a
            set best to win
        end if
    end repeat
    if best is missing value then return "no windows"
    set position of best to {{{x}, {y}}}
    set size of best to {{{w}, {h}}}
    delay 0.3
    set sz2 to size of best
    return (name of best) & "|" & ((item 1 of sz2) as string) & "," & ((item 2 of sz2) as string)
end tell'''
    g = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=25)
    if g.returncode != 0:
        print(g.stderr.strip())
        print("\nGrant Accessibility to the app running this, then restart it.")
        return 1
    raw = g.stdout.strip()
    name, _, dims = raw.partition("|")
    got = [int(n) for n in re.findall(r"-?\d+", dims)][:2]
    ok = got == [w, h]
    shown = "x".join(str(n) for n in got) if got else "?"
    print(f"Live window {name!r}: {shown}  {'OK' if ok else f'<-- expected {w}x{h}'}")
    if not ok:
        print("  (if it clamped smaller, Live may be full-screen or zoomed — "
              "regular windowed state only)")
    print("preflight:")
    return 1 if (check() or not ok) else 0


def cmd_levels(a):
    """Watch the real meters. Talk, and play something through Live."""
    secs = float(a[0]) if a else 5.0
    print(f"listening {secs:.0f}s -- talk, and play a sound in Live ...\n")
    with Obs() as o:
        pk = o.meters(secs)
    if not pk:
        print("  no meter data -- is anything routed?")
        return 1
    bad = False
    for name in (MIC_SOURCE, PROGRAM_SOURCE):
        v = pk.get(name)
        if not v:
            print(f"  {name:18s} no meter -- source missing from the scene?")
            bad = True
            continue
        rec, inp = v["rec"], v["inp"]
        fader = rec - inp
        active = v.get("active", 0.0)
        if inp <= -50:
            verdict, bad = "SILENT at the input -- check the interface and routing", True
        elif inp > -3:
            # OBS cannot un-clip. A hot input is a source problem, and pulling the
            # OBS fader down hides it on the meter while the damage is already done.
            verdict, bad = (f"INPUT IS HOT ({inp:.1f} dBFS at the wire) -- lower it at "
                            f"the interface or Live's master, not with the OBS fader; "
                            f"OBS cannot un-clip what arrives clipped", True)
        elif rec <= -50:
            verdict, bad = (f"signal arriving, but the OBS fader is throwing away "
                            f"{-fader:.1f} dB -- raise it"), True
        elif rec > -3:
            verdict, bad = "TOO HOT -- clipping risk", True
        elif active < 0.05:
            # the window was near-silent; a peak reading here says nothing about the
            # source, only that nothing was played into it
            verdict = (f"nothing played into it -- only {active*100:.0f}% of the window "
                       f"had signal, so this reading is not a verdict. Re-run and talk.")
        elif rec < -30:
            verdict, bad = (f"too quiet to record well"
                            f"{f'; the OBS fader is down {-fader:.1f} dB' if fader < -1 else ''}"), True
        else:
            verdict = "good"
        print(f"  {name:18s} records {rec:6.1f} dBFS   (input {inp:6.1f}, "
              f"fader {fader:+.1f} dB, active {active*100:3.0f}%)")
        print(f"  {'':18s} {verdict}\n")
    print("  'records' is post-fader -- what lands in the file. 'input' is the wire.")
    return 1 if bad else 0


# ── commands ───────────────────────────────────────────────────────────────
def _legacy_notice(k):
    if k:
        print(f"    ! {k} take{'s' if k > 1 else ''} under the old naming (no -tN), unseen by "
              f"the queue — `rtm.py adopt` files {'them' if k > 1 else 'it'} as takes")


def cmd_show(_):
    m, s = build_map(), state()
    n, tot = m["now"], m["totals"]
    chap = next((c["title"] for c in m["chapters"] if c["num"] == n["chapter"]), "?")
    print(f"{n['num']}{n['part']}  {n['title']}")
    pages = _pages(n["page"], n["span"])
    print(f"    ch.{n['chapter']} {chap}" + (f" · {pages}" if pages else ""))
    lettered = n["parts"]
    if not n["takes"]:
        print("    no takes yet")
    for t in n["takes"]:
        print(_take_line(n["num"], t, aside=bool(lettered) and not t["part"]))
    if lettered and not n["part"]:
        print(f"    in parts ({', '.join(lettered)}) — whole takes are set aside; "
              f"`rtm.py part {lettered[0]}`")
    roll = s.get("rolling")
    if roll:
        print(f"    ● rolling {roll.get('num')}{roll.get('part', '')} "
              f"t{roll.get('take', '?')} since {str(roll.get('started', ''))[11:19]}")
    else:
        print(f"    TAKE records {n['num']}{n['part']} t{n['next_take']}")
    print(f"    {n['status']} · {tot['done']}/{tot['sections']} done")
    z = m["zoom"]
    print(f"    ZOOM box {z['factor']:.2f}x BODY, "
          + ("this section's own" if z["own"] else "the default"))
    sp = opener_spec(current()[2], n["part"])
    print(f"    {_opener_line(sp)}")
    for w in sp["warn"]:
        print(f"    ! {w}")
    _legacy_notice(m["legacy"])
    return 0


def cmd_map(a):
    if a and a[0] != "--json":
        print("map [--json]")
        return 1
    m = build_map()
    if a:
        print(json.dumps(m))
        return 0
    t, n = m["totals"], m["now"]
    print(f"{m['series']['name']} — {t['done']}/{t['sections']} done · "
          f"{t['skipped']} skipped · now {n['num']}{n['part']}")
    _legacy_notice(m["legacy"])
    w = max((len(_chlabel(c["num"])) for c in m["chapters"]), default=5)
    for c in m["chapters"]:
        print(f"  {_chlabel(c['num']):{w}s}  {c['title'][:34]:34s} {c['done']:>3}/{len(c['sections']):<3} "
              + "".join(GLYPH[x["status"]] for x in c["sections"]))
    print("  " + "  ".join(f"{g} {k}" for k, g in GLYPH.items()))
    return 0


def cmd_goto(a):
    if not a:
        print("goto needs a section, e.g. goto 29.3 (or 29.9a for a part)")
        return 1
    if _busy():
        return 1
    s, rs = state(), rows()
    got = _addr(a[0], rs)
    if not got:
        return 1
    i, part = got
    return _land(s, rs, i, part or None)


def _step(d):
    if _busy():
        return 1
    s, rs = state(), rows()
    here = min(s["index"], len(rs) - 1)
    i = max(0, min(len(rs) - 1, here + d))
    if i == here:
        print(f"already at the {'last' if d > 0 else 'first'} section")
        return cmd_show(None)
    return _land(s, rs, i)


def cmd_prev(_):
    return _step(-1)


def cmd_next(_):
    return _step(+1)


def cmd_next_undone(_):
    if _busy():
        return 1
    s, rs = state(), rows()
    j = _next_undone(rs, min(s["index"], len(rs) - 1))
    if j is None:
        print("nothing left undone — every other section is done, processed or skipped")
        return 0
    return _land(s, rs, j)


def cmd_part(a):
    if not a or not re.fullmatch(r"[a-z]|whole", a[0]):
        print("part a (any letter a–z) records the section in parts; part whole goes back")
        return 1
    if _busy():
        return 1
    s, rs, r = current()
    s["part"] = "" if a[0] == "whole" else a[0]
    save(s)
    return cmd_show(None)


def cmd_skip(_):
    """Skip a section on purpose. Only a section with no takes can be skipped; skip
    on a skipped one unmarks it and stays."""
    if _busy():
        return 1
    s, rs, r = current()
    m = marks()
    if r["num"] in m["skipped"]:
        m["skipped"].remove(r["num"])
        save_marks(m)
        print(f"{r['num']} is no longer skipped")
        return cmd_show(None)
    if scan(rs).get(r["num"]):
        print(f"{r['num']} has takes — it is recorded, not skipped. Nothing changed.")
        return 1
    m["skipped"].append(r["num"])
    save_marks(m)
    print(f"skipped {r['num']}  {r['title']} on purpose — `rtm.py goto {r['num']}` "
          f"then `skip` unmarks it\n")
    j = _next_undone(rs, min(s["index"], len(rs) - 1))
    if j is None:
        print("nothing left undone — staying here")
        return cmd_show(None)
    return _land(s, rs, j)


def cmd_take(a):
    if a and a[0] != "clip":
        print("take takes nothing, or `clip` for the cam sized for Live's Clip View")
        return 1
    body = "BODY CLIP" if a else DEFAULT_BODY
    # A plugin window open with its loop playing would be recorded: the loop goes out
    # the MiniFuse, whose loopback is OBS's Live track. `voice edit` keeps its work
    # folder, named for its pid, exactly as long as the window is open.
    rev = TAKES / ".review"
    for w in (sorted(rev.glob(".voice-edit-*")) if rev.is_dir() else []):
        try:
            os.kill(int(w.name.rsplit("-", 1)[1]), 0)       # still running?
        except (ValueError, ProcessLookupError):
            continue                                       # left by a crashed edit
        except PermissionError:
            pass
        print("NOT READY — a plugin window from `voice edit` is open and playing a take; "
              "close it first, or its loop would be recorded on the Live track")
        return 1
    s, rs, r = current()
    part = s["part"]
    TAKES.mkdir(parents=True, exist_ok=True)
    with Obs() as o:
        if not o.call("GetRecordStatus")["outputActive"]:
            _staging().mkdir(parents=True, exist_ok=True)
            o.call("SetRecordDirectory", {"recordDirectory": str(_staging())})
        bad = check(o, quiet=True, box_follows=True)
        if bad:
            print("NOT READY — fix these first:")
            for b in bad:
                print(f"  ! {b}")
            return 1
        n = next_take(r, part)
        start = _take_start(o, r, part, body)
        o.call("SetCurrentProgramScene", {"sceneName": start})
        # the section's box on ZOOM, now the first scene is up and before the roll: ZOOM is
        # off air whatever was up before, so a box left from another section is put right
        z = _zoom_follow(o)
        if z.startswith("failed"):
            print(f"  ! warning: {ZOOM} keeps the box it had ({z}) — rolling anyway")
        time.sleep(0.4)
        o.call("StartRecord")
        try:
            return _rolled(o, s, r, part, n, body, start)
        except BaseException:
            # Anything that fails once OBS may be rolling -- a lost socket, a missing
            # scene, ctrl-c in the title hold -- must not leave it recording on the
            # title card with nobody told: stop it and file what it got as a false start.
            print("  ! the take failed after OBS was told to record — aborting it")
            try:
                cmd_abort(None)
            except Exception as e:
                print(f"  ! the abort failed too ({e}) — check OBS: it may still be "
                      f"recording; stop it there")
            raise


def _take_start(o, r, part, body):
    """The scene a take starts on, with OPENER showing this section: OPENER, Loudon
    talking from the first frame -- or the take's body, when OPENER cannot be used
    (said, never refused). Before the roll, so a page re-pointed here is given
    OPENER_LOAD seconds to load while still off air."""
    sp = opener_spec(r, part)
    why = _opener_unusable(o, {x["sceneName"] for x in o.call("GetSceneList")["scenes"]})
    if why:
        print(f"  ! warning: {why} — this take starts on {body}")
        return body
    z = _opener_follow(o, force=True)
    if z.startswith("failed"):
        print(f"  ! warning: {OPENER} could not be given this section ({z}) — this take starts on {body}")
        return body
    if z == "on":
        time.sleep(OPENER_LOAD)
    if sp["art_cmd"]:
        print(f"  {OPENER} has no device art for {r['num']}: the layout without the device. "
              f"`{sp['art_cmd']}` makes it, between takes")
    return OPENER


def _rolled(o, s, r, part, n, body, start):
    """The take, from StartRecord on: confirm OBS is rolling and mark it. It stays on the
    scene it started on -- OPENER, Loudon cutting away himself (B, Z), or the body when
    OPENER could not be used."""
    t0 = time.time()
    # StartRecord answers before the output starts, and an output that fails to
    # start (bad path, full disk) answers success too. Believe GetRecordStatus.
    while not o.call("GetRecordStatus")["outputActive"] and time.time() - t0 < 3:
        time.sleep(0.1)
    if not o.call("GetRecordStatus")["outputActive"]:
        o.call("SetCurrentProgramScene", {"sceneName": "END"})
        print("OBS did not start recording — its log says why (Help → Log Files). "
              "Nothing was recorded.")
        return 1
    s["rolling"] = {"num": r["num"], "part": part, "take": n, "scene": body,
                    "started": _now(), "cuts": [[0.0, start]]}
    save(s)
    m = marks()
    if r["num"] in m["skipped"]:            # recording it says it is not skipped
        m["skipped"].remove(r["num"])
        save_marks(m)
    print(f"● recording   {r['num']}{part}  {r['title']}   take {n}")
    if start == OPENER:
        key = "clip" if body == "BODY CLIP" else "body"
        print(f"  live on {OPENER} — talk from the first frame. `rtm.py cut {key}` (B) cuts to "
              f"{body}, `cut zoom` (Z) to ZOOM; `rtm.py stop` when you land the last word.")
        return 0
    print(f"  live on {body}, the cam for Live's {BODIES[body]['view']} View — talk. "
          f"`rtm.py stop` when you land the last word.")
    return 0


def _rec_secs(o):
    """How far into the recording OBS is, in seconds: the file's own clock."""
    return round((o.call("GetRecordStatus").get("outputDuration") or 0) / 1000, 2)


def _log_cut(s, o, scene):
    """Note a cut on the rolling take: [seconds from the file's start, scene]. STOP
    writes the list into the take's sidecar. Never fatal: a cut that happened on air
    must not be reported as failed because the note could not be written."""
    roll = s.get("rolling")
    if not isinstance(roll, dict):
        return None
    try:
        t = _rec_secs(o)
        cuts = roll.get("cuts") if isinstance(roll.get("cuts"), list) else []
        roll["cuts"] = cuts + [[t, scene]]
        save(s)
        return t
    except Exception as e:
        print(f"  ! the cut is on air but not logged ({e})")
        return None


def cmd_cut(a):
    """Switch the program scene to a body, ZOOM, OPENER or END -- never TITLE. In a take it
    is logged; idle, it only switches. END is the end card: cut there to talk over it, and
    cut away again if it was early; STOP holds it and stops."""
    if len(a) != 1 or a[0] not in CUTS:
        print("cut zoom | body | clip | opener | end — ZOOM, BODY, BODY CLIP, OPENER or END")
        return 1
    scene = CUTS[a[0]]
    s = state()
    with Obs() as o:
        sl = o.call("GetSceneList")
        if scene not in {x["sceneName"] for x in sl["scenes"]}:
            print(f"no {scene} scene — `rtm.py scenes` builds it")
            return 1
        if scene in (ZOOM, OPENER, END):
            silent = _end_unusable(o, {END}) if scene == END else _silent(o, scene)
            if silent:
                print(f"not cutting: {silent}. `rtm.py scenes` repairs it, between takes")
                return 1
        rec = o.call("GetRecordStatus")["outputActive"]
        if scene == OPENER and not rec and _opener_follow(o, force=True) == "on":
            time.sleep(OPENER_LOAD)         # idle: the cursor's section, loaded before it shows
        if scene == END and not rec and _opener_apply(o, end_spec(), END, END_SOURCE):
            time.sleep(OPENER_LOAD)         # idle: the series file's words, loaded before it shows
        was = sl.get("currentProgramSceneName")
        if rec and was == "TITLE":
            print(f"the {was} card is up — cut once the take is live on its body")
            return 1
        if was == scene:
            print(f"already on {scene}")
            return 0
        o.call("SetCurrentProgramScene", {"sceneName": scene})
        if not rec:
            print(f"cut to {scene} (from {was}) — not recording, so nothing is logged")
            return 0
        if not isinstance(s.get("rolling"), dict):
            print(f"cut to {scene} — OBS is recording, but not a take the rig rolled, "
                  f"so the cut is not logged")
            return 0
        t = _log_cut(s, o, scene)
    print(f"cut to {scene}" + (f" at {_clock(t)} ({t:.2f}s), logged on the take"
                               if t is not None else ""))
    return 0


def cmd_stop(_):
    """End frame, stop, file the take as the next number of its section and part,
    measure it, write its sidecar. The cursor stays."""
    s, rs = state(), rows()
    r, part = _rolling(s, rs)
    with Obs() as o:
        if not o.call("GetRecordStatus")["outputActive"]:
            print("not recording")
            if s.pop("rolling", None) is not None:
                save(s)
                print("  (cleared a stale rolling take: OBS stopped without `rtm.py stop`)")
            return 1
        # the END card is a nicety; stopping is not -- a scene gone missing must not
        # make STOP fail and leave OBS recording
        o.call("SetCurrentProgramScene", {"sceneName": "END"}, tolerate=True)
        try:
            ended = _rec_secs(o)
        except Exception:
            ended = None
        time.sleep(END_HOLD)
        out = o.call("StopRecord").get("outputPath")
        _closed(o, out)
    roll = s.pop("rolling", None) or {}
    try:
        save(s)
    except OSError as e:      # a full disk must not keep the take from being filed
        print(f"  ! could not clear the rolling take in {STATE} ({e})")
    if not out or not Path(out).exists():
        print(f"recording stopped but no file reported ({out}) — the take is in OBS's "
              f"record folder; it was {r['num']}{part}, to file as "
              f"{take_stem(r, part, _free_take(r, part))}")
        return 1
    n = _free_take(r, part)
    dest = TAKES / f"{take_stem(r, part, n)}{Path(out).suffix}"
    if not _file(out, dest, "take"):
        return 1
    secs, mic, prog, audio = _measure(dest)
    meta = _blank(r, part, n)
    meta.update(recorded_at=roll.get("started") or _now(), scene=roll.get("scene"),
                seconds=secs, mic_peak=mic, program_peak=prog)
    if isinstance(roll.get("cuts"), list):     # [seconds, scene], OPENER through END,
        last = roll["cuts"][-1][1] if roll["cuts"] and isinstance(roll["cuts"][-1], list) else None
        meta["cuts"] = roll["cuts"] + ([[ended, "END"]] if ended is not None and last != "END" else [])
                                               # for whoever edits the take
    _write(dest.with_suffix(".json"), json.dumps(meta, indent=2))
    _card(r, part, n, dest, meta, audio)
    return 0


# ── the Live Set, kept with a take ─────────────────────────────────────────
# Loudon, 2026-12-05: "along with saving the takes of the videos, we should save the
# ableton project file ... The goal will be to share assets with viewers to increase
# the value for the viewer." keep_set saves the Set Live has open and keeps a copy of
# it named as the take is: the Set that made this take, whatever becomes of the Set
# after. Not at every STOP -- Loudon, 2026-12-06: "Lets not do this after every
# take ... instead we only do it after a "keeper"" -- so PICK calls it, once per
# take: the take that ships keeps its Set. The copy sits beside the original in its Project folder, not in takes/, so
# its samples resolve as the original's do. Live's API has no save; System Events
# reads Live's window and clicks File > Save Live Set, as SETUP already moves the
# window. Live puts the version a save replaces in the Project's Backup/ folder.

LIVE_SAVE_WAIT = 15.0       # seconds for Live to write the Set once Save is clicked


def _osa(script, timeout=12):
    g = subprocess.run(["osascript", "-e", script], capture_output=True, text=True,
                       timeout=timeout)
    return g.returncode, g.stdout.strip(), g.stderr.strip()


def live_set():
    """The Set Live has open, read off its main window, clicking nothing:
    {"path", "edited", "why"}. The window's AXDocument is the .als itself; `edited`
    is the unsaved-changes dot on its close button (None if unread). `path` is None
    when Live is not running or its Set has never been saved, and `why` says which."""
    code, out, err = _osa('''tell application "System Events"
    if not (exists process "Live") then return "none"
    tell process "Live"
        repeat with win in windows
            try
                set d to value of attribute "AXDocument" of win
                if d is not missing value then
                    set e to "?"
                    try
                        set e to (value of attribute "AXEdited" of (value of attribute "AXCloseButton" of win)) as string
                    end try
                    return e & "|" & d
                end if
            end try
        end repeat
    end tell
end tell
return "untitled"''')
    if code != 0:
        return {"path": None, "edited": None,
                "why": f"could not read Live's window ({err or code}) -- does the app "
                       f"running this have Accessibility?"}
    if out == "none":
        return {"path": None, "edited": None, "why": "Live is not running"}
    flag, _, url = out.partition("|")
    p = Path(unquote(urlparse(url).path)) if url else None
    if not p or p.suffix.lower() != ".als" or not p.is_file():
        return {"path": None, "edited": None,
                "why": "Live's Set has never been saved, so it has no file to keep"}
    return {"path": p, "edited": {"true": True, "false": False}.get(flag), "why": ""}


def _als_creator(path):
    """The Live that last saved a Set ("Ableton Live 12.4.16"), from its gzipped head."""
    try:
        with gzip.open(path, "rb") as f:
            m = re.search(rb'Creator="([^"]+)"', f.read(4096))
        return m[1].decode() if m else None
    except (OSError, EOFError):
        return None


def _live_save(src):
    """Click File > Save Live Set and wait for the file to change. Clicked with Live in
    the background first, so the panel keeps the keyboard; with Live in front only if
    that click is refused. -> how it went, in words for the sidecar."""
    before = src.stat().st_mtime
    err = ""
    for front in (False, True):
        lift = "set frontmost to true\n    delay 0.4\n    " if front else ""
        code, _, err = _osa(f'''tell application "System Events" to tell process "Live"
    {lift}click menu item "Save Live Set" of menu "File" of menu bar item "File" of menu bar 1
end tell''')
        if code != 0:
            continue
        end, last = time.time() + LIVE_SAVE_WAIT, None
        while time.time() < end:
            st = src.stat()
            if st.st_mtime > before:
                if last == st.st_size:       # written, and done growing
                    return "saved when picked"
                last = st.st_size
            time.sleep(0.25)
        return (f"NOT saved: Live did not write it within {LIVE_SAVE_WAIT:.0f}s -- look "
                f"in Live for a dialog. The copy is the Set as last saved")
    return f"NOT saved: Live refused the click ({err}). The copy is the Set as last saved"


def keep_set(stem):
    """Save the Set Live has open, if it has unsaved changes, and copy it into its own
    Project folder as `<stem>.als`. -> the sidecar's `live_set` record, or None with
    the reason said. PICK runs it; never during a take."""
    ls = live_set()
    if not ls["path"]:
        print(f"  ! no Live Set kept with the take: {ls['why']}")
        return None
    src = ls["path"]
    saved = _live_save(src) if ls["edited"] is not False else "already saved"
    dest, i = src.with_name(f"{stem}.als"), 2
    while dest.exists():                     # a copy is never written over
        dest, i = src.with_name(f"{stem} ({i}).als"), i + 1
    shutil.copy2(src, dest)
    rec = {"set": str(src), "kept": str(dest), "saved": saved,
           "live": _als_creator(dest),
           "sha256": hashlib.sha256(dest.read_bytes()).hexdigest()}
    print(f"  Live Set kept: {dest.name} in {src.parent.name}/ -- {saved}")
    return rec


def _free_take(r, part):
    """The next take number of a section and part, past anything already on disk:
    numbers only go up, and a stray sidecar holds its number too."""
    n = next_take(r, part)
    while any(TAKES.glob(take_stem(r, part, n) + ".*")):
        n += 1
    return n


def _measure(path):
    """Seconds, mic peak, Live peak, audio-track count: the stop report's numbers."""
    pr = _probe(path)
    mic, prog = _peaks(path, pr["audio"])
    return (round(pr["seconds"], 2) if pr["seconds"] else None), mic, prog, pr["audio"]


def _card(r, part, n, dest, meta, audio):
    """The report on a filed take: length, both peaks, and what to look at."""
    mic, prog = meta["mic_peak"], meta["program_peak"]
    addr, sec = f"{r['num']}{part}", meta["seconds"] or 0
    hot = [(k, v) for k, v in (("mic", mic), ("Live", prog)) if v is not None and v >= CLIP_DB]
    print(f"■ {addr} t{n} · {_clock(meta['seconds'])} · mic peak {_db(mic)} · "
          f"Live peak {_db(prog)} · {'MAY HAVE CLIPPED' if hot else 'no clipping'}")
    print(f"  {dest.name}  ({dest.stat().st_size / 1e6:.0f} MB)")
    split = "`rtm.py part a`, then a TAKE per part" if not part else "a further part"
    if sec > CAP_HARD:
        print(f"  ! {_clock(sec)} is past the hard cap of {_clock(CAP_HARD)} — record it "
              f"in parts: {split}")
    elif sec > CAP_SOFT:
        print(f"  ! {_clock(sec)} is past the soft cap of {_clock(CAP_SOFT)} — consider "
              f"parts: {split}")
    for k, v in hot:
        print(f"  ! the {k} track peaked at {_db(v)} dBFS — it may have clipped; "
              f"listen before you rate it")
    if mic is not None and mic < SILENT_DB:
        print(f"  ! the mic track peaked at only {_db(mic)} — was the mic live?")
    if audio != 2:
        print(f"  ! {audio} audio track(s) in the file, expected 2 (mic, Live)")
    print(f"  rate it: rtm.py rate {addr} {n} <1-5>")


def cmd_adopt(_):
    """File each take recorded under the old naming ({slug}.mov, no take number) as
    its section's next take, measured and with the sidecar `stop` writes. Measures
    before it renames, so a failure leaves the file as it was. Safe to run again:
    an adopted take no longer has the old name."""
    if _busy():
        return 1
    old = legacy(rows())
    if not old:
        print(f"nothing to adopt — no take in {TAKES} is under the old naming")
        return 0
    for src, r in old:
        secs, mic, prog, audio = _measure(src)
        when = datetime.datetime.fromtimestamp(src.stat().st_mtime).astimezone()
        n = _free_take(r, "")
        dest = TAKES / f"{take_stem(r, '', n)}{src.suffix}"
        os.rename(src, dest)
        meta = _blank(r, "", n)
        meta.update(recorded_at=when.isoformat(timespec="seconds"), seconds=secs,
                    mic_peak=mic, program_peak=prog)
        _write(dest.with_suffix(".json"), json.dumps(meta, indent=2))
        print(f"adopted {src.name} as take {n}")
        _card(r, "", n, dest, meta, audio)
        print()
    return 0


def cmd_abort(_):
    """Stop without the END hold and file the recording as a false start. Stays."""
    s, rs = state(), rows()
    r, part = _rolling(s, rs)
    with Obs() as o:
        if not o.call("GetRecordStatus")["outputActive"]:
            print("not recording — nothing to abort")
            if s.pop("rolling", None) is not None:
                save(s)
                print("  (cleared a stale rolling take: OBS stopped without `rtm.py stop`)")
            return 1
        out = o.call("StopRecord").get("outputPath")
        try:            # stopped already: nothing after this may keep it from filing
            o.call("SetCurrentProgramScene", {"sceneName": "END"}, tolerate=True)
        except Exception:
            pass
        _closed(o, out)
    s.pop("rolling", None)
    save(s)
    if not out or not Path(out).exists():
        print(f"recording stopped but no file reported ({out})")
        return 1
    stem = f"{slug(r)}{'-' + part if part else ''}-abort-" \
           f"{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}"
    dest, k = FALSE_STARTS / f"{stem}{Path(out).suffix}", 2
    while dest.exists():
        dest, k = FALSE_STARTS / f"{stem}-{k}{Path(out).suffix}", k + 1
    if not _file(out, dest, "false start"):
        return 1
    print(f"✕ aborted {r['num']}{part} — filed as a false start, not a take")
    print(f"  {FALSE_STARTS.name}/{dest.name}  ({dest.stat().st_size / 1e6:.0f} MB)")
    print(f"  still on {r['num']}{part}; TAKE when ready")
    return 0


def cmd_rate(a):
    got = _locate(a, "rate ADDR N STARS — e.g. rate 30.1 2 4; 0 clears")
    if not got:
        return 1
    rs, r, part, n, video = got
    if len(a) < 3 or not a[2].isdigit() or int(a[2]) > 5:
        print("stars are 1–5, or 0 to clear")
        return 1
    _annotate(video, r, part, n, rating=int(a[2]) or None)
    _report(rs, r, part, n)
    return 0


def cmd_comment(a):
    got = _locate(a, 'comment ADDR N TEXT — e.g. comment 30.1 2 "missed Retrigger"; '
                     'no text clears')
    if not got:
        return 1
    rs, r, part, n, video = got
    _annotate(video, r, part, n, comment=" ".join(a[2:]).strip()[:1000])
    _report(rs, r, part, n)
    return 0


def cmd_pick(a):
    got = _locate(a, "pick ADDR N — this take ships, e.g. pick 30.1 2")
    if not got:
        return 1
    rs, r, part, n, video = got
    for t in scan(rs).get(r["num"], []):      # one hand pick per section and part
        if t["part"] == part and t["take"] != n and t["pick"]:
            _annotate(TAKES / t["file"], r, part, t["take"], pick=False)
    _annotate(video, r, part, n, pick=True)
    _report(rs, r, part, n)
    _keep_with(rs, r, part, n, video)
    return 0


def _keep_with(rs, r, part, n, video):
    """A keeper keeps the Live Set: once per take, never fatal -- the pick stands
    whatever happens here."""
    have = sidecar(video).get("live_set")
    if isinstance(have, dict) and Path(str(have.get("kept", ""))).is_file():
        print(f"  Live Set already kept with it: {Path(have['kept']).name}")
        return
    try:
        rec = keep_set(video.stem)
    except Exception as e:
        print(f"  ! no Live Set kept with it ({e})")
        return
    if not rec:
        return
    rec["kept_at"] = _now()
    _annotate(video, r, part, n, live_set=rec)
    try:
        took = datetime.datetime.fromisoformat(sidecar(video).get("recorded_at"))
        mins = (datetime.datetime.now().astimezone() - took).total_seconds() / 60
        print(f"    kept {mins:.0f} min after the take began")
    except (TypeError, ValueError):
        pass
    newer = [t["take"] for t in scan(rs).get(r["num"], []) if t["part"] == part and t["take"] > n]
    if newer:
        print(f"  ! t{n} is not the newest take (t{max(newer)} is): the Set kept is the Set "
              f"as it is now, which may have moved on since t{n}")


def cmd_unpick(a):
    if not a:
        print("unpick ADDR — e.g. unpick 30.1; the best-rated take ships again")
        return 1
    rs = rows()
    got = _addr(a[0], rs)
    if not got:
        return 1
    (i, part), r = got, rs[got[0]]
    was = [t for t in scan(rs).get(r["num"], []) if t["part"] == part and t["pick"]]
    for t in was:
        _annotate(TAKES / t["file"], r, part, t["take"], pick=False)
    print(f"    unpicked {', '.join('t%d' % t['take'] for t in was)}" if was
          else f"    no take of {r['num']}{part} was picked")
    ts = scan(rs).get(r["num"], [])
    _st, lettered = status(r["num"], ts, set(marks()["skipped"]))
    print(_ships(r, part, ts, lettered))
    return 0


def _trash(p):
    """Move one file to the Trash with macOS's own tool -> (ok, why). One file per
    call: the Finder's Put Back record is written for each file trashed alone, but
    only for the first of several trashed in one call (measured in ~/.Trash/.DS_Store,
    2026-12-04, macOS 26.7). The file being gone is the proof, not the exit code."""
    try:
        q = subprocess.run([TRASH, "-s", str(p)], capture_output=True, text=True,
                           timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, str(e)
    said = (q.stdout + q.stderr).strip()
    m = re.search(r'Code=-?\d+ "([^"]+)"', said)       # the NSError's own sentence
    why = m[1] if m else said[-300:] or f"exit {q.returncode}"
    if q.returncode != 0:
        return False, why
    if p.exists() or p.is_symlink():
        return False, f"{TRASH} answered success but the file is still there"
    return True, ""


def cmd_delete(a):
    """Throw a take away, named by its file stem exactly as the takes folder has it --
    never a path or a pattern. The log line goes first, then the video, its sidecar
    and any review mix made from it go to the Trash, one by one. Its number is never
    used again. A render in final/ is left where it is, and said."""
    if len(a) != 1:
        print("delete STEM — the take's file name without its extension, e.g. "
              "delete RTM-Live12-30-1-Arpeggiator-t2")
        return 1
    stem, rs = a[0], rows()
    takes = scan(rs)
    hits = [(num, t) for num, ts in takes.items() for t in ts
            if Path(t["file"]).stem == stem]
    if not hits:
        print(f"no take named {stem!r} in {TAKES} — the name must match a take's "
              f"file exactly, without its extension")
        return 1
    if not os.access(TRASH, os.X_OK):
        print(f"{TRASH} is not on this Mac (it came with macOS 15) — nothing was "
              f"deleted; move the files to the Trash in the Finder")
        return 1
    num, t = hits[0]
    r = next(x for x in rs if x["num"] == num)
    part, n, ts = t["part"], t["take"], takes[num]
    status(num, ts, set(marks()["skipped"]))            # marks the take that ships
    was_chosen = bool(t.get("chosen"))
    files = [TAKES / h[1]["file"] for h in hits]        # two videos may share a stem
    if (TAKES / f"{stem}.json").exists():
        files.append(TAKES / f"{stem}.json")
    rev = TAKES / ".review"
    if rev.is_dir():
        files += [f for f in sorted(rev.iterdir()) if f.is_file()
                  and (f.name.startswith(stem + "-") or f.name.startswith(stem + "."))]
    renders = [f for f in sorted(FINAL.iterdir()) if f.is_file() and
               (f.name.startswith(stem + "-") or f.name.startswith(stem + "."))] \
        if FINAL.is_dir() else []
    shown = [str(f.relative_to(TAKES)) for f in files]
    entry = {"stem": stem, "deleted_at": _now(), "rating": t["rating"],
             "comment": t["comment"], "pick": t["pick"], "seconds": t["seconds"],
             "recorded_at": t["recorded_at"], "section": num, "part": part, "take": n,
             "chosen": was_chosen, "files": shown}
    try:
        with open(DELETED, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError as e:
        print(f"could not write the deletion log {DELETED} ({e}) — nothing was moved")
        return 1
    for k, f in enumerate(files):
        ok, why = _trash(f)
        if ok:
            continue
        left = [str(x.relative_to(TAKES)) for x in files[k:]]
        try:
            with open(DELETED, "a", encoding="utf-8") as g:
                g.write(json.dumps({"stem": stem, "trash_failed_at": _now(), "error": why,
                                    "moved": shown[:k], "left": left},
                                   ensure_ascii=False) + "\n")
        except OSError:
            pass
        print(f"  ! could not move {f.name} to the Trash: {why}")
        if k == 0:
            print(f"  nothing was deleted; t{n} of {num}{part} is as it was. Stopped "
                  f"there, and nothing is removed any other way.")
        else:
            print(f"  in the Trash: {', '.join(shown[:k])}\n  still in takes/: "
                  f"{', '.join(left)} — stopped there; move {'it' if len(left) == 1 else 'them'} "
                  f"to the Trash by hand")
        return 1
    print(f"✕ deleted {num}{part} t{n} — {len(files)} file{'s' if len(files) > 1 else ''} "
          f"to the Trash")
    print(_take_line(num, t, full=True))
    print("  " + " · ".join(shown))
    print(f"  logged in {TAKES.name}/{DELETED.name}; t{n} is never used again — the next "
          f"take of {num}{part} is t{next_take(r, part)}")
    after = scan(rs).get(num, [])
    _st, lettered = status(num, after, set(marks()["skipped"]))
    if t["pick"]:
        print("  it was picked by hand — the pick went with it")
    elif was_chosen:
        print("  it was the take that shipped, as the best rated")
    print(_ships(r, part, after, lettered))
    for f in renders:
        print(f"  ! final/{f.name} was rendered from it — left where it is; it is not "
              f"a take, so delete it by hand if it should go")
    return 0


def cmd_play(a):
    """Open a take in QuickTime: its render if it has one, else a review copy with
    the mic and Live mixed, so both are heard (QuickTime plays only the first track)."""
    got = _locate(a, "play ADDR N — e.g. play 30.1 2")
    if not got:
        return 1
    _rs, r, part, n, src = got
    fin = FINAL / (src.stem + ".mp4")
    if fin.exists():
        target = fin
        print(f"  the render: {fin}")
    else:
        pr = _probe(src)
        if pr["audio"] < 2:
            target = src
            print(f"  {pr['audio']} audio track(s) — opening the take itself")
        else:
            rev = TAKES / ".review"          # one review file at a time
            rev.mkdir(parents=True, exist_ok=True)
            for f in rev.iterdir():
                if f.is_file():
                    f.unlink()
            target = rev / f"{src.stem}-review.mov"
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
                   "-filter_complex",
                   "[0:a:0][0:a:1]amix=inputs=2:duration=longest:normalize=0[a]",
                   "-map", "0:v:0", "-map", "[a]", "-c:v", "copy",
                   *(["-tag:v", "hvc1"] if pr["vcodec"] == "hevc" else []),
                   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(target)]
            p = subprocess.run(cmd, capture_output=True, text=True)
            if p.returncode != 0:
                print(f"review mix FAILED\n{p.stderr.strip()[:400]}")
                return 1
            print(f"  review mix (mic + Live): {target}")
    if os.environ.get("RTM_NO_OPEN") == "1":
        print("  RTM_NO_OPEN=1 — not opening QuickTime")
        return 0
    subprocess.run(["open", "-a", "QuickTime Player", str(target)])
    return 0


def cmd_process(a):
    """Normalise the two tracks independently and mux. Video is copied, never re-encoded.

    With no files, processes the chosen takes not yet rendered. With paths, processes
    those -- the rig is a queue, a frame and a batch, and the batch half is useful to
    any two-track recording, not only to an RTM take.

    With a voice chain in the series, the mic runs through it first (see the voice
    chain, below), and that wav takes the mic's place in the filter graph; nothing
    after it changes. --raw-voice skips the chain.
    """
    if not shutil.which("ffmpeg"):
        print("ffmpeg not found — brew install ffmpeg")
        return 1
    raw_voice = "--raw-voice" in a
    a = [x for x in a if x != "--raw-voice"]
    out_dir = None
    if a and a[0] == "--out":
        if len(a) < 2:
            print("--out needs a folder")
            return 1
        out_dir = Path(a[1]).expanduser()
        a = a[2:]
    if a:
        takes = [Path(x).expanduser() for x in a]
        missing = [t for t in takes if not t.exists()]
        if missing:
            print("no such file: " + ", ".join(str(m) for m in missing))
            return 1
        if out_dir is None:
            # beside the sources. If they are scattered, refuse rather than guess.
            parents = {t.resolve().parent for t in takes}
            if len(parents) > 1:
                print("sources are in different folders — say where the renders go "
                      "with --out DIR")
                return 1
            out_dir = parents.pop() / "final"
    else:
        out_dir = out_dir or FINAL
        rs = rows()
        found, skipped = scan(rs), set(marks()["skipped"])
        picks = []
        for r in rs:
            ts = found.get(r["num"], [])
            status(r["num"], ts, skipped)
            picks += [TAKES / t["file"] for t in ts if t.get("chosen")]
        takes = [p for p in picks if not (out_dir / (p.stem + ".mp4")).exists()]
        if not takes:
            print(f"nothing to process: {len(picks)} chosen take(s), "
                  f"{'all already rendered in ' + str(out_dir) if picks else 'none yet'}")
            return 0
        print(f"{len(takes)} chosen take(s) not yet rendered "
              f"(of {len(picks)} chosen) -> {out_dir}")
    if not takes:
        print(f"nothing to process in {TAKES}")
        return 0
    chain = [] if raw_voice else voice_chain()
    bad = _voice_problems(chain)
    if bad:
        print("not processing -- the voice chain is not ready:")
        for b in bad:
            print(f"  ! {b}")
        print("  or `rtm.py process --raw-voice` renders without the chain")
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"voice {MIC_LUFS:.0f} LUFS · program {PROGRAM_GAP:.0f} LU under · "
          f"delivered {DELIVER_LUFS:.0f} LUFS")
    print("voice chain: " + (" → ".join(c["name"] for c in chain) if chain else
                             "skipped (--raw-voice)" if raw_voice and voice_chain() else
                             "none, the mic as recorded") + "\n")
    work = out_dir / f".voice-{os.getpid()}"     # the chain's wavs; gone at the end
    try:
        voiced = {}
        todo = [s for s in takes if not (out_dir / (s.stem + ".mp4")).exists()]
        if chain and todo:
            voiced = _voice_batch(chain, todo, work)
            if voiced is None:
                return 1
            print()
        fail = 0
        for src in takes:
            dest = out_dir / (src.stem + ".mp4")
            if dest.exists():
                print(f"  skip (done)  {src.name}")
                continue
            # Two stages, because they answer different questions. Stage 1 sets the
            # BALANCE between voice and program; stage 2 sets the DELIVERED level. Doing
            # it in one pass leaves delivery to wherever the sum happens to land -- which
            # was -16.7 LUFS on the first real take, about 3 dB under YouTube's target.
            fc = (f"[0:a:0]loudnorm=I={MIC_LUFS}:TP=-1.5:LRA=11[m];"
                  f"[0:a:1]loudnorm=I={PROGRAM_LUFS}:TP=-1.5:LRA=11[p];"
                  f"[m][p]amix=inputs=2:duration=longest:normalize=0[x];"
                  f"[x]loudnorm=I={DELIVER_LUFS}:TP=-1.0:LRA=11,{DELIVER_TAIL}[a]")
            ins = ["-i", str(src)]
            if chain:
                if src not in voiced:
                    print(f"  {src.name} FAILED -- its voice did not come through the chain")
                    fail += 1
                    continue
                # the chain's wav is the mic now: same samples in, same length out
                ins += ["-i", str(voiced[src])]
                fc = fc.replace("[0:a:0]", "[1:a:0]")
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ins,
                   "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]",
                   "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                   "-movflags", "+faststart", str(dest)]
            print(f"  {src.name} ...", end="", flush=True)
            t = time.time()
            p = subprocess.run(cmd, capture_output=True, text=True)
            if src in voiced:
                voiced[src].unlink(missing_ok=True)
            if p.returncode != 0:
                print(f" FAILED\n{p.stderr.strip()[:400]}")
                fail += 1
            else:
                print(f" -> {dest.name}  ({dest.stat().st_size/1e6:.0f} MB, "
                      f"{time.time() - t:.0f}s)")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(f"\n{len(takes)-fail} finished in {out_dir}")
    return 1 if fail else 0


def cmd_remaining(_):
    m = build_map()
    t = m["totals"]
    left = t["sections"] - t["done"] - t["skipped"]
    print(f"{t['done']}/{t['sections']} done · {t['skipped']} skipped · {left} left · "
          f"{t['takes']} takes, {_clock(t['seconds'])} recorded")
    w = max((len(_chlabel(c["num"])) for c in m["chapters"]), default=5)
    for c in m["chapters"]:
        n = len(c["sections"])
        print(f"  {_chlabel(c['num']):{w}s}  {c['title'][:40]:40s} {c['done']:>3}/{n}"
              + ("  ✓" if c["done"] == n else ""))
    return 0


def cmd_series(a):
    """No argument: list the series files, * on the one in use. An id (or a path to a
    json): make it the active series in the state file."""
    if not a:
        for f in sorted(SERIES_DIR.glob("*.json")):
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
            except (OSError, ValueError) as e:
                print(f"    {f.stem:12s} unreadable: {e}")
                continue
            mark = "*" if f.resolve() == SERIES_PATH.resolve() else " "
            print(f"  {mark} {d.get('id', f.stem):12s} {d.get('name', '?')}")
        if SERIES_PATH.parent.resolve() != SERIES_DIR.resolve():
            print(f"  * {SERIES_ID:12s} {SERIES_NAME}   ({SERIES_PATH})")
        if os.environ.get("RTM_SERIES"):
            print(f"  (RTM_SERIES={os.environ['RTM_SERIES']} chooses the series here)")
        return 0
    if _busy():
        return 1
    path = _series_path(a[0])
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
        sid = d["id"]
    except (OSError, ValueError, KeyError) as e:
        print(f"no series {a[0]!r} ({e}) — `rtm.py series` lists them")
        return 1
    raw = _state_file()
    raw["active"] = sid if path.resolve() == (SERIES_DIR / f"{sid}.json").resolve() \
        else str(path)
    _write(STATE, json.dumps(raw, indent=2))
    print(f"active series: {sid} — {d.get('name', '?')}")
    if os.environ.get("RTM_SERIES"):
        print(f"  but RTM_SERIES={os.environ['RTM_SERIES']} is set here, and wins")
    return 0


# ── the voice chain ────────────────────────────────────────────────────────
# Loudon's own plugins on the mic track, with his presets, when `process` renders.
# The chain is the series' "voice" block: each plugin's path and its state file (the
# preset, saved from the plugin's own window), relative to the series file. An empty
# or missing chain is the rig as it was: the mic is normalised and nothing else.
# The plugins run in voice.py under uv (pedalboard), so this file stays standard
# library; each plugin in its own process, wav to wav, stage by stage, because RX
# and Nectar loaded into one process warn of crashes. A plugin's latency is
# compensated and its tail flushed, so the voice comes back as long as the take and
# sample-aligned with its picture -- voice.py's docstring has the measurement.
PLUGIN_DIRS = (Path("/Library/Audio/Plug-Ins/VST3"),
               Path("~/Library/Audio/Plug-Ins/VST3").expanduser(),
               Path("/Library/Audio/Plug-Ins/Components"),
               Path("~/Library/Audio/Plug-Ins/Components").expanduser())
PLUGIN_EXT = (".vst3", ".component")
PEDALBOARD = "pedalboard==0.9.26"
VOICE_PY = HERE / "voice.py"
PREROLL = 5.0       # seconds the chain hears before an audition's excerpt, so an
                    # adaptive de-noiser has learned the room before Loudon listens
AB_GAP = 1.5        # seconds of silence between raw and chain in an audition
WAV_RATE = 48000 * 2 * 4    # bytes a second of the chain's working audio: 48 kHz
                            # stereo 32-bit float
VOICE_USAGE = """voice                    the chain, each plugin with its saved state
voice edit [N] [--take STEM] [--from SEC] [--seconds N] [--out DEVICE]
                         open plugin N's window (each in turn without N), a take
                         playing through it on a loop; save on close
voice add NAME-OR-PATH   append a plugin, by name or by its .vst3/.component path
voice remove N           take plugin N out of the chain; its saved state stays
voice audition STEM [--from SEC] [--seconds N]
                         an excerpt of a take's mic, raw then through the chain"""


def _uv():
    """uv, found even when whoever runs this has a thin PATH."""
    for c in (shutil.which("uv"), "/opt/homebrew/bin/uv", "/usr/local/bin/uv",
              str(Path("~/.local/bin/uv").expanduser()),
              str(Path("~/.cargo/bin/uv").expanduser())):
        if c and os.access(c, os.X_OK):
            return c
    return None


def voice_host(*args):
    """The line that runs voice.py: pedalboard under uv, isolated from any project
    and from this folder's own modules (-I)."""
    return [_uv() or "uv", "run", "--no-project", "--quiet", "--python", "3.14",
            "--with", PEDALBOARD, "python", "-I", "-u", str(VOICE_PY), *args]


def _plugslug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def voice_chain():
    """The series' chain, numbered from 1: n, name, plugin, state (a Path), has_state,
    saved_at, missing. A malformed entry keeps its number and reads as missing, so
    `voice remove N` can still take it out."""
    v = SERIES.get("voice")
    chain = v.get("chain") if isinstance(v, dict) else None
    out = []
    for n, c in enumerate(chain if isinstance(chain, list) else [], 1):
        c = c if isinstance(c, dict) else {}
        plugin = Path(str(c.get("plugin") or "")).expanduser()
        name = str(c.get("name") or (plugin.stem if c.get("plugin") else "?"))
        state = _at(str(c.get("state") or f"voice/{SERIES_ID}/{n}-{_plugslug(name)}.state"))
        saved = state.stat().st_mtime if state.is_file() else None
        out.append({"n": n, "name": name, "plugin": plugin, "state": state,
                    "has_state": saved is not None,
                    "saved_at": datetime.datetime.fromtimestamp(saved).astimezone()
                    .isoformat(timespec="seconds") if saved is not None else None,
                    "missing": not c.get("plugin") or not plugin.exists()})
    return out


def _voice_problems(chain):
    """Why `process` cannot run this chain yet: one line per plugin, empty when ready."""
    out = []
    for c in chain:
        if c["missing"]:
            out.append(f"voice plugin {c['n']}, {c['name']}, is not installed at "
                       f"{c['plugin']} -- reinstall it, or `rtm.py voice remove {c['n']}`")
        elif not c["has_state"]:
            out.append(f"voice plugin {c['n']}, {c['name']}, has no saved state -- "
                       f"`rtm.py voice edit {c['n']}` opens it; set it and close the "
                       f"window to save")
    return out


def voice_map():
    """What build_map shows of the chain. Ready means `process` would run it: every
    plugin installed and its state saved. An empty chain is ready -- nothing to run."""
    ch = voice_chain()
    return {"chain": [{"n": c["n"], "name": c["name"], "has_state": c["has_state"],
                       "saved_at": c["saved_at"]} for c in ch],
            "ready": not _voice_problems(ch)}


def _host(args):
    """Run voice.py. Its own lines go straight through; the plugins' noise on stderr
    (the objc duplicate-class warnings, every load) is kept back unless it fails."""
    if not _uv():
        print("uv not found -- the voice chain runs its plugins under it (brew install uv)")
        return 127
    sys.stdout.flush()
    p = subprocess.run(voice_host(*args), stderr=subprocess.PIPE, text=True,
                       errors="replace", stdin=subprocess.DEVNULL, cwd=HERE)
    if p.returncode != 0:
        for line in [x for x in p.stderr.splitlines() if x.strip() and "objc[" not in x][-8:]:
            print(f"    | {line[:300]}")
    return p.returncode


def _extract_mic(src, dst, start=None, secs=None):
    """The mic track (a:0) out to a 48 kHz 32-bit float wav -> (ok, why)."""
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    if start:
        cmd += ["-ss", f"{start:.3f}"]
    if secs:
        cmd += ["-t", f"{secs:.3f}"]
    cmd += ["-i", str(src), "-map", "0:a:0", "-ar", "48000", "-c:a", "pcm_f32le", str(dst)]
    p = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return p.returncode == 0 and dst.exists(), p.stderr.strip()[:300]


def _chain_run(chain, wavs, work, keep=False):
    """Each wav through every plugin, stage by stage: one voice.py per plugin for the
    whole batch, so Nectar's long load is paid once. `wavs` is {key: wav}; returns
    {key: wav} for those that came through every stage. A stage's inputs are deleted
    once it is done -- the first stage's too, unless `keep` -- so a batch holds two
    copies of each mic at most."""
    cur = dict(wavs)
    for c in chain:
        if not cur:
            break
        nxt = {k: work / f"{k}.{c['n']}.wav" for k in cur}
        args = ["render", str(c["plugin"]), str(c["state"])]
        for k in cur:
            args += [str(cur[k]), str(nxt[k])]
        print(f"  voice {c['n']}/{max(len(chain), c['n'])}  {c['name']}  ({len(cur)} "
              f"file{'s' if len(cur) > 1 else ''})", flush=True)
        t = time.time()
        _host(args)
        for k, w in cur.items():
            if not (keep and w == wavs.get(k)):
                w.unlink(missing_ok=True)
        lost = [k for k in nxt if not nxt[k].exists()]
        for k in lost:
            print(f"    ! {c['name']} did not render {k}")
        cur = {k: w for k, w in nxt.items() if k not in lost}
        print(f"    stage {c['n']} done in {time.time() - t:.1f}s", flush=True)
    return cur


def _voice_batch(chain, takes, work):
    """process's half of the chain: each take's mic out to wav, then the chain over
    the whole batch -> {take: voiced wav}, or None having said why it cannot start."""
    need = sum((_probe(s)["seconds"] or 0) for s in takes) * WAV_RATE * 2
    free = shutil.disk_usage(work.parent).free
    if need + 2e9 > free:
        print(f"the voice chain needs about {need / 1e9:.1f} GB of working space in "
              f"{work.parent} and {free / 1e9:.1f} GB is free -- process fewer takes "
              f"(name them), or `process --raw-voice`")
        return None
    work.mkdir(parents=True, exist_ok=True)
    keys = {s: f"{i:03d}-{s.stem}" for i, s in enumerate(takes)}
    print(f"  voice: the mic of {len(takes)} take{'s' if len(takes) > 1 else ''} "
          f"out to wav ...", end="", flush=True)
    t, wavs = time.time(), {}
    for s, k in keys.items():
        ok, why = _extract_mic(s, work / f"{k}.0.wav")
        if ok:
            wavs[k] = work / f"{k}.0.wav"
        else:
            print(f"\n    ! {s.name}: its mic track would not extract ({why})", end="")
    print(f" {time.time() - t:.1f}s", flush=True)
    done = _chain_run(chain, wavs, work)
    return {s: done[k] for s, k in keys.items() if k in done}


def _lufs(path):
    """Integrated loudness of a file's first audio stream, by ffmpeg's ebur128."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                        "-af", "ebur128=framelog=verbose", "-f", "null", "-"],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    got = re.findall(r"\bI:\s+(-?[\d.]+|-inf) LUFS", p.stderr)
    return _float(got[-1]) if got else None


def _series_raw():
    return json.loads(SERIES_PATH.read_text(encoding="utf-8"))


def _dump_json(v, ind=0, in_list=False):
    """The series file's own layout: two-space indent, a list of plain values on one
    line, and a list's flat objects on one line each -- so `voice add` and `voice
    remove` change only the lines they mean to."""
    pad, flat = "  " * (ind + 1), lambda x: not isinstance(x, (dict, list))
    one = lambda x: json.dumps(x, ensure_ascii=False)
    if isinstance(v, list):
        if all(flat(x) for x in v):
            return "[" + ", ".join(one(x) for x in v) + "]"
        return ("[\n" + ",\n".join(pad + _dump_json(x, ind + 1, True) for x in v)
                + "\n" + "  " * ind + "]")
    if isinstance(v, dict):
        if not v:
            return "{}"
        if in_list and all(flat(x) for x in v.values()):
            return "{" + ", ".join(f"{one(k)}: {one(x)}" for k, x in v.items()) + "}"
        return ("{\n" + ",\n".join(f"{pad}{one(k)}: {_dump_json(x, ind + 1)}"
                                  for k, x in v.items()) + "\n" + "  " * ind + "}")
    return one(v)


def _save_chain(raw, chain):
    """Write the chain into the series file, whole or not at all."""
    v = raw.get("voice") if isinstance(raw.get("voice"), dict) else {}
    v["chain"] = chain
    raw["voice"] = v
    tmp = SERIES_PATH.with_name(f".{SERIES_PATH.name}.{os.getpid()}.tmp")
    tmp.write_text(_dump_json(raw) + "\n", encoding="utf-8")
    os.replace(tmp, SERIES_PATH)
    SERIES.clear()
    SERIES.update(raw)


def _raw_chain(raw):
    v = raw.get("voice")
    c = v.get("chain") if isinstance(v, dict) else None
    return list(c) if isinstance(c, list) else []


def _find_plugins(q):
    """A path, or a name looked up in the system and user VST3 and Components
    folders: an exact name first, else every name containing it. A plugin installed
    as both VST3 and AU is one hit, the VST3."""
    if "/" in q or q.startswith("~"):
        p = Path(q).expanduser().absolute()
        return [p] if p.exists() and p.suffix.lower() in PLUGIN_EXT else []
    q = q.lower()
    for ext in PLUGIN_EXT:
        q = q.removesuffix(ext)
    found = [f for d in PLUGIN_DIRS if d.is_dir() for f in sorted(d.iterdir())
             if f.suffix.lower() in PLUGIN_EXT]
    hits = [f for f in found if f.stem.lower() == q] or \
           [f for f in found if q in f.stem.lower()]
    seen, out = set(), []
    for f in hits:
        if f.stem.lower() not in seen:
            seen.add(f.stem.lower())
            out.append(f)
    return out


def cmd_voice(a):
    if not a:
        return _voice_list()
    sub = {"edit": cmd_voice_edit, "add": cmd_voice_add, "remove": cmd_voice_remove,
           "audition": cmd_voice_audition}.get(a[0])
    if sub is None:
        print(VOICE_USAGE)
        return 1
    return sub(a[1:])


def _voice_list():
    chain = voice_chain()
    if not chain:
        print("no voice chain -- the mic is normalised and nothing else. "
              "`rtm.py voice add <plugin>` starts one")
        return 0
    bad = _voice_problems(chain)
    print(f"voice chain for {SERIES_NAME} -- {'ready' if not bad else 'not ready'}; "
          f"`process` runs the mic through it in this order")
    w = max(len(c["name"]) for c in chain)
    for c in chain:
        st = (f"state saved {c['saved_at'][:16].replace('T', ' ')}" if c["has_state"]
              else f"no state yet -- `rtm.py voice edit {c['n']}`")
        print(f"  {c['n']}  {c['name']:{w}s}  {st}"
              + (f"  ! not installed at {c['plugin']}" if c["missing"] else ""))
    return 0


EDIT_FROM, EDIT_SECONDS = 30.0, 60.0   # the excerpt `voice edit` loops, unless told
EDIT_GAIN = (-20.0, 30.0)              # the most the loop is moved to the mic anchor
EDIT_CEILING = -1.5                    # voice.py's LOOP_CEILING (this file runs without pedalboard)
EDIT_PEAK = -4.5                       # dBFS the loop's loudest peak is heard at, at most:
                                       # 3 dB under the ceiling, room to turn a knob up


def _edit_take(name):
    """The take `voice edit` loops -> (video, its short name), or (None, why). The one
    named; else the newest take of the cursor's section, by the file's time -- the
    one just recorded; else the newest take anywhere."""
    _, rs, r = current()
    takes = [(n, t) for n, ts in scan(rs).items() for t in ts
             if (TAKES / t["file"]).is_file()]
    short = lambda n, t: f"{n}{t['part']} t{t['take']}"
    if name:
        stem = Path(name).stem if Path(name).suffix.lower() in VIDEO else name
        hit = next(((TAKES / t["file"], short(n, t)) for n, t in takes
                    if Path(t["file"]).stem == stem), None)
        if hit is None and TAKES.is_dir():      # a take whose row has gone still plays
            src = next((p for p in sorted(TAKES.iterdir())
                        if p.stem == stem and p.suffix.lower() in VIDEO), None)
            hit = (src, stem) if src else None
        return hit or (None, f"no take named {stem!r} in {TAKES} -- the take's file "
                             f"name without its extension")
    newest = lambda ts: max(ts, key=lambda x: (TAKES / x[1]["file"]).stat().st_mtime,
                            default=None)
    got = newest([x for x in takes if x[0] == r["num"]]) or newest(takes)
    return (TAKES / got[1]["file"], short(*got)) if got else (None, f"no takes in {TAKES}")


def _edit_loop(chain, c, src, frm, secs, work):
    """What plugin c hears in its window: the take's mic from frm for secs, through
    every plugin before c with its saved state, as `process` will hand it over. The
    plugins before it start PREROLL earlier, so an adaptive one has learned the room,
    and that lead is trimmed off. -> (wav, its loudness), or (None, why)."""
    work.mkdir(parents=True, exist_ok=True)
    pre = min(PREROLL, frm)
    raw, loop = work / "loop.0.wav", work / f"loop-{c['n']}.wav"
    ok, why = _extract_mic(src, raw, frm - pre, secs + pre)
    if not ok:
        return None, f"the mic track would not extract ({why})"
    before = []
    for x in chain[:c["n"] - 1]:
        if x["missing"]:
            print(f"  ! {x['name']} is not installed -- the loop goes on without it")
        else:
            before.append(x)
    if before:
        print(f"  the loop goes through {' → '.join(x['name'] for x in before)} first, "
              f"as `process` runs it", flush=True)
        done = _chain_run(before, {"loop": raw}, work)
        if "loop" not in done:
            return None, "the plugins before it did not render the excerpt"
        raw = done["loop"]
    p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(raw),
                        "-af", f"atrim=start={pre:.3f},asetpts=PTS-STARTPTS",
                        "-c:a", "pcm_f32le", str(loop)],
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    raw.unlink(missing_ok=True)
    if p.returncode != 0 or not loop.exists():
        return None, f"the excerpt would not trim ({p.stderr.strip()[:200]})"
    return loop, _lufs(loop)


def _edit_gain(c, loop, lufs, work):
    """The gain the ear gets after plugin c -> (dB, the line that says why). Set from
    what comes OUT of the plugin with its saved state, not from what goes in: a
    plugin's own make-up is part of what is heard, and Neutron with the LDN RTM preset
    raises t6's voice 8.4 dB, so a gain set from its input drove loud words 10.7 dB
    into the ceiling (2026-12-05). The loop is rendered through the plugin once, and
    the gain brings that to the mic anchor -- unless its peaks would pass EDIT_PEAK,
    in which case the peaks decide and it plays quieter than the anchor."""
    lo, hi = EDIT_GAIN
    done = _chain_run([c], {"probe": loop}, work, keep=True)
    out = done.get("probe")
    if out is None:
        g = 0.0 if lufs is None or not math.isfinite(lufs) else max(lo, min(hi, MIC_LUFS - lufs))
        return g, (f"  ! {c['name']}'s output would not render, so the level is set from "
                   f"what goes in: {g:+.1f} dB, too loud if it adds gain of its own")
    o_lufs, o_peak = _lufs(out), _peaks(out, 1)[0]
    out.unlink(missing_ok=True)
    if o_lufs is None or not math.isfinite(o_lufs):
        return 0.0, f"  {c['name']}'s output is silent here; you hear it as it comes out"
    to_anchor = MIC_LUFS - o_lufs
    g = to_anchor if o_peak is None else min(to_anchor, EDIT_PEAK - o_peak)
    g = max(lo, min(hi, g))
    line = (f"  the loop reaches {c['name']} at {_db(lufs)} LUFS and leaves it at "
            f"{_db(o_lufs)}, peaking {_db(o_peak)} dBFS; you hear it {g:+.1f} dB after it")
    if g < to_anchor - 0.05:
        line += (f", {to_anchor - g:.1f} dB under the mic anchor ({_db(MIC_LUFS)}) so its "
                 f"loudest words stay {EDIT_CEILING - EDIT_PEAK:.0f} dB under the ceiling "
                 f"-- turn your monitors up rather than the plugin")
    else:
        line += f", at the mic anchor ({_db(MIC_LUFS)})"
    return g, line


def cmd_voice_edit(a):
    """Open each plugin's own window in turn, or plugin N's; its state is saved when
    the window closes. While it is open, an excerpt of a take plays on a loop through
    the plugin, so every knob is heard as it moves (_edit_take, _edit_loop, and
    voice.py's Loop); with no take, the window opens silent. Long-running by nature:
    it waits on Loudon. RTM_VOICE_CLOSE_AFTER (seconds) closes each window itself --
    the test hook for a run with nobody there."""
    chain = voice_chain()
    if not chain:
        print("no voice chain -- `rtm.py voice add <plugin>` first")
        return 1
    opts, rest, i = {}, [], 0
    while i < len(a):
        if a[i] in ("--take", "--from", "--seconds", "--out") and i + 1 < len(a):
            opts[a[i]], i = a[i + 1], i + 2
        else:
            rest, i = rest + [a[i]], i + 1
    frm = _float(opts.get("--from", EDIT_FROM))
    secs = _float(opts.get("--seconds", EDIT_SECONDS))
    if (len(rest) > 1 or rest and not (rest[0].isdigit() and 1 <= int(rest[0]) <= len(chain))
            or frm is None or secs is None or frm < 0 or secs <= 0):
        print(f"voice edit [N] [--take STEM] [--from SEC] [--seconds N] [--out DEVICE] -- "
              f"N is 1 to {len(chain)}; `rtm.py voice` lists them")
        return 1
    # Refused while a take rolls, read from the state file, never by asking OBS: a
    # window opening mid-take takes the keyboard from Live, and the loop plays to the
    # Mac's default output, which is the MiniFuse -- whose loopback is how Live reaches
    # OBS (PROGRAM_SOURCE), so the loop would be recorded into the take.
    roll = state().get("rolling")
    if roll:
        print(f"a take is rolling ({roll.get('num')}{roll.get('part', '')}) -- a plugin "
              f"window would take the keyboard from Live, and its loop could land in the "
              f"recording; `rtm.py stop` first")
        return 1
    picks = [chain[int(rest[0]) - 1]] if rest else chain
    src, label = _edit_take(opts.get("--take"))
    if src is None and "--take" in opts:
        print(label)
        return 1
    out = opts.get("--out")
    if src is None:
        print(f"nothing to play ({label}) -- the window opens silent")
    else:
        dur = _probe(src)["seconds"]
        if dur is not None and frm >= dur:
            if "--from" in opts:
                print(f"{src.stem} is {_clock(dur)} long -- --from {frm:g} is past its end")
                return 1
            frm = max(0.0, dur - secs)        # a short take: its last minute, or all of it
        secs = min(secs, dur - frm) if dur is not None else secs
        label = f"{label} {_clock(frm)}–{_clock(frm + secs)}"
        if not out or AUDIO_DEVICE_HINT.lower() in out.lower():
            print(f"  ! it plays to {out or 'the default output'}: the {AUDIO_DEVICE_HINT}'s "
                  f"loopback is how Live reaches OBS, so the loop can land in a recording "
                  f"-- never start a take with this window open")
    close = os.environ.get("RTM_VOICE_CLOSE_AFTER")
    work = TAKES / ".review" / f".voice-edit-{os.getpid()}"
    fail = 0
    try:
        for c in picks:
            if c["missing"]:
                print(f"  ! {c['n']} {c['name']} is not installed at {c['plugin']} -- skipped")
                fail += 1
                continue
            print(f"opening {c['name']} -- loading can take a minute the first time; "
                  f"close its window to save", flush=True)
            play = []
            if src is not None:
                # built again for each plugin: the one before it may just have changed
                loop, lufs = _edit_loop(chain, c, src, frm, secs, work)
                if loop is None:
                    print(f"  no sound: {lufs} -- the window opens silent")
                else:
                    # the plugin hears the mic at its own level, as in `process`; the
                    # gain comes after it (voice.py), for the ear only
                    g, line = _edit_gain(c, loop, lufs, work)
                    print(line, flush=True)
                    play = ["--play", str(loop), "--gain", f"{g:.2f}", "--label", label,
                            *(["--out", out] if out else [])]
            try:
                rc = _host(["edit", str(c["plugin"]), str(c["state"]), *play,
                            *(["--close-after", close] if close else [])])
            except KeyboardInterrupt:
                print(f"  interrupted -- {c['name']}'s window closed, nothing saved")
                return 130
            fail += rc != 0
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return 1 if fail else 0


def cmd_voice_add(a):
    q = " ".join(a).strip()
    if not q:
        print("voice add NAME-OR-PATH -- e.g. voice add Nectar 4, or the path to a "
              ".vst3 or .component")
        return 1
    hits = _find_plugins(q)
    if not hits:
        print(f"no plugin matching {q!r} in " + ", ".join(str(d) for d in PLUGIN_DIRS))
        return 1
    if len(hits) > 1:
        print(f"{len(hits)} plugins match {q!r} -- say which:")
        for h in hits[:20]:
            print(f"    {h.stem}   ({h})")
        return 1
    plug, raw = hits[0], _series_raw()
    chain = _raw_chain(raw)
    n, slug_ = len(chain) + 1, _plugslug(plug.stem)
    used = {str(_at(str(c.get("state")))) for c in chain
            if isinstance(c, dict) and c.get("state")}
    # a state this plugin left behind when it was removed is its preset: keep it
    old = sorted((p for p in _at(f"voice/{SERIES_ID}").glob(f"*-{slug_}.state")
                  if str(p) not in used), key=lambda p: p.stat().st_mtime, reverse=True)
    rel, k = f"voice/{SERIES_ID}/{n}-{slug_}.state", 2
    while str(_at(rel)) in used:
        rel, k = f"voice/{SERIES_ID}/{n}-{slug_}-{k}.state", k + 1
    if old:
        rel = f"voice/{SERIES_ID}/{old[0].name}"
    chain.append({"name": plug.stem, "plugin": str(plug), "state": rel})
    _save_chain(raw, chain)
    print(f"added {n}  {plug.stem}  ({plug})")
    if old:
        when = datetime.datetime.fromtimestamp(old[0].stat().st_mtime)
        print(f"  its state from before is kept ({rel}, saved {when:%Y-%m-%d %H:%M}) -- "
              f"`rtm.py voice edit {n}` to change it")
    else:
        print(f"  no state yet -- `rtm.py voice edit {n}` opens its window; set it and "
              f"close the window to save")
    return 0


def cmd_voice_remove(a):
    raw = _series_raw()
    chain = _raw_chain(raw)
    if len(a) != 1 or not a[0].isdigit() or not 1 <= int(a[0]) <= len(chain):
        print(f"voice remove N -- N is 1 to {len(chain)}; `rtm.py voice` lists them"
              if chain else "no voice chain -- nothing to remove")
        return 1
    gone = chain.pop(int(a[0]) - 1)
    _save_chain(raw, chain)
    g = gone if isinstance(gone, dict) else {}
    print(f"removed {a[0]}  {g.get('name', '?')}"
          + (f" -- its saved state stays at {g['state']}, and comes back if it is "
             f"added again" if g.get("state") and _at(str(g["state"])).is_file() else ""))
    return _voice_list()


def cmd_voice_audition(a):
    """An excerpt of a take's mic, twice -- raw, then through the chain -- both
    through the delivery's own voice stages (loudnorm to the voice anchor, then to the
    delivered level, then the limiter), so they sit at the delivered loudness and
    Loudon compares the processing, not the volume. One file in takes/.review/:
    raw, AB_GAP of silence, then the chain."""
    usage = ("voice audition STEM [--from SEC] [--seconds N] -- e.g. voice audition "
             "RTM-Live12-30-1-Arpeggiator-t2; from 30 s for 45 s unless told")
    frm, secs, rest, i = 30.0, 45.0, [], 0
    while i < len(a):
        if a[i] in ("--from", "--seconds") and i + 1 < len(a) and _float(a[i + 1]) is not None:
            frm, secs = (_float(a[i + 1]), secs) if a[i] == "--from" else (frm, _float(a[i + 1]))
            i += 2
        else:
            rest.append(a[i])
            i += 1
    if len(rest) != 1 or frm < 0 or secs <= 0:
        print(usage)
        return 1
    stem = Path(rest[0]).stem if Path(rest[0]).suffix.lower() in VIDEO else rest[0]
    src = next((p for p in sorted(TAKES.iterdir())
                if p.stem == stem and p.suffix.lower() in VIDEO), None) if TAKES.is_dir() else None
    if src is None:
        print(f"no take named {stem!r} in {TAKES} -- the take's file name without "
              f"its extension")
        return 1
    chain = voice_chain()
    if not chain:
        print("no voice chain to audition -- `rtm.py voice add <plugin>` starts one")
        return 1
    bad = _voice_problems(chain)
    if bad:
        print("not ready to audition:")
        for b in bad:
            print(f"  ! {b}")
        return 1
    dur = _probe(src)["seconds"]
    if dur is not None:
        if frm >= dur:
            print(f"{stem} is {_clock(dur)} long -- --from {frm:g} is past its end")
            return 1
        secs = min(secs, dur - frm)
    pre = min(PREROLL, frm)
    rev = TAKES / ".review"          # one review file at a time, as `play` keeps it
    rev.mkdir(parents=True, exist_ok=True)
    for f in rev.iterdir():
        if f.is_file():
            f.unlink()
    work, target = rev / f".voice-{os.getpid()}", rev / f"{stem}-voice-ab.wav"
    work.mkdir(exist_ok=True)
    try:
        print(f"audition {stem}  {_clock(frm)}–{_clock(frm + secs)}: raw, then through "
              + " → ".join(c["name"] for c in chain), flush=True)
        t0 = time.time()
        raw = work / "ab.0.wav"
        ok, why = _extract_mic(src, raw, frm - pre, secs + pre)
        if not ok:
            print(f"  the mic track would not extract ({why})")
            return 1
        done = _chain_run(chain, {"ab": raw}, work, keep=True)
        if "ab" not in done:
            print("  the chain did not render the excerpt -- nothing to compare")
            return 1
        deliver = (f"atrim=start={pre:.3f},asetpts=PTS-STARTPTS,"
                   f"loudnorm=I={MIC_LUFS}:TP=-1.5:LRA=11,"
                   f"loudnorm=I={DELIVER_LUFS}:TP=-1.0:LRA=11,{DELIVER_TAIL},"
                   f"aformat=sample_fmts=fltp:channel_layouts=stereo")
        halves = (work / "raw.wav", work / "chain.wav")
        p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                            "-i", str(raw), "-i", str(done["ab"]), "-filter_complex",
                            f"[0:a]{deliver}[r];[1:a]{deliver}[p]",
                            "-map", "[r]", "-c:a", "pcm_f32le", str(halves[0]),
                            "-map", "[p]", "-c:a", "pcm_f32le", str(halves[1])],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if p.returncode == 0:
            p = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                                "-i", str(halves[0]), "-i", str(halves[1]), "-filter_complex",
                                f"anullsrc=r=48000:cl=stereo,atrim=duration={AB_GAP}[g];"
                                f"[0:a][g][1:a]concat=n=3:v=0:a=1[ab]",
                                "-map", "[ab]", "-c:a", "pcm_s24le", str(target)],
                               capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if p.returncode != 0:
            print(f"  the A/B would not build\n{p.stderr.strip()[:400]}")
            return 1
        lr, lc = _lufs(halves[0]), _lufs(halves[1])
        print(f"  raw    {_db(lr)} LUFS   0:00–{_clock(secs)} of the file")
        print(f"  chain  {_db(lc)} LUFS   {_clock(secs + AB_GAP)}–{_clock(2 * secs + AB_GAP)}"
              f"   (delivered level {_db(DELIVER_LUFS)} LUFS)")
        print(f"  -> {target}  ({time.time() - t0:.0f}s)")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if os.environ.get("RTM_NO_OPEN") == "1":
        print("  RTM_NO_OPEN=1 — not opening QuickTime")
        return 0
    subprocess.run(["open", "-a", "QuickTime Player", str(target)])
    return 0


COMMANDS = {"check": cmd_check, "setup": cmd_setup, "scenes": cmd_scenes,
            "show": cmd_show, "map": cmd_map, "goto": cmd_goto,
            "prev": cmd_prev, "next": cmd_next, "next-undone": cmd_next_undone,
            "part": cmd_part, "skip": cmd_skip,
            "take": cmd_take, "stop": cmd_stop, "abort": cmd_abort, "adopt": cmd_adopt,
            "cut": cmd_cut, "zoom": cmd_zoom, "opener": cmd_opener,
            "rate": cmd_rate, "comment": cmd_comment, "pick": cmd_pick,
            "unpick": cmd_unpick, "play": cmd_play, "delete": cmd_delete,
            "process": cmd_process, "levels": cmd_levels, "remaining": cmd_remaining,
            "series": cmd_series, "voice": cmd_voice}

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "show"
    if cmd not in COMMANDS:
        print(__doc__)
        sys.exit(1)
    try:
        sys.exit(COMMANDS[cmd](sys.argv[2:]))
    except ObsError as e:
        print(f"OBS: {e}")
        sys.exit(2)
