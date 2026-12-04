"""Type and graphic elements in Justin's approved style."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from .config import FONT

CREAM = (250, 246, 232)


def font(kind, size):
    return ImageFont.truetype(FONT[kind], int(size))


def rel_lum(rgb):
    c = np.asarray(rgb, np.float64) / 255
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return float(0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]) if c.ndim == 1 else 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contrast(c1, c2):
    a, b = rel_lum(c1), rel_lum(c2)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def worst_contrast(img, box, col):
    """Contrast of colour col against the 10th/90th percentile background in box (text must read on both)."""
    x0, y0, x1, y1 = [int(v) for v in box]
    a = np.asarray(img.convert('RGB').crop((max(0, x0), max(0, y0), x1, y1))).reshape(-1, 3).astype(np.float64)
    if not len(a):
        return 21.0
    L = rel_lum(a)
    lo, hi = a[np.argsort(L)[int(len(L) * 0.08)]], a[np.argsort(L)[int(len(L) * 0.92)]]
    return min(contrast(col, lo), contrast(col, hi))


def layout_headline(d, lines, box, max_size, align):
    x0, y0, x1, y1 = box
    size = max_size
    while size > 30:
        f = font('head', size)
        widths = [d.textlength(l, font=f) for l in lines]
        lh = size * 1.0
        if max(widths) <= (x1 - x0) and lh * len(lines) <= (y1 - y0):
            break
        size -= 2
    f = font('head', size)
    out, y = [], y0
    for l in lines:
        w = d.textlength(l, font=f)
        x = x0 if align == 'left' else (x0 + x1) / 2 - w / 2
        out.append((l, x, y, w))
        y += size * 1.0
    return f, size, out


def underline(img, x0, x1, y, size, col):
    """Hand-drawn tapered brush stroke, slightly curved."""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    n = max(40, int((x1 - x0) / 1.5))
    th = max(6, size * 0.085)
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y + math.sin(t * math.pi) * size * 0.045 - t * size * 0.025
        r = th / 2 * (0.3 + 0.7 * math.sin(math.pi * min(1.0, 0.04 + t * 0.96)) ** 0.5)
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=col + (255,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.7)))


def burst(img, x, y, size, col):
    """Three short accent strokes radiating from the headline's top-right corner (Justin's 'pop' marks)."""
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    w = max(5, int(size * 0.075))
    ox, oy = x + size * 0.05, y + size * 0.55
    for ang in (-78, -42, -8):
        a = math.radians(ang)
        sx, sy = ox + math.cos(a) * size * 0.22, oy + math.sin(a) * size * 0.22
        ex, ey = ox + math.cos(a) * size * 0.52, oy + math.sin(a) * size * 0.52
        d.line([sx, sy, ex, ey], fill=col + (255,), width=w)
        for (px, py) in [(sx, sy), (ex, ey)]:
            d.ellipse([px - w / 2, py - w / 2, px + w / 2, py + w / 2], fill=col + (255,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.6)))


def scrim(img, box, col, strength=0.55, feather=60):
    x0, y0, x1, y1 = [int(v) for v in box]
    m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([x0, y0, x1, y1], radius=40, fill=int(255 * strength))
    m = m.filter(ImageFilter.GaussianBlur(feather))
    lay = Image.new('RGBA', img.size, col + (0,)); lay.putalpha(m)
    img.alpha_composite(lay)


def cta_pill(img, label, cx, y, col, size=40):
    d = ImageDraw.Draw(img)
    f = font('semi', size)
    tw = d.textlength(label, font=f)
    ph = int(size * 2.1); pw = int(tw + size * 3.4)
    x0 = int(cx - pw / 2)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    sd.rounded_rectangle([x0, y + 8, x0 + pw, y + ph + 8], radius=ph // 2, fill=(10, 20, 10, 80))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y, x0 + pw, y + ph], radius=ph // 2, fill=col + (255,))
    tx = x0 + size * 1.2
    d.text((tx, y + ph / 2), label, font=f, fill=CREAM, anchor='lm')
    ax = tx + tw + size * 0.55; ay = y + ph / 2; s = size * 0.62; w = max(3, int(size * 0.09))
    d.line([ax, ay, ax + s, ay], fill=CREAM, width=w)
    d.line([ax + s * 0.58, ay - s * 0.42, ax + s, ay], fill=CREAM, width=w)
    d.line([ax + s * 0.58, ay + s * 0.42, ax + s, ay], fill=CREAM, width=w)
    return (x0, y, x0 + pw, y + ph)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def footer(img, text, y_top, ink, size=24, margin=80):
    """Readable small print; adds a plain scrim when the photo behind it is busy or low contrast."""
    W, H = img.size
    d = ImageDraw.Draw(img)
    f = font('med', size)
    lines = wrap(d, text, f, W - 2 * margin)
    if len(lines) == 2 and d.textlength(lines[1], font=f) < 0.35 * d.textlength(lines[0], font=f):
        lines = wrap(d, text, f, d.textlength(text, font=f) / 2 + size * 3)  # balance, no orphan word
    lh = int(size * 1.35)
    box = (margin - 30, y_top - 14, W - margin + 30, y_top + lh * len(lines) + 10)
    col = ink
    cr = worst_contrast(img, box, col)
    alt = CREAM
    if worst_contrast(img, box, alt) > cr:
        col, cr = alt, worst_contrast(img, box, alt)
    scrimmed = False
    if cr < 4.5:
        # light or dark plain band behind the footer (claims.md 27 Nov: readable on a phone)
        mean = np.asarray(img.convert('RGB').crop(box)).reshape(-1, 3).mean(0)
        light = rel_lum(mean) > 0.35
        band_col = (250, 246, 236) if light else (16, 28, 20)
        col = ink if light else CREAM
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rounded_rectangle(box, radius=18, fill=band_col + (205,))
        img.alpha_composite(lay)
        cr = worst_contrast(img, box, col); scrimmed = True
    d = ImageDraw.Draw(img)
    y = y_top
    for l in lines:
        w = d.textlength(l, font=f)
        d.text(((W - w) / 2, y), l, font=f, fill=col)
        y += lh
    return {'contrast': round(cr, 2), 'scrim': scrimmed, 'box': box}


def chip(img, text, x, y, ink, size=30, anchor='l'):
    d = ImageDraw.Draw(img)
    f = font('semi', size)
    tw = d.textlength(text, font=f)
    pw, ph = int(tw + size * 1.4), int(size * 1.9)
    x0 = x if anchor == 'l' else x - pw
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y + 5, x0 + pw, y + ph + 5], radius=ph // 2, fill=(0, 0, 0, 55))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y, x0 + pw, y + ph], radius=ph // 2, fill=(252, 250, 244, 245))
    d.text((x0 + pw / 2, y + ph / 2), text, font=f, fill=ink, anchor='mm')
    return (x0, y, x0 + pw, y + ph)
