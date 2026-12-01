// forge-drum-rack -- a Live 12 Drum Rack from a kit of one-shots: a .adg preset and a Set that plays it.
//
//   node forge-drum-rack.mjs build kit.json [--out-dir .] [--force]
//   node forge-drum-rack.mjs check "<Set>.als"
//
// kit.json: { name, tempo, pad_device?: "simpler" | "drum-sampler", pads: [{ ..., device? }] } -- otherwise as before:
// kit.json: { name, tempo, pads: [{ note, name, file | layers: [{ file, vel: [min, max] }], choke?, db? }], pattern?: { bars, steps: { "<pad name>": "X.x.o..." } } }
//   steps: X accent 127, x hit 100, o ghost 50. A pad with layers becomes a Sampler zone per layer, split by velocity.
// Every XML element is cloned from a file Live saved (Splice Instrument Forge, format study 2026-10-24):
//   the rack and a pad preset from Live 12's Core Library/Defaults/Slicing/Default.adg,
//   a pad's Simpler from Core Library/Defaults/Instruments/Simpler.adv,
//   a zone from the Ableton Session Writer's sample-part.xml, the Set and Limiter from its templates,
//   and the MIDI track, MIDI clip and in-Set pad branch from the forge's own shells, taken from Live 12.4.6's factory
//   files (move seven, 2026-10-26; the track once came in at -12 dB and armed, the branch from a Set Loudon saved back).
// The XML craft (element, renumber, the pointee regex) is the Session Writer's, copied so this stays one file.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const PALACE = '/Users/loudonstearns/Documents/The Palace';
const WRITER = path.join(PALACE, 'Shop/Shopkeeper/probes/2026-10-20-ableton-session/templates');
const STUDY = path.join(HERE, '..', 'format-study', 'xml');
const SHELLS = path.join(HERE, '..', 'move-7-shells', 'shells');   // the forge's own shells, harvested from Live 12.4.6's factory files (move-7-shells/harvest.mjs)
const LIVE = '/Applications/Ableton Live 12 Suite.app/Contents/App-Resources/Core Library/Defaults';
const HEADER = '<Ableton MajorVersion="5" MinorVersion="12.0_12402" SchemaChangeCount="5" Creator="Ableton Live 12.4.6" Revision="0de5c8fa9a692293676cb7700a15afb2046ee1f7">';
const FIRST_TRACK_ID = 20;
// Live stores a Drum Rack pad's ReceivingNote inverted: stored = 128 - MIDI note (a factory kit's kick, stored 92, sits on C1 = 36;
// a pad written as 42 showed on D5 = 86, Loudon's ear 2026-10-24). SendingNote is not inverted: every pad read stores 60 and plays its sample at root.
const recv = (note) => 128 - note;
// A pattern step: X an accent, x a hit, o a ghost, anything else a rest. A layered pad's ghosts land in its soft layer.
const VELOCITY = { X: 127, x: 100, o: 50 };
// Per-drum levels inside the rack, proposed 2026-10-24 for Loudon's yes: the kick is the reference at 0 dB and the rest sit under it;
// the rack's track then takes the foreground (-4 dB). A pad may name its own "db". Set on the pad's branch mixer (linear amplitude).
const DRUM_DB = [[/kick/, 0], [/808|sub/, -2], [/snare/, -2], [/clap/, -4], [/rim|snap|stick/, -6], [/tom/, -4], [/closed|chh|hat/, -8], [/open|ohh/, -8], [/ride/, -10], [/crash|cymbal/, -10], [/shaker|perc|conga|bongo/, -6], [/fx|riser|impact/, -8]];
const drumDb = (pad) => pad.db != null ? pad.db : (DRUM_DB.find(([re]) => re.test(pad.name.toLowerCase())) || [, -4])[1];
const dbToAmp = (db) => Math.pow(10, db / 20);
// The Slicing default rack comes with eight named macros and five Macro Variations (Hold, Play, Looped Slices…) that map to
// nothing in our pads. Loudon, 2026-10-24: not in our racks until we implement them. Blank them on the rack device.
function bareMacros(rack) {
  for (let i = 0; i < 16; i++) {
    rack = rack.replace(new RegExp('<MacroDisplayNames\\.' + i + ' Value="[^"]*" />'), '<MacroDisplayNames.' + i + ' Value="Macro ' + (i + 1) + '" />');
    rack = rack.replace(new RegExp('<MacroAnnotations\\.' + i + ' Value="[^"]*" />'), '<MacroAnnotations.' + i + ' Value="" />');
    rack = rack.replace(new RegExp('<MacroDefaults\\.' + i + ' Value="[^"]*" />'), '<MacroDefaults.' + i + ' Value="-1" />');
    const mc = element(rack, 'MacroControls.' + i); if (mc) rack = replaceEl(rack, mc, mc.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="0" />'));
  }
  rack = rack.replace(/<MacroVariations>[\s\S]*?<\/MacroVariations>/, '<MacroVariations>\n<MacroSnapshots />\n</MacroVariations>');
  rack = rack.replace(/<AreMacroControlsVisible Value="[^"]*" \/>/, '<AreMacroControlsVisible Value="false" />').replace(/<AreMacroVariationsControlsVisible Value="[^"]*" \/>/, '<AreMacroVariationsControlsVisible Value="false" />');
  return rack;
}
const setMixerVolume = (branchXml, tag, db) => { const mix = element(branchXml, tag); const vol = element(mix.text, 'Volume'); return replaceEl(branchXml, mix, replaceEl(mix.text, vol, vol.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="' + Number(dbToAmp(db).toFixed(10)) + '" />'))); };
const POINTEES = /<(AutomationTarget|[A-Za-z]*ModulationTarget|Pointee|ControllerTargets\.\d+) Id="(\d+)"/g;

// ---- XML craft (the Session Writer's) ----
const readGz = (f) => { const b = fs.readFileSync(f); if (b[0] !== 0x1f || b[1] !== 0x8b) throw new Error(f + ' is not gzip'); return zlib.gunzipSync(b).toString('utf8'); };
const writeGz = (f, xml, force) => { if (fs.existsSync(f) && !force) throw new Error('not overwriting ' + f + ' (pass --force)'); fs.writeFileSync(f, zlib.gzipSync(Buffer.from(xml, 'utf8'))); };
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const renumber = (t, ids) => t.replace(POINTEES, (a, tag) => '<' + tag + ' Id="' + (ids.pointee++) + '"');
function element(xml, tag, from = 0) {
  const open = new RegExp('<' + tag + '(?= |>|/>)', 'g'); open.lastIndex = from;
  const m = open.exec(xml); if (!m) return null;
  const start = m.index, re = new RegExp('<(/?)' + tag + '(?= |>|/>)[^>]*?(/?)>', 'g'); re.lastIndex = start;
  let depth = 0, t;
  while ((t = re.exec(xml))) {
    if (t[1]) { depth--; if (depth === 0) return { start, end: t.index + t[0].length, text: xml.slice(start, t.index + t[0].length) }; }
    else if (!t[2]) depth++;
    else if (depth === 0) return { start, end: t.index + t[0].length, text: xml.slice(start, t.index + t[0].length) };
  }
  throw new Error('unclosed <' + tag + '>');
}
const replaceEl = (xml, el, text) => xml.slice(0, el.start) + text + xml.slice(el.end);
const setValue = (t, tag, v) => { const re = new RegExp('<' + tag + ' Value="[^"]*" />'); if (!re.test(t)) throw new Error('no <' + tag + '>'); return t.replace(re, '<' + tag + ' Value="' + v + '" />'); };
const fmt = (n) => Number.isInteger(n) ? String(n) : String(Number(n.toFixed(10)));
const withId = (xml, i) => xml.replace(/^<([A-Za-z0-9]+)( Id="\d+")?/, '<$1 Id="' + i + '"');

function wavFacts(file) {
  const fd = fs.openSync(file, 'r'); const head = Buffer.alloc(12); fs.readSync(fd, head, 0, 12, 0);
  if (head.toString('ascii', 0, 4) !== 'RIFF' || head.toString('ascii', 8, 12) !== 'WAVE') throw new Error(file + ' is not a WAV');
  let pos = 12, rate = 0, channels = 0, bits = 0, dataBytes = 0; const size = fs.fstatSync(fd).size, chunk = Buffer.alloc(8);
  while (pos + 8 <= size) {
    fs.readSync(fd, chunk, 0, 8, pos); const id = chunk.toString('ascii', 0, 4), len = chunk.readUInt32LE(4);
    if (id === 'fmt ') { const f = Buffer.alloc(16); fs.readSync(fd, f, 0, 16, pos + 8); channels = f.readUInt16LE(2); rate = f.readUInt32LE(4); bits = f.readUInt16LE(14); }
    if (id === 'data') dataBytes = len; pos += 8 + len + (len & 1);
  }
  fs.closeSync(fd); const st = fs.statSync(file);
  return { rate, channels, bits, frames: Math.floor(dataBytes / (channels * bits / 8)), size: st.size, mtime: Math.floor(st.mtimeMs / 1000) };
}

// ---- the pad: one zone, the whole key range, root 60. A pad with one sample is Live's default Simpler; a pad with
// velocity "layers" is Live's default Sampler holding one zone per layer, split by velocity (2026-11-14). Simpler holds one
// sample, so a layered pad needs Sampler's MultiSampler; both keep their zones under Player > MultiSampleMap > SampleParts.
function samplePart(file, i, vel, setDir) {
  const w = wavFacts(file);
  let p = fs.readFileSync(path.join(WRITER, 'sample-part.xml'), 'utf8').trim().replace(/^<MultiSamplePart Id="\d+"/, '<MultiSamplePart Id="' + i + '"');
  p = p.replace(/<Name Value="[^"]*" \/>/, '<Name Value="' + esc(path.basename(file, '.wav')) + '" />');
  if (i > 0) p = p.replace(/<Selection Value="true" \/>/, '<Selection Value="false" />');
  if (vel) { const vr = element(p, 'VelocityRange'); p = replaceEl(p, vr, '<VelocityRange>\n<Min Value="' + vel[0] + '" />\n<Max Value="' + vel[1] + '" />\n<CrossfadeMin Value="' + vel[0] + '" />\n<CrossfadeMax Value="' + vel[1] + '" />\n</VelocityRange>'); }
  p = setValue(p, 'RootKey', 60).replace(/<SampleEnd Value="\d+" \/>/, '<SampleEnd Value="' + (w.frames - 1) + '" />');
  for (const tag of ['SustainLoop', 'ReleaseLoop']) { const el = element(p, tag); p = replaceEl(p, el, '<' + tag + '>\n<Start Value="0" />\n<End Value="' + (w.frames - 1) + '" />\n<Mode Value="' + (tag === 'SustainLoop' ? 0 : 3) + '" />\n<Crossfade Value="0" />\n<Detune Value="0" />\n</' + tag + '>'); }
  const rel = path.relative(setDir, file).split(path.sep).join('/');
  const ref = element(p, 'SampleRef');
  p = replaceEl(p, ref, '<SampleRef>\n<FileRef>\n<RelativePathType Value="1" />\n<RelativePath Value="' + esc(rel) + '" />\n<Path Value="' + esc(file) + '" />\n<Type Value="2" />\n<LivePackName Value="" />\n<LivePackId Value="" />\n<OriginalFileSize Value="' + w.size + '" />\n<OriginalCrc Value="0" />\n<SourceHint Value="" />\n</FileRef>\n<LastModDate Value="' + w.mtime + '" />\n<SourceContext />\n<SampleUsageHint Value="0" />\n<DefaultDuration Value="' + w.frames + '" />\n<DefaultSampleRate Value="' + w.rate + '" />\n<SamplesToAutoWarp Value="0" />\n</SampleRef>');
  return p;
}
// A pad may instead be Live 12's Drum Sampler (DrumCell, from Instruments/Drum Sampler.adv): kit "pad_device": "drum-sampler",
// or a pad's own "device". It holds one sample in UserSample > Value, shaped as Ahlimba Kit.adg's pads are (2026-12-01).
// Its default envelope is Hold 0.3 s then Decay 1 s, so a long 808 would fade before its end; Hold is set to the sample's own
// length (capped at Live's 60 s), so every hit rings whole, as the One-Shot Simpler pads do. A layered pad stays Sampler.
function sampleRef(file, setDir, autoWarp) {
  const w = wavFacts(file), rel = path.relative(setDir, file).split(path.sep).join('/');
  return '<SampleRef>\n<FileRef>\n<RelativePathType Value="1" />\n<RelativePath Value="' + esc(rel) + '" />\n<Path Value="' + esc(file) + '" />\n<Type Value="2" />\n<LivePackName Value="" />\n<LivePackId Value="" />\n<OriginalFileSize Value="' + w.size + '" />\n<OriginalCrc Value="0" />\n<SourceHint Value="" />\n</FileRef>\n<LastModDate Value="' + w.mtime + '" />\n<SourceContext />\n<SampleUsageHint Value="0" />\n<DefaultDuration Value="' + w.frames + '" />\n<DefaultSampleRate Value="' + w.rate + '" />\n<SamplesToAutoWarp Value="' + autoWarp + '" />\n</SampleRef>';
}
const setManual = (xml, tag, v) => { const el = element(xml, tag); if (!el) throw new Error('no <' + tag + '>'); return replaceEl(xml, el, el.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="' + v + '" />')); };
function drumCell(pad, setDir) {
  let d = element(readGz(path.join(LIVE, 'Instruments/Drum Sampler.adv')), 'DrumCell').text;
  d = d.replace(/<LastPresetRef>[\s\S]*?<\/LastPresetRef>/, '<LastPresetRef>\n<Value />\n</LastPresetRef>');
  d = d.replace(/<UserName Value="[^"]*" \/>/, '<UserName Value="' + esc(pad.name) + '" />');
  const us = element(d, 'UserSample');
  d = replaceEl(d, us, '<UserSample>\n<Value>\n' + sampleRef(pad.abs, setDir, 1).replace('<SampleRef>', '<SampleRef Id="0">') + '\n</Value>\n</UserSample>');
  const w = wavFacts(pad.abs);
  d = setManual(d, 'Voice_Envelope_Hold', fmt(Math.min(60, Math.max(0.3, w.frames / w.rate))));
  return { xml: d };
}
const padKind = (pad, kit) => pad.layers?.length > 1 ? 'sampler' : (pad.device || kit.pad_device || 'simpler');
function padDevice(pad, setDir, kit = {}) {
  const layered = pad.layers?.length > 1;
  if (padKind(pad, kit) === 'drum-sampler') return drumCell(pad, setDir);
  let d = element(readGz(path.join(LIVE, layered ? 'Instruments/Sampler.adv' : 'Instruments/Simpler.adv')), layered ? 'MultiSampler' : 'OriginalSimpler').text;
  d = d.replace(/<LastPresetRef>[\s\S]*?<\/LastPresetRef>/, '<LastPresetRef>\n<Value />\n</LastPresetRef>');
  d = d.replace(/<UserName Value="[^"]*" \/>/, '<UserName Value="' + esc(pad.name) + '" />');
  // Sampler's default ignores velocity for level (Vol < Vel 0); Simpler's is 0.35. Match Simpler, so a layered pad still moves within a layer.
  if (layered) { const vv = element(d, 'VolumeVelScale'); d = replaceEl(d, vv, vv.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="0.349999994" />')); }
  // A single-sample pad plays One-Shot (Globals/PlaybackMode 1), as Live's own Sample on Drum Pad Default does: the hit rings
  // to its end whatever the note length. Simpler.adv ships Classic (0), which cut every hit at its 0.2-beat note (2026-11-29).
  if (!layered) { const g = element(d, 'Globals'); d = replaceEl(d, g, g.text.replace(/<PlaybackMode Value="\d+" \/>/, '<PlaybackMode Value="1" />')); }
  const parts = layered ? pad.layers.map((l, i) => samplePart(l.abs, i, l.vel, setDir)) : [samplePart(pad.abs, 0, null, setDir)];
  d = d.replace(/<SampleParts \/>/, '<SampleParts>\n' + parts.join('\n') + '\n</SampleParts>');
  return { xml: d };
}

// ---- the preset: Slicing/Default.adg's GroupDevicePreset with one DrumBranchPreset per pad ----
function buildAdg(kit, pads, setDir) {
  let adg = readGz(path.join(LIVE, 'Slicing/Default.adg'));
  const presets = element(adg, 'BranchPresets');
  const shell = element(presets.text, 'DrumBranchPreset').text;
  const branches = pads.map((pad, i) => {
    let b = shell.replace(/^<DrumBranchPreset Id="\d+"/, '<DrumBranchPreset Id="' + i + '"');
    b = b.replace(/<Name Value="[^"]*" \/>/, '<Name Value="' + esc(pad.name) + '" />');
    const zs = element(b, 'ZoneSettings');
    b = replaceEl(b, zs, '<ZoneSettings>\n<ReceivingNote Value="' + recv(pad.note) + '" />\n<SendingNote Value="60" />\n<ChokeGroup Value="' + (pad.choke || 0) + '" />\n</ZoneSettings>');
    const simp = element(b, 'OriginalSimpler');
    b = replaceEl(b, simp, withId(padDevice(pad, setDir, kit).xml, 0));
    b = b.replace(/<BrowserContentPath Value="[^"]*" \/>/, '<BrowserContentPath Value="" />');
    b = setMixerVolume(b, 'AudioBranchMixerDevice', drumDb(pad));
    return b;
  });
  adg = replaceEl(adg, presets, '<BranchPresets>\n' + branches.join('\n') + '\n</BranchPresets>');
  { const dev = element(adg, 'DrumGroupDevice'); adg = replaceEl(adg, dev, bareMacros(dev.text)); }
  adg = adg.replace(/<UserName Value="Built-In" \/>/, '<UserName Value="' + esc(kit.name) + '" />').replace(/<Annotation Value="Created by: [^"]*" \/>/, '<Annotation Value="Splice Instrument Forge" />');
  return adg;
}

// ---- the Set: the writer's blank, one MIDI track holding the rack as a DrumGroupDevice with DrumBranches ----
function buildAls(kit, pads, setDir) {
  let xml = readGz(path.join(WRITER, 'blank-set.als')).replace(/<Ableton [^>]*>/, HEADER);
  xml = replaceEl(xml, element(xml, 'Tracks'), '<Tracks>\n</Tracks>');
  xml = xml.replace(/<SendsPre>[\s\S]*?<\/SendsPre>/, '<SendsPre />').replace(/<Sends>[\s\S]*?<\/Sends>/g, '<Sends />');
  xml = xml.replace(/<SelectedDocumentViewInMainWindow Value="\d" \/>/, '<SelectedDocumentViewInMainWindow Value="0" />');
  const tempo = kit.tempo || 120;
  let main = element(xml, 'MainTrack'); const tempoEl = element(main.text, 'Tempo');
  let mainText = replaceEl(main.text, tempoEl, tempoEl.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="' + tempo + '" />'));
  const tempoTarget = (tempoEl.text.match(/<AutomationTarget Id="(\d+)"/) || [])[1];
  mainText = mainText.replace(/<AutomationEnvelope Id="\d+">\s*<EnvelopeTarget>\s*<PointeeId Value="(\d+)" \/>[\s\S]*?<\/AutomationEnvelope>/g, (lane, p) => p === tempoTarget ? lane.replace(/<FloatEvent Id="(\d+)" Time="([^"]+)" Value="[^"]*" \/>/g, '<FloatEvent Id="$1" Time="$2" Value="' + tempo + '" />') : lane);
  xml = replaceEl(xml, main, mainText);
  const ids = { pointee: Number(xml.match(/<NextPointeeId Value="(\d+)" \/>/)[1]), track: FIRST_TRACK_ID };
  const scenes = (xml.match(/<Scene Id=/g) || []).length;

  // the rack device: Live 12's DrumGroupDevice from the .adg (Branches empty), filled with Live 11-shaped DrumBranches
  let rack = element(readGz(path.join(LIVE, 'Slicing/Default.adg')), 'DrumGroupDevice').text;
  rack = rack.replace(/<LastPresetRef>[\s\S]*?<\/LastPresetRef>/, '<LastPresetRef>\n<Value />\n</LastPresetRef>');
  rack = bareMacros(rack);
  rack = rack.replace(/<UserName Value="[^"]*" \/>/, '<UserName Value="' + esc(kit.name) + '" />').replace(/<Annotation Value="[^"]*" \/>/, '<Annotation Value="" />');
  const branchShell = fs.readFileSync(path.join(SHELLS, 'DrumBranch.xml'), 'utf8').trim();
  const branches = pads.map((pad, i) => {
    let b = branchShell.replace(/^<DrumBranch Id="\d+"/, '<DrumBranch Id="' + i + '"');
    b = b.replace(/<EffectiveName Value="[^"]*" \/>/, '<EffectiveName Value="' + esc(pad.name) + '" />').replace(/<UserName Value="[^"]*" \/>/, '<UserName Value="' + esc(pad.name) + '" />');
    b = b.replace(/<IsSelected Value="true" \/>/, '<IsSelected Value="' + (i === 0 ? 'true' : 'false') + '" />');
    b = b.replace('<!--DEVICE-->', withId(padDevice(pad, setDir, kit).xml, 0));
    b = setMixerVolume(b, 'MixerDevice', drumDb(pad));
    const bi = element(b, 'BranchInfo');
    b = replaceEl(b, bi, '<BranchInfo>\n<ReceivingNote Value="' + recv(pad.note) + '" />\n<SendingNote Value="60" />\n<ChokeGroup Value="' + (pad.choke || 0) + '" />\n</BranchInfo>');
    return b;
  });
  rack = rack.replace(/<Branches \/>/, '<Branches>\n' + branches.join('\n') + '\n</Branches>');
  if (!rack.includes('<DrumBranch ')) throw new Error('the rack shell had no empty <Branches /> to fill');
  rack = renumber(withId(rack, 0), ids);

  // the clip: the kit's pattern, or one hit per pad
  const beatsPerBar = 4, bars = kit.pattern?.bars || 2, stepsPerBar = 16, notes = [];
  if (kit.pattern) {
    for (const pad of pads) {
      const row = kit.pattern.steps[pad.name]; if (!row) continue;
      [...row].forEach((ch, s) => { if (VELOCITY[ch]) notes.push({ time: s * beatsPerBar / stepsPerBar, duration: 0.2, pitch: pad.note, velocity: VELOCITY[ch] }); });
    }
  } else pads.forEach((pad, i) => notes.push({ time: i, duration: 0.5, pitch: pad.note, velocity: 100 }));
  const length = bars * beatsPerBar;
  // Sampler has no One-Shot, so a layered pad's note is held until that pad's next hit (or the clip's end) and the hit rings.
  for (const pad of pads.filter((p) => p.layers?.length > 1)) {
    const own = notes.filter((n) => n.pitch === pad.note).sort((a, b) => a.time - b.time);
    own.forEach((n, k) => { n.duration = Math.max(0.2, (k + 1 < own.length ? own[k + 1].time : length) - n.time - 0.01); });
  }
  let c = fs.readFileSync(path.join(SHELLS, 'MidiClip.xml'), 'utf8').trim();
  c = c.replace(/^<MidiClip Id="\d+" Time="[^"]+">/, '<MidiClip Id="0" Time="0">');
  c = setValue(c, 'CurrentStart', 0).replace(/<CurrentEnd Value="[^"]*" \/>/, '<CurrentEnd Value="' + fmt(length) + '" />');
  c = replaceEl(c, element(c, 'Loop'), '<Loop>\n<LoopStart Value="0" />\n<LoopEnd Value="' + fmt(length) + '" />\n<StartRelative Value="0" />\n<LoopOn Value="false" />\n<OutMarker Value="' + fmt(length) + '" />\n<HiddenLoopStart Value="0" />\n<HiddenLoopEnd Value="' + fmt(length) + '" />\n</Loop>');
  c = c.replace(/<Name Value="[^"]*" \/>/, '<Name Value="' + esc(kit.name) + '" />');
  c = c.replace(/<ScrollerTimePreserver>[\s\S]*?<\/ScrollerTimePreserver>/, '<ScrollerTimePreserver>\n<LeftTime Value="0" />\n<RightTime Value="' + fmt(length) + '" />\n</ScrollerTimePreserver>').replace(/<TimeSelection>[\s\S]*?<\/TimeSelection>/, '<TimeSelection>\n<AnchorTime Value="0" />\n<OtherTime Value="0" />\n</TimeSelection>');
  const byPitch = new Map(); let noteId = 1;
  for (const n of notes.sort((a, b) => a.time - b.time)) { if (!byPitch.has(n.pitch)) byPitch.set(n.pitch, []); byPitch.get(n.pitch).push('<MidiNoteEvent Time="' + fmt(n.time) + '" Duration="' + fmt(n.duration) + '" Velocity="' + n.velocity + '" OffVelocity="64" NoteId="' + (noteId++) + '" />'); }
  const keyTracks = [...byPitch.entries()].sort((a, b) => a[0] - b[0]).map(([pitch, ev], i) => '<KeyTrack Id="' + i + '">\n<Notes>\n' + ev.join('\n') + '\n</Notes>\n<MidiKey Value="' + pitch + '" />\n</KeyTrack>').join('\n');
  c = c.replace(/<KeyTracks \/>/, '<KeyTracks>\n' + keyTracks + '\n</KeyTracks>').replace(/<NoteIdGenerator>[\s\S]*?<\/NoteIdGenerator>/, '<NoteIdGenerator>\n<NextId Value="' + noteId + '" />\n</NoteIdGenerator>');

  // the track
  let t = fs.readFileSync(path.join(SHELLS, 'MidiTrack.xml'), 'utf8').trim();
  t = t.replace(/^<MidiTrack Id="\d+"/, '<MidiTrack Id="' + (ids.track++) + '"');
  t = renumber(t, ids);
  const nameEl = element(t, 'Name');
  t = replaceEl(t, nameEl, nameEl.text.replace(/<EffectiveName Value="[^"]*" \/>/, '<EffectiveName Value="' + esc(kit.name) + '" />').replace(/<UserName Value="[^"]*" \/>/, '<UserName Value="' + esc(kit.name) + '" />'));
  t = t.replace(/<Color Value="\d+" \/>/, '<Color Value="17" />');
  { const mixer = element(t, 'Mixer'); const vol = element(mixer.text, 'Volume'); t = replaceEl(t, mixer, replaceEl(mixer.text, vol, vol.text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="' + Number(dbToAmp(-4).toFixed(10)) + '" />'))); }   // foreground
  t = t.replace(/<AutomationEnvelopes>[\s\S]*?<\/AutomationEnvelopes>/, '<AutomationEnvelopes>\n<Envelopes />\n</AutomationEnvelopes>');
  t = replaceEl(t, element(t, 'Devices'), '<Devices>\n' + rack + '\n</Devices>');
  const arr = element(t, 'ArrangerAutomation');
  t = replaceEl(t, arr, arr.text.replace(/<Events \/>/, '<Events>\n' + c + '\n</Events>'));
  t = t.replace(/<ClipSlotList>[\s\S]*?<\/ClipSlotList>/g, (all) => { const slot = element(all, 'ClipSlot').text; const slots = []; for (let i = 0; i < scenes; i++) slots.push(slot.replace(/^<ClipSlot Id="\d+">/, '<ClipSlot Id="' + i + '">')); return '<ClipSlotList>\n' + slots.join('\n') + '\n</ClipSlotList>'; });

  xml = replaceEl(xml, element(xml, 'Locators'), '<Locators>\n<Locators>\n<Locator Id="0">\n<LomId Value="0" />\n<Time Value="0" />\n<Name Value="' + esc(kit.name + ' pattern') + '" />\n<Annotation Value="" />\n<IsSongStart Value="true" />\n</Locator>\n</Locators>\n</Locators>');
  // the Limiter on Main, and the counter written back
  let lim = element(readGz(path.join(WRITER, 'Limiter.adv')), 'Limiter').text;
  lim = lim.replace(/<LastPresetRef>[\s\S]*?<\/LastPresetRef>/, '<LastPresetRef>\n<Value />\n</LastPresetRef>');
  lim = replaceEl(lim, element(lim, 'Ceiling'), element(lim, 'Ceiling').text.replace(/<Manual Value="[^"]*" \/>/, '<Manual Value="-1" />'));
  lim = renumber(lim, ids);
  xml = replaceEl(xml, element(xml, 'Tracks'), '<Tracks>\n' + t + '\n</Tracks>');
  main = element(xml, 'MainTrack');
  xml = replaceEl(xml, main, replaceEl(main.text, element(main.text, 'Devices'), '<Devices>\n' + withId(lim, 0) + '\n</Devices>'));
  xml = xml.replace(/<NextPointeeId Value="\d+" \/>/, '<NextPointeeId Value="' + ids.pointee + '" />');
  return xml;
}

function check(file) {
  const xml = readGz(file);
  const next = Number(xml.match(/<NextPointeeId Value="(\d+)" \/>/)[1]);
  const ids = [...xml.matchAll(POINTEES)].map((m) => Number(m[2])); const seen = new Set(), dup = new Set();
  for (const id of ids) { if (seen.has(id)) dup.add(id); seen.add(id); }
  const problems = [];
  if (dup.size) problems.push('repeated pointee ids: ' + [...dup].slice(0, 10).join(', '));
  if (ids.some((id) => id >= next)) problems.push('pointee ids at or above NextPointeeId');
  console.log(path.basename(file) + ': ' + xml.match(/Creator="([^"]*)"/)[1] + ', ' + Math.round(xml.length / 1024) + ' KB of XML; pointees ' + ids.length + ', all unique ' + (dup.size ? 'NO' : 'yes') + ', NextPointeeId ' + next);
  const racks = [...xml.matchAll(/<DrumGroupDevice Id="\d+">/g)];
  for (const r of racks) {
    const rack = element(xml, 'DrumGroupDevice', r.index).text;
    const name = (rack.match(/<UserName Value="([^"]*)" \/>/) || [, '?'])[1];
    const branches = element(rack, 'Branches').text; const re = /<DrumBranch Id="\d+">/g; let b; const pads = [];
    while ((b = re.exec(branches))) {
      const br = element(branches, 'DrumBranch', b.index).text;
      const pname = br.match(/<EffectiveName Value="([^"]*)" \/>/)[1], note = br.match(/<ReceivingNote Value="(\d+)" \/>/)[1], choke = br.match(/<ChokeGroup Value="(\d+)" \/>/)[1];
      const paths = [...br.matchAll(/<Path Value="([^"]*)" \/>/g)].map((p) => p[1]).filter(Boolean);
      if (br.includes('<DrumCell') && /<UserSample>\s*<Value \/>/.test(br)) problems.push(pname + ': Drum Sampler pad holds no sample');
      const missing = paths.filter((p) => !fs.existsSync(p)); for (const p of missing) problems.push(pname + ': sample missing ' + p);
      const bamp = Number((element(element(br, 'MixerDevice').text, 'Volume').text.match(/<Manual Value="([^"]*)" \/>/) || [, '1'])[1]);
      const vels = [...br.matchAll(/<VelocityRange>\s*<Min Value="(\d+)" \/>\s*<Max Value="(\d+)" \/>/g)].map((v) => v[1] + '-' + v[2]);
      if (vels.length > 1) { const sorted = vels.map((v) => v.split('-').map(Number)).sort((a, b) => a[0] - b[0]); for (let k = 1; k < sorted.length; k++) if (sorted[k][0] !== sorted[k - 1][1] + 1) problems.push(pname + ': velocity layers ' + vels.join(', ') + ' leave a gap or overlap'); }
      pads.push(pname + '@' + (128 - Number(note)) + ' ' + (20 * Math.log10(bamp)).toFixed(0) + 'dB' + (choke !== '0' ? ' choke' + choke : '') + (vels.length > 1 ? ' [' + (br.includes('<MultiSampler') ? 'Sampler ' : '') + 'vel ' + vels.join(' / ') + ']' : '') + (br.includes('<DrumCell') ? ' [Drum Sampler]' : '') + (missing.length ? ' MISSING' : ''));
    }
    console.log('  Drum Rack "' + name + '": ' + pads.length + ' pads: ' + pads.join(', '));
    const trk = element(xml, 'MidiTrack'); const tamp = Number((element(element(trk.text, 'Mixer').text, 'Volume').text.match(/<Manual Value="([^"]*)" \/>/) || [, '1'])[1]);
    const locs = [...element(xml, 'Locators').text.matchAll(/<Name Value="([^"]*)" \/>/g)].map((m) => m[1]);
    const named = [...rack.matchAll(/<MacroDisplayNames\.\d+ Value="([^"]*)" \/>/g)].map((m) => m[1]).filter((n) => !/^Macro \d+$/.test(n)); const snaps = (rack.match(/<MacroSnapshot Id=/g) || []).length;
    console.log('  track ' + (20 * Math.log10(tamp)).toFixed(1) + ' dB; locators: ' + (locs.join(', ') || 'none') + '; macros: ' + (named.length ? named.join(', ') : 'bare') + '; variations: ' + snaps);
    if (named.length || snaps) problems.push('rack carries named macros or variations that map to nothing');
  }
  if (!racks.length) console.log('  no Drum Rack');
  console.log('  notes: ' + (element(xml, 'Tracks').text.match(/<MidiNoteEvent /g) || []).length + '; tempo ' + element(element(xml, 'MainTrack').text, 'Tempo').text.match(/<Manual Value="([^"]*)" \/>/)[1]);
  if (problems.length) { problems.forEach((p, i) => console.log('LOOK AT ' + (i + 1) + ': ' + p)); return 1; }
  console.log('  nothing to look at'); return 0;
}

const argv = process.argv.slice(2);
if (argv[0] === 'check') process.exit(check(path.resolve(argv[1])));
if (argv[0] !== 'build') { console.log('usage: build kit.json [--out-dir dir] [--force] | check set.als'); process.exit(2); }
const kitFile = path.resolve(argv[1]); const kit = JSON.parse(fs.readFileSync(kitFile, 'utf8'));
const outDir = argv.includes('--out-dir') ? path.resolve(argv[argv.indexOf('--out-dir') + 1]) : path.dirname(kitFile);
const force = argv.includes('--force');
const at = (f) => path.resolve(path.dirname(kitFile), f);
const pads = kit.pads.map((p) => ({ ...p, abs: at(p.file || p.layers[p.layers.length - 1].file), layers: p.layers?.map((l) => ({ ...l, abs: at(l.file) })) }));
for (const p of pads) for (const f of p.layers ? p.layers.map((l) => l.abs) : [p.abs]) if (!fs.existsSync(f)) throw new Error('sample missing: ' + f);
const adgOut = path.join(outDir, kit.name + '.adg'), alsOut = path.join(outDir, kit.name + '.als');
writeGz(adgOut, buildAdg(kit, pads, outDir), force);
writeGz(alsOut, buildAls(kit, pads, outDir), force);
console.log('wrote ' + adgOut + ' and ' + alsOut + ' (' + pads.length + ' pads)');
console.log('next: node forge-drum-rack.mjs check "' + alsOut + '", then open it in Live 12');
