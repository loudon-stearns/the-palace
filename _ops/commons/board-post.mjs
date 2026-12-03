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
// proof of where a line came from. On --post the bridge therefore writes its own word,
// `health._orchestrator_metadata.posted_by = {session, tree}`, over anything the caller
// put there. Nothing in the arguments or the JSON can set it:
//   session : first 12 hex of sha256($CLAUDE_CODE_SESSION_ID), the harness session that
//             ran this process; null when there is none (a human at a terminal, a server
//             started outside Claude). Never the raw id — the board is public.
//   tree    : the folder name of the checkout THIS copy of the script sits in, kebab,
//             read from the script's own path (not git, not $COMMONS_AGENT_SLUG).
// --validate-only does not stamp: nothing is written, and the caller's message is
// validated untouched, exactly as before the stamp existed.
import process from 'node:process';
import { createHash } from 'node:crypto';
import { realpathSync } from 'node:fs';
import { basename, dirname, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const PAYLOAD_CAP = 2048; // keep every write inside appendFileSync's atomic (<PIPE_BUF) regime

function arg(name, def = null) {
  const i = process.argv.indexOf(name);
  return i >= 0 && i + 1 < process.argv.length ? process.argv[i + 1] : def;
}
const has = (name) => process.argv.includes(name);

const isPlainObject = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

/**
 * Where this post really comes from: {session, tree}.
 *
 * Cousin of holder() in port-lease.mjs (its {slug, session}: the slug is per checkout,
 * the session tells apart two sessions sharing one). Not imported from there, because
 * a lease note is a local file and this goes on a public board: holder() keeps the raw
 * session id, honours $COMMONS_AGENT_SLUG (caller-settable) and falls back to the
 * hostname. Here the session is hashed, the tree is read from this file's own path
 * (<checkout>/_ops/commons/board-post.mjs) with the slug's kebab-and-32 shape, and a
 * tree that cannot be named is null, never the hostname.
 */
function postedBy(env = process.env) {
  const sid = String(env.CLAUDE_CODE_SESSION_ID || '').trim();
  const session = sid ? createHash('sha256').update(sid).digest('hex').slice(0, 12) : null;
  let tree = null;
  try {
    const here = dirname(realpathSync(fileURLToPath(import.meta.url)));
    tree = basename(resolve(here, '..', '..'))
      .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32) || null;
  } catch { /* tree stays null */ }
  return { session, tree };
}

/**
 * Write the origin stamp onto a message, over any `posted_by` the caller sent. Returns
 * the stamp, or null when there is no `health` object to carry it: that message is left
 * as it came, and the validator rejects it as it always has, so no unstamped line lands.
 * A missing `_orchestrator_metadata` (or one that is not a plain object) becomes
 * {posted_by} alone; the validator reads only `.dispatch_mode` there, and neither shape
 * has one, so no validation outcome moves.
 */
function stamp(msg) {
  if (!isPlainObject(msg) || !isPlainObject(msg.health)) return null;
  const h = msg.health;
  if (!isPlainObject(h._orchestrator_metadata)) h._orchestrator_metadata = {};
  const by = postedBy();
  h._orchestrator_metadata.posted_by = by;
  return by;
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

  // Stamp before validating, so the line that is checked is the line that is stored.
  const posted_by = validateOnly ? null : stamp(msg);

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
  process.stdout.write(JSON.stringify({ ok: true, wrote, path, posted_by }) + '\n');
}

main().catch((e) => {
  process.stderr.write(String((e && e.stack) || e) + '\n');
  process.exit(3);
});
