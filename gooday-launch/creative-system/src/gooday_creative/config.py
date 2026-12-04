import json, os
from functools import lru_cache

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def path(*p):
    return os.path.join(ROOT, *p)


def load_json(name):
    with open(path('config', name), encoding='utf-8') as f:
        return json.load(f)


@lru_cache(None)
def _products():
    return {k: v for k, v in load_json('products.json').items() if not k.startswith('_')}


def PRODUCTS():
    return _products()


FONT = {
    'head': path('assets', 'fonts', 'Outfit-ExtraBold.ttf'),
    'semi': path('assets', 'fonts', 'Outfit-SemiBold.ttf'),
    'med': path('assets', 'fonts', 'Outfit-Medium.ttf'),
    'bold': path('assets', 'fonts', 'Outfit-Bold.ttf'),
}

FORMATS = {'feed': (1080, 1350), 'story': (1080, 1920)}
