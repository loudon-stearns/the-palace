#!/usr/bin/env python3
"""Phase 1 gate — the board bridge (Python speaks validated §9).

Proves: owner-tree resolution (multi-worktree spine); a valid message round-trips
through the CANONICAL validator + appender; a §9-invalid message is REJECTED (not
silently written); every posted line carries the origin stamp (posted_by =
{session, tree, via}), which a caller cannot set, whether the core the bridge is handed
has the stamp's home (blackboard/origin.js) or is older and the bridge stamps alone, and
when an older bridge meets this core; and infra failure (bad core) surfaces as an
error, never as silent success. All writes go to a TEMP board — the real persistent board is never
touched. Exit 0 = pass.
"""
import hashlib, json, os, re, shutil, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))   # put _ops on sys.path
from commons import board   # noqa: E402

HERE_CORE = Path(__file__).resolve().parents[1] / "stigmergy" / "core"   # this checkout's own core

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

    # ── the origin stamp: the appender says where a line came from, not the caller ──
    # session_id is a shared slug by canon, so two sessions may sign alike on purpose.
    # health._orchestrator_metadata.posted_by = {session, tree, via} is written at the
    # append, from the process that ran, and nothing a caller passes or writes into the
    # JSON can set it. Its home is the core's blackboard/origin.js; the bridge is handed
    # the OWNER's core, which may be older or newer than this copy of the bridge, so every
    # check below runs against a core that has origin.js (this checkout's own) AND against
    # one that does not (where the bridge stamps with its own copy of the rule).
    checkout = Path(__file__).resolve().parents[2]
    here_tree = re.sub(r"[^a-z0-9]+", "-", checkout.name.lower()).strip("-")[:32]
    in_checkout = (checkout / ".git").exists()        # an exported copy is no checkout: tree is null there
    uuid_a = "11111111-2222-4333-8444-555555555555"
    uuid_b = "aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee"
    saved_env = {k: os.environ.pop(k, None) for k in ("CLAUDE_CODE_SESSION_ID", "COMMONS_AGENT_SLUG")}
    saved_cwd = os.getcwd()
    orig_core_dir, orig_bridge = board.core_dir, board.BRIDGE

    def stamp_of(line):
        return ((line.get("health") or {}).get("_orchestrator_metadata") or {}).get("posted_by")

    def fake_checkout(parent, name):
        """A folder the stamp takes for a palace checkout: `.git` (a file, as in a linked
        worktree) and `_ops/stigmergy`."""
        root = Path(parent) / name
        (root / "_ops" / "stigmergy").mkdir(parents=True)
        (root / ".git").write_text("gitdir: /nowhere/.git/worktrees/x\n")
        return root

    def old_core(parent):
        """A core from before origin.js: the same validator, an appender that writes the
        object as given. What an owner checkout holds until the stamp lands there."""
        core = Path(parent) / "old-core"
        shutil.copytree(HERE_CORE / "schema", core / "schema")
        (core / "blackboard").mkdir()
        (core / "blackboard" / "jsonl.js").write_text(
            "import { mkdirSync, appendFileSync } from 'node:fs';\n"
            "import { dirname, resolve } from 'node:path';\n"
            "export function appendMessage(path, message) {\n"
            "  const abs = resolve(path);\n"
            "  mkdirSync(dirname(abs), { recursive: true });\n"
            "  const line = JSON.stringify(message);\n"
            "  appendFileSync(abs, line + '\\n', 'utf8');\n"
            "  return { wrote: line, path: abs };\n"
            "}\n")
        return core

    def old_bridge(tree):
        """A bridge from before the core stamped (commit b2c4fa52), cut to what matters:
        it writes its own {session, tree} from its own path, calls appendMessage with the
        two arguments it always passed, and reports the stamp IT wrote."""
        f = Path(tree) / "_ops" / "commons" / "board-post.mjs"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(
            "import { createHash } from 'node:crypto';\n"
            "import { basename, dirname, resolve } from 'node:path';\n"
            "import { fileURLToPath, pathToFileURL } from 'node:url';\n"
            "const arg = (n) => process.argv[process.argv.indexOf(n) + 1];\n"
            "const chunks = []; for await (const c of process.stdin) chunks.push(c);\n"
            "const msg = JSON.parse(Buffer.concat(chunks).toString('utf8'));\n"
            "const base = pathToFileURL(arg('--core-dir').replace(/\\/?$/, '/'));\n"
            "const { validateForPosting } = await import(new URL('schema/posting.js', base).href);\n"
            "const { appendMessage } = await import(new URL('blackboard/jsonl.js', base).href);\n"
            "const sid = String(process.env.CLAUDE_CODE_SESSION_ID || '').trim();\n"
            "const posted_by = {\n"
            "  session: sid ? createHash('sha256').update(sid).digest('hex').slice(0, 12) : null,\n"
            "  tree: basename(resolve(dirname(fileURLToPath(import.meta.url)), '..', '..')).toLowerCase(),\n"
            "};\n"
            "msg.health._orchestrator_metadata.posted_by = posted_by;\n"
            "if (!validateForPosting(msg, {}).valid) { console.log(JSON.stringify({ ok: false })); process.exit(0); }\n"
            "const { wrote, path } = appendMessage(arg('--board-path'), msg);\n"
            "console.log(JSON.stringify({ ok: true, wrote, path, posted_by }));\n")
        return f

    def stamp_suite(label, core, td):
        """Every stamp check, with the bridge handed `core`."""
        board.core_dir = lambda: core
        tmp = Path(td) / f"blackboard-{len(checks)}.jsonl"
        os.chdir(checkout)                       # a post run from this checkout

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
        check(f"[{label}] a posted line carries posted_by with exactly session, tree, via ({by_a!r})",
              list(by_a.keys()) == ["session", "tree", "via"])
        check(f"[{label}] posted_by.session is 12 hex: sha256 of the harness id, first 12",
              re.fullmatch(r"[0-9a-f]{12}", by_a.get("session") or "") is not None
              and by_a.get("session") == hashlib.sha256(uuid_a.encode()).hexdigest()[:12])
        if in_checkout:
            check(f"[{label}] posted_by.tree is this checkout's folder name ({here_tree!r})", by_a.get("tree") == here_tree)
        check(f"[{label}] posted_by.via is the entry script's basename", by_a.get("via") == "board-post.mjs")
        check(f"[{label}] the raw session UUID appears nowhere in the stored line", uuid_a not in raw_a)
        check(f"[{label}] post() returns the stamp that was stored", res_a.get("posted_by") == by_a)
        check(f"[{label}] the caller's session_id and from are stored as given",
              line_a.get("session_id") == "concierge" and line_a.get("from") == "Concierge")
        check(f"[{label}] the stamp leaves the rest of the metadata alone",
              line_a["health"]["_orchestrator_metadata"].get("dispatch_mode") == board.STUB_DISPATCH)

        # the case that happened: one hand-passed session_id, two real sessions
        _, line_b, _ = post_as(uuid_b, session_id="concierge", from_="Concierge")
        by_b = stamp_of(line_b) or {}
        check(f"[{label}] same session_id and from, two harness sessions: two different posted_by.session",
              line_a["session_id"] == line_b["session_id"] and line_a["from"] == line_b["from"]
              and by_a.get("session") and by_b.get("session") and by_a["session"] != by_b["session"])

        # a caller cannot write the stamp into the JSON
        forged = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}, session_id="concierge")
        forged["health"]["_orchestrator_metadata"]["posted_by"] = {
            "session": by_a["session"], "tree": "someone-elses-tree", "via": "vite"}
        res_f = board.post(forged, silent=False, board_file=tmp)
        raw_f = tmp.read_text().splitlines()[-1]
        by_f = stamp_of(json.loads(raw_f)) or {}
        check(f"[{label}] a caller-supplied posted_by is overwritten, every part",
              by_f == by_b and res_f.get("posted_by") == by_f
              and "someone-elses-tree" not in raw_f and '"vite"' not in raw_f)

        # $COMMONS_AGENT_SLUG names the agent's namespace; it does not move the tree
        os.environ["COMMONS_AGENT_SLUG"] = "another-agent"
        slugged = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
        board.post(slugged, silent=False, board_file=tmp)
        line_s = json.loads(tmp.read_text().splitlines()[-1])
        check(f"[{label}] $COMMONS_AGENT_SLUG does not change posted_by.tree",
              "another-agent" in line_s["session_id"] and (stamp_of(line_s) or {}).get("tree") == by_a.get("tree"))
        os.environ.pop("COMMONS_AGENT_SLUG", None)

        # no harness session (a human at a terminal): null, and the post still lands
        res_n, line_n, _ = post_as(None)
        by_n = stamp_of(line_n)
        check(f"[{label}] with no CLAUDE_CODE_SESSION_ID the post still succeeds", res_n.get("ok") is True)
        check(f"[{label}] ... and posted_by.session is null, tree and via still named",
              isinstance(by_n, dict) and "session" in by_n and by_n["session"] is None
              and by_n.get("tree") == by_a.get("tree") and by_n.get("via") == "board-post.mjs")

        # tree is the checkout the post ran from: the working directory first, then the
        # checkout this copy of the bridge sits in. Never the core's (it is the owner's).
        with tempfile.TemporaryDirectory() as elsewhere:
            os.chdir(fake_checkout(elsewhere, "agent-wt-0001") / "_ops")
            _, line_w, _ = post_as(uuid_a)
            check(f"[{label}] run from inside another checkout (a worktree), the stamp names that one",
                  (stamp_of(line_w) or {}).get("tree") == "agent-wt-0001")
            os.chdir(elsewhere)
            _, line_o, _ = post_as(uuid_a)
            if in_checkout:
                check(f"[{label}] run from outside any checkout, it names the checkout the bridge sits in",
                      (stamp_of(line_o) or {}).get("tree") == here_tree)
            os.chdir(checkout)

        # a health block with no _orchestrator_metadata: the stamp makes one holding only
        # posted_by, and the validator's answer does not move either way
        os.environ["CLAUDE_CODE_SESSION_ID"] = uuid_a
        path1 = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
        path1["health"] = {"score": "green", "model": "claude-opus-4-8", "context_pct": 0.1,
                           "stop_reason": "end_turn", "iteration": 1, "tokens_this_call": 10}
        board.post(path1, silent=False, board_file=tmp)
        check(f"[{label}] a full health block with no metadata posts, and gains {{posted_by}} alone",
              json.loads(tmp.read_text().splitlines()[-1])["health"]["_orchestrator_metadata"]
              == {"posted_by": by_a})
        bare = board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"})
        bare["health"] = {"score": "green", "model": "claude-opus-4-8"}
        n_before = len(tmp.read_text().splitlines())
        bres = board.post(bare, silent=True, board_file=tmp)
        check(f"[{label}] a stub health block with no metadata is still rejected, with the validator's own errors",
              bres.get("ok") is False and bres.get("errors") == board.validate(bare).get("errors")
              and len(tmp.read_text().splitlines()) == n_before)

        # validate-only is as it was: no stamp in its answer, nothing written
        before = tmp.read_text()
        vonly = board.validate(board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}))
        check(f"[{label}] validate-only answers exactly as before and writes nothing",
              vonly == {"ok": True, "validated": True} and tmp.read_text() == before)
        return by_a

    try:
        with tempfile.TemporaryDirectory() as td:
            check("this checkout's core has origin.js, the stamp's home", (HERE_CORE / "blackboard" / "origin.js").exists())
            core_without = old_core(td)
            check("the stand-in older core has no origin.js", not (core_without / "blackboard" / "origin.js").exists())
            by_new = stamp_suite("core with origin.js", HERE_CORE, td)
            by_old = stamp_suite("core without origin.js", core_without, td)
            check("the bridge stores the same stamp whichever core it is handed", by_new == by_old)

            # the other direction: a bridge from before the core stamped, handed this core.
            # The appender writes the full stamp over the bridge's two-part one.
            wt = fake_checkout(td, "agent-wt-0002")
            board.BRIDGE = old_bridge(wt)
            board.core_dir = lambda: HERE_CORE
            os.chdir(wt)
            os.environ["CLAUDE_CODE_SESSION_ID"] = uuid_a
            tmp = Path(td) / "blackboard-old-bridge.jsonl"
            res_ob = board.post(board.make_message("BROADCAST", "GENERAL", {"kind": "commons_selftest"}),
                                silent=False, board_file=tmp)
            by_ob = stamp_of(json.loads(tmp.read_text().splitlines()[-1]))
            check("an older bridge against this core still posts", res_ob.get("ok") is True)
            check(f"... and the stored line carries the core's full stamp ({by_ob!r})",
                  by_ob == {"session": by_new["session"], "tree": "agent-wt-0002", "via": "board-post.mjs"})
            check("... while the older bridge answers with the two-part stamp it wrote itself",
                  res_ob.get("posted_by") == {"session": by_new["session"], "tree": "agent-wt-0002"})
    finally:
        os.chdir(saved_cwd)
        board.core_dir, board.BRIDGE = orig_core_dir, orig_bridge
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
