# Texts for "3 Scary Plane Noises" as an extra on Saturday 2 January 2027 (proposed to Aakarsh on 28 Dec; use them only after his yes).
# python3 captions_2027_01_02.py prints them. The "Tomorrow" line points to the plane list of Sunday 3 January; change it for another day.
LP="More everyday secrets: https://nevernoticed.netlify.app"
D=dict(
 file="videos_3d/noises.mp4", title="3 Scary Plane Noises (One Of Them Barks) ✈️", series="Hidden In…",
 hook="One of these plane noises barks. 🐕✈️",
 body="The thunk after take-off is the wheels folding away. The sudden quiet is the pilots turning the engines down on purpose, while you're still climbing. And the barking under the floor? On lots of Airbus planes, that's a pump.",
 q="Which one scares you most, 1, 2 or 3? 👇", send="Send this to someone who hates flying.", tm="Tomorrow: the bedroom hidden on your plane",
 tt="3 scary plane noises, explained ✈️ one of them barks 🐕", tth="#plane #fearofflying #travel #didyouknow #learnontiktok",
 igh="#nevernoticed #plane #fearofflying #travel #aviation", yh="#shorts #nevernoticed #plane #fearofflying #travel",
 tags="scary plane noises, plane noises explained, barking dog noise airbus, thunk after take off, fear of flying")
s=lambda w:f"Never Noticed · {D['series']} · a new everyday secret every {w}"
TEXT=dict(
 youtube_title=D['title'], youtube_tags=D['tags'],
 youtube="\n".join([D['body'],"",D['q'],"",s("day"),D['tm'],"",LP,D['yh']]),
 instagram="\n".join([D['hook'],D['body'],"",D['q'],D['send'],"",s("night"),D['tm'],"",D['igh']]),
 tiktok="\n".join([f"{D['tt']} {D['q']}",D['tth']]),
 facebook="\n".join([D['hook'],D['body'],"",D['q'],D['send'],"",s("day"),D['tm'],"",D['igh']]), facebook_first_comment=LP)
if __name__=="__main__":
    for k,v in TEXT.items(): print(f"--- {k} ({len(v)})\n{v}\n")
