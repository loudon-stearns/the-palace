// origin.js — the origin stamp: where a board line really came from.
//
// A §2.2 message names itself: `session_id` and `from` are the caller's words, and by
// canon `session_id` is an agent's shared slug, reused across sessions on purpose. So
// neither is proof of where a line came from, and no rule here refuses either. What the
// two appenders (jsonl.js `appendMessage`, append-async.js `appendJsonLine`) do, on every
// message that has a plain-object `health`, is write their own word beside the caller's:
//
//   health._orchestrator_metadata.posted_by = { session, tree, via }
//
// over anything already there. It is read from the process doing the append, never from
// the message, never from an argument: the appenders take no option that can set it.
//
//   session : first 12 hex of sha256($CLAUDE_CODE_SESSION_ID), the harness session whose
//             environment this process carries; null when there is none (a human at a
//             terminal, a server started outside Claude). Never the raw id, and no other
//             environment value: the board is public.
//   tree    : the folder name, kebab, of the palace checkout the post ran from. See
//             `originTree` for how it is found and why in that order.
//   via     : the kind of writer: the basename of the process's entry script (`vite`,
//             `cli.js`, `board-post.mjs`), cut to [A-Za-z0-9._-] and 40 characters; null
//             when there is no entry script (`node -e`, a script on stdin, a REPL). A
//             dev server started from a Claude session keeps that session's id in its
//             environment for as long as it runs, so `session` alone would tie every
//             answer given through the app to a session that only started the server;
//             `via` says the line came through the server, not from that session's hand.
//
// What the stamp is not: a signature. Anything that runs code on this machine can set
// its own environment, change directory, or append to the file without calling core at
// all. The stamp records what the process was; it stops no one. It is for the ordinary
// case, where two sessions sign alike and a reader needs to tell them apart.
//
// The single home for this logic. `_ops/commons/board-post.mjs` uses it when the core it
// is handed has it, and keeps a small copy only for an owner core older than this file.

import process from 'node:process';
import { createHash } from 'node:crypto';
import { existsSync, realpathSync, statSync } from 'node:fs';
import { basename, dirname, isAbsolute, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const SESSION_HEX = 12;
const TREE_MAX = 32;
const VIA_MAX = 40;

const isPlainObject = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

/**
 * The harness session, as a token safe for a public board: sha256, first 12 hex.
 * null when the environment names no session.
 *
 * @param {object} [env]
 * @returns {string|null}
 */
export function sessionToken(env = process.env) {
  const sid = String((env && env.CLAUDE_CODE_SESSION_ID) || '').trim();
  return sid ? createHash('sha256').update(sid).digest('hex').slice(0, SESSION_HEX) : null;
}

/**
 * The absolute path of the script node was started on, or null when there is none.
 *
 * `process.argv[1]` is the entry script only when node was given one. Under `-e` / `-p`
 * it is the first *argument* (`node -e '…' foo` puts "foo" there), and for a script on
 * stdin it is "-" or absent. So: an eval flag means no entry script, and anything node
 * did not resolve to an absolute path is not one either.
 *
 * @param {{argv?: string[], execArgv?: string[]}} [proc]
 * @returns {string|null}
 */
export function entryScript(proc = process) {
  const a1 = proc && proc.argv ? proc.argv[1] : null;
  if (typeof a1 !== 'string' || !isAbsolute(a1)) return null;
  const evalFlag = (f) => /^(-e|-p|-pe|-ep|--eval|--print)(=.*)?$/.test(String(f));
  if (Array.isArray(proc.execArgv) && proc.execArgv.some(evalFlag)) return null;
  return a1;
}

/**
 * `via`: the entry script's basename, restricted to [A-Za-z0-9._-] and 40 characters.
 * Basename only: no directory, no argument. null when there is no entry script.
 *
 * @param {string|null} entry — an absolute script path, as entryScript() returns
 * @returns {string|null}
 */
export function viaName(entry) {
  if (typeof entry !== 'string' || entry === '') return null;
  const name = basename(entry).replace(/[^A-Za-z0-9._-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, VIA_MAX);
  return name || null;
}

function isDir(p) {
  try { return statSync(p).isDirectory(); } catch { return false; }
}

/**
 * The palace checkout a path sits in: the nearest ancestor (or the path itself) that
 * holds both `.git` (a directory in the main checkout, a file in a linked worktree) and
 * `_ops/stigmergy`. The second test is what skips a repository that merely sits inside
 * a checkout (`_tools/ComfyUI` has its own `.git`) or beside it. null when there is none.
 *
 * @param {string|null} path
 * @returns {string|null} absolute path of the checkout root
 */
export function checkoutRootOf(path) {
  if (typeof path !== 'string' || path === '') return null;
  try {
    let dir = resolve(path);
    for (;;) {
      if (existsSync(join(dir, '.git')) && isDir(join(dir, '_ops', 'stigmergy'))) return dir;
      const up = dirname(dir);
      if (up === dir) return null;
      dir = up;
    }
  } catch { return null; }
}

/** A checkout root as the stamp names it: folder name, lower-case kebab, at most 32. */
export function treeSlug(root) {
  if (typeof root !== 'string' || root === '') return null;
  return basename(root).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, TREE_MAX) || null;
}

/**
 * `tree`: the checkout the post really ran from. First of these that names a palace
 * checkout:
 *
 *   1. the process's working directory;
 *   2. the entry script's location (as given, then with symlinks resolved);
 *   3. this file's own location, i.e. the checkout whose core is doing the append.
 *
 * Why the working directory first. It is the one signal that follows the session doing
 * the work rather than the code it happened to load, and those differ here all the time:
 *   - A worktree made the standard way has its `node_modules` linked to the owner's, so
 *     `@stigmergy/core` there IS the owner's core, and vitest and the dev server start
 *     from a script inside the owner's `node_modules`. Rules 2 and 3 would both name the
 *     owner checkout for a server or a test run that belongs to the worktree.
 *   - The palace's own tools run the OWNER's copy of a script from inside a worktree on
 *     purpose (baton-executor.mjs runs the owner's board-post.mjs; palace-commit.mjs is
 *     documented as taking "the worktree as its checkout from where it is run"). The
 *     entry script is then the owner's; only the working directory still says worktree.
 *   - The harness puts every agent's shell in its own checkout between commands.
 * Why the entry script second: a tool started by absolute path from outside any checkout
 * (a cron line, a Python tool whose cwd is elsewhere) still sits in one. Why this file
 * last: a throwaway script in a scratch folder, run from outside any checkout, has
 * neither, and the checkout whose code it imported is the last true thing left to say.
 * That last rung is weak for the reason given above, which is why it is last.
 *
 * None of the three is the message, a command-line argument, or $COMMONS_AGENT_SLUG.
 * A working directory can be changed by the caller, like everything else about a
 * process; see the header on what the stamp is not.
 *
 * @param {{cwd?: string|null, entry?: string|null, coreFile?: string|null}} where
 * @returns {string|null}
 */
export function originTree({ cwd = null, entry = null, coreFile = null } = {}) {
  let entryReal = null;
  if (entry) { try { entryReal = realpathSync(entry); } catch { /* not on disk */ } }
  for (const candidate of [cwd, entry, entryReal, coreFile]) {
    const root = checkoutRootOf(candidate);
    if (root) return treeSlug(root);
  }
  return null;
}

function safely(fn) {
  try { return fn(); } catch { return null; }
}

/**
 * Build the stamp for the running process. Each part fails to null on its own, so a
 * stamp is always returned and an append never fails because of it.
 *
 * `ctx` exists for tests (and for the bridge's own unit of the same rule): any of
 * `env`, `argv`, `execArgv`, `cwd`, `coreFile` replaces what would be read from the
 * process. The appenders never pass one.
 *
 * @param {object} [ctx]
 * @returns {{session: string|null, tree: string|null, via: string|null}}
 */
export function originStamp(ctx = {}) {
  const c = isPlainObject(ctx) ? ctx : {};
  const env = 'env' in c ? c.env : process.env;
  const proc = {
    argv: 'argv' in c ? c.argv : process.argv,
    execArgv: 'execArgv' in c ? c.execArgv : process.execArgv,
  };
  const entry = safely(() => entryScript(proc));
  const cwd = 'cwd' in c ? c.cwd : safely(() => process.cwd());
  const coreFile = 'coreFile' in c ? c.coreFile : safely(() => fileURLToPath(import.meta.url));
  return {
    session: safely(() => sessionToken(env)),
    tree: safely(() => originTree({ cwd, entry, coreFile })),
    via: safely(() => viaName(entry)),
  };
}

/**
 * Return `message` carrying the origin stamp, over any `posted_by` it came with.
 *
 * A board message is, here, anything with a plain-object `health`. Anything else (a
 * verdict record, a history event, a string) is returned as it came, the same object.
 *
 * The caller's object is never changed: the result is a copy along the one path that
 * differs (message → health → _orchestrator_metadata), sharing everything else. Callers
 * reuse a single `health` across the messages of a cycle, hold constants, and hand the
 * same object on after the append; writing into it would reach all of those, and would
 * throw on a frozen one. What was stored is what the appender returns.
 *
 * A missing `_orchestrator_metadata`, or one that is not a plain object, becomes
 * `{posted_by}` alone. The validator reads only `.dispatch_mode` there and neither shape
 * has one, so no validation outcome moves.
 *
 * @param {*} message
 * @param {object} [ctx] — see originStamp; tests only
 * @returns {*}
 */
export function stampOrigin(message, ctx) {
  if (!isPlainObject(message) || !isPlainObject(message.health)) return message;
  const meta = message.health._orchestrator_metadata;
  return {
    ...message,
    health: {
      ...message.health,
      _orchestrator_metadata: { ...(isPlainObject(meta) ? meta : {}), posted_by: originStamp(ctx) },
    },
  };
}

/** The stamp a stored message carries, or null. A reader's convenience; trusts nothing. */
export function postedByOf(message) {
  const by = isPlainObject(message) && isPlainObject(message.health)
    && isPlainObject(message.health._orchestrator_metadata)
    ? message.health._orchestrator_metadata.posted_by : null;
  return isPlainObject(by) ? by : null;
}
