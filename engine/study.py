#!/usr/bin/env python3
"""Study other people's fresh videos, to make ours better (STYLE.md "v21"; notes go in engine/learnings.md). Free: no credits.

  python3 engine/study.py rows.jsonl out_dir [how many to download, default 10]

rows.jsonl: one video per line, as found by the outreach run, best first or in any order:
  {"p": "tiktok|instagram|youtube", "u": creator, "url": link, "t": title or caption, "h": hours old, "v": views, "c": comments,
   "like": n, "share": n, "save": n, "f": followers, "dur": seconds, "cap": caption file link, "play": video file link or list of links}
Only p, u, url and v are needed; the rest is used when it is there. Caption and video links die within minutes or hours: run this in
the same session as the search. Nothing of theirs goes into the repo or into our videos: out_dir belongs outside the repo.

Writes out_dir/study.json, prints one line per video, and makes for each downloaded video <id>_3s.jpg (first three seconds, two
pictures a second) and <id>.jpg (whole video). Speech: from the caption file, else with faster-whisper if it is installed
(pip install --break-system-packages faster-whisper opencv-python-headless numpy).
"""
import json, os, re, subprocess, sys


def secs(s): return sum(float(x) * 60 ** i for i, x in enumerate(reversed(s.replace(",", ".").split(":"))))
def key(url): return re.sub(r"[^\w-]", "", url.rstrip("/").split("/")[-1].split("=")[-1])


def get(url, path):
    if not url.startswith("https://"): return False
    r = subprocess.run(["curl", "-sSL", "--fail", "--proto", "=https", "--proto-redir", "=https", "-m", "90", "-o", path, "--", url], capture_output=True)
    return r.returncode == 0 and os.path.getsize(path) > 200


def cues_from_vtt(path):
    s = open(path, encoding="utf-8", errors="ignore").read()
    return [(secs(a), secs(b), " ".join(w.split())) for a, b, w in re.findall(r"([\d:.,]+) --> ([\d:.,]+)[^\n]*\n(.*?)(?=\n\s*\n|\Z)", s, re.S)]


def cues_from_sound(path, box=[]):
    try:
        import numpy as np
        if not box:
            from faster_whisper import WhisperModel
            box.append(WhisperModel("base.en", device="cpu", compute_type="int8"))
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        return [(s.start, s.end, s.text.strip()) for s in box[0].transcribe(np.frombuffer(raw, np.float32))[0]]
    except Exception as e:
        print("no speech read:", str(e)[:80], file=sys.stderr); return []


def speech(c):
    text = " ".join(w for *_, w in c); n = len(text.split()); end = c[-1][1]
    return dict(words=n, wpm=round(n / end * 60), you=round(100 * len(re.findall(r"\byou(?:r|rs|'\w+)?\b", text, re.I)) / n, 1),
                turns=len(re.findall(r"\b(?:So|But|Except|Now|Until)\b", text)), first5=" ".join(w for a, _, w in c if a < 5), text=text)


def picture(path):
    import cv2
    c = cv2.VideoCapture(path); fps = c.get(5) or 30; k = nxt = 0; f = []
    while True:
        ok, i = c.read()
        if not ok: break
        if k >= nxt: f.append(cv2.resize(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), (48, 84), interpolation=cv2.INTER_AREA).astype(float)); nxt += fps / 4
        k += 1
    d = [abs(a - b).mean() for a, b in zip(f, f[1:])]
    def mean(x): x = [i for i in x if i <= 25]; return round(sum(x) / len(x), 1) if x else None  # hard jumps are counted apart
    return dict(seconds=round(k / fps, 1), movement=mean(d), movement3s=mean(d[:12]), jumps10s=round(sum(x > 25 for x in d) / (k / fps) * 10, 1))


def main():
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    out = sys.argv[2]; many = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    os.makedirs(out, exist_ok=True); rows.sort(key=lambda r: -(r.get("v") or 0)); got = 0
    for r in rows:
        i = key(r["url"]); v = r.get("v") or 0; c = []
        for n in ("like", "share", "save", "c"):
            if r.get(n) is not None and v: r[n + "_per_1000"] = round(1000 * r[n] / v, 1)
        if v and r.get("f"): r["views_per_follower"] = round(v / r["f"], 1)
        if r.get("cap") and get(r["cap"], f"{out}/{i}.vtt"): c = cues_from_vtt(f"{out}/{i}.vtt")
        links = r.get("play") or []; links = [links] if isinstance(links, str) else links
        mp4 = f"{out}/{i}.mp4"
        if got < many and any(get(u, mp4) for u in links):
            try:
                r.update(picture(mp4)); got += 1
                for a, vf in ((f"{i}_3s.jpg", ["-t", "3", "-i", mp4, "-vf", "fps=2,scale=216:-2,tile=6x1"]), (f"{i}.jpg", ["-i", mp4, "-vf", "fps=1/3,scale=180:-2,tile=8x4"])):
                    subprocess.run(["ffmpeg", "-v", "error", "-y", *vf, "-frames:v", "1", f"{out}/{a}"])
            except Exception as e: print("not a readable video:", i, str(e)[:60], file=sys.stderr)
            c = c or cues_from_sound(mp4)
            os.remove(mp4)
        if c and sum(len(w.split()) for *_, w in c) > 20: r.update(speech(c))
        for k in ("cap", "play"): r.pop(k, None)
        show = [f"{r['p'][0]} {v:>8}", r["u"][:22]] + [f"{n} {r[k]}" for n, k in (("likes/1000", "like_per_1000"), ("shares/1000", "share_per_1000"), ("saves/1000", "save_per_1000"),
                ("views/follower", "views_per_follower"), ("wpm", "wpm"), ("turns", "turns"), ("movement", "movement"), ("first3s", "movement3s")) if k in r]
        print(" | ".join(show), "|", (r.get("first5") or r.get("t") or "")[:110].replace("\n", " "))
    json.dump(rows, open(f"{out}/study.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


main()
