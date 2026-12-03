import { describe, test, expect, afterEach } from 'vitest';
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, existsSync, rmSync, utimesSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import {
  MARK, ORDERS_PLACEHOLDER, PLAN_PLACEHOLDER, computeNow, renderNow, renderMakingSection, isMakingMessage,
  existingEntryIds, updateScrollText, readZone, readStandingOrders, readStall,
  readConsolidationCycle, materializeScroll, scrollPathFor,
  readPlan, readPlanInfo, ensurePlanZone, applyPlan, adoptedPlanRevisions, writePlan,
  roughPhrases, leftRoughNotes, recurringRough, roughLine, pageEditLines,
  ANSWERS_ORIGIN, findSite, answersUrl, siteDoorLine,
} from '../../src/scroll-file.js';
import { resolveBundleDir } from '../../src/entry-paths.js';

const HOME = 'Shepard Tone Synthesizer';

function msg(over) {
  return {
    schema_version: '1.0', id: 'x', ts: '2026-06-06T14:00:00-04:00', session_id: 's',
    from: HOME, to: '*', type: 'BROADCAST', board: 'GENERAL', payload: {}, ...over,
  };
}

const BOARD = [
  msg({ id: 'shep-001', ts: '2026-05-27T15:40:00-04:00', payload: { kind: 'spawn', subject: 'SPINNING UP', content: 'SPINNING UP. HOME: Shepard.' } }),
  msg({ id: 'shep-002', ts: '2026-05-27T15:42:00-04:00', to: 'TRICKSTER', type: 'RESOURCE_REQUEST', board: 'TRICKSTER', request_id: 'shep-002',
    payload: { resource: 'directional_decision', blocking: false, headline: 'Stage 1: illusion or ascent first?', rationale: 'Catch-up — Shepard tones are the endless staircase. Nothing shipped yet.\n\nTwo paths.', options: [{ id: 'ILLUSION', label: 'ILLUSION' }, { id: 'ASCENT', label: 'ASCENT' }] } }),
  msg({ id: 'resp-1', ts: '2026-05-27T19:05:49Z', from: 'TRICKSTER', to: HOME, type: 'RESOURCE_GRANT', board: 'TRICKSTER', re: 'shep-002', payload: { granted: true, option_id: 'ILLUSION' } }),
  msg({ id: 'shep-003', ts: '2026-06-06T14:05:00-04:00', payload: { kind: 'shipped_artifact', headline: 'Twelve drones rendered', ground: 'shipped · steward leans STAIRCASE next', content: 'Catch-up — Shepard is the endless staircase; Stage 1 is the twelve drones.\n\nRendered all twelve.', artifacts: [{ path: 'Projects/Shepard Tone Synthesizer/drones/c.wav', caption: 'the C drone' }], left_rough: 'no crossfade yet' } }),
  msg({ id: 'shep-004', ts: '2026-06-06T14:08:00-04:00', to: 'TRICKSTER', type: 'RESOURCE_REQUEST', board: 'TRICKSTER', request_id: 'shep-004',
    payload: { resource: 'audition_verification', blocking: true, headline: 'Do the drones fuse?', rationale: 'Listen.', options: [{ id: 'APPROVE', label: 'APPROVE' }] } }),
];

const STATE = { iteration: 6, last_active: '2026-06-06T18:10:00Z', last_read_cursor: 'shep-004', health: { score: 'green' } };

const HISTORY = [
  { event: 'CYCLE_5_SPAWN', ts: '2026-05-27T15:40:00Z' },
  { event: 'TOOL_CALL', ts: '2026-05-27T15:40:00Z', args: { message_id: 'shep-002' } },
  { event: 'CYCLE_COMPLETE', ts: '2026-05-27T15:45:00Z', iteration: 5, posted_messages: ['shep-001', 'shep-002'] },
  { event: 'CYCLE_6_SPAWN', ts: '2026-06-06T18:00:00Z' },
  { event: 'TOOL_CALL', ts: '2026-06-06T18:00:00Z', args: { message_id: 'shep-003' } },
  { event: 'CYCLE_COMPLETE', ts: '2026-06-06T18:10:00Z', iteration: 6, posted_messages: ['shep-003', 'shep-004'] },
];

describe('isMakingMessage', () => {
  test('spawn announcements never count; shipped kinds, PROOFs and artifact-bearing asks do', () => {
    expect(isMakingMessage(BOARD[0])).toBe(false);
    expect(isMakingMessage(BOARD[3])).toBe(true);
    expect(isMakingMessage(msg({ type: 'PROOF', payload: { content: 'x' } }))).toBe(true);
    expect(isMakingMessage(msg({ type: 'RESOURCE_REQUEST', payload: { artifacts: [{ path: 'a.wav' }] } }))).toBe(true);
    expect(isMakingMessage(msg({ payload: { content: 'just prose' } }))).toBe(false);
  });
});

describe('computeNow + renderNow', () => {
  const meta = { stage: 'growing', data: { status: 'active' } };
  const entryText = '## Under Active Stewardship\n- **As of last consolidation:** cycle 4 (2026-06-01)';

  test('reads open asks, unconsumed answers, drift and the catch-up paragraph from the board', () => {
    const now = computeNow({ home: HOME, board: BOARD, state: STATE, history: HISTORY, meta, entryText, tsNow: '2026-06-10T00:00:00Z' });
    expect(now.open.map((r) => r.request_id)).toEqual(['shep-004']);
    expect(now.open[0].blocking).toBe(true);
    expect(now.answered_unconsumed).toEqual([]);          // resp-1 landed before last_active
    expect(now.last_shipped.id).toBe('shep-003');
    expect(now.drift).toEqual({ cycles: 2, decisions: 1, consolidated_at: 4 });
    expect(now.stands).toMatch(/^Shepard is the endless staircase/); // "Catch-up —" prefix stripped
    expect(now.stall.stalled).toBe(false);
  });

  test('an answer filed AFTER the steward last ran counts as ready-to-advance without any cycle', () => {
    const board = [...BOARD, msg({ id: 'resp-2', ts: '2026-08-26T02:56:05Z', from: 'TRICKSTER', to: HOME, type: 'RESOURCE_GRANT', board: 'TRICKSTER', re: 'shep-004', payload: { granted: true, option_id: 'APPROVE' } })];
    const now = computeNow({ home: HOME, board, state: STATE, history: HISTORY, meta, entryText, tsNow: '2026-09-01T00:00:00Z' });
    expect(now.open).toEqual([]);
    expect(now.answered_unconsumed.map((r) => r.request_id)).toEqual(['shep-004']);
    const text = renderNow(now, { home: HOME });
    expect(text).toContain('**Ready to advance:** 1 answer filed since the steward last ran');
    expect(text).toContain('**Waiting on you:** nothing');
  });

  test('renders the stall signal when the last cycles were barren', () => {
    const hist = [...HISTORY,
      { event: 'CYCLE_COMPLETE', ts: '2026-08-26T02:35:07Z', iteration: 7, posted_messages: [] },
      { event: 'CYCLE_COMPLETE', ts: '2026-09-21T02:35:07Z', iteration: 8, posted_messages: [] }];
    const now = computeNow({ home: HOME, board: BOARD, state: { ...STATE, iteration: 8 }, history: hist, meta, entryText, tsNow: '2026-09-23T00:00:00Z' });
    expect(now.stall).toEqual({ barren_streak: 2, stalled: true, last_cycle_barren: true });
    expect(renderNow(now, { home: HOME })).toContain('**STALLED**');
  });

  test('one barren cycle warns but does not call it stalled; a lane flag does', () => {
    const one = [...HISTORY, { event: 'CYCLE_COMPLETE', ts: '2026-08-26T02:35:07Z', iteration: 7, posted_messages: [] }];
    expect(readStall(one, {})).toEqual({ barren_streak: 1, stalled: false, last_cycle_barren: true });
    expect(readStall(one, { health: { stalled: true } }).stalled).toBe(true);
  });

  test('a reviewed STALL_CLEARED ends the backward count', () => {
    const cut = [...HISTORY,
      { event: 'CYCLE_COMPLETE', ts: '2026-09-25T02:37:00Z', iteration: 10, posted_messages: [] },
      { event: 'CYCLE_COMPLETE', ts: '2026-09-25T02:40:22Z', iteration: 11, posted_messages: [] },
      { event: 'STALL_CLEARED', ts: '2026-09-25T23:40:00Z', note: 'both cycles hit the session limit' }];
    expect(readStall(cut, {})).toEqual({ barren_streak: 0, stalled: false, last_cycle_barren: false });
    // A barren cycle after the clearance counts again from there.
    const again = [...cut, { event: 'CYCLE_COMPLETE', ts: '2026-09-26T06:00:00Z', iteration: 12, posted_messages: [] }];
    expect(readStall(again, {}).barren_streak).toBe(1);
  });

  test('an unstewarded project renders honestly: no steward, no cycles, vector pointer', () => {
    const now = computeNow({ home: 'BLUELINE', board: [], state: null, history: [], meta: { stage: 'growing', data: { status: 'active' } }, entryText: '', tsNow: '2026-09-23T00:00:00Z', bundleMedia: [{ path: 'a.png' }] });
    expect(now.stewarded).toBe(false);
    const text = renderNow(now, { home: 'BLUELINE' });
    expect(text).toContain('**Steward:** none');
    expect(text).toContain('the bundle holds 1 media file');
    expect(text).toContain('[[BLUELINE]]');
    expect(text).not.toContain('Ready to advance');
  });

  // A page that has ended takes no steward (Loudon, 2026-10-21), so its Now
  // says so instead of promising one "yet".
  test('an ended project without a steward says it has ended, not that it has none yet', () => {
    const now = computeNow({ home: 'Keys', board: [], state: null, history: [], meta: { stage: 'fruiting', data: { status: 'complete' } }, entryText: '', tsNow: '2026-10-21T00:00:00Z' });
    expect(renderNow(now, { home: 'Keys' })).toContain('**Steward:** none — this project has ended (complete) and takes no steward');
    const resting = computeNow({ home: 'Keys', board: [], state: null, history: [], meta: { stage: 'dormant', data: { status: 'active' } }, entryText: '', tsNow: '2026-10-21T00:00:00Z' });
    expect(renderNow(resting, { home: 'Keys' })).toContain('has no permanent steward yet');
  });

  test('readConsolidationCycle tolerates bold markers and case', () => {
    expect(readConsolidationCycle('**As of last consolidation:** cycle 17 (2026-06-23)')).toBe(17);
    expect(readConsolidationCycle('as of last consolidation: Cycle 3')).toBe(3);
    expect(readConsolidationCycle('nothing here')).toBeNull();
  });
});

describe('renderMakingSection', () => {
  test('carries headline, ground, body, artifacts, left-rough and the id marker', () => {
    const s = renderMakingSection(BOARD[3], { cycle: 6 });
    expect(s).toContain('<!-- scroll:entry id="shep-003" -->');
    expect(s).toContain('### 2026-06-06 — cycle 6 — Twelve drones rendered');
    expect(s).toContain('> shipped · steward leans STAIRCASE next');
    expect(s).toContain('[the C drone](Projects/Shepard Tone Synthesizer/drones/c.wav)');
    expect(s).toContain('_Left rough:_ no crossfade yet');
    expect(s).toContain('<!-- /scroll:entry -->');
  });

  test('renders a payload table as a markdown grid', () => {
    const s = renderMakingSection(msg({ id: 't', payload: { kind: 'shipped_artifact', headline: 'sweep', table: { caption: 'K-sweep', columns: ['K', 'R'], rows: [['0', '0.02'], ['1.5', '0.99']] } } }));
    expect(s).toContain('| K | R |');
    expect(s).toContain('| 1.5 | 0.99 |');
  });
});

describe('zone editing', () => {
  const skeleton = [
    'head', MARK.nowStart, 'OLD NOW', MARK.nowEnd, '', '## Standing Orders', '', MARK.ordersStart, 'prefer beryl', MARK.ordersEnd, '',
    '## The making', '', MARK.makingStart, '<!-- scroll:entry id="a" -->\n### old\n<!-- /scroll:entry -->', MARK.makingEnd, '',
  ].join('\n');

  test('updateScrollText replaces only the NOW zone and prepends new sections; orders and old sections are byte-preserved', () => {
    const r = updateScrollText(skeleton, { nowText: 'NEW NOW', newSections: ['<!-- scroll:entry id="b" -->\n### new\n<!-- /scroll:entry -->'] });
    expect(r.applied).toBe(true);
    expect(r.text).toContain(`${MARK.nowStart}\nNEW NOW\n${MARK.nowEnd}`);
    expect(r.text).not.toContain('OLD NOW');
    expect(r.text).toContain('prefer beryl');
    expect(r.text.indexOf('id="b"')).toBeLessThan(r.text.indexOf('id="a"')); // newest first
    expect(existingEntryIds(r.text)).toEqual(new Set(['a', 'b']));
  });

  test('a hand-made scroll without markers is left alone', () => {
    const r = updateScrollText('# my own scroll\nno markers', { nowText: 'x', newSections: [] });
    expect(r.applied).toBe(false);
    expect(r.reason).toBe('now-markers-missing');
  });

  test('readZone / readStandingOrders (placeholder reads as empty)', () => {
    expect(readZone(skeleton, MARK.ordersStart, MARK.ordersEnd)).toBe('prefer beryl');
    expect(readStandingOrders(skeleton)).toBe('prefer beryl');
    const placeholder = skeleton.replace('prefer beryl', ORDERS_PLACEHOLDER);
    expect(readStandingOrders(placeholder)).toBe('');
    expect(readStandingOrders('nothing')).toBe('');
  });
});

describe('materializeScroll', () => {
  let root;
  afterEach(() => { if (root) rmSync(root, { recursive: true, force: true }); root = null; });

  function palace() {
    root = mkdtempSync(path.join(tmpdir(), 'palace-scroll-'));
    mkdirSync(path.join(root, 'Projects'), { recursive: true });
    writeFileSync(path.join(root, 'Projects', `${HOME}.md`), '---\ntitle: "Shepard Tone Synthesizer"\ntype: project\nstatus: active\nstage: growing\n---\n# x\n\n**As of last consolidation:** cycle 4');
    const agentDir = path.join(root, '_ops/agents/permanent/shepard');
    mkdirSync(agentDir, { recursive: true });
    writeFileSync(path.join(agentDir, 'state.json'), JSON.stringify(STATE));
    writeFileSync(path.join(agentDir, 'history.jsonl'), HISTORY.map((e) => JSON.stringify(e)).join('\n') + '\n');
    mkdirSync(path.join(root, '_ops/swarm/persistent'), { recursive: true });
    writeFileSync(path.join(root, '_ops/swarm/persistent/blackboard.jsonl'), BOARD.map((m) => JSON.stringify(m)).join('\n') + '\n');
    return agentDir;
  }

  test('creates the scroll in the bundle with all four zones, then re-materializes idempotently', () => {
    const agentDir = palace();
    const r1 = materializeScroll({ palaceRoot: root, home: HOME, agentDir, tsNow: '2026-06-10T00:00:00Z' });
    expect(r1.written).toBe(true);
    expect(r1.created).toBe(true);
    expect(r1.added_sections).toBe(1);
    expect(r1.scrollPath).toBe(path.join(root, 'Projects', HOME, `${HOME} — scroll.md`));
    const t1 = readFileSync(r1.scrollPath, 'utf8');
    expect(t1).toContain('title: "Shepard Tone Synthesizer — scroll"');
    expect(t1).toContain('label: scroll-for');
    expect(t1).toContain(MARK.ordersStart);
    expect(t1).toContain(PLAN_PLACEHOLDER);
    // Now · Plan · Standing Orders · The making
    expect(t1.indexOf(MARK.nowEnd)).toBeLessThan(t1.indexOf(MARK.planStart));
    expect(t1.indexOf(MARK.planEnd)).toBeLessThan(t1.indexOf(MARK.ordersStart));
    expect(t1.indexOf(MARK.ordersEnd)).toBeLessThan(t1.indexOf(MARK.makingStart));
    expect(t1).toContain('- **Plan:** none agreed yet');
    expect(t1).toContain('id="shep-003"');
    // hand-write standing orders, then regenerate: orders survive, no duplicate section
    const edited = t1.replace(ORDERS_PLACEHOLDER, 'Never ask me about crossfades again. Prefer the illusion.');
    writeFileSync(r1.scrollPath, edited);
    const r2 = materializeScroll({ palaceRoot: root, home: HOME, agentDir, tsNow: '2026-06-11T00:00:00Z' });
    expect(r2.created).toBe(false);
    expect(r2.added_sections).toBe(0);
    const t2 = readFileSync(r2.scrollPath, 'utf8');
    expect(t2).toContain('Never ask me about crossfades again.');
    expect(t2).toContain('Regenerated 2026-06-11T00:00:00Z');
    expect((t2.match(/id="shep-003"/g) || []).length).toBe(1);
    expect(readStandingOrders(t2)).toBe('Never ask me about crossfades again. Prefer the illusion.');
  });

  test('an unstewarded project gets a scroll backfilled from its bundle media', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-scroll-'));
    mkdirSync(path.join(root, 'Projects', 'Murmuration'), { recursive: true });
    writeFileSync(path.join(root, 'Projects', 'Murmuration.md'), '---\ntype: project\nstatus: active\nstage: growing\n---\n# m');
    writeFileSync(path.join(root, 'Projects', 'Murmuration', 'flock.png'), 'png');
    writeFileSync(path.join(root, 'Projects', 'Murmuration', 'Murmuration — hero.png'), 'png');
    const r = materializeScroll({ palaceRoot: root, home: 'Murmuration', board: [], tsNow: '2026-09-23T00:00:00Z' });
    const t = readFileSync(r.scrollPath, 'utf8');
    expect(t).toContain('**Steward:** none');
    expect(t).toContain('backfilled from the bundle');
    expect(t).toContain('[flock.png](Projects/Murmuration/flock.png)');
    expect(t).not.toContain('hero.png');
  });

  test('bundle media is dated by its last commit, not by a fresh checkout\'s mtime', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-scroll-'));
    const bundle = path.join(root, 'Projects', 'Murmuration');
    mkdirSync(bundle, { recursive: true });
    writeFileSync(path.join(root, 'Projects', 'Murmuration.md'), '---\ntype: project\nstatus: active\nstage: growing\n---\n# m');
    const git = (args, date) => execFileSync('git', args, {
      cwd: root, stdio: 'ignore',
      env: { ...process.env, GIT_AUTHOR_DATE: date, GIT_COMMITTER_DATE: date, GIT_AUTHOR_NAME: 't', GIT_AUTHOR_EMAIL: 't@t', GIT_COMMITTER_NAME: 't', GIT_COMMITTER_EMAIL: 't@t' },
    });
    git(['init', '-q']);
    writeFileSync(path.join(bundle, 'old take.wav'), 'wav');
    git(['add', '-A']); git(['commit', '-qm', 'old', '--no-verify'], '2026-05-04T12:00:00Z');
    writeFileSync(path.join(bundle, 'new take.wav'), 'wav');
    git(['add', '-A']); git(['commit', '-qm', 'new', '--no-verify'], '2026-10-22T12:00:00Z');
    // A worktree checkout stamps every file with today: make the OLD take look newest.
    const today = new Date('2026-10-25T09:00:00Z');
    const later = new Date(today.getTime() + 60000);
    utimesSync(path.join(bundle, 'new take.wav'), today, today);
    utimesSync(path.join(bundle, 'old take.wav'), later, later);
    // A file not yet committed has only its mtime, and keeps it.
    writeFileSync(path.join(bundle, 'fresh.png'), 'png');
    utimesSync(path.join(bundle, 'fresh.png'), today, today);
    const r = materializeScroll({ palaceRoot: root, home: 'Murmuration', board: [], tsNow: '2026-10-25T10:00:00Z' });
    const t = readFileSync(r.scrollPath, 'utf8');
    const fresh = t.indexOf('[fresh.png](Projects/Murmuration/fresh.png) · 2026-10-25');
    const recent = t.indexOf('[new take.wav](Projects/Murmuration/new take.wav) · 2026-10-22');
    const old = t.indexOf('[old take.wav](Projects/Murmuration/old take.wav) · 2026-05-04');
    expect(fresh).toBeGreaterThan(-1);
    expect(recent).toBeGreaterThan(fresh);
    expect(old).toBeGreaterThan(recent);
  });

  test('entry-inside-bundle layout (BLUELINE) resolves the holding folder as the bundle', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-scroll-'));
    mkdirSync(path.join(root, 'Projects', 'BLUELINE'), { recursive: true });
    writeFileSync(path.join(root, 'Projects', 'BLUELINE', 'BLUELINE.md'), '---\ntype: project\nstatus: active\nstage: growing\n---\n# b');
    expect(resolveBundleDir(root, 'BLUELINE').bundleDir).toBe(path.join(root, 'Projects', 'BLUELINE'));
    expect(scrollPathFor(root, 'BLUELINE')).toBe(path.join('Projects', 'BLUELINE', 'BLUELINE — scroll.md'));
    const r = materializeScroll({ palaceRoot: root, home: 'BLUELINE', board: [], tsNow: '2026-09-23T00:00:00Z' });
    expect(existsSync(path.join(root, 'Projects', 'BLUELINE', 'BLUELINE — scroll.md'))).toBe(true);
    expect(existsSync(path.join(root, 'Projects', 'BLUELINE', 'BLUELINE'))).toBe(false);
    expect(r.written).toBe(true);
  });

  test('returns written:false for a missing entry and for dry runs', () => {
    palace();
    expect(materializeScroll({ palaceRoot: root, home: 'Ghost' })).toEqual({ written: false, reason: 'entry-file-not-found' });
    const r = materializeScroll({ palaceRoot: root, home: HOME, board: BOARD, dryRun: true, tsNow: '2026-06-10T00:00:00Z' });
    expect(r.written).toBe(false);
    expect(existsSync(r.scrollPath)).toBe(false);
  });
});

describe('payloadProse — messages with no canonical prose still read on the trail', () => {
  test('BLUELINE-style result payloads render their own fields; path arrays become artifacts', async () => {
    const { payloadProse, payloadPathArtifacts } = await import('../../src/scroll-file.js');
    const p = { kind: 'result', entry: 'BLUELINE', move: 'M3.7 test', verdict: 'seed-lock wins', design_rule: 'flow field = spine', next: 'Track II', proof: ['Projects/BLUELINE/proofs/a.md', 'Projects/BLUELINE/proofs/b.png'], cost_usd_cumulative: 3.2, worktree: 'wt' };
    const prose = payloadProse(p);
    expect(prose).toContain('**move:** M3.7 test');
    expect(prose).toContain('**design rule:** flow field = spine');
    expect(prose).not.toContain('worktree');
    expect(prose).not.toContain('proof');
    expect(payloadPathArtifacts(p)).toEqual([{ path: 'Projects/BLUELINE/proofs/a.md', caption: null }, { path: 'Projects/BLUELINE/proofs/b.png', caption: null }]);
    const s = renderMakingSection(msg({ id: 'r1', payload: p }));
    expect(s).toContain('### 2026-06-06 — M3.7 test');
    expect(s).toContain('[b.png](Projects/BLUELINE/proofs/b.png)');
    expect(payloadProse({ content: 'canon wins' , move: 'x' })).toBe('canon wins');
    expect(payloadProse(null)).toBe('');
  });
});

describe('the plan', () => {
  const OLD = [
    'head', MARK.nowStart, 'NOW', MARK.nowEnd, '', '## Standing Orders', '', MARK.ordersStart, 'prefer beryl', MARK.ordersEnd, '',
    '## The making', '', MARK.makingStart, '<!-- scroll:entry id="a" -->\n### 2026-09-01 — old\n<!-- /scroll:entry -->', MARK.makingEnd, '',
  ].join('\n');

  test('an older scroll gains an empty Plan zone just above Standing Orders, once', () => {
    const t = ensurePlanZone(OLD);
    expect(t.indexOf('## Plan')).toBeLessThan(t.indexOf('## Standing Orders'));
    expect(t.indexOf(MARK.nowEnd)).toBeLessThan(t.indexOf(MARK.planStart));
    expect(readPlan(t)).toBe('');
    expect(ensurePlanZone(t)).toBe(t);
    expect(readStandingOrders(t)).toBe('prefer beryl');
  });

  test('applyPlan replaces the zone and logs the change on the trail, quoting the plan it replaced', () => {
    const first = applyPlan(OLD, { plan: 'Go up.\n\n1. Make the stair.', id: 'plan-1', why: 'agreed in the 2026-09-25 session', ts: '2026-09-25T10:00:00Z' });
    expect(first.applied).toBe(true);
    expect(readPlan(first.text)).toBe('Go up.\n\n1. Make the stair.');
    expect(first.text).toContain('### 2026-09-25 — Plan agreed');
    expect(first.text).toContain('agreed in the 2026-09-25 session');
    // the plan section is the newest on the trail
    expect(first.text.indexOf('id="plan-1"')).toBeLessThan(first.text.indexOf('id="a"'));
    expect(readPlanInfo(first.text)).toEqual({ text: 'Go up.\n\n1. Make the stair.', revised: '2026-09-25T10:00:00Z', id: 'plan-1' });

    const second = applyPlan(first.text, { plan: 'Go down.', id: 'plan-2', headline: 'reverse the staircase', why: 'the descent reads clearer', ts: '2026-09-26T10:00:00Z' });
    expect(second.applied).toBe(true);
    expect(second.text).toContain('### 2026-09-26 — Plan revised: reverse the staircase');
    expect(second.text).toContain('_The plan before this change:_');
    expect(second.text).toContain('> Go up.');
    expect(readPlanInfo(second.text).id).toBe('plan-2');
    // idempotent on id; unchanged text and scroll markers are refused
    expect(applyPlan(second.text, { plan: 'Go sideways.', id: 'plan-2' }).reason).toBe('already-applied');
    expect(applyPlan(second.text, { plan: 'Go down.', id: 'plan-3' }).reason).toBe('unchanged');
    // two direct writes in the same second are two changes, not one
    const a = applyPlan(second.text, { plan: 'Go left.', ts: '2026-09-27T10:00:00-04:00' });
    const b = applyPlan(a.text, { plan: 'Go right.', ts: '2026-09-27T10:00:00-04:00' });
    expect(b.applied).toBe(true);
    expect(b.id).toBe(`${a.id}-2`);
    expect(readPlan(b.text)).toBe('Go right.');
    expect(applyPlan(second.text, { plan: `x ${MARK.makingStart}`, id: 'plan-4' }).reason).toBe('plan-contains-scroll-markers');
  });

  const ASK = msg({ id: 'shep-010', ts: '2026-09-25T09:00:00Z', to: 'TRICKSTER', type: 'RESOURCE_REQUEST', board: 'TRICKSTER', request_id: 'shep-010',
    payload: { kind: 'plan_revision', decision_topic: 'glide before timbre', headline: 'put the glide before the timbre', rationale: 'Catch-up — the staircase holds. Building it showed the glide is what sells it.', plan: 'Go up, gliding.\n\n1. Add the glide.\n2. Then the timbre.', options: [{ id: 'adopt', label: 'adopt' }, { id: 'keep', label: 'keep' }] } });

  test('a plan_revision ask is adopted only by a grant choosing "adopt"', () => {
    const adopt = msg({ id: 'g1', ts: '2026-09-25T11:00:00Z', from: 'TRICKSTER', to: HOME, type: 'RESOURCE_GRANT', board: 'TRICKSTER', re: 'shep-010', payload: { option_id: 'adopt' } });
    const keep = { ...adopt, id: 'g2', payload: { option_id: 'keep' } };
    const deny = { ...adopt, id: 'g3', type: 'RESOURCE_DENY', payload: {} };
    expect(adoptedPlanRevisions([ASK], HOME)).toEqual([]);
    expect(adoptedPlanRevisions([ASK, adopt], HOME).map((r) => r.request_id)).toEqual(['shep-010']);
    expect(adoptedPlanRevisions([ASK, keep], HOME)).toEqual([]);
    expect(adoptedPlanRevisions([ASK, adopt, deny], HOME)).toEqual([]);
  });

  test('an open plan_revision ask shows in Now; an off-plan made thing is labelled on the trail', () => {
    const now = computeNow({ home: HOME, board: [ASK], state: null, tsNow: '2026-09-25T00:00:00Z', plan: { text: 'Go up.', revised: '2026-09-20T00:00:00Z' } });
    const text = renderNow(now, { home: HOME });
    expect(text).toContain('- **Plan:** agreed 2026-09-20 (5 days ago) · 0 made things since · **a proposed revision is waiting on you**');
    expect(text).toContain('proposed plan revision: glide before timbre');
    const s = renderMakingSection(msg({ id: 'o1', payload: { kind: 'shipped_artifact', headline: 'a descending version', off_plan: 'descent might teach the illusion faster' } }));
    expect(s).toContain('— Off plan — a descending version');
    expect(s).toContain('_Off plan — descent might teach the illusion faster. Offered as proof of a different direction');
    expect(s).not.toContain('**off plan:**');
  });

  describe('on disk', () => {
    let root;
    afterEach(() => { if (root) rmSync(root, { recursive: true, force: true }); root = null; });
    function palace(board) {
      root = mkdtempSync(path.join(tmpdir(), 'palace-plan-'));
      mkdirSync(path.join(root, 'Projects'), { recursive: true });
      writeFileSync(path.join(root, 'Projects', `${HOME}.md`), '---\ntype: project\nstatus: active\nstage: growing\n---\n# x');
      mkdirSync(path.join(root, '_ops/swarm/persistent'), { recursive: true });
      writeFileSync(path.join(root, '_ops/swarm/persistent/blackboard.jsonl'), board.map((m) => JSON.stringify(m)).join('\n') + '\n');
    }

    test('an adopted proposal becomes the plan on the next look, once', () => {
      const adopt = msg({ id: 'g1', ts: '2026-09-25T11:00:00Z', from: 'TRICKSTER', to: HOME, type: 'RESOURCE_GRANT', board: 'TRICKSTER', re: 'shep-010', payload: { option_id: 'adopt', notes: 'yes, glide first' } });
      palace([ASK, adopt]);
      const r1 = materializeScroll({ palaceRoot: root, home: HOME, tsNow: '2026-09-25T12:00:00Z' });
      expect(r1.plan_adopted).toEqual(['shep-010']);
      const t1 = readFileSync(r1.scrollPath, 'utf8');
      expect(readPlan(t1)).toBe('Go up, gliding.\n\n1. Add the glide.\n2. Then the timbre.');
      expect(t1).toContain('### 2026-09-25 — Plan agreed: put the glide before the timbre');
      expect(t1).toContain('Loudon: "yes, glide first"');
      expect(t1).toContain('- **Plan:** agreed 2026-09-25 (today)');
      const r2 = materializeScroll({ palaceRoot: root, home: HOME, tsNow: '2026-09-25T13:00:00Z' });
      expect(r2.plan_adopted).toEqual([]);
      expect((readFileSync(r2.scrollPath, 'utf8').match(/id="plan-shep-010"/g) || []).length).toBe(1);
    });

    test('writePlan creates the scroll if needed and logs the change', () => {
      palace([]);
      const r = writePlan({ palaceRoot: root, home: HOME, plan: 'Go up.', why: 'agreed with Loudon', ts: '2026-09-25T10:00:00Z' });
      expect(r.written).toBe(true);
      const t = readFileSync(path.join(root, r.path), 'utf8');
      expect(readPlan(t)).toBe('Go up.');
      expect(t).toContain('agreed with Loudon');
      expect(writePlan({ palaceRoot: root, home: HOME, plan: 'Go up.' }).error).toBe('unchanged');
    });
  });
});

// ── Now from what the page has (SCHEMA v1.28) ───────────────────────────────
// A ledger no longer makes a page a ceremony. A project that keeps one stays a
// project — its board block and its runs block, one renderer, one materializer;
// a page with a diary shows its last encounter; any page takes a Plan.
describe('a page\'s Now, from what the page has', () => {
  let root;
  afterEach(() => { if (root) rmSync(root, { recursive: true, force: true }); root = null; });

  function palace() {
    root = mkdtempSync(path.join(tmpdir(), 'palace-has-'));
    mkdirSync(path.join(root, `Projects/${HOME}`), { recursive: true });
    writeFileSync(path.join(root, 'Projects', `${HOME}.md`), '---\ntitle: "Shepard Tone Synthesizer"\ntype: project\nstatus: active\nstage: growing\n---\n# x\n\n**As of last consolidation:** cycle 4');
    const agentDir = path.join(root, '_ops/agents/permanent/shepard');
    mkdirSync(agentDir, { recursive: true });
    writeFileSync(path.join(agentDir, 'state.json'), JSON.stringify(STATE));
    writeFileSync(path.join(agentDir, 'history.jsonl'), HISTORY.map((e) => JSON.stringify(e)).join('\n') + '\n');
    mkdirSync(path.join(root, '_ops/swarm/persistent'), { recursive: true });
    writeFileSync(path.join(root, '_ops/swarm/persistent/blackboard.jsonl'), BOARD.map((m) => JSON.stringify(m)).join('\n') + '\n');
    return agentDir;
  }

  test('a page with nothing but the board renders as it always did', () => {
    const now = computeNow({ home: HOME, board: BOARD, state: STATE, history: HISTORY, meta: { data: { type: 'project' } }, tsNow: 'T' });
    const text = renderNow(now, { home: HOME });
    expect(text).toContain("> _Regenerated T from the board, the steward's runtime, the entry's frontmatter and git. This zone is machine-owned — the project is steered by the **Plan** and **Standing Orders** below, never here._");
    expect(text).not.toContain('**Version:**');
    expect(text).not.toContain('### Owed');
  });

  test('a stewarded project that keeps a tuning ledger shows its board AND its runs, and stays a project', () => {
    const agentDir = palace();
    writeFileSync(path.join(root, `Projects/${HOME}/${HOME} — tuning.md`), [
      '---', `title: "${HOME} — tuning"`, 'ledger: tuning', 'standards:', '  for: what each cycle taught', '---', '', `# ${HOME} — tuning`, '',
      '## From cycle 33 — 2026-06-05', '', '1. **Velocity layers thin.** Owed: widen the pool to five takes.',
      '- run · 2026-06-05 · cycle 33 · taught item 1',
      '- from Loudon · 2026-06-06 · Re-render the top octave once. · owed', '',
    ].join('\n'));
    const r = materializeScroll({ palaceRoot: root, home: HOME, agentDir, tsNow: '2026-06-10T00:00:00Z' });
    expect(r.kind).toBe('project');
    const t = readFileSync(r.scrollPath, 'utf8');
    // board block
    expect(t).toMatch(/\*\*Steward:\*\* cycle 6/);
    expect(t).toContain('- **Waiting on you:** 1 open ask');
    expect(t).toContain('### Open asks');
    // runs block — no version on the page, so all runs are counted
    expect(t).not.toContain('**Version:**');
    expect(t).toContain("- **Runs:** 1 run on 1 day, counted from the ledger's run lines");
    expect(t).toContain('- **Last run:** 2026-06-05 — cycle 33 · taught item 1\n');
    expect(t).toMatch(/\*\*Owed in the ledger:\*\* 2 — item 1 and 1 order from Loudon/);
    expect(t).toContain('### Runs\n');
    expect(t).toContain('- **From Loudon, 2026-06-06.** Re-render the top octave once.');
    expect(t).toContain("the board, the steward's runtime, the entry's frontmatter, its tuning ledger and git");
    // the trail: the made thing and the run, newest first; a Plan zone like any scroll
    expect(t.indexOf('id="shep-003"')).toBeLessThan(t.indexOf('### 2026-06-05 — cycle 33'));
    expect(t).toContain(MARK.planStart);
    expect(t).toContain(ORDERS_PLACEHOLDER);   // a project's standing orders, unchanged by the ledger
  });

  test('a page that keeps a ledger and is no ceremony takes a Plan, and opens as a page', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-maker-'));
    mkdirSync(path.join(root, 'Shop/Hero and Avatar Maker'), { recursive: true });
    writeFileSync(path.join(root, 'Shop/Hero and Avatar Maker.md'), '---\ntitle: "Hero and Avatar Maker"\ntype: maker\nstatus: alive\n---\n# Maker\n');
    writeFileSync(path.join(root, 'Shop/Hero and Avatar Maker/Hero and Avatar Maker — tuning.md'), '# t\n\n- run · 2026-10-14 · Kuramoto Coupling, hero + avatar · nothing new\n- run · 2026-10-15 · Spinoza, hero · nothing new\n');
    const r = materializeScroll({ palaceRoot: root, home: 'Hero and Avatar Maker', tsNow: '2026-10-15T20:00:00Z', board: [] });
    expect(r.kind).toBe('page');
    const t = readFileSync(r.scrollPath, 'utf8');
    expect(t).toContain('- **Runs:** 2 runs on 2 days');
    expect(t).toContain('- **Last run:** 2026-10-15 — Spinoza, hero · nothing new');
    expect(t).not.toContain('Waiting on you');   // it has never spoken on the board
    expect(t).toContain("> The page's front door.");
    const w = writePlan({ palaceRoot: root, home: 'Hero and Avatar Maker', plan: 'Give every canon entry its face.', why: 'first plan', ts: '2026-10-15T21:00:00+00:00' });
    expect(w.written).toBe(true);
    expect(readPlan(readFileSync(r.scrollPath, 'utf8'))).toBe('Give every canon entry its face.');
  });

  test('a page with a diary shows its last encounter; a private one never reaches a tracked scroll', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-diary-scroll-'));
    mkdirSync(path.join(root, 'People/Brian Eno'), { recursive: true });
    writeFileSync(path.join(root, 'People/Brian Eno.md'), '---\ntitle: "Brian Eno"\ntype: person\n---\n# Eno\n');
    const diary = path.join(root, 'People/Brian Eno/Brian Eno — diary.md');
    writeFileSync(diary, '---\nledger: diary\nstandards:\n  for: his memory\n  kept: git\n---\n\n## Encounter 3 — a walk with John Cage · 2026-07-02\n');
    const a = materializeScroll({ palaceRoot: root, home: 'Brian Eno', tsNow: 'T', board: [], dryRun: true }).text;
    expect(a).toContain('- **Last encounter:** Encounter 3 — a walk with John Cage · 2026-07-02 — [[Brian Eno — diary]]');
    expect(a).toContain("from the entry's frontmatter, its diary and git");
    expect(a).not.toContain('**Runs');
    writeFileSync(diary, '---\nledger: diary\nstandards:\n  for: his memory\n  kept: "private: this machine only"\n---\n\n## Encounter 4 — something of his · 2026-07-03\n');
    const b = materializeScroll({ palaceRoot: root, home: 'Brian Eno', tsNow: 'T', board: [], dryRun: true }).text;
    expect(b).toContain('- **Diary:** kept privately on this machine — not read into this scroll');
    expect(b).not.toContain('something of his');
  });
});

describe('what keeps being left rough (Loudon, 2026-10-16): Now lists recurring notes, oldest first', () => {
  // A trail as the scroll keeps it, newest first, each section carrying its cycle.
  const section = (id, cycle, rough) => [
    `<!-- scroll:entry id="${id}" -->`, `### 2026-10-${String(cycle - 20).padStart(2, '0')} — cycle ${cycle} — made a thing`, '', 'What I made.', '',
    ...(rough ? [`_Left rough:_ ${rough}`, ''] : []), `<sub>\`${id}\` · BROADCAST on GENERAL</sub>`, '<!-- /scroll:entry -->',
  ].join('\n');
  const trail = (...secs) => `## Now\n\n${MARK.makingStart}\n${secs.reverse().join('\n\n')}\n`;

  test('"heard", "listened" and "unheard" with "no one", "nobody", "haven\'t" read as the same phrase', () => {
    for (const s of ['No one has heard it.', 'Nobody has listened yet.', "I haven't heard the tunes.", 'Unheard, by me or by you.']) {
      expect(roughPhrases(s).has('not hear')).toBe(true);
    }
    expect(roughPhrases('The flute still uses the violin\'s bow attack.').has('bow attack')).toBe(true);
  });

  test('a note said again in new words is one thread, dated from its first cycle, in its latest words', () => {
    const text = trail(
      section('s-22', 22, 'Nobody has heard it yet. The top octave is stretched.'),
      section('s-23', 23, 'The marimba rolls on E5.'),
      section('s-24', 24, "I haven't listened to either build. The flute uses the violin's bow attack."),
      section('s-25', 25, null),
      section('s-26', 26, 'Unheard, by me or by you. And the flute still uses the violin\'s bow attack.'),
    );
    expect(leftRoughNotes(text).map((n) => n.cycle)).toEqual([22, 23, 24, 26]);
    const r = recurringRough(text);
    expect(r.map((x) => [x.since.cycle, x.cycles, x.last.cycle])).toEqual([[22, 3, 26], [24, 2, 26]]);
    expect(r[0].latest).toBe('Unheard, by me or by you.');
    expect(roughLine(r[0])).toBe('- **rough since cycle 22:** Unheard, by me or by you. _(in 3 notes, the latest cycle 26)_');
  });

  test('a thread that stopped recurring, and a note said once, are not listed', () => {
    const text = trail(
      section('s-1', 21, 'Nobody has heard it.'), section('s-2', 22, 'Nobody has heard it.'),
      ...['The marimba rolls.', 'A loop clicks at C3.', 'Torch would not install.', 'The grader pins at the band edge.', 'The report has no players.'].map((r, i) => section(`s-${i + 23}`, i + 23, r)),
    );
    expect(recurringRough(text)).toEqual([]);
  });

  test('Now shows the list under Where this stands, and leaves the section out when nothing recurs', () => {
    const base = computeNow({ home: 'Shep', board: BOARD, state: { iteration: 26, last_active: '2026-10-06T00:00:00Z' }, tsNow: '2026-10-07T00:00:00Z' });
    const rough = [{ since: { cycle: 22, date: '2026-10-02' }, cycles: 3, last: { cycle: 26, date: '2026-10-06' }, latest: 'Nobody has heard it.', first: 'Nobody has heard it.' }];
    const shown = renderNow({ ...base, rough }, { home: 'Shep' });
    expect(shown).toContain('### Left rough, again and again');
    expect(shown.indexOf('### Where this stands')).toBeLessThan(shown.indexOf('### Left rough, again and again'));
    expect(shown.indexOf('### Left rough, again and again')).toBeLessThan(shown.indexOf('### Open asks'));
    expect(shown).toContain('- **rough since cycle 22:** Nobody has heard it. _(in 3 notes, the latest cycle 26)_');
    expect(renderNow(base, { home: 'Shep' })).not.toContain('Left rough, again');
  });
});

// No steward edits the house (2026-10-18): an edit that rode is a workshop
// file, a refused one says why, and each canon edit it proposed shows as
// proposed for canon, owed in its tuning ledger until Loudon's review.
describe('page edits and proposals on the trail', () => {
  const msg = {
    id: 'pe-1', ts: '2026-10-18T09:00:00-04:00', type: 'BROADCAST', board: 'GENERAL', from: 'Demo',
    payload: {
      kind: 'shipped_artifact', headline: 'A probe, and the stage it argues for', content: 'It is alive.',
      page_edits: [{ path: 'Projects/Demo/probe.py', why: 'the probe' }],
      page_edits_refused: [{ path: 'Projects/Demo.md', why: 'stage: sprout', reason: "its own entry: it changes only through Loudon's review: post it in `proposed_edits`", proposal: true }],
      proposed_edits: [
        { page: 'Demo', path: 'Projects/Demo.md', entry: true, exists: true, place: 'frontmatter', words: 'stage: sprout', why: 'two runs proved it alive' },
        { page: '_ops/heartbeat/README.md', path: '_ops/heartbeat/README.md', entry: false, exists: true, place: '§ Posture', words: 'w', why: 'the rule moved' },
        { page: 'Demo Staircase', path: null, entry: false, exists: false, place: '', words: 'w', why: '' },
      ],
      proposed_edits_dropped: [{ page: 'The Shop', why: 'x', reason: 'carries no words' }],
    },
  };

  test('renders the workshop edit, the refusal, each proposal and the one not filed', () => {
    expect(pageEditLines(msg.payload)).toEqual([
      '_Changed in the workshop:_ probe.py — the probe',
      "_Page edit not committed:_ Projects/Demo.md — its own entry: it changes only through Loudon's review: post it in `proposed_edits` (wanted: stage: sprout)",
      "_Proposed for canon:_ Demo (frontmatter) — two runs proved it alive; owed in the tuning ledger until Loudon's review",
      "_Proposed for canon:_ _ops/heartbeat/README.md (§ Posture) — the rule moved; owed in the tuning ledger until Loudon's review",
      "_Proposed for canon:_ Demo Staircase, a new page — no reason given; owed in the tuning ledger until Loudon's review",
      '_Proposal not filed:_ The Shop — carries no words',
    ]);
    const s = renderMakingSection(msg, { cycle: 14 });
    expect(s).toContain('_Proposed for canon:_ Demo (frontmatter)');
    expect(s).not.toContain('**page edits');
    expect(s).not.toContain('**proposed edits');
  });

  test('a message whose only news is a page edit or a proposal still makes the trail', () => {
    expect(isMakingMessage({ type: 'BROADCAST', payload: { kind: 'note', page_edits: [{ path: 'Projects/Demo/notes.md', why: 'x' }] } })).toBe(true);
    expect(isMakingMessage({ type: 'BROADCAST', payload: { kind: 'note', proposed_edits: [{ page: 'Demo', words: 'w' }] } })).toBe(true);
    expect(pageEditLines({ page_edits: [{ path: 'Projects/Demo/notes.md' }] })).toEqual(['_Changed in the workshop:_ notes — no reason given']);
  });
});

describe('the door to a page\'s site (Loudon, 2026-12-03: "yes, create a sub session to create and test this")', () => {
  let root;
  afterEach(() => { if (root) rmSync(root, { recursive: true, force: true }); root = null; });

  function project(home, { site = false, extraHtml = [] } = {}) {
    root = root || mkdtempSync(path.join(tmpdir(), 'palace-door-'));
    const bundle = path.join(root, 'Projects', home);
    mkdirSync(bundle, { recursive: true });
    writeFileSync(path.join(root, 'Projects', `${home}.md`), `---\ntype: project\nstatus: active\nstage: growing\n---\n# ${home}`);
    if (site) {
      mkdirSync(path.join(bundle, 'workshop', 'site'), { recursive: true });
      writeFileSync(path.join(bundle, 'workshop', 'site', 'index.html'), '<!doctype html><title>site</title>');
    }
    for (const rel of extraHtml) {
      mkdirSync(path.dirname(path.join(bundle, rel)), { recursive: true });
      writeFileSync(path.join(bundle, rel), '<!doctype html>');
    }
    return bundle;
  }
  const doorCount = (t) => (t.match(/\*\*The site opens here:\*\*/g) || []).length;

  test('the answers origin is eval-server.mjs\'s own port', async () => {
    const { DEFAULT_PORT } = await import('../../../../loudon-eval/eval-server.mjs');
    expect(ANSWERS_ORIGIN).toBe(`http://127.0.0.1:${DEFAULT_PORT}`);
  });

  test('a project with a site gets the door in Now, near the top, inside the zone', () => {
    project('Synth Templates', { site: true });
    const r = materializeScroll({ palaceRoot: root, home: 'Synth Templates', board: [], tsNow: '2026-12-03T12:00:00Z' });
    const t = readFileSync(r.scrollPath, 'utf8');
    const url = 'http://127.0.0.1:8211/Projects/Synth%20Templates/workshop/site/index.html';
    expect(t).toContain(`- **The site opens here:** [${url}](${url}). If the address does not load, the answers server is not running: from the palace folder run \`node _ops/loudon-eval/eval-server.mjs\`, then open the address again.`);
    expect(doorCount(t)).toBe(1);
    const now = readZone(t, MARK.nowStart, MARK.nowEnd);
    expect(now).toContain('**The site opens here:**');
    // first line after the regenerated note, before the status line
    expect(now.indexOf('**The site opens here:**')).toBeLessThan(now.indexOf('- **Status:**'));
    expect(now.indexOf('_Regenerated ')).toBeLessThan(now.indexOf('**The site opens here:**'));
  });

  test('a project with no site gets no door; stray HTML in proofs, studies and plugin UIs opens none', () => {
    project('Waveguide Synthesizer', { extraHtml: ['proofs/x/index.html', 'study-v1/index.html', 'plugin/ui/index.html', 'site/index.html', 'workshop/index.html', 'workshop/site/other.html'] });
    const r = materializeScroll({ palaceRoot: root, home: 'Waveguide Synthesizer', board: [], tsNow: '2026-12-03T12:00:00Z' });
    expect(doorCount(r.text)).toBe(0);
    expect(r.nowView.site).toBe(null);
    expect(findSite(root, path.join(root, 'Projects', 'Waveguide Synthesizer'))).toBe(null);
  });

  test('re-rendering is idempotent: the door survives every regeneration, exactly once, and the other zones are untouched', () => {
    project('Synth Templates', { site: true });
    const r1 = materializeScroll({ palaceRoot: root, home: 'Synth Templates', board: [], tsNow: '2026-12-03T12:00:00Z' });
    const edited = readFileSync(r1.scrollPath, 'utf8').replace(ORDERS_PLACEHOLDER, 'Keep the catalog playable.');
    writeFileSync(r1.scrollPath, edited);
    const r2 = materializeScroll({ palaceRoot: root, home: 'Synth Templates', board: [], tsNow: '2026-12-03T13:00:00Z' });
    const r3 = materializeScroll({ palaceRoot: root, home: 'Synth Templates', board: [], tsNow: '2026-12-03T13:00:00Z' });
    const t2 = readFileSync(r2.scrollPath, 'utf8');
    const t3 = readFileSync(r3.scrollPath, 'utf8');
    expect(doorCount(t2)).toBe(1);
    expect(t3).toBe(t2);
    // each marker exactly once, in order; the plan, orders and trail unchanged by the door
    for (const m of Object.values(MARK)) expect(t3.split(m).length - 1).toBe(1);
    expect(t3.indexOf(MARK.nowEnd)).toBeLessThan(t3.indexOf(MARK.planStart));
    expect(t3.indexOf(MARK.planEnd)).toBeLessThan(t3.indexOf(MARK.ordersStart));
    expect(t3.indexOf(MARK.ordersEnd)).toBeLessThan(t3.indexOf(MARK.makingStart));
    expect(readStandingOrders(t3)).toBe('Keep the catalog playable.');
    expect(readPlan(t3)).toBe(readPlan(edited));
    expect(t3.slice(t3.indexOf(MARK.planStart))).toBe(edited.slice(edited.indexOf(MARK.planStart)));
    // the site going away takes the door with it
    rmSync(path.join(root, 'Projects', 'Synth Templates', 'workshop'), { recursive: true, force: true });
    const r4 = materializeScroll({ palaceRoot: root, home: 'Synth Templates', board: [], tsNow: '2026-12-03T14:00:00Z' });
    expect(doorCount(r4.text)).toBe(0);
  });

  test('a path with spaces, an em dash and parentheses is percent-encoded, segment by segment', () => {
    expect(answersUrl('Projects/Synth Templates/workshop/site/index.html')).toBe('http://127.0.0.1:8211/Projects/Synth%20Templates/workshop/site/index.html');
    expect(answersUrl('Projects/A — B (draft)/workshop/site/index.html')).toBe('http://127.0.0.1:8211/Projects/A%20%E2%80%94%20B%20%28draft%29/workshop/site/index.html');
    const home = 'Tract — Mirror (two)';
    project(home, { site: true });
    expect(findSite(root, path.join(root, 'Projects', home))).toBe(`Projects/${home}/workshop/site/index.html`);
    const r = materializeScroll({ palaceRoot: root, home, board: [], tsNow: '2026-12-03T12:00:00Z', dryRun: true });
    const url = 'http://127.0.0.1:8211/Projects/Tract%20%E2%80%94%20Mirror%20%28two%29/workshop/site/index.html';
    expect(r.text).toContain(`[${url}](${url})`);
    // the markdown link still parses as one link: no raw ")" inside the address
    expect(/\[(http[^\]]+)\]\((http[^)]+)\)/.exec(r.text).slice(1)).toEqual([url, url]);
  });

  test('renderNow alone: the door shows only when the view carries a site', () => {
    const base = computeNow({ home: 'X', board: [], tsNow: '2026-12-03T12:00:00Z', meta: { data: { type: 'project' } } });
    expect(renderNow(base, { home: 'X' })).not.toContain('The site opens here');
    const withSite = computeNow({ home: 'X', board: [], tsNow: '2026-12-03T12:00:00Z', meta: { data: { type: 'project' } }, site: 'Projects/X/workshop/site/index.html' });
    expect(renderNow(withSite, { home: 'X' })).toContain(siteDoorLine('Projects/X/workshop/site/index.html'));
  });

  test('a site under a dotfolder is not served by the answers server, so it opens no door', () => {
    root = mkdtempSync(path.join(tmpdir(), 'palace-door-'));
    const bundle = path.join(root, '.hidden', 'Y');
    mkdirSync(path.join(bundle, 'workshop', 'site'), { recursive: true });
    writeFileSync(path.join(bundle, 'workshop', 'site', 'index.html'), 'x');
    expect(findSite(root, bundle)).toBe(null);
  });
});
