# Reads tracker.csv (one row per main video) and says what to repeat, what to try once more and what to drop.
#   python3 tracker.py            -> medians, verdict per video, and which kinds of topic and opening do best
# Rules (22 Dec 2026): compare each video with our own median on the same platform. Twice the median on two platforms or
# more = "make two more". On one platform = "one more try there". Under half on every platform = "drop". Anything else is
# normal. Never judge a video on one platform. Rows younger than 3 days (read_on - date) are shown but marked "early".
import csv, os, statistics as st
from datetime import date
P = {"yt": "YouTube", "tt": "TikTok", "ig": "Instagram", "fb": "Facebook"}
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tracker.csv"))))
num = lambda r, k: float(r[k]) if r[k] not in ("", None) else None
med = {p: st.median([num(r, p) for r in rows if num(r, p) is not None]) for p in P}
print("medians:", ", ".join(f"{P[p]} {med[p]:,.0f}" for p in P), "\n")
for r in rows:
    ratio = {p: num(r, p) / med[p] for p in P if num(r, p) is not None}
    up = [P[p] for p, x in ratio.items() if x >= 2]
    r["hits"] = len(up)
    r["verdict"] = ("make two more" if len(up) >= 2 else f"one more try on {up[0]}" if up
                    else "drop" if ratio and all(x < .5 for x in ratio.values()) else "normal")
    age = (date.fromisoformat(r["read_on"]) - date.fromisoformat(r["date"])).days if r["read_on"] else 0
    print(f"{r['date']}  {r['topic'][:26]:26} {r['verdict'] + (' (early)' if age < 3 else ''):34} {', '.join(up)}")
for key in ("touchable", "type", "shape", "opening", "series"):
    groups = {}
    for r in rows:
        if r[key]:
            groups.setdefault(r[key], []).append(r)
    if not groups:
        continue
    print(f"\nby {key}:")
    for g, rs in sorted(groups.items(), key=lambda kv: -sum(r["hits"] >= 2 for r in kv[1]) / len(kv[1])):
        loss = [num(r, "ig_loss3") for r in rs if num(r, "ig_loss3") is not None]
        print(f"  {g:14} {len(rs):2} videos, {sum(r['hits'] >= 2 for r in rs)} worth repeating"
              + (f", {st.mean(loss):.0f}% gone in 3 s on Instagram" if loss else "") + ("  (too few to tell)" if len(rs) < 3 else ""))
