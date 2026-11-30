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

/** The fold's one line: what is behind it, in words. */
export function foldLine(folded, marked) {
  const n = folded.length;
  if (!n) return '';
  if (marked) return `${n} checking picture${n === 1 ? '' : 's'}, taken to verify the work`;
  return `${n} more picture${n === 1 ? '' : 's'}`;
}
