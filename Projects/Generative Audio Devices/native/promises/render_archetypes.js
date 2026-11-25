#!/usr/bin/env node
// render_archetypes.js — all eight archetypes through the native engine, each
// as the vocabulary makes it now and, where it names a cutoff word, again with
// the shifted cutoff words of candidate_regions.json (2026-11-25).
// The shifted take keeps the seed's place inside the region: a cutoff that sat
// 30% of the way up 'dark' sits 30% of the way up the new 'dark'.
//   node render_archetypes.js <out-dir>   → one WAV per take, an audition WAV, takes.json
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const HERE = __dirname, NATIVE = path.join(HERE, "..");
const { loadRenderer } = require(path.join(NATIVE, "emit_native.js"));
const R = loadRenderer();
const ARCH = JSON.parse(fs.readFileSync(path.join(NATIVE, "..", "pdl-renderer", "archetypes.json"), "utf8")).archetypes;
const NOW = R.VCV.VCF.params.find(p => p.name === "FREQ").regions;
const NEW = JSON.parse(fs.readFileSync(path.join(HERE, "candidate_regions.json"), "utf8")).regions.VCF.FREQ;
const OUT = path.resolve(process.argv[2] || path.join(NATIVE, "build", "archetypes")); fs.mkdirSync(OUT, { recursive: true });
const ORDER = ["kick", "sub_bass", "pluck", "stab", "bright_lead", "acid_lead", "warm_pad", "drone"];
const W = path.join(NATIVE, "build", "archetype-work"); fs.mkdirSync(W, { recursive: true });

function build(pdlFile, name) {
  const dir = path.join(W, name); fs.mkdirSync(dir, { recursive: true });
  execFileSync("node", [path.join(NATIVE, "emit_native.js"), pdlFile, "--name", name, "--out", path.join(dir, "patch.h")]);
  for (const f of ["gad_kit.h", "host_common.h"]) fs.copyFileSync(path.join(NATIVE, f), path.join(dir, f));
  execFileSync("clang++", ["-std=c++17", "-O2", `-DPATCH_H="patch.h"`, "-I" + dir, path.join(NATIVE, "host_render.cpp"), "-o", path.join(dir, "render")]);
  const wav = path.join(OUT, name + ".wav");
  return { wav, ...JSON.parse(execFileSync(path.join(dir, "render"), [wav]).toString()) };
}

const takes = [];
for (const a of ORDER) {
  const file = path.join(HERE, "archetypes", `${a}-seed-1.pdl`), text = fs.readFileSync(file, "utf8");
  const g = R.resolvePatch(text);
  const filt = Object.keys(g.instanceTypes).find(id => g.instanceTypes[id] === "VCF");
  const word = (ARCH[a].params.vcf || {}).FREQ;
  const now = build(file, `${a} — now`);
  const take = { archetype: a, cutoff_word: typeof word === "string" ? word : null, now };
  if (filt && typeof word === "string") {
    const v = g.knobs[filt].FREQ, [a0, b0] = NOW[word], [a1, b1] = NEW[word];
    const v2 = +(a1 + (v - a0) / (b0 - a0) * (b1 - a1)).toFixed(4);
    const shifted = path.join(W, `${a}-shifted.pdl`);
    fs.writeFileSync(shifted, text + `\n// the shifted '${word}': ${v.toFixed(4)} → ${v2}\n* ${filt}: FREQ = ${v2}\n`);
    take.knob_now = +v.toFixed(4); take.knob_shifted = v2;
    take.cutoff_hz_now = Math.round(261.63 * 2 ** (10 * v - 5)); take.cutoff_hz_shifted = Math.round(261.63 * 2 ** (10 * v2 - 5));
    take.shifted = build(shifted, `${a} — shifted`);
  }
  takes.push(take);
  console.log(a, JSON.stringify({ word: take.cutoff_word, now: [take.knob_now, take.cutoff_hz_now, now.rms], shifted: take.shifted && [take.knob_shifted, take.cutoff_hz_shifted, take.shifted.rms] }));
}

// One audition file: each archetype now, then shifted, a second of silence between.
const list = [], marks = []; let t = 0; const dur = (w) => (fs.statSync(w).size - 44) / (48000 * 4);
const sil = path.join(W, "gap.wav");
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "1", "-c:a", "pcm_s16le", sil]);
for (const k of takes) for (const which of ["now", "shifted"]) if (k[which]) {
  marks.push({ at_s: +t.toFixed(1), take: `${k.archetype} — ${which}` }); list.push(k[which].wav, sil); t += dur(k[which].wav) + 1;
}
const concat = path.join(W, "list.txt"); fs.writeFileSync(concat, list.map(f => `file '${f.replace(/'/g, "'\\''")}'`).join("\n"));
const aud = path.join(OUT, "audition — eight archetypes, now and with the shifted cutoff words.wav");
execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", concat, "-c:a", "pcm_s16le", aud]);
for (const k of takes) for (const which of ["now", "shifted"]) if (k[which]) k[which].wav = path.basename(k[which].wav);
fs.writeFileSync(path.join(OUT, "takes.json"), JSON.stringify({ made: new Date().toISOString(), audition: path.basename(aud), marks, takes }, null, 1));
console.log(marks.map(m => `${m.at_s}s ${m.take}`).join("\n"));
