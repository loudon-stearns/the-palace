// Commons board bridge — validate (and optionally append) a §9 message through
// the CANONICAL STIGMERGY validator + appender, single-sourced to the OWNER tree.
//
// This is the node half of "Python speaks validated §9". Python (board.py) resolves
// the owner tree (via git --git-common-dir) and hands us the core dir + board path,
// so a run from any worktree validates against the ONE owner-tree validator and
// appends to the ONE owner-tree board — never a per-branch copy.
//
// Contract:
//   stdin      : the message as JSON.
//   args       : --core-dir <owner>/_ops/stigmergy/core   (required)
//                --board-path <owner>/.../blackboard.jsonl (required unless --validate-only)
//                --validate-only | --post   (default --post)
//   stdout     : exactly one JSON line — {ok:true,wrote,path,posted_by} | {ok:true,validated:true}
//                | {ok:false,errors:[...]}
//   exit code  : 0 on any *validation outcome* (valid or invalid);
//                non-zero ONLY on infra failure (bad args, import failure, unreadable
//                stdin) so the caller can tell "invalid message" from "node/infra broken".
//
// Origin stamp (2026-12-03). `session_id` and `from` are the caller's words: by canon
// session_id is an agent's shared slug, reused across sessions on purpose, so it is never
// proof of where a line came from. Every line posted here is therefore stored with
// `health._orchestrator_metadata.posted_by = {session, tree, via}`, written over anything
// the caller put there. Nothing in the arguments or the JSON can set it:
//   session : first 12 hex of sha256($CLAUDE_CODE_SESSION_ID), the harness session that
//             ran this process; null when there is none (a human at a terminal, a server
//             started outside Claude). Never the raw id — the board is public.
//   tree    : the folder name, kebab, of the palace checkout the post ran from: the
//             working directory's checkout, else the one this script sits in. Found by
//             looking up the folders for one holding `.git` and `_ops/stigmergy`; no git
//             command is run and $COMMONS_AGENT_SLUG is not read. So a post made from a
//             worktree names the worktree even when the copy of this script that ran is
//             the owner's (baton-executor.mjs runs the owner's copy from wherever it is
//             called), and null when neither place is a checkout.
//   via     : the kind of writer, as the entry script's basename: here, `board-post.mjs`.
//
// The stamp's one home is the core's blackboard/origin.js, and since that file exists the
// core's appenders write it on every board line whoever calls them. The bridge takes the
// core it is handed (--core-dir, the OWNER's), which may be older or newer than this copy:
//   - a core that has origin.js: the bridge stamps with the core's own function before
//     validating, so the line that is checked is the line that is stored; the appender
//     then writes the same stamp again.
//   - an older core without it: the bridge stamps with ownStamp() below, the same shape
//     by the same rule, and that core's appender stores the line as given.
// Either way `posted_by` in the answer is read back from the line that was written.
// (A copy of this bridge from before the core stamped still works against a newer core:
// it writes its own {session, tree}, and the appender writes {session, tree, via} over it.
// Its answer then reports the stamp it wrote, not the one stored.)
// --validate-only does not stamp: nothing is written, and the caller's message is
// validated untouched, exactly as before the stamp existed.
import process from 'node:process';
import { createHash } from 'node:crypto';
import { existsSync, realpathSync, statSync } from 'node:fs';
import { basename, dirname, isAbsolute, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const PAYLOAD_CAP = 2048; // keep every write inside appendFileSync's atomic (<PIPE_BUF) regime

function arg(name, def = null) {
  const i = process.argv.indexOf(name);
  return i >= 0 && i + 1 < process.argv.length ? process.argv[i + 1] : def;
}
const has = (name) => process.argv.includes(name);

const isPlainObject = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

/**
 * The bridge's own copy of the origin stamp: {session, tree, via}, written onto `msg`
 * over any `posted_by` the caller sent. Used ONLY when the core this run was handed has
 * no blackboard/origin.js (an owner core older than this copy of the bridge); origin.js
 * is the home of the rule and says why each part is found the way it is. Keep the two
 * in step: same shape, same order for `tree` (working directory's checkout first, then
 * the script's own), same limits.
 *
 * Cousin of holder() in port-lease.mjs (its {slug, session}). Not imported from there,
 * because a lease note is a local file and this goes on a public board: holder() keeps
 * the raw session id, honours $COMMONS_AGENT_SLUG (caller-settable) and falls back to
 * the hostname. Here the session is hashed and a tree that cannot be named is null.
 *
 * A message with no `health` object is returned as it came: the validator rejects it as
 * it always has, so no unstamped line lands. A missing `_orchestrator_metadata` (or one
 * that is not a plain object) becomes {posted_by} alone; the validator reads only
 * `.dispatch_mode` there, and neither shape has one, so no validation outcome moves.
 */
function ownStamp(msg, env = process.env) {
  if (!isPlainObject(msg) || !isPlainObject(msg.health)) return msg;
  const sid = String(env.CLAUDE_CODE_SESSION_ID || '').trim();
  const session = sid ? createHash('sha256').update(sid).digest('hex').slice(0, 12) : null;

  // A palace checkout root holds `.git` (dir, or a file in a linked worktree) and `_ops/stigmergy`.
  const isDir = (p) => { try { return statSync(p).isDirectory(); } catch { return false; } };
  const rootOf = (start) => {
    try {
      for (let dir = resolve(start()); ; dir = dirname(dir)) {
        if (existsSync(join(dir, '.git')) && isDir(join(dir, '_ops', 'stigmergy'))) return dir;
        if (dirname(dir) === dir) return null;
      }
    } catch { return null; }   // a working directory that is gone, a path that will not resolve
  };
  const root = rootOf(() => process.cwd()) || rootOf(() => realpathSync(fileURLToPath(import.meta.url)));
  const tree = root
    ? basename(root).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32) || null
    : null;

  // This file only ever runs as node's entry script, so argv[1] is it (origin.js also
  // rules out `node -e`, where argv[1] is an argument; that cannot happen here).
  const entry = process.argv[1];
  const via = typeof entry === 'string' && isAbsolute(entry)
    ? basename(entry).replace(/[^A-Za-z0-9._-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || null
    : null;

  const h = msg.health;
  if (!isPlainObject(h._orchestrator_metadata)) h._orchestrator_metadata = {};
  h._orchestrator_metadata.posted_by = { session, tree, via };
  return msg;
}

/** The stamp on a stored line, read back from the text the appender says it wrote. */
function storedStamp(wrote) {
  try {
    const meta = JSON.parse(wrote).health._orchestrator_metadata;
    return isPlainObject(meta) && isPlainObject(meta.posted_by) ? meta.posted_by : null;
  } catch { return null; }
}

async function main() {
  const coreDir = arg('--core-dir');
  const boardPath = arg('--board-path');
  const validateOnly = has('--validate-only');
  if (!coreDir) throw new Error('missing --core-dir');
  if (!validateOnly && !boardPath) throw new Error('missing --board-path (required unless --validate-only)');

  const chunks = [];
  for await (const c of process.stdin) chunks.push(c);
  let msg;
  try {
    msg = JSON.parse(Buffer.concat(chunks).toString('utf8'));
  } catch (e) {
    throw new Error('stdin is not valid JSON: ' + e.message);
  }

  // Payload-size guard (a real improvement over the old hand-rolled lease's unbounded append).
  const payloadLen = Buffer.byteLength(JSON.stringify(msg.payload ?? {}));
  if (payloadLen > PAYLOAD_CAP) {
    process.stdout.write(JSON.stringify({
      ok: false,
      errors: [{ path: 'payload', message: `payload ${payloadLen}B exceeds ${PAYLOAD_CAP}B Commons cap (keep board writes atomic)` }],
    }) + '\n');
    return;
  }

  const base = pathToFileURL(coreDir.replace(/\/?$/, '/'));
  const { validateForPosting } = await import(new URL('schema/posting.js', base).href);
  const { appendMessage } = await import(new URL('blackboard/jsonl.js', base).href);

  // The stamp's home is the core's origin.js; an owner core older than it has none, and
  // then the bridge's own copy stamps instead (see the header).
  let stampOrigin = null;
  try {
    ({ stampOrigin } = await import(new URL('blackboard/origin.js', base).href));
  } catch { /* an older core: no origin.js */ }
  if (typeof stampOrigin !== 'function') stampOrigin = ownStamp;

  // Stamp before validating, so the line that is checked is the line that is stored.
  if (!validateOnly) msg = stampOrigin(msg);

  const result = validateForPosting(msg, {});
  if (!result.valid) {
    process.stdout.write(JSON.stringify({ ok: false, errors: result.errors }) + '\n');
    return;
  }
  if (validateOnly) {
    process.stdout.write(JSON.stringify({ ok: true, validated: true }) + '\n');
    return;
  }
  const { wrote, path } = appendMessage(boardPath, msg);
  process.stdout.write(JSON.stringify({ ok: true, wrote, path, posted_by: storedStamp(wrote) }) + '\n');
}

main().catch((e) => {
  process.stderr.write(String((e && e.stack) || e) + '\n');
  process.exit(3);
});
