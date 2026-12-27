# Captions of the 27 Dec run (3, 5-10 Jan + compilation 30 Dec). python3 captions_2027_01_03.py OUT.md
# 27 Dec, afternoon: 6 January went to the 3D street list (texts in ideas_backlog.md); the breath video below gets a day in the week 12-18 January
# with new "Tomorrow" lines. The zipper's "Tomorrow" line is now "3 hidden things on your street" on YouTube, Facebook and Instagram.
import sys
LP="More everyday secrets: https://nevernoticed.netlify.app"; TAG="?tag=nevernotice03-21"
AM="As an Amazon Associate I earn from qualifying purchases."
V=[
dict(d="Sun 3 January",f="ep37_planes_more",t="3 More Hidden Things On Planes ✈️",s="Hidden In…",
 hook="One of these three hidden things on planes is a bedroom. ✈️",body="The white spiral shows ground crew the engine is running, the yellow hook holds a safety rope, and on some long-haul planes that extra door hides beds for the crew.",
 q="Which one surprised you, 1, 2 or 3? 👇",send="Send this to someone who's flying home this weekend.",tm="Tomorrow: why your sink has a second hole",
 tt="3 more hidden things on planes ✈️ one of them is a bedroom.",tth="#planes #travel #aviation #didyouknow #learnontiktok",igh="#nevernoticed #planes #travel #aviation #hiddenthings",
 yh="#shorts #nevernoticed #planes #travel #aviation",tags="hidden things on planes, plane secrets, crew rest area plane, yellow hook on plane wing, spiral on jet engine"),
dict(d="Tue 5 January",f="ep31_zipper",t="The Hidden Lock in Your Zipper",s="Made That Way",
 hook="Your zipper has a lock, and the tab is the switch. 🤐",body="Lift the tab and a tiny pin pulls out, so the slider moves. Leave it flat and the pin drops between the teeth. If it still slips with the tab flat, the slider is worn.",
 q="Did you know the tab was a lock? Yes or no 👇",send="Send this to someone who's always caught with their zip down.",tm="Tomorrow: why you can see your breath in the cold",
 tt="why does my zipper keep falling down 🤐 there's a tiny lock hidden inside it.",tth="#zipper #jeans #everydaythings #didyouknow #learnontiktok",igh="#nevernoticed #zipper #jeans #howthingswork #everydayobjects",
 yh="#shorts #nevernoticed #zipper #jeans #howitworks",tags="why does my zipper keep falling down, zipper lock, how a zipper works, zipper slider pin, jeans zipper",
 p=("Zip repair kit with spare sliders","B0BV9F6NK3")),
dict(d="Wed 6 January",f="ep32_breath",t="Why You Can See Your Breath in the Cold",s="Made That Way",
 hook="Every winter morning, you make your own cloud. ☁️",body="Your breath is warm and full of water you can't see. Cold air chills it into tiny floating drops, and that's a real cloud.",
 q="Did you try it? Warm or cold? 👇",send="Send this to someone who still pretends to be a dragon.",tm="Tomorrow: why he left a gap in his brand-new floor",
 tt="why can you see your breath in the cold ☁️ try this on your hand right now.",tth="#winter #cold #science #didyouknow #learnontiktok",igh="#nevernoticed #winter #science #cold #everydayscience",
 yh="#shorts #nevernoticed #winter #science #physics",tags="why can you see your breath in the cold, breath cloud, seeing your breath in winter, everyday science, condensation explained"),
dict(d="Thu 7 January",f="ep33_floor_gap",t="Why He Left a Gap in His Brand-New Floor",s="Made That Way",
 hook="His neighbour laughed at the gap. Then summer came. 🪵",body="Wood soaks up moisture from the air and swells, so a wooden floor needs a small gap at every wall. It's usually hidden under the skirting board.",
 q="Did you know your floor needs a gap? Yes or no 👇",send="Send this to someone who's about to lay a floor.",tm="Tomorrow: why there's always water in your toilet",
 tt="why do wooden floors have a gap 🪵 his neighbour found out in August.",tth="#flooring #diy #home #didyouknow #learnontiktok",igh="#nevernoticed #flooring #diy #homeimprovement #woodfloor",
 yh="#shorts #nevernoticed #flooring #diy #home",tags="why do wooden floors have a gap, expansion gap flooring, wood floor buckling, laying a wooden floor, floor gap at wall",
 p=("Floor fitting kit with spacers","B001CBW3YC")),
dict(d="Fri 8 January",f="ep34_toilet",t="The Hidden Plug in Your Toilet",s="Made That Way",
 hook="That water in your toilet isn't left over. It's a plug. 🚽",body="It sits in a bend in the pipe and keeps the smell of the sewer out. A Scottish watchmaker, Alexander Cumming, patented the bend in 1775.",
 q="Did you know it was a plug? Yes or no 👇",send="Send this to someone who asks questions on the toilet.",tm="Tomorrow: 3 buttons that do nothing",
 tt="why is there always water in the toilet 🚽 it's holding something back.",tth="#toilet #bathroom #history #didyouknow #learnontiktok",igh="#nevernoticed #bathroom #history #plumbing #howthingswork",
 yh="#shorts #nevernoticed #toilet #history #bathroom",tags="why is there always water in the toilet, toilet water trap, how a toilet works, s bend history, Alexander Cumming toilet"),
dict(d="Sat 9 January",f="ep35_buttons",t="3 Buttons That Do Nothing",s="Tricked by Design",
 hook="You've probably pressed at least one of these today. 🔘",body="Tube door buttons that wait for the driver, door-close buttons in many American lifts, and office thermostats that aren't connected to anything.",
 q="Which one surprised you, 1, 2 or 3? 👇",send="Send this to someone who keeps pressing the lift button.",tm="Tomorrow: why your seat belt locks",
 tt="buttons that do nothing 🔘 check your office thermostat.",tth="#buttons #office #psychology #didyouknow #learnontiktok",igh="#nevernoticed #design #office #psychology #everydaydesign",
 yh="#shorts #nevernoticed #design #office #psychology",tags="buttons that do nothing, placebo buttons, fake thermostat, elevator door close button, tube door buttons"),
dict(d="Sun 10 January",f="ep36_seatbelt",t="The Hidden Steel Ball in Your Seat Belt",s="Made That Way",
 hook="Your seat belt isn't broken. It's doing its job. 🚗",body="In many cars, a steel ball moves when you brake hard and locks the belt. Pull too fast and a weight jams the reel as well. So let it wind back in, then pull slowly.",
 q="Has yours ever locked when you were parked? Yes or no 👇",send="Send this to someone who fights their seat belt.",tm="Tomorrow: why traffic lights are red, yellow and green",
 tt="why does my seat belt lock 🚗 there's a steel ball inside.",tth="#car #seatbelt #driving #didyouknow #learnontiktok",igh="#nevernoticed #cars #seatbelt #driving #howthingswork",
 yh="#shorts #nevernoticed #cars #seatbelt #driving",tags="why does my seat belt lock, seat belt mechanism, how a seat belt works, seat belt stuck, car secrets"),
]
o=["# Never Noticed: captions for approval","","Times (London): Facebook 12:00 · YouTube 15:00 · Instagram and TikTok 18:00. Compilation: YouTube 17:00, Facebook 19:00 on Wed 30 December.",""]
for v in V:
    p=v.get("p"); it,asin=p if p else (0,0)
    sl=lambda w:f"Never Noticed · {v['s']} · a new everyday secret every {w}"
    ig=[v['hook'],v['body'],"",v['q'],v['send'],"",sl("night"),v['tm']]+([f"Ad · 🛒 {it}: linked in our bio"] if p else [])+["",v['igh']]
    fb=[v['hook'],v['body'],"",v['q'],v['send'],"",sl("day"),v['tm'],"",v['igh']]
    fc=([f"Ad · 🛒 {it}: https://www.amazon.co.uk/dp/{asin}{TAG}",AM,""] if p else [])+[LP]
    yt=[v['body'],"",v['q'],"",sl("day"),v['tm']]+(["",f"Ad · 🛒 {it} on the link page in our channel profile. {AM}"] if p else [])+["",LP,v['yh']]
    b=lambda n,L:[f"**{n}**","```",*L,"```",""]
    o+=[f"## {v['d']}: {v['t']}",f"File: {v['f']}.mp4",""]+b("Instagram",ig)+b("TikTok",[f"{v['tt']} {v['q']}",v['tth']])+b("YouTube title",[v['t']])+b("YouTube description",yt)+b("YouTube tags",[v['tags']])+b("Facebook",fb)+b("Facebook first comment",fc)
ch=open(__file__.rsplit("/",1)[0]+"/out/long_2026-12-30_chapters.txt").read().strip().splitlines()
items=[("Windscreen frost cover","B07K6YKZBK"),("Precision screwdriver set","B0D2HGJFL2"),("Combination padlock","B003KIYBY0"),("Cotton towel set","B00GQP0XTQ"),("Wireless keyboard and mouse","B00CL6353A"),("Blind spot mirrors","B07BVZVCWF"),("HB pencils, pack of 12","B09RB6YJLL"),("5 m tape measure","B000Y8W54C")]
ti="18 Everyday Things You've Never Noticed (Explained)"
fbh="Hidden things on planes, in your car, on your keyboard and in your kitchen: 18 everyday things, explained in under nine minutes."
L=[fbh,"",*ch,"","Ad · Items from this video",*[f"{n}: https://www.amazon.co.uk/dp/{a}{TAG}" for n,a in items],AM,"",LP,"#nevernoticed #everydaythings #howthingswork"]
o+=[f"## Wed 30 December, compilation: {ti}","File: long_2026-12-30.mp4","","**YouTube description** (category Education)","```",*L,"```","","**YouTube tags**","```","everyday things you never noticed, hidden things on planes, why everyday things are made that way, everyday objects explained, hidden features","```","","**Facebook**","```",ti,"",fbh,"Which one did you never notice? 👇","#nevernoticed #everydaythings #howthingswork","```","","**Facebook first comment**","```",LP,"```"]
txt="\n".join(o); open(sys.argv[1],"w").write(txt)
import re
assert "0a-21" not in txt
for l in txt.splitlines():
    if "amazon.co.uk" in l: assert TAG in l
