import { describe, test, expect, beforeAll, afterAll } from 'vitest';
import http from 'node:http';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { mkdtempSync, rmSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { createHash } from 'node:crypto';
import request from 'supertest';
import { listen, closeAll } from '../helpers/loopback.js';
import { blackboardMiddleware } from '../../server/middleware.js';

const __dirname = dirname(fileURLToPath(import.meta.url));

// ── Harness (mirrors middleware.test.js pattern) ────────────────────────────

function makeServer(palaceRoot) {
  const plugin = blackboardMiddleware(palaceRoot);
  const handlers = [];
  const fakeServer = { middlewares: { use: (fn) => handlers.push(fn) } };
  plugin.configureServer(fakeServer);
  return http.createServer((req, res) => {
    let i = 0;
    const next = () => {
      if (i >= handlers.length) {
        res.statusCode = 404;
        res.end('not found');
        return;
      }
      handlers[i++](req, res, next);
    };
    next();
  });
}

// ── A valid §2.2-conformant message for testing ─────────────────────────────

function makeValidMessage(overrides = {}) {
  return {
    schema_version: '1.0',
    id: 'test-msg-' + Date.now() + '-' + Math.random().toString(36).slice(2, 6),
    ts: new Date().toISOString(),
    session_id: 'test-session-post',
    from: 'TRICKSTER',
    to: '*',
    type: 'BROADCAST',
    board: 'GENERAL',
    health: {
      context_pct: 0.1,
      stop_reason: 'end_turn',
      iteration: 1,
      tokens_this_call: 100,
      model: 'claude-sonnet-4-6',
      score: 'green',
    },
    payload: { content: 'test message' },
    ...overrides,
  };
}

// ── Temp palace root with the required directory structure ──────────────────

function makeTempPalace() {
  const root = mkdtempSync(resolve(tmpdir(), 'stigmergy-test-'));
  // Create the persistent blackboard directory.
  const { mkdirSync, writeFileSync } = require('node:fs');
  mkdirSync(resolve(root, '_ops/swarm/persistent'), { recursive: true });
  mkdirSync(resolve(root, '_ops/swarm/sessions'), { recursive: true });
  // Create an empty persistent blackboard so GET still works.
  writeFileSync(resolve(root, '_ops/swarm/persistent/blackboard.jsonl'), '', 'utf8');
  return root;
}

// ── Tests ───────────────────────────────────────────────────────────────────

describe('POST /api/persistent', () => {
  let tempRoot;
  let base;

  beforeAll(async () => {
    tempRoot = makeTempPalace();
    base = await listen(makeServer(tempRoot));
  });

  afterAll(async () => {
    await closeAll();
    rmSync(tempRoot, { recursive: true, force: true });
  });

  test('valid message → 200, line appended, returned line matches input', async () => {
    const msg = makeValidMessage();
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(200);
    expect(res.body.ok).toBe(true);
    expect(typeof res.body.line).toBe('string');

    // The returned line should parse to the original message.
    const parsed = JSON.parse(res.body.line);
    expect(parsed.id).toBe(msg.id);

    // The file should contain that line.
    const bbPath = resolve(tempRoot, '_ops/swarm/persistent/blackboard.jsonl');
    const fileText = readFileSync(bbPath, 'utf8');
    expect(fileText).toContain(msg.id);
  });

  test('missing required field → 400, errors array names that field', async () => {
    const msg = makeValidMessage();
    delete msg.from;
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(400);
    expect(Array.isArray(res.body.errors)).toBe(true);
    expect(res.body.errors.some((e) => e.path === 'from')).toBe(true);
  });

  test('invalid type enum → 400', async () => {
    const msg = makeValidMessage({ type: 'INVALID_TYPE' });
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(400);
    expect(res.body.errors.some((e) => e.path === 'type')).toBe(true);
  });

  test('messageVersion: "audit-result" → 400', async () => {
    const msg = { ...makeValidMessage(), messageVersion: 'audit-result' };
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(400);
    expect(res.body.errors.some((e) => e.path === 'messageVersion')).toBe(true);
  });

  test('malformed JSON body → 400', async () => {
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send('{not valid json}');

    expect(res.status).toBe(400);
    expect(Array.isArray(res.body.errors)).toBe(true);
    expect(res.body.errors[0].message).toMatch(/malformed JSON/i);
  });

  test('body > 64 KB → 413', async () => {
    const msg = makeValidMessage({
      payload: { content: 'x'.repeat(65 * 1024) },
    });
    const res = await request(base)
      .post('/api/persistent')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(413);
    expect(res.body.error).toMatch(/too large/i);
  });
});

describe('POST /api/sessions/:id', () => {
  let tempRoot;
  let base;

  beforeAll(async () => {
    tempRoot = makeTempPalace();
    base = await listen(makeServer(tempRoot));
  });

  afterAll(async () => {
    await closeAll();
    rmSync(tempRoot, { recursive: true, force: true });
  });

  test('valid message into existing session dir → 200, written', async () => {
    // Pre-create the session directory.
    const { mkdirSync, writeFileSync } = require('node:fs');
    const sessionId = 'existing-session';
    const sessionDir = resolve(tempRoot, '_ops/swarm/sessions', sessionId);
    mkdirSync(sessionDir, { recursive: true });
    writeFileSync(resolve(sessionDir, 'blackboard.jsonl'), '', 'utf8');

    const msg = makeValidMessage({ session_id: sessionId });
    const res = await request(base)
      .post(`/api/sessions/${sessionId}`)
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(200);
    expect(res.body.ok).toBe(true);

    const bbPath = resolve(sessionDir, 'blackboard.jsonl');
    expect(readFileSync(bbPath, 'utf8')).toContain(msg.id);
  });

  test('valid message into NON-existing session dir → 200, dir created, written', async () => {
    const sessionId = 'new-session-' + Date.now();
    const sessionDir = resolve(tempRoot, '_ops/swarm/sessions', sessionId);
    expect(existsSync(sessionDir)).toBe(false);

    const msg = makeValidMessage({ session_id: sessionId });
    const res = await request(base)
      .post(`/api/sessions/${sessionId}`)
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(msg));

    expect(res.status).toBe(200);
    expect(existsSync(sessionDir)).toBe(true);
    const bbPath = resolve(sessionDir, 'blackboard.jsonl');
    expect(readFileSync(bbPath, 'utf8')).toContain(msg.id);
  });

  test('?create=false into non-existing dir → 404', async () => {
    const sessionId = 'nonexistent-create-false';
    const res = await request(base)
      .post(`/api/sessions/${sessionId}?create=false`)
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(makeValidMessage({ session_id: sessionId })));

    expect(res.status).toBe(404);
    expect(res.body.error).toMatch(/not found/i);
  });

  test('path traversal in session id → 400 or 404', async () => {
    const res = await request(base)
      .post('/api/sessions/../escape')
      .set('Content-Type', 'application/json')
      .send(JSON.stringify(makeValidMessage()));

    expect([400, 404]).toContain(res.status);
  });
});

describe('concurrent writes to the same file', () => {
  let tempRoot;
  let base;

  beforeAll(async () => {
    tempRoot = makeTempPalace();
    base = await listen(makeServer(tempRoot));
  });

  afterAll(async () => {
    await closeAll();
    rmSync(tempRoot, { recursive: true, force: true });
  });

  test('5 concurrent POSTs — all 5 lines appear, no truncation', async () => {
    const ids = [];
    const promises = [];
    for (let i = 0; i < 5; i++) {
      const msg = makeValidMessage({ id: `concurrent-msg-${i}` });
      ids.push(msg.id);
      promises.push(
        request(base)
          .post('/api/persistent')
          .set('Content-Type', 'application/json')
          .send(JSON.stringify(msg))
      );
    }

    const results = await Promise.all(promises);
    for (const res of results) {
      expect(res.status).toBe(200);
    }

    // Read the file and check all 5 lines are there, each parseable.
    const bbPath = resolve(tempRoot, '_ops/swarm/persistent/blackboard.jsonl');
    const text = readFileSync(bbPath, 'utf8');
    const lines = text.split('\n').filter((l) => l.trim().length > 0);

    // Find our 5 concurrent messages (there may be prior test writes too).
    const concurrentLines = lines.filter((l) => {
      try {
        const m = JSON.parse(l);
        return ids.includes(m.id);
      } catch {
        return false;
      }
    });

    expect(concurrentLines.length).toBe(5);

    // Every line in the file must be valid JSON (no truncation / interleaving).
    for (const line of lines) {
      expect(() => JSON.parse(line), `line not valid JSON: ${line}`).not.toThrow();
    }
  });
});

// ── The origin stamp ────────────────────────────────────────────────────────
// The POST route validates, then appends through core's appendJsonLine, and that
// appender writes health._orchestrator_metadata.posted_by = {session, tree, via} from
// the SERVER's process over anything in the body. So a line posted through the app
// says it came through the app, whatever session_id / from / posted_by it claims.

describe('a line posted through the app lands with the origin stamp', () => {
  let tempRoot;
  let base;
  const UUID_A = '11111111-2222-4333-8444-555555555555';
  const UUID_B = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';
  const sha12 = (s) => createHash('sha256').update(s).digest('hex').slice(0, 12);
  const kebab = (n) => n.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32);
  // tests/integration → app → stigmergy → _ops → the checkout this suite runs in.
  const CHECKOUT = resolve(__dirname, '../../../../..');
  const stampOf = (m) => m.health?._orchestrator_metadata?.posted_by;
  const lastLine = (path) => readFileSync(path, 'utf8').split('\n').filter(Boolean).pop();
  let savedSid;
  let hadSid;

  beforeAll(async () => {
    hadSid = Object.prototype.hasOwnProperty.call(process.env, 'CLAUDE_CODE_SESSION_ID');
    savedSid = process.env.CLAUDE_CODE_SESSION_ID;
    tempRoot = makeTempPalace();
    base = await listen(makeServer(tempRoot));
  });

  afterAll(async () => {
    if (hadSid) process.env.CLAUDE_CODE_SESSION_ID = savedSid;
    else delete process.env.CLAUDE_CODE_SESSION_ID;
    await closeAll();
    rmSync(tempRoot, { recursive: true, force: true });
  });

  const post = (path, msg) => request(base).post(path).set('Content-Type', 'application/json').send(JSON.stringify(msg));

  test('POST /api/persistent: the stored line carries the server\'s stamp over a forged one', async () => {
    process.env.CLAUDE_CODE_SESSION_ID = UUID_A;
    const msg = makeValidMessage({ session_id: 'concierge', from: 'Concierge' });
    msg.health._orchestrator_metadata = {
      posted_by: { session: sha12(UUID_B), tree: 'someone-elses-tree', via: 'board-post.mjs' },
    };
    const res = await post('/api/persistent', msg);
    expect(res.status).toBe(200);

    const bbPath = resolve(tempRoot, '_ops/swarm/persistent/blackboard.jsonl');
    const raw = lastLine(bbPath);
    const stored = JSON.parse(raw);
    const by = stampOf(stored);
    expect(Object.keys(by)).toEqual(['session', 'tree', 'via']);
    expect(by.session).toBe(sha12(UUID_A));
    if (existsSync(resolve(CHECKOUT, '.git'))) expect(by.tree).toBe(kebab(CHECKOUT.split('/').pop()));
    expect(by.via === null || /^[A-Za-z0-9._-]{1,40}$/.test(by.via)).toBe(true);
    expect(by.via).not.toBe('board-post.mjs');

    // nothing forged survives, and the raw session id is nowhere in the file
    expect(raw).not.toContain('someone-elses-tree');
    expect(raw).not.toContain(sha12(UUID_B));
    expect(readFileSync(bbPath, 'utf8')).not.toContain(UUID_A);

    // the caller's own words are stored as given, and the answer is the stored line
    expect(stored.session_id).toBe('concierge');
    expect(stored.from).toBe('Concierge');
    expect(res.body.line).toBe(raw);
  });

  test('same session_id and from, the server under another harness session: another stamp', async () => {
    const bbPath = resolve(tempRoot, '_ops/swarm/persistent/blackboard.jsonl');
    process.env.CLAUDE_CODE_SESSION_ID = UUID_A;
    await post('/api/persistent', makeValidMessage({ session_id: 'concierge', from: 'Concierge' }));
    const a = JSON.parse(lastLine(bbPath));
    process.env.CLAUDE_CODE_SESSION_ID = UUID_B;
    await post('/api/persistent', makeValidMessage({ session_id: 'concierge', from: 'Concierge' }));
    const b = JSON.parse(lastLine(bbPath));
    delete process.env.CLAUDE_CODE_SESSION_ID;
    await post('/api/persistent', makeValidMessage({ session_id: 'concierge', from: 'Concierge' }));
    const c = JSON.parse(lastLine(bbPath));

    expect([a.session_id, b.session_id, c.session_id]).toEqual(['concierge', 'concierge', 'concierge']);
    expect(stampOf(a).session).toBe(sha12(UUID_A));
    expect(stampOf(b).session).toBe(sha12(UUID_B));
    expect(stampOf(c).session).toBeNull();           // a server started outside Claude
    expect(stampOf(c).tree).toBe(stampOf(a).tree);
    expect(stampOf(c).via).toBe(stampOf(a).via);
  });

  test('POST /api/sessions/:id: a per-session board line is stamped the same way', async () => {
    process.env.CLAUDE_CODE_SESSION_ID = UUID_A;
    const sessionId = 'stamp-session';
    const res = await post(`/api/sessions/${sessionId}`, makeValidMessage({ session_id: sessionId }));
    expect(res.status).toBe(200);
    const stored = JSON.parse(lastLine(resolve(tempRoot, '_ops/swarm/sessions', sessionId, 'blackboard.jsonl')));
    expect(stampOf(stored).session).toBe(sha12(UUID_A));
    expect(Object.keys(stampOf(stored))).toEqual(['session', 'tree', 'via']);
  });

  test('a rejected message is still rejected, and nothing is written for it', async () => {
    const bbPath = resolve(tempRoot, '_ops/swarm/persistent/blackboard.jsonl');
    const before = readFileSync(bbPath, 'utf8');
    const msg = makeValidMessage();
    delete msg.from;
    const res = await post('/api/persistent', msg);
    expect(res.status).toBe(400);
    expect(readFileSync(bbPath, 'utf8')).toBe(before);
  });
});
