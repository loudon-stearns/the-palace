# diff.py — which pixels are the current waveform line? The on/off difference of v2/on.png and v2/off.png
# (same camera, same Position, only VIZ.cursorLine.visible changed), and how those pixels compare with
# the ridges around them.
#   python3 diff.py   → v2/mask.png, v2/diff.json
# Rules, set before looking at the numbers:
#   - a pixel is the line's if any channel differs between on and off by more than DIFF (8 of 255);
#   - a pixel is "ridge" (in the off image, outside the mask) if its green exceeds the background's
#     green by more than RIDGE (40); the background is the median of the off image's outer 20-px border;
#   - "near" means within 40 device px of a line pixel (a dilation), where the eye must tell them apart.
import json, numpy as np
from PIL import Image, ImageFilter
DIFF, RIDGE, NEAR = 8, 40, 40
on = np.asarray(Image.open('v2/on.png').convert('RGB')).astype(int)
off = np.asarray(Image.open('v2/off.png').convert('RGB')).astype(int)
mask = (np.abs(on - off).max(axis=2) > DIFF)
border = np.concatenate([off[:20].reshape(-1, 3), off[-20:].reshape(-1, 3), off[:, :20].reshape(-1, 3), off[:, -20:].reshape(-1, 3)])
bg = np.median(border, axis=0)
ridge = (off[..., 1] - bg[1] > RIDGE) & ~mask
m_img = Image.fromarray((mask * 255).astype(np.uint8))
near = np.asarray(m_img.filter(ImageFilter.MaxFilter(2 * NEAR + 1))) > 0
ridge_near = ridge & near
g_line = on[..., 1][mask]
def stats(a): return {'pixels': int(a.size), 'mean_green': round(float(a.mean()), 1), 'p90_green': int(np.percentile(a, 90)), 'max_green': int(a.max())}
out = {'rules': {'diff_threshold': DIFF, 'ridge_threshold_over_bg_green': RIDGE, 'near_px': NEAR}, 'background_rgb': bg.tolist(),
       'image_px': list(on.shape[1::-1]),
       'line': stats(g_line), 'ridges_all': stats(off[..., 1][ridge]), 'ridges_near_line': stats(off[..., 1][ridge_near]),
       'line_pixels_brighter_than_p90_of_near_ridges': round(float((g_line > np.percentile(off[..., 1][ridge_near], 90)).mean()), 3)}
m_img.save('v2/mask.png')
json.dump(out, open('v2/diff.json', 'w'), indent=1); print(json.dumps(out, indent=1))

# The maker's tint, not the instrument's: the line's own pixels recoloured amber, with a 2-px amber halo
# blended at 45 % around them, on the "on" render. Everything outside the halo is the instrument's pixels.
TINT, HALO_PX, HALO_A = np.array([255, 180, 60]), 2, 0.45
halo = (np.asarray(m_img.filter(ImageFilter.MaxFilter(2 * HALO_PX + 1))) > 0) & ~mask
t = on.astype(float).copy()
t[halo] = (1 - HALO_A) * t[halo] + HALO_A * TINT
t[mask] = TINT
Image.fromarray(t.clip(0, 255).astype(np.uint8)).save('v2/tinted.png')
out['tint'] = {'by': "maker, not the instrument", 'rgb': TINT.tolist(), 'halo_px': HALO_PX, 'halo_alpha': HALO_A,
               'pixels_recoloured': int(mask.sum()), 'halo_pixels': int(halo.sum())}
json.dump(out, open('v2/diff.json', 'w'), indent=1)
