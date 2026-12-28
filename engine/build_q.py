# Re-render of the queued videos with the safe-zone layout, series badge and end line.
import sys, os, engine, specs_rw, specs3d, specs4, specs6, upgrades
PACE = dict(speed=0.88, hook=1.02, payoff=0.86, gap=0.08, gapN=0.14, preP=0.12)
VO_TEMPO = 1.0   # 16 Dec: was 1.18 (~185-195 wpm). 30 viral AI explainers read at a median ~145 wpm; 0.95 gives ~160-165 wpm; 27 Dec 2026: 1.0 (Liam's own pace, directed lines with longer pauses)
# v14 (episode 24 / 29 Dec onwards): no running "NEVER NOTICED #N" badge, no numbered card; a 3 s value card over the last line.
V14_FROM = 24
V14_CARD = dict(badge=False, loop=True, endsec=3.0, endtop="NEVER NOTICED THAT?", endline="FOLLOW FOR EVERYDAY SECRETS")
# v16 (episode 31 / 5 Jan onwards): the title leaves after 3 s and only one text label shows at a time.
V16_FROM = 31
V16_TEXT = dict(title_secs=3.0, one_label=True)
CLIPS = dict(b1_06_windscreen="ws_dots", b1_07_cabin_lights="cabin_dim", b1_08_top3="fuel", b2_01_chair="chair",
             b2_02_converse="converse", b2_03_towel="towel", b2_04_screws="screws", b2_05_padlock="padlock",
             b2_06_rivets="rivet", b2_07_car_features="trunk", b3_01_plane_window="window", b3_02_keyboard="keyboard",
             b3_03_coin_ridges="coin", b3_04_tape_measure="tape", b3_05_pencil="pencil", b3_06_side_mirror="sidemirror",
             b3_07_kitchen_features="foil")
EP = dict(b1_06_windscreen=6, b1_07_cabin_lights=7, b1_08_top3=8, b2_01_chair=9, b2_02_converse=10, b2_04_screws=11,
          b2_05_padlock=12, b2_03_towel=13, b2_06_rivets=14, b2_07_car_features=15, b3_01_plane_window=16,
          b3_02_keyboard=17, b4_01_plane_list=18, b3_03_coin_ridges=19, b3_06_side_mirror=20, b3_05_pencil=21,
          b3_04_tape_measure=22, b3_07_kitchen_features=23,
          ep32_breath=32, ep33_floor_gap=33, ep35_buttons=35, ep37_planes_more=37)   # 15 Dec: plane list inserted as #18, later episodes +1
DROP = dict(ep33_floor_gap=(14,), b2_07_car_features=(4,), b3_07_kitchen_features=(2, 6))   # supporting lines cut for length
WHISPER = ("b3_01_plane_window", "b3_03_coin_ridges", "b1_07_cabin_lights")
SPECS = {s["name"]: s for s in specs_rw.ALL + specs3d.ALL + specs4.ALL + specs6.ALL}
# 18 Dec: lines 1-2 rewritten so the queued videos stop all opening "Most people think... The real reason is..."
# value = (new text, new stamp text or None to keep). Voice files vo/<base>/l1.mp3, l2.mp3 replaced (old kept as *_old.mp3).
NEWLINES = {
    "b3_01_plane_window": {1: ("Look closely. Every corner is rounded.", "NO CORNERS"), 2: ("And that curve was paid for in a disaster.", None)},
    "b3_02_keyboard": {1: ("Run your thumb over them right now.", "FEEL IT"), 2: ("Those bumps have a job.", None)},
    "b3_03_coin_ridges": {1: ("Grip? Decoration? Neither.", None), 2: ("Blame a three hundred year old crime.", None)},
    "b3_06_side_mirror": {1: ("Read the bottom line. Objects are closer than they appear.", "CLOSER?"), 2: ("That mirror is curved on purpose.", None)},
    "b3_05_pencil": {1: ("Tradition? Not even close.", None), 2: ("Six sides solve three problems at once.", None)},
    "b3_04_tape_measure": {1: ("Give it a wiggle. That's not wear and tear.", "NOT BROKEN"), 2: ("That wobble is on purpose.", None)},
}

import liam18
# 21 Dec: Nev hook shot for the queued 22-28 Dec videos: (target x, y in photo px) for the object the narrator names
NEV_PT = {"b3_02_keyboard": [(430, 1210), (840, 1180)], "b4_01_plane_list": [(330, 1130)],
          "b3_03_coin_ridges": [(830, 880)], "b3_06_side_mirror": [(770, 1150)], "b3_05_pencil": [(800, 1520)],
          "b3_04_tape_measure": [(830, 1110)], "b3_07_kitchen_features": [(800, 1030)]}
LIAM_TEMPO = float(os.environ.get("LIAM_TEMPO", "1.0"))

def _nevify(l, base, first):
    pts = NEV_PT[base]
    ov = [o for o in l.get("ov", []) if o.get("k") in ("stamp", "label")]   # screen-placed text stays
    if first:
        t = 0.0
        for j, (x, y) in enumerate(pts):
            ov.append(dict(k="circle", x=x, y=y, r=80, span=1, at=t)); t += 1.2
        ov.append(dict(k="arrow", x=pts[0][0], y=pts[0][1], ang=-45, gap=100, span=1))
    l["ov"] = ov
    x, y = pts[0]
    l["cam"] = (1.15 if first else 1.3, min(max(x, 480), 672), min(max(y, 840), 1208))
    return l

def spec(base, suffix, up=False):
    s = dict(SPECS[base], name=base + suffix, voice="am_puck", pace=SPECS[base].get("pace", PACE), ep=EP[base], vo_tempo=SPECS[base].get("vo_tempo", VO_TEMPO))
    if EP[base] >= V14_FROM:
        s.update(V14_CARD)
        if SPECS[base].get("follow"):          # v25 (28 Dec 2026): a follow line that fits the video, e.g. follow="FOLLOW FOR MORE HIDDEN THINGS"
            s["endline"] = SPECS[base]["follow"].upper()
    if EP[base] >= V16_FROM:
        s.update(V16_TEXT)
    drop = DROP.get(base, ())
    lines = []
    for i, l in enumerate(s["lines"]):
        if i in drop:
            continue
        l = dict(l, vo_i=i)
        if i in NEWLINES.get(base, {}):
            say, stamp = NEWLINES[base][i]
            l["say"] = say
            if stamp:
                l["ov"] = [dict(o, text=stamp) if o.get("k") == "stamp" else o for o in l.get("ov", [])]
        if l.get("clip"):
            if os.path.exists(l["clip"]):
                l["clip"] = os.path.abspath(l["clip"])
            else:                       # clip not downloaded: the still + engine camera motion stands in
                l.pop("clip")
        if l.get("ov"):   # an overlay spanning dropped lines now spans only the kept ones
            l["ov"] = [dict(o, span=max(1, sum(1 for j in range(i, i + o.get("span", 1)) if j not in drop)))
                       for o in l["ov"]]
        lines.append(l)
    liam = base in liam18.LIAM and os.environ.get("LIAM") == "1"
    if liam:                                  # Liam voice, loop ending, v14 card, Nev shot A as the hook picture
        s.update(V14_CARD); s["vo_tempo"] = LIAM_TEMPO
        nev = liam18.NEV[base]
        for k, l in enumerate(lines):
            l["say"] = liam18.plain(liam18.LIAM[base][k])
            if k == 0 and l.get("img"):
                l["img"] = nev; _nevify(l, base, True)
            elif l.get("img") is None:
                _nevify(l, base, k == 0)
        s["img"] = nev
        if base in liam18.END:                # 23 Dec: a finished last sentence over Nev's picture
            x, y = NEV_PT[base][0]
            lines.append(dict(say=liam18.END[base], fl="NP", vo_i=lines[-1]["vo_i"] + 1, ov=[], cam=(1.12, min(max(x, 480), 672), min(max(y, 840), 1208))))
    s["lines"] = lines
    if up:
        upgrades.apply(s, base, [l["vo_i"] for l in lines])
    clip = os.path.join("clips", (liam18.NEV[base] if liam else CLIPS.get(base, "_none")) + ".mp4")
    if os.path.exists(clip):
        s["clip"] = os.path.abspath(clip)
    pc = os.path.join("clips", "p_" + base + ".mp4")
    if os.path.exists(pc):
        s["pclip"] = os.path.abspath(pc)
    vd = os.path.abspath(os.path.join("vo_liam" if liam else "vo", base))
    if os.path.isdir(vd):
        s["vo"] = vd
        s["vo_whisper"] = (2,) if base in WHISPER and base not in NEWLINES and not liam else ()
    return s

if __name__ == "__main__":
    # optional 3rd arg: end line text, e.g. "A NEW ONE EVERY DAY" for platforms whose audience peak is in daytime
    for base in sys.argv[2].split(","):
        s = spec(base, sys.argv[1], up=os.environ.get("UP") == "1")
        if len(sys.argv) > 3:
            s["endline"] = sys.argv[3]
        print(engine.Video(s).build("out"), flush=True)
