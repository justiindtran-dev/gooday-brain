"""Ad layouts for 1080x1350 (feed) and 1080x1920 (story/reels). Each layout adapts a proven competitor
pattern (structure only, never their art or words; see brain/marketing.md) to Justin's approved Gooday style:
bold dark headline with a hand-drawn underline and burst marks, big sharp pouch, dark pill CTA, readable footer.

Story safe zones (Meta): keep text and CTA out of the top 250 px and the bottom 330 px."""

STORY_TOP, STORY_BOTTOM = 250, 1920 - 330

LAYOUTS = {
    'hero_center': {
        'inspired_by': "Justin's 'Fibre, made easy.' base ad + Vital Proteins two-beat slogan (168 days)",
        'feed': {'head': (70, 70, 1010, 300), 'align': 'center', 'max': 118, 'pouch': (540, 1118, 0.50), 'cta': 1166, 'burst': 'right'},
        'story': {'head': (70, 262, 1010, 560), 'align': 'center', 'max': 124, 'pouch': (540, 1372, 0.39), 'cta': 1392, 'burst': 'right'},
    },
    'stack_left': {
        'inspired_by': "Justin's 'No mixing. No shaker. Just squeeze.' + DAVID three full-stop beats (203 days)",
        'feed': {'head': (66, 70, 820, 470), 'align': 'left', 'max': 116, 'pouch': (735, 1120, 0.47), 'cta': 1166, 'burst': 'right'},
        'story': {'head': (66, 262, 860, 760), 'align': 'left', 'max': 124, 'pouch': (720, 1372, 0.37), 'cta': 1392, 'burst': 'right'},
    },
    'side_right': {
        'inspired_by': "Justin's 'A little treat. A daily habit.' (headline left, pouch right) + LMNT statement on a field",
        'feed': {'head': (66, 150, 560, 560), 'align': 'left', 'max': 100, 'pouch': (790, 1110, 0.56), 'cta': 1166, 'burst': 'right'},
        'story': {'head': (66, 300, 560, 820), 'align': 'left', 'max': 104, 'pouch': (785, 1372, 0.44), 'cta': 1392, 'burst': 'right'},
    },
    'pointout': {
        'inspired_by': "AG1 / Bloom 'feature benefit pointout' statics (most-used Bloom static format)",
        'feed': {'head': (70, 60, 1010, 230), 'align': 'center', 'max': 92, 'pouch': (540, 1112, 0.52), 'cta': 1166, 'chips': True, 'burst': None},
        'story': {'head': (70, 262, 1010, 470), 'align': 'center', 'max': 100, 'pouch': (540, 1372, 0.41), 'cta': 1392, 'chips': True, 'burst': None},
    },
    'minimal': {
        'inspired_by': "OLIPOP product-among-its-fruit / Zeroed flat lay: the pack carries the words",
        'feed': {'head': (90, 80, 990, 200), 'align': 'center', 'max': 76, 'pouch': (540, 1128, 0.58), 'cta': 1166, 'burst': None, 'single_line': True},
        'story': {'head': (90, 270, 990, 420), 'align': 'center', 'max': 84, 'pouch': (540, 1372, 0.45), 'cta': 1392, 'burst': None, 'single_line': True},
    },
    'band_top': {
        'inspired_by': "Grüns loud single idea on a solid field + 27 Nov method: flavour-colour band over the photo",
        'feed': {'head': (70, 54, 1010, 330), 'align': 'center', 'max': 112, 'pouch': (540, 1118, 0.50), 'cta': 1166, 'band': 372, 'burst': 'right'},
        'story': {'head': (70, 262, 1010, 600), 'align': 'center', 'max': 120, 'pouch': (540, 1372, 0.39), 'cta': 1392, 'band': 640, 'burst': 'right'},
    },
}


def spec(name, fmt):
    d = dict(LAYOUTS[name][fmt]); d['name'] = name; d['fmt'] = fmt
    return d
