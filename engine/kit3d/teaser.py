"""A teaser of a finished film for a Story: the opening up to the end of a spoken line (about 12 seconds), then a 2.6 second card.
  python3 teaser.py <name>_hi|<name>_en [out.mp4]
Needs out/<name>/<name>.mp4, clean.mp4 (of the picture owner), sound.wav and data/<name>.json.  Writes out/<name>/<name>_story.mp4 (1080x1920, under 60 s: Instagram and Facebook Stories).
The voice never stops inside a sentence: the cut is where a line ends.  All written text is English (decisions.md)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.abspath(__file__)); P = lambda n, *a: os.path.join(ROOT, 'out', n, *a)
CARD, MAXT, FONT = 2.6, 13.2, os.path.join(ROOT, 'cap.ttf')


def font(size):
    for f in (FONT, '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        if f and os.path.exists(f):
            x = ImageFont.truetype(f, size)
            try:
                x.set_variation_by_axes([800])               # the captions' weight
            except Exception:
                pass
            return x
    return ImageFont.load_default()


def card(png, handle):
    im = Image.new('RGBA', (1080, 1920), (8, 12, 20, 150)); d = ImageDraw.Draw(im)
    for s, y, size, col in (('WATCH THE', 800, 112, '#ffffff'), ('FULL FILM', 925, 112, '#ffd400'), ('New Reel on our page', 1075, 58, '#ffffff'), (handle, 1165, 46, '#cfd6e4')):
        f = font(size); w = d.textlength(s, font=f); d.text(((1080 - w) / 2, y), s, font=f, fill=col, stroke_width=6, stroke_fill='#101010')
    im.save(png)


def main(n, out=None):
    d = json.load(open(os.path.join(ROOT, 'data', n + '.json'))); L = d['lines']; sc = json.load(open(os.path.join(ROOT, 'scenes', n + '.json'))); own = sc.get('picture', n)
    ends = [i for i, l in enumerate(L[:-1]) if min(L[i + 1]['start'] - .05, l['end'] + .35) <= MAXT]
    if not ends:
        raise SystemExit(f'{n}: no line ends before {MAXT} s')
    i = ends[-1]; T = round(min(L[i + 1]['start'] - .05, L[i]['end'] + .35), 3); out = out or P(n, n + '_story.mp4'); png = P(n, 'story_card.png')
    card(png, '@thereitgoes.daily' if d.get('lang') == 'en' else '@nevernoticed.world')
    fc = (f"[0:v]trim=0:{T},setpts=PTS-STARTPTS[a];[1:v]trim={T}:{T + CARD},setpts=PTS-STARTPTS[b0];[2:v]format=rgba,fade=in:st=0:d=0.25:alpha=1[c];[b0][c]overlay=0:0:shortest=0,format=yuv420p[b];"
          f"[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{T},afade=out:st={T - .12}:d=0.12,asetpts=PTS-STARTPTS[x];[3:a]atrim={T}:{T + CARD},asetpts=PTS-STARTPTS,volume=0.5,afade=in:st=0:d=0.15,afade=out:st={CARD - .6}:d=0.6,aresample=48000[y];[x]aresample=48000[x2];[x2][y]concat=n=2:v=0:a=1[s]")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', P(n, n + '.mp4'), '-i', P(own, 'clean.mp4'), '-loop', '1', '-t', str(CARD), '-i', png, '-i', P(n, 'sound.wav') if os.path.exists(P(n, 'sound.wav')) else P(own, 'sound.wav'),
                    '-filter_complex', fc, '-map', '[v]', '-map', '[s]', '-r', '30', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.tmp.mp4'], check=True)
    os.replace(out + '.tmp.mp4', out); print(f"{n}: {out}, {T + CARD:.1f} s, voice ends with line {i}: \"{L[i]['say'][-60:]}\", {os.path.getsize(out) / 1e6:.1f} MB")


if __name__ == '__main__':
    main(*sys.argv[1:3])
