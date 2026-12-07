// Adapter for the DAILY deck. Every call returns { ok, ... } and never throws,
// like adapters/scheduler.js; the deck shows an error inline.
//   GET  /api/daily-pages       — every Daily Page morning, newest first
//   POST /api/daily-pages/open  — open one morning's session in Claude desktop

export async function fetchMornings() {
  try {
    const res = await fetch('/api/daily-pages', { headers: { Accept: 'application/json' } });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) return { ok: false, error: data.error || `http ${res.status}` };
    return { ok: true, mornings: data.mornings || [] };
  } catch (err) {
    return { ok: false, error: err?.message ?? String(err) };
  }
}

export async function openMorning(session) {
  try {
    const res = await fetch('/api/daily-pages/open', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ session }),
    });
    const data = await res.json().catch(() => ({}));
    return { ok: res.ok, ...data };
  } catch (err) {
    return { ok: false, error: err?.message ?? String(err) };
  }
}
