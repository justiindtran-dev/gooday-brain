"""Generate a batch of Meta creatives.

    python -m gooday_creative.run                       # 8 concepts x (feed + story), all active SKUs
    python -m gooday_creative.run --concepts 12 --skus grape_fibre,peach_collagen --formats feed
    python -m gooday_creative.run --include-internal    # also make magnesium concepts (internal only)

Writes <out>/approved, <out>/rejected, <out>/internal, manifest.json, contact-sheet.png, miro_queue.json.
Run from the creative-system folder (or set PYTHONPATH=src)."""
import argparse, datetime, json, os, random, time, itertools
from PIL import Image, ImageDraw
from .config import path, PRODUCTS, load_json, FORMATS
from . import backgrounds as bgs, copygen, claims, render, score as sc
from .layouts import LAYOUTS


def plan(bglist, skus, layouts, n, rng):
    combos = []
    for b, s, l in itertools.product(bglist, skus, layouts):
        if b.get('layouts') and l not in b['layouts']:
            continue
        tagged = bool(b.get('skus'))
        combos.append((0 if (tagged and s in b['skus']) else 1 if not tagged else 2, rng.random(), b, s, l))
    combos.sort(key=lambda c: (c[0], c[1]))
    # round-robin for variety: spread backgrounds, SKUs and layouts
    picked, seen_bg, seen_l = [], {}, {}
    for c in combos:
        _, _, b, s, l = c
        key = (b['slug'], s)
        if seen_bg.get(key, 0) >= 2 or seen_l.get((s, l), 0) >= max(1, n // (len(layouts) or 1)):
            continue
        picked.append((b, s, l)); seen_bg[key] = seen_bg.get(key, 0) + 1; seen_l[(s, l)] = seen_l.get((s, l), 0) + 1
        if len(picked) >= n:
            break
    # always include a few mismatched pairs so the scorer's rejections stay visible in the report
    rest = [c for c in combos if c[0] == 2]
    for c in rest[: max(1, n // 6)]:
        picked.append((c[2], c[3], c[4]))
    return picked


def contact_sheet(items, out):
    if not items:
        return None
    th = 360
    cells = []
    for it in items:
        im = Image.open(it['file']); im.thumbnail((th * 2, th))
        cells.append((im, it))
    cols = 6
    cw = max(c[0].width for c in cells) + 16
    ch = th + 70
    rows = (len(cells) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * cw + 16, rows * ch + 16), (245, 243, 238))
    d = ImageDraw.Draw(sheet)
    for i, (im, it) in enumerate(cells):
        x, y = 16 + (i % cols) * cw, 16 + (i // cols) * ch
        sheet.paste(im, (x, y))
        col = {'approved': (20, 120, 50), 'internal': (110, 70, 160)}.get(it['decision'], (190, 40, 40))
        d.text((x, y + th + 6), f"{it['decision'].upper()} {it['score']}", fill=col)
        d.text((x, y + th + 22), f"{it['sku']} / {it['layout']} / {it['fmt']}", fill=(40, 40, 40))
        d.text((x, y + th + 38), (it['reasons'][0] if it['reasons'] else it['headline'].replace('|', ' '))[:60], fill=(90, 90, 90))
    sheet.save(out)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--concepts', type=int, default=8)
    ap.add_argument('--skus', default=None)
    ap.add_argument('--formats', default='feed,story')
    ap.add_argument('--layouts', default=','.join(LAYOUTS))
    ap.add_argument('--bg-folder', default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--seed', type=int, default=None)
    ap.add_argument('--include-internal', action='store_true')
    a = ap.parse_args(argv)
    t0 = time.time()
    prods = PRODUCTS()
    skus = a.skus.split(',') if a.skus else [k for k, v in prods.items() if v['status'] == 'active' or a.include_internal]
    now = datetime.datetime.now()
    out = a.out or path('output', now.strftime('%Y-%m-%d'), now.strftime('run-%H%M'))
    for sub in ('approved', 'rejected', 'internal'):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    seed = a.seed if a.seed is not None else int(now.strftime('%Y%m%d%H'))
    rng = random.Random(seed)
    bglist = bgs.list_backgrounds(a.bg_folder)
    if not bglist:
        raise SystemExit('No backgrounds in input/backgrounds/. Add images (see input/backgrounds/README.md).')
    footer = load_json('claims_rules.json')['required_footer']
    items, used = [], {s: set() for s in skus}
    concepts = plan(bglist, skus, a.layouts.split(','), a.concepts, rng)
    for ci, (b, s, l) in enumerate(concepts, 1):
        single = LAYOUTS[l]['feed'].get('single_line', False)
        copy = copygen.make_copy(s, rng, used[s], single_line=single)
        copy['footer'] = footer
        cstat, cwhy = claims.check_creative(copy, s)
        for fmt in a.formats.split(','):
            if b.get('formats') and fmt not in b['formats']:
                continue
            img, m = render.build(b, s, l, fmt, copy, seed + ci)
            total, parts, hard, notes = sc.score(m)
            reasons = list(hard)
            if cstat in ('BLOCK', 'FIX'):
                reasons = [w for w in cwhy if not w.startswith('INTERNAL')] + reasons
            if total < sc.APPROVE_AT:
                reasons.append(f'score {total} < {sc.APPROVE_AT}')
            decision = 'rejected' if reasons else ('internal' if cstat == 'INTERNAL' else 'approved')
            name = f"C{ci:02d}_{s}_{l}_{fmt}_{b['slug']}.png"
            fp = os.path.join(out, decision, name)
            img.save(fp, optimize=True)
            items.append({'concept': ci, 'file': fp, 'decision': decision, 'score': total, 'parts': parts,
                          'reasons': reasons, 'notes': notes, 'claims': cstat, 'claims_notes': cwhy, 'sku': s,
                          'layout': l, 'fmt': fmt, 'background': os.path.basename(b['file']),
                          'background_source': b.get('source', ''), 'headline': copy['headline'], 'sub': copy.get('sub'),
                          'cta': copy['cta'], 'chips': copy['chips'] if LAYOUTS[l][fmt].get('chips') else [],
                          'inspired_by': LAYOUTS[l]['inspired_by'], 'copy_ref': copy['ref'],
                          'measure': {k: v for k, v in m.items() if k not in ('hue_family',)}})
            print(f"{decision:9s} {total:5.1f}  {name}" + (f"  <- {reasons[0]}" if reasons else ''))
    approved = [i for i in items if i['decision'] == 'approved']
    queue = [{'file': i['file'], 'title': i['headline'].replace('|', ' '),
              'caption': f"AUTO-APPROVED (system) {i['sku']} {i['fmt']} {i['layout']} score {i['score']} claims PASS. "
                         f"Inspired by: {i['inspired_by']}. Background: {i['background']}. Awaiting Justin's review."}
             for i in approved]
    json.dump({'run': out, 'seed': seed, 'created': now.isoformat(timespec='seconds'), 'items': items},
              open(os.path.join(out, 'manifest.json'), 'w'), indent=1, default=str)
    json.dump(queue, open(os.path.join(out, 'miro_queue.json'), 'w'), indent=1)
    sheet = contact_sheet(items, os.path.join(out, 'contact-sheet.png'))
    n = {k: sum(1 for i in items if i['decision'] == k) for k in ('approved', 'internal', 'rejected')}
    print(f"\n{len(items)} creatives in {time.time() - t0:.0f}s: {n}. Out: {out}\nContact sheet: {sheet}")
    return out


if __name__ == '__main__':
    main()
