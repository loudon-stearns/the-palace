// check2.mjs - the remade flute (face/one-flute.html), measured without ears.
//   node check2.mjs      (from this folder; the bench runs it so)
// Framed by its plan on a piece origin started here, in headless Chromium:
//   - before a press: context asleep, nothing asked of the network
//   - all 38 keys through the page's own voice, offline: pitch, and which take (by waveform)
//   - all 21 pipes held 10 s: still sounding, and each loop seam measured
//   - six keys at once: the peak;  soft against full: level, speed, brightness
//   - live: press-to-sound on the audio clock (pipe by mouse, key by mouse, computer key), a 10 s hold,
//     a slide across pipes, release, the kit's hush
//   - a phone: 375 wide, touch; where the pipes and keys sit, how wide a finger's target is, the smallest type
//   - from disk with the network off: does it draw, wake and play, and does it ask for anything
// Writes check2.measured.json and shots2/*.png. Exit 1 if anything fails.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = process.env.SHOP_PALACE || path.resolve(HERE, '../../../..');
const { createPieceOrigin } = await import(pathToFileURL(path.join(ROOT, '_ops/rich-face/piece-origin.mjs')));
const { chromium } = await import(pathToFileURL(path.join(ROOT, '_ops/stigmergy/app/node_modules/playwright/index.mjs')));
fs.mkdirSync(path.join(HERE, 'shots2'), { recursive: true });
const FILE = 'one-flute.html';
const DIR = process.env.FLUTE_DIR || 'face';            // FLUTE_DIR=v2-short-loop measures the build whose loops were one sample short
const OUT = process.env.FLUTE_OUT || 'check2.measured.json';

const MEASURE = `
(() => {
  const hz = (m) => 440 * Math.pow(2, (m - 69) / 12);
  const rms = (x, a, b) => { let s = 0; a = Math.max(0, a | 0); b = Math.min(x.length, b | 0); for (let i = a; i < b; i++) s += x[i] * x[i]; return Math.sqrt(s / Math.max(1, b - a)); };
  const db = (v) => 20 * Math.log10(Math.max(v, 1e-9));
  function power(x, a, b, f, sr) { let re = 0, im = 0; const n = b - a, w = 2 * Math.PI * f / sr;
    for (let i = 0; i < n; i++) { const h = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / (n - 1)); const v = x[a + i] * h; re += v * Math.cos(w * i); im -= v * Math.sin(w * i); } return re * re + im * im; }
  function pitch(x, a, b, target, sr) {                  // cents off the key, read from the taller of the first two harmonics
    const scan = (base) => { let best = -1, at = 0; for (let c = -90; c <= 90; c += 2) { const p = power(x, a, b, base * Math.pow(2, c / 1200), sr); if (p > best) { best = p; at = c; } }
      let b2 = -1, at2 = at; for (let c = at - 2; c <= at + 2; c += 0.25) { const p = power(x, a, b, base * Math.pow(2, c / 1200), sr); if (p > b2) { b2 = p; at2 = c; } } return { cents: at2, p: b2 }; };
    const h1 = scan(target), h2 = scan(2 * target), top = h1.p >= h2.p ? h1 : h2;
    return { cents: +top.cents.toFixed(2), read_from: h1.p >= h2.p ? 'the note' : 'its octave above', octave_above_minus_note_db: +(10 * Math.log10(h2.p / h1.p)).toFixed(1) };
  }
  function whichTake(x, sr, midi, F, a, n) {             // correlate the render with every take at the rate this key would need
    const LAGS = Math.ceil(0.004 * sr), out = [], R = F.DATA.R[midi];
    for (const t of F.DATA.takes) {
      const buf = F.buffers()[t.midi], d = buf.getChannelData(0), rate = Math.pow(2, ((midi - t.midi) * 100 + F.DATA.R[t.midi].tune) / 1200) * buf.sampleRate / sr;
      const y = new Float32Array(n + LAGS); let ok = true;
      for (let i = 0; i < y.length; i++) { const p = (a - LAGS + i) * rate, j = Math.floor(p); if (j + 1 >= d.length) { ok = false; break; } y[i] = d[j] + (d[j + 1] - d[j]) * (p - j); }
      let best = 0;
      if (ok) for (let lag = 0; lag <= LAGS; lag++) { let xy = 0, xx = 0, yy = 0; const o = LAGS - lag; for (let i = 0; i < n; i++) { const u = x[a + i], v = y[o + i]; xy += u * v; xx += u * u; yy += v * v; } const r = xy / Math.sqrt(xx * yy + 1e-30); if (r > best) best = r; }
      out.push({ take: t.key, r: best });
    }
    out.sort((p, q) => q.r - p.r);
    return { best: out[0].take, r: +out[0].r.toFixed(4), next: out[1].take, next_r: +out[1].r.toFixed(4) };
  }
  function seams(x, sr, spec, hold) {                    // every wrap of the loop in a long hold
    const per = (spec.loopEnd - spec.loopStart) / spec.playbackRate, first = spec.loopEnd / spec.playbackRate;
    const maxd = (a, b) => { let m = 0; for (let i = Math.max(1, a | 0); i < Math.min(x.length, b | 0); i++) m = Math.max(m, Math.abs(x[i] - x[i - 1])); return m; };
    const body = []; for (let t = first + 0.1; t < hold - 0.15; t += 0.05) { let near = false; for (let w = first; w < hold; w += per) if (Math.abs(t - w) < 0.1) near = true; if (!near) body.push(Math.abs(db(rms(x, t * sr, (t + 0.05) * sr)) - db(rms(x, (t - 0.05) * sr, t * sr)))); }
    body.sort((a, b) => a - b); const p95 = body.length ? body[Math.floor(body.length * 0.95)] : 0;
    // The kink: the second difference at a wrap against the largest anywhere in the loop body. A loop one sample short or long
    // skips or repeats a sample: the level does not move and the slope barely does, but the curve breaks, and this shows it.
    // (The first seam check had only the level step and the first difference, and passed a loop that was one sample short.)
    const max2 = (a, b) => { let m = 0; for (let i = Math.max(1, a | 0); i < Math.min(x.length - 1, b | 0); i++) m = Math.max(m, Math.abs(x[i + 1] - 2 * x[i] + x[i - 1])); return m; };
    let worstKink = -99;
    let wraps = 0, worstStep = 0, worstClick = -99;
    for (let t = first; t < hold - 0.06; t += per) { wraps++; const n = t * sr, step = db(rms(x, n, n + 0.05 * sr)) - db(rms(x, n - 0.05 * sr, n)); if (Math.abs(step) > Math.abs(worstStep)) worstStep = step;
      worstKink = Math.max(worstKink, db(max2(n - 0.0015 * sr, n + 0.0015 * sr) / (max2(n + 0.004 * sr, n + per * sr - 0.004 * sr) + 1e-12)));
      worstClick = Math.max(worstClick, db(maxd(n - 0.0015 * sr, n + 0.0015 * sr) / (maxd(n + 0.004 * sr, n + Math.min(per, 0.2) * sr - 0.004 * sr) + 1e-12))); }
    // the pitch inside one pass of the loop late in the hold, clear of both its seams
    let lastWrap = first; while (lastWrap + per < 9.2) lastWrap += per; const wa = (lastWrap + 0.02) * sr, wb = Math.min(lastWrap + per - 0.02, lastWrap + 0.52) * sr;
    const late = pitch(x, wa | 0, wb | 0, spec.keyHz, sr), early = pitch(x, (0.35 * sr) | 0, (Math.min(0.85, first - 0.02) * sr) | 0, spec.keyHz, sr);
    return { cents_before_the_loop: early.cents, cents_inside_the_loop: late.cents, loop_s: +per.toFixed(3), wraps, level_step_at_seam_db: +worstStep.toFixed(2), takes_own_movement_p95_db: +p95.toFixed(2), step_over_own_movement_db: +(Math.abs(worstStep) - p95).toFixed(2), click_db: +worstClick.toFixed(2), kink_db: +worstKink.toFixed(2),
      level_at_1s_db: +db(rms(x, 0.9 * sr, 1.1 * sr)).toFixed(2), level_at_10s_db: +db(rms(x, 9.5 * sr, 10 * sr)).toFixed(2) };
  }
  window.__m = { hz, rms, db, pitch, whichTake, seams };
})();`;
const TAP = `registerProcessor('tap', class extends AudioWorkletProcessor { constructor(){ super(); this.first = -1; this.port.onmessage = () => { this.first = -1; this.armed = currentFrame; }; }
  process(inp){ const x = inp[0][0]; if (x && this.first < 0 && this.armed != null) for (let i = 0; i < x.length; i++) if (Math.abs(x[i]) > 1e-4) { this.first = currentFrame + i; this.port.postMessage({ first: this.first }); break; } return true; } });`;

const fails = [];
const need = (ok, what) => { if (!ok) fails.push(what); return ok; };
const R = { checked: new Date().toISOString(), how: 'headless Chromium, the piece framed by its plan on a piece origin started here; numbers, not ears', file: DIR + '/' + FILE };
const REL = path.relative(ROOT, path.join(HERE, DIR, FILE)).split(path.sep).join('/');
const origin = createPieceOrigin({ root: ROOT, port: 0 });
const st = await origin.start(); if (!st.ok) throw new Error('piece origin: ' + st.error);
const plan = origin.describe(REL);
R.plan = { sameOrigin: plan.sameOrigin, allow: plan.allow, chips: (plan.chips || []).map((c) => c.text) };
const host = http.createServer((req, res) => { const w = new URL(req.url, 'http://x').searchParams.get('w') || '1130'; res.writeHead(200, { 'Content-Type': 'text/html' });
  res.end(`<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1"><body style="margin:0;background:#111"><iframe id="f" src="${plan.url}" sandbox="allow-scripts${plan.sameOrigin ? ' allow-same-origin' : ''}" allow="${plan.allow || 'autoplay'}" style="display:block;width:${w}px;height:1500px;border:0"></iframe>
<script>addEventListener('message', (e) => { if (e.data && e.data.type === 'rich:height') { window.__h = e.data.height; document.getElementById('f').style.height = e.data.height + 'px'; } (window.__msgs = window.__msgs || []).push(e.data && e.data.type); });
window.__hush = () => document.getElementById('f').contentWindow.postMessage({ type: 'rich:hush' }, '*');</script></body>`); });
await new Promise((ok) => host.listen(0, 'localhost', ok));
const hostUrl = `http://localhost:${host.address().port}/`;
const browser = await chromium.launch(); R.chromium = browser.version();

async function open(ctx, w) {
  const page = await ctx.newPage(); const log = { console: [], requests: [] };
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') log.console.push(m.type() + ': ' + m.text().slice(0, 200)); });
  page.on('pageerror', (e) => log.console.push('pageerror: ' + e.message));
  page.on('request', (r) => log.requests.push(r.url()));
  await page.goto(hostUrl + '?w=' + w);
  const frame = await (await page.waitForSelector('#f')).contentFrame();
  await frame.waitForFunction(() => window.__flute); await frame.evaluate(() => __flute.loaded); await frame.evaluate(MEASURE); await page.waitForTimeout(500);
  return { page, frame, log };
}
const layoutOf = (frame) => frame.evaluate(() => {
  const d = document.documentElement, rect = (e) => e.getBoundingClientRect(), pipes = rect(document.getElementById('pipes')), keys = rect(document.getElementById('keys'));
  const cols = [...document.querySelectorAll('.pipe')].map((p) => rect(p.lastElementChild)), k = rect(document.querySelector('.key.white')), blacks = [...document.querySelectorAll('.key.black')].map((b) => rect(b).width);
  let smallest = 99, what = '';
  for (const e of document.querySelectorAll('body *')) { if (!e.childNodes.length || ![...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue; const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') continue; const r = rect(e); if (!r.width) continue;
    let px = parseFloat(cs.fontSize); const svg = e.closest('svg'); if (svg) px *= rect(svg).width / svg.viewBox.baseVal.width; if (px < smallest) { smallest = px; what = (e.textContent || '').trim().slice(0, 24); } }
  return { width: innerWidth, content_height: d.scrollHeight, overflow_x_px: d.scrollWidth - innerWidth, pipes_top_bottom_px: [Math.round(pipes.top + scrollY), Math.round(pipes.bottom + scrollY)], pipe_target_px: [+Math.min(...cols.map((c) => c.width)).toFixed(1), +Math.min(...cols.map((c) => c.height)).toFixed(1)],
    keys_top_px: Math.round(keys.top + scrollY), white_key_px: [+k.width.toFixed(1), +k.height.toFixed(1)], narrowest_black_key_px: +Math.min(...blacks).toFixed(1), key_rows: new Set([...document.querySelectorAll('.oct')].map((o) => Math.round(rect(o).top))).size, smallest_type_px: +smallest.toFixed(1), smallest_type_is: what };
});
async function shot(page, name) { await page.waitForTimeout(250); const h = await page.evaluate(() => window.__h || 1500); await page.setViewportSize({ width: page.viewportSize().width, height: Math.min(Math.ceil(h) + 10, 5000) }); await page.screenshot({ path: path.join(HERE, 'shots2', name) }); }

// ================= desktop
{
  const ctx = await browser.newContext({ viewport: { width: 1180, height: 900 } });
  const { page, frame, log } = await open(ctx, 1130);
  R.before_press = { ...(await frame.evaluate(() => __flute.state())), requests_beyond_the_page: log.requests.filter((u) => u !== plan.url && !u.startsWith(hostUrl)).length, sampleRate: await frame.evaluate(() => __flute.ac.sampleRate) };
  need(R.before_press.context !== 'running' && R.before_press.ready, 'before a press: ' + JSON.stringify(R.before_press));
  need(R.before_press.requests_beyond_the_page === 0, 'the page asked the network for something: ' + log.requests.filter((u) => u !== plan.url && !u.startsWith(hostUrl)).join(' '));

  // ---- every key, offline, through the page's own voice
  R.keys = await frame.evaluate(async () => { const M = __m, F = __flute, sr = F.ac.sampleRate, out = [];
    for (const k of F.DATA.keys) { const x = await F.render(k.midi, 1.5, 2.0), a = Math.floor(0.35 * sr), b = Math.floor(1.35 * sr);
      out.push({ midi: k.midi, note: k.note, expect_take: F.TAKE_OF[k.midi].key, ...M.whichTake(x, sr, k.midi, F, Math.floor(0.6 * sr), Math.floor(0.25 * sr)), ...M.pitch(x, a, b, M.hz(k.midi), sr), rms_db: +M.db(M.rms(x, a, b)).toFixed(2), tail_db: +M.db(M.rms(x, 1.95 * sr, x.length)).toFixed(1) }); }
    return out; });
  const K = R.keys;
  R.keys_summary = { keys: K.length, right_take: K.filter((k) => k.best === k.expect_take).length, lowest_r_for_right_take: Math.min(...K.map((k) => k.r)), highest_r_for_any_other_take: Math.max(...K.map((k) => k.next_r)),
    worst_abs_cents: Math.max(...K.map((k) => Math.abs(k.cents))), worst_cents_key: K.reduce((a, b) => Math.abs(b.cents) > Math.abs(a.cents) ? b : a).note, pitch_read_from_octave_above_on: K.filter((k) => k.read_from !== 'the note').map((k) => k.note),
    rms_db_min: Math.min(...K.map((k) => k.rms_db)), rms_db_max: Math.max(...K.map((k) => k.rms_db)), loudest_tail_db: Math.max(...K.map((k) => k.tail_db)) };
  need(R.keys_summary.right_take === 38, `${38 - R.keys_summary.right_take} key(s) from the wrong take`);
  need(R.keys_summary.worst_abs_cents <= 20, `a key is ${R.keys_summary.worst_abs_cents} cents off`);

  // ---- every pipe held 10 s
  R.holds = await frame.evaluate(async () => { const M = __m, F = __flute, sr = F.ac.sampleRate, out = [];
    for (const t of F.DATA.takes) { const x = await F.render(t.midi, 10, 10.6), spec = F.noteSpec(t.midi, 1, F.DATA.R, F.DATA.ENV, F.DATA.SR, sr); spec.keyHz = M.hz(t.midi); const R0 = F.DATA.R[t.midi], frames = Math.round((spec.loopEnd - spec.loopStart) * F.DATA.SR), want = R0.loopEnd - R0.loopStart + 1; out.push({ key: t.key, loop_frames_played: frames, loop_frames_in_sfz_inclusive: want, ...M.seams(x, sr, spec, 10), after_release_db: +M.db(M.rms(x, 10.5 * sr, 10.6 * sr)).toFixed(1) }); }
    return out; });
  const H = R.holds, top = (f) => H.reduce((a, b) => b[f] > a[f] ? b : a);
  R.holds_summary = { pipes: H.length, quietest_at_10s_db: Math.min(...H.map((h) => h.level_at_10s_db)), biggest_change_1s_to_10s_db: +Math.max(...H.map((h) => Math.abs(h.level_at_1s_db - h.level_at_10s_db))).toFixed(2),
    worst_step_over_own_movement_db: top('step_over_own_movement_db').step_over_own_movement_db, at: top('step_over_own_movement_db').key, biggest_raw_step_db: H.reduce((a, b) => Math.abs(b.level_step_at_seam_db) > Math.abs(a.level_step_at_seam_db) ? b : a).level_step_at_seam_db,
    worst_cents_inside_a_loop: H.reduce((a, b) => Math.abs(b.cents_inside_the_loop) > Math.abs(a.cents_inside_the_loop) ? b : a).cents_inside_the_loop, cents_at: H.reduce((a, b) => Math.abs(b.cents_inside_the_loop) > Math.abs(a.cents_inside_the_loop) ? b : a).key,
    biggest_pitch_move_into_loop_cents: +Math.max(...H.map((h) => Math.abs(h.cents_inside_the_loop - h.cents_before_the_loop))).toFixed(1),
    loops_of_the_sfz_length: H.filter((h) => h.loop_frames_played === h.loop_frames_in_sfz_inclusive).length,
    worst_kink_db: top('kink_db').kink_db, kink_at: top('kink_db').key, kinks_over_6db: H.filter((h) => h.kink_db > 6).map((h) => h.key + ' ' + h.kink_db),
    worst_click_db: top('click_db').click_db, click_at: top('click_db').key, clicks_over_6db: H.filter((h) => h.click_db > 6).map((h) => h.key), loudest_after_release_db: Math.max(...H.map((h) => h.after_release_db)) };
  need(R.holds_summary.quietest_at_10s_db > -30, 'a held note has died by 10 s');
  need(R.holds_summary.loops_of_the_sfz_length === 21, 'a loop is not the SFZ\'s length (loop_end is inclusive): ' + H.filter((h) => h.loop_frames_played !== h.loop_frames_in_sfz_inclusive).map((h) => h.key).join(' '));
  need(R.holds_summary.kinks_over_6db.length === 0, 'a loop seam kinks: ' + R.holds_summary.kinks_over_6db.join(', '));

  // ---- six at once; soft against full
  R.loud = await frame.evaluate(async () => { const M = __m, F = __flute, sr = F.ac.sampleRate, pk = (x) => { let p = 0, over = 0; for (const s of x) { const a = Math.abs(s); if (a > p) p = a; if (a >= 1) over++; } return [+M.db(p).toFixed(2), over]; };
    const six = pk(await F.render([60, 64, 67, 72, 76, 79], 1.5, 2)), ten = pk(await F.render([60, 62, 64, 65, 67, 69, 71, 72, 74, 76], 1.5, 2)), one = pk(await F.render(69, 1.5, 2));
    const hf = (x) => { let lo = 0, hi = 0, y = 0; const a = Math.exp(-2 * Math.PI * 6000 / sr); for (let i = Math.floor(0.5 * sr); i < 1.4 * sr; i++) { y = a * y + (1 - a) * x[i]; lo += y * y; hi += (x[i] - y) * (x[i] - y); } return +(10 * Math.log10(hi / lo)).toFixed(1); };
    const rise = (x) => { const full = M.rms(x, 0.6 * sr, 0.8 * sr); for (let t = 0; t < 0.6; t += 0.005) if (M.rms(x, t * sr, (t + 0.02) * sr) > 0.5 * full) return +(t * 1000).toFixed(0); return null; };
    const breath = {}; for (const [n, v] of [['soft', 0.35], ['mid', 0.65], ['full', 1]]) { const x = await F.render(76, 1.5, 2, v); breath[n] = { level_db: +M.db(M.rms(x, 0.5 * sr, 1.4 * sr)).toFixed(1), ms_to_half_level: rise(x), above_6k_vs_below_db: hf(x), spec: F.noteSpec(76, v, F.DATA.R, F.DATA.ENV, F.DATA.SR, sr) }; }
    return { one_key_peak_dbfs: one[0], six_keys_peak_dbfs: six[0], six_keys_samples_at_full_scale: six[1], ten_keys_peak_dbfs: ten[0], ten_keys_samples_at_full_scale: ten[1], breath_on_E5: breath }; });
  need(R.loud.six_keys_samples_at_full_scale === 0 && R.loud.six_keys_peak_dbfs < 0, 'six keys reach full scale');

  // ---- live: press to sound, on the audio clock
  await frame.evaluate(async (TAP) => { const F = __flute, ac = F.ac;
    await ac.audioWorklet.addModule(URL.createObjectURL(new Blob([TAP], { type: 'application/javascript' })));
    const tap = new AudioWorkletNode(ac, 'tap'), sink = ac.createGain(); sink.gain.value = 0; F.out().connect(tap); tap.connect(sink); sink.connect(ac.destination);
    const an = ac.createAnalyser(); an.fftSize = 32768; F.out().connect(an);
    window.__lat = { t0: null, first: null }; tap.port.onmessage = (e) => { __lat.first = e.data.first / ac.sampleRate; };
    window.__arm = () => { __lat.t0 = null; __lat.first = null; tap.port.postMessage('arm'); };
    const stamp = () => { if (__lat.t0 == null) __lat.t0 = ac.currentTime; };
    window.addEventListener('pointerdown', stamp, true); window.addEventListener('keydown', stamp, true);
    window.__level = (midi) => { const M = __m, x = new Float32Array(an.fftSize); an.getFloatTimeDomainData(x); const o = { rms_db: +M.db(M.rms(x, 0, x.length)).toFixed(1) }; if (midi != null && o.rms_db > -60) Object.assign(o, M.pitch(x, 0, x.length, M.hz(midi), ac.sampleRate)); return o; };
  }, TAP);
  const at = async (sel, fy = 0.5) => { const h = await frame.$(sel); await h.scrollIntoViewIfNeeded(); await page.waitForTimeout(150); const b = await h.boundingBox(); return { x: b.x + b.width / 2, y: b.y + b.height * fy }; };
  const lat = async () => { const l = await frame.evaluate(() => __lat); return l.first == null || l.t0 == null ? null : +(1000 * (l.first - l.t0)).toFixed(2); };
  const live = {};
  // the first press of all wakes the context: time it apart
  let p = await at('.pipe[data-midi="60"]', 0.4); await frame.evaluate(() => __arm()); await page.mouse.move(p.x, p.y); await page.mouse.down(); await page.waitForTimeout(900);
  live.first_press_of_all = { pipe: 'C4', ms_press_to_sound: await lat(), context: (await frame.evaluate(() => __flute.state())).context, level: await frame.evaluate(() => __level(60)), lit: await frame.evaluate(() => document.querySelector('.pipe[data-midi="60"]').classList.contains('on')) };
  // slide across four pipes without letting go
  const seen = []; for (const m of [61, 62, 63, 64]) { const q = await at(`.pipe[data-midi="${m}"]`, 0.4); await page.mouse.move(q.x, q.y, { steps: 5 }); await page.waitForTimeout(200); seen.push((await frame.evaluate(() => __flute.state())).held.join()); }
  live.slide_across_pipes = seen; await page.mouse.up(); await page.waitForTimeout(1500);
  live.after_release = await frame.evaluate(() => __level(null));
  const presses = [];
  for (let i = 0; i < 6; i++) { const m = [69, 74, 79, 85, 62, 67][i]; p = await at(`.pipe[data-midi="${m}"]`, 0.4); await page.mouse.move(p.x, p.y); await page.waitForTimeout(150 + 53 * i); await frame.evaluate(() => __arm()); await page.waitForTimeout(40); await page.mouse.down(); await page.waitForTimeout(350); presses.push(await lat()); await page.mouse.up(); await page.waitForTimeout(650); }
  live.pipe_press_to_sound_ms = presses;
  const kp = []; for (const m of [60, 66, 72]) { p = await at(`.key[data-midi="${m}"]`, 0.5); await page.mouse.move(p.x, p.y); await frame.evaluate(() => __arm()); await page.waitForTimeout(40); await page.mouse.down(); await page.waitForTimeout(350); kp.push(await lat()); await page.mouse.up(); await page.waitForTimeout(650); }
  live.key_press_to_sound_ms = kp;
  const cp = []; for (const c of ['z', 'v', 'q']) { await frame.evaluate(() => __arm()); await page.waitForTimeout(40); await page.keyboard.down(c); await page.waitForTimeout(350); cp.push(await lat()); await page.keyboard.up(c); await page.waitForTimeout(650); }
  live.computer_key_press_to_sound_ms = cp;
  const all = [...presses, ...kp, ...cp];
  need(all.every((v) => v != null && v < 15), 'a press was slow or silent: ' + JSON.stringify(all));
  // a 10 s hold, live, on a borrowed key (F#4 plays the F4 pipe, raised)
  p = await at('.key[data-midi="67"]', 0.8); await page.mouse.move(p.x, p.y); await page.mouse.down(); await page.waitForTimeout(1200);
  const h1 = await frame.evaluate(() => __level(67)); await page.waitForTimeout(8900);
  live.G4_held = { at_1s: h1, at_10s: await frame.evaluate(() => __level(67)), key_lit: await frame.evaluate(() => document.querySelector('.key[data-midi="67"]').classList.contains('on')) };
  await page.mouse.up(); await page.waitForTimeout(1500); live.G4_released = await frame.evaluate(() => __level(null));
  need(live.G4_held.at_10s.rms_db > -35 && Math.abs(live.G4_held.at_10s.cents) <= 25, 'G4 held 10 s live: ' + JSON.stringify(live.G4_held.at_10s));
  need(live.after_release.rms_db < -60 && live.G4_released.rms_db < -60, 'sound after release');
  // the tells are off until asked for
  live.tells = { hidden_at_first: await frame.evaluate(() => getComputedStyle(document.getElementById('tells')).display === 'none' && getComputedStyle(document.querySelector('.pipe.other .hatch')).display === 'none') };
  await frame.click('[data-tells="1"]'); live.tells.shown_after = await frame.evaluate(() => getComputedStyle(document.getElementById('tells')).display !== 'none' && getComputedStyle(document.querySelector('.pipe.other .hatch')).display !== 'none');
  live.tells.words = { story: await frame.textContent('#story'), two_keys: await frame.textContent('#twokeys'), readout: await frame.textContent('#what') };
  need(live.tells.hidden_at_first && live.tells.shown_after, 'the tells did not hide then show');
  await shot(page, 'one-flute-1130-marked.png');
  await frame.click('[data-tells="0"]');
  // every key in turn, then the kit's hush in the middle of it
  await frame.click('#walk'); await page.waitForTimeout(2400); live.walk = { held: (await frame.evaluate(() => __flute.state())).held, level: await frame.evaluate(() => __level(null)) };
  await page.evaluate(() => window.__hush()); await page.waitForTimeout(900); live.after_hush = { context: (await frame.evaluate(() => __flute.state())).context };
  await frame.click('#walk'); await page.waitForTimeout(300);
  need(live.after_hush.context !== 'running', 'still running after hush');
  live.messages = await page.evaluate(() => [...new Set(window.__msgs || [])]);
  need(live.messages.includes('rich:play') && live.messages.includes('rich:height'), 'the kit did not report play and height: ' + live.messages);
  const n0 = log.requests.length; await frame.click('#flag'); R.flags = { text: await frame.textContent('#flags'), requests_made: log.requests.length - n0 };
  await frame.click('#clear');
  R.live = live; R.console = log.console.slice();
  need(!log.console.some((l) => /^pageerror|^error/.test(l)), 'console: ' + log.console.slice(0, 3).join(' | '));
  R.layout = { 1130: await layoutOf(frame) }; await shot(page, 'one-flute-1130.png'); await ctx.close();
}
{ const ctx = await browser.newContext({ viewport: { width: 800, height: 900 } }); const { page, frame } = await open(ctx, 760); R.layout[760] = await layoutOf(frame); await shot(page, 'one-flute-760.png'); await ctx.close(); }
// ================= a phone
{
  const ctx = await browser.newContext({ viewport: { width: 375, height: 812 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
  const { page, frame, log } = await open(ctx, 375);
  R.layout[375] = await layoutOf(frame);
  await page.screenshot({ path: path.join(HERE, 'shots2', 'one-flute-375-first-screen.png') });
  await frame.evaluate(() => { const F = __flute, an = F.ac.createAnalyser(); an.fftSize = 32768; F.out().connect(an);
    window.__level = (midi) => { const M = __m, x = new Float32Array(an.fftSize); an.getFloatTimeDomainData(x); const o = { rms_db: +M.db(M.rms(x, 0, x.length)).toFixed(1) }; if (midi != null && o.rms_db > -60) Object.assign(o, M.pitch(x, 0, x.length, M.hz(midi), F.ac.sampleRate)); return o; }; });
  const cdp = await ctx.newCDPSession(page);
  const at = async (sel, fy = 0.5) => { const h = await frame.$(sel); const b = await h.boundingBox(); return { x: b.x + b.width / 2, y: b.y + b.height * fy }; };
  const touch = {};
  const a = await at('.pipe[data-midi="67"]', 0.4), b = await at('.pipe[data-midi="68"]', 0.4), c = await at('.pipe[data-midi="69"]', 0.4);
  touch.pipe_in_first_screen = a.y < 812;
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: a.x, y: a.y, id: 1 }] }); await page.waitForTimeout(1200);
  touch.first_touch_on_pipe_G4 = { ...(await frame.evaluate(() => __flute.state())), level: await frame.evaluate(() => __level(67)) };
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: b.x, y: b.y, id: 1 }] }); await page.waitForTimeout(250);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: c.x, y: c.y, id: 1 }] }); await page.waitForTimeout(1200);
  touch.slid_to_pipe_A4 = { held: (await frame.evaluate(() => __flute.state())).held, level: await frame.evaluate(() => __level(69)), page_scrolled_px: await page.evaluate(() => scrollY) };
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await page.waitForTimeout(1500);
  touch.released = { held: (await frame.evaluate(() => __flute.state())).held, level: await frame.evaluate(() => __level(null)) };
  await frame.evaluate(() => document.querySelector('.key[data-midi="64"]').scrollIntoView({ block: 'center' })); await page.waitForTimeout(300);
  const k1 = await at('.key[data-midi="64"]', 0.8), k2 = await at('.key[data-midi="61"]', 0.5);
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: k1.x, y: k1.y, id: 1 }, { x: k2.x, y: k2.y, id: 2 }] }); await page.waitForTimeout(600);
  touch.two_fingers_on_keys = (await frame.evaluate(() => __flute.state())).held;
  await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await page.waitForTimeout(700);
  R.phone = touch;
  need(touch.pipe_in_first_screen && touch.first_touch_on_pipe_G4.level.rms_db > -40, 'phone: first touch on a pipe ' + JSON.stringify(touch.first_touch_on_pipe_G4));
  need(touch.slid_to_pipe_A4.held.join() === '69' && touch.released.held.length === 0 && touch.released.level.rms_db < -60, 'phone: slide or release');
  need(touch.two_fingers_on_keys.length === 2, 'phone: two fingers');
  need(R.layout[375].overflow_x_px <= 0, 'phone: wider than the screen');
  need(R.layout[375].smallest_type_px >= 10, `phone: type at ${R.layout[375].smallest_type_px} px (“${R.layout[375].smallest_type_is}”)`);
  await frame.tap('[data-tells="1"]'); R.layout['375 marked'] = await layoutOf(frame);
  need(R.layout['375 marked'].smallest_type_px >= 10, `phone, marked: type at ${R.layout['375 marked'].smallest_type_px} px (“${R.layout['375 marked'].smallest_type_is}”)`);
  await page.evaluate(() => scrollTo(0, 0)); await shot(page, 'one-flute-375-marked.png');
  need(!log.console.some((l) => /^pageerror|^error/.test(l)), 'phone console: ' + log.console.slice(0, 3).join(' | '));
  await ctx.close();
}
// ================= from disk, the network off
{
  const ctx = await browser.newContext({ viewport: { width: 1130, height: 900 }, offline: true });
  const page = await ctx.newPage(); const reqs = [], errs = [];
  await page.route('**/*', (r) => { const u = r.request().url(); if (u.startsWith('file:')) return r.continue(); reqs.push(u); return r.abort(); });
  page.on('request', (r) => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:') && !r.url().startsWith('blob:')) reqs.push(r.url()); });
  page.on('pageerror', (e) => errs.push(e.message)); page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text().slice(0, 160)); });
  await page.goto(pathToFileURL(path.join(HERE, DIR, FILE)).href); await page.waitForFunction(() => window.__flute); await page.evaluate(() => __flute.loaded); await page.evaluate(MEASURE);
  const box = await (await page.$('.pipe[data-midi="69"]')).boundingBox();
  await page.evaluate(() => { const F = __flute, an = F.ac.createAnalyser(); an.fftSize = 32768; F.out().connect(an); window.__level = () => { const x = new Float32Array(an.fftSize); an.getFloatTimeDomainData(x); return +__m.db(__m.rms(x, 0, x.length)).toFixed(1); }; });
  await page.mouse.move(box.x + box.width / 2, box.y + box.height * 0.4); await page.mouse.down(); await page.waitForTimeout(1200);
  R.from_disk_offline = { network_requests: [...new Set(reqs)], errors: errs, pipes_drawn: await page.evaluate(() => document.querySelectorAll('.pipe').length), keys_drawn: await page.evaluate(() => document.querySelectorAll('.key').length),
    state: await page.evaluate(() => __flute.state()), level_db_while_held: await page.evaluate(() => __level()), font_used: await page.evaluate(() => getComputedStyle(document.body).fontFamily.slice(0, 80)), tab_icon: await page.evaluate(() => (document.querySelector('link[rel=icon]') || {}).href.slice(0, 22)) };
  await page.mouse.up();
  const o = R.from_disk_offline; need(o.network_requests.length === 0 && o.errors.length === 0 && o.pipes_drawn === 21 && o.keys_drawn === 38 && o.level_db_while_held > -40, 'from disk, offline: ' + JSON.stringify(o));
  await ctx.close();
}
await browser.close(); host.close(); await origin.close();
R.bytes = fs.statSync(path.join(HERE, DIR, FILE)).size;
R.pass = fails.length === 0; R.fails = fails;
fs.writeFileSync(path.join(HERE, OUT), JSON.stringify(R, null, 1) + '\n');
const { keys, holds, ...brief } = R;
console.log(JSON.stringify(brief, null, 1));
process.exit(fails.length ? 1 : 0);
