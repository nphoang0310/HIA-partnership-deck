#!/usr/bin/env python3
"""Dựng deck bảo tàng từ một nguồn duy nhất.
  python3 tools/museum/build.py          -> deck-museum/project (nguồn dạng Slides) + export/HIA-museum-deck.html (bản tương tác, chạy offline)
Ảnh viết là {{ten}}; bản Slides thay bằng /_blob/<id> theo tools/museum/blobs.json, bản HTML nhúng thẳng dữ liệu ảnh."""
import re, json, base64, glob, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); P = R + '/deck-museum/project'
IMG = {os.path.splitext(os.path.basename(f))[0]: f for f in glob.glob(H + '/assets/*')}
exec(open(H + '/slides.py').read())   # -> SLIDES (id, html), SECTIONS, TITLE

def used(css, html):
    """Giữ lại những luật CSS có class thật sự xuất hiện trong slide."""
    cls = set(sum((c.split() for c in re.findall(r'class="([^"]*)"', html)), [])) | {'visible', 'on', 'off'}
    ids = set(re.findall(r'\bid="([^"]*)"', html)); out = []
    for m in re.finditer(r'(/\*[\s\S]*?\*/)|(@keyframes[^{]*\{(?:[^{}]*\{[^{}]*\})*\s*\})|([^{}]+)\{([^{}]*)\}', css):
        if m[1]: continue
        if m[2]: out.append(m[2]); continue
        sel = [s.strip() for s in m[3].split(',')]
        keep = [s for s in sel if set(re.findall(r'\.([a-zA-Z][\w-]*)', s)) <= cls and set(re.findall(r'#([a-zA-Z][\w-]*)', s)) <= ids]
        if keep: out.append(', '.join(keep) + ' {' + m[4] + '}')
    return '\n'.join(out) + '\n'

html = '\n'.join(h for _, h in SLIDES)
css = used(open(H + '/base.css').read(), html) + used(open(H + '/extra.css').read(), html)
names = set(re.findall(r'\{\{([\w-]+)\}\}', html)); assert names <= set(IMG), names - set(IMG)
blobs = json.load(open(H + '/blobs.json')) if os.path.exists(H + '/blobs.json') else {}
put = lambda t, f: re.sub(r'\{\{([\w-]+)\}\}', lambda m: f(m[1]), t)

# Slides không chạy script: khung tính ở nguon-thu nhúng sống artifact bảng tính (nguồn: bang-tinh.html); nội dung cũ thành ảnh bìa khi xuất file
CALC = 'https://claude.ai/artifact/3zoeKQJjSug9jz4MDpJWq5'
def live(i, h):
    if i != 'nguon-thu': return h
    h, a = re.subn(r'<div class="nt-calc rise" style="--i:2"><p class="k">(.*?)</p>', rf'<div class="nt-calc nt-live" data-artifact="{CALC}" data-live><p class="k"><a href="{CALC}">\1</a></p>', h)
    h, b = re.subn(r'<div class="nt-tr" data-nt="\w"><div class="t"></div><div class="f" style="width:(\d+)px"></div><div class="b" style="left:\d+px"></div></div>',
      lambda m: f'<div class="nt-cv"><div class="nt-cf" style="width:{int(m[1])-16}px"></div><div class="nt-cb"></div><div class="nt-ct"></div></div>', h)
    assert (a, b) == (1, 2); return h
SV = [(i, live(i, h)) for i, h in SLIDES]; sh = '\n'.join(h for _, h in SV)
scss = used(open(H + '/base.css').read(), sh) + used(open(H + '/extra.css').read(), sh)

os.makedirs(P + '/slides', exist_ok=True)
for f in glob.glob(P + '/slides/*.html'): os.remove(f)
for i, h in SV: open(f'{P}/slides/{i}.html', 'w').write(put(h, lambda n: '/_blob/' + blobs.get(n, n)))
open(P + '/deck.css', 'w').write(scss)
gf = 'https://fonts.googleapis.com/css2?family='
json.dump({'v': 5, 'createdOnFiles': {'v': 1, 'at': '2026-12-24T07:00:00Z'}, 'lists': 'css', 'format': {'v': 1, 'shared': ['project/deck.css']},
  'title': TITLE, 'order': [i for i, _ in SLIDES], 'sections': SECTIONS,
  'faces': {'be-vietnam-pro': {'family': 'Be Vietnam Pro', 'href': gf + 'Be+Vietnam+Pro:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&display=swap'},
            'playfair-display': {'family': 'Playfair Display', 'href': gf + 'Playfair+Display:ital,wght@0,400..900;1,400..900&display=swap'}},
  'cover': 'cover', 'designSystems': [], 'attachments': {}}, open(P + '/deck.json', 'w'), ensure_ascii=False, indent=1)

b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
# mỗi ảnh chỉ nhúng một lần: <img data-i="ten"> được gắn src khi mở trang
RNG = {'vietnamese': 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB',
  'latin-ext': 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF',
  'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'}
faces = ''
for f in sorted(glob.glob(H + '/fonts/*.woff2')):
    fam, sub, w, st = re.match(r'(playfair-display|be-vietnam-pro)-(vietnamese|latin-ext|latin)-(\d+)-(\w+)\.woff2', os.path.basename(f)).groups()
    faces += f"@font-face{{font-family:'{'Playfair Display' if fam[0]=='p' else 'Be Vietnam Pro'}';font-style:{st};font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(f)}) format('woff2');unicode-range:{RNG[sub]}}}\n"
mt = lambda n: 'image/png' if IMG[n].endswith('png') else 'image/jpeg'
body = re.sub(r'<aside>[\s\S]*?</aside>', '', html)
body = re.sub(r'src="\{\{([\w-]+)\}\}"', r'data-i="\1"', body); assert '{{' not in body
imgs = json.dumps({n: f'data:{mt(n)};base64,{b64(IMG[n])}' for n in sorted(names | {'lamp'})})
doc = f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,minimum-scale=1"><title>{TITLE}</title><meta name="claude:search" content="Bộ slide tương tác mời bảo tàng hợp tác với HIA. Người xem chuyển trang bằng phím mũi tên, soi hoa văn trống đồng, thử sáu dịch vụ truyền thông tương tác và immersive, đổi nhóm khách và kéo bảng tính phí bản quyền. Tông nâu đồng và vàng, chữ Playfair Display.">
<style>{faces}</style><style>{open(H+"/player.css").read()}</style><style>{css}</style><style>{open(H+"/interactive.css").read()}</style></head>
<body><main id="stage">{body}</main>
<nav id="bar" aria-label="Điều khiển trình chiếu"><button id="b-prev" type="button">Trước</button><button id="b-toc" type="button" aria-haspopup="dialog">1 / {len(SLIDES)}</button><button id="b-next" type="button">Sau</button></nav>
<dialog id="toc" aria-label="Danh sách slide"></dialog>
<script>const IMGS={imgs};document.querySelectorAll('[data-i]').forEach(e=>e.src=IMGS[e.dataset.i]);</script>
<script>{open(H+"/player.js").read()}</script><script>{open(H+"/phong-canh.js").read()+open(H+"/tinh-ve.js").read()+open(H+"/interactive.js").read()}</script></body></html>'''
os.makedirs(R + '/export', exist_ok=True); open(R + '/export/HIA-museum-deck.html', 'w').write(doc)
print(len(SLIDES), 'slide | css', len(css)//1024, 'KB | html', len(doc)//1024, 'KB')

# khung phối cảnh nhúng trong trang dịch vụ, một tệp riêng
pc = open(H + '/phong-canh.html').read().replace('{{js}}', open(H + '/phong-canh.js').read()).replace('{{imgs}}', json.dumps({n: f'data:{mt(n)};base64,{b64(IMG[n])}' for n in ('room', 'lamp', 'drum')}))
open(R + '/export/HIA-phoi-canh-dich-vu.html', 'w').write(pc)
open(R + '/export/HIA-tinh-ve.html', 'w').write(open(H + '/tinh-ve.html').read().replace('{{js}}', open(H + '/tinh-ve.js').read()))
