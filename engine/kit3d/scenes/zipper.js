// WORKED EXAMPLE.  A jeans zipper: the pull tab lifts or drops a hidden pin that locks the slider.
// Sizes: the slider is about 1.3 wide. x = right, y = up, z = towards the camera. The cut goes through the middle (x = 0); the right half is taken away.
import {cl,ss,on,lerp,back,ring,key} from '../kit.js';
export default K=>{
  const {T,S,mat,w,l}=K; K.sky('#2b5a97'); K.wall(mat.plastic('#2b5a97',.9),-3.2,40,40).receiveShadow=false;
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

  // ---- arrows and a flash
  const aL=K.arrow(g), aR=K.arrow(g), aD=K.arrow(S,'#ff4b3a');
  const T0=w(1,'tab'), out1=l(2)-.10, sit=w(3,'sit'), spread=w(3,'spread'), down=w(3,'down'), up2=l(4)-.12, flat=w(4,'flat'), drop=w(5,'drops'), budge=w(5,"can't"), pull=w(6,'pull'), sit2=w(6,'sit'), jump=w(6,'jump'), lift=w(7,'lift'), pops=w(7,'pops'), slides=w(7,'slides'), go=l(8), D=K.DUR;
  K.tag(()=>{const v=new T.Vector3(0,-.24,.12);return pin.localToWorld(v).toArray()},'PIN',drop+.15,budge-.05,{dx:-250,dy:190,color:'#ff6a5e'});
  K.shake=[[drop+.08,drop+.35,.04],[jump+.46,jump+.8,.06]];
  K.orbit([[0,{at:[0,1.0,.2],yaw:4,pitch:2,dist:5.8}],[1.2,{at:[0,.25,.2],yaw:-12,pitch:7,dist:6.8}],[T0-.65,{at:[0,-.75,.3],yaw:4,pitch:9,dist:6.8}],[T0+.10,{at:[0,.40,.98],yaw:28,pitch:30,dist:6.7}],[T0+.62,{at:[0,.42,.98],yaw:31,pitch:28,dist:6.5}],[out1+.45,{at:[0,.72,.42],yaw:68,pitch:7,dist:4.9}],[l(3)-.25,{at:[0,.85,.42],yaw:64,pitch:4,dist:5.0}],
    [sit+.15,{at:[0,.40,.1],yaw:14,pitch:3,dist:8.4}],[down+.45,{at:[0,-.55,.1],yaw:-8,pitch:6,dist:8.0}],[flat-.42,{at:[0,.22,.92],yaw:28,pitch:26,dist:6.8}],[flat+.10,{at:[0,.0,.45],yaw:32,pitch:12,dist:6.4}],[w(5,'pin'),{at:[0,.50,.32],yaw:69,pitch:6,dist:5.0}],[budge+.5,{at:[0,.48,.30],yaw:63,pitch:3,dist:4.7}],
    [pull+.1,{at:[0,-.15,.2],yaw:18,pitch:0,dist:7.6}],[jump+.35,{at:[0,.15,.1],yaw:-14,pitch:-4,dist:8.4}],[lift+.15,{at:[0,.40,.36],yaw:58,pitch:8,dist:5.4}],[pops+.35,{at:[0,.50,.32],yaw:68,pitch:6,dist:4.8}],[slides+.45,{at:[0,1.0,.3],yaw:40,pitch:6,dist:5.6}],[D,{at:[0,1.0,.2],yaw:4,pitch:2,dist:5.8}]]);

  return {frame(t){
    // where the slider is
    const fall=lerp(1.25,-1.05,(ss(t,0,.75)*.34+ss(t,.9,1.5)*.30+ss(t,1.7,2.5)*.36));
    ys=t<T0-.6?fall:key(t,[[T0-.6,-1.05],[T0-.05,.70],[out1+.45,.70],[w(2,'nothing')+.2,1.10],[w(2,'slider'),.35],[l(3)-.1,.80],[spread+.1,.70],[down-.05,.45],[down+.40,-1.25],[up2,-1.25],[up2+.45,.54],[slides-.02,.54],[slides+.42,1.25],[D,1.25]]);
    ys-=.030*(Math.abs(Math.sin((t-budge)*9))**3)*on(t,budge-.35,budge+.75,.1);      // three tugs that go nowhere
    // how far the tab sticks out, and the pin: up while the tab is out, down in the teeth when it is flat
    const a=key(t,[[0,1],[flat-.38,1],[flat+.02,0],[l(5)+.02,0],[w(5,'pin')+.02,.9],[drop-.02,.9],[drop+.13,0],[lift+.02,0],[w(7,'tab')+.15,.52],[pops-.03,.52],[pops+.13,1],[D,1]])+.05*Math.sin(t*13)*on(t,.1,T0-.4)+.03*ring(t,T0,5,4);
    const th=a*1.64; tab.rotation.x=-th; const lift3=Math.hypot(.27*Math.sin(th),.09*Math.cos(th))-.09; pin.position.z=lift3; spring.scale.y=1-lift3/.26; spring.position.z=.81+lift3/2;      // the cam is an oval: turning it lifts the pin
    tab.children.forEach(m=>{if(m.material)m.material.emissiveIntensity=.5*on(t,T0-.1,T0+1.0)*(.6+.4*Math.sin(t*14))});            // the tab glows when it is named
    // the wearer sits, spreads the teeth, jumps
    const sq=on(t,sit-.05,down+.5,.3)+on(t,sit2-.02,sit2+.40,.14), hop=t>jump&&t<jump+.46?Math.sin((t-jump)/.46*Math.PI):0, land=ring(t,jump+.46,4,9); wide=1+.8*on(t,sit,down+.6,.3);
    g.scale.set(1+.09*sq-.03*hop+.05*land,1-.08*sq+.05*hop-.06*land,1); g.position.set(.03*Math.sin(t*40)*on(t,pull,pull+.35,.08),1.0*hop,0); sl.position.y=ys;
    // open the cut only while we look from the side
    cut.open(on(t,out1,l(3)+.05,.5)+on(t,l(5)-.28,pull-.05,.42)+on(t,lift-.25,slides+.35,.42));
    const pu=on(t,spread-.25,down+.35,.2); aL.set([-.72-.08*Math.sin(t*16),ys+.15,.75],[-1,0,0],pu*.62); aR.set([.72+.08*Math.sin(t*16),ys+.15,.75],[1,0,0],pu*.62);
    aD.set([.66,ys-.30-.10*Math.sin(t*20),.9],[0,-1,0],on(t,pull-.05,pull+.42,.1)*.95);
  }}};
