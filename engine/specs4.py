# Batch 4 extra: travel-season list episode (v13 look: stylized 3D images + per-line mechanism clips).
R, Y, G, B = "#FF3B30", "#FFD400", "#34C759", "#4FC3FF"

PLANE_LIST = dict(name="b4_01_plane_list", img="pl_cabin", cam0=(1.0, 576, 1024), bpm=116, prog=2,
  title=("3 HIDDEN THINGS", "ON EVERY PLANE"),
  lines=[
    dict(say="Three hidden things on every plane. And number one makes no sense.", fl="H", img="pl_cabin", cam=(1.0, 576, 1024),
         ov=[dict(k="glow", x=470, y=1290, r=85, at=0.3, span=1), dict(k="glow", x=245, y=730, w=90, h=190, at=0.9),
             dict(k="glow", x=812, y=830, w=150, h=380, at=1.5, col=Y)]),
    dict(say="Number three. Feel under the aisle armrest, right by the hinge.", fl="PN", img="pl_armrest", cam=(1.0, 640, 1000),
         ov=[dict(k="badge", text="3", span=2), dict(k="glow", x=1030, y=1030, r=120, text="HINGE", at=2.0)]),
    dict(say="A hidden button lets it lift straight up.", img="pl_armrest", cam=(1.0, 576, 1024), clip="clips/pl_armrest.mp4",
         ov=[dict(k="glow", x=590, y=858, w=210, h=100, text="HIDDEN BUTTON", at=0.1),
             dict(k="label", text="PRESS = IT LIFTS", sx=540, sy=1090, col=G, at=1.2)]),
    dict(say="Number two. See a black triangle above a window?", fl="N", img="pl_triangle_low", cam=(1.0, 576, 1024),
         ov=[dict(k="badge", text="2", span=2), dict(k="glow", x=576, y=725, r=95, text="BLACK TRIANGLE", at=1.3)]),
    dict(say="That seat has the best view of the wing, so the crew can check it for ice.", img="pl_wing", cam=(1.0, 576, 1024),
         ov=[dict(k="label", text="BEST WING VIEW", sx=540, sy=640, col=B, at=0.3),
             dict(k="glow", x=450, y=935, r=150, at=2.4), dict(k="label", text="CHECK FOR ICE", sx=540, sy=1100, col=B, at=2.4)]),
    dict(say="Number one. Smoking is banned on planes, but the toilet door still has an ashtray.", fl="N", img="pl_ashtray_low", cam=(1.0, 576, 1088),
         ov=[dict(k="badge", text="1", span=2), dict(k="glow", x=633, y=730, r=175, col=R, text="BANNED", at=1.0),
             dict(k="glow", x=580, y=1290, w=470, h=330, text="ASHTRAY", at=3.6)]),
    dict(say="The law demands it. If someone lights up anyway, the cigarette goes there, not in the bin.", img="pl_ashtray_low", cam=(1.0, 576, 1088),
         clip="clips/pl_ashtray.mp4",
         ov=[dict(k="label", text="REQUIRED BY LAW", sx=540, sy=640, col=Y, at=0.2),
             dict(k="label", text="NOT IN THE BIN", sx=540, sy=745, col=R, at=2.6)]),
  ])

ALL = [PLANE_LIST]
