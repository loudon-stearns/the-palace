#!/usr/bin/env python3
"""
level_check.py
==============

Measures the level dip in the tables that blend two frames sample by sample,
before and after the exact gain (Tools/level.py), and asserts the numbers.

    python3 level_check.py --out "../Level"

Writes into the out dir:
    00_test_diagnostic_level.wav, 01_sine_cycle_sweep_level.wav
        the leveled tables, beside (not over) the originals: Étude No. 2e
        reads 01_sine_cycle_sweep.wav, and the étude stands as it is
    level_ab.wav      the same slow Y sweeps, plain then leveled, one scale
    level_rows.png    row power against the straight line, before and after
    level_check.json  every number below, and whether each check passed

Level means power (mean square) here, not loudness as the ear weighs it.
"""
from __future__ import annotations
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from level import pair_stats, exact_gain               # noqa: E402
import rebuild_diagnostic as diag                      # noqa: E402
import build_catalog as cat                            # noqa: E402
import warp_bank as wb                                 # noqa: E402
from scan_surface import SR, write_float_wav, load_surface, fade   # noqa: E402
import tinyplot as tp                                  # noqa: E402

WT = os.path.join(HERE, "..", "Wavetables")


def db(x):
    return 10 * np.log10(np.maximum(x, 1e-12))


def row_dev_diag(table, anchors):
    """Each row's power against the line between its two anchors, in dB.
    Rows on a silent anchor's side are compared only where the line has power."""
    out = []
    for r in range(diag.N_ROWS):
        lo = (r // diag.SUB_ROWS) % diag.N_ANCHORS
        hi = (lo + 1) % diag.N_ANCHORS
        t = (r % diag.SUB_ROWS) / diag.SUB_ROWS
        Pa, Pb, _ = pair_stats(anchors[lo], anchors[hi])
        line = (1 - t) * Pa + t * Pb
        out.append(db(np.mean(table[r] ** 2)) - db(line) if line > 1e-6 else 0.0)
    return np.array(out)


def row_dev_sweep(table):
    """Sine Cycle Sweep: every pure sine has power 1/2, so the line is flat."""
    return db(np.mean(table ** 2, axis=1)) - db(0.5)


def pole_sweep(table, base, dur):
    """Scan at the 1D pole: X at `base` Hz, Y walking once through the rows."""
    rows, cols = table.shape
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (base * t) % 1.0 * cols
    y = np.linspace(0, rows - 1, n)
    x0 = np.floor(x).astype(int) % cols
    x1 = (x0 + 1) % cols
    fx = x - np.floor(x)
    y0 = np.floor(y).astype(int)
    y1 = np.minimum(y0 + 1, rows - 1)
    fy = y - y0
    top = table[y0, x0] * (1 - fx) + table[y0, x1] * fx
    bot = table[y1, x0] * (1 - fx) + table[y1, x1] * fx
    return top * (1 - fy) + bot * fy


def windowed_db(sig, win=2400):
    k = len(sig) // win
    return db(np.mean(sig[: k * win].reshape(k, win) ** 2, axis=1))


def plot(path, curves, labels):
    W, H, pad = 1200, 720, 60
    img = np.full((H, W, 3), 14, np.uint8)
    panels = len(curves)
    ph = (H - pad) // panels
    lo, hi = -12.0, 3.0
    for i, ((before, after), label) in enumerate(zip(curves, labels)):
        top = pad // 2 + i * ph
        def yv(v):
            return int(top + (hi - np.clip(v, lo, hi)) / (hi - lo) * (ph - 40))
        for g in (0, -3, -6, -9):
            tp.line(img, (pad, yv(g)), (W - 20, yv(g)), (40, 40, 48))
            tp.text(img, 8, yv(g) - 7, f"{g:+d}", (120, 120, 130))
        n = len(before)
        xs = pad + np.arange(n) * (W - 20 - pad) / max(n - 1, 1)
        tp.polyline(img, list(zip(xs.astype(int), [yv(v) for v in before])), (200, 90, 70), 2)
        tp.polyline(img, list(zip(xs.astype(int), [yv(v) for v in after])), (110, 210, 160), 2)
        tp.text(img, pad, top, label.upper(), (230, 230, 230))
    tp.text(img, W - 600, H - 22, "RED PLAIN BLEND   GREEN EXACT GAIN   DB VS LINE", (180, 180, 190))
    tp.write_png(path, img)


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--out", default=os.path.join(HERE, "..", "Level"))
    a = p.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    report, checks = {}, []

    # 1 — the diagnostic: sixteen anchors, linear between them
    anchors = diag.build_anchors()
    d0, d1 = diag.build_table(anchors), diag.build_table(anchors, level=True)
    dev0, dev1 = row_dev_diag(d0, anchors), row_dev_diag(d1, anchors)
    pairs = []
    for k in range(diag.N_ANCHORS):
        sl = slice(k * diag.SUB_ROWS, (k + 1) * diag.SUB_ROWS)
        pairs.append({"pair": f"{k}->{(k + 1) % 16}", "worst_dip_db": round(float(dev0[sl].min()), 2),
                      "after_db": round(float(np.abs(dev1[sl]).max()), 4)})
    # a pair that fades into a silent anchor has no middle to lose: its
    # "dip" is only the power line reaching zero, so the worst real blend
    # is counted over pairs whose anchors both sound
    silent = {k for k in range(16) if np.mean(anchors[k] ** 2) < 1e-9}
    sounding = [q["worst_dip_db"] for k, q in enumerate(pairs)
                if k not in silent and (k + 1) % 16 not in silent]
    report["diagnostic"] = {"worst_dip_db": round(float(dev0.min()), 2),
                            "worst_dip_between_sounding_anchors_db": round(float(min(sounding)), 2),
                            "after_max_abs_db": round(float(np.abs(dev1).max()), 4),
                            "peak_before": round(float(np.abs(d0).max()), 3),
                            "peak_after": round(float(np.abs(d1).max()), 3),
                            "pairs": pairs}
    checks.append(("diagnostic dips more than 9 dB between sounding anchors before", min(sounding) < -9))
    checks.append(("diagnostic within 0.01 dB of the line after", np.abs(dev1).max() < 0.01))

    # 2 — Sine Cycle Sweep: neighbouring integer sines, which share nothing
    s0 = cat.sine_cycle_sweep(1024, 1024)
    s1 = cat.sine_cycle_sweep(1024, 1024, level=True)
    e0, e1 = row_dev_sweep(s0), row_dev_sweep(s1)
    report["sine_cycle_sweep"] = {"worst_dip_db": round(float(e0.min()), 2),
                                  "after_max_abs_db": round(float(np.abs(e1).max()), 4),
                                  "peak_before": round(float(np.abs(s0).max()), 3),
                                  "peak_after": round(float(np.abs(s1).max()), 3)}
    checks.append(("sine sweep dips about 3 dB before", -3.2 < e0.min() < -2.8))
    checks.append(("sine sweep flat to 0.01 dB after", np.abs(e1).max() < 0.01))

    # 3 — Partial Stack Sweep adds a fraction of the next partial; it is not
    #     a blend of two frames, and its power should climb, never dip
    ps = cat.partial_stack_sweep(1024, 1024)
    pp = np.mean(ps ** 2, axis=1)
    drops = np.diff(db(pp))
    report["partial_stack_sweep"] = {"largest_row_to_row_drop_db": round(float(drops.min()), 3),
                                     "power_first_last_db": [round(float(db(pp[0])), 2), round(float(db(pp[-1])), 2)]}

    # 4 — the warp bank: every frame shares the source's RMS, so a pair dips
    #     only as far as its two frames differ. Survey every warp, then scan
    #     the one that dips most.
    survey = {}
    for sname in ("15_penrose_lattice", "10_membrane", "14_knot_shadow"):
        Ws = load_surface(os.path.join(WT, sname + ".wav"))
        for warp in ("diffuse", "aniso", "rotate", "plate", "stiff"):
            bk, _, _ = wb.bake(Ws, warp)
            mids = [db(0.25 * Pa + 0.5 * C + 0.25 * Pb) - db(0.5 * (Pa + Pb)) for Pa, Pb, C in wb.pair_gains(bk)]
            survey[f"{sname[3:]} {warp}"] = round(float(min(mids)), 2)
    report["bank_worst_midpoint_dip_db"] = survey
    W = load_surface(os.path.join(WT, "15_penrose_lattice.wav"))
    bank, settings, _ = wb.bake(W, "rotate")
    report["bank_penrose_rotate"] = {"frames": len(bank)}

    # the bank scanned through its frames, locked 3:2, plain and leveled
    base, dur = 110.0, 6.0
    pos = np.linspace(0, len(bank) - 1, int(dur * SR))
    b0 = wb.scan_bank(bank, base, 1.5, pos)
    b1 = wb.scan_bank(bank, base, 1.5, pos, level=True)
    w0, w1 = windowed_db(b0 - b0.mean()), windowed_db(b1 - b1.mean())
    report["bank_penrose_rotate"]["scanned_spread_db"] = [round(float(w0.max() - w0.min()), 2),
                                                         round(float(w1.max() - w1.min()), 2)]

    # write the leveled tables
    write_float_wav(os.path.join(a.out, "00_test_diagnostic_level.wav"), d1.flatten().astype(np.float32), SR)
    write_float_wav(os.path.join(a.out, "01_sine_cycle_sweep_level.wav"), s1.flatten().astype(np.float32), SR)

    # the A/B: diagnostic over 16 s, sine sweep over 8 s, bank over 6 s; plain then leveled
    gap = np.zeros(int(0.6 * SR))
    clips = [(pole_sweep(d0, base, 16.0), pole_sweep(d1, base, 16.0)),
             (pole_sweep(s0, base, 8.0), pole_sweep(s1, base, 8.0)),
             (b0 - b0.mean(), b1 - b1.mean())]
    scale = 0.85 / max(np.abs(c).max() for pair in clips for c in pair)
    seq = []
    for plain, lev in clips:
        seq += [fade(plain * scale, 10.0), gap, fade(lev * scale, 10.0), gap, gap]
    ab = np.concatenate(seq)
    write_float_wav(os.path.join(a.out, "level_ab.wav"), ab.astype(np.float32), SR)
    report["level_ab"] = {"order": ["diagnostic plain 16 s", "diagnostic leveled 16 s",
                                    "sine cycle sweep plain 8 s", "sine cycle sweep leveled 8 s",
                                    "Penrose rotation bank plain 6 s", "Penrose rotation bank leveled 6 s"],
                          "base_hz": base, "seconds": round(len(ab) / SR, 1), "one_scale": round(float(scale), 4)}

    plot(os.path.join(a.out, "level_rows.png"),
         [(dev0, dev1), (e0, e1), (w0 - w0.max(), w1 - w1.max())],
         ["00 diagnostic row power", "01 sine cycle sweep row power", "penrose rotation bank scanned"])

    report["checks"] = [{"check": c, "passed": bool(ok)} for c, ok in checks]
    with open(os.path.join(a.out, "level_check.json"), "w") as fh:
        json.dump(report, fh, indent=1)
    for c, ok in checks:
        print(("PASS " if ok else "FAIL ") + c)
    print(json.dumps({k: v for k, v in report.items() if k != "diagnostic"}, indent=1))
    print("diagnostic", {k: v for k, v in report["diagnostic"].items() if k != "pairs"})
    return 0 if all(ok for _, ok in checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
