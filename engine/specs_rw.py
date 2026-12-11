# Rework of every not-yet-posted video (batch 1 leftovers + batch 2):
# short hook -> wrong belief -> "real reason" tease -> answer with a number -> hard stop, several photos each.
R, Y, G, B = "#FF3B30", "#FFD400", "#34C759", "#4FC3FF"

WINDSCREEN = dict(name="b1_06_windscreen", img="ws_dots", cam0=(1.0, 576, 1024), bpm=116, prog=2,
  title=("WHY DOES YOUR WINDSCREEN", "HAVE BLACK DOTS?"),
  lines=[
    dict(say="Your windscreen has hundreds of tiny black dots.", fl="H", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="BLACK DOTS", sx=540, sy=1260, col=Y, at=0.4)]),
    dict(say="Most people think they're just decoration.", img="ws_car", cam=(1.1, 576, 1100),
         ov=[dict(k="stamp", text="DECORATION?", sx=540, sy=640, size=96, at=0.2)]),
    dict(say="The real reason is actually genius.", fl="N", img="ws_dots", cam=(1.5, 350, 800)),
    dict(say="That black edge is a baked-on ceramic called frit.", fl="P", img="ws_dots", cam=(1.2, 400, 900),
         ov=[dict(k="label", text="CERAMIC FRIT", sx=540, sy=640, col=Y, at=0.4)]),
    dict(say="It gives the glue a rough surface to grip, so the glass stays locked to the car.", img="ws_glue", cam=(1.1, 576, 1300),
         ov=[dict(k="label", text="GLUE GRIPS HERE", sx=540, sy=640, col=Y, at=0.5)]),
    dict(say="It also blocks the sun, because UV light slowly destroys that glue.", img="ws_sun", cam=(1.05, 576, 900),
         ov=[dict(k="label", text="BLOCKS UV", sx=540, sy=640, col=R, at=0.6)]),
    dict(say="And the dots fade the edge out, so the glass heats evenly and doesn't crack.", fl="N", img="ws_dots", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="NO CRACKS", sx=540, sy=640, col=G, at=1.2)]),
  ])

CABIN = dict(name="b1_07_cabin_lights", img="cabin_dim", cam0=(1.0, 576, 1024), bpm=108, prog=3,
  title=("WHY DO PLANES DIM", "THE LIGHTS TO LAND?"),
  lines=[
    dict(say="Planes dim the lights before every night landing.", fl="H", cam=(1.0, 576, 1024)),
    dict(say="Most people think it's to help you sleep.", cam=(1.3, 576, 1300),
         ov=[dict(k="stamp", text="SLEEP?", sx=540, sy=1260, size=120, at=0.2)]),
    dict(say="The real reason is about survival.", fl="N", img="cabin_landing", cam=(1.05, 576, 800),
         ov=[dict(k="label", text="SURVIVAL", sx=540, sy=640, col=R, at=0.4)]),
    dict(say="If anything goes wrong, a plane is built to be emptied in just ninety seconds.", fl="P", img="cabin_exit", cam=(1.0, 576, 1024),
         ov=[dict(k="stamp", text="90 SECONDS", sx=540, sy=1260, size=110, col=Y, at=1.6)]),
    dict(say="But your eyes need time to adjust to the dark.", img="cabin_dim", cam=(1.5, 576, 800),
         ov=[dict(k="label", text="EYES ADJUST", sx=540, sy=640, col=B, at=0.4)]),
    dict(say="Dimming the lights early means you'd see the exit signs and floor lights instantly.", img="cabin_exit", cam=(1.35, 576, 1400),
         ov=[dict(k="label", text="EXIT PATH", sx=540, sy=640, col=G, at=0.6)]),
    dict(say="It's also why they ask you to open the window shades, so the crew can spot danger outside.", fl="N", img="cabin_window", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="SHADES UP", sx=540, sy=640, col=Y, at=1.4)]),
  ])

TOP3 = dict(name="b1_08_top3", img="fuel", cam0=(1.05, 700, 900), bpm=118, prog=1,
  title=("3 TINY DETAILS", "YOU NEVER NOTICED"),
  lines=[
    dict(say="Three tiny details you've seen a thousand times.", fl="H", cam=(1.05, 700, 900),
         ov=[dict(k="circle", x=700, y=860, r=70), dict(k="arrow", x=700, y=860, ang=-45, gap=90)]),
    dict(say="Number three. This arrow next to your fuel gauge points to the side your fuel door is on.", fl="PN", img="fuel", cam=(1.6, 700, 860),
         ov=[dict(k="badge", text="3"), dict(k="circle", x=700, y=860, r=62, at=1.0)]),
    dict(say="Number two. The black dots on your windscreen help the glue hold the glass in place.", fl="N", img="ws_dots", cam=(1.2, 400, 900),
         ov=[dict(k="badge", text="2"), dict(k="label", text="HOLDS THE GLASS", sx=540, sy=1260, col=Y, at=2.4)]),
    dict(say="Number one. The hole in your pen cap is there in case a kid swallows it.", fl="N", img="pencap", cam=(1.4, 667, 1013),
         ov=[dict(k="badge", text="1", span=2), dict(k="circle", x=667, y=1013, r=70, at=0.9)]),
    dict(say="That tiny hole lets air through, so they can still breathe.", img="pencap", cam=(1.05, 640, 1024),
         ov=[dict(k="circle", x=667, y=1013, r=70, col=G), dict(k="label", text="AIR GETS THROUGH", sx=540, sy=640, col=G, at=0.6)]),
  ])

CHAIR = dict(name="b2_01_chair", img="chair", cam0=(1.55, 576, 1110), bpm=112, prog=0,
  title=("WHY DO PLASTIC CHAIRS", "HAVE THIS HOLE?"),
  lines=[
    dict(say="Plastic chairs almost all have this hole.", fl="H", cam=(1.55, 576, 1110),
         ov=[dict(k="circle", x=576, y=1108, r=95, span=2), dict(k="arrow", x=576, y=1108, ang=-45, gap=120, span=2)]),
    dict(say="Most people think it's just to save plastic.", cam=(1.35, 576, 1100),
         ov=[dict(k="stamp", text="SAVE PLASTIC?", sx=540, sy=860, size=90, at=0.1)]),
    dict(say="The real reason is actually genius.", fl="N", img="chair_stack", cam=(1.0, 576, 1024)),
    dict(say="When you stack them, air gets trapped between the seats and creates suction.", fl="P", img="chair_stack", cam=(1.3, 640, 900),
         ov=[dict(k="label", text="SUCTION", sx=540, sy=640, col=B, at=1.6)]),
    dict(say="Without the hole, you'd be fighting a vacuum just to pull one off.", img="chair_pull", cam=(1.1, 576, 1000),
         ov=[dict(k="stamp", text="STUCK!", sx=540, sy=1400, size=110, at=0.8)]),
    dict(say="The hole lets the air escape, so they slide right apart.", img="chair", cam=(1.25, 576, 1100),
         ov=[dict(k="air", x=576, y=1108, n=8, rate=1.4), dict(k="mark", x=576, y=1108, dx=190, dy=-60, ok=True, at=0.8)]),
    dict(say="And when it rains, the water drains straight through.", fl="N", cam=(1.45, 576, 1108),
         ov=[dict(k="drops", x=576, y=1108, n=5, spread=2.4, fall=0.5, rate=1.2)]),
  ])

CONVERSE = dict(name="b2_02_converse", img="converse", cam0=(1.6, 597, 1236), bpm=116, prog=1,
  title=("WHY DO CONVERSE HAVE", "2 HOLES ON THE SIDE?"),
  lines=[
    dict(say="Your Converse have two tiny holes on the side.", fl="H", cam=(1.6, 597, 1236),
         ov=[dict(k="circle", x=437, y=1236, r=82, span=2), dict(k="circle", x=757, y=1236, r=82, span=2, at=0.2),
             dict(k="arrow", x=757, y=1236, ang=-45, gap=100, span=2)]),
    dict(say="Most people think they're just decoration.", cam=(1.35, 597, 1200),
         ov=[dict(k="stamp", text="DECORATION?", sx=540, sy=860, size=92, at=0.2)]),
    dict(say="The real reason goes back to basketball in 1917.", fl="N", img="conv_court", cam=(1.0, 576, 1024),
         ov=[dict(k="stamp", text="1917", sx=540, sy=1300, size=130, col=Y, at=1.2)]),
    dict(say="They're air vents. Players ran in these canvas shoes for hours,", fl="P", img="conv_court", cam=(1.2, 640, 900),
         ov=[dict(k="label", text="AIR VENTS", sx=540, sy=640, col=B, at=0.3)]),
    dict(say="so the holes let hot air out and kept their feet cool.", img="converse", cam=(1.25, 597, 1236),
         ov=[dict(k="heat", x=437, y=1236, spread=0.5, n=6, rate=1.3), dict(k="heat", x=757, y=1236, spread=0.5, n=6, rate=1.3)]),
    dict(say="And you can thread your laces through them for a tighter fit.", fl="N", img="conv_lace", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="TIGHTER FIT", sx=540, sy=640, col=Y, at=1.0)]),
  ])

TOWEL = dict(name="b2_03_towel", img="towel", cam0=(1.3, 576, 820), bpm=108, prog=2,
  title=("WHY DOES YOUR TOWEL", "HAVE THIS FLAT STRIP?"),
  lines=[
    dict(say="Your towel has this weird flat strip.", fl="H", cam=(1.3, 576, 820),
         ov=[dict(k="band", y0=670, y1=975, span=2)]),
    dict(say="Most people think it's just for looks.", cam=(1.55, 576, 820),
         ov=[dict(k="stamp", text="JUST LOOKS?", sx=540, sy=1180, size=90, at=0.15)]),
    dict(say="But it's actually doing a job.", fl="N", cam=(1.0, 576, 1024)),
    dict(say="It's called a dobby border, woven flat with no loops.", fl="P", cam=(1.9, 576, 820),
         ov=[dict(k="label", text="DOBBY BORDER", sx=540, sy=640, col=Y, at=0.6)]),
    dict(say="Without it, the loops stretch in the wash and the edges warp.", img="towel_wash", cam=(1.05, 576, 1150),
         ov=[dict(k="label", text="EDGES WARP", sx=540, sy=640, col=R, at=1.0)]),
    dict(say="The flat weave doesn't stretch, so it holds the whole towel's shape.", img="towel", cam=(1.1, 576, 980),
         ov=[dict(k="band", y0=670, y1=975), dict(k="mark", x=576, y=820, dx=330, dy=-190, ok=True, at=0.8)]),
    dict(say="It even gives you a perfect line to fold along.", fl="N", img="towel_fold", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="FOLD LINE", sx=540, sy=640, col=Y, at=0.8)]),
  ])

SCREWS = dict(name="b2_04_screws", img="screws", cam0=(1.0, 576, 1000), bpm=120, prog=3,
  title=("WHY ARE THERE SO MANY", "KINDS OF SCREWS?"),
  lines=[
    dict(say="There are so many screw types for one reason.", fl="H", cam=(1.0, 576, 1000),
         ov=[dict(k="circle", x=165, y=860, r=118), dict(k="circle", x=443, y=860, r=118, at=0.12),
             dict(k="circle", x=720, y=860, r=118, at=0.24), dict(k="circle", x=995, y=860, r=118, at=0.36)]),
    dict(say="Most people think it's just to annoy you.", cam=(1.05, 576, 990),
         ov=[dict(k="stamp", text="TO ANNOY YOU?", sx=540, sy=1300, size=88, at=0.2)]),
    dict(say="But each new one fixes the last one's problem.", fl="N", cam=(1.0, 576, 1000)),
    dict(say="Flat ones slip right out.", fl="P", cam=(1.9, 165, 860),
         ov=[dict(k="mark", x=165, y=860, dx=0, dy=-190, ok=False, at=0.3), dict(k="label", text="SLOTTED", x=165, y=860, dy=255, col=Y)]),
    dict(say="Phillips slips and strips when you push too hard.", img="screw_stripped", cam=(1.1, 576, 1100),
         ov=[dict(k="label", text="PHILLIPS: STRIPPED", sx=540, sy=640, col=R, at=0.6)]),
    dict(say="Square heads grip way better.", img="screws", cam=(1.9, 720, 860),
         ov=[dict(k="label", text="SQUARE", x=720, y=860, dy=255, col=Y), dict(k="mark", x=720, y=860, dy=-190, ok=True, at=0.4)]),
    dict(say="And Torx almost never strips, which is why builders love it.", fl="N", img="screw_drill", cam=(1.05, 528, 1100),
         ov=[dict(k="label", text="TORX", sx=540, sy=640, col=G), dict(k="stamp", text="WINNER", sx=540, sy=1500, size=100, col=G, at=1.4)]),
  ])

PADLOCK = dict(name="b2_05_padlock", img="padlock", cam0=(1.5, 760, 1140), bpm=110, prog=0,
  title=("WHY DOES YOUR PADLOCK", "HAVE A SECOND HOLE?"),
  lines=[
    dict(say="Your padlock has a second tiny hole.", fl="H", cam=(1.5, 760, 1140),
         ov=[dict(k="circle", x=836, y=1140, r=62, span=2), dict(k="arrow", x=836, y=1140, ang=-45, gap=85, span=2)]),
    dict(say="Most people think it's a second keyhole.", cam=(1.25, 700, 1130),
         ov=[dict(k="mark", x=575, y=1130, dy=-220, ok=False, at=0.6)]),
    dict(say="It's actually a drain.", fl="N", img="padlock_rain", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="DRAIN HOLE", sx=540, sy=640, col=B, at=0.2)]),
    dict(say="Rain gets inside the lock, and this hole lets it run straight out.", fl="P", img="padlock_rain", cam=(1.35, 699, 1250),
         ov=[dict(k="circle", x=699, y=1360, r=60, col=B, at=1.2)]),
    dict(say="Without it, water sits inside, rusts the pins, and freezes in winter.", img="padlock_frozen", cam=(1.05, 576, 1150),
         ov=[dict(k="label", text="FROZEN SHUT", sx=540, sy=640, col=B, at=2.2)]),
    dict(say="It's also the perfect spot for a drop of oil.", fl="N", img="padlock", cam=(1.6, 760, 1140),
         ov=[dict(k="circle", x=836, y=1140, r=62, col=Y, at=0.4)]),
  ])

RIVET = dict(name="b2_06_rivets", img="rivet", cam0=(1.7, 655, 972), bpm=104, prog=1,
  title=("WHY DO YOUR JEANS HAVE", "THESE METAL DOTS?"),
  lines=[
    dict(say="Your jeans have tiny metal dots on the pockets.", fl="H", cam=(1.7, 655, 972),
         ov=[dict(k="circle", x=655, y=972, r=88, span=2), dict(k="arrow", x=655, y=972, ang=-135, gap=115, span=2)]),
    dict(say="Most people think they're just for style.", cam=(1.45, 655, 972),
         ov=[dict(k="stamp", text="STYLE?", sx=540, sy=1260, size=120, at=0.2)]),
    dict(say="They actually fixed a huge problem.", fl="N", img="jeans_miner", cam=(1.0, 576, 1024)),
    dict(say="In the 1870s, workers kept ripping their pocket corners.", fl="P", img="jeans_miner", cam=(1.3, 600, 1100),
         ov=[dict(k="stamp", text="RIPPED!", sx=540, sy=1400, size=110, at=1.4)]),
    dict(say="So a tailor named Jacob Davis hammered in copper rivets.", img="jeans_tailor", cam=(1.1, 576, 1100),
         ov=[dict(k="label", text="JACOB DAVIS", sx=540, sy=640, col=Y, at=0.6)]),
    dict(say="He patented it with Levi Strauss in 1873, and blue jeans were born.", fl="N", img="rivet", cam=(1.25, 640, 1000),
         ov=[dict(k="stamp", text="1873", sx=540, sy=1200, size=130, col=Y, at=1.4)]),
  ])

CAR = dict(name="b2_07_car_features", img="trunk", cam0=(1.05, 576, 1000), bpm=118, prog=2,
  title=("4 HIDDEN CAR FEATURES", "YOU NEVER NOTICED"),
  lines=[
    dict(say="Four hidden car features you never noticed.", fl="H", img="trunk", cam=(1.05, 576, 1000),
         ov=[dict(k="circle", x=575, y=985, r=170), dict(k="arrow", x=575, y=985, ang=-45, gap=190)]),
    dict(say="Number four. This tiny arrow points to your fuel door.", fl="PN", img="fuel", cam=(1.6, 700, 860),
         ov=[dict(k="badge", text="4"), dict(k="circle", x=700, y=860, r=62, at=1.0)]),
    dict(say="Number three. Flip this tab on your mirror at night, and headlights behind you stop blinding you.", fl="N", img="mirror", cam=(1.3, 585, 920),
         ov=[dict(k="badge", text="3"), dict(k="circle", x=585, y=970, r=58, at=0.9), dict(k="dim", at=2.6)]),
    dict(say="Number two. This glowing handle opens the trunk from the inside.", fl="N", img="trunk", cam=(1.4, 575, 960),
         ov=[dict(k="badge", text="2"), dict(k="circle", x=575, y=985, r=165, col=G, at=0.9)]),
    dict(say="Every new car with a trunk in the US has had one since 2002.", img="trunk", cam=(1.1, 575, 1000),
         ov=[dict(k="stamp", text="SINCE 2002", sx=540, sy=1230, size=100, col=Y, at=1.6)]),
    dict(say="Number one. This little switch on the back door stops kids opening it from inside.", fl="N", img="childlock", cam=(1.5, 607, 990),
         ov=[dict(k="badge", text="1"), dict(k="circle", x=607, y=975, r=95, at=0.9)]),
  ])

ALL = [WINDSCREEN, CABIN, TOP3, CHAIR, CONVERSE, TOWEL, SCREWS, PADLOCK, RIVET, CAR]
