"""Profile picture for the Hindi page: an eye whose iris is a jet engine's fan, in the brand colours."""
import base64, math, os, sys
from playwright.sync_api import sync_playwright
os.chdir(os.path.dirname(os.path.abspath(__file__))); KIT = '../kit3d'
font = base64.b64encode(open(f'{KIT}/real/deva700.woff2', 'rb').read()).decode()
W = 1080
cx, cy = 540, 455
def pol(r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)
N, r0, r1, sweep = 18, 62, 205, 34
blades = ''
for i in range(N):
    a = i * 360 / N
    w = 360 / N * 0.93
    p = [pol(r0, a), pol((r0 + r1) / 2 * 1.02, a + sweep * .42), pol(r1, a + sweep),
         pol(r1, a + sweep + w), pol((r0 + r1) / 2 * 1.02, a + sweep * .42 + w * 1.0), pol(r0, a + w)]
    f = lambda q: f'{q[0]:.1f} {q[1]:.1f}'
    blades += (f'<path d="M{f(p[0])} Q{f(p[1])} {f(p[2])} A{r1} {r1} 0 0 1 {f(p[3])} Q{f(p[4])} {f(p[5])} A{r0} {r0} 0 0 0 {f(p[0])}Z" fill="url(#b{i % 2})"/>')
# the white swirl painted on a jet engine's nose
sp = []
for k in range(0, 121):
    t = k / 120
    sp.append(pol(8 + 46 * t, -60 + 430 * t))
swirl = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in sp)
eye = f'M95 {cy} Q{cx} {cy-395} 985 {cy} Q{cx} {cy+395} 95 {cy}Z'
def html(word):
    return f'''<style>@font-face{{font-family:D;src:url(data:font/woff2;base64,{font});font-weight:700}}
body{{margin:0;background:#0a1a35}}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">
<defs>
<radialGradient id="bg" cx="50%" cy="42%" r="68%"><stop offset="0" stop-color="#1d4a86"/><stop offset="1" stop-color="#0a1a35"/></radialGradient>
<linearGradient id="b0" gradientUnits="userSpaceOnUse" x1="{cx-200}" y1="{cy-200}" x2="{cx+200}" y2="{cy+200}"><stop offset="0" stop-color="#4fe0cf"/><stop offset="1" stop-color="#1b9c90"/></linearGradient>
<linearGradient id="b1" gradientUnits="userSpaceOnUse" x1="{cx-200}" y1="{cy-200}" x2="{cx+200}" y2="{cy+200}"><stop offset="0" stop-color="#33c4b4"/><stop offset="1" stop-color="#127a72"/></linearGradient>
<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe45c"/><stop offset="1" stop-color="#f5b800"/></linearGradient>
<clipPath id="c"><path d="{eye}"/></clipPath>
<linearGradient id="lid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1a35" stop-opacity=".38"/><stop offset="1" stop-color="#0a1a35" stop-opacity="0"/></linearGradient>
</defs>
<rect width="{W}" height="{W}" fill="url(#bg)"/>
<path d="{eye}" fill="#fff"/>
<g clip-path="url(#c)">
<circle cx="{cx}" cy="{cy}" r="243" fill="url(#ring)"/>
<circle cx="{cx}" cy="{cy}" r="212" fill="#082a3a"/>
{blades}
<circle cx="{cx}" cy="{cy}" r="66" fill="#0a1a35"/>
<path d="{swirl}" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="{cx+88}" cy="{cy-98}" r="30" fill="#fff" opacity=".93"/>
<rect x="95" y="{cy-200}" width="890" height="120" fill="url(#lid)"/>
</g>
<path d="{eye}" fill="none" stroke="#ffd400" stroke-width="26" stroke-linejoin="round"/>
<text x="{cx}" y="905" text-anchor="middle" font-family="D" font-weight="700" font-size="215" fill="#ffd400">{word}</text>
</svg>'''
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': W, 'height': W})
    pg.set_content(html('हिंदी')); pg.wait_for_timeout(400)
    pg.screenshot(path='picture.png')
    # how it looks as a round picture, big and tiny
    import base64 as b6
    d = b6.b64encode(open('picture.png', 'rb').read()).decode()
    pg.set_viewport_size({'width': 900, 'height': 420})
    pg.set_content(f'<body style="margin:0;background:#fff;display:flex;gap:30px;align-items:center;padding:20px">' +
        ''.join(f'<img src="data:image/png;base64,{d}" style="width:{s}px;height:{s}px;border-radius:50%">' for s in (360, 150, 96, 56, 36)) + '</body>')
    pg.wait_for_timeout(300); pg.screenshot(path='/tmp/picture_sizes.png'); b.close()
