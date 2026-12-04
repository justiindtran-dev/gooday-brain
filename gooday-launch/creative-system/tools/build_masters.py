"""Build the transparent master pouches (run once, or after a pack text change in config/products.json).

    python tools/build_masters.py            # cut grape master from Justin's base photo + derive peach + magnesium
    python tools/build_masters.py --variants # only re-derive peach + magnesium from the existing grape master

Needs opencv-python-headless + scipy (build time only; the daily generator needs only Pillow + numpy).

Grape fibre = Justin's 29 Nov AD POUCH BASE, cut out pixel for pixel (no redraw).
Peach collagen and magnesium = the same pixels, same silhouette, same layout and hierarchy, with the film recoloured,
the pack text re-set in Fredoka (the pack font) and the fruit swapped. So all three always match in shape.
"""
import json, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = lambda *p: os.path.join(ROOT, *p)
BASE = A('assets', 'source', 'green-grape-tear-top-base.png')
FONTS = A('assets', 'fonts')

# Layout boxes measured on the grape master (524 x 865 px, origin = base photo (295, 359)).
BOX = {
    'pill': (85, 380, 452, 428), 'pill_text': (132, 392, 408, 420),
    'hero': (44, 460, 210, 636),
    'fruit': (258, 432, 506, 660),
    'flavour': (138, 698, 430, 780),
}
FILM_REF = np.array([88, 170, 110], np.float32)
CREAM_REF = np.array([240, 236, 212], np.float32)


# ---------------------------------------------------------------- grape master (cut)
def cut_grape():
    import cv2
    from scipy import ndimage as ndi
    im = cv2.imread(BASE); H, W = im.shape[:2]
    mask = np.zeros((H, W), np.uint8); bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65))
    cv2.grabCut(im, mask, (292, 355, 530, 875), bgd, fgd, 8, cv2.GC_INIT_WITH_RECT)
    cv2.rectangle(mask, (330, 640), (780, 1190), cv2.GC_FGD, -1)
    cv2.rectangle(mask, (430, 380), (650, 600), cv2.GC_FGD, -1)
    cv2.grabCut(im, mask, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    m = (mask == 1) | (mask == 3)
    a = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    # tear-tab notches: keep only the green span on each row (background shows through the notches)
    greenish = (G > R + 25) & (G > B + 15)
    for y in range(355, 560):
        xs = np.where(greenish[y] & m[y])[0]
        row = np.zeros(W, bool)
        if len(xs): row[xs.min():xs.max() + 1] = True
        m[y] &= row
    # bottom seal: the sharpest dark step per column is the contact line; it is straight, so fit a line
    L = a.mean(2)
    xs_s = np.arange(335, 790, 5)
    ys_s = np.array([1185 + int(np.argmin(np.diff(L[1185:1232, x]))) for x in xs_s], float)
    p = np.polyfit(xs_s, ys_s, 1)
    for _ in range(3):
        k = np.abs(ys_s - np.polyval(p, xs_s)) < 2.5; p = np.polyfit(xs_s[k], ys_s[k], 1)
    bottom = np.round(np.polyval(p, np.arange(W)) - 1).astype(int)
    m &= np.arange(H)[:, None] <= bottom[None, :]
    m = ndi.binary_opening(m, iterations=1)
    lab, n = ndi.label(m); m = lab == (1 + np.argmax(ndi.sum(m, lab, range(1, n + 1))))
    m = ndi.binary_fill_holes(m)
    mf = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 0.9)
    alpha = np.clip((mf - 0.5) * 2.2 + 0.5, 0, 1)
    inner = ndi.binary_erosion(m, iterations=3)
    idx = ndi.distance_transform_edt(~inner, return_distances=False, return_indices=True)
    rim = (alpha > 0) & ~inner
    a[rim] = 0.5 * a[rim] + 0.5 * a[idx[0][rim], idx[1][rim]]  # pull background tint out of the rim
    ys, xs = np.where(alpha > 0.01)
    x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
    out = np.dstack([a, alpha * 255]).clip(0, 255).astype(np.uint8)[y0:y1, x0:x1]
    Image.fromarray(out, 'RGBA').save(A('assets', 'masters', 'pouch_grape_fibre.png'))
    print('grape master', out.shape, 'origin', (x0, y0))


# ---------------------------------------------------------------- helpers
def lum(a): return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114

def boxmask(shape, b, pad=0):
    m = np.zeros(shape, bool); x0, y0, x1, y1 = b
    m[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] = True; return m

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)

def tracked(d, xy, text, f, fill, track=0, anchor_center=True):
    """Draw text with letter spacing; xy = (centre x, top y) if anchor_center."""
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = xy[0] - total / 2 if anchor_center else xy[0]
    for ch, w in zip(text, widths):
        d.text((x, xy[1]), ch, font=f, fill=fill); x += w + track
    return total

def fit_font(name, text, max_w, size, d, track=0):
    while size > 8:
        f = font(name, size)
        w = sum(d.textlength(c, font=f) for c in text) + track * (len(text) - 1)
        if w <= max_w: return f
        size -= 1
    return font(name, size)


# ---------------------------------------------------------------- variants
def derive(sku, cfg):
    import cv2
    from scipy import ndimage as ndi
    src = np.asarray(Image.open(A('assets', 'masters', 'pouch_grape_fibre.png')).convert('RGBA')).astype(np.float32)
    rgb, al = src[..., :3].copy(), src[..., 3]
    H, W = al.shape
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx, mn = rgb.max(2), rgb.min(2); sat = (mx - mn) / (mx + 1e-3); V = mx / 255
    inside = al > 8
    film_like = inside & (G > R + 18) & (B > R - 8) & (sat > 0.18)
    cream = inside & (sat < 0.2) & (V > 0.72)
    yy = np.arange(H)[:, None]
    # cream band = cream pixels connected to the bottom
    band = cream & (yy > 640)
    band = ndi.binary_closing(band, iterations=3) & inside
    pal = cfg['palette']; pack = cfg['pack']

    # 1) erase pack text + fruit (inpaint), keep wordmark, smile, pill shape, TEAR HERE
    erase = np.zeros((H, W), bool)
    pt = boxmask((H, W), BOX['pill_text'], 2)
    erase |= pt & (V < 0.62)
    hb = boxmask((H, W), BOX['hero'])
    erase |= hb & (V < 0.5)
    fb = boxmask((H, W), BOX['flavour'])
    erase |= fb & (sat > 0.25)
    keep_grapes = sku == 'magnesium'
    # band top edge per column (first cream row below the film); bridge across the fruit columns
    btop = np.full(W, H, int)
    for x in range(W):
        ys = np.where(cream[600:, x])[0]
        if len(ys): btop[x] = 600 + ys[0]
    fx0, fy0, fx1, fy1 = BOX['fruit']
    l, r = fx0 - 6, min(W - 1, fx1 + 2)
    btop[fx0 - 2:fx1 + 1] = np.round(np.interp(np.arange(fx0 - 2, fx1 + 1), [l, r], [btop[l], btop[r]])).astype(int)
    above_band = yy < (btop[None, :] - 2)
    fr = boxmask((H, W), BOX['fruit'])
    fruit_px = fr & inside & ~film_like & above_band
    fruit_px = ndi.binary_closing(fruit_px, iterations=2) & (yy < (btop[None, :] - 6))
    erase = ndi.binary_dilation(erase, iterations=3) & inside
    u8 = rgb.clip(0, 255).astype(np.uint8)
    filled = cv2.inpaint(u8, erase.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    sm = cv2.GaussianBlur(filled, (0, 0), 6)
    em = cv2.GaussianBlur(erase.astype(np.float32), (0, 0), 3)[..., None]
    filled = filled * (1 - em * 0.85) + sm * (em * 0.85)
    rng = np.random.default_rng(3)
    filled += rng.normal(0, 1.6, filled.shape[:2])[..., None] * em
    if not keep_grapes:
        # fruit area: rebuild the film row by row from clean film either side (keeps the band edge untouched)
        fe = ndi.binary_dilation(fruit_px, iterations=4) & above_band & inside & fr
        ref = cv2.GaussianBlur(filled, (0, 0), 2)
        for y in range(fy0 - 4, fy1 + 4):
            xs = np.where(fe[y])[0]
            if not len(xs): continue
            a0, b0 = xs.min() - 3, xs.max() + 3
            okr = b0 < W and inside[y, min(b0, W - 1)] and film_like[y, min(b0, W - 1)] and b0 < 505
            cl = ref[y, a0]; cr = ref[y, b0] if okr else cl
            t = np.linspace(0, 1, b0 - a0 + 1)[:, None]
            seg = cl[None] * (1 - t) + cr[None] * t
            filled[y, a0:b0 + 1][fe[y, a0:b0 + 1]] = seg[fe[y, a0:b0 + 1]]
        # vertical smoothing so rows don't streak, then grain
        blur_v = cv2.GaussianBlur(filled, (0, 0), sigmaX=1, sigmaY=5)
        fm = cv2.GaussianBlur(fe.astype(np.float32), (0, 0), 2)[..., None]
        filled = filled * (1 - fm) + blur_v * fm
        filled += rng.normal(0, 1.4, filled.shape[:2])[..., None] * fm
    rgb = filled
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    # 2) recolour the film, keeping every crease and highlight (luminance-preserving map)
    film = inside & (G > R + 8) & (G >= B - 12)
    film = ndi.binary_closing(film, iterations=1)
    film_soft = cv2.GaussianBlur(film.astype(np.float32), (0, 0), 0.8)[..., None]
    Lb = float(lum(FILM_REF[None, None])[0, 0])
    L = lum(rgb)
    shade = (L / Lb)[..., None]
    tgt = np.array(pal['film'], np.float32)[None, None]
    hi = np.clip((shade - 1) / (255 / Lb - 1), 0, 1)
    rec = np.where(shade <= 1, tgt * shade, tgt + (255 - tgt) * hi)
    rgb = rgb * (1 - film_soft) + rec * film_soft

    # 3) tint the cream band, pill and wordmark toward the SKU cream
    tint = (np.array(pal['cream'], np.float32) / CREAM_REF)[None, None]
    cream_now = inside & (lum(rgb) > 150) & ~film
    cw = cream_now.astype(np.float32)[..., None]
    wm = boxmask((H, W), (80, 230, 450, 345))[..., None].astype(np.float32)  # wordmark: lighter tint
    k = cw * (1 - 0.5 * wm)
    rgb = rgb * (1 - k) + np.clip(rgb * tint, 0, 255) * k

    shade2 = cv2.GaussianBlur((lum(rgb) / np.maximum(1, cv2.GaussianBlur(lum(rgb), (0, 0), 25))), (0, 0), 1.5)

    # 4) fruit
    out = Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8), 'RGBA')
    if keep_grapes:
        # recolour the pack's own grapes to dark purple grapes (same photo, same light)
        a2 = np.asarray(out).astype(np.float32)
        g = cv2.GaussianBlur(fruit_px.astype(np.float32), (0, 0), 0.8)[..., None]
        Lg = lum(a2[..., :3])[..., None]
        purple = np.array([92, 34, 112], np.float32)[None, None]
        gl = np.clip(Lg / 190.0, 0, 1.6)
        rec = np.where(gl <= 1, purple * gl ** 1.3, purple + (255 - purple) * np.clip((gl - 1) / 0.5, 0, 1) * 0.95)
        a2[..., :3] = a2[..., :3] * (1 - g) + rec * g
        out = Image.fromarray(a2.clip(0, 255).astype(np.uint8), 'RGBA')
    else:
        fruit = Image.open(A('assets', 'fruit', 'peach_half_flavorcrest.png')).convert('RGBA')
        x0, y0, x1, y1 = BOX['fruit']
        fw = int((x1 - x0) * 0.86)
        fruit = fruit.resize((fw, int(fruit.height * fw / fruit.width)), Image.LANCZOS).rotate(8, expand=True, resample=Image.BICUBIC)
        fa = np.asarray(fruit).astype(np.float32)
        fa[..., :3] = np.clip(fa[..., :3] * 1.08 + 6, 0, 255)  # lift to the pack's bright print look
        fruit = Image.fromarray(fa.astype(np.uint8), 'RGBA')
        px = x0 + (x1 - x0 - fruit.width) // 2 + 6; py = y0 + (y1 - y0 - fruit.height) // 2 + 8
        sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
        sa = fruit.split()[3].point(lambda v: int(v * 0.35))
        sh.paste((40, 10, 0, 255), (px + 4, py + 8), sa)
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        lay = Image.new('RGBA', out.size, (0, 0, 0, 0)); lay.alpha_composite(sh); lay.alpha_composite(fruit, (px, py))
        clipm = (al / 255) * above_band.astype(np.float32)
        lay.putalpha(Image.fromarray((np.asarray(lay.split()[3]).astype(np.float32) * clipm).astype(np.uint8)))
        out.alpha_composite(lay)

    # 5) pack text, set in Fredoka and printed into the film (follows the creases)
    txt = Image.new('RGBA', out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    ink = tuple(pal['ink']) + (255,)
    flav_col = tuple(int(c * 0.55) for c in pal['accent']) + (255,)
    x0, y0, x1, y1 = BOX['pill_text']
    f = fit_font('Fredoka-SemiBold.ttf', pack['pill'], x1 - x0, 21, d, track=1.6)
    tracked(d, ((x0 + x1) / 2, y0 + 3), pack['pill'], f, ink, track=1.6)
    hx = 54

    def put(text, fname, size, top, bottom, max_w):
        # largest size whose ink box fits (top..bottom) and max_w; top-aligned to the original glyph rows
        while size > 8:
            f = font(fname, size); bb = d.textbbox((0, 0), text, font=f)
            if bb[3] - bb[1] <= bottom - top and bb[2] - bb[0] <= max_w: break
            size -= 1
        d.text((hx - bb[0], top - bb[1]), text, font=f, fill=ink)
    put(pack['big'], 'Fredoka-Bold.ttf', 130, 472, 556, 150)
    put(pack['word'], 'Fredoka-SemiBold.ttf', 44, 566, 597 if pack['word'][-1] not in 'gjpqy' else 603, 192)
    put(pack['small'], 'Fredoka-Medium.ttf', 26, 609, 629 if not any(c in pack['small'] for c in 'gjpqy') else 634, 192)
    x0, y0, x1, y1 = BOX['flavour']
    ff = fit_font('Fredoka-SemiBold.ttf', pack['flavour'], 290, 52, d)
    tw = d.textlength(pack['flavour'], font=ff)
    d.text(((x0 + x1) / 2 - tw / 2, 700), pack['flavour'], font=ff, fill=flav_col)
    tracked(d, ((x0 + x1) / 2, 758), 'FLAVOUR', font('Fredoka-SemiBold.ttf', 17), ink, track=4)
    txt = txt.filter(ImageFilter.GaussianBlur(0.35))
    ta = np.asarray(txt).astype(np.float32)
    ta[..., :3] *= np.clip(shade2, 0.8, 1.15)[..., None]
    o = np.asarray(out).astype(np.float32)
    k = ta[..., 3:4] / 255 * (al[..., None] / 255)
    o[..., :3] = o[..., :3] * (1 - k) + ta[..., :3] * k
    # re-apply film gloss on top of the new print (specular streaks sit above the ink)
    spec = np.clip((lum(src[..., :3]) - 215) / 40, 0, 1)[..., None] * k * 0.6
    o[..., :3] = o[..., :3] * (1 - spec) + 255 * spec
    Image.fromarray(o.clip(0, 255).astype(np.uint8), 'RGBA').save(A(cfg['master']))
    print('derived', sku, '->', cfg['master'])


if __name__ == '__main__':
    prods = json.load(open(A('config', 'products.json')))
    if '--variants' not in sys.argv:
        cut_grape()
    for sku, cfg in prods.items():
        if sku.startswith('_') or cfg.get('is_original'):
            continue
        derive(sku, cfg)
