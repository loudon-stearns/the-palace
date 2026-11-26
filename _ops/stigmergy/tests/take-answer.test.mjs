// take-answer.test.mjs — the real script against a scratch board and a scratch palace.
//
// A take-up closes one of Loudon's answers by evidence. These check what the
// script refuses, what it posts, and the ledger line it leaves beneath his.
//
// Run:  node --test _ops/stigmergy/tests/*.test.mjs

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync, realpathSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { tmpdir } from 'node:os';
import { fileURLToPath } from 'node:url';
import { openReviews, reviewMessages } from '../../loudon-eval/read-answers.mjs';

const HERE = dirname(fileURLToPath(import.meta.url));
const TAKE = resolve(HERE, '../../loudon-eval/take-answer.mjs');
const ENV = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('GIT_') && k !== 'STIGMERGY_BOARD'));
const git = (cwd, ...args) => execFileSync('git', args, { cwd, env: ENV, encoding: 'utf8', stdio: ['pipe', 'pipe', 'ignore'] });

const HEALTH = { context_pct: 0, stop_reason: 'human_eval', iteration: 1, tokens_this_call: 0, model: 'loudon-trickster', score: 'green' };
const note = (id, section, words, ts) => ({
  schema_version: '1.0', id, ts, session_id: 'trickster', from: 'TRICKSTER', to: '*', type: 'BROADCAST', board: 'GENERAL', health: HEALTH,
  payload: { kind: 'human_eval', task: `scroll:Kokoro:${section}`, entry: 'Kokoro', groups: { [section]: { note: words } }, overall: {},
    scroll: { path: 'Shop/Kokoro/Kokoro — scroll.md', section, question: 'is this how you say RNBO?', sense: 'heard', marks: [], files: { [`Shop/Kokoro/proofs/${section}/a.m4a`]: 'aaaaaaaaaaaa' } } },
});

function scratch() {
  const root = realpathSync(mkdtempSync(join(tmpdir(), 'take-answer-')));
  mkdirSync(join(root, 'Shop/Kokoro'), { recursive: true });
  writeFileSync(join(root, 'Shop/Kokoro.md'), '---\ntitle: "Kokoro"\ntype: specialist\nstatus: alive\n---\n# Kokoro\n');
  writeFileSync(join(root, 'Shop/Kokoro/Kokoro — tuning.md'), '# Kokoro — tuning\n\n- heard by Loudon · 2026-11-25 · `Shop/Kokoro/proofs/rainbow/` · "yes, that is it" · owed a review\n');
  const board = join(root, 'board.jsonl');
  writeFileSync(board, [note('n-three', 'three-ways', 'none of these', '2026-11-25T10:00:00.000Z'), note('n-rainbow', 'rainbow', 'yes, that is it', '2026-11-25T12:00:00.000Z')].map((m) => JSON.stringify(m)).join('\n') + '\n');
  git(root, 'init', '-q', '-b', 'main');
  git(root, 'add', '-A');
  git(root, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', 'commit', '-q', '-m', 'seed');
  return { root, board, head: git(root, 'rev-parse', '--short', 'HEAD').trim() };
}
const run = (s, ...args) => spawnSync('node', [TAKE, '--board', s.board, '--root', s.root, ...args], { env: ENV, encoding: 'utf8' });
const boardOf = (s) => readFileSync(s.board, 'utf8').split('\n').filter(Boolean).map((l) => JSON.parse(l));
const openOn = (s) => openReviews(reviewMessages(readFileSync(s.board, 'utf8')), { page: 'Kokoro' });

test('it refuses a close with nothing behind it, and writes nothing', () => {
  const s = scratch();
  try {
    const before = readFileSync(s.board, 'utf8');
    assert.equal(run(s, '--id', 'n-rainbow').status, 1, 'no commit, no reason');
    assert.equal(run(s, '--id', 'n-rainbow', '--commit', s.head).status, 1, 'a commit with nothing said of it');
    assert.equal(run(s, '--id', 'n-rainbow', '--changed', 'something').status, 1, 'a change with no commit');
    assert.equal(run(s, '--id', 'n-rainbow', '--commit', 'deadbeef', '--changed', 'x').status, 1, 'a commit that does not exist');
    assert.equal(run(s, '--id', 'n-rainbow', '--no-change', '   ').status, 1, 'an empty reason');
    assert.equal(run(s, '--id', 'nope', '--no-change', 'x').status, 1, 'a note that is not there');
    assert.equal(run(s, '--page', 'Kokoro', '--section', 'never-answered', '--no-change', 'x').status, 1, 'a section he never answered');
    assert.equal(readFileSync(s.board, 'utf8'), before);
  } finally { rmSync(s.root, { recursive: true, force: true }); }
});

test('by section: the card closes, the other answer stays open, and a line goes beneath his on the ledger', () => {
  const s = scratch();
  try {
    assert.equal(openOn(s)[0].count, 2);
    const r = run(s, '--page', 'kokoro', '--section', 'rainbow', '--commit', s.head, '--changed', 'RNBO is said as rainbow', '--by', 'Shop session');
    assert.equal(r.status, 0, r.stderr);
    const t = boardOf(s).at(-1);
    assert.equal(t.type, 'REPLY'); assert.equal(t.re, 'n-rainbow'); assert.equal(t.from, 'Shop session');
    assert.deepEqual({ ...t.payload }, { kind: 'answer_taken', entry: 'Kokoro', section: 'rainbow', note_id: 'n-rainbow', by: 'Shop session', commit: s.head, changed: 'RNBO is said as rainbow' });
    const open = openOn(s);
    assert.equal(open.length, 1); assert.deepEqual(open[0].notes.map((n) => n.note), ['none of these']);
    const ledger = readFileSync(join(s.root, 'Shop/Kokoro/Kokoro — tuning.md'), 'utf8').trimEnd().split('\n');
    assert.match(ledger.at(-2), /^- heard by Loudon .* owed a review$/, 'his line is untouched and still owed');
    assert.equal(ledger.at(-1), `- taken up · ${ledger.at(-1).split(' · ')[1]} · \`Shop/Kokoro/proofs/rainbow/\` · ${s.head} · RNBO is said as rainbow · by Shop session`);
    // A second run finds nothing open and posts nothing.
    const n = boardOf(s).length;
    const again = run(s, '--id', 'n-rainbow', '--no-change', 'x');
    assert.equal(again.status, 0); assert.match(again.stdout, /already taken up/); assert.equal(boardOf(s).length, n);
  } finally { rmSync(s.root, { recursive: true, force: true }); }
});

test('no change is a whole answer, with no commit; --dry-run and --no-ledger write less', () => {
  const s = scratch();
  try {
    const dry = run(s, '--id', 'n-three', '--no-change', 'the card already says so', '--dry-run');
    assert.equal(dry.status, 0); assert.equal(boardOf(s).length, 2);
    const r = run(s, '--id', 'n-three', '--no-change', 'the card already says so', '--no-ledger');
    assert.equal(r.status, 0, r.stderr);
    const t = boardOf(s).at(-1);
    assert.equal(t.payload.no_change, 'the card already says so'); assert.equal(t.payload.commit, undefined); assert.equal(t.from, 'Kokoro');
    assert.doesNotMatch(readFileSync(join(s.root, 'Shop/Kokoro/Kokoro — tuning.md'), 'utf8'), /taken up/);
    const list = run(s, '--page', 'Kokoro', '--list');
    list.stdout = list.stdout.replace(/\x1B\[[0-9;]*m/g, '');
    assert.match(list.stdout, /taken\s+2026-11-25\s+--section three-ways/); assert.match(list.stdout, /open\s+2026-11-25\s+--section rainbow/);
  } finally { rmSync(s.root, { recursive: true, force: true }); }
});
