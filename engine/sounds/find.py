#!/usr/bin/env python3
"""Real, free sound recordings for the videos (public domain, CC0: no credit needed, fine in monetised videos).

  python3 find.py zipper                       search 20,741 public-domain recordings (all words must match; -n 30 for more, -max 6 for at most 6 s long)
  python3 find.py -try 60391 26287 15415       fetch them, say what a sound recogniser hears in them and where the sound starts
  python3 find.py -add zip_up 60391 0.12 0.9   cut 0.12 s to 1.02 s out of one, save it as zip_up.ogg and write its source into library.json
  python3 find.py -list                        the sounds that are already here

Use one in a video by its name, like any sound of the engine (after the name: how many seconds, from which second, speed):
  picture engine  foley=[dict(line=1, kind="zip_up", at=0.2, g=0.4)]        3D kit  {"k": "zip_up", "at": [1, "word", 0], "g": 0.6, "args": [0.4]}
  as a background: ambience=[("rain_real", 0.12)]                           3D kit  "ambience": [["rain_real", -44]]
Source: FSD50K and ESC-50 (Freesound clips with a licence for each clip); only the clips marked CC0 are in the index."""
import sys, os, json, gzip, subprocess, time, urllib.request, urllib.error
H = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(H, "library.json"); TMP = os.path.join(os.environ.get("TMPDIR", "/tmp"), "nn_sounds"); SR = 48000
URL = {"d": "https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/dev/%s.wav", "e": "https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/eval/%s.wav", "x": "https://raw.githubusercontent.com/karolpiczak/ESC-50/master/audio/%s.wav"}
YAM = "https://storage.googleapis.com/mediapipe-models/audio_classifier/yamnet/float32/1/yamnet.tflite"
YMAP = "https://raw.githubusercontent.com/tensorflow/models/master/research/audioset/yamnet/yamnet_class_map.csv"


def index():
    return json.loads(gzip.open(os.path.join(H, "index.json.gz")).read())


def fetch(url, f):
    if not os.path.exists(f):
        for k in range(5):
            try:
                b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "curl/8"}), timeout=60).read(); open(f + ".part", "wb").write(b); os.replace(f + ".part", f); break
            except Exception as e:
                if k == 4: raise SystemExit(f"could not fetch {url}: {e}")
                time.sleep(4 * (k + 1))
    return f


def clip(i, I=None):
    r = next((r for r in (I or index()) if str(r[0]) == str(i)), None)
    if not r: raise SystemExit(f"{i} is not in the public-domain index: do not use it")
    os.makedirs(TMP, exist_ok=True); return r, fetch(URL[r[1]] % r[0], os.path.join(TMP, f"{r[0]}.wav"))


def load(f, sr=SR):
    import numpy as np
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()


def hear(x16):
    """what a sound recogniser (YAMNet, 521 kinds of sound) hears: the best five"""
    import numpy as np, csv
    try:
        from ai_edge_litert.interpreter import Interpreter
    except ImportError:
        return "pip install --break-system-packages ai-edge-litert to hear"
    os.makedirs(TMP, exist_ok=True); m = fetch(YAM, os.path.join(TMP, "yamnet.tflite")); names = [r[2] for r in list(csv.reader(open(fetch(YMAP, os.path.join(TMP, "yamnet.csv")))))[1:]]
    y = Interpreter(m); y.allocate_tensors(); a, b = y.get_input_details()[0]["index"], y.get_output_details()[0]["index"]; x = np.asarray(x16, np.float32); x = x / (np.abs(x).max() + 1e-9) * .7
    x = np.pad(x, (0, max(0, 15600 - len(x)))); S = []
    for k in range(0, max(1, len(x) - 15600 + 1), 7800):
        y.set_tensor(a, x[k:k + 15600]); y.invoke(); S.append(y.get_tensor(b)[0].copy())
    s = np.max(S, 0); return "; ".join(f"{names[j]} {s[j]:.2f}" for j in np.argsort(-s)[:5])


def look(x):
    """starts of the loud parts, the quiet floor under the loudest part (dB, lower is cleaner), clipped or not"""
    import numpy as np
    h = SR // 100; n = len(x) // h; e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-7); top = e.max(); on = e > top - 22; S = []
    for k in range(n):
        if on[k] and not on[max(0, k - 12):k].any(): S.append(round(k * h / SR, 2))
    return f"{len(x) / SR:.1f} s, starts at {S[:8]}, floor {np.percentile(e, 5) - top:.0f} dB" + (", CLIPPED" if (np.abs(x) > .995).mean() > 2e-4 else "")


def lib():
    return json.load(open(LIB, encoding="utf8")) if os.path.exists(LIB) else {}


def licence(link):
    """the recording's own page must still exist and say CC0"""
    for k in range(4):
        try:
            h = urllib.request.urlopen(urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read().decode("utf8", "replace")
            if "creativecommons.org/publicdomain/zero" not in h or "creativecommons.org/licenses/by" in h: raise SystemExit(f"{link} does not say CC0: take another recording")
            return time.strftime("CC0 on its page, checked %Y-%m-%d")
        except urllib.error.HTTPError as e:
            if e.code in (404, 410): raise SystemExit(f"{link} is gone, its licence cannot be checked: take another recording")
        except (urllib.error.URLError, TimeoutError): pass
        time.sleep(3 * (k + 1))
    return "page not reachable, CC0 according to the collection"


def add(name, i, a, dur, what=None):
    r, f = clip(i); L = lib(); out = os.path.join(H, name + ".ogg"); page = licence("https://freesound.org/s/%s/" % (str(r[0]).split("-")[1] if r[1] == "x" else r[0]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(dur), "-i", f, "-ac", "1", "-ar", str(SR), "-c:a", "libvorbis", "-q:a", "5", out], check=True)
    n = str(r[0]).split("-")[1] if r[1] == "x" else r[0]
    L[name] = dict(id=r[0], title=r[3], by=r[6], link=f"https://freesound.org/s/{n}/", licence="CC0 1.0 (public domain)", cut=[float(a), float(dur)], page=page, hears="; ".join(hear(load(out, 16000)).split("; ")[:2]))
    if what: L[name]["what"] = what
    json.dump(dict(sorted(L.items())), open(LIB, "w", encoding="utf8"), ensure_ascii=False, indent=1); print(name, L[name], look(load(out)))


def search(q, n=15, mx=30.):
    w = [x.lower() for x in q]; O = []
    for r in index():
        t, g, l = r[3].lower(), r[4].lower(), r[5].lower().replace("_", " ")
        if r[2] <= mx and all(x in t or x in g or x in l for x in w): O.append((-sum(3 * (x in t) + 2 * (x in l) + (x in g) for x in w), r[2], r))
    O.sort(key=lambda o: o[:2]); print(len(O), "found")
    for _, d, r in O[:n]: print(f"{r[0]:>13}  {d:>5} s  {r[3][:62]:<62}  {r[5][:60]}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__)
    elif a[0] == "-list":
        for k, v in lib().items(): print(f"{k:<18} {(v.get('cut') or [0, '?'])[1]:>5} s  {v.get('what', v['title'])}  ({v['link']})")
    elif a[0] == "-try":
        I = index()
        for i in a[1:]:
            r, f = clip(i, I); print(f"{i}  {r[3][:50]} | {look(load(f))} | {hear(load(f, 16000))}")
    elif a[0] == "-add": add(a[1], a[2], float(a[3]), float(a[4]), " ".join(a[5:]) or None)
    else:
        n, mx, q = 15, 30., []
        while a:
            x = a.pop(0)
            if x == "-n": n = int(a.pop(0))
            elif x == "-max": mx = float(a.pop(0))
            else: q.append(x)
        search(q, n, mx)
