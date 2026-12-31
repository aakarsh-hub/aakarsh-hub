"""Puts the list title of the picture videos (white line, yellow line) and a follow line on a FINISHED 3D video, without drawing the scene again.

  python3 cover.py <name> "3 HIDDEN THINGS" "ON YOUR STREET" 1.7 2.95 --at 2.4 [--follow "FOLLOW FOR MORE HIDDEN THINGS"] [--y 380] [--size 84] [--wait .8]

New videos don't need this file: set K.title and K.follow in the scene (see README, "The title").
It works on out/<name>/silent.mp4 and sound.wav (the pieces before the last encode), so nothing gets worse.
--wait = the yellow line comes this many seconds after the white one (when it gives away the last word of the hook).
--at = the second that becomes the cover (Instagram/TikTok thumbnailOffset, Facebook videoCoverMilliseconds; out/<name>/cover.jpg is for YouTube).
--follow covers the old follow line, so it must be at least as long as the old one ("FOLLOW FOR EVERYDAY SECRETS").
Result: out/<name>/<name>_c.mp4 and out/<name>/cover.jpg

A 3D video that isn't a list has no title in the film. Its cover picture gets one: python3 cover.py zipper "WHY ZIPPERS" "HAVE THIS PIN" 0 0 --at 1.4 --still [--video path]
takes that second from the finished video, puts the two lines on it and writes only out/<name>/cover.jpg (1080 x 1920, for YouTube and Facebook).
With --still: --clean draws that second again without captions and labels (no second text under the title); --down 240 moves the picture down by that many
pixels and stretches its top 100 rows (sky, wall, pole) over the gap, so the title doesn't stand on the thing itself (30 Dec 2026, traffic lights).
Hindi covers: write the two lines in Devanagari, the rest is the same (31 Dec 2026)."""
import argparse, json, os, shutil, subprocess
import skia
ROOT = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
P = lambda n, *a: os.path.join(ROOT, 'out', n, *a)
cl = lambda x: max(0.0, min(1.0, x))
pr = lambda t, a, b: cl((t - a) / max(1e-6, b - a))
out3 = lambda k: 1 - (1 - k) ** 3
ss = lambda t, a, b: (lambda k: k * k * (3 - 2 * k))(pr(t, a, b))


def back(t, a, b):                                   # the same curve as in kit.js
    k = pr(t, a, b) - 1; return 1 + 2.70158 * k ** 3 + 1.70158 * k * k


def face(weight):
    return skia.Typeface.MakeFromName('Inter', skia.FontStyle(weight, skia.FontStyle.kNormal_Width, skia.FontStyle.kUpright_Slant))


def png(draw, path):
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); draw(c); s.makeImageSnapshot().save(path, skia.kPNG)


def title(c, l1, l2, q, left, y, size, wait=0):     # q = seconds since it came, left = seconds until it goes, wait = the yellow line comes this much later
    for j, (s, col) in enumerate(((l1, '#FFFFFF'), (l2, '#FFD400'))):
        k = q - j * wait; a = pr(k, 0, .10) * (1 - pr(-left, -.18, 0)); pop = 1 + .12 * (1 - out3(pr(k, 0, .25)))
        if a <= 0:
            continue
        f = skia.Font(face(900), size); w = f.measureText(s); z = min(1, 960 / max(1, w)); c.save(); c.translate(W / 2, y); c.scale(pop, pop); c.translate(0, j * size * 1.12); c.scale(z, z)
        for style, kw in (('stroke', dict(Style=skia.Paint.kStroke_Style, StrokeWidth=size * .2, StrokeJoin=skia.Paint.kRound_Join)), ('fill', {})):
            p = skia.Paint(AntiAlias=True, Color=skia.ColorSetA(0xFF000000 if style == 'stroke' else int('FF' + col[1:], 16), int(255 * a)), **kw); c.drawString(s, -w / 2, 0, f, p)
        c.restore()


def title_hi(c, l1, l2, y, size):
    """The same two lines in Hindi. The browser draws them, because Hindi letters have to be joined (skia's drawString puts them side by side)"""
    import base64, shoot
    from playwright.sync_api import sync_playwright
    font = base64.b64encode(open(os.path.join(ROOT, 'real', 'deva700.woff2'), 'rb').read()).decode()
    js = """async ([f,a,b,y,size,W,H])=>{const F=new FontFace('Deva','url(data:font/woff2;base64,'+f+')');await F.load();document.fonts.add(F);const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');
      const lines=[[a,'#fff'],[b,'#ffd400']],one=(s,col,j,how)=>{g.save();g.font=`700 ${size}px Deva`;g.translate(W/2,y+j*size*1.30);const z=Math.min(1,960/g.measureText(s).width);g.scale(z,z);g.textAlign='center';g.lineJoin='round';g.lineWidth=size*.2;g.strokeStyle='#000';g.fillStyle=col;g[how](s,0,0);g.restore()};
      ['strokeText','fillText'].forEach(how=>lines.forEach(([s,col],j)=>one(s,col,j,how)));return c.toDataURL('image/png')}"""
    with sync_playwright() as p:
        b = p.chromium.launch(args=shoot.ARGS, executable_path=shoot.chrome(p)); pg = b.new_page(); pg.goto('about:blank'); x = pg.evaluate(js, [font, l1, l2, y, size, W, H]); b.close()
    c.drawImage(skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(base64.b64decode(x.split(',', 1)[1]))), 0, 0)


def follow(c, s, t, a, b):                           # drawn exactly over the old one: same place, same growth, a little wider
    p = max(back(t, a - .04, a + .26), back(t, a, a + .3))      # never smaller than the old one
    if p <= .02:
        return
    f = skia.Font(face(800), 40); w = f.measureText(s); m = f.getMetrics(); c.save(); c.translate(520, 1282); c.scale(p, p); al = cl(p) * (1 - pr(t, b - .03, b + .09))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2 - 32, -37, w / 2 + 32, 37), 37, 37)
    c.drawRRect(r, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(0xFF000000, int(115 * al)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8)))
    c.drawRRect(r, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(0xFFFFD21F, int(255 * al)))); c.drawString(s, -w / 2, 2 + 14.6, f, skia.Paint(AntiAlias=True, Color=skia.ColorSetA(0xFF10141C, int(255 * al)))); c.restore()


def main():
    A = argparse.ArgumentParser(); A.add_argument('name'); A.add_argument('l1'); A.add_argument('l2'); A.add_argument('t0', type=float); A.add_argument('t1', type=float)
    A.add_argument('--at', type=float, required=True); A.add_argument('--follow'); A.add_argument('--y', type=float, default=380); A.add_argument('--size', type=float, default=84); A.add_argument('--wait', type=float, default=0); A.add_argument('--still', action='store_true'); A.add_argument('--video'); A.add_argument('--clean', action='store_true'); A.add_argument('--down', type=int, default=0); o = A.parse_args()
    if o.still:
        os.makedirs(P(o.name), exist_ok=True); src = o.video or P(o.name, o.name + '.mp4'); one = P(o.name, 'still.png')
        if o.clean:
            import shoot
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                b, pg, errs = shoot.open_scene(p, o.name); open(one, 'wb').write(shoot.grab(pg, o.at, True)); b.close()
        else:
            subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{o.at}', '-i', src, '-frames:v', '1', '-vf', f'scale={W}:{H}', one], check=True)
        f = skia.Surface(W, H); c = f.getCanvas(); im = skia.Image.open(one)
        if o.down:
            c.drawImageRect(im, skia.Rect.MakeLTRB(0, 0, W, 100), skia.Rect.MakeLTRB(0, 0, W, 100 + o.down), skia.SamplingOptions(skia.FilterMode.kLinear))
            c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 100 + o.down, W, H)); c.drawImage(im, 0, o.down); c.restore()
        else:
            c.drawImage(im, 0, 0)
        (title_hi(c, o.l1, o.l2, o.y, o.size) if any('\u0900' <= x <= '\u097f' for x in o.l1 + o.l2) else title(c, o.l1, o.l2, 9, 9, o.y, o.size)); f.makeImageSnapshot().save(P(o.name, 'cover.jpg'), skia.kJPEG, 92); os.remove(one)
        return print(P(o.name, 'cover.jpg'))
    d = json.load(open(os.path.join(ROOT, 'data', o.name + '.json'))); dur = d['dur'] if 'dur' in d else d['duration']; n = o.name
    tmp = P(n, 'cover'); shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp); f0, f1 = round(o.t0 * FPS), round(o.t1 * FPS)
    for i in range(f0, f1 + 1):
        png(lambda c: title(c, o.l1, o.l2, (i - f0) / FPS, (f1 - i) / FPS, o.y, o.size, o.wait), f'{tmp}/t{i - f0:04d}.png')
    ins, flt, last = ['-i', P(n, 'silent.mp4'), '-framerate', str(FPS), '-i', f'{tmp}/t%04d.png'], [f"[1]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,setpts=PTS+{f0 / FPS:.6f}/TB[a]", "[0][a]overlay=eof_action=pass[v]"], '[v]'
    if o.follow:
        a = d['lines'][-1]['start'] - .05; b = dur - .18; g0 = int((a - .04) * FPS); N = round(dur * FPS)
        for i in range(g0, N):
            png(lambda c: follow(c, o.follow, i / FPS, a, b), f'{tmp}/f{i - g0:04d}.png')
        ins += ['-framerate', str(FPS), '-i', f'{tmp}/f%04d.png']; flt += [f"[2]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,setpts=PTS+{g0 / FPS:.6f}/TB[b]", "[v][b]overlay=eof_action=pass[w]"]; last = '[w]'
    out = P(n, n + '_c.mp4'); k = ins.count('-i')
    enc = ['-c:v', 'libx264', '-crf', '20', '-preset', 'slow', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *ins, '-i', P(n, 'sound.wav'), '-filter_complex', ';'.join(flt), '-map', last, '-map', f'{k}:a', *enc, '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{o.at}', '-i', out, '-frames:v', '1', '-q:v', '2', P(n, 'cover.jpg')], check=True); shutil.rmtree(tmp)
    print(out, os.path.getsize(out), P(n, 'cover.jpg'))


if __name__ == '__main__':
    main()
