"""Murmuration's four corners: their Gram matrix, the dip it causes, and the gain that holds level.
Level here means power (mean square), not loudness as the ear weighs it."""
import json, math, numpy as np
L = 2048
def corners():
    p = np.arange(L) / L; t = p * 2 * np.pi
    TL = np.sin(t); TR = 2 * p - 1; BL = np.where(p < 0.5, 1.0, -1.0)
    BR = 0.6*np.sin(t) + 0.4*np.sin(2.76*t) + 0.28*np.sin(5.4*t) + 0.18*np.sin(8.93*t)
    BR = BR / np.abs(BR).max()
    return np.stack([TL, TR, BL, BR])
C = corners()
G = C @ C.T / L               # G[i][j] = mean of corner i times corner j
P = np.diag(G).copy()
def w(u, v): return np.array([(1-u)*(1-v), u*(1-v), (1-u)*v, u*v])
def dip_db(u, v):
    ww = w(u, v); return 10*math.log10((ww @ G @ ww) / (ww @ P))
def gain(u, v):
    ww = w(u, v); return math.sqrt((ww @ P) / (ww @ G @ ww))
if __name__ == "__main__":
    names = ["sine", "saw", "square", "bell"]
    edges = {"sine→saw (top)": (0.5, 0.0), "square→bell (bottom)": (0.5, 1.0),
             "sine→square (left)": (0.0, 0.5), "saw→bell (right)": (1.0, 0.5), "centre": (0.5, 0.5)}
    grid = np.linspace(0, 1, 41)
    D = np.array([[dip_db(u, v) for u in grid] for v in grid])
    worst = np.unravel_index(D.argmin(), D.shape)
    out = {"L": L, "corners": names, "power": P.round(6).tolist(), "gram": G.round(6).tolist(),
           "midpoints_db": {k: round(dip_db(*uv), 2) for k, uv in edges.items()},
           "worst_db": round(float(D.min()), 2), "worst_at": {"u": float(grid[worst[1]]), "v": float(grid[worst[0]])},
           "gain_range": [round(min(gain(u, v) for u in grid for v in grid), 4), round(max(gain(u, v) for u in grid for v in grid), 4)]}
    print(json.dumps(out, indent=1)); json.dump(out, open("gram.json", "w"), indent=1)
    np.save("dipmap.npy", D)
