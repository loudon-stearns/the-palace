const { createRequire } = require('module');
const req = createRequire('/Users/loudonstearns/Documents/The Palace/_ops/stigmergy/app/package.json');
const { chromium } = req('playwright');
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const pg = await b.newPage({ viewport: { width: 900, height: 1400 } });
  const errs = []; pg.on('pageerror', (e) => errs.push(String(e))); pg.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
  await pg.goto('file://' + __dirname + '/bell.html');
  await pg.waitForTimeout(500);
  console.log('ctx before click:', await pg.evaluate(() => typeof actx === 'object' && actx ? actx.state : 'none'));
  for (let i = 0; i < 6; i++) { await pg.click(`button[data-play="${i}"]`); await pg.waitForTimeout(150); }
  console.log('ctx after clicks:', await pg.evaluate(() => actx.state + ' @' + actx.sampleRate), 'src playing:', await pg.evaluate(() => !!src));
  const r = await pg.evaluate(() => {
    const out = {};
    for (const k of ['string', 'loopPlain', 'loopVoiced', 'loopHalf', 'sineBell', 'sineLoopSet']) { const y = get(k); let pk = 0, nan = 0; for (const v of y) { if (!isFinite(v)) nan++; pk = Math.max(pk, Math.abs(v)); } out[k] = { n: y.length, peak: +pk.toFixed(3), nan }; }
    const sp = bellSpec(1), pred = predictPartials(sp, 10, SR), y = get('loopVoiced');
    const meas = measurePartials(y, Math.round(0.3 * SR), 32768, SR, pred, 220);
    out.ratios = pred.map((f) => +(f / 220).toFixed(3));
    out.predVsMeas = pred.map((f, k) => +cents(meas[k][0], f).toFixed(3));
    out.L = sp.L; out.d = +sp.interp.d.toFixed(3);
    return out;
  });
  console.log(JSON.stringify(r));
  console.log('tab:', await pg.textContent('#tab'));
  for (let i = 0; i <= 100; i++) { await pg.fill('#knob', String(i / 100)); } await pg.waitForTimeout(300); console.log('svg lines after sweep:', await pg.evaluate(() => document.querySelectorAll('#lad line').length)); await pg.fill('#knob', '0'); await pg.waitForTimeout(200);
  console.log('knob 0 tab:', await pg.textContent('#tab'));
  // the live loop: strike, listen through an analyser while the knob sweeps up, and see it keeps sounding
  await pg.click('#strikeplain'); await pg.waitForTimeout(400);
  console.log('live mode:', await pg.textContent('#kmode'));
  await pg.evaluate(() => { window.an = actx.createAnalyser(); an.fftSize = 2048; live.node.connect(an); });
  const rms = async () => pg.evaluate(() => { const b = new Float32Array(2048); an.getFloatTimeDomainData(b); let s = 0; for (const v of b) s += v * v; return +Math.sqrt(s / b.length).toFixed(4); });
  const seen = [await rms()];
  for (let i = 0; i <= 100; i += 5) { await pg.fill('#knob', String(i / 100)); await pg.waitForTimeout(60); if (i % 25 === 0) seen.push(await rms()); }
  console.log('live rms while sweeping 0→1:', seen.join(' '));
  await pg.click('#damp'); await pg.waitForTimeout(800); console.log('rms after damp:', await rms());
  await pg.click('#submit'); console.log('after shown:', await pg.evaluate(() => !document.getElementById('after').hidden), '| score:', await pg.textContent('#score'));
  await pg.screenshot({ path: __dirname + '/shot.png', fullPage: true });
  console.log('errors:', errs.length ? errs : 'none');
  await b.close();
})();
