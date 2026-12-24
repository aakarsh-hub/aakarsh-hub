#!/usr/bin/env python3
"""Outreach comments: check a batch, log it, and write the data file for the tap-to-paste page.

  python3 engine/outreach.py check  picks.json            list what breaks the rules
  python3 engine/outreach.py save   picks.json out_dir    check, append to outreach_log.csv, write out_dir/today.json
  python3 engine/outreach.py posted < ticks.txt           mark rows as posted (any text holding ids such as tiktok-772...)

picks.json is a list, best first, of
  {"p": "tiktok|instagram|youtube", "u": creator, "t": video title, "url": link, "at": ISO publish time, "v": views,
   "c": comments or null, "say": the comment}
"""
import csv, datetime as dt, json, os, re, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "outreach_log.csv")
LONDON = ZoneInfo("Europe/London")
MAX_WORDS, MAX_AGE_H, MIN_VIEWS = 12, 48, 50
BANNED = re.compile(r"https?:|www\.|[@#\u2013\u2014]|\b(follow|subscribe|our (channel|page|video)|check (us|it|this) out|we made|great video|link in bio)\b", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FFFF\u2600-\u27BF\uFE0F]")
IDS = re.compile(r"\b(?:tiktok|instagram|youtube)-[\w-]+")


def vid(url):
    m = re.search(r"tiktok\.com/@[^/]+/(?:video|photo)/(\d+)", url)
    if m: return "tiktok-" + m[1]
    m = re.search(r"instagram\.com/(?:reel|reels|p)/([\w-]+)", url)
    if m: return "instagram-" + m[1]
    m = re.search(r"(?:shorts/|v=|youtu\.be/)([\w-]{11})", url)
    if m: return "youtube-" + m[1]
    raise ValueError("cannot read a video id from " + url)


def norm(s): return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def log_rows():
    with open(LOG, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))


def check(picks, rows, now):
    today, bad = now.astimezone(LONDON).date(), []
    urls = {vid(r["url"]) for r in rows}
    lines = {norm(r["option_a"]) for r in rows} | {norm(r["option_b"]) for r in rows}
    seen_u, seen_v, seen_s = set(), set(), set()
    for i, k in enumerate(picks, 1):
        e, u, s = [], norm(k["u"]), k["say"].strip()
        n = len(s.split())
        if not 1 <= n <= MAX_WORDS: e.append(f"{n} words")
        if BANNED.search(s) or EMOJI.search(s): e.append("link, handle, hashtag, dash, emoji or promotion")
        if norm(s) in lines or norm(s) in seen_s: e.append("line already used")
        if vid(k["url"]) in urls or vid(k["url"]) in seen_v: e.append("video already used")
        if u in seen_u: e.append("creator twice in this batch")
        ages = [(today - dt.date.fromisoformat(r["date"])).days for r in rows if norm(r["creator"]) == u]
        if any(a <= 1 for a in ages): e.append("creator used today or yesterday")
        if sum(a < 7 for a in ages) >= 2: e.append("creator used twice in 7 days")
        h = (now - dt.datetime.fromisoformat(k["at"].replace("Z", "+00:00"))).total_seconds() / 3600
        if h > MAX_AGE_H: e.append(f"{h:.0f} h old")
        if (k.get("v") or 0) < MIN_VIEWS: e.append(f"{k.get('v')} views")
        seen_u.add(u); seen_v.add(vid(k["url"])); seen_s.add(norm(s))
        if e: bad.append(f"{i}. {k['u']}: {'; '.join(e)} | {s}")
    return bad


def main():
    cmd, now = sys.argv[1], dt.datetime.now(dt.timezone.utc)
    rows = log_rows()
    if cmd == "posted":
        ids, n = set(IDS.findall(sys.stdin.read())), 0
        for r in rows:
            if r["status"] == "suggested" and vid(r["url"]) in ids: r["status"] = "posted"; n += 1
        with open(LOG, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        return print(n, "rows marked posted")
    picks = json.load(open(sys.argv[2], encoding="utf-8"))
    bad = check(picks, rows, now)
    print(len(picks), "picks,", len(bad), "with problems"); print("\n".join(bad))
    if cmd != "save": return
    if bad: sys.exit("Nothing saved. Fix or drop the lines above.")
    day = now.astimezone(LONDON).date().isoformat()
    with open(LOG, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for k in picks: w.writerow([day, k["p"], k["u"], k["url"], k["t"], k["v"], "" if k.get("c") is None else k["c"], k["say"], "", "suggested"])
    items = [{"id": vid(k["url"]), **{x: k.get(x) for x in ("p", "u", "t", "url", "at", "v", "c", "say")}} for k in picks]
    out = os.path.join(sys.argv[3], "today.json")
    with open(out, "w", encoding="utf-8") as f:
        f.write('{"date":"%s","items":[\n' % day + ",\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n]}\n")
    by = {p: sum(i["p"] == p for i in items) for p in ("tiktok", "instagram", "youtube")}
    print("saved", len(items), by, "->", out)


main()
