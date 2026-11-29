// Shoots section 01 (ladder beside the readout and spectrum) of each study version at a shared-screen size, 1440×900.
// Run: node "Projects/Rational Hearing/constellation/shoot-section.mjs"
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";
import { dirname, join } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
const require = createRequire(join(here, "../../../_ops/stigmergy/app/package.json"));
const { chromium } = require("playwright");
const browser = await chromium.launch();
for (const v of ["a-tidy", "b-stars", "c-wide"]) {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
  await page.goto(pathToFileURL(join(here, `constellation-${v}.html`)).href + "?p=4,5,6");
  await page.waitForTimeout(500);
  await page.evaluate(() => { const b = document.getElementById("sendBanner"); if (b) b.hidden = true; }); // the student-link tap prompt would sit over the shot
  const sec = await page.$('section[aria-labelledby="h-series"]');
  await sec.screenshot({ path: join(here, `${v}-section-1440.png`) });
  await page.close();
}
await browser.close();
