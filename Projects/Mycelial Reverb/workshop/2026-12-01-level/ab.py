#!/usr/bin/env python3
"""ab.py — the ear check's ride twice: the plugin as it is, and with the dish's gain following its size.

Borrows plugin/live/ear-check.py's ride, loop and stats without changing them, and runs them
through leveled (leveled.cpp) with e = 0 and e = 0.30. Writes two WAVs and prints each section's
loudness, the dry loop's own, and the dish alone.   python3 ab.py
"""
import importlib.util, json, math, shutil, subprocess
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ec", HERE.parents[1] / "plugin/live/ear-check.py")
ec = importlib.util.module_from_spec(spec); spec.loader.exec_module(ec)
EXPS = {"as-is": 0.0, "leveled": 0.30}

def ride(e, counts):
    total = sum(s["bars"] for s in ec.SECTIONS)
    n = int(round((total * ec.BAR + 3.0) * ec.SR)); n -= n % ec.BLOCK
    src = np.tile(ec.one_bar(), total + 2)[:n]; src[int(total * ec.BAR * ec.SR):] = 0
    work = HERE / "_work"; work.mkdir(exist_ok=True)
    src.astype("<f4").tofile(work / "in.f32"); ec.knob_rows(n // ec.BLOCK).tofile(work / "knobs.f32")
    subprocess.run([str(HERE / "leveled"), "render", str(ec.SEED), str(ec.SR), str(ec.BLOCK), str(work / "in.f32"),
                    str(work / "knobs.f32"), str(work / "out.f32"), str(counts), str(e)], check=True)
    out = np.fromfile(work / "out.f32", dtype="<f4").reshape(-1, 2); shutil.rmtree(work)
    return out, src

table = {}
for name, e in EXPS.items():
    counts = HERE / f"counts-{name}.tsv"
    out, src = ride(e, counts)
    ec.write_wav(HERE / f"ride-{name}.wav", out.reshape(-1), 2)
    ec.COUNTS = counts
    stats = ec.section_stats(out); b0 = 0.0
    for s, st in zip(ec.SECTIONS, stats):
        a, b = int(b0 * ec.SR), int((b0 + s["bars"] * ec.BAR) * ec.SR)
        dry = s["dry"] * src[a:b]; wet = out[a:b] - dry[:, None]
        st["dish_rms"] = 20 * math.log10(math.sqrt((wet ** 2).mean()))
        st["dry_rms"] = 20 * math.log10(math.sqrt(((0.6 * src[a:b]) ** 2).mean()))
        b0 += s["bars"] * ec.BAR
    table[name] = stats
json.dump(table, open(HERE / "ab.json", "w"), indent=1)
print("section            threads | as-is: peak  rms  dish  guard | leveled: peak  rms  dish  guard | dry")
for i, s in enumerate(ec.SECTIONS):
    a, l = table["as-is"][i], table["leveled"][i]
    print(f"{s['name'][:18]:18s} {a['threads']:5d}/{l['threads']:<5d}| {a['peak']:6.1f} {a['rms']:5.1f} {a['dish_rms']:5.1f} {a['guard']:5.1f} | {l['peak']:6.1f} {l['rms']:5.1f} {l['dish_rms']:5.1f} {l['guard']:5.1f} | {a['dry_rms']:5.1f}")
