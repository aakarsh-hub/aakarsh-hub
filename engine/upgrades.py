# Free production upgrades (v12): faster cuts, foley, pulses/arrows, end tagline, one deadpan on-screen line.
# Applied on top of the existing spec by build_q.spec(..., up=True). Line numbers are the ORIGINAL spec indices.

UP = {
    "b1_08_top3": dict(
        tagline="Small. On purpose.",
        joke=(4, "Ask any pen-chewer."),
        foley=[dict(line=1, kind="click", at=0.4), dict(line=2, kind="swish", at=0.3), dict(line=3, kind="click", at=0.5),
               dict(line=4, kind="hiss", at=0.2, args=(1.0, 3000), g=0.3)]),
    "b2_01_chair": dict(
        tagline="Holes. Not cheapness.",
        joke=(5, "Leg day: avoided."),
        foley=[dict(line=3, kind="thud", at=0.2), dict(line=4, kind="creak", at=0.3), dict(line=5, kind="hiss", at=0.1),
               dict(line=6, kind="drip", at=0.6)]),
    "b2_02_converse": dict(
        tagline="Vents, not vibes.",
        joke=(5, "Fashion was an accident."),
        foley=[dict(line=2, kind="thud", at=0.5, args=(90,)), dict(line=3, kind="thud", at=0.9, args=(110,)),
               dict(line=4, kind="hiss", at=0.1, args=(1.4, 2500)), dict(line=5, kind="zip", at=0.4)]),
    "b2_04_screws": dict(
        tagline="Torx wins.",
        joke=(4, "We've all been there."),
        foley=[dict(line=3, kind="metal", at=0.4, args=(1800,)), dict(line=4, kind="drill", at=0.2),
               dict(line=5, kind="click", at=0.4), dict(line=6, kind="drill", at=0.3)]),
    "b2_05_padlock": dict(
        tagline="It's a drain.",
        joke=(5, "Locks get thirsty too."),
        foley=[dict(line=2, kind="drip", at=0.3), dict(line=3, kind="drip", at=0.6, args=(650,)),
               dict(line=4, kind="crinkle", at=0.5), dict(line=5, kind="metal", at=0.3, args=(1400,))]),
    "b2_03_towel": dict(
        tagline="The edge holds it.",
        joke=(6, "Fold police approve."),
        foley=[dict(line=3, kind="swish", at=0.3), dict(line=4, kind="swish", at=0.2, args=(0.9,)),
               dict(line=6, kind="swish", at=0.4)]),
    "b2_06_rivets": dict(
        tagline="Pockets won.",
        joke=(3, "RIP pocket corners."),
        foley=[dict(line=3, kind="crinkle", at=0.6), dict(line=4, kind="metal", at=0.5, args=(1600,)),
               dict(line=4, kind="metal", at=1.2, args=(1600,)), dict(line=5, kind="metal", at=0.4, args=(1100,))]),
    "b2_07_car_features": dict(
        tagline="Read your car.",
        joke=(3, "Headlights: defeated."),
        foley=[dict(line=1, kind="click", at=0.6), dict(line=2, kind="click", at=0.8), dict(line=3, kind="thud", at=0.6, args=(60,)),
               dict(line=5, kind="click", at=0.7)]),
    "b3_01_plane_window": dict(
        tagline="Round holds.",
        joke=(4, "Please don't check yours."),
        foley=[dict(line=2, kind="creak", at=0.3), dict(line=3, kind="thud", at=0.6, args=(45,)),
               dict(line=4, kind="hiss", at=0.2, args=(1.6, 1500)), dict(line=5, kind="creak", at=0.8)]),
    "b3_02_keyboard": dict(
        tagline="Feel. Don't look.",
        joke=(5, "Hunt-and-peck has left the chat."),
        foley=[dict(line=0, kind="typing", at=0.3, args=(1.0,)), dict(line=3, kind="click", at=0.3),
               dict(line=5, kind="typing", at=0.2, args=(2.2,))]),
    "b3_03_coin_ridges": dict(
        tagline="Ridges catch thieves.",
        joke=(5, "Newton, part-time detective."),
        foley=[dict(line=0, kind="metal", at=0.2, args=(2400,)), dict(line=4, kind="crinkle", at=0.4),
               dict(line=6, kind="metal", at=0.3, args=(2600,)), dict(line=7, kind="metal", at=0.5, args=(3000,))]),
    "b3_06_side_mirror": dict(
        tagline="Closer than it looks.",
        joke=(3, "Your mirror has trust issues."),
        foley=[dict(line=2, kind="click", at=0.5), dict(line=4, kind="swish", at=0.1), dict(line=5, kind="swish", at=0.6, args=(0.8,))]),
    "b3_05_pencil": dict(
        tagline="Six sides. Zero rolling.",
        ambience="room",
        extra_ov={0: [dict(k="label", text="6?", sx=300, sy=1215, size=60, col="#34C759", at=0.2),
                      dict(k="label", text="4?", sx=540, sy=1215, size=60, col="#FFD400", at=2.0),
                      dict(k="label", text="0?", sx=780, sy=1215, size=60, col="#FF3B30", at=2.9)]},
        joke=(3, "Gravity: 1. Round pencil: 0."),
        foley=[dict(line=3, kind="rattle", at=0.2, args=(0.9, 9)), dict(line=4, kind="click", at=0.5, args=(1600,)),
               dict(line=6, kind="rattle", at=0.6, args=(1.0, 20))]),
    "b3_04_tape_measure": dict(
        tagline="Loose on purpose.",
        foley=[dict(line=0, kind="rattle", at=0.3, args=(0.4, 22)), dict(line=3, kind="click", at=0.4),
               dict(line=4, kind="click", at=0.2), dict(line=5, kind="click", at=0.2, args=(2600,)),
               dict(line=6, kind="metal", at=0.4, args=(2200,))]),
    "b4_01_plane_list": dict(
        tagline="Built for rule-breakers.",
        ambience="cabin",
        joke=(2, "Legroom: still missing."),
        foley=[dict(line=1, kind="click", at=2.3), dict(line=2, kind="click", at=0.6), dict(line=2, kind="creak", at=1.1),
               dict(line=3, kind="pop", at=1.3), dict(line=4, kind="hiss", at=0.2, args=(1.6, 1500), g=0.5),
               dict(line=5, kind="vox", at=4.6, args=("Huh?",)), dict(line=6, kind="metal", at=3.2, args=(1400,))]),
    "b3_07_kitchen_features": dict(
        tagline="Read the box.",
        joke=(4, "Dishes: cancelled."),
        foley=[dict(line=1, kind="crinkle", at=0.5), dict(line=3, kind="drip", at=0.3),
               dict(line=5, kind="hiss", at=0.2, args=(1.8, 3500)), dict(line=6, kind="rattle", at=0.3, args=(0.6, 14))]),
}


def apply(s, base, keep):
    """s: spec with lines already filtered; keep: list of original indices that survived (in order)."""
    u = UP.get(base)
    if not u:
        return s
    s["subshots"] = True
    s["shot_len"] = 1.6
    s["foley_on"] = True
    s["tagline"] = u["tagline"]
    pos = {orig: k for k, orig in enumerate(keep)}
    s["foley"] = [dict(f, line=pos[f["line"]]) for f in u.get("foley", []) if f["line"] in pos]
    lines = [dict(l, ov=list(l.get("ov", []))) for l in s["lines"]]
    for l in lines:                              # a pulse under every circle: the point that matters keeps moving
        for o in list(l["ov"]):
            if o["k"] == "circle":
                l["ov"].append(dict(k="pulse", x=o["x"], y=o["y"], r=o["r"], at=o.get("at", 0) + 0.3, span=o.get("span", 1),
                                    col=o.get("col", "#FFD60A")))
    j = u.get("joke")
    if j and j[0] in pos:
        l = lines[pos[j[0]]]
        if not any(o["k"] == "stamp" for o in l["ov"]):
            l["ov"].append(dict(k="label", text=j[1], sx=540, sy=1215, size=40, col="#FFFFFF", at=0.5))
    for li, ovs in u.get("extra_ov", {}).items():  # extra overlays on original line numbers
        if li in pos:
            lines[pos[li]]["ov"] += [dict(o) for o in ovs]
    if u.get("ambience"):
        s["ambience"] = u["ambience"]
    s["lines"] = lines
    return s
