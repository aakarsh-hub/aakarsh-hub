import sys, os, engine, specs_rw
PACE = dict(speed=0.88, hook=1.02, payoff=0.86, gap=0.2, gapN=0.28, preP=0.22)
CLIPS = dict(b1_06_windscreen="ws_dots", b1_07_cabin_lights="cabin_dim", b1_08_top3="fuel", b2_01_chair="chair",
             b2_02_converse="converse", b2_03_towel="towel", b2_04_screws="screws", b2_05_padlock="padlock",
             b2_06_rivets="rivet", b2_07_car_features="trunk")
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
for s in specs_rw.ALL[int(sys.argv[1])::2]:
    if only and s["name"] not in only:
        continue
    clip = os.path.join("clips", CLIPS[s["name"]] + ".mp4")
    s = dict(s, name=s["name"] + sys.argv[2], voice="am_puck", pace=PACE)
    if os.path.exists(clip):
        s["clip"] = os.path.abspath(clip)
    pc = os.path.join("clips", "p_" + s["name"].rsplit("_v", 1)[0] + ".mp4")
    if os.path.exists(pc):
        s["pclip"] = os.path.abspath(pc)
    base = s["name"].rsplit("_v", 1)[0]
    vd = os.path.abspath(os.path.join("vo", base))
    if os.path.isdir(vd):
        s["vo"] = vd
        s["vo_whisper"] = (2,) if base in ("b3_01_plane_window", "b3_03_coin_ridges", "b1_07_cabin_lights") else ()
    print(engine.Video(s).build("out"), flush=True)
