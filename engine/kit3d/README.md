# 3D kit: one object, cut open, in one shot that never stops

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
**Never show Aakarsh a preview with the stand-in voice.** It is for building only: he judges a video by its voice.

**Keep what the picture videos did well** (Aakarsh, 23 Dec, after comparing both batches). Every 3D video has:
- **Nev, in real 3D** (`nev.js`; how to move him is at the top of that file). He is in the first frame, doing something odd with the object, he has the problem, he reacts to it
  (looks at it, eyes wide, thrown off), he is relieved when it is fixed, and his last pose is his first. He plays the person in the story: the queen on her toilet, you on your zipper.
  He never speaks and is never the narrator, and never in a medical, health or advice role. Keep him out of the way of the part that explains: he may leave the frame in close-ups.
- **Labels**: the part that is being named, one at a time, in capitals: `K.tag([x,y,z],'S-BEND',from,to,{dx,dy,color})`. Two to four in a video. Keep the label and its line above the captions.
- **A year stamp** when the story jumps in time: `K.year([[t,'1590s'],[t0,1590,t1,1775],[t,'TODAY'],[t,'']])`. Four values = it counts.
- **Captions** as in the picture videos: capitals, the spoken word lights up yellow, key words (`hot`) are cyan. The kit does it.
- **The follow line** ("FOLLOW FOR EVERYDAY SECRETS"), small, over the last sentence only. The kit does it.
Left out on purpose: the big title (it would cover the object in the seconds that count; the captions show the question), red stamps, circles and ticks, zoomed still pictures.

**scenes/<name>.json**: `title` ("The Hidden Plug in Your Toilet"), `search` (the phrase people type), `sources`, `say` (the lines as captions), `direct` (the same lines for Liam),
`gap` (seconds after each line), `tail` (calm after the last word), `hot` (key words, cyan), `answer` ([line, "word"] where the first piece of the answer is said, by 5 s), `tempo` (only to nudge his pace, 0.95 to 1.06),
`music` (`drop` = the word where the beat comes in: the turn), `ambience`, `fx`. A sound is `{"k": "click", "at": [3, "gear", 0.05], "g": 0.8}`:
0.05 s after line 3 says "gear". Real things get REAL recordings, by their name: `{"k": "flush", "at": [7, "flush", 0.3], "g": 1.0, "args": [2.9]}` (args: seconds, from second, speed);
`python3 ../sounds/find.py -list` shows the 88 that are here, `find.py <words>` finds more (how: STYLE.md "v20"). Start a long or loud one 0.2 to 0.3 s after the word that names it.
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

## Parts
Time: `ss(t,a,b)` 0->1 softly · `on(t,a,b,fade)` 1 between a and b · `back` overshoots · `ring(t,a,hz,damp)` a shiver after a hit · `key(t,[[time,value],...])` · `K.DUR` the length.
Shapes: `K.box(w,h,d,r)` `K.cyl(r,h,{axis})` `K.ball(r)` `K.rrect(x0,y0,x1,y1,r)` `K.shape(points)` `K.hole(shape,...holes)` `K.ext(shape,depth,bevel)` `K.lathe([[r,y],...])` (start and end at r = 0)
`K.gear(n,r,tooth,{lean})` `K.spring(len,r,turns)` `K.pipe(points,r)` (`geo.bend(points)` moves it) `K.tube`.
Materials: `mat.metal(color) brushed steel dark brass copper plastic(color) rubber flat glass wood cloth tiles`, or `K.tex(w,h,draw)` to paint one.
Nev: `const nev=Nev(K,g,{scale:.6})`, `nev.pose(t,{x,y,z,yaw,head,L,R,legs,wide,shut,...})`, `nev.wear(crown(K))`. Sitting: y = seat height - .88 x scale, legs [1.45,1.45] = straight out.
Many or special: `K.swarm(parent,n,geo,mat,(i,t,o)=>{o.x..;o.s=size})` · `K.rain K.snow K.burst` · `K.arrow(parent).set(at,dir,size)` · `K.tag(at,'PIN',from,to)` · `K.shake=[[from,to,size]]`.
Scene: `K.sky(color)` `K.wall(mat,z)` `K.planks()` `K.sun K.rim K.low`. Camera: `K.orbit([[time,{at,yaw,pitch,dist,roll}],...])`; yaw 0 = from the front, 90 = from the right.

## Cutting
`const cut=K.cutter(group,{normal,at,wipe,span})` takes away everything on the `normal` side of `at`; `cut.open(0..1)` wipes the front away (0 = whole, 1 = open).
- `cut.add(mesh,{cap,minus,inner})`: a solid part. `cap` = colour of the cut face, `minus` = closed solids that are hollow, `inner` = colour of the hollow's walls (null if another part draws them).
- `cut.clip(mesh)`: a thin or loose part that just loses its front half (cloth, a water surface).
- `const f=cut.fluid(cavity,{color})`; `f.level=y` fills a closed hollow up to y. Several levels (a siphon) = several cavities.
- `cut.clean([[hollow,colour],...])`: use it when another part's surface shows as thin lines inside a pipe. Solid things inside then need `mesh.renderOrder=950`.
- Parts not given to the cutter stay whole (balls, springs, gears look better whole).
Every solid must be closed. The plane must pass through the hollow, not just through the wall in front of it. Two parts that overlap: the one added later wins.

## Checks (in make3d.py, `PASS`)
Voice is Liam · 1080x1920 at 30 · 20-37 s · 135-178 words a minute · at least 4 pauses of 0.3 s and 10-24% of the time silent · the voice moves over 14+ semitones
(our picture videos with Liam: 17-18; the flat stand-in: 10) · first piece of the answer by 5 s · movement 8+ (ours were ~3, the hits 12-30, these three 24-26) · first second 8+ ·
at most 1 cut · loop join 9 or less · a finished last sentence with 0.35 s or more after it · -15.2 to -12.8 LUFS · peak below -0.9 dB · 95% of the words understood · under 95 MB.
No speech recognition in the session? It says "not checked" and estimates the word times: then check the captions against the sound in the draft.

Files: kit.js (the 3D), nev.js (Nev), stage.html, shoot.py (browser), make3d.py (steps). Inter font (SIL OFL 1.1) and three.js 0.188 (MIT) are included. data/ and out/ are made again on every run and are not committed.
