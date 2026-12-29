# Texts for "3 Hidden Things Above Your Plane Seat" as an extra on Sunday 10 January 2027 (shown to Aakarsh on 28 Dec; SCHEDULED on all four platforms on 29 Dec after his yes, ids in STYLE.md "v26").
# python3 captions_2027_01_10.py prints them. The "Tomorrow" line points to the traffic lights of Monday 11 January; change it for another day.
LP="More everyday secrets: https://nevernoticed.netlify.app"
D=dict(
 file="videos_3d/seat.mp4", title="3 Hidden Things Above Your Plane Seat (One Gets As Hot As An Oven) ✈️", series="Hidden In…",
 hook="One of these gets as hot as an oven. 🔥✈️",
 body="Some airlines skip row 13, because too many people think it's unlucky. Under the overhead bins there's often a groove: a hidden handrail, so nobody has to grab your headrest. And the oxygen mask? On many planes, a small can above your seat makes the oxygen on the spot, and gets as hot as an oven doing it.",
 q="Would you sit in row 13? Yes or no 👇", send="Send this to whoever always grabs your headrest.", tm="Tomorrow: why traffic lights are red, yellow and green",
 tt="3 hidden things above your plane seat ✈️ one gets as hot as an oven 🔥", tth="#plane #travel #flying #didyouknow #learnontiktok",
 igh="#nevernoticed #plane #travel #flying #hiddenthings", yh="#shorts #nevernoticed #plane #travel #aviation",
 tags="hidden things on planes, why no row 13 on planes, hidden handrail on planes, how airplane oxygen masks work, plane secrets")
s=lambda w:f"Never Noticed · {D['series']} · a new everyday secret every {w}"
TEXT=dict(
 youtube_title=D['title'], youtube_tags=D['tags'],
 youtube="\n".join([D['body'],"",D['q'],"",s("day"),D['tm'],"",LP,D['yh']]),
 instagram="\n".join([D['hook'],D['body'],"",D['q'],D['send'],"",s("night"),D['tm'],"",D['igh']]),
 tiktok="\n".join([f"{D['tt']} {D['q']}",D['tth']]),
 facebook="\n".join([D['hook'],D['body'],"",D['q'],D['send'],"",s("day"),D['tm'],"",D['igh']]))      # through vidIQ (V25 D): no first comment
if __name__=="__main__":
    for k,v in TEXT.items(): print(f"--- {k} ({len(v)})\n{v}\n")
