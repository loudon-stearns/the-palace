// Read each card for which way its sound leans, on the same five axes the eye hears:
//   dark (-) / bright (+)      — where the weight sits        (heard as the spectral centre)
//   still (-) / moving (+)     — how far the colour travels   (heard as colour travel, octaves)
//   tone (-) / breath (+)      — pitch or noise               (heard as spectral flatness)
//   held (-) / struck (+)      — unfolding or striking        (heard as strikes a second)
//   full (-) / sparse (+)      — how much room is left        (heard as the share of silence)
// A card leans by the words of its guidance and hints (theme and transmission count half). The
// reading is a guess at what a maker would make, never a rule; OVERRIDES fixes the guesses a
// read-through found wrong. Writes "Preset Oracle — card leans.json"; build-deck pours it in.
//   node tools/card-leans.mjs [--show]
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const dir = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const deck = JSON.parse(readFileSync(resolve(dir, "Preset Oracle — deck.json"), "utf8"));
const AXES = {
  bright: [/\b(?:sub\b|subs\b|sub-\w+|subharmonic|subsonic)|\b(low|lowest|deep|dark|darkness|bass|rumble|fundamental|warm|muffled|murk|underwater|heavy|weight|gravity|earth|grave|tomb|cave|black)\w*/g,
           /\b(bright|high|shimmer|sparkl|glass|glitter|bell|air|airy|crystal|light|harmonics|overtone|sizzl|brillian|icy|ice|aurora|silver)\w*|\b(stars?|sun|suns)\b/g],
  moving: [/\b(static|unmoving|still|stillness|fixed|frozen|freeze|unchang|constant|minimal|monoton|single|stasis|stable|motionless|fixed)\w*/g,
           /\b(modulat|evolv|sweep|lfo|shift|morph|chang|chao|flux|portamento|glid|drift|transform|mutat|wander|unstable|instabil|motion|travel|spiral|rising|becom)\w*/g],
  breath:  [/\b(sine|sines|pure|pitch|pitched|tone|tones|tonal|harmonic|additive|resonan|resonator|chord|melod|interval|tuning|tuned|fm|oscillator|organ|choir|sing)\w*/g,
           /\b(noise|grain|granular|texture|breath|wind|crackl|hiss|distort|dust|static|grit|saturat|bitcrush|crush|rough|tape|glitch|scrap|metallic|industrial|chaos)\w*/g],
  struck:  [/\b(drone|drones|sustain|pad|pads|swell|held|hold|long|infinite|endless|unfold|slow|legato|continuous|eternal|ambient|wash|reverb|tail|decay)\w*/g,
           /\b(rhythm|percuss|pluck|sequen|arpeggi|pulse|staccato|beat|step|steps|hit|strike|attack|transient|stutter|click|tick|clock|gate|dance|groove|polyrhythm|accent|trigger)\w*/g],
  sparse:  [/\b(dense|layer|layered|wall|massive|thick|full|stack|cluster|swarm|crowd|many|orchestra|maximal|overwhelm|saturat)\w*/g,
           /\b(silence|silent|space|rest|rests|gap|gaps|sparse|empty|absence|void|pause|nothing|minimal|alone|lonely|single|quiet)\w*/g],
};
// hand corrections after reading the strongest cards on each pole (axis: value, -1..1)
const OVERRIDES = {
  "perseus-b-flat": { bright: -1, struck: 0.6 },
  "aurora-borealis": { bright: 1, moving: 0.4, struck: -0.6 },
  "borges-library": { breath: 0.8 },
  "martin-grid-03": { struck: 0.8, moving: -0.6 },
  "sugimoto-seascape": { struck: -1, moving: 0.4 },
  "parmenides-warehouse-wav": { moving: -0.8, bright: -0.5, struck: -0.6 },
  "wall-e-hello-dolly": { sparse: 0.6, bright: 0.4 },
  "alien-isolation": { bright: 0, sparse: 0.6 },          // "absent of air" is not airy
  "seneca-evening": { breath: -0.4, struck: -0.6, bright: -0.5 }, // slows the breath; it is not noise
  "watts-flow": { moving: 0.3 },
  "tardigrade-survive": { moving: 0 },
  "basho-frog-pond": { moving: 0.2, struck: 0.6, sparse: 0.5 },
  "rumi-intoxication": { bright: 0, moving: 0.9 },
  "abramovic-present": { moving: -0.9, struck: -0.9 },
  "parmenides-static": { moving: -0.8, struck: -0.8 },
};
const count = (re, s) => (s.match(re) || []).length;
const leans = {};
for (const c of deck.cards) {
  const main = `${c.technical} ${c.hints.join(" ")}`.toLowerCase(), side = `${c.theme} ${c.surprise}`.toLowerCase();
  const L = {};
  for (const [axis, [neg, pos]] of Object.entries(AXES)) {
    const n = count(neg, main) + 0.5 * count(neg, side), p = count(pos, main) + 0.5 * count(pos, side);
    L[axis] = n + p ? +((p - n) / (n + p + 1)).toFixed(2) : 0; // shrunk toward zero when few words speak
  }
  Object.assign(L, OVERRIDES[c.id] || {});
  leans[c.id] = L;
}
const out = { made_by: "tools/card-leans.mjs", axes: Object.keys(AXES), leans };
writeFileSync(resolve(dir, "Preset Oracle — card leans.json"), JSON.stringify(out, null, 1) + "\n");
const blank = Object.values(leans).filter((L) => Object.values(L).every((v) => v === 0)).length;
console.log(`${deck.cards.length} cards read · ${blank} lean nowhere`);
if (process.argv.includes("--show")) for (const axis of Object.keys(AXES)) for (const sign of [-1, 1]) {
  const top = deck.cards.map((c) => [c, leans[c.id][axis] * sign]).filter(([, v]) => v > 0).sort((a, b) => b[1] - a[1]);
  console.log(`\n${axis} ${sign < 0 ? "(-)" : "(+)"} · ${top.length} cards`); for (const [c, v] of top.slice(0, 7)) console.log(`  ${v.toFixed(2)} ${c.name} — ${c.technical.slice(0, 90)}`);
}
