import { describe, it, expect } from 'vitest';
import { buildQueue } from '../../src/lib/queue-model.js';
import { buildAnswerMessage } from '../../server/scroll-answer.js';
import { liveTakeUps, isTakeUp } from '../../../live-answers.mjs';
import { buildTakeUp, foldNotes } from '../../../../loudon-eval/take-answer.mjs';

// An answer Loudon sends from a scroll is a human_eval note and raises a REVIEW
// NOTE card. The session that acts on it closes it with a take-up
// (_ops/loudon-eval/take-answer.mjs), so he is not asked to click a second
// time. The notes here are built by the real poster (server/scroll-answer.js).

const answer = (section, heading, words, now) => buildAnswerMessage({
  home: 'Kokoro', sectionId: section, heading, question: 'is this how you say RNBO?', sense: 'heard',
  words, marks: [], files: { [`Shop/Kokoro/proofs/${section}/a.m4a`]: 'aaaaaaaaaaaa' }, scrollRel: 'Shop/Kokoro/Kokoro — scroll.md', now,
});
const A = answer('test-three-ways', '2026-11-15 — RNBO, three ways', 'none of these; it is rainbow', '2026-11-25T10:00:00.000Z');
const B = answer('test-rainbow', '2026-11-25 — RNBO said as rainbow', 'yes, that is it', '2026-11-25T12:00:00.000Z');
const take = (note, over = {}) => ({ ...buildTakeUp(foldNotes([note])[0], { by: 'Shop session', commit: 'c19cbafd', changed: 'RNBO is said as rainbow' }), ...over });
const cards = (msgs) => buildQueue(msgs).filter((c) => c.kind === 'human_eval');

describe('a take-up closes the answer it names', () => {
  it('both answers open: one card for the page, two notes', () => {
    const c = cards([A, B]);
    expect(c).toHaveLength(1);
    expect(c[0].notes.map((n) => n.section)).toEqual(['2026-11-15 — RNBO, three ways', '2026-11-25 — RNBO said as rainbow']);
  });

  it('taking up the later one leaves the earlier one open, and the other way round', () => {
    const later = cards([A, B, take(B)]);
    expect(later).toHaveLength(1);
    expect(later[0].notes.map((n) => n.note)).toEqual(['none of these; it is rainbow']);
    expect(later[0].sources).toEqual([A.id]);
    const earlier = cards([A, B, take(A)]);
    expect(earlier[0].notes.map((n) => n.note)).toEqual(['yes, that is it']);
  });

  it('both taken up: no card', () => {
    expect(cards([A, B, take(A), take(B)])).toEqual([]);
  });

  it('a RETRACT of the take-up reopens the note', () => {
    const t = take(B, { id: 'taken-b' });
    const retract = { id: 'r1', type: 'RETRACT', re: 'taken-b', from: 'Shop session', to: '*', ts: '2026-11-26T00:00:00Z', board: 'GENERAL', payload: {} };
    expect(cards([A, B, take(A), t])).toEqual([]);
    const c = cards([A, B, take(A), t, retract]);
    expect(c).toHaveLength(1);
    expect(c[0].notes.map((n) => n.note)).toEqual(['yes, that is it']);
  });

  it('his own grant still answers every send the card showed', () => {
    const grant = { id: 'g1', type: 'RESOURCE_GRANT', re: B.id, from: 'TRICKSTER', to: 'TRICKSTER', ts: '2026-11-25T13:00:00Z', board: 'TRICKSTER', payload: {} };
    expect(cards([A, B, grant])).toEqual([]);
  });

  it('the take-up says who, which commit and what, and is a REPLY to the note', () => {
    const t = take(B);
    expect(isTakeUp(t)).toBe(true);
    expect(t).toMatchObject({ type: 'REPLY', re: B.id, from: 'Shop session', payload: { kind: 'answer_taken', entry: 'Kokoro', section: 'test-rainbow', note_id: B.id, by: 'Shop session', commit: 'c19cbafd', changed: 'RNBO is said as rainbow' } });
    const none = buildTakeUp(foldNotes([B])[0], { by: 'Shop session', noChange: 'the card already says so' });
    expect(none.payload).toMatchObject({ no_change: 'the card already says so' });
    expect(none.payload.changed).toBeUndefined();
    expect(liveTakeUps([A, B, t]).get(B.id)).toBe(t);
    expect(foldNotes([A, B, t]).map((n) => n.state)).toEqual(['open', 'taken']);
  });
});
