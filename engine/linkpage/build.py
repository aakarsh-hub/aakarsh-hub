# Writes index.html next to this file. Pictures live in imgs.json (webp data URIs, 560x700).
import json, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(os.path.join(HERE, 'imgs.json')))
TAG = 'nevernotice03-21'
cards = [
 ('zip', 'Why does your zipper keep falling down?',
  "There's a lock inside the slider. Lift the tab and a tiny pin pulls out; leave it flat and the pin drops between the teeth, so the zip stays up.",
  'Haraqi zip repair kit with spare sliders, 105 pieces', 'B0BV9F6NK3'),
 ('floor', 'Why do wooden floors have a gap at the wall?',
  "Wood soaks up moisture from the air and swells. The gap gives the whole floor room to grow. Without it, the only way out is up.",
  'Wolfcraft floor fitting kit with spacers, 22 pieces', 'B001CBW3YC'),
 ('milk', 'Why do milk jugs have a dent?',
  "It's not a spoil alarm. The dent stiffens the thin plastic wall, and its size lets the dairy fine-tune how much each jug holds.",
  'HEFTMAN glass milk bottles, 1 litre, set of 3', 'B0DB2BMRWV'),
 ('soda', 'Why do soda bottles have bumps on the bottom?',
  "Fizz pushes out in every direction, so the strongest bottom is round. A round bottom rolls, so the bumps turn it into five little feet.",
  'SodaStream reusable bottles, 1 litre, pack of 2', 'B0B88HVF3Y'),
 ('sink', 'Why does your sink have a second hole?',
  "It's the overflow. Leave the tap running and the water slips down a hidden channel instead of onto your floor. It also lets air in, so the basin drains more easily.",
  'AUMUA sink overflow cleaning brushes, pack of 2', 'B08NWTZH9R'),
 ('ws_dots', 'Why does your windscreen have black dots?',
  "It's a baked-on ceramic called frit. It gives the glue something to grip, blocks the UV that would destroy that glue, and the dots fade the edge so the glass heats evenly.",
  'EcoNour windscreen frost cover', 'B07K6YKZBK'),
 ('screws', 'Why are there so many kinds of screws?',
  "Each new head fixes the last one's problem: flat heads slip out, Phillips strips when you push, square heads grip better and Torx almost never strips.",
  'JOREST precision screwdriver set', 'B0D2HGJFL2'),
 ('padlock', 'Why does your padlock have a second hole?',
  "It's a drain. Rain runs straight out instead of rusting the pins or freezing inside, and it's the perfect spot for a drop of oil.",
  'ABUS 145/40 combination padlock', 'B003KIYBY0'),
 ('towel', 'Why does your towel have a flat strip?',
  "It's a dobby border, woven flat with no loops so it can't stretch. It holds the towel's shape in the wash and gives you a line to fold along.",
  'Utopia Towels 8-piece cotton set', 'B00GQP0XTQ'),
 ('keyboard', 'Why do F and J have tiny bumps?',
  "Your index fingers rest on them, so all eight fingers find their place without looking. It's why the 5 on a number pad has one too.",
  'Logitech MK270 wireless keyboard and mouse', 'B00CL6353A'),
 ('sidemirror', 'Why are objects closer than they appear?',
  "The mirror is curved on purpose so you can see your blind spot. The curve shrinks everything, so that car is nearer than it looks.",
  'Ampper blind spot mirrors', 'B07BVZVCWF'),
 ('pencil', "Why aren't pencils round?",
  "Six flat sides stop it rolling off the desk, give each gripping finger a flat spot, and hexagons pack with zero gaps in the factory.",
  'Amazon Basics HB pencils, pack of 12', 'B09RB6YJLL'),
 ('tape', 'Why is the hook on your tape measure loose?',
  "It slides exactly its own thickness, so hooking an edge and pushing against a wall both measure exactly right.",
  'Stanley Tylon 5 m tape measure', 'B000Y8W54C'),
]
follow = [('YouTube', 'https://www.youtube.com/@nevernoticed_daily'),
          ('TikTok', 'https://www.tiktok.com/@nevernoticed.daily'),
          ('Instagram', 'https://www.instagram.com/nevernoticed.daily'),
          ('Facebook', 'https://www.facebook.com/689235077607582')]
e = html.escape
card_html = ''.join(f'''
<article class="card">
 <div class="pic"><img src="{I[k]}" alt="" loading="lazy"><h3>{e(q)}</h3></div>
 <button class="reveal" aria-expanded="false">Tap for the secret</button>
 <div class="ans" hidden>
  <p>{e(a)}</p>
  <a class="buy" href="https://www.amazon.co.uk/dp/{asin}?tag={TAG}" rel="sponsored nofollow noopener" target="_blank">
   <span class="lbl">Ad · Amazon UK</span><span class="pn">{e(p)}</span><span class="go">See it on Amazon</span></a>
 </div>
</article>''' for k, q, a, p, asin in cards)
fol = ''.join(f'<a class="f" href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in follow)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Never Noticed</title>
<meta name="claude:search" content="A link-in-bio page for the Never Noticed short-video channel. Visitors pick a channel to follow and tap cards that reveal the hidden reason behind everyday objects, each with a link to a matching product on Amazon UK. Dark navy page with a teal clay mascot and yellow buttons, like a Linktree or creator shop page.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--bg:#0b1e3a;--panel:#13294d;--ink:#f4f6fb;--dim:#a9b6cf;--yel:#ffd400;--teal:#3cc2b4}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Archivo,system-ui,sans-serif;overflow-x:clip}}
a{{color:inherit}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>
<style>
.hero{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;gap:8px;max-width:1040px;margin:0 auto;padding:28px 20px 8px}}
.hero img{{width:100%;max-width:420px;justify-self:center;border-radius:28px;background:radial-gradient(circle at 50% 40%,#1d4a7a,transparent 70%)}}
h1{{font-weight:900;font-size:clamp(38px,8vw,64px);line-height:1;margin:0 0 12px;letter-spacing:-.01em}}
h1 b{{display:block;color:var(--yel)}}
.lead{{font-size:18px;color:var(--dim);margin:0 0 20px;max-width:34ch}}
.fol{{display:flex;flex-wrap:wrap;gap:10px}}
.f{{text-decoration:none;font-weight:700;padding:12px 18px;min-height:44px;border-radius:999px;background:var(--panel);border:1px solid #284a7d}}
.f:first-child{{background:var(--yel);color:#0b1e3a;border-color:var(--yel)}}
.f:focus-visible,.reveal:focus-visible,.buy:focus-visible{{outline:3px solid var(--teal);outline-offset:3px}}
@media(max-width:640px){{.hero{{grid-template-columns:1fr;text-align:center;padding-top:20px}}.hero img{{max-width:240px;order:-1}}.lead{{margin-inline:auto}}.fol{{justify-content:center}}}}
</style>
<header class="hero">
 <div>
  <h1>Never Noticed<b>everyday secrets</b></h1>
  <p class="lead">Things you've seen a thousand times, explained in under a minute. A new one every day.</p>
  <nav class="fol" aria-label="Follow Never Noticed">{fol}</nav>
 </div>
 <img src="{I['nev']}" alt="Nev, the Never Noticed mascot: a small teal clay figure in a yellow hoodie">
</header>
<style>
.shop{{max-width:1040px;margin:0 auto;padding:28px 20px 40px}}
.shop h2{{font-weight:900;font-size:clamp(28px,5vw,40px);line-height:1.05;margin:0 0 6px}}
.note{{color:var(--dim);font-size:14px;margin:0 0 20px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px}}
.card{{background:var(--panel);border-radius:22px;overflow:hidden;display:flex;flex-direction:column}}
.pic{{position:relative;aspect-ratio:4/5}}
.pic img{{width:100%;height:100%;object-fit:cover;display:block}}
.pic h3{{position:absolute;inset:auto 0 0 0;margin:0;padding:40px 16px 14px;font-weight:900;font-size:21px;line-height:1.15;background:linear-gradient(transparent,rgba(5,14,30,.92) 55%)}}
.reveal{{margin:14px;min-height:48px;border:0;border-radius:14px;background:var(--yel);color:#0b1e3a;font:700 16px Archivo,system-ui,sans-serif;cursor:pointer}}
.ans{{padding:0 16px 16px}}
.ans p{{margin:4px 0 14px}}
.buy{{display:grid;gap:2px;text-decoration:none;padding:14px 16px;border-radius:14px;border:2px solid var(--teal)}}
.buy .lbl{{font-size:13px;color:var(--teal);font-weight:700}}
.buy .pn{{font-weight:700}}
.buy .go{{color:var(--yel);font-weight:700}}
.buy .go::after{{content:" →"}}
footer{{max-width:1040px;margin:0 auto;padding:0 20px 40px;color:var(--dim);font-size:14px}}
</style>
<main class="shop">
 <h2>Tap a card, learn the secret</h2>
 <p class="note">Behind each card is the answer, and a product that goes with it. Those links are adverts: as an Amazon Associate I earn from qualifying purchases.</p>
 <div class="grid">{card_html}
 </div>
</main>
<footer>
 <p>As an Amazon Associate I earn from qualifying purchases. Product links go to Amazon UK; prices and availability are shown there. Videos are made with AI animation tools; every fact is checked against reliable sources.</p>
</footer>
<script>
{{
 for (const b of document.querySelectorAll('.reveal')) b.addEventListener('click', () => {{
  const a = b.nextElementSibling; a.hidden = false; b.hidden = true; b.setAttribute('aria-expanded','true');
 }});
}}
</script>
</body></html>'''
open(os.path.join(HERE, 'index.html'), 'w').write(page)
print(len(page)//1024, 'KB')
