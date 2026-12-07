// The DAILY deck's routes through the real middleware: the list passes through,
// opening takes a JSON body, and the request guard keeps another web page from
// making this Mac run `open`. Both impls are injected via opts.

import { describe, test, expect, afterEach } from 'vitest';
import http from 'node:http';
import request from 'supertest';
import { listen, closeAll } from '../helpers/loopback.js';
import { blackboardMiddleware } from '../../server/middleware.js';

const ID = 'local_9ffe1090-924f-4522-994d-a8cd65303818';

function makeServer(opts = {}) {
  const plugin = blackboardMiddleware('/nonexistent-palace', opts);
  const handlers = [];
  plugin.configureServer({ middlewares: { use: (fn) => handlers.push(fn) } });
  return http.createServer((req, res) => {
    let i = 0;
    const next = () => {
      if (i >= handlers.length) { res.statusCode = 404; res.end('nf'); return; }
      handlers[i++](req, res, next);
    };
    next();
  });
}

afterEach(async () => { await closeAll(); });

describe('GET /api/daily-pages', () => {
  test('200 + the dealer\'s mornings', async () => {
    const dailyPagesReadImpl = async () => ({ ok: true, mornings: [{ date: '2026-12-07', entry: 'X', session: ID }] });
    const res = await request(await listen(makeServer({ dailyPagesReadImpl }))).get('/api/daily-pages');
    expect(res.status).toBe(200);
    expect(res.body.mornings[0].session).toBe(ID);
  });

  test('500 when the dealer fails', async () => {
    const dailyPagesReadImpl = async () => ({ ok: false, error: 'the dealer failed: boom' });
    const res = await request(await listen(makeServer({ dailyPagesReadImpl }))).get('/api/daily-pages');
    expect(res.status).toBe(500);
    expect(res.body.error).toMatch(/boom/);
  });
});

describe('POST /api/daily-pages/open', () => {
  test('passes the session id to the opener', async () => {
    let seen;
    const dailyPagesOpenImpl = async (id) => { seen = id; return { ok: true, status: 200 }; };
    const res = await request(await listen(makeServer({ dailyPagesOpenImpl })))
      .post('/api/daily-pages/open').set('Content-Type', 'application/json').send({ session: ID });
    expect(res.status).toBe(200);
    expect(seen).toBe(ID);
  });

  test('400 on malformed JSON', async () => {
    const res = await request(await listen(makeServer({ dailyPagesOpenImpl: async () => ({ ok: true }) })))
      .post('/api/daily-pages/open').set('Content-Type', 'application/json').send('{nope');
    expect(res.status).toBe(400);
  });

  test('refused when another site asks', async () => {
    let ran = false;
    const dailyPagesOpenImpl = async () => { ran = true; return { ok: true, status: 200 }; };
    const res = await request(await listen(makeServer({ dailyPagesOpenImpl })))
      .post('/api/daily-pages/open')
      .set('Content-Type', 'application/json')
      .set('Origin', 'https://example.com')
      .send({ session: ID });
    expect(res.status).toBe(403);
    expect(ran).toBe(false);
  });
});
