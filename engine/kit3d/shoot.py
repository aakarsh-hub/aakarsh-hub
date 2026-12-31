"""Draws a 3D scene in a headless browser. Used by make3d.py; run that instead."""
import base64, functools, glob, http.server, io, json, os, subprocess, sys, threading, time
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
ENC = ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


def chrome(p):
    """The browser Playwright expects, or any Chromium already on the machine."""
    if os.path.exists(p.chromium.executable_path):
        return None
    for pat in ('/opt/pw-browsers/chromium-*/chrome-linux*/chrome', os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome'),
                '/usr/bin/chromium*', '/usr/bin/google-chrome*'):
        hit = sorted(glob.glob(pat))
        if hit:
            return hit[-1]
    raise SystemExit('No Chromium found: run  python3 -m playwright install chromium')


def open_scene(p, name, data=None, q=1):
    b = p.chromium.launch(args=ARGS, executable_path=chrome(p))
    pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    errs = []
    pg.on('console', lambda m: errs.append(m.text[:600]) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
    pg.on('pageerror', lambda e: errs.append(str(e)[:600]))
    j = os.path.join(ROOT, 'scenes', name + '.json'); pic = json.load(open(j, encoding='utf-8')).get('picture') if os.path.exists(j) else None      # "picture": another narration over a picture that exists
    pg.goto(f'http://127.0.0.1:{serve()}/stage.html?scene={pic or name}' + (f'&v={name}' if pic else '') + (f'&data={data}' if data else '') + (f'&q={q}' if q != 1 else ''))
    pg.wait_for_function('window.ready||window.failed', timeout=90000)
    if pg.evaluate('window.failed||""'):
        raise SystemExit(f'Scene "{name}" failed to start: ' + pg.evaluate('window.failed') + '\n' + '\n'.join(errs[:3]))
    return b, pg, errs


def grab(pg, t, plain=False):
    return base64.b64decode(pg.evaluate(f'frame({t},{str(plain).lower()})').split(',', 1)[1])


def stills(name, times, cols=6, width=300, out=None, plain=False):
    from PIL import Image, ImageDraw
    h = round(width * 16 / 9)
    with sync_playwright() as p:
        b, pg, errs = open_scene(p, name)
        sheet = Image.new('RGB', (cols * width, -(-len(times) // cols) * h))
        d = ImageDraw.Draw(sheet)
        t0 = time.time()
        for i, t in enumerate(times):
            im = Image.open(io.BytesIO(grab(pg, t, plain))).resize((width - 4, h - 4), Image.LANCZOS)
            x, y = (i % cols) * width, (i // cols) * h
            sheet.paste(im, (x, y))
            d.text((x + 6, y + 4), f'{t:.2f}', fill='#ff0')
        out = out or os.path.join(ROOT, 'out', name, 'stills.jpg')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        sheet.save(out, quality=88)
        b.close()
    for e in dict.fromkeys(errs):
        print('PAGE ERROR:', e)
    print(f'{len(times)} stills, {(time.time() - t0) / len(times):.2f} s each -> {out}')


def segment(name, a, z, path, fps=30, q=1, plain=False, words=False):
    """Frames a..z-1 to one file. Written under a temporary name, so a stopped render never leaves a half file that looks finished."""
    tmp = path[:-4] + '.part' + path[-4:]
    with sync_playwright() as p:
        b, pg, errs = open_scene(p, name, q=q)
        ff = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'png' if words else 'mjpeg', '-framerate', str(fps), '-i', '-', *(['-c:v', 'copy'] if words else ENC), tmp],
                              stdin=subprocess.PIPE)
        for i in range(a, z):
            ff.stdin.write(base64.b64decode(pg.evaluate(f'words({i / fps})').split(',', 1)[1]) if words else grab(pg, i / fps, plain))
        ff.stdin.close()
        ok = ff.wait() == 0 and not errs
        b.close()
    for e in dict.fromkeys(errs):
        print('PAGE ERROR:', e)
    if ok:
        os.replace(tmp, path)
    return ok


if __name__ == '__main__':          # worker:  python3 shoot.py <scene> [--draft | --plain | --words] <first frame> <end frame> <file.mp4> [...]
    n = sys.argv[1]
    jobs = [x for x in sys.argv[2:] if x[:2] != '--']
    how = dict(fps=10, q=.5) if '--draft' in sys.argv else dict(plain='--plain' in sys.argv, words='--words' in sys.argv)
    bad = 0
    for i in range(0, len(jobs), 3):
        if not segment(n, int(jobs[i]), int(jobs[i + 1]), jobs[i + 2], **how):
            bad += 1
    sys.exit(1 if bad else 0)
