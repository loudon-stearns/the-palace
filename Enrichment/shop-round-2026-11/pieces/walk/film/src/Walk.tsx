// One walk through the palace, as a film. 2026-11-29.
// Positions come from D3 (layout.json, settled by d3-force in Node). Every time comes from cues.json: the frame a
// sound starts is the frame its change of picture starts. Nothing here decides a time of its own, except how long
// a change takes once it has begun.
// Dress: Drafting Table, Phosphor ground. Colour: the four link types take four categorical hues; red is not used
// (on the sheet red means measured, or held). The lit pages glow as LEDs do, the one glow Phosphor allows.
import { AbsoluteFill, Sequence, staticFile, useCurrentFrame, delayRender, continueRender, Img } from "remotion";
import { Audio } from "@remotion/media";
import { useEffect, useState } from "react";
import cues from "../public/cues.json";
import layout from "../public/layout.json";

const T = { ground: "#050a06", well: "#0b2a14", ink: "#33ff66", ink2: "#1f8a3c", ink3: "#0f5024", bright: "#d7f6dc", rule: "#1f8a3c", ruleSoft: "#133d20" };
const TYPE: Record<string, string> = { mirrors: "#b07cff", "connects-to": "#4a8fff", "couples-with": "#ff6fae", deepens: "#e8b84a" };   // cat-4, cat-3, cat-5, cat-1
const MONO = "'IBM Plex Mono', Menlo, monospace";

type N = { id: string; step: number; x: number; y: number; r: number };
const nodes = layout.nodes as N[];
const byId = new Map(nodes.map((n) => [n.id, n]));
const P = (cues.pages as string[]).map((id) => byId.get(id)!);          // the five pages of the walk, in order
const types = cues.types as string[];
const onPath = new Set(cues.pages as string[]);
const isWalked = (l: { source: string; target: string }) => P.some((p, i) => i < P.length - 1 && l.source === p.id && l.target === P[i + 1].id);
const nextLink = layout.not_walked as { from: string; to: string; type: string };
const fanOf = P.map((p) => {      // every other link touching a page of the walk, in order of angle, for the sweep
  const ls = layout.links.filter((l) => (l.source === p.id || l.target === p.id) && !isWalked(l));
  return ls.map((l) => { const o = byId.get(l.source === p.id ? l.target : l.source)!; return { l, a: Math.atan2(o.y - p.y, o.x - p.x) }; }).sort((a, b) => a.a - b.a).map((x) => x.l);
});

const at = (what: string, key?: string, val?: number) => { const e = (cues.picture as any[]).find((p) => p.what === what && (key === undefined || p[key] === val)); return e ? (e.frame as number) : Infinity; };
const F = {
  reset: at("reset"), blink: at("blink_links"), colour: at("colour_links"), door: at("door"), doorFan: at("door_fan"),
  next: at("next_link"), pulse: at("pulse_page"), ends: at("walk_ends"), turned: at("turned_up"), both: at("both_mirror"),
  noLink: at("no_link"), doorRing: at("door_ring"), reading: at("reading"), noWalking: at("no_walking"), songReady: at("song_ready"),
};
const C = cues.crossings as number[], STEP = cues.step_at as number[], HOOK = cues.hook as number[], REP = cues.reprise as number[];
const ARR = C.map((c) => c + STEP[3]);
const clamp = (x: number) => Math.max(0, Math.min(1, x));
const ease = (x: number) => { x = clamp(x); return x * x * (3 - 2 * x); };
const hop = (x: number) => { x = clamp(x); return 1 - (1 - x) * (1 - x); };      // fast at first: a step lands when it sounds

// a point on the visible part of walked link i (edge of one page to the edge of the next), u from 0 to 1
function along(i: number, u: number) {
  const a = P[i], b = P[i + 1], d = Math.hypot(b.x - a.x, b.y - a.y), ux = (b.x - a.x) / d, uy = (b.y - a.y) / d;
  const s = a.r + 4, e = d - b.r - 4, t = s + (e - s) * u;
  return { x: a.x + ux * t, y: a.y + uy * t, ux, uy };
}
// when page i became lit, in the part of the film frame f is in; Infinity if it is not lit
function litSince(i: number, f: number) {
  if (f < F.reset) return i === 0 ? 0 : f >= HOOK[i - 1] ? HOOK[i - 1] : Infinity;
  if (f < F.door) return Infinity;
  if (f < F.songReady) return i === 0 ? F.door : f >= ARR[i - 1] ? ARR[i - 1] : Infinity;
  return i === 0 ? F.door : f >= REP[i - 1] ? REP[i - 1] : Infinity;
}

const Words: React.FC<{ text: string; colour: string | null; base: string }> = ({ text, colour, base }) => {
  if (!colour) return <>{text}</>;
  const parts = text.split(/(connects-to|couples-with|mirrors|mirror|deepens)/);
  return <>{parts.map((p, i) => { const k = p === "mirror" ? "mirrors" : p; return TYPE[k] ? <span key={i} style={{ color: TYPE[k] }}>{p}</span> : <span key={i} style={{ color: base }}>{p}</span>; })}</>;
};

export const Walk: React.FC<{ sound: boolean }> = ({ sound }) => {
  const f = useCurrentFrame();
  const [handle] = useState(() => delayRender("fonts"));
  useEffect(() => {
    const faces = [new FontFace("IBM Plex Mono", `url(${staticFile("fonts/IBMPlexMono-Regular.woff2")})`, { weight: "400" }), new FontFace("IBM Plex Mono", `url(${staticFile("fonts/IBMPlexMono-SemiBold.woff2")})`, { weight: "600" })];
    Promise.all(faces.map((x) => x.load())).then((loaded) => { loaded.forEach((x) => (document as any).fonts.add(x)); continueRender(handle); });
  }, [handle]);

  const cap = [...(cues.captions as any[])].reverse().find((c) => c.frame <= f) ?? { l1: "", l2: "", l3: "", colour: null };
  const walkEra = f >= F.door, hookEra = f < F.reset, songEra = f >= F.songReady;
  const dimAll = f >= F.turned && f < F.noWalking ? 0.45 : 1;

  // ---- other links: dim, and swept bright when their page of the walk wakes ----
  const fanBright = new Map<any, number>();
  P.forEach((p, i) => {
    const since = i === 0 ? (f >= F.doorFan && f < F.songReady ? F.doorFan : Infinity) : f < F.songReady && f >= ARR[i - 1] ? ARR[i - 1] : Infinity;
    fanOf[i].forEach((l, k) => {
      if (since === Infinity) return;
      const t0 = since + 2 + (56 * k) / fanOf[i].length, x = f - t0;
      const b = x < 0 ? 0 : x < 10 ? 1 - 0.55 * (x / 10) : 0.45;
      fanBright.set(l, Math.max(fanBright.get(l) ?? 0, b));
    });
  });
  // the last seconds: one wave across every link, left to right, while the last note rings
  const wave = (l: any) => {
    const t0 = f >= REP[3] ? REP[3] : hookEra && f >= HOOK[3] ? HOOK[3] : null; if (t0 === null) return 0;
    const mx = (byId.get(l.source)!.x + byId.get(l.target)!.x) / 2; const x = f - (t0 + 6 + ((mx - 36) / 1208) * 60); return x < 0 ? 0 : x < 12 ? 1 - 0.5 * (x / 12) : 0.5;
  };

  // ---- the walker ----
  let walker: { x: number; y: number; onPage: number | null } | null = null;
  if (f >= F.door && f < F.noWalking) {
    let i = C.findIndex((c, k) => f >= c + STEP[0] && f < ARR[k]);
    if (i >= 0) {
      const j = STEP.filter((s) => f >= C[i] + s).length - 1, g = hop((f - (C[i] + STEP[j]) + 1) / 5);
      const u = (j + g) / 4; const q = along(i, u); walker = { x: q.x, y: q.y, onPage: null };
    } else {
      const k = ARR.filter((a) => f >= a).length; walker = { x: P[k].x, y: P[k].y, onPage: k };
    }
  } else if (f >= F.noWalking) {
    const k = REP.filter((a) => f >= a).length; walker = { x: P[k].x, y: P[k].y, onPage: k };       // no walking now: the ring jumps a page on each note
  }
  const breathe = 2.5 * Math.sin((2 * Math.PI * f) / 40);                                              // the ring breathes while it stands on a page
  // the step just taken: for a few frames the walker swells and a ripple leaves the footprint
  let thump: { x: number; y: number; age: number } | null = null;
  C.forEach((c, i) => STEP.slice(0, 3).forEach((s, j) => { const age = f - (c + s); if (age >= 0 && age < 10 && f < F.noWalking) { const q = along(i, (j + 1) / 4); thump = { x: q.x, y: q.y, age }; } }));
  const prints: { x: number; y: number; rot: number; key: string }[] = [];
  C.forEach((c, i) => STEP.slice(0, 3).forEach((s, j) => {
    if (f < c + s) return; if (f >= F.noWalking + (i * 3 + j) * 3) return;        // taken out in the order they were made, one every three frames
    const q = along(i, (j + 1) / 4), side = (i * 3 + j) % 2 === 0 ? -1 : 1;
    prints.push({ x: q.x - q.uy * 9 * side, y: q.y + q.ux * 9 * side, rot: (Math.atan2(q.uy, q.ux) * 180) / Math.PI, key: `${i}-${j}` });
  }));

  // ---- a walked link's look at this frame ----
  function linkLook(i: number) {
    const col = TYPE[types[i]];
    if (hookEra) { if (f < HOOK[i]) return { stroke: T.ink2, w: 1, o: 0.55, draw: 1 }; const x = f - HOOK[i]; return { stroke: T.bright, w: x < 8 ? 7 - 0.4 * x : 3.5, o: 1, draw: 1 }; }
    if (f < F.blink) { const x = f - (F.reset + 4 + i * 13); return x >= 0 && x < 13 ? { stroke: T.bright, w: 5 - 0.2 * x, o: 1, draw: 1 } : { stroke: T.ink2, w: x >= 13 ? 2 : 1, o: x >= 13 ? 0.9 : 0.55, draw: 1 }; }
    if (f < F.colour) { const x = f - (F.blink + i * 5); return x >= 0 && x < 5 ? { stroke: T.bright, w: 6, o: 1, draw: 1 } : { stroke: T.ink, w: 2.5, o: x >= 5 ? 0.9 : 0.5, draw: 1 }; }
    if (songEra) { if (f < REP[i]) return { stroke: col, w: 3, o: 0.85, draw: 1 }; const x = f - REP[i]; return { stroke: col, w: x < 8 ? 8 - 0.4 * x : 4.5, o: 1, draw: 1 }; }
    if (f < F.door) { const x = f - (F.colour + 6 + i * 18); return { stroke: col, w: x >= 0 && x < 18 ? 6 : 3, o: x >= 0 && x < 18 ? 1 : 0.85, draw: 1 }; }
    if (f < C[i]) return { stroke: col, w: 3, o: 0.85, draw: 1 };
    let w = 4.5;
    if (i === 0 && f >= F.both && f < F.noWalking) { const x = (f - F.both) % 30; if (f - F.both < 60 && x < 12) w = 8 - 0.3 * x; }
    return { stroke: col, w, o: 1, draw: ease((f - C[i]) / 20), under: { stroke: col, w: 3, o: 0.85 } };
  }
  const nl = { a: byId.get(nextLink.from)!, b: byId.get(nextLink.to)! };

  return (
    <AbsoluteFill style={{ background: T.ground, fontFamily: MONO }}>
      {sound && (cues.audio as any[]).map((a, i) => (
        <Sequence key={i} from={a.frame} layout="none"><Audio src={staticFile(a.file)} volume={a.volume} /></Sequence>
      ))}
      <svg viewBox="0 0 1280 720" width="100%" height="100%" style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="5" /></filter>
        </defs>
        {/* the sheet frame and the line over the band of words */}
        <rect x="8" y="8" width="1264" height="704" fill="none" stroke={T.rule} strokeWidth="2" />
        <line x1="8" y1="552" x2="1272" y2="552" stroke={T.rule} strokeWidth="1" />
        <line x1="8" y1="676" x2="1272" y2="676" stroke={T.rule} strokeWidth="1" />

        {/* every other link in the neighbourhood */}
        <g opacity={dimAll}>
          {layout.links.filter((l) => !isWalked(l)).map((l, i) => {
            const a = byId.get(l.source)!, b = byId.get(l.target)!; const br = Math.max(fanBright.get(l) ?? 0, wave(l));
            return <line key={i} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={br > 0 ? T.ink : T.ink2} strokeWidth={br > 0.5 ? 1.6 : 1} opacity={br > 0 ? 0.35 + 0.65 * br : 0.5} />;
          })}
          {nodes.filter((n) => !onPath.has(n.id)).map((n) => <circle key={n.id} cx={n.x} cy={n.y} r={n.r} fill={T.ink2} />)}
        </g>

        {/* the four walked links */}
        {P.slice(0, -1).map((p, i) => {
          const q = P[i + 1], k = linkLook(i) as any, e = { x: p.x + (q.x - p.x) * k.draw, y: p.y + (q.y - p.y) * k.draw };
          return <g key={i}>
            {k.under && <line x1={p.x} y1={p.y} x2={q.x} y2={q.y} stroke={k.under.stroke} strokeWidth={k.under.w} opacity={k.under.o} />}
            <line x1={p.x} y1={p.y} x2={e.x} y2={e.y} stroke={k.stroke} strokeWidth={k.w} opacity={k.o} strokeLinecap="round" />
          </g>;
        })}

        {f >= F.colour && f < F.door && P.slice(0, -1).map((p, i) => { const x = f - (F.colour + 6 + i * 18); if (x < 0 || x >= 18) return null; const q = along(i, x / 17); return <circle key={i} cx={q.x} cy={q.y} r="8" fill={TYPE[types[i]]} />; })}

        {f >= F.reset && f < F.blink && P.slice(0, -1).map((p, i) => { const x = f - (F.reset + 4 + i * 13); if (x < 0 || x >= 13) return null; const q = along(i, x / 12); return <circle key={i} cx={q.x} cy={q.y} r="8" fill={T.bright} />; })}

        {/* the link not walked: it leads back */}
        {f >= F.next && f < F.noWalking && (() => {
          const g = ease((f - F.next) / 30), e = { x: nl.a.x + (nl.b.x - nl.a.x) * g, y: nl.a.y + (nl.b.y - nl.a.y) * g };
          let w = 3.5; if (f >= F.both && f - F.both < 60 && (f - F.both) % 30 < 12) w = 8 - 0.3 * ((f - F.both) % 30);
          return <line x1={nl.a.x} y1={nl.a.y} x2={e.x} y2={e.y} stroke={TYPE[nextLink.type]} strokeWidth={w} strokeDasharray="14 10" strokeDashoffset={-(f - F.next) * 0.8} />;
        })()}
        {/* no link joins the first page and the last */}
        {f >= F.noLink && f < F.noWalking && (() => {
          // drawn as an arc over the top, so it is not read as passing through page 3; it grows from page 1 toward page 5
          const a = P[0], b = P[4], g = ease((f - F.noLink) / 20), cy = Math.min(a.y, b.y, P[2].y) - 170;
          return <g><clipPath id="grow"><rect x={Math.min(a.x, b.x)} y="0" width={Math.abs(b.x - a.x) * g} height="552" /></clipPath>
            <path d={`M ${a.x} ${a.y - a.r - 6} Q ${(a.x + b.x) / 2} ${cy} ${b.x} ${b.y - b.r - 6}`} fill="none" stroke={T.bright} strokeWidth="3" strokeDasharray="4 12" strokeDashoffset={-(f - F.noLink) * 0.5} clipPath="url(#grow)" /></g>;
        })()}

        {/* footprints */}
        {prints.map((p) => <ellipse key={p.key} cx={p.x} cy={p.y} rx="8" ry="4.5" fill={T.bright} transform={`rotate(${p.rot} ${p.x} ${p.y})`} />)}

        {/* rings that grow: a page pulsed, and the two pages that change scale */}
        {f >= F.doorRing && f < F.doorRing + 24 && <circle cx={P[0].x} cy={P[0].y} r={P[0].r + 4 + (f - F.doorRing) * 2} fill="none" stroke={T.bright} strokeWidth="3" opacity={1 - (f - F.doorRing) / 24} />}
        {f >= F.pulse && f < F.pulse + 24 && <circle cx={P[1].x} cy={P[1].y} r={P[1].r + 4 + (f - F.pulse) * 2} fill="none" stroke={T.bright} strokeWidth="3" opacity={1 - (f - F.pulse) / 24} />}
        {f >= F.both && f < F.noWalking && [0, 4].map((i) => { const x = (f - F.both) % 45; const on = f >= F.reading || f - F.both < 45; return on ? <circle key={i} cx={P[i].x} cy={P[i].y} r={P[i].r + 4 + x * 1.3} fill="none" stroke={T.bright} strokeWidth="2.5" opacity={1 - x / 45} /> : null; })}

        {/* the five pages of the walk */}
        {P.map((p, i) => {
          const since = litSince(i, f), lit = since !== Infinity, x = f - since;
          return <g key={i}>
            {lit && <circle cx={p.x} cy={p.y} r={p.r + 3} fill="none" stroke={T.bright} strokeWidth="6" filter="url(#glow)" opacity="0.9" />}
            <circle cx={p.x} cy={p.y} r={p.r} fill={T.well} stroke={lit ? T.bright : T.ink2} strokeWidth={lit ? 3 : 2} />
            {lit && x < 14 && <circle cx={p.x} cy={p.y} r={p.r + 4 + x * 3} fill="none" stroke={T.bright} strokeWidth="4" opacity={1 - x / 14} />}
            {lit && walkEra && (i === 1
              ? <text x={p.x} y={p.y + p.r + 34} fill={T.bright} fontSize="26" fontWeight="600" textAnchor="middle">2</text>      /* under the page: above and beside it the walked links leave */
              : <text x={p.x + p.r + 8} y={p.y - p.r + 6} fill={T.bright} fontSize="26" fontWeight="600">{i + 1}</text>)}
          </g>;
        })}

        {/* the walker */}
        {thump && <circle cx={(thump as any).x} cy={(thump as any).y} r={10 + (thump as any).age * 3.2} fill="none" stroke={T.bright} strokeWidth="2.5" opacity={1 - (thump as any).age / 10} />}
        {walker && (walker.onPage === null
          ? <g><circle cx={walker.x} cy={walker.y} r={thump && (thump as any).age < 3 ? 13 - (thump as any).age * 1.5 : 8.5} fill={T.bright} /></g>
          : <circle cx={walker.x} cy={walker.y} r={P[walker.onPage].r + 9 + breathe} fill="none" stroke={T.bright} strokeWidth="3" strokeDasharray={f >= F.ends && f < F.noWalking ? "3 7" : "none"} />)}
      </svg>

      {/* each page's own icon, from its bundle, shown while the page is lit (always mounted, so it is loaded before it is needed) */}
      {P.map((p, i) => <Img key={i} src={staticFile(`icons/page-${i + 1}.png`)} style={{ position: "absolute", left: p.x - p.r + 2.5, top: p.y - p.r + 2.5, width: p.r * 2 - 5, height: p.r * 2 - 5, borderRadius: "50%", objectFit: "cover", visibility: litSince(i, f) !== Infinity ? "visible" : "hidden" }} />)}

      {/* the band of words: cut, never faded */}
      <div style={{ position: "absolute", left: 42, top: 560, width: 1196, height: 112, display: "flex", flexDirection: "column", justifyContent: "center", gap: 2 }}>
        <div style={{ fontSize: 34, lineHeight: "42px", fontWeight: 600, color: T.bright, whiteSpace: "pre" }}><Words text={cap.l1} colour={cap.colour} base={T.bright} /></div>
        {cap.l2 && <div style={{ fontSize: 28, lineHeight: "36px", color: T.ink, whiteSpace: "pre" }}><Words text={cap.l2} colour={cap.colour} base={T.ink} /></div>}
        {cap.l3 && <div style={{ fontSize: 22, lineHeight: "30px", color: T.ink, whiteSpace: "pre" }}>{cap.l3}</div>}
      </div>
      {/* the title block's strip */}
      <div style={{ position: "absolute", left: 42, top: 678, width: 1196, height: 32, display: "flex", alignItems: "center", fontSize: 22, color: T.ink, letterSpacing: "0.04em" }}>{cues.strip}</div>
    </AbsoluteFill>
  );
};
