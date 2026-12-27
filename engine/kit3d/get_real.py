"""Free ready-made things for the realistic look: 3D models, photographed places and scanned surfaces from polyhaven.com.
Everything there is CC0: free for commercial use, no credit needed (https://polyhaven.com/license).

  python3 get_real.py find model clock            models, places or surfaces with these words ("model", "place" or "surface"; all words must match)
  python3 get_real.py look model alarm_clock_01   its preview picture -> /tmp/real_<id>.png  (open it before you choose)
  python3 get_real.py get model fire_hydrant      -> real/fire_hydrant/  (also: get place urban_street_04, get surface asphalt_02)
  python3 get_real.py size fire_hydrant           size of every part in metres and the names of the parts (to turn, lift or hide one)

Models and surfaces are 2k and saved as WebP; a place is a sharp 8k photograph plus a small light map. About 2 to 10 MB each: commit what a finished scene uses."""
import io, json, os, struct, sys, time, urllib.parse, urllib.request
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); REAL = os.path.join(H, 'real'); UA = {'User-Agent': 'NeverNoticed-kit3d/1.0'}; KIND = {'model': 'models', 'place': 'hdris', 'surface': 'textures'}; API = 'https://api.polyhaven.com/'


def net(u):
    for k in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(u.replace(' ', '%20'), headers=UA), timeout=120).read()
        except Exception as e:
            if k == 4:
                raise SystemExit(f'could not fetch {u}: {e}')
            time.sleep(2 ** k)


def listing(kind):
    f = f'/tmp/real_{kind}.json'
    if not os.path.exists(f) or time.time() - os.path.getmtime(f) > 86400:
        open(f, 'wb').write(net(API + 'assets?type=' + KIND[kind]))
    return json.load(open(f))


def webp(raw, path, side, q):
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None; im = Image.open(io.BytesIO(raw)).convert('RGB')
    if im.width > side:
        im = im.resize((side, round(im.height * side / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path, 'WEBP', quality=q, method=4)


def get(kind, n):
    f = json.loads(net(API + 'files/' + n)); d = os.path.join(REAL, n); os.makedirs(d, exist_ok=True)
    if kind == 'model':
        g = f['gltf'].get('2k') or f['gltf']['1k']; g = g['gltf']; doc = json.loads(net(g['url']))
        for name, x in g['include'].items():
            raw = net(x['url'])
            if name.lower().endswith(('.jpg', '.png')):
                webp(raw, os.path.join(d, name.rsplit('.', 1)[0] + '.webp'), 2048, 90 if 'nor' in name else 84)
            else:
                os.makedirs(os.path.dirname(os.path.join(d, name)), exist_ok=True); open(os.path.join(d, name), 'wb').write(raw)
        for im in doc.get('images', []):
            im['uri'] = urllib.parse.unquote(im['uri']).rsplit('.', 1)[0] + '.webp'; im.pop('mimeType', None)
        json.dump(doc, open(os.path.join(d, n + '.gltf'), 'w'))
    elif kind == 'surface':
        for k, out, q in (('Diffuse', 'color', 86), ('nor_gl', 'normal', 90), ('Rough', 'rough', 80)):
            if k in f:
                webp(net((f[k].get('2k') or f[k]['1k'])['jpg']['url']), os.path.join(d, out + '.webp'), 2048, q)
    else:
        webp(net(f['tonemapped']['url']), os.path.join(d, 'view.webp'), 8192, 88); open(os.path.join(d, 'light.hdr'), 'wb').write(net(f['hdri']['1k']['hdr']['url']))
    print(f'{n}: {sum(os.path.getsize(os.path.join(a, x)) for a, _, b in os.walk(d) for x in b) / 1e6:.1f} MB in real/{n}')


def size(n):
    d = os.path.join(REAL, n); g = json.load(open(os.path.join(d, n + '.gltf'))); buf = open(os.path.join(d, g['buffers'][0]['uri']), 'rb').read()
    for q in g['nodes']:
        if 'mesh' not in q:
            print(f"  {q.get('name')}: a group"); continue
        lo, hi, tri = np.full(3, 9e9), np.full(3, -9e9), 0
        for p in g['meshes'][q['mesh']]['primitives']:
            a = g['accessors'][p['attributes']['POSITION']]; lo, hi = np.minimum(lo, a['min']), np.maximum(hi, a['max']); tri += g['accessors'][p['indices']]['count'] // 3 if 'indices' in p else a['count'] // 3
        print(f"  {q.get('name')}: {' x '.join(f'{v:.3f}' for v in hi - lo)} m (x, y up, z), from y {lo[1]:.3f} to {hi[1]:.3f}, {tri} triangles" + (f", placed at {[round(v, 3) for v in q['translation']]}" if 'translation' in q else ''))


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('find', 'look', 'get', 'size'):
        raise SystemExit(__doc__)
    if a[0] == 'size':
        size(a[1])
    elif a[0] == 'get':
        get(a[1], a[2])
    elif a[0] == 'look':
        u = listing(a[1])[a[2]]['thumbnail_url']; f = f'/tmp/real_{a[2]}.png'; from PIL import Image; Image.open(io.BytesIO(net(u.replace('width=256', 'width=768').replace('height=256', 'height=768')))).convert('RGB').save(f); print(f)
    else:
        hit = [(v.get('download_count', 0), k, v) for k, v in listing(a[1]).items() if all(w.lower() in (k + ' ' + v['name'] + ' ' + ' '.join(v.get('tags', []) + v.get('categories', []))).lower() for w in a[2:])]
        for _, k, v in sorted(hit, key=lambda x: -x[0])[:40]:
            print(f"  {k:38s} {v.get('description', '')[:130]}")
        print(len(hit), 'found')
