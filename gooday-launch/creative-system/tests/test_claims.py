"""python -m pytest tests  (or: PYTHONPATH=src python tests/test_claims.py)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from gooday_creative.claims import check_text, check_creative
from gooday_creative.config import load_json

FOOT = load_json('claims_rules.json')['required_footer']


def test_green_lines_pass():
    for t in ['Fibre, made easy.', '6 g fibre per pouch.', 'No mixing.|No shaker.|Just squeeze.', 'Join the waitlist']:
        assert check_text(t, 'grape_fibre')[0] == 'PASS', t
    assert check_text('5 g collagen.|Zero shaker.', 'peach_collagen')[0] == 'PASS'


def test_red_lines_block():
    for t in ['Beat the bloat', 'Glowing skin in a pouch', 'Supports restful sleep', 'Coming soon', 'Buy now',
              'Better than AG1', 'The #1 fibre jelly', 'Struggling with fibre?', 'Weight loss made easy']:
        assert check_text(t, 'grape_fibre')[0] == 'BLOCK', t


def test_numbers_and_sku_words():
    assert check_text('10 g fibre per pouch', 'grape_fibre')[0] == 'BLOCK'      # not the fact
    assert check_text('6 g fibre per pouch', 'peach_collagen')[0] == 'BLOCK'    # fibre on collagen SKU
    assert check_text('About 25 kcal', 'peach_collagen')[0] == 'BLOCK'          # no kcal for collagen yet
    assert check_text('Magnesium, squeezed.', 'magnesium')[0] == 'PASS'


def test_amber_is_fix_and_magnesium_internal():
    assert check_text('Good source of fibre', 'grape_fibre')[0] == 'FIX'
    c = {'headline': 'Magnesium,|squeezed.', 'sub': None, 'cta': 'Join the waitlist', 'chips': [], 'footer': FOOT}
    assert check_creative(c, 'magnesium')[0] == 'INTERNAL'
    c2 = dict(c, headline='Fibre, made easy.', footer='')
    assert check_creative(c2, 'grape_fibre')[0] == 'BLOCK'                      # footer missing


if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'):
            f(); print('ok', k)
