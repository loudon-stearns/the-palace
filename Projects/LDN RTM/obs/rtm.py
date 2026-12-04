#!/usr/bin/env python3
"""rtm — the recording-day driver for LDN RTM.

Drives OBS over its WebSocket so a take is one command and OBS is never touched
by hand. The checklist TSV is the queue; state lives in .rtm-state.json.

  python3 rtm.py check           preflight — verify the whole rig, change nothing
  python3 rtm.py setup           size + place the Live window, then check
  python3 rtm.py scenes          build or repair the two body scenes, then check
  python3 rtm.py show            what's queued
  python3 rtm.py goto 29.3       jump to a section
  python3 rtm.py skip            move on without recording
  python3 rtm.py take [clip]     card up, roll, cut to Live — then talk. `clip` cuts
                                 to BODY CLIP, the cam sized for Live's Clip View
  python3 rtm.py stop            end frame, stop, rename, advance
  python3 rtm.py levels [secs]   watch real meters — proves signal is arriving
  python3 rtm.py process [--out DIR] [FILES...]
                                 normalise + finish. Renders land in a final/ beside
                                 the sources; --out overrides
  python3 rtm.py remaining       coverage by chapter

The tail is an END frame held for a beat before the recording stops, not an ffmpeg
pad — so the video stream is never re-encoded and `process` only touches audio.
"""
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from obs import Obs, ObsError  # noqa: E402

HERE = Path(__file__).resolve().parent
CHECKLIST = HERE.parent / "LDN RTM — Live 12 checklist.tsv"
STATE = HERE / ".rtm-state.json"
TITLE, SUBTITLE = HERE / "title.txt", HERE / "subtitle.txt"
TAKES = HERE.parent / "takes"          # RTM's own queue, when `take`/`stop` drive it
# No default output folder inside the palace. Renders land beside their sources —
# a `final/` next to the footage — because that is where a person goes looking for
# them. The first student batch was written into the palace repo and had to be
# hunted for (2026-09-02); a knowledge graph is not a media library.

SERIES = "LDN RTM · Live 12"
WINDOW = (0, 38, 1920, 1080)
TITLE_HOLD = 3.0          # seconds of card before the work starts
END_HOLD = 1.2            # seconds of sigil after the last word
MIC_LUFS = -16.0        # stage 1: the voice anchor
PROGRAM_GAP = 16.0      # stage 1: how far under the voice the program sits, in LU.
                        # 16 chosen by ear over a 12/16/20 A/B on real material,
                        # 2026-09-02: at 20 the music a critique is *about* goes too
                        # quiet to hear. Background music would want a wider gap;
                        # program you are discussing is content, not a bed.
DELIVER_LUFS = -14.0    # stage 2: delivered level -- YouTube's own target
PROGRAM_LUFS = MIC_LUFS - PROGRAM_GAP
AUDIO_DEVICE_HINT = "MiniFuse"   # substring the production interface must match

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


# ── the queue ──────────────────────────────────────────────────────────────
def rows():
    out = []
    with open(CHECKLIST, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) == len(head):
                r = dict(zip(head, p))
                if r["level"] == "1":
                    out.append(r)
    return out


def state():
    s = json.loads(STATE.read_text()) if STATE.exists() else {"index": 0, "recorded": {}}
    # migrate the pre-websocket shape, where `recorded` was a bare list of numbers
    if isinstance(s.get("recorded"), list):
        s["recorded"] = {n: "" for n in s["recorded"]}
    s.setdefault("index", 0)
    s.setdefault("recorded", {})
    return s


def save(s):
    STATE.write_text(json.dumps(s, indent=2))


def current():
    s, rs = state(), rows()
    return s, rs, rs[min(s["index"], len(rs) - 1)]


def slug(r):
    t = re.sub(r"[^A-Za-z0-9]+", "-", r["title"]).strip("-")
    return f"RTM-Live12-{r['num'].replace('.', '-')}-{t}"


def write_card(r):
    TITLE.write_text(f"{r['num']}  {r['title']}")
    SUBTITLE.write_text(SERIES)


# ── preflight ──────────────────────────────────────────────────────────────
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

        for name, want_track in (("Boom Mic", 1), ("Minifuse LoopBack", 2)):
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

        note("  Live display zoom must be 150% (Cmd , → Display & Input)")
    finally:
        if own:
            o.close()

    if not quiet:
        print("\n  READY" if not bad else "\n  NOT READY:")
        for b in bad:
            print(f"    ! {b}")
    return bad


# ── commands ───────────────────────────────────────────────────────────────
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


def cmd_show(_):
    s, rs, r = current()
    done = len(s["recorded"])
    print(f"{r['num']}  {r['title']}")
    print(f"    manual p.{r['pdf_page']} (~{r['pages']} pp)   ch.{r['chapter']}")
    print(f"    {done}/{len(rs)} recorded")
    return 0


def cmd_goto(a):
    if not a:
        print("goto needs a section number, e.g. goto 29.3")
        return 1
    s, rs = state(), rows()
    for i, r in enumerate(rs):
        if r["num"] == a[0]:
            s["index"] = i
            save(s)
            write_card(r)
            return cmd_show(None)
    print(f"no section {a[0]} in scope")
    return 1


def _advance(s, rs):
    s["index"] = min(s["index"] + 1, len(rs) - 1)
    save(s)
    write_card(rs[s["index"]])


def cmd_skip(_):
    s, rs, _r = current()
    _advance(s, rs)
    return cmd_show(None)


def cmd_take(a):
    if a and a[0] != "clip":
        print("take takes nothing, or `clip` for the cam sized for Live's Clip View")
        return 1
    body = "BODY CLIP" if a else DEFAULT_BODY
    s, rs, r = current()
    write_card(r)
    TAKES.mkdir(parents=True, exist_ok=True)
    with Obs() as o:
        bad = check(o, quiet=True)
        if bad:
            print("NOT READY — fix these first:")
            for b in bad:
                print(f"  ! {b}")
            return 1
        o.call("SetCurrentProgramScene", {"sceneName": "TITLE"})
        time.sleep(0.4)
        o.call("StartRecord")
        print(f"● recording   {r['num']}  {r['title']}")
        time.sleep(TITLE_HOLD)
        o.call("SetCurrentProgramScene", {"sceneName": body})
        print(f"  live on {body}, the cam for Live's {BODIES[body]['view']} View — talk. "
              f"`rtm.py stop` when you land the last word.")
    return 0


def cmd_stop(_):
    s, rs, r = current()
    with Obs() as o:
        if not o.call("GetRecordStatus")["outputActive"]:
            print("not recording")
            return 1
        o.call("SetCurrentProgramScene", {"sceneName": "END"})
        time.sleep(END_HOLD)
        out = o.call("StopRecord").get("outputPath")
    if not out or not Path(out).exists():
        print(f"recording stopped but no file reported ({out})")
        return 1
    TAKES.mkdir(parents=True, exist_ok=True)
    dest = TAKES / f"{slug(r)}{Path(out).suffix}"
    shutil.move(out, dest)
    s["recorded"][r["num"]] = dest.name
    save(s)
    print(f"■ {dest.name}  ({dest.stat().st_size/1e6:.0f} MB)")
    _advance(s, rs)
    print(f"  up next: {rs[s['index']]['num']}  {rs[s['index']]['title']}")
    return 0


def cmd_process(a):
    """Normalise the two tracks independently and mux. Video is copied, never re-encoded.

    With no arguments, processes takes/. With paths, processes those -- the rig is a
    queue, a frame and a batch, and the batch half is useful to any two-track
    recording, not only to an RTM take.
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
        takes = sorted(p for p in TAKES.glob("RTM-*") if p.suffix in (".mov", ".mp4", ".mkv"))
        if out_dir is None:
            out_dir = TAKES.parent / "final"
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
    for name in ("Boom Mic", "Minifuse LoopBack"):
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


def cmd_remaining(_):
    s, rs = state(), rows()
    n = len(s["recorded"])
    print(f"{n} of {len(rs)} in-scope sections recorded ({n*100//max(len(rs),1)}%)")
    left = {}
    for r in rs:
        if r["num"] not in s["recorded"]:
            left[r["chapter"]] = left.get(r["chapter"], 0) + 1
    print("open: " + "  ".join(f"ch{c}:{k}" for c, k in
                               sorted(left.items(), key=lambda x: int(x[0]))))
    return 0


COMMANDS = {"check": cmd_check, "setup": cmd_setup, "scenes": cmd_scenes,
            "show": cmd_show, "goto": cmd_goto,
            "skip": cmd_skip, "take": cmd_take, "stop": cmd_stop,
            "process": cmd_process, "levels": cmd_levels, "remaining": cmd_remaining}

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
