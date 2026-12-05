#!/usr/bin/env python3
"""rtm — the recording-day driver for LDN RTM.

Drives OBS over its WebSocket so a take is one command and OBS is never touched
by hand. The series file names the queue; the cursor lives in .rtm-state.json.

  python3 rtm.py check           preflight — verify the whole rig, change nothing
  python3 rtm.py setup           size + place the Live window, then check
  python3 rtm.py scenes          build or repair the two body scenes, then check
  python3 rtm.py show            what's queued, with its takes
  python3 rtm.py map [--json]    every section: what is done, what is left
  python3 rtm.py goto 29.3       jump to a section (29.3a for a part of one)
  python3 rtm.py prev | next     one section back or on, in manual order
  python3 rtm.py next-undone     the next section with no chosen take, in the
                                 series' proposed order
  python3 rtm.py part a|whole    record the queued section in parts (over the cap)
  python3 rtm.py skip            mark the section skipped on purpose, move on;
                                 again on a skipped section unmarks it
  python3 rtm.py take [clip]     card up, roll, cut to Live — then talk. `clip` cuts
                                 to BODY CLIP, the cam sized for Live's Clip View
  python3 rtm.py stop            end frame, stop, file the take, report on it — and
                                 stay, so the next take is one TAKE away
  python3 rtm.py abort           stop and file the take as a false start; stay
  python3 rtm.py adopt           file takes named the old way ({slug}.mov, no -tN)
                                 as their section's next take, measured
  python3 rtm.py rate 30.1 2 4   rate take 2 of 30.1, 1–5 stars (0 clears)
  python3 rtm.py comment 30.1 2 "missed Retrigger"
  python3 rtm.py pick 30.1 2     this take ships, whatever the stars say
  python3 rtm.py unpick 30.1     back to the best-rated take
  python3 rtm.py play 30.1 2     open a take in QuickTime, both tracks heard
  python3 rtm.py levels [secs]   watch real meters — proves signal is arriving
  python3 rtm.py process [--out DIR] [FILES...]
                                 normalise + finish. With no files, the chosen takes
                                 not yet rendered, into a final/ beside the takes;
                                 --out overrides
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
throwaway place; RTM_NO_OPEN=1 makes `play` build its file but not open QuickTime.
"""
import datetime
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from obs import Obs, ObsError  # noqa: E402

HERE = Path(__file__).resolve().parent
SERIES_DIR = HERE / "series"
DEFAULT_SERIES = "live-12"
# RTM_TAKES and RTM_STATE exist so the rig can be tested against a throwaway folder
# without touching a real day's takes or moving the real cursor.
STATE = Path(os.environ.get("RTM_STATE") or HERE / ".rtm-state.json")
TITLE, SUBTITLE = HERE / "title.txt", HERE / "subtitle.txt"   # the card OBS reads


_said = []


def _state_file():
    """The whole state file: {active, cursors: {series id: {index, part, rolling?}}}.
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
    "title_hold": 3.0,      # seconds of card before the work starts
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
TITLE_HOLD, END_HOLD = FORMAT["title_hold"], FORMAT["end_hold"]
CAP_SOFT, CAP_HARD = FORMAT["cap_soft"], FORMAT["cap_hard"]
AUTO_PICK = FORMAT["auto_pick"]
MIC_LUFS, PROGRAM_GAP, DELIVER_LUFS = (FORMAT["mic_lufs"], FORMAT["program_gap"],
                                       FORMAT["deliver_lufs"])
PROGRAM_LUFS = MIC_LUFS - PROGRAM_GAP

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


def write_card(r, part=""):
    TITLE.write_text(f"{r['num']}{part}  {r['title']}")
    SUBTITLE.write_text(SERIES_NAME)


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


def next_take(r, part):
    pat = re.compile(re.escape(f"{slug(r)}{'-' + part if part else ''}") + r"-t(\d+)\.\w+")
    ns = [int(m[1]) for p in TAKES.iterdir() if (m := pat.fullmatch(p.name))] \
        if TAKES.is_dir() else []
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
    return {                                            # chapter it omits comes after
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
    r = rs[i]
    if part is None:
        part = _landing_part(scan(rs).get(r["num"], []))
    s["index"], s["part"] = i, part
    save(s)
    write_card(r, part)
    return cmd_show(None)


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
    "scenes": {"TITLE", "END", *BODIES},
    "screen": dict(scale=0.5, crop=(0, 76, 272, 422), pos=(0, 0)),
}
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


def check(o=None, quiet=False):
    """Verify the rig. Returns a list of problems; empty means ready."""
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
            if (st["sourceWidth"], st["sourceHeight"]) != (4112, 2658) and msg not in bad:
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
    """Build or repair the body scenes over the socket, then check.

    BODY is the source of truth for what a body scene carries: every other body is
    given the same sources in the same order (the mics included), each item's
    transform, visibility and lock copied from BODY, and then every body's cam is
    set to its own box from BODIES. Safe to run again: it adds what is missing and
    resets what drifted, and removes nothing -- an extra source is reported, not
    deleted. Never hand-edit the scene JSON instead ([[OBS]] § Gotchas).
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
        for body in BODIES:
            if body == DEFAULT_BODY:
                continue
            if body not in scenes:
                o.call("CreateScene", {"sceneName": body})
                print(f"  + scene {body}")
            for it in src:
                name = it["sourceName"]
                if name not in _items(o, body):
                    o.call("CreateSceneItem", {"sceneName": body, "sourceName": name})
                    print(f"  + {body}: {name}")
                tf = o.transform(DEFAULT_BODY, name)
                keep = {k: tf[k] for k in SETTABLE if k in tf}
                if tf.get("boundsType") == "OBS_BOUNDS_NONE":
                    keep.pop("boundsWidth", None)     # the socket refuses a 0 box
                    keep.pop("boundsHeight", None)
                o.set_transform(body, name, **keep)
                iid = o.item_id(body, name)
                o.call("SetSceneItemEnabled", {"sceneName": body, "sceneItemId": iid,
                                               "sceneItemEnabled": it["sceneItemEnabled"]})
                o.call("SetSceneItemLocked", {"sceneName": body, "sceneItemId": iid,
                                              "sceneItemLocked": it["sceneItemLocked"]})
                o.call("SetSceneItemIndex", {"sceneName": body, "sceneItemId": iid,
                                             "sceneItemIndex": it["sceneItemIndex"]})
            extra = [n for n in _items(o, body) if n not in names]
            if extra:
                print(f"  ! {body} also carries {extra} -- left alone")
        for body, spec in BODIES.items():
            (px, py), (bw, bh) = spec["pos"], spec["bounds"]
            o.set_transform(body, "Webcam", positionX=px, positionY=py,
                            boundsType="OBS_BOUNDS_SCALE_OUTER",
                            boundsWidth=bw, boundsHeight=bh, cropToBounds=True)
            print(f"  {body:9s}  Webcam {bw}x{bh} at ({px},{py})  for Live's {spec['view']} View")
        print("preflight:")
        return 1 if check(o) else 0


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
    write_card(r, s["part"])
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
    s, rs, r = current()
    part = s["part"]
    write_card(r, part)
    TAKES.mkdir(parents=True, exist_ok=True)
    with Obs() as o:
        if not o.call("GetRecordStatus")["outputActive"]:
            _staging().mkdir(parents=True, exist_ok=True)
            o.call("SetRecordDirectory", {"recordDirectory": str(_staging())})
        bad = check(o, quiet=True)
        if bad:
            print("NOT READY — fix these first:")
            for b in bad:
                print(f"  ! {b}")
            return 1
        n = next_take(r, part)
        o.call("SetCurrentProgramScene", {"sceneName": "TITLE"})
        time.sleep(0.4)
        o.call("StartRecord")
        try:
            return _rolled(o, s, r, part, n, body)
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


def _rolled(o, s, r, part, n, body):
    """The take, from StartRecord on: confirm OBS is rolling, mark it, hold the card, cut."""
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
                    "started": _now()}
    save(s)
    m = marks()
    if r["num"] in m["skipped"]:            # recording it says it is not skipped
        m["skipped"].remove(r["num"])
        save_marks(m)
    print(f"● recording   {r['num']}{part}  {r['title']}   take {n}")
    time.sleep(max(0.0, TITLE_HOLD - (time.time() - t0)))
    if not o.call("GetRecordStatus")["outputActive"]:
        s.pop("rolling", None)
        save(s)
        o.call("SetCurrentProgramScene", {"sceneName": "END"})
        print("  ! OBS stopped recording during the title card — nothing usable was "
              "recorded; its log says why")
        return 1
    o.call("SetCurrentProgramScene", {"sceneName": body})
    print(f"  live on {body}, the cam for Live's {BODIES[body]['view']} View — talk. "
          f"`rtm.py stop` when you land the last word.")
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
    _write(dest.with_suffix(".json"), json.dumps(meta, indent=2))
    _card(r, part, n, dest, meta, audio)
    return 0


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
    return 0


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
    """
    if not shutil.which("ffmpeg"):
        print("ffmpeg not found — brew install ffmpeg")
        return 1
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
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"voice {MIC_LUFS:.0f} LUFS · program {PROGRAM_GAP:.0f} LU under · "
          f"delivered {DELIVER_LUFS:.0f} LUFS\n")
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
              f"[x]loudnorm=I={DELIVER_LUFS}:TP=-1.0:LRA=11,alimiter=limit=0.97[a]")
        cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src),
               "-filter_complex", fc, "-map", "0:v:0", "-map", "[a]",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
               "-movflags", "+faststart", str(dest)]
        print(f"  {src.name} ...", end="", flush=True)
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode != 0:
            print(f" FAILED\n{p.stderr.strip()[:400]}")
            fail += 1
        else:
            print(f" -> {dest.name}  ({dest.stat().st_size/1e6:.0f} MB)")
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


COMMANDS = {"check": cmd_check, "setup": cmd_setup, "scenes": cmd_scenes,
            "show": cmd_show, "map": cmd_map, "goto": cmd_goto,
            "prev": cmd_prev, "next": cmd_next, "next-undone": cmd_next_undone,
            "part": cmd_part, "skip": cmd_skip,
            "take": cmd_take, "stop": cmd_stop, "abort": cmd_abort, "adopt": cmd_adopt,
            "rate": cmd_rate, "comment": cmd_comment, "pick": cmd_pick,
            "unpick": cmd_unpick, "play": cmd_play,
            "process": cmd_process, "levels": cmd_levels, "remaining": cmd_remaining,
            "series": cmd_series}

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
