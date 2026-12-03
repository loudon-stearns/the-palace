#!/usr/bin/env python3
"""tails.py — the roundup's reader: where each open Daily Page morning's talk stopped.

The roundup (Loudon, 2026-12-02: "another step in the daily pages roundup ... where you analyze the
last portion of each of the discussions and help me triage and move them forward"). The navigator,
`deal.py --mornings`, lists the open mornings. This is the second step: for each open morning it
finds the session's transcript and prints the last stretch of the talk, from what Claude said
before Loudon's last message, through his message, to the end. The session that ran it then sorts
the mornings for him by whose move it is and recommends one move for each.

What it prints for a morning
  The line  The navigator's own: the day, the page, where it stands, its roughs.
  The talk  When the transcript begins and ends, how many times Loudon spoke, whose words are
            last, and how long ago the app saw the session do anything.
  Main      The commits on main that touched the page or its bundle since the morning's last word.
            A landing of the morning's own work counts among them.
  The tail  The words themselves. Tool calls are counted and not shown; a long passage is cut from
            the front and marked, because a turn's last lines are where it stopped.

A projection, not a summary: the words are the transcript's own. The transcript is read by Closing
Well's reader (`_ops/closing-well/transcript-reader.mjs --distill`), so what counts as Loudon's
words is that reader's rule: what he typed or clicked, never the task's prompt or a machine's note.

The triage is the session's, not this script's. The groups the first run used: working right now,
waiting on a word from him, waiting on a sit, ready to put away. Three checks this reader feeds and
the navigator's line cannot make:
  Working this minute?  The app's session tool where the surface has one, else "last activity"
                        here. The navigator called a working morning "talked, no verdict".
  Has the question gone stale?  Read the "main has moved" lines. A question asked days ago may be
                        about words no longer on the page.
  Is the thing still there?  Open the page on main and look for what the question is about.
The roundup never archives a session, lets a morning go, or passes an answer to another session
without Loudon's word.

A session with several transcripts. The app's record of a session names its transcript, and the
earlier ones when it was continued. A later transcript that begins at the same moment carries the
earlier talk again and replaces it; one that begins later is read after it. A line says so when
more than one was found.

It reads and never writes. `--out DIR` is the one exception: one file a morning into DIR, and only
their names printed. The tails hold a morning's talk, Loudon's words included, and what a morning
shows about him stays on this machine (The Daily Page § What Loudon decided), so `--out` refuses a
folder inside a checkout that git does not ignore. The roughs folder and the scratchpad both pass.

Usage
  python3 _ops/daily-page/tails.py                  # every open morning's tail, newest first
  python3 _ops/daily-page/tails.py --out DIR        # one file a morning, for reading one at a time
Options: --each N (most characters kept of one passage, 1800), and the dealer's own, so a test
touches nothing real: --date YYYY-MM-DD, --state DIR, --root DIR, --board FILE, --sessions DIR; and
--projects DIR, a folder of transcripts to read in place of ~/.claude/projects.
"""
import argparse, datetime, importlib.util, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("deal", HERE / "deal.py")
deal = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(deal)

READER = HERE.parent / "closing-well" / "transcript-reader.mjs"
PROJECTS = Path.home() / ".claude" / "projects"      # where Claude Code keeps every session's transcript
HEAD = re.compile(r"^### (🧑 HUMAN|🤖 CLAUDE)( \([^)]*\))?$")
SPAN = re.compile(r"^- span: (\S+) → (\S+)$", re.M)
EACH = 1800


def record(sessions_dir: Path, session_id: str):
    """The app's record of one session, read and never written; None when it is not there."""
    for f in sessions_dir.glob(f"*/*/{session_id}.json"):
        try:
            return json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    return None


def transcript_ids(rec: dict) -> list:
    """Every transcript the record names, oldest first: the earlier ones of a continued session,
    then its own, then the one its last answer was written to when that is another."""
    ids = list(rec.get("priorCliSessionIds") or []) + [rec.get("cliSessionId"), rec.get("lastAssistantCliSessionId")]
    out = []
    for i in ids:
        if isinstance(i, str) and i and i not in out:
            out.append(i)
    return out


def transcript_files(projects: Path, ids: list) -> list:
    out = []
    for i in ids:
        found = sorted(projects.glob(f"*/{i}.jsonl"))
        if found:
            out.append(found[0])
    return out


def distill(path: Path):
    """(the reader's arc, None), or (None, why it could not be read)."""
    try:
        d = subprocess.run(["node", str(READER), "--distill", "--file", str(path)],
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, f"{type(e).__name__}: {e}"
    return (d.stdout, None) if d.returncode == 0 else (None, d.stderr.strip()[:200] or f"exit {d.returncode}")


def sections(text: str) -> list:
    """[(who, words, tool_calls)] in order, from the reader's arc. Tools run after Loudon's words
    are Claude's, so they open a Claude section of their own, with no words."""
    out, who, buf, calls = [], None, [], 0

    def close():
        if who is not None:
            out.append((who, "\n".join(buf).strip(), calls))

    for line in text.splitlines():
        m = HEAD.match(line)
        if m:
            close()
            who, buf, calls = ("LOUDON" if "HUMAN" in m.group(1) else "CLAUDE") + (m.group(2) or ""), [], 0
            continue
        if who is None:
            continue                          # the reader's own header
        if line.startswith("  · "):           # the reader's one-liners: calls, results, machine notes
            if line.startswith("  · call → "):
                if who.startswith("LOUDON"):
                    close()
                    who, buf, calls = "CLAUDE", [], 0
                calls += 1
            continue
        buf.append(line)
    close()
    return out


def arc(texts: list) -> dict:
    """One talk from a session's transcripts. Each is placed by the span the reader gives it. Two
    that begin at the same moment are one talk written twice, the later file carrying the earlier
    one again: the one that ends later is kept and the other set aside. One that begins later is
    read after. (Seen on 2026-12-02 in the app's own records: three continued sessions repeated
    their start to the millisecond, and one began a fresh file after the first had ended.)"""
    spans = []
    for t in texts:
        m = SPAN.search(t)
        if m and "?" not in m.groups():
            spans.append((m.group(1), m.group(2), sections(t)))
    kept, aside = [], 0
    for start, end, secs in sorted(spans, key=lambda x: (x[0], x[1])):
        if kept and start == kept[-1][0]:
            aside += 1
            kept[-1] = (start, end, secs)     # sorted, so this one ends later
            continue
        kept.append((start, end, secs))
    return {"sections": [s for _a, _b, secs in kept for s in secs],
            "first": kept[0][0] if kept else None, "last": kept[-1][1] if kept else None,
            "read": len(kept), "aside": aside}


def cut(words: str, n: int) -> str:
    """Keep the end of a long passage: a turn's last lines are where it stopped."""
    return words if len(words) <= n else f"[… {len(words) - n} characters cut …]\n" + words[-n:]


def tail(secs: list, each: int) -> list:
    """From the Claude words before Loudon's last message to the end. With no message of his, the
    last two things said."""
    his = [i for i, (who, words, _c) in enumerate(secs) if who.startswith("LOUDON") and words]
    if his:
        start = his[-1]
        before = [i for i in range(start) if secs[i][0].startswith("CLAUDE") and secs[i][1]]
        if before:
            start = before[-1]
    else:
        start = max(len(secs) - 2, 0)
    return [(who, cut(words, each), calls) for who, words, calls in secs[start:] if words or calls]


def page_paths(s: dict, entry: str) -> list:
    """The page's file and its bundle folder, by the dealer's own lookup: the map's title -> path."""
    rel = (s.get("entries") or {}).get(entry)
    return [rel, str(Path(rel).parent / entry)] if rel else []


def moved_since(trunk: Path, paths: list, iso: str):
    """Commits on main that touched these paths after the morning's last word, newest first; None
    when git could not say. A waiting question may have been overtaken by them: the reader says so,
    and the session judges."""
    m = re.match(r"(\d{4}-\d\d-\d\d)T(\d\d:\d\d:\d\d)", iso or "")
    if not m or not paths:
        return None
    out = deal.git_read(trunk, "-c", "core.quotepath=off", "log", "main", f"--since={m.group(1)} {m.group(2)} +0000",
                        "--date=short", "--format=%h %ad %s", "--", *paths)
    return None if out is None else [l for l in out.splitlines() if l.strip()]


def ago(ms, now_ms: float) -> str:
    if not ms:
        return "unknown"
    mins = max(int((now_ms - ms) / 60000), 0)
    return f"{mins} min ago" if mins < 120 else f"{mins // 60} h ago" if mins < 2880 else f"{mins // 1440} days ago"


def morning(r: dict, s: dict, trunk: Path, sessions_dir: Path, projects: Path, each: int, now_ms: float) -> str:
    """One open morning's tail, as text: the navigator's row `r`, then what its transcript says."""
    head = f"## {r['date']} · {r['entry']} — {r['standing']}"
    if r.get("roughs"):
        head += f" · {r['roughs']} rough file(s) in its folder"
    lines = [head, f"session: {r.get('session') or 'none found'}"]
    if not r.get("session"):
        return "\n".join(lines + ["(no session was found for this morning, so there is no talk to read)"]) + "\n"
    rec = record(sessions_dir, r["session"])
    ids = transcript_ids(rec or {})
    files = transcript_files(projects, ids)
    seen = f"last activity {ago((rec or {}).get('lastActivityAt'), now_ms)}"
    if not files:
        why = ("the app's record of this session was not found" if rec is None
               else "the app's record names no transcript" if not ids
               else f"no transcript on this Mac for {', '.join(ids)}")
        return "\n".join(lines + [f"({why}, so there is no talk to read; {seen})"]) + "\n"
    texts, failed = [], []
    for f in files:
        text, err = distill(f)
        if text is None:
            failed.append(f"{f.name}: {err}")
        else:
            texts.append(text)
    a = arc(texts)
    secs = a["sections"]
    if failed:
        lines.append("(could not be read: " + "; ".join(failed) + ")")
    if not secs:
        return "\n".join(lines + [f"(the transcript holds no words yet; {seen})"]) + "\n"
    spoke = sum(1 for who, words, _c in secs if who.startswith("LOUDON") and words)
    last = next(("Loudon's" if who.startswith("LOUDON") else "Claude's" for who, words, _c in reversed(secs) if words),
                "nobody's")
    lines.append(f"talk: {a['first']} → {a['last']} · Loudon spoke {spoke} time(s) · the last words are {last} · {seen}")
    if len(files) > 1:
        lines.append(f"the session has {len(files)} transcripts: {a['read']} read in order"
                     + (f", {a['aside']} set aside as a second copy of the same talk" if a["aside"] else ""))
    paths = page_paths(s, r["entry"])
    moved = moved_since(trunk, paths, a["last"])
    if not paths:
        lines.append("main: no page of this name is in the map, so its history was not read")
    elif moved is None:
        lines.append("main: git could not say what has touched this page since")
    elif moved:
        lines.append(f"main has moved: {len(moved)} commit(s) touched this page or its bundle since the morning's "
                     "last word, so a question waiting here may be overtaken:")
        lines += [f"  {l[:150]}" for l in moved[:4]] + (["  …"] if len(moved) > 4 else [])
    else:
        lines.append("main has not touched this page or its bundle since the morning's last word")
    for who, words, calls in tail(secs, each):
        if words:
            lines += ["", f"### {who}" + (f" (then {calls} tool call(s))" if calls else ""), words]
        else:
            lines += ["", f"### {who} — {calls} tool call(s), no words"]
    return "\n".join(lines) + "\n"


def may_be_tracked(folder: Path) -> bool:
    """True when a file written into folder could reach git: the folder is inside a checkout and
    git does not ignore it. A morning's talk must not."""
    at = folder
    while not at.is_dir():
        if at.parent == at:
            return False
        at = at.parent
    top = deal.git_read(at, "rev-parse", "--show-toplevel")
    if not top:
        return False
    try:
        p = subprocess.run(["git", "-C", top, "check-ignore", "-q", str(folder / "a morning.md")],
                           capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return True
    return p.returncode != 0


def file_name(r: dict, used: set) -> str:
    base = f"{r['date']} {r['entry']}".replace("/", "-")
    name, n = base, 1
    while name in used:
        n += 1
        name = f"{base} ({n})"
    used.add(name)
    return name + ".md"


def main():
    ap = argparse.ArgumentParser(description="The last stretch of each open Daily Page morning's talk.")
    ap.add_argument("--each", type=int, default=EACH, help="most characters kept of any one passage")
    ap.add_argument("--out", type=Path, help="a folder git ignores, or outside any checkout: one file a morning, "
                                             "and nothing printed but their names")
    ap.add_argument("--date", help="YYYY-MM-DD: pretend it is another day (tests)")
    ap.add_argument("--state", type=Path, help="the dealer's state folder (tests)")
    ap.add_argument("--root", type=Path, help="the tree the dealer reads (tests)")
    ap.add_argument("--board", type=Path, help="a board file to read instead of the persistent board (tests)")
    ap.add_argument("--sessions", type=Path, help="a folder of app session records to read instead (tests)")
    ap.add_argument("--projects", type=Path, help="a folder of transcripts to read instead of ~/.claude/projects (tests)")
    a = ap.parse_args()

    here_root = deal.find_root(HERE)
    trunk = deal.main_checkout(here_root)
    root = (a.root or trunk).resolve()
    state = a.state or (trunk / HERE.relative_to(here_root))
    today = a.date or datetime.date.today().isoformat()
    if a.state is None and deal.current_branch(trunk) != "main":
        print(f"tails.py: the main checkout ({trunk}) is not on main. Showing what is there; do not trust it.",
              file=sys.stderr)
    if a.out and may_be_tracked(a.out):
        sys.exit(f"tails.py: {a.out} is inside a checkout and git does not ignore it. The tails hold a morning's "
                 "talk, which stays off git: name a folder under _ops/daily-page/roughs/, or the scratchpad. "
                 "Nothing was written.")
    use_board = a.state is None or a.board is not None
    s = deal.build(root, state, today, write=False)
    rows = deal.mornings(trunk, s, today, deal.board_bridge() if use_board else None, a.board,
                         a.sessions or deal.APP_SESSIONS)
    opened = [r for r in rows if r["open"]]
    now_ms = datetime.datetime.now().timestamp() * 1000
    print(f"The tails of {len(opened)} open Daily Page morning(s), newest first. The words are the mornings' own, "
          "Loudon's among them: for this session's reading, never for a tracked file.")
    used = set()
    for r in opened:
        text = morning(r, s, trunk, a.sessions or deal.APP_SESSIONS, a.projects or PROJECTS, a.each, now_ms)
        if a.out:
            a.out.mkdir(parents=True, exist_ok=True)
            f = a.out / file_name(r, used)
            f.write_text(text, encoding="utf-8")
            print(f"{f}  ({len(text)} characters)")
        else:
            print("\n" + "=" * 80 + "\n\n" + text, end="")


if __name__ == "__main__":
    main()
