// Builds the constellation study versions: copies of rational-hearing.html with the ladder swapped for the solver
// and one layout config each. Run: node "Projects/Rational Hearing/constellation/build.mjs"
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(join(here, "..", "rational-hearing.html"), "utf8");
const solver = readFileSync(join(here, "ladder-solver.js"), "utf8");
const SIZES = { normal: { num: 38, let: 15, edge: 15, bracket: 14, bracketWord: 12, head: 13 },
                present: { num: 46, let: 17, edge: 19, bracket: 17, bracketWord: 14, head: 15 } };
const HANDOUT = [{n:1,x:150,y:50},{n:2,x:260,y:98},{n:3,x:377,y:166},{n:4,x:260,y:250},{n:5,x:513,y:347},{n:6,x:377,y:395},{n:8,x:260,y:489},{n:9,x:377,y:538},{n:15,x:513,y:704},{n:16,x:260,y:767}];
const NUDGED = HANDOUT.map(d => d.n === 6 ? { ...d, y: 385 } : d); // 6 up 10: the -6 line from 5 to 8 passed under it by a hair
const base = { col:{2:260,3:377,5:513}, nodes:NUDGED, viewBox:"0 0 560 820", headY:18, guides:true, sizes:SIZES, letters:"auto",
  tMin:.2, tMax:.8, enough:14, centrePull:6, gap:6, brackets:{word:18,name:78,l:44,r:96} };
const VERSIONS = {
  "a-tidy": { title: "A · tidy", cfg: base, css: "" },
  "b-stars": { title: "B · stars", cfg: { ...base, letters:"below", disc:{r:31,dy:5}, gap:3, viewBox:"0 0 560 880",
      nodes:[{n:1,x:150,y:46},{n:2,x:260,y:100},{n:3,x:377,y:170},{n:4,x:260,y:252},{n:5,x:513,y:330},{n:6,x:377,y:380},{n:8,x:260,y:530},{n:9,x:377,y:580},{n:15,x:513,y:780},{n:16,x:260,y:840}],
      sizes:{ normal:{...SIZES.normal, num:32, let:13}, present:{...SIZES.present, num:36, let:15} } },
    css: ".node .disc{fill:var(--ground-000);stroke:var(--rule);stroke-width:1.2}" },
  "c-wide": { title: "C · wide", cfg: { ...base, viewBox:"0 0 720 820", col:{2:330,3:480,5:640}, headY:18,
      nodes:NUDGED.map(d => ({ ...d, x: d.n === 1 ? 200 : { 260: 330, 377: 480, 513: 640 }[d.x] })),
      brackets:{word:20,name:100,l:60,r:120} },
    css: "@media (min-width: 901px){ .series{grid-template-columns:minmax(0,600px) minmax(0,1fr)} }" },
};
const a = src.indexOf("/* ---------- ladder:"), b = src.indexOf("/* ---------- spectrum");
if (a < 0 || b < 0) throw new Error("ladder block not found");
for (const [id, v] of Object.entries(VERSIONS)) {
  let h = src.slice(0, a) + "const LCFG=" + JSON.stringify(v.cfg) + ";\n" + solver + "\n" + src.slice(b);
  // sizes now come from the config, so the stylesheet must not fix them
  h = h.replace(".node .num{font-family:var(--font-mono);font-size:38px;", ".node .num{font-family:var(--font-mono);")
       .replace(".node .let{font-family:var(--font-mono);font-weight:500;font-size:15px;", ".node .let{font-family:var(--font-mono);font-weight:500;")
       .replace(".edge text{font-family:var(--font-mono);font-weight:600;font-size:15px;", ".edge text{font-family:var(--font-mono);font-weight:600;")
       .replace('[data-present="on"] .node .num{font-size:46px}\n', "")
       .replace('[data-present="on"] .brackets text{font-size:17px}\n', "")
       .replace('[data-present="on"] .edge text{font-size:19px}\n', "");
  h = h.replace("colorCache=null; if(reduceMotion) requestAnimationFrame(frame); });\n$('themeBtn')",
                "colorCache=null; if(edgeEls.length){ buildLadder(); render(); } if(reduceMotion) requestAnimationFrame(frame); });\n$('themeBtn')");
  { const i = h.lastIndexOf("</style>"); h = h.slice(0, i) + (v.css ? v.css + "\n" : "") + h.slice(i); }
  h = h.replace("<title>Rational Hearing — musical intervals are ratios</title>", `<title>Rational Hearing — constellation study ${v.title}</title>`);
  h = h.replace('<span class="v">0.3.1 · Drafting Table</span>', `<span class="v">0.3.1 · constellation ${v.title}</span>`);
  for (const must of ["const LCFG=", "buildLadder(); render();", v.title]) if (!h.includes(must)) throw new Error(id + " missing " + must);
  writeFileSync(join(here, `constellation-${id}.html`), h);
  console.log("wrote", `constellation-${id}.html`);
}
