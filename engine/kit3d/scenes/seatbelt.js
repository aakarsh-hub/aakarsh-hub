// A seat belt reel. Two separate ways to lock it: a steel ball that feels the car stop, and a weight on the reel that feels a fast pull.
// x = the way the car drives, y = up, z = towards the camera. The reel turns on the z axis. The parts that do the locking are yellow.
import {cl,ss,on,lerp,ring,key} from '../kit.js';
export default K=>{
  const {T,S,mat,w,we,l,le}=K, D=K.DUR, RAD=Math.PI/180, M=o=>new T.MeshStandardMaterial(o);
  const g=K.group(), shell=K.cutter(g,{normal:[0,0,1],at:.92}), half=K.cutter(g,{normal:[0,0,1],at:.55}); half.open(1);
  const lock1=w(0,'locks'), ball0=w(0,'ball'), runs=w(1,'runs'), brakes=w(2,'brakes'), climbs=w(3,'climbs'), lifts=w(3,'lifts'), gearT=w(3,'gear'), cant=w(3,"can't"), lock2=w(4,'lock'),
    second=l(5), pull=w(5,'pull'), fast=w(5,'fast'), swings=w(5,'swings'), jams=w(5,'jams'), slow=l(6), fast2=w(6,'fast'), stuck=l(7), backIn=w(7,'back'), slowly=w(7,'pull');

  // ---- outside: a car window with the world going by. The distance driven is a whole number of pictures, so the loop joins
  const land=K.tex(2048,1024,(c,W,H)=>{const s=c.createLinearGradient(0,0,0,H);s.addColorStop(0,'#57b7ee');s.addColorStop(.6,'#cdeefc');c.fillStyle=s;c.fillRect(0,0,W,H);
    const hill=(y,a,n,p,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=8)c.lineTo(x,y+a*Math.sin(x/W*Math.PI*2*n+p));c.lineTo(W,H);c.fill()};
    c.fillStyle='#ffffff';for(const [x,y,r] of [[260,200,60],[330,180,80],[410,210,56],[1300,280,56],[1370,255,76],[1450,285,54]]){c.beginPath();c.arc(x,y,r,0,7);c.fill()}
    hill(640,60,2,0,'#9fd69a');hill(730,46,3,2,'#6fbf69');hill(830,20,5,1,'#4ba455');},{repeat:[1,1]});
  const near=K.tex(2048,1024,(c,W,H)=>{c.clearRect(0,0,W,H);for(let i=0;i<6;i++){const x=(i+.5)*W/6;if(i%2){c.fillStyle='#4a4f5a';c.fillRect(x-11,150,22,900);c.beginPath();c.roundRect(x-11,150,150,20,9);c.fill();c.fillStyle='#ffe9a8';c.beginPath();c.roundRect(x+86,168,64,26,10);c.fill()}else{c.fillStyle='#6b4a32';c.fillRect(x-18,700,36,400);c.fillStyle='#2f8f46';for(const [a,b,r] of [[0,560,150],[-95,650,105],[95,650,105]]){c.beginPath();c.arc(x+a,b,r,0,7);c.fill()}}} c.fillStyle='#3c4048';c.fillRect(0,960,W,64)},{repeat:[1,1]});
  const far=K.add(S,new T.PlaneGeometry(18,9),new T.MeshBasicMaterial({map:land}),0,1.2,-4.2), front=K.add(S,new T.PlaneGeometry(18,9),new T.MeshBasicMaterial({map:near,transparent:true}),0,.7,-3.4); far.castShadow=front.castShadow=far.receiveShadow=front.receiveShadow=false;
  const door=M({color:'#3b4354',roughness:.8}), frame=K.add(S,K.ext(K.hole(K.rrect(-7,-7,7,8,.1),K.rrect(-4.4,-.55,4.4,4.9,.8)),.5,.10),door,0,0,-2.1); K.add(S,K.box(14,.34,.9,.12),M({color:'#2a303d',roughness:.7}),0,-.62,-1.8); frame.castShadow=false;
  const speed=t=>key(t,[[0,1],[lock1-.08,1],[lock1+.18,0],[l(1),0],[l(1)+.55,1],[brakes,1],[brakes+.22,.25],[gearT,0],[D-.75,0],[D,1]]), N=1200, trip=[0]; for(let i=1;i<=N;i++)trip.push(trip[i-1]+speed((i-.5)/N*D)); const driven=t=>{const x=cl(t/D)*N,i=Math.min(N-1,x|0);return lerp(trip[i],trip[i+1],x-i)/trip[N]};

  // ---- the plastic cover the belt disappears into
  const cover=K.add(g,K.box(2.9,3.8,2.2,.24),M({color:'#cfc8bb',roughness:.75}),0,.12,0), inside=K.add(g,K.box(2.62,3.52,1.94,.14),M({}),0,.12,0); shell.add(cover,{cap:'#fff6e4',minus:[inside],inner:'#51678a'});
  K.add(g,K.box(.34,.12,1.35,.05),mat.dark(),-.69,2.03,-.1);
  K.add(g,K.ext(K.hole(K.rrect(-1.15,-1.45,1.15,1.65,.2),...[[-.9,-1.2],[.9,-1.2],[-.9,1.4],[.9,1.4]].map(([x,y])=>{const p=new T.Path();p.absarc(x,y,.09,0,7);return p})),.08,.015),M({color:'#7d8ea6',metalness:.6,roughness:.4}),0,.1,-.80);

  // ---- the belt.  e = how far it is pulled out.  The reel turns by e / R.  Locks only happen where a tooth meets the lever
  const R=.66, n=20, st=2*Math.PI/n, flank=-85.6*RAD-.02*st, e0=-((flank%st+st)%st)*R, snap=e=>e0+Math.round((e-e0)/(R*st))*R*st;
  const E1=snap(1.15), E2=snap(1.15), E3=snap(1.25), E4=snap(3.1), E5=snap(3.3);
  const pulled=t=>key(t,[[0,0],[lock1-.02,E1],[l(1)-.02,E1],[l(1)+.40,.30],[w(1,'cup'),.95],[w(1,'belt'),.15],[runs+.12,1.10],[l(2),.30],[brakes,.45],[climbs,.75],[gearT,E2],[l(4)+.12,E2],[lock2-.26,.30],[lock2,E3],[second-.04,E3],[second+.38,.25],[pull,.30],[fast,.75],[jams,E4],[slow-.10,E4],[slow+.10,2.45],[we(6,'fine'),2.80],[fast2-.03,2.82],[fast2+.17,E5],[backIn-.04,E5],[backIn+.34,2.0],[slowly,2.0],[D-.62,2.75],[D,0]]);
  const web=K.tex(256,256,(c,W,H)=>{c.fillStyle='#e02a3c';c.fillRect(0,0,W,H);for(let y=-W;y<H+W;y+=32){c.strokeStyle='rgba(90,0,14,.55)';c.lineWidth=9;c.beginPath();c.moveTo(0,y);c.lineTo(W/2,y+64);c.lineTo(W,y);c.stroke();c.strokeStyle='rgba(255,170,170,.35)';c.lineWidth=4;c.beginPath();c.moveTo(0,y+13);c.lineTo(W/2,y+77);c.lineTo(W,y+13);c.stroke()} c.fillStyle='#ffd9b0';c.fillRect(14,0,10,H);c.fillRect(W-24,0,10,H)},{repeat:[1,7]});
  const cloth=M({map:web,roughness:.9}); K.add(g,K.box(.05,7,.95,0),cloth,-R-.02,.55+3.5,-.1);
  const tongue=K.group(g,-R-.02,3.05,-.1), pl=K.add(tongue,K.ext(K.hole(K.rrect(-.50,-.78,.50,.10,.12),K.rrect(-.27,-.56,.27,-.24,.06)),.08,.02),mat.steel()); pl.rotation.y=Math.PI/2; K.add(tongue,K.box(.24,.42,1.2,.08),mat.dark(),0,.16,0);

  // ---- the reel
  const reel=K.group(g,0,.55,0), steel=M({color:'#8fb9e6',metalness:.45,roughness:.32,envMapIntensity:1.3}), web2=web.clone(); web2.repeat.set(6,1); web2.rotation=Math.PI/2; web2.wrapS=web2.wrapT=T.RepeatWrapping;
  K.add(reel,K.cyl(R,.95,{axis:'z'}),M({map:web2,roughness:.9}),0,0,-.1); K.add(reel,K.cyl(.76,.06,{axis:'z'}),steel,0,0,-.62); K.add(reel,K.cyl(.70,.05,{axis:'z'}),M({color:'#5d7ba3',metalness:.4,roughness:.4}),0,0,.41);
  const wheel=K.gear(n,R,.12,{lean:-.2}); for(let i=0;i<5;i++){const p=new T.Path(),a=i*2*Math.PI/5+.3;p.absarc(Math.cos(a)*.43,Math.sin(a)*.43,.105,0,2*Math.PI,true);wheel.holes.push(p)} K.add(reel,K.ext(wheel,.20,.015),steel,0,0,.55);
  K.add(reel,K.cyl(.17,.34,{axis:'z'}),mat.dark(),0,0,.62); K.add(reel,K.cyl(.085,.42,{axis:'z',seg:6}),mat.steel(),0,0,.64);
  // the weight: a banana-shaped arm on the wheel. A fast spin throws its free end outwards, into the fixed teeth of the ring
  const yellow=M({color:'#ffd21f',roughness:.32,metalness:.2,emissive:'#ff9d00',emissiveIntensity:0}), yellow2=yellow.clone(), A=.52, OUT=41.7*RAD, arm=K.group(reel,A,0,.75), pts=[], P=(a,r)=>[Math.cos(a*RAD)*r-A,Math.sin(a*RAD)*r];
  for(let a=9;a>=-90;a-=3)pts.push(P(a,.63)); for(let a=-84;a<=9;a+=3)pts.push(P(a,.42)); K.add(arm,K.ext(K.shape(pts),.17,.02),yellow2); K.add(arm,K.cyl(.06,.24,{axis:'z'}),mat.steel());
  const tipA=Math.atan2(-.817*Math.sin(87.8*RAD),A+.817*Math.cos(87.8*RAD)), ph=flank+tipA-2.6*RAD, ringPts=[], a0=-32*RAD, a1=212*RAD; for(let a=a0;a<=a1+.001;a+=2*RAD)ringPts.push([Math.cos(a)*1.15,Math.sin(a)*1.15]);
  { const list=[]; const first=Math.ceil((a0-ph)/st), last=Math.floor((a1-ph)/st); list.push([a0,1.04]); for(let j=first;j<=last;j++){const b=ph+j*st;if(b-.7*st>a0)list.push([b-.7*st,1.04]);list.push([b-.10*st,.955],[b,.955],[b+.02*st,1.04])} list.push([a1,1.04]); list.sort((p,q)=>q[0]-p[0]); list.forEach(([a,r])=>ringPts.push([Math.cos(a)*r,Math.sin(a)*r])) }
  K.add(g,K.ext(K.shape(ringPts),.36,.015),M({color:'#5f7fae',metalness:.4,roughness:.4}),0,.55,.65);

  // ---- the ball in its cup, and the lever that lies on it.  phi = how far the ball has rolled up the side
  const r=.32, roll=.52, C0=[0,-.915], piv=[-1.05,-.50], zz=.55, ball=K.add(g,K.ball(r,48),mat.metal('#f4f8fb',.10),0,0,zz); ball.material.envMapIntensity=2.1;
  { const cy=C0[1]+roll, Ri=roll+r+.012, Ro=Ri+.13, p=[[0,cy-Ro-.06]]; p.push([.42,cy-Ro-.06]); for(let a=34;a<=62;a+=4)p.push([Math.sin(a*RAD)*Ro,cy-Math.cos(a*RAD)*Ro]); for(let a=62;a>=0;a-=3)p.push([Math.sin(a*RAD)*Ri,cy-Math.cos(a*RAD)*Ri]); half.add(K.add(g,K.lathe(p),M({color:'#e9eef5',roughness:.5}),0,0,zz),{cap:'#ffffff'}) }
  const lever=K.group(g,piv[0],piv[1],zz); K.add(lever,K.ext(K.shape([[-.11,-.07],[.0,-.10],[.30,-.04],[1.30,-.04],[1.30,.03],[1.12,.05],[1.10,.235],[1.02,.235],[.95,.05],[.30,.05],[0,.10],[-.11,.07]]),.40,.015),yellow); K.add(lever,K.cyl(.06,.62,{axis:'z'}),mat.steel()); K.add(g,K.box(.20,.78,.16,.03),M({color:'#e9eef5',roughness:.5}),piv[0],piv[1]-.36,zz-.30); K.add(g,K.box(.62,.12,.5,.03),M({color:'#e9eef5',roughness:.5}),-.82,-1.28,zz-.12);
  const tilt=v=>Math.atan2(v[1],v[0])+Math.asin((r+.04)/Math.hypot(v[0],v[1]));

  K.tag(arm.children[0],'WEIGHT',w(5,'weight')-.05,swings+.15,{dx:-40,dy:-270,color:'#ffd21f'});
  const sparks=K.burst({p:S,from:()=>[.72,1.22,.85],t0:jams,t1:jams+.05,n:46,color:'#ffe08a',size:.035,speed:2.2,glow:true});
  K.shake=[[lock1,lock1+.35,.07],[brakes+.02,brakes+.5,.05],[gearT,gearT+.3,.05],[lock2,lock2+.35,.08],[jams,jams+.35,.07],[fast2+.17,fast2+.45,.06]];
  K.orbit([[0,{at:[-.02,.24,.2],yaw:27,pitch:8,dist:10.5}],[ball0-.02,{at:[0,-.12,.4],yaw:16,pitch:6,dist:7.4}],[lock1+.25,{at:[-.05,-.35,.5],yaw:4,pitch:4,dist:5.6}],[le(0),{at:[-.05,-.38,.5],yaw:-6,pitch:3,dist:5.3}],[w(1,'sits'),{at:[0,-.30,.45],yaw:20,pitch:12,dist:6.6}],[runs+.1,{at:[-.10,.62,.2],yaw:36,pitch:9,dist:8.8}],
    [brakes-.05,{at:[0,1.02,.1],yaw:27,pitch:7,dist:10.8}],[w(2,'ball'),{at:[0,-.20,.4],yaw:8,pitch:8,dist:6.6}],[we(2,'going'),{at:[.02,-.58,.5],yaw:-6,pitch:7,dist:5.0}],[lifts,{at:[-.10,-.52,.5],yaw:-14,pitch:2,dist:4.7}],[gearT+.1,{at:[-.05,-.25,.55],yaw:-5,pitch:0,dist:4.4}],[we(3,'move'),{at:[-.12,.55,.25],yaw:18,pitch:5,dist:8.2}],
    [lock2-.15,{at:[-.05,1.0,.1],yaw:31,pitch:9,dist:10.6}],[second+.35,{at:[0,.50,.6],yaw:10,pitch:4,dist:6.6}],[swings,{at:[.08,.58,.7],yaw:-9,pitch:2,dist:5.4}],[jams+.15,{at:[.26,.78,.7],yaw:-15,pitch:-2,dist:4.7}],[slow+.25,{at:[0,.62,.5],yaw:10,pitch:4,dist:6.6}],[fast2+.25,{at:[.08,.66,.6],yaw:-4,pitch:2,dist:5.8}],
    [backIn+.1,{at:[-.10,.75,.3],yaw:22,pitch:6,dist:7.6}],[D-.60,{at:[-.05,.92,.1],yaw:33,pitch:9,dist:10.4}],[D,{at:[-.02,.24,.2],yaw:27,pitch:8,dist:10.5}]]);

  return {frame(t){
    const q=driven(t); land.offset.x=q*2; near.offset.x=q*5;
    // the belt and the reel
    const lock=on(t,lock1,l(1),.05)+on(t,gearT,l(4)+.05,.05)+on(t,lock2,second,.05)+on(t,jams,slow-.05,.05)+on(t,fast2+.17,backIn-.02,.05), e=pulled(t)+.010*Math.sin(t*52)*lock; reel.rotation.z=-pulled(t)/R; web.offset.y=-e; tongue.position.y=3.05+e; tongue.rotation.z=.05*Math.sin(t*7);
    // the weight flies out when the reel spins fast, and springs back when the belt goes in
    const out=key(t,[[0,0],[lock2-.13,0],[lock2-.01,1],[second,1],[second+.2,0],[swings-.15,0],[jams-.02,1],[slow-.08,1],[slow+.06,0],[fast2+.02,0],[fast2+.16,1],[backIn-.02,1],[backIn+.12,0],[D,0]]); arm.rotation.z=OUT*out; yellow2.emissiveIntensity=.55*on(t,w(5,'weight')-.1,jams+.3)*(.6+.4*Math.sin(t*16))+.2*out;
    // the ball rolls up its cup when the car stops, and the lever simply rests on it
    const phi=RAD*(key(t,[[0,0],[ball0-.05,0],[lock1-.01,56],[l(1)-.05,56],[l(1)+.35,0],[brakes,0],[brakes+.30,17],[climbs,30],[we(3,'cup'),43],[lifts+.12,49],[gearT-.01,56],[l(4)+.02,56],[l(4)+.42,0],[D,0]])-14*ring(t,l(1)+.33,1.6,4)-12*ring(t,l(4)+.40,1.6,4)+2.5*Math.sin(t*5.1)*on(t,l(1)+.6,brakes,.3));
    const bx=C0[0]+roll*Math.sin(phi), by=C0[1]+roll*(1-Math.cos(phi)); ball.position.set(bx,by,zz); ball.rotation.z=-phi*(roll+r)/r; lever.rotation.z=tilt([bx-piv[0],by-piv[1]]); yellow.emissiveIntensity=.5*on(t,lifts,gearT+.5)*(.6+.4*Math.sin(t*16));
    // the car leans forward when it brakes
    const nod=on(t,brakes,l(4)+.3,.35); g.rotation.z=-.05*nod+.02*ring(t,lock1,3,5)-.03*ring(t,brakes+.05,2.4,3); g.position.x=.06*nod;
    shell.open(1);
  }}};
