// readScroll hands the deck the page's site door (Loudon, 2026-12-03: "Yes,
// lift it out"): the words Now opens with, for the deck to show above the
// folded Now. A page with no site gets null.

import { describe, test, expect, afterEach } from 'vitest';
import { resolve } from 'node:path';
import { mkdtempSync, rmSync, mkdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { readScroll } from '../../server/projects.js';
import { siteDoorLine } from '../../../orchestrator/src/scroll-file.js';

let root;
afterEach(() => { if (root) rmSync(root, { recursive: true, force: true }); root = null; });

function palace() {
  root = mkdtempSync(resolve(tmpdir(), 'stigmergy-site-door-'));
  mkdirSync(resolve(root, '_ops/swarm/persistent'), { recursive: true });
  writeFileSync(resolve(root, '_ops/swarm/persistent/blackboard.jsonl'), '');
  for (const home of ['Synth Templates', 'Murmuration']) {
    mkdirSync(resolve(root, 'Projects', home), { recursive: true });
    writeFileSync(resolve(root, 'Projects', `${home}.md`), `---\ntitle: "${home}"\ntype: project\nstatus: active\nstage: growing\n---\n# ${home}\n`);
  }
  mkdirSync(resolve(root, 'Projects/Synth Templates/workshop/site'), { recursive: true });
  writeFileSync(resolve(root, 'Projects/Synth Templates/workshop/site/index.html'), '<!doctype html>');
  mkdirSync(resolve(root, 'Projects/Murmuration/proofs/x'), { recursive: true });
  writeFileSync(resolve(root, 'Projects/Murmuration/proofs/x/index.html'), '<!doctype html>');
}

describe('readScroll — the site door', () => {
  test('a project with a site: now.site carries its path, address and Now\'s own words', () => {
    palace();
    const sc = readScroll({ palaceRoot: root, home: 'Synth Templates', now: '2026-12-03T12:00:00Z' });
    const path = 'Projects/Synth Templates/workshop/site/index.html';
    expect(sc.now.site.path).toBe(path);
    expect(sc.now.site.url).toBe('http://127.0.0.1:8211/Projects/Synth%20Templates/workshop/site/index.html');
    expect(sc.zones.now).toContain(siteDoorLine(path));
    expect(sc.zones.now).toContain(`- ${sc.now.site.text}`);
  });

  test('a project with no site (stray HTML in proofs) gets null, and Now has no door', () => {
    palace();
    const sc = readScroll({ palaceRoot: root, home: 'Murmuration', now: '2026-12-03T12:00:00Z' });
    expect(sc.now.site).toBe(null);
    expect(sc.zones.now).not.toContain('The site opens here');
  });
});
