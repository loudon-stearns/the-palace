// scroll-view.js — pure helpers for rendering a project scroll in the terminal.
// No DOM, no React; unit-tested. The scroll's zones arrive as markdown text
// from GET /api/projects/scroll; these split the making trail into sections
// and lift each section's artifacts so ArtifactSlot can render them inline.

import { SKIP_STAGES, pageEnded } from '../../../orchestrator/src/batch-due.js';
import { liveAnswers, liveAnswerFor, liveTakeUps } from '../../../live-answers.mjs';
import { parseAnswers, findQuestion, takeUpsForSection } from './scroll-answers.js';

const ENTRY_RE = /<!--\s*scroll:entry id="([^"]+)"\s*-->([\s\S]*?)<!--\s*\/scroll:entry\s*-->/g;
const MEDIA_EXT = /\.(png|jpe?g|gif|webp|svg|wav|mp3|ogg|m4a|flac|mp4|webm|mov|m4v|html?|pdf)$/i;

/**
 * Split the making zone into sections: [{ id, heading, body, artifacts }],
 * in file order (newest first). Text outside entry markers (a hand-written
 * note, the empty-trail placeholder) becomes a section with id null.
 */
export function parseMakingSections(makingText) {
  const text = String(makingText || '');
  const out = [];
  let last = 0;
  let m;
  ENTRY_RE.lastIndex = 0;
  while ((m = ENTRY_RE.exec(text)) !== null) {
    const before = text.slice(last, m.index).trim();
    if (before) out.push(freeSection(before));
    out.push(entrySection(m[1], m[2]));
    last = m.index + m[0].length;
  }
  const tail = text.slice(last).trim();
  if (tail) out.push(freeSection(tail));
  return out;
}

function freeSection(body) {
  return { id: null, heading: null, body, footer: null, artifacts: liftArtifacts(body) };
}

function entrySection(id, inner) {
  const lines = inner.replace(/^\n+/, '').split('\n');
  let heading = null;
  if (lines.length && /^###\s+/.test(lines[0])) heading = lines.shift().replace(/^###\s+/, '').trim();
  // The section's closing `<sub>…</sub>` line (id, board, version) is a footer,
  // not prose — the markdown reader would show the tag raw.
  let footer = null;
  while (lines.length && !lines[lines.length - 1].trim()) lines.pop();
  const fm = lines.length ? /^<sub>(.*)<\/sub>$/.exec(lines[lines.length - 1].trim()) : null;
  if (fm) { footer = fm[1].replace(/`/g, ''); lines.pop(); }
  const body = lines.join('\n').trim();
  return { id, heading, body, footer, artifacts: liftArtifacts(body) };
}

/**
 * The palace path a trail link names, or null. A scroll is written by many
 * hands, so one file arrives in every form the palace writes (2026-10-18
 * census: 39 web pages on 16 scrolls missed the trail for their form alone):
 * a plain path, spaces and all, which is most project bundles; one in
 * <angle brackets> or %20-encoded; `open:<path>`, the open-in-its-app link;
 * an `obsidian://open?…&file=<path>` vault link; a palace-absolute `/path`.
 * A web address is not a palace file.
 */
export function palacePathOf(target) {
  let t = String(target || '').trim();
  if (t.startsWith('<') && t.endsWith('>')) t = t.slice(1, -1).trim();
  t = t.replace(/\s+"[^"]*"$/, '');
  if (/^obsidian:/i.test(t)) {
    try { t = new URL(t).searchParams.get('file') || ''; } catch { return null; }
  } else if (/^open:/i.test(t)) {
    t = t.slice('open:'.length);
  } else if (/^[a-z][a-z0-9+.-]*:/i.test(t)) {
    return null;
  }
  if (/%[0-9a-f]{2}/i.test(t)) { try { t = decodeURIComponent(t); } catch { /* keep it as written */ } }
  t = t.replace(/^\/+/, '').trim();
  return t || null;
}

/** Markdown links whose target is a palace media file → [{ path, caption }]. */
export function liftArtifacts(body) {
  const out = [];
  const re = /\[([^\]]*)\]\(\s*(<[^>]*>|[^)]*?)\s*\)/g;
  let m;
  while ((m = re.exec(String(body || ''))) !== null) {
    const path = palacePathOf(m[2]);
    if (!path || !MEDIA_EXT.test(path)) continue;
    if (out.some((a) => a.path === path)) continue;
    out.push({ path, caption: m[1] || null });
  }
  return out;
}

/** "3 days ago" / "today" / '' for a timestamp. */
export function ageOf(ts, now = Date.now()) {
  const t = ts ? Date.parse(ts) : NaN;
  if (Number.isNaN(t)) return '';
  const d = Math.max(0, Math.round((now - t) / 86400000));
  if (d === 0) return 'today';
  if (d === 1) return '1d';
  if (d < 60) return `${d}d`;
  return `${Math.round(d / 30)}mo`;
}

/**
 * The one-word signal for a project row, and its tone. Order matters: what
 * needs Loudon outranks what he can advance, which outranks a stall.
 */
export function rowSignal(row) {
  if (!row) return { text: '—', tone: 'dim' };
  if (row.running) return { text: row.run ? `running ${row.run.position}/${row.run.cap}` : 'running', tone: 'warn' };
  if (row.open_asks > 0) return { text: row.open_blocking ? 'paused on you' : `${row.open_asks} ask${row.open_asks === 1 ? '' : 's'}`, tone: 'warn' };
  if (row.proposed_owed > 0) return { text: `${row.proposed_owed} proposed${row.proposed_urgent ? ', urgent' : ''}`, tone: 'warn' };
  // Trail sections that ask Loudon something he has not answered (scroll-answers.js).
  if (row.review && row.review.waiting > 0) return { text: `${row.review.waiting} waiting on you`, tone: 'warn' };
  if (row.answered_unconsumed > 0) return { text: `${row.answered_unconsumed} ready`, tone: 'ok' };
  if (row.stalled) return { text: 'stalled', tone: 'err' };
  if (row.barren_streak > 0) return { text: 'barren once', tone: 'warn' };
  if (rowEnded(row)) return { text: endedWord(rowEnded(row)), tone: 'dim' };
  if (!row.stewarded) return { text: 'no steward', tone: 'dim' };
  return { text: 'steady', tone: 'dim' };
}

/**
 * A page that has ended (2026-11-04, Loudon: "nothing in the project page
 * tells me the project is finished"). The very pageEnded() rule that refuses
 * it a steward (orchestrator batch-due.js, through enchant.js), run on the
 * row's own status and stage — imported, not copied, so the deck and the
 * refusal never disagree. null for a page still going.
 */
export function rowEnded(row) {
  return row ? pageEnded({ stage: row.stage, status: row.status }) : null;
}

// The deck's one word for an ended page, and the band its scroll shows.
export function endedWord(ended) {
  if (!ended) return null;
  if (ended.how === 'archived') return 'archived';
  if (ended.how === 'composting') return 'composting';
  return 'finished';
}

export function endedBand(ended) {
  if (!ended) return null;
  const word = endedWord(ended);
  const field = ended.how === 'composting' ? 'stage: composting' : `status: ${ended.how}`;
  const what = word === 'finished' ? 'A finished project' : word === 'archived' ? 'An archived page' : 'A composting page';
  return {
    word,
    field,
    text: `${what} takes no steward and is not advanced. Its plan, orders and trail stay here to read.`,
  };
}

/**
 * Group rows for the table: needs you · ready · stuck · tended · untended ·
 * finished. A finished page sits in its own group at the foot, not among the
 * projects that only lack a steward; an open ask on one still outranks that.
 */
export function groupProjects(rows) {
  const g = { needs_you: [], ready: [], stuck: [], tended: [], untended: [], finished: [] };
  for (const r of rows || []) {
    if (r.running || r.open_asks > 0 || r.proposed_owed > 0) g.needs_you.push(r);
    else if (rowEnded(r)) g.finished.push(r);
    else if (r.answered_unconsumed > 0) g.ready.push(r);
    else if (r.stalled) g.stuck.push(r);
    else if (r.stewarded) g.tended.push(r);
    else g.untended.push(r);
  }
  return g;
}

/**
 * The rows "advance all ready" counts: stewarded, an answer waiting, nothing
 * running or queued, and not resting by stage. The stage floor is the
 * heartbeat's own set (orchestrator batch-due.js SKIP_STAGES), imported so the
 * deck never calls a dormant or composting page ready when dueForCycle would
 * turn it away.
 */
export function readyToAdvance(rows) {
  return (rows || []).filter((r) => r.stewarded && r.answered_unconsumed > 0 && !r.running && !r.queued && !SKIP_STAGES.has(r.stage));
}

// ── the trail as cards (2026-10-13) ─────────────────────────────────────────
// A making section is keyed on its board message id, and the app already holds
// the board. Joining the two lets the trail render each made thing the way the
// Trickster card rendered it the day it shipped — headline, ground, catch-up,
// prose, equations, tables, artifacts, and the decision Loudon filed — instead
// of the flattened markdown the scroll file keeps. The file stays the durable
// text; the card is how it is played.

const HEAVY_EXT = /\.(html?|mp4|webm|mov|m4v|pdf)$/i;

/** The board message a section was written from, or null. */
export function messageForSection(section, messages) {
  if (!section || !section.id || !Array.isArray(messages)) return null;
  return messages.find((m) => m && m.id === section.id) || null;
}

/**
 * Loudon's answer to this message, if it was an ask: { option, notes, ts } or null.
 * The FIRST live answer is the one shown, as it always has been here, where
 * the other readers take the last (../../../live-answers.mjs § The tie). A
 * retracted answer is no answer (SCHEMA — Reference §9): the card shows the
 * next live one, or none.
 */
export function decisionFor(msg, messages) {
  if (!msg || !Array.isArray(messages)) return null;
  const g = liveAnswerFor(msg, liveAnswers(messages, { pick: 'first' }));
  if (!g) return null;
  const p = g.payload || {};
  return { option: p.option_label || p.option_id || (g.type === 'RESOURCE_DENY' ? 'denied' : 'granted'), notes: typeof p.notes === 'string' && p.notes.trim() ? p.notes.trim() : null, ts: g.ts || null };
}

/**
 * What a making card shows. With a message: the payload's fields, artifacts split
 * into `light` (images, audio — mount when the card is near) and `heavy` (web,
 * video, pdf — each mounts only while it is near the screen, and unloads once
 * you have scrolled past). Without one: the section's own prose and lifted
 * artifacts.
 */
export function cardSpec(section, messages) {
  const msg = messageForSection(section, messages);
  // Loudon's answers live in the section's own text as marked blocks
  // (scroll-answers.js). They are lifted out of the prose and shown by the
  // card's review foot, with the question the section asks.
  const { body: prose, answers: found } = parseAnswers(section.body);
  // An answer a session has taken up says so beneath it (take-answer.mjs).
  const taken = found.length ? takeUpsForSection(section.id, messages, liveTakeUps(messages)) : new Map();
  const answers = taken.size ? found.map((a) => (a.at && taken.has(a.at) ? { ...a, taken: taken.get(a.at) } : a)) : found;
  const review = { question: findQuestion(prose), answers, sectionBody: section.body, ownPaths: (section.artifacts || []).map((a) => a.path) };
  if (!msg) {
    return { id: section.id, heading: section.heading, fromMessage: false, prose, artifacts: splitHeavy(section.artifacts), footer: section.footer, ...review };
  }
  const p = msg.payload || {};
  const arts = [];
  const norm = (path) => palacePathOf(path) || path;
  // `evidence: true` is the steward's mark on a picture it took to check its
  // own work; the card folds those away (card-pictures.js). Only the board
  // carries it: the scroll's text keeps the plain link.
  if (Array.isArray(p.artifacts)) for (const a of p.artifacts) if (a && a.path) arts.push({ path: norm(a.path), caption: a.caption || null, ...(a.evidence === true ? { evidence: true } : {}) });
  if (typeof p.artifact_path === 'string' && p.artifact_path && !arts.some((a) => a.path === norm(p.artifact_path))) arts.push({ path: norm(p.artifact_path), caption: p.caption || null });
  // The scroll is the durable text and can be corrected; the board is
  // append-only and cannot. So where the two name one file by different paths
  // (an older post from before a project moved under Projects/), the scroll's
  // path wins and the post keeps its caption -- one frame, the one that loads.
  // Only when exactly one post path shares the file name; otherwise both stand.
  const own = new Set((section.artifacts || []).map((a) => a.path));
  const nameOf = (path) => String(path).split('/').pop();
  for (const a of section.artifacts || []) {
    if (arts.some((x) => x.path === a.path)) continue;
    const stale = arts.filter((x) => nameOf(x.path) === nameOf(a.path) && !own.has(x.path));
    if (stale.length === 1) { stale[0].path = a.path; continue; }
    arts.push(a);
  }
  return {
    id: section.id,
    heading: section.heading,
    fromMessage: true,
    ts: msg.ts || null,
    type: msg.type,
    headline: p.headline || p.subject || null,
    ground: p.ground || null,
    catchup: p.catchup || null,
    prose: typeof p.content === 'string' ? p.content : (typeof p.rationale === 'string' ? p.rationale : ''),
    payload: p,
    artifacts: splitHeavy(arts),
    leftRough: p.left_rough || null,
    nextMoves: Array.isArray(p.next_moves) ? p.next_moves.map(String) : [],
    options: Array.isArray(p.options) ? p.options.filter((o) => o && (o.id || o.label)).map((o) => ({ id: o.id || null, label: o.label || o.id })) : [],
    decision: decisionFor(msg, messages),
    footer: section.footer,
    ...review,
  };
}

function splitHeavy(artifacts) {
  const light = [], heavy = [];
  for (const a of artifacts || []) (HEAVY_EXT.test(a.path) ? heavy : light).push(a);
  return { light, heavy };
}
