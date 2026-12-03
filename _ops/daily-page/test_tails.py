#!/usr/bin/env python3
"""The roundup's reader finds where a morning's talk stopped — proved on a throwaway repo, made-up
app records and made-up transcripts, never on the palace or on a real morning.

    python3 _ops/daily-page/test_tails.py

Born 2026-12-02 with `tails.py`. The last class runs Closing Well's transcript reader, so it needs
`node`; without it those tests are skipped and say so. Standard library only. Every GIT_* the
caller carries is dropped, so a hook's GIT_DIR cannot aim this file's git at the palace's own
repository.
"""
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tails", HERE / "tails.py")
tails = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tails)

ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def g(cwd, *args, **env):
    return subprocess.run(["git", "-C", str(cwd), *args], env={**ENV, **env}, check=True,
                          capture_output=True, text=True).stdout


def arc_text(start, end, body):
    """A distilled arc as the reader writes one: its header, the span line, a rule, the beats."""
    return f"# Session arc — distilled transcript\n\n- span: {start} → {end}\n\n---\n\n{body}\n"


ARC = arc_text("2026-11-21T15:00:00.000Z", "2026-11-25T12:50:34.517Z", """\
  · ⚙ task-notification: the morning's prompt
### 🤖 CLAUDE
Good morning. Today's page is Some Page.

  · call → Read(Some Page.md)
  · [tool ✓] 1 file
### 🤖 CLAUDE
Two drafts are ready.

---

Draft A or Draft B?

### 🧑 HUMAN
The game is easy.

  · call → Bash(make it harder)
### 🧑 HUMAN (mid-turn)
lets tune the vector

  · call → Read(a)
  · call → Read(b)
### 🤖 CLAUDE
Here is the tuned vector. Do you want it written?
""")


class Sections(unittest.TestCase):
    def test_the_reader_s_arc_is_cut_into_who_said_what(self):
        secs = tails.sections(ARC)
        self.assertEqual([who for who, _w, _c in secs],
                         ["CLAUDE", "CLAUDE", "LOUDON", "CLAUDE", "LOUDON (mid-turn)", "CLAUDE", "CLAUDE"])
        self.assertEqual(secs[0], ("CLAUDE", "Good morning. Today's page is Some Page.", 1))
        self.assertIn("---", secs[1][1], "a rule inside a message is the message's own")
        self.assertNotIn("task-notification", "".join(w for _who, w, _c in secs), "a machine's note is nobody's words")

    def test_tools_run_after_his_words_are_claude_s(self):
        secs = tails.sections(ARC)
        self.assertEqual(secs[2], ("LOUDON", "The game is easy.", 0))
        self.assertEqual(secs[3], ("CLAUDE", "", 1))
        self.assertEqual(secs[5], ("CLAUDE", "", 2))


class Tail(unittest.TestCase):
    def test_it_starts_at_claude_s_words_before_his_last_message(self):
        got = tails.tail(tails.sections(ARC), 1800)
        self.assertEqual([who for who, _w, _c in got], ["CLAUDE", "LOUDON", "CLAUDE", "LOUDON (mid-turn)", "CLAUDE", "CLAUDE"])
        self.assertTrue(got[0][1].endswith("Draft A or Draft B?"))
        self.assertEqual(got[-1][1], "Here is the tuned vector. Do you want it written?")

    def test_with_no_words_of_his_it_is_the_last_two_things_said(self):
        secs = [("CLAUDE", "one", 0), ("CLAUDE", "two", 3), ("CLAUDE", "three", 0)]
        self.assertEqual(tails.tail(secs, 1800), secs[1:])
        self.assertEqual(tails.tail([], 1800), [])

    def test_a_long_passage_keeps_its_end_and_says_what_was_cut(self):
        got = tails.tail([("CLAUDE", "a" * 50 + "the question", 0)], 12)
        self.assertEqual(got[0][1], "[… 50 characters cut …]\nthe question")


class Arc(unittest.TestCase):
    A = arc_text("2026-10-20T11:00:00.000Z", "2026-10-20T13:00:00.000Z", "### 🧑 HUMAN\nfirst\n\n### 🤖 CLAUDE\nanswer one\n")
    AGAIN = arc_text("2026-10-20T11:00:00.000Z", "2026-10-20T17:00:00.000Z",
                     "### 🧑 HUMAN\nfirst\n\n### 🤖 CLAUDE\nanswer one\n\n### 🧑 HUMAN\nsecond\n\n### 🤖 CLAUDE\nanswer two\n")
    AFTER = arc_text("2026-10-20T13:05:00.000Z", "2026-10-21T09:00:00.000Z", "### 🧑 HUMAN\nthird\n\n### 🤖 CLAUDE\nanswer three\n")

    def test_a_transcript_that_carries_the_earlier_talk_again_replaces_it(self):
        for order in ([self.A, self.AGAIN], [self.AGAIN, self.A]):
            a = tails.arc(order)
            self.assertEqual((a["read"], a["aside"], a["first"], a["last"]),
                             (1, 1, "2026-10-20T11:00:00.000Z", "2026-10-20T17:00:00.000Z"))
            self.assertEqual([w for _who, w, _c in a["sections"]], ["first", "answer one", "second", "answer two"])

    def test_a_transcript_that_begins_later_is_read_after(self):
        a = tails.arc([self.AFTER, self.A])
        self.assertEqual((a["read"], a["aside"], a["last"]), (2, 0, "2026-10-21T09:00:00.000Z"))
        self.assertEqual([w for _who, w, _c in a["sections"]], ["first", "answer one", "third", "answer three"])

    def test_an_arc_with_no_span_holds_no_talk(self):
        a = tails.arc([arc_text("?", "?", "")])
        self.assertEqual((a["sections"], a["first"], a["last"], a["read"]), ([], None, None, 0))


class Scratch(unittest.TestCase):
    """A throwaway trunk with one page and its bundle, a folder of app records, a folder of transcripts."""

    def setUp(self):
        self.env = mock.patch.dict(os.environ, ENV, clear=True)
        self.env.start()
        self.base = Path(tempfile.mkdtemp(prefix="tailstest-")).resolve()
        self.trunk = self.base / "trunk"
        (self.trunk / "Some Page").mkdir(parents=True)
        g(self.trunk, "init", "-q", "-b", "main")
        common = Path(g(self.trunk, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
        assert str(common).startswith(str(self.base) + os.sep), f"git is not aimed at the scratch repo: {common}"
        for k, v in (("user.email", "test@palace"), ("user.name", "Test Palace"), ("commit.gpgsign", "false")):
            g(self.trunk, "config", k, v)
        (self.trunk / ".gitignore").write_text("roughs/\n")
        self.commit("Some Page.md", "# Some Page\n", "seed", "2026-11-20T09:00:00+00:00")
        self.sessions = self.base / "sessions"
        self.projects = self.base / "projects"
        self.s = {"entries": {"Some Page": "Some Page.md"}}
        self.now = tails.datetime.datetime.fromisoformat("2026-11-25T13:10:34+00:00").timestamp() * 1000

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.base, ignore_errors=True)

    def commit(self, rel, text, subject, when):
        (self.trunk / rel).parent.mkdir(parents=True, exist_ok=True)
        (self.trunk / rel).write_text(text)
        g(self.trunk, "add", "--", rel)
        g(self.trunk, "commit", "-q", "-m", subject, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)

    def record(self, sid, **more):
        d = self.sessions / "a" / "b"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{sid}.json").write_text(json.dumps({"sessionId": sid, "title": "Daily Page · Some Page", **more}))

    def transcript(self, cli, beats):
        """A transcript as Claude Code writes one, as far as the reader reads it."""
        d = self.projects / "-some-folder"
        d.mkdir(parents=True, exist_ok=True)
        lines = []
        for n, (when, who, words) in enumerate(beats):
            if who == "task":
                o = {"type": "user", "origin": {"kind": "task-notification"}, "turnOrigin": "scheduled",
                     "message": {"role": "user", "content": words}}
            elif who == "loudon":
                o = {"type": "user", "origin": {"kind": "human"}, "turnOrigin": "human",
                     "message": {"role": "user", "content": words}}
            else:
                content = [{"type": "text", "text": words}]
                if who == "claude+tool":
                    content.append({"type": "tool_use", "id": f"t{n}", "name": "Read", "input": {"file_path": "x.md"}})
                o = {"type": "assistant", "message": {"id": f"m{n}", "role": "assistant", "model": "test", "content": content}}
            lines.append(json.dumps({**o, "timestamp": when, "sessionId": cli, "cwd": "/somewhere"}))
        (d / f"{cli}.jsonl").write_text("\n".join(lines) + "\n")

    def row(self, session="local_1"):
        return {"date": "2026-11-21", "entry": "Some Page", "standing": "talked, no verdict", "session": session, "roughs": 2}

    def morning(self, row=None, each=1800):
        return tails.morning(row or self.row(), self.s, self.trunk, self.sessions, self.projects, each, self.now)


class Main(Scratch):
    def test_only_commits_after_the_last_word_are_named_and_the_bundle_counts(self):
        last = "2026-11-25T12:50:34.517Z"
        self.assertEqual(tails.moved_since(self.trunk, tails.page_paths(self.s, "Some Page"), last), [])
        self.commit("Some Page.md", "# Some Page\n\nrewritten\n", "edit(Some Page): rewritten", "2026-11-30T10:00:00+00:00")
        self.commit("Some Page/Some Page — scroll.md", "trail\n", "ops(Some Page): the scroll", "2026-12-01T10:00:00+00:00")
        self.commit("Other Page.md", "# Other\n", "edit(Other Page): elsewhere", "2026-12-01T11:00:00+00:00")
        got = tails.moved_since(self.trunk, tails.page_paths(self.s, "Some Page"), last)
        self.assertEqual([l.split(" ", 2)[1:] for l in got],
                         [["2026-12-01", "ops(Some Page): the scroll"], ["2026-11-30", "edit(Some Page): rewritten"]])

    def test_a_commit_minutes_before_the_last_word_is_not_named(self):
        self.commit("Some Page.md", "# Some Page\n\nthe morning's own\n", "the morning's own", "2026-11-25T12:40:00+00:00")
        self.assertEqual(tails.moved_since(self.trunk, ["Some Page.md", "Some Page"], "2026-11-25T12:50:34.517Z"), [])

    def test_a_page_the_map_does_not_hold_has_no_paths(self):
        self.assertEqual(tails.page_paths(self.s, "The Daily Page"), [])
        self.assertEqual(tails.page_paths({"entries": {"Deep": "Projects/Deep.md"}}, "Deep"), ["Projects/Deep.md", "Projects/Deep"])
        self.assertIsNone(tails.moved_since(self.trunk, [], "2026-11-25T12:50:34.517Z"))

    def test_the_tails_are_never_written_where_git_would_take_them(self):
        self.assertTrue(tails.may_be_tracked(self.trunk / "out"))
        self.assertTrue(tails.may_be_tracked(self.trunk / "Some Page" / "new" / "deeper"))
        self.assertFalse(tails.may_be_tracked(self.trunk / "roughs" / "tails"))
        self.assertFalse(tails.may_be_tracked(self.base / "outside any checkout"))

    def test_two_runs_of_one_morning_do_not_share_a_file(self):
        used = set()
        self.assertEqual([tails.file_name(self.row(), used), tails.file_name(self.row(), used)],
                         ["2026-11-21 Some Page.md", "2026-11-21 Some Page (2).md"])


class Missing(Scratch):
    def test_a_morning_with_nothing_to_read_says_which_part_is_missing(self):
        self.assertIn("(no session was found for this morning", self.morning(self.row(session=None)))
        self.assertIn("(the app's record of this session was not found", self.morning())
        self.record("local_1", lastActivityAt=self.now - 5 * 60000)
        self.assertIn("(the app's record names no transcript, so there is no talk to read; last activity 5 min ago)",
                      self.morning())
        self.record("local_1", cliSessionId="cli-gone")
        self.assertIn("(no transcript on this Mac for cli-gone, so there is no talk to read; last activity unknown)",
                      self.morning())

    def test_a_record_names_every_transcript_once_oldest_first(self):
        self.assertEqual(tails.transcript_ids({"priorCliSessionIds": ["a", "b"], "cliSessionId": "c",
                                               "lastAssistantCliSessionId": "c"}), ["a", "b", "c"])
        self.assertEqual(tails.transcript_ids({"cliSessionId": "c", "lastAssistantCliSessionId": "d"}), ["c", "d"])
        self.assertEqual(tails.transcript_ids({}), [])


@unittest.skipUnless(shutil.which("node"), "node is not on PATH, and the transcript reader needs it")
class EndToEnd(Scratch):
    FIRST = [("2026-11-21T15:00:00.000Z", "task", "Run the morning's prep."),
             ("2026-11-21T15:10:00.000Z", "claude", "Good morning. Draft A or Draft B?"),
             ("2026-11-25T12:50:00.000Z", "loudon", "lets tune the forward vector"),
             ("2026-11-25T12:50:34.000Z", "claude+tool", "Here is the tuned vector. Do you want it written?")]

    def test_a_morning_s_tail_from_its_record_and_its_transcript(self):
        self.record("local_1", cliSessionId="cli-1", lastActivityAt=self.now - 20 * 60000)
        self.transcript("cli-1", self.FIRST)
        self.commit("Some Page.md", "# Some Page\n\nrewritten\n", "edit(Some Page): rewritten", "2026-11-30T10:00:00+00:00")
        text = self.morning()
        lines = text.splitlines()
        self.assertEqual(lines[0], "## 2026-11-21 · Some Page — talked, no verdict · 2 rough file(s) in its folder")
        self.assertEqual(lines[2], "talk: 2026-11-21T15:00:00.000Z → 2026-11-25T12:50:34.000Z · Loudon spoke 1 time(s) · "
                                   "the last words are Claude's · last activity 20 min ago")
        self.assertTrue(lines[3].startswith("main has moved: 1 commit(s) touched this page or its bundle"))
        self.assertIn("2026-11-30 edit(Some Page): rewritten", lines[4])
        self.assertEqual(text.split("\n### ")[1:],
                         ["CLAUDE\nGood morning. Draft A or Draft B?\n", "LOUDON\nlets tune the forward vector\n",
                          "CLAUDE (then 1 tool call(s))\nHere is the tuned vector. Do you want it written?\n"])
        self.assertNotIn("Run the morning's prep.", text, "the task's prompt is not his words")

    def test_a_morning_he_never_spoke_in_shows_the_last_two_things_said(self):
        self.record("local_1", cliSessionId="cli-1")
        self.transcript("cli-1", self.FIRST[:2] + [("2026-11-21T15:12:00.000Z", "claude", "The rough is ready when you are.")])
        text = self.morning()
        self.assertIn("Loudon spoke 0 time(s) · the last words are Claude's · last activity unknown", text)
        self.assertIn("main has not touched this page or its bundle since the morning's last word", text)
        self.assertEqual(text.count("\n### "), 2)

    def test_a_continued_session_is_read_once(self):
        more = self.FIRST + [("2026-11-26T09:00:00.000Z", "loudon", "yes, write it"),
                             ("2026-11-26T09:01:00.000Z", "claude", "Written, and waiting for the close.")]
        self.record("local_1", priorCliSessionIds=["cli-1"], cliSessionId="cli-2", lastAssistantCliSessionId="cli-2")
        self.transcript("cli-1", self.FIRST)
        self.transcript("cli-2", more)
        text = self.morning()
        self.assertIn("talk: 2026-11-21T15:00:00.000Z → 2026-11-26T09:01:00.000Z · Loudon spoke 2 time(s)", text)
        self.assertIn("the session has 2 transcripts: 1 read in order, 1 set aside as a second copy of the same talk", text)
        self.assertEqual(text.count("lets tune the forward vector"), 0, "the tail starts after the earlier message")
        self.assertEqual(text.count("yes, write it"), 1)

    def test_an_empty_or_broken_transcript_holds_no_talk_and_stops_nothing(self):
        # The reader gives an empty file, or one that is not JSON, an arc with no span and exits clean.
        self.record("local_1", priorCliSessionIds=["cli-0"], cliSessionId="cli-1")
        self.transcript("cli-1", self.FIRST)
        (self.projects / "-some-folder" / "cli-0.jsonl").write_text("not json at all\n")
        text = self.morning()
        self.assertIn("Loudon spoke 1 time(s)", text)
        self.assertIn("the session has 2 transcripts: 1 read in order", text)
        self.record("local_2", cliSessionId="cli-0")
        self.assertIn("(the transcript holds no words yet; last activity unknown)", self.morning(self.row("local_2")))

    def test_a_transcript_the_reader_refuses_comes_back_as_a_reason(self):
        text, why = tails.distill(self.projects / "no such transcript.jsonl")
        self.assertIsNone(text)
        self.assertIn("transcript not found", why)


if __name__ == "__main__":
    unittest.main(verbosity=2)
