"""Build one creative: background -> pouch (scaled, lit, shadowed) -> headline, sub, chips, CTA, footer.
Returns the image plus the measurements the scorer needs."""
import numpy as np
from PIL import Image, ImageDraw
from . import typo, compose, backgrounds as bgs
from .config import FORMATS, PRODUCTS, load_json
from .layouts import spec, STORY_TOP, STORY_BOTTOM
from .score import delta_e


def _alpha_overlap(img_alpha_box, alpha, boxes):
    """Share of the text area covered by opaque pouch pixels."""
    px0, py0, px1, py1 = img_alpha_box
    tot, cov = 0, 0
    for (x0, y0, x1, y1) in boxes:
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        tot += max(0, x1 - x0) * max(0, y1 - y0)
        ix0, iy0, ix1, iy1 = max(x0, px0), max(y0, py0), min(x1, px1), min(y1, py1)
        if ix1 > ix0 and iy1 > iy0:
            cov += (alpha[iy0 - py0:iy1 - py0, ix0 - px0:ix1 - px0] > 128).sum()
    return cov / tot if tot else 0.0


def build(bgmeta, sku, layout, fmt, copy, seed=0):
    W, H = FORMATS[fmt]
    prod = PRODUCTS()[sku]
    pal = {k: tuple(v) for k, v in prod['palette'].items()}
    L = spec(layout, fmt)
    bg, info = bgs.fit(bgmeta, W, H)
    an = bgs.analyse(bg, info, bgmeta)
    img = bg.convert('RGBA')
    m = {'fmt': fmt, 'layout': layout, 'sku': sku, 'headline': copy['headline'], 'upscale': round(info['scale'], 3),
         'dom_hue': an['dom_hue'], 'sat_mean': an['sat_mean'], 'lum_mean': an['lum_mean'], 'hue_family': prod['hue_family'],
         'allow_no_surface': bool(bgmeta.get('allow_no_surface')), 'sku_excluded': bool(bgmeta.get('skus')) and sku not in bgmeta['skus'], 'light': an['light']}

    # solid flavour band (band_top layout)
    if L.get('band'):
        band = Image.new('RGBA', (W, L['band']), pal['field'] + (255,))
        img.alpha_composite(band)
        an = bgs.analyse(img.convert('RGB'), info, bgmeta)

    # ---- pouch placement
    cx, base_y, frac = L['pouch']
    if bgmeta.get('scene_lock') and an.get('anchor_x') is not None:
        cx = an['anchor_x'] * W
    ph = int(H * bgmeta.get('pouch_height', frac))
    m['surface'], m['surface_clamped'] = 'layout', False
    if an['surface_y'] is not None:
        sy = an['surface_y'] * H
        m['surface'] = 'sidecar' if 'surface_y' in bgmeta else 'detected'
        lo, hi = base_y - 0.10 * H, base_y + 0.02 * H
        if bgmeta.get('scene_lock'):
            base_y = sy
        elif lo <= sy <= hi:
            base_y = sy
        else:
            m['surface_clamped'] = m['surface'] == 'sidecar'
            base_y = float(np.clip(sy, lo, hi)) if m['surface'] == 'sidecar' else base_y
    cta_y, cta_size, foot_size = L['cta'], 40, 24
    if bgmeta.get('scene_lock') and base_y > cta_y - 14:
        cta_y, cta_size, foot_size = int(base_y + 12), 36, 22  # CTA drops onto the plinth front, as in the base ad
    base_y = min(base_y, cta_y - 12)
    head_box = L['head']
    if ph > base_y - head_box[1] - 40 and not bgmeta.get('scene_lock'):  # never let the pouch reach the top of the headline area
        ph = int(base_y - head_box[1] - 40)
    pre = img.convert('RGB')
    img, pbox = compose.place(img, sku, cx, base_y, ph, an, seed)
    m['pouch_h_frac'] = round(ph / H, 3)
    p_alpha = np.asarray(compose.scaled_pouch(sku, ph).split()[3])

    # pouch vs background separation (rim colour vs the scene right around it)
    arr_pre = np.asarray(pre).astype(np.float32)
    x0, y0, x1, y1 = [int(v) for v in pbox]
    pr = np.asarray(img.convert('RGB')).astype(np.float32)[max(0, y0):y1, max(0, x0):x1]
    a = p_alpha[: pr.shape[0], : pr.shape[1]] > 128
    rim_in = pr[a].mean(0) if a.any() else np.zeros(3)
    pad = 26
    ring = arr_pre[max(0, y0 - pad):min(H, y1), max(0, x0 - pad):min(W, x1 + pad)]
    m['pouch_de'] = round(delta_e(rim_in, ring.reshape(-1, 3).mean(0)), 1)

    # ---- headline
    d = ImageDraw.Draw(img)
    lines = copy['headline'].split('|')
    if L.get('single_line'):
        lines = [' '.join(lines)]
    ptop = pbox[1] + int(ph * 0.01)
    if pbox[0] < head_box[2] and pbox[2] > head_box[0]:
        head_box = (head_box[0], head_box[1], head_box[2], min(head_box[3], ptop - 24))
    f, size, placed = typo.layout_headline(d, lines, head_box, L['max'], L['align'])
    text_boxes = [(x, y + size * 0.12, x + w, y + size * 0.98) for (_, x, y, w) in placed]
    hb = (min(b[0] for b in text_boxes) - 10, text_boxes[0][1] - 6, max(b[2] for b in text_boxes) + 10, text_boxes[-1][3] + 6)
    m['head_busy'] = round(float(bgs.region_stats(bgs.analyse(img.convert('RGB'), info, bgmeta), hb)['busy']), 2)
    cand = [pal['headline'], typo.CREAM] if not L.get('band') else [typo.CREAM, pal['headline']]
    crs = [typo.worst_contrast(img, hb, c) for c in cand]
    col = cand[int(np.argmax(crs))]; cr = max(crs)
    m['head_scrim'] = False
    if cr < 4.0:
        light_text = typo.rel_lum(col) > 0.5
        typo.scrim(img, (hb[0] - 40, hb[1] - 30, hb[2] + 40, hb[3] + 40), (12, 20, 14) if light_text else (250, 246, 236), 0.6)
        cr = typo.worst_contrast(img, hb, col); m['head_scrim'] = True
    m['head_contrast'] = round(cr, 2)
    d = ImageDraw.Draw(img)
    for (l, x, y, w) in placed:
        d.text((x, y), l, font=f, fill=col)
    ul_col = pal['underline'] if not L.get('band') else typo.CREAM
    u = copy.get('underline')
    if u:
        for (l, x, y, w) in reversed(placed):
            i = l.rfind(u)
            if i >= 0:
                ux0 = x + d.textlength(l[:i], font=f); ux1 = ux0 + d.textlength(u.rstrip('.'), font=f)
                typo.underline(img, ux0 - 4, ux1 + 4, y + size * 1.02, size, ul_col)
                break
    if L.get('burst'):
        l, x, y, w = placed[0] if L['align'] == 'center' else max(placed, key=lambda p: p[3])
        if x + w + size * 0.75 < W - 20:
            typo.burst(img, x + w, y - size * 0.25, size, ul_col)
    y_after = text_boxes[-1][3] + size * 0.22 + (18 if u else 0)
    sub_box = None
    ss = max(34, int(size * 0.36))
    sub_fits = not (pbox[0] < head_box[2] and pbox[2] > head_box[0]) or y_after + ss * 1.3 < ptop - 12
    m['sub_dropped'] = bool(copy.get('sub')) and not sub_fits and not L.get('chips')
    if copy.get('sub') and not L.get('chips') and sub_fits:
        sf = typo.font('semi', ss)
        d = ImageDraw.Draw(img)
        sw = d.textlength(copy['sub'], font=sf)
        sx = head_box[0] if L['align'] == 'left' else (W - sw) / 2
        sub_box = (sx, y_after, sx + sw, y_after + ss * 1.2)
        if _alpha_overlap((x0, y0, x0 + p_alpha.shape[1], y0 + p_alpha.shape[0]), p_alpha, [sub_box]) > 0:
            sub_box = None; m['sub_dropped'] = True  # would touch the pouch: leave it out
    if sub_box:
        scol = col
        if typo.worst_contrast(img, sub_box, scol) < 3.0:
            scol = max([pal['headline'], typo.CREAM], key=lambda c: typo.worst_contrast(img, sub_box, c))
        d.text((sx, y_after), copy['sub'], font=sf, fill=scol)
        text_boxes.append(sub_box)

    # ---- chips (pointout)
    if L.get('chips'):
        chips = copy.get('chips') or []
        pw = x1 - x0
        spots = [('r', 0.38), ('l', 0.52), ('r', 0.68)]
        for (side, t), label in zip(spots, chips):
            yy = y0 + (y1 - y0) * t
            if side == 'l':
                bx = typo.chip(img, label, x0 + pw * 0.05, yy, pal['ink'], anchor='r')
                lx0, lx1 = bx[2], x0 + pw * 0.2
            else:
                bx = typo.chip(img, label, x1 - pw * 0.05, yy, pal['ink'], anchor='l')
                lx0, lx1 = bx[0], x1 - pw * 0.2
            ly = (bx[1] + bx[3]) / 2
            d = ImageDraw.Draw(img)
            d.line([lx0, ly, lx1, ly], fill=typo.CREAM + (255,), width=3)
            d.ellipse([lx1 - 7, ly - 7, lx1 + 7, ly + 7], fill=typo.CREAM + (255,), outline=pal['ink'] + (255,), width=2)
            text_boxes.append(bx)

    # ---- CTA + footer
    cbox = typo.cta_pill(img, copy['cta'], W / 2, cta_y, pal['cta'], size=cta_size)
    fstat = typo.footer(img, copy['footer'], cbox[3] + (24 if foot_size == 24 else 14), pal['ink'], size=foot_size)
    m['footer_contrast'] = fstat['contrast']; m['footer_scrim'] = fstat['scrim']
    m['overlap_text'] = round(_alpha_overlap((x0, y0, x0 + p_alpha.shape[1], y0 + p_alpha.shape[0]), p_alpha, text_boxes[:len(placed)] + ([sub_box] if sub_box else [])), 4)
    m['overlap_cta'] = round(_alpha_overlap((x0, y0, x0 + p_alpha.shape[1], y0 + p_alpha.shape[0]), p_alpha, [cbox]), 4)
    if fmt == 'story':
        top = min(b[1] for b in text_boxes)
        m['safe_zone_breach'] = top < STORY_TOP or fstat['box'][3] > STORY_BOTTOM
    m['pouch_box'] = [int(v) for v in pbox]
    return img.convert('RGB'), m
