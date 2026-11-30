#!/usr/bin/env python3
"""The dealer sees a morning's roughs — proved on a throwaway repo, never on the palace.

    python3 _ops/daily-page/test_deal.py

Born 2026-11-29. `held()` read a morning's folder with `git status`, which never shows what git
ignores, so a folder holding roughs read as holding nothing, and removing the folder deleted them
without a word. The dealer now counts them and the undone list says so. A count is all it is:
roughs are not unsaved work, so they never change who is on the list or stop a close.

Standard library only. Every GIT_* the caller carries is dropped, so a hook's GIT_DIR cannot aim
this file's git at the palace's own repository.
"""
import importlib.util
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("deal", HERE / "deal.py")
deal = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deal)

ENV = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def g(cwd, *args):
    return subprocess.run(["git", "-C", str(cwd), *args], env=ENV, check=True,
                          capture_output=True, text=True).stdout


class Roughs(unittest.TestCase):
    def setUp(self):
        self.env = mock.patch.dict(os.environ, ENV, clear=True)
        self.env.start()
        self.base = Path(tempfile.mkdtemp(prefix="dealtest-")).resolve()
        self.trunk = self.base / "trunk"
        (self.trunk / "_ops" / "daily-page").mkdir(parents=True)
        g(self.trunk, "init", "-q", "-b", "main")
        common = Path(g(self.trunk, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
        assert str(common).startswith(str(self.base) + os.sep), f"git is not aimed at the scratch repo: {common}"
        for k, v in (("user.email", "test@palace"), ("user.name", "Test Palace"), ("commit.gpgsign", "false")):
            g(self.trunk, "config", k, v)
        (self.trunk / "_ops" / "daily-page" / ".gitignore").write_text("roughs/\n")
        (self.trunk / "README.md").write_text("# trunk\n")
        g(self.trunk, "add", "-A")
        g(self.trunk, "commit", "-q", "-m", "seed")
        self.branch = "claude/morning"
        self.folder = self.base / "wt-morning"
        g(self.trunk, "worktree", "add", "-q", str(self.folder), "-b", self.branch, "main")

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.base, ignore_errors=True)

    def rough(self, rel, text="play me\n"):
        p = self.folder / deal.ROUGHS / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)

    def held(self):
        return deal.held(self.trunk, str(self.folder), self.branch, deal.unmerged_branches(self.trunk))

    def test_a_folder_with_no_roughs_counts_none(self):
        h = self.held()
        self.assertEqual((h["roughs"], h["unsaved"], h["commits"], h["folder_state"]), (0, 0, 0, "on its branch"))

    def test_roughs_are_counted_and_are_not_unsaved_work(self):
        self.rough("Some Page/which one.html")
        self.rough("Some Page/clips/a clip — one.mp3")
        self.rough("Other Page/draft.md")
        h = self.held()
        self.assertEqual(h["roughs"], 3)
        self.assertEqual(h["unsaved"], 0, "git status does not show ignored files, and the dealer does not call them work")
        self.assertEqual(deal.where_held(h), "nothing", "roughs do not stop a close")

    def test_finders_own_file_is_not_a_rough(self):
        self.rough("Some Page/which one.html")
        self.rough(".DS_Store", "finder\n")
        self.rough("Some Page/.DS_Store", "finder\n")
        self.assertEqual(self.held()["roughs"], 1)

    def test_unsaved_work_is_still_counted_beside_roughs(self):
        self.rough("Some Page/which one.html")
        (self.folder / "notes.md").write_text("not yet committed\n")
        h = self.held()
        self.assertEqual((h["roughs"], h["unsaved"]), (1, 1))

    def test_a_folder_handed_to_another_branch_is_not_read(self):
        self.rough("Some Page/which one.html")
        g(self.folder, "checkout", "-q", "--detach")
        h = self.held()
        self.assertEqual((h["roughs"], h["folder_state"]), (0, "on another branch"))

    def test_a_folder_that_is_gone_counts_none(self):
        h = deal.held(self.trunk, str(self.base / "no such folder"), self.branch, set())
        self.assertEqual((h["roughs"], h["folder_state"]), (0, "gone"))

    def test_the_list_says_roughs_only_where_there_are_some(self):
        rows = [
            {"date": "2026-11-28", "entry": "Some Page", "stopped": "greeted only", "roughs": 3,
             "session": "local_abc", "archived": False},
            {"date": "2026-11-27", "entry": "Other Page", "stopped": "greeted only", "roughs": 0,
             "session": "local_def", "archived": False},
        ]
        lines = deal.undone_lines(rows, every=True)
        self.assertIn("greeted only (3 rough file(s) in its folder) — ", lines[1])
        self.assertNotIn("rough file", lines[2])


class Mornings(unittest.TestCase):
    """The navigator (`--mornings`), born 2026-11-30: every morning and where it stands, from the
    dealer's record and a folder of made-up app session records. No board, no palace."""

    def setUp(self):
        self.env = mock.patch.dict(os.environ, ENV, clear=True)
        self.env.start()
        self.base = Path(tempfile.mkdtemp(prefix="dealtest-")).resolve()
        self.trunk = self.base / "trunk"
        self.trunk.mkdir()
        g(self.trunk, "init", "-q", "-b", "main")
        for k, v in (("user.email", "test@palace"), ("user.name", "Test Palace"), ("commit.gpgsign", "false")):
            g(self.trunk, "config", k, v)
        (self.trunk / "README.md").write_text("# trunk\n")
        g(self.trunk, "add", "-A")
        g(self.trunk, "commit", "-q", "-m", "seed")
        self.sessions = self.base / "sessions"
        self.n = 0

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.base, ignore_errors=True)

    def record(self, title, day, **more):
        self.n += 1
        sid = f"local_{self.n:04d}"
        made = int(deal.datetime.datetime.fromisoformat(day + "T08:00:00").timestamp() * 1000)
        d = self.sessions / "a" / "b"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{sid}.json").write_text(deal.json.dumps(
            {"sessionId": sid, "title": title, "createdAt": made, "scheduledTaskId": "daily-page", **more}))
        return sid

    def rows(self, visits, today="2026-11-30"):
        return deal.mornings(self.trunk, {"visits": visits}, today, None, None, self.sessions)

    @staticmethod
    def dealt(day, entry):
        return {"date": day, "lap": 1, "entry": entry, "event": "dealt"}

    def test_a_morning_reads_by_what_its_run_knows(self):
        waiting = self.record("Daily Page · Today", "2026-11-30", completedTurns=1)
        unopened = self.record("Daily Page · Unopened", "2026-11-29", completedTurns=2)   # a task's return is a turn too
        talked = self.record("Daily Page · Talked", "2026-11-28", completedTurns=2, scheduledRunContinued=True,
                             postTurnSummary={"status_detail": "two drafts ready", "needs_action": "pick one"})
        slept = self.record("Daily Page · Slept", "2026-11-27")
        got = {r["entry"]: r for r in self.rows([self.dealt("2026-11-30", "Today"), self.dealt("2026-11-29", "Unopened"),
                                                 self.dealt("2026-11-28", "Talked"), self.dealt("2026-11-27", "Slept"),
                                                 self.dealt("2026-11-26", "No Session")])}
        self.assertEqual((got["Today"]["standing"], got["Today"]["session"]), ("prepared, waiting for you", waiting))
        self.assertEqual((got["Unopened"]["standing"], got["Unopened"]["session"]), ("prepared, never opened", unopened))
        self.assertEqual((got["Talked"]["standing"], got["Talked"]["needs"], got["Talked"]["session"]),
                         ("talked, no verdict", "pick one", talked))
        self.assertEqual((got["Slept"]["standing"], got["Slept"]["session"]), ("prep did not finish", slept))
        self.assertEqual((got["No Session"]["standing"], got["No Session"]["open"]), ("dealt, no session found", False))
        self.assertTrue(all(got[e]["open"] and not got[e]["done"] for e in ("Today", "Unopened", "Talked", "Slept")))

    def test_a_sat_morning_is_done_and_open_only_until_archived(self):
        self.record("Daily Page · Kept", "2026-11-20", completedTurns=9, scheduledRunContinued=True, isArchived=True)
        self.record("Daily Page · Folded", "2026-11-21", completedTurns=9, scheduledRunContinued=True)
        self.record("Daily Page · Dropped", "2026-11-22", completedTurns=1, isArchived=True)
        got = {r["entry"]: r for r in self.rows([
            self.dealt("2026-11-20", "Kept"), self.dealt("2026-11-21", "Folded"), self.dealt("2026-11-22", "Dropped"),
            {"date": "2026-11-20", "lap": 1, "entry": "Kept", "event": "sat", "verdict": "keep", "made": "a bell"},
            {"date": "2026-11-21", "lap": 1, "entry": "Folded", "event": "sat", "verdict": "fold", "into": "Kept"}])}
        self.assertEqual((got["Kept"]["standing"], got["Kept"]["done"], got["Kept"]["open"], got["Kept"]["made"]),
                         ("sat: keep", True, False, "a bell"))
        self.assertEqual((got["Folded"]["standing"], got["Folded"]["done"], got["Folded"]["open"]),
                         ("sat: fold into Kept", True, True))
        self.assertEqual((got["Dropped"]["standing"], got["Dropped"]["done"], got["Dropped"]["open"]),
                         ("let go by archiving (prepared, never opened)", True, False))

    def test_runs_no_deal_claims_are_listed_too(self):
        first = self.record("Daily Page · Twice", "2026-11-25", completedTurns=1)
        self.record("Daily Page · Twice", "2026-11-25", completedTurns=1)
        untitled = self.record("The Daily Page", "2026-11-12")
        (self.sessions / "a" / "b" / "local_other.json").write_text(deal.json.dumps(
            {"sessionId": "local_other", "title": "Some other work", "createdAt": 0}))
        rows = self.rows([self.dealt("2026-11-25", "Twice")])
        self.assertEqual(len(rows), 3, "the unrelated session is not a morning")
        self.assertEqual(sorted(r["standing"] for r in rows if r["entry"] == "Twice"),
                         ["another run: prepared, never opened", "prepared, never opened"])
        self.assertEqual({r["session"] for r in rows if r["entry"] == "Twice"}, {first, f"local_{2:04d}"})
        stray = next(r for r in rows if r["session"] == untitled)
        self.assertEqual((stray["entry"], stray["standing"], stray["date"]),
                         ("The Daily Page", "prep never reached the deal", "2026-11-12"))

    def test_a_morning_named_by_hand_counts_and_any_turn_is_him_speaking(self):
        d = self.sessions / "a" / "b"
        d.mkdir(parents=True, exist_ok=True)
        (d / "local_hand.json").write_text(deal.json.dumps(
            {"sessionId": "local_hand", "title": "Daily Page · By Hand", "completedTurns": 3,
             "createdAt": int(deal.datetime.datetime.fromisoformat("2026-11-29T09:00:00").timestamp() * 1000)}))
        row = self.rows([self.dealt("2026-11-29", "By Hand")])[0]
        self.assertEqual((row["standing"], row["session"]), ("talked, no verdict", "local_hand"))

    def test_a_morning_let_go_by_name_is_done_whatever_it_left(self):
        # `--let-go` is his word over a morning that may still hold work; `--undone` drops it, so this does too.
        g(self.trunk, "checkout", "-q", "-b", "claude/left")
        (self.trunk / "note.md").write_text("left behind\n")
        g(self.trunk, "add", "note.md")
        g(self.trunk, "commit", "-q", "-m", "sat, close owed")
        g(self.trunk, "checkout", "-q", "main")
        self.record("Daily Page · Left", "2026-11-20", completedTurns=4, scheduledRunContinued=True,
                    branch="claude/left", isArchived=True)
        visits = [self.dealt("2026-11-20", "Left")]
        held = deal.mornings(self.trunk, {"visits": visits}, "2026-11-30", None, None, self.sessions)[0]
        self.assertEqual((held["standing"], held["done"], held["open"]),
                         ("sat, close owed: 1 commit(s) on claude/left not on main", False, True))

        class Board:
            @staticmethod
            def read(keep, _file):
                return [m for m in [{"from": deal.BOARD_FROM, "board": "SYSTEM", "type": "SESSION_CLOSE",
                                     "payload": deal.close_payload("2026-11-20", "Left", "let go")}] if keep(m)]
        gone = deal.mornings(self.trunk, {"visits": visits}, "2026-11-30", Board, None, self.sessions)[0]
        self.assertEqual((gone["standing"], gone["done"], gone["open"]),
                         ("let go, leaving 1 commit(s) on claude/left not on main", True, False))

    def test_an_unnamed_run_on_a_day_whose_deal_has_no_session_is_not_called_undealt(self):
        # The shim lets a declined rename pass, so a run that kept the task's title may still have dealt.
        stray = self.record("The Daily Page", "2026-11-12", completedTurns=1)
        rows = {r["session"]: r for r in self.rows([self.dealt("2026-11-12", "Unnamed")])}
        self.assertEqual(rows[None]["standing"], "dealt, no session found")
        self.assertEqual(rows[stray]["standing"], "never named for its page; this day's deal has no session")

    def test_the_lines_link_each_open_morning_and_count_the_rest(self):
        rows = [
            {"date": "2026-11-30", "entry": "Today", "standing": "prepared, waiting for you", "done": False, "open": True,
             "made": None, "session": "local_a", "archived": False, "roughs": 2, "last": "sheet ready", "needs": None},
            {"date": "2026-11-21", "entry": "Asked", "standing": "talked, no verdict", "done": False, "open": True,
             "made": None, "session": "local_b", "archived": False, "roughs": 0, "last": "drafts ready", "needs": "pick one"},
            {"date": "2026-11-20", "entry": "Kept", "standing": "sat: keep", "done": True, "open": False,
             "made": "a bell", "session": "local_c", "archived": True, "roughs": 0, "last": "closed", "needs": None},
            {"date": "2025-12-31", "entry": "Lost", "standing": "dealt, no session found", "done": False, "open": False,
             "made": None, "session": None, "archived": False, "roughs": 0, "last": None, "needs": None},
        ]
        lines = deal.mornings_lines(rows, every=False, today="2026-11-30")
        self.assertEqual(lines[0], "Daily Page mornings still open: 2, newest first.")
        self.assertEqual(lines[1], "- Nov 30 · [Today](#local_a) — prepared, waiting for you · "
                                   "2 rough file(s) in its folder · its last word: sheet ready")
        self.assertEqual(lines[2], "- Nov 21 · [Asked](#local_b) — talked, no verdict · it asks: pick one")
        self.assertEqual(lines[-1], "Put away: 2, 1 of them sat with a verdict. `deal.py --mornings --all` lists them.")
        every = deal.mornings_lines(rows, every=True, today="2026-11-30")
        self.assertIn("- Nov 20 · [Kept](#local_c) — sat: keep · made: a bell", every)
        self.assertIn("- Dec 31, 2025 · Lost — dealt, no session found", every)
        self.assertEqual(deal.mornings_lines([], every=False, today="2026-11-30"), ["No Daily Page morning is open."])


if __name__ == "__main__":
    unittest.main(verbosity=2)
