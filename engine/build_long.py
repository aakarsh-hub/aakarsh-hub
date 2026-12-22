# Long-form compilation (v14, 16 Dec 2026): turns finished vertical videos into one 16:9 YouTube video for watch hours.
# Each segment = the TikTok-style cut of a Short (no badge / end card), centred at full height over a blurred, darkened
# copy of itself, with a side panel: "#n" on the left, the question on the right. Writes <out>.mp4 and <out>_chapters.txt
# (YouTube chapter lines). Usage:
#   python3 build_long.py out/long_name "Title for the intro" base1:"Question one?" base2:"Question two?" ...
# A base whose out/<base>_tt.mp4 is missing is rendered first with build_tt.py.
# Spoken introduction and connecting lines (22 Dec 2026): add `--lines vo/long_name`. That folder holds lines.txt (one line of
# text per row: row 1 = the two-sentence introduction, row n+1 = the line said between part n and part n+1) and the matching
# voice files l0.mp3, l1.mp3, ... Each one becomes a short card over the blurred opening of the next part. A row without a
# voice file gets no card. YouTube doesn't pay for clips that are simply glued together, so every compilation uses this.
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

def card(src, line, mp3, out, first=False):
    # a spoken line as big text over the next part's opening, drifting slowly so that nothing stands still
    png = out[:-4] + ".png"
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.clear(skia.ColorTRANSPARENT)
    size = 84 if len(line) < 70 else 68
    f = engine.font("black", size)
    lines = textwrap.wrap(line, 34 if size == 84 else 42)
    lh = size * 1.22
    y = H / 2 - (len(lines) - 1) * lh / 2 + size * 0.35
    st = skia.Paint(AntiAlias=True, Color=skia.Color(0, 0, 0), Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.16,
                    StrokeJoin=skia.Paint.kRound_Join)
    for ln in lines:
        x = W / 2 - f.measureText(ln) / 2
        c.drawString(ln, x, y, f, st)
        c.drawString(ln, x, y, f, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255)))
        y += lh
    f2 = engine.font("semi", 34)
    c.drawString("NEVER NOTICED", W / 2 - f2.measureText("NEVER NOTICED") / 2, 990, f2,
                 skia.Paint(AntiAlias=True, Color=skia.Color(255, 212, 0)))
    surf.makeImageSnapshot().save(png, skia.kPNG)
    d = round(dur(mp3) + 0.6, 2)
    n = int(d * 30) + 1
    fc = (f"[0:v]scale=480:270:force_original_aspect_ratio=increase,crop=480:270,boxblur=14:2,scale=2304:1296,"
          f"eq=brightness=-0.22:saturation=0.85,setsar=1,crop=1920:1080:x='(iw-1920)/2+40*sin(n/90)':y='(ih-1080)/2+n*0.25'[bg];"
          f"[bg][1:v]overlay=0:0,format=yuv420p[v];"
          f"[2:a]loudnorm=I=-14:TP=-1.5,adelay=250:all=1,apad=whole_dur={d}[a]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", src, "-i", png, "-i", mp3, "-filter_complex", fc,
                    "-map", "[v]", "-map", "[a]", "-frames:v", str(n), "-t", str(d), "-r", "30", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out], check=True)
    return out

def main():
    args, lines_dir = sys.argv[1:], None
    if "--lines" in args:
        i = args.index("--lines")
        lines_dir = args[i + 1]
        del args[i:i + 2]
    out, title, items = args[0], args[1], args[2:]
    says = [l.strip() for l in open(os.path.join(lines_dir, "lines.txt")) if l.strip()] if lines_dir else []
    if lines_dir and len(says) != len(items):
        sys.exit(f"lines.txt has {len(says)} rows but there are {len(items)} parts: one introduction plus one line between parts")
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
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", seg], check=True)
        segs.append(seg)
        m, s = divmod(int(round(t)), 60)
        chapters.append(f"{m}:{s:02d} {q}")
        mp3 = os.path.join(lines_dir, f"l{n - 1}.mp3") if lines_dir else ""
        if mp3 and os.path.exists(mp3):
            intro = card(src, says[n - 1], mp3, f"long_tmp/c{n:02d}.mp4")
            segs.insert(-1, intro)
            t += dur(intro)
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
