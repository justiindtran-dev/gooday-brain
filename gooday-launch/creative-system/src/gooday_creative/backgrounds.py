"""Background library: reads input/backgrounds/, fits each image to a format and measures what the
compositor and scorer need (colour, light side, calm areas, surface line)."""
import json, os, re
import numpy as np
from PIL import Image, ImageFilter
from .config import path

EXT = ('.png', '.jpg', '.jpeg', '.webp')
TAGS = {'grape': 'grape_fibre', 'peach': 'peach_collagen', 'collagen': 'peach_collagen',
        'magnesium': 'magnesium', 'mg': 'magnesium', 'any': None}


def list_backgrounds(folder=None):
    folder = folder or path('input', 'backgrounds')
    out = []
    for f in sorted(os.listdir(folder)):
        if not f.lower().endswith(EXT) or f.startswith('.'):
            continue
        p = os.path.join(folder, f)
        side = os.path.splitext(p)[0] + '.json'
        meta = json.load(open(side, encoding='utf-8')) if os.path.exists(side) else {}
        tag = f.split('__')[0].lower() if '__' in f else 'any'
        if 'skus' not in meta and tag in TAGS and TAGS[tag]:
            meta['skus'] = [TAGS[tag]]
        meta['file'] = p
        meta['slug'] = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(f)[0].lower()).strip('-')[:40]
        out.append(meta)
    return out


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def fit(meta, W, H):
    """Cover-crop to W x H. Returns (PIL RGB image, info dict). Keeps the surface line low in frame."""
    im = Image.open(meta['file']).convert('RGB')
    w, h = im.size
    s = max(W / w, H / h)
    nw, nh = round(w * s), round(h * s)
    big = im.resize((nw, nh), Image.LANCZOS)
    if s > 1.02:  # restore crispness after upscaling
        big = big.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    ax = meta.get('anchor_x', 0.5)
    x0 = int(np.clip(ax * nw - W / 2, 0, nw - W))
    sy = meta.get('surface_y')
    if sy is not None:
        y0 = int(np.clip(sy * nh - 0.80 * H, 0, nh - H))
    else:
        y0 = int((nh - H) * 0.6)
    out = big.crop((x0, y0, x0 + W, y0 + H))
    info = {'scale': s, 'src_size': (w, h), 'crop': (x0, y0)}
    if sy is not None:
        info['surface_y'] = (sy * nh - y0) / H
    if 'anchor_x' in meta:
        info['anchor_x'] = (ax * nw - x0) / W
    return out, info


def analyse(img, info, meta):
    a = np.asarray(img).astype(np.float32)
    H, W = a.shape[:2]
    L = lum(a)
    gy, gx = np.gradient(L)
    edges = np.hypot(gx, gy)
    mx, mn = a.max(2), a.min(2)
    sat = (mx - mn) / (mx + 1e-3)
    # dominant hue weighted by saturation
    r, g, b = [a[..., i] / 255 for i in range(3)]
    hue = (np.degrees(np.arctan2(np.sqrt(3) * (g - b), 2 * r - g - b)) + 360) % 360
    wts = sat * (mx > 40)
    if wts.sum() > 1:
        hx = (np.cos(np.radians(hue)) * wts).sum(); hy = (np.sin(np.radians(hue)) * wts).sum()
        dom_hue = float((np.degrees(np.arctan2(hy, hx)) + 360) % 360)
    else:
        dom_hue = 0.0
    up = L[: H // 2]
    lt, rt = up[:, : W // 3].mean(), up[:, -W // 3:].mean()
    light = meta.get('light') or ('left' if lt > rt * 1.04 else 'right' if rt > lt * 1.04 else 'top')
    # surface line: strongest horizontal edge row band in 50..92% height (wall/table meet or table edge)
    surface = info.get('surface_y')
    if surface is None:
        rows = np.abs(gy).mean(1)
        k = np.convolve(rows, np.ones(9) / 9, 'same')
        lo, hi = int(H * 0.5), int(H * 0.92)
        yb = lo + int(np.argmax(k[lo:hi]))
        strength = k[yb] / (k[lo:hi].mean() + 1e-3)
        surface = min(0.9, yb / H + 0.06) if strength > 1.8 else None
    noise = float(np.std(L - np.asarray(Image.fromarray(L.astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)))
    return {
        'W': W, 'H': H, 'mean_rgb': a.reshape(-1, 3).mean(0).tolist(), 'lum_mean': float(L.mean() / 255),
        'sat_mean': float(sat.mean()), 'dom_hue': dom_hue, 'light': light, 'surface_y': surface,
        'noise': noise, 'upscale': info['scale'], 'arr': a, 'L': L, 'edges': edges, 'sat': sat,
        'anchor_x': info.get('anchor_x'),
    }


def region_stats(an, box):
    x0, y0, x1, y1 = [int(v) for v in box]
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(an['W'], x1), min(an['H'], y1)
    if x1 <= x0 or y1 <= y0:
        return {'lum': 0.5, 'busy': 0.0, 'rgb': [128, 128, 128]}
    reg = an['arr'][y0:y1, x0:x1]
    return {'lum': float(an['L'][y0:y1, x0:x1].mean() / 255),
            'lum_p': (float(np.percentile(an['L'][y0:y1, x0:x1], 10) / 255), float(np.percentile(an['L'][y0:y1, x0:x1], 90) / 255)),
            'busy': float(an['edges'][y0:y1, x0:x1].mean()),
            'rgb': reg.reshape(-1, 3).mean(0).tolist()}
