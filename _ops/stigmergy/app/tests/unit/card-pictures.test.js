// Which of a card's pictures show and which fold (lib/card-pictures.js), and
// that MakingCard draws the fold closed.
import { describe, it, expect } from 'vitest';
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { foldPictures, foldLine, isPicture, FOLD_OVER, SHOWN_UNMARKED } from '../../src/lib/card-pictures.js';
import MakingCard from '../../src/components/projects/MakingCard.jsx';

const pic = (n, extra = {}) => ({ path: `Projects/T/frames/p${n}.png`, caption: `picture ${n}`, ...extra });
const wav = { path: 'Projects/T/a.wav', caption: 'a sound' };

describe('foldPictures', () => {
  it('shows everything on a card with few pictures', () => {
    const light = [pic(1), pic(2), pic(3)];
    expect(light.length).toBe(FOLD_OVER);
    const { shown, folded, marked } = foldPictures(light);
    expect(shown).toEqual(light);
    expect(folded).toEqual([]);
    expect(marked).toBe(false);
  });
  it('unmarked and many: shows the first two, folds the rest, in order', () => {
    const light = [pic(1), pic(2), pic(3), pic(4), pic(5)];
    const { shown, folded, marked } = foldPictures(light);
    expect(shown.map((a) => a.path)).toEqual([pic(1).path, pic(2).path]);
    expect(shown.length).toBe(SHOWN_UNMARKED);
    expect(folded.map((a) => a.path)).toEqual([pic(3).path, pic(4).path, pic(5).path]);
    expect(marked).toBe(false);
  });
  it('never folds sound, and keeps it in its listed place', () => {
    const light = [pic(1), wav, pic(2), pic(3), pic(4)];
    const { shown, folded } = foldPictures(light);
    expect(shown.map((a) => a.path)).toEqual([pic(1).path, wav.path, pic(2).path]);
    expect(folded.every(isPicture)).toBe(true);
    expect(folded.length).toBe(2);
  });
  it("marked: the steward's marks decide, whatever the count", () => {
    const light = [pic(1, { evidence: true }), pic(2), pic(3, { evidence: true })];
    const { shown, folded, marked } = foldPictures(light);
    expect(marked).toBe(true);
    expect(shown.map((a) => a.path)).toEqual([pic(2).path]);
    expect(folded.map((a) => a.path)).toEqual([pic(1).path, pic(3).path]);
  });
  it('marked: many unmarked pictures all show, since the steward chose them', () => {
    const light = [pic(1), pic(2), pic(3), pic(4), pic(5), pic(6, { evidence: true })];
    const { shown, folded } = foldPictures(light);
    expect(shown.length).toBe(5);
    expect(folded.length).toBe(1);
  });
  it('takes an empty or missing list', () => {
    expect(foldPictures(undefined)).toEqual({ shown: [], folded: [], marked: false });
    expect(foldPictures([])).toEqual({ shown: [], folded: [], marked: false });
  });
});

describe('foldLine', () => {
  it('says only how many when the deck does not know what they are', () => {
    expect(foldLine([pic(1), pic(2)], false)).toBe('2 more pictures');
    expect(foldLine([pic(1)], false)).toBe('1 more picture');
  });
  it('says they are checking pictures when the steward marked them', () => {
    expect(foldLine([pic(1), pic(2)], true)).toBe('2 checking pictures, taken to verify the work');
  });
});

describe('MakingCard, folding', () => {
  const base = { id: 'w-steward-057', heading: 'h', fromMessage: true, headline: 'x', prose: '', payload: {}, leftRough: null, nextMoves: [], options: [], decision: null, footer: null };
  it('draws the shown pictures and a closed fold that names the count', () => {
    const light = Array.from({ length: 12 }, (_, i) => pic(i + 1));
    const html = renderToStaticMarkup(React.createElement(MakingCard, { spec: { ...base, artifacts: { light, heavy: [] } } }));
    expect((html.match(/data-testid="artifact-img"/g) || []).length).toBe(2);
    expect(html).toContain('data-testid="folded-pictures"');
    expect(html).toContain('data-open="false"');
    expect(html).toContain('10 more pictures');
  });
  it('draws no fold on a card with few pictures', () => {
    const html = renderToStaticMarkup(React.createElement(MakingCard, { spec: { ...base, artifacts: { light: [pic(1), pic(2)], heavy: [] } } }));
    expect((html.match(/data-testid="artifact-img"/g) || []).length).toBe(2);
    expect(html).not.toContain('data-testid="folded-pictures"');
  });
});
