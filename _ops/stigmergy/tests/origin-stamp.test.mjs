// origin-stamp.test.mjs — the origin stamp, across real processes.
//
// On 2026-12-03 an agent of one session posted a RETRACT carrying another session's
// `session_id`, through a throwaway script that imported handoff-model.mjs, and nothing
// on the line said where it really came from. `session_id` is a shared slug by canon, so
// no rule refuses it; instead core's two appenders now write
// `health._orchestrator_metadata.posted_by = {session, tree, via}` on every board line,
// from the process doing the append (core/blackboard/origin.js).
//
// The rule's unit tests are in orchestrator/tests/unit/origin.test.js. These run the
// writers as they are really run: a script outside any checkout, the commons bridge
// from a worktree against the owner's core, the owner's copy of the bridge called from
// a worktree (baton-executor's way), the orchestrator CLI, `node -e`. Every write goes
// to a temp board. "Checkouts" other than this one are temp folders holding `.git` and
// `_ops/stigmergy`, which is all the rule looks for.
//
// Run:  node --test _ops/stigmergy/tests/*.test.mjs

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync, cpSync, realpathSync, existsSync } from 'node:fs';
import { basename, dirname, join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const CHECKOUT = resolve(HERE, '../../..');                       // this checkout
const CORE = join(CHECKOUT, '_ops/stigmergy/core');
const BRIDGE = join(CHECKOUT, '_ops/commons/board-post.mjs');
const HANDOFF_MODEL = join(CHECKOUT, '_ops/stigmergy/handoff-model.mjs');
const CLI = join(CHECKOUT, '_ops/stigmergy/orchestrator/src/cli.js');

const kebab = (name) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32);
const sha12 = (s) => createHash('sha256').update(s).digest('hex').slice(0, 12);
const THIS_TREE = kebab(basename(CHECKOUT));
// Outside a git checkout (an exported copy) no folder is a checkout and `tree` is null.
const IN_CHECKOUT = existsSync(join(CHECKOUT, '.git'));

const UUID_A = '11111111-2222-4333-8444-555555555555';
const UUID_B = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';

/** The caller's environment under one harness session (or none), nothing else changed. */
function envAs(uuid) {
  const env = { ...process.env };
  delete env.CLAUDE_CODE_SESSION_ID;
  delete env.COMMONS_AGENT_SLUG;
  if (uuid) env.CLAUDE_CODE_SESSION_ID = uuid;
  return env;
}

/** A hand-signed line: the session_id and from are chosen, and it claims a stamp of its own. */
function forgedMessage(id, extra = {}) {
  return {
    schema_version: '1.0',
    id,
    ts: '2026-12-03T19:00:00Z',
    session_id: 'concierge',
    from: 'Concierge',
    to: '*',
    type: 'BROADCAST',
    board: 'GENERAL',
    health: {
      score: 'green',
      model: 'claude-opus-4-8',
      _orchestrator_metadata: {
        dispatch_mode: 'hand-authored',
        note: 'origin-stamp test',
        posted_by: { session: 'f0f0f0f0f0f0', tree: 'someone-elses-tree', via: 'vite' },
      },
    },
    payload: { kind: 'selftest' },
    ...extra,
  };
}

const stampOf = (line) => line?.health?._orchestrator_metadata?.posted_by;
const linesOf = (board) => readFileSync(board, 'utf8').split('\n').filter(Boolean);
const lastOf = (board) => JSON.parse(linesOf(board).pop());

/** A temp workspace: `scratch/` is outside any checkout; fakeCheckout() makes one. */
function workspace() {
  const root = realpathSync(mkdtempSync(join(tmpdir(), 'origin-stamp-')));
  const scratch = join(root, 'scratch');
  mkdirSync(scratch);
  return {
    root,
    scratch,
    board: join(root, 'board.jsonl'),
    fakeCheckout(name) {
      const dir = join(root, name);
      mkdirSync(join(dir, '_ops', 'stigmergy'), { recursive: true });
      writeFileSync(join(dir, '.git'), 'gitdir: /nowhere/.git/worktrees/x\n');   // a linked worktree's `.git` is a file
      return dir;
    },
    done() { rmSync(root, { recursive: true, force: true }); },
  };
}

/** Post through the commons bridge as board.py and baton-executor.mjs do: JSON on stdin. */
function bridgePost(bridge, coreDir, board, msg, { cwd, uuid }) {
  const out = execFileSync('node', [bridge, '--core-dir', coreDir, '--board-path', board, '--post'],
    { input: JSON.stringify(msg), encoding: 'utf8', cwd, env: envAs(uuid) });
  return JSON.parse(out.trim().split('\n').pop());
}

/** A throwaway script, as an agent writes one: it imports this checkout's handoff-model and posts. */
function writeThrowaway(dir, name = 'post-flag.mjs') {
  const file = join(dir, name);
  writeFileSync(file,
    `import { postMessage } from ${JSON.stringify(pathToFileURL(HANDOFF_MODEL).href)};\n`
    + `const [board, json] = process.argv.slice(2);\n`
    + `postMessage(board, JSON.parse(json));\n`);
  return file;
}

// A core from before origin.js: the same validator, and an appender that writes the
// object as given. (What an owner checkout holds until this change lands there.)
function oldCore(dir) {
  cpSync(join(CORE, 'schema'), join(dir, 'schema'), { recursive: true });
  mkdirSync(join(dir, 'blackboard'), { recursive: true });
  writeFileSync(join(dir, 'blackboard', 'jsonl.js'),
    `import { mkdirSync, appendFileSync } from 'node:fs';\n`
    + `import { dirname, resolve } from 'node:path';\n`
    + `export function appendMessage(path, message) {\n`
    + `  const abs = resolve(path);\n`
    + `  mkdirSync(dirname(abs), { recursive: true });\n`
    + `  const line = JSON.stringify(message);\n`
    + `  appendFileSync(abs, line + '\\n', 'utf8');\n`
    + `  return { wrote: line, path: abs };\n`
    + `}\n`);
  return dir;
}

// A bridge from before the core stamped (commit 562ff2d2), cut to what matters here:
// it writes its own {session, tree} from its own path, then calls appendMessage with
// the two arguments it has always passed, and reports the stamp IT wrote.
function oldBridge(file) {
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file,
    `import { createHash } from 'node:crypto';\n`
    + `import { basename, dirname, resolve } from 'node:path';\n`
    + `import { fileURLToPath, pathToFileURL } from 'node:url';\n`
    + `const arg = (n) => process.argv[process.argv.indexOf(n) + 1];\n`
    + `const chunks = []; for await (const c of process.stdin) chunks.push(c);\n`
    + `const msg = JSON.parse(Buffer.concat(chunks).toString('utf8'));\n`
    + `const base = pathToFileURL(arg('--core-dir').replace(/\\/?$/, '/'));\n`
    + `const { validateForPosting } = await import(new URL('schema/posting.js', base).href);\n`
    + `const { appendMessage } = await import(new URL('blackboard/jsonl.js', base).href);\n`
    + `const sid = String(process.env.CLAUDE_CODE_SESSION_ID || '').trim();\n`
    + `const posted_by = {\n`
    + `  session: sid ? createHash('sha256').update(sid).digest('hex').slice(0, 12) : null,\n`
    + `  tree: basename(resolve(dirname(fileURLToPath(import.meta.url)), '..', '..')).toLowerCase(),\n`
    + `};\n`
    + `msg.health._orchestrator_metadata.posted_by = posted_by;\n`
    + `if (!validateForPosting(msg, {}).valid) { console.log(JSON.stringify({ ok: false })); process.exit(0); }\n`
    + `const { wrote, path } = appendMessage(arg('--board-path'), msg);\n`
    + `console.log(JSON.stringify({ ok: true, wrote, path, posted_by }));\n`);
  return file;
}

// ── The incident, replayed ───────────────────────────────────────────────────

test('the incident replayed: one hand-chosen session_id and from, two sessions, two writers, two true stamps', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    // Session A: a throwaway script outside any checkout, importing handoff-model.mjs.
    const script = writeThrowaway(ws.scratch);
    execFileSync('node', [script, ws.board, JSON.stringify(forgedMessage('replay-a'))],
      { cwd: ws.scratch, env: envAs(UUID_A), encoding: 'utf8' });
    // Session B: the commons bridge, from this checkout.
    const res = bridgePost(BRIDGE, CORE, ws.board, forgedMessage('replay-b'), { cwd: CHECKOUT, uuid: UUID_B });
    assert.equal(res.ok, true);

    const raw = readFileSync(ws.board, 'utf8');
    const [a, b] = linesOf(ws.board).map((l) => JSON.parse(l));
    // What the callers chose is stored as given, and it is the same on both lines.
    assert.deepEqual([a.session_id, a.from, b.session_id, b.from], ['concierge', 'Concierge', 'concierge', 'Concierge']);
    // What the appender wrote tells them apart.
    assert.deepEqual(stampOf(a), { session: sha12(UUID_A), tree: THIS_TREE, via: 'post-flag.mjs' });
    assert.deepEqual(stampOf(b), { session: sha12(UUID_B), tree: THIS_TREE, via: 'board-post.mjs' });
    assert.notDeepEqual(stampOf(a), stampOf(b));
    assert.deepEqual(res.posted_by, stampOf(b), 'the bridge reports the stamp that was stored');
    // Nothing forged survives, and no raw session id is on the board.
    for (const forged of ['someone-elses-tree', 'f0f0f0f0f0f0', UUID_A, UUID_B]) {
      assert.ok(!raw.includes(forged), `${forged} is on the board`);
    }
    // The rest of the metadata is the caller's, untouched.
    assert.equal(a.health._orchestrator_metadata.dispatch_mode, 'hand-authored');
    assert.equal(a.health._orchestrator_metadata.note, 'origin-stamp test');
  } finally { ws.done(); }
});

// ── tree: the checkout the post really ran from ─────────────────────────────

test('a throwaway script outside any checkout, run from outside: the checkout whose code it imported', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    const script = writeThrowaway(ws.scratch, 'withdrawn.mjs');
    execFileSync('node', [script, ws.board, JSON.stringify(forgedMessage('t-1'))],
      { cwd: ws.scratch, env: envAs(UUID_A), encoding: 'utf8' });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: THIS_TREE, via: 'withdrawn.mjs' });
  } finally { ws.done(); }
});

test('the same script run from inside a worktree names the worktree: the working directory comes first', () => {
  const ws = workspace();
  try {
    const wt = ws.fakeCheckout('agent-wt-0001');
    const script = writeThrowaway(ws.scratch);
    execFileSync('node', [script, ws.board, JSON.stringify(forgedMessage('t-2'))],
      { cwd: join(wt, '_ops'), env: envAs(UUID_A), encoding: 'utf8' });
    assert.equal(stampOf(lastOf(ws.board)).tree, 'agent-wt-0001');
  } finally { ws.done(); }
});

test('a bridge post from a worktree names the worktree, though the core doing the append is the owner\'s', () => {
  const ws = workspace();
  try {
    // The worktree has its own copy of the bridge; board.py hands it the OWNER's core (here: this checkout's).
    const wt = ws.fakeCheckout('agent-wt-0002');
    const wtBridge = join(wt, '_ops', 'commons', 'board-post.mjs');
    mkdirSync(dirname(wtBridge), { recursive: true });
    cpSync(BRIDGE, wtBridge);

    const fromInside = bridgePost(wtBridge, CORE, ws.board, forgedMessage('t-3a'), { cwd: wt, uuid: UUID_A });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: 'agent-wt-0002', via: 'board-post.mjs' });
    assert.deepEqual(fromInside.posted_by, stampOf(lastOf(ws.board)));

    // A Python tool whose working directory is elsewhere: the script's own checkout still names it.
    bridgePost(wtBridge, CORE, ws.board, forgedMessage('t-3b'), { cwd: ws.scratch, uuid: UUID_A });
    assert.equal(stampOf(lastOf(ws.board)).tree, 'agent-wt-0002');
  } finally { ws.done(); }
});

test('the OWNER\'s copy of the bridge, called from a worktree (baton-executor\'s way), names the worktree', () => {
  const ws = workspace();
  try {
    const wt = ws.fakeCheckout('agent-wt-0003');
    // baton-executor.mjs runs `node <owner>/_ops/commons/board-post.mjs` and passes no cwd,
    // so the bridge inherits the directory the executor was called from.
    bridgePost(BRIDGE, CORE, ws.board, forgedMessage('t-4'), { cwd: wt, uuid: UUID_A });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: 'agent-wt-0003', via: 'board-post.mjs' });
  } finally { ws.done(); }
});

test('$COMMONS_AGENT_SLUG, the arguments and the JSON move nothing in the stamp', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    const env = { ...envAs(UUID_A), COMMONS_AGENT_SLUG: 'another-agent' };
    execFileSync('node', [BRIDGE, '--core-dir', CORE, '--board-path', ws.board, '--post', '--tree', 'typed-on-the-command-line', '--via', 'typed'],
      { input: JSON.stringify(forgedMessage('t-5')), encoding: 'utf8', cwd: CHECKOUT, env });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: THIS_TREE, via: 'board-post.mjs' });
  } finally { ws.done(); }
});

// ── via: what kind of writer ────────────────────────────────────────────────

test('via is the entry script\'s basename: cli.js for the orchestrator CLI', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    const msgFile = join(ws.scratch, 'message.json');
    writeFileSync(msgFile, JSON.stringify(forgedMessage('t-6')));
    const out = execFileSync('node', [CLI, 'append', msgFile, '--target', 'persistent', '--persistent-path', ws.board],
      { encoding: 'utf8', cwd: CHECKOUT, env: envAs(UUID_A) });
    assert.equal(JSON.parse(out).wrote, true);
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: THIS_TREE, via: 'cli.js' });
  } finally { ws.done(); }
});

test('via is null with no entry script: node -e (whose first argument is not a script), and a script on stdin', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    const code = `import { postMessage } from ${JSON.stringify(pathToFileURL(HANDOFF_MODEL).href)};\n`
      + `postMessage(${JSON.stringify(ws.board)}, ${JSON.stringify(forgedMessage('t-7'))});\n`;
    // `node -e CODE /abs/arg`: process.argv[1] is the ARGUMENT. It must not become `via`.
    execFileSync('node', ['--input-type=module', '-e', code, join(ws.scratch, 'not-a-script.json')],
      { cwd: ws.scratch, env: envAs(null), encoding: 'utf8' });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: null, tree: THIS_TREE, via: null });
    execFileSync('node', ['--input-type=module', '-'],
      { input: code.replace('t-7', 't-8'), cwd: ws.scratch, env: envAs(UUID_B), encoding: 'utf8' });
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_B), tree: THIS_TREE, via: null });
    assert.equal(linesOf(ws.board).length, 2);
  } finally { ws.done(); }
});

// ── A bridge and a core of different ages ───────────────────────────────────
// A worktree's bridge always loads the OWNER's core, so the two can be a version apart
// in either direction. Both must still store one true stamp.

test('this bridge against a core with no origin.js: the bridge stamps with its own copy, same shape', () => {
  const ws = workspace();
  try {
    const core = oldCore(join(ws.root, 'old-core'));
    assert.ok(!existsSync(join(core, 'blackboard', 'origin.js')));
    const wt = ws.fakeCheckout('agent-wt-0004');
    const res = bridgePost(BRIDGE, core, ws.board, forgedMessage('t-9'), { cwd: wt, uuid: UUID_A });
    assert.equal(res.ok, true);
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: 'agent-wt-0004', via: 'board-post.mjs' });
    assert.deepEqual(res.posted_by, stampOf(lastOf(ws.board)));
    assert.ok(!readFileSync(ws.board, 'utf8').includes('someone-elses-tree'));
    assert.ok(!readFileSync(ws.board, 'utf8').includes(UUID_A));
  } finally { ws.done(); }
});

test('this bridge stamps the same against an old core and against this one', { skip: !IN_CHECKOUT }, () => {
  const ws = workspace();
  try {
    const core = oldCore(join(ws.root, 'old-core'));
    for (const cwd of [CHECKOUT, ws.scratch, ws.fakeCheckout('agent-wt-0005')]) {
      bridgePost(BRIDGE, core, ws.board, forgedMessage('old'), { cwd, uuid: UUID_A });
      const viaOld = stampOf(lastOf(ws.board));
      bridgePost(BRIDGE, CORE, ws.board, forgedMessage('new'), { cwd, uuid: UUID_A });
      assert.deepEqual(stampOf(lastOf(ws.board)), viaOld, `the two cores disagree from ${cwd}`);
    }
  } finally { ws.done(); }
});

test('a bridge from before the core stamped, against this core: the appender writes the full stamp over the bridge\'s', () => {
  const ws = workspace();
  try {
    const wt = ws.fakeCheckout('agent-wt-0006');
    const bridge = oldBridge(join(wt, '_ops', 'commons', 'board-post.mjs'));
    const res = bridgePost(bridge, CORE, ws.board, forgedMessage('t-10'), { cwd: wt, uuid: UUID_A });
    assert.equal(res.ok, true);
    // Stored: all three parts, by the core's rule.
    assert.deepEqual(stampOf(lastOf(ws.board)), { session: sha12(UUID_A), tree: 'agent-wt-0006', via: 'board-post.mjs' });
    // The old bridge still answers with the two-part stamp it wrote itself; a caller of an
    // old copy reads the stored line for the whole of it.
    assert.deepEqual(res.posted_by, { session: sha12(UUID_A), tree: 'agent-wt-0006' });
    assert.equal(JSON.parse(res.wrote).health._orchestrator_metadata.posted_by.via, 'board-post.mjs');
  } finally { ws.done(); }
});

// ── Not a board message: nothing changes ────────────────────────────────────

test('validate-only stamps nothing and writes nothing', () => {
  const ws = workspace();
  try {
    const out = execFileSync('node', [BRIDGE, '--core-dir', CORE, '--validate-only'],
      { input: JSON.stringify(forgedMessage('t-11')), encoding: 'utf8', cwd: ws.scratch, env: envAs(UUID_A) });
    assert.deepEqual(JSON.parse(out.trim()), { ok: true, validated: true });
    assert.ok(!existsSync(ws.board));
  } finally { ws.done(); }
});
