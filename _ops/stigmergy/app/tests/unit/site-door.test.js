// The door to a page's site, above the folded Now (Loudon, 2026-12-03: "Yes,
// lift it out"). renderToStaticMarkup, node env; the real click is proved in
// the browser and recorded in the commit.

import { describe, it, expect } from 'vitest';
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import SiteDoor from '../../src/components/projects/SiteDoor.jsx';
import { answersUrl, siteDoorText, siteDoorLine } from '../../../orchestrator/src/scroll-file.js';

const PATH = 'Projects/Synth Templates/workshop/site/index.html';
const URL = 'http://127.0.0.1:8211/Projects/Synth%20Templates/workshop/site/index.html';
const SITE = { path: PATH, url: answersUrl(PATH), text: siteDoorText(PATH) };
const render = (props) => renderToStaticMarkup(React.createElement(SiteDoor, props));

describe('SiteDoor', () => {
  it('shows the generator\'s own words, the address as a link that opens in a new tab', () => {
    const html = render({ site: SITE });
    expect(html).toContain('data-testid="scroll-site-door"');
    expect(html).toContain(`href="${URL}"`);
    expect(html).toContain('target="_blank"');
    expect(html).toContain('The site opens here:');
    expect(html).toContain('node _ops/loudon-eval/eval-server.mjs');
    // one address, one link
    expect(html.split(`href="${URL}"`).length - 1).toBe(1);
  });

  it('shows nothing for a page with no site, or in the public read view', () => {
    expect(render({ site: null })).toBe('');
    expect(render({})).toBe('');
    expect(render({ site: { path: PATH, url: URL, text: '' } })).toBe('');
    expect(render({ site: SITE, isPublic: true })).toBe('');
  });

  it('is the same words as Now\'s first line, less the list marker', () => {
    expect(siteDoorLine(PATH)).toBe(`- ${SITE.text}`);
    expect(SITE.url).toBe(URL);
  });
});
