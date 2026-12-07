// server/api/daily-pages.js — the DAILY deck's endpoints.
//   GET  /api/daily-pages       — every Daily Page morning, newest first (the dealer's navigator)
//   POST /api/daily-pages/open  { session } — open that morning's session in Claude desktop
//
// Opening is a POST, so the request guard holds it to this server's own pages
// (server/request-guard.js): another web page cannot make this Mac run `open`.
// Both impls are injectable via opts for the route tests.

import { jsonResponse, readBody } from '../http.js';
import { readMornings, openSession } from '../daily-pages.js';

export async function dailyPagesRoutes(ctx) {
  const { req, res, palaceRoot, urlPath, method, opts } = ctx;

  if (urlPath === '/api/daily-pages' && method === 'GET') {
    const read = opts.dailyPagesReadImpl || readMornings;
    const result = await read({ palaceRoot });
    jsonResponse(res, result.ok ? 200 : 500, result);
    return true;
  }

  if (urlPath === '/api/daily-pages/open' && method === 'POST') {
    const bodyText = await readBody(req, res);
    if (bodyText === null) return true; // 413 already sent
    let body;
    try { body = JSON.parse(bodyText || '{}'); } catch (e) {
      jsonResponse(res, 400, { ok: false, error: `malformed JSON: ${e.message}` });
      return true;
    }
    const open = opts.dailyPagesOpenImpl || openSession;
    const result = await open(body.session);
    jsonResponse(res, result.status || (result.ok ? 200 : 500), result);
    return true;
  }

  return false;
}
