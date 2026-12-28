"""The 16:9 picture for a long compilation (28 Dec 2026): three things from the video with the same riddle, a red ring round every riddle, at most four words, Nev in the corner.

  python3 thumb_long.py out.jpg "WHY THE " "HOLE?" \\
      ../img3/chair.jpg@578,1100,.77,1.0 ../img3/padlock.jpg@760,1130,.80,1.45 ../img3/converse.jpg@592,1236,.84,1.1 \\
      --ring 344,362,92 1141,376,72 1470,402,92 1742,402,92

file@x,y,zoom,brightness: this point of the picture lands in the middle of its panel, 360 (370, 400) from the top. The ring numbers are x, y, radius in the finished 1920 x 1080 picture: draw once without rings, look, then set them.
White words first, then yellow ones. Keep the lower right corner free: YouTube puts the length there. Look at the result at 320 x 180 as well: that is how most people see it."""
import argparse, os
import cv2, numpy as np, skia
W, H = 1920, 1080; HERE = os.path.dirname(os.path.abspath(__file__))
CUBIC = skia.SamplingOptions(skia.CubicResampler.Mitchell())


def nev(p):                                          # cut Nev out of his grey reference picture
    b = cv2.imread(p); m = np.full(b.shape[:2], cv2.GC_PR_BGD, np.uint8); fg = cv2.cvtColor(b, cv2.COLOR_BGR2HSV)[..., 1] > 110
    m[fg] = cv2.GC_FGD; m[cv2.dilate(fg.astype(np.uint8), np.ones((121, 121), np.uint8)) == 0] = cv2.GC_BGD
    cv2.grabCut(b, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
    n, l, s, _ = cv2.connectedComponentsWithStats(a); a = np.where(l == 1 + np.argmax(s[1:, 4]), 255, 0).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cs, _ = cv2.findContours(a, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); a = np.zeros_like(a); cv2.drawContours(a, cs, -1, 255, -1); a = cv2.GaussianBlur(cv2.erode(a, np.ones((3, 3), np.uint8)), (5, 5), 0)
    o = cv2.cvtColor(b, cv2.COLOR_BGR2RGBA); o[..., :3] = (o[..., :3].astype(np.uint16) * a[..., None] // 255).astype(np.uint8); o[..., 3] = a
    return skia.Image.fromarray(o.copy(), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)


def panel(c, spec, poly, tx, ty):
    f, q = spec.split('@'); x, y, z, b = ([float(v) for v in q.split(',')] + [1.0])[:4]; a = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGBA); c.save(); path = skia.Path(); path.addPoly([skia.Point(*k) for k in poly], True)
    c.clipPath(path, doAntiAlias=True); c.translate(tx, ty); c.scale(z, z); c.translate(-x, -y); b *= 1.08
    c.drawImage(skia.Image.fromarray(a.copy(), skia.kRGBA_8888_ColorType), 0, 0, CUBIC, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([b, 0, 0, 0, 0, 0, b, 0, 0, 0, 0, 0, b, 0, 0, 0, 0, 0, 1, 0]))); c.restore()


def main():
    A = argparse.ArgumentParser(); A.add_argument('out'); A.add_argument('white'); A.add_argument('yellow'); A.add_argument('pics', nargs=3); A.add_argument('--ring', nargs='*', default=[]); A.add_argument('--no-nev', action='store_true'); o = A.parse_args()
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.ColorBLACK); k = 46
    P = [[(0, 0), (640 + k, 0), (640 - k, H), (0, H)], [(640 + k, 0), (1280 + k, 0), (1280 - k, H), (640 - k, H)], [(1280 + k, 0), (W, 0), (W, H), (1280 - k, H)]]
    for spec, poly, at in zip(o.pics, P, ((340, 360), (1078, 370), (1600, 400))):
        panel(c, spec, poly, *at)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, 560), skia.Point(0, H)], [skia.ColorSetA(skia.ColorBLACK, 0), skia.ColorSetA(skia.ColorBLACK, 215)])))
    for x in (640, 1280):
        c.drawLine(x + k, 0, x - k, H, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, StrokeWidth=14))
    for r in o.ring:
        x, y, q = (float(v) for v in r.split(','))
        for w, col in ((26, skia.ColorSetA(skia.ColorBLACK, 110)), (16, skia.Color(255, 45, 35))):
            c.drawCircle(x, y, q, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=col))
    if not o.no_nev:
        c.save(); c.translate(205, 1150); c.rotate(8); c.scale(.62, .62); c.translate(-576, -1100)
        c.drawImage(nev(os.path.join(HERE, 'img/nev_ref.jpg')), 0, 0, CUBIC, skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.DropShadow(0, 0, 26, 26, skia.ColorSetA(skia.ColorBLACK, 190)))); c.restore()
    x0, x1 = (60, 1860) if o.no_nev else (390, 1870); size = 212
    F = lambda z: skia.Font(skia.Typeface.MakeFromName('Inter', skia.FontStyle(900, 5, skia.FontStyle.kUpright_Slant)), z)
    size = min(size, size * (x1 - x0) / (F(size).measureText(o.white) + F(size).measureText(o.yellow))); f = F(size); a, b = f.measureText(o.white), f.measureText(o.yellow); x = (x0 + x1 - a - b) / 2
    for st in (True, False):
        for t, q, col in ((o.white, x, skia.ColorWHITE), (o.yellow, x + a, skia.Color(255, 212, 0))):
            p = skia.Paint(AntiAlias=True, Color=skia.ColorBLACK if st else col)
            if st:
                p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(size * .17); p.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawString(t, q, 905, f, p)
    s.makeImageSnapshot().save(o.out, skia.kJPEG, 90); print(o.out, os.path.getsize(o.out))


if __name__ == '__main__':
    main()
