# Study v1.19 "the stage": v1.18 with a performance view and MIDI in, the first
# half of the plan's stage step. Nothing in the teaching changes.
#   - P (or the 'perform' button) hides the teaching: the panel, the hint, both
#     charts, the lesson and the walk. The string takes the whole screen, and a
#     strip along the bottom shows the note, the bow and MIDI, sized for a
#     projector (it scales with the screen). P or Esc leaves. While performing,
#     L and W are ignored, so a stray key cannot open the lesson on stage.
#   - MIDI in. A key plucks at its pitch, its velocity sets how hard. Hold the
#     sustain pedal and the bow sings; keys pressed while it sings change the
#     pitch under the bow without a new pluck (legato). Mod wheel = bow force,
#     breath (CC 2) or expression (CC 11) = bow speed, CC 74 = brightness,
#     pitch bend = +/- 2 semitones. Notes outside the string's 60-880 Hz fold by
#     octaves into it. Bend and the knobs reach the engine at most once a frame.
#   - The page declares piece:needs midi, so the board can let MIDI in once
#     Loudon grants it; opened in its own tab, MIDI needs only the browser's yes.
# The engine change is one line: a pluck may carry 'amp' (velocity), default 1,
# so every pluck the page itself makes sounds exactly as in v1.18.
# Every change goes through rep(), which fails loudly unless its target is found once.
import pathlib, sys
HERE = pathlib.Path(__file__).parent
SRC = HERE.parent / 'study-v1.18-a-slow-phone' / 'index.html'
DST = HERE.parent / 'study-v1.19-the-stage' / 'index.html'
s = SRC.read_text()

def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit(f'rep: expected {n}, found {c}: {old[:70]!r}')
    s = s.replace(old, new)

rep('<title>Waveguide Study · v1.18 · a slow phone</title>', '<title>Waveguide Study · v1.19 · the stage</title>\n<meta name="piece:needs" content="midi">')
rep('<h1>waveguide · study · v1.18 · a slow phone</h1>', '<h1>waveguide · study · v1.19 · the stage</h1>')

# ---- the engine: velocity scales a pluck ----
rep("const peak = isStrike ? 0.85 : 0.5;", "const peak = (isStrike ? 0.85 : 0.5) * Math.max(0, Math.min(1, m.amp ?? 1));")

# ---- the strip and the button ----
rep('<button id="lessonBtn">the lesson (L)</button>',
    '<button id="lessonBtn">the lesson (L)</button>\n  <button id="performBtn">perform (P)</button>')
rep('<div id="wordmark">Loud\'n Live</div>', '''<div id="wordmark">Loud'n Live</div>
<div id="perf"><span id="pfNote">G3</span><span id="pfHz">196 Hz</span><span id="pfBow">bow</span><span id="pfMidi">midi: off</span><span id="pfLeave">P · esc to leave</span></div>''')
rep('''  body.flat #ladder canvas { width:180px !important; height:84px !important; }
</style>''', '''  body.flat #ladder canvas { width:180px !important; height:84px !important; }
  /* v1.19: the performance view. Everything that teaches goes; the string keeps the screen.
     The strip scales with the screen, so it reads from the back of a room on a projector. */
  #perf { display:none; }
  body.perform #ui, body.perform #hint, body.perform #ladder, body.perform #grip, body.perform #lead,
  body.perform #lesson, body.perform #walkCap { display:none !important; }
  body.perform #perf { display:flex; position:absolute; left:0; right:0; bottom:0; z-index:12; gap:2.2vmin;
    align-items:baseline; justify-content:center; padding:1.2vmin 2vmin calc(1.4vmin + env(safe-area-inset-bottom));
    font-size:clamp(12px, 2.4vmin, 34px); letter-spacing:0.04em; color:#c8c8d8;
    background:linear-gradient(to top, rgba(11,13,16,0.85), rgba(11,13,16,0)); pointer-events:none; }
  body.perform #pfNote { font-size:2.1em; color:#e8b84a; min-width:2.4em; text-align:right; }
  body.perform #pfHz, body.perform #pfMidi, body.perform #pfLeave { opacity:0.55; }
  body.perform #pfLeave { font-size:0.7em; }
  body.perform #pfBow { opacity:0.3; } body.perform #pfBow.on { opacity:1; color:#e8b84a; }
  body.perform #wordmark { display:block; font-size:clamp(11px, 1.6vmin, 22px); }
</style>''')

# ---- the camera: the performance view frames the string over the strip only ----
rep('''  let bot = dock ? dock.b : 0, top = dock ? dock.t : 0, right = dock ? dock.r : 0;
  if (phone && !dock) {''', '''  let bot = dock ? dock.b : 0, top = dock ? dock.t : 0, right = dock ? dock.r : 0;
  if (B.classList.contains('perform')) {   // v1.19: nothing beside the string but the strip below it
    const halfW = 2.45, vfov = camera.fov * Math.PI / 180, pb = $('perf').getBoundingClientRect().height;
    camera.aspect = W / (H - pb);
    const d = Math.max(3.4, halfW / Math.tan(Math.atan(Math.tan(vfov / 2) * camera.aspect)));
    camera.position.set(0, 0.85 * d / 4.0, d);
    camera.setViewOffset(W, H - pb, 0, 0, W, H); camera.updateProjectionMatrix(); return;
  }
  if (phone && !dock) {''')

# ---- the controls ----
rep('''$('walk').addEventListener('click', () => { if (lesson) lessonStop(); }, true);
''', '''$('walk').addEventListener('click', () => { if (lesson) lessonStop(); }, true);

// ---- v1.19: the performance view, and MIDI in ----
function showPerf() {
  $('pfNote').textContent = noteName(params.freq); $('pfHz').textContent = Math.round(params.freq) + ' Hz';
  $('pfBow').classList.toggle('on', bowing);
}
let performing = false;
function setPerform(on) {
  if (on === performing) return;
  performing = on;
  if (on) { if (lesson) lessonStop(); if (walk) walkStop(); midiStart(); }
  document.body.classList.toggle('perform', on);
  if (!on) for (const o of STAGE_HIDE) o.visible = true;   // nothing else in the page hides these
  $('performBtn').classList.toggle('on', on);
  showPerf(); fitCamera();
}
$('performBtn').addEventListener('click', () => setPerform(true));
// capture, so it runs before the lesson's and the walk's own keys: on stage, L and W do nothing
window.addEventListener('keydown', (e) => {
  if (performing && (e.key === 'l' || e.key === 'L' || e.key === 'w' || e.key === 'W')) { e.stopImmediatePropagation(); return; }
  if ((e.key === 'p' || e.key === 'P') && !lesson) { e.stopImmediatePropagation(); setPerform(!performing); }
  else if (e.key === 'Escape' && performing) setPerform(false);
}, true);

// MIDI. The pitch the keys ask for is held apart from the bend, so a bend
// always returns to the note. The knobs and the bend reach the engine at most
// once a frame; a key reaches it at once, so its pluck lands on its own pitch.
const midiIn = { base: params.freq, bend: 0, held: [], sustain: false, access: null, asked: false };
const midiHz = (n) => { let hz = 440 * Math.pow(2, (n - 69) / 12); while (hz < 60) hz *= 2; while (hz > 880) hz /= 2; return hz; };
let midiQueued = false;
function midiApply(now) {
  const hz = Math.max(60, Math.min(880, midiIn.base * Math.pow(2, midiIn.bend / 12)));
  params.freq = hz; $('freq').value = Math.round(hz); $('vFreq').textContent = Math.round(hz);
  if (now) sendParams();
  else if (!midiQueued) { midiQueued = true; requestAnimationFrame(() => { midiQueued = false; sendParams(); }); }
  showPerf();
}
function midiSlider(id, span, v, fmt) { $(id).value = v; $(span).textContent = fmt(v); }
let bowQueued = false;
function queueBow() { if (!bowQueued) { bowQueued = true; requestAnimationFrame(() => { bowQueued = false; sendBow(); }); } }
function midiMessage(e) {
  const [st, a = 0, b = 0] = e.data, cmd = st & 0xf0;
  if (cmd === 0x90 && b > 0) {
    midiIn.held = midiIn.held.filter(n => n !== a); midiIn.held.push(a);
    midiIn.base = midiHz(a); midiApply(true);
    // under a singing bow a key moves the pitch, as a finger does; otherwise it plucks
    if (!bowing) {
      if (!wgNode) { startAudio().then(() => midiMessage(e), () => {}); return; }
      if (audioCtx.state === 'suspended') audioCtx.resume();
      wgNode.port.postMessage({ type: 'pluck', position: 0.3, mode: 'pluck', amp: 0.25 + 0.75 * Math.pow(b / 127, 1.5) });
    }
  } else if (cmd === 0x80 || cmd === 0x90) {
    midiIn.held = midiIn.held.filter(n => n !== a);
    // legato back to the key still held, as a fiddler lifts a finger
    if (bowing && midiIn.held.length) { midiIn.base = midiHz(midiIn.held[midiIn.held.length - 1]); midiApply(true); }
  } else if (cmd === 0xe0) {
    midiIn.bend = ((b << 7 | a) - 8192) / 8192 * 2; midiApply(false);
  } else if (cmd === 0xb0) {
    const v = b / 127;
    if (a === 64) { const on = b >= 64; if (on !== midiIn.sustain) { midiIn.sustain = on; setBow(on); showPerf(); } }
    else if (a === 1) { bowState.force = v; midiSlider('bfrc', 'vBfrc', v, x => x.toFixed(2)); queueBow(); }
    else if (a === 2 || a === 11) { bowState.speed = v; midiSlider('bspd', 'vBspd', v, x => x.toFixed(2)); queueBow(); }
    else if (a === 74) { params.bright = v; midiSlider('bright', 'vBright', v, x => x.toFixed(2)); midiApply(false); }
  }
}
function midiShow(t) { $('pfMidi').textContent = t; }
function midiWire() {
  const ins = [...midiIn.access.inputs.values()];
  for (const i of ins) i.onmidimessage = midiMessage;
  midiShow(ins.length ? 'midi: ' + ins.map(i => i.name).join(', ') : 'midi: no keyboard plugged in');
}
function midiStart() {
  if (midiIn.asked) return; midiIn.asked = true;
  if (!navigator.requestMIDIAccess) { midiShow('midi: this browser has none'); return; }
  navigator.requestMIDIAccess().then((acc) => { midiIn.access = acc; acc.onstatechange = midiWire; midiWire(); },
    () => midiShow('midi: not allowed here · open the page in its own tab, or grant it on the board'));
}
$('gate').addEventListener('click', midiStart);
// on stage the scene's own words and the slow-motion clock go too; the objects stay,
// so every slider still changes what it names. tick() hides them after each frame's drawing.
const STAGE_HIDE = [nutLabel, bridgeLabel, pickLabel, bowLabel, lineLabel, boardLabel, clockLabel, clockRing, clockHand];
// the bow button and B light the strip's bow lamp too
const setBow0 = setBow;
setBow = function (on) { setBow0(on); showPerf(); };
''')
rep('function setBow(on) {', 'let setBow = function (on) {')
rep('''  if (on && view.mode === 'replay') $('status').textContent = 'replay: recording the first three cycles of the stroke';
}''', '''  if (on && view.mode === 'replay') $('status').textContent = 'replay: recording the first three cycles of the stroke';
};''')

# a MIDI note's pitch is exact (261.63 Hz, not the slider's whole hertz), so the label rounds it
rep("setLabel(lineLabel, params.freq + ' Hz · '", "setLabel(lineLabel, Math.round(params.freq) + ' Hz · '")

rep('''  drawScene(wave, dt);
  controls.update();''', '''  drawScene(wave, dt);
  if (performing) for (const o of STAGE_HIDE) o.visible = false;   // v1.19: on stage, no teaching words
  controls.update();''')

DST.parent.mkdir(exist_ok=True)
DST.write_text(s)
print('wrote', DST, len(s))
