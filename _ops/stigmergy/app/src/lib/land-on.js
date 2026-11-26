// land-on.js — bring one element into view and keep it there while the page
// above it is still growing.
//
// A scroll's players and frames mount lazily as they come near the screen
// (MakingCard LazyMount), and each one that loads above the target pushes it
// down. One scrollIntoView lands, then the page shifts and the target is gone.
// So landOn aligns, then watches the target's place for a few seconds and
// re-aligns whenever it has moved, stopping once it has stayed put for four
// seconds (a frame can take that long to load and report its height), the time
// is up, or the reader takes the wheel: his scroll always wins.
//
// The pure part (the address in the URL) is unit-tested; landOn itself needs a
// laid-out page and is checked in the running app.

export const SECTION_PARAM = 'section';

/** The section a URL asks to open on, or null. */
export function sectionFromSearch(search) {
  const v = new URLSearchParams(String(search || '')).get(SECTION_PARAM);
  return v && v.trim() ? v.trim() : null;
}

/** `search` with the section address set (or removed when id is null); other params kept, in order. */
export function searchWithSection(search, id) {
  const p = new URLSearchParams(String(search || ''));
  if (id) p.set(SECTION_PARAM, id); else p.delete(SECTION_PARAM);
  const s = p.toString();
  return s ? `?${s}` : '';
}

/**
 * Scroll `el` to sit `offset` px below the top of the window (by default two
 * fifths of the way down) and hold it there.
 * Returns a function that lets go. `settleMs` of no movement ends the hold;
 * `maxMs` ends it regardless.
 */
export function landOn(el, { offset = null, settleMs = 4000, maxMs = 20000, win = window } = {}) {
  if (!el || !win) return () => {};
  // Two fifths of the way down by default: the answer box in view, with the
  // players or pictures it asks about still showing above it.
  if (offset == null) offset = Math.max(90, Math.round((win.innerHeight || 600) * 0.4));
  let done = false;
  let lastMove = Date.now();
  const started = lastMove;
  const align = () => {
    const top = el.getBoundingClientRect().top;
    if (Math.abs(top - offset) > 2) { win.scrollBy(0, top - offset); lastMove = Date.now(); }
  };
  const stop = () => {
    if (done) return;
    done = true;
    win.clearInterval(timer);
    for (const ev of ['wheel', 'touchstart', 'keydown', 'mousedown']) win.removeEventListener(ev, stop, true);
  };
  const tick = () => {
    if (done) return;
    if (!el.isConnected) { stop(); return; }
    align();
    const now = Date.now();
    if (now - lastMove > settleMs || now - started > maxMs) stop();
  };
  for (const ev of ['wheel', 'touchstart', 'keydown', 'mousedown']) win.addEventListener(ev, stop, { capture: true, passive: true });
  const timer = win.setInterval(tick, 120);
  align();
  return stop;
}
