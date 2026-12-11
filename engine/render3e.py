import sys, os, engine, specs3d
PACE = dict(speed=0.88, hook=1.02, payoff=0.86, gap=0.2, gapN=0.28, preP=0.22)
CLIPS = dict(b3_01_plane_window="window", b3_02_keyboard="keyboard", b3_03_coin_ridges="coin", b3_04_tape_measure="tape",
             b3_05_pencil="pencil", b3_06_side_mirror="sidemirror", b3_07_kitchen_features="foil")
suffix = sys.argv[2]
for s in specs3d.ALL[int(sys.argv[1])::2]:
    clip = os.path.join("clips", CLIPS[s["name"]] + ".mp4")
    s = dict(s, name=s["name"] + suffix, voice="am_puck", pace=PACE)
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
