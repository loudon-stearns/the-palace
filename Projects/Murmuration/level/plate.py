import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, gram as g
BG, FG, GR = "#0b0d12", "#c8ffe1", "#2a3a30"
grid = np.linspace(0, 1, 81)
def dmap(C):
    G = C @ C.T / g.L; P = np.diag(G)
    return np.array([[10*np.log10((w @ G @ w)/(w @ P)) for w in [g.w(u, v) for u in grid]] for v in grid])
flip = np.array([1,-1,1,1])[:,None]
W = json.load(open("walk.json"))
fig = plt.figure(figsize=(13, 7.2)); fig.patch.set_facecolor(BG)
axs = [fig.add_axes([0.05, 0.42, 0.27, 0.48]), fig.add_axes([0.37, 0.42, 0.27, 0.48]), fig.add_axes([0.05, 0.08, 0.9, 0.25])]
cax = fig.add_axes([0.67, 0.42, 0.012, 0.48])
for a, C, title in [(axs[0], g.C, "now: the plain blend"), (axs[1], g.C*flip, "the saw turned over")]:
    im = a.imshow(dmap(C), origin="upper", extent=[0,1,1,0], vmin=-12, vmax=0, cmap="magma")
    a.set_title(title + " · level below the line, dB", color=FG, fontsize=10)
    for (x, y, n) in [(0,0,"sine"),(1,0,"saw"),(0,1,"square"),(1,1,"bell")]:
        a.text(x, y, n, color="#0b0d12", bbox=dict(facecolor=FG, edgecolor="none", pad=1.5), ha="left" if x==0 else "right", va="top" if y==0 else "bottom", fontsize=9)
    a.set_xlabel("u", color=FG); a.set_ylabel("v", color=FG)
cb = fig.colorbar(im, cax=cax); cb.ax.tick_params(colors=FG)
t = np.arange(len(W["now"]["power_db_50ms"])) * 0.05
col = {"now": "#e86284", "gram": "#ffb347", "flip+gram": "#7cffb2"}
lab = {"now": "now", "gram": "with the Gram gain", "flip+gram": "saw turned over + the Gram gain"}
for k in col: axs[2].plot(t, W[k]["power_db_50ms"], color=col[k], lw=1.4 if k=="flip+gram" else 1, label=lab[k])
for i, n in enumerate(W["route"]): axs[2].text(i*4+2, 0.6, n, color=FG, ha="center", fontsize=8); axs[2].axvline(i*4, color=GR, lw=0.6)
axs[2].set_ylim(-15, 2); axs[2].set_xlim(0, 20); axs[2].set_ylabel("power, dB", color=FG); axs[2].set_xlabel("s · one voice at 110 Hz walking the field (level_walk.wav)", color=FG)
axs[2].legend(loc="lower right", facecolor=BG, labelcolor=FG, fontsize=8, ncol=3)
fig.text(0.73, 0.85, "What the map shows", color=FG, fontsize=11, weight="bold")
fig.text(0.73, 0.62, "The saw corner starts low and rises (2p − 1),\nso its fundamental is upside down\nagainst the sine, square and bell.\nHalfway to it, the fundamentals cancel:\n−9.3 dB at sine→saw, −11 dB at worst,\nand past u ≈ 0.7 the second harmonic\noutweighs the first.\n\nThe Gram gain lifts the level back\n(up to 3.6×, peaks to 1.75).\nTurning the saw over removes the\ncancellation itself: worst −1 dB\nbefore any gain, peaks 1.1.", color=FG, fontsize=9, va="center")
for a in axs: a.set_facecolor(BG); a.tick_params(colors=FG); [s.set_color(GR) for s in a.spines.values()]
fig.suptitle("Murmuration · level across the four corners (power, not loudness as the ear weighs it)", color=FG)
fig.savefig("level-plate.png", dpi=110, facecolor=BG)
