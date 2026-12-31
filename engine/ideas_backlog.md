# Never Noticed — ideas backlog

## JOURNEY FILMS (since 31 December 2026 the ONLY kind of film we make; engine/decisions.md, STYLE.md "v28" and "v29")
The Thursday scout writes them here, the daily run (engine/journey_daily_prompt.md) films one a day. Everything below the line "OLD FORMAT" is from the time of the English object videos: nothing there is filmed any more. Its facts and sources may be used again.
**One entry** = `### <date written> · <subject> · <story form>` with: status (`ready` → `in work <date>` → `waiting <date>` = finished, waits for his yes → `used <day it goes out>`) · why now (what is doing well this week, link, views; the pattern only, never their film) · story in two sentences · person (or none), places in order (8 to 10, for each: what is seen, what moves), colours and light, the ONE thing we follow and its colour ·
the picture nobody has seen like this · the number that is SHOWN · music style, bpm, key, seed · the two scripts side by side, line by line (12 or 13 lines; Hindi 190 to 205 words, English .80 to .85 as many words per line, each under 1,000 characters with its voice tags) · what every line shows · facts, each with its source (two for numbers and surprises) and how the
source defines the number · titles, texts and hashtags for both pages (ALL WRITTEN TEXT IN ENGLISH, decisions.md) · PICKED and HIS WORDS: what Aakarsh answered to the Thursday report (decisions.md, HIS OWN PART); left out when he said nothing.
**Never**: a subject of kkexplains2026 (WhatsApp call, the stop chain of a train, water in trains, tunnels under a road, bridges, dams) or of the table "Films made" in STYLE.md v29 · somebody else's story, order of scenes or words · medical, political or religious subjects · anything that helps people to cheat, break in or skip a check (security is told as what it does for you, never how to get past it).
**No film like one of the five before it**: another story form, person, look, music, first and last line for each. Story forms: a thing on its way · one second in slow motion · a whole life from birth to end · what if it goes wrong · backwards, from the end to the start · inside one machine · two ways compared.

### 31 Dec 2026 · The pilots can't see the runway, the plane lands anyway (landing in fog) · a countdown to a moment
Status: `in work 31 Dec` for FRIDAY 1 JANUARY: facts checked, both scripts written and recorded, data files finished and timed (77.8 s): scenes/fog_hi.json, scenes/fog_en.json, engine/vo/fog_hi, engine/vo/fog_en. STILL TO DO: the scene (scenes/fog_hi.js), `make3d.py film fog`, covers, his yes. Begin with journey_daily_prompt.md, section 3, point 4.
Why now: fog season in Delhi and London, flights late every morning; planes are what our viewers like best.
Story: thirty seconds to landing and nobody on board can see the ground. Two radio beams, two autopilots and a radio wave that counts the last feet bring everybody down; the same beams are the reason why flights are late in fog.
Person: Priya at the window (real/people: a woman who wasn't in the suitcase film, for example Business_Female_01). In the cockpit two new figures, converted on 31 Dec: Pilot_Male_02 (captain, left seat, dark jacket) and Pilot_Female_01 (right seat, white shirt).
Colours and light: pearl-grey fog, warm amber in the cockpit, the plane white with a red-orange tail; nothing of the cool blue airport of the suitcase film. The thing we follow: the bright line where the two sheets cross; LEFT / RIGHT = orange, UP / DOWN = blue, the same all the way through.
The picture nobody has seen like this: the two radio beams as sheets of light in the fog, and the one that bends round a taxiing plane.
Music: ticks, 104, key 3, seed 21 (in the .json). Ready parts to start from: kit3d/README.md, "Ready parts" (cockpit, runway, clouds, whole plane, cabin wall with window).
Lines (Hindi / English → what is seen):
0. लैंडिंग में सिर्फ तीस सेकंड... और पायलट को बाहर बस इतना दिख रहा है।  /  Thirty seconds to landing... and this is all your pilots can see.  → Nothing but white, a windscreen wiper sweeps over it (movement in the first second), a small counter 30, 29 …; the camera backs away through the glass into the cockpit: both pilots from behind, warm amber instruments, grey nothing in front of them. Label: SIGHT 75 M · ONE JUMBO JET LONG
1. प्रिया को भी खिड़की से सब सफेद दिखता है। लेकिन रनवे से, दो रेडियो बीम कोहरे को चीरती आ रही हैं।  /  At the window, Priya sees white too. But from the runway, two radio beams cut through the fog.  → Priya at her cabin window, her face lit white. Cut on "runway": we dive through the fog to the runway's end, where two thin sheets of light rise out of the antennas
2. एक बताती है, बाएँ या दाएँ। दूसरी, ऊपर या नीचे। जहाँ दोनों मिलती हैं, वही है रनवे का अदृश्य रास्ता।  /  One says left or right. The other, up or down. Where they meet... is an invisible ramp.  → From the side and a little above, fog waist-high: the orange sheet stands upright along the runway (LEFT / RIGHT), the blue one lies tilted by 3 degrees (UP / DOWN). Where they cross a bright line lights up, and the little plane slides down on it like a bead
3. आम दिनों में सौ में से निन्यानवे लैंडिंग पायलट हाथ से करते हैं।  /  Normally, ninety-nine landings in a hundred are flown by hand.  → 100 small planes in a sunny sky, 10 x 10, a hand on every stick; one turns orange: the only one that lands by itself (the number that is SHOWN)
4. लेकिन ऐसे कोहरे में, कम से कम दो ऑटोपायलट साथ उड़ाते हैं, और एक दूसरे को चेक करते हैं।  /  But in fog like this, at least two autopilots fly together, checking each other.  → The plane's nose turns to glass: two boxes, AUTOPILOT 1 and AUTOPILOT 2 (small: SOME PLANES HAVE THREE), a light runs to and fro between them, both nod green; the yoke moves without a hand
5. पायलट के हाथ तैयार रहते हैं। ज़रा सा शक हुआ, तो जहाज़ वापस ऊपर।  /  The pilots' hands stay ready. One doubt, and the plane climbs away.  → Close-up: the captain's hand a finger's width above the yoke. On "doubt" a lamp turns red and a see-through copy of the plane climbs steeply away; then it fades, all is green again
6. नीचे से एक रेडियो वेव ज़मीन से टकराकर बताती है, ज़मीन कितनी पास है। पचास... तीस... दस।  /  Under the belly, a radio wave measures the last few feet. Fifty... thirty... ten.  → Under the belly: rings run down to the ground and come back; the ground rises out of the white; big numbers 50, 30, 10 on his words
7. जहाज़ की नाक अपने आप उठती है...  /  The nose lifts by itself...  → Side view, wheels two metres above the runway: the nose comes up
8. और पहिए ठीक बीच की लाइन पर उतरते हैं। लाइटें अब जाकर दिखती हैं!  /  and the wheels touch down, right on the center line. Only now, the lights appear!  → Wheels touch on the white line, a puff of smoke; cut to the windscreen: runway lights come out of the white, two, four, six
9. तो जहाज़ जब बिना देखे उतर सकता है, कोहरे में फ्लाइट लेट क्यों होती है?  /  So if planes can land without seeing... why is yours late in fog?  → A departure board in a terminal: row after row flips to DELAYED (no airline names); people look up
10. क्योंकि मेटल इन बीम को मोड़ देता है। इसलिए ज़मीन पर जहाज़ दूर रुकते हैं, और हवा में दूरी बढ़ती है।  /  Because metal bends those beams. So planes on the ground wait farther back, and gaps in the air grow.  → A taxiing plane rolls past the antenna and the orange sheet bends round its tail like a curtain in the wind; then it waits behind a red line farther back and the sheet is straight again. Above: two planes on the bright line, the gap between them grows
11. साफ मौसम में लंदन के हीथ्रो पर हर घंटे चालीस से ज़्यादा जहाज़ उतरते हैं। घने कोहरे में, तीस से कम।  /  On a clear day, Heathrow lands over forty planes an hour. In thick fog, under thirty.  → Split picture, LONDON HEATHROW · LANDINGS PER HOUR: left sun, planes land like beads on a string, the counter runs to 40+; right fog, wide gaps, it stops under 30
12. तो अगली बार बाहर सब सफेद हो, तो घबराइए मत। आपका जहाज़ साफ देख रहा है।  /  So next time it's all white outside... relax. Your plane can see just fine.  → Priya again, she leans back. Then what her plane sees: the same white with both sheets glowing in it. The white fills the picture: it is the first one again
Facts and sources: "sources" in fog_hi.json (all opened on 31 Dec). Careful: "at least two autopilots" (some planes have three; a few airlines land by hand with a head-up display), "over forty" and "under thirty" for Heathrow (44 and 22-30 in the ICAO paper, 24 to 30 from the tower), 50 feet = where the nose starts to come up.
Titles, texts, hashtags: "posts" in both .json files, all in English.

### Subjects to choose from (31 Dec 2026; ideas only, NO fact checked yet)
Travel does best with our viewers, so two of every five should be about it.
- Travel: the airline meal from the kitchen to your tray (backwards) · the one second after you press flush on a plane (slow motion; the button, the valve, the pressure outside) · what the gate knows when it beeps (boarding pass) · how a train changes tracks (inside one machine) · a train ticket at 10:00 sharp, thousands press at once (India; in English told as an Indian story) · the toll gate that opens
  without stopping: FASTag in India, E-ZPass in the US (one second in slow motion).
- Money: you scan, pay and it says "paid": where the money was in those three seconds (UPI, contactless) · how a cash machine counts notes and notices two stuck together (inside one machine).
- Home and city: what if the cable of a lift snaps (what if it goes wrong; Otis 1853) · the milk packet at five in the morning (a thing on its way) · the gas cylinder, its whole life · the parcel between "shipped" and your doorbell (two ways compared: one with a clear address, one without) · the step of an escalator that goes home upside down under your feet · where your old phone number goes.

---
# OLD FORMAT (until 31 December 2026): English object videos

Written by the weekly trend scout (Thursdays); the Sunday "Never Noticed weekly batch" picks its topics from here.
Format: one `###` section per script — `### <date written> · <pillar> · <topic>` — with status, trend evidence,
search phrase, shape/length/word count, numbered script lines (one line = one caption line), last line, tagline,
Nev shots, shot ideas, comment question, Amazon product type (objects only, no links) and sources.
LAST LINE (since 23 Dec 2026, STYLE.md "v19"): a finished sentence with a small payoff ("So next time a kid asks, you'll have the answer."), never an open half that
only a replay completes ("So next time someone asks…"). The picture may still loop.
Status values: `ready` (not yet produced) → `used <date / episode>` once the batch makes it. The scout never edits
entries marked "used …". Word counts are measured at ~155 wpm (vidIQ length check).

BEFORE WRITING (since 26 Dec 2026, STYLE.md "v21"): read "FOR THE NEXT BATCH" in engine/learnings.md. Shot A of every entry: the thing fills the frame, Nev at most a quarter of it.

Topic rules since 22 Dec 2026 (STYLE.md "v17"): at least four of every five new scripts are about something people can touch or
look at the same day (kitchen, bathroom, clothes, tools, desk, bag, phone, car, home); planes: one list every Sunday until 31 January 2027, all
of them written ("THE PLANE SERIES" near the end), so write no new plane scripts; from 1 February at most one plane topic every second week;
prefer follow-ups of what already worked (padlock, screws, plastic chair, towel, jeans rivets, car features). Give each script five
possible first lines of at least three kinds and mark the strongest.

LISTS FIRST (STYLE.md "v22", asked for by Aakarsh on 26 Dec 2026): from the week of 12 January four to five of the seven main videos a week are "3 hidden things" LISTS in realistic 3D, and one is a STORY OF
61–75 SECONDS about one object. So every Thursday the scout writes FOUR OR FIVE LISTS, ONE LONG STORY and one or two others (history, what-if/body or design psychology). How a list is built: section V22 B of
engine/weekly_batch_prompt.md. In short: 35–50 seconds, 90–125 words, exactly three things; line 1 names the place and gives away the best thing; count down 3, 2, 1 with about 11 seconds each (what you see, what goes
wrong without it, a surprise); one story holds them together (walk, mistake, mystery, challenge or chain: write which one on the "shape" line, another one for each list of the week); a finished last line. Add to every
list: a "3D" line that says for each thing what is opened, cut or moved and where it stands (a street, a cabin, a kitchen), and two sources for each of the three things. No two lists of a week about the same room or place, and not a
place from the last 14 days.
THE LONG STORY: 150–180 words, one object with a chain of problems and fixes ("But… so…"), a second question a third of the way in. Manhole covers are taken (finished, week 12–18 January).
The topic rules above hold inside the lists too: things people can touch or check themselves. Zipper, seat belt and toilet are taken.

## This week's trends
_Updated 24 Dec 2026, third scout run (vidIQ: YouTube Shorts trending + outliers, Instagram/TikTok outliers, posted 10–24 Dec; 25 credits)._
- **Cut an everyday thing open in 3D.** The strongest pattern this week, mostly from tiny accounts: "How do the stripes stay in toothpaste?" 357K at 390x (38 followers), chocolate orange 274K at 18x, music box 37K at 180x, steam under a New York street 271K at 35x, the chained bank pen 1M on TikTok. The first frame is already the cut or the tap.
- **Hooks put the viewer or a person in the middle of an action:** "You slice a tube open", "If your friend taps a chocolate orange", "An engineer drilled a hole straight through the window" (563K, 69x), "He pushed five bumps into a bottle" (84K).
- **"You build it" chains keep working:** "How You Invented the Zip Tie" 140K at 2.5x (51 s); the music box is told the same way, one problem and one part at a time.
- **Shops and prices are hot (sales season):** "Costco's Shopping Trick" 758K at 16x and 13,000 views an hour, "3 MORE Tricks Stores Use" 355K, "How Supermarkets Trick You" 129K, "Why Is Everything $4.99" 19K at 136x from 24 subscribers, "Bus Seats Are Designed to Look Ugly" 478K (a second bus-seat video: 28K at 14x).
- **"Why does X have a hole/dent" is still alive but crowded:** soda-can dent 71K at 8x, plug prongs 109K at 8x, plastic chair 102K, tape-measure hook 28K at 24x, pencils 12K at 877x. We have done most of these, so go one object further.
- **Hidden-feature lists still pull:** @vasseurbeauty grew from 1.6M to 3.6M (125x). Our own plane list was the third result in the YouTube trending search: 30K views, 1,179 an hour.
- **Lengths:** the 3D explainers run 46–92 s, the YouTube breakouts 20–60 s. Seasonal: festive drinks 255K; cold-weather and January-sales angles are open now.
- Thin data: the YouTube trending search gave only 3 matches and rising keywords for "everyday object facts" again gave none (not charged).

---

### 18 Dec 2026 · OBJECT · Milk jug dent
- status: ready
- trend evidence: "The Secret of This Milk Jug Design" — magnify, YouTube Short, 2.4M views in 3 days, 27.9K VPH, 1.5x breakout (https://www.youtube.com/watch?v=GkxqRFe1J_U); "how did I never know these?!" — @vasseurbeauty, Instagram, 1.6M views, 66.2x median, opens on the milk-jug dent (https://www.instagram.com/reel/DhBQLp-Epcn)
- search phrase: why do milk jugs have a dent
- shape: myth-flip, single fact with loop · target 20–25 s · 61 words (~23.6 s)
- script:
  1. Why do milk jugs have a dent in the side?
  2. Some say it pops when milk goes off.
  3. It doesn't. Souring milk usually makes no gas.
  4. Stop staring at it.
  5. The dent stiffens the thin wall, using less plastic.
  6. And changing the dent's size tweaks how much it holds,
  7. so every jug looks full to the brim.
  8. And that's exactly why
- loop line: "And that's exactly why" → "Why do milk jugs have a dent in the side?"
- tagline: STIFF, NOT SPOILED
- Nev shots: (a) Nev crouched by an open fridge, nose to the jug, waiting for the dent to pop (line 2); (b) Nev still staring, a clock spinning behind him, nothing happens, he slumps (line 4, the joke); (c) Nev pours a full jug to the brim and gives a thumbs-up (line 7)
- shot ideas: opening motion clip — a gallon jug rotating, the circle dent catching the light; cutaway/X-ray of the jug wall: thin plastic bulging outward on a jug WITHOUT the dent (RED label "BULGES") vs. the dented jug staying flat (GRN "STIFF"); answer shot — two factory mould inserts of different depth sliding into the mould, the milk line on two jugs landing exactly at the neck; glow labels WALL, DENT
- comment question: Did you know this? Yes or no 👇
- possible Amazon product type: reusable glass milk bottle / fridge milk jug with lid
- sources: https://www.snopes.com/news/2023/01/07/milk-jug-indentations/ · https://www.rd.com/article/circular-dent-plastic-milk-jug/ · https://www.mentalfloss.com/food/why-do-milk-jugs-have-those-inverted-circles (Snopes cites the jug patent WO1999022994A1 and a Penn State food-science professor via USA Today)

### 18 Dec 2026 · OBJECT · Bathroom sink overflow hole
- status: ready
- trend evidence: "Why Sinks Have A Second Hole 🚰" — wricy, YouTube Short, 11.1K views in 1 day, 389 VPH, 2.4x breakout (https://www.youtube.com/watch?v=vH9zgG5GSV8); "hole" hooks dominate this week's outliers (plug-prong holes ×4, lollipop, nail clipper, pen cap)
- search phrase: why does my sink have a second hole
- shape: try-it, single fact with loop · target 20–25 s · 62 words (~24 s)
- script:
  1. Why does my sink have a second hole?
  2. Go look at yours right now, just under the rim.
  3. That's the overflow.
  4. Leave the plug in and the tap running,
  5. and the water spills into that hole, not onto your floor.
  6. Your bathroom floor says thank you.
  7. It also lets air in, so the basin drains more easily.
  8. And that's the answer to
- loop line: "And that's the answer to" → "Why does my sink have a second hole?"
- tagline: THE BACKUP DRAIN
- Nev shots: (a) Nev puts the plug in, turns the tap on and wanders off whistling (line 4); (b) Nev rushes back, braced for a flood, finds the water level holding at the hole — foley "Huh?" (line 5); (c) Nev mopping nothing, then hugging the floor tiles (line 6, joke)
- shot ideas: first frame moving — a close push-in on a white basin, the small hole under the rim pulsing with a sonar ring; X-ray cutaway of the basin showing the hidden overflow channel running down the back of the bowl into the drain pipe (arrow + `drops`); answer shot — water rising, then pouring sideways into the overflow; second cutaway: `air` arrows entering the overflow as the plug is pulled, water spiralling out; glow labels OVERFLOW, DRAIN
- comment question: Did you know this? Yes or no 👇
- possible Amazon product type: basin overflow cleaning brush / sink overflow ring cover
- sources: https://www.southernliving.com/what-is-that-little-hole-in-your-bathroom-sink-12250972 · https://www.thecoolist.com/few-people-know-what-the-small-hole-near-the-top-of-a-bathroom-sink-is-actually-for-h2r4-m1/ · https://www.rensup.com/blog/bathroom-sink-overflow-purpose-function

### 18 Dec 2026 · HISTORY · Why the ball drops on New Year's Eve (Greenwich time ball → Times Square)
- status: ready — SEASONAL: best aired 29–31 Dec 2026
- trend evidence: calendar/seasonal hooks pulling now — "February 2027 … perfect calendar month", @pubity, TikTok, 790K views (https://www.tiktok.com/@pubity/video/7717772029306457366); festive science — champagne explainer, @therestisscience, TikTok, 175K, 3.0x (https://www.tiktok.com/@therestisscience/video/7719914307902934295); "you build it" chains from Production v14
- search phrase: why does the ball drop on new year's eve
- shape: chain ("you build it") · target 30–45 s · 112 words (~43 s)
- script:
  1. Why does the ball drop on New Year's Eve?
  2. Let's build it.
  3. It's 1833. You want every ship on the Thames to set its clock at once.
  4. But they can't all hear one bell.
  5. So you put a big red ball on the roof of the Greenwich Observatory.
  6. At exactly one o'clock, it drops, and every captain sets the ship's clock.
  7. Look away, and you wait until tomorrow.
  8. New York, 1904. A newspaper boss throws a New Year's party with fireworks.
  9. Two years later, the city bans fireworks.
  10. So in 1907 he borrows your trick: a glowing 700-pound ball, lowered at midnight.
  11. Congratulations, you just built the New Year's Eve ball drop.
- loop line: none (chain ends on the punchline; the last shot can cut back to the Greenwich ball rising to make a soft visual loop)
- tagline: A CLOCK FOR SHIPS
- Nev shots: (a) Nev on a tall ship's deck holding a pocket watch, squinting up at the hill (line 3); (b) Nev sneezes at 12:59:59, opens his eyes, the ball is already down — slumps (line 7, joke); (c) Nev in a 1900s top hat in a cheering Times Square crowd as the glowing ball descends (line 10)
- shot ideas: hud YEAR 1833 → 1904 → 1907 → TODAY; Thames full of tall ships, the red ball on its mast above Flamsteed House; cutaway of the ball's mast mechanism dropping the ball; `counter` 1833 and 1907; city "FIREWORKS BANNED" stamp (RED); answer shot — the 700-pound iron-and-wood ball with 100 bulbs lowering from the flagpole, morphing into today's crystal ball; glow labels TIME BALL, FLAGPOLE
- comment question: Did you know this? Yes or no 👇
- possible Amazon product type: — (history topic; optional: Royal Observatory / ship's chronometer-style desk clock)
- sources: https://www.timessquarenyc.org/nye/nye-history-times-square-ball (first ball 1907, 700 lb iron and wood, Ochs, fireworks banned two years after the 1904 party, Greenwich time ball 1833 dropped at one o'clock for ships' chronometers) · https://www.rmg.co.uk/stories/time/greenwich-time-ball-one-time-all (red ball on Flamsteed House, first used 1833, drops at 1pm exactly, still operates; miss it and wait until the next day) · https://en.wikipedia.org/wiki/Time_ball · https://thetoday100.com/how-a-fireworks-ban-created-a-new-years-tradition/
- note: do not claim WHY 1pm was chosen — no reliable source found this week.

### 18 Dec 2026 · WHAT-IF/BODY · Goosebumps
- status: ready — seasonal (cold weather)
- trend evidence: body/what-if explainers breaking out — "How Many Holes Does a Human Have?", @dennisdawg0, TikTok, 108.5K views, 31.7x median (https://www.tiktok.com/@dennisdawg0/video/7715823435477290262); 3D animated "why" explainers outperforming (donut hole reel 649K, 3,048x — https://www.instagram.com/reel/Dg-aI8YsjQJ); winter seasonal angle
- search phrase: why do we get goosebumps
- shape: what-if · target 30–45 s · 108 words (~42 s)
- script:
  1. Why do we get goosebumps when we're cold?
  2. Under every hair there's a tiny muscle.
  3. Cold hits, a nerve fires, and the muscle yanks the hair upright.
  4. On a furry animal, that puffs the fur into a warmer coat.
  5. On you, it makes bumps.
  6. So what if you still had fur?
  7. Every cold morning, you'd puff up like a startled cat.
  8. Even Darwin wondered why we kept this.
  9. In 2020, Harvard scientists found a clue in mice:
  10. the same nerve and muscle also wake up the stem cells that grow new hair.
  11. In a long cold, the mice started growing new hair.
  12. So, would you take the fur?
- loop line: none (what-if ends on a one-line question)
- tagline: FUR YOU LOST
- Nev shots: (a) Nev steps out into snow, shivers, looks down at his arm as tiny bumps appear (line 1); (b) Nev shrugs at his bumpy arm next to a fluffed-up cartoon animal (line 5, joke — deadpan "bumps"); (c) Nev wakes up as a giant fluffy ball of teal fur, blinks (line 7)
- shot ideas: first frame moving — wind blowing across skin as bumps ripple up; CROSS-SECTION under the skin: hair follicle, the tiny muscle (glow ARRECTOR MUSCLE), the nerve (glow NERVE) firing, muscle contracting, hair standing; split screen: furry animal's coat puffing with warm air trapped (GRN "WARM") vs. human arm with bare bumps (YEL "BUMPS"); `counter` 2020; answer shot — cutaway showing the nerve wrapping the stem cells and a new hair growing; keep it a body fact only, no medical framing
- comment question: Do you get goosebumps from music too? Yes or no 👇
- possible Amazon product type: — (body topic, no product)
- sources: https://www.hsci.harvard.edu/goosebumps-hair-follicle-stem-cells (muscle, sympathetic nerve, fur protecting animals from cold, Darwin, mice findings, prolonged cold → new hair) · https://pubmed.ncbi.nlm.nih.gov/32679029/ (Shwartz et al., Cell 2020) · https://www.nyscf.org/resources/why-do-we-get-goosebumps-the-answer-lies-with-the-stem-cells-that-grow-hair/

### 18 Dec 2026 · LIST · 3 secrets of soda / fizzy drink bottles
- status: ready
- trend evidence: "He pushed five bumps into the bottom of a soda bottle", @stories_explains, Instagram, 84.4K views, 10.6x median (https://www.instagram.com/reel/Dg-RNEbSllU); "That little ring under your bottle cap? It snaps on purpose", @dejdvibe2, Instagram, 85.9K, 20x (https://www.instagram.com/reel/DgsbPrtxwO5); "Why Bottle Caps Have Exactly 21 Ridges", Velqor, YouTube Short, 23.9K, 2.4x (https://www.youtube.com/watch?v=uG0rgQuzwPA)
- search phrase: why do soda bottles have bumps on the bottom
- shape: list of 3 (number 1 most surprising) · target ≤35 s · 90 words (~34.8 s)
- script:
  1. Why do soda bottles have bumps on the bottom?
  2. That's only secret number three.
  3. Fizz pushes out in every direction, and a round bottom takes that best.
  4. But round bottoms roll.
  5. So five little feet are blown into it.
  6. Number two. The cap that won't come off.
  7. In the EU, it's been the law since 2024: the cap stays attached,
  8. so it stops ending up as litter.
  9. Number one. Every bottle started as this:
  10. a small plastic tube, like a test tube,
  11. heated, then blown up inside a bottle-shaped mould.
- loop line: none (list ends on the visual punchline: the tube inflating into a full bottle)
- tagline: IT WAS A TUBE
- Nev shots: (a) Nev balances a round-bottomed bottle; it rolls off the table (line 4); (b) Nev drinks and the attached cap pokes him in the nose (line 6, joke — foley "Ow!"); (c) Nev holds the tiny test-tube preform up next to a full bottle, looks from one to the other (line 9)
- shot ideas: opening motion — a bottle flipping over to show its five feet; CUTAWAY of the bottle bottom with pressure arrows pushing outward on a dome, then feet forming (glow PETALOID BASE); `counter` 2024 with EU stars; answer shot — glowing preform heated, a stretch rod pushing down and air inflating it into the mould in one continuous motion (glow PREFORM, MOULD)
- comment question: Which one surprised you, 1, 2 or 3? 👇
- possible Amazon product type: reusable soda/sparkling-water bottle or home carbonation bottle
- sources: https://soclevertv.com/episodes/pet-bottle-petaloid-feet/ (cites Toyo Seikan + patents US3722725A, US3598270A) · https://www.researchgate.net/publication/301089546_A_Short_History_of_Stretch_Blow_Molding · https://www.plasticsnews.com/news/tethered-caps-mandatory-eu-summer-2024/ (EU Directive 2019/904, caps attached from July 2024, bottles up to 3 L) · https://www.beyondplastics.org/fact-sheets/tethered-bottle-caps · https://www.mjspackaging.com/blog/stretch-blow-molding-for-pet-how-preforms-become-bottles-jars/ · https://shhardapetindia.com/stretch-blow-moulding-how-pet-bottles-are-made/ (test-tube-shaped preform heated and blown)
### 18 Dec 2026 · OBJECT · Backpack "pig snout" (lash tab)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/backpack). For the second daily slot from 13 January (11 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/backpack.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready
- trend evidence: "Why Backpacks Have A Pig Snout Patch…" — @the_life_professor, Instagram, 572K views, 8.0x median (https://www.instagram.com/reel/DgxPj2sx9im); "how did I never know these?!" — @vasseurbeauty, Instagram, 1.6M, 66.2x (hidden-feature list, https://www.instagram.com/reel/DhBQLp-Epcn)
- search phrase: why do backpacks have a pig snout
- shape: reveal + loop (single fact; joke on line 6) · target 20–25 s · 60 words (~23.2 s)
- script:
  1. Why do backpacks have a pig snout?
  2. That patch is called a lash tab.
  3. Hikers threaded a strap through it
  4. to tie extra gear to the outside of the pack.
  5. Newer ones are rubber, because leather soaked up rain.
  6. Kayak life jackets have one too, for a knife.
  7. Your backpack has never seen a mountain.
  8. So when your friend asks, it's a hook, not a pig.
- last line: line 8, finished on 23 Dec (it used to stop after "asks")
- tagline: A HIKER'S HOOK
- Nev shots: (a) Nev squints at the patch on a school backpack, pokes a finger through a slot (line 1); (b) Nev on a snowy trail threads a strap through the tab and a coiled rope swings into place on the pack (line 3–4); (c) Nev at a desk with the same backpack holding only a laptop, looks out of the window at a far-off mountain, deadpan (line 7, joke)
- shot ideas: cutaway of the tab's two slots with a strap weaving through and gear clipping on (glow LASH TAB, SLOTS); leather tab darkening in rain (RED "SOAKS UP") vs. rubber tab beading water (GRN "WATERPROOF"); answer shot — a kayak life jacket with a knife clicking into its lash tab
- first frame (changed 30 Dec, STYLE.md "v21" A; seconds measured in the recording): the patch alone fills the picture, its two slots like nostrils, and from frame 0 a teal mitten pokes at one and the leather gives. On "pig" (1.4 s) a real pig's snout
  sits in the same place, the same size, and sniffs; on "isn't" (3.0 s) it is the patch again. The snout is one of the two AI clips (V27 B: an animal is what they are good at), made from our own frame. The strap isn't shown before "strap" (7.1 s).
  Was: "first frame moving — slow orbit around a backpack, the diamond patch catching the light, sonar pulse on it". Going around a thing is not something happening to it
- what goes wrong without it (new 30 Dec, "v21" B), 6.2 to 10.8 s: Nev's pack is full to the top, he pushes the rolled mat in and it pops out again, twice; on "both nostrils" (7.6) the strap goes through, on "tied" (9.1) it pulls tight and the mat stays outside
- comment question: Did you know it had a name? Yes or no 👇
- possible Amazon product type: backpack with a lash tab / small carabiner clips for bags
- sources: https://www.businessinsider.com/lash-tabs-square-patch-backpacks-hiking-gear-trend-2017-1 (name "lash tab or pig snout"; outdoor packs, string passed through to fasten equipment; rubber and plastic replaced leather as weatherproof alternatives; also on personal flotation devices for knives and whistles; now added for a vintage look) · https://www.nrs.com/learn/remove-knife-from-pfd-lash-tab (knife held in a PFD lash tab) · https://www.jandd.com/Lash+Tab+Sewable+or+Squadron+2+and+6+slot/p338.html (pack maker's lash tabs)
- note: do not claim a first year or "made for ice axes" — the only source for that (a leather-goods blog) had wrong dates.

### 18 Dec 2026 · OBJECT · Why the top pin on a UK plug is longer
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/uk_plug). For the second daily slot from 13 January (11 Jan run), above all for TikTok. FINAL WORDS AND SOURCES: engine/kit3d/scenes/uk_plug.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — UK topic for TikTok/Instagram (YouTube US may skip it)
- trend evidence: plug-prong-hole Shorts breaking out on YouTube — "The Real Reason Plug Prongs Have Holes", Factonomous Facts, 15.1K, 35x (https://www.youtube.com/watch?v=XQcIm3rxJXc); "Why Do Plugs Have Holes in Their Prongs?", Electricity In Motion, 25.8K, 19x (https://www.youtube.com/watch?v=1LuB4yQOu5E); "Why Do Plug Prong Holes?", Wait, They Made That?, 79.8K, 7.6x (https://www.youtube.com/watch?v=McoFNRH-0fQ) — the US version is saturated, so this is the UK plug's own secret
- search phrase: why is the top pin on a plug longer
- shape: try-it, single fact with loop · target 20–25 s · 60 words (~23.2 s)
- script:
  1. Why is the top pin on a plug longer?
  2. Grab your phone charger and look right now.
  3. On lots of chargers, that top pin is plastic.
  4. No wire, no electricity.
  5. It's a key.
  6. UK sockets hide their holes behind little shutters,
  7. and the longest pin pushes them open first.
  8. Your wall has a bouncer.
  9. So next time someone asks you, the long one is the key.
- last line: line 9, finished on 23 Dec (it used to stop after "asks you")
- tagline: THE PIN IS A KEY
- Nev shots: (a) Nev pulls a white phone charger off the wall and holds it up to his eyes (line 2); (b) Nev taps the plastic top pin — a hollow plastic "tok" (foley click), tilts his head (line 3–4); (c) a tiny bouncer-style shutter "arms crossed" blocking Nev's finger-sized toy key until the long pin arrives; Nev steps aside (line 8, joke — never show a finger or object going into a socket)
- shot ideas: first frame moving — a UK plug sliding toward a socket in slow motion, side view showing the top pin is longer; X-RAY of the socket: the long pin presses a ramp, the two shutters slide apart, then the short pins slide in (glow SHUTTER, EARTH PIN); cutaway of a phone-charger plug showing the top pin is solid plastic with no wire (YEL "PLASTIC"); `counter` 22.3 mm vs 17.7 mm pin length (BLU); answer shot — shutters closing again as the plug comes out
- comment question: Is your charger's top pin plastic? Yes or no 👇
- possible Amazon product type: UK USB-C wall charger (plastic top pin) or a UK extension lead — never socket covers (they can open the shutters)
- sources: https://en.wikipedia.org/wiki/BS_1363 (earth pin 22.3 mm vs line/neutral 17.7 mm; longer earth pin opens the shutters on many sockets; double-insulated appliances may use a plastic "insulated shutter opening device" the same size as an earth pin; sockets must have shutters; shutters make socket covers unnecessary) · https://electrical.theiet.org/media/1500/counterfeit-plugs-and-chargers.pdf (IET: plastic earth pin / ISOD "for shutter opening") · https://www.plugsocketmuseum.nl/AdapPlugs.html (ISOD instead of a brass earth pin)
- note: keep "on lots of chargers" — not every charger's top pin is plastic. Safety framing only; no demo of opening shutters.

### 18 Dec 2026 · HISTORY · Why traffic lights are red, yellow and green
- status: SCHEDULED for Mon 11 January, made in 3D on 30 Dec (videos_3d/traffic_lights.mp4, scene kit3d/scenes/traffic_lights.js; ids in STYLE.md "v27"). The picture version XQbruANVEEs is never published
- trend evidence: design-history "why is it this way" Shorts are breaking out — "Why Is EVERYTHING Made in a Rectangle?", JuzKun, 2.8M, 3.3x (https://www.youtube.com/watch?v=gDl-zHh3t34); "Why American Toilet Doors Don't Reach the Floor", Yago, 21.9K, 8.9x (https://www.youtube.com/watch?v=YQEV0AC49lU); "you build it" chain is the house rotation shape (Production v14). Topic picked to suit both audiences (London origin for TikTok UK, cars + US cities for YouTube US)
- search phrase: why are traffic lights red yellow and green
- shape: chain ("you build it") · target 30–45 s · 114 words (~44.1 s)
- script:
  1. Why are traffic lights red, yellow and green?
  2. Let's build one.
  3. It's 1868, outside Parliament in London.
  4. You want to move the carriages without a policeman waving his arms.
  5. A railway engineer, John Peake Knight, borrows the railway's trick:
  6. swinging signal arms by day,
  7. and a red or green gas lamp at night.
  8. A policeman works it with a lever.
  9. Less than a month later, a gas leak blows it up and injures him.
  10. Version one: cancelled.
  11. 1914, Cleveland. You swap the gas for electric lights.
  12. But drivers get no warning before the red.
  13. 1920, Detroit: policeman William Potts adds a third light in the middle, amber.
  14. Congratulations, you just built the traffic light.
- loop line: none (chain ends on the punchline; the last shot can cut back to the 1868 lamp glowing to make a soft visual loop)
- tagline: BORROWED FROM TRAINS
- Nev shots: (a) Nev as a Victorian policeman in a tall helmet, frantically waving at carriages outside Parliament (line 4); (b) Nev pulls the lever, the lamp flickers red, a puff of gas, BOOM — Nev left soot-black and blinking (line 9–10, joke; cartoon soot only, no injury shown); (c) Nev in a 1920s Detroit traffic tower clicks the new amber light on and gives a thumbs-up (line 13)
- shot ideas: hud YEAR 1868 → 1914 → 1920 → TODAY; first frame moving — a modern light flicking red→amber→green, then rewinding into a gas-lit iron pillar; railway signal arm morphing into the street signal (glow SEMAPHORE ARM, GAS LAMP); X-RAY of the hollow pillar filling with gas (`air` arrows) before the pop; `counter` 1868, 1914, 1920; answer shot — the three-lens head with the amber lens sliding in between (glow AMBER)
- comment question: Did you know the first one exploded? Yes or no 👇
- possible Amazon product type: — (history topic; optional traffic-light desk lamp)
- sources: https://en.wikipedia.org/wiki/History_of_traffic_lights (9 Dec 1868 outside the Houses of Parliament; semaphore arms + gas lantern showing red or green at night; exploded 2 Jan 1869 from a gas leak, injuring the policeman operating it) · https://www.bbc.co.uk/nottingham/content/articles/2009/07/16/john_peake_knight_traffic_lights_feature.shtml (BBC: Knight, installed 9 Dec 1868 at Great George St / Bridge St) · https://www.standard.co.uk/news/transport/the-worlds-first-traffic-light-was-installed-in-london-150-years-ago-but-it-soon-claimed-its-first-casualty-a4012031.html · https://en.wikipedia.org/wiki/Traffic_light (Knight a railway engineer; police constable operated it with a lever; Aug 1914 electric red/green light in Cleveland; 1920 William Potts, Detroit police, first light with amber) · https://www.trafficcontrolcorp.com/feeds/blog/first-traffic-light (5 Aug 1914 Cleveland red-and-green electric signal) · https://www.travelextra.ie/detroit-the-worlds-first-ever-set-of-traffic-lights/ (Potts added amber because red/green-only signals caused abrupt stops)
- note: don't name the 1914 inventor (sources disagree: Lester Wire vs James Hoge). Don't say which colour meant stop in 1868 (sources differ on which way round it was shown).

### 18 Dec 2026 · WHAT-IF/BODY · Why fingers wrinkle in water
- status: ready
- trend evidence: body explainers breaking out — "How Many Holes Does a Human Have?", @dennisdawg0, TikTok, 108.5K, 31.7x median (https://www.tiktok.com/@dennisdawg0/video/7715823435477290262); myth-busting framing ("Buttons That Do Nothing", @rachy.ofc, Instagram, 78.3K, 156x — https://www.instagram.com/reel/DgyZIpjBwhx); bath/personal-care angle for TikTok's UK women 18–34
- search phrase: why do your fingers wrinkle in water
- shape: myth-flip opener → what-if question ending (with a try-it beat on line 7) · target 30–45 s · 110 words (~42.6 s)
- script:
  1. Why do your fingers wrinkle in water?
  2. Most people think the skin soaks it up and swells.
  3. Your body is doing it on purpose.
  4. Water seeps into your fingertips and upsets their salt balance.
  5. Your nerves notice, and tighten the tiny blood vessels underneath.
  6. Less blood means less volume, so the skin folds into wrinkles.
  7. Next bath, watch: your fingertips go pale first.
  8. So why bother?
  9. In 2013, Newcastle University tested it.
  10. People moved wet marbles between tubs,
  11. and wrinkly fingers did it faster.
  12. The grooves push water away, like the tread on a tyre.
  13. So what if your fingers stayed wrinkly all the time?
  14. Would you take the grip?
- loop line: none (what-if ends on a one-line question)
- tagline: BUILT-IN TYRE TREAD
- Nev shots: (a) Nev in a bubble bath, holds up his teal mitten hands, they crinkle like a raisin — "Huh?" (line 1); (b) Nev races a smooth-handed twin moving marbles between two tubs; Nev's wrinkly hands win, marbles plinking (line 10–11); (c) Nev at a desk with permanently wrinkly hands trying to turn a page, shrugs at camera (line 13)
- shot ideas: first frame moving — a fingertip lowering into water, ripples, skin starting to pucker; CROSS-SECTION of a fingertip: water seeping in, a nerve fibre firing (glow NERVE), blood vessels narrowing (glow BLOOD VESSELS) and the surface folding (RED "NOT SWELLING" over the myth, GRN "SHRINKING" for the real answer); split screen car tyre tread channelling rain vs. wrinkled fingertip channelling water (arrows, `drops`); `counter` 2013; keep it a body fact only, no medical framing
- comment question: Do your fingers go pale first? Yes or no 👇
- possible Amazon product type: — (body topic, no product)
- sources: https://www.bbc.com/future/article/20220620-why-humans-evolved-to-have-fingers-that-wrinkle-in-the-bath (nerve-controlled vasoconstriction; salt balance change triggers nerve fibres; finger pads go pale; Newcastle 2013 marbles study; wrinkles channel water away) · https://pmc.ncbi.nlm.nih.gov/articles/PMC3639753/ (Kareklas et al. 2013, Biology Letters: wrinkles improve handling of submerged objects; caused by reduced pulp volume via vasoconstriction) · https://www.utmb.edu/mdnews/welcome/episode/why-do-we-prune-in-water (salt imbalance → nerves constrict blood vessels → less volume → wrinkles)

### 18 Dec 2026 · LIST · 3 buttons that do nothing
- status: used 2027-01-09 / episode 35, in REALISTIC 3D (videos_3d/buttons.mp4, 39 seconds). It took the place of the picture version on all four platforms on 27 Dec, after his yes (ids: "SWAPS DONE" at the end of this file). Don't write or make it again
- trend evidence: "Fl crashed… (Buttons That Do Nothing)", @rachy.ofc, Instagram, 78.3K views, 156.2x median (https://www.instagram.com/reel/DgyZIpjBwhx); myth/"the real reason" framing across this week's YouTube outliers (plug prongs, manhole covers)
- search phrase: buttons that do nothing
- shape: list of 3 (number 1 most surprising) · story frame: MISTAKE (Nev presses harder every time, then sees why it never helps) · 35–40 s · 88 words; up to 10 more words are fine if a step isn't clear
- changed 26 Dec (STYLE.md "v18" B and "v21"): line 1 now names the best item, "Pressing harder doesn't help." is only shown (Nev in the lift), and the list has a finished last line
- script:
  1. Three buttons that do nothing. One may be your office thermostat.
  2. Number three. The door buttons on some London Tube trains.
  3. They only work once the driver switches them on.
  4. Number two. The door close button in American lifts.
  5. Since a 1990 disability law, doors must stay open long enough for someone on crutches or in a wheelchair.
  6. So in many lifts, it does nothing.
  7. Number one. That thermostat.
  8. In some buildings it's a dummy,
  9. fitted by heating engineers to cut complaints.
  10. And it worked. Fewer people called.
- last line: line 10, finished, over the visual punchline: the thermostat's back opens and there are no wires
- first frame (v21 A): the thermostat fills the picture, a teal mitten turns the dial, its open back shows no wires; no Nev face yet
- tagline: PRESS ALL YOU LIKE
- Nev shots: (a) Nev on a Tube train jabbing the glowing door button, doors stay shut, then open on their own when the driver's light comes on (line 2–3); (b) Nev in a lift hammering DOOR CLOSE faster and faster, doors keep calmly waiting (line 6, joke — foley rapid clicks); (c) Nev in an office cranking the thermostat to max, then peeking behind it: no wires — he slowly turns to camera (line 8–10)
- shot ideas: opening motion — a finger pressing a big glowing button with a satisfying click, then a wire behind it unplugging; Tube door cutaway showing the cab switch that "arms" the buttons (glow DRIVER SWITCH); lift door sensor timer counting down regardless of presses (BLU timer); `counter` 1990; answer shot — X-RAY of the wall thermostat with nothing connected (RED "NOT CONNECTED"), the real control hidden in the ceiling duct (glow REAL CONTROL)
- comment question: Which one surprised you, 1, 2 or 3? 👇
- possible Amazon product type: — (list; optional desk fan / heated desk pad for the "cold office" angle)
- sources: https://en.wikipedia.org/wiki/Placebo_button (Tube door buttons work only when the driver hands control to passengers; office thermostats in many US buildings are non-functional or limited) · https://www.popularmechanics.com/technology/design/g2802/common-placebo-buttons/ (Tube door buttons from 1938, later stripped of function; WSJ 2003 on dummy thermostats installed by HVAC technicians; elevator door-close buttons often don't work) · https://www.thecut.com/2016/10/the-soothing-futility-of-the-elevator-door-close-button.html (via NYT 2016: 1990 Americans With Disabilities Act requires doors to stay open "long enough for anyone who uses crutches, a cane or wheelchair"; 2003 survey — dummy thermostats "cut down the number of service calls") · https://www.nytimes.com/2016/10/28/us/placebo-buttons-elevators-crosswalks.html
- note: no numbers for how many buttons are dead — sources disagree (NYC walk buttons: 120 vs 750). Keep "some" / "many".

### 22 Dec 2026 · OBJECT · Why wooden floors have a hidden gap (Nev story)
- status: used 2027-01-07 / episode 33: STORY PILOT (27 Dec run only)
- trend evidence: "Why he…" animated stories from small channels, Dec 2026 (You Change History 15M, INNER DETOUR 4.8M, Why Though? 4.4M). Format only; the topic and script are ours. Before making it, search once to check none of them has done this topic.
- search phrase: why do wooden floors have a gap
- shape: Nev story, ~50–58 s at 155–170 wpm with a pause before lines 3, 6, 15 and 17 (changed 23 Dec; if it runs over 58 s, cut line 12 or 16, never speed the voice up)
- on-screen title: WHY HE LEFT A GAP / IN HIS NEW FLOOR · YouTube title: Why He Left a Gap in His Brand-New Floor
- script (one line per caption line):
  1. He lays a brand-new wooden floor, then stops a finger's width short of the wall.
  2. His neighbour takes one look, and laughs.
  3. "You ran out of wood."
  4. So next door, he fits his own floor tight. Wall to wall. No gap.
  5. All winter, it looks flawless. He mentions it daily.
  6. Then comes a hot, sticky summer.
  7. One board creaks. Then another.
  8. By August, there's a hill in his living room.
  9. The sofa has started to slide.
  10. He bangs on the door. "Why is yours still flat?"
  11. Because wood soaks up moisture from the air, and every board swells a little wider.
  12. Like a sponge, just very, very slowly.
  13. One board barely changes. But line up forty, and the floor needs somewhere to go.
  14. Leave a gap, and it slides in quietly.
  15. Leave none, and the only way out is up.
  16. Never noticed it? It's hiding under the trim along your wall.
  17. So the neighbour buys new wood. And this time, he leaves a gap.
- last line: line 17, finished on 23 Dec (it used to stop after "this time"); the picture (he stops a finger's width short of the wall) still flows into the first shot. Tagline: LET IT BREATHE
- clips (about 9 × 5 s, one action each): (1) Nev sets the last board and stops, a clear gap to the wall; (2) Bo leans in at the door, points, shoulders shaking; (3) Bo hammers his last board in tight, pats the wall; (4) Bo polishes a perfect floor, snow outside the window; (5) summer sun, boards creak and begin to lift; (6) the floor is a hill and the sofa slides down it, Bo holding on; (7) CUTAWAY side view: boards swelling, sliding under the skirting board into the gap; (8) CUTAWAY side view: no gap, boards push the wall and tent upwards; (9) Bo lays new boards and stops short, Nev nods.
- text: captions, plus GAP (GRN) on clip 7 and NO GAP (RED) on clip 8, never together
- foley: hammer thuds, creak, wood pop, sofa slide, one "Huh?" from Bo
- comment question: Did you know your floor needs a gap? Yes or no 👇
- facts to keep exact: "forty boards", the neighbours and "August" are the story, not claims. The gap is typically 10–15 mm in the UK and about 3/4 inch in US advice, so say "a finger's width", no number. Applies to solid and engineered wood floors in general; don't say every floor buckles.
- possible Amazon product type: flooring spacers / fitting kit
- sources: https://ifcii.org/how-flooring-inspectors-evaluate-hardwood-floor-expansion-gaps/ (gap lets the floor move with humidity; without it pressure can lead to buckling; hidden behind baseboards) · https://nwfa.org/wp-content/uploads/2026/02/NWFA-Installation-Guidelines.pdf (definition of expansion space) · https://flooring365.co.uk/help-centre/do-i-need-expansion-gaps-when-fitting-wood-flooring (10–15 mm)

### 23 Dec 2026 · OBJECT · The hidden lock in a jeans zipper (3D)
- status: used 2027-01-05 / episode 31: 3D TEST (27 Dec run) — story rewritten and Nev added 23 Dec evening; finished if videos_3d/zipper.mp4 is in the repo, else only Liam's voice is missing: engine/kit3d/scenes/zipper.json and .js (script, sounds, sources inside)
- search phrase: why does my zipper keep falling down · title: The Hidden Lock in Your Zipper · follow-up of the jeans rivets
- comment question: Did you know the tab was a lock? Yes or no 👇 · possible Amazon product type: replacement zip slider kit
- caption note: "If it still slips with the tab flat, the slider is worn."

### 23 Dec 2026 · OBJECT · The steel ball that locks your seat belt (3D)
- status: used 2027-01-10 / episode 36: 3D TEST (27 Dec run) — story rewritten and Nev added 23 Dec evening; finished if videos_3d/seatbelt.mp4 is in the repo, else only Liam's voice is missing: engine/kit3d/scenes/seatbelt.json and .js
- search phrase: why does my seat belt lock · title: The Hidden Steel Ball in Your Seat Belt · follow-up of the car features
- comment question: Has yours ever locked when you were parked? Yes or no 👇 · Amazon product type: none (safety part)
- note: designs differ (some use a small pendulum instead of a ball), so keep "in many cars" in the script and the caption

### 23 Dec 2026 · HISTORY · The water plug in every toilet (3D)
- status: used 2027-01-08 / episode 34: 3D TEST (27 Dec run) — story rewritten and Nev added 23 Dec evening; finished if videos_3d/toilet.mp4 is in the repo, else only Liam's voice is missing: engine/kit3d/scenes/toilet.json and .js
- search phrase: why is there always water in the toilet · title: The Hidden Plug in Your Toilet · bathroom, follow-up of the towel
- comment question: Did you know it was a plug? Yes or no 👇 · possible Amazon product type: toilet brush set, or none
- caption note: the queen's toilet was made by her godson John Harington in the 1590s and had no bend in the pipe; the watchmaker is Alexander Cumming (patent 1775); a drain that isn't used for weeks dries out and lets the smell in

### 24 Dec 2026 · LIST · 3 more hidden things on planes
- status: used 2027-01-03 / episode 37, in REALISTIC 3D (videos_3d/planes.mp4, 51 seconds). It took the place of the picture version on all four platforms on 27 Dec, after his yes (ids: "SWAPS DONE" at the end of this file).
  First made for: 27 DEC RUN, Sunday 3 January (approved by Aakarsh on 24 Dec; an exception to "planes at most every second week", because
  3 January is one of the busiest travel days of the season and the first plane list is our best YouTube video so far)
- trend evidence: our own "3 hidden things on every plane" (23 Dec): 21,600 YouTube views in 14 hours against a usual 1,250, 77.4% stayed to watch (best of all our videos)
- search phrase: hidden things on planes
- REWRITTEN on 27 Dec for realistic 3D (STYLE.md "v22"): these lines, Liam's recording (engine/vo/planes) and the 3D scene (engine/kit3d/scenes/planes.js) belong together. If videos_3d/planes.mp4 is in the repo, the video is finished: use it as it is
- shape: list of 3 (number 1 most surprising) · story frame: MYSTERY (line 1 says "bedroom", only number 1 explains it) · 126 words, about 51 s
- on-screen title: 3 MORE HIDDEN THINGS / ON PLANES · YouTube title: 3 More Hidden Things On Planes ✈️
- script:
  1. Three more hidden things on planes. One is a bedroom.
  2. Number three. The white spiral in the engine.
  3. When the blades spin, you can't see them. Like a fan.
  4. And the ground crew wears ear protection. So how do they know it's on?
  5. That swirl. If it's a blur, stay back.
  6. Number two. The yellow hook on the wing.
  7. After a landing on water, you may have to wait out here.
  8. It's wet. It's slippery. So a rope clips on, from the door to the hook.
  9. Number one. Nev thinks this door is the toilet.
  10. But on some long-haul planes, there are stairs behind it.
  11. And up there, two rows of beds for the crew.
  12. So next time you hear snoring on a plane, look up.
- last line: line 12, finished; the picture (the cut-open plane, Nev in his seat looking up) flows into the first shot. Tagline: NOT THE TOILET
- five openings (line 1 is the strongest because it says what the best item is and carries the search phrase): "Three more hidden things on planes. One is a bedroom." (list) ·
  "This door on your plane is not a toilet." (contradiction) · "Where does the crew sleep on a long flight?" (question) · "Someone is asleep above your seat right now."
  (start in the middle) · "On your next flight, count the toilet doors. One's lying." (try it)
- Nev shots: (a) Nev in the aisle in front of a narrow door between two toilet doors, knees together, waiting; the door opens a crack: warm light, a narrow staircase, a row of
  beds at the top. This is shot A, the hook clip and the punchline (line 9: he realises); (b) Nev in a hi-vis vest and ear defenders takes a step back from the engine (line 5); (c) Nev
  stands calmly on the wing above flat water, holding the rope (line 8). Calm pictures only: no panic, no crash, nobody in the water.
- first frame (v21 A, 26 Dec): the door already half open, the lit stairs and beds fill most of the picture; Nev small in a lower corner, seen from behind
- shot ideas (4 pictures): the door and stairs (A); the engine from the front, white spiral on the nose, blades blurred, red air arrows going in (glow SPIRAL); the wing with the yellow
  hook, the rope running from the open exit to it (glow HOOK); CUTAWAY of the rear of the plane: rows of seats below, the narrow stairs, beds above the ceiling (answer shot, glow
  CREW BEDS). If credits are short, drop the cutaway and use a wider crop of A for line 11. No airline names, logos or liveries.
- foley: engine whine rising and falling, carabiner click, soft water, door latch, one snore from above; Nev `vox` "Huh?" on line 9
- comment question: Which one surprised you, 1, 2 or 3? 👇
- tomorrow line: "Tomorrow: why your sink has a second hole" (the sink video on 4 January is already scheduled)
- facts to keep exact: the spiral warns people on the ground; that it scares birds away is unproven (Boeing and Rolls-Royce say it doesn't), so never say it. The hooks are for the life lines at the
  wing exits (Airbus A320 and similar), not for tying the plane down. The beds are above the cabin on the 787, the A350 and many 777s; on some A330s they are downstairs and on the
  767 there are only curtained seats, so keep "some long-haul planes" and "may". CNN: passengers do mistake the door for the toilet.
- Amazon product type: none
- sources: https://aerosavvy.com/aircraft-engine-spirals/ (quotes Rolls-Royce and Boeing) · https://blog.klm.com/whats-that-comma-doing-in-that-engine/ ·
  https://flightsafety.org/asw-article/survival-on-the-hudson-expanded-version/ (life lines are anchored to a point on top of each wing and keep people safe on it) ·
  https://simpleflying.com/why-do-airliner-wings-have-little-yellow-hooks/ · https://www.cathaypacific.com/cx/en_GB/inspiration/cathay-stories/cabin-crew-sleep-long-haul-flights.html
  (the airline itself: made to look like a toilet door, above the back of economy, eight bunks on the 777-300ER) · https://amp.cnn.com/cnn/travel/article/airplane-crew-sleeping-quarters-cmd

### 24 Dec 2026 · LIST · 3 hidden things on baby gear
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/baby_gear). For Thursday 14 January (3 Jan run); TikTok gets baby_gear_uk. FINAL WORDS AND SOURCES: engine/kit3d/scenes/baby_gear.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready: 3 JAN RUN, one of the four or five lists of the week 12–18 January (approved by Aakarsh on 24 Dec, to reach new parents)
- why: 51% of our YouTube views come from people aged 25 to 44 (24 Dec, last 28 days). New parents follow topics, not a childlike voice, so the video speaks to adults.
- search phrase: why do baby bodysuits have flaps on the shoulders
- shape: list of 3 (number 1 most surprising, answered within 5 seconds) · target 35–40 s (STYLE.md "v22": 90–125 words) · 94 words (~36 s; was 86)
- on-screen title: WHY BABY BODYSUITS / HAVE SHOULDER FLAPS · YouTube title: Why Baby Bodysuits Have Flaps On The Shoulders
- script:
  1. Why do baby bodysuits have flaps on the shoulders?
  2. They're an emergency exit, for the worst diaper of your life.
  3. Number three. The yellow line on many diapers.
  4. It turns blue when it's wet. No sniffing needed.
  5. Number two. The holes in a pacifier.
  6. American rules demand at least two, so air can get through.
  7. Number one. A diaper explodes. Pull the bodysuit up, and the mess meets the hair.
  8. So the flaps open wide, and it comes off downwards, over the legs.
  9. So at three in the morning, you'll know the way out.
- changed 27 Dec (STYLE.md "v21" B and C: what goes wrong comes in line 2 instead of line 7, and line 8 follows from line 7): line 2 was "They're an emergency exit, and they're number one."; line 7 was
  "Number one. When a diaper explodes, don't pull the bodysuit up."; line 8 was "The flaps open wide, so it comes off downwards, over the legs." No new facts.
- last line: line 9, finished. Tagline: EMERGENCY EXIT
- five openings: "Why do baby bodysuits have flaps on the shoulders?" (question, strongest: search phrase and first frame say the same) · "Those shoulder flaps are an emergency exit."
  (contradiction) · "It's 3 a.m. The diaper has failed." (start in the middle) · "Three things on baby gear nobody explains to new parents." (list) · "Pull a baby bodysuit down, not up." (try it)
- FOR ADULTS, so YouTube can't read it as made for kids (STYLE.md "Nev and the narrator"): the narrator talks to parents, no baby talk, no lullaby or nursery music, no toys, audience stays "not made for
  kids". Never show a baby: only the clothes and the things. Nev is the tired parent (line 9), never the baby. No care, health or sleep advice, and never say a product is "safe" or "safer".
- Nev shots: (a) Nev at a changing table at night, a small bodysuit held at arm's length, both flaps stretched wide (hook clip and punchline); (b) Nev sniffs a folded clean diaper, then sees the line
  turn blue and drops it (line 4, the joke)
- first frame (changed 27 Dec): the bodysuit fills the picture on a simple grey form, two teal mittens pull both flaps wide open, and by second 3 the whole bodysuit has slid down and off in one go; Nev's face comes
  later. Was: "the bodysuit fills the picture, two teal mittens pull both flaps wide open". Why: in the strongest videos of 27 Dec the thing itself changes within three seconds (learnings.md)
- shot ideas (4 pictures): the bodysuit with its overlapping flaps, opening (A); a folded diaper with the line going from yellow to blue (`label` BLU "WET"); a pacifier shield from the front, air arrows through
  the two holes (glow HOLES); CUTAWAY steps of the empty bodysuit sliding down off a simple grey form, arrows pointing down, a green tick (answer shot)
- words: Liam says diaper and pacifier; the labels add the UK words once each, NAPPY and DUMMY. TikTok caption uses the UK words.
- foley: fabric stretch, a soft splat, one Nev "Ugh", popper clicks
- comment question: Did you know about the flaps? Yes or no 👇 · "Send this to someone with a new baby"
- facts to keep exact: "many diapers", not all; the line goes yellow to blue or blue-green; the holes rule is US federal law (16 CFR 1511.3: at least two holes, 5 mm or more); don't describe an accident.
- Amazon product type: none (rule: never on things aimed at children)
- sources: https://www2.hm.com/en_asia1/baby/hm-baby/4107a-life-with-baby-landing-page/4107c-comfort-and-quality.html (the maker: shoulder flaps let you roll the whole bodysuit down) ·
  https://www.patpat.com/blogs/age-and-stage/baby-onesies-by-stage · https://www.thegrocer.co.uk/news/huggies-rolls-out-colour-change-nappy/229646.article (yellow to blue-green when damp) ·
  https://uk.news.yahoo.com/parents-left-mind-blown-realising-070645838.html (not every nappy has it) · https://www.law.cornell.edu/cfr/text/16/1511.3 · https://www.cpsc.gov/node/42483

### 24 Dec 2026 · OBJECT · Why keys have teeth (3D)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/keys). For Monday 25 January (11 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/keys.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — good in 3D (since STYLE.md "v22" a candidate for the second daily slot or one of the one or two other videos of a week; follow-up of the padlock)
- trend evidence: "How does metal remember a song?" (music box: pins at set places, the same idea as a key), @next.chapters.studios, Instagram, 36.8K views, 179.7x median (https://www.instagram.com/reel/DhRK01QNAW1); the bank pen cut open in 3D, @trialandeureka, TikTok, 1M, 4.7x (https://www.tiktok.com/@trialandeureka/video/7720613660934049076). Own evidence: the padlock reached twice our median on two platforms or more
- search phrase: why do keys have teeth · title: The Hidden Code on Your House Key
- shape: myth-flip, single fact · target 20–25 s · 62 words (~24.0 s); 3D story version 85 words (~32.9 s)
- script (picture version):
  1. Why do keys have teeth? Not for grip.
  2. They're a code.
  3. Nev's is one notch off. He lives outside now.
  4. Because your lock hides pins on springs,
  5. and each notch lifts one to its own height.
  6. Get every pin level, and it opens.
  7. But in 2008, scientists copied a key from a photo, 195 feet away.
  8. So no keys in your selfies.
- script (3D story version, 75–90 words):
  1. Why do keys have teeth? Not for grip.
  2. They're a code.
  3. Nev's key is one notch off. He lives outside now.
  4. Because inside your lock sit five or six little pins, on springs.
  5. Each notch lifts one pin to its own exact height.
  6. Get every pin level, and the lock lets go.
  7. Egyptians did it with wooden pins, about four thousand years ago.
  8. But in 2008, scientists copied a key from a photo taken 195 feet away.
  9. So keep your keys out of your selfies.
- changed 27 Dec (STYLE.md "v21" B and C: what goes wrong now comes in line 3, and the pins explain why). Picture version was: 3 "Inside your lock are pins on springs." 4 "Each notch lifts one pin to its own height."
  5 "Nev's key is one notch off. He lives outside now." 7 "In 2008, scientists copied one from a photo taken 195 feet away." 3D version was: 3 "About four thousand years ago, Egyptians locked their doors with wooden
  pins." 4 "Yours still does it, with five or six little pins, on springs." 6 Nev's line, 8 without "But". No new facts.
- last line: finished ("v19"); the picture (the key sliding into the cut-open lock) runs into the first frame. Tagline: IT'S A CODE
- five openings: "Why do keys have teeth? Not for grip." (question + flip, strongest: the search phrase, and the frame shows the teeth) · "Your front door key is a number." (contradiction) · "Look at your key. Those notches are a code." (try-it) · "Somebody just read your key from a rooftop." (start in the middle) · "One of these two keys opens the door. Spot it." (choice)
- Nev shots: (a) Nev outside a front door in the rain pushes at a key that won't turn, looks at it, looks at the door (joke line); (b) Nev rides on top of one lock pin and is lifted to exactly the right line; (c) Nev holds his keys up next to his face for a selfie, stops, and slides them into his hoodie pocket (last line)
- shot ideas: first frame moving: a lock cut open lengthwise, the key sliding in, the pins hopping over the teeth; answer shot (X-RAY): five pins at different heights, then all the joints level on one glowing line and the barrel turns; glow labels PINS, NOTCH, LEVEL LINE; a wrong key leaves one pin sticking out (RED "TOO HIGH"); the photo: a café table seen from a roof, `counter` 0 to 195 with "FEET" (BLU, "about 59 m")
- comment question: Ever posted a photo of your keys? Yes or no 👇
- possible Amazon product type: key organiser / key cover caps
- facts to keep exact: true for the common pin lock ("Yale" type), not for every lock, so "your lock" in the script and "most front-door locks work like this" in the caption. The researchers worked at UC San Diego (2008); 195 feet is the distance of the photo they decoded. The Egyptian locks are "as far back as about 2000 BC" for the principle: keep "about". Never show or explain how to open a lock without its key, or how to copy one. No oil tip (locksmiths disagree about it).
- sources: https://jacobsschool.ucsd.edu/news/release/791 (the university itself: the bumps and valleys are a numeric code, 5 or 6 cuts, key decoded from 195 feet, "treat your keys like your credit card") · https://www.nbcsandiego.com/news/local/spying_on_your_keys/1842535/ · https://en.wikipedia.org/wiki/Pin_tumbler_lock · https://www.scienceabc.com/innovation/pick-door-locks-pin-tumbler-sherlock-doors-open (pins, springs, shear line, about 4,000-year-old wooden locks) · https://www.yaledws.co.uk/uk/en/about-us/history-of-yale/the-yale-pin-tumbler-invention
- note: another account posted "Never post a photo of your house keys" this week (https://www.instagram.com/reel/DhQprhHAfae/). Ours starts from the teeth; keep our own words and pictures.

### 24 Dec 2026 · OBJECT · How stripes stay in toothpaste (3D)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/toothpaste). For Wednesday 20 January (11 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/toothpaste.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — good in 3D (since STYLE.md "v22" a candidate for the second daily slot or one of the one or two other videos of a week; bathroom, suits both audiences)
- trend evidence: "How do the stripes stay in toothpaste? 🪥", @brain_sparkproject, Instagram, 357.3K views, 389.7x median, an account with 38 followers (https://www.instagram.com/reel/DhLgPRmDN3O); "Why does a chocolate orange break into 20 slices?", @cutaway.labs, Instagram, 273.6K, 18.1x (https://www.instagram.com/reel/DhIujn_x-ZI)
- search phrase: how do stripes stay in toothpaste · title: What's Hidden Inside Striped Toothpaste
- shape: story of one odd experiment, single fact · target 20–25 s · 62 words (~24.0 s); 3D story version 87 words (~33.7 s)
- script (picture version):
  1. How do stripes stay in toothpaste?
  2. In many tubes, they're already in there, side by side.
  3. From above, it's a pizza.
  4. In 2021, a man cut his tube open and stirred it grey.
  5. He squeezed. Stripes.
  6. The paste is so thick, the edges slide out first,
  7. and his knife never reached them all.
  8. So squash it all you like. The stripes win.
- script (3D story version, 75–90 words):
  1. How do stripes stay in toothpaste?
  2. In many tubes, they're already in there, side by side.
  3. From above, it's a pizza.
  4. So surely you can mix them up?
  5. In 2021, a man cut his tube open and stirred it grey with a knife.
  6. He squeezed. Out came perfect stripes.
  7. The paste is so thick, the edges slide out first,
  8. and his knife never reached them all.
  9. Nev is still squashing his. He's been at it since breakfast.
  10. So squash the tube all you like. The stripes win.
- last line: finished; the picture (a fresh stripe landing on the brush) runs into the first frame. Tagline: THE STRIPES WIN
- five openings: "How do stripes stay in toothpaste?" (question, strongest: the search phrase over a tube cut open) · "He stirred his toothpaste with a knife. It didn't work." (start in the middle) · "You can't mix this. A man really tried." (contradiction) · "Squash your toothpaste tonight. Then look at the stripes." (try-it) · "Somebody put a pizza in your toothpaste." (odd)
- Nev shots: (a) Nev at the sink squashes a tube with both mittens, squeezes: perfect stripes, he freezes; (b) Nev (as the man of 2021) stirs a cut-open tube until it's grey, very pleased with himself; (c) Nev sits on the tube, stripes shoot onto the brush, he gives up
- first frame (changed 30 Dec, STYLE.md "v21" A; seconds measured in the recording): the open end of the tube fills the picture and from frame 0 a fat striped ribbon comes out towards us; by second 2 two mittens behind it squash and twist the tube as
  hard as they can, and the stripes stay perfect. That is the question, without a word. The tube isn't opened before "already in there" (4.1 s), seen from above on "pizza" (8.7 s).
  Was: "a clear tube cut open lengthwise, two colours lying side by side". That is the answer, four seconds before he says it, and nothing happens in it
- the long pause after "He squeezed" (19.3 to 20.5 s): his thumb presses, the grey paste bulges in the opening and stops; on "Out" (20.5) the first clean stripe comes
- shot ideas: answer shot (CUTAWAY): the grey stirred patch stays in the middle while striped paste slides out along the walls (glow EDGES, MIDDLE; year stamp 2021); the tube seen from above as pizza slices; use invented colours and a blank tube, no brand
- comment question: Ever tried to mix them? Yes or no 👇
- possible Amazon product type: toothpaste squeezer / tube roller
- facts to keep exact: "in many tubes": this is how Colgate says it fills its own. Some other tubes add the stripe at the nozzle through small holes, so never say "every". The man really did mix part of the paste; the stripes came from the edges his knife missed, and it would have come out grey in the end. No advice about teeth or which paste is better (topic only: the stripes).
- sources: https://www.aip.org/inside-science/how-the-toothpaste-got-its-stripes (American Institute of Physics with Colgate's head of research: loaded like pizza slices, edges come out first, the knife experiment of November 2021) · https://www.colgatepalmolive.com/en-us/news/toothpaste-stripes-innovation-explained (the maker; more than 20 million views)
- note: different item from our "coloured square on toothpaste" (8 Dec). Don't mention the square.

### 24 Dec 2026 · HISTORY · Why the tab stays on a can (3D)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/can_tab). For Friday 22 January (11 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/can_tab.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — good in 3D (3 Jan run: the history video of the week 12–18 January, or a candidate for the second daily slot)
- trend evidence: "How You Invented the Zip Tie 🔗", Hidden Mechanic, YouTube Short, 140.1K views, 2.5x, same chain shape (https://www.youtube.com/watch?v=S7fAxlIMDdk); "Why Is the Bottom of a Soda Can Dented?", korushikii, YouTube Short, 71K, 8.1x (https://www.youtube.com/watch?v=qr4LhK5VVN4)
- search phrase: why does the tab stay on a can · title: Why the Tab Stays on Your Can
- shape: chain ("you build it") · target 30–45 s · 93 words (~36 s)
- script:
  1. Why does the tab stay on a can?
  2. Because the old one drew blood.
  3. It's 1959. You're at a picnic with no opener.
  4. So you use the car.
  5. You want a can that opens itself, so you rivet on a ring.
  6. It works! But now you're holding sharp metal.
  7. So you drop it on the beach. Everybody does.
  8. Now people are cutting their feet.
  9. So in 1976, an engineer patents one that never comes off.
  10. It pushes a little door in, and stays put.
  11. It used to bite. Now it just hangs around.
- changed 26 Dec (STYLE.md "v21" G): was "Congratulations, you just built the can tab.", an ending half the niche now uses
- last line: finished (the chain's punchline); the picture (the tab folding back and staying put) runs into the first frame. Tagline: IT USED TO BITE
- five openings: "Why does the tab stay on a can?" (question, strongest: the search phrase, answered in the next line) · "This little ring used to cut people's feet." (contradiction) · "You're at a picnic. Nobody brought an opener." (start in the middle) · "Open a can. Now try to lose the tab." (try-it) · "A man opened his drink with his car. You use his idea." (odd)
- Nev shots (he is the "you", so he isn't named): (a) Nev at a 1959 picnic holds a sealed can, pats his empty pockets, slowly turns to the car; (b) Nev pulls the ring off, proud, then looks at the sharp strip in his mitten and drops it on the sand; (c) Nev hops on one foot past a beach full of rings (cartoon hop: no blood, no wound), then opens a modern can and tugs at a tab that won't leave
- shot ideas: first frame moving: a can lid cut open from the side, the tab lifting and the little door swinging in; year stamp 1959 → 1976 → TODAY; answer shot (CUTAWAY): rivet, scored line, the door bending inwards and staying attached (glow RIVET, SCORE LINE, DOOR); RED "SHARP" on the old strip, GRN "STAYS ON" on the new tab; blank can, no brand
- comment question: Do you remember pull-off rings? Yes or no 👇
- possible Amazon product type: can opener ring for stiff tabs / reusable can lids
- facts to keep exact: the picnic is told "as the story goes" by the museum in Dayton: Ermal Fraze opened his drink on his car (fin or bumper, sources differ, so "use the car"). It was beer: say "drink", show a blank can. Fraze's ring was sold from the early 1960s. 1976 is the year of the stay-on tab's patent (Daniel Cudzik, Reynolds Metals). These are American dates. Swallowed rings are documented too, but leave them out (injury story). The tab as "two levers in one" is disputed: left out.
- sources: https://www.smithsonianmag.com/innovation/how-popping-open-a-can-became-the-sound-of-summer-180982527/ (picnic 1959, rivet, litter, cuts, stay-on tab patented 6 July 1976) · https://tedium.co/2023/07/05/aluminum-beverage-can-opener-history/ (car bumper, litter, sharp metal, Cudzik) · https://patents.google.com/patent/US3967752A/en · https://soda.sou.edu/cans/ANTH02m_schr.xx.02.pdf (thrown-away tabs had cut feet and hands)
- note: the soda bottle list (1 Jan) is about bottles; keep at least a week between them.

### 24 Dec 2026 · WHAT-IF/BODY · Why you can see your breath in the cold
- status: FINISHED IN 3D (30 Dec), goes out Wed 13 January: videos_3d/breath.mp4 (scene kit3d/scenes/breath.js, opens with our AI clip br_cloud), one file for all four platforms, Facebook a copy from ai_mark.py; the 3 Jan run uploads it after Aakarsh's yes. It is that week's what-if/body video, don't make another one.
  Texts: captions_2027_01_03.py, "ep32_breath" (change the "Tomorrow" line). Cover: covers/yt/breath.jpg. The picture version (Dw3wG3totHc, videos_2027-01-12/ep32_breath*.mp4) is never published. SEASONAL: best in January
- trend evidence: "How a Hole in the Street Becomes a Steam Chimney ♨️", @insidesciencestories, Instagram, 270.8K views, 34.9x median, two days old (https://www.instagram.com/reel/DhQokHQRpJZ); physics you can see also travels on TikTok: "The Liquid Hammer Toy", @vynoxlife, 419.6K, 287.5x (https://www.tiktok.com/@vynoxlife/video/7719417652195675422)
- search phrase: why can you see your breath in the cold · title: Why You Can See Your Breath in the Cold
- shape: what-if with a "try it right now" moment · target 30–45 s · 115 words (~44.5 s); if it runs over 45 s, cut line 9 to 11 as a block, never speed the voice up
- script:
  1. Why can you see your breath in the cold?
  2. You're making a cloud. A real one.
  3. Your breath is warm, and full of water you can't see.
  4. Cold air chills it into tiny floating drops.
  5. Nev thinks he's a dragon. He's weather.
  6. Now try this. Breathe on your hand with your mouth wide open. Warm.
  7. Now blow through tight lips. Cold.
  8. Same breath. The fast one just drags cooler air along.
  9. And tonight, look at the kettle.
  10. Right at the spout, there's a gap with nothing in it.
  11. That gap is the real steam. It's invisible.
  12. So what if you could see every breath, all year?
  13. Would you still sit that close on the bus?
- last line: a finished one-line question (what-if); the picture (Nev's breath cloud on a cold street) runs into the first frame. Tagline: YOU MAKE CLOUDS
- five openings: "Why can you see your breath in the cold?" (question, strongest) · "You made a cloud on your way to work." (contradiction) · "Breathe on your hand. Now blow on it." (try-it) · "It's freezing, and Nev thinks he's a dragon." (start in the middle) · "That white stuff from your kettle isn't steam." (myth-flip, runner-up)
- Nev shots: (a) Nev on a frosty street puffs a big cloud, spreads his arms like a dragon; a tiny rain cloud settles over his head (joke line); (b) Nev breathes on his mitten, then blows on it, two different reactions; (c) Nev on a bus where every passenger has a visible cloud, he slides one seat away (last line). Nev has no mouth: the cloud appears in front of his face
- first frame (v21 A, 26 Dec): the cloud fills the picture and rolls towards us, Nev small behind it
- shot ideas: first frame moving: a warm cloud rolling out into blue cold air; answer shot (CLOSE-UP): invisible vapour arrows leave warm, hit cold air and turn into tiny round drops (glow WATER DROPS); split screen open/tight with RED "WARM" and BLU "COLD" and the cooler air pulled along by `air` arrows; the kettle spout from the side, the clear gap marked by a pulse (glow REAL STEAM). On the kettle shot always the label "LOOK, DON'T TOUCH"
- comment question: Did you try it? Warm or cold? 👇
- possible Amazon product type: — (body topic, no product)
- facts to keep exact: everyday physics only, nothing about lungs, colds or health. The kettle is for looking at: steam burns, so nobody, Nev included, puts a hand near it. The tight-lips breath feels cold because it is fast and pulls in the room's cooler air; don't say the breath itself cools down. Not used: "you can't see your breath in Antarctica" (no two solid sources).
- sources: https://www.loc.gov/everyday-mysteries/browse-all-questions/item/why-do-i-see-my-breath-when-its-cold-outside/ (Library of Congress: droplets, a small misty cloud) · https://www.nsta.org/science-and-children/science-and-children-january-2020/q-why-can-i-see-my-breath-cold-days (science teachers' association: vapour is invisible, the gap at the kettle spout) · https://indianapublicmedia.org/amomentofscience/clouds-kitchen.php (Indiana University: the clear gap is the actual steam) · https://www.scienceabc.com/eyeopeners/why-breath-feels-warm-open-mouth-cool-pursed-lips · https://physics.stackexchange.com/questions/7868/why-does-the-air-we-blow-exhale-out-from-our-mouths-change-from-hot-to-cold-depe (warm and cold breath)

### 24 Dec 2026 · design psychology · Why prices end in 99
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/prices99). For Monday 18 January (3 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/prices99.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — SEASONAL: January sales. For the 3 JAN RUN (PSYCH SLOT, week 12–18 January, not on a Saturday if the buttons list ran on one)
- trend evidence: "Why Is Everything $4.99 and Not $5?", Rungwell, YouTube Short, 18.7K views, 136x, a channel with 24 subscribers (https://www.youtube.com/watch?v=NFucAXOOqcQ); "Costco's Shopping Trick", FameFiles, YouTube Short, 758.2K, 16x, 13K views an hour (https://www.youtube.com/watch?v=wj5h3ieALkA); "3 MORE Tricks Stores Use to Make You Spend More", ricshortz, YouTube Short, 354.6K, 5.6x (https://www.youtube.com/watch?v=m6OkpG5aANA)
- search phrase: why do prices end in 99 · title: Why Prices End in 99
- shape: surprise from one experiment (contradiction in line 2), single fact · target 20–25 s · 59 words (~22.8 s)
- script:
  1. Why do prices end in 99?
  2. Because a nine can outsell a cheaper price.
  3. One catalogue tested the same dress at three prices.
  4. At 34 dollars, 16 people bought it.
  5. At 44, 17 did.
  6. And at 39? 21.
  7. Nev paid five dollars more, and thinks he won.
  8. So next time you see a nine, round it up. Then decide.
- last line: finished; the picture (since 29 Dec: back to the TWO dresses, $34 and $39) runs into the first frame. Tagline: ROUND IT UP
- five openings: "Why do prices end in 99?" (question, strongest: the search phrase, and the tag is the first frame) · "The dearer dress sold better." (contradiction, runner-up) · "Same dress, three prices. Which one sold most?" (choice) · "Find the nearest price tag. Look at the last number." (try-it) · "Nev just paid five dollars extra. He's thrilled." (start in the middle)
- Nev shots: (a) Nev in a shop looks along three identical dresses with the tags $34, $44 and $39 and walks straight to the $39 one; (b) Nev at the till, arms up like a champion, while a five-dollar note flutters out of his hoodie pocket (joke line); (c) Nev takes a marker and turns 39 into 40 on a tag, nods (last line)
- first frame (changed 29 Dec, night): TWO identical dresses fill the picture, big tags $34 and $39. From frame 0 parcels drop, and by second 3 the pile under the DEARER one is clearly taller. No numbers, no third dress. Was (27 Dec):
  "three identical dresses fill the frame, tags $34, $39 and $44, and in the first three seconds parcels drop under all three until the $39 pile is the tallest". Why: Liam holds the 21 back until second 18 ("And at 39? ... 21.", with a pause of
  about a second), and that opening had already shown the winner of the test. Now it shows only what line 2 says anyway (a nine can outsell a cheaper price)
- pictures for the recorded words (changed 29 Dec, night; lines 7 and 8 are new and had none):
  * line 3: everything is swept away, a third dress slides in, three tags, three empty places. Line 4: 16 and 17 are counted up. The place under $39 stays covered with a cloth. Line 5: the cloth holds through the pause and comes off
    exactly on "21" (18.0 s): that is the drop in the music. Piles in the true proportion 16, 21, 17; the 9 on the tag lights up
  * line 6: Nev at the till, arms up, a five-dollar note flutters out of his pocket
  * line 7: a catalogue opens; the page with a brand-new thing gets the bigger jump when its tag turns to a 9, the page with an old one a small jump. No numbers there: only "stronger for new items" is checked
  * line 8: Nev in front of a thing nobody knows the price of, tag "?", he shrugs; on "a nine" (30.6) the tag flips to $39 and he relaxes. Line 9: he turns 39 into 40 with a marker and stops to think, on "Then decide"
  * no shop names or logos
- comment question: Fell for this? Yes or no 👇
- possible Amazon product type: — (psychology topic; none)
- facts to keep exact: field test in an American mail-order clothing catalogue by Eric Anderson and Duncan Simester, published 2003. This dress: 16 sold at $34, 17 at $44, 21 at $39. All four dresses together: 46 (5 dollars lower), 45 (5 dollars higher), 66 with the 9 ending. The test was about prices ending in 9 dollars, so say "a nine", never "99 cents sells X% more". "Can outsell", not "always": the effect was weaker when the item already carried a "Sale" sign. Not used: "it was invented to stop cashiers stealing" (nobody can show it). Nothing about brains.
- sources: https://www.researchgate.net/publication/225849046_Effects_of_9_Price_Endings_on_Retail_Sales_Evidence_from_Field_Experiments (the study, table 1) · https://ideas.repec.org/a/kap/qmktec/v1y2003i1p93-110.html (its entry in the economics index) · https://papers.ssrn.com/sol3/papers.cfm?abstract_id=232542 (the same authors, 2000) · https://en.wikipedia.org/wiki/Psychological_pricing (origin unknown, competing stories)
- note: two other accounts posted this dress test this week (https://www.instagram.com/reel/DhQbXPfsqRo/, https://www.instagram.com/reel/DhSI98UI49-/): keep our own words, order and pictures. If the 27 Dec run hasn't used its design-psychology place, the buttons list stays first.

### 24 Dec 2026 · LIST · 3 hidden things on your shirt
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/shirt). For Saturday 16 January (3 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/shirt.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready — for the 11 JAN RUN (one of its two lists; the 3 Jan list is fixed, baby gear). Follow-up of the jeans rivets and the plane list
- trend evidence: "how did I never know these?!" (hidden features of things you use every day), @vasseurbeauty, Instagram, 3.6M views, 124.8x median (https://www.instagram.com/reel/DhBQLp-Epcn); our own "3 Hidden Things On Every Plane", YouTube Short, 30.2K views and 1,179 an hour after one day (https://www.youtube.com/watch?v=Q-TgR4PFrYc)
- search phrase: hidden things on your shirt · title: 3 Hidden Things On Your Shirt
- shape: list of 3 (number 1 most surprising, teased in line 1) · story frame (added 28 Dec): MYSTERY (what do horses have to do with a shirt? only number 1 answers) · target 35–40 s (STYLE.md "v22") · 90 words (~34.8 s)
- script:
  1. Three hidden things on your shirt. One is there because of horses.
  2. Number three. The loop on the back.
  3. It's for hanging it in a locker. No hanger needed.
  4. Number two. Look at your bottom buttonhole.
  5. On many shirts it's sideways,
  6. so the button can slide when you twist, not pop open.
  7. Number one. The tiny buttons on some collars.
  8. In the 1890s, an American watched polo in England.
  9. The players had fastened their collars down, to stop them flapping.
  10. Nev has never met a horse. His collar is ready.
- last line: finished (the joke); the picture (Nev on a toy horse, collar buttoned) runs into the first frame. Tagline: BLAME THE HORSES
- five openings: "Three hidden things on your shirt. One is there because of horses." (list, strongest: search phrase and best item together) · "Your collar has buttons because of horses." (contradiction, runner-up) · "Look down. Find your last buttonhole." (try-it) · "Why is there a loop on the back of your shirt?" (question) · "It's 1896, and a man is staring at a stranger's collar." (start in the middle)
- Nev shots: (a) Nev rides a wooden toy horse, a huge collar flapping over his eyes, then buttoned down and calm (punchline; the hook clip is the collar alone, see "first frame"); (b) Nev hangs a shirt on a locker hook by its loop, the hanger he brought won't fit; (c) Nev twists left and right, a normal button pops open, the sideways one slides and holds
- first frame (changed 28 Dec, STYLE.md "v21" A): one shirt collar fills the picture, its two points flap up and down in the wind, and by second 2 two tiny buttons snap shut and it lies still. No Nev yet. Was: "Nev on the
  toy horse (A)", where the horse and Nev are the biggest things and the collar is a detail. Nev and the horse move to lines 8 to 10; the last picture closes in on his buttoned collar and runs into the first frame
- shot ideas (4 pictures): the flapping collar that gets buttoned (A); Nev on the toy horse (line 10); the loop on a hook inside a narrow locker (glow LOOP); CLOSE-UP of two buttonholes side by side, upright and sideways, the button sliding along the sideways slot (GRN "HOLDS"); a polo player's collar with small buttons, year stamp 1896 (glow COLLAR BUTTONS)
- foley: fabric swish, hook click, button pop, hooves on wood, one Nev "Huh?"
- comment question: Which one surprised you, 1, 2 or 3? 👇
- possible Amazon product type: spare shirt button set / over-door hooks
- facts to keep exact: "many shirts" and "some collars". The loop is a "locker loop", from shirtmakers of the 1950s and 60s (Gant); that sailors had it first is often told but unproven, so leave it out. The sideways bottom buttonhole is explained by shirtmakers as standing up to more pull and movement. The polo story is the company's own (Brooks Brothers: John E. Brooks, 1896); the players fastened their collars down. "American", no brand name in the video.
- sources: https://www.gearpatrol.com/style/locker-loop-explained/ · https://www.reviewed.com/style/features/history-button-down-shirt-locker-loops (loop for lockers; sailor story without hard evidence) · https://www.gearpatrol.com/style/horizontal-buttonhole/ (with the president of a shirtmaker) · https://www.masciangelodesigninc.com/expert-advice-blog/2017/10/30/the-history-behind-5-strange-style-norms-explained-1-why-is-the-bottom-buttonhole-on-dress-shirts-horizontal · https://www.ivy-style.com/brooks-brothers-celebrates-125-years-of-the-button-down-collar-shirt.html (the company's own text) · https://therake.com/stories/history-of-the-button-down-shirt

### 27 Dec 2026 · LIST · 3 hidden things on your street
- status: used 2027-01-06 / episode 38 (the next free episode number is 39), in REALISTIC 3D (videos_3d/street.mp4, 51.6 seconds), on all four platforms since 27 Dec, after his yes (ids: "SWAPS DONE" at the end of this file). Words, sources and scene: engine/kit3d/scenes/street.json and street.js; Liam: engine/vo/street. Don't write or make it again
- why: a place everybody walks through, all three can be checked the same day, and the best one is under a button people press without ever looking below it. The three belong together: each one helps somebody who can't see
- search phrase: hidden things on your street · title: This Cone Hides Under The Crossing Button (+2 More)
- shape: list of 3 (number 1 most surprising) · story frame: WALK (Nev goes down the street and meets all three) · 45–50 s · 122 words
- script:
  1. Three hidden things on your street. One is under this button.
  2. Number three. The bumps by the crossing.
  3. They're not for grip. They're a message for your feet: stop, the road starts here.
  4. A Japanese inventor made them in 1965, for a friend who was losing his sight.
  5. Number two. A blue reflector in the middle of an American road.
  6. It means: fire hydrant, right here. So a fire crew can find water in the dark.
  7. Number one. At many British crossings, reach under the box.
  8. There's a tiny cone. When it's safe to cross, it spins.
  9. No beep. No light. Just a cone, for people who can't see the green man.
  10. You've pressed that button a hundred times. Now you know what's under it.
- last line: line 10, finished. Tagline: REACH UNDER IT
- five openings: "Three hidden things on your street. One is under this button." (list, strongest) · "There's a metal cone hiding under this button." (contradiction of what you see) · "What's under the button at the crossing?" (question) ·
  "Nev has pressed this button a hundred times." (a person) · "Next time you cross, put your finger under the box." (try it)
- Nev shots: (a) the crossing box from below, a teal mitten feels for the cone, the cone turns, his eyes go wide (first frame, hook and punchline: the thing fills the picture, only the mitten of Nev); (b) Nev's shoes on the bumps, he stops with
  one foot in the air (line 3); (c) Nev in a fire helmet with a torch: the beam hits the reflector and it lights up blue (line 6). Nev is curious; never make fun of anybody's sight.
- 3D: the street of scenes/manhole.js can be used again (urban_street_04, asphalt_02). BUMPS: a slab with round studs, a shoe coming down on it, seen from the side, cut open so the sole bends over the studs. REFLECTOR: night, the road from
  above, the torch, then the hydrant at the kerb (Poly Haven model `fire_hydrant`). CONE: the yellow box from below; cut the box open: a small motor turns the cone when the green light comes on. K.count for the numbers, K.year 1965
- if it is made with pictures: the box from below (A), the bumps with a shoe, the reflector and the hydrant at night
- facts to keep exact: the cone is there at many British crossings, not all, it turns while the green man is on, and it helps people who can't see the light or hear the beep; the idea came from the University of Nottingham in the 1980s.
  Seiichi Miyake paid for the first blocks himself; they were laid in Okayama in March 1967. American cities use the blue markers where they choose to; when there is one, it shows where a hydrant is.
- comment question: Which one surprised you, 1, 2 or 3? 👇
- Amazon product type: none
- captions (27 Dec, ready to use; the "Tomorrow" line is for 6 January, change it for another day):
  · YouTube title: This Cone Hides Under The Crossing Button (+2 More) · tags: hidden things on your street, cone under crossing button, tactile paving bumps, blue reflector on road, spinning cone at crossing · playlist Hidden In…
  · Instagram: "There's something under the button you press every day. 🚦" / "The bumps tell your feet where the road starts. The blue reflector marks a fire hydrant. And at many British crossings, a tiny cone under the box spins when it's safe to
    cross, for people who can't see the green man." / question / "Send this to someone who walks past one every day." / "Never Noticed · Hidden In… · a new everyday secret every night" / "Tomorrow: why he left a gap in his brand-new floor" /
    #nevernoticed #street #london #hiddenthings #accessibility
  · TikTok: "3 hidden things on your street 🚦 next time you cross, reach under the box. Which one surprised you, 1, 2 or 3? 👇" #london #street #hiddenthings #didyouknow #learnontiktok
  · YouTube description: the middle sentences, question, series line with "every day", Tomorrow line, link page, #shorts #nevernoticed #street #hiddenthings #accessibility · Facebook: like Instagram with "every day"; link page in the first comment
- sources: https://www.bbc.com/news/blogs-ouch-22706881 · https://en.wikipedia.org/wiki/Rotating_cone_tactile_device · https://sightscotland.org.uk/articles/information-and-advice/staying-safe-road-crossing-tips-blind-and-partially-sighted-people
  (the cone) · https://en.wikipedia.org/wiki/Seiichi_Miyake · https://www.mentalfloss.com/culture/design/seiichi-miyake-and-tactile-paving-google-doodle (the bumps) · https://mutcd.fhwa.dot.gov/htm/2009/mutcd2009cl_3.htm ·
  https://www.familyhandyman.com/article/blue-reflectors-on-the-ground/ (the blue reflector)

### 26 Dec 2026 · OBJECT · Why manhole covers are round (long 3D story)
- status: FINISHED, waiting for the week 12–18 January (3 Jan run): videos_3d/manhole.mp4, 69 seconds, realistic 3D, the first "story of 61–75 seconds" (STYLE.md "v22"). Words, sources and scene: engine/kit3d/scenes/manhole.json and
  manhole.js; Liam: engine/vo/manhole. Don't write or make it again; the approval message shows it like any other video.
- title: Why Manhole Covers Are Round · search phrase: why are manhole covers round · comment question: Round or square where you live? 👇

### 27 Dec 2026 · OBJECT · Why you shouldn't rinse plates before the dishwasher
- status: idea (one look-up only: read at least two of the sources below, best a dishwasher maker's own page, before writing a line)
- the idea: many dishwashers shine a light through the dirty water and choose how hard to wash from how cloudy it is, so spotless plates can earn a weaker wash. Our story: the machine has an eye, and Nev has been lying to it.
- trend evidence: @cutaway.labs, Instagram, the same subject on 3 November: 4,523,931 views, 28,394 likes, against a median of 1,191 for its nine Reels of 23 to 27 December (https://www.instagram.com/reel/DfSRzwTjLeh/). Own story,
  words and pictures only; nothing of theirs.
- fits: something in most kitchens, can be tried the same evening, looks wrong and isn't. Also usable as one of three in a kitchen or dishwasher list.
- facts to keep exact: "many", never "all": only machines with a soil (turbidity) sensor. Don't promise cleaner plates; scraping off the food stays.
- first look-ups: https://www.searshomeservices.com/blog/what-is-a-dishwasher-turbidity-sensor · https://patents.google.com/patent/US5586567 (dishwasher with turbidity sensing) ·
  https://www.consumerreports.org/dishwashers/dont-bother-pre-rinsing-your-dishes · https://www.home-connect.com/global/inspiration/sustainability/pre-rinsing (found by search on 27 Dec, not read yet)

## THE PLANE SERIES AND THE REST OF THE TRIP (28 Dec 2026, asked for by Aakarsh: more videos like the plane hit)
DECIDED (his yes of 28 Dec): one plane list every Sunday until 31 January, then compare (weekly_batch_prompt.md V24). Sat 2 Jan the noises (extra, scheduled) · Sun 3 Jan the crew beds (scheduled) · Sun 10 Jan the seat (extra, made in Aakarsh's other chat) ·
Sun 17 Jan the outside of a plane (3 Jan run) · Sun 24 Jan the snack (11 Jan run) · Sun 31 Jan scary things you see (17 Jan run). On screen they end on "Follow for more plane secrets". All are shown to him before anything is scheduled.
Why it works (all four platforms, 28 Dec): our plane list of 23 Dec: 30,589 YouTube views in five days against a usual 1,250, 78% stayed to watch (best of all our videos), second best on Instagram (2,220). Aakarsh on 28 Dec: "maybe adding similar content like 3 things on plane you didn't know would be better".
What our own numbers say (23 videos, 150,008 views, read on 28 Dec): YouTube: the share that stays decides (first five videos 42%, since 11 Dec 59%; plane list 78%, chair 71%, padlock 71%), and lists have a median of 6,542 views against 1,250 for single things.
Instagram: 40% skip or less, median 1,318 views; more than 40%, median 142. Facebook: no Reel watched for less than 8.5 seconds on average ever passed 320 plays; above that the median is 4,814. TikTok is the other way round: single things 630, lists 242; its viewers are
82% British and 85% women, so clothes, home and baby things and British secrets fit there. The plane list on YouTube: 47% women, biggest group women of 35 to 44. Few videos each, so read this as a direction, not a law.
Already used on planes, never again: window hole, cabin lights, round windows, armrest button, black triangle over the wing, ashtray in the toilet, engine spiral, wing hooks, crew beds, and the three noises below. All in realistic 3D; the sets of engine/kit3d/scenes/planes.js and noises.js (cut-open cabin with seats and people, belly, whole plane with wheels, engine, cockpit, runway, sky) can be used again, so a new list needs only one or two new sets.

### 28 Dec 2026 · LIST · 3 scary plane noises
- status: used 2027-01-02 (an extra, no episode number), in REALISTIC 3D (videos_3d/noises.mp4, 52 seconds), scheduled on all four platforms on 28 Dec after his yes: Instagram 12:00 (Buffer 6b32a7b6308dc3a0c6376d5f), TikTok 12:00 (6b32a7b69efd29bb472c230d), Facebook
  18:00 (Metricool 5887539120969433471), YouTube 20:00 (zEV3FFp9UIQ, vidIQ post f1876983-3a6a-4fd6-84a8-7bbbe524d40b, playlist Hidden In…). Texts: captions_2027_01_02.py. Words, sources and scene: engine/kit3d/scenes/noises.json and noises.js; Liam: engine/vo/noises. Don't write or make it again
- trend evidence: our plane list of 23 Dec: 30,589 YouTube views in five days against a usual 1,250, 78% stayed to watch (best of all our videos), second best on Instagram (2,220). Aakarsh on 28 Dec: "maybe adding similar content like 3 things on plane you didn't know would be better". Same subject elsewhere: scary plane sounds, TikTok @joeymiuccio, 510K views at 49x; Instagram @flightstars_az, 99.1K at 23.8x; nervous flyers, @realnomadgirl, 1.9M at 81.7x
- search phrase: scary plane noises · title: 3 Scary Plane Noises (One Of Them Barks) · share line: for someone who hates flying
- shape: list of 3 (number 1 most surprising) · story frame: MYSTERY (something with two eyes barks under the floor from the first frame; number 1 finds it) told along ONE FLIGHT (take-off, climb, landing) · 123 words, 52 s
- script:
  1. Three scary noises on your plane. One of them... barks.
  2. Number three. You take off, and... thunk. Right under your feet.
  3. That's the wheels, folding into the belly. Left out, they'd slow you down all the way.
  4. Number two. The engines go quiet... and your stomach drops.
  5. It feels like falling. But look. You're still climbing.
  6. The pilots turned the engines down on purpose. That much power is just for leaving the ground.
  7. Number one. You've landed. And under the floor, something starts... barking.
  8. So Nev goes looking for the dog.
  9. It's a pump. Lots of Airbus planes have one.
  10. One engine's off, so it borrows power from the other. On, off. On, off.
  11. That's the bark.
  12. Nev left it a biscuit anyway.
- last line: line 12, finished; on screen "FOLLOW FOR MORE PLANE SECRETS". The biscuit he leaves is already there in the first frame, so a second look pays off
- facts to keep exact: the thunk is the wheels going up and their doors closing. The pilots go from take-off power to climb power on purpose; the plane keeps climbing. The pump (power transfer unit) is on the Airbus A320 family, so "lots of Airbus planes",
  never "every"; it passes on pressure, not fluid, mostly heard on the ground when one engine is off or just started. The bark in the video is a sound made by us (engine/sounds/pump.py), not a recording of a plane: never say it is
- why that day: the evening before the busiest day to fly home (https://flyingover.app/articles/new-year-2027-busiest-days-to-fly); the plane list with the crew beds follows on Sunday 3 January
- captions (ready to use; the "Tomorrow" line depends on the date):
  · YouTube title: 3 Scary Plane Noises (One Of Them Barks) · tags: scary plane noises, plane noises explained, barking dog noise airbus, fear of flying, thunk after take off · playlist Hidden In…
  · Instagram: "One of these plane noises barks. 🐕✈️" / "The thunk after take-off is the wheels folding away. The sudden quiet is the pilots turning the engines down on purpose, while you're still climbing. And the barking under the floor? On lots of
    Airbus planes, that's a pump." / "Which one scares you most, 1, 2 or 3? 👇" / "Send this to someone who hates flying." / "Never Noticed · Hidden In… · a new everyday secret every night" / Tomorrow line / #nevernoticed #plane #fearofflying #travel #hiddenthings
  · TikTok: "3 scary plane noises, explained ✈️ one of them barks 🐕 Which one scares you most, 1, 2 or 3? 👇" #plane #fearofflying #travel #didyouknow #learnontiktok
  · YouTube description: the middle sentences, question, series line with "every day", Tomorrow line, link page, #shorts #nevernoticed #plane #fearofflying #travel · Facebook: like Instagram with "every day"; link page in the first comment
- sources: engine/kit3d/scenes/noises.json (two or more for each noise)

### 28 Dec 2026 · LIST · 3 hidden things above your plane seat
- status: used 2027-01-10 (an extra, no episode number), scheduled on all four platforms on 29 Dec after his yes (YouTube e_FTvJQiQHw). Made on 28 Dec in realistic 3D (videos_3d/seat.mp4, 53 seconds; scene engine/kit3d/scenes/seat.js and seat.json, Liam engine/vo/seat), for Sunday 10 January as an extra at the second-slot times (Instagram and TikTok 12:00, Facebook 18:00, YouTube 20:00).
  Texts: captions_2027_01_10.py. Cover = second 5.3 (thumbnailOffset 5300). Sent to Aakarsh for approval in his other chat, which also schedules it: no run makes or schedules it
- trend evidence: our plane list of 23 Dec: 30,589 YouTube views in five days against a usual 1,250, 78% stayed to watch (best of all our videos), second best on Instagram (2,220). Aakarsh on 28 Dec: "maybe adding similar content like 3 things on plane you didn't know would be better"
- search phrase: hidden things on planes · title: 3 Hidden Things Above Your Plane Seat (One Gets As Hot As An Oven)
- shape: list of 3 (number 1 most surprising) · story frame: WALK with a sting (Nev is scared of row 13, looks for his seat, sits down in row 14, and the sign turns round) · 118 words, 53 s
- script:
  1. Three things hidden above your plane seat. One gets as hot as... an oven.
  2. Number three. Nev is scared of row thirteen.
  3. Eleven. Twelve... fourteen. Some airlines skip it.
  4. Number two. The plane shakes, and he grabs every headrest.
  5. Everybody hates that. But feel under the overhead bins.
  6. There's often a groove. That's a hidden handrail.
  7. Number one. The oxygen mask. On many planes, there's no big tank behind it.
  8. Pull it... and a pin pops out of a small can.
  9. That starts a reaction. It makes oxygen... and gets as hot as an oven.
  10. It lasts about fifteen minutes. By then, you're low enough to breathe.
  11. So Nev sits down in row fourteen. Which is really... thirteen.
- last line: line 11, finished; on screen "FOLLOW FOR MORE PLANE SECRETS". The last picture (sign 13 over an upside-down 14, the masks falling) is the first one
- facts to keep exact: "some airlines" (row 13; Lufthansa also leaves out 17), "often" (handrail), "many planes" (chemical generators; some have gas bottles); the shell gets 450 to 500 °F; it is made for at least 12 to 20 minutes, most for 15; the bag may stay flat and still work.
  Show no emergency, no crash, no named accident, and no mask on Nev's face
- sources: engine/kit3d/scenes/seat.json (two or more for each thing; the heat, the pin and the hammer from a US accident report that is never named in the video)

### 28 Dec 2026 · LIST · 3 scary things you see on a plane
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/scary_plane). For Sunday 31 January (17 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/scary_plane.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready, for Sunday 31 January (17 Jan run) · good in 3D · the sister of the noises, four weeks after them
- search phrase: scary things on planes · title: 3 Scary Things You See On A Plane (That's Not Duct Tape)
- shape: list of 3 · story frame: MISTAKE (Nev presses the call button three times) · 118 words
- script:
  1. Three scary things you see on a plane. One looks like duct tape.
  2. Number three. Smoke is coming out of the ceiling.
  3. It isn't smoke. It's a cloud. Cold, dry air from the vents meets warm, damp air from us.
  4. Number two. Look outside. The wing is bending.
  5. It's meant to. If it couldn't, you'd feel every bump.
  6. In a test, Boeing pulled this one up by about twenty-five feet. It held.
  7. Number one. Nev looks again. Somebody has taped the plane.
  8. That's speed tape. Real aluminium, with very strong glue.
  9. It covers a small scratch until the proper repair. It isn't holding anything on.
  10. So Nev pressed the button three times. And three times, nothing was wrong.
- five openings: line 1 (list, strongest) · "Yes, that is tape on the plane." (contradiction) · "Why is there smoke coming out of the ceiling?" (question) · "Nev has pressed the call button again." (a person) · "Next flight, look at the wing when it shakes." (try it)
- 3D: MIST: the vent above the windows cut open, blue cold air flows down, little drops appear where it meets the warm cabin, then fade. WING: scenes/planes.js, the real wing from the window, it bends up; then the same plane in a test hall, cables pull the
  tips up, a ruler counts to 25 feet. TAPE: the engine cover from close up, a strip is pressed on and rubbed flat, a fingernail can't lift it
- facts to keep exact: the 25 feet belong to the Boeing 787 test of 2010, in feet; speed tape is for small, unimportant damage and for a limited time; don't say "duct tape" is used
- sources: https://www.washingtonpost.com/travel/2022/10/05/plane-duct-tape-speed-tape/ · https://simpleflying.com/tape-on-airplane-wing-explanation/ · https://simpleflying.com/boeing-787-wings-flex/ ·
  https://migflug.com/afterburner/ultimate-load-test-static-test-wing-limit-load-boeing-airbus/ · https://www.cnn.com/travel/fog-mist-airplane-humidity-explainer · https://www.afar.com/magazine/what-causes-fog-in-airplane-aisles

### 28 Dec 2026 · LIST · 3 hidden things on the outside of a plane
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/outside_plane). For Sunday 17 January (3 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/outside_plane.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready, for Sunday 17 January (3 Jan run) · good in 3D
- search phrase: hidden things on planes · title: This Plane Has A Secret Engine (+2 More)
- shape: list of 3 · story frame: CHALLENGE (find them from the window at the gate) · 125 words
- script:
  1. Find three hidden things on planes. One is a secret engine.
  2. Look out of the airport window. Number three. The nose. On most planes, the body is metal. The nose isn't.
  3. Behind it, a radar looks for storms. And metal would blind it.
  4. Number two. The back of the engine. Some have teeth.
  5. Fast, hot air tears into slow, cold air. That's the roar.
  6. The teeth mix them gently. So it's quieter, on board and on the ground.
  7. Number one. That little hole in the tail.
  8. It's an exhaust. There's a whole extra engine in there.
  9. It doesn't push the plane. It makes the power at the gate.
  10. So that hum before anything moves? That's the tail.
  11. Nev has been waving at the wrong end.
- changed 28 Dec, evening (weekly_batch_prompt.md V22 B1: line 1 at most 12 words, with the search phrase): line 1 was "Three hidden things you can spot from the airport window. One is a secret engine." (15 words, without the
  search phrase); line 2 was "Number three. The nose. On most planes, the body is metal. The nose isn't." (the window moved here). "Find" also opens it differently from the plane list of 3 January. No new facts.
- first frame (new 28 Dec, STYLE.md "v21" A; there was none): the tail fills the picture, and within the first two seconds a piece of its skin swings open and the small engine inside is already spinning. The camera goes TOWARDS it,
  never away. Nev is tiny behind the airport window in a corner, waving at the nose: whoever looks twice sees the joke of line 11 coming
- five openings: line 1 (list, strongest) · "This plane has one more engine than you think." (contradiction) · "What is the hole in a plane's tail for?" (question) · "Nev is waving at the wrong end of the plane." (a person) · "Before you board, look at the tail." (try it)
- 3D: the whole plane of scenes/noises.js. NOSE: it swings open like a door, the round radar dish turns behind it and sends out rings; the same rings bounce off a metal nose. TEETH: the back of the engine, orange and blue air, smooth edge against zigzag edge.
  TAIL: cut open, the small engine runs, a cable of light goes to the cabin lamps
- facts to keep exact: "most planes" and "some planes"; the 787 and A350 have bodies of composite; the extra engine (APU) makes electricity and air for the cabin and helps start the big ones. Don't give its size
- sources: https://thepointsguy.com/airline/what-is-the-apu · https://aerosavvy.com/auxiliary-power-unit/ · https://simpleflying.com/aircraft-nose-cones-explained-answer/ · https://www.scientificamerican.com/article/what-happens-when-lightni/ ·
  https://aviationstream.com/aviation-terms/chevron-nozzles-engine-noise/ · https://rhaero.com/en/insights/article/what-you-should-know-aboutexhaust-nozzle-shapes

### 28 Dec 2026 · LIST · 3 strange things a plane does to your snack
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/snack). For Sunday 24 January (11 Jan run). FINAL WORDS AND SOURCES: engine/kit3d/scenes/snack.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready, for Sunday 24 January (11 Jan run) · good in 3D · the most hands-on of the four: people can try all three on their next flight
- search phrase: why does food taste different on a plane · title: What A Plane Does To Your Snack (3 Strange Things)
- shape: list of 3 · story frame: CHAIN (Nev opens his lunch: crisps, bottle, juice) · 118 words
- script:
  1. Three strange things planes do to snacks. One happens on your tongue.
  2. Number three. Nev's crisps. On the ground, the bag was flat.
  3. Up here, the air is thinner, like on a mountain. So the air in the bag pushes out.
  4. Number two. His water bottle. Same trick, but with a straw.
  5. The air inside pushes the water up. And when he opens it... too late.
  6. Number one. Tomato juice. Nev never drinks it at home.
  7. But in the thin air, salt tastes up to thirty percent weaker. Sugar fades too.
  8. Fruity and sour tastes hardly change. And tomato juice is full of both.
  9. So it isn't bad cooking. It's the altitude.
  10. And that's Nev's third tomato juice.
- changed 28 Dec, evening (weekly_batch_prompt.md V22 B1: line 1 at most 12 words): line 1 was "Three strange things a plane does to your snack. One happens on your tongue." (14 words). No new facts.
- first frame (new 28 Dec, STYLE.md "v21" A; there was none): the big soft tongue fills the picture with about ten salt grains on it; while the ground drops away in the window behind, three of the ten fade within three seconds
  (three of ten, because salt tastes up to 30 percent weaker, not gone). The camera goes towards the tongue, never away. Nev only at the edge, holding the crisps
- five openings: line 1 (list, strongest) · "Nobody orders this at home. Up here, everybody does." (contradiction) · "Why does food taste different on a plane?" (question) · "Nev's crisps are about to explode." (start in the middle) · "On your next flight, look at your crisps." (try it)
- 3D: CRISPS: the bag cut open like a pillow, little balls of air push on its walls while the ground falls away outside the window. BOTTLE: glass bottle, air above the water, a straw to the bottom; the cap flips and a jet hits the seat in front.
  TONGUE: a big soft tongue with salt grains that fade one after the other. Nev is only the clumsy guest: no health, no diet advice
- facts to keep exact: cabin air is like on a mountain of up to about 8,000 feet; salt 20 to 30 percent weaker, sugar 15 to 20 percent weaker, fruity and sour tastes more stable (tests in Fraunhofer's low-pressure cabin for Lufthansa). Don't say tomato juice "tastes better", the sources
  differ; say it changes least
- sources: https://www.ibp.fraunhofer.de/en/press-media/research-in-focus/a-feast-for-research.html (read again 28 Dec) · https://www.rd.com/article/tomato-juice-tastes-better-airplane/ · https://www.mos.org/video/why-do-chip-bags-puff-planes (Museum of Science,
  Boston) · https://www.science-sparks.com/why-do-crisp-packets-puff-up-at-high-altitude-the-science-explained/ · https://www.cbsnews.com/pittsburgh/news/water-bottles-on-a-plane-and-the-pressure-hey-ray/ · https://van.physics.illinois.edu/ask/listing/22048

### 28 Dec 2026 · LIST · 3 secrets of the airport
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/airport). Not before February, only if he says so after the 31 Jan run. FINAL WORDS AND SOURCES: engine/kit3d/scenes/airport.json, they win over the script below (weekly_batch_prompt.md V26 B). Only the 3D scene is missing. Before: ready, not before February: the first list of "the rest of the trip", if he says so after the comparison of 31 January · good in 3D
- trend evidence: airport machines that show fake weapons: 2.4M views at 1007x (https://www.instagram.com/reel/Dg0nw9kIbDR); tyre marks on runways 22.6K at 92x (YouTube o_sjyp55N7c); "your bag tag doesn't say where your bag goes" 73.8K on TikTok
  (https://www.tiktok.com/@sizedunderstood/video/7723543709916106006); baggage handling 4M and 4.4M (The Easy Bag); why departures is above arrivals 196.5K. Their subjects only, never their words, pictures or characters
- search phrase: airport secrets · title: This Machine Paints A Knife Into Your Bag (+2 Airport Secrets)
- shape: list of 3 · story frame: CHAIN (Nev changes planes: the landing, the runway, through security again) · 122 words
- script:
  1. Three secrets of the airport. One puts a fake knife in your bag.
  2. Number three. The black stripes where planes land.
  3. That's rubber. The wheels hang still until they touch the ground.
  4. Then they spin up in a blink. And every tire leaves about a pound and a half behind.
  5. Number two. The giant number on the runway. It's a compass.
  6. Eighteen means one hundred and eighty degrees. Straight south.
  7. But the magnetic north pole keeps moving. So in 2011, Tampa had to paint a new number.
  8. Number one. Security. Your bag goes in, and there's a knife on the screen.
  9. It's not in your bag. The computer painted it in, to check the guard is awake.
  10. The sandwich was real, Nev.
- five openings: line 1 (list, strongest) · "There's a knife in your bag, and you didn't pack it." (start in the middle) · "What does the number on a runway mean?" (question) · "The guard has found Nev's sandwich." (a person) · "Next landing, count the black stripes." (try it)
- 3D: STRIPES: the wheel from the side in slow motion, still, then spinning, smoke, a black line (scenes/noises.js has the landing). NUMBER: the runway from above, a giant 18, a compass needle as big as the airport lies on it; the needle creeps to one side,
  Nev comes with a paint roller and makes it a 19. SCREEN: an X-ray picture of Nev's bag in orange and blue: sandwich, shoe, a bright knife appears; the button; the knife dissolves. Only a table knife, no guns or bombs (platform rules), no real airport or company names
- facts to keep exact: Tampa's main runway went from 18R/36L to 19R/1L in January 2011; London Stansted did the same in 2009 (23/05 became 22/04), a good line for a British version; "the magnetic north pole", never "the North Pole". The pictures on the screen (threat image
  projection) test and train the people who watch it, at many airports, not all. About 1.5 lb (0.7 kg) of rubber per tyre and landing
- left out on purpose: the "longer walk to the baggage belt" in Houston. Everybody retells it, but nobody can show that it happened (https://www.airtraveler.club/insider/airport-operations/houston-baggage-fix-cut-complaints-yet-nobody-can-verify-it-happened/)
- sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC8952858/ · https://www.theguardian.com/business/2002/sep/06/theairlineindustry.transportintheuk1 (the knife) · https://phys.org/news/2011-01-tampa-airport-runways-renumbered-due.html · https://www.nbcnews.com/id/wbna40977699 (the number) ·
  https://migflug.com/afterburner/aircraft-touchdown-tyres-spin-up-runway-rubber-landing-speeds-explained/ · https://www.slashgear.com/1866309/airplane-tires-rubber-runway-removal/ (the stripes)

### 28 Dec 2026 · topic evidence · after the airport: cruise ship, hotel room
- status: idea, no script yet
- cruise ship: what happens when 7,000 people walk to one side, 127.9K at 37.5x (https://www.instagram.com/reel/DhK4HCxs7MW). Hotel rooms: almost all the big ones are about hidden cameras and safety (id01vKKpe-k, 4.4M at 148x); stay with harmless design
  secrets. Fake buttons 1.3M at 849x (https://www.instagram.com/reel/Dg-n3KyBL6-): our buttons list on 9 January fits. More plane ideas: free things nobody asks for, the red and green wing lights, the long story of Hapag-Lloyd 3378 (2000)

## THREE LISTS RECORDED ON 29 DECEMBER 2026 (they fitted into the free characters of the twelve calls)
### 29 Dec 2026 · LIST · This Hole In Your Phone Isn't For The Pin (+2 More)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/phone). For Tuesday 12 January (3 Jan run). Only the 3D scene is missing
- why: everybody holds one; the lists win on YouTube, Instagram and Facebook, and nobody has to travel to check it
- search phrase: hidden things on your phone · shape: walk along the phone, from its frame to its hole
- notes: list; a phone of our own design, no brand; 'many phones' stays; it is no spying story: say in the caption that it helps your calls
- final words, directions and pauses: engine/kit3d/scenes/phone.json
  1. Three hidden things on the phone you're holding. One... is listening.
  2. Number three. The thin plastic lines on the metal edge.
  3. Metal blocks the signal. So they're windows, for your calls to get out.
  4. Number two. On a call, you put it to your ear... and the screen goes black.
  5. A hidden sensor sees your cheek coming. Without it, your face would hang up on people.
  6. Number one. The tiny hole next to the camera.
  7. On many phones, it's a second microphone. And it isn't there for your voice.
  8. It listens to the traffic, so your phone can take that noise out of your call.
  9. Nev thought it was for the little pin. Now his phone is a bit deaf.
- changed 29 Dec, night: first frame, pictures and title added (before: "Only the 3D scene is missing", nothing else). The words stay as recorded. Seconds measured in the recording with its gaps; `voice phone` gives the exact ones, use w()
- first frame (new, STYLE.md "v21" A): the camera corner on the BACK of the phone fills the picture, the hole in the middle of it, big enough to point at. From frame 0 grey sound rings come in from outside the picture, and the hole
  swallows them. What makes the sound (the bus) isn't shown before "traffic" (36.9 s). By second 3 the metal around it has opened like a lid and a tiny round microphone trembles inside. No label yet, and nothing that says what it is for: that waits for line 8. Only Nev's hand at the edge, with the little pin
- on-screen title: THIS HOLE IS / LISTENING, the yellow line on the word (4.2 s), both gone by 6 s; cover at about 5 s
- pictures, a WALK along the phone (the camera travels from the edge to the hole, no new place for each thing):
  * 3, plastic lines: first the FAILURE (10 to 11.5 s): a frame of solid metal, the call bounces around inside and can't get out. On "windows" (12.0) the plastic lines slide in and the rings slip through. That is what goes wrong without it
  * 2, the sensor: Nev lifts the phone, the pause before "goes black" (18.0 to 18.8) is the hand still moving, black exactly on 19.6. Then the same again without the sensor (from 23.6): his round cheek presses the red button and he looks at the phone
  * 1, the hole: the phone cut open along its length, two microphones: yellow rings from Nev's mouth go to the one at the BOTTOM, grey rings from the bus to the hole at the TOP and also to the bottom one. On "take that noise out" (38.6)
    the grey ones are crossed out at the bottom and only yellow leaves the phone. Before and after with the real sound: bus loud, bus gone
  * joke: in the pause after "pin" (42.6 to 43.7) the pin goes in; the hole stops swallowing, the grey rings bounce off. Then back to the corner of the first frame. The caption says: leave the pin out of it
- comment question: Which one surprised you, 1, 2 or 3? 👇
- sources
  - Lines: breaks in the metal that let the radio signals through: https://bgr.com/2132261/what-those-lines-on-iphone-sides-are-for and https://gearpatrol.com/tech/iphone-antenna-lines-explained
  - Sensor: the maker: detects your face during a call, turns the screen off, prevents accidental touches: https://www.samsung.com/ae/support/mobile-devices/what-is-this-proximity-sensor-on-your-samsung-smartphone/ and https://www.engadget.com/2282192/why-phone-proximity-sensor-important/
  - Hole: extra microphones pick up the noise around you, the software takes it out; don't push a pin in: https://www.slashgear.com/1983430/why-phone-has-little-hole-next-to-charging-port , https://www.marieclaire.co.uk/entertainment/technology/hole-iphone-camera-522975 , https://macmyths.com/what-does-that-tiny-hole-on-your-phone-do/

### 29 Dec 2026 · LIST · Your Dead Car Key Still Works (+2 Hidden Things)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/car_key). For Tuesday 19 January (11 Jan run). Only the 3D scene is missing
- why: follow-up of the car features (7,200 on Facebook) and the padlock (stayed to watch: 74% on Instagram)
- search phrase: hidden things in your car key · shape: a mystery: a dead key that still works
- notes: list; no car brand; the caption says: some cars have a slot or a mark for the key instead, the manual says where
- final words, directions and pauses: engine/kit3d/scenes/car_key.json
  1. Three hidden things in your car key. One works... when it's dead.
  2. Number three. Press the little catch. There's a real key inside.
  3. Often, the keyhole hides too. Under a cap on the door handle.
  4. Number two. Hold down the unlock button. On many cars, every window opens.
  5. That lets the heat out, before you get in. Nev tried it in the rain.
  6. Number one. Your key's battery is dead. The car can't hear it.
  7. So in many cars, you hold the key against the start button... and press.
  8. There's a tiny chip inside that needs no battery. That close, the car can power it.
  9. So a dead key still drives you home. Nev walked.
- changed 29 Dec, night: first frame, pictures and title added (before: "Only the 3D scene is missing", nothing else). The words stay as recorded; seconds measured in the recording, `voice car_key` gives the exact ones, use w()
- first frame (new, STYLE.md "v21" A): the key fills the picture, its little red light flickers and dies in the first second; the back springs open and the battery drops out towards us (by 2.5 s). On "dead" (4.4) the dashboard behind it lights up
  all the same. HOW stays unsaid until line 7. No car brand, a key of our own design
- on-screen title: YOUR DEAD KEY / STILL WORKS, the yellow line on "dead" (4.4 s), both gone by 6 s
- pictures, a MYSTERY (how can it work without a battery?):
  * 3: the catch is pressed (7.5), the metal key slides out (8.4 to 9.1). The keyhole: Nev looks all over the door handle for it and finds nothing, then the cap comes off on "cap" (13.8). That is what goes wrong if you don't know
  * 2: a car in the sun, the air inside shimmers. On "opens" (20.9) all four windows go down together and the shimmer rolls out. On "rain" (25.8) the same shot in the rain, Nev in the driver's seat, his hood full of water
  * 1: the key sends rings to the car and they stop short, the car doesn't react (30.5). The key touches the start button (34.1), the PAUSE before "press" (35.3 to 36.0) is the finger waiting. Line 8 cut open: a coil behind the button, the chip in
    the key. Hand's width away: chip dark. On "that close" (40.8): chip bright. Away again, dark; close, bright. One movement explains it without a word
  * joke: the empty road at night, Nev walks, the key in his hand still dark; the light of the first frame flickers once and we are back
- comparison to draw, not to say: the chip lights up like a card held to a card reader
- comment question: Which one surprised you, 1, 2 or 3? 👇
- sources
  - Metal key and hidden keyhole: https://www.motor1.com/news/804976/hidden-mechanical-key-inside-car-key-fob/ and https://www.capitalone.com/cars/learn/finding-the-right-car/how-to-unlock-your-car-if-your-key-fob-battery-dies/2418
  - Windows: the makers: https://www.ford.ie/support/how-tos/more-vehicle-topics/mirrors-and-windows/how-do-i-open-or-close-the-windows-with-my-key-fob and https://volvocars.com/sg/support/car/v40/article/5a467c9c7261f6ffc0a801e80065a05e
  - Dead battery: a coil in the car powers the chip in the key: https://www.core77.com/posts/144717/How-to-Unlock-and-Start-Your-Car-When-the-Key-Fob-Battery-is-Dead ; against the start button on most brands, others have a slot: https://www.capitalone.com/cars/learn/finding-the-right-car/how-do-you-start-your-car-when-your-key-fob-battery-dies/2167

### 29 Dec 2026 · LIST · Those Escalator Brushes Aren't For Your Shoes (+2 More)
- status: ready, VOICE RECORDED with Liam on 29 Dec (engine/vo/escalator). For Thursday 21 January (11 Jan run). Only the 3D scene is missing
- why: for the TikTok test too: British viewers know them from the Tube and the shopping centre
- search phrase: what are the brushes on an escalator for · shape: a ride from the bottom to the top
- notes: list, for the TikTok test too (label TRAINERS once); show no accident and nobody hurt
- final words, directions and pauses: engine/kit3d/scenes/escalator.json
  1. What are the brushes on an escalator for? Not your shoes.
  2. Three secrets, one escalator. Number three. The grooves in every step.
  3. At the end, they slide between the teeth of a comb. So nothing gets pulled under.
  4. Number two. The handrail. Does your hand sometimes get there first?
  5. In Europe, it may run two percent faster than the steps. Never slower, or it could pull you over.
  6. Number one. The brushes. They guard a gap that loves shoelaces.
  7. The bristles tickle your foot, so you move away from the wall.
  8. Nev has been polishing his sneakers... on a warning sign.
- changed 30 Dec: first frame, title and pictures added (before: "Only the 3D scene is missing", nothing else). The words stay as recorded; seconds measured in the recording with its gaps, `voice escalator` gives the exact ones, use w()
- first frame (new, STYLE.md "v21" A): the brush fills the picture, close and low, the steps glide past behind it. From frame 0 the tip of a sneaker rubs along the bristles, they fan out and a little dust flies: exactly what everybody thinks they
  are for. On "Not" (2.6 s) the foot is pulled back, the bristles spring straight, and behind them a thin dark line shows for a moment. Nobody explains it: the gap waits for line 6 (31.8 s). Only Nev's foot, no face yet
- on-screen title: NOT FOR / YOUR SHOES, the yellow line on the word (3.0 s), both gone by 6 s; cover at about 3.5 s
- pictures, ONE RIDE from the bottom to the top (the same escalator all the way, no new place for each thing):
  * 3, grooves (6.9 to 16.4): first the FAILURE, for a second after "step": a smooth step, a sweet wrapper rides to the top and slips under the edge. Then grooves run across the step, on "slide" (12.1) they pass between the teeth of the comb from
    the side, cut open, and the same wrapper is lifted off and stays on top. Only the wrapper, never a foot or a hand
  * 2, handrail (16.7 to 28.4): Nev holds on, his hand creeps ahead and he slowly leans forward ("get there first", 20.8). On "two percent" (23.7) two rulers side by side, rail and steps: after 30 steps the rail is about half a step ahead
    (our own sum: 2% of 30 is 0.6). On "Never slower" (26.1) the rail lags, he leans BACK, and the picture stops there: he doesn't fall
  * 1, brushes (28.7 to 38.7): the first frame again, now the side is see-through: step, wall, the gap between them. A loose lace swings towards it, the bristles push it away. On "tickle" (35.5) the foot jumps a hand's width to the middle
  * joke: the pause after "sneakers" (about 41 to 41.9): Nev polishes happily, the camera goes up and back, and on "warning sign" the brushes light up yellow along the whole escalator. Then down to the brush of the first frame
- caption: stand in the middle of the step, laces tied
- comment question: Which one surprised you, 1, 2 or 3? 👇
- sources
  - Brushes: https://elevatorworld.com/blog/the-true-purpose-of-escalator-brushes and https://galaxus.ch/en/page/what-are-those-bristles-on-the-side-of-an-escalator-for-anyway-24372 (with an escalator designer)
  - Grooves and comb: https://www.mentalfloss.com/transportation/why-escalator-stairs-are-grooved and https://www.adamselevator.com/articles-videos/escalator-combs-a-small-part-that-makes-a-big-difference/
  - Handrail: up to two percent faster, never slower (European standard EN 115), interview with a specialist: https://building-technologies.messefrankfurt.com/frankfurt/en/press/press-releases/building-technologies/interview-kuehl.html

## Second questions for finished 3D scenes (second daily slot from 13 Jan 2027, STYLE.md "v19"; added 23 Dec 2026)
Status: idea. Only first look-ups were done: check each fact against two reliable sources before writing the script. New story, opening frame, camera path and labels every time.
- TOILET (first video 8 Jan, so from 15 Jan): "Why does your toilet water move on a windy night?" Wind across the vent pipe on the roof lowers the pressure in the pipes, and the
  plug of water rocks. Opening: a dark bathroom, a storm outside, the water moves by itself and Nev freezes on the seat. Start: madsci.org/posts/archives/apr2002/1018033195.En.r.html
- ZIPPER (first video 5 Jan, so from 12 Jan): "Why does your zipper split open behind the slider?" The slider's plates have spread with wear and no longer press the teeth together; a gentle
  squeeze with pliers helps. Opening: the teeth open behind the slider while it still goes up. Start: muqadaszipper.com/vislon-zipper-separation-jamming-causes-prevention/
- SEAT BELT (first video 10 Jan, so from 17 Jan): "What is the little button on your seat belt for?" It stops the metal tongue from sliding down to the floor. Opening: without the button the
  tongue drops out of Nev's reach. Start: ibexgroup.com/do-you-know-what-that-little-button-on-your-seat-belt-is-for/

## SWAPS DONE AGAIN (29 Dec 2026, 17:47 to 18:01, after Aakarsh's yes at 17:46): THE IDS HERE WIN OVER THE OLDER ONES BELOW
The same videos, now with a title on the picture, the follow line and a cover, on all four platforms. NEW YOUTUBE IDS: planes (3 January, the list that the plane hit Q-TgR4PFrYc shall point to) N_iXHoS1tFI · noises (2 January) _D2bD7Diujw ·
fingers (2 January) r_rdE0vx41Q · street (6 January) EFflc1p0Otk · buttons (9 January) Z8OySdYHxMo · seat list (10 January, new) e_FTvJQiQHw. Never publish the copies they replaced: I4XQujkH8Ig, zEV3FFp9UIQ, H33gYx0OPCQ, VAiVwdHpK2g, OD08v4nKLzc.
All other ids, covers and times: STYLE.md "v26". The post ids on Instagram, TikTok and Facebook further down are still right.

## SWAPS DONE (27 Dec 2026, 13:30 to 13:50, after Aakarsh's yes at 13:32)
Three lists in realistic 3D took their places on 3, 6 and 9 January: YouTube 15:00, Facebook 12:00, Instagram and TikTok 18:00. Read back afterwards: every date has exactly one YouTube video with a time, and every post has the right file, text and AI label.
- 3 JANUARY, planes: YouTube I4XQujkH8Ig (vidIQ post 35afafd1-767e-4116-8afe-2baf8f1862d3), Facebook uuid -1632609605196624287, Instagram 6b30f7917b4f623d9264d184 and TikTok 6b30f791cd21efd262869853 (both scheduled). Old picture copy K3LfbDCjcJg: NEVER publish.
- 6 JANUARY, street: YouTube VAiVwdHpK2g (vidIQ post 6f6d857c-b8a8-4300-a88a-d25158ba5913), Facebook uuid -3196596683063408748, Instagram 6b30f814e1a66c0620b96606 and TikTok 6b30f815099bea9d03fc10dd (dated drafts for the QUEUE MOVER).
  The breath video Dw3wG3totHc had this day; since 30 Dec there is a 3D version for 13 January (its entry above). The zipper (5 January) now ends with "Tomorrow: 3 hidden things on your street" on YouTube, Facebook and Instagram.
- 9 JANUARY, buttons: YouTube OD08v4nKLzc (vidIQ post 586b275b-309c-4316-91ef-324dd72edb8d), Facebook uuid 8761866910309895348, Instagram 6b30f8187ef1858d8510bb1e and TikTok 6b30f818099bea9d03fc18eb (dated drafts). Old picture copy gSkk9P4uJlo: NEVER publish.
- Playlists: planes and street in Hidden In…, buttons in Tricked by Design; the two old copies are out.
- TRACKER: put "3d" in the shape column for these three days and "3d list" in the note, so that lists in 3D can be compared with lists made of pictures.
- HOW TO TAKE A TIME OFF A YOUTUBE VIDEO: Windsor youtube_update_video_details with only privacy_status "private" does NOT do it (it answers "updated", the time stays). vidiq_social_post_draft_update with replaceScheduled true, privacyStatus "private" and
  publishAt null does it, although it answers "YouTube kept its video's publish time": read it back with vidiq_user_videos (5 credits) before you believe either answer. It costs nothing itself.
