// A seat belt reel. Two separate ways to lock it: a steel ball that feels the car stop, and a weight on the reel that feels a fast pull.
// x = the way the car drives, y = up, z = towards the camera. The reel turns on the z axis. The parts that do the locking are yellow.
// Nev sits on the reel and wears the belt: he leans forward and it stops him, the brakes throw him forward and it catches him, he yanks it and it jams, he leans back and it lets him go.
import {cl,ss,on,lerp,ring,key} from '../kit.js';
import {Nev} from '../nev.js';
export default K=>{
  const {T,S,mat,w,we,l,le}=K, D=K.DUR, RAD=Math.PI/180, M=o=>new T.MeshStandardMaterial(o);
  const g=K.group(), shell=K.cutter(g,{normal:[0,0,1],at:.92}), half=K.cutter(g,{normal:[0,0,1],at:.55}); half.open(1);
  const lock1=w(0,'lock'), ball0=lock1-.28, named=w(1,'ball'), use=l(2), runs=w(2,'runs'), brakes=w(3,'brakes'), climbs=w(4,'climbs'), lifts=w(4,'lifts'), gearT=w(4,'gear'), free=l(6), lock2=w(6,'lock'),
    second=l(7), pull=w(8,'pull'), fast=w(8,'fast'), swings=w(8,'swings'), jams=w(8,'jams'), fight=w(9,'fight'), backIn=w(9,'back'), slowly=w(9,'pull');

  // ---- outside: a car window with the world going by. The distance driven is a whole number of pictures, so the loop joins
  const land=K.tex(2048,1024,(c,W,H)=>{const s=c.createLinearGradient(0,0,0,H);s.addColorStop(0,'#57b7ee');s.addColorStop(.6,'#cdeefc');c.fillStyle=s;c.fillRect(0,0,W,H);
    const hill=(y,a,n,p,col)=>{c.fillStyle=col;c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=8)c.lineTo(x,y+a*Math.sin(x/W*Math.PI*2*n+p));c.lineTo(W,H);c.fill()};
    c.fillStyle='#ffffff';for(const [x,y,r] of [[260,200,60],[330,180,80],[410,210,56],[1300,280,56],[1370,255,76],[1450,285,54]]){c.beginPath();c.arc(x,y,r,0,7);c.fill()}
    hill(640,60,2,0,'#9fd69a');hill(730,46,3,2,'#6fbf69');hill(830,20,5,1,'#4ba455');},{repeat:[1,1]});
  const near=K.tex(2048,1024,(c,W,H)=>{c.clearRect(0,0,W,H);for(let i=0;i<6;i++){const x=(i+.5)*W/6;if(i%2){c.fillStyle='#4a4f5a';c.fillRect(x-11,150,22,900);c.beginPath();c.roundRect(x-11,150,150,20,9);c.fill();c.fillStyle='#ffe9a8';c.beginPath();c.roundRect(x+86,168,64,26,10);c.fill()}else{c.fillStyle='#6b4a32';c.fillRect(x-18,700,36,400);c.fillStyle='#2f8f46';for(const [a,b,r] of [[0,560,150],[-95,650,105],[95,650,105]]){c.beginPath();c.arc(x+a,b,r,0,7);c.fill()}}} c.fillStyle='#3c4048';c.fillRect(0,960,W,64)},{repeat:[1,1]});
  const far=K.add(S,new T.PlaneGeometry(18,9),new T.MeshBasicMaterial({map:land}),0,1.2,-4.2), front=K.add(S,new T.PlaneGeometry(18,9),new T.MeshBasicMaterial({map:near,transparent:true}),0,.7,-3.4); far.castShadow=front.castShadow=far.receiveShadow=front.receiveShadow=false;
  const door=M({color:'#3b4354',roughness:.8}), frame=K.add(S,K.ext(K.hole(K.rrect(-7,-7,7,8,.1),K.rrect(-4.4,-.55,4.4,4.9,.8)),.5,.10),door,0,0,-2.1); K.add(S,K.box(14,.34,.9,.12),M({color:'#2a303d',roughness:.7}),0,-.62,-1.8); frame.castShadow=false;
  const speed=t=>key(t,[[0,1],[lock1-.08,1],[lock1+.18,0],[use-.05,0],[use+.55,1],[brakes,1],[brakes+.22,.25],[gearT,0],[D-.75,0],[D,1]]), N=1200, trip=[0]; for(let i=1;i<=N;i++)trip.push(trip[i-1]+speed((i-.5)/N*D)); const driven=t=>{const x=cl(t/D)*N,i=Math.min(N-1,x|0);return lerp(trip[i],trip[i+1],x-i)/trip[N]};

  // ---- the plastic cover the belt disappears into
  const cover=K.add(g,K.box(2.9,3.8,2.2,.24),M({color:'#cfc8bb',roughness:.75}),0,.12,0), inside=K.add(g,K.box(2.62,3.52,1.94,.14),M({}),0,.12,0); shell.add(cover,{cap:'#fff6e4',minus:[inside],inner:'#51678a'});
  K.add(g,K.box(.34,.12,1.35,.05),mat.dark(),-.69,2.03,-.1);
  K.add(g,K.ext(K.hole(K.rrect(-1.15,-1.45,1.15,1.65,.2),...[[-.9,-1.2],[.9,-1.2],[-.9,1.4],[.9,1.4]].map(([x,y])=>{const p=new T.Path();p.absarc(x,y,.09,0,7);return p})),.08,.015),M({color:'#7d8ea6',metalness:.6,roughness:.4}),0,.1,-.80);

  // ---- the belt.  e = how far it is pulled out.  The reel turns by e / R.  Locks only happen where a tooth meets the lever
  const R=.66, n=20, st=2*Math.PI/n, flank=-85.6*RAD-.02*st, e0=-((flank%st+st)%st)*R, snap=e=>e0+Math.round((e-e0)/(R*st))*R*st;
  const E1=snap(1.15), E2=snap(1.15), E3=snap(1.25), E4=snap(3.1);
  const pulled=t=>key(t,[[0,0],[lock1-.02,E1],[use-.10,E1],[use+.35,.30],[w(2,'cup'),.95],[w(2,'belt'),.15],[runs+.12,1.10],[l(3),.30],[brakes,.45],[climbs,.75],[gearT,E2],[free+.12,E2],[lock2-.26,.30],[lock2,E3],[second-.04,E3],[second+.38,.25],[pull,.30],[fast,.75],[jams,E4],[backIn-.04,E4],[backIn+.34,2.0],[slowly,2.0],[D-.62,2.75],[D,0]]);
  const web=K.tex(256,256,(c,W,H)=>{c.fillStyle='#e02a3c';c.fillRect(0,0,W,H);for(let y=-W;y<H+W;y+=32){c.strokeStyle='rgba(90,0,14,.55)';c.lineWidth=9;c.beginPath();c.moveTo(0,y);c.lineTo(W/2,y+64);c.lineTo(W,y);c.stroke();c.strokeStyle='rgba(255,170,170,.35)';c.lineWidth=4;c.beginPath();c.moveTo(0,y+13);c.lineTo(W/2,y+77);c.lineTo(W,y+13);c.stroke()} c.fillStyle='#ffd9b0';c.fillRect(14,0,10,H);c.fillRect(W-24,0,10,H)},{repeat:[1,7]});
  const TOP=4.30, cloth=M({map:web,roughness:.9}); K.add(g,K.box(.05,TOP-.55,.95,0),cloth,-R-.02,(TOP+.55)/2,-.1);
  // the pillar with the ring that the belt runs through
  K.add(g,K.box(.62,7.4,.34,.10),M({color:'#2f3747',roughness:.7}),-.95,5.5,-1.25); K.add(g,K.cyl(.13,.75,{axis:'z'}),mat.steel(),-.90,TOP+.30,-.80);
  const ringPl=K.add(g,K.ext(K.hole(K.rrect(-.64,-.20,.64,.42,.16),K.rrect(-.50,-.06,.50,.06,.05)),.12,.03),mat.dark(),-R-.02,TOP,-.1,0,Math.PI/2);
  // the seat and Nev, turned a little towards us
  K.add(g,K.box(1.95,.30,1.75,.14),M({color:'#2a3350',roughness:.85}),.33,2.16,-.02);
  const NS=.52, nev=Nev(K,g,{scale:NS}), NX=.22, NY=2.30-.88*NS, NZ=-.05, YAW=.92, HIP=1.0;
  // the part of the belt that he wears: a ribbon through these points of his own body (it follows him when he leans)
  const path=[[.70,2.44,-.62],[.90,2.34,-.02],[.66,2.00,.56],[.12,1.56,.80],[-.42,1.18,.82],[-.80,.98,.34]], nrm=[[0,-.5,.8],[.8,.6,.1],[.5,.35,.8],[.15,.1,1],[-.25,.1,1],[-.9,.1,.5]], NB=72;
  const rib=new T.PlaneGeometry(1,1,2,NB), ribM=K.add(g,rib,M({map:web.clone(),roughness:.9,side:T.DoubleSide})); ribM.material.map.repeat.set(1,3.2); ribM.frustumCulled=false;
  const buckle=K.group(nev.chest,-.84,.98,.36); K.add(buckle,K.box(.30,.42,.24,.06),mat.dark()); K.add(buckle,K.box(.20,.14,.10,.03),M({color:'#ff3b2f',roughness:.4}),0,.12,.10); buckle.rotation.set(0,-.9,.35);
  const v0=new T.Vector3(), wrap=(lift)=>{nev.root.updateWorldMatrix(true,true); const P=[[-R+.03,TOP-.02,-.1],...path.map((p,i)=>{const q=[p[0],p[1],p[2]+lift*[0,0,.25,1,.7,0][i]];nev.chest.localToWorld(v0.set(...q));g.worldToLocal(v0);return v0.toArray()})], Q=[[.75,.65,.12],...nrm.map(n=>{v0.set(...n).transformDirection(nev.chest.matrixWorld);const inv=g.matrixWorld.clone().invert();v0.transformDirection(inv);return v0.toArray()})];
    P.splice(1,0,P[0].map((x,i)=>lerp(x,P[1][i],.42)+[0,.05,.06][i])); Q.splice(1,0,[.42,.25,.87]);                         // it twists to face us right after the ring
    const c=new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p)),false,'centripetal'), cn=new T.CatmullRomCurve3(Q.map(p=>new T.Vector3(...p)),false,'uniform'), pos=rib.attributes.position, uv=rib.attributes.uv, wv=new T.Vector3(); let len=0, last=null;
    for(let j=0;j<=NB;j++){const u=j/NB,p=c.getPoint(u),tg=c.getTangent(u),n=cn.getPoint(u); wv.crossVectors(tg,n).normalize(); const hw=lerp(.42,.155,ss(u,.02,.26)); if(last)len+=p.distanceTo(last); last=p.clone(); for(let i=0;i<3;i++){const k=j*3+i,s_=(i-1)*hw; pos.setXYZ(k,p.x+wv.x*s_,p.y+wv.y*s_,p.z+wv.z*s_); uv.setXY(k,i/2,len/3)}} pos.needsUpdate=uv.needsUpdate=true; rib.computeVertexNormals()};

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

  K.tag(ball,'STEEL BALL',named+.10,l(2)-.12,{dx:235,dy:150}); K.tag(()=>lever.localToWorld(new T.Vector3(.55,.0,.2)).toArray(),'LEVER',w(4,'lever')-.05,gearT+.30,{dx:-90,dy:-190,color:'#ffd21f'});
  K.tag(arm.children[0],'WEIGHT',w(8,'weight')-.05,swings+.15,{dx:-40,dy:-270,color:'#ffd21f'});
  const sparks=K.burst({p:S,from:()=>[.72,1.22,.85],t0:jams,t1:jams+.05,n:46,color:'#ffe08a',size:.035,speed:2.2,glow:true});
  K.shake=[[lock1,lock1+.35,.07],[brakes+.02,brakes+.5,.05],[gearT,gearT+.3,.05],[lock2,lock2+.35,.08],[jams,jams+.35,.07],[fight,fight+.45,.035]];
  const start={at:[.05,1.42,.2],yaw:27,pitch:8,dist:12.2};
  K.orbit([[0,start],[w(0,'your'),{at:[.10,1.75,.2],yaw:21,pitch:7,dist:10.8}],[lock1+.05,{at:[.18,2.10,.2],yaw:14,pitch:5,dist:9.0}],[l(1)+.10,{at:[.10,1.45,.4],yaw:16,pitch:8,dist:9.6}],[named-.10,{at:[0,-.42,.5],yaw:2,pitch:7,dist:5.6}],[we(1,'hidden'),{at:[-.03,-.48,.5],yaw:-8,pitch:4,dist:5.0}],[use+.05,{at:[0,-.40,.45],yaw:4,pitch:9,dist:5.6}],[w(2,'sits')+.2,{at:[0,-.34,.45],yaw:18,pitch:12,dist:6.2}],[runs+.1,{at:[.05,1.50,.2],yaw:34,pitch:9,dist:11.4}],
    [brakes-.05,{at:[.10,1.66,.1],yaw:26,pitch:7,dist:11.0}],[brakes+.42,{at:[.16,1.74,.1],yaw:22,pitch:7,dist:10.4}],[w(3,'ball')+.22,{at:[0,-.20,.4],yaw:8,pitch:8,dist:6.6}],[we(3,'going'),{at:[.02,-.58,.5],yaw:-6,pitch:7,dist:5.0}],[lifts,{at:[-.10,-.52,.5],yaw:-14,pitch:2,dist:4.7}],[gearT+.1,{at:[-.05,-.25,.55],yaw:-5,pitch:0,dist:4.4}],[we(5,'move'),{at:[.15,1.70,.25],yaw:19,pitch:5,dist:10.2}],
    [lock2-.15,{at:[.15,1.85,.1],yaw:29,pitch:8,dist:10.4}],[le(6)+.10,{at:[.28,2.55,.2],yaw:22,pitch:7,dist:7.2}],[second+.45,{at:[0,.52,.6],yaw:12,pitch:4,dist:6.8}],[pull+.05,{at:[.15,1.65,.4],yaw:17,pitch:6,dist:10.0}],[fast+.35,{at:[.25,1.85,.4],yaw:12,pitch:5,dist:9.4}],[swings,{at:[.08,.58,.7],yaw:-9,pitch:2,dist:5.4}],[jams+.15,{at:[.26,.78,.7],yaw:-15,pitch:-2,dist:4.7}],[le(8)+.20,{at:[.20,.90,.6],yaw:-6,pitch:1,dist:6.0}],[fight+.10,{at:[.22,2.05,.3],yaw:14,pitch:5,dist:9.0}],
    [backIn+.1,{at:[.15,1.85,.3],yaw:21,pitch:6,dist:9.8}],[D-.60,{at:[.08,1.50,.2],yaw:32,pitch:9,dist:12.0}],[D,start]]);

  return {frame(t){
    const q=driven(t); land.offset.x=q*2; near.offset.x=q*5;
    // the belt and the reel
    const lock=on(t,lock1,named-.35,.05)+on(t,gearT,free+.05,.05)+on(t,lock2,second,.05)+on(t,jams,backIn-.02,.05), e=pulled(t)+(.010+.030*on(t,fight-.05,fight+.50,.1))*Math.sin(t*52)*lock; reel.rotation.z=-pulled(t)/R; web.offset.y=-e; 
    // Nev leans (at the hips), the belt goes with him
    const lean=key(t,[[0,-.05],[.22,-.05],[lock1-.02,.50],[named-.5,.40],[use-.10,.30],[use+.35,-.02],[w(2,'cup'),.34],[w(2,'belt'),-.05],[runs+.12,.38],[l(3),.0],[brakes,.0],[brakes+.24,.34],[gearT,.52],[free+.05,.42],[lock2-.26,-.04],[lock2-.01,.52],[second,.40],[second+.4,-.05],[pull,-.08],[fast,-.02],[fast+.22,.58],[jams,.66],[backIn-.04,.58],[backIn+.34,.0],[slowly,.0],[D-.62,.34],[D,-.05]])
      -.16*ring(t,lock1,3.2,6)-.12*ring(t,gearT,3,6)-.16*ring(t,lock2,3.2,6)-.10*ring(t,jams,3,6)+.030*Math.sin(t*46)*on(t,fight-.05,fight+.55,.1);
    const reach=ss(t,.15,.75)*(1-ss(t,lock1,lock1+.16))+ss(t,lock2-.42,lock2-.14)*(1-ss(t,lock2,lock2+.16)), thrown=on(t,brakes+.02,gearT+.25,.14), yank=on(t,pull-.10,backIn+.05,.18), calm=on(t,use+.1,brakes-.1,.3)+on(t,backIn+.1,D-.1,.3), mix=(p,q,k)=>p.map((x,i)=>lerp(x,q[i],k)), face=(K.camAt(t)[3]||0)*Math.PI/180-YAW;
    let L=[-1.04,1.05,.35], Rr=[1.04,1.05,.35]; L=mix(L,[-.55,1.95,1.45],cl(reach)); Rr=mix(Rr,[.55,1.95,1.45],cl(reach)); L=mix(L,[-1.05,2.35,1.05],thrown); Rr=mix(Rr,[1.05,2.35,1.05],thrown); L=mix(L,[-.35,1.42,1.16+.22*on(t,fast+.05,backIn,.15)],yank); Rr=mix(Rr,[.42,1.72,1.10+.22*on(t,fast+.05,backIn,.15)],yank);
    const look=key(t,[[0,[.25,.10,0]],[lock1-.05,[.10,.02,0]],[lock1+.10,[.0,.42,0]],[l(1)+.15,[.35,.55,0]],[named+.3,[.35,.55,0]],[use+.3,[.45,.05,.10]],[runs,[.55,-.02,-.12]],[l(3),[.45,.02,.08]],[brakes+.12,[.0,.35,0]],[gearT+.2,[.15,.15,0]],[we(5,'move')-.1,[.60,.0,.12]],[l(6)+.1,[.45,.0,0]],[lock2-.1,[.10,.05,0]],[lock2+.12,[.0,.40,0]],[le(6)-.15,[.70,-.05,.20]],[second,[.70,-.05,.20]],[pull,[.45,.05,0]],[fast,[.2,.15,0]],[fast+.2,[.0,-.10,0]],[jams+.05,[.0,.35,0]],[fight,[.15,.25,0]],[backIn-.05,[.2,.25,0]],[backIn+.35,[.60,-.02,.14]],[slowly+.3,[.35,.28,0]],[D-.6,[.45,.05,.10]],[D,[.25,.10,0]]]);
    nev.pose(t,{x:NX,y:NY,z:NZ,yaw:YAW,sq:-.05*cl(reach)+.10*ring(t,lock1,3.2,7)+.10*ring(t,lock2,3.2,7)+.08*ring(t,brakes+.24,3,7),head:[cl(face,-.9,.9)*look[0],look[1],look[2]],L,R:Rr,legs:[1.45+.10*Math.sin(t*3.0)+.12*thrown,1.45-.10*Math.sin(t*3.0)+.12*thrown],wide:cl(on(t,lock1-.02,lock1+.7,.08)+thrown+on(t,lock2-.02,le(6)+.3,.08)+on(t,fast+.05,fast+.7,.1)),shut:cl(.95*on(t,fight-.1,fight+.55,.1)+.9*on(t,we(5,'move')-.05,we(5,'move')+.35,.12))});
    nev.chest.rotation.x=lean; nev.chest.position.set(0,HIP-HIP*Math.cos(lean),-HIP*Math.sin(lean)); ribM.material.map.offset.y=-e*.33; wrap(.10+.42*yank*on(t,fast-.05,backIn+.1,.2)+.18*yank);

    // the weight flies out when the reel spins fast, and springs back when the belt goes in
    const out=key(t,[[0,0],[lock2-.13,0],[lock2-.01,1],[second,1],[second+.2,0],[swings-.15,0],[jams-.02,1],[backIn-.02,1],[backIn+.12,0],[D,0]]); arm.rotation.z=OUT*out; yellow2.emissiveIntensity=.55*on(t,w(8,'weight')-.1,jams+.3)*(.6+.4*Math.sin(t*16))+.2*out;
    // the ball rolls up its cup when the car stops, and the lever simply rests on it
    const phi=RAD*(key(t,[[0,0],[ball0-.05,0],[lock1-.01,56],[named-.35,56],[named-.02,0],[brakes,0],[brakes+.30,17],[climbs,30],[we(4,'cup'),43],[lifts+.12,49],[gearT-.01,56],[free+.02,56],[free+.42,0],[D,0]])-14*ring(t,named-.04,1.6,3)-12*ring(t,free+.40,1.6,4)+2.5*Math.sin(t*5.1)*on(t,named+.9,brakes,.3));
    const bx=C0[0]+roll*Math.sin(phi), by=C0[1]+roll*(1-Math.cos(phi)); ball.position.set(bx,by,zz); ball.rotation.z=-phi*(roll+r)/r; lever.rotation.z=tilt([bx-piv[0],by-piv[1]]); yellow.emissiveIntensity=.5*on(t,lifts,gearT+.5)*(.6+.4*Math.sin(t*16));
    // the car leans forward when it brakes
    const nod=on(t,brakes,free+.3,.35); g.rotation.z=-.05*nod+.02*ring(t,lock1,3,5)-.03*ring(t,brakes+.05,2.4,3); g.position.x=.06*nod;
    shell.open(1);
  }}};
