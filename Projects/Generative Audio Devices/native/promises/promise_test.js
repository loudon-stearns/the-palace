#!/usr/bin/env node
// promise_test.js — do the feel-words keep their promises? (2026-11-25)
// Every named region in the vocabulary ("dark", "pad", "screaming", …) is a
// promise about how a sound behaves. This renders each region at its midpoint,
// the value an archetype gets when it names it, through the native target's
// engine, measures the one number that region promises, and says kept or broken.
// The native kit follows VCV Fundamental's curves line by line (gad_kit.h), so
// what breaks here breaks in Rack the same way.
//   node promise_test.js            → results.json + a table on stdout
// Renders go to ../build/promises/ (scratch, not kept).
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const HERE = __dirname, NATIVE = path.join(HERE, ".."), B = path.join(NATIVE, "build", "promises");
fs.mkdirSync(B, { recursive: true });

const C3 = 48, C3HZ = 130.81;
// A plain voice: saw → filter → VCA, an amp envelope on the key. `knobs` overrides per instance.
function voice(knobs) {
  const k = (id, d) => "* " + id + ": " + Object.entries({ ...d, ...(knobs[id] || {}) }).map(([p, v]) => `${p} = ${v}`).join(" | ");
  return `@OSC = VCO\n@FILT = VCF\n@AMP_ENV = ADSR\n@AMP = VCA\nKEYBOARD -> OSC\nKEYBOARD:GATE -> AMP_ENV:GATE\n` +
    `OSC:SAW -> FILT:IN\nFILT:LPF -> AMP:IN\nAMP_ENV -> AMP:CV\nAMP:OUT -> OUT:IN1\nAMP:OUT -> OUT:IN2\n` +
    [k("OSC", { FREQ: 0 }), k("FILT", { FREQ: 0.9, RES: 0 }), k("AMP_ENV", { A: 0, D: 0.5, S: 1, R: 0.3 }), k("AMP", { LEVEL: 1 })].join("\n") + "\n";
}
const LFO_ONLY = (r) => `@L = LFO\nL:SIN -> OUT:IN1\nL:SIN -> OUT:IN2\n* L: FREQ = ${r}\n`;

// What each word promises, in one measured number. lo ≤ value < hi keeps it.
const TESTS = [
  { mod: "ADSR", param: "A", measure: "attack_ms", unit: "ms", what: "rise, 10% to 90%",
    patch: (r) => voice({ AMP_ENV: { A: r } }), on: 0.2, off: 6, len: 6.5,
    promise: { instant: [0, 5, "no audible rise; a click is fine"], pluck: [5, 30, "a rise you feel, not hear"], soft: [30, 300, "a rise you hear"], pad: [300, 1e9, "a swell"] } },
  { mod: "ADSR", param: "D", measure: "decay_ms", unit: "ms", what: "fall to −20 dB, sustain at zero",
    patch: (r) => voice({ AMP_ENV: { D: r, S: 0 } }), on: 0.2, off: 8, len: 8.5,
    promise: { snappy: [0, 30, "gone almost at once"], short: [30, 150, "a blip"], medium: [150, 600, "a note that speaks, then goes"], long: [600, 1e9, "rings on"] } },
  { mod: "ADSR", param: "S", measure: "held_rms_db", unit: "dB", what: "held level against sustain at full",
    patch: (r) => voice({ AMP_ENV: { D: 0.3, S: r } }), ref: voice({ AMP_ENV: { D: 0.3, S: 1 } }), on: 0.2, off: 3, len: 3.5,
    promise: { plucked: [-1e9, -20, "nothing held"], low: [-20, -8, "a held shadow"], held: [-8, -2.5, "held, under the attack"], full: [-2.5, 1, "held at full"] } },
  { mod: "ADSR", param: "R", measure: "release_ms", unit: "ms", what: "after key-up, fall to −40 dB",
    patch: (r) => voice({ AMP_ENV: { R: r } }), on: 0.2, off: 1.2, len: 40,
    promise: { gated: [0, 30, "stops with the key"], short: [30, 300, "a short tail"], medium: [300, 1500, "a tail you hear"], long: [1500, 6000, "a long tail"], ambient: [6000, 1e9, "hangs in the air"] } },
  { mod: "VCF", param: "FREQ", measure: "brightness_pct", unit: "% of the raw saw", what: "brightness of a held C3 saw against the unfiltered saw",
    patch: (r) => voice({ FILT: { FREQ: r } }), ref: voice({ FILT: { FREQ: 1 } }), on: 0.2, off: 2, len: 2.3,
    relate: (m, r) => { m.level_vs_raw_db = +(m.held_rms_db - r.held_rms_db).toFixed(1); return +(100 * m.centroid_hz / r.centroid_hz).toFixed(0); },
    promise: { closed: [0, 1e9, "barely anything through", { level: [-1e9, -30] }], dark: [0, 15, "dark, but you hear the note", { level: [-12, 99] }], open: [15, 45, "the note, rounded"], bright: [45, 1e9, "bright"] } },
  { mod: "VCF", param: "RES", measure: "res_peak_db", unit: "dB", what: "most any harmonic rises over the same filter with no resonance", f0: C3HZ,
    patch: (r) => voice({ FILT: { FREQ: 0.6, RES: r } }), ref: voice({ FILT: { FREQ: 0.6, RES: 0 } }),
    relate: (m, r) => +Math.max(...m.harmonics_db.map((h, i) => h - r.harmonics_db[i])).toFixed(1), on: 0.2, off: 2, len: 2.3,
    promise: { clean: [-1e9, 3, "no peak"], present: [3, 9, "a little edge at the cutoff"], vocal: [9, 20, "a vowel"], screaming: [20, 1e9, "whistles"] } },
  { mod: "VCO", param: "FREQ", measure: "pitch_hz", unit: "Hz", what: "pitch, playing C3",
    patch: (r) => voice({ OSC: { FREQ: r } }), on: 0.2, off: 2, len: 2.3,
    promise: { sub: [0, 41, "below the bass, felt more than heard"], low: [41, 125, "bass"], mid: [125, 500, "the middle of the keyboard"], high: [500, 2000, "above the treble staff"], piercing: [2000, 1e9, "piercing"] } },
  { mod: "LFO", param: "FREQ", measure: "rate_hz", unit: "Hz", what: "cycles per second, LFO straight out",
    patch: (r) => LFO_ONLY(r), on: 0, off: 99, len: 100,
    promise: { imperceptible: [0, 0.0625, "slower than one cycle in 16 s"], subtle: [0.0625, 1, "a slow drift"], obvious: [1, 16, "a wobble you can count"], "audio-rate": [20, 1e9, "heard as a tone"] } },
];

const reg = JSON.parse(fs.readFileSync(path.join(NATIVE, "..", "pdl-renderer", "vcv_fundamental_registry.json"), "utf8")).modules;
function render(pdl, tag, t) {
  const dir = path.join(B, tag); fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, "p.pdl"), pdl);          // the word itself, resolved by resolvePatch
  execFileSync("node", [path.join(NATIVE, "emit_native.js"), path.join(dir, "p.pdl"), "--name", tag, "--out", path.join(dir, "patch.h")]);
  for (const f of ["gad_kit.h", "host_common.h"]) fs.copyFileSync(path.join(NATIVE, f), path.join(dir, f));
  execFileSync("clang++", ["-std=c++17", "-O2", `-DPATCH_H="patch.h"`, "-I" + dir, path.join(HERE, "probe.cpp"), "-o", path.join(dir, "probe")]);
  const wav = path.join(dir, "probe.wav");
  execFileSync(path.join(dir, "probe"), [wav, String(C3), String(t.on), String(t.off), String(t.len)]);
  const m = JSON.parse(execFileSync("python3", [path.join(HERE, "measure.py"), wav, String(t.on), String(t.off), ...(t.f0 ? [String(t.f0)] : [])]).toString());
  return { m, wav };
}
// --candidate: test proposed region bounds instead of the vocabulary's own,
// by writing each candidate midpoint as a number (an explicit knob outranks a word).
const CANDIDATE = JSON.parse(fs.readFileSync(path.join(HERE, "candidate_regions.json"), "utf8"));
const useCandidate = process.argv.includes("--candidate");
const results = [];
for (const t of TESTS) {
  const spec = reg[t.mod].params.find(p => p.name === t.param);
  const cand = useCandidate && (CANDIDATE.regions[t.mod] || {})[t.param];
  for (const [region, [a, b]] of Object.entries(cand || spec.regions)) {
    const mid = (a + b) / 2, tag = `${t.mod}-${t.param}-${region}`;
    const { m, wav } = render(t.patch(cand ? +mid.toFixed(4) : region), (cand ? "candidate-" : "") + tag, t);
    if (t.ref) { const r = render(t.ref, `${t.mod}-${t.param}-reference`, t).m; m[t.measure] = t.relate ? t.relate(m, r) : +(m.held_rms_db - r.held_rms_db).toFixed(1); }
    const [lo, hi, says, extra] = t.promise[region];
    const v = m[t.measure];
    let kept = v != null && v >= lo && v < hi, why = [];
    if (v == null) why.push("not measurable");
    if (extra && extra.level) { const L = m.level_vs_raw_db; if (!(L >= extra.level[0] && L < extra.level[1])) { kept = false; why.push(`level ${L} dB`); } }
    results.push({ module: t.mod, param: t.param, region, knob: +mid.toFixed(4), promise: says, measure: t.what, unit: t.unit,
      bounds: [lo, hi], value: v, level_db: m.held_rms_db, level_vs_raw_db: m.level_vs_raw_db, kept, note: why.join("; "), wav: path.relative(NATIVE, wav) });
    console.log(`${kept ? "kept  " : "BROKEN"} ${t.mod}.${t.param} = ${region.padEnd(13)} (knob ${mid.toFixed(3)}): ${t.what} = ${v} ${t.unit} · level ${m.held_rms_db} dB${m.level_vs_raw_db != null ? ` (${m.level_vs_raw_db} vs raw)` : ""} ${why.length ? "· " + why.join("; ") : ""}`);
  }
}
const kept = results.filter(r => r.kept).length;
fs.writeFileSync(path.join(HERE, useCandidate ? "results-candidate.json" : "results.json"), JSON.stringify({ run: new Date().toISOString(), regions: useCandidate ? "candidate_regions.json" : "the vocabulary (vcv_fundamental_registry.json)", engine: "native target (gad_kit.h, Fundamental curves)", kept, total: results.length, results }, null, 1));
console.log(`\n${kept}/${results.length} promises kept`);
