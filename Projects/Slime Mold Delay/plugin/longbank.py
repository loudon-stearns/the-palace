"""longbank.py — music that moves, played through the plugin for forty seconds, not looped.

bank.py loops short recordings to fill sixteen seconds, so the dish only ever hears one
bar of music again and again. The page's claim is that the routing learns the music: roads
grow to the food that sounds and thin from the food that stops. That needs music that
changes. Two recordings from the palace do: the 2D Torus etude 'two grooves' (bright, then
a dark stretch from about 15 s to 30 s, then bright again) and the choir singing vowels
(the formants walk between the flakes' bands).

Each runs once with Appetite at its default and once at 0 (raw levels), through the same
processor Live runs. Every quarter second the timeline reads which flakes a live tube
touches, against how much each flake is eating, so the picture answers one question:
when the food moves, do the roads follow?

    python3 longbank.py  -> bank/long-<name>.wav, bank/timeline.png, bank/long-report.json
"""
import json
import subprocess

import numpy as np

import bank
from bank import SR, OUT, CHROME, DEFAULTS, sketch

SECS = 40.0
bank.SECS = SECS                                       # bank.render sizes its run from this
STEP = 0.25
SOURCES = dict(
    grooves=("Projects/2D Torus Wavetable Synthesizer/Etude/etude_two_d_two_grooves.wav", 5.0),
    choir=("Projects/Generative Sample Libraries/local-folder/choir_vowels.wav", 0.0),
)
LONG = [dict(name=f"long-{s}{'-raw' if a == 0 else ''}", src=s, values={"appetite": a},
             says=f"{s}, {SECS:g} s unlooped, five flakes, Appetite {a:g}") for s in SOURCES for a in (0.6, 0.0)]
BAND = [f"{int(h)} Hz" for h in sketch.BAND_HZ]


def load(src, steps):
    rel, start = SOURCES[src]
    x = bank.load(rel, int(SR * (start + SECS)) + 1)        # bank.load loops only if the file is short
    x = x[int(SR * start):int(SR * start) + steps]
    assert len(x) == steps
    return x * (0.5 / (np.abs(x).max() + 1e-9))


def render(entry):
    steps = int(SR * SECS)
    x = load(entry["src"], steps)
    orig = bank.load
    bank.load = lambda rel, n: x                             # hand bank.render this excerpt, not a loop
    try:
        return bank.render(dict(entry, src="drums"))
    finally:
        bank.load = orig


def timeline(probes, food):
    """Every quarter second: each flake's food (mean level, last 2048 samples) and whether a road touches it."""
    P = {n: probes[i] for i, n in enumerate(sketch.PROBES)}
    t = np.arange(1.0, SECS, STEP)
    eat, road, ntubes = [], [], []
    for s in t:
        tubes, lv, n, _ = bank.roads(probes, s)
        on = set(bank.on_roads(tubes, food))
        eat.append([lv[b] for _, _, b in food])
        road.append([f"{int(sketch.BAND_HZ[b])} Hz" in on for _, _, b in food])
        ntubes.append(n)
    return t, np.array(eat), np.array(road), np.array(ntubes), [b for _, _, b in food]


def follow_score(eat, road):
    """How often the roads agree with the food, from 6 s on (after the mesh is carved):
    a flake eating more than a fifth of the dish's food should have a road; one eating under a
    tenth should not. Returns the share of flake-moments that agree, among those with a clear call."""
    share = eat / (eat.sum(1, keepdims=True) + 1e-12)
    keep = slice(int((6.0 - 1.0) / STEP), None)
    s, r = share[keep], road[keep]
    fed, starved = s > 0.2, s < 0.1
    n = fed.sum() + starved.sum()
    agree = (r & fed).sum() + (~r & starved).sum()
    return round(float(agree / max(n, 1)), 2), int(n)


def strip_svg(y0, W, lab, entry, t, eat, road, ntubes, bands):
    rows, rh = len(bands), 18
    plotw = W - lab - 20
    px = lambda s: lab + (s - 1.0) / (SECS - 1.0) * plotw
    share = eat / (eat.sum(1, keepdims=True) + 1e-12)
    g = [f'<text x="12" y="{y0 + 14}" fill="#7cffb2" font-size="13">{entry["name"]}</text>',
         f'<text x="12" y="{y0 + 30}" fill="#9fb" font-size="11">{entry["says"]}</text>',
         f'<text x="12" y="{y0 + 46}" fill="#9fb" font-size="11">roads follow the food: {entry["score"][0]:.0%}</text>']
    cw = plotw / len(t) + 0.6
    for k, b in enumerate(bands):
        y = y0 + 56 + k * rh
        g.append(f'<text x="{lab - 8}" y="{y + 13}" fill="#9a8a5a" font-size="10" text-anchor="end">{BAND[b]}</text>')
        for i, s in enumerate(t):
            a = min(1.0, share[i, k] / 0.4)
            g.append(f'<rect x="{px(s):.1f}" y="{y}" width="{cw:.1f}" height="{rh - 7}" fill="#f2c230" fill-opacity="{a:.2f}"/>')
            if road[i, k]:
                g.append(f'<rect x="{px(s):.1f}" y="{y + rh - 6}" width="{cw:.1f}" height="4" fill="#7cffb2"/>')
    yb = y0 + 56 + rows * rh + 8
    pts = " ".join(f"{px(s):.1f},{yb + 40 - 40 * min(n, 40) / 40:.1f}" for s, n in zip(t, ntubes))
    g.append(f'<polyline points="{pts}" fill="none" stroke="#cfe" stroke-width="1.2"/>')
    g.append(f'<text x="{lab - 8}" y="{yb + 24}" fill="#cfe" font-size="10" text-anchor="end">tubes (0–40)</text>')
    for s in range(5, int(SECS) + 1, 5):
        g.append(f'<text x="{px(s):.1f}" y="{yb + 56}" fill="#667" font-size="10" text-anchor="middle">{s}s</text>')
    return "\n".join(g), yb + 66 - y0


def main():
    OUT.mkdir(exist_ok=True)
    report, strips = {}, []
    food = bank.flakes(0)
    for entry in LONG:
        x, vals, out, probes = render(entry)
        bank.write_wav(OUT / f"{entry['name']}.wav", out)
        t, eat, road, ntubes, bands = timeline(probes, food)
        entry["score"] = follow_score(eat, road)
        strips.append((entry, t, eat, road, ntubes, bands))
        share = eat / (eat.sum(1, keepdims=True) + 1e-12)
        report[entry["name"]] = dict(
            says=entry["says"], source=SOURCES[entry["src"]][0], excerpt_from_s=SOURCES[entry["src"]][1],
            peak_dbfs=bank.db(np.abs(out).max()), rms_dbfs=bank.db(np.sqrt((out ** 2).mean())),
            roads_follow_food=entry["score"][0], flake_moments_judged=entry["score"][1],
            time_on_a_road={BAND[b]: round(float(road[:, k].mean()), 2) for k, b in enumerate(bands)},
            food_share={BAND[b]: round(float(share[:, k].mean()), 2) for k, b in enumerate(bands)},
            tubes_median_after_6s=int(np.median(ntubes[t >= 6])),
            finite=bool(np.isfinite(out).all()))
        print(entry["name"], json.dumps(report[entry["name"]]))
        del probes
    (OUT / "long-report.json").write_text(json.dumps(report, indent=1))
    W, lab, body, y = 1400, 330, [], 40
    for st in strips:
        svg, h = strip_svg(y, W, lab, *st)
        body.append(svg); y += h + 18
    head = (f'<rect width="{W}" height="{y}" fill="#050606"/>'
            f'<text x="12" y="24" fill="#d8c79c" font-size="14">Slime Mold Delay — when the food moves, do the roads follow? '
            f'Amber: each flake\'s share of the food. Green: a live tube touches the flake.</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y}" font-family="ui-monospace,monospace">{head}' \
          + "\n".join(body) + "</svg>"
    (OUT / "timeline.svg").write_text(svg)
    html = OUT / "_timeline.html"
    html.write_text(f'<html><body style="margin:0;background:#050606">{svg}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{y}",
                    f"--screenshot={OUT / 'timeline.png'}", f"file://{html}"], check=True, capture_output=True)
    html.unlink()
    print("wrote", OUT / "timeline.png")


if __name__ == "__main__":
    main()
