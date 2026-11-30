# Particle Synthesis — where the instrument fits: one CPU core (this cycle's probe) beside the GPU page (2026-11-11).
import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os
here = os.path.dirname(os.path.abspath(__file__))
cpu = [json.loads(l) for l in open(f"{here}/bench-2026-11-30.jsonl")]
gpu = json.load(open(f"{here}/../../proofs/2026-11-11-past-1024-report.json"))["cost"]
plt.style.use(f"{here}/../../../../Shop/Matplotlib/palace.mplstyle")   # the house style; colours from its cycle
cyc = [c["color"] for c in plt.rcParams["axes.prop_cycle"]]
BG, FG, DIM = plt.rcParams["figure.facecolor"], plt.rcParams["text.color"], plt.rcParams["xtick.color"]
A, B, C = cyc[0], cyc[1], cyc[2]
fig, ax = plt.subplots(figsize=(9, 5.2), facecolor=BG); ax.set_facecolor(BG)
def line(rows, key, label, col, ls, mk):
    rows = sorted(rows, key=lambda r: r["n"]); ax.plot([r["n"] for r in rows], [r[key] for r in rows], ls, color=col, marker=mk, lw=1.8, ms=5, label=label)
line([r for r in cpu if r["fast"] == 0 and r["meet"] == 0], "share_of_one_core", "CPU, the law as the GPU writes it · no meetings", DIM, ":", "o")
line([r for r in cpu if r["fast"] == 5 and r["meet"] == 0], "share_of_one_core", "CPU, chirp split into phase + tables · no meetings", A, "-", "o")
line([r for r in cpu if r["fast"] == 5 and r["meet"] == 2], "share_of_one_core", "CPU, split chirp · meetings on a 5 cm grid", A, "--", "s")
line([dict(n=r["n"], v=r["share_of_realtime"]) for r in gpu if r["collide"] == 0], "v", "GPU page · no meetings", B, "-", "^")
line([dict(n=r["n"], v=r["share_of_realtime"]) for r in gpu if r["collide"] == 1], "v", "GPU page · meetings, all pairs", B, "--", "^")
ax.axhline(1.0, color=FG, lw=0.8); ax.text(70, 1.06, "all of real time", color=FG, fontsize=9)
ax.axhspan(0, 0.25, color=C, alpha=0.12); ax.text(70, 0.17, "what a plugin can fairly take", color=C, fontsize=9)
ax.set_xscale("log", base=2); ax.set_yscale("log"); ax.set_xlim(64, 40000); ax.set_ylim(0.05, 20)
ax.set_xlabel("grains in the air at once (heavy rain: every slot flying)"); ax.set_ylabel("share of real time (CPU: of one M1 Max core)")
ax.set_title("Where the ice instrument fits: one CPU core, or the GPU", loc="left", color=FG, fontsize=13, pad=12)
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
fig.text(0.01, 0.01, "CPU probe 2026-11-30, taken with the Mac at load 7–8 (other stewards running), so the CPU numbers run high.\nGPU from the 2026-11-11 past-1024 report (Apple M1 Max, WebGPU).", color=DIM, fontsize=7.5)
ax.set_xticks([128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768]); ax.set_xticklabels(["128", "256", "512", "1k", "2k", "4k", "8k", "16k", "32k"])
fig.tight_layout(rect=(0, 0.06, 1, 1)); fig.savefig(f"{here}/where-it-fits.png", dpi=150, facecolor=BG)
