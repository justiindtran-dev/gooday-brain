"""Claims gate: every line of ad copy (and the pack text) is checked against config/claims_rules.json,
which mirrors brain/claims.md. Returns PASS, FIX, BLOCK or INTERNAL with reasons."""
import re
from .config import load_json, PRODUCTS

ORDER = {'PASS': 0, 'INTERNAL': 1, 'FIX': 2, 'BLOCK': 3}


def _worst(a, b):
    return a if ORDER[a] >= ORDER[b] else b


def check_text(text, sku, rules=None, products=None):
    rules = rules or load_json('claims_rules.json')
    products = products or PRODUCTS()
    facts = products[sku].get('facts', {})
    t = ' '.join(text.replace('|', ' ').split())
    low = t.lower()
    status, why = 'PASS', []
    for r in rules['block']:
        if re.search(r['re'], low):
            status = 'BLOCK'; why.append(f"BLOCK '{t}': {r['why']}")
    for r in rules['fix']:
        if re.search(r['re'], low):
            status = _worst(status, 'FIX'); why.append(f"FIX '{t}': {r['why']}")
    for p in rules['sku_numbers']['patterns']:
        for m in re.finditer(p['re'], low):
            want = facts.get(p['fact'])
            if want is None or float(m.group(1)) != float(want):
                status = 'BLOCK'; why.append(f"BLOCK '{t}': '{m.group(0)}' is not a fact for {sku} (facts: {facts or 'none'})")
    for pat, skus in rules['sku_words'].items():
        if pat.startswith('_'):
            continue
        if re.search(pat, low) and sku not in skus:
            status = 'BLOCK'; why.append(f"BLOCK '{t}': '{pat}' belongs to {skus}, not {sku}")
    return status, why


def check_creative(copy, sku):
    """copy: dict with headline, sub, cta, chips[], footer, pack (list of pack strings)."""
    rules = load_json('claims_rules.json')
    products = PRODUCTS()
    status, why = 'PASS', []
    lines = [copy.get('headline', ''), copy.get('sub') or '', copy.get('cta', '')] + list(copy.get('chips') or [])
    lines += list(products[sku]['pack'].values())
    for line in lines:
        if not line:
            continue
        s, w = check_text(line, sku, rules, products)
        status = _worst(status, s); why += w
    if copy.get('footer') != rules['required_footer']:
        status = _worst(status, 'BLOCK'); why.append('BLOCK: required not-on-sale footer missing or changed')
    if products[sku].get('status') != 'active':
        status = _worst(status, 'INTERNAL')
        why.append(f"INTERNAL: {sku} is '{products[sku].get('status')}' (not a decided product); internal review only")
    return status, why
