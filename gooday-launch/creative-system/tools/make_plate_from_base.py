"""One-off: turn Justin's 29 Nov base photo into a reusable background plate (pouch, headline and CTA removed).
Needs opencv-python-headless + scipy. Output: input/backgrounds/grape__base-scene-plinth.png + sidecar."""
import os, json, cv2, numpy as np
from scipy import ndimage as ndi
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'assets', 'source', 'green-grape-tear-top-base.png')
im = cv2.imread(SRC); H, W = im.shape[:2]
f = im.astype(np.float32); B, G, R = f[..., 0], f[..., 1], f[..., 2]
# 1) headline + subline (dark green text on the backdrop)
mask = np.zeros((H, W), np.uint8)
Gc = cv2.GaussianBlur(ndi.grey_closing(G, size=(45, 45)), (0, 0), 6)
band = np.zeros((H, W), bool); band[115:340, 90:1050] = True
mask[ndi.binary_dilation(band & (G < Gc - 18) & (B > 0.55 * R), iterations=4)] = 255
# 2) pouch (grabCut silhouette, dilated to take its contact shadow) and the CTA pill
m = np.zeros((H, W), np.uint8); bg_ = np.zeros((1, 65)); fg_ = np.zeros((1, 65))
cv2.grabCut(im, m, (292, 355, 530, 875), bg_, fg_, 6, cv2.GC_INIT_WITH_RECT)
pouch = ((m == 1) | (m == 3)).astype(np.uint8)
pouch = cv2.dilate(pouch, np.ones((17, 17), np.uint8)); pouch[1205:1240, 300:830] = 1
mask[pouch > 0] = 255
mask[1255:1352, 362:762] = 255
out = cv2.inpaint(im, mask, 25, cv2.INPAINT_TELEA).astype(np.float32)
# backdrop is out of focus: blur the filled area above the plinth so it reads as bokeh
mk = (mask > 0).astype(np.float32); mk[1150:] = 0
soft = cv2.GaussianBlur(mk, (0, 0), 12)[..., None]
out = out * (1 - soft) + cv2.GaussianBlur(out, (0, 0), 22) * soft
# plinth top + front: copy real stone texture from the right and blend it in
o8 = np.clip(out, 0, 255).astype(np.uint8)
for (y0, y1) in [(1150, 1250), (1250, H)]:
    patch = o8.copy(); x0, x1 = 300, 830
    patch[y0:y1, x0:x1] = o8[y0:y1, x0 - 290:x1 - 290] if y0 == 1150 else o8[y0:y1, x0 + 250:x1 + 250 if x1 + 250 <= W else W][:, :x1 - x0]
    pm = np.zeros((H, W), np.uint8); pm[y0 + 2:y1 - 2, x0 + 2:x1 - 2] = 255
    o8 = cv2.seamlessClone(patch, o8, pm, ((x0 + x1) // 2, (y0 + y1) // 2), cv2.NORMAL_CLONE)
out = o8.astype(np.float32) + np.random.default_rng(1).normal(0, 2.0, (H, W, 1)) * (mask[..., None] > 0)
dst = os.path.join(ROOT, 'input', 'backgrounds', 'grape__base-scene-plinth.png')
cv2.imwrite(dst, np.clip(out, 0, 255).astype(np.uint8))
json.dump({'skus': ['grape_fibre'], 'surface_y': 1223 / H, 'anchor_x': 557 / W, 'light': 'left', 'scene_lock': True,
           'pouch_height': 0.617, 'formats': ['feed'], 'layouts': ['hero_center', 'minimal', 'pointout'],
           'note': 'Pouch must sit exactly where the original stood (it covers the removed area).',
           'source': "Justin's 29 Nov AD POUCH BASE scene (own image), pouch and text removed"},
          open(dst[:-4] + '.json', 'w'), indent=1)
print(dst)
