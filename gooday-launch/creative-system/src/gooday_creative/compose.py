"""Product compositing: scale the master pouch, match it to the scene's light and colour, and ground it
with contact, ambient-occlusion and cast shadows. Pillow + numpy only."""
import numpy as np
from PIL import Image, ImageFilter
from .config import path, PRODUCTS

_cache = {}


def master(sku):
    if sku not in _cache:
        _cache[sku] = Image.open(path(PRODUCTS()[sku]['master'])).convert('RGBA')
    return _cache[sku]


def _blur(a, r):
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)) if a.dtype != np.uint8 else Image.fromarray(a)
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)


def scaled_pouch(sku, height, tilt=0.0):
    m = master(sku)
    w = round(m.width * height / m.height)
    p = m.resize((w, height), Image.LANCZOS)
    if height > m.height:  # upscaled: keep the print crisp
        p = p.filter(ImageFilter.UnsharpMask(radius=1.2, percent=50, threshold=1))
    if tilt:
        p = p.rotate(tilt, resample=Image.BICUBIC, expand=True)
    return p


def colour_match(p, bg_arr, box, light, strength=1.0):
    """Nudge the pouch toward the scene: white balance, exposure, side light, light wrap, grain.
    Kept gentle so the pack design and brand colours stay true."""
    a = np.asarray(p).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:4] / 255
    x0, y0, x1, y1 = box
    H, W = bg_arr.shape[:2]
    pad = int((x1 - x0) * 0.6)
    ring = bg_arr[max(0, y0 - pad):min(H, y1 + pad), max(0, x0 - pad):min(W, x1 + pad)]
    amb = ring.reshape(-1, 3).mean(0)
    amb_n = amb / (amb.mean() + 1e-3)
    # white balance: 10% toward the ambient tint
    rgb = rgb * (1 + 0.16 * strength * (amb_n - 1))[None, None]
    # exposure: dark scenes pull the pack down a little, bright ones leave it
    scene_l = float((amb * [0.299, 0.587, 0.114]).sum() / 255)
    expo = np.clip(0.80 + 0.32 * scene_l, 0.84, 1.03)
    rgb = rgb * (1 + (expo - 1) * strength)
    # side light: soft horizontal gradient (+/-6%)
    h, w = rgb.shape[:2]
    gx = np.linspace(-1, 1, w)[None, :, None]
    sign = {'left': -1, 'right': 1}.get(light, 0)
    rgb = rgb * (1 + 0.06 * strength * sign * gx)
    rgb = rgb * (1 - 0.05 * strength * np.linspace(0, 1, h)[:, None, None] ** 2)  # slight fall-off to the base
    # light wrap: blurred background bleeds into the rim
    bgc = bg_arr[y0:y0 + h, x0:x0 + w]
    if bgc.shape[:2] == (h, w):
        alpha = al[..., 0]
        inner = _blur(alpha * 255, 3) / 255
        rim = np.clip(alpha - inner, 0, 1)[..., None] * 2.2
        rgb = rgb * (1 - 0.35 * rim) + _blur(bgc, 6) * (0.35 * rim)
    out = np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def add_grain(p, sigma, seed=0):
    if sigma < 0.6:
        return p
    a = np.asarray(p).astype(np.float32)
    n = np.random.default_rng(seed).normal(0, min(sigma, 4.0), a.shape[:2])[..., None]
    a[..., :3] = np.clip(a[..., :3] + n, 0, 255)
    return Image.fromarray(a.astype(np.uint8), 'RGBA')


def shadow_layers(size, pbox, palpha, light, darkness=0.55, cast=True):
    """Return a float32 HxW 'shadow strength' map (0..1) to multiply into the background."""
    W, H = size
    x0, y0, x1, y1 = pbox
    pw, ph = x1 - x0, y1 - y0
    S = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rows = np.where((palpha > 128).any(1))[0]
    fy = y0 + (rows[-1] if len(rows) else ph) - 1  # real bottom of the seal (master has a few px padding)
    cols = np.where((palpha > 128).any(0))[0]
    cx = x0 + (cols[0] + cols[-1]) / 2 if len(cols) else (x0 + x1) / 2
    pw = (cols[-1] - cols[0]) if len(cols) else pw
    # 1) contact shadow: tight, dark, right under the seal
    e = ((xx - cx) / (pw * 0.50)) ** 2 + ((yy - fy - 1) / (ph * 0.014)) ** 2
    S = np.maximum(S, np.clip(1 - e, 0, 1) ** 0.5 * 0.95)
    # 2) ambient occlusion: wide soft pool
    e2 = ((xx - cx) / (pw * 0.72)) ** 2 + ((yy - fy) / (ph * 0.05)) ** 2
    S = np.maximum(S, np.clip(1 - e2, 0, 1) ** 1.4 * 0.55)
    S = _blur(S * 255, max(1.5, ph * 0.004)) / 255
    if cast:
        # 3) cast shadow: the pouch silhouette laid on the floor away from the light
        sil = Image.fromarray(palpha).transpose(Image.FLIP_TOP_BOTTOM)
        sh_h = max(4, int(ph * 0.30))
        fw = x1 - x0
        sil = sil.resize((fw, sh_h), Image.BILINEAR)
        shear = {'left': 0.9, 'right': -0.9}.get(light, 0.0)  # light on the left -> shadow falls right
        extra = int(abs(shear) * sh_h)
        c_off = -extra if shear < 0 else 0
        sil = sil.transform((fw + extra, sh_h), Image.AFFINE, (1, -shear, c_off, 0, 1, 0), Image.BILINEAR)
        canvas = Image.new('L', (W, H), 0)
        canvas.paste(sil, (int(x0 - extra if shear < 0 else x0), int(fy - 2)))
        c = np.asarray(canvas).astype(np.float32) / 255
        # blur grows with distance from the contact line
        near, far = _blur(c * 255, ph * 0.008) / 255, _blur(c * 255, ph * 0.03) / 255
        t = np.clip((yy - fy) / (sh_h + 1), 0, 1)
        cs = (near * (1 - t) + far * t) * (1 - t * 0.75) * 0.5
        S = np.maximum(S, cs)
    return np.clip(S * darkness / 0.55, 0, 0.92)


def place(bg, sku, cx, base_y, height, an, seed=0, tilt=0.0):
    """Composite the SKU's pouch so its base sits at base_y, centred on cx. Returns (image, pouch_box)."""
    W, H = bg.size
    p = scaled_pouch(sku, int(height), tilt)
    x0 = int(cx - p.width / 2); y0 = int(base_y - p.height)
    box = (x0, y0, x0 + p.width, y0 + p.height)
    arr = an['arr']
    p = colour_match(p, arr, box, an['light'])
    p = add_grain(p, min(1.8, an['noise'] * 0.5), seed)
    # shadow tone: darkened scene colour (not grey), strength from scene contrast
    contrast = float(np.std(an['L']) / 255)
    darkness = float(np.clip(0.42 + contrast * 0.9, 0.42, 0.7))
    S = shadow_layers((W, H), box, np.asarray(p.split()[3]), an['light'], darkness, cast=an.get('surface_y') is not None)
    base = np.asarray(bg.convert('RGB')).astype(np.float32)
    tone = np.array(an['mean_rgb'], np.float32) * 0.28
    out = base * (1 - S[..., None]) + tone[None, None] * S[..., None]
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA')
    img.paste(p, (x0, y0), p)
    return img, box
