import React from 'react';
import EntryBody from '../state/EntryBody.jsx';

// The door to a page's site, above the folded Now. Loudon, 2026-12-03, asked
// whether the deck should show the site link above the folded Now: "Yes, lift
// it out". Now stays folded (his 2026-10-18 choice); only the door comes out.
// The words are the generator's own (scroll-file.js siteDoorText, the line Now
// opens with), handed over by readScroll as `now.site`, so the deck keeps no
// second address. A page with no site, and the public read view (a loopback
// address opens nothing there), show nothing.
export default function SiteDoor({ site, isPublic = false, onNavigate }) {
  if (isPublic || !site || typeof site.text !== 'string' || !site.text) return null;
  return (
    <div
      data-testid="scroll-site-door"
      data-url={site.url}
      style={{
        border: '1px solid var(--phosphor-dim)', borderLeft: '3px double var(--phosphor)',
        padding: '2px 10px', margin: '0 0 8px', fontSize: 12, lineHeight: 1.5,
        background: 'var(--phosphor-deep)',
      }}
    >
      <EntryBody body={site.text} onNavigate={onNavigate} />
    </div>
  );
}
