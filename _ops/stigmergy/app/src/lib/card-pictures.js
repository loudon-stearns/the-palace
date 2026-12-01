// card-pictures.js — which of a made thing's pictures a card shows, and which
// it folds away. Pure; no DOM, no React; unit-tested. Nothing on the server
// imports it, so it sits outside the Vite config's graph (README § gotchas).
//
// Why (2026-11-29; Loudon, on the Waveguide Synthesizer scroll: "a number of
// images that I think were important for you to design the interaction, but
// are not useful for me to see"): a steward lists every file its cycle made,
// because listing is what commits them. So a card's `artifacts` holds the
// pictures meant for Loudon and the steward's own checking screenshots alike,
// and the trail drew all of them at full width: twelve on one card, three
// quarters of its height.
//
// Two rules, the first one winning:
//   1. Marked. Where any picture on the card carries `evidence: true`, exactly
//      those fold. The steward has said which are which.
//   2. Unmarked. A card with more than FOLD_OVER pictures shows its first
//      SHOWN_UNMARKED and folds the rest. The deck does not know what the
//      folded ones are, so it only says how many.
// Sound is never folded; it takes one line and is there to be heard.

import { detectArtifactType } from './artifact.js';

const PICTURE_EXT = /\.(png|jpe?g|gif|webp|svg)$/i;

export const FOLD_OVER = 3;
export const SHOWN_UNMARKED = 2;

export function isPicture(artifact) {
  return !!(artifact && PICTURE_EXT.test(String(artifact.path || '')));
}

/**
 * Split a card's light artifacts: { shown, folded, marked }.
 * `shown` keeps the listed order (pictures and sound together); `folded` is
 * pictures only; `marked` says whether the steward's own marks decided it.
 */
export function foldPictures(light) {
  const all = Array.isArray(light) ? light.filter(Boolean) : [];
  const pictures = all.filter(isPicture);
  const marked = pictures.some((a) => a.evidence === true);
  let fold;
  if (marked) fold = new Set(pictures.filter((a) => a.evidence === true));
  else if (pictures.length > FOLD_OVER) fold = new Set(pictures.slice(SHOWN_UNMARKED));
  else fold = new Set();
  return { shown: all.filter((a) => !fold.has(a)), folded: all.filter((a) => fold.has(a)), marked };
}

// ── the files a card can only link (2026-11-29, the same remark) ───────────
// A steward also lists its scripts and its files of numbers, so they commit.
// The deck cannot play those; it drew each as a box holding one link, nineteen
// on one Waveguide card. They go in one compact list, a line each, and a list
// longer than FILES_FOLD_OVER folds behind one line of its own.

export const FILES_FOLD_OVER = 3;

/** True for a file the deck cannot play in place: no picture, sound, page, video or pdf. */
export function isPlainFile(artifact) {
  return !!(artifact && detectArtifactType(String(artifact.path || '')) === 'file');
}

// A page of words is the exception among plain files. The brief tells a
// steward to list a draft page in `artifacts` when it wants Loudon to read it
// (shared.md, "list it in `artifacts`, and let the words say…"), so a .md is
// for the reader, not working matter. It never folds: it gets a line of its
// own above the scripts. A .txt stays with the working files: on the scrolls
// as they stand those are logs and build files (codesign.txt, CMakeLists.txt).
const READING_EXT = /\.(md|markdown)$/i;

/** True for a plain file that is a page of words, listed to be read. */
export function isReadingFile(artifact) {
  return isPlainFile(artifact) && READING_EXT.test(String(artifact.path || ''));
}

/**
 * Everything a card needs to lay out its light artifacts:
 * { shown, folded, marked, reading, files }. `reading` are the pages of words
 * and `files` the rest it can only link (scripts, numbers), each in listed
 * order; everything else goes through foldPictures.
 */
export function layoutLight(light) {
  const all = Array.isArray(light) ? light.filter(Boolean) : [];
  const plain = all.filter(isPlainFile);
  return {
    ...foldPictures(all.filter((a) => !isPlainFile(a))),
    reading: plain.filter(isReadingFile),
    files: plain.filter((a) => !isReadingFile(a)),
  };
}

/** The files' one line when they are folded. */
export function filesLine(files) {
  const n = files.length;
  return n ? `${n} working file${n === 1 ? '' : 's'}` : '';
}

/** The fold's one line: what is behind it, in words. */
export function foldLine(folded, marked) {
  const n = folded.length;
  if (!n) return '';
  if (marked) return `${n} checking picture${n === 1 ? '' : 's'}, taken to verify the work`;
  return `${n} more picture${n === 1 ? '' : 's'}`;
}
