"""LinkedIn carousel builder: spec JSON -> multi-page PDF plus a cover JPG.

Usage: python3 engine/carousel.py spec.json out.pdf
Brand look and website come from config/brand.json.
"""
import json, sys, os
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import font, wrap, LOGO, TEAL, NAVY, GOLD
from brand import BRAND
W, H = BRAND['carousel']['width'], BRAND['carousel']['height']
def grad():
    im = Image.linear_gradient('L').resize((W, H)).rotate(0)
    a = Image.new('RGB', (W, H), TEAL); b = Image.new('RGB', (W, H), NAVY)
    return Image.composite(b, a, im)
def text_block(d, txt, f, x, y, maxw, fill, lh=1.2):
    for ln in wrap(d, txt, f, maxw):
        d.text((x, y), ln, font=f, fill=fill); y += int(f.size * lh)
    return y
def build(spec, out):
    pages = []; n = len(spec['slides'])
    for i, s in enumerate(spec['slides']):
        if s.get('kind') in ('title', 'cta'):
            im = grad().convert('RGBA'); d = ImageDraw.Draw(im)
            im.alpha_composite(Image.open(LOGO).resize((140, 140)), (90, 90))
            y = text_block(d, s['title'], font(76), 90, 420, W - 180, 'white')
            y = text_block(d, s.get('body', ''), font(40, 500), 90, y + 40, W - 180, (225, 245, 245), 1.4)
            if s.get('foot'): d.text((90, H - 150), s['foot'], font=font(44), fill=GOLD)
        else:
            im = Image.new('RGBA', (W, H), 'white'); d = ImageDraw.Draw(im)
            d.rectangle((0, 0, W, 18), fill=TEAL)
            d.ellipse((90, 120, 230, 260), fill=GOLD)
            d.text((160, 190), str(s['n']), font=font(72), fill=NAVY, anchor='mm')
            y = text_block(d, s['title'], font(64), 90, 320, W - 180, NAVY)
            text_block(d, s['body'], font(38, 500), 90, y + 36, W - 180, (40, 60, 80), 1.45)
            im.alpha_composite(Image.open(LOGO).resize((70, 70)), (90, H - 130))
            d.text((180, H - 95), BRAND['website'], font=font(30, 600), fill=NAVY, anchor='lm')
        d.text((W - 90, H - 95), f'{i+1}/{n}', font=font(30, 600), fill=(150, 160, 170) if s.get('kind') not in ('title','cta') else (220,235,240), anchor='rm')
        pages.append(im.convert('RGB'))
    pages[0].save(out, save_all=True, append_images=pages[1:], resolution=150)
    pages[0].save(out.replace('.pdf', '-cover.jpg'))
if __name__ == '__main__':
    build(json.load(open(sys.argv[1])), sys.argv[2])
