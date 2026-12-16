# Long-form compilation (v14, 16 Dec 2026): turns finished vertical videos into one 16:9 YouTube video for watch hours.
# Each segment = the TikTok-style cut of a Short (no badge / end card), centred at full height over a blurred, darkened
# copy of itself, with a side panel: "#n" on the left, the question on the right. Writes <out>.mp4 and <out>_chapters.txt
# (YouTube chapter lines). Usage:
#   python3 build_long.py out/long_name "Title for the intro" base1:"Question one?" base2:"Question two?" ...
# A base whose out/<base>_tt.mp4 is missing is rendered first with build_tt.py.
import os, sys, subprocess, textwrap, skia, engine

W, H = 1920, 1080
YEL, WHT = "#FFD400", "#FFFFFF"

def panel(path, n, total, question, series_title):
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    def text(s, x, y, size, col, weight="black", align="c"):
        f = engine.font(weight, size)
        w = f.measureText(s)
        x0 = x - w / 2 if align == "c" else x
        st = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=size * 0.16, StrokeJoin=skia.Paint.kRound_Join)
        c.drawString(s, x0, y, f, st)
        c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color=skia.Color4f.FromColor(skia.Color(*bytes.fromhex(col[1:])))))
    # left panel: number
    text(f"#{n}", 330, 560, 190, YEL)
    text(f"OF {total}", 330, 640, 44, WHT, "semi")
    # right panel: the question, wrapped
    lines = textwrap.wrap(question.upper(), 16)[:5]
    y0 = 540 - (len(lines) - 1) * 40
    for i, ln in enumerate(lines):
        text(ln, 1590, y0 + i * 80, 64, WHT if i < len(lines) - 1 or len(lines) == 1 else YEL)
    text(series_title.upper(), 1590, 980, 30, WHT, "semi")
    text("NEVER NOTICED", 330, 980, 30, YEL, "semi")
    surf.makeImageSnapshot().save(path, skia.kPNG)

def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

def main():
    out, title, items = sys.argv[1], sys.argv[2], sys.argv[3:]
    os.makedirs("long_tmp", exist_ok=True)
    segs, chapters, t = [], [], 0.0
    for n, it in enumerate(items, 1):
        base, q = it.split(":", 1)
        src = f"out/{base}_tt.mp4"
        if not os.path.exists(src):
            subprocess.run([sys.executable, "build_tt.py", base], check=True)
        png = f"long_tmp/p{n:02d}.png"
        panel(png, n, len(items), q, title)
        seg = f"long_tmp/s{n:02d}.mp4"
        fc = ("[0:v]split[a][b];"
              "[a]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=12:2,"
              "scale=1920:1080,eq=brightness=-0.18:saturation=0.8[bg];"
              "[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0[v1];[v1][1:v]overlay=0:0,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-i", png, "-filter_complex", fc,
                        "-map", "[v]", "-map", "0:a", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", seg], check=True)
        segs.append(seg)
        m, s = divmod(int(round(t)), 60)
        chapters.append(f"{m}:{s:02d} {q}")
        t += dur(seg)
    with open("long_tmp/list.txt", "w") as f:
        f.writelines(f"file '{os.path.abspath(s)}'\n" for s in segs)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", "long_tmp/list.txt",
                    "-c", "copy", "-movflags", "+faststart", out + ".mp4"], check=True)
    chapters[0] = "0:00 " + chapters[0].split(" ", 1)[1]          # YouTube chapters must start at 0:00
    open(out + "_chapters.txt", "w").write("\n".join(chapters) + "\n")
    print(out + ".mp4", round(t, 1), "s")

if __name__ == "__main__":
    main()
