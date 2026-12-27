# 27 Dec 2026 batch, picture videos: ep32 breath (6 Jan), ep33 floor gap (7 Jan, STORY PILOT), ep35 buttons (9 Jan), ep37 plane list (3 Jan).
R, Y, G, B = "#FF3B30", "#FFD400", "#34C759", "#4FC3FF"
PACE6 = dict(speed=1, hook=1, payoff=1, gap=0.16, gapN=0.36, preP=0.14)
def lab(t, at=0.2, col=Y, sy=640, sx=540, **k): return dict(k="label", text=t, sx=sx, sy=sy, col=col, at=at, **k)

PLANES = dict(name="ep37_planes_more", img="pm_door_d", clip="clips/pm_door_d.mp4", cam0=(1.0, 576, 1024), bpm=108, prog=2, pace=PACE6,
  title=("3 MORE HIDDEN THINGS", "ON PLANES"), subshots=True, shot_len=2.2, foley_on=True, tagline="NOT THE TOILET", keys=("bedroom", "spiral", "hook", "beds", "stairs"),
  ambience=[["plane_jet", 0.10]],
  foley=[dict(line=0, kind="toilet_door", at=0.3, g=0.22), dict(line=2, kind="whoosh", at=0.4, g=0.3), dict(line=2, kind="whoosh", at=1.1, g=0.3), dict(line=2, kind="whoosh", at=1.7, g=0.3),
         dict(line=4, kind="steps", at=1.3, g=0.35), dict(line=6, kind="splash", at=1.3, g=0.28), dict(line=7, kind="clips", at=2.0, g=0.4), dict(line=8, kind="boing", at=2.9, g=0.2),
         dict(line=9, kind="toilet_door", at=1.5, g=0.35), dict(line=9, kind="steps", at=2.6, g=0.3), dict(line=11, kind="snore", at=1.5, g=0.45)],
  lines=[
    dict(say="Three more hidden things on planes. One is a bedroom.", fl="H", img="pm_door_d", cam=(1.0, 576, 1024), ov=[dict(k="glow", x=728, y=715, w=390, h=440, text="BEDROOM", at=3.15)]),
    dict(say="Number three. The white spiral in the engine.", fl="N", img="pm_engine", cam=(1.0, 576, 1024), ov=[dict(k="badge", text="3", span=1), dict(k="glow", x=580, y=800, r=160, text="SPIRAL", at=1.5, span=1)]),
    dict(say="When the blades spin, you can't see them. Like a fan.", img="pm_engine", clip="clips/pm_engine_spin.mp4", cam=(1.0, 576, 940), ov=[lab("INVISIBLE BLADES", 1.0, R, 560)]),
    dict(say="And the ground crew wears ear protection. So how do they know it's on?", img="pm_engine", clip="clips/pm_engine_spin2.mp4", cam=(1.55, 900, 1500), ov=[dict(k="glow", x=1070, y=1535, r=75, text="EAR PROTECTION", at=0.8)]),
    dict(say="That swirl. If it's a blur, stay back.", img="pm_engine", clip="clips/pm_engine_spin3.mp4", cam=(1.35, 576, 860), ov=[dict(k="pulse", x=580, y=800, r=130, at=0.0), lab("BLUR = STAY BACK", 1.2, R, 1130)]),
    dict(say="Number two. The yellow hook on the wing.", fl="N", img="pm_wing_low", cam=(1.35, 580, 1150), ov=[dict(k="badge", text="2", span=1), dict(k="glow", x=580, y=1260, w=640, h=520, text="HOOK", at=1.2)]),
    dict(say="After a landing on water, you may have to wait out here.", img="pm_wing", cam=(1.0, 576, 900), ov=[lab("WAIT ON THE WING", 1.3, Y, 1130)]),
    dict(say="It's wet. It's slippery. So a rope clips on, from the door to the hook.", img="pm_wing", cam=(1.12, 640, 1000), ov=[dict(k="drops", x=300, y=1300, at=0.1, n=5, fall=.5), dict(k="glow", x=915, y=745, r=70, text="DOOR", at=3.0), dict(k="arrow", x=600, y=1250, ang=-90, gap=40, at=2.2)]),
    dict(say="Number one. Nev thinks this door is the toilet.", fl="NP", img="pm_door_d", clip="clips/pm_door_d.mp4", cam=(1.75, 330, 1450), ov=[dict(k="badge", text="1", span=1), lab("TOILET?", 1.9, R, 640)]),
    dict(say="But on some long-haul planes, there are stairs behind it.", img="pm_door_d", clip="clips/pm_door_d.mp4", cam=(1.12, 640, 1150), ov=[dict(k="glow", x=740, y=1350, w=400, h=640, text="STAIRS", at=2.2)]),
    dict(say="And up there, two rows of beds for the crew.", img="pm_cutaway", cam=(1.15, 560, 900), ov=[dict(k="glow", x=285, y=760, w=420, h=330, at=1.0), dict(k="glow", x=825, y=760, w=360, h=330, text="CREW BEDS", at=1.5)]),
    dict(say="So next time you hear snoring on a plane, look up.", img="pm_cutaway", cam=(1.25, 576, 1240), ov=[]),
  ])

BREATH = dict(name="ep32_breath", img="br_cloud_d", clip="clips/br_cloud_d.mp4", cam0=(1.0, 576, 1024), bpm=104, prog=0, pace=PACE6,
  title=("WHY CAN YOU SEE", "YOUR BREATH?"), subshots=True, shot_len=2.0, foley_on=True, tagline="YOU MAKE CLOUDS", keys=("cloud", "drops", "warm", "cold", "breath"),
  ambience=[["wind", 0.10]],
  foley=[dict(line=0, kind="hiss", at=0.0, g=0.22), dict(line=3, kind="drop", at=1.9, g=0.4), dict(line=3, kind="drop_low", at=2.4, g=0.35), dict(line=4, kind="thunder", at=1.9, g=0.28),
         dict(line=5, kind="gasp", at=3.3, g=0.25), dict(line=6, kind="whoosh", at=1.2, g=0.4), dict(line=8, kind="riser", at=2.2, g=0.18), dict(line=9, kind="car_pass", at=0.2, g=0.22)],
  lines=[
    dict(say="Why can you see your breath in the cold?", fl="H", img="br_cloud_d", cam=(1.0, 576, 1024), ov=[]),
    dict(say="You're making a cloud. A real one.", img="br_cloud_d", cam=(1.1, 576, 1150), ov=[lab("A REAL CLOUD", 1.4, G, 1130)]),
    dict(say="Your breath is warm, and full of water you can't see.", fl="N", img="br_drops", cam=(1.5, 330, 900), ov=[lab("WARM AIR", 0.3, "#FF8A3D", 620, 400), lab("INVISIBLE WATER", 2.0, Y, 620, 470)]),
    dict(say="Cold air chills it into tiny floating drops.", fl="P", img="br_drops", cam=(1.15, 660, 960), ov=[lab("COLD AIR", 0.1, B, 620, 700), dict(k="glow", x=549, y=915, r=115, text="WATER DROPS", at=1.6), dict(k="glow", x=757, y=1133, r=80, at=2.0)]),
    dict(say="Nev thinks he's a dragon. He's weather.", img="br_cloud_d", clip="clips/br_cloud_dragon.mp4", cam=(1.4, 600, 800), ov=[lab("DRAGON?", 0.5, R, 1130), lab("WEATHER", 1.9, B, 1130)]),
    dict(say="Now try this. Breathe on your hand with your mouth wide open. Warm.", fl="N", img="br_mitten", cam=(1.0, 640, 1000), ov=[lab("TRY IT NOW", 0.1, Y, 600), dict(k="heat", x=880, y=960, at=1.6, n=6), lab("WARM", 3.9, "#FF8A3D", 600)]),
    dict(say="Now blow through tight lips. Cold.", img="br_mitten", cam=(1.3, 760, 980), ov=[dict(k="pulse", x=880, y=1000, r=90, col=B, at=0.6), lab("COLD", 1.9, B, 600)]),
    dict(say="Same breath. The fast one just drags cooler air along.", img="br_mitten", cam=(1.12, 700, 960), ov=[lab("SAME BREATH", 0.1, Y, 600), dict(k="arrow", x=800, y=880, ang=-150, gap=60, col=B, at=1.4), dict(k="arrow", x=800, y=1010, ang=150, gap=60, col=B, at=1.7), lab("+ COOLER AIR", 1.9, B, 600)]),
    dict(say="So what if you could see every breath, all year?", fl="N", img="br_cloud_d", clip="clips/br_cloud_d.mp4", cam=(1.2, 560, 1250), ov=[lab("ALL YEAR?", 1.9, Y, 700)]),
    dict(say="Would you still sit that close on the bus?", img="br_cloud_d", clip="clips/br_cloud_end.mp4", cam=(1.0, 576, 1024), ov=[]),
  ])

BUTTONS = dict(name="ep35_buttons", img="bt_thermostat_d", clip="clips/bt_thermostat_d.mp4", cam0=(1.0, 576, 1024), bpm=112, prog=1, pace=dict(PACE6, gap=0.10, gapN=0.26, preP=0.1),
  title=("3 BUTTONS", "THAT DO NOTHING"), subshots=True, shot_len=2.0, foley_on=True, tagline="PRESS ALL YOU LIKE", keys=("nothing", "thermostat", "driver", "dummy"),
  ambience=[["room", 0.10]],
  foley=[dict(line=0, kind="ratchet_short", at=0.15, g=0.35), dict(line=0, kind="ratchet_short", at=1.4, g=0.3), dict(line=1, kind="button_beep", at=1.5, g=0.3), dict(line=1, kind="switch", at=2.6, g=0.4), dict(line=2, kind="switch", at=1.6, g=0.45),
         dict(line=3, kind="switch", at=1.4, g=0.45), dict(line=3, kind="switch", at=1.8, g=0.45), dict(line=5, kind="switch", at=0.9, g=0.45), dict(line=5, kind="switch", at=1.15, g=0.45), dict(line=5, kind="switch", at=1.4, g=0.45), dict(line=5, kind="switch", at=1.65, g=0.45), dict(line=5, kind="switch", at=1.9, g=0.45), dict(line=5, kind="buzz", at=3.2, g=0.25),
         dict(line=4, kind="clock_tick", at=1.5, g=0.3), dict(line=7, kind="knob", at=0.6, g=0.4), dict(line=8, kind="ratchet_short", at=0.4, g=0.3), dict(line=9, kind="ratchet_short", at=1.0, g=0.3)],
  lines=[
    dict(say="Three buttons that do nothing. One may be your office thermostat.", fl="H", img="bt_thermostat_d", cam=(1.0, 576, 1024), ov=[lab("NO WIRES", 3.1, R, 560)]),
    dict(say="Number three. The door buttons on some London Tube trains.", fl="N", img="bt_tube", cam=(1.0, 640, 960), ov=[dict(k="badge", text="3", span=1), dict(k="glow", x=785, y=910, r=150, text="DOOR BUTTON", at=1.4)]),
    dict(say="They only work once the driver switches them on.", img="bt_tube", cam=(1.4, 720, 950), ov=[lab("DRIVER DECIDES", 0.9, G, 1130)]),
    dict(say="Number two. The door close button in American lifts.", fl="N", img="bt_lift", cam=(1.0, 640, 960), ov=[dict(k="badge", text="2", span=1), dict(k="glow", x=1040, y=985, r=150, at=1.3), lab("DOOR CLOSE", 1.3, Y, 1130)]),
    dict(say="Since a 1990 disability law, doors must stay open long enough for someone on crutches or in a wheelchair.", img="bt_lift", cam=(1.15, 480, 900), ov=[dict(k="counter", **{"from": 1986, "to": 1990}, sub="US DISABILITY LAW", at=0.5, dur=0.5, sy=600), lab("DOORS MUST STAY OPEN", 2.9, G, 560)]),
    dict(say="So in many lifts, Nev can press all day. Nothing.", img="bt_lift", cam=(1.45, 860, 950), ov=[dict(k="pulse", x=1040, y=985, r=120, at=0.9), lab("CLICK CLICK CLICK", 0.9, Y, 1130), lab("NOTHING", 3.1, R, 1130)]),
    dict(say="Number one. That thermostat.", fl="NP", img="bt_thermostat_d", clip="clips/bt_thermostat_d.mp4", cam=(1.0, 576, 1024), ov=[dict(k="badge", text="1", span=1)]),
    dict(say="In some buildings it's a dummy,", img="bt_thermostat_d", clip="clips/bt_thermo2.mp4", cam=(1.4, 400, 1030), ov=[dict(k="glow", x=350, y=1030, w=300, h=560, col=R, text="NOT CONNECTED", at=0.8)]),
    dict(say="fitted by heating engineers to cut complaints.", img="bt_thermostat_d", clip="clips/bt_thermo3.mp4", cam=(1.2, 640, 1000), ov=[lab("FEWER COMPLAINTS", 1.2, G, 560)]),
    dict(say="And it worked. Fewer people called.", img="bt_thermostat_d", clip="clips/bt_thermostat_d.mp4", cam=(1.0, 576, 1024), ov=[]),
  ])

FLOOR = dict(name="ep33_floor_gap", img="fl_start_d", cam0=(1.0, 576, 1024), bpm=106, prog=3, pace=dict(PACE6, gap=0.10, gapN=0.30, preP=0.1),
  title=("WHY HE LEFT A GAP", "IN HIS NEW FLOOR"), subshots=False, foley_on=True, tagline="LET IT BREATHE", keys=("gap", "swells", "moisture", "up", "flat"),
  ambience=[["room", 0.08]],
  foley=[dict(line=0, kind="knock", at=0.5, g=0.3), dict(line=1, kind="door_squeak", at=0.2, g=0.22), dict(line=2, kind="boing", at=1.2, g=0.18), dict(line=3, kind="knock", at=1.0, g=0.35), dict(line=3, kind="knock", at=2.7, g=0.35),
         dict(line=4, kind="squeak", at=0.9, g=0.3), dict(line=4, kind="squeak", at=1.7, g=0.3), dict(line=6, kind="floor_creak", at=0.6, g=0.5), dict(line=6, kind="wood_creak", at=1.6, g=0.45), dict(line=7, kind="crack_wood", at=1.6, g=0.4),
         dict(line=8, kind="wood_creak", at=0.6, g=0.35), dict(line=9, kind="knock", at=0.2, g=0.55), dict(line=9, kind="door_squeak", at=1.3, g=0.2), dict(line=10, kind="drop", at=1.4, g=0.3), dict(line=10, kind="drop_low", at=2.0, g=0.3),
         dict(line=12, kind="swish", at=1.0, g=0.3), dict(line=13, kind="wood_creak", at=0.5, g=0.4), dict(line=13, kind="crack_wood", at=2.0, g=0.45), dict(line=15, kind="knock", at=1.0, g=0.3)],
  lines=[
    dict(say="He lays a brand-new wooden floor, then stops a finger's width short of the wall.", fl="H", ov=[dict(k="glow", x=450, y=1370, r=95, text="GAP", at=3.3, col=G)]),
    dict(say="His neighbour takes one look at Nev's floor, and laughs."),
    dict(say="\"You ran out of wood.\"", fl=""),
    dict(say="So next door, he fits his own floor tight. Wall to wall. No gap.", fl="N", ov=[lab("NO GAP", 3.1, R, 640)]),
    dict(say="All winter, it looks flawless. He mentions it daily."),
    dict(say="Then comes a hot, sticky summer.", fl="N"),
    dict(say="One board creaks. Then another."),
    dict(say="By August, there's a hill in his living room."),
    dict(say="The sofa has started to slide."),
    dict(say="He bangs on the door. \"Why is yours still flat?\"", fl="N"),
    dict(say="Because wood soaks up moisture from the air, and every board swells a little wider.", fl="P"),
    dict(say="One board barely changes. But line up forty, and the floor needs somewhere to go."),
    dict(say="Leave a gap, and it slides in quietly.", ov=[lab("GAP", 0.2, G, 640)]),
    dict(say="Leave none, and the only way out is up.", ov=[lab("NO GAP", 0.2, R, 640)]),
    dict(say="Never noticed it? It's hiding under the trim along your wall.", fl="N"),
    dict(say="So the neighbour buys new wood. And this time, he leaves a gap.", fl="N"),
  ])
for i, l in enumerate(FLOOR["lines"]):
    l.setdefault("ov", []); l["img"] = "fl_start_d" if i == 0 else f"fl_p{i:02d}"; l["clip"] = f"clips/fl_l{i:02d}.mp4"; l["cam"] = (1.0, 576, 1024)
ALL = [PLANES, BREATH, BUTTONS, FLOOR]
