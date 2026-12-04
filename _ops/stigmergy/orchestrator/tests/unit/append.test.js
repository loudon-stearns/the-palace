// append.test.js — atomic append, final-newline preservation, concurrent writes.

import { describe, it, expect, beforeEach } from 'vitest';
import { mkdtempSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createHash } from 'node:crypto';
import { appendMessage, appendJsonLine, serializeLine, readJsonl, postedByOf, originStamp } from '@stigmergy/core/blackboard';
import { validateMessage, validateForPosting } from '@stigmergy/core/schema';

let tmp;
beforeEach(() => {
  tmp = mkdtempSync(join(tmpdir(), 'palace-orch-append-'));
});

describe('appendMessage', () => {
  it('creates the file and writes a single newline-terminated line', () => {
    const path = join(tmp, 'board.jsonl');
    const msg = { id: 'a', x: 1 };
    const out = appendMessage(path, msg);
    expect(existsSync(path)).toBe(true);
    expect(readFileSync(path, 'utf8')).toBe(JSON.stringify(msg) + '\n');
    expect(out.wrote).toBe(JSON.stringify(msg));
  });

  it('appends a second line preserving prior content', () => {
    const path = join(tmp, 'board.jsonl');
    appendMessage(path, { id: 'a' });
    appendMessage(path, { id: 'b' });
    const lines = readFileSync(path, 'utf8').trim().split('\n');
    expect(lines).toHaveLength(2);
    expect(JSON.parse(lines[0]).id).toBe('a');
    expect(JSON.parse(lines[1]).id).toBe('b');
  });

  it('repairs a missing final newline before appending (final-newline invariant)', () => {
    const path = join(tmp, 'board.jsonl');
    writeFileSync(path, '{"id":"a"}', 'utf8'); // no trailing newline (simulates a crash)
    appendMessage(path, { id: 'b' });
    const text = readFileSync(path, 'utf8');
    expect(text).toBe('{"id":"a"}\n{"id":"b"}\n');
  });

  it('creates intermediate parent directories', () => {
    const path = join(tmp, 'sub', 'dir', 'board.jsonl');
    appendMessage(path, { id: 'a' });
    expect(existsSync(path)).toBe(true);
  });
});

describe('readJsonl', () => {
  it('returns empty array for missing file', () => {
    expect(readJsonl(join(tmp, 'nope.jsonl'))).toEqual([]);
  });

  it('parses a file with mixed empty lines correctly', () => {
    const path = join(tmp, 'board.jsonl');
    writeFileSync(path, '{"id":"a"}\n\n{"id":"b"}\n', 'utf8');
    const out = readJsonl(path);
    expect(out).toEqual([{ id: 'a' }, { id: 'b' }]);
  });

  it('throws on malformed lines with line number context', () => {
    const path = join(tmp, 'board.jsonl');
    writeFileSync(path, '{"id":"a"}\n{not-json}\n', 'utf8');
    expect(() => readJsonl(path)).toThrow(/line 2/);
  });
});

describe('appendMessage + readJsonl round-trip', () => {
  it('serially appends 10 messages and round-trips them in order', () => {
    const path = join(tmp, 'board.jsonl');
    for (let i = 0; i < 10; i++) {
      appendMessage(path, { id: `msg-${i}`, n: i });
    }
    const out = readJsonl(path);
    expect(out.length).toBe(10);
    expect(out.map((m) => m.n)).toEqual([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]);
  });
});

// ── The origin stamp (core/blackboard/origin.js) ─────────────────────────────
// Both appenders store a board message (anything with a plain-object `health`)
// carrying health._orchestrator_metadata.posted_by = {session, tree, via}, read from
// this process and written over whatever the message came with. Anything else is
// written exactly as given. The rule itself is tested in origin.test.js; these are
// the appenders' half: what lands in the file, what comes back, what the caller keeps.

const UUID_A = '11111111-2222-4333-8444-555555555555';
const UUID_B = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';
const sha12 = (s) => createHash('sha256').update(s).digest('hex').slice(0, 12);

function boardMessage(overrides = {}) {
  return {
    schema_version: '1.0',
    id: 'stamp-test-1',
    ts: '2026-12-03T19:00:00Z',
    session_id: 'concierge',
    from: 'Concierge',
    to: '*',
    type: 'BROADCAST',
    board: 'GENERAL',
    health: {
      score: 'green', model: 'claude-opus-4-8',
      _orchestrator_metadata: { dispatch_mode: 'claude-code-subagent', note: 'kept' },
    },
    payload: { kind: 'selftest' },
    ...overrides,
  };
}

/** Run fn with $CLAUDE_CODE_SESSION_ID set (or removed, for null), then put it back. */
async function asSession(uuid, fn) {
  const had = Object.prototype.hasOwnProperty.call(process.env, 'CLAUDE_CODE_SESSION_ID');
  const saved = process.env.CLAUDE_CODE_SESSION_ID;
  if (uuid === null) delete process.env.CLAUDE_CODE_SESSION_ID;
  else process.env.CLAUDE_CODE_SESSION_ID = uuid;
  try { return await fn(); } finally {
    if (had) process.env.CLAUDE_CODE_SESSION_ID = saved;
    else delete process.env.CLAUDE_CODE_SESSION_ID;
  }
}

// One body, both appenders: `append` resolves to the line that was stored.
const APPENDERS = [
  ['appendMessage', async (path, m) => appendMessage(path, m).wrote],
  ['appendJsonLine', async (path, m) => appendJsonLine(path, m)],
];

describe.each(APPENDERS)('%s — the origin stamp', (_name, append) => {
  it('stores a board message with posted_by = {session, tree, via}, and returns the stored line', async () => {
    const path = join(tmp, 'board.jsonl');
    const line = await asSession(UUID_A, () => append(path, boardMessage()));
    expect(readFileSync(path, 'utf8')).toBe(line + '\n');
    const stored = JSON.parse(line);
    const by = postedByOf(stored);
    expect(Object.keys(by)).toEqual(['session', 'tree', 'via']);
    expect(by.session).toBe(sha12(UUID_A));
    expect(by).toEqual(await asSession(UUID_A, () => originStamp()));   // this process, nothing else
    expect(line).not.toContain(UUID_A);
    // the caller's words and the rest of the metadata are stored as given
    expect(stored.session_id).toBe('concierge');
    expect(stored.from).toBe('Concierge');
    expect(stored.health._orchestrator_metadata.dispatch_mode).toBe('claude-code-subagent');
    expect(stored.health._orchestrator_metadata.note).toBe('kept');
  });

  it('leaves the caller\'s object untouched, even frozen, even one health shared by two messages', async () => {
    const path = join(tmp, 'board.jsonl');
    const health = Object.freeze({
      score: 'green', model: 'm',
      _orchestrator_metadata: Object.freeze({ dispatch_mode: 'claude-code-subagent' }),
    });
    const a = Object.freeze(boardMessage({ id: 'a', health }));
    const b = Object.freeze(boardMessage({ id: 'b', health }));
    const before = JSON.stringify([a, b]);
    await append(path, a);
    await append(path, b);
    expect(JSON.stringify([a, b])).toBe(before);
    expect(postedByOf(a)).toBeNull();
    const stored = readJsonl(path);
    expect(stored.map((m) => m.id)).toEqual(['a', 'b']);
    expect(postedByOf(stored[0])).toEqual(postedByOf(stored[1]));
    expect(postedByOf(stored[0])).not.toBeNull();
  });

  it('writes over a posted_by the message came with', async () => {
    const path = join(tmp, 'board.jsonl');
    const forged = boardMessage();
    forged.health._orchestrator_metadata.posted_by = { session: sha12(UUID_B), tree: 'someone-elses-tree', via: 'vite' };
    const line = await asSession(UUID_A, () => append(path, forged));
    const by = postedByOf(JSON.parse(line));
    expect(by.session).toBe(sha12(UUID_A));
    expect(line).not.toContain('someone-elses-tree');
    expect(line).not.toContain(sha12(UUID_B));
  });

  it('same session_id and from under two harness sessions: two different stamps; none: null', async () => {
    const path = join(tmp, 'board.jsonl');
    await asSession(UUID_A, () => append(path, boardMessage({ id: 'a' })));
    await asSession(UUID_B, () => append(path, boardMessage({ id: 'b' })));
    await asSession(null, () => append(path, boardMessage({ id: 'c' })));
    const [a, b, c] = readJsonl(path);
    expect([a.session_id, b.session_id, a.from, b.from]).toEqual(['concierge', 'concierge', 'Concierge', 'Concierge']);
    expect(postedByOf(a).session).toBe(sha12(UUID_A));
    expect(postedByOf(b).session).toBe(sha12(UUID_B));
    expect(postedByOf(c).session).toBeNull();
    expect(postedByOf(c).tree).toBe(postedByOf(a).tree);
  });

  it('makes the metadata when a full health block has none, and the line still validates', async () => {
    const path = join(tmp, 'board.jsonl');
    const m = boardMessage();
    m.health = { context_pct: 0.1, stop_reason: 'end_turn', iteration: 1, tokens_this_call: 10, model: 'm', score: 'green' };
    const stored = JSON.parse(await append(path, m));
    expect(Object.keys(stored.health._orchestrator_metadata)).toEqual(['posted_by']);
    expect(validateMessage(stored).valid).toBe(true);
    expect(validateForPosting(stored).valid).toBe(true);
  });

  it('a stamped Path 2 line passes both validators when validated again', async () => {
    const path = join(tmp, 'board.jsonl');
    const stored = JSON.parse(await append(path, boardMessage()));
    expect(validateMessage(stored).valid).toBe(true);
    expect(validateForPosting(stored).valid).toBe(true);
  });

  it('writes anything without a plain-object health exactly as given', async () => {
    const path = join(tmp, 'other.jsonl');
    const records = [
      { run_generated_at: '2026-12-03T00:00:00Z', request_id: 'req-1', verdict: 'match' },   // a digest verdict
      { event: 'CYCLE_COMPLETE', ts: '2026-12-03T00:00:00Z', iteration: 3 },                 // a history event
      { id: 'x', health: 'green' },
      { id: 'y', health: ['not', 'an', 'object'] },
      { id: 'z', health: null },
      'a bare string',
      [1, 2, 3],
      42,
    ];
    const lines = [];
    for (const r of records) lines.push(await append(path, r));
    expect(lines).toEqual(records.map((r) => JSON.stringify(r)));
    expect(readFileSync(path, 'utf8')).toBe(records.map((r) => JSON.stringify(r) + '\n').join(''));
    expect(readFileSync(path, 'utf8')).not.toContain('posted_by');
  });
});

describe('serializeLine', () => {
  it('stays pure: it stamps nothing', () => {
    const m = boardMessage();
    expect(serializeLine(m)).toBe(JSON.stringify(m));
    expect(serializeLine(m)).not.toContain('posted_by');
  });
});

describe('appendJsonLine — unchanged beyond the stamp', () => {
  it('concurrent appends to one file all land, whole, in call order', async () => {
    const path = join(tmp, 'board.jsonl');
    const ids = Array.from({ length: 12 }, (_, i) => `m-${i}`);
    await Promise.all(ids.map((id) => appendJsonLine(path, boardMessage({ id }))));
    const stored = readJsonl(path);
    expect(stored.map((m) => m.id)).toEqual(ids);
    expect(stored.every((m) => postedByOf(m) !== null)).toBe(true);
  });
});
