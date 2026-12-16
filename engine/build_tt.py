# TikTok cut (from 16 Dec 2026): same script and pictures, but the female Kokoro voice the first TikToks used (af_heart),
# a quicker read, no series badge / follow end card / tagline / joke label. Usage: python3 build_tt.py base1,base2,...
import sys, engine, build_q

TT_PACE = dict(speed=1.12, hook=1.16, payoff=1.04, gap=0.06, gapN=0.12, preP=0.08)
TT_DROP = {}   # optional extra lines to cut per video (original indices)


def spec(base):
    s = build_q.spec(base, "_tt", up=True)
    for k in ("vo", "vo_whisper", "vo_tempo", "ep", "tagline"):
        s.pop(k, None)
    s["voice"] = "af_heart"
    s["pace"] = TT_PACE
    drop = TT_DROP.get(base, ())
    lines = []
    for l in s["lines"]:
        if l.get("vo_i") in drop:
            continue
        l = dict(l, ov=[o for o in l.get("ov", []) if not (o["k"] == "label" and o.get("sy") == 1215 and o.get("size") == 40)])
        lines.append(l)
    s["lines"] = lines
    return s


if __name__ == "__main__":
    for base in sys.argv[1].split(","):
        print(engine.Video(spec(base)).build("out"), flush=True)
