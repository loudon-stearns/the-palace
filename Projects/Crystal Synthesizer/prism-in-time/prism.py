#!/usr/bin/env python3
"""prism.py — Fire's new arrival law, against the old one, for every mineral.

Old: each mode's strike late by fire * (D/0.044) * log2(ratio).
New: late by fire * (D/0.044) * lag(ratio), lag from the chain's phonon dispersion
curve (plugin/reference/sketch.py § lag): the top mode at the zone boundary, a mode
as late as its group velocity is slow.

Writes prism.json (arrival times), prism.svg (every mode on the curve, and when it
lands, old and new) and prism.wav (each mineral at A2, fire 300: old law, then new).
Run from anywhere: python3 prism.py
"""
import importlib.util, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PLUG = HERE.parent / "plugin"
spec = importlib.util.spec_from_file_location("sketch", PLUG / "reference" / "sketch.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
NEW_LAG = sk.lag
OLD_LAG = lambda c, r: math.log2(r)

MINERALS = [(0, "Diamond"), (1, "Fluorite"), (3, "Emerald"), (4, "Ruby"), (5, "Amethyst"), (6, "Topaz"), (8, "Labradorite")]
FIRE, SR, NOTE, SECS = 300.0, 44100, 45, 2.6
DEFAULTS = dict(crystal=4, hardness=1.0, vel_bright=0.5, velocity=0.6, lifetime=1.0, rolloff=0.7,
                release=1.0, angle=0.0, spread=1.0, fire=FIRE, width=0.6, level=0.0)


def arrivals(c, law):
    s = FIRE * (sk.DISP[c] / sk.D_DIAMOND)
    return [round(s * law(c, r), 1) for r in sk.RATIOS[c]]


def strike(c, law):
    sk.lag = law
    n = int(SECS * SR)
    v = {k: np.full(n, float(DEFAULTS[k])) for k in sk.IDS}
    v["crystal"][:] = c
    out = sk.render(v, SR, None, [(0, True, NOTE, 110), (int(1.5 * SR), False, NOTE, 0)])["out"]
    sk.lag = NEW_LAG
    return out


def main():
    rows, audio = [], []
    gap = np.zeros((2, int(0.4 * SR)))
    for c, name in MINERALS:
        old, new = arrivals(c, OLD_LAG), arrivals(c, NEW_LAG)
        top = max(sk.RATIOS[c])
        rows.append(dict(mineral=name, ratios=sk.RATIOS[c], place_on_curve=[round(r / top, 3) for r in sk.RATIOS[c]],
                         old_ms=old, new_ms=new))
        audio += [strike(c, OLD_LAG), gap, strike(c, NEW_LAG), gap, gap]
    json.dump(dict(fire_ms=FIRE, note=NOTE, minerals=rows), open(HERE / "prism.json", "w"), indent=1)
    x = np.concatenate(audio, axis=1)
    x = x / max(1e-9, np.abs(x).max()) * 0.89
    import wave
    with wave.open(str(HERE / "prism.wav"), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x.T * 32767).astype("<i2").tobytes())
    svg(rows)
    for r in rows:
        print(f"{r['mineral']:12s} old {r['old_ms']}\n{'':12s} new {r['new_ms']}")


def svg(rows):
    W, H = 1100, 120 + 90 * len(rows)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial" font-size="13">',
           f'<rect width="{W}" height="{H}" fill="#0c0d12"/>']
    # the curve, left
    cx0, cy0, cw, ch = 40, 60, 300, 260
    out.append(f'<text x="{cx0}" y="36" fill="#ddd" font-size="15">The chain\'s dispersion curve</text>')
    pts = " ".join(f"{cx0 + cw * k / 200:.1f},{cy0 + ch - ch * math.sin(math.pi / 2 * k / 200):.1f}" for k in range(201))
    out.append(f'<polyline points="{pts}" fill="none" stroke="#888" stroke-width="2"/>')
    out.append(f'<text x="{cx0}" y="{cy0 + ch + 20}" fill="#888">zone centre</text>'
               f'<text x="{cx0 + cw}" y="{cy0 + ch + 20}" fill="#888" text-anchor="end">zone boundary</text>'
               f'<text x="{cx0 - 6}" y="{cy0 + 4}" fill="#888" text-anchor="end" transform="rotate(-90 {cx0 - 22} {cy0 + 60})">pitch / top mode</text>')
    cols = ["#7fe3ff", "#c9a0ff", "#46d08a", "#ff4d6d", "#b77cff", "#ffb347", "#6ec1ff"]
    for i, r in enumerate(rows):
        for q in r["place_on_curve"]:
            kx = 2 / math.pi * math.asin(min(1.0, q))
            out.append(f'<circle cx="{cx0 + cw * kx:.1f}" cy="{cy0 + ch - ch * q:.1f}" r="4" fill="{cols[i]}" opacity="0.85"/>')
    out.append(f'<text x="{cx0}" y="{cy0 + ch + 44}" fill="#aaa">Each mineral\'s modes, its top mode at the boundary.</text>')
    out.append(f'<text x="{cx0}" y="{cy0 + ch + 62}" fill="#aaa">Where the curve flattens, sound travels slowly.</text>')
    # the arrivals, right
    ax0, aw = 470, 580
    tmax = max(max(r["old_ms"] + r["new_ms"]) for r in rows)
    out.append(f'<text x="{ax0}" y="36" fill="#ddd" font-size="15">When each mode lands, fire {FIRE:.0f} ms (hollow: old law, filled: new)</text>')
    for i, r in enumerate(rows):
        y = 80 + 90 * i
        out.append(f'<text x="{ax0 - 10}" y="{y + 25}" fill="{cols[i]}" text-anchor="end">{r["mineral"]}</text>')
        out.append(f'<line x1="{ax0}" y1="{y + 10}" x2="{ax0 + aw}" y2="{y + 10}" stroke="#333"/>'
                   f'<line x1="{ax0}" y1="{y + 40}" x2="{ax0 + aw}" y2="{y + 40}" stroke="#333"/>')
        n = len(r["ratios"])
        for k, (o, nw) in enumerate(zip(r["old_ms"], r["new_ms"])):
            hue = 0 if n == 1 else 270 * k / (n - 1)
            out.append(f'<circle cx="{ax0 + aw * o / tmax:.1f}" cy="{y + 10}" r="5" fill="none" stroke="hsl({hue},90%,62%)" stroke-width="1.6"/>')
            out.append(f'<circle cx="{ax0 + aw * nw / tmax:.1f}" cy="{y + 40}" r="5" fill="hsl({hue},90%,62%)"/>')
    yb = 80 + 90 * len(rows) - 20
    for t in range(0, int(tmax) + 1, 50):
        out.append(f'<text x="{ax0 + aw * t / tmax:.1f}" y="{yb}" fill="#777" text-anchor="middle">{t}</text>')
    out.append(f'<text x="{ax0 + aw}" y="{yb + 18}" fill="#777" text-anchor="end">ms after the strike · red the fundamental, violet the top mode</text>')
    out.append("</svg>")
    (HERE / "prism.svg").write_text("\n".join(out))


if __name__ == "__main__":
    main()
