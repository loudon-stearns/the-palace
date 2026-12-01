"""The browser walk, drawn: level against the line, before and after. Run with ~/.venvs/palace-vital/bin/python3"""
import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from pathlib import Path
H = Path(__file__).parent; W = json.load(open(H / "walk-browser.json"))
fig, ax = plt.subplots(figsize=(10, 3.6), dpi=150); fig.patch.set_facecolor("#14161b"); ax.set_facecolor("#14161b")
for k, col, lab in (("trace_before", "#e9b45a", "before: saw rising, no gain"), ("trace_after", "#5e96e6", "now: saw falling, Gram gain")):
    t = [p["t"] for p in W[k][1:]]; d = [p["below_line_db"] for p in W[k][1:]]; ax.plot(t, d, color=col, lw=2, label=lab)
ax.axhline(0, color="#888", lw=0.8, ls="--")
for i, name in enumerate(["sine", "saw", "bell", "square", "sine", "the middle", "bell"]):
    x = {5: 9, 6: 10}.get(i, i * 2); ax.axvline(x, color="#333", lw=0.6) if name != "the middle" else None; ax.text(x, 1.0, name, color="#bbb", ha="right" if i == 6 else "center", fontsize=8)
ax.set_ylim(-11, 1.8); ax.set_xlim(0, 10); ax.set_xlabel("seconds along the walk", color="#bbb"); ax.set_ylabel("dB against the line", color="#bbb")
ax.tick_params(colors="#999"); [s.set_color("#444") for s in ax.spines.values()]
ax.legend(loc="lower right", facecolor="#1c1f26", edgecolor="#333", labelcolor="#ddd", fontsize=8)
ax.set_title("Murmuration in the browser: one voice walking the field (power, not loudness as the ear weighs it)", color="#ddd", fontsize=9)
fig.tight_layout(); fig.savefig(H / "walk-browser-plate.png", facecolor=fig.get_facecolor()); print("ok")
