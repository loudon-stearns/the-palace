"""The film's plan, in frames: when every sound starts and what the picture does at that frame. One file, cues.json,
is read by the Remotion composition (to place sounds and change the picture) and by nothing else that makes the film.
Every time here is a whole frame at 30 fps, so a sound and its change of picture can share an instant exactly.
Spoken sentences set the long gaps: their lengths and word times are Kokoro's own, from narration.json.
Every quoted phrase a caption shows is checked against its source page before the plan is written.
Run: python3 timeline.py        -> cues.json, film/public/cues.json (a copy for the film), walk-film.srt"""
import json, math, sys
from pathlib import Path

HERE = Path(__file__).parent; PALACE = HERE.parents[3]
FPS = 30
walk = json.loads((HERE / "walk.json").read_text()); nar = json.loads((HERE / "narration.json").read_text())["sentences"]
sounds = json.loads((HERE / "sounds.json").read_text()); graph = json.loads((HERE / "graph.json").read_text())
sys.path.insert(0, str(HERE)); from script import SENTENCES, plain

# ---- quotes, checked ----
ATTENTION = {   # link type -> (words shown, source file, exact phrase that must be in that file)
    "mirrors": ('Walk Ceremony: "hold two things together"', "_ops/Walk Ceremony.md", "hold two things together", "the sound: one note, then the same note from the other side"),
    "connects-to": ('Walk Ceremony: "follow it with curiosity"', "_ops/Walk Ceremony.md", "follow it with curiosity rather than expectation", "the sound: one plain note, in the middle"),
    "couples-with": ('Walk Ceremony: "how these two things move together"', "_ops/Walk Ceremony.md", "how these two things move together", "the sound: two notes struck together, stepping up together"),
    "deepens": ("Walk Ceremony gives no question for deepens", "SCHEMA.md", "the target is the ground", 'SCHEMA: "the target is the ground"  ·  the sound: a note, then its octave below'),
}
OTHER_QUOTES = [("_ops/Walk Ceremony.md", "begins to feel familiar"), ("Hyperdimensional Prism.md", "rotating the prism"), ("The View From Above.md", "dormant"), ("Projects/Retrospective Delay.md", "the ghost is dormant"), ("_ops/Walk Ceremony.md", "A songline is a route that is also a song"),
                ("Projects/Frequency-Time Duality.md", "Only the time changed"), ("Projects/Compressor Design.md", "The 500-sample window is 11ms"),
                ("Projects/Retrospective Delay.md", "1-measure circular buffer")]
for _, f, phrase in [v[:3] for v in ATTENTION.values()] + [(None, f, p) for f, p in OTHER_QUOTES]:
    if phrase not in (PALACE / f).read_text(): sys.exit(f"STOP: {f} does not contain: {phrase}")

fr = lambda sec: int(round(sec * FPS))
pages = [walk["door"]["page"]] + [s["to"] for s in walk["steps"]]
gists = [walk["door"]["gist"]] + [s["gist"] for s in walk["steps"]]
types = [s["type"] for s in walk["steps"]]
audio, picture, captions = [], [], []
def sound(kind, file, frame, volume=1.0, **more): audio.append({"kind": kind, "file": file, "frame": frame, "sec": round(frame / FPS, 4), "volume": volume, **more})
def cap(frame, l1, l2="", l3="", colour=None, why=""): captions.append({"frame": frame, "l1": l1, "l2": l2, "l3": l3, "colour": colour, "why": why})
def pic(frame, what, **more): picture.append({"frame": frame, "what": what, **more})
def heard_at(file):
    """seconds into a sentence's file before the voice is first heard: the first 5 ms window above -35 dBFS"""
    import numpy as np, soundfile as sf
    y, sr = sf.read(HERE / file); w = int(0.005 * sr); h = w // 2
    for i in range(0, len(y) - w, h):
        if np.sqrt((y[i:i + w] ** 2).mean()) > 10 ** (-35 / 20): return i / sr
def say(sid, frame):
    """`frame` is when the voice is first heard, and when its picture changes. Kokoro's files open with about 0.3 s
    of breath, so the file itself starts `lead` frames sooner."""
    s = nar[sid]; lead = fr(heard_at(s["file"])); start = frame - lead
    sound("voice", s["file"].replace("voice/", "audio/voice-"), start, 1.0, id=sid, text=s["text"], dur_frames=math.ceil(s["audio_sec"] * FPS), heard_frame=frame, lead_frames=lead)
    return start + math.ceil(s["audio_sec"] * FPS), {k: start + fr(v["start"]) for k, v in s["bookmarks"].items()}
def tune(first, name):
    at = [first + 15 * i for i in range(4)]
    for i, f in enumerate(at):
        sound("note", sounds["notes"][types[i]]["file"], f, 1.0, link=i, type=types[i], part=name)
        pic(f, "flash", link=i, part=name)
    return at

# what the walker noticed on arriving (walk.json, "noticed"), in place of or under a page's gist; each quoted word is checked above
NOTICED_L2 = {1: 'the walker noticed: it calls a walk "rotating the prism"'}
NOTICED_L3 = {3: 'the walker noticed: the ghost here is "dormant", the door\'s word for a page left to die'}
# ---- 1. the hook: the song first, unexplained ----
pic(0, "start")
cap(0, "LISTEN.", "four sounds, one after another", why="frame 0")
hook = tune(9, "hook")
# ---- 2. what that was ----
end, m = say("s1", 129)
pic(129, "reset"); cap(129, "That was a walk through the palace.", "dot = a page  ·  line = a link one page declares to another", why="s1 starts")
pic(m["four"], "blink_links"); cap(m["four"], "This walk: 5 pages, joined by 4 links.", "dot = a page  ·  line = a link one page declares to another", why="s1 'Four'")
pic(m["kind"], "colour_links"); cap(m["kind"], "Each link names its kind.", "mirrors  ·  connects-to  ·  couples-with  ·  deepens", colour="types", why="s1 'and each kind'")
# ---- 3. the door ----
start = end + 8
end, m = say("s2", start)
pic(start, "door"); cap(start, "THE DOOR  ·  where a walk starts", why="s2 starts")
cap(m["count"], "THE DOOR  ·  where a walk starts", "first on the Palace Map's list of quiet pages: no use in 90 days", "the Palace Map: a build of every page and typed link, this one made 29 Nov 2026", why="s2 'The map counts'")
pic(m["count"], "door_ring")
# the door named as the other four pages will be, with what it says; the links that leave it are swept (no sound: a caption cut on its own)
named = end + 4
cap(named, "PAGE 1 OF 5  ·  " + pages[0], gists[0], why="after s2, silent")
pic(named, "door_fan")
# ---- 4. the walk: a note as each link is entered, four steps across it, the page wakes on the fourth ----
c = named + 54; STEP_AT = [24, 39, 54, 69]; HOLD = 75; k = 0; crossings = []
for i, t in enumerate(types):
    sound("note", sounds["notes"][t]["file"], c, 1.0, link=i, type=t, part="walk")
    pic(c, "enter_link", link=i); cap(c, f"LINK {i + 1} OF 4  ·  {t}", ATTENTION[t][0], ATTENTION[t][3], colour=t, why=f"note {i + 1}")
    for j, d in enumerate(STEP_AT):
        s = sounds["steps"][k]; vol = round(0.25 * 10 ** (((k * 7) % 5 - 2) * 0.6 / 20), 4)       # about -14 dB, each step a little different (-1.2 to +1.2 dB)
        sound("step", s["file"], c + d, vol, link=i, step=j, foot="left" if k % 2 == 0 else "right")
        pic(c + d, "arrive" if j == 3 else "step", link=i, step=j); k += 1
    cap(c + STEP_AT[3], f"PAGE {i + 2} OF 5  ·  {pages[i + 1]}", NOTICED_L2.get(i + 1, gists[i + 1]), NOTICED_L3.get(i + 1, ""), why=f"step 4 of link {i + 1}")
    crossings.append(c); c = c + STEP_AT[3] + HOLD
# ---- 5. the end of the walk ----
c = c + 4; end, m = say("s4", c)
nw = walk["end"]["next_link_not_walked"]
pic(c, "next_link"); cap(c, "One of its links leads back.", f"{nw['type']}  →  {nw['to']}, page 2 of this walk", colour=nw["type"], why="s4 starts")
pic(m["walked"], "pulse_page", page=1)
pic(m["ends"], "walk_ends"); cap(m["ends"], "So the walk ends.", 'Walk Ceremony: "begins to feel familiar"', why="s4 'so the walk ends'")
# ---- 6. what it turned up ----
start = end + 10
end, m = say("s3", start)
pic(start, "turned_up"); cap(start, "WHAT THE WALK TURNED UP", why="s3 starts")
pic(m["mirror"], "both_mirror"); cap(m["mirror"], "WHAT THE WALK TURNED UP", "pages 1 and 5 both mirror page 2", colour="mirrors-l2", why="s3 'both mirror'")
pic(m["nolink"], "no_link"); cap(m["nolink"], "WHAT THE WALK TURNED UP", "pages 1 and 5 both mirror page 2  ·  no link joins 1 and 5", colour="mirrors-l2", why="s3 'No link'")
pic(m["reading"], "reading"); cap(m["reading"], "WHAT THE WALK TURNED UP", "one reading: both change scale to see what a thing is", "pages 1 and 5 both mirror page 2  ·  no link joins 1 and 5", why="s3 'One reading'")
# ---- 7. the song again ----
start = end + 10
end, m = say("s5", start)
pic(start, "no_walking"); cap(start, "Take out the walking.", "the same four sounds, in the same order", why="s5 starts")
cap(m["song"], "The route is a song.", "the same four sounds, in the same order", why="s5 'and the route'")
pic(m["song"], "song_ready")
rep = tune(end + 9, "reprise")
credit = rep[3] + 36          # the four notes play under "The route is a song."; the credit cuts in 1.2 s after the last one starts, with no sound of its own
cap(credit, "Real: the path, its 5 pages, every page one link away.", f"{graph['counts']['nodes']} pages and {graph['counts']['links']} links, from the Palace Map of 29 Nov 2026.",
    "Chosen: the four sounds, where the dots sit. Footsteps: made by a model. Voice: synthetic.", why="after the last note")
pic(credit, "credit")
total = credit + 135
audio.sort(key=lambda a: a["frame"]); picture.sort(key=lambda a: a["frame"]); captions.sort(key=lambda a: a["frame"])
# no two voices overlap, and no step or note of the walk falls under a voice
voices = [(a["heard_frame"], a["frame"] + a["dur_frames"] - 6) for a in audio if a["kind"] == "voice"]      # from first word to last (files end with about 0.25 s of quiet)
for (a0, a1), (b0, b1) in zip(voices, voices[1:]): assert a1 <= b0, "voices overlap"
for a in audio:
    if a["kind"] != "voice": assert not any(v0 <= a["frame"] < v1 for v0, v1 in voices), f"a {a['kind']} starts under a voice at {a['frame']}"
# every caption line fits its width: IBM Plex Mono advances 0.6 em; the band is 1196 px wide in 1280-wide units
for cp in captions:
    for line, size in ((cp["l1"], 34), (cp["l2"], 28), (cp["l3"], 22)):
        assert len(line) * size * 0.6 <= 1196, f"too long at {size}px: {line}"
# every sound has a change of picture at its own frame (a caption cut or a picture event)
changes = {p["frame"] for p in picture} | {cp["frame"] for cp in captions}
for a in audio: assert a.get("heard_frame", a["frame"]) in changes, f"sound at {a['frame']} has no change of picture"

cues = {"made": "2026-11-29", "fps": FPS, "frames": total, "sec": round(total / FPS, 3), "pages": pages, "gists": gists, "types": types, "crossings": crossings, "step_at": STEP_AT,
        "hook": hook, "reprise": rep, "audio": audio, "picture": picture, "captions": captions, "strip": "ONE WALK THROUGH THE PALACE  ·  WALKED FOR THIS FILM, 29 NOV 2026  ·  STUDY"}
txt = json.dumps(cues, indent=1) + "\n"
(HERE / "cues.json").write_text(txt); (HERE / "film" / "public").mkdir(parents=True, exist_ok=True); (HERE / "film" / "public" / "cues.json").write_text(txt)
# subtitles: one cue per spoken sentence, split at its bookmarks
def ts(sec): h = int(sec // 3600); mnt = int(sec % 3600 // 60); s = sec % 60; return f"{h:02d}:{mnt:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
rows = []
for a in audio:
    if a["kind"] != "voice": continue
    s = nar[a["id"]]; t0 = a["frame"] / FPS; marks = sorted(v["start"] for v in s["bookmarks"].values()); edges = [0.0] + marks + [s["audio_sec"]]
    for lo, hi in zip(edges, edges[1:]):
        ws = [w["w"] for w in s["words"] if lo - 1e-6 <= w["start"] < hi - 1e-6]
        # put the punctuation back by slicing the text between the first and last word's characters
        cs = [w for w in s["words"] if lo - 1e-6 <= w["start"] < hi - 1e-6]; a0 = cs[0]["char"]; nxt = [w for w in s["words"] if w["start"] >= hi - 1e-6]
        text = s["text"][a0:(nxt[0]["char"] if nxt else len(s["text"]))].strip()
        # a cue runs from the first word heard to the last word's end, never from the breath before or into the quiet after
        rows.append((max(t0 + lo, a["heard_frame"] / FPS) if lo == 0.0 else t0 + lo, min(t0 + hi, t0 + cs[-1]["end"] + 0.15), text))
for (a0_, b0_, _), (a1_, _, _) in zip(rows, rows[1:]): assert b0_ <= a1_ + 1e-9, "subtitle cues overlap"
(HERE / "walk-film.srt").write_text("".join(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(rows, 1)))
print(json.dumps({"frames": total, "sec": cues["sec"], "sounds": len(audio), "voices": voices, "crossings": crossings, "hook": hook, "reprise": rep, "captions": len(captions)}))
