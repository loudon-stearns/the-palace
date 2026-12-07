// What a DAILY deck row shows beside its day, page and standing: the four
// other fields of the dealer's navigator (`deal.py --mornings --json`).
//
//   asks   — `needs`: what the morning's run says it waits on. The one that
//            asks for something, so the deck draws it brightest.
//   last   — `last`: the run's own last words. The run's claim and no more
//            (_ops/daily-page/README.md); nothing checked them.
//   made   — `made`: what the sit made, as recorded with its verdict.
//   roughs — `roughs`: how many rough files sit in the morning's folder, which
//            git does not keep. Zero can mean "not read" (the dealer reads a
//            folder only while it is on the morning's branch), so zero claims
//            nothing and is not drawn.
//
// `asks` and `last` are kept only for a morning still open and not done, the
// dealer's own rule (mornings_lines in deal.py): once a morning is sat,
// closed or let go, its run's last words are stale. Last words the same as
// what it asks are shown once, as the ask (4 of the 6 asking mornings on
// 2026-12-07). `made` and `roughs` show whenever they are there. A row with
// none of them gets all nulls.

export function rowNotes(m = {}) {
  const live = Boolean(m.open && !m.done);
  const text = (v) => (typeof v === 'string' && v.trim() ? v.trim() : null);
  const count = Number.isInteger(m.roughs) && m.roughs > 0 ? m.roughs : null;
  const asks = live ? text(m.needs) : null;
  const last = live ? text(m.last) : null;
  return {
    asks,
    last: last && last !== asks ? last : null,
    made: text(m.made),
    roughs: count,
  };
}

// Which rows the deck hides until asked (Loudon, 2026-12-07: "hide archived
// discussions by default and have a button to reveal them"). A row is hidden
// when its session is archived AND the morning is not open. The dealer keeps
// a morning open while work he has not let go sits on its branch or in its
// folder, even after its session is archived, and that work must stay in
// view. On 2026-12-07 this hid the same 39 rows as `archived` alone.
export function isHidden(m = {}) {
  return Boolean(m.archived && !m.open);
}

// The deck's title. The count is always every morning, hidden ones included,
// and the title says how many are hidden while they are.
export function deckTitle(mornings = [], revealed = false) {
  const open = mornings.filter((m) => m.open).length;
  const hidden = mornings.filter(isHidden).length;
  const held = hidden && !revealed ? ` · ${hidden} archived hidden` : '';
  const n = mornings.length;
  return `DAILY PAGE · ${n} morning${n === 1 ? '' : 's'}, ${open} still open${held} · click one to open it in Claude`;
}

// The reveal button's words: it always names how many it holds.
export function toggleLabel(hidden, revealed) {
  return revealed ? `hide ${hidden} archived` : `show ${hidden} archived`;
}
