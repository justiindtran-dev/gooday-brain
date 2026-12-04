"""Headlines, supporting lines, chips and waitlist CTAs from the pre-vetted copy bank + slot templates.
Everything generated here still goes through claims.py before a creative can be approved."""
import random
from .config import load_json


def candidates(sku):
    bank = load_json('copy_bank.json')
    s = bank['skus'][sku]
    out = [dict(h, src='bank') for h in s['headlines']]
    for a in s['templates']['a']:
        for b in s['templates']['b']:
            out.append({'t': f'{a},|{b}.', 'u': f'{b}.'.split()[-1], 'ref': 'template (two-beat "Category, twist.")', 'src': 'template'})
    return out


def make_copy(sku, rng, used=None, single_line=False):
    bank = load_json('copy_bank.json')
    s = bank['skus'][sku]
    pool = candidates(sku)
    # bank lines first (founder-tested style), templates as variety
    pool.sort(key=lambda h: (h['src'] != 'bank', rng.random()))
    used = used if used is not None else set()
    for h in pool:
        if h['t'] in used:
            continue
        if single_line and h['t'].count('|') > 1:
            continue
        used.add(h['t'])
        break
    else:
        h = rng.choice(pool)
    sub = h.get('sub') or rng.choice(s['subs'])
    if sub.rstrip('.').lower() in h['t'].replace('|', ' ').lower():
        sub = next((x for x in s['subs'] if x.rstrip('.').lower() not in h['t'].lower()), None)
    chips = rng.sample(s['chips'], k=min(3, len(s['chips'])))
    return {'headline': h['t'], 'underline': h.get('u'), 'sub': sub, 'cta': rng.choice(bank['ctas']),
            'chips': chips, 'ref': h.get('ref', ''), 'copy_src': h['src']}
