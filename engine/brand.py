"""Loads the brand config (config/brand.json) so the engine code holds no brand details.

Set BRAND_CONFIG_DIR to point at another brand's config folder.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_DIR = os.path.abspath(os.path.join(ROOT, os.environ.get('BRAND_CONFIG_DIR', 'config')))


def _hex(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def load():
    with open(os.path.join(CONFIG_DIR, 'brand.json')) as f:
        b = json.load(f)
    b['font_path'] = os.path.join(CONFIG_DIR, b['font'])
    b['logo_path'] = os.path.join(CONFIG_DIR, b['logo'])
    b['rgb'] = {k: _hex(v) for k, v in b['colours'].items()}
    return b


BRAND = load()
