// NEV in real 3D: the channel's character (engine/img/nev_ref.jpg). Big teal head, two black dot eyes, no mouth, nose or hair, yellow hoodie, mitten hands, white shoes.
// He never speaks and is never the narrator. He has the problem, reacts, and is relieved when it is fixed.
//   const nev=Nev(K,group,{scale:.7});                    he stands on y = 0 and looks towards the camera (+z). His head has radius 1 before scaling, he is 4.2 tall
//   in frame(t): nev.pose(t,{x,y,z,yaw,lean,tip,sq,head:[yaw,pitch,roll],L:[x,y,z],R:[x,y,z],wide,shut})       everything is optional
//     yaw turns him, lean tilts him sideways, tip tilts him forwards (+) or back (-), all in radians.  sq: + squashed, - stretched.  L / R: where the hands are, in his own units (rest: [-1.04,1.09,.12], [1.04,1.09,.12])
//     far: how far his arms may stretch (1.75, in his own units; 2.1 lets him reach something over his head)
//     legs:[left,right] swings them forwards, 0 = standing, 1.45 = straight out (sitting: put him at y = seat height - .88 * scale).  wide 0..1 eyes wide open.  shut 0..1 eyes closed.  He breathes and blinks by himself (never while his eyes are wide).
//   nev.hands = [left, right] mitten (scale them for a close-up, and back to 1 afterwards)
//   nev.wear(mesh or group, 'head'|'neck')                put something on him: it moves with that part.  nev.top = the height of the top of his head above the head's centre
import {cl} from './kit.js';
export const Nev=(K,parent,{scale=1,teal='#36a595',yellow='#f6c913'}={})=>{
  const {T,hash}=K, M=o=>new T.MeshStandardMaterial(o), skin=M({color:teal,roughness:.72,envMapIntensity:.7}), cloth=M({color:yellow,roughness:.88,envMapIntensity:.6}), cloth2=M({color:'#e9b90b',roughness:.9,envMapIntensity:.6}), white=M({color:'#f4f4f2',roughness:.6}), black=M({color:'#0b0b0e',roughness:.10,envMapIntensity:1.5}), dot=new T.MeshBasicMaterial({color:'#fff'});
  const root=K.group(parent), body=K.group(root), chest=K.group(body); root.scale.setScalar(scale);
  // each leg turns at the hip
  const legs=[-1,1].map(s=>{const hip=K.group(root,s*.36,1.0,0); K.add(hip,K.lathe([[0,-.64],[.24,-.64],[.23,-.40],[.25,.02],[.12,.10],[0,.10]],32),skin);const f=K.group(hip,s*.10,-1.0,.12);f.rotation.y=s*.28;
    const sole=K.add(f,K.ball(1,32),white,0,.10,.10);sole.scale.set(.42,.12,.60);const toe=K.add(f,K.ball(1,32),white,0,.24,.26);toe.scale.set(.37,.25,.42);const heel=K.add(f,K.ball(1,28),white,0,.34,-.14);heel.scale.set(.31,.30,.34);
    for(let i=0;i<3;i++){const l=K.add(f,K.cyl(.045,.34,{axis:'x',seg:16}),white,0,.50-.045*i,.10+.13*i);l.rotation.x=.4} return hip});
  // the hoodie
  K.add(chest,K.lathe([[0,.88],[.62,.88],[.66,.92],[.66,1.03],[.63,1.06],[.70,1.10],[.71,1.25],[.66,1.60],[.56,1.98],[.42,2.14],[0,2.16]],56),cloth); K.add(chest,new T.TorusGeometry(.645,.055,14,56),cloth2,0,.95,0,Math.PI/2);
  const pk=K.add(chest,K.ext(K.shape([[-.27,.28],[.27,.28],[.34,.10],[.50,-.10],[.50,-.26],[-.50,-.26],[-.50,-.10],[-.34,.10]]),.09,.04),cloth2,0,1.33,.655,-.13);
  // the hood lies round his neck: a thick ring, lower at the front
  const hood=K.add(chest,new T.TorusGeometry(.56,.21,20,64),cloth,0,2.24,-.02,Math.PI/2-.10); hood.scale.set(1.08,1,.95); { const back_=K.add(chest,K.ball(.5,32),cloth,0,2.02,-.46); back_.scale.set(1.15,.62,.55) }
  for(const s of [-1,1]) K.add(chest,K.cyl(.022,.42,{seg:10}),white,s*.13,1.93,.60,-.16,0,s*.05);
  // head
  const neck=K.group(chest,0,2.42,0), head=K.group(neck,0,.80,0), ball=K.add(head,K.ball(1,64),skin); ball.scale.set(1,.955,1);
  const eyes=[-1,1].map(s=>{const e=K.group(head,s*.505,-.05,.832);e.rotation.y=s*.50;const b=K.add(e,K.ball(1,28),black);b.scale.set(.135,.155,.075);b.castShadow=false;const h=K.add(e,K.ball(.030,12),dot,-.035,.065,.066);h.castShadow=false;return e});
  // arms: a sleeve that bends, a cuff, a mitten
  const arms=[-1,1].map(s=>{const p=[[s*.50,1.96,0],[s*.78,1.66,.02],[s*.98,1.30,.10]], sl=K.add(chest,K.pipe(p,.205,{n:22,sides:22}),cloth), sh=K.add(chest,K.ball(.215,24),cloth,s*.48,1.95,0), hand=K.group(chest); K.add(hand,new T.TorusGeometry(.165,.065,12,32),cloth2,0,.17,0,Math.PI/2); const palm=K.add(hand,K.ball(1,28),skin,0,-.05,0); palm.scale.set(.20,.24,.17); const thumb=K.add(hand,K.ball(1,20),skin,-s*.15,-.03,.08); thumb.scale.set(.075,.13,.08); thumb.rotation.z=s*.35; return {s,sl,sh,hand}});
  const A=new T.Vector3(), B=new T.Vector3(), C=new T.Vector3(), Y=new T.Vector3(0,-1,0), rest={L:[-1.04,1.09,.12],R:[1.04,1.09,.12]};
  const reach=(a,h,max=1.75)=>{A.set(a.s*.50,1.95,0);B.set(...h);const d=C.copy(B).sub(A),len=d.length();if(len>max){d.multiplyScalar(max/len);B.copy(A).add(d)}
    const mx=(A.x+B.x)/2+a.s*Math.max(0,.55-.28*len), my=(A.y+B.y)/2-Math.max(0,.42-.22*len), mz=(A.z+B.z)/2-.04, dir=new T.Vector3(B.x-mx,B.y-my,B.z-mz).normalize(), e=B.clone().addScaledVector(dir,-.20);
    a.sl.geometry.bend([[A.x,A.y,A.z],[mx,my,mz],[e.x,e.y,e.z]]); a.hand.position.copy(B); a.hand.quaternion.setFromUnitVectors(Y,dir)};
  const nev={root,head,chest,hands:arms.map(a=>a.hand),top:.955,wear(o,part='head'){(part==='head'?head:chest).add(o);return o},
    pose(t,{x=0,y=0,z=0,yaw=0,lean=0,tip=0,sq=0,head:h=[0,0,0],L=rest.L,R=rest.R,legs:lg=[0,0],wide=0,shut=0,show=true,far=1.75}={}){root.visible=show;if(!show)return;const b=.012*Math.sin(t*2.7), q=sq+b; root.position.set(x,y,z); root.rotation.set(tip,yaw,lean,'YXZ'); body.scale.set(1+.55*q,1-q,1+.55*q); legs.forEach((l,i)=>l.rotation.x=-lg[i]);
      neck.rotation.set(h[1]||0,h[0]||0,(h[2]||0)+.02*Math.sin(t*1.9),'YXZ'); head.scale.setScalar(1); const k=Math.floor(t/2.9), bl=(t-k*2.9-.5-1.9*hash(k+3))/.075, blink=bl>-1&&bl<1?1-Math.abs(bl):0, lid=Math.max(blink*(1-cl(wide*1.5)),shut), o=(1+.34*wide)*(1-lid*.92); eyes.forEach(e=>e.scale.set(1+.22*wide+.10*lid,o,1)); reach(arms[0],L,far); reach(arms[1],R,far)}};
  return nev};
// the 1590s in one piece of clothing: a white pleated collar.  nev.wear(ruff(K),'neck')
export const ruff=(K,{r0=.50,r1=1.12,waves=20,amp=.085}={})=>{const {T}=K,g=new T.PlaneGeometry(1,1,320,5),p=g.attributes.position,u=g.attributes.uv; for(let i=0;i<p.count;i++){const a=u.getX(i)*2*Math.PI,v=u.getY(i),r=r0+(r1-r0)*v; p.setXYZ(i,Math.cos(a)*r,amp*(.35+v)*Math.sin(a*waves)-.10*v,Math.sin(a)*r)} g.computeVertexNormals(); const m=new T.Mesh(g,new T.MeshStandardMaterial({color:'#ffffff',roughness:.75,side:T.DoubleSide}));m.castShadow=m.receiveShadow=true;m.position.y=2.42;return m};
// a gold crown, 1 = fits Nev's head.  nev.wear(crown(K),'head') and put it at y = nev.top
export const crown=(K)=>{const {T}=K,c=new T.Group(),M=o=>new T.MeshStandardMaterial(o),gold=M({color:'#ffc53a',metalness:.9,roughness:.22,envMapIntensity:1.8}),gem=['#ff3d5a','#2f8bff'].map(x=>M({color:x,roughness:.15,envMapIntensity:1.6})); K.add(c,K.lathe([[.50,-.10],[.60,-.10],[.67,.22],[.57,.22],[.50,-.10]]),gold);
  for(let i=0;i<8;i++){const a=i/8*2*Math.PI,x=Math.cos(a),z=Math.sin(a);K.add(c,K.cyl(.18,.52,{r2:.018,seg:20}),gold,x*.62,.45,z*.62,z*.16,0,-x*.16);K.add(c,K.ball(.10,18),gem[i%2],x*.685,.76,z*.685);K.add(c,K.ball(.07,14),gem[(i+1)%2],x*.655,.06,z*.655)} return c};
