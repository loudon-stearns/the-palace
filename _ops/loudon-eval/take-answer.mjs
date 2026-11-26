#!/usr/bin/env node
// take-answer.mjs — say that one of Loudon's answers was taken up, and close its card.
//
// Every answer he sends (from a scroll section, a rich face's dock, a rough)
// lands on the board as a `human_eval` note and raises a REVIEW NOTE card on the
// QUEUE. Until 2026-11-26 only his own grant or deny closed that card, so each
// answer cost him a second click (Loudon: "make sure you are closing/archiving
// discussions as we go"). The session that acts on an answer now closes it here,
// by evidence, the way close-handoff.mjs closes a handoff:
//
//   node _ops/loudon-eval/take-answer.mjs --page "Kokoro" --section test-2026-11-25-rnbo-rainbow \
//        --commit c19cbafd --changed "RNBO is said as rainbow in the card's override table"
//   node _ops/loudon-eval/take-answer.mjs --id human-eval-scroll-…-1795… --no-change "the card already says so"
//   node _ops/loudon-eval/take-answer.mjs --page "Kokoro" --list          his open notes on that page, with ids
//
// What it posts: a REPLY whose `re` is the note, payload `kind: "answer_taken"`,
// with who took it up, the commit, and what changed or why nothing did. The
// QUEUE and `read-answers.mjs --open` read a note with a live take-up as closed
// (_ops/stigmergy/live-answers.mjs); a RETRACT naming the take-up reopens it.
// It is the acting session's report. It never answers in TRICKSTER's name, and
// it refuses a close with nothing behind it:
//   --commit <hash> with --changed "<what>"     the commit is verified to exist
//   --no-change "<why>"                         a whole answer: nothing needed changing
//
// The ledger. For an answer given on a scroll, the page's tuning ledger holds
// `- heard|seen by Loudon · … · owed a review`. Taking an answer up is not the
// review: the review is the elder's, with Loudon, and it changes the card
// (Shop/Maker.md § Testing and Improving a Specialist). So this leaves that
// line owed, and appends one of its own beneath:
//   - taken up · <date> · `<proof>` · <commit> · <what changed | no change: why> · by <who>
// A new line, never an edit of his: ledgers are append-only and merge by union.
// The line is written in the checkout this is run from, for the session to
// commit with its work; this script never commits. --no-ledger skips it.
//
// Flags:
//   --id <note id>            the human_eval note to close (repeatable)
//   --page <Entry> --section <id>   every open note he sent from that scroll section
//   --commit <hash>           the commit that acted on it
//   --changed <text>          what it changed (needs --commit)
//   --no-change <why>         nothing changed, and why
//   --by <who>                who took it up (default: the page)
//   --list                    with --page: list his open notes there and exit
//   --no-ledger               post to the board only
//   --board <path>  --root <path>  --model <id>  --force (skip commit check)  --dry-run

import { execFileSync } from 'node:child_process';
import { resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { ownerRoot, boardPath, loadBoard, postMessage, slug, stamp, stubHealth, C } from '../stigmergy/handoff-model.mjs';
import { retractedIds, isWithdrawn, liveAnswers, liveTakeUps, TAKE_KIND } from '../stigmergy/live-answers.mjs';
import { proofName } from '../stigmergy/app/src/lib/scroll-answers.js';
import { tuningPathFor, appendLedgerLine } from '../stigmergy/orchestrator/src/ledger.js';

const oneLine = (s) => String(s ?? '').replace(/\s+/g, ' ').trim();

/** Loudon's local date, YYYY-MM-DD — the date the palace's ledgers use. */
export function localDay(d = new Date()) {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
}

/** The page a note is about and, for a scroll answer, its section. */
export function noteWhere(m) {
  const p = (m && m.payload) || {};
  const task = typeof p.task === 'string' ? /^scroll:(.+):([^:]+)$/.exec(p.task) : null;
  const rich = typeof p.task === 'string' ? /^rich-face:(.+):round-\d+$/.exec(p.task) : null;
  return {
    entry: (typeof p.entry === 'string' && p.entry.trim()) || (task && task[1]) || (rich && rich[1]) || null,
    section: (p.scroll && typeof p.scroll.section === 'string' && p.scroll.section) || (task && task[2]) || null,
  };
}

/**
 * Every human_eval note on the board with where it stands:
 * [{ m, entry, section, state }] — state 'open' | 'taken' | 'answered' (his
 * grant or deny) | 'retracted'. Board order.
 */
export function foldNotes(messages) {
  const retracted = retractedIds(messages);
  const answers = liveAnswers(messages, { retracted });
  const taken = liveTakeUps(messages, { retracted });
  const out = [];
  for (const m of messages) {
    if (!m || !m.payload || m.payload.kind !== 'human_eval') continue;
    const state = isWithdrawn(m, retracted) ? 'retracted' : taken.has(m.id) ? 'taken' : answers.has(m.id) ? 'answered' : 'open';
    out.push({ m, ...noteWhere(m), state, by: taken.get(m.id) || answers.get(m.id) || null });
  }
  return out;
}

/** The notes a selector names: by id, or every note sent from one scroll section of one page. */
export function selectNotes(notes, { ids = [], page, section } = {}) {
  if (ids.length) return ids.map((id) => notes.find((n) => n.m.id === id) || { missing: id });
  const want = String(page || '').toLowerCase();
  return notes.filter((n) => (n.entry || '').toLowerCase() === want && n.section === section);
}

/** The take-up REPLY for one note. */
export function buildTakeUp(note, { by, commit, changed, noChange, model, now = new Date() }) {
  const what = noChange ? `no change: ${oneLine(noChange)}` : oneLine(changed);
  return {
    schema_version: '1.0',
    id: `taken-${slug(note.section || note.entry || note.m.id).slice(0, 60)}-${stamp()}-${Math.random().toString(36).slice(2, 6)}`,
    ts: now.toISOString(),
    session_id: `take-answer-${slug(note.entry || 'note')}`,
    from: by,
    to: '*',
    type: 'REPLY',
    board: 'GENERAL',
    re: note.m.id,
    health: stubHealth(model, what),
    payload: {
      kind: TAKE_KIND,
      entry: note.entry || undefined,
      section: note.section || undefined,
      note_id: note.m.id,
      by,
      commit: commit || undefined,
      changed: noChange ? undefined : oneLine(changed),
      no_change: noChange ? oneLine(noChange) : undefined,
    },
  };
}

/** The ledger line beneath his: `- taken up · <date> · \`<proof>\` · <commit> · <what> · by <who>`. */
export function takenLine(note, { by, commit, changed, noChange, date }) {
  const files = (note.m.payload.scroll && note.m.payload.scroll.files) || {};
  const proof = proofName(note.section, Object.keys(files));
  const what = noChange ? `no change: ${oneLine(noChange)}` : oneLine(changed);
  return `- taken up · ${date} · \`${proof}\` · ${commit ? `${commit} · ` : ''}${what} · by ${by}`;
}

// ── the command ─────────────────────────────────────────────────────────────
function main() {
  const argv = process.argv.slice(2);
  const flags = { ids: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--dry-run') flags.dryRun = true;
    else if (a === '--force') flags.force = true;
    else if (a === '--list') flags.list = true;
    else if (a === '--no-ledger') flags.noLedger = true;
    else if (a === '--id') flags.ids.push(argv[++i]);
    else if (a.startsWith('--')) flags[a.slice(2)] = argv[++i];
  }
  const die = (msg) => { console.error(`${C.Rd}✗ ${msg}${C.R}`); process.exit(1); };
  const usage = 'usage: node _ops/loudon-eval/take-answer.mjs (--id <note id> | --page "<Entry>" --section <id>) (--commit <hash> --changed "<what>" | --no-change "<why>")';

  const board = boardPath(flags.board);
  const notes = foldNotes(loadBoard(board));

  if (flags.list) {
    if (!flags.page) die('--list needs --page "<Entry>"');
    const mine = notes.filter((n) => (n.entry || '').toLowerCase() === flags.page.toLowerCase());
    if (!mine.length) { console.log(`no notes from Loudon on "${flags.page}" — board: ${board}`); return; }
    for (const n of mine) {
      const words = oneLine(Object.values(n.m.payload.groups || {}).map((g) => (g && g.note) || '').join(' · ') || (n.m.payload.overall && n.m.payload.overall.note) || '');
      console.log(`${n.state === 'open' ? C.Y : C.D}${n.state.padEnd(9)}${C.R} ${n.m.ts.slice(0, 10)}  ${n.section ? `--section ${n.section}` : '(no section)'}  ${C.D}--id ${n.m.id}${C.R}\n          ${words.slice(0, 160)}`);
    }
    return;
  }

  if (!flags.ids.length && !(flags.page && flags.section)) die(usage);
  const noChange = flags['no-change'];
  if (noChange !== undefined && !oneLine(noChange)) die('--no-change needs the reason: --no-change "<why nothing changed>"');
  if (!noChange) {
    if (!flags.commit || !oneLine(flags.commit)) die('a take-up must cite evidence: pass --commit <hash> with --changed "<what it changed>", or --no-change "<why>".');
    if (!flags.changed || !oneLine(flags.changed)) die('say what the commit changed: --changed "<one line>". (Nothing changed? --no-change "<why>".)');
  }

  const ROOT = flags.root ? resolve(flags.root) : ownerRoot();
  if (flags.commit && !flags.force) {
    let ok = false;
    try { ok = execFileSync('git', ['-C', ROOT, 'cat-file', '-t', flags.commit], { encoding: 'utf8', stdio: ['pipe', 'pipe', 'ignore'] }).trim() === 'commit'; } catch { ok = false; }
    if (!ok) die(`--commit "${flags.commit}" does not resolve to a commit in ${ROOT}. Pass the real hash, or --force if you know better.`);
  }

  const picked = selectNotes(notes, { ids: flags.ids, page: flags.page, section: flags.section });
  const missing = picked.filter((n) => n.missing);
  if (missing.length) die(`no human_eval note with id ${missing.map((n) => `"${n.missing}"`).join(', ')} on ${board}. List a page's notes: --page "<Entry>" --list`);
  if (!picked.length) die(`Loudon has sent no answer from section "${flags.section}" of "${flags.page}". List what he has sent: --page "${flags.page}" --list`);

  const open = picked.filter((n) => n.state === 'open');
  for (const n of picked.filter((x) => x.state !== 'open')) {
    console.log(`${C.D}· ${n.m.id} is already ${n.state === 'taken' ? `taken up (${n.by.id})` : n.state === 'answered' ? `closed by his own answer (${n.by.id})` : 'retracted'}; left as it is.${C.R}`);
  }
  if (!open.length) { console.log(`${C.G}✓ nothing open to take up.${C.R}`); return; }

  // The ledger is the checkout's this is run from; the board is the owner's.
  const here = (() => { try { return execFileSync('git', ['rev-parse', '--show-toplevel'], { encoding: 'utf8', stdio: ['pipe', 'pipe', 'ignore'] }).trim(); } catch { return ROOT; } })();
  const ledgerRoot = flags.root ? ROOT : here;
  const date = localDay();
  const touched = new Set();
  for (const note of open) {
    const by = flags.by || note.entry || 'COORDINATOR';
    const opts = { by, commit: flags.commit && oneLine(flags.commit), changed: flags.changed, noChange, model: flags.model };
    const msg = buildTakeUp(note, opts);
    const ledger = !flags.noLedger && note.section && note.entry ? tuningPathFor(ledgerRoot, note.entry) : null;
    const line = ledger ? takenLine(note, { ...opts, date }) : null;
    if (flags.dryRun) {
      console.log(`${C.D}--dry-run — would post (nothing written):${C.R}`);
      console.log(JSON.stringify(msg, null, 2));
      if (line) console.log(`${C.D}and append to ${relative(ledgerRoot, ledger)}:${C.R}\n${line}`);
      continue;
    }
    try { postMessage(board, msg); } catch (e) { die(e.message); }
    console.log(`${C.G}✓ taken up${C.R} — ${C.B}${note.entry || note.m.id}${C.R}${note.section ? ` · ${note.section}` : ''}: its card is closed on the board. ${C.D}${msg.id}${C.R}`);
    if (line) { appendLedgerLine(ledger, line); touched.add(relative(ledgerRoot, ledger)); console.log(`${C.D}  ledger: ${line}${C.R}`); }
    else if (!flags.noLedger && note.section) console.log(`${C.D}  no tuning ledger for "${note.entry}" in ${ledgerRoot}; nothing appended.${C.R}`);
  }
  if (touched.size) {
    console.log(`${C.D}  Commit the ledger with your work: node _ops/stigmergy/app/scripts/palace-commit.mjs … ${[...touched].map((p) => `--path "${p}"`).join(' ')}${C.R}`);
    console.log(`${C.D}  His line stays "owed a review": taking an answer up is not the review of the card.${C.R}`);
  }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
