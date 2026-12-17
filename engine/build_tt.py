# TikTok cut. 16 Dec: same script and pictures as the main render, no series badge / follow end card / tagline / joke label.
# Voice: the same male narrator as the main render (Brian until 28 Dec, Liam from 29 Dec; build_q.py sets the files). The 18 Dec female (af_heart) test was
# dropped because 28 of 29 viral AI explainers studied used a male voice. Usage: python3 build_tt.py base1,base2,...
import sys, engine, build_q
TT_DROP = {}
def spec(base):
    s = build_q.spec(base, "_tt", up=True)
    for k in ("ep", "tagline", "badge", "endsec", "endtop", "endline"):
        s.pop(k, None)
    if "vo" not in s:                 # no Brian files downloaded: male Kokoro fallback
        s["voice"] = "am_onyx"
    drop = TT_DROP.get(base, ()); lines = []
    for l in s["lines"]:
        if l.get("vo_i") in drop: continue
        l = dict(l, ov=[o for o in l.get("ov", []) if not (o["k"] == "label" and o.get("sy") == 1215 and o.get("size") == 40)])
        lines.append(l)
    s["lines"] = lines
    return s
if __name__ == "__main__":
    for base in sys.argv[1].split(","):
        print(engine.Video(spec(base)).build("out"), flush=True)
