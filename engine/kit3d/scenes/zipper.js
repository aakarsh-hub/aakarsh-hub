// WORKED EXAMPLE.  A jeans zipper: the pull tab lifts or drops a hidden pin that locks the slider.
// Nev sits on the tab like on a swing and rides the zipper down; his own swing presses the tab flat; then he pulls, sits and jumps, and nothing moves.
// Sizes: the slider is about 1.3 wide. x = right, y = up, z = towards the camera. The cut goes through the middle (x = 0); the right half is taken away.
import {cl,ss,on,lerp,back,ring,key} from '../kit.js';
import {Nev} from '../nev.js';
export default K=>{
  const {T,S,mat,w,we,l,le}=K; K.sky('#2b5a97'); K.wall(mat.plastic('#2b5a97',.9),-3.2,40,40).receiveShadow=false;
  const g=K.group(), cut=K.cutter(g,{normal:[1,0,0],at:0,wipe:[0,-1,0],span:[-3,2.6]});

  // ---- the two sides of the fly. sep(y) = how far each side has moved from the middle at height y, when the slider is at height ys
  let ys=1.25, wide=1; const sep=y=>{const u=y-ys;return .30*ss(u,-.42,.50)+(u>.5?.95*wide*(1-Math.exp(-(u-.5)/1.3)):0)};
  const denim=K.tex(1024,2048,(c,W,H)=>{c.fillStyle='#2f62a3';c.fillRect(0,0,W,H);for(let i=-H;i<W;i+=9){c.strokeStyle='rgba(255,255,255,.13)';c.lineWidth=2.6;c.beginPath();c.moveTo(i,H);c.lineTo(i+H,0);c.stroke();c.strokeStyle='rgba(0,8,40,.22)';c.beginPath();c.moveTo(i+4.5,H);c.lineTo(i+4.5+H,0);c.stroke()}
    for(let i=0;i<9000;i++){c.fillStyle=`rgba(${K.rnd()>.5?'255,255,255':'0,0,40'},${K.rnd()*.12})`;c.fillRect(K.rnd()*W,K.rnd()*H,3,3)} c.strokeStyle='#ff9d2e';c.lineWidth=9;c.setLineDash([34,16]);for(const x of [46,92]){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke()}});
  const strip=(nx,ny,x0,x1,z,m)=>[-1,1].map(s=>{const q=K.add(g,new T.PlaneGeometry(1,1,nx,ny),m.clone());q.material.side=T.DoubleSide;const p=q.geometry.attributes.position,uv=q.geometry.attributes.uv;
    K.on(()=>{for(let i=0;i<p.count;i++){const u=uv.getX(i),v=uv.getY(i),y=lerp(-5.5,5.5,v),o=sep(y);p.setXYZ(i,s*(o+lerp(x0,x1,s>0?u:1-u)),y,z+.34*(o-.0)*(1-(s>0?u:1-u))*(z<-.05?0:1)-.05*(s>0?u:1-u))}p.needsUpdate=true;q.geometry.computeVertexNormals()});if(s<0)uv.array.forEach((_,i)=>i%2===0&&(uv.array[i]=uv.array[i]));return q});
  const tape=strip(4,90,.0,2.4,0,mat.cloth('#17233f',[1,8])), jean=strip(10,90,.50,5.2,.05,new T.MeshStandardMaterial({map:denim,roughness:.95}));
  jean[0].geometry.attributes.uv.array.forEach((v,i,a)=>{if(i%2===0)a[i]=v});                 // left side keeps its stitching next to the zip (see the texture flip below)
  { const t2=denim.clone(); t2.wrapS=T.RepeatWrapping; t2.repeat.x=-1; t2.offset.x=1; jean[0].material.map=t2 }
  cut.clip(jean[1]); cut.clip(tape[1]);
  // what is behind: cartoon boxers
  K.add(g,new T.PlaneGeometry(9,11),new T.MeshStandardMaterial({roughness:.9,map:K.tex(512,512,(c,W,H)=>{c.fillStyle='#fff4f0';c.fillRect(0,0,W,H);const heart=(x,y,r)=>{c.fillStyle='#ff4d6a';c.beginPath();c.moveTo(x,y+r*.9);c.bezierCurveTo(x-r*1.6,y-r*.2,x-r*.7,y-r*1.2,x,y-r*.35);c.bezierCurveTo(x+r*.7,y-r*1.2,x+r*1.6,y-r*.2,x,y+r*.9);c.fill()};heart(128,128,58);heart(384,384,58)},{repeat:[9,11]})}),0,0,-.62).castShadow=false;

  // ---- teeth: gold blocks, left and right in turn. They follow the edge of their side
  const P=.40, tooth=K.box(.36,.125,.30,.035), gold=mat.metal('#f2b63c',.28);
  const teeth=K.swarm(g,56,tooth,gold,(i,t,o)=>{const s=i%2?1:-1,y=-5.4+i*P/2,q=sep(y);o.s=1;o.x=s*(q+.085);o.y=y;o.rz=-s*Math.atan((sep(y+.05)-sep(y-.05))/.1)*.55;o.z=.34*q*.6}); cut.add(teeth,{cap:'#ffe08a'});

  // ---- the slider: two plates, two side walls, a wedge that splits the teeth, and a bridge that carries the tab
  const sl=K.group(g), chrome=new T.MeshStandardMaterial({color:'#b7c2cd',metalness:.55,roughness:.27,envMapIntensity:1.5}), curve=p=>K.shape(new T.CatmullRomCurve3(p.map(([x,y])=>new T.Vector3(x,y,0)),true,'catmullrom',.35).getPoints(90).map(v=>[v.x,v.y]));
  const plate=curve([[-.36,-.60],[.36,-.60],[.44,-.15],[.68,.30],[.62,.56],[.30,.60],[0,.50],[-.30,.60],[-.62,.56],[-.68,.30],[-.44,-.15]]), solid=(m,c='#eef3f7')=>cut.add(m,{cap:c});
  solid(K.add(sl,K.hole(plate.clone(),K.rrect(-.09,-.36,.09,-.12,.03))&&K.ext(K.hole(plate.clone(),K.rrect(-.09,-.36,.09,-.12,.03)),.13,.035),chrome,0,0,.33)); solid(K.add(sl,K.ext(plate,.13,.035),chrome,0,0,-.33));
  for(const s of [-1,1]) solid(K.add(sl,K.ext(K.shape([[.30,-.56],[.38,-.56],[.46,-.14],[.68,.32],[.62,.50],[.52,.50],[.56,.34],[.34,-.10]].map(([x,y])=>[s*x,y])),.56,.01),chrome));
  solid(K.add(sl,K.ext(K.shape([[0,-.02],[.16,.30],[.10,.50],[-.10,.50],[-.16,.30]]),.60,.02),chrome));
  // the bridge, drawn in (y,z) as an upside-down U, then turned so it stands on the front plate
  const u=new T.Shape(); u.moveTo(-.54,.34);u.lineTo(-.54,.84);u.quadraticCurveTo(-.54,1.06,-.32,1.06);u.lineTo(.26,1.06);u.quadraticCurveTo(.48,1.06,.48,.84);u.lineTo(.48,.34);u.lineTo(.36,.34);u.lineTo(.36,.83);u.quadraticCurveTo(.36,.95,.24,.95);u.lineTo(-.30,.95);u.quadraticCurveTo(-.42,.95,-.42,.83);u.lineTo(-.42,.34);u.closePath();
  const bridge=K.ext(u,.26); bridge.applyMatrix4(new T.Matrix4().makeBasis(new T.Vector3(0,1,0),new T.Vector3(0,0,1),new T.Vector3(1,0,0))); solid(K.add(sl,bridge,chrome));
  // the hidden pin: an arm under the bridge, and a claw that goes through the front plate into the teeth. A spring pushes it down
  const red=mat.plastic('#ff3b2f',.35), pin=K.group(sl); cut.add(K.add(pin,K.box(.13,.60,.08,.03),red,0,.0,.635),{cap:'#ff6a5e'}); cut.add(K.add(pin,K.box(.13,.07,.66,.02),red,0,-.24,.335),{cap:'#ff6a5e'});
  const spring=K.add(sl,K.spring(.26,.06,4.5,.016),mat.steel(),0,-.10,.81); spring.rotation.x=Math.PI/2;
  // the tab: a fork that straddles the bridge and turns on a crossbar. a = 0 lies flat, 1 sticks straight out. The oval on the crossbar (the cam) lifts the pin
  const tab=K.group(sl,0,.17,.50), yellow=new T.MeshStandardMaterial({color:'#ffd21f',metalness:.25,roughness:.3,emissive:'#ffb000',emissiveIntensity:0});
  cut.add(K.add(tab,K.ext(K.hole(K.rrect(-.29,-1.82,.29,.13,.17),K.rrect(-.155,-.76,.155,-.09,.05),K.rrect(-.13,-1.62,.13,-1.10,.10)),.10,.03),yellow),{cap:'#ffe68a'});
  const cam=K.cyl(.09,.26,{axis:'x'}); cam.scale(1,3,1); cut.add(K.add(tab,cam,yellow,0,.0,0),{cap:'#ffb000'});

  // ---- Nev, and the three places he can be when the slider is at height y and the tab is turned by th: on the tab, hanging from its end, on top of the slider
  const N=.30, nev=Nev(K,g,{scale:N}), onTab=(y,th,s=1.50)=>[y+.17-s*Math.cos(th)+.05*Math.sin(th)-.88*N,.50+s*Math.sin(th)+.05*Math.cos(th)], hangs=(y,th)=>[y+.17-1.74*Math.cos(th)-3.1*N,.50+1.74*Math.sin(th)+1.15*N], onTop=y=>[y+.62-.88*N,.04];

  // ---- arrows and a flash
  const aL=K.arrow(g), aR=K.arrow(g);
  const blame=l(1), T0=w(2,'tab'), out1=l(3)-.10, sit=w(4,'sit'), spread=w(4,'spread'), down=w(4,'down'), up2=l(5)-.12, flat=w(5,'flat'), pinT=w(6,'pin'), drop=w(6,'drops'), budge=w(7,"can't"), pull=w(7,'pull'), sit2=w(7,'sit'), jump=w(7,'jump'), lift=w(8,'lift'), pops=w(8,'pops'), slides=w(8,'slides'), D=K.DUR;
  K.tag(()=>{const v=new T.Vector3(0,-.24,.12);return pin.localToWorld(v).toArray()},'PIN',drop+.15,budge-.05,{dx:-250,dy:190,color:'#ff6a5e'});
  K.tag(()=>sl.localToWorld(new T.Vector3(0,.42,-.20)).toArray(),'SLIDER',w(3,'holds')-.05,l(4)-.18,{dx:-60,dy:-210});
  K.shake=[[drop+.08,drop+.35,.04],[jump+.46,jump+.8,.06]];
  const start={at:[0,1.12,.85],yaw:-30,pitch:12,dist:7.8};
  K.orbit([[0,start],[1.2,{at:[0,.42,.85],yaw:-10,pitch:10,dist:7.9}],[l(1)-.05,{at:[0,-.32,.8],yaw:12,pitch:10,dist:8.1}],[blame+.55,{at:[0,1.42,.8],yaw:22,pitch:9,dist:7.6}],[we(1,'jeans')+.35,{at:[0,.12,.8],yaw:-8,pitch:10,dist:8.2}],[T0-1.0,{at:[0,-.45,.8],yaw:4,pitch:12,dist:7.7}],[T0+.10,{at:[0,.55,1.05],yaw:32,pitch:30,dist:7.2}],[T0+.62,{at:[0,.58,1.05],yaw:35,pitch:27,dist:6.9}],[w(2,'nobody')+.1,{at:[0,.95,1.25],yaw:14,pitch:13,dist:6.4}],[w(2,'you'),{at:[0,1.0,1.25],yaw:8,pitch:10,dist:6.2}],[out1+.45,{at:[0,.72,.42],yaw:68,pitch:7,dist:4.9}],[l(4)-.25,{at:[0,.85,.42],yaw:64,pitch:4,dist:5.0}],
    [sit+.15,{at:[0,.62,.9],yaw:18,pitch:6,dist:8.6}],[down+.45,{at:[0,-.42,.9],yaw:-10,pitch:9,dist:8.4}],[flat-.42,{at:[0,.30,1.0],yaw:28,pitch:18,dist:7.6}],[flat+.10,{at:[0,-.20,.6],yaw:36,pitch:9,dist:7.2}],[pinT,{at:[0,.50,.32],yaw:69,pitch:6,dist:5.0}],[budge-.02,{at:[0,.48,.30],yaw:64,pitch:3,dist:4.8}],[w(7,'budge')+.18,{at:[0,-.50,.5],yaw:20,pitch:2,dist:7.8}],
    [pull+.2,{at:[0,-.45,.5],yaw:12,pitch:1,dist:7.6}],[sit2+.10,{at:[0,.95,.3],yaw:-6,pitch:3,dist:8.0}],[jump+.25,{at:[0,1.35,.3],yaw:-14,pitch:0,dist:9.0}],[lift+.15,{at:[0,.86,.40],yaw:50,pitch:9,dist:6.4}],[pops+.35,{at:[0,.86,.36],yaw:66,pitch:7,dist:5.9}],[slides+.45,{at:[0,1.45,.4],yaw:28,pitch:6,dist:7.4}],[l(9)+.10,{at:[0,1.30,.8],yaw:-8,pitch:8,dist:7.2}],[D,start]]);

  return {frame(t){
    // where the slider is
    const Y=t=>t<l(1)-.05?lerp(1.25,-1.05,ss(t,0,.75)*.34+ss(t,.9,1.5)*.30+ss(t,1.7,l(1)-.12)*.36):key(t,[[l(1)-.05,-1.05],[blame+.40,1.20],[w(1,'jeans')+.10,1.20],[we(1,'jeans')+.10,.35],[we(1,'jeans')+.45,-1.05],[T0-.80,-1.05],[T0-.15,.70],[out1+.45,.70],[w(3,'nothing')+.2,1.10],[w(3,'slider'),.35],[l(4)-.1,.80],[spread+.1,.70],[down-.05,.45],[down+.40,-1.25],[up2,-1.25],[up2+.45,.54],[slides-.02,.54],[slides+.42,1.25],[D,1.25]]);
    const tug=(Math.abs(Math.sin((t-budge)*9))**3)*on(t,budge-.35,pull+.42,.1); ys=Y(t)-.030*tug;       // he tugs, and it goes nowhere
    // how far the tab sticks out, and the pin: up while the tab is out, down in the teeth when it is flat
    const a=key(t,[[0,1],[flat-.38,1],[flat+.02,0],[l(6)+.02,0],[pinT+.02,.9],[drop-.02,.9],[drop+.13,0],[lift+.02,0],[w(8,'tab')+.15,.52],[pops-.03,.52],[pops+.13,1],[D,1]])+.05*Math.sin(t*13)*on(t,.1,T0-.6)+.03*ring(t,T0,5,4);
    const th=a*1.64; tab.rotation.x=-th; const lift3=Math.hypot(.27*Math.sin(th),.09*Math.cos(th))-.09; pin.position.z=lift3; spring.scale.y=1-lift3/.26; spring.position.z=.81+lift3/2;      // the cam is an oval: turning it lifts the pin
    tab.children.forEach(m=>{if(m.material)m.material.emissiveIntensity=.5*on(t,T0-.1,T0+1.0)*(.6+.4*Math.sin(t*14))});            // the tab glows when it is named
    // the wearer sits, spreads the teeth, jumps
    const sq=on(t,sit-.05,down+.5,.3)+on(t,sit2-.02,sit2+.40,.14), hop=t>jump&&t<jump+.46?Math.sin((t-jump)/.46*Math.PI):0, land=ring(t,jump+.46,4,9); wide=1+.8*on(t,sit,down+.6,.3);
    g.scale.set(1+.09*sq+.05*land,1-.08*sq-.06*land,1); g.position.set(.02*Math.sin(t*40)*on(t,pull,pull+.35,.08),-.05*land,0); sl.position.y=ys;
    // Nev
    const v=cl((Y(t-.03)-Y(t+.03))/.06/2.4), up3=cl((Y(t+.03)-Y(t-.03))/.06/3), kB=ss(t,flat-.36,flat+.05), kC=ss(t,sit2-.26,sit2+.04), kA=ss(t,slides+.48,l(9)+.02), mix=(p,q,k)=>p.map((x,i)=>lerp(x,q[i],k)), arc=k=>Math.sin(Math.PI*k);
    const at=mix(mix(mix(onTab(ys,th),hangs(ys,th),kB),onTop(ys),kC),onTab(ys,th),kA), hang=kB*(1-kC), top=kC*(1-kA), seat=(1-kB)+kA, face=(K.camAt(t)[3]||0)*Math.PI/180;
    const look=key(t,[[0,[0,.34,0]],[.5,[0,.42,0]],[l(1)-.1,[0,.30,0]],[blame+.2,[0,-.02,.14]],[w(1,'jeans'),[0,-.05,-.10]],[we(1,'jeans')+.15,[0,.42,0]],[T0-.8,[0,.05,.1]],[T0-.05,[0,.60,0]],[w(2,'and'),[0,.60,0]],[w(2,'nobody'),[0,-.05,.20]],[le(2),[0,-.05,.20]],[l(4),[0,.05,0]],[w(4,'teeth'),[.35,.05,0]],[spread,[-.35,.05,0]],[down,[0,.45,0]],[we(4,'goes')+.1,[0,.05,.22]],[l(5),[0,.05,.1]],[flat-.35,[0,.55,0]],[flat+.10,[0,-.12,0]],[budge,[0,.10,0]],[pull,[0,.20,0]],[sit2,[0,.35,0]],[jump-.05,[0,-.05,0]],[jump+.23,[0,.25,0]],[jump+.6,[0,.0,.1]],[lift+.1,[0,.72,0]],[pops,[0,.72,0]],[slides,[0,.2,0]],[l(9),[0,-.04,-.14]],[w(9,'look'),[0,.0,.1]],[w(9,'down')+.12,[0,.52,0]],[D,[0,.34,0]]]);
    const shrug=on(t,w(2,'nobody')-.05,le(2)+.05,.16), lookTab=on(t,T0-.10,w(2,'and'),.18), whee=Math.max(v,hop), swing=.12*Math.sin(t*3.1);
    let L=mix(mix([-1.04,1.0,.12],[-1.50,1.95,.55],shrug),[-1.35,1.55,.25],lookTab), Rr=mix(mix([1.04,1.0,.12],[1.50,1.95,.55],shrug),[1.35,1.55,.25],lookTab); L=mix(L,[-1.15,3.15,.35],whee*(1-hang)); Rr=mix(Rr,[1.15,3.15,.35],whee*(1-hang)); L=mix(L,[-.97,3.1,-1.15],hang); Rr=mix(Rr,[.97,3.1,-1.15],hang);
    nev.pose(t,{x:0,y:at[0]+.55*arc(kC)+.22*arc(kA)+1.15*hop+.10*v*seat*0,z:at[1]+.85*arc(kC),tip:-.16*v*(1-hang)+.10*Math.sin(t*2.2)*hang+.16*on(t,lift-.1,slides,.25),lean:.05*Math.sin(t*2.3)*hang+.04*Math.sin(t*1.9),sq:-.07*v-.05*hop+.05*up3-.05*hang*(1+.8*tug)+.22*Math.exp(-Math.max(0,t-sit2-.04)*8)*Math.cos((t-sit2-.04)*17)*(t>=sit2+.04?1:0)+.24*Math.exp(-Math.max(0,t-jump-.46)*7)*Math.cos((t-jump-.46)*16)*(t>=jump+.46?1:0)+.14*Math.exp(-Math.max(0,t-l(9)-.02)*8)*Math.cos((t-l(9)-.02)*16)*(t>=l(9)+.02?1:0)+.16*ring(t,we(4,'goes')-.02,3,6),
      head:[cl(face*.6,-.75,.75)+look[0],look[1],look[2]],L,R:Rr,legs:hang>.5?[.35*Math.sin(t*(tug>0||t>budge?21:5)),-.35*Math.sin(t*(tug>0||t>budge?21:5))]:[1.18+swing+.30*v-.5*hop,1.18-swing+.30*v-.5*hop],wide:Math.max(v,on(t,T0-.02,w(2,'and'),.15),on(t,flat-.30,flat+.35,.12),on(t,pops-.02,slides+.1,.1),.7*hop),shut:Math.max(.95*on(t,budge-.1,pull+.38,.1),.95*on(t,jump+.62,lift-.02,.12))});
    // open the cut only while we look from the side
    cut.open(on(t,out1,l(4)+.05,.5)+on(t,l(6)-.28,w(7,'budge')+.10,.42)+on(t,lift-.25,slides+.35,.42));
    const pu=on(t,spread-.25,down+.35,.2); aL.set([-.72-.08*Math.sin(t*16),ys+.15,.75],[-1,0,0],pu*.62); aR.set([.72+.08*Math.sin(t*16),ys+.15,.75],[1,0,0],pu*.62);
  }}};
