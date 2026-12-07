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
