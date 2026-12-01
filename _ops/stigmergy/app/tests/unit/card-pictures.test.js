// Which of a card's pictures show and which fold (lib/card-pictures.js), and
// that MakingCard draws the fold closed.
import { describe, it, expect } from 'vitest';
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import { foldPictures, foldLine, isPicture, FOLD_OVER, SHOWN_UNMARKED, layoutLight, isPlainFile, isReadingFile, filesLine, FILES_FOLD_OVER } from '../../src/lib/card-pictures.js';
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

describe('layoutLight: the files a card can only link', () => {
  const file = (name) => ({ path: `Projects/T/offline/${name}`, caption: `what ${name} is` });
  it('lifts plain files out of the pictures and sound, in listed order', () => {
    const light = [pic(1), file('probe.mjs'), wav, file('numbers.json'), pic(2)];
    const { shown, folded, files } = layoutLight(light);
    expect(files.map((a) => a.path)).toEqual([file('probe.mjs').path, file('numbers.json').path]);
    expect(shown.map((a) => a.path)).toEqual([pic(1).path, wav.path, pic(2).path]);
    expect(folded).toEqual([]);
  });
  it('counts pictures without the files between them', () => {
    const light = [pic(1), file('a.py'), pic(2), file('b.py'), pic(3), pic(4)];
    const { shown, folded } = layoutLight(light);
    expect(shown.length).toBe(SHOWN_UNMARKED);
    expect(folded.length).toBe(2);
  });
  it('knows a plain file from one the deck can play', () => {
    expect(isPlainFile(file('patch_page.py'))).toBe(true);
    expect(isPlainFile(file('notes.md'))).toBe(true);
    expect(isPlainFile(pic(1))).toBe(false);
    expect(isPlainFile(wav)).toBe(false);
    expect(isPlainFile({ path: 'Projects/T/index.html' })).toBe(false);
  });
  it('keeps a page of words apart from the working files, so it never folds', () => {
    const light = [file('a.py'), file('draft page.md'), file('b.json'), file('c.mjs'), file('codesign.txt')];
    const { reading, files } = layoutLight(light);
    expect(reading.map((a) => a.path)).toEqual([file('draft page.md').path]);
    expect(files.map((a) => a.path)).toEqual([file('a.py').path, file('b.json').path, file('c.mjs').path, file('codesign.txt').path]);
    expect(isReadingFile(file('README.MD'))).toBe(true);
    expect(isReadingFile(file('CMakeLists.txt'))).toBe(false);   // a log or build file is working matter
    expect(isReadingFile(file('patch_page.py'))).toBe(false);
    expect(isReadingFile({ path: 'Projects/T/index.html' })).toBe(false);
  });
  it('names the count', () => {
    expect(filesLine([file('a'), file('b')])).toBe('2 working files');
    expect(filesLine([file('a')])).toBe('1 working file');
    expect(filesLine([])).toBe('');
  });
});

describe('MakingCard, files and tall pictures', () => {
  const base = { id: 'w-steward-057', heading: 'h', fromMessage: true, headline: 'x', prose: '', payload: {}, leftRough: null, nextMoves: [], options: [], decision: null, footer: null };
  const file = (n) => ({ path: `Projects/T/offline/probe-${n}.mjs`, caption: `probe ${n}` });
  const render = (light) => renderToStaticMarkup(React.createElement(MakingCard, { spec: { ...base, artifacts: { light, heavy: [] } } }));
  it('draws a few files as one list, a line each, with no box per file', () => {
    const html = render([file(1), file(2)]);
    expect((html.match(/data-testid="working-file"/g) || []).length).toBe(2);
    expect(html).toContain('probe-1.mjs');
    expect(html).toContain('probe 1');
    expect(html).not.toContain('data-testid="working-files-toggle"');
    expect(html).not.toContain('data-artifact-type="file"');
  });
  it('folds a long list of files behind one line, closed', () => {
    const files = Array.from({ length: FILES_FOLD_OVER + 1 }, (_, i) => file(i + 1));
    const html = render(files);
    expect(html).toContain('data-testid="working-files-toggle"');
    expect(html).toContain(`${FILES_FOLD_OVER + 1} working files`);
    expect(html).not.toContain('data-testid="working-file"');
  });
  it('shows a page to read on its own line while the scripts beside it fold', () => {
    const scripts = Array.from({ length: FILES_FOLD_OVER + 1 }, (_, i) => file(i + 1));
    const html = render([...scripts, { path: 'Projects/T/draft page.md', caption: 'the page I propose' }]);
    expect(html).toContain('data-testid="reading-files"');
    expect((html.match(/data-testid="reading-file"/g) || []).length).toBe(1);
    expect(html).toContain('draft page.md');
    expect(html).toContain('the page I propose');
    expect(html).toContain(`${FILES_FOLD_OVER + 1} working files`);   // the page is not counted among them
    expect(html).not.toContain('data-testid="working-file"');           // and the scripts stay folded
  });
  it('caps how tall a picture is drawn on the trail', () => {
    const html = render([pic(1)]);
    expect(html).toMatch(/data-testid="artifact-img"[^>]*max-height:80vh/);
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
