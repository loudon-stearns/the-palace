// check.mjs - does the flute play, from the right takes, when it is framed the way a scroll frames it?
// No ears here: every line below is a number read from the page's own audio.
//
//   node check.mjs            (from this folder; the bench runs it so)
//
// For each variant (one-flute.html fetches its folder of mp3s; one-flute-single.html carries them):
//   1. starts a piece origin of its own (any free port) and frames the piece by its plan, as the
//      second-file proof does (Shop/Rich-face Kit/proofs/2026-11-15-second-file/check.mjs);
//   2. before any click: no take fetched, no context running;
//   3. clicks "Play the flute", waits for the takes;
//   4. renders all 38 keys offline through the page's own voice and, for each, measures pitch
//      against the key and correlates the render with every take, so "the right sample" is proven
//      by the waveform and not by the page's say-so;
//   5. presses one key with the mouse, one with the computer keyboard and one by touch at phone
//      width, tapping the live output: level and pitch while held, level after release;
//   6. sends the kit's hush and reads the level again;
//   7. measures the layout at 1130, 760 and 375 px and saves a picture of each.
// Writes check.measured.json and shots/*.png beside itself. Exit 1 if anything fails.
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = process.env.SHOP_PALACE || path.resolve(HERE, '../../../..');
const { createPieceOrigin } = await import(pathToFileURL(path.join(ROOT, '_ops/rich-face/piece-origin.mjs')));
const { chromium } = await import(pathToFileURL(path.join(ROOT, '_ops/stigmergy/app/node_modules/playwright/index.mjs')));
fs.mkdirSync(path.join(HERE, 'shots'), { recursive: true });

// ---- measuring, run inside the page
const MEASURE = `
(() => {
  const hz = (m) => 440 * Math.pow(2, (m - 69) / 12);
  const rms = (x, a, b) => { let s = 0; for (let i = a; i < b; i++) s += x[i] * x[i]; return Math.sqrt(s / Math.max(1, b - a)); };
  const db = (v) => 20 * Math.log10(Math.max(v, 1e-9));
  function power(x, a, b, f, sr) {                       // one-bin DFT, Hann window
    let re = 0, im = 0; const n = b - a, w = 2 * Math.PI * f / sr;
    for (let i = 0; i < n; i++) { const h = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / (n - 1)); const v = x[a + i] * h; re += v * Math.cos(w * i); im -= v * Math.sin(w * i); }
    return re * re + im * im;
  }
  function pitch(x, a, b, target, sr) {                  // cents off target, read from the taller of the first two harmonics
    const scan = (base) => { let best = -1, at = 0; for (let c = -90; c <= 90; c += 2) { const p = power(x, a, b, base * Math.pow(2, c / 1200), sr); if (p > best) { best = p; at = c; } }
      let b2 = -1, at2 = at; for (let c = at - 2; c <= at + 2; c += 0.25) { const p = power(x, a, b, base * Math.pow(2, c / 1200), sr); if (p > b2) { b2 = p; at2 = c; } } return { cents: at2, p: b2 }; };
    const h1 = scan(target), h2 = scan(2 * target);
    const far = Math.max(power(x, a, b, target * 1.5, sr), power(x, a, b, target * 0.75, sr));   // somewhere it should not be
    const top = h1.p >= h2.p ? h1 : h2;
    return { cents: +top.cents.toFixed(2), h2_minus_h1_db: +(10 * Math.log10(h2.p / h1.p)).toFixed(1), over_elsewhere_db: +(10 * Math.log10(top.p / (far + 1e-30))).toFixed(1) };
  }
  // which take is this render? correlate it against every take, played at the rate that key would need.
  // The voice ends in a limiter, which delays the sound a few ms, so each take is tried at every delay up to 12 ms.
  function whichTake(x, sr, midi, takes, buffers, a, n) {
    const LAGS = Math.ceil(0.012 * sr), out = [];
    for (const t of takes) {
      const buf = buffers[t.midi], d = buf.getChannelData(0), rate = Math.pow(2, (midi - t.midi) / 12) * buf.sampleRate / sr;
      const y = new Float32Array(n + LAGS); let ok = true;
      for (let i = 0; i < y.length; i++) { const p = (a - LAGS + i) * rate, j = Math.floor(p); if (j + 1 >= d.length) { ok = false; break; } y[i] = d[j] + (d[j + 1] - d[j]) * (p - j); }
      let best = 0, at = 0;
      if (ok) for (let lag = 0; lag <= LAGS; lag++) { let xy = 0, xx = 0, yy = 0; const o = LAGS - lag;
        for (let i = 0; i < n; i++) { const u = x[a + i], v = y[o + i]; xy += u * v; xx += u * u; yy += v * v; }
        const r = xy / Math.sqrt(xx * yy + 1e-30); if (r > best) { best = r; at = lag; } }
      out.push({ take: t.key, r: best, lag: at });
    }
    out.sort((p, q) => q.r - p.r);
    return { best: out[0].take, r: +out[0].r.toFixed(4), delay_ms: +(1000 * out[0].lag / sr).toFixed(2), next: out[1].take, next_r: +out[1].r.toFixed(4) };
  }
  window.__measure = { hz, rms, db, pitch, whichTake };
})();`;

const fails = [];
const need = (ok, what) => { if (!ok) fails.push(what); return ok; };

async function runVariant(browser, file) {
  const REL = path.relative(ROOT, path.join(HERE, 'face', file)).split(path.sep).join('/');
  const origin = createPieceOrigin({ root: ROOT, port: 0 });
  const st = await origin.start();
  if (!st.ok) throw new Error('piece origin did not start: ' + st.error);
  const plan = origin.describe(REL);
  const host = http.createServer((req, res) => {
    const w = new URL(req.url, 'http://x').searchParams.get('w') || '1130';
    res.writeHead(200, { 'Content-Type': 'text/html' });
    res.end(`<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1"><body style="margin:0;background:#111"><iframe id="f" src="${plan.url}" sandbox="allow-scripts${plan.sameOrigin ? ' allow-same-origin' : ''}" allow="${plan.allow || 'autoplay'}" style="display:block;width:${w}px;height:1500px;border:0"></iframe>
<script>addEventListener('message', (e) => { if (e.data && e.data.type === 'rich:height') { window.__h = e.data.height; document.getElementById('f').style.height = e.data.height + 'px'; } (window.__msgs = window.__msgs || []).push(e.data && e.data.type); });
window.__hush = () => document.getElementById('f').contentWindow.postMessage({ type: 'rich:hush' }, '*');</script></body>`);
  });
  await new Promise((ok) => host.listen(0, 'localhost', ok));
  const hostUrl = `http://localhost:${host.address().port}/`;
  const R = { file, piece: REL, plan: { sameOrigin: plan.sameOrigin, allow: plan.allow, chips: (plan.chips || []).map((c) => c.text) } };
  const tag = file.replace('.html', '');

  // ---------- desktop, 1130
  const ctx = await browser.newContext({ viewport: { width: 1180, height: 900 } });
  const page = await ctx.newPage();
  const consoleLines = [], responses = [];
  page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') consoleLines.push(m.type() + ': ' + m.text().slice(0, 200)); });
  page.on('pageerror', (e) => consoleLines.push('pageerror: ' + e.message));
  page.on('response', async (r) => { let n = null; try { n = (await r.body()).length; } catch {} responses.push({ url: r.url(), status: r.status(), bytes: n }); });
  await page.goto(hostUrl + '?w=1130');
  const frame = await (await page.waitForSelector('#f')).contentFrame();
  await frame.waitForLoadState('load');
  await frame.waitForFunction(() => window.__flute && window.Tone);
  await frame.evaluate(MEASURE);
  await page.waitForTimeout(600);
  const isTake = (u) => /flute-samples\/.*\.mp3/.test(u);
  R.before_click = await frame.evaluate(() => ({ context: Tone.getContext().state, awake: __flute.state().awake, loaded: __flute.state().loaded }));
  R.before_click.takes_fetched = responses.filter((r) => isTake(r.url)).length;
  need(R.before_click.context !== 'running' && R.before_click.takes_fetched === 0 && !R.before_click.loaded, `${tag}: something ran or loaded before a click`);

  const t0 = Date.now();
  await frame.click('#start');
  await frame.waitForFunction(() => __flute.state().awake || /did not load/.test(document.getElementById('say').textContent), null, { timeout: 15000 });
  R.after_click = await frame.evaluate(() => ({ ...__flute.state(), context: Tone.getContext().state, sampleRate: Tone.getContext().sampleRate, says: document.getElementById('say').textContent }));
  R.after_click.ms_to_awake = Date.now() - t0;
  const takes = responses.filter((r) => isTake(r.url));
  R.fetched = { takes: takes.length, statuses: [...new Set(takes.map((r) => r.status))], take_bytes: takes.reduce((s, r) => s + (r.bytes || 0), 0),
    page_bytes: (responses.find((r) => r.url === plan.url) || {}).bytes ?? null,
    tone_bytes: (responses.find((r) => /tone@/.test(r.url)) || {}).bytes ?? null,
  };
  if (!need(R.after_click.awake, `${tag}: the flute did not wake: ${R.after_click.says}`)) { await ctx.close(); host.close(); await origin.close(); R.console = consoleLines; return R; }
  need(file.includes('single') ? takes.length === 0 : takes.length === 21 && R.fetched.statuses.join() === '200', `${tag}: takes fetched ${takes.length}, statuses ${R.fetched.statuses}`);

  // ---------- every key, rendered offline through the page's own voice
  R.keys = await frame.evaluate(async () => {
    const M = window.__measure, F = window.__flute, out = [];
    for (const k of F.DATA.keys) {
      const r = await F.render(k.midi, 1, 1.5, 2.0);
      const x = Float32Array.from(r.data), sr = r.sampleRate;
      const a = Math.floor(0.35 * sr), b = Math.floor(1.35 * sr);
      const p = M.pitch(x, a, b, M.hz(k.midi), sr);
      const w = M.whichTake(x, sr, k.midi, F.DATA.takes, F.buffers(), Math.floor(0.6 * sr), Math.floor(0.25 * sr));
      out.push({ midi: k.midi, note: k.note, expect_take: F.TAKE_OF[k.midi].key, ...w, ...p,
        rms_db: +M.db(M.rms(x, a, b)).toFixed(2), peak_db: +M.db(Math.max(...x.map(Math.abs))).toFixed(2),
        tail_db: +M.db(M.rms(x, Math.floor(1.95 * sr), x.length)).toFixed(1) });
    }
    return out;
  });
  const K = R.keys;
  R.keys_summary = {
    keys: K.length, right_take: K.filter((k) => k.best === k.expect_take).length,
    lowest_r_for_right_take: Math.min(...K.map((k) => k.r)), highest_r_for_any_other_take: Math.max(...K.map((k) => k.next_r)),
    worst_abs_cents: Math.max(...K.map((k) => Math.abs(k.cents))), worst_cents_key: K.reduce((a, b) => Math.abs(b.cents) > Math.abs(a.cents) ? b : a).note,
    rms_db_min: Math.min(...K.map((k) => k.rms_db)), rms_db_max: Math.max(...K.map((k) => k.rms_db)),
    peak_db_max: Math.max(...K.map((k) => k.peak_db)), quietest_key: K.reduce((a, b) => b.rms_db < a.rms_db ? b : a).note,
    loudest_tail_db: Math.max(...K.map((k) => k.tail_db)),
  };
  need(R.keys_summary.right_take === 38, `${tag}: ${38 - R.keys_summary.right_take} key(s) played from the wrong take`);
  need(R.keys_summary.worst_abs_cents <= 20, `${tag}: a key is ${R.keys_summary.worst_abs_cents} cents off (${R.keys_summary.worst_cents_key})`);
  need(R.keys_summary.rms_db_min > -40, `${tag}: a key rendered near silence (${R.keys_summary.quietest_key})`);

  // what Tone.Sampler would have picked on its own, for the record: nearest sample, ties upward
  R.sampler_default_would_differ = await frame.evaluate(() => {
    const F = window.__flute, roots = F.DATA.takes.map((t) => t.midi), out = [];
    for (const k of F.DATA.keys) { let pick = null; for (let i = 0; i < 96 && pick == null; i++) { if (roots.includes(k.midi + i)) pick = k.midi + i; else if (roots.includes(k.midi - i)) pick = k.midi - i; }
      if (pick !== F.TAKE_OF[k.midi].midi) out.push(`${k.note}: the SFZ borrows ${F.TAKE_OF[k.midi].key}, the default would borrow ${F.noteName(pick)}`); }
    return out;
  });

  // ---------- live: a tap on the output, then a real press
  await frame.evaluate(() => {
    const raw = Tone.getContext().rawContext; const an = raw.createAnalyser(); an.fftSize = 32768; Tone.getDestination().connect(an); window.__an = an;
    window.__tap = (midi) => { const M = window.__measure, x = new Float32Array(an.fftSize); an.getFloatTimeDomainData(x); const sr = raw.sampleRate;
      const o = { rms_db: +M.db(M.rms(x, 0, x.length)).toFixed(1) }; if (midi != null && o.rms_db > -60) Object.assign(o, M.pitch(x, 0, x.length, M.hz(midi), sr)); return o; };
  });
  const centre = async (fr, sel, pg = page) => { const h = await fr.$(sel); await h.scrollIntoViewIfNeeded(); await pg.waitForTimeout(120); const b = await h.boundingBox(); return { x: b.x + b.width / 2, y: b.y + b.height * 0.8, w: b.width, h: b.height }; };
  const live = {};
  // mouse on A4
  let c = await centre(frame, '.key[data-midi="69"]');
  await page.mouse.move(c.x, c.y); await page.mouse.down(); await page.waitForTimeout(1300);
  live.mouse_A4 = { held: await frame.evaluate(() => __tap(69)), readout: await frame.textContent('#big'), pipe_lit: await frame.evaluate(() => document.querySelector('.pipe[data-midi="69"]').classList.contains('on')) };
  // slide to B4 without letting go
  const c2 = await centre(frame, '.key[data-midi="71"]');
  await page.mouse.move(c2.x, c2.y, { steps: 6 }); await page.waitForTimeout(1300);
  live.mouse_slide_to_B4 = { held: await frame.evaluate(() => __tap(71)), state: (await frame.evaluate(() => __flute.state())).held };
  await page.mouse.up(); await page.waitForTimeout(1400);
  live.mouse_released = await frame.evaluate(() => __tap(null));
  // computer keyboard: Z is C4
  await page.keyboard.down('z'); await page.waitForTimeout(1300);
  live.keyboard_Z_C4 = { held: await frame.evaluate(() => __tap(60)), readout: await frame.textContent('#big') };
  await page.keyboard.up('z'); await page.waitForTimeout(1400);
  live.keyboard_released = await frame.evaluate(() => __tap(null));
  // a pipe, pressed
  c = await centre(frame, '.pipe[data-midi="85"]');
  await page.mouse.move(c.x, c.y - c.h * 0.5); await page.mouse.down(); await page.waitForTimeout(1300);
  live.pipe_Cs6 = { held: await frame.evaluate(() => __tap(85)), readout: await frame.textContent('#big') };
  await page.mouse.up(); await page.waitForTimeout(600);
  // the walk, then the kit's hush in the middle of it
  await frame.click('#walk'); await page.waitForTimeout(2600);
  live.walk = { state: await frame.evaluate(() => __flute.state()), sounding: await frame.evaluate(() => __tap(null)) };
  await page.evaluate(() => window.__hush()); await page.waitForTimeout(900);
  live.after_hush = { context: await frame.evaluate(() => Tone.getContext().state), level: await frame.evaluate(() => __tap(null)) };
  await frame.click('#walk').catch(() => {}); await page.waitForTimeout(300);
  live.messages = await page.evaluate(() => [...new Set(window.__msgs || [])]);
  // marks: nothing leaves the page
  const before = responses.length;
  await frame.click('#mark'); R.marks = { text: await frame.textContent('#marks'), requests_made: responses.length - before, storage: await frame.evaluate(() => { try { return localStorage.length + sessionStorage.length; } catch (e) { return 'no storage'; } }) };
  R.live = live;
  for (const [k, v] of Object.entries({ mouse_A4: live.mouse_A4.held, mouse_slide_to_B4: live.mouse_slide_to_B4.held, keyboard_Z_C4: live.keyboard_Z_C4.held, pipe_Cs6: live.pipe_Cs6.held })) {
    need(v.rms_db > -40, `${tag}: ${k} was near silence live (${v.rms_db} dB)`);
    need(v.cents != null && Math.abs(v.cents) <= 25, `${tag}: ${k} live pitch ${v.cents} cents off`);
  }
  need(live.mouse_released.rms_db < -60 && live.keyboard_released.rms_db < -60, `${tag}: still sounding after release (${live.mouse_released.rms_db}, ${live.keyboard_released.rms_db} dB)`);
  need(live.after_hush.level.rms_db < -60 || live.after_hush.context !== 'running', `${tag}: still sounding after hush`);
  need(live.messages.includes('rich:play') && live.messages.includes('rich:height'), `${tag}: the kit did not report play and height (${live.messages})`);
  R.console_before_probe = consoleLines.slice();
  // a file beside the piece that it did not declare must not be served
  R.fetched.undeclared_status = await frame.evaluate(() => fetch('../make.py').then((r) => r.status, () => 'refused'));
  need(R.fetched.undeclared_status !== 200, `${tag}: an undeclared file was served`);
  R.layout = {};
  R.layout['1130'] = await layoutOf(page, frame); await shot(page, `${tag}-1130.png`);
  await ctx.close();

  // ---------- 760, the face's narrow column
  {
    const c760 = await browser.newContext({ viewport: { width: 800, height: 900 } }); const p = await c760.newPage();
    await p.goto(hostUrl + '?w=760'); const f = await (await p.waitForSelector('#f')).contentFrame(); await f.waitForFunction(() => window.__flute); await p.waitForTimeout(700);
    R.layout['760'] = await layoutOf(p, f); await shot(p, `${tag}-760.png`); await c760.close();
  }
  // ---------- a phone: 375 wide, touch
  {
    const phone = await browser.newContext({ viewport: { width: 375, height: 812 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
    const p = await phone.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    await p.goto(hostUrl + '?w=375'); const f = await (await p.waitForSelector('#f')).contentFrame(); await f.waitForFunction(() => window.__flute && window.Tone); await f.evaluate(MEASURE); await p.waitForTimeout(700);
    await f.tap('#start'); await f.waitForFunction(() => __flute.state().awake, null, { timeout: 15000 });
    await f.evaluate(() => { const raw = Tone.getContext().rawContext; const an = raw.createAnalyser(); an.fftSize = 32768; Tone.getDestination().connect(an);
      window.__tap = (midi) => { const M = window.__measure, x = new Float32Array(an.fftSize); an.getFloatTimeDomainData(x); const o = { rms_db: +M.db(M.rms(x, 0, x.length)).toFixed(1) }; if (midi != null && o.rms_db > -60) Object.assign(o, M.pitch(x, 0, x.length, M.hz(midi), raw.sampleRate)); return o; }; });
    const cdp = await phone.newCDPSession(p);
    const g = await centre(f, '.key[data-midi="67"]', p), a = await centre(f, '.key[data-midi="69"]', p);
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: g.x, y: g.y, id: 1 }] }); await p.waitForTimeout(1300);
    const touch = { G4_held: await f.evaluate(() => __tap(67)), held: (await f.evaluate(() => __flute.state())).held };
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: a.x, y: a.y, id: 1 }] }); await p.waitForTimeout(1300);
    touch.slid_to_A4 = { held: (await f.evaluate(() => __flute.state())).held, level: await f.evaluate(() => __tap(69)) };
    // a second finger: two notes at once
    const cc = await centre(f, '.key[data-midi="64"]', p);
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: a.x, y: a.y, id: 1 }, { x: cc.x, y: cc.y, id: 2 }] }); await p.waitForTimeout(500);
    touch.two_fingers = (await f.evaluate(() => __flute.state())).held;
    await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(1400);
    touch.released = { held: (await f.evaluate(() => __flute.state())).held, level: await f.evaluate(() => __tap(null)) };
    touch.key_px = { white_w: +g.w.toFixed(1), white_h: +g.h.toFixed(1), black_w: +(await centre(f, '.key[data-midi="66"]', p)).w.toFixed(1) };
    touch.page_errors = errs;
    R.phone = touch;
    need(touch.G4_held.rms_db > -40 && Math.abs(touch.G4_held.cents) <= 25, `${tag}: touch G4 ${JSON.stringify(touch.G4_held)}`);
    need(touch.slid_to_A4.held.join() === '69', `${tag}: a touch slide did not move the note (${touch.slid_to_A4.held})`);
    need(touch.two_fingers.length === 2, `${tag}: two fingers held ${touch.two_fingers.length} note(s)`);
    need(touch.released.held.length === 0 && touch.released.level.rms_db < -60, `${tag}: touch release left sound`);
    R.layout['375'] = await layoutOf(p, f); await shot(p, `${tag}-375.png`, true);
    need(R.layout['375'].overflow_x_px <= 0, `${tag}: the page is ${R.layout['375'].overflow_x_px} px wider than a phone`);
    await phone.close();
  }
  R.console = R.console_before_probe; delete R.console_before_probe;
  need(!R.console.some((l) => /^pageerror|^error/.test(l)), `${tag}: console errors: ${R.console.slice(0, 3).join(' | ')}`);
  host.close(); await origin.close();
  return R;
}
async function layoutOf(page, frame) {
  return frame.evaluate(() => { const d = document.documentElement, k = document.querySelector('.key.white').getBoundingClientRect(), s = document.getElementById('pipes').getBoundingClientRect();
    const small = [...document.querySelectorAll('p, button, .legend span, #what, .nm')].filter((e) => parseFloat(getComputedStyle(e).fontSize) < 10 && e.offsetParent).length;
    return { width: innerWidth, content_height: d.scrollHeight, overflow_x_px: d.scrollWidth - innerWidth, white_key_px: [+k.width.toFixed(1), +k.height.toFixed(1)], key_rows: new Set([...document.querySelectorAll('.oct')].map((o) => Math.round(o.getBoundingClientRect().top))).size, pipes_px: [+s.width.toFixed(0), +s.height.toFixed(0)], text_under_10px: small }; });
}
async function shot(page, name, full) {
  await page.waitForTimeout(250);
  const h = await page.evaluate(() => window.__h || 1500);
  await page.setViewportSize({ width: page.viewportSize().width, height: Math.min(Math.ceil(h) + 10, 4000) });
  await page.screenshot({ path: path.join(HERE, 'shots', name), fullPage: !!full });
}

const browser = await chromium.launch();
const out = { checked: new Date().toISOString(), chromium: browser.version(), how: 'headless Chromium, the piece framed by its plan on a piece origin started here; numbers, not ears', variants: {} };
for (const f of ['one-flute.html', 'one-flute-single.html']) out.variants[f] = await runVariant(browser, f);
// the single file, opened straight from disk, no server and no kit
{
  const p = await browser.newPage({ viewport: { width: 1130, height: 900 } }); const errs = []; p.on('pageerror', (e) => errs.push(e.message));
  await p.goto(pathToFileURL(path.join(HERE, 'face', 'one-flute-single.html')).href); await p.waitForFunction(() => window.__flute && window.Tone);
  await p.click('#start'); await p.waitForFunction(() => __flute.state().awake, null, { timeout: 15000 }).catch(() => {});
  out.from_disk = { single: { awake: await p.evaluate(() => __flute.state().awake), errors: errs } };
  need(out.from_disk.single.awake, 'the single file did not wake when opened from disk');
  const q = await browser.newPage(); await q.goto(pathToFileURL(path.join(HERE, 'face', 'one-flute.html')).href); await q.waitForFunction(() => window.__flute && window.Tone);
  await q.click('#start'); await q.waitForTimeout(1500);
  out.from_disk.folder = { awake: await q.evaluate(() => __flute.state().awake), says: await q.textContent('#say') };
}
await browser.close();
out.pass = fails.length === 0; out.fails = fails;
fs.writeFileSync(path.join(HERE, 'check.measured.json'), JSON.stringify(out, null, 1) + '\n');
const brief = (v) => v.keys_summary ? { keys: v.keys_summary, live: v.live && { mouse_A4: v.live.mouse_A4.held, slide_B4: v.live.mouse_slide_to_B4.held, released: v.live.mouse_released, keyboard_C4: v.live.keyboard_Z_C4.held, pipe_Cs6: v.live.pipe_Cs6.held, after_hush: v.live.after_hush, messages: v.live.messages }, phone: v.phone, layout: v.layout, fetched: v.fetched, before_click: v.before_click, ms_to_awake: v.after_click.ms_to_awake, sampleRate: v.after_click.sampleRate, marks: v.marks, default_would_differ: v.sampler_default_would_differ, console: v.console } : v;
console.log(JSON.stringify({ pass: out.pass, fails, from_disk: out.from_disk, 'one-flute.html': brief(out.variants['one-flute.html']), 'one-flute-single.html': brief(out.variants['one-flute-single.html']) }, null, 1));
process.exit(fails.length ? 1 : 0);
