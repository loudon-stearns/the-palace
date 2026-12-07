// drive-lessons-by-hand.mjs — use Lessons 1, 2 and 3 the way a person would: real mouse clicks and real typed text
// (Chrome DevTools Protocol input events) into every journal box and rung line, the rung list and climb buttons,
// Save as text (the downloaded file is read back), and Clear (its confirm dialog included). Reloads between steps to
// check the writing is kept in this browser and that Clear really empties it. Lesson 3's grid dots, its multi-move
// switcher and its guessed-shape steppers are clicked too (cycle 18). Ends with Lessons 2 and 3 at 390 wide.
// Run: node drive-lessons-by-hand.mjs  → prints a pass/fail table, writes drive-lessons-by-hand-report.txt and screenshots.
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));
const L1 = pathToFileURL(join(HERE, 'lesson-01-where-this-came-from.html')).href;
const L2 = pathToFileURL(join(HERE, 'lesson-02-the-ladder-rung-by-rung.html')).href;
const L3 = pathToFileURL(join(HERE, 'lesson-03-five-working-lives.html')).href;
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9333 + Math.floor(Math.random() * 400);
const prof = mkdtempSync(join(tmpdir(), 'meadows-lessons-'));
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${prof}`,
  '--window-size=1200,1400', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));

let ws, seq = 0; const waiting = new Map(), listeners = [];
async function connect() {
  for (let i = 0; i < 50; i++) {
    try { const t = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
      const p = t.find(x => x.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch {}
    await sleep(200);
  }
  await new Promise(r => ws.addEventListener('open', r, { once: true }));
  ws.addEventListener('message', e => { const m = JSON.parse(e.data);
    if (m.id && waiting.has(m.id)) { waiting.get(m.id)(m); waiting.delete(m.id); } else listeners.forEach(f => f(m)); });
}
const send = (method, params = {}) => new Promise(r => { const id = ++seq; waiting.set(id, r); ws.send(JSON.stringify({ id, method, params })); });
const js = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true })).result?.result?.value;

async function load(url) { await send('Page.navigate', { url }); await sleep(1500); }
async function center(sel) {
  return js(`(()=>{const e=document.querySelector(${JSON.stringify(sel)}); if(!e) return null; e.scrollIntoView({block:'center'});
    const r=e.getBoundingClientRect(); return {x:r.left+r.width/2, y:r.top+Math.min(r.height/2,12)};})()`);
}
async function click(sel) {
  const c = await center(sel); if (!c) throw new Error('no element ' + sel); await sleep(60);
  for (const type of ['mousePressed', 'mouseReleased'])
    await send('Input.dispatchMouseEvent', { type, x: c.x, y: c.y, button: 'left', clickCount: 1 });
  await sleep(80);
}
async function type(sel, text) { await click(sel); await send('Input.insertText', { text }); await sleep(60); }
async function pick(sel, value) {
  await click(sel);
  await js(`(()=>{const e=document.querySelector(${JSON.stringify(sel)}); e.value=${JSON.stringify(String(value))};
    e.dispatchEvent(new Event('change',{bubbles:true}));})()`); await sleep(60);
}
async function shot(name) {
  const r = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
  writeFileSync(join(HERE, name), Buffer.from(r.result.data, 'base64'));
}


const checks = []; const ok = (name, pass, note = '') => checks.push([pass ? 'PASS' : 'FAIL', name, note]);
let dialogSeen = '';
const DL = mkdtempSync(join(tmpdir(), 'meadows-dl-'));
async function downloaded(name) { for (let i = 0; i < 30; i++) { const p = join(DL, name); if (existsSync(p)) return readFileSync(p, 'utf8'); await sleep(150); } return ''; }

try {
  await connect();
  await send('Page.enable'); await send('Runtime.enable');
  await send('Browser.setDownloadBehavior', { behavior: 'allow', downloadPath: DL });
  listeners.push(m => { if (m.method === 'Page.javascriptDialogOpening') { dialogSeen = m.params.message;
    send('Page.handleJavaScriptDialog', { accept: true }); } });

  // ---------------- Lesson 1 ----------------
  await load(L1);
  ok('L1 opens empty in a fresh profile', await js(`['j1','j2','j3'].every(i=>!document.getElementById(i).value)`));
  await type('#j1', 'Playing bass in other people\'s bands. It is a rule, not a number.');
  await type('#j2', 'Mixing my own record: about forty weeks. Send one rough mix a month to Sam.');
  await type('#j3', 'A bit exposed, and lighter.');
  await sleep(700);
  ok('L1 says the writing is kept in this browser', ((await js(`document.getElementById('saved').textContent`)) || '').startsWith('kept in this browser'));
  await load(L1);
  ok('L1 writing survives a reload', ((await js(`document.getElementById('j2').value`)) || '').includes('forty weeks'));
  await click('#save');
  const t1 = await downloaded('lesson-1-journal.txt');
  ok('L1 Save as text downloads the journal with its questions', t1.includes("What's your drone?") && t1.includes('forty weeks') && t1.includes('How do you feel?\nA bit exposed'), t1 ? t1.split('\n')[0] : 'no file');
  ok('L1 links on to Lesson 2', await js(`!!document.querySelector('a[href="lesson-02-the-ladder-rung-by-rung.html"]')`));
  dialogSeen = '';
  await click('#clear'); await sleep(300);
  ok('L1 Clear asks first', /Clear what you wrote/.test(dialogSeen), dialogSeen);
  ok('L1 Clear empties the boxes', await js(`['j1','j2','j3'].every(i=>!document.getElementById(i).value)`));
  await load(L1);
  ok('L1 stays empty after clear and reload', await js(`['j1','j2','j3'].every(i=>!document.getElementById(i).value)`));

  // ---------------- Lesson 2 ----------------
  await load(L2);
  ok('L2 lists twelve rungs, 12 at the top', await js(`document.querySelectorAll('#rlist button').length===12 && document.querySelector('#rlist button').dataset.n==='12'`));
  ok('L2 opens on rung 12', ((await js(`document.querySelector('#rpanel h3').textContent`)) || '').startsWith('12'));
  await type('#rt', 'The new interface. Two weeks of fun, nothing finished.');
  await click('#up');
  ok('climbing moves to rung 11', ((await js(`document.querySelector('#rpanel h3').textContent`)) || '').startsWith('11'));
  ok('rung 12 shows a written dot', await js(`document.querySelector('#rlist [data-n="12"] .dot').classList.contains('w')`));
  await click('#rlist [data-n="9"]');
  ok('clicking rung 9 shows the invented session bassist, marked', /session bassist/.test(await js(`document.querySelector('#rpanel .who').textContent`)) && await js(`!!document.querySelector('#rpanel .inv')`));
  await type('#rt', 'Six months from first idea to anyone hearing it. Friday plays would cut it to a week.');
  await click('#rlist [data-n="3"]');
  await type('#rt', 'Out loud: to be heard. True: to have a reason to sit at the piano every day.');
  await click('#rlist [data-n="12"]');
  ok('going back to rung 12 brings its answer back', ((await js(`document.getElementById('rt').value`)) || '').includes('new interface'));
  ok('three rungs carry written dots', (await js(`document.querySelectorAll('#rlist .dot.w').length`)) === 3);
  ok('every rung has a career move and a question', await js(`(()=>{let ok=true; for(const b of document.querySelectorAll('#rlist button')){ b.click(); const p=document.getElementById('rpanel'); ok = ok && !!p.querySelector('.move .who').textContent.trim() && p.querySelector('.ask').textContent.trim().endsWith('?'); } document.querySelector('#rlist [data-n="12"]').click(); return ok; })()`));
  await type('#j1', "I don't practise piano. From 12: a new stool. From 5: no phone in the room.");
  await type('#j2', 'Rung 2. "A real musician gigs." That one stung.');
  await type('#j3', 'Calm, a bit tired.');
  await sleep(700);
  await js(`document.querySelector('.rungs').scrollIntoView()`); await sleep(200);
  await shot('drive-lessons-by-hand-l2-filled.png');
  await load(L2);
  ok('L2 rung answers survive a reload', (await js(`document.querySelectorAll('#rlist .dot.w').length`)) === 3);
  ok('L2 journal survives a reload', ((await js(`document.getElementById('j2').value`)) || '').includes('stung'));
  await click('#save');
  const t2 = await downloaded('lesson-2-journal.txt');
  ok('L2 Save as text carries the problem, the three rung answers in order, and the journal',
     t2.includes("I haven't finished") && t2.indexOf('Rung 12') < t2.indexOf('Rung 9') && t2.indexOf('Rung 9') < t2.indexOf('Rung 3') && t2.includes('Calm, a bit tired'),
     (t2.match(/^Rung \d+/mg) || []).join(', ') || 'no file');
  writeFileSync(join(HERE, 'drive-lessons-by-hand-l2-saved.txt'), t2);
  dialogSeen = '';
  await click('#clear'); await sleep(300);
  ok('L2 Clear asks first, naming the rungs', /rungs included/.test(dialogSeen), dialogSeen);
  ok('L2 Clear empties the rungs and the journal', (await js(`document.querySelectorAll('#rlist .dot.w').length`)) === 0 && await js(`['j1','j2','j3','rt'].every(i=>!document.getElementById(i).value)`));
  await load(L2);
  ok('L2 stays empty after clear and reload', (await js(`document.querySelectorAll('#rlist .dot.w').length`)) === 0);

  ok('L2 links on to Lesson 3', await js(`!!document.querySelector('a[href="lesson-03-five-working-lives.html"]')`));

  // ---------------- Lesson 3 ----------------
  await load(L3);
  ok('L3 opens empty with a 0 of 10 guess', await js(`['j1','j2','j3'].every(i=>!document.getElementById(i).value)`) && (await js(`document.getElementById('g-total').textContent`)) === '0 of 10 placed');
  ok('L3 grid has five lives and twelve rungs', await js(`document.querySelectorAll('#grid thead th').length===6 && document.querySelectorAll('#grid tbody tr:not(.tot)').length===12`));
  ok('L3 grid holds all fifty moves', (await js(`[...document.querySelectorAll('#grid .pt')].reduce((n,b)=>n+(+b.textContent||1),0)`)) === 50);
  ok('L3 both composites are marked invented in the header', (await js(`document.querySelectorAll('#grid th.inv').length`)) === 2);
  await click('#grid .pt[data-a="martin"][data-l="1"]');
  ok('clicking Martin on rung 1 shows the 1967 move', /drives west/.test(await js(`document.getElementById('detail').textContent`)));
  await click('#grid .pt[data-a="session"][data-l="12"]');
  ok('a multi-move dot shows the composite, marked, with a switcher', /invented/.test(await js(`document.querySelector('#detail .who').textContent`)) && (await js(`document.querySelectorAll('#detail .nav button').length`)) === 3);
  await click('#detail .nav button[data-k="1"]');
  ok('the switcher moves to the second move', /\$300/.test(await js(`document.getElementById('detail').textContent`)));
  ok('rung 9 is empty for all three biographies', await js(`!document.querySelector('#grid .pt[data-l="9"][data-a="eno"],#grid .pt[data-l="9"][data-a="oliveros"],#grid .pt[data-l="9"][data-a="martin"]')`));
  for (let i = 0; i < 5; i++) await click('.stepper button[data-b="lo"][data-d="1"]');
  for (let i = 0; i < 4; i++) await click('.stepper button[data-b="mi"][data-d="1"]');
  ok('nine placed asks for one more', /1 more to place/.test(await js(`document.getElementById('g-near').textContent`)));
  await click('.stepper button[data-b="hi"][data-d="1"]');
  await click('.stepper button[data-b="hi"][data-d="1"]');
  ok('the steppers stop at ten', (await js(`document.getElementById('g-total').textContent`)) === '10 of 10 placed');
  const near = await js(`document.getElementById('g-near').textContent`);
  ok('5 · 4 · 1 sits exactly on the teacher-composer, named invented', /nearest a teacher-composer \(invented\), exactly/.test(near), near);
  await type('#j1', 'The teacher-composer. But my side work is mixing, not students.');
  await type('#j2', 'Martin gave away her materials. Mine: a week with the synths unplugged.');
  await type('#j3', 'Less behind than I thought.');
  await sleep(700);
  await js(`document.getElementById('grid').scrollIntoView()`); await sleep(200);
  await shot('drive-lessons-by-hand-l3-filled.png');
  await load(L3);
  ok('L3 guess and journal survive a reload', (await js(`document.getElementById('g-total').textContent`)) === '10 of 10 placed' && ((await js(`document.getElementById('j2').value`)) || '').includes('unplugged'));
  await click('#save');
  const t3 = await downloaded('lesson-3-journal.txt');
  ok('L3 Save as text carries the guess, the nearest, the five shapes and the journal',
     t3.includes('5 · 4 · 1') && /Nearest: a teacher-composer/.test(t3) && t3.includes('Agnes Martin (biography)') && t3.includes('Less behind'), t3 ? t3.split('\n')[0] : 'no file');
  writeFileSync(join(HERE, 'drive-lessons-by-hand-l3-saved.txt'), t3);
  ok('L3 links back to Lesson 2 and on to the worksheet', await js(`!!document.querySelector('a[href="lesson-02-the-ladder-rung-by-rung.html"]') && !!document.querySelector('a[href="leverage-diagnostic-v6.html"]')`));
  dialogSeen = '';
  await click('#clear'); await sleep(300);
  ok('L3 Clear asks first, naming the guess', /guessed shape included/.test(dialogSeen), dialogSeen);
  await load(L3);
  ok('L3 stays empty after clear and reload', (await js(`document.getElementById('g-total').textContent`)) === '0 of 10 placed' && await js(`['j1','j2','j3'].every(i=>!document.getElementById(i).value)`));

  await send('Emulation.setDeviceMetricsOverride', { width: 390, height: 900, deviceScaleFactor: 2, mobile: true });
  await load(L2);
  ok('at 390 wide nothing spills sideways', await js(`document.documentElement.scrollWidth <= 391`), String(await js(`document.documentElement.scrollWidth`)));
  await js(`document.querySelector('.rungs').scrollIntoView()`); await sleep(200);
  await shot('drive-lessons-by-hand-l2-390.png');
  await load(L3);
  ok('L3 at 390 wide nothing spills sideways', await js(`document.documentElement.scrollWidth <= 391`), String(await js(`document.documentElement.scrollWidth`)));
  await js(`document.getElementById('grid').scrollIntoView()`); await sleep(200);
  await shot('drive-lessons-by-hand-l3-390.png');
} catch (e) { ok('driver ran to the end', false, String(e)); }
finally { try { ws?.close(); } catch {} chrome.kill(); }

const pass = checks.filter(c => c[0] === 'PASS').length;
const report = `drive-lessons-by-hand · ${new Date().toISOString()} · ${pass}/${checks.length} passed\n` + checks.map(c => c.join(' · ')).join('\n') + '\n';
writeFileSync(join(HERE, 'drive-lessons-by-hand-report.txt'), report); console.log(report);
process.exit(0);
