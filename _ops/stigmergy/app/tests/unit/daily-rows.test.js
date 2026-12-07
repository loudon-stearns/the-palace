// The DAILY deck's row notes: which of the dealer's four extra fields a row
// shows, and that a row with none of them renders as it did before.

import { describe, test, expect } from 'vitest';
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { rowNotes, isHidden, deckTitle, toggleLabel } from '../../src/lib/daily-rows.js';
import { MorningRow, ArchivedToggle } from '../../src/components/daily/DailyDeck.jsx';

const ID = 'local_9ffe1090-924f-4522-994d-a8cd65303818';
const base = { date: '2026-12-07', entry: 'Sentry', standing: 'talked, no verdict', session: ID,
  open: true, done: false, archived: false, made: null, roughs: 0, last: null, needs: null };

const row = (m) => renderToStaticMarkup(React.createElement(MorningRow, { m, opening: false, onOpen: () => {} }));

describe('rowNotes', () => {
  test('an open morning keeps what it asks and its last words', () => {
    expect(rowNotes({ ...base, needs: 'pick a tempo', last: 'sweep finished' }))
      .toEqual({ asks: 'pick a tempo', last: 'sweep finished', made: null, roughs: null });
  });

  test('last words the same as the ask are shown once, as the ask', () => {
    const n = rowNotes({ ...base, needs: 'how do you feel?', last: 'how do you feel?' });
    expect(n.asks).toBe('how do you feel?');
    expect(n.last).toBeNull();
  });

  test('a morning that is done drops asks and last words, as the dealer does', () => {
    const n = rowNotes({ ...base, done: true, needs: 'pick a tempo', last: 'sweep finished', made: 'a sketch' });
    expect(n).toEqual({ asks: null, last: null, made: 'a sketch', roughs: null });
    expect(rowNotes({ ...base, open: false, needs: 'x', last: 'y' }).asks).toBeNull();
  });

  test('roughs only above zero; blank text is nothing', () => {
    expect(rowNotes({ ...base, roughs: 107 }).roughs).toBe(107);
    expect(rowNotes({ ...base, roughs: 0 }).roughs).toBeNull();
    expect(rowNotes({ ...base, made: '  ', last: '' })).toEqual({ asks: null, last: null, made: null, roughs: null });
  });
});

describe('MorningRow', () => {
  test('a row with none of the four has no notes', () => {
    const html = row(base);
    expect(html).toContain('Sentry');
    expect(html).not.toMatch(/daily-(asks|last|made|roughs)/);
  });

  test('a row shows each note, the whole text on hover, inside the one button', () => {
    const long = 'render watcher timed out; sweep finished, nothing missed, and a long tail of words after that';
    const html = row({ ...base, needs: 'your word on the tempo', last: long, made: 'Projects/X/proofs/a.wav', roughs: 3 });
    expect(html).toContain('data-testid="daily-asks"');
    expect(html).toContain(`title="its last word: ${long}"`);
    expect(html).toContain('data-testid="daily-made"');
    expect(html).toContain(' · 3 roughs');
    expect(html.match(/<button/g)).toHaveLength(1);
  });
});

describe('hiding archived mornings', () => {
  const live = { ...base };                                       // open, not archived
  const away = { ...base, open: false, done: true, archived: true }; // archived and put away
  const held = { ...base, open: true, archived: true };              // archived but work still held

  test('a row is hidden only when archived and not open', () => {
    expect(isHidden(away)).toBe(true);
    expect(isHidden(live)).toBe(false);
    expect(isHidden(held)).toBe(false);
    expect(isHidden({ ...base, open: false, archived: false })).toBe(false);
  });

  test('the title counts every morning and says how many are hidden', () => {
    const rows = [live, away, away, held];
    expect(deckTitle(rows, false)).toBe('DAILY PAGE · 4 mornings, 2 still open · 2 archived hidden · click one to open it in Claude');
    expect(deckTitle(rows, true)).toBe('DAILY PAGE · 4 mornings, 2 still open · click one to open it in Claude');
    expect(deckTitle([live], false)).toBe('DAILY PAGE · 1 morning, 1 still open · click one to open it in Claude');
  });

  test('the button names its count both ways, and is absent with nothing hidden', () => {
    expect(toggleLabel(39, false)).toBe('show 39 archived');
    expect(toggleLabel(39, true)).toBe('hide 39 archived');
    const html = renderToStaticMarkup(React.createElement(ArchivedToggle, { hidden: 39, revealed: false, onToggle: () => {} }));
    expect(html).toContain('show 39 archived');
    expect(html).toContain('data-revealed="false"');
    expect(renderToStaticMarkup(React.createElement(ArchivedToggle, { hidden: 0, revealed: false, onToggle: () => {} }))).toBe('');
  });
});
