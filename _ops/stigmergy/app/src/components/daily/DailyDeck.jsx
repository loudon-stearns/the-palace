import React, { useCallback, useEffect, useState } from 'react';
import { Box, Button } from '../primitives.jsx';
import { fetchMornings, openMorning } from '../../adapters/daily-pages.js';

// The DAILY deck — the Daily Page discussion navigator (2026-12-07).
//
// One row a morning, newest first: the day, the page it sat with, and where
// it stands. Click a row and Claude desktop switches to that morning's Code
// session. The rows come from the dealer's navigator (`deal.py --mornings`),
// so a new morning shows up here as soon as its run has named itself
// "Daily Page · <Entry>"; nothing here is kept by hand.
//
// Open mornings are bright; put-away ones (sat, closed, let go, archived) are
// dim. An archived session still opens and stays archived (tried 2026-12-07).

function shortDay(iso) {
  const d = new Date(`${iso}T12:00:00`);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
}

function MorningRow({ m, opening, onOpen }) {
  const canOpen = Boolean(m.session);
  const dim = !m.open;
  return (
    <button
      type="button"
      data-testid="daily-row"
      data-session={m.session || ''}
      disabled={!canOpen}
      onClick={() => canOpen && onOpen(m.session)}
      title={canOpen ? 'Open this morning in Claude desktop' : 'No session was found for this morning'}
      style={{
        display: 'grid', gridTemplateColumns: '64px minmax(160px, 1.3fr) minmax(160px, 2fr)',
        columnGap: 12, width: '100%', textAlign: 'left',
        background: 'transparent', border: 'none', borderBottom: '1px solid var(--phosphor-dim)',
        padding: '6px 4px', fontFamily: 'var(--font-mono)', fontSize: 14,
        color: dim ? 'var(--phosphor-dim)' : 'var(--phosphor)',
        textShadow: dim ? 'none' : 'var(--glow)',
        cursor: canOpen ? 'pointer' : 'default',
      }}
    >
      <span>{shortDay(m.date)}</span>
      <span style={{ color: dim ? 'inherit' : 'var(--phosphor-white)' }}>
        {m.entry}{opening ? ' …' : ''}
      </span>
      <span style={{ fontSize: 12 }}>
        {m.standing}
        {m.archived ? ' · archived' : ''}
        {canOpen ? '' : ' · no session found'}
      </span>
    </button>
  );
}

export default function DailyDeck() {
  const [state, setState] = useState({ loading: true, mornings: [], error: null });
  const [opening, setOpening] = useState(null);
  const [note, setNote] = useState(null);

  const load = useCallback(async () => {
    setState((s) => ({ ...s, loading: true }));
    const r = await fetchMornings();
    setState({ loading: false, mornings: r.ok ? r.mornings : [], error: r.ok ? null : r.error });
  }, []);

  useEffect(() => { load(); }, [load]);

  const open = useCallback(async (session) => {
    setOpening(session);
    setNote(null);
    const r = await openMorning(session);
    setOpening(null);
    if (!r.ok) setNote(`Could not open it: ${r.error || 'unknown error'}`);
  }, []);

  const openCount = state.mornings.filter((m) => m.open).length;
  const title = state.loading ? 'DAILY PAGE · reading the mornings…'
    : `DAILY PAGE · ${state.mornings.length} mornings, ${openCount} still open · click one to open it in Claude`;

  return (
    <div data-testid="daily-deck" style={{ width: '100%' }}>
      <Box title={title}>
        <div style={{ display: 'flex', gap: 10, alignItems: 'center', marginBottom: 8 }}>
          <Button onClick={load} disabled={state.loading}>reload</Button>
          {note ? <span style={{ color: 'var(--error)', fontSize: 13 }}>{note}</span> : null}
        </div>
        {state.error ? (
          <div data-testid="daily-error" style={{ color: 'var(--error)', fontSize: 13 }}>{state.error}</div>
        ) : null}
        {!state.loading && !state.error && state.mornings.length === 0 ? (
          <div style={{ color: 'var(--phosphor-dim)' }}>No Daily Page mornings yet.</div>
        ) : null}
        {state.mornings.map((m) => (
          <MorningRow key={`${m.date}·${m.entry}·${m.session || ''}`} m={m}
            opening={opening && opening === m.session} onOpen={open} />
        ))}
      </Box>
    </div>
  );
}
