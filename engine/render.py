"""Reel renderer (Tier 1, free). Brand look and wording come from config/brand.json.

Usage: python3 engine/render.py spec.json out_dir [--no-voice]
  --no-voice  skip the Kokoro voice and use silence (quick previews, no model files needed)
Spec: {"id": "W01-R1", "voice": "af_heart", "music": null,
       "beats": [{"text": "On-screen text", "vo": "Spoken line or empty",
                  "query": "pexels search terms", "clip": "optional local path", "min": 1.8}],
       "cta": "Call to action for the end card (default: brand.json default_cta)"}
Stock clips come from Pexels when PEXELS_API_KEY is set; otherwise a branded
gradient background is used (preview mode).
"""
import json, os, subprocess, sys, textwrap, urllib.request, urllib.parse, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from brand import BRAND

FONT = BRAND['font_path']
LOGO = BRAND['logo_path']
W, H, FPS = BRAND['reel']['width'], BRAND['reel']['height'], BRAND['reel']['fps']
# TEAL/NAVY/GOLD keep their old names inside the code; the values come from config.
TEAL, NAVY, GOLD = BRAND['rgb']['primary'], BRAND['rgb']['secondary'], BRAND['rgb']['accent']
BEAT_BOX = BRAND['rgb'].get('beat_box', (10, 25, 45))
USED = os.path.join(HERE, 'used_clips.json')


def font(size, weight=800):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    return r.stdout


def gradient(path):
    im = Image.new('RGB', (W, H))
    px = im.load()
    for y in range(H):
        for x in range(0, W):
            t = (x / W * 0.35 + y / H * 0.65)
            px[x, y] = tuple(int(TEAL[i] * (1 - t) + NAVY[i] * t) for i in range(3))
    im.save(path)


def pexels_clip(query, dest):
    key = os.environ.get('PEXELS_API_KEY')
    if not key:
        return None
    used = set(json.load(open(USED))) if os.path.exists(USED) else set()
    url = 'https://api.pexels.com/videos/search?' + urllib.parse.urlencode(
        {'query': query, 'orientation': 'portrait', 'per_page': 15, 'size': 'medium'})
    req = urllib.request.Request(url, headers={'Authorization': key, 'User-Agent': BRAND.get('pexels_user_agent', 'brand-reels/1.0')})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    for v in data.get('videos', []):
        if v['id'] in used or v.get('duration', 0) < 3:
            continue
        files = [f for f in v['video_files'] if f.get('height') and f['height'] >= 1280 and f['height'] > f['width']]
        if not files:
            continue
        f = min(files, key=lambda f: f['height'])
        urllib.request.urlretrieve(f['link'], dest)
        used.add(v['id'])
        json.dump(sorted(used), open(USED, 'w'))
        return {'path': dest, 'credit': v['user']['name'], 'url': v['url']}
    return None


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def overlay(text, path, hook=False, idx=None):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    lg = Image.open(LOGO).resize((96, 96))
    im.alpha_composite(lg, (48, 72))
    if text:
        f = font(84 if hook else 66)
        lines = wrap(d, text, f, W - 220)
        lh = int(f.size * 1.18)
        bh = lh * len(lines) + 64
        top = 330 if hook else 380
        box = Image.new('RGBA', (W - 120, bh), (*(NAVY if hook else BEAT_BOX), 215))
        m = Image.new('L', box.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, *box.size), 34, fill=255)
        im.paste(box, (60, top), m)
        if not hook:
            ImageDraw.Draw(im).rounded_rectangle((60, top, 72, top + bh), 6, fill=TEAL)
        y = top + 32
        for ln in lines:
            d.text((100, y), ln, font=f, fill=(255, 255, 255))
            y += lh
        if idx:
            bf = font(44)
            d.ellipse((W - 170, top - 40, W - 80, top + 50), fill=GOLD)
            d.text((W - 125, top + 5), str(idx), font=bf, fill=NAVY, anchor='mm')
    im.save(path)


def end_card(path, cta):
    gradient(path)
    im = Image.open(path).convert('RGBA')
    lg = Image.open(LOGO).resize((300, 300))
    im.alpha_composite(lg, ((W - 300) // 2, 520))
    d = ImageDraw.Draw(im)
    d.text((W // 2, 930), BRAND['name'], font=font(72), fill='white', anchor='mm')
    d.text((W // 2, 1020), BRAND['tagline'], font=font(44, 500), fill=(230, 245, 245), anchor='mm')
    f = font(50)
    lines = wrap(d, cta, f, W - 200)
    y = 1180
    for ln in lines:
        d.text((W // 2, y), ln, font=f, fill=GOLD, anchor='mm'); y += 66
    im.convert('RGB').save(path)


def render(spec, out, voice=True):
    out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, 'tmp'); os.makedirs(tmp, exist_ok=True)
    if voice:
        from tts import say
    bg = os.path.join(tmp, 'bg.png'); gradient(bg)
    parts, credits = [], []
    for i, b in enumerate(spec['beats']):
        wav = os.path.join(tmp, f'v{i}.wav')
        dur = b.get('min', 1.8)
        if voice and b.get('vo'):
            dur = max(dur, say(b['vo'], wav, spec.get('voice', BRAND['voice']['default_voice'])) + 0.25)
        else:
            run(['ffmpeg', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', str(dur), wav])
        clip = b.get('clip')
        if not clip and b.get('query'):
            got = pexels_clip(b['query'], os.path.join(tmp, f'c{i}.mp4'))
            if got:
                clip = got['path']; credits.append(got)
        ov = os.path.join(tmp, f'o{i}.png')
        overlay(b.get('text', ''), ov, hook=(i == 0), idx=b.get('n'))
        seg = os.path.join(tmp, f's{i}.mp4')
        if clip:
            src = ['-stream_loop', '-1', '-i', clip]
            vf = f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},eq=brightness=-0.04[b];[b][1:v]overlay=0:0[v]'
        else:
            src = ['-loop', '1', '-i', bg]
            vf = f"[0:v]scale={W*1.08:.0f}:-1,zoompan=z='1+0.0008*on':d=1:s={W}x{H}:fps={FPS},setsar=1[b];[b][1:v]overlay=0:0[v]"
        run(['ffmpeg', '-y', *src, '-i', ov, '-i', wav, '-filter_complex', vf, '-map', '[v]', '-map', '2:a',
             '-t', f'{dur:.2f}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '21',
             '-c:a', 'aac', '-ar', '44100', '-ac', '2', seg])
        parts.append(seg)
    ec = os.path.join(tmp, 'end.png'); end_card(ec, spec.get('cta', BRAND['default_cta']))
    seg = os.path.join(tmp, 'send.mp4')
    run(['ffmpeg', '-y', '-loop', '1', '-i', ec, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', str(BRAND['reel'].get('end_card_seconds', 2.0)),
         '-vf', f'fps={FPS},setsar=1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-c:a', 'aac', seg])
    parts.append(seg)
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    final = os.path.join(out, spec['id'] + '.mp4')
    music = spec.get('music')
    if music:
        run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-stream_loop', '-1', '-i', music, '-filter_complex',
             '[1:a]volume=0.18[m];[0:a][m]amix=inputs=2:duration=first[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', final])
    else:
        run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', final])
    run(['ffmpeg', '-y', '-ss', '0.6', '-i', final, '-frames:v', '1', os.path.join(out, spec['id'] + '-cover.jpg')])
    json.dump(credits, open(os.path.join(out, spec['id'] + '-credits.json'), 'w'), indent=1)
    return final


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    print(render(json.load(open(args[0])), args[1], voice='--no-voice' not in sys.argv))
