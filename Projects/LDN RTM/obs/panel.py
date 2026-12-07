#!/usr/bin/env python3
"""panel -- the recording control panel and navigator. Second screen, terminal look.

    python3 panel.py [--port N] [--no-open]       then open http://127.0.0.1:4477

Or one click: the LDN RTM app (~/Applications, Spotlight "LDN RTM") opens the panel, starting
it first if it is not running. launcher/make-app.sh builds it, from the main checkout.

Stdlib only; PyMuPDF (`fitz`), when installed, renders the source document's pages.
Every button shells out to rtm.py and shows you exactly what it ran and what came
back -- the panel never does anything rtm.py can't do from a shell, so there is one
behaviour to trust, not two. What the panel shows comes from one read, `rtm.py map
--json`, and nothing in here knows which series is being recorded: its name, the
titles, the source document and the chapter list all arrive in that JSON, so the
next series needs no change here.

To add a button, add one row to BUTTONS; if its verb is new, give the verb its
argument patterns in VERBS, the whitelist /run checks. That is the whole extension
story -- save two things. A verb that names a take by its file stem (delete, voice
audition) or a plugin by number (voice edit) is also checked against the map as it
is now (listed). A verb that runs for minutes goes in BACKGROUND: /run starts it
and answers at once, and the page polls /jobs.

  GET  /            the panel
  GET  /map         `rtm.py map --json`, cached about a second, shared by every tab
  GET  /status      obs reachable, recording, elapsed ms, the program scene and the
                    scene list -- cheap; a dead OBS never hangs it -- and the page's
                    build: a tab holding an older page reloads itself
  POST /run         {cmd, args:[...]} -> rtm.py, whitelisted, one at a time, no shell;
                    a BACKGROUND verb starts and answers at once, one such job at a time
  GET  /jobs        the background jobs: running or done, exit code, output so far
  GET  /source      the source tab: the cursor's pages, following it
  GET  /page/N.png  page N of the series' source document, rendered at 2x
  GET  /zoom.jpg    the ZOOM scene as OBS renders it, 384x216 JPEG, cached about a
                    second and shared by every tab; 204 when OBS or ZOOM is not there
  GET  /tokens.css  the design system's tokens, and /fonts/ its fonts

The third row cuts mid-take: BODY, ZOOM, OPENER and END, lit while their scene is on
air, keys B, Z, O and E (END is the end card: talk over it, then STOP); BODY goes back to the take's body, so it reads CLIP in a TAKE CLIP. A
take starts on OPENER, so B is the first cut of a take. Beside them, the section's ZOOM box and its nudges, locked while ZOOM is on air
in a take. To the right of the three rows, ZOOM itself, small: a screenshot every
1.5 s and straight after every command, so a nudge can be seen while BODY is on air.
Its frame lights while ZOOM is on air; it stops asking while the page is hidden.

PANEL_FAKE_REC=S makes /status report a recording that began S seconds before the
panel started, so the recording lock and the cap colours can be checked with OBS
idle. Never set it on a recording day.

Aesthetic per [[STIGMERGY]] § The look, the palace's one standing override to the
Loudon Live house style, documented in [[LDN RTM]] § The control panel: this is an
instrument, not a teaching artifact. Tokens and fonts are served from the real
design system rather than copied, so the panel drifts when the system does.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import threading
import time
import webbrowser
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
RTM = HERE / "rtm.py"
DESIGN = HERE.parents[2] / "_ops" / "stigmergy" / "design-system"
PORT = 4477

# label, rtm command, hint, look, when. One list per row; None is a spring, and a
# bare string is a small label.
#   look  "" plain · "hot" arms a take · "warn" ends one · "danger" throws one away
#         · "scene" a cut, lit while its scene is on air · "nudge" a small box move
#   when  "idle" only while nothing records · "rec" only while recording · "any"
#         · "box" idle, or in a take while ZOOM is off air (a move on air would be
#         recorded as a jump)
# {take} stands for the selected take: its address and number. {body} stands for the
# rolling take's own body -- `clip` for a TAKE CLIP, else `body` -- so BODY goes back
# to the scene the take began on.
BUTTONS = [
    [("◀ PREV", "prev", "one section back, in the source's order", "", "idle"),
     ("NEXT ▶", "next", "one section on, in the source's order", "", "idle"),
     ("NEXT UNDONE", "next-undone", "the next section with no chosen take, in the series' order",
      "", "idle"),
     ("SKIP", "skip", "mark this section skipped on purpose and move on -- again unmarks it",
      "", "idle"),
     None,
     ("TAKE", "take", "roll on the opener and talk from the first frame -- B cuts to the body", "hot", "idle"),
     ("TAKE CLIP", "take clip", "the same, on the cam sized for clip view", "hot", "idle"),
     ("STOP", "stop", "end frame, stop, file the take -- and stay for the next", "warn", "rec"),
     None,
     ("ABORT", "abort", "stop and file this as a false start, not a take", "danger", "rec")],
    [("PLAY", "play {take}", "open the selected take, both tracks heard", "", "idle"),
     ("LEVELS", "levels 5", "watch the real meters for 5 s -- talk, and play something", "", "idle"),
     ("CHECK", "check", "preflight only -- changes nothing", "", "any"),
     ("SETUP", "setup", "frame the program's window, then check the rig", "", "idle"),
     ("SCENES", "scenes", "build or repair the body scenes, ZOOM, OPENER and END, then check", "", "idle"),
     ("PROCESS", "process", "normalise and finish the chosen takes", "", "idle")],
    ["cut",
     ("BODY", "cut {body}", "cut to the body -- the scene this take began on -- key B", "scene", "any"),
     ("ZOOM", "cut zoom", "cut to ZOOM: the device in the box, filling the frame -- key Z",
      "scene", "any"),
     ("OPENER", "cut opener", "cut to OPENER: the opening frame, you beside the device -- key O",
      "scene", "any"),
     ("END", "cut end", "cut to END: the end card, you beside it, the mic on -- key E. "
      "STOP holds it a beat and stops", "scene", "any"),
     None,
     "box",
     ("◀", "zoom left", "move this section's zoom box left, a tenth of its width", "nudge", "box"),
     ("▶", "zoom right", "move this section's zoom box right, a tenth of its width", "nudge", "box"),
     ("▲", "zoom up", "move this section's zoom box up, a tenth of its height", "nudge", "box"),
     ("▼", "zoom down", "move this section's zoom box down, a tenth of its height", "nudge", "box"),
     ("◂▸", "zoom wider", "widen this section's box to the right, a tenth -- more of the chain; it zooms out once the picture is full width", "nudge", "box"),
     ("▸◂", "zoom narrower", "narrow this section's box from the right, a tenth -- less of the chain",
      "nudge", "box"),
     ("↺", "zoom reset", "this section's box back to the default: the first device right of the cam",
      "nudge", "box")],
]

# What /run will pass to rtm.py: each verb and the argument shapes it takes. The
# browser does not get a shell -- only these, as an argument list.
ADDR = r"\d+(?:\.\d+)*[a-z]?"
TAKE_N = r"[1-9]\d{0,3}"
STEM = r"[A-Za-z0-9][^\x00-\x1f\x7f/\\]{0,250}"    # a take's file stem -- and listed() must
VERBS = {                                          # find it in the map, or /run refuses
    **{v: [()] for v in ("setup", "check", "scenes", "show", "skip", "stop", "abort",
                         "process", "remaining", "prev", "next", "next-undone")},
    "levels":  [(r"[1-9]|[12]\d|30",)],
    "take":    [(), ("clip",)],
    "goto":    [(ADDR,)],
    "part":    [(r"[a-z]|whole",)],
    "rate":    [(ADDR, TAKE_N, r"[0-5]")],
    "comment": [(ADDR, TAKE_N, r"[^\x00-\x1f\x7f]{0,500}")],
    "pick":    [(ADDR, TAKE_N)],
    "unpick":  [(ADDR,)],
    "play":    [(ADDR, TAKE_N)],
    "delete":  [(STEM,)],
    "voice":   [("edit", r"[1-9]\d?"), ("audition", STEM)],
    "cut":     [(r"body|clip|zoom|opener|end",)], # END is the end card; TITLE is retired
    "zoom":    [(), (r"left|right|up|down|wider|narrower|reset",)],
}
TIMEOUT = {"process": 3600}     # seconds; every other verb gets 180
# These run in the background: /run starts one and answers at once, the page polls
# /jobs, and every other button stays live. `voice edit` blocks until the plugin
# window is closed (Nectar alone takes about two minutes to load), `voice audition`
# renders for a minute or two; neither has a timeout. One at a time.
BACKGROUND = {("voice", "edit"), ("voice", "audition")}


def offered(cmd, args):
    if not isinstance(cmd, str) or not isinstance(args, list) \
            or not all(isinstance(a, str) for a in args):
        return False
    return any(len(f) == len(args) and all(re.fullmatch(p, a) for p, a in zip(f, args))
               for f in VERBS.get(cmd, ()))


def listed(cmd, args):
    """The whitelist's second half, read from the map as it is now: a take named by
    its stem must be one the TAKES box lists, a plugin named by number one in the
    voice chain. -> None when it is, else why not."""
    stem = args[0] if cmd == "delete" else \
        args[1] if cmd == "voice" and args[0] == "audition" else None
    plug = args[1] if cmd == "voice" and args[0] == "edit" else None
    if stem is None and plug is None:
        return None
    _c, _b, data = get_map()
    if not data:
        return "the map will not read, so the panel cannot check what it names"
    if stem is not None:
        with _jobs_lock:
            if cmd == "delete" and any(j["state"] == "running" and j["args"][1:] == ["audition", stem]
                                       for j in _jobs):
                return f"{stem} is being auditioned -- delete it when that is done"
        if any(Path(str(t.get("file", ""))).stem == stem for t in data["now"]["takes"]):
            return None
        return f"{stem} is not a take the panel lists now -- the map moved; look again"
    if any(str(p.get("n")) == plug for p in (data.get("voice") or {}).get("chain") or []):
        return None
    return f"no plugin {plug} in the voice chain"


def _rtm(argv, timeout):
    return subprocess.run([sys.executable, str(RTM), *argv], capture_output=True, text=True,
                          timeout=timeout, cwd=HERE, env=os.environ.copy(),
                          stdin=subprocess.DEVNULL)


# ── commands: one at a time ────────────────────────────────────────────────
_run_lock = threading.Lock()
_gen = [0]      # bumped after every command, so a map read that overlapped one is not kept


def run_rtm(cmd, args):
    shown = "rtm.py " + shlex.join([cmd, *args])
    with _run_lock:
        try:
            p = _rtm([cmd, *args], TIMEOUT.get(cmd, 180))
            res = {"cmd": shown, "out": (p.stdout + p.stderr).rstrip(), "code": p.returncode}
        except subprocess.TimeoutExpired as e:
            res = {"cmd": shown, "out": f"timed out after {e.timeout:.0f}s", "code": 124}
        _gen[0] += 1          # whatever ran may have moved the cursor or the files:
        _map["t"] = -1e9      # the next /map reads afresh
        _st["t"] = -1e9       # and the next /status: a cut has moved the program scene
        _zp["t"] = -1e9       # and the next /zoom.jpg: a nudge or a move has moved the box
    return res


# ── jobs: the long commands, in the background ─────────────────────────────
_jobs_lock = threading.Lock()
_jobs = []          # the last few, newest last; at most one running
JOBS_KEPT = 8


def _public(j):
    end = j["ended"] or time.time()
    return {"id": j["id"], "cmd": j["cmd"], "args": j["args"], "state": j["state"],
            "code": j["code"], "elapsed": round(end - j["started"], 1),
            "ended_at": time.strftime("%H:%M", time.localtime(j["ended"])) if j["ended"] else None,
            "out": j["out"][-6000:]}


def start_job(cmd, args):
    """Start a BACKGROUND command and answer at once -> (http code, result)."""
    shown = "rtm.py " + shlex.join([cmd, *args])
    with _jobs_lock:
        live = next((j for j in _jobs if j["state"] == "running"), None)
        if live:
            return 409, {"cmd": shown, "code": 1,
                         "out": f"{live['cmd']} is still running -- one voice job at a time"}
        env = dict(os.environ, PYTHONUNBUFFERED="1")    # lines as they come, not at the end
        try:
            p = subprocess.Popen([sys.executable, str(RTM), cmd, *args], cwd=HERE, env=env,
                                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, errors="replace")
        except OSError as e:
            return 500, {"cmd": shown, "out": f"could not start it: {e}", "code": 1}
        job = {"id": (_jobs[-1]["id"] + 1) if _jobs else 1, "cmd": shown,
               "args": [cmd, *args], "state": "running", "code": None,
               "started": time.time(), "ended": None, "out": ""}
        _jobs.append(job)
        del _jobs[:-JOBS_KEPT]
    threading.Thread(target=_watch, args=(job, p), daemon=True).start()
    what = ("the plugin window opens -- Nectar can take two minutes to load. Close it "
            "when you are done; it saves then, and the panel says so"
            if args[0] == "edit" else
            "rendering raw and processed -- QuickTime opens when it is ready")
    return 200, {"cmd": shown, "out": f"started in the background: {what}", "code": 0,
                 "job": _public(job)}


def _watch(job, p):
    for line in p.stdout:
        with _jobs_lock:
            job["out"] = (job["out"] + line)[-20000:]
    code = p.wait()
    with _jobs_lock:
        job.update(state="done", code=code, ended=time.time())
    _gen[0] += 1          # an edit saves a plugin's state: the map's chain moved
    _map["t"] = -1e9


def jobs():
    with _jobs_lock:
        return {"jobs": [_public(j) for j in _jobs]}


# ── the map: one read, shared ──────────────────────────────────────────────
MAP_TTL = 1.0
_map_lock = threading.Lock()
_map = {"t": -1e9, "code": 502, "body": b"", "data": None}


def get_map():
    with _map_lock:
        if time.monotonic() - _map["t"] < MAP_TTL:
            return _map["code"], _map["body"], _map["data"]
        g, data = _gen[0], None
        try:
            p = _rtm(["map", "--json"], 30)
            if p.returncode == 0:
                data = json.loads(p.stdout)
                body = p.stdout.encode()
            else:
                why = f"exit {p.returncode}: {(p.stdout + p.stderr).strip()[-1500:]}"
        except subprocess.TimeoutExpired:
            why = "timed out after 30s"
        except ValueError as e:
            why = f"not JSON ({e})"
        if data is None:
            body = json.dumps({"error": f"rtm.py map --json failed -- {why}"}).encode()
        _map.update(t=time.monotonic() if _gen[0] == g else -1e9,
                    code=200 if data is not None else 502, body=body, data=data)
        return _map["code"], _map["body"], _map["data"]


# ── recording status: cheap, never hangs ───────────────────────────────────
FAKE_REC = os.environ.get("PANEL_FAKE_REC", "")
_T0 = time.monotonic()
_st_lock = threading.Lock()
_st = {"t": -1e9, "v": None}


def rec_status():
    if FAKE_REC not in ("", "0"):
        try:
            lead = float(FAKE_REC)
        except ValueError:
            lead = 0.0
        return {"obs": True, "recording": True, "fake": True, "program": None, "scenes": [],
                "ms": int((time.monotonic() - _T0 + lead) * 1000)}
    with _st_lock:
        if _st["v"] and time.monotonic() - _st["t"] < 0.4:
            return _st["v"]
        v = {"obs": False, "recording": False, "ms": 0, "program": None, "scenes": []}
        try:
            if str(HERE) not in sys.path:
                sys.path.insert(0, str(HERE))
            from obs import Obs
            with Obs(timeout=1.0) as o:
                r = o.call("GetRecordStatus")
                sl = o.call("GetSceneList")      # the program scene, for the lit cut
            v = {"obs": True, "recording": bool(r.get("outputActive")),
                 "ms": int(r.get("outputDuration") or 0),
                 "program": sl.get("currentProgramSceneName"),
                 "scenes": [x["sceneName"] for x in sl.get("scenes") or []]}
        except Exception:
            pass
        _st.update(t=time.monotonic(), v=v)
        return v


# ── the ZOOM preview: a small screenshot, shared ───────────────────────────
# GetSourceScreenshot of ZOOM at 384x216 took about 5 ms of OBS's time (median of 15,
# 4.4-8.9 ms, a fresh connection included) on 2026-12-05, measured with OBS idle; at
# most one a second, however many tabs ask. A screenshot reads and changes nothing.
ZPREV_TTL, ZPREV_W, ZPREV_H, ZPREV_Q = 1.0, 384, 216, 70
_zp_lock = threading.Lock()
_zp = {"t": -1e9, "jpg": None}


def zoom_preview():
    """ZOOM as OBS renders it, as JPEG bytes -- or None when OBS is shut or there is no
    ZOOM scene. A dead OBS costs a second at most, as for /status."""
    with _zp_lock:
        if time.monotonic() - _zp["t"] < ZPREV_TTL:
            return _zp["jpg"]
        g, jpg = _gen[0], None
        try:
            if str(HERE) not in sys.path:
                sys.path.insert(0, str(HERE))
            from obs import Obs
            with Obs(timeout=1.0) as o:
                r = o.call("GetSourceScreenshot", {
                    "sourceName": "ZOOM", "imageFormat": "jpg", "imageWidth": ZPREV_W,
                    "imageHeight": ZPREV_H, "imageCompressionQuality": ZPREV_Q}, tolerate=True)
            if r and r.get("imageData"):
                jpg = base64.b64decode(r["imageData"].split(",", 1)[1])
        except Exception:
            pass
        # a command that ran meanwhile may have moved the box: keep this one only if not
        _zp.update(t=time.monotonic() if _gen[0] == g else -1e9, jpg=jpg)
        return jpg


# ── the source document's pages ────────────────────────────────────────────
PAGE_CACHE, ZOOM = 40, 2.0
_fitz_lock = threading.Lock()
_pages = OrderedDict()      # (pdf, mtime, n) -> png
_docs = {}                  # pdf -> (mtime, doc)


def source_pdf():
    """The series' source PDF, from the map -- or None."""
    _c, _b, data = get_map()
    src = ((data or {}).get("series") or {}).get("source") or {}
    if not src.get("pdf"):
        return None
    p = Path(str(src["pdf"])).expanduser()
    return p if p.is_absolute() else HERE / p


def render_page(pdf, n):
    import fitz     # PyMuPDF; only the source tab needs it
    mtime = pdf.stat().st_mtime_ns
    key = (str(pdf), mtime, n)
    with _fitz_lock:
        if key in _pages:
            _pages.move_to_end(key)
            return _pages[key]
        held = _docs.get(str(pdf))
        if not held or held[0] != mtime:
            if held:
                held[1].close()
            held = _docs[str(pdf)] = (mtime, fitz.open(str(pdf)))
        doc = held[1]
        if not 1 <= n <= doc.page_count:
            return None
        png = doc[n - 1].get_pixmap(matrix=fitz.Matrix(ZOOM, ZOOM)).tobytes("png")
        _pages[key] = png
        while len(_pages) > PAGE_CACHE:
            _pages.popitem(last=False)
        return png


# ── the panel ──────────────────────────────────────────────────────────────
PAGE = r"""<!doctype html><html><head><meta charset="utf-8">
<title>panel</title>
<link rel="stylesheet" href="/tokens.css">
<style>
* { box-sizing: border-box; border-radius: 0 !important; }
html, body { height: 100%; }
body { background: var(--bg); color: var(--phosphor); margin: 0; padding: 10px 14px 12px;
       font-family: 'IBM Plex Mono', monospace; font-size: 14px; line-height: 1.4em;
       text-shadow: 0 0 6px currentColor; display: flex; flex-direction: column;
       gap: 12px; overflow: hidden; }
.dim { color: var(--phosphor-dim); } .white { color: var(--phosphor-white); }
.amber { color: var(--ansi-bright-yellow); } .red { color: var(--ansi-bright-red); }
.grow { flex: 1; }
[hidden] { display: none !important; }
@keyframes blink { 50% { opacity: 0; } }
.blink { animation: blink 1.1s steps(1) infinite; }

/* top line */
.top { display: flex; align-items: baseline; gap: 2.5ch; white-space: nowrap; }
.top h1 { font-family: 'VT323', monospace; font-size: 32px; line-height: 1; font-weight: 400;
          letter-spacing: 2px; text-transform: uppercase; margin: 0; color: var(--phosphor-white);
          flex: 1; min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.rec { color: var(--phosphor-white); } .rec .blink { color: var(--ansi-bright-red); }
.rec.amber { color: var(--ansi-bright-yellow); } .rec.red { color: var(--ansi-bright-red); }
a.src { color: var(--ansi-bright-cyan); text-decoration: none; border-bottom: 1px dashed currentColor;
        cursor: var(--cursor-pointer, pointer); }
a.src:hover { background: var(--ansi-bright-cyan); color: var(--bg); text-shadow: none; }

/* boxes, labelled on their own border */
.box { position: relative; border: 3px double var(--phosphor-dim); padding: 9px 12px 7px; }
.box > .lbl, .box > .lblr { position: absolute; top: -0.78em; background: var(--bg); padding: 0 1ch;
       color: var(--phosphor-dim); letter-spacing: 1px; font-size: 12px; line-height: 1.4em; }
.box > .lbl { left: 1ch; text-transform: uppercase; } .box > .lblr { right: 1ch; }

/* NOW */
.now1 { display: flex; align-items: center; gap: 2ch; white-space: nowrap; min-width: 0; }
.big { font-family: 'VT323', monospace; font-size: 28px; line-height: 1.05; color: var(--phosphor-white);
       overflow: hidden; text-overflow: ellipsis; flex: none; max-width: 62%; }
#nowglyph { font-size: 18px; }
.chips { display: flex; gap: 4px; flex: none; }
.chip { background: transparent; border: 1px solid var(--phosphor-dim); color: var(--phosphor);
        font: inherit; font-size: 13px; text-shadow: inherit; padding: 0 0.8ch; line-height: 1.5em;
        cursor: var(--cursor-pointer, pointer); transition: background 100ms steps(2), color 100ms steps(2); }
.chip:hover:not(:disabled) { background: var(--phosphor-deep); }
.chip.on { background: var(--phosphor); color: var(--bg); text-shadow: none; border-color: var(--phosphor); }
.chip.add { color: var(--phosphor-dim); border-style: dashed; }
.chip:disabled { opacity: .35; cursor: var(--cursor-not-allowed, not-allowed); }
.chip.on:disabled { opacity: .6; }
.meta { color: var(--phosphor-dim); flex: none; }
#nextup { flex: 0 1000 auto; min-width: 0; overflow: hidden; text-overflow: ellipsis; }  /* gives way before the title */
/* the subsection lines and the takes list keep one height whatever they hold, so the
   buttons below never move between sections or when a take lands */
.subs { margin-top: 2px; font-size: 12px; line-height: 1.45em; height: 2.9em; color: var(--phosphor-dim);
        display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.subs a { color: inherit; cursor: var(--cursor-pointer, pointer); }
.subs a:hover { color: var(--phosphor); }
.err { color: var(--ansi-bright-red); }

/* TAKES */
.takes { height: 135px; overflow-y: auto; position: relative; }
.take { display: grid; align-items: center; column-gap: 1ch; padding: 1px 0.5ch; height: 27px;
        grid-template-columns: 1.5ch 4ch 5ch 9ch minmax(8ch, 1fr) 17ch 2.5ch 18ch 2.5ch 2.5ch; }
.withparts .take { grid-template-columns: 1.5ch 4ch 2ch 5ch 9ch minmax(8ch, 1fr) 17ch 2.5ch 18ch 2.5ch 2.5ch; }
/* a voice chain in the map adds HEAR VOICE between play and delete */
.withvoice .take { grid-template-columns: 1.5ch 4ch 5ch 9ch minmax(8ch, 1fr) 17ch 2.5ch 18ch 2.5ch 11ch 2.5ch; }
.withparts.withvoice .take { grid-template-columns: 1.5ch 4ch 2ch 5ch 9ch minmax(8ch, 1fr) 17ch 2.5ch 18ch 2.5ch 11ch 2.5ch; }
.take:hover { background: color-mix(in srgb, var(--phosphor-deep) 60%, transparent); }
.take.sel { background: var(--phosphor-deep); }
.take .mk { color: var(--ansi-bright-yellow); }
.take.stale { opacity: .5; }
@keyframes flash { 0% { background: var(--ansi-bright-yellow); } 100% { background: var(--phosphor-deep); } }
.take.flash { animation: flash 1.8s steps(6) 1; }
.stars { white-space: nowrap; font-size: 16px; }
.st { display: inline-block; width: 1.6ch; text-align: center; color: var(--phosphor-dim);
      cursor: var(--cursor-pointer, pointer); }
.st.on { color: var(--phosphor); } .st:hover { color: var(--phosphor-white); }
input.cm { width: 100%; background: transparent; border: 0; border-bottom: 1px dashed var(--phosphor-dim);
           color: var(--phosphor-white); font: inherit; text-shadow: inherit; padding: 1px 0.5ch; }
input.cm::placeholder { color: var(--phosphor-dim); opacity: .6; }
input.cm:focus { border-bottom: 1px solid var(--phosphor); background: var(--bg); }
.pk { color: var(--phosphor-dim); white-space: nowrap; font-size: 13px; }
.take button { background: transparent; border: 0; padding: 0; font: inherit; font-size: 15px;
               color: var(--phosphor-dim); text-shadow: inherit; cursor: var(--cursor-pointer, pointer); }
.take button:hover:not(:disabled) { color: var(--phosphor-white); }
.take button.pick.on { color: var(--ansi-bright-yellow); }
.take button.hear { font-size: 12px; letter-spacing: .5px; white-space: nowrap; text-align: left; }
.take button.hear.on { color: var(--ansi-bright-yellow); }
.take button.del:hover:not(:disabled) { color: var(--ansi-bright-red); }
.take button:disabled { opacity: .3; cursor: var(--cursor-not-allowed, not-allowed); }
.ships { white-space: nowrap; color: var(--ansi-bright-yellow); }
.empty { color: var(--phosphor-dim); padding: 2px 0.5ch; }

/* commands */
.cmds { display: flex; flex-direction: column; gap: 8px; }
.crow { display: flex; gap: 8px; align-items: stretch; }
.crow .sp { flex: 1; }
button.cmd { background: transparent; border: 1px solid var(--phosphor-dim); color: var(--phosphor);
             font: inherit; text-shadow: inherit; padding: 6px 13px; letter-spacing: 1px; white-space: nowrap;
             cursor: var(--cursor-pointer, pointer); transition: background 120ms steps(3), color 120ms steps(3); }
button.cmd:hover:not(:disabled) { background: var(--phosphor); color: var(--fg-inverted); text-shadow: none; }
button.cmd:disabled { opacity: .3; cursor: var(--cursor-not-allowed, not-allowed); }
button.cmd.hot { border-color: var(--ansi-bright-yellow); color: var(--ansi-bright-yellow); }
button.cmd.hot:hover:not(:disabled) { background: var(--ansi-bright-yellow); }
button.cmd.warn { border-color: var(--ansi-bright-red); color: var(--ansi-bright-red); }
button.cmd.warn.armed { background: color-mix(in srgb, var(--ansi-bright-red) 22%, transparent);
                        font-weight: 600; padding-left: 22px; padding-right: 22px; }
button.cmd.warn:hover:not(:disabled) { background: var(--ansi-bright-red); }
button.cmd.danger { border: 1px dashed var(--ansi-bright-red); color: var(--ansi-bright-red); font-size: 12px; }
button.cmd.danger:hover:not(:disabled) { background: var(--ansi-bright-red); }
/* the cuts, lit while their scene is on air, and the zoom box's nudges */
button.cmd.scene { min-width: 9ch; }
button.cmd.scene.on { background: var(--phosphor); color: var(--bg); text-shadow: none; border-color: var(--phosphor); }
button.cmd.scene.on:disabled { opacity: .6; }
button.cmd.nudge { padding: 6px 0; min-width: 4.5ch; letter-spacing: 0; }
.crow .clbl { align-self: center; color: var(--phosphor-dim); font-size: 12px; letter-spacing: 1px;
              text-transform: uppercase; white-space: nowrap; }
/* ZOOM, small, to the right of the three rows: as tall as they are, 16:9 */
.cmdsz { display: flex; gap: 8px; align-items: stretch; }
.cmdsz .cmds { flex: 1; min-width: 0; }
.zprev { flex: none; width: 208px; position: relative; border: 1px solid var(--phosphor-dim);
         background: var(--bg); }
.zprev.on { border-color: var(--phosphor); }
.zprev img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; display: block; }
.zprev .zl { position: absolute; top: -0.78em; left: 1ch; background: var(--bg); padding: 0 0.6ch;
             color: var(--phosphor-dim); font-size: 12px; line-height: 1.4em; letter-spacing: 1px; }
.zprev.on .zl { color: var(--phosphor); }
.zprev .zn { position: absolute; inset: 0; display: none; align-items: center; justify-content: center;
             color: var(--phosphor-dim); font-size: 12px; }
.zprev.none img { visibility: hidden; } .zprev.none .zn { display: flex; }

/* VOICE */
.vchain { display: flex; flex-wrap: wrap; gap: 3px 3ch; align-items: center; }
.plug { display: flex; gap: 1ch; align-items: center; white-space: nowrap; }
.vjob { margin-top: 4px; font-size: 13px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
        color: var(--phosphor-dim); }

/* the confirm */
dialog { background: var(--bg); color: var(--phosphor); border: 3px double var(--ansi-bright-red);
         padding: 14px 18px 12px; max-width: min(78ch, 90vw); font: inherit; text-shadow: inherit; }
dialog::backdrop { background: color-mix(in srgb, var(--bg) 72%, transparent); }
dialog .q { font-family: 'VT323', monospace; font-size: 28px; line-height: 1.05; color: var(--phosphor-white);
            margin-bottom: 8px; }
dialog .f { color: var(--phosphor-white); overflow-wrap: anywhere; }
dialog p { margin: 4px 0; }
dialog .acts { display: flex; gap: 8px; justify-content: flex-end; margin-top: 14px; }

/* MAP */
.mapbox { flex: 1; min-height: 0; display: flex; flex-direction: column; }
.maphead { display: flex; align-items: center; gap: 2.5ch; white-space: nowrap; }
.maphead label { color: var(--phosphor-dim); display: flex; align-items: center; gap: 1ch; }
#find { background: transparent; border: 0; border-bottom: 1px dashed var(--phosphor-dim); width: 22ch;
        color: var(--phosphor-white); font: inherit; text-shadow: inherit; padding: 0 0.5ch; }
#find:focus { border-bottom: 1px solid var(--phosphor); }
#find::placeholder { color: var(--phosphor-dim); opacity: .6; }
.map { flex: 1; min-height: 0; overflow-y: auto; position: relative; margin-top: 6px; }
.ch, .sec { display: grid; column-gap: 1ch; white-space: nowrap; cursor: var(--cursor-pointer, pointer);
            padding: 0 0.5ch; }
.ch { grid-template-columns: 1.5ch 3ch 1fr 8ch; color: var(--phosphor); margin-top: 2px; }
.ch .t { overflow: hidden; text-overflow: ellipsis; text-transform: uppercase; letter-spacing: .5px; }
.ch .n { text-align: right; color: var(--phosphor-dim); }
.ch.holds .t { color: var(--phosphor-white); }
.ch:hover { background: color-mix(in srgb, var(--phosphor-deep) 60%, transparent); }
.sec { grid-template-columns: 2ch 1.5ch 7ch 1fr 4ch 8ch 10ch 6ch; }
.sec .t { overflow: hidden; text-overflow: ellipsis; }
.sec .r { text-align: right; }
.sec:hover { background: var(--phosphor-deep); }
.sec.cur { background: var(--phosphor); color: var(--bg); text-shadow: none; }
.sec.cur * { color: var(--bg) !important; }
body.rec .sec, body.busy .sec { cursor: var(--cursor-not-allowed, not-allowed); }
body.rec .sec:not(.cur):hover { background: transparent; }
.g-todo { color: var(--phosphor-dim); } .g-takes { color: var(--phosphor); }
.g-done { color: var(--ansi-bright-yellow); } .g-processed { color: var(--phosphor-white); }
.g-skipped { color: var(--phosphor-dim); }

/* OUTPUT */
.outbar { display: flex; gap: 2ch; align-items: baseline; white-space: nowrap; cursor: var(--cursor-pointer, pointer); }
.outbar .tog { color: var(--phosphor-dim); flex: none; }
.outbar .last { flex: 1 1 auto; min-width: 0; overflow: hidden; text-overflow: ellipsis; }
.outbar .hint { flex: 0 1 auto; max-width: 58%; overflow: hidden; text-overflow: ellipsis; color: var(--phosphor-dim); }
pre#out { white-space: pre-wrap; margin: 6px 0 0; max-height: 9.8em; overflow-y: auto;
          color: var(--phosphor-white); font-size: 13px; }
pre#out.red { color: var(--ansi-bright-red); }
</style></head><body>

<div class="top">
  <h1 id="series">&nbsp;</h1>
  <span id="obs" class="dim">obs ?</span>
  <span id="rec" class="rec"></span>
  <span id="disk" class="dim"></span>
  <a id="src" class="src" href="/source" target="rtm-source" hidden data-hint="the source's pages for this section, in their own window"></a>
</div>

<div class="box"><span class="lbl">NOW</span>
  <div class="now1">
    <span id="nowglyph"></span><span id="nowtitle" class="big">--</span>
    <span id="chips" class="chips"></span>
    <span class="grow"></span>
    <span id="pages" class="meta"></span>
    <span id="nextup" class="meta"></span>
  </div>
  <div id="subs" class="subs"></div>
</div>

<div class="box"><span class="lbl" id="takeslbl">TAKES</span><span class="lblr" id="keyhint"></span>
  <div id="takes" class="takes"></div>
</div>

<div class="cmdsz">
  <div class="cmds" id="cmds"></div>
  <div class="zprev none" id="zprev" data-hint="ZOOM as OBS renders it, every 1.5 s and after each nudge -- lit while it is on air">
    <img id="zimg" alt=""><span class="zl">ZOOM</span><span class="zn" id="zn">no picture</span>
  </div>
</div>

<div class="box" id="voicebox" hidden><span class="lbl">VOICE</span><span class="lblr" id="voicest"></span>
  <div id="vchain" class="vchain"></div>
  <div id="vjob" class="vjob"></div>
</div>

<div class="box mapbox"><span class="lbl">MAP</span>
  <div class="maphead">
    <label>find <input id="find" type="search" placeholder="30.1 or a title" autocomplete="off" spellcheck="false"
      data-hint="/ to find -- a number prefix or part of a title; enter goes to the first; esc clears"></label>
    <label><input id="left" type="checkbox"> only what's left</label>
    <span class="grow"></span>
    <span id="totals" class="dim"></span>
  </div>
  <div id="map" class="map"></div>
</div>

<div class="box" id="outbox"><span class="lbl">OUTPUT</span>
  <div class="outbar" id="outbar"><span class="tog" id="outtog">[+]</span><span class="last" id="last">ready.</span><span class="hint" id="hint"></span></div>
  <pre id="out" hidden></pre>
</div>

<dialog id="dlg"><form method="dialog">
  <div class="q" id="dlgq"></div>
  <div id="dlgbody"></div>
  <div class="acts">
    <button class="cmd" value="cancel" autofocus>CANCEL</button>
    <button class="cmd warn" value="trash">MOVE TO TRASH</button>
  </div>
</form></dialog>

<script>
const BTNS = __BUTTONS__;
// the page this server sends now: a tab opened before the panel was restarted on new code reloads
// itself at its next status poll, between commands, so new buttons appear without a manual reload
// (Loudon, 2026-12-06: "I still only see Body and Zoom in the cut row" -- his tab was older than them)
const BUILD = '__BUILD__';
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g,
  c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const FALLBACK = {id: 'ldn-rtm', name: 'LDN RTM', source: null};
const GLYPH = {todo: '○', takes: '●', done: '◆', processed: '✓', skipped: '–'};
const DONEISH = new Set(['done', 'processed', 'skipped']);
const ADDR = /^\d+(\.\d+)*[a-z]?$/;

let M = null, mapSig = '', mapErr = '', firstMap = true;
let S = {obs: false, recording: false, ms: 0}, sAt = performance.now(), pollT = 0;
let busy = 0, queue = Promise.resolve();
let sel = null;           // {num, part, take, clicked, forPart}
let lastNow = '';         // num|part: a change resets the selection and moves the map
let flashK = null, hotUntil = 0, takesStale = false;
let J = null, jAt = 0, jDone = 0, jFirst = true, jobT = 0, vjKey = '';   // the newest voice job
const stemOf = f => String(f || '').replace(/\.[^.]*$/, '');

const series = () => (M && M.series) || FALLBACK;
function LS(k, v) {
  const key = 'rtm-nav:' + (series().id || series().name) + ':' + k;
  if (v === undefined) { try { return JSON.parse(localStorage.getItem(key)); } catch (e) { return null; } }
  localStorage.setItem(key, JSON.stringify(v));
}
const clock = s => s == null ? '?:??' : Math.floor(Math.round(s) / 60) + ':' + String(Math.round(s) % 60).padStart(2, '0');
const mmss = ms => { const s = Math.floor(ms / 1000); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };
// whole dB, but a tenth near the top, where -0.4 and 0 mean different things
const dB = v => { if (v == null) return '–'; const r = v > -3 ? Math.round(v * 10) / 10 : Math.round(v);
                  return (r < 0 ? '−' : '') + Math.abs(r); };
const cap = () => (M && M.cap) || {soft: 360, hard: 480};

// ── commands ────────────────────────────────────────────────────────────
BTNS.forEach(row => {
  const r = document.createElement('div'); r.className = 'crow';
  row.forEach(b => {
    if (!b) { const sp = document.createElement('span'); sp.className = 'sp'; r.appendChild(sp); return; }
    if (typeof b === 'string') {
      const lb = document.createElement('span'); lb.className = 'clbl'; lb.textContent = b; lb.dataset.lbl = b;
      r.appendChild(lb); return;
    }
    const [label, cmd, hint, look, when] = b;
    const el = document.createElement('button');
    el.className = 'cmd ' + look; el.textContent = label;
    Object.assign(el.dataset, {cmd, when, hint, hint0: hint, label});
    if (look === 'scene') el.dataset.key = label[0].toLowerCase();     // B, Z, O, E
    el.onclick = () => { el.blur(); press(cmd); };
    r.appendChild(el);
  });
  $('cmds').appendChild(r);
});

// the scene BODY goes back to: the rolling take's own body, else BODY
const bodyScene = () => (S.recording && M && M.rolling && M.rolling.scene === 'BODY CLIP') ? 'BODY CLIP' : 'BODY';
const CUT_TO = {'cut zoom': 'ZOOM', 'cut opener': 'OPENER', 'cut end': 'END', 'cut {body}': null};

function press(cmd) {
  let argv = cmd.split(' ');
  if (argv.includes('{take}')) {
    if (!sel || !M) return;
    argv = argv.flatMap(a => a === '{take}' ? [M.now.num + sel.part, String(sel.take)] : [a]);
  }
  argv = argv.map(a => a === '{body}' ? (bodyScene() === 'BODY CLIP' ? 'clip' : 'body') : a);
  const [verb, ...args] = argv;
  if (verb === 'stop') return stopped(verb);
  run(verb, args);
}

function run(cmd, args, after) {
  // one failure must not break the chain: a rejected queue would swallow every later press
  queue = queue.then(() => doRun(cmd, args || [], after))
               .catch(e => showOut({cmd: 'rtm.py ' + cmd, out: 'panel error: ' + e, code: -1}));
  return queue;
}
async function doRun(cmd, args, after) {
  busy++; locks();
  let j;
  try {
    $('last').innerHTML = '<span class="dim">$ rtm.py ' + esc([cmd, ...args].join(' ')) + '</span>  <span class="spin"></span>';
    try {
      const r = await fetch('/run', {method: 'POST', headers: {'Content-Type': 'application/json'},
                                     body: JSON.stringify({cmd, args})});
      j = await r.json();
    } catch (e) { j = {cmd: 'rtm.py ' + cmd, out: 'panel could not reach its own server: ' + e, code: -1}; }
    showOut(j);
    zoomPrev();       // a nudge, a move or a cut answers in the picture at once
    // stay busy until the recording state is fresh: unlocked on a stale "not recording",
    // the nav and idle buttons would be live for a beat after TAKE returns
    if (/^(take|stop|abort|cut)$/.test(cmd)) await poll();
    await loadMap();
  } finally {
    busy--;
  }
  if (after) after(j);
  locks();
}

function showOut(j) {
  const ok = j.code === 0;
  const lines = (j.out || '').split('\n').filter(l => l.trim());
  const one = (ok ? lines[0] : lines[lines.length - 1]) || (ok ? 'ok' : 'exit ' + j.code);
  $('last').innerHTML = '<span class="dim">$ ' + esc(j.cmd) + '</span>  <span class="' + (ok ? 'white' : 'red') + '">' + esc(one) + '</span>';
  $('out').textContent = '$ ' + j.cmd + '\n\n' + (j.out || '') + (ok ? '' : '\n\n[exit ' + j.code + ']');
  $('out').className = ok ? '' : 'red';
  if (!ok) outOpen(true, false);
}

// after a STOP from here: select the take just filed, light its row, say how to rate it
function stopped(verb) {
  const was = M ? {num: M.now.num, part: M.now.part, take: M.now.next_take} : null;
  run(verb, [], j => afterStop(was, j));
}
function afterStop(was, j) {
  if (j.code !== 0 || !M || !was || M.now.num !== was.num) return;
  const ts = M.now.takes;
  const t = ts.find(x => x.part === was.part && x.take === was.take)
         || ts.filter(x => x.part === was.part).sort((a, b) => b.take - a.take)[0];
  if (!t) return;
  sel = {num: M.now.num, part: t.part, take: t.take, clicked: true, forPart: M.now.part};
  flashK = t.part + ':' + t.take; hotUntil = Date.now() + 8000;
  renderTakes(); keyHint(); locks();
  setTimeout(keyHint, 8100);
}

// ── map and status ──────────────────────────────────────────────────────
async function loadMap() {
  let txt, j = null;
  try {
    const r = await fetch('/map', {cache: 'no-store'});
    txt = await r.text();
    try { j = JSON.parse(txt); } catch (e) { j = {error: txt.slice(0, 400)}; }
  } catch (e) { j = {error: 'panel could not reach its own server: ' + e}; }
  if (j.error) { mapErr = j.error; $('subs').innerHTML = '<span class="err">' + esc(j.error) + '</span>'; return; }
  if (mapErr) { mapErr = ''; if (M) renderNow(); }
  // free disk drifts every read; redraw everything only when something else moved
  const sig = JSON.stringify(Object.assign({}, j, {disk: null}));
  M = j; diskLine();
  if (sig === mapSig) return;
  mapSig = sig; render();
}

function diskLine() {
  if (!M || !M.disk) return;
  const h = M.disk.hours_left;
  $('disk').innerHTML = 'disk ' + M.disk.free_gb + ' GB · <span class="' + (h < 0.5 ? 'red' : h < 2 ? 'amber' : '') + '">~' + h + ' h</span>';
}

async function poll() {
  clearTimeout(pollT);
  try {
    const s = await (await fetch('/status', {cache: 'no-store'})).json();
    if (s.build && s.build !== BUILD && !busy && !(J && J.state === 'running')) { location.reload(); return; }
    const was = S.recording, on = S.program;
    S = s; sAt = performance.now();
    if (was !== S.recording) { locks(); loadMap(); }    // started or stopped, maybe from a shell
    else if (on !== S.program) locks();                 // a cut, maybe from a shell
  } catch (e) { S = {obs: false, recording: false, ms: 0, dead: true}; }
  obsLine(); tick();
  pollT = setTimeout(poll, S.recording ? 1000 : 3000);
}

// ZOOM, small: every 1.5 s while the page is seen, and at once after a command. One
// request at a time; a call while one is out asks again as soon as it is back, so the
// picture after a nudge is never the one from before it.
let zT = 0, zOut = false, zAgain = false, zURL = null;
async function zoomPrev() {
  clearTimeout(zT);
  if (zOut) { zAgain = true; return; }
  if (document.visibilityState === 'hidden') return;      // visibilitychange starts it again
  zOut = true;
  try {
    const r = await fetch('/zoom.jpg', {cache: 'no-store'});
    if (r.status !== 200) throw new Error('no picture');
    const u = URL.createObjectURL(await r.blob());
    $('zimg').src = u;
    if (zURL) URL.revokeObjectURL(zURL);
    zURL = u;
    $('zprev').classList.remove('none');
  } catch (e) {
    $('zn').textContent = S.obs ? 'no ZOOM scene' : 'obs unreachable';
    $('zprev').classList.add('none');
  } finally { zOut = false; }
  if (zAgain) { zAgain = false; return zoomPrev(); }
  zT = setTimeout(zoomPrev, 1500);
}

function obsLine() {
  $('obs').innerHTML = S.dead ? '<span class="red">panel server unreachable</span>'
    : 'obs ' + (S.obs ? '<span>●</span>' : '<span class="red">○ unreachable</span>')
    + (S.fake ? ' <span class="amber">FAKE</span>' : '');
}

function tick() {
  const el = $('rec');
  if (!S.recording) { if (el.firstChild) el.innerHTML = ''; el.className = 'rec'; return; }
  const ms = S.ms + (performance.now() - sAt), sec = ms / 1000, c = cap();
  el.className = 'rec' + (sec >= c.hard ? ' red' : sec >= c.soft ? ' amber' : '');
  // the dot is drawn once, so its blink runs on; only the count is rewritten
  if (!el.firstChild) el.innerHTML = '<span class="blink">●</span> REC <span id="recn"></span>';
  $('recn').textContent = (M ? 't' + M.now.next_take + ' ' : '') + mmss(ms);
}

// ── render ──────────────────────────────────────────────────────────────
function render() {
  if (!M) return;
  const s = series(), n = M.now;
  document.title = s.name;
  $('series').textContent = s.name;
  const src = $('src');
  if (s.source) { src.hidden = false; src.textContent = String(s.source.label || 'source').toUpperCase() + ' ↗'; }
  else src.hidden = true;
  const t = M.totals;
  $('totals').textContent = t.done + '/' + t.sections + ' done · ' + t.takes + (t.takes === 1 ? ' take' : ' takes')
    + ' · ' + Math.round(t.seconds / 60) + ' min' + (t.skipped ? ' · ' + t.skipped + ' skipped' : '');
  if (firstMap) $('left').checked = !!LS('left');     // the series' own setting, now it is known
  const key = n.num + '|' + n.part, moved = key !== lastNow;
  lastNow = key;
  ensureSel();
  renderNow(); renderTakes(); renderVoice(); renderMap(moved ? (firstMap ? 'center' : 'near') : null);
  firstMap = false;
  const bl = document.querySelector('.clbl[data-lbl="box"]');
  if (bl && M.zoom) {
    bl.textContent = 'box ' + Number(M.zoom.factor).toFixed(1) + '×';
    bl.dataset.hint = (M.zoom.own ? M.zoom.section + "'s own box" : 'the default box -- ' + M.zoom.section + ' has none of its own')
      + ', ' + Number(M.zoom.factor).toFixed(2) + '× BODY -- the nudges move it and keep it for ' + M.zoom.section;
  }
  keyHint(); locks();
}

function ensureSel() {
  const n = M.now;
  const live = sel && n.takes.some(x => x.part === sel.part && x.take === sel.take);
  if (live && sel.num === n.num && sel.clicked && sel.forPart === n.part) return;
  const mine = n.takes.filter(x => x.part === n.part).sort((a, b) => b.take - a.take);
  sel = mine.length ? {num: n.num, part: mine[0].part, take: mine[0].take, clicked: false, forPart: n.part} : null;
}

function renderNow() {
  const n = M.now;
  $('nowglyph').innerHTML = '<span class="g-' + n.status + '">' + (GLYPH[n.status] || '?') + '</span>';
  $('nowtitle').textContent = n.num + n.part + '  ' + n.title;
  const last = n.page + n.span - 1;
  $('pages').textContent = n.page == null ? '' : n.span > 1 ? 'p.' + n.page + '–' + last + ' · ' + n.span + ' pp' : 'p.' + n.page + ' · 1 p';
  $('nextup').textContent = n.next ? 'next: ' + n.next.num + ' ' + n.next.title : 'the last section';
  // part chips: whole, every letter with takes, the cursor's part, and the next letter
  const letters = [...new Set([...(n.parts || []), ...(n.part ? [n.part] : [])])].sort();
  const chips = [];
  if (n.takes.some(x => !x.part) || !(n.parts || []).length) chips.push(['whole', '']);
  letters.forEach(x => chips.push([x, x]));
  let h = chips.map(([lab, p]) => '<button class="chip' + (n.part === p ? ' on' : '') + '" data-part="' + (p || 'whole')
    + '" data-hint="' + (p ? 'record part ' + p + ' of this section' : 'record the section whole') + '">' + lab + '</button>').join('');
  const top = letters.length ? letters[letters.length - 1].charCodeAt(0) : 96;
  if (top < 122) {
    const nx = String.fromCharCode(top + 1);
    h += '<button class="chip add" data-part="' + nx + '" data-hint="over the cap? record it in parts -- part ' + nx + ' next">+ part</button>';
  }
  $('chips').innerHTML = h;
  const subs = n.subsections || [];
  const linked = !!series().source;
  $('subs').innerHTML = subs.map(x => x.page == null || !linked ? esc(x.num) + ' ' + esc(x.title) + (x.page == null ? '' : ' p.' + x.page)
    : '<a data-p="' + x.page + '" data-hint="open the source at p.' + x.page + '">' + esc(x.num) + ' ' + esc(x.title) + ' p.' + x.page + '</a>').join(' · ');
}

function peaks(t) {
  if (t.mic_peak == null && t.program_peak == null) return '';
  const c = v => v != null && v >= -1 ? 'red' : 'white';
  return 'mic <span class="' + c(t.mic_peak) + '">' + dB(t.mic_peak) + '</span> · prog <span class="'
    + c(t.program_peak) + '">' + dB(t.program_peak) + '</span>';
}

function renderTakes() {
  const box = $('takes');
  if (document.activeElement && document.activeElement.classList.contains('cm') && box.contains(document.activeElement)) {
    takesStale = true; return;          // never redraw under a comment being typed
  }
  takesStale = false;
  const n = M.now, ts = n.takes, c = cap(), voice = !!(M.voice && (M.voice.chain || []).length);
  const lettered = ts.some(x => x.part);
  const parts = lettered || (n.parts || []).length > 0 || !!n.part;
  box.classList.toggle('withparts', parts);
  box.classList.toggle('withvoice', voice);
  $('takeslbl').innerHTML = 'TAKES <span style="text-transform: none">-- next t' + n.next_take + (n.part ? ' of part ' + n.part : '') + '</span>';
  if (!ts.length) {
    box.innerHTML = '<div class="empty">no takes yet -- TAKE rolls t' + n.next_take + (n.part ? ' of part ' + n.part : '') + '</div>';
    return;
  }
  box.innerHTML = ts.map(t => {
    const k = t.part + ':' + t.take, on = sel && sel.part === t.part && sel.take === t.take;
    const r = t.rating || 0;
    const d = t.seconds == null ? '' : t.seconds > c.hard ? 'red' : t.seconds > c.soft ? 'amber' : '';
    const stars = [1, 2, 3, 4, 5].map(i => '<span class="st' + (i <= r ? ' on' : '') + '" data-r="' + i + '">' + (i <= r ? '★' : '☆') + '</span>').join('');
    const stale = lettered && !t.part;
    return '<div class="take' + (on ? ' sel' : '') + (stale ? ' stale' : '') + (k === flashK ? ' flash' : '')
      + '" data-k="' + k + '" data-part="' + t.part + '" data-n="' + t.take + '" data-rating="' + r + '" data-pick="' + (t.pick ? 1 : 0) + '"'
      + ' data-stem="' + esc(stemOf(t.file)) + '"'
      + (stale ? ' data-hint="a whole take -- once a section is in parts, whole takes stop counting"' : '') + '>'
      + '<span class="mk">' + (on ? '▸' : '') + '</span>'
      + '<span class="white">t' + t.take + '</span>'
      + (parts ? '<span class="dim">' + (t.part || '–') + '</span>' : '')
      + '<span class="' + d + '">' + clock(t.seconds) + '</span>'
      + '<span class="stars" data-hint="rate t' + t.take + ' -- click the last lit star again to clear">' + stars + '</span>'
      + '<input class="cm" value="' + esc(t.comment) + '" data-orig="' + esc(t.comment) + '" placeholder="comment" spellcheck="false" data-hint="enter or leaving the field saves -- esc puts it back">'
      + '<span class="pk">' + peaks(t) + '</span>'
      + '<button class="pick' + (t.pick ? ' on' : '') + '" data-hint="' + (t.pick ? 'unpick -- back to the best-rated take' : 'pick: this take ships, whatever the stars say -- a keeper, so the Live Set is saved and kept with it') + '">◆</button>'
      + '<span class="ships">' + (t.chosen ? 'ships ' + (t.pick ? '(picked)' : '(best rated)') : '') + '</span>'
      + '<button class="play" data-hint="play t' + t.take + ' -- both tracks heard">▶</button>'
      + (voice ? '<button class="hear" data-hint="hear t' + t.take + ' through the voice chain -- raw, then processed, in QuickTime; a minute or two">HEAR VOICE</button>' : '')
      + '<button class="del" data-hint="delete t' + t.take + ' -- to the Trash, after you confirm">✕</button>'
      + '</div>';
  }).join('');
  flashK = null;
  const el = box.querySelector('.take.sel');
  if (el) reveal(box, el, false);
  locks();
}

function keyHint() {
  const el = $('keyhint');
  if (!sel || !M) { el.innerHTML = ''; return; }
  const what = 't' + sel.take + (sel.part ? ' (part ' + sel.part + ')' : '');
  el.innerHTML = Date.now() < hotUntil ? '<span class="amber">1–5 rates ' + what + '</span>'
    : '1–5 rates ' + what + ' · 0 clears';
}

// ── the voice chain, and its background jobs ────────────────────────────
function when(v) {        // a saved_at, however it comes: today's as 21:14, older as 12-03 21:14
  const d = typeof v === 'number' ? new Date(v < 1e12 ? v * 1000 : v) : new Date(String(v));
  if (isNaN(d)) return String(v);
  const p = x => String(x).padStart(2, '0');
  return (d.toDateString() === new Date().toDateString() ? '' : p(d.getMonth() + 1) + '-' + p(d.getDate()) + ' ')
    + p(d.getHours()) + ':' + p(d.getMinutes());
}

function renderVoice() {
  const v = M.voice;
  $('voicebox').hidden = !v;
  if (!v) return;
  const chain = v.chain || [];
  const st = $('voicest');
  st.innerHTML = !chain.length ? '' : v.ready ? 'ready' : '<span class="amber">not ready</span>';
  st.dataset.hint = v.ready ? 'every plugin installed, its state saved -- PROCESS runs the mic through it'
    : 'not ready -- each plugin needs its state saved: EDIT it, set it, close its window';
  $('vchain').innerHTML = chain.length ? chain.map(p => '<span class="plug"><span class="dim">' + esc(p.n) + '</span>'
      + '<span class="white">' + esc(p.name) + '</span>'
      + (p.has_state
         ? '<span data-hint="its settings are saved' + (p.saved_at ? ', ' + esc(p.saved_at) : '') + '">● saved'
           + (p.saved_at ? ' ' + esc(when(p.saved_at)) : '') + '</span>'
         : '<span class="amber" data-hint="no settings saved -- EDIT it, set it, close its window">○ not saved</span>')
      + '<button class="chip" data-n="' + esc(p.n) + '" data-hint="open ' + esc(p.name)
      + ' in its own window -- it saves when you close it; Nectar can take two minutes to load">EDIT</button></span>').join('')
    : '<span class="dim">no voice chain -- the mic is normalised and nothing else; '
      + '<span class="white">rtm.py voice add</span> a plugin to start one</span>';
  $('vjob').hidden = !chain.length && !J;
  vjKey = ''; voiceJob(); locks();
}

function jobLabel(j) {
  const a = j.args || [];
  if (a[1] === 'edit') {
    const p = M && M.voice && (M.voice.chain || []).find(x => String(x.n) === a[2]);
    return 'EDIT ' + a[2] + (p ? ' ' + p.name : '');
  }
  if (a[1] === 'audition') {
    const t = M && M.now.takes.find(x => stemOf(x.file) === a[2]);
    return 'HEAR VOICE ' + (t ? M.now.num + t.part + ' t' + t.take : a[2]);
  }
  return j.cmd;
}

// the job line: drawn when the job changes, so its blink runs on; the clock and the
// last line of output are rewritten in place
function voiceJob() {
  if (!M || !M.voice) return;
  const key = J ? J.id + ':' + J.state : '';
  if (key !== vjKey) {
    vjKey = key;
    $('vjob').innerHTML = !J ? 'EDIT opens a plugin in its own window; it saves when you close it'
      : J.state === 'running'
        ? '<span class="amber"><span class="blink">●</span> ' + esc(jobLabel(J)) + ' -- '
          + (J.args[1] === 'edit' ? 'open; close its window to save' : 'rendering raw and processed')
          + '</span> <span id="vclock" class="white"></span> <span id="vtail"></span>'
        : '<span class="' + (J.code === 0 ? 'white' : 'red') + '">' + (J.code === 0 ? '✓ ' : '✕ ') + esc(jobLabel(J))
          + ' -- ' + (J.code === 0 ? 'done' : 'failed, exit ' + J.code + ' -- OUTPUT says why')
          + (J.ended_at ? ' at ' + J.ended_at : '') + '</span> <span id="vtail"></span>';
  }
  if (!J) return;
  const tail = (J.out || '').split('\n').filter(l => l.trim()).slice(-1)[0] || '';
  if ($('vtail')) $('vtail').textContent = tail && (J.state === 'running' || J.code === 0) ? '· ' + tail : '';
  if ($('vclock') && J.state === 'running') $('vclock').textContent = clock(J.elapsed + (performance.now() - jAt) / 1000);
}

async function pollJobs() {
  clearTimeout(jobT);
  try {
    const r = await (await fetch('/jobs', {cache: 'no-store'})).json();
    const last = (r.jobs || []).slice(-1)[0] || null;
    J = last; jAt = performance.now();
    if (last && last.state === 'done' && last.id > jDone) {
      jDone = last.id;      // said once, when it ends -- not again on a reload
      if (!jFirst) { showOut({cmd: last.cmd, out: last.out, code: last.code}); loadMap(); }
    }
    jFirst = false;
  } catch (e) {}
  voiceJob(); locks();
  jobT = setTimeout(pollJobs, J && J.state === 'running' ? 1000 : 5000);
}

// a background command: /run answers at once; the job line takes it from there
function startJob(cmd, args) {
  run(cmd, args, j => { if (j && j.job) { J = j.job; jAt = performance.now(); voiceJob(); pollJobs(); } });
}

function askDelete(row) {
  const t = M.now.takes.find(x => x.part === row.dataset.part && x.take === +row.dataset.n);
  if (!t) return;
  const stem = stemOf(t.file), addr = M.now.num + t.part, d = $('dlg');
  $('dlgq').textContent = 'DELETE ' + addr + ' t' + t.take + '?';
  const h = ['<p><span class="f">' + esc(t.file) + '</span> goes to the Trash, with its sidecar (stars, comment) '
    + 'and any review mix made from it.</p>'];
  if (t.pick) h.push('<p class="amber">It is picked: the pick goes with it.</p>');
  else if (t.chosen) h.push('<p class="amber">It is the take that ships for ' + esc(addr) + '.</p>');
  if (t.processed) h.push('<p>Its render in final/ stays where it is.</p>');
  h.push('<p class="dim">t' + t.take + ' is never used again; the deletion is logged beside the takes, in .deleted.jsonl.</p>');
  $('dlgbody').innerHTML = h.join('');
  d.returnValue = '';
  d.onclose = () => { if (d.returnValue === 'trash' && !S.recording) run('delete', [stem]); };
  d.showModal();
}

function matches(s, q) { return s.num.startsWith(q) || s.title.toLowerCase().includes(q); }

function renderMap(scroll) {
  const box = $('map'), q = $('find').value.trim().toLowerCase(), left = $('left').checked;
  const open = LS('open') || {}, cur = M.now.num;
  let h = '';
  for (const c of M.chapters) {
    const holds = c.sections.some(s => s.num === cur);
    const chHit = !!q && (String(c.num) === q || c.title.toLowerCase().includes(q));
    const secs = c.sections.filter(s => {
      if (q && !chHit && !matches(s, q)) return false;
      if (left && DONEISH.has(s.status) && s.num !== cur) return false;
      return true;
    });
    if (q && !secs.length) continue;
    if (left && !holds && c.sections.every(s => DONEISH.has(s.status))) continue;
    const isOpen = holds || !!q || !!open[c.num];
    h += '<div class="ch' + (holds ? ' holds' : '') + '" data-ch="' + esc(c.num) + '"><span class="dim">' + (isOpen ? '▾' : '▸')
      + '</span><span>' + esc(c.num) + '</span><span class="t">' + esc(c.title) + '</span><span class="n">' + c.done + '/' + c.sections.length + '</span></div>';
    if (isOpen) h += secs.map(secRow).join('');
  }
  box.innerHTML = h || '<div class="empty">nothing matches</div>';
  if (scroll) { const el = box.querySelector('.sec.cur'); if (el) reveal(box, el, scroll === 'center'); }
}

function secRow(s) {
  const st = s.status;
  return '<div class="sec' + (s.num === M.now.num ? ' cur' : '') + '" data-num="' + esc(s.num) + '"><span></span>'
    + '<span class="g-' + st + '">' + (GLYPH[st] || '?') + '</span>'
    + '<span>' + esc(s.num) + '</span><span class="t">' + esc(s.title) + '</span>'
    + '<span class="dim">' + ((s.parts || []).join('')) + '</span>'
    + '<span class="dim r">' + (s.takes ? s.takes + (s.takes === 1 ? ' take' : ' takes') : '') + '</span>'
    + '<span>' + (s.best ? '<span class="dim">best</span> ' + '★'.repeat(s.best) : '') + '</span>'
    + '<span class="dim r">' + (s.page == null ? '' : 'p.' + s.page) + '</span></div>';
}

function reveal(box, el, center) {
  const top = el.offsetTop, h = el.offsetHeight, H = box.clientHeight;
  if (center) box.scrollTop = top - H / 2 + h / 2;
  else if (top < box.scrollTop) box.scrollTop = top;
  else if (top + h > box.scrollTop + H) box.scrollTop = top + h - H;
}

function locks() {
  const rec = !!S.recording, b = busy > 0;
  document.body.classList.toggle('rec', rec);
  document.body.classList.toggle('busy', b);
  const prog = S.program, here = n => (S.scenes || []).includes(n);
  $('zprev').classList.toggle('on', prog === 'ZOOM');
  document.querySelectorAll('#cmds button.cmd').forEach(el => {
    const w = el.dataset.when;
    let ok = w === 'any' || (w === 'idle' && !rec) || (w === 'rec' && rec)
          || (w === 'box' && (!rec || prog !== 'ZOOM'));
    if (el.dataset.cmd in CUT_TO) {
      const body = el.dataset.cmd.includes('{body}'), to = body ? bodyScene() : CUT_TO[el.dataset.cmd];
      if (body) el.textContent = to === 'BODY CLIP' ? 'CLIP' : el.dataset.label;
      if (!body && S.obs && !here(to)) { ok = false; el.dataset.hint = 'no ' + to + ' scene yet -- SCENES builds it'; }
      else el.dataset.hint = el.dataset.hint0;
      el.classList.toggle('on', !!prog && prog === to);
    }
    if (el.dataset.cmd.includes('{take}')) {
      ok = ok && !!sel;
      el.textContent = sel ? el.dataset.label + ' t' + sel.take + (sel.part ? ' ' + sel.part : '') : el.dataset.label;
    }
    if (el.dataset.cmd === 'skip' && M) el.textContent = M.now.status === 'skipped' ? 'UNSKIP' : el.dataset.label;
    el.disabled = !ok || b;
    el.classList.toggle('armed', ok && w === 'rec');
  });
  document.querySelectorAll('.chip').forEach(el => el.disabled = rec || b);
  document.querySelectorAll('.take button.play').forEach(el => el.disabled = rec);
  // one voice job at a time; it locks nothing else but the take it is auditioning
  const vj = !!(J && J.state === 'running');
  const hearing = vj && J.args[1] === 'audition' ? J.args[2] : null;
  const ready = !!(M && M.voice && M.voice.ready);
  document.querySelectorAll('.take button.del').forEach(el => el.disabled = rec || el.closest('.take').dataset.stem === hearing);
  document.querySelectorAll('#vchain .chip').forEach(el => el.disabled = rec || b || vj);
  document.querySelectorAll('.take button.hear').forEach(el => {
    const mine = el.closest('.take').dataset.stem === hearing;
    el.disabled = rec || b || vj || !ready;
    el.classList.toggle('on', mine);
    el.textContent = mine ? 'RENDERING' : 'HEAR VOICE';
  });
}

// ── input ───────────────────────────────────────────────────────────────
const setHint = t => { $('hint').textContent = t || ''; };
document.addEventListener('mouseover', e => {
  const h = e.target.closest && e.target.closest('[data-hint]');
  setHint(h ? h.dataset.hint : '');
});

$('chips').addEventListener('click', e => {
  const c = e.target.closest('.chip');
  if (!c || c.disabled || S.recording || busy) return;
  const p = c.dataset.part === 'whole' ? '' : c.dataset.part;
  if (p === M.now.part) return;
  c.blur(); run('part', [c.dataset.part]);
});

function openSource(page) { window.open('/source' + (page ? '#p' + page : ''), 'rtm-source'); }
$('src').addEventListener('click', e => { e.preventDefault(); openSource(); });
$('subs').addEventListener('click', e => { const a = e.target.closest('a[data-p]'); if (a) openSource(a.dataset.p); });

function selectRow(row, clicked) {
  sel = {num: M.now.num, part: row.dataset.part, take: +row.dataset.n, clicked, forPart: M.now.part};
  document.querySelectorAll('.take').forEach(r => {
    const on = r === row; r.classList.toggle('sel', on); r.querySelector('.mk').textContent = on ? '▸' : '';
  });
  keyHint(); locks();
}

const takes = $('takes');
takes.addEventListener('click', e => {
  const row = e.target.closest('.take'); if (!row || !M) return;
  const addr = M.now.num + row.dataset.part, n = row.dataset.n;
  if (!e.target.classList.contains('cm')) selectRow(row, true);
  const st = e.target.closest('.st');
  if (st) { const r = +st.dataset.r; return run('rate', [addr, n, String(r === +row.dataset.rating ? 0 : r)]); }
  if (e.target.closest('button.pick')) return row.dataset.pick === '1' ? run('unpick', [addr]) : run('pick', [addr, n]);
  if (e.target.closest('button.play')) { if (!S.recording) run('play', [addr, n]); return; }
  if (e.target.closest('button.hear')) { if (!S.recording) startJob('voice', ['audition', row.dataset.stem]); return; }
  if (e.target.closest('button.del')) { if (!S.recording) askDelete(row); return; }
});

$('vchain').addEventListener('click', e => {
  const c = e.target.closest('button.chip');
  if (!c || c.disabled || S.recording || busy) return;
  c.blur(); startJob('voice', ['edit', c.dataset.n]);
});
takes.addEventListener('focusin', e => {
  if (e.target.classList.contains('cm')) selectRow(e.target.closest('.take'), true);
});
takes.addEventListener('keydown', e => {
  if (!e.target.classList.contains('cm')) return;
  if (e.key === 'Enter') { e.preventDefault(); e.target.blur(); }
  if (e.key === 'Escape') { e.preventDefault(); e.target.value = e.target.dataset.orig; e.target.blur(); }
});
takes.addEventListener('focusout', e => {
  const el = e.target; if (!el.classList.contains('cm')) return;
  const row = el.closest('.take');
  if (el.value !== el.dataset.orig) {
    el.dataset.orig = el.value;
    run('comment', [M.now.num + row.dataset.part, row.dataset.n, el.value.replace(/[\x00-\x1f\x7f]/g, ' ').slice(0, 500)]);
  } else if (takesStale) setTimeout(renderTakes, 0);
});

$('map').addEventListener('click', e => {
  const ch = e.target.closest('.ch');
  if (ch) {
    const open = LS('open') || {}, k = ch.dataset.ch;
    open[k] = !open[k]; LS('open', open); renderMap(null); return;
  }
  const s = e.target.closest('.sec');
  if (!s || S.recording || busy || !M || s.dataset.num === M.now.num) return;
  run('goto', [s.dataset.num]);
});

function firstMatch() {
  const q = $('find').value.trim().toLowerCase();
  if (!q || !M) return null;
  const all = M.chapters.flatMap(c => c.sections);
  if (ADDR.test(q) && all.some(s => s.num === q.replace(/[a-z]$/, ''))) return q;
  const el = $('map').querySelector('.sec');
  return el ? el.dataset.num : null;
}
$('find').addEventListener('input', () => M && renderMap(null));
$('find').addEventListener('keydown', e => {
  if (e.key === 'Enter') {
    e.preventDefault();
    const t = firstMatch();
    if (t && !S.recording && !busy && t !== M.now.num + M.now.part) run('goto', [t]);
  }
  if (e.key === 'Escape') { e.preventDefault(); e.target.value = ''; e.target.blur(); if (M) renderMap('near'); }
});
$('left').addEventListener('change', e => { LS('left', e.target.checked); e.target.blur(); if (M) renderMap('near'); });

document.addEventListener('keydown', e => {
  const a = document.activeElement;
  if ($('dlg').open || e.metaKey || e.ctrlKey || e.altKey) return;    // the confirm has the keys
  if (a && (a.tagName === 'TEXTAREA' || (a.tagName === 'INPUT' && a.type !== 'checkbox'))) return;
  if (e.key === '/' || (!e.key && e.code === 'Slash')) { e.preventDefault(); $('find').focus(); $('find').select(); return; }
  if (/^[0-5]$/.test(e.key) && sel && M) {
    e.preventDefault();
    run('rate', [M.now.num + sel.part, String(sel.take), e.key]);
  }
  // B, Z, O and E cut, mid-sentence: the button's own lock decides, and a held key cuts once
  if (/^[bzoe]$/i.test(e.key)) {
    e.preventDefault();
    const el = document.querySelector('#cmds button.scene[data-key="' + e.key.toLowerCase() + '"]');
    if (el && !el.disabled && !e.repeat) press(el.dataset.cmd);
  }
});

function outOpen(on, save) {
  $('out').hidden = !on; $('outtog').textContent = on ? '[-]' : '[+]';
  if (save) localStorage.setItem('rtm-nav:out', on ? '1' : '');
}
$('outbar').addEventListener('click', () => outOpen($('out').hidden, true));
outOpen(!!localStorage.getItem('rtm-nav:out'), false);

loadMap(); poll(); pollJobs(); zoomPrev();
setInterval(tick, 250);
setInterval(() => { if (J && J.state === 'running') voiceJob(); }, 250);
setInterval(() => { if (!busy) loadMap(); }, 5000);
document.addEventListener('visibilitychange', () => { if (!document.hidden) { loadMap(); poll(); pollJobs(); zoomPrev(); } });
</script></body></html>"""


# ── the source tab ─────────────────────────────────────────────────────────
SOURCE = r"""<!doctype html><html><head><meta charset="utf-8">
<title>source</title>
<link rel="stylesheet" href="/tokens.css">
<style>
* { box-sizing: border-box; border-radius: 0 !important; }
body { background: var(--bg); color: var(--phosphor); margin: 0;
       font-family: 'IBM Plex Mono', monospace; font-size: 14px; line-height: 1.4em;
       text-shadow: 0 0 6px currentColor; }
header { position: sticky; top: 0; z-index: 5; background: var(--bg);
         border-bottom: 3px double var(--phosphor-dim); padding: 8px 14px 7px; }
.hl { display: flex; gap: 2.5ch; align-items: baseline; white-space: nowrap; }
#sec { font-family: 'VT323', monospace; font-size: 28px; line-height: 1.05; color: var(--phosphor-white);
       overflow: hidden; text-overflow: ellipsis; min-width: 0; }
#range, #doc { color: var(--phosphor-dim); }
#doc { margin-left: auto; overflow: hidden; text-overflow: ellipsis; min-width: 0; font-size: 12px; }
#subs { font-size: 12px; line-height: 1.45em; color: var(--phosphor-dim); margin-top: 2px; }
#subs a { color: inherit; cursor: var(--cursor-pointer, pointer); }
#subs a:hover { color: var(--phosphor); }
main { padding: 12px 14px 50vh; }
figure { margin: 0 0 16px; scroll-margin-top: var(--hh, 90px); }
figcaption { color: var(--phosphor-dim); font-size: 12px; }
.pg { width: 100%; aspect-ratio: var(--ar, 0.707); border: 1px solid var(--phosphor-dim);
      background: var(--phosphor-deep); }
.pg img { display: block; width: 100%; height: 100%; object-fit: contain; }
.note { color: var(--phosphor-dim); }
.err { color: var(--ansi-bright-red); }
</style></head><body>
<header id="hdr">
  <div class="hl"><span id="sec">--</span><span id="range"></span><span id="doc"></span></div>
  <div id="subs"></div>
</header>
<main id="pages"><p class="note">waiting for the map ...</p></main>
<script>
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g,
  c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const FALLBACK = {id: 'ldn-rtm', name: 'LDN RTM', source: null};
const MAX = 40;
let key = '';

function jump(p) {
  const f = document.getElementById('p' + p);
  if (f) f.scrollIntoView({block: 'start'});
}
function fromHash() { const m = /^#p(\d+)$/.exec(location.hash); if (m) jump(m[1]); }

function build(j) {
  const s = j.series || FALLBACK, n = j.now, src = s.source;
  document.title = s.name + ' -- ' + (src ? src.label : 'source');
  $('sec').textContent = n.num + '  ' + n.title;
  if (!src || !src.pdf || n.page == null) {
    $('range').textContent = ''; $('doc').textContent = ''; $('subs').innerHTML = '';
    $('pages').innerHTML = '<p class="note">' + (!src ? 'this series names no source document.'
      : !src.pdf ? 'the source document is not on this machine.' : 'this section names no page.') + '</p>';
    return;
  }
  const end = Math.min(n.page + n.span - 1, n.page + MAX - 1, src.pages || Infinity);
  $('range').textContent = 'p.' + n.page + (end > n.page ? '–' + end : '') + ' · ' + (end - n.page + 1)
    + (end > n.page ? ' pp' : ' p') + (n.span > MAX ? ' (the first ' + MAX + ' of ' + n.span + ')' : '');
  $('doc').textContent = src.title || src.label || '';
  $('subs').innerHTML = (n.subsections || []).map(x => '<a data-p="' + x.page + '">' + esc(x.num) + ' '
    + esc(x.title) + ' p.' + x.page + '</a>').join(' · ');
  const v = encodeURIComponent((s.id || '') + ':' + (src.pages || ''));
  let h = '';
  for (let p = n.page; p <= end; p++)
    h += '<figure id="p' + p + '"><figcaption>p.' + p + '</figcaption><div class="pg"><img loading="lazy" alt="page ' + p
      + '" src="/page/' + p + '.png?v=' + v + '"></div></figure>';
  $('pages').innerHTML = h;
  document.documentElement.style.setProperty('--hh', ($('hdr').offsetHeight + 8) + 'px');
}

async function load() {
  let j;
  try { j = await (await fetch('/map', {cache: 'no-store'})).json(); } catch (e) { return; }
  if (j.error) { $('pages').innerHTML = '<p class="err">' + esc(j.error) + '</p>'; key = ''; return; }
  const s = j.series || FALLBACK, src = s.source || {}, n = j.now;
  const k = [s.id, src.pdf, n.num, n.page, n.span].join('|');
  if (k === key) return;
  const first = !key;
  key = k;
  build(j);
  if (first && location.hash) fromHash();
  else { if (location.hash) history.replaceState(null, '', location.pathname); window.scrollTo(0, 0); }
}

$('subs').addEventListener('click', e => {
  const a = e.target.closest('a[data-p]'); if (!a) return;
  history.replaceState(null, '', '#p' + a.dataset.p); jump(a.dataset.p);
});
window.addEventListener('hashchange', fromHash);
// the first page that loads tells every placeholder its shape, so a jump lands true
let shaped = false;
document.addEventListener('load', e => {
  const i = e.target;
  if (shaped || i.tagName !== 'IMG' || !i.naturalHeight) return;
  shaped = true;
  document.documentElement.style.setProperty('--ar', i.naturalWidth / i.naturalHeight);
}, true);
window.addEventListener('resize', () => document.documentElement.style.setProperty('--hh', ($('hdr').offsetHeight + 8) + 'px'));
load(); setInterval(load, 2000);
</script></body></html>"""



# what the page is, as served: a change to the page or the buttons changes it
BUILD = hashlib.sha1((PAGE + json.dumps(BUTTONS)).encode()).hexdigest()[:12]

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/html; charset=utf-8", cache="no-store"):
        body = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", cache)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        return self._send(code, json.dumps(obj), "application/json")

    def do_GET(self):
        p = urlparse(self.path).path
        if p in ("/", "/index.html"):
            return self._send(200, PAGE.replace("__BUTTONS__", json.dumps(BUTTONS)).replace("__BUILD__", BUILD))
        if p == "/map":
            code, body, _d = get_map()
            return self._send(code, body, "application/json")
        if p == "/status":
            return self._json(200, {**rec_status(), "build": BUILD})
        if p == "/jobs":
            return self._json(200, jobs())
        if p == "/zoom.jpg":
            jpg = zoom_preview()
            if not jpg:
                return self._send(204, b"", "image/jpeg")
            return self._send(200, jpg, "image/jpeg")
        if p == "/source":
            return self._send(200, SOURCE)
        m = re.fullmatch(r"/page/(\d{1,5})\.png", p)
        if m:
            pdf = source_pdf()
            if not pdf or not pdf.exists():
                return self._send(404, "this series has no source document on disk", "text/plain")
            try:
                png = render_page(pdf, int(m[1]))
            except ImportError:
                return self._send(501, "PyMuPDF is not installed -- pip install pymupdf",
                                  "text/plain")
            if png is None:
                return self._send(404, "no such page", "text/plain")
            return self._send(200, png, "image/png", "private, max-age=86400")
        if p == "/tokens.css":
            css = DESIGN / "colors_and_type.css"
            if not css.exists():
                return self._send(404, "/* design system not found at " + str(DESIGN) + " */",
                                  "text/css")
            # rewrite the stylesheet's own relative font paths onto our /fonts/ route
            return self._send(200, css.read_text().replace("url('fonts/", "url('/fonts/"),
                              "text/css", "max-age=60")
        if p.startswith("/fonts/"):
            f = DESIGN / "fonts" / Path(p).name
            if f.exists():
                return self._send(200, f.read_bytes(), "font/woff2", "max-age=86400")
            return self._send(404, b"", "font/woff2")
        return self._send(404, "not found", "text/plain")

    def do_POST(self):
        if urlparse(self.path).path != "/run":
            return self._send(404, "not found", "text/plain")
        # Only this panel's own page may run things. Any web page open in the browser
        # can post to localhost; it cannot send JSON cross-origin without a preflight
        # this server never answers, and it cannot forge Host or Origin.
        mine = {f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}"}
        origin = self.headers.get("Origin")
        if self.headers.get("Host") not in mine \
                or (origin is not None and origin.split("://", 1)[-1] not in mine) \
                or "application/json" not in self.headers.get("Content-Type", ""):
            return self._json(403, {"cmd": "", "out": "refused: /run answers only this panel's "
                                                      "own page", "code": 1})
        try:
            n = int(self.headers.get("Content-Length", 0))
            req = json.loads(self.rfile.read(n) if n else b"{}")
            cmd, args = req["cmd"], req.get("args", [])
        except Exception:
            return self._json(400, {"cmd": "", "out": "bad request", "code": 1})
        # only what the panel offers, in the shapes it offers -- no shell, ever
        if not offered(cmd, args):
            shown = shlex.join([str(cmd), *map(str, args if isinstance(args, list) else [args])])
            return self._json(403, {"cmd": "rtm.py " + shown,
                                    "out": "not an offered command", "code": 1})
        why = listed(cmd, args)
        if why:
            return self._json(403, {"cmd": "rtm.py " + shlex.join([cmd, *args]),
                                    "out": f"refused: {why}", "code": 1})
        if (cmd, args[0] if args else None) in BACKGROUND:
            return self._json(*start_job(cmd, args))
        return self._json(200, run_rtm(cmd, args))

    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser(description="the recording control panel")
    ap.add_argument("--port", type=int, default=PORT)
    ap.add_argument("--no-open", action="store_true", help="don't open a browser")
    a = ap.parse_args()
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    srv.daemon_threads = True
    url = f"http://127.0.0.1:{a.port}"
    print(f"panel on {url}   (ctrl-c to stop)"
          + ("   PANEL_FAKE_REC is set -- /status reports a fake recording"
             if FAKE_REC not in ("", "0") else ""))
    if not a.no_open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped.")


if __name__ == "__main__":
    main()
