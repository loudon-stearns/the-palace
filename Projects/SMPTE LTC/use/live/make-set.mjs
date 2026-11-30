#!/usr/bin/env node
// make-set.mjs — LTC Reader in Live: one Set, one track, one click.
//
//   LTC Reader in Live.als   a Live 12 Set with one MIDI track: Live's Sampler holding a
//                            28.8 s LTC tape (29.97 drop, from 00:00:50;00, so the minute's
//                            two skipped numbers go by at ten seconds), then LTC Reader as
//                            the insert after it. Three sections, 13 bars each at 100 bpm:
//                            the tape plays through once per section with a bar of silence
//                            after, and Trust after rides 3, 10, 1. Silent on open.
//
// How: the C++ encoder (../../build/ltc-cli) renders the tape to ltc-tape.wav; an .sfz wraps
// it (one key, one shot, no velocity); the Shopkeeper's live-set.mjs makes a Sampler Set from
// the .sfz and a plugin Set from ../../build/reader with ride.json; the Sampler is lifted into
// the plugin's track ahead of the plugin, its pointee ids renumbered from the Set's counter
// (Live refuses a repeated id), its volume raised from Live's -12 dB default to 0. The clips'
// one held note per section plays the tape. Then the writer's own check reads the Set back,
// and the plugin's real processBlock reads the tape through VST Template's harness, so
// what-the-reader-should-show.json says what Live should show, frame by frame.
//
//   node make-set.mjs          (from anywhere; --force to overwrite the Set)
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { execFileSync, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PALACE = path.resolve(HERE, '../../../..');
const BUILD = path.resolve(HERE, '../../build');
const CLI = path.join(BUILD, 'ltc-cli');
const WRITER = path.join(PALACE, 'Shop/Shopkeeper/probes/2026-10-20-ableton-session/live-set.mjs');
const OUT = path.join(HERE, 'LTC Reader in Live.als');
const TAPE = path.join(HERE, 'ltc-tape.wav');
const SFZ = path.join(HERE, 'ltc-tape.sfz');
const TMP = path.join(HERE, '_tmp');
const force = process.argv.includes('--force');

// 1. the tape: 29.97 drop from 00:00:50;00 (frame 1500: no number is skipped before the first minute),
//    48 kHz, 12 bars at 100 bpm = 28.8 s, at half scale: a few dB above what a reader needs, never clipped
const SR = 48000, SECONDS = 28.8, START_FRAME = 1500, LEVEL = 0.5;
const N = Math.round(SR * SECONDS);
const raw = execFileSync(CLI, ['encode', '29.97 drop', String(SR), String(START_FRAME), '0', String(N), '1'], { maxBuffer: 1 << 28 });
const samples = new Float32Array(raw.buffer, raw.byteOffset, N);
{
  const pcm = Buffer.alloc(N * 2);
  for (let i = 0; i < N; i++) pcm.writeInt16LE(Math.round(samples[i] * LEVEL * 32767), i * 2);
  const head = Buffer.alloc(44);
  head.write('RIFF', 0); head.writeUInt32LE(36 + pcm.length, 4); head.write('WAVE', 8);
  head.write('fmt ', 12); head.writeUInt32LE(16, 16); head.writeUInt16LE(1, 20); head.writeUInt16LE(1, 22);
  head.writeUInt32LE(SR, 24); head.writeUInt32LE(SR * 2, 28); head.writeUInt16LE(2, 32); head.writeUInt16LE(16, 34);
  head.write('data', 36); head.writeUInt32LE(pcm.length, 40);
  fs.writeFileSync(TAPE, Buffer.concat([head, pcm]));
}
fs.writeFileSync(SFZ, `// ltc-tape.sfz — the LTC tape as a one-key instrument for Live's Sampler.
// Written by make-set.mjs. Key C3 plays the tape once at its own speed; velocity changes nothing.
<control> default_path=
<global> amp_veltrack=0 ampeg_attack=0 ampeg_release=0.01
<region> sample=ltc-tape.wav key=60 pitch_keycenter=60 loop_mode=one_shot
`);
console.log(`tape: ${SECONDS} s of 29.97 drop from 00:00:50;00 at ${SR} Hz, ${N} samples, ${LEVEL} full scale → ${path.basename(TAPE)}`);

// 2. two Sets from the Shopkeeper's writer
fs.rmSync(TMP, { recursive: true, force: true }); fs.mkdirSync(TMP);
const run = (args) => { const r = spawnSync('node', [WRITER, ...args], { encoding: 'utf8' }); if (r.status !== 0) throw new Error(r.stdout + r.stderr); return r.stdout; };
const sampSet = path.join(TMP, 'sampler.als');
run(['library', SFZ, '--out', sampSet]);
run(['plugin', path.join(BUILD, 'reader'), '--recipe', path.join(HERE, 'ride.json'), '--out', OUT, ...(force ? ['--force'] : [])]);

// 3. the Sampler ahead of the plugin (the craft is Blood Compressor's drums-into-plugin.mjs)
const read = (f) => zlib.gunzipSync(fs.readFileSync(f)).toString('utf8');
const POINTEES = /<(AutomationTarget|[A-Za-z]*ModulationTarget|Pointee|ControllerTargets\.\d+) Id="(\d+)"/g;
function element(xml, tag, from = 0) {
  const open = new RegExp('<' + tag + '(?=[\\s/>])', 'g'); open.lastIndex = from;
  const m = open.exec(xml); if (!m) return null;
  const start = m.index, gt = xml.indexOf('>', start);
  if (xml[gt - 1] === '/') return { start, end: gt + 1, text: xml.slice(start, gt + 1) };
  const re = new RegExp('<' + tag + '(?=[\\s/>])|</' + tag + '>', 'g'); re.lastIndex = gt + 1;
  let depth = 1, n;
  while ((n = re.exec(xml))) {
    if (n[0][1] === '/') { if (--depth === 0) return { start, end: n.index + n[0].length, text: xml.slice(start, n.index + n[0].length) }; }
    else { const g = xml.indexOf('>', n.index); if (xml[g - 1] !== '/') depth++; }
  }
  throw new Error('unclosed <' + tag + '>');
}
let xml = read(OUT);
const samp = read(sampSet);
let next = Number(xml.match(/<NextPointeeId Value="(\d+)" \/>/)[1]);
let sampler = element(samp, 'MultiSampler').text.replace(POINTEES, (all, tag) => '<' + tag + ' Id="' + (next++) + '"');
sampler = sampler.replace(/^<MultiSampler( Id="\d+")?/, '<MultiSampler Id="0"');
// the tape is in the file relative to the sampler Set's folder; the plugin Set lives one folder up
sampler = sampler.replace(/<RelativePath Value="[^"]*" \/>/, '<RelativePath Value="ltc-tape.wav" />');
{ const vp = element(sampler, 'VolumeAndPan'); const vol = element(vp.text, 'Volume');
  if (!/<Manual Value="-12" \/>/.test(vol.text)) throw new Error('the Sampler volume is not the -12 dB expected');
  sampler = sampler.slice(0, vp.start) + vp.text.slice(0, vol.start) + vol.text.replace('<Manual Value="-12" />', '<Manual Value="0" />') + vp.text.slice(vol.end) + sampler.slice(vp.end); }
xml = xml.replace(/<NextPointeeId Value="\d+" \/>/, '<NextPointeeId Value="' + next + '" />');
const track = element(xml, 'MidiTrack');
let t = track.text;
const devices = element(t, 'Devices');
const plug = devices.text.replace(/^<Devices>\s*/, '').replace(/\s*<\/Devices>$/, '').replace(/^<PluginDevice Id="\d+"/, '<PluginDevice Id="1"');
if (!plug.startsWith('<PluginDevice')) throw new Error('expected the plugin alone on the track');
t = t.slice(0, devices.start) + '<Devices>\n' + sampler + '\n' + plug + '\n</Devices>' + t.slice(devices.end);
t = t.replace(/<Annotation Value="[^"]*" \/>/, '<Annotation Value="' + 'Live\'s Sampler plays a 28.8 s LTC tape (29.97 drop from 00:00:50;00), and LTC Reader, the insert after it, reads it. Each clip plays the tape once; the lane rides Trust after. Made by SMPTE LTC, Projects/SMPTE LTC/use/live.'.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/'/g, '&apos;') + '" />');
xml = xml.slice(0, track.start) + t + xml.slice(track.end);
fs.writeFileSync(OUT, zlib.gzipSync(Buffer.from(xml, 'utf8')));
fs.rmSync(TMP, { recursive: true, force: true });
console.log('Set: Sampler ahead of LTC Reader, NextPointeeId ' + next + ' → ' + path.basename(OUT));
console.log(run(['check', OUT]));

// 4. what Live should show: the plugin's real processBlock over the tape at each trust
const { probe } = await import(path.join(BUILD, 'plugin-reader.mjs'));
const tc = (h, m, s, f) => `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')};${String(f).padStart(2, '0')}`;
const expected = { tape: { rate: '29.97 drop', start: '00:00:50;00', seconds: SECONDS, sampleRate: SR, level: LEVEL }, sections: [] };
for (const trust of [3, 10, 1]) {
  const { at, n } = probe(samples.map((v) => v * LEVEL), SR, { listen: 1, show: 0, trust });
  let frames = 0, first = null, trustedAt = null, aroundMinute = [], lastF = null;
  for (let i = 0; i < n; i++) {
    if (at('trusted', i) === 1 && trustedAt == null) trustedAt = { seconds: i / SR, shows: tc(at('now_h', i), at('now_m', i), at('now_s', i), at('now_f', i)) };
    if (at('heard', i) !== 1) continue;
    const f = { h: at('h', i), m: at('m', i), s: at('s', i), f: at('f', i) };
    frames++;
    if (!first) first = { seconds: i / SR, read: tc(f.h, f.m, f.s, f.f), now: tc(at('now_h', i), at('now_m', i), at('now_s', i), at('now_f', i)) };
    if (f.m === 0 && f.s === 59 && f.f >= 28 || f.m === 1 && f.s === 0 && f.f <= 3) aroundMinute.push(tc(f.h, f.m, f.s, f.f));
    lastF = f;
  }
  expected.sections.push({ trust, framesHeard: frames, firstFrame: first, trustedAt, aroundTheMinute: aroundMinute, lastFrameRead: lastF && tc(lastF.h, lastF.m, lastF.s, lastF.f) });
}
// the tape holds 863 whole frames (28.8 s × 29.97); the reader names 861: the first two are spent measuring the bit and filling the register
fs.writeFileSync(path.join(HERE, 'what-the-reader-should-show.json'), JSON.stringify(expected, null, 2) + '\n');
for (const s of expected.sections) console.log(`trust ${s.trust}: ${s.framesHeard} frames read, first ${s.firstFrame.read} (now ${s.firstFrame.now}) at ${s.firstFrame.seconds.toFixed(3)} s, trusted at ${s.trustedAt ? s.trustedAt.seconds.toFixed(3) + ' s showing ' + s.trustedAt.shows : 'never'}, minute: ${s.aroundTheMinute.join(' ')}, last ${s.lastFrameRead}`);
