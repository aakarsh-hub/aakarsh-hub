"""Cover a wrongly formatted year counter ("2,020") in a finished MP4 with a solid plate that shows the year properly.
Used on 22 Dec for ep24, ep27 and ep28, whose sources are lost. Usage: python3 engine/fix_years.py <out_dir>"""
import os, subprocess, sys
import skia
from engine import font
# name: (year, line under it, first frame, first frame after the old counter is gone, plate box x0 y0 x1 y1)
FIX = {"ep24_goosebumps": ("2020", "HARVARD, IN MICE", 866, 978, (290, 498, 790, 708)),
       "ep27_soda_list": ("2024", "EU LAW", 573, 701, (330, 1040, 750, 1236)),
       "ep28_wrinkly_fingers": ("2013", "NEWCASTLE UNIVERSITY", 765, 868, (220, 1040, 860, 1236))}
def plate(name, png):
    year, sub, _, _, (x0, y0, x1, y1) = FIX[name]
    s = skia.Surface(1080, 1920); c = s.getCanvas(); c.clear(0)
    c.drawRoundRect(skia.Rect(x0, y0, x1, y1), 30, 30, skia.Paint(AntiAlias=True, Color=0xFF14181C))
    for txt, size, y, col in ((year, 120, y0 + 118, 0xFFFFD60A), (sub, 44, y1 - 28, 0xFFFFFFFF)):
        f = font("black", size)
        c.drawString(txt, (x0 + x1) / 2 - f.measureText(txt) / 2, y, f, skia.Paint(AntiAlias=True, Color=col))
    s.makeImageSnapshot().save(png, skia.kPNG)
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, (_, _, a, b, _) in FIX.items():
        png = f"{out}/{name}.png"; plate(name, png)
        for src in (f"videos_2026-12-29/{name}.mp4", f"videos_tt/{name}_tt.mp4"):
            dst = f"{out}/{os.path.basename(src)}"
            fc = (f"[1:v]format=rgba,fade=t=out:st={b/30:.4f}:d=0.1333:alpha=1[p];"
                  f"[0:v][p]overlay=0:0:shortest=1:enable='between(n,{a},{b+5})',format=yuv420p[v]")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-loop", "1", "-framerate", "30", "-i", png,
                            "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium",
                            "-crf", "16", "-movflags", "+faststart", dst], check=True)
