// For the page offer, not the picture: how many of the 170 cards share a chord in the oracle?
// Takes the instrument's own hash() and CHORDS lines out of the oracle copy (1315454d) and evaluates them,
// so the count is the instrument's arithmetic, not a retyping of it. Card names from deck.json (extract.py).
// Two ways of saying "the same chord": root and shape (what an ear hears), and exact frequencies
// including the small per-voice detune the instrument adds from the hash.  Usage: node chords.mjs
import { readFileSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(join(here, "oracle-copy-1315454d.html"), "utf8");
const hashSrc = html.match(/function hash\(s\) \{[^\n]*\}/)[0];
const chordsSrc = html.match(/const CHORDS = \[[^\n]*\];/)[0];
const chordFn = html.match(/const h = hash\(card\.name\), root = 43 \+ \(h % 14\), set = CHORDS\[\(h >>> 4\) % CHORDS\.length\];/);
const detune = html.match(/\(\(\(h >>> \(8 \+ i\)\) & 7\) - 3\) \* 0\.0012/);
if (!chordFn || !detune) { console.error("the instrument's chord line is not the one this script reads"); process.exit(2); }
const { hash, CHORDS } = new Function(`${hashSrc}\n${chordsSrc}\nreturn { hash, CHORDS };`)();

const names = JSON.parse(readFileSync(join(here, "deck.json"), "utf8")).card_list.map((c) => c.name);
const byShape = new Map(), byExact = new Map();
for (const n of names) {
  const h = hash(n), root = 43 + (h % 14), si = (h >>> 4) % CHORDS.length, set = CHORDS[si];
  const shapeKey = `${root}/${si}`;
  const exactKey = set.map((iv, i) => `${root + iv}:${((h >>> (8 + i)) & 7) - 3}`).join(",");
  byShape.set(shapeKey, [...(byShape.get(shapeKey) || []), n]);
  byExact.set(exactKey, [...(byExact.get(exactKey) || []), n]);
}
const groups = (m) => [...m.values()].filter((g) => g.length > 1);
const out = {
  cards: names.length, roots_possible: 14, shapes: CHORDS.length, chords_possible: 14 * CHORDS.length,
  distinct_root_and_shape: byShape.size,
  cards_sharing_root_and_shape: groups(byShape).reduce((a, g) => a + g.length, 0),
  largest_group: Math.max(...[...byShape.values()].map((g) => g.length)),
  distinct_exact: byExact.size, exact_pairs: groups(byExact),
  heraclitus_shares_root_and_shape_with: [...byShape.values()].find((g) => g.includes("HERACLITUS_FLUX.wav")).filter((n) => n !== "HERACLITUS_FLUX.wav"),
};
writeFileSync(join(here, "chords.json"), JSON.stringify(out, null, 1));
console.log(JSON.stringify(out));
