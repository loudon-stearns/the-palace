// The DAILY deck's server module: the link is built in one place, only a real
// session id reaches `open`, and the dealer's list is read as JSON. execFile is
// injected, so nothing here runs python or opens the app.

import { describe, test, expect } from 'vitest';
import { SESSION_LINK, isSessionId, sessionLink, readMornings, openSession } from '../../server/daily-pages.js';

const ID = 'local_9ffe1090-924f-4522-994d-a8cd65303818';

describe('sessionLink', () => {
  test('builds the app link from the one prefix', () => {
    expect(SESSION_LINK).toBe('claude://claude.ai/epitaxy/');
    expect(sessionLink(ID)).toBe(`claude://claude.ai/epitaxy/${ID}`);
  });

  test('refuses anything that is not a session id', () => {
    for (const bad of [undefined, null, '', 'local_', '9ffe1090-924f-4522-994d-a8cd65303818',
      `${ID} --args`, `${ID}/../x`, 'https://example.com', `local_${'z'.repeat(36)}`]) {
      expect(isSessionId(bad)).toBe(false);
      expect(sessionLink(bad)).toBeNull();
    }
  });
});

describe('readMornings', () => {
  test('asks the dealer for every morning as JSON', async () => {
    let call;
    const execFileImpl = (bin, args, opts, cb) => {
      call = { bin, args };
      cb(null, JSON.stringify([{ date: '2026-12-07', entry: 'X', session: ID, open: true }]), '');
    };
    const r = await readMornings({ palaceRoot: '/palace', execFileImpl });
    expect(call.bin).toBe('python3');
    expect(call.args).toEqual(['/palace/_ops/daily-page/deal.py', '--mornings', '--all', '--json']);
    expect(r).toEqual({ ok: true, mornings: [{ date: '2026-12-07', entry: 'X', session: ID, open: true }] });
  });

  test('a failed dealer comes back as an error, not a throw', async () => {
    const execFileImpl = (bin, args, opts, cb) => cb(new Error('exit 2'), '', 'deal.py: main checkout is off main');
    const r = await readMornings({ palaceRoot: '/palace', execFileImpl });
    expect(r.ok).toBe(false);
    expect(r.error).toMatch(/off main/);
  });

  test('an answer that is not JSON comes back as an error', async () => {
    const execFileImpl = (bin, args, opts, cb) => cb(null, 'Daily Page mornings still open: 2', '');
    expect((await readMornings({ palaceRoot: '/palace', execFileImpl })).ok).toBe(false);
  });
});

describe('openSession', () => {
  test('hands the link to macOS open', async () => {
    let call;
    const execFileImpl = (bin, args, cb) => { call = { bin, args }; cb(null); };
    const r = await openSession(ID, { execFileImpl, platform: 'darwin' });
    expect(call).toEqual({ bin: 'open', args: [`claude://claude.ai/epitaxy/${ID}`] });
    expect(r.ok).toBe(true);
  });

  test('never runs open for a bad id', async () => {
    let ran = false;
    const r = await openSession('not-an-id', { execFileImpl: () => { ran = true; }, platform: 'darwin' });
    expect(ran).toBe(false);
    expect(r.status).toBe(400);
  });

  test('says so off the Mac', async () => {
    const r = await openSession(ID, { execFileImpl: () => {}, platform: 'linux' });
    expect(r.status).toBe(501);
  });
});
