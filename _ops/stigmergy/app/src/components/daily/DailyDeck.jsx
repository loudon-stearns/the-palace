import React, { useCallback, useEffect, useState } from 'react';
import { Box, Button } from '../primitives.jsx';
import { fetchMornings, openMorning } from '../../adapters/daily-pages.js';
import { rowNotes, isHidden, deckTitle, toggleLabel } from '../../lib/daily-rows.js';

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
//
// Under a row, when the dealer has them (lib/daily-rows.js says which and
// when): IT ASKS, in amber; ITS LAST WORD, the run's own closing words, the
// run's claim and no more; what the sit MADE. The labels are the printed
// navigator's (mornings_lines in deal.py), so the two read the same. Each is cut to one line, the whole text on
// hover. The rough files in its folder are a count after the standing. A row
// with none of these looks as before, and the whole row is still one click.
//
// Archived mornings that are not open are hidden until the button beside
// reload shows them (lib/daily-rows.js, isHidden). The list is fetched whole
// once and filtered here; the choice is not remembered, so a reload of the
// page hides them again.

function shortDay(iso) {
  const d = new Date(`${iso}T12:00:00`);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
}

// One note under a row: a label and free text cut to one line, the whole
// text on hover. `strong` is for what the morning asks.
function Note({ label, text, strong, testId }) {
  return (
    <span
      data-testid={testId}
      title={`${label}: ${text}`}
      style={{
        display: 'block', minWidth: 0, overflow: 'hidden', whiteSpace: 'nowrap', textOverflow: 'ellipsis',
        fontSize: 12,
        color: strong ? 'var(--warn)' : 'var(--phosphor-dim)',
        textShadow: strong ? 'var(--glow)' : 'none',
      }}
    >
      <span style={{ textTransform: 'uppercase', letterSpacing: '.05em' }}>{label}:</span> {text}
    </span>
  );
}

export function MorningRow({ m, opening, onOpen }) {
  const canOpen = Boolean(m.session);
  const dim = !m.open;
  const notes = rowNotes(m);
  const hasNotes = notes.asks || notes.last || notes.made;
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
        columnGap: 12, rowGap: 2, width: '100%', textAlign: 'left',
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
        {notes.roughs ? (
          <span data-testid="daily-roughs" title={`${notes.roughs} rough file(s) in its folder, which git does not keep: removing the folder deletes them`}>
            {` · ${notes.roughs} rough${notes.roughs === 1 ? '' : 's'}`}
          </span>
        ) : null}
        {m.archived ? ' · archived' : ''}
        {canOpen ? '' : ' · no session found'}
      </span>
      {hasNotes ? (
        <span style={{ gridColumn: '2 / -1', minWidth: 0, display: 'flex', flexDirection: 'column', gap: 1 }}>
          {notes.asks ? <Note testId="daily-asks" label="it asks" text={notes.asks} strong /> : null}
          {notes.last ? <Note testId="daily-last" label="its last word" text={notes.last} /> : null}
          {notes.made ? <Note testId="daily-made" label="made" text={notes.made} /> : null}
        </span>
      ) : null}
    </button>
  );
}

// The button that shows and hides the archived mornings; none when there are none.
export function ArchivedToggle({ hidden, revealed, onToggle }) {
  if (!hidden) return null;
  return (
    <span data-testid="daily-archived-toggle" data-revealed={revealed ? 'true' : 'false'}>
      <Button onClick={onToggle}>{toggleLabel(hidden, revealed)}</Button>
    </span>
  );
}

export default function DailyDeck() {
  const [state, setState] = useState({ loading: true, mornings: [], error: null });
  const [opening, setOpening] = useState(null);
  const [note, setNote] = useState(null);
  const [revealed, setRevealed] = useState(false);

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

  const hiddenCount = state.mornings.filter(isHidden).length;
  const shown = revealed ? state.mornings : state.mornings.filter((m) => !isHidden(m));
  const title = state.loading ? 'DAILY PAGE · reading the mornings…' : deckTitle(state.mornings, revealed);

  return (
    <div data-testid="daily-deck" style={{ width: '100%' }}>
      <Box title={title}>
        <div style={{ display: 'flex', gap: 10, alignItems: 'center', marginBottom: 8 }}>
          <Button onClick={load} disabled={state.loading}>reload</Button>
          <ArchivedToggle hidden={hiddenCount} revealed={revealed} onToggle={() => setRevealed((r) => !r)} />
          {note ? <span style={{ color: 'var(--error)', fontSize: 13 }}>{note}</span> : null}
        </div>
        {state.error ? (
          <div data-testid="daily-error" style={{ color: 'var(--error)', fontSize: 13 }}>{state.error}</div>
        ) : null}
        {!state.loading && !state.error && state.mornings.length === 0 ? (
          <div style={{ color: 'var(--phosphor-dim)' }}>No Daily Page mornings yet.</div>
        ) : null}
        {shown.map((m) => (
          <MorningRow key={`${m.date}·${m.entry}·${m.session || ''}`} m={m}
            opening={opening && opening === m.session} onOpen={open} />
        ))}
      </Box>
    </div>
  );
}
