"""Automatic creative scoring (0-100) and hard rejections. Thresholds live here so they are easy to tune."""
import numpy as np

APPROVE_AT = 80

WEIGHTS = {'headline_contrast': 14, 'text_calm': 10, 'pouch_separation': 14, 'colour_harmony': 16,
           'product_size': 10, 'resolution': 10, 'surface_fit': 12, 'copy_length': 6, 'scene_light': 3, 'no_scrim': 5}


def _rgb2lab(rgb):
    c = np.asarray(rgb, np.float64) / 255
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def delta_e(a, b):
    return float(np.linalg.norm(_rgb2lab(a) - _rgb2lab(b)))


def hue_fit(dom_hue, sat_mean, fam):
    if sat_mean < 0.14:
        return 1.0, 'neutral background'
    lo, hi = fam
    inside = lo <= dom_hue <= hi if lo <= hi else (dom_hue >= lo or dom_hue <= hi)
    if inside:
        return 1.0, 'background matches the flavour colour'
    dist = min(abs(dom_hue - lo), abs(dom_hue - hi), 360 - abs(dom_hue - lo), 360 - abs(dom_hue - hi))
    if dist <= 40:
        return 0.75, 'background close to the flavour colour'
    return 0.3, f'background hue {dom_hue:.0f} clashes with the flavour ({lo}-{hi})'


def score(m):
    """m: measurements from render.build(). Returns (score, parts, hard_fails, notes)."""
    parts, hard, notes = {}, [], []
    hc = m['head_contrast']
    parts['headline_contrast'] = np.clip((hc - 3.0) / 4.0, 0, 1)
    if hc < 3.0:
        hard.append(f'headline contrast {hc:.1f}:1 (< 3:1)')
    parts['text_calm'] = float(np.clip(1 - (m['head_busy'] - 4) / 14, 0, 1))
    de = m['pouch_de']
    parts['pouch_separation'] = float(np.clip((de - 10) / 25, 0, 1))
    if de < 10:
        hard.append(f'pouch blends into background (dE {de:.0f})')
    parts['colour_harmony'], why = hue_fit(m['dom_hue'], m['sat_mean'], m['hue_family'])
    notes.append(why)
    if m.get('sku_excluded'):
        hard.append('background is tagged for a different product')
    lo, hi = (0.40, 0.58) if m['fmt'] == 'feed' else (0.34, 0.47)
    r = m['pouch_h_frac']
    parts['product_size'] = 1.0 if lo <= r <= hi else float(np.clip(1 - min(abs(r - lo), abs(r - hi)) / 0.12, 0, 1))
    up = m['upscale']
    parts['resolution'] = 1.0 if up <= 1.08 else 0.85 if up <= 1.35 else 0.5 if up <= 1.8 else 0.0
    if up > 1.8:
        hard.append(f'background too small (upscaled {up:.2f}x)')
    parts['surface_fit'] = 1.0 if m['surface'] == 'sidecar' else 0.85 if m['surface'] == 'detected' else 0.3
    if m['surface'] == 'layout' and not m.get('allow_no_surface'):
        hard.append('no surface for the pouch to stand on (add surface_y in a sidecar, or allow_no_surface)')
    if m['surface_clamped']:
        parts['surface_fit'] *= 0.5; notes.append('surface line sits outside the layout, pouch moved')
    words = len(m['headline'].replace('|', ' ').split())
    parts['copy_length'] = 1.0 if words <= 6 else 0.6 if words <= 8 else 0.2
    parts['scene_light'] = 1.0 if 0.18 <= m['lum_mean'] <= 0.9 else 0.4
    parts['no_scrim'] = 0.0 if m['head_scrim'] else 1.0
    if m['overlap_text'] > 0.003:
        hard.append('pouch covers the headline')
    if m['overlap_cta'] > 0.0:
        hard.append('pouch covers the CTA')
    if m['footer_contrast'] < 4.5:
        hard.append(f"footer contrast {m['footer_contrast']:.1f}:1 (< 4.5:1)")
    if m.get('safe_zone_breach'):
        hard.append('text outside the story safe zone')
    total = sum(WEIGHTS[k] * float(v) for k, v in parts.items())
    return round(total, 1), {k: round(float(v), 2) for k, v in parts.items()}, hard, notes
