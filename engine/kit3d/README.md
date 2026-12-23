# 3D kit: one object, cut open, in one shot that never stops

Made on 23 Dec 2026 for the 3D TEST (why and rules: engine/STYLE.md "v18"). It draws real 3D with three.js in a headless browser.
Everything is free; the only cost is Liam's voice, about 14 vidIQ credits a video.

Three scenes are finished and checked with a stand-in voice: `zipper`, `seatbelt`, `toilet`. They are also the worked examples:
- `zipper`: a mechanism seen from the side, cut opened and closed with a wipe, one part driven by another (tab -> cam -> pin).
- `seatbelt`: turning parts that must stop at exactly the right tooth, exact contact between parts, a world outside the window.
- `toilet`: water and gas, a pipe that bends, before and after, a small character that reacts (the plant).

## Set up a new session (2 minutes)
    pip install --break-system-packages playwright faster-whisper soundfile numpy scipy skia-python pillow
Chromium is normally already there (/opt/pw-browsers). If not: `python3 -m playwright install chromium`.

## Turn a finished scene into the video to post
    cd engine/kit3d
    # 1. Liam reads the "say" lines of scenes/<name>.json: one vidiq_voiceover_generate call with scriptLines = those lines, no voice tags.
    #    Save the files as engine/vo/<name>/l0.mp3, l1.mp3, ... (curl each audioUrl)
    python3 make3d.py voice  <name>          # sets the speed to ~195 words a minute and finds the time of every word
    python3 make3d.py draft  <name>          # 2 minutes: rough version + a strip of pictures. The timing has moved with the new voice: look at it
    python3 make3d.py render <name>          # 15-20 minutes: longer than one foreground command may take, so run it in the background. If it stops, run it again and it carries on
    python3 make3d.py sound  <name>
    python3 make3d.py finish <name>          # joins everything and runs the checks. Every line must say ok
Then open out/<name>/sheet.jpg and look at it. The video is out/<name>/<name>.mp4; the same file goes on all four platforms.
Render one video at a time: each uses every processor core.

## Make a new scene
**Pick** an ordinary object with something hidden inside that moves, holds, blocks or lets go. If nothing is hidden, make a picture video.
**Write** 65 to 85 words, eight or nine short lines:
1. The answer, in the first line, with the odd thing in the first second ("A steel ball locks your seat belt.").
2. What it normally does. 3. What goes wrong without it, or when it fails. 4. How it works, one step per line.
5. The late surprise: a second thing hardly anyone knows. 6. How to use it today, and a last line that runs back into the first.
Every fact needs two reliable sources, listed in the .json.

**scenes/<name>.json**: `title`, `search` (the phrase people type), `sources`, `say` (the lines), `gap` (seconds after each line), `hot` (yellow words),
`answer` ([line, "word"] where the answer is said, by 3.6 s), `wpm` 195, `music`, `ambience`, `fx`. A sound is `{"k": "click", "at": [3, "gear", 0.05], "g": 0.8}`:
0.05 s after line 3 says "gear". Sounds: boing gasp pop riser vox click thud metal hiss drip ding buzz drill rattle typing swish crinkle zip creak.
Ambience: rain wind night room city cabin kitchen, as `["rain", -34, from, to]`.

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
- Leave out: text labels except one short `K.tag` at a time, logos, real brands, faces, Nev.

## Parts
Time: `ss(t,a,b)` 0->1 softly · `on(t,a,b,fade)` 1 between a and b · `back` overshoots · `ring(t,a,hz,damp)` a shiver after a hit · `key(t,[[time,value],...])` · `K.DUR` the length.
Shapes: `K.box(w,h,d,r)` `K.cyl(r,h,{axis})` `K.ball(r)` `K.rrect(x0,y0,x1,y1,r)` `K.shape(points)` `K.hole(shape,...holes)` `K.ext(shape,depth,bevel)` `K.lathe([[r,y],...])` (start and end at r = 0)
`K.gear(n,r,tooth,{lean})` `K.spring(len,r,turns)` `K.pipe(points,r)` (`geo.bend(points)` moves it) `K.tube`.
Materials: `mat.metal(color) brushed steel dark brass copper plastic(color) rubber flat glass wood cloth tiles`, or `K.tex(w,h,draw)` to paint one.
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
Voice is Liam · 1080x1920 at 30 · 17-32 s · 175-212 words a minute · answer by 3.6 s · movement 8+ (ours were ~3, the hits 12-30, these three 24-26) · first second 8+ ·
at most 1 cut · loop join 9 or less · -15.2 to -12.8 LUFS · peak below -0.9 dB · 95% of the words understood · under 95 MB.
No speech recognition in the session? It says "not checked" and estimates the word times: then check the captions against the sound in the draft.

Files: kit.js (the 3D), stage.html, shoot.py (browser), make3d.py (steps). Inter font (SIL OFL 1.1) and three.js 0.188 (MIT) are included. data/ and out/ are made again on every run and are not committed.
