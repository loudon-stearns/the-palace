import React, { useEffect, useRef, useState } from 'react';
import EntryBody from '../state/EntryBody.jsx';
import ArtifactSlot from '../ArtifactSlot.jsx';
import EquationBlock from '../EquationBlock.jsx';
import TableBlock from '../TableBlock.jsx';
import Linkify from '../../lib/linkify.jsx';
import { sectionState } from '../../lib/scroll-answers.js';
import { layoutLight, foldLine, filesLine, FILES_FOLD_OVER } from '../../lib/card-pictures.js';
import { basenameOf } from '../../lib/artifact.js';
import { FileMarks, SectionAnswer, useReviewDraft } from './SectionReview.jsx';

// MakingCard — one made thing on a project's trail, played the way the
// Trickster card played it the day it shipped (2026-10-13; Loudon: "a showcase
// of the past as an interactive view … one beautiful entry after another").
//
// Three rules keep a long trail light:
//   1. The card's media mount only when the card is near the viewport
//      (LazyMount, an IntersectionObserver with a screen of margin) and
//      unmount again when it is far behind you. The prose stays.
//   2. Everything plays in place, through the same ArtifactSlot a TRICKSTER
//      card uses: images and audio, and web pages too, which run right there
//      in the scroll (2026-10-18; Loudon: "play there instead of having to
//      open new pages"). A web page is the heavy one, so it gets a tighter
//      LazyMount of its own: it loads as it nears the screen and unloads once
//      you have scrolled past, so only the pieces you are looking at run.
//   3. A section with no board message behind it falls back to its own prose
//      and whatever links lift, which is what the trail showed before.
//   4. A card shows the pictures meant for the reader and folds the rest
//      behind one line (lib/card-pictures.js): a steward's checking
//      screenshots are listed so they commit, not so they are looked at.
//      A picture is never drawn taller than PICTURE_MAX, so an upright phone
//      screenshot reads as a phone and not as a 2,000 px column. The files a
//      card can only link (scripts, numbers) come last, a line each in one
//      list, and a long list folds too.

export function LazyMount({ children, placeholderHeight = 120, margin = '900px' }) {
  const ref = useRef(null);
  const [near, setNear] = useState(typeof IntersectionObserver === 'undefined');
  const [height, setHeight] = useState(placeholderHeight);
  useEffect(() => {
    if (typeof IntersectionObserver === 'undefined' || !ref.current) return undefined;
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (e.isIntersecting) setNear(true);
        else if (ref.current) { const h = ref.current.getBoundingClientRect().height; if (h > 0) setHeight(h); setNear(false); }
      }
    }, { rootMargin: margin });
    io.observe(ref.current);
    return () => io.disconnect();
  }, [margin]);
  return <div ref={ref} data-testid="lazy-mount" data-near={near ? 'true' : 'false'} style={near ? undefined : { minHeight: height }}>{near ? children : null}</div>;
}

// A heavy artifact (a web page, video or pdf) mounts only while it is within
// HEAVY_MARGIN of the screen. The placeholder holds the frame's height while it
// is away, so scrolling never jumps. A web page that does not report its own
// height (rich:height) gets PIECE_HEIGHT, the rich face's size for the same
// case; a TRICKSTER card's 480 cut the Dissolutions proofs off above their
// curve and knob.
const HEAVY_MARGIN = '300px';
const PIECE_HEIGHT = 800;
const FRAME_PLACEHOLDER = PIECE_HEIGHT + 60;

function HeavyArtifact({ artifact, under }) {
  return (
    <div data-testid="heavy-artifact" data-artifact-path={artifact.path}>
      <LazyMount margin={HEAVY_MARGIN} placeholderHeight={FRAME_PLACEHOLDER}>
        <ArtifactSlot payload={{ artifacts: [artifact] }} frameHeight={PIECE_HEIGHT} />
      </LazyMount>
      {/* Outside the LazyMount: the marks stay when the frame unloads. */}
      {under ? under(artifact) : null}
    </div>
  );
}

const dim = { color: 'var(--phosphor-dim)', textShadow: 'none', fontSize: 11 };

// The folded pictures: one line saying how many and what they are, and a
// button that opens them in place. Closed, none of them load.
function FoldedPictures({ folded, marked, under }) {
  const [open, setOpen] = useState(false);
  if (!folded.length) return null;
  return (
    <div data-testid="folded-pictures" data-open={open ? 'true' : 'false'} data-count={folded.length} style={{ marginTop: 8 }}>
      <button
        type="button"
        data-testid="folded-pictures-toggle"
        aria-expanded={open}
        onClick={() => setOpen((v) => !v)}
        style={{ ...dim, background: 'none', border: '1px dashed var(--phosphor-dim)', padding: '3px 10px', fontFamily: 'var(--font-mono)', cursor: 'pointer', borderRadius: 0 }}
      >
        {open ? '▾' : '▸'} {foldLine(folded, marked)} · {open ? 'fold away' : 'show'}
      </button>
      {open ? <ArtifactSlot payload={{ artifacts: folded }} under={under} imageMaxHeight={PICTURE_MAX} /> : null}
    </div>
  );
}

// The tallest a picture is drawn on the trail: most of a screen, so it is seen
// whole. Its ↗ open chip still opens the file at full size.
const PICTURE_MAX = '80vh';

// The files a card can only link: one list, a line each (name, then what the
// steward said it is). More than FILES_FOLD_OVER and the list folds behind one
// line. A click opens the file in its own app and the deck stays put.
function FileRows({ files, testid, rowTestid, top = 0, label = null }) {
  const openFile = (path) => (e) => { e.preventDefault(); fetch(`/api/open?path=${encodeURIComponent(path)}`).catch(() => {}); };
  return (
    <div data-testid={testid} style={{ marginTop: top, border: '1px solid var(--phosphor-dim)', background: 'var(--phosphor-deep)', padding: '6px 10px', display: 'grid', gap: 3, fontFamily: 'var(--font-mono)', fontSize: 12 }}>
      {label ? <div style={{ ...dim, textTransform: 'uppercase', letterSpacing: '.06em' }}>{label}</div> : null}
      {files.map((a) => (
        <div key={a.path} data-testid={rowTestid} data-artifact-path={a.path} style={{ display: 'flex', gap: 10, alignItems: 'baseline', flexWrap: 'wrap' }}>
          <a href={`/api/open?path=${encodeURIComponent(a.path)}`} onClick={openFile(a.path)} title="open in its own app" style={{ color: 'var(--ansi-bright-cyan)', textShadow: 'var(--glow)', textDecoration: 'underline', wordBreak: 'break-all' }}>↗ {basenameOf(a.path)}</a>
          {a.caption ? <span style={{ color: 'var(--phosphor-dim)', textShadow: 'none', maxWidth: '78ch' }}>{a.caption}</span> : null}
        </div>
      ))}
    </div>
  );
}

// A page of words a steward listed for Loudon to read (a .md). Never
// folded: a line of its own, above the working files.
function ReadingFiles({ files }) {
  if (!files.length) return null;
  return <FileRows files={files} testid="reading-files" rowTestid="reading-file" top={8} label="to read" />;
}

function WorkingFiles({ files }) {
  const [open, setOpen] = useState(false);
  if (!files.length) return null;
  const folds = files.length > FILES_FOLD_OVER;
  const list = <FileRows files={files} testid="working-files-list" rowTestid="working-file" top={folds ? 6 : 0} />;
  return (
    <div data-testid="working-files" data-count={files.length} data-open={!folds || open ? 'true' : 'false'} style={{ marginTop: 8 }}>
      {folds ? (
        <button
          type="button"
          data-testid="working-files-toggle"
          aria-expanded={open}
          onClick={() => setOpen((v) => !v)}
          style={{ ...dim, background: 'none', border: '1px dashed var(--phosphor-dim)', padding: '3px 10px', fontFamily: 'var(--font-mono)', cursor: 'pointer', borderRadius: 0 }}
        >
          {open ? '▾' : '▸'} {filesLine(files)} · {open ? 'fold away' : 'show'}
        </button>
      ) : null}
      {!folds || open ? list : null}
    </div>
  );
}
const prose = { whiteSpace: 'pre-wrap', wordBreak: 'break-word', maxWidth: '78ch', fontFamily: 'var(--font-mono)', fontSize: 13, color: 'var(--phosphor)', marginTop: 6 };

// `review` is the scroll's word on answering: { home, stale, onAnswered }, or
// null where nothing can be written (the public read view). A section takes
// marks only on files its own text links, since the answer is kept in that
// text and fingerprints those files.
export default function MakingCard({ spec, index, refIndex, onNavigate, review = null }) {
  const sid = spec.id || 'free';
  const canReview = !!(review && spec.id);
  const draft = useReviewDraft(review ? review.home : '', sid);
  const own = new Set(spec.ownPaths || []);
  const under = canReview ? (a) => (own.has(a.path) ? <FileMarks path={a.path} review={draft} /> : null) : undefined;
  const stale = (canReview && review.stale && review.stale[spec.id]) || [];
  const base = canReview ? sectionState({ id: spec.id, body: spec.sectionBody || '', artifacts: (spec.ownPaths || []).map((path) => ({ path })) }) : null;
  const state = base === 'answered' && stale.length ? 'earlier' : base;
  const foot = canReview && (own.size > 0 || spec.question || (spec.answers || []).length) ? (
    <SectionAnswer home={review.home} section={spec.id} question={spec.question} answers={spec.answers || []} state={state} stale={stale} review={draft} onAnswered={review.onAnswered} />
  ) : null;
  const { shown, folded, marked, reading, files } = layoutLight(spec.artifacts.light);
  const media = (
    <>
      {shown.length ? <ArtifactSlot payload={{ artifacts: shown }} under={under} imageMaxHeight={PICTURE_MAX} /> : null}
      <FoldedPictures folded={folded} marked={marked} under={under} />
      {spec.artifacts.heavy.length ? (
        <div style={{ marginTop: 8, display: 'grid', gap: 6 }}>
          {spec.artifacts.heavy.map((a) => <HeavyArtifact key={a.path} artifact={a} under={under} />)}
        </div>
      ) : null}
      <ReadingFiles files={reading} />
      <WorkingFiles files={files} />
    </>
  );

  if (!spec.fromMessage) {
    return (
      <div data-testid={spec.id ? `scroll-entry-${spec.id}` : undefined} data-card="prose" style={{ borderLeft: spec.id ? '2px solid var(--phosphor-dim)' : 'none', paddingLeft: spec.id ? 10 : 0 }}>
        {spec.heading ? <div style={{ color: 'var(--phosphor-white)', textShadow: 'var(--glow)', fontSize: 14, marginBottom: 4 }}>{spec.heading}</div> : null}
        <EntryBody body={spec.prose} index={index} refIndex={refIndex} onNavigate={onNavigate} />
        <LazyMount>{media}</LazyMount>
        {foot}
        {spec.footer ? <div style={{ ...dim, fontSize: 10, marginTop: 4, letterSpacing: '.04em' }}>{spec.footer}</div> : null}
      </div>
    );
  }

  return (
    <div data-testid={`scroll-entry-${sid}`} data-card="message" style={{ border: '1px solid var(--phosphor-dim)', background: 'var(--phosphor-deep)', padding: '10px 12px' }}>
      {spec.heading ? <div style={dim}>{spec.heading}</div> : null}
      {spec.headline ? <div data-testid="card-headline" style={{ color: 'var(--phosphor-white)', textShadow: 'var(--glow)', fontSize: 15, marginTop: 2 }}>{spec.headline}</div> : null}
      {spec.ground ? <div data-testid="card-orientation" style={{ ...dim, marginTop: 2 }}>{spec.ground}</div> : null}
      {spec.catchup ? <div style={{ ...prose, color: 'var(--phosphor-dim)', textShadow: 'none', fontStyle: 'italic' }}><Linkify text={spec.catchup} /></div> : null}
      {spec.prose ? <div style={prose}><Linkify text={spec.prose} /></div> : null}
      <LazyMount>
        <EquationBlock payload={spec.payload} />
        <TableBlock payload={spec.payload} />
        {media}
      </LazyMount>
      {spec.leftRough ? <div style={{ ...prose, color: 'var(--warn)', textShadow: 'none' }}><span style={{ ...dim, color: 'var(--warn)' }}>left rough · </span>{spec.leftRough}</div> : null}
      {spec.nextMoves.length ? (
        <div style={{ marginTop: 6 }}>
          <div style={dim}>next moves named</div>
          {spec.nextMoves.map((m, i) => <div key={i} style={{ ...prose, marginTop: 2 }}>· {m}</div>)}
        </div>
      ) : null}
      {spec.options.length ? (
        <div data-testid="card-options" style={{ marginTop: 8, display: 'flex', flexWrap: 'wrap', gap: 6 }}>
          {spec.options.map((o, i) => {
            const chosen = spec.decision && (spec.decision.option === o.label || spec.decision.option === o.id || (o.label && spec.decision.option && o.label.startsWith(spec.decision.option)));
            return (
              <span key={i} data-chosen={chosen ? 'true' : 'false'} style={{ border: `1px solid ${chosen ? 'var(--phosphor)' : 'var(--phosphor-dim)'}`, color: chosen ? 'var(--phosphor-white)' : 'var(--phosphor-dim)', textShadow: chosen ? 'var(--glow)' : 'none', padding: '1px 8px', fontSize: 11, fontFamily: 'var(--font-mono)' }}>{chosen ? '● ' : '○ '}{o.label}</span>
            );
          })}
        </div>
      ) : null}
      {spec.decision ? (
        <div data-testid="card-decision" style={{ marginTop: 8, borderLeft: '2px solid var(--phosphor)', paddingLeft: 8 }}>
          <div style={dim}>you answered{spec.decision.ts ? ` · ${String(spec.decision.ts).slice(0, 10)}` : ''}{spec.decision.option ? ` · ${spec.decision.option}` : ''}</div>
          {spec.decision.notes ? <div style={{ ...prose, color: 'var(--phosphor-white)', textShadow: 'none', marginTop: 2 }}>{spec.decision.notes}</div> : null}
        </div>
      ) : null}
      {foot}
      {spec.footer ? <div style={{ ...dim, fontSize: 10, marginTop: 6, letterSpacing: '.04em' }}>{spec.footer}</div> : null}
    </div>
  );
}
