// server/daily-pages.js — the DAILY deck's two jobs: list the Daily Page
// mornings, and open one morning's Claude desktop session.
//
// The list is not kept here. It is the dealer's navigator,
// `deal.py --mornings --all --json` (_ops/daily-page/README.md § Running the
// tools), which already reads each morning's session id from the app's own
// session records on this Mac. One source of truth: STIGMERGY only asks it.
//
// Opening a morning hands the app a `claude://` link with macOS `open`, the
// way GET /api/open hands a file to its app. The link format is the app's,
// undocumented, seen working on 2026-12-07 (Claude desktop 18.35363.2) for an
// open session and for an archived one, which stayed archived. If an app
// update changes it, SESSION_LINK below is the one line to fix.

import { execFile } from 'node:child_process';
import { resolve } from 'node:path';

export const SESSION_LINK = 'claude://claude.ai/epitaxy/';

// A Code session's id, as the app's records and the dealer give it.
const SESSION_ID = /^local_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;

export function isSessionId(id) {
  return typeof id === 'string' && SESSION_ID.test(id);
}

// The link that opens a session in Claude desktop, or null for anything that
// is not a session id (so nothing else can ride into `open`).
export function sessionLink(id) {
  return isSessionId(id) ? SESSION_LINK + id : null;
}

/**
 * Ask the dealer for every morning, newest first.
 * Resolves { ok: true, mornings: [...] } or { ok: false, error } — never throws.
 * opts.execFileImpl stands in for child_process.execFile in tests.
 */
export function readMornings({ palaceRoot, execFileImpl = execFile, pythonBin = 'python3' } = {}) {
  const dealer = resolve(palaceRoot, '_ops/daily-page/deal.py');
  return new Promise((done) => {
    execFileImpl(pythonBin, [dealer, '--mornings', '--all', '--json'],
      { timeout: 30000, maxBuffer: 8 * 1024 * 1024 },
      (err, stdout, stderr) => {
        if (err) {
          done({ ok: false, error: `the dealer failed: ${String(stderr || err.message).trim()}` });
          return;
        }
        let rows;
        try { rows = JSON.parse(stdout); } catch (e) {
          done({ ok: false, error: `the dealer's answer was not JSON: ${e.message}` });
          return;
        }
        if (!Array.isArray(rows)) {
          done({ ok: false, error: 'the dealer did not return a list' });
          return;
        }
        done({ ok: true, mornings: rows });
      });
  });
}

/**
 * Open one session in Claude desktop. Resolves { ok, status, error? }.
 * Refuses anything that is not a session id; only macOS has the app.
 */
export function openSession(id, { execFileImpl = execFile, platform = process.platform } = {}) {
  const link = sessionLink(id);
  if (!link) return Promise.resolve({ ok: false, status: 400, error: 'not a session id' });
  if (platform !== 'darwin') {
    return Promise.resolve({ ok: false, status: 501, error: 'Claude desktop links open only on the Mac' });
  }
  return new Promise((done) => {
    execFileImpl('open', [link], (err) => {
      done(err ? { ok: false, status: 500, error: `open failed: ${err.message}` } : { ok: true, status: 200, link });
    });
  });
}
