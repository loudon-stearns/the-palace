#!/usr/bin/env python3
"""Phase 1 gate — the board bridge (Python speaks validated §9).

Proves: owner-tree resolution (multi-worktree spine); a valid message round-trips
through the CANONICAL validator + appender; a §9-invalid message is REJECTED (not
silently written); every posted line carries the bridge's own origin stamp
(posted_by), which a caller cannot set; and infra failure (bad core) surfaces as an
error, never as silent success. All writes go to a TEMP board — the real persistent board is never
touched. Exit 0 = pass.
"""
import hashlib, json, os, re, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # put _ops on sys.path
from commons import board   # noqa: E402

checks = []


def check(desc, cond):
    checks.append((desc, cond))
    print(("  PASS " if cond else "  FAIL ") + desc)


def main():
    # ── owner-tree resolution (the multi-worktree spine) ──
    root = board.owner_root()
    check(f"owner_root resolves to a real dir ({root.name!r})", root.is_dir())
    check("owner core has the canonical validator", (board.core_dir() / "schema" / "posting.js").exists())
    default_board = board.board_path()
    check("default board is the owner persistent blackboard",
          str(default_board).endswith("_ops/swarm/persistent/blackboard.jsonl"))
    check("owner board lives under owner_root (not this worktree)", str(default_board).startswith(str(root)))

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "blackboard.jsonl"

        # ── valid message round-trips ──
        msg = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest", "headline": "hello"})
        res = board.post(msg, silent=False, board_file=tmp)
        check("valid BROADCAST posts ok", res.get("ok") is True)
        back = board.read(board_file=tmp)
        check("posted message reads back by id", any(m.get("id") == msg["id"] for m in back))

        # ── §9-invalid message is rejected, not written ──
        bad = board.make_message("RESOURCE_REQUEST", "TRICKSTER", {"resource": "x"}, to="TRICKSTER")
        vres = board.validate(bad)
        check("RESOURCE_REQUEST w/o request_id is REJECTED by validator",
              vres.get("ok") is False and any("request_id" in e.get("path", "") for e in vres.get("errors", [])))
        raised = False
        try:
            board.post(bad, silent=False, board_file=tmp)
        except board.ValidationError:
            raised = True
        check("post(silent=False) RAISES on an invalid message", raised)
        check("the invalid message was NOT written (only the 1 good one)", len(board.read(board_file=tmp)) == 1)

        # ── a valid RESOURCE_REQUEST WITH request_id passes ──
        good_rr = board.make_message("RESOURCE_REQUEST", "TRICKSTER", {"resource": "gpu_account"},
                                     to="TRICKSTER", request_id="req-selftest-1")
        check("RESOURCE_REQUEST with request_id validates", board.validate(good_rr).get("ok") is True)

        # ── payload cap keeps writes atomic ──
        big = board.make_message("BROADCAST", "GENERAL", {"blob": "x" * 3000})
        bigres = board.validate(big)
        check("oversized payload is rejected by the atomic-append cap",
              bigres.get("ok") is False and any("payload" in e.get("path", "") for e in bigres.get("errors", [])))

    # ── health.model says who wrote the line (SCHEMA §9: never a tool name) ──
    saved = os.environ.pop("COMMONS_MODEL", None)
    try:
        human = board.make_message("BROADCAST", "WEAVE", {"kind": "weave_flag"}, from_="TRICKSTER")
        check("a TRICKSTER line carries loudon-trickster", human["health"]["model"] == "loudon-trickster")
        check("the human line validates", board.validate(human).get("ok") is True)
        agent = board.make_message("BROADCAST", "WEAVE", {"kind": "weave_flag"}, from_="Deposit Ceremony")
        check(f"an agent line names a Claude model ({agent['health']['model']!r})",
              agent["health"]["model"].startswith("claude-") and agent["health"]["model"] != board.STUB_DISPATCH)
        check("the agent line validates", board.validate(agent).get("ok") is True)
        os.environ["COMMONS_MODEL"] = "claude-sonnet-5-5"
        check("$COMMONS_MODEL names an agent's model",
              board.make_message("BROADCAST", "GENERAL", {}, from_="Weave Executor")["health"]["model"] == "claude-sonnet-5-5")
        check("$COMMONS_MODEL never relabels a TRICKSTER line",
              board.make_message("BROADCAST", "WEAVE", {}, from_="TRICKSTER")["health"]["model"] == "loudon-trickster")
        check("an explicit model wins",
              board.make_message("BROADCAST", "GENERAL", {}, model="claude-haiku-5-5")["health"]["model"] == "claude-haiku-5-5")
        check("no line stamps the tool name as its model",
              all(board.make_message("BROADCAST", "GENERAL", {}, from_=f)["health"]["model"] != "claude-code"
                  for f in ("TRICKSTER", "RunPod GPU Backend")))
    finally:
        os.environ.pop("COMMONS_MODEL", None)
        if saved is not None:
            os.environ["COMMONS_MODEL"] = saved

    # ── the origin stamp: the bridge says where a line came from, not the caller ──
    # session_id is a shared slug by canon, so two sessions may sign alike on purpose.
    # health._orchestrator_metadata.posted_by is the bridge's own word, and nothing a
    # caller passes or writes into the JSON can set it.
    here_tree = re.sub(r"[^a-z0-9]+", "-", Path(__file__).resolve().parents[2].name.lower()).strip("-")[:32]
    uuid_a = "11111111-2222-4333-8444-555555555555"
    uuid_b = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
    saved_env = {k: os.environ.pop(k, None) for k in ("CLAUDE_CODE_SESSION_ID", "COMMONS_AGENT_SLUG")}

    def stamp_of(line):
        return ((line.get("health") or {}).get("_orchestrator_metadata") or {}).get("posted_by")

    try:
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / "blackboard.jsonl"

            def post_as(uuid, **kw):
                """Post one line under a given harness session; return (result, stored line, raw text)."""
                if uuid is None:
                    os.environ.pop("CLAUDE_CODE_SESSION_ID", None)
                else:
                    os.environ["CLAUDE_CODE_SESSION_ID"] = uuid
                m = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}, **kw)
                r = board.post(m, silent=False, board_file=tmp)
                raw = tmp.read_text().splitlines()[-1]
                return r, json.loads(raw), raw

            res_a, line_a, raw_a = post_as(uuid_a, session_id="concierge", from_="Concierge")
            by_a = stamp_of(line_a) or {}
            check(f"a posted line carries posted_by.session as 12 hex ({by_a.get('session')!r})",
                  re.fullmatch(r"[0-9a-f]{12}", by_a.get("session") or "") is not None)
            check("the session token is sha256 of the harness id, first 12",
                  by_a.get("session") == hashlib.sha256(uuid_a.encode()).hexdigest()[:12])
            check(f"posted_by.tree is this checkout's folder name ({here_tree!r})", by_a.get("tree") == here_tree)
            check("the raw session UUID appears nowhere in the stored line", uuid_a not in raw_a)
            check("post() returns the stamp that was written", res_a.get("posted_by") == by_a)
            check("the caller's session_id and from are stored as given",
                  line_a.get("session_id") == "concierge" and line_a.get("from") == "Concierge")
            check("the stamp leaves the rest of the metadata alone",
                  line_a["health"]["_orchestrator_metadata"].get("dispatch_mode") == board.STUB_DISPATCH)

            # the case that happened: one hand-passed session_id, two real sessions
            _, line_b, _ = post_as(uuid_b, session_id="concierge", from_="Concierge")
            by_b = stamp_of(line_b) or {}
            check("same session_id and from, two harness sessions: two different posted_by.session",
                  line_a["session_id"] == line_b["session_id"] and line_a["from"] == line_b["from"]
                  and by_a.get("session") and by_b.get("session") and by_a["session"] != by_b["session"])

            # a caller cannot write the stamp into the JSON
            forged = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}, session_id="concierge")
            forged["health"]["_orchestrator_metadata"]["posted_by"] = {"session": by_a["session"], "tree": "someone-elses-tree"}
            res_f = board.post(forged, silent=False, board_file=tmp)
            by_f = stamp_of(json.loads(tmp.read_text().splitlines()[-1])) or {}
            check("a caller-supplied posted_by.session is overwritten",
                  by_f.get("session") == by_b["session"] and by_f.get("session") != by_a["session"])
            check("a caller-supplied posted_by.tree is overwritten",
                  by_f.get("tree") == here_tree and res_f.get("posted_by") == by_f)

            # $COMMONS_AGENT_SLUG names the agent's namespace; it does not move the tree
            os.environ["COMMONS_AGENT_SLUG"] = "another-agent"
            slugged = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
            board.post(slugged, silent=False, board_file=tmp)
            line_s = json.loads(tmp.read_text().splitlines()[-1])
            check("$COMMONS_AGENT_SLUG does not change posted_by.tree",
                  "another-agent" in line_s["session_id"] and (stamp_of(line_s) or {}).get("tree") == here_tree)
            os.environ.pop("COMMONS_AGENT_SLUG", None)

            # no harness session (a human at a terminal): null, and the post still lands
            res_n, line_n, _ = post_as(None)
            by_n = stamp_of(line_n)
            check("with no CLAUDE_CODE_SESSION_ID the post still succeeds", res_n.get("ok") is True)
            check("... and posted_by.session is null, tree still named",
                  isinstance(by_n, dict) and "session" in by_n and by_n["session"] is None and by_n.get("tree") == here_tree)

            # a health block with no _orchestrator_metadata: the stamp makes one holding only
            # posted_by, and the validator's answer does not move either way
            os.environ["CLAUDE_CODE_SESSION_ID"] = uuid_a
            path1 = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
            path1["health"] = {"score": "green", "model": "claude-opus-4-8", "context_pct": 0.1,
                               "stop_reason": "end_turn", "iteration": 1, "tokens_this_call": 10}
            board.post(path1, silent=False, board_file=tmp)
            check("a full health block with no metadata posts, and gains {posted_by} alone",
                  json.loads(tmp.read_text().splitlines()[-1])["health"]["_orchestrator_metadata"]
                  == {"posted_by": by_a})
            bare = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
            bare["health"] = {"score": "green", "model": "claude-opus-4-8"}
            n_before = len(tmp.read_text().splitlines())
            bres = board.post(bare, silent=True, board_file=tmp)
            check("a stub health block with no metadata is still rejected, with the validator's own errors",
                  bres.get("ok") is False and bres.get("errors") == board.validate(bare).get("errors")
                  and len(tmp.read_text().splitlines()) == n_before)

            # validate-only is as it was: no stamp in its answer, nothing written
            os.environ["CLAUDE_CODE_SESSION_ID"] = uuid_a
            before = tmp.read_text()
            vonly = board.validate(board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}))
            check("validate-only answers exactly as before and writes nothing",
                  vonly == {"ok": True, "validated": True} and tmp.read_text() == before)
    finally:
        for k, v in saved_env.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v

    # ── infra failure surfaces, never silent success ──
    orig = board.core_dir
    board.core_dir = lambda: Path("/nonexistent/commons/core")
    try:
        raised = False
        try:
            board.post(board.make_message("BROADCAST", "GENERAL", {"k": 1}), silent=False, board_file=Path("/tmp/never.jsonl"))
        except board.BridgeError:
            raised = True
        check("infra failure (bad core) RAISES under silent=False", raised)
        sres = board.post(board.make_message("BROADCAST", "GENERAL", {"k": 1}), silent=True, board_file=Path("/tmp/never.jsonl"))
        check("infra failure is swallowed under silent=True (best-effort)", sres.get("ok") is False)
    finally:
        board.core_dir = orig

    ok = all(c for _, c in checks)
    print(f"\n{'ALL PASS' if ok else 'FAILURES PRESENT'} — {sum(c for _, c in checks)}/{len(checks)} checks")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
