// origin.test.js — the origin stamp (core/blackboard/origin.js).
//
// The stamp says where a board line really came from: {session, tree, via}, read from
// the process, never from the message. These tests build throwaway "checkouts" in the
// temp dir (a folder holding `.git` and `_ops/stigmergy`) so nothing depends on which
// real checkout the suite runs from, except the one test that says so.

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { createHash } from 'node:crypto';
import { mkdtempSync, mkdirSync, writeFileSync, symlinkSync, rmSync, realpathSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, resolve, basename } from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  sessionToken, entryScript, viaName, checkoutRootOf, treeSlug, originTree,
  originStamp, stampOrigin, postedByOf,
} from '@stigmergy/core/blackboard';
import { validateMessage, validateForPosting } from '@stigmergy/core/schema';

const HERE = dirname(fileURLToPath(import.meta.url));
const THIS_CHECKOUT = resolve(HERE, '../../../../..');   // …/_ops/stigmergy/orchestrator/tests/unit
const kebab = (name) => name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32);
const sha12 = (s) => createHash('sha256').update(s).digest('hex').slice(0, 12);

const UUID_A = '11111111-2222-4333-8444-555555555555';

let tmp;
beforeEach(() => { tmp = realpathSync(mkdtempSync(join(tmpdir(), 'palace-origin-'))); });
afterEach(() => { rmSync(tmp, { recursive: true, force: true }); });

/** A folder that looks like a palace checkout. `linked` makes `.git` a file, as in a worktree. */
function fakeCheckout(name, { linked = false } = {}) {
  const root = join(tmp, name);
  mkdirSync(join(root, '_ops', 'stigmergy', 'core', 'blackboard'), { recursive: true });
  if (linked) writeFileSync(join(root, '.git'), 'gitdir: /somewhere/.git/worktrees/x\n');
  else mkdirSync(join(root, '.git'));
  return root;
}

function validMessage(overrides = {}) {
  return {
    schema_version: '1.0',
    id: 'origin-test-1',
    ts: '2026-12-03T19:00:00Z',
    session_id: 'concierge',
    from: 'Concierge',
    to: '*',
    type: 'BROADCAST',
    board: 'GENERAL',
    health: {
      context_pct: 0.1, stop_reason: 'end_turn', iteration: 1, tokens_this_call: 100,
      model: 'claude-sonnet-4-6', score: 'green',
    },
    payload: { content: 'x' },
    ...overrides,
  };
}

describe('sessionToken', () => {
  it('is sha256 of the harness session id, first 12 hex', () => {
    expect(sessionToken({ CLAUDE_CODE_SESSION_ID: UUID_A })).toBe(sha12(UUID_A));
    expect(sessionToken({ CLAUDE_CODE_SESSION_ID: UUID_A })).toMatch(/^[0-9a-f]{12}$/);
  });
  it('is null when the environment names no session', () => {
    expect(sessionToken({})).toBeNull();
    expect(sessionToken({ CLAUDE_CODE_SESSION_ID: '   ' })).toBeNull();
    expect(sessionToken(null)).toBeNull();
  });
  it('reads no other environment value', () => {
    expect(sessionToken({ COMMONS_AGENT_SLUG: 'someone', USER: 'u', SESSION_ID: 'x' })).toBeNull();
  });
});

describe('entryScript', () => {
  it('is argv[1] when node was started on a script', () => {
    expect(entryScript({ argv: ['/bin/node', '/a/b/cli.js', 'append'], execArgv: [] })).toBe('/a/b/cli.js');
  });
  it('is null under -e / -p, where argv[1] is the first ARGUMENT', () => {
    for (const flag of ['-e', '--eval', '-p', '--print', '-pe', '--eval=1']) {
      expect(entryScript({ argv: ['/bin/node', '/abs/looks-like-a-script.json'], execArgv: [flag, 'code'] })).toBeNull();
    }
  });
  it('is null for a script on stdin, a REPL, or a path node did not resolve', () => {
    expect(entryScript({ argv: ['/bin/node', '-'], execArgv: [] })).toBeNull();
    expect(entryScript({ argv: ['/bin/node'], execArgv: [] })).toBeNull();
    expect(entryScript({ argv: ['/bin/node', 'relative.js'], execArgv: [] })).toBeNull();
    expect(entryScript({})).toBeNull();
  });
});

describe('viaName', () => {
  it('is the basename only: no directory', () => {
    expect(viaName('/Users/someone/Secret Project/_ops/stigmergy/orchestrator/src/cli.js')).toBe('cli.js');
    expect(viaName('/x/node_modules/.bin/vite')).toBe('vite');
  });
  it('keeps only [A-Za-z0-9._-], at most 40 characters', () => {
    expect(viaName('/tmp/post flag (4)!.mjs')).toBe('post-flag-4-.mjs');
    const long = viaName('/tmp/' + 'a'.repeat(80) + '.mjs');
    expect(long).toHaveLength(40);
    expect(viaName('/tmp/ünïcödé — x.mjs')).toMatch(/^[A-Za-z0-9._-]{1,40}$/);
  });
  it('is null when there is no entry script or nothing printable is left', () => {
    expect(viaName(null)).toBeNull();
    expect(viaName('')).toBeNull();
    expect(viaName('/tmp/———')).toBeNull();
  });
});

describe('checkoutRootOf', () => {
  it('finds the checkout from the root, from deep inside it, and from a file path', () => {
    const root = fakeCheckout('The Palace');
    mkdirSync(join(root, 'Projects', 'X', 'deep'), { recursive: true });
    expect(checkoutRootOf(root)).toBe(root);
    expect(checkoutRootOf(join(root, 'Projects', 'X', 'deep'))).toBe(root);
    expect(checkoutRootOf(join(root, '_ops', 'stigmergy', 'core', 'blackboard', 'origin.js'))).toBe(root);
  });
  it('knows a linked worktree (a `.git` FILE), even one nested inside the main checkout', () => {
    const main = fakeCheckout('The Palace');
    const wt = join(main, '.claude', 'worktrees', 'agent-abc');
    mkdirSync(join(wt, '_ops', 'stigmergy'), { recursive: true });
    writeFileSync(join(wt, '.git'), 'gitdir: x\n');
    expect(checkoutRootOf(join(wt, '_ops', 'stigmergy'))).toBe(wt);
    expect(checkoutRootOf(join(main, '.claude'))).toBe(main);
  });
  it('skips a repository that only sits inside the checkout (no _ops/stigmergy of its own)', () => {
    const root = fakeCheckout('The Palace');
    const nested = join(root, '_tools', 'ComfyUI');
    mkdirSync(join(nested, '.git'), { recursive: true });
    mkdirSync(join(nested, 'src'));
    expect(checkoutRootOf(join(nested, 'src'))).toBe(root);
  });
  it('is null outside any checkout, and for nothing', () => {
    mkdirSync(join(tmp, 'scratch'));
    expect(checkoutRootOf(join(tmp, 'scratch'))).toBeNull();
    expect(checkoutRootOf(null)).toBeNull();
    expect(checkoutRootOf('')).toBeNull();
  });
});

describe('treeSlug', () => {
  it('is the folder name in kebab, at most 32', () => {
    expect(treeSlug('/Users/x/Documents/The Palace')).toBe('the-palace');
    expect(treeSlug('/x/.claude/worktrees/agent-a952d09aa6714b80f')).toBe('agent-a952d09aa6714b80f');
    expect(treeSlug('/x/' + 'Long Name '.repeat(10))).toHaveLength(32);
    expect(treeSlug(null)).toBeNull();
  });
});

describe('originTree — the order: working directory, entry script, the core file', () => {
  it('the working directory wins over the entry script and the core', () => {
    const owner = fakeCheckout('The Palace');
    const wt = fakeCheckout('agent-wt', { linked: true });
    expect(originTree({
      cwd: join(wt, '_ops', 'stigmergy'),
      entry: join(owner, '_ops', 'commons', 'board-post.mjs'),
      coreFile: join(owner, '_ops', 'stigmergy', 'core', 'blackboard', 'origin.js'),
    })).toBe('agent-wt');
  });
  it('with the working directory outside any checkout, the entry script names it', () => {
    const owner = fakeCheckout('The Palace');
    const wt = fakeCheckout('agent-wt', { linked: true });
    mkdirSync(join(tmp, 'elsewhere'));
    expect(originTree({
      cwd: join(tmp, 'elsewhere'),
      entry: join(wt, '_ops', 'commons', 'board-post.mjs'),
      coreFile: join(owner, '_ops', 'stigmergy', 'core', 'blackboard', 'origin.js'),
    })).toBe('agent-wt');
  });
  it('a throwaway script outside any checkout, run from outside: the checkout whose core it imported', () => {
    const owner = fakeCheckout('The Palace');
    mkdirSync(join(tmp, 'scratch'));
    expect(originTree({
      cwd: join(tmp, 'scratch'),
      entry: join(tmp, 'scratch', 'post-flag.mjs'),
      coreFile: join(owner, '_ops', 'stigmergy', 'core', 'blackboard', 'origin.js'),
    })).toBe('the-palace');
  });
  it('the same throwaway script run from inside a worktree names the worktree', () => {
    const owner = fakeCheckout('The Palace');
    const wt = fakeCheckout('agent-wt', { linked: true });
    mkdirSync(join(tmp, 'scratch'));
    expect(originTree({
      cwd: wt,
      entry: join(tmp, 'scratch', 'post-flag.mjs'),
      coreFile: join(owner, '_ops', 'stigmergy', 'core', 'blackboard', 'origin.js'),
    })).toBe('agent-wt');
  });
  it('an entry script reached through a symlink is followed to where it really sits', () => {
    const owner = fakeCheckout('The Palace');
    mkdirSync(join(owner, '_ops', 'commons'), { recursive: true });
    writeFileSync(join(owner, '_ops', 'commons', 'tool.mjs'), '');
    mkdirSync(join(tmp, 'bin'));
    symlinkSync(join(owner, '_ops', 'commons', 'tool.mjs'), join(tmp, 'bin', 'tool'));
    expect(originTree({ cwd: join(tmp, 'bin'), entry: join(tmp, 'bin', 'tool'), coreFile: null })).toBe('the-palace');
  });
  it('is null when nothing names a checkout', () => {
    mkdirSync(join(tmp, 'scratch'));
    expect(originTree({ cwd: join(tmp, 'scratch'), entry: null, coreFile: join(tmp, 'scratch', 'origin.js') })).toBeNull();
    expect(originTree()).toBeNull();
  });
});

describe('originStamp', () => {
  it('has exactly {session, tree, via}', () => {
    const wt = fakeCheckout('agent-wt', { linked: true });
    const by = originStamp({
      env: { CLAUDE_CODE_SESSION_ID: UUID_A, COMMONS_AGENT_SLUG: 'not-this', HOME: '/Users/secret' },
      argv: ['/bin/node', '/anywhere/cli.js', '--from', 'Someone Else'],
      execArgv: [],
      cwd: wt,
      coreFile: null,
    });
    expect(by).toEqual({ session: sha12(UUID_A), tree: 'agent-wt', via: 'cli.js' });
    expect(Object.keys(by)).toEqual(['session', 'tree', 'via']);
    const text = JSON.stringify(by);
    expect(text).not.toContain(UUID_A);
    expect(text).not.toContain('not-this');
    expect(text).not.toContain('secret');
    expect(text).not.toContain('Someone Else');
  });
  it('each part is null on its own when unknown; the stamp is still returned', () => {
    mkdirSync(join(tmp, 'scratch'));
    expect(originStamp({ env: {}, argv: ['/bin/node'], execArgv: ['-e', 'x'], cwd: join(tmp, 'scratch'), coreFile: null }))
      .toEqual({ session: null, tree: null, via: null });
  });
  it.skipIf(!existsSync(join(THIS_CHECKOUT, '.git')))(
    'for the live test process: this checkout, the test runner as writer, a hashed session or null',
    () => {
      const by = originStamp();
      // vitest starts from the package folder, inside this checkout.
      expect(by.tree).toBe(kebab(basename(THIS_CHECKOUT)));
      expect(by.via === null || /^[A-Za-z0-9._-]{1,40}$/.test(by.via)).toBe(true);
      const sid = (process.env.CLAUDE_CODE_SESSION_ID || '').trim();
      expect(by.session).toBe(sid ? sha12(sid) : null);
    },
  );
});

describe('stampOrigin', () => {
  const ctx = () => ({
    env: { CLAUDE_CODE_SESSION_ID: UUID_A },
    argv: ['/bin/node', '/x/cli.js'], execArgv: [],
    cwd: fakeCheckout('agent-wt', { linked: true }), coreFile: null,
  });
  const TRUE = { session: sha12(UUID_A), tree: 'agent-wt', via: 'cli.js' };

  it('returns what is not a board message as it came: the same object', () => {
    const verdict = { run_generated_at: 'x', request_id: 'r', verdict: 'match' };
    expect(stampOrigin(verdict, ctx())).toBe(verdict);
    const event = { event: 'CYCLE_COMPLETE', ts: 'x' };
    expect(stampOrigin(event, ctx())).toBe(event);
    for (const odd of ['a string', 7, null, undefined, [1, 2], { health: 'green' }, { health: ['a'] }, { health: null }]) {
      expect(stampOrigin(odd, ctx())).toBe(odd);
    }
  });

  it('stamps a copy and leaves the caller\'s object exactly as it was, frozen or shared', () => {
    const health = Object.freeze({
      score: 'green', model: 'm',
      _orchestrator_metadata: Object.freeze({ dispatch_mode: 'claude-code-subagent', decided_by: 'auto' }),
    });
    const a = Object.freeze({ ...validMessage({ id: 'a' }), health });
    const b = Object.freeze({ ...validMessage({ id: 'b' }), health });   // one health, two messages
    const before = JSON.stringify([a, b]);
    const sa = stampOrigin(a, ctx());
    const sb = stampOrigin(b, ctx());
    expect(JSON.stringify([a, b])).toBe(before);
    expect(sa).not.toBe(a);
    expect(sa.health).not.toBe(health);
    expect(postedByOf(sa)).toEqual(TRUE);
    expect(postedByOf(sb)).toEqual(TRUE);
    expect(postedByOf(a)).toBeNull();
    // everything but the stamp is carried over, in the same key order
    expect(sa.health._orchestrator_metadata).toEqual({ dispatch_mode: 'claude-code-subagent', decided_by: 'auto', posted_by: TRUE });
    expect(Object.keys(sa)).toEqual(Object.keys(a));
    expect(sa.payload).toBe(a.payload);
  });

  it('writes over a posted_by the message came with', () => {
    const forged = validMessage();
    forged.health._orchestrator_metadata = {
      dispatch_mode: 'claude-code',
      posted_by: { session: 'f'.repeat(12), tree: 'someone-elses-tree', via: 'vite', extra: 'kept?' },
    };
    const out = stampOrigin(forged, ctx());
    expect(postedByOf(out)).toEqual(TRUE);
    expect(JSON.stringify(out)).not.toContain('someone-elses-tree');
    expect(forged.health._orchestrator_metadata.posted_by.tree).toBe('someone-elses-tree'); // the caller's copy is theirs
  });

  it('makes the metadata when it is missing or not a plain object', () => {
    expect(stampOrigin(validMessage(), ctx()).health._orchestrator_metadata).toEqual({ posted_by: TRUE });
    for (const odd of [null, 'text', 3, ['x']]) {
      const m = validMessage();
      m.health._orchestrator_metadata = odd;
      expect(stampOrigin(m, ctx()).health._orchestrator_metadata).toEqual({ posted_by: TRUE });
    }
  });

  it('a stamped line still passes both validators, on either health path', () => {
    const path1 = stampOrigin(validMessage(), ctx());
    expect(validateMessage(path1).valid).toBe(true);
    expect(validateForPosting(path1).valid).toBe(true);
    const p2 = validMessage();
    p2.health = { score: 'green', model: 'm', _orchestrator_metadata: { dispatch_mode: 'claude-code-subagent' } };
    const path2 = stampOrigin(p2, ctx());
    expect(validateMessage(path2).valid).toBe(true);
    expect(validateForPosting(path2).valid).toBe(true);
  });

  it('moves no validation outcome: what was invalid before the stamp is invalid after, with the same errors', () => {
    const stub = validMessage();
    stub.health = { score: 'green', model: 'm' };          // a stub health with no Path 2 marker
    const before = validateMessage(stub);
    const after = validateMessage(stampOrigin(stub, ctx()));
    expect(before.valid).toBe(false);
    expect(after).toEqual(before);
  });
});

describe('postedByOf', () => {
  it('reads the stamp from a stored message, or null', () => {
    expect(postedByOf({ health: { _orchestrator_metadata: { posted_by: { session: null, tree: 't', via: null } } } }))
      .toEqual({ session: null, tree: 't', via: null });
    for (const none of [null, {}, { health: {} }, { health: { _orchestrator_metadata: 'x' } }, { health: { _orchestrator_metadata: { posted_by: 'x' } } }]) {
      expect(postedByOf(none)).toBeNull();
    }
  });
});
