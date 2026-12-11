import json, specs3d, specs_rw
DARK = {"b3_03_coin_ridges", "b1_07_cabin_lights"}
LISTS = {"b3_07_kitchen_features", "b1_08_top3", "b2_07_car_features"}
SERIOUS_ITEM = {"b1_08_top3": "Number one", "b2_07_car_features": "Number one"}
def tagged(s):
    out, L, n = [], s["lines"], len(s["lines"])
    for i, l in enumerate(L):
        say, fl = l["say"], l.get("fl", "")
        if i == 0:
            t = "[curious]" if say.endswith("?") else ("[excited]" if s["name"] in LISTS else "[intrigued]")
        elif s["name"] in LISTS:
            if say.startswith("Number one"):
                t = "[serious]" if s["name"] in SERIOUS_ITEM else "[dramatic]"
            elif say.startswith("Number"):
                t = "[intrigued]"
            else:
                t = ""
        elif i == 2 and "N" in fl:
            t = "[whispers]" if s["name"] in DARK else "[mysterious]"
        elif "P" in fl:
            t = "[dramatic]"
        elif i == n - 1:
            t = "[amazed]" if say.startswith("And") or "That's why" in say else "[calm]"
        else:
            t = ""
        out.append((t + " " + say).strip())
    return out
ALL = {s["name"]: tagged(s) for s in specs3d.ALL[1:] + specs_rw.ALL}
if __name__ == "__main__":
    json.dump(ALL, open("/tmp/vo_lines.json", "w"), indent=1)
    for k, v in ALL.items(): print(k, sum(len(x) for x in v)); [print("   ", x) for x in v]
