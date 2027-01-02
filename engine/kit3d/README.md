# 3D kit

TWO LOOKS. The toy-like look (one object, cut open, in one shot that never stops: `zipper`, `seatbelt`, `toilet`) is the first part of this file. **The realistic look** (scanned surfaces, photographed places, several shots:
`manhole`, `planes`) is the default for new lists and for the video over a minute since 26 Dec 2026: read "The realistic look" further down first, then the parts here that it uses (story, voice, Nev, sounds, checks).

## Ready parts (31 Dec 2026): look here before you build anything
Everything below stands in a finished scene. Copy the block into the new scene (search for the capitals in quotes), change size, colour and light. Never copy a whole shot: no film may look like the last five.
- **Small helpers**, scenes/suitcase_hi.js, the first 40 lines: `many` (hundreds of the same thing), `glow` (light that shines through), `mg` (joins shapes), `noSh`, `sign` (letters on a board), the materials (alu, steel, rubber, glass …), `belt`, `curtain`, `bags`.
- **See-through skin** (clear in the middle, bright at the edges): `glassy` in suitcase_hi.js, block "PB".
- **Planes**: whole plane plane.js (`planes(K)(group,{fin:'#…'})`, `p.up(1)` = wheels in); see-through plane with floor, seats and holds: suitcase_hi.js "PB"; one engine that turns: noises.js "an engine"; belly with folding wheels: noises.js "BAY"; the wing from outside and the CABIN WALL WITH A WINDOW: planes.js "W" and "C".
- **Cabin with passengers**: noises.js "A: the slice" (from the front), suitcase_hi.js "FL" (real people), seat.js "C: the cabin" (rows, lockers, the box above the seat).
- **Cockpit**: noises.js "CK" (desk, screens with a horizon, levers, side windows; there Nev sits in it, 1 = 1 m, so real people fit; give it a windscreen in front). Pilots: real/people Pilot_Male_01, Pilot_Male_02, Pilot_Female_01, movements `m_sit_chair_idle_neutral_01`, `f_sit_chair_idle_neutral_01`. All names: python3 -c "import json;print(list(json.load(open('real/people/moves.json'))['moves']))" (never print the file itself, it is one endless line), `p.reach` for the hands.
- **Runway and clouds**: noises.js "RW: the runway" and, two lines below, `mist` / `clouds(t,from,to,{…})` = soft clouds that fly past (fog: many, big, slow, in the light of the place).
- **Roads, streets, people waiting**: street.js "the crossing", traffic_lights.js "A" and "D"; an underground platform and a lift: buttons.js "TB", "LF"; an office: buttons.js "O"; ground cut open: manhole.js "C".
- **Halls**: check-in hall with people queueing suitcase_hi.js "HA"; machines behind it "SB", "SO", "RK"; a tunnel ride that bends "TU"; a thousand things of which five turn red "GR".
- **Fog, beams, a cockpit from behind, a cabin window from outside, a terminal with a board that flips** (31 Dec 2026), scenes/fog_hi.js: `air(colour,near,far)` = fog, `clouds`, `sheet` (a see-through sheet of light that sends waves, grows, lights up and bends: "BM"), `rampLine`, the whole runway with antennas, taxiway and stop lines "RY"/"AN", cockpit with two pilots "CK" (`cockpit(t,{red,ghostYoke,hands})`), window row "CB", departures board "TM", a hundred simple planes "LPS" (`lp(x,y,z,size,{…})`), a plane whose nose turns to glass `uK`.
  A camera that looks towards +z has +x on its LEFT. Look at the thing's side before you choose `look`, or it stands outside the narrow picture. A K.ext frame with holes needs outer corners bigger than its bevel, or a slanted face covers the holes.
- **A lift, its shaft and machines** (1 Jan 2027), scenes/lift_hi.js: shaft cut open with brick, doors, lamps and floor numbers "SH", car with lever and steel jaws "CAR" (`car(y,{…})`), eight cables that can be cut "RP", governor wheel "GV", big wheel with a brake "MA", counterweight "CW", a building cut open whose lights go out floor by floor "BL", a cable whose strands burst "ST", chalk scissors "SC", a balance "BA", sparks `sparks(t,from,to,[x,y,z],{…})`, a hall of iron and glass in 1854 with people in hats and long coats "HL".
  Learned there: `p.reach` and `p.look` want WORLD points (add the height of the car) · two walls in exactly the same place flicker in stripes: move one 2 cm · `K.pipe` takes arrays, not vectors · measure the movement (`../motion.py out/<name>/draft.mp4`) again on the finished picture: the draft said 90%, the film 84%; a camera that goes round the thing helped, one that only comes closer didn't.
  Repair a few seconds of a finished film: delete only the pieces clean/sNNNNN.mp4 (NNNNN = frame, 75 each) of the changed shots, write `make3d.stamp('<name>_hi')` into clean/stamp.txt and start `film` again: 9 pieces and the words took 25 minutes instead of an hour. A NEW FIRST LINE works the same way (elevator film, 1 Jan 2027): set the first number of "gap" so that line 1 starts at its old second again (compare data/<name>.json), then only the changed pictures and the first words piece (words/s00000.mov of both languages) are drawn again: 12 minutes.
  ONE OR SIX NEW LINES for 1 credit per 100 characters instead of 14: vidiq_voiceover_generate with `dialogue`, our two narrators as the two speakers, every line its own turn; the result gives the second of every turn, cut there. Six lines by Liam: same_voice .954, all words right (1 Jan 2027). Single short samples score .87 to .92, so check them together. A whole script still goes through scriptLines.
  A FALL: scenes/lift_hi.js, the shot at TD: the eye tips over the edge and drops past the floors; the camera's keys speed up, the angle stays at about 60 degrees, so the far end sits in the lower part of the picture. A camera that backs out of a lit room into the depth: the shot at 0.
- **Covers**: cover.py; the cover as the first picture of an Instagram copy: ig_cover.py (under a minute; only the first shot is encoded again, so the copy stays as small as the film: vidIQ refuses more than 100 MB for Instagram).

## The toy-like look: one object, cut open, in one shot that never stops

Made on 23 Dec 2026 for the 3D TEST (why and rules: engine/STYLE.md "v18"). It draws real 3D with three.js in a headless browser.
Everything is free; the only cost is Liam's voice, about 14 vidIQ credits a video.

Three scenes are finished: `zipper`, `seatbelt`, `toilet`. They are also the worked examples (`toilet` is the model for voice, story and Nev):
- `zipper`: a mechanism seen from the side, cut opened and closed with a wipe, one part driven by another (tab -> cam -> pin). Nev rides on a part that moves.
- `seatbelt`: turning parts that must stop at exactly the right tooth, exact contact between parts, a world outside the window. Nev wears a belt: a ribbon that follows his body when he leans.
- `toilet`: water and gas, a pipe that bends, before and after, a year stamp that counts, Nev as the person in the story.

## Set up a new session (2 minutes)
    pip install --break-system-packages playwright faster-whisper soundfile numpy scipy skia-python pillow praat-parselmouth
Chromium is normally already there (/opt/pw-browsers). If not: `python3 -m playwright install chromium`.

## Turn a finished scene into the video to post
    cd engine/kit3d
    # 0. Recorded already? 15 scripts are (29 December, STYLE.md "v26"): then start with `voice`. Before any NEW recording read V26 C: Liam's number may belong to somebody else since 31 December (engine/same_voice.py)
    # 1. Liam reads the "direct" lines of scenes/<name>.json (the same words as "say", with voice tags and "..." for hesitation):
    #    one vidiq_voiceover_generate call with scriptLines = those lines. Save the files as engine/vo/<name>/l0.mp3, l1.mp3, ... (curl each audioUrl)
    python3 make3d.py voice  <name>          # puts the pauses of "gap" between the lines, keeps his own pace, finds the time of every word, measures pauses and voice movement
    python3 make3d.py draft  <name>          # 2 minutes: rough version + a strip of pictures. The timing has moved with the new voice: look at it
    python3 make3d.py render <name>          # 15-20 minutes: longer than one foreground command may take, so run it in the background. If it stops, run it again and it carries on
    python3 make3d.py sound  <name>
    python3 make3d.py finish <name>          # joins everything and runs the checks. Every line must say ok
Then open out/<name>/sheet.jpg and look at it. The video is out/<name>/<name>.mp4; the same file goes on all four platforms.
Render one video at a time: each uses every processor core.

## Make a new scene
**Pick** an ordinary object with something hidden inside that moves, holds, blocks or lets go. If nothing is hidden, make a picture video.
**Write a story, not an explanation** (Aakarsh, 23 Dec: the first 3D previews were good to look at, but the voice was flat, had no pauses, and the
storytelling of the picture videos was better). 75 to 90 words, nine or ten short lines:
1. A question or a claim about the viewer's own thing, with something odd in the picture that isn't explained yet (a crown on a toilet).
2. The first piece of the answer, as a threat or a secret ("Because it's holding back... the sewer."). Within 5 seconds.
3. Before: who had the problem, and how it went wrong. A person if the facts allow it (a queen, a tailor, you on the sofa). Explain the odd thing here.
4. The turn: someone does one simple thing. Put a pause before it and a joke or a beat after it ("...took the pipe" / "and bent it.").
5. How it works now, one step per line, each step seen. 6. The late surprise you can use tonight. 7. A last line that is a finished sentence with a small payoff ("So next time a kid asks, you'll have the answer."),
then half a second of calm (`tail` 0.4 to 0.7). Never an open half that only the replay completes: Aakarsh heard "So next time a kid asks..." as a mistake. The picture and the music still run into the start.
One line should sound wrong but be true ("Queen Elizabeth the First had a flushing toilet"): it is what people argue about. Every fact needs two reliable sources, listed in the .json.
Read it aloud. If a line only names parts, give it a reason or cut it. No strings of three-word sentences.

**Direct the voice** in `direct`, one tag per line, changing with the story: [curious] question, [mysterious] secret, [calm] before, [amused] when it goes wrong,
[intrigued] the turn, [amazed] or [dramatic] the fix, [confident] how it works, [warm] the advice. Never the same tag three lines in a row, never [whispers] by default.
**Leave gaps** in `gap`: 0.2 to 0.3 s between ordinary lines, 0.4 to 0.55 s before a turn and after a joke. Something must happen in the picture during every long pause.
**A line less, or another take.** The recording stays as it is, only the .json changes. Delete the line from `say`, `direct` and `gap`, and add `"takes"`: the number of the recorded file for every line that is left, `"takes": [0, 1, 2, 4]` drops line 3.
A take can also stand in a subfolder: `"uk/1"` is uk/l1.mp3. `"vo": "baby_gear"` lets a second scene use the recording of another one (example: scenes/baby_gear_uk.json, the same list with nappy and dummy for TikTok).
**Never show Aakarsh a preview with the stand-in voice.** It is for building only: he judges a video by its voice.

**Keep what the picture videos did well** (Aakarsh, 23 Dec, after comparing both batches). Every 3D video has:
- **Nev, in real 3D** (`nev.js`; how to move him is at the top of that file). He is in the first frame, doing something odd with the object, he has the problem, he reacts to it
  (looks at it, eyes wide, thrown off), he is relieved when it is fixed, and his last pose is his first. He plays the person in the story: the queen on her toilet, you on your zipper.
  He never speaks and is never the narrator, and never in a medical, health or advice role. Keep him out of the way of the part that explains: he may leave the frame in close-ups.
- **Labels**: the part that is being named, one at a time, in capitals: `K.tag([x,y,z],'S-BEND',from,to,{dx,dy,color})`. Two to four in a video. Keep the label and its line above the captions.
- **A year stamp** when the story jumps in time: `K.year([[t,'1590s'],[t0,1590,t1,1775],[t,'TODAY'],[t,'']])`. Four values = it counts;
  a fifth adds a unit, a sixth the size of a step: `[t0,500,t1,200,'°F',50]`. A second argument [x, y] puts it somewhere else.
- **Captions** as in the picture videos: capitals, the spoken word lights up yellow, key words (`hot`) are cyan. The kit does it.
- **The follow line**, small, over the last sentence only. The kit does it. `K.follow='FOLLOW FOR MORE PLANE SECRETS'` for a plane list, `'FOLLOW FOR MORE DESIGN TRICKS'` for design psychology, `'FOLLOW FOR MORE HIDDEN THINGS'`
  for every other list; without it the kit writes "FOLLOW FOR EVERYDAY SECRETS" (28 Dec 2026).
  **Since 2 January 2027, 07:35: no film sets `K.next` any more** (he asked to take the upcoming film's name off the end of all films: engine/decisions.md, NO "NEXT" CARD). Every film ends on `K.follow` alone. The kit can still draw the two-row box ("NEXT: …", "FOLLOW TO SEE IT") if `K.next` is set, but no scene may set it.
- **The title, in LISTS only** (28 Dec 2026): it is the cover on every platform, the same two lines as in the picture videos. `K.title=['3 HIDDEN THINGS','ON YOUR STREET',from,to,wait,y]`: white line, yellow line, from and to in seconds,
  `wait` = the yellow line comes this much later (when it gives the surprise away: on the word itself), `y` = 380 unless something important is there. Rules: both lines readable for at least 1.3 s; not in the first 0.4 s, which belong
  to the thing itself; gone by second 6; over a calm part of the picture (sky, wall, sign), never over the thing, a face or a label. Lines of up to 16 letters stay big. The cover is the second when both stand there: write it down for the posts.
  A finished film gets title and follow line afterwards with `python3 cover.py <name> "LINE 1" "LINE 2" from to --at <cover second> [--follow "…"]` (about 3 minutes, no new drawing); its first lines say how.
Left out on purpose: the title in a film about ONE object (it would cover the object in the seconds that count; the captions show the question), red stamps, circles and ticks, zoomed still pictures. Such a film gets its two lines on the
cover picture only: `python3 cover.py <name> "LINE 1" "LINE 2" 0 0 --at <second> --still` writes out/<name>/cover.jpg for YouTube and Facebook. `--clean` draws that second without captions and labels, so there is no second text under the title; `--down 250` moves the picture down when the title would stand on the thing itself.

**scenes/<name>.json**: `title` ("The Hidden Plug in Your Toilet"), `search` (the phrase people type), `sources`, `say` (the lines as captions), `direct` (the same lines for Liam),
`gap` (seconds after each line), `tail` (calm after the last word), `hot` (key words, cyan), `answer` ([line, "word"] where the first piece of the answer is said, by 5 s), `tempo` (only to nudge his pace, 0.95 to 1.06),
`music` (`drop` = the word where the beat comes in: the turn), `ambience`, `fx`. A sound is `{"k": "click", "at": [3, "gear", 0.05], "g": 0.8}`:
0.05 s after line 3 says "gear". Real things get REAL recordings, by their name: `{"k": "flush", "at": [7, "flush", 0.3], "g": 1.0, "args": [2.9]}` (args: seconds, from second, speed);
`python3 ../sounds/find.py -list` shows the 99 that are here, `find.py <words>` finds more (how: STYLE.md "v20"). Start a long or loud one 0.2 to 0.3 s after the word that names it.
Made by the engine, for what has no sound in real life: boing gasp pop riser vox click thud metal hiss drip ding buzz drill rattle typing swish crinkle zip creak.
Ambience: rain wind night room city cabin kitchen, or a recording (`rain_real`, `plane_jet`), as `["rain", -34, from, to]`.

**scenes/<name>.js**:
```js
import {ss,on,lerp,back,ring,key} from '../kit.js';
export default K=>{
  const {mat,w,l}=K, g=K.group(), cut=K.cutter(g,{normal:[0,0,1],at:0});            // cut away everything in front of z = 0
  const body=K.add(g,K.box(2,3,2,.2),mat.plastic('#e8edf5')), room=K.add(g,K.box(1.7,2.7,1.7,.1),mat.dark());
  cut.add(body,{cap:'#ffffff',minus:[room],inner:'#4a5a78'});                          // a hollow box, white where it is cut
  const pin=K.add(g,K.cyl(.12,1),mat.plastic('#ffd21f'));
  K.orbit([[0,{at:[0,0,0],yaw:25,pitch:8,dist:10}],[w(1,'pin'),{yaw:5,pitch:3,dist:6}],[K.DUR,{at:[0,0,0],yaw:25,pitch:8,dist:10}]]);
  return {frame(t){ cut.open(ss(t,.2,.8)); pin.position.y=key(t,[[0,0],[w(2,'drops'),0],[w(2,'drops')+.15,-.6],[K.DUR,0]]); }};
}
```
Then: `voice <name> --standin` (free voice) -> `stills <name>` -> fix -> `draft <name>` -> fix -> Liam -> the steps above. Allow about an hour a scene.

### Rules that made the first three work
- Frame 0 already shows the object AND the hidden part, moving. No title, no closed box first.
- One colour for the thing the video is about (yellow or red), quiet colours for the rest, one strong background colour.
- Take every time from the words: `w(3,'gear')` = the second line 3 says "gear"; `we` = the end of the word; `l(3)`, `le(3)` = start and end of a line. Never type a second by hand, because Liam's timing differs.
- Let the parts really touch: work out positions from each other (lever from ball, pin from cam). Look at each contact at full size.
- Camera: a new position every 1 to 1.5 s, close on what is being said, back out when the subject changes. The last key equals the first.
- Keep the subject above the captions (they sit at two thirds of the height). Show a failure before the fix. Something should react (a plant wilts, a bag falls).
- Leave out: logos, real brands, real people's faces.

## The realistic look (since 26 Dec 2026; why and rules: STYLE.md "v22" and weekly_batch_prompt.md V22)
Same steps as above (voice, stills, draft, render, sound, finish), same story, voice and Nev. What is different:
- in the scene's .json: `"look": "real"`; for the video of 61 to 75 seconds also `"long": true`; and `"real": [...]`, the names of the models, places and surfaces it uses.
- several shots with hard cuts, about one every 3 seconds, none longer than 7; the check counts them. Length 20 to 60 seconds, or 60.5 to 80 with `"long"`.
- units are metres in `planes` (Nev `scale:.33` is then 1.4 m tall) and 3.28 per metre in `manhole` (Nev .50). Use metres for new scenes.
Worked examples: `scenes/breath.js` (AI video and 3D in one film: the cut hidden in a cloud, one pool of soft puffs for breath, clouds and steam, a macro of drops, a beach, a bus), `scenes/traffic_lights.js` (a story through 160 years: today, 1868, a railway, 1914 and 1920 with `K.year`; one light that flies apart and is put together again, horses, a steam train, old cars, an explosion as a cartoon), `scenes/manhole.js` (one object, a street, a cut through the ground, hats and tools for Nev), `scenes/planes.js` (a LIST: five different sets, day and night, water, a cut-open plane, K.count), `scenes/street.js` (a LIST: a British
street by day, an American road at night with a torch, a workshop, a cut-open shoe, a yellow box that turns to glass, four different people) and `scenes/buttons.js` (a LIST: an office, a train, a lift and a workshop, five people,
one built from an approved picture video with the same recording of Liam: no credits, about two hours).

**1. Fetch real things** (free, public domain, no credit needed: Poly Haven, CC0). `python3 get_real.py find model|place|surface <words>` · `look <kind> <id>` saves its picture as /tmp/real_<id>.png: open it before you choose ·
`get <kind> <id>` puts it in real/<id>/ · `size <id>` gives a model's size and the names of its parts. Already here: `ls real`. 2 to 10 MB each: commit only what a finished scene uses. No brands, no logos, no readable names on them.

**2. The scene file**
```js
import {ss,on,lerp,back,ring,key,cl} from '../kit.js'; import {Nev} from '../nev.js'; import {real} from '../real.js'; import {props} from '../props.js';
export default async K=>{
  const {T,S,w,we,l,le,DUR}=K, Q=await real(K);
  await Q.place('urban_street_04',{height:1.65,hole:[0,0,4.4]});                 // a photographed place with its light and its sun; height = 1.65 m x your scale
  const nev=Nev(K,S,{scale:.33}), H=props(K,nev), STREET=K.group(), CUT=K.group();   // one group for every set; Nev stands in S, so he can be in all of them
  await Q.ground('asphalt_02',{parent:STREET,r:7.6,melt:[4.6,7.3],rep:.42,color:[1.5,1.46,1.42]});      // sharp ground near the object, melts into the photograph
  const iron=new T.MeshStandardMaterial(await Q.surface('metal_plate',2));                              // a scanned surface; Q.again(surface,[4,2]) = the same with another repeat
  const shots=[], shot=(at,show,cam,play)=>shots.push({at,show,...cam,play:(t,q)=>{H.clear();play(t,q)}});
  shot(0,[STREET],{orbit:[[0,{at:[0,.8,0],yaw:-12,pitch:6,dist:4.2}],[w(1,'lift'),{yaw:4,dist:3.4}]]},t=>{Q.use('urban_street_04',.25);H.wear('hard');nev.pose(t,{x:.9,z:-.4})});
  shot(w(1,'lift')-.1,[CUT],{keys:[[4,[0,1.2,3],[0,.4,0]],[7,[0,.9,1.4],[0,.3,0]]]},t=>{Q.room({colour:'#20242c'});nev.pose(t,{show:false})});
  K.count([[w(1,'three'),3],[w(5,'two'),2],[w(8,'one'),1],[l(11),0]]); K.sfx(w(1,'lift'),'iron_clang',.8); K.bed('town_morning',-37); K.loopFade=0;
  K.shots(shots); return {};
};
```
- `K.shots`: every shot has `at` (second), `show` (the groups that exist in it; all others are hidden), a camera (`orbit` or `keys`), and `play(t,q)`: put EVERYTHING that moves where it belongs in every frame (light, Nev, clothes, parts),
  because the frames are drawn in pieces, not in order. `fov`, `sway` and `damp` per shot if needed. Take the times from the words, and cut about 0.1 s before the word that names the new thing.
- `K.count([[second,number],...])`: the number of the list, big for a moment, then small in the corner; 0 takes it away. `K.year`, `K.tag`, `K.shake` work as above.
- `K.sfx(second,'name',loudness,[seconds, from second, speed])` and `K.bed('name',dB,from,to)`: sounds written next to the movement they belong to, instead of `fx` and `ambience` in the .json. Length, start and speed work for recordings and for the engine's own sounds alike; `null` as length = play it to the end. After `sound`, check the words one by one: a sound may start in the pause before a word, never on the last word of a joke or of the video (turn it down to about .15 there). Changing only `K.sfx`/`K.bed` lines doesn't change a picture: write the new stamp into out/<name>/seg/stamp.txt (`make3d.stamp(name)`) and the finished pieces stay.
  Long sounds under Liam's words stay low: train, lift door, drill, bell .15 to .4; short clicks, snaps and knocks .5 to .8. `sound` prints the distance: 12 dB or more between his voice and the effects (it takes 30 seconds, so do it before the render ends).
- `K.loopFade=0` when the last shot really runs into the first one: make the last camera key and Nev's last pose the same as the first.

**3. Light and places (real.js)**
- `Q.place(name,{height,radius,hole:[x,z,r],floor,light,sun,bright})` loads a place. Several places: load all of them, then say in every shot where it is: `Q.use('derelict_airfield_01',.40,[0,0,1])`. The second value (0 to 1) picks what is behind the
  object: 0 = left edge of real/<place>/view.webp, 1 = right edge, seen by a camera at yaw 0. The third moves the 12-metre patch of shadows to where the shot is.
- Night: `Q.use(sky,u,at,{tint:[.15,.20,.40],env:'room',light:.55,sun:.34,from:[3,5,9],colour:'#cfe0ff'})`. Inside a room you built: `Q.room({colour,light,sun,from})`, no photograph at all.
- `hole` cuts the photographed ground away so that you can build down into it or put your own ground there: its radius must be smaller than the first `melt` value of `Q.ground`, or a dark ring shows.
- `Q.under(true)` takes the photographed ground in front of z = 0 away (a cut through the earth). `Q.where(material,'GLSL')` = a hole or a fade that knows where in the world a point is (`vWP`).
- A clear sky has a hard sun, a cloudy one a soft sun: the kit reads it from the photograph. If Nev or the object is dark, turn the place (another `u`), don't add lamps.

**4. Helpers (props.js, `H`)**: `H.clear()` first in every shot · clothes `H.wear('hard'|'ears'|'vest'|'lifejacket'|'sleepmask',...)`, new ones with `H.dress(name,group,'head'|'neck')` · `H.steps(t,hz)` walking · `H.puff(t,start,[x,y,z],{...})` dust, steam, spray ·
`H.pool(shape,material,n)` many loose things (leaves, drops, stones) · `H.many(parent,shape,material,[[x,y,z,turn,size],...])` the same thing many times, standing still · `H.rope(parent).set(a,b,sag)` · `H.between(stick,a,b)` · `H.hand([x,y,z])` where his hand is ·
`H.sea(parent,{y}).set(t)` water that mirrors the sky.

**AI video between the 3D shots** (30 Dec 2026; when and why: weekly_batch_prompt.md V27). A shot can show an AI clip instead of the 3D, with the same captions, labels, follow line, sounds and loop:
- `"clips": ["br_cloud"]` in the scene's .json (engine/clips/br_cloud.mp4; the kit cuts it into pictures by itself), and in the .js a shot `{at:0, clip:'br_cloud', from:.4, speed:1, zoom:[1,1.08], mid:[.5,.45]}`:
  `from` = the second of the clip where it starts, `zoom` = grows from, to over the shot, `mid` = the point (0 to 1) it grows from. A clip that is shorter than its shot stops on its last picture: don't let that happen.
- A label on a clip stands at a place in the picture: `K.tag({px:[540,700]},'WATER',from,to)`. `K.sfx` with the shot's own times gives it real sounds.
- The clip should look like our 3D: `python3 make3d.py frame <scene> <second>` writes a full-size picture of the scene without captions; that is the clip's start frame. Example: scenes/breath.js.
- ONE WORLD, NOT TWO (30 Dec 2026; Aakarsh: "integrate AI video and 3D both in compelling way"). AI video shows the moment you would film in real life: the opening, weather, a crowd, an animal, water. The 3D shows what a camera can't: inside, close up, why. A viewer
  must not see where one ends. Put the last picture of the clip next to the first pictures of the 3D and check four things: the same Nev (same clothes, no hat that comes or goes), the same time of day and the same colours in light, shadow and smoke, the same weather
  (snow falls in both), and the movement goes on: what flies, falls or rolls at the end of the clip does it in the first half second of the 3D too. Best is a clip made from our own frame (above); an old clip is matched the other way round, with `tint`, `light`, `sun` and the colours of the scene.
- HIDE THE CUT in something that covers the camera: `wipe:{}` on the shot that comes after the clip lets a cloud roll up over the picture for .45 s and clear within .45 s (`wipe:{top,mid,low,rise,fall}`: colour of the lit side, the middle, the shadow, and the seconds). Take the three
  colours from the clip (`breath`: gold and lilac from the street lamp). It fits breath, steam, smoke, snow, dust, foam. Give it a deep whoosh .4 s before the cut. No cloud in the story? Then cut on a movement (a door that swings, a hand, a car that passes), never from a calm picture to a calm picture.
- Two clips in a reel: the first is the opening, the second usually comes in the last third, where the thing is seen in real life again, now that everybody knows why. Not two clips in a row, and never one that only repeats what the 3D has just shown.
- `python3 ../motion.py out/<name>/<name>.mp4` measures the finished film: at least 85% of the time in movement, never still for more than 1.5 s.

**5. Framing**: with fov 46 the picture is 0.48 x distance wide and 0.85 x distance high; what you look at sits at 46% of the height, captions cover 70 to 77%. The thing that is explained fills the picture; Nev takes a quarter at most, and comes close for
the joke or the reaction. Show each thing open, cut or moving. Look at every shot as a still at its first, middle and last moment before you make a draft: is Nev cut off, in front of the thing, or standing in the air?

**6. What went wrong while making the first two** (so you don't repeat it): a cut sound clip at a loop · Nev hidden behind the object or half out of the picture · wood grain from a brick surface with the wrong repeat · numbers and letters mirrored on the back of a plate ·
the shaft too dark (give a hole its own small lamp, `T.PointLight`) · colours that turn olive in the shade (add a little `emissive`) · water splashes too weak (many small fast drops, not few big ones) · `absarc` with 6.2832 draws nothing, use `2*Math.PI` ·
don't edit kit.js, real.js, nev.js, props.js or the scene while it renders, and don't run `voice` again: the pieces would no longer match.
From the two lists of 27 December: every shot sets EVERY state again, colours and opacity too, or the green man of one shot is missing in the next (best: one function per object, `box({go,press,see,...})`, called in every shot) · glows and flares
are cut off by the ground: give their sprites `depthTest:false` · a point light in front of a glossy window draws a hard white dot on it: put it just behind the glass · people need their faces: if someone walks to the object, film from the far side ·
to look inside, let the front turn to glass for a moment (`opacity`) and let everything in front of the part fade with it · water looks like a plait when its drops share one random number: use separate ones, 600 thin fast drops and a little mist ·
a long wing or roof throws stripes of shadow on itself: `castShadow=false` for it · something that carries an explanation may switch off and on again (the torch slides off the reflector: no light, no blue), it says more than a label.
From the buttons list (same day, scenes/buttons.js: an office, a train, a lift and a workshop in one video): `K.lathe` wants its points from bottom to top, or you look through the front of a hat or a bowl · in a small room (lift, train) give every wall
its own group and show only the ones the camera isn't behind; a panel beside the door is filmed from the opposite side, so that Nev's face and his hand are both in the picture · whoever comes in later must be seen waiting outside first · a glossy black display mirrors
white walls: make it matt (`roughness` .9) · a hand must not cover the number that changes · two things that are cut open side by side (driver, wire, button) can be told by one light that travels from one to the other.

From the plane noises (28 December, scenes/noises.js: a cut-open cabin with seven passengers, the hold, a whole plane with folding wheels, an engine, a cockpit, a runway): the middle of the sky picture is `u - yaw/360`, so turn `u` when the camera
goes round, or the sky changes behind the plane · one place for a low AND a high camera: load it twice (`await Q.place(F,{height:1.65}); Q.places.HIGH=Q.places[F]; await Q.place(F,{height:6})`) and use 'HIGH' for one of them, or the photographed ground stretches ·
a whole airliner at scale .25 wants `height:.41`, `hole` 5.8 and a 9.6 m patch of ground · to make a part disappear in the dark multiply its colours (`envMapIntensity` does nothing for the scene's light) · light that runs through pipes only shows in a
dark room (`Q.room`) · three Nevs next to each other in plane seats need scale .252, or their heads melt together · a glow behind eyes must sit behind the eye discs, or it colours the pupils · rings and arrows seen from more than 10 m away need a thick
tube (.055) · a noise belongs just BEFORE the word that names it (.15 s before "thunk"), so the viewer hears it first and then learns its name · the thing left behind in the last shot can already lie there in the first frame: the loop has no jump and a second
look pays off · short words that are said twice ("On, off. On, off.") get wrong times from the speech recognition: write them by hand into the .json, `"times": {"9": [[10, 2.98, 3.35], ...]}` = line 9, word number 10, from 2.98 to 3.35 s after the START OF THE LINE (lines and words count from 0), then `voice` again.

**Time**: about two hours for a scene, one and a half when the places and props exist. 1. facts and words, 2. voice, 3. the sets one by one with stills, 4. the movements, 5. `draft`, 6. `render` (about 15 minutes for 50 seconds, 25 for 70; in the background), 7. `sound`, `finish`.

## Parts
Time: `ss(t,a,b)` 0->1 softly · `on(t,a,b,fade)` 1 between a and b · `back` overshoots · `ring(t,a,hz,damp)` a shiver after a hit · `key(t,[[time,value],...])` · `K.DUR` the length.
Shapes: `K.box(w,h,d,r)` `K.cyl(r,h,{axis})` `K.ball(r)` `K.rrect(x0,y0,x1,y1,r)` `K.shape(points)` `K.hole(shape,...holes)` `K.ext(shape,depth,bevel)` `K.lathe([[r,y],...])` (start and end at r = 0, points from bottom to top)
`K.gear(n,r,tooth,{lean})` `K.spring(len,r,turns)` `K.pipe(points,r)` (`geo.bend(points)` moves it) `K.tube`.
Materials: `mat.metal(color) brushed steel dark brass copper plastic(color) rubber flat glass wood cloth tiles`, or `K.tex(w,h,draw)` to paint one.
Nev: `const nev=Nev(K,g,{scale:.6})`, `nev.pose(t,{x,y,z,yaw,head,L,R,legs,wide,shut,...})`, `nev.wear(crown(K))`. Sitting: y = seat height - .88 x scale, legs [1.45,1.45] = straight out.
  His hands reach 1.75 (x his scale) from the shoulder; `far` in the pose lets an arm grow longer for one close-up (far: 2.15). `nev.hands` = [left, right] mitten: scale them for a close-up, and back to 1 in every other shot.
Many or special: `K.swarm(parent,n,geo,mat,(i,t,o)=>{o.x..;o.s=size})` · `K.rain K.snow K.burst` · `K.arrow(parent).set(at,dir,size)` · `K.tag(at,'PIN',from,to)` · `K.shake=[[from,to,size]]`.
Scene: `K.sky(color)` `K.wall(mat,z)` `K.planks()` `K.sun K.rim K.low`. Camera: `K.orbit([[time,{at,yaw,pitch,dist,roll}],...])`; yaw 0 = from the front, 90 = from the right.

## People, a whole plane, a Hindi narrator (30 Dec 2026; model: scenes/suitcase_hi.js)
**People** (real/people: 16 men and women, 30 movements, Microsoft Rocketbox, MIT): `import {people} from '../people.js'; const HP=await people(K); const p=await HP.person('Male_Adult_07',group,{at:[x,0,z],yaw:180,move:'m_idle_neutral_01',phase:3});` yaw 0 looks to +z.
- In `play`, in this order: `p.pose(t)` (or `p.pose(t,'m_drink_idle')`), `p.g.position/rotation`, `p.bend('Bip01_Spine1',[1,0,0],.3)` leans forward, `p.reach('R',[x,y,z],{k})` puts the wrist there (his fingers go .1 further, his arm is .7 long: lean him over first), `p.look([x,y,z],.7)`; `p.walk(a,b,t0,t1,t)` walks with the right stride.
- Movements: real/people/moves.json (m_ man, f_ woman): idle, look_around, waiting, texting, drinking, sitting on a chair, walking, working at a table. A mark on a uniform or a face close-up: look at a full frame first.
- Stand-ins of our own, never a real person, never a copy of another channel's figure. Not everybody in one picture may have the same movement: give each another `phase`.
**A whole plane**: `import {planes} from '../plane.js'; const p=planes(K)(group,{fin:'#1f56b8'}); p.up(1)` (wheels in). Nose to +z, 37.5 m long, no name on it. See-through: `glassy()` in scenes/suitcase_hi.js (clear in the middle, bright at the edges), put floors, seats and holds inside.
**Hindi narrator, English captions**: in the .json `"lang":"hi"`, `"say"`: the Hindi lines, `"cap"`: for every line `[["Hindi words","English caption"],...]` with all its words in spoken order, `"narrator"`: who speaks. The recordings are engine/vo/<name>/l0.mp3 …
- **The narrator's own step** (this is the voice Aakarsh called "Perfect"): record Raju in vidIQ (zT03pEAEi0VHKciJODfn, `scriptLines`), download the lines as l0.mp3 … into a folder outside the repository, then `python3 hindi_voice.py <folder> <name>_hi` makes them a touch deeper and calmer and puts them into engine/vo/<name>_hi. `--keep` gives single pauses their own length. Never use a line without this step.
- `make3d.py voice <name>` listens line by line (faster-whisper large-v3-turbo) and times the captions; `K.h(line,'शब्द')` = the second a Hindi word is said. Captions are small, low, sentence case, the spoken word orange (`K.tagStyle='box'` gives the dark labels that go with them).
- Signs in Hindi: real/deva700.woff2 (Noto Sans Devanagari, OFL): `await new FontFace('Deva','url(real/deva700.woff2)').load()`, then `700 60px Deva`. `finish` compares the speech letter by letter (88% or more is fine).
**A film of a minute and more in many places**: write one file per place and one for the shots, join them, and look at each place on its own with `shoot.stills` (2-3 s a picture). The first draft showed what stills hide: the thing we follow slid out of the picture during fast pans. Rule: during a pan the look point IS the thing (use its own position function in the keys).
- Hundreds of the same thing (`InstancedMesh`): `K.box(…,r)` has 1,452 triangles. A thousand cases built from it made 44 million triangles and 15 s a frame; the same cases with `new RoundedBoxGeometry(w,h,d,1,r)` and `K.box(…,0)` for the small parts take 3 s and look the same.
- For a page with another name: `K.handle='@name'`; `K.handle=''` = no address in the picture.
- **Music**: not the same in two films of a week. `"music": {"style": "tabla", "bpm": 92, "key": 2, "seed": 7, "lufs": -32}` plays one of our own seven styles (engine/scores.py: tabla, mallets, strings, keys, ticks, bounce, pulse); another `seed` = another tune.

## Two languages over one picture (31 Dec 2026)
One scene (.js), two narrations. Each has its own .json, recordings (engine/vo/<name>_hi, <name>_en), captions, labels and sound; the 3D picture belongs to the main one.
**A. New films: draw the picture ONCE** (the second language then costs about 5 minutes instead of an hour)
- `<name>_hi.json` (the picture's own version): `"layers": true, "with": "<name>_en"`. `with` leaves room after every line for the longer of the two narrations.
- `<name>_en.json`: `"picture": "<name>_hi", "fit": true, "lang": "en", "narrator": "...", "say": [...]`, the same number of lines. Every line starts exactly where the Hindi one starts. If a line is too long, `voice` stops and says which: shorten the line, never the voice.
- Order: `voice <name>_hi`, `voice <name>_en`, then the scene, stills, draft; `render <name>_hi` (picture without words, then its words), `render <name>_en` (only its words), `sound` and `finish` for both.
- The words inside a line come at other moments in the two languages. So tie the picture to the START of a line (`K.l(line)`), and to a word (`K.w`, `K.h`) only when both say it at about the same time; `"pause": {"7": [[2.05, .5]]}` holds the narrator for half a second at second 2.05 of line 7.
- `K.lang` ('hi' or 'en') is the language being drawn: use it for labels, numbers with units, the follow line and the address: `K.lang==='hi'?32:20`, `K.handle=K.lang==='hi'?'@nevernoticed.world':'@thereitgoes.daily'`. It has NO effect on anything in the 3D picture itself (that is drawn only once): signs in the world stay as they are, so use few and simple ones.
- Make the last lines about equally long: the shorter one gets the calm end plus the difference.
**B. A film that is finished already** (suitcase_en over suitcase_hi): only `"picture": "suitcase_hi"`. The narration keeps its own pace and the picture is bent to it: line starts always meet, `"anchor": {"7": [["tips", "झुकती"]]}` ties words inside a line. Every frame is drawn again (an hour). `voice` prints how fast the picture runs: .8 to 1.5 of its own speed looks natural.
- Both ways: captions are cut by themselves at up to about 23 letters; `"show": {"twenty": "20"}` = what is written when the narrator says it. Units change with the language, the facts don't.
- The first test of A (two lines, a box and a ball): labels, units and captions right in both languages, no edge around the letters.

## Cutting
`const cut=K.cutter(group,{normal,at,wipe,span})` takes away everything on the `normal` side of `at`; `cut.open(0..1)` wipes the front away (0 = whole, 1 = open).
- `cut.add(mesh,{cap,minus,inner})`: a solid part. `cap` = colour of the cut face, `minus` = closed solids that are hollow, `inner` = colour of the hollow's walls (null if another part draws them).
- `cut.clip(mesh)`: a thin or loose part that just loses its front half (cloth, a water surface).
- `const f=cut.fluid(cavity,{color})`; `f.level=y` fills a closed hollow up to y. Several levels (a siphon) = several cavities.
- `cut.clean([[hollow,colour],...])`: use it when another part's surface shows as thin lines inside a pipe. Solid things inside then need `mesh.renderOrder=950`.
- Parts not given to the cutter stay whole (balls, springs, gears look better whole).
Every solid must be closed. The plane must pass through the hollow, not just through the wall in front of it. Two parts that overlap: the one added later wins.

## Checks (in make3d.py, `PASS`, and `REAL` for the realistic look)
Voice is Liam, or the one named in `narrator` · 1080x1920 at 30 · 20-37 s (realistic: 20-60 s, or 60.5-80 with `long`) · 135-178 words a minute · at least 4 pauses of 0.3 s and 10-24% of the time silent · the voice moves over 14+ semitones
(our picture videos with Liam: 17-18; the flat stand-in: 10) · first piece of the answer by 5 s · movement 8+ (ours were ~3, the hits 12-30, these three 24-26) · first second 8+ ·
at most 1 cut (realistic: no shot longer than 7 s) · loop join 9 or less, or not more than the picture moves there anyway · a finished last sentence with 0.35 s or more after it · -15.2 to -12.8 LUFS · peak below -0.9 dB · 95% of the words understood · under 95 MB.
No speech recognition in the session? It says "not checked" and estimates the word times: then check the captions against the sound in the draft.

Files: hindi_voice.py (the Hindi narrator's own step), fxlevels.py (how loud is every effect), cover.py (covers), kit.js (the 3D), nev.js (Nev), people.js (people), plane.js (a whole plane), real.js (places, light, surfaces), props.js (helpers and clothes), get_real.py (fetches real things), real/ (what we have), stage.html, shoot.py (browser), make3d.py (steps). Inter font (SIL OFL 1.1) and three.js 0.188 (MIT) are included. data/ and out/ are made again on every run and are not committed.


## The film look (since 2 Jan 2027; his four lists of that morning, rule in decisions.md "THE FILM LOOK")

Every journey film from the train film on is drawn through `cine.js` (and `land.js` when it has water or grass). Model scenes: `scenes/train_hi.js` (dusk yard, sunset river ending) and `scenes/fog2_hi.js` (fog, cockpit, wet runway).

```js
import {cine} from '../cine.js'; import {land} from '../land.js';
const CN=cine(K,{ao:true}), LD=land(CN);      // {ao:true} adds the depth picture that ambient occlusion needs; without it the picture is as before
CN.look({exposure:1,bloom:.5,streak:.16,contrast:1.06,saturate:1.08,teal:.8,vignette:.24,ao:.75,aoRadius:.35,aoFar:30});   // call it in every shot (a shot may change single numbers)
```

What draws what (his words on the left):

| He asked for | In the kit |
|---|---|
| PBR materials, textures, normal maps | `real.js` surfaces (`Q.surface`, CC0 maps with colour, normal and roughness), `CN.worn`, `CN.paintwork`, `CN.metal`, `CN.glass` |
| HDRI lighting, HDRI sky, environment map | `Q.place` / `Q.use` (the sky photo lights the set and is what shiny things mirror) |
| Soft shadows, shadow mapping | `K.sun` shadow map with soft edges (`soft` in `Q.use` / `Q.room`); `K.sun.shadow.camera.far` must cover a wide shot |
| Ambient occlusion | `cine(K,{ao:true})` + `ao` in `CN.look` (radius in the set's own units: about .35 in a room at real size, 1.2 and more on a set at 1 = 4 m) |
| Planar reflection(s) | `CN.wet` (wet ground, floors; `local:true` when the sheet moves with its parent), `LD.water` |
| Water shader with ripples and reflections | `LD.water` (travelling waves, mirror, sun glitter, haze) |
| Volumetric fog, god rays, atmospheric lighting | `CN.mist`, `CN.beam` (cones of light), `CN.rays`, scene fog; a sunset = warm low sun + `CN.sky` clouds lit from below + `CN.rays` |
| Particle system(s), particles | `CN.sparks`, `CN.dust`, `CN.rain`, instanced drops on glass |
| Bloom, emissive lighting | `CN.lit` (colours brighter than white), `CN.lamp`, `CN.glow`; `bloom`, `threshold`, `streak` in `CN.look` |
| Colour grading / colour grade | `CN.look`: tone map, teal-and-orange split, contrast, saturation, vignette, grain |
| Cel shading, stylised shading, painted textures | `CN.toon`, `CN.ink`, `CN.paint`; `CN.sky` paints three-tone clouds and a far town |
| Parallax sky | `CN.sky` layers at different distances and speeds |
| Drawn shadows | `CN.blob` under things that stand or roll |
| Cloth simulation, wind simulation | `CN.cloth` (pinned cloth in wind), `LD.grass` (blades with travelling gusts and a local gust, e.g. a passing train) |
| Procedural modelling, detailed modelling, instancing | everything is built in code (`K.box`, `K.ext`, `K.lathe`, `K.tube` ...); repeated small parts (rail clips, rivets, switches, blades) as one instanced mesh |
| Camera pull-back to reveal the landscape | the last shot may leave the close view and show the whole place once (train film: from the coach window to the whole train by a river at sunset). Only when the story has such a place; our own composition, never another creator's shot |

Rules that cost time to learn:
- Colours given to shaders by hand must be in the picture's own light scale (`new T.Color(c)`), and only a little brighter than white, or the glow eats the picture.
- A light cone seen along its length shows rings: `CN.beam` fades there by itself; keep `k` low (.3 to .5).
- Mirrors draw the set a second time: give them to the shots that need them (`K.shots` hides the rest), and keep at most two in one shot.
- MEMORY: the machine has 8 GB for everything. Two draw workers plus ONE single-picture job is the limit. `make3d.py draft` starts two workers of its own, so never run a draft while a film is being drawn.
- The stamp (`make3d.stamp`) watches `cine.js` and `land.js`: changing them redraws every film that imports them. Change them only between films, never while one is drawn.
- No brands, logos or readable names on objects. The Indian flag on the train film's loco (nose and left side, nowhere else) is his own request of 2 January.
