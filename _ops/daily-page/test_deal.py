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


if __name__ == "__main__":
    unittest.main(verbosity=2)
