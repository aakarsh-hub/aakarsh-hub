// Never Noticed 3D kit: one object, cut open, in one shot that never stops moving. Read README.md first.
import * as T from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {toCreasedNormals} from 'three/addons/utils/BufferGeometryUtils.js';
const W=1080,H=1920,FPS=30, V3=(a)=>a.isVector3?a.clone():new T.Vector3(...a);

// ---------------------------------------------------------------- time and numbers
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,x)=>a+(b-a)*x;
export const ss=(t,a,b)=>{const x=cl((t-a)/(b-a));return x*x*(3-2*x)};                       // 0 to 1 between a and b, soft at both ends
export const on=(t,a,b,f=.25)=>ss(t,a,a+f)*(1-ss(t,b-f,b));                                   // 1 between a and b, 0 outside
export const out3=(t,a,b)=>1-Math.pow(1-cl((t-a)/(b-a)),3);                                   // fast start, soft landing
export const back=(t,a,b)=>{if(t<=a)return 0;const x=cl((t-a)/(b-a))-1;return 1+2.7*x*x*x+1.7*x*x};   // goes a little too far, then settles: snaps, pops, clicks
export const ring=(t,a,hz=9,damp=6)=>t<a?0:Math.sin((t-a)*hz*6.283)*Math.exp(-(t-a)*damp);    // a shiver after a hit at time a
export const key=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const x=ss(t,k[i-1][0],k[i][0]),a=k[i-1][1],b=k[i][1];return Array.isArray(a)?a.map((v,j)=>lerp(v,b[j],x)):lerp(a,b,x)}return k[k.length-1][1]};
let seed=7; const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647}, hash=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};

export async function start(name,dataUrl,ver){
const D=await (await fetch(dataUrl||`data/${name}.json`)).json(), DUR=D.dur;
// ANOTHER NARRATION OVER THE SAME PICTURE (README, "Two languages"): ver = the name of the version.  D stays the picture's own times; C = the words that are heard and shown, VD = the length of this version, C.warp = for every frame of the version the second of the picture
const C=ver?await (await fetch(`data/${ver}.json`)).json():D, VD=C.dur, WP=C.warp, bend=(x,k)=>{const i=Math.min(WP.length-2,Math.floor(x));return WP[i]+(WP[i+1]-WP[i])*(x-i)}, pic=t=>WP?bend(Math.max(0,t*FPS)):t;
const heard=s=>{if(!WP)return s;let a=0,b=WP.length-1;while(b-a>1){const m=(a+b)>>1;if(WP[m]<=s)a=m;else b=m}return (a+cl((s-WP[a])/(WP[b]-WP[a]||1)))/FPS};
await Promise.all([document.fonts.load('800 80px Cap'),document.fonts.load('900 84px Title')]);
const out=document.getElementById('out'), g2=out.getContext('2d');
const R=new T.WebGLRenderer({antialias:true,stencil:true,preserveDrawingBuffer:true}); R.setPixelRatio(+(new URLSearchParams(location.search).get('q')||1)); R.setSize(W,H); R.shadowMap.enabled=true; R.shadowMap.type=T.PCFShadowMap; R.toneMapping=T.NeutralToneMapping; R.toneMappingExposure=.88;   // neutral: a colour comes out as you wrote it
  R.localClippingEnabled=true;
const S=new T.Scene(); S.environment=new T.PMREMGenerator(R).fromScene(new RoomEnvironment(),.03).texture; S.environmentIntensity=.6; S.background=new T.Color('#9fb4c4');
const cam=new T.PerspectiveCamera(32,W/H,.05,120); S.add(cam);
const each=[], planes=[];                                              // run every frame, before the picture is drawn
const K={T,S,cam,R,D,DUR,W,H,rnd,hash,RoundedBoxGeometry,fluid:[],post:{contrast:1.07,saturate:1.14,vignette:.55},center:[520,830],loopFade:.25,tags:[],lang:C.lang||'en'};
K.on=f=>each.push(f);

// ---------------------------------------------------------------- when is a word said?  K.w(3,'block') = the second at which line 3 says "block"
const nrm=s=>s.toLowerCase().replace(/[^a-z0-9']/g,'').replace(/'/g,'');
const find=(li,w)=>{const L=D.lines[li];if(!L)throw new Error(`there is no line ${li}`);const x=L.words.find(q=>nrm(q.w)===nrm(w));if(!x)throw new Error(`line ${li} has no word "${w}": ${L.words.map(q=>q.w).join(' ')}`);return x};
K.w=(li,w)=>find(li,w).s; K.we=(li,w)=>find(li,w).e; K.h=(li,w,e)=>{const x=(D.lines[li].hi||[]).find(q=>q.w.replace(/[,।?.!]/g,'')===w);if(!x)throw new Error(`line ${li} has no Hindi word ${w}`);return e?x.e:x.s}; K.l=li=>D.lines[li].start; K.le=li=>D.lines[li].end;

// ---------------------------------------------------------------- textures and materials
K.tex=(w,h,draw,{repeat,linear}={})=>{const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=linear?T.NoColorSpace:T.SRGBColorSpace;t.anisotropy=8;if(repeat){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...repeat)}return t};
const brushed=K.tex(1024,1024,(c,w,h)=>{c.fillStyle='#808080';c.fillRect(0,0,w,h);for(let i=0;i<5200;i++){const v=110+rnd()*36|0;c.fillStyle=`rgba(${v},${v},${v},.5)`;c.fillRect(rnd()*w-200,rnd()*h,200+rnd()*600,1)}},{linear:true,repeat:[1,1]});
const M=(o)=>new T.MeshStandardMaterial(o);
K.mat={
  metal:(color='#dfe4e8',roughness=.2)=>M({color,metalness:1,roughness,envMapIntensity:1.7}),
  brushed:(color='#d9a04a',roughness=.34)=>M({color,metalness:1,envMapIntensity:1.7,roughness,roughnessMap:brushed,bumpMap:brushed,bumpScale:.35}),
  steel:()=>M({color:'#dfe4e8',metalness:1,roughness:.17,envMapIntensity:1.7}), dark:()=>M({color:'#2a2c30',roughness:.6}), brass:()=>M({color:'#e8b04a',metalness:1,roughness:.24,envMapIntensity:1.7}), copper:()=>M({color:'#f0a35a',metalness:1,roughness:.25,envMapIntensity:1.7}),
  plastic:(color='#ffffff',roughness=.42)=>M({color,roughness}), rubber:(color='#26282c')=>M({color,roughness:.85}), flat:color=>new T.MeshBasicMaterial({color,toneMapped:false}),
  glass:(color='#cfe8ff',opacity=.25)=>new T.MeshPhysicalMaterial({color,transparent:true,opacity,roughness:.05,metalness:0,envMapIntensity:1.6,depthWrite:false}),
  wood:(color='#54483c',repeat=[1,1])=>M({roughness:.9,map:K.tex(512,1024,(c,w,h)=>{c.fillStyle=color;c.fillRect(0,0,w,h);for(let i=0;i<420;i++){c.strokeStyle=`rgba(${rnd()>.5?'30,20,12':'170,148,122'},${.10+rnd()*.2})`;c.lineWidth=1+rnd()*3;const x=rnd()*w;c.beginPath();c.moveTo(x,0);c.bezierCurveTo(x+rnd()*24-12,h*.3,x+rnd()*24-12,h*.6,x+rnd()*16-8,h);c.stroke()}},{repeat})}),
  cloth:(color='#2f5f9e',repeat=[6,6])=>M({roughness:.95,map:K.tex(256,256,(c,w,h)=>{c.fillStyle=color;c.fillRect(0,0,w,h);for(let i=-h;i<w;i+=6){c.strokeStyle='rgba(255,255,255,.17)';c.lineWidth=1.6;c.beginPath();c.moveTo(i,h);c.lineTo(i+h,0);c.stroke();c.strokeStyle='rgba(0,0,20,.20)';c.beginPath();c.moveTo(i+3,h);c.lineTo(i+3+h,0);c.stroke()}for(let i=0;i<2600;i++){c.fillStyle=`rgba(${rnd()>.5?'255,255,255':'0,0,30'},${rnd()*.10})`;c.fillRect(rnd()*w,rnd()*h,2,2)}},{repeat})}),
  tiles:(color='#e9eef2',line='#b9c4cc',repeat=[4,6])=>M({roughness:.35,map:K.tex(256,256,(c,w,h)=>{c.fillStyle=line;c.fillRect(0,0,w,h);c.fillStyle=color;c.beginPath();c.roundRect(5,5,w-10,h-10,14);c.fill()},{repeat})})
};

// ---------------------------------------------------------------- shapes and parts.  Every part should be a CLOSED solid, so it can be cut open.
K.group=(p=S,x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
K.add=(p,geo,mat,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const m=new T.Mesh(geo,mat);m.position.set(x,y,z);m.rotation.set(rx,ry,rz);m.castShadow=m.receiveShadow=true;p.add(m);return m};
K.box=(w,h,d,r=.04)=>r?new RoundedBoxGeometry(w,h,d,5,Math.min(r,w/2.01,h/2.01,d/2.01)):new T.BoxGeometry(w,h,d);
K.cyl=(r,h,{r2=r,axis='y',seg=48}={})=>{const g=new T.CylinderGeometry(r2,r,h,seg);if(axis==='x')g.rotateZ(Math.PI/2);if(axis==='z')g.rotateX(Math.PI/2);return g};
K.ball=(r,seg=36)=>new T.SphereGeometry(r,seg,seg*.7|0);
K.shape=(pts)=>{const s=new T.Shape();pts.forEach(([x,y],i)=>i?s.lineTo(x,y):s.moveTo(x,y));s.closePath();return s};
K.rrect=(x0,y0,x1,y1,r=.05)=>{const s=new T.Shape();s.moveTo(x0+r,y0);s.lineTo(x1-r,y0);s.quadraticCurveTo(x1,y0,x1,y0+r);s.lineTo(x1,y1-r);s.quadraticCurveTo(x1,y1,x1-r,y1);s.lineTo(x0+r,y1);s.quadraticCurveTo(x0,y1,x0,y1-r);s.lineTo(x0,y0+r);s.quadraticCurveTo(x0,y0,x0+r,y0);return s};
K.hole=(shape,...holes)=>{holes.forEach(h=>shape.holes.push(new T.Path(h.getPoints(24))));return shape};
// round sides look round, corners stay sharp, and the flat front and back stay flat
K.smooth=(geo,deg=38)=>{const g=toCreasedNormals(geo,deg*Math.PI/180),p=g.attributes.position,n=g.attributes.normal,a=new T.Vector3(),b=new T.Vector3(),c=new T.Vector3();for(let i=0;i<p.count;i+=3){a.fromBufferAttribute(p,i);b.fromBufferAttribute(p,i+1).sub(a);c.fromBufferAttribute(p,i+2).sub(a);b.cross(c).normalize();if(Math.abs(b.z)>.999)for(let j=0;j<3;j++)n.setXYZ(i+j,0,0,Math.sign(b.z))}return g};
K.ext=(shape,depth,bevel=.02)=>{const g=new T.ExtrudeGeometry(shape,{depth:Math.max(.001,depth-2*bevel),bevelEnabled:bevel>0,bevelSize:bevel,bevelThickness:bevel,bevelOffset:-bevel,bevelSegments:3,curveSegments:28});g.translate(0,0,-(depth-2*bevel)/2);return K.smooth(g)};   // centred on z = 0
K.lathe=(pts,seg=72)=>new T.LatheGeometry(pts.map(([r,y])=>new T.Vector2(r,y)),seg);   // start and end at radius 0 to keep it closed
K.tube=(pts,r,seg=120,closed=false)=>new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p)),closed),seg,r,10,closed);
// a closed pipe along points [x,y] (or [x,y,z]).  from/to = only that part of it, in steps of the points (0 = first point, 1 = last).  geo.bend(points) moves it: the cut face and the water follow
K.pipe=(pts,r,{n=84,sides=28,from=0,to=1}={})=>{const R1=sides+1,N=(n+1)*R1,g=new T.BufferGeometry(),pos=new Float32Array((N+2*(R1+1))*3),nor=new Float32Array(pos.length),idx=[];
  for(let i=0;i<n;i++)for(let j=0;j<sides;j++){const a=i*R1+j,b=a+R1;idx.push(a,a+1,b,b,a+1,b+1)} for(const e of [0,1]){const c=N+e*(R1+1);for(let j=0;j<sides;j++)e?idx.push(c,c+1+j,c+2+j):idx.push(c,c+2+j,c+1+j)}
  g.setIndex(idx);g.setAttribute('position',new T.BufferAttribute(pos,3));g.setAttribute('normal',new T.BufferAttribute(nor,3));const B=new T.Vector3(0,0,1),nn=new T.Vector3();
  g.bend=q=>{const c=new T.CatmullRomCurve3(q.map(v=>new T.Vector3(v[0],v[1],v[2]||0)),false,'centripetal');g.curve=c;const put=(k,p,d,h)=>{pos[k*3]=p.x+d.x*h;pos[k*3+1]=p.y+d.y*h;pos[k*3+2]=p.z+d.z*h};
    for(let i=0;i<=n;i++){const t=lerp(from,to,i/n),p=c.getPoint(t),tg=c.getTangent(t);nn.set(-tg.y,tg.x,0).normalize();const cap=i===0?0:i===n?1:-1,cc=N+(cap>0?R1+1:0);if(cap>=0){put(cc,p,tg,0);for(const [k,v] of [[0,tg.x],[1,tg.y],[2,tg.z]])nor[cc*3+k]=cap?v:-v}
      for(let j=0;j<R1;j++){const a=j/sides*2*Math.PI,d=nn.clone().multiplyScalar(Math.cos(a)).addScaledVector(B,Math.sin(a)),k=i*R1+j;put(k,p,d,r);nor[k*3]=d.x;nor[k*3+1]=d.y;nor[k*3+2]=d.z;if(cap>=0){put(cc+1+j,p,d,r);for(const [m,v] of [[0,tg.x],[1,tg.y],[2,tg.z]])nor[(cc+1+j)*3+m]=cap?v:-v}}}
    g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true;g.computeBoundingSphere();return g}; return g.bend(pts)};
K.spring=(len,r,turns,wire=.02)=>{const c=new (class extends T.Curve{getPoint(t){return new T.Vector3(Math.cos(t*turns*6.2832)*r,(t-.5)*len,Math.sin(t*turns*6.2832)*r)}})();return new T.TubeGeometry(c,turns*18|0,wire,8)};   // along y; squash it with mesh.scale.y
K.gear=(n,r,tooth,{hole=0,lean=0}={})=>{const s=new T.Shape(),st=6.2832/n;for(let i=0;i<n;i++){const a=i*st,p=(q,R)=>[Math.cos(q)*R,Math.sin(q)*R];const q=[p(a,r),p(a+st*(.22+lean),r+tooth),p(a+st*(.5+lean),r+tooth),p(a+st*.72,r)];q.forEach(([x,y],j)=>i+j?s.lineTo(x,y):s.moveTo(x,y))}s.closePath();if(hole){const h=new T.Path();h.absarc(0,0,hole,0,6.2832,true);s.holes.push(h)}return s};

// ---------------------------------------------------------------- cut anything open.  See "Cutting" in the README.
let order=10;
const plane=(g,n,c)=>{const p={g,n:V3(n).normalize(),c,world:new T.Plane()};planes.push(p);return p};
const passes=(mesh,clip,sign,ro,tr)=>{const mk=(side,op)=>{const m=new T.MeshBasicMaterial({side,colorWrite:false,depthWrite:false,depthTest:false,stencilWrite:true,stencilFunc:T.AlwaysStencilFunc,stencilFail:op,stencilZFail:op,stencilZPass:op,clippingPlanes:clip,transparent:!!tr});
  let q; if(mesh.isInstancedMesh){q=new T.InstancedMesh(mesh.geometry,m,mesh.count);q.instanceMatrix=mesh.instanceMatrix;q.frustumCulled=false}else q=new T.Mesh(mesh.geometry,m); q.renderOrder=ro; mesh.add(q); q.userData.pass=1};
  mk(T.BackSide,sign>0?T.IncrementWrapStencilOp:T.DecrementWrapStencilOp); mk(T.FrontSide,sign>0?T.DecrementWrapStencilOp:T.IncrementWrapStencilOp)};
K.cutter=(g,{normal=[0,0,1],at=0,wipe=[0,-1,0],span=[-3,3],size=30}={})=>{
  const n=V3(normal).normalize(), w=V3(wipe).normalize(), A=plane(g,n.clone().negate(),at), B=plane(g,w,-span[0]), Bi=plane(g,w.clone().negate(),span[0]), Q=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,0,1),n);
  const C={g,k:0,open(k){C.k=k;const L=k<=0?-1e3:k>=1?1e3:lerp(span[0],span[1],k);B.c=-L;Bi.c=L}, at(v){A.c=v;C.caps.forEach(c=>c.position.copy(n).multiplyScalar(v))}, caps:[]};
  const cap=(mat,ro,clip)=>{Object.assign(mat,{stencilWrite:true,stencilRef:1,stencilFunc:T.EqualStencilFunc,stencilFail:T.KeepStencilOp,stencilZFail:T.KeepStencilOp,stencilZPass:T.KeepStencilOp,clippingPlanes:clip});const m=new T.Mesh(new T.PlaneGeometry(size,size),mat);m.quaternion.copy(Q);m.position.copy(n).multiplyScalar(A.c);m.renderOrder=ro;m.receiveShadow=true;g.add(m);C.caps.push(m);return m};
  // mesh: a closed solid.  cap: colour of the cut face.  minus: closed solids inside it that are hollow.  inner: colour of the hollow walls.  (inner:null = the walls are already drawn by another part)
  C.add=(mesh,{cap:col='#ffffff',minus=[],inner='#3a3f47',rough=.75,metal=0}={})=>{
    const cm=m=>{const q=m.clone();q.clippingPlanes=[A.world,B.world];q.clipIntersection=true;q.clipShadows=true;q.side=T.DoubleSide;return q}; mesh.material=Array.isArray(mesh.material)?mesh.material.map(cm):cm(mesh.material);
    const ro=order++; passes(mesh,[A.world],1,ro);
    minus.forEach(h=>{const q=M({color:inner||'#000',roughness:.8,visible:!!inner});q.side=T.BackSide;q.clippingPlanes=[A.world,B.world];q.clipIntersection=true;h.material=q;h.castShadow=false;h.receiveShadow=true;passes(h,[A.world],-1,ro)});
    const c=cap(M({color:col,roughness:rough,metalness:metal,envMapIntensity:.6}),ro+.1,[Bi.world]); c.onAfterRender=r=>r.clearStencil(); mesh.userData.cap=c; return mesh};
  // hides a loose part with the front half (use it for things that sit in front of the cut)
  C.clip=mesh=>{mesh.material=mesh.material.clone();mesh.material.clippingPlanes=[A.world,B.world];mesh.material.clipIntersection=true;mesh.material.clipShadows=true;return mesh};
  // liquid seen on the cut face: fills the closed solid "cavity" up to f.level (measured along "up", in the group's own units)
  C.fluid=(cavity,{color='#0a6fd8',opacity=.66,edge='#c4e9ff',up=[0,1,0],lift=.004}={})=>{const u=V3(up).normalize(), P=plane(g,u.clone().negate(),-99), P2=plane(g,u,99), ro=order++; const probe=new T.Mesh(cavity.geometry,new T.MeshBasicMaterial({visible:false}));cavity.add(probe);passes(probe,[A.world],1,ro,1);
    const mk=(c,o,q,clip)=>{const m=cap(new T.MeshBasicMaterial({color:c,transparent:true,opacity:o,depthWrite:false,toneMapped:false}),ro+q,clip);m.position.addScaledVector(n,lift);return m};
    const a=mk(color,opacity,.1,[Bi.world,P.world]), b=mk(edge,.95,.2,[Bi.world,P.world,P2.world]); b.onAfterRender=r=>r.clearStencil();
    const f={level:-99,body:a,edge:b}; K.on(()=>{P.c=f.level;P2.c=-(f.level-.03);a.visible=b.visible=probe.visible=f.level>-90&&C.k>.02;probe.children.forEach(x=>x.visible=a.visible)}); return f};
  // tidies a hollow: use it when the surface of another part shows inside a pipe or a channel.  list = [[hollow mesh, wall colour], ...].  Solid things that belong inside need mesh.renderOrder = 950
  C.clean=(list,ro=900)=>{const st={stencilWrite:true,stencilRef:0,stencilFunc:T.NotEqualStencilFunc,stencilFail:T.KeepStencilOp,stencilZFail:T.KeepStencilOp,stencilZPass:T.KeepStencilOp}; list.forEach(([m])=>passes(m,[A.world],1,ro));
    const q=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({vertexShader:'void main(){gl_Position=vec4(position.xy,1.,1.);}',fragmentShader:'void main(){gl_FragColor=vec4(0.);}',colorWrite:false,depthFunc:T.AlwaysDepth,...st})); q.frustumCulled=false; q.renderOrder=ro+.1; g.add(q);
    list.forEach(([m,color],i)=>{const w=new T.Mesh(m.geometry,M({color,roughness:.8,side:T.BackSide,clippingPlanes:[A.world,B.world],clipIntersection:true,...st}));w.renderOrder=ro+.2+i*.01;w.receiveShadow=true;m.add(w);if(i===list.length-1)w.onAfterRender=r=>r.clearStencil()})};
  C.open(0); return C};

// ---------------------------------------------------------------- many small things: K.swarm(parent, how many, shape, material, (i,t,o)=>{o.x=..;o.s=size}).  o.s = 0 hides one.
K.swarm=(p,n,geo,mat,fn)=>{const m=new T.InstancedMesh(geo,mat,n), o={}, M4=new T.Matrix4(), v=new T.Vector3(), q=new T.Quaternion(), e=new T.Euler(), s=new T.Vector3(); m.frustumCulled=false; m.castShadow=true; p.add(m);
  K.on(t=>{let any=0;for(let i=0;i<n;i++){Object.assign(o,{x:0,y:0,z:0,s:0,sx:1,sy:1,sz:1,rx:0,ry:0,rz:0});fn(i,t,o);if(o.s>0)any++;M4.compose(v.set(o.x,o.y,o.z),q.setFromEuler(e.set(o.rx,o.ry,o.rz)),s.set(o.s*o.sx,o.s*o.sy,o.s*o.sz));m.setMatrixAt(i,M4)}m.instanceMatrix.needsUpdate=true;m.visible=any>0}); return m};
K.rain=(n=300,amount=()=>1)=>{const m=new T.MeshBasicMaterial({color:'#dcebf7',transparent:true,opacity:.42});const r=K.swarm(S,n,new T.BoxGeometry(.014,.62,.014),m,(i,t,o)=>{const a=amount(t);o.s=a>.02?1:0;o.x=hash(i)*9-4.5;o.z=hash(i+500)*2.2-1;o.y=6-((hash(i+900)*12+t*13*(.8+hash(i+77)*.5))%12);m.opacity=.42*a});r.castShadow=false;return r};
K.snow=(n=200,amount=()=>1)=>{const m=new T.MeshBasicMaterial({color:'#fff',transparent:true,opacity:.9});const r=K.swarm(S,n,new T.SphereGeometry(.035,8,6),m,(i,t,o)=>{const a=amount(t);o.s=a>.02?1:0;o.x=hash(i)*9-4.5+.3*Math.sin(t*1.4+i);o.z=hash(i+500)*2.2-1;o.y=6-((hash(i+900)*12+t*1.7*(.8+hash(i+77)*.5))%12);m.opacity=.9*a});r.castShadow=false;return r};
// sparks or chips that fly from a point: K.burst({from:[x,y,z] or ()=>[..], t0, t1, n, color, speed})
K.burst=({p=S,from,t0,t1=t0+.05,n=40,color='#ffd778',size=.035,speed=1.6,fall=6,life=.7,glow=false,dir=[0,1,0]})=>K.swarm(p,n,new T.IcosahedronGeometry(1,1),glow?K.mat.flat(color):M({color,metalness:.6,roughness:.35}),(i,t,o)=>{const st=t0+(i/n)*(t1-t0),q=t-st;if(q<0||q>life)return;const f=typeof from==='function'?from(st):from,a=hash(i)*6.283,u=.5+hash(i+31),v=speed*(.5+hash(i+9));o.x=f[0]+(Math.cos(a)*u+dir[0]*1.5)*v*q;o.z=f[2]+(Math.sin(a)*u+dir[2]*1.5)*v*q;o.y=f[1]+dir[1]*v*q*1.2-fall*q*q/2;o.s=size*(1-q/life)*(.6+hash(i+3)*.8);o.rx=q*20+i;o.ry=q*15});
// a fat 3D arrow, for a push or a pull: const a=K.arrow(group,'#ff4b3a'); a.set([x,y,z],[dx,dy,dz],size)   (size 0 hides it)
K.arrow=(p,color='#ff4b3a')=>{const g=new T.Group(),m=M({color,roughness:.4,emissive:color,emissiveIntensity:.25});K.add(g,K.cyl(.10,.7),m,0,.35);K.add(g,new T.ConeGeometry(.24,.42,32),m,0,.9);p.add(g);const q=new T.Quaternion(),y=new T.Vector3(0,1,0);return {g,set(at,dir,s=1){g.visible=s>.01;g.position.set(...at);g.quaternion.copy(q.setFromUnitVectors(y,V3(dir).normalize()));g.scale.setScalar(Math.max(s,.001))}}};
// short label for a part the narrator names (one at a time): K.tag([x,y,z] or mesh or ()=>[..],'PIN',from,to)
K.tag=(at,text,t0,t1,{dx=170,dy=-150,color='#fff',size=62}={})=>K.tags.push({at,text,t0,t1,dx,dy,color,size});

// ---------------------------------------------------------------- light and background
const sun=new T.DirectionalLight('#f3f7ff',2.5); sun.position.set(3.5,6,7); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); Object.assign(sun.shadow.camera,{left:-4.5,right:4.5,top:5,bottom:-5,near:1,far:24}); sun.shadow.bias=-.0008; sun.shadow.normalBias=.02; S.add(sun);
const rim=new T.PointLight('#8fc6ff',26,14); rim.position.set(-3.4,1.6,2.6); S.add(rim); const low=new T.PointLight('#ffd9a0',10,10); low.position.set(1.6,-3.2,3); S.add(low); Object.assign(K,{sun,rim,low});
K.sky=(color,fog)=>{S.background=new T.Color(color);S.fog=fog?new T.Fog(S.background,...fog):null};
// wall behind the object: a flat backdrop that catches the shadow
K.wall=(mat,z=-1.6,w=16,h=20)=>{const m=K.add(S,new T.PlaneGeometry(w,h),mat,0,0,z);m.castShadow=false;return m};
K.planks=(color='#54483c',z=-1.55)=>{const m=K.mat.wood(color),g=K.group();for(let i=-5;i<6;i++)K.add(g,K.box(1.5,14,.25,.05),m,i*1.62+.3,0,z);return g};

// ---------------------------------------------------------------- camera.  keys: [second, [camera x,y,z], [looks at x,y,z], roll].  First and last key must be the same picture, for the loop.
const spline=(k,damp)=>t=>{let i=0;while(i<k.length-2&&t>k[i+1][0])i++;const a=k[i],b=k[i+1],p=k[Math.max(0,i-1)],n=k[Math.min(k.length-1,i+2)],h=b[0]-a[0],x=cl((t-a[0])/h),x2=x*x,x3=x2*x,r=[];for(let j=1;j<a.length;j++){const m0=i?(b[j]-p[j])/(b[0]-p[0])*h:0,m1=i<k.length-2?(n[j]-a[j])/(n[0]-a[0])*h:0;r.push((2*x3-3*x2+1)*a[j]+(x3-2*x2+x)*m0*damp+(-2*x3+3*x2)*b[j]+(x3-x2)*m1*damp)}return r};
const shakeAt=t=>(K.shake||[]).reduce((a,[t0,t1,am])=>a+(t>t0&&t<t1?am*(1-(t-t0)/(t1-t0)):0),0);      // K.shake=[[from,to,size],...]: a jolt that dies away
K.path=(keys,{sway=.05,damp=.6}={})=>{const at=spline(keys.map(([t,p,l,r=0])=>[t,...p,...l,r]),damp);
  K.shake=K.shake||[]; K.camera=t=>{const c=at(t),e=ss(t,0,.3)*(1-ss(t,DUR-.3,DUR)),s=shakeAt(t);cam.position.set(c[0]+sway*Math.sin(t*2.3)*e,c[1]+sway*.8*Math.sin(t*1.7)*e,c[2]);cam.up.set(Math.sin(c[6]),Math.cos(c[6]),0);cam.lookAt(c[3]+s*Math.sin(t*97),c[4]+s*Math.cos(t*83),c[5])}; return K.camera};
// The easier camera: it circles a point.  keys: [second, {at:[x,y,z], yaw, pitch, dist, roll}].  yaw 0 = from the front, 90 = from the right, in degrees.
K.orbit=(keys,opt={})=>{const last={at:[0,0,0],yaw:0,pitch:0,dist:8,roll:0};const k=keys.map(([t,o])=>{Object.assign(last,o);return [t,...last.at,last.yaw,last.pitch,last.dist,last.roll]}), at=spline(k,opt.damp??.55), sway=opt.sway??.4;
  K.shake=K.shake||[]; K.camera=t=>{const c=at(t),e=ss(t,0,.3)*(1-ss(t,DUR-.3,DUR)),s=shakeAt(t),y=(c[3]+sway*2*Math.sin(t*2.3)*e)*Math.PI/180,p=(c[4]+sway*1.3*Math.sin(t*1.7)*e)*Math.PI/180;cam.position.set(c[0]+c[5]*Math.sin(y)*Math.cos(p),c[1]+c[5]*Math.sin(p),c[2]+c[5]*Math.cos(y)*Math.cos(p));cam.up.set(Math.sin(c[6]*Math.PI/180),Math.cos(c[6]*Math.PI/180),0);cam.lookAt(c[0]+s*Math.sin(t*97),c[1]+s*Math.cos(t*83),c[2])}; K.camAt=at; return K.camera};

// SOUNDS next to the movement they belong to (instead of "fx" in the .json): K.sfx(second,'iron_clang',.9) or with [seconds, from second, speed] after it.  Backgrounds: K.bed('town_morning',-38,from,to)
K.sounds=[]; K.beds=[]; K.sfx=(t,k,g=.5,...args)=>{K.sounds.push({at:+t.toFixed(3),k,g,args});return t}; K.bed=(k,db,...span)=>{K.beds.push([k,db,...span.map(x=>+x.toFixed(3))])};
// SEVERAL SHOTS with hard cuts (the realistic look).  K.shots([{at:0, orbit:[[second,{at,yaw,pitch,dist}],...], show:[street,car], play:(t,q)=>{...}}, {at:w(3,'turn'), keys:[[second,[camera],[looks at],roll],...], fov:30, ...}, ...])
//   A shot runs until the next one's `at`.  show: the groups that exist in this shot (every group named in any shot is hidden in the others).  play(t,q) moves things, q = seconds since the shot began.  sway, damp and fov per shot.
//   AI VIDEO between the 3D shots: {at:0, clip:'br_cloud', from:.4, speed:1, zoom:[1,1.08], mid:[.5,.45]} shows engine/clips/br_cloud.mp4 instead of the 3D, with the same captions, labels, follow line and sounds.  Name it in the scene's .json too: "clips": ["br_cloud"].
//   from = second of the clip where it starts, zoom = from, to over the shot, mid = the point (0..1) it grows from.  A label on a clip: K.tag({px:[540,700]},'WATER',from,to), in pixels of the picture
K.shots=list=>{const f0=cam.fov, all=[...new Set(list.flatMap(s=>s.show||[]))], C=list.map(s=>({...s,cam:s.clip?()=>{}:s.orbit?K.orbit(s.orbit,s):K.path(s.keys,s)})); K.shotList=C; K.cuts=C.slice(1).map(c=>+c.at.toFixed(3));
  K.camera=t=>{let c=C[0];for(const x of C)if(t>=x.at-1e-4)c=x;cam.fov=c.fov||f0;all.forEach(g=>g.visible=false);(c.show||[]).forEach(g=>g.visible=true);if(c.play)c.play(t,t-c.at);c.cam(t)}; return K.camera};
// year stamp for stories that jump in time: K.year([[0,'TODAY'],[3.2,'1590s'],[8,1596,8.6,1775],[14,'TODAY'],[16,'']]).  Four values = counts from the first number to the second, '' = hide it.  A fifth is written behind the number, a sixth is the step: [3,35000,5,10000,' FT',500]
K.year=(k,at=[205,330])=>{K.years=k;K.yearPos=at};
const yearAt=t=>{const k=(K.years||[]).filter(q=>t>=q[0]).pop(); if(!k)return; const run=k.length>2, x=run?cl((t-k[0])/(k[2]-k[0])):1, nr=run&&Math.round(lerp(k[1],k[3],x*x*(3-2*x))), s=run?(k[4]?(Math.round(nr/(k[5]||1))*(k[5]||1)).toLocaleString('en-US')+k[4]:String(nr)):k[1]; if(!s)return; const t1=run?k[2]:k[0], pop=run&&x<1?1:1+.22*(1-ss(t,t1,t1+.28));
  g2.save();g2.translate(...K.yearPos);g2.scale(pop,pop);g2.font='800 58px Cap';const w=g2.measureText(s).width;g2.fillStyle='rgba(8,12,20,.66)';g2.beginPath();g2.roundRect(-w/2-34,-46,w+68,92,46);g2.fill();g2.textAlign='center';g2.textBaseline='middle';g2.fillStyle='#ffd400';g2.fillText(s,0,3);g2.restore()};
// the number of a list: K.count([[w(1,'three'),3],[w(5,'two'),2],[w(8,'one'),1],[l(11),0]]).  Big for a moment, then small in the corner; 0 takes it away
K.count=(k,at=[168,338])=>{K.counts=k;K.countPos=at};
const countAt=t=>{const L=K.counts||[], i=L.findLastIndex(q=>t>=q[0]-.05); if(i<0)return; const [t0,n]=L[i], end=i+1<L.length?L[i+1][0]-.05:DUR, q=t-t0+.05, p=back(q,0,.26)*(1-ss(t,end-.12,end)); if(!n||p<=.02)return; const b=1-ss(q,.62,.95), x=lerp(K.countPos[0],CX,b), y=lerp(K.countPos[1],520,b), s=lerp(1,2.6,b)*p;
  g2.save();g2.translate(x,y);g2.scale(s,s);g2.rotate(-.10*b);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=26;g2.shadowOffsetY=7;g2.fillStyle='#ffd21f';g2.beginPath();g2.arc(0,0,66,0,7);g2.fill();g2.shadowColor='transparent';g2.lineWidth=7;g2.strokeStyle='#fff';g2.stroke();g2.fillStyle='#10141c';g2.font='800 92px Cap';g2.textAlign='center';g2.textBaseline='middle';g2.fillText(String(n),0,6);g2.restore()};
// the title of a list, as in the picture videos (= the cover on every platform): K.title=['3 HIDDEN THINGS','ON YOUR STREET',from,to,wait,y].  White line, yellow line; wait = the yellow line comes this many seconds later; y = the first line's baseline
const titleAt=t=>{const k=K.title;if(!k||t<k[2]||t>k[3])return;const [a,b,t0,t1,wait=0,y=380]=k;[[a,'#fff'],[b,'#ffd400']].forEach(([s,col],j)=>{const q=t-t0-j*wait,al=cl(q/.1)*cl((t1-t)/.18);if(al<=0)return;const e=1-Math.pow(1-cl(q/.25),3),pop=1+.12*(1-e);g2.save();g2.globalAlpha=al;g2.translate(W/2,y);g2.scale(pop,pop);g2.translate(0,j*94);g2.font='900 84px Title';const z=Math.min(1,960/g2.measureText(s).width);g2.scale(z,z);g2.textAlign='center';g2.textBaseline='alphabetic';g2.lineJoin='round';g2.lineWidth=16.8;g2.strokeStyle='#000';g2.strokeText(s,0,0);g2.fillStyle=col;g2.fillText(s,0,0);g2.restore()})};
// the follow line of the picture videos, small, over the last spoken line only.  K.follow='' turns it off
K.follow='FOLLOW FOR EVERYDAY SECRETS';
// K.next: NOT SET BY ANY FILM since 2 Jan 2027, 07:35 (Aakarsh: "remove at the end upcoming video details from all the videos"; engine/decisions.md, NO "NEXT" CARD). If it were set, the box would have two rows: NEXT: … and, smaller, FOLLOW TO SEE IT
K.next='';
const followAt=t=>{if(!K.follow&&!K.next)return;const a=C.lines[C.lines.length-1].start-.05,b=VD-.18,p=back(t,a,a+.3)*(1-ss(t,b-.14,b));if(p<=.02||t<a)return;g2.save();g2.globalAlpha=cl(p);g2.translate(CX,1282);g2.scale(p,p);g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=16;if(K.next){const a1='NEXT: '+K.next,a2='FOLLOW TO SEE IT';let z=42;g2.font=`800 ${z}px Cap`;while(z>30&&g2.measureText(a1).width>770){z--;g2.font=`800 ${z}px Cap`}const w1=g2.measureText(a1).width;g2.fillStyle='#ffd21f';g2.beginPath();g2.roundRect(-w1/2-36,-84,w1+72,122,34);g2.fill();g2.shadowColor='transparent';g2.fillStyle='#10141c';g2.textAlign='center';g2.textBaseline='middle';g2.fillText(a1,0,-46);g2.font='700 31px Cap';g2.fillText(a2,0,6);g2.restore();return}g2.font='800 40px Cap';const w=g2.measureText(K.follow).width;g2.shadowColor='rgba(0,0,0,.45)';g2.shadowBlur=16;g2.fillStyle='#ffd21f';g2.beginPath();g2.roundRect(-w/2-32,-37,w+64,74,37);g2.fill();g2.shadowColor='transparent';g2.fillStyle='#10141c';g2.textAlign='center';g2.textBaseline='middle';g2.fillText(K.follow,0,2);g2.restore()};
// ---------------------------------------------------------------- captions, as in the picture videos: capitals, one to three words at a time, the spoken word yellow, key words cyan
const HOT=new Set((C.hot||[]).map(nrm)), groups=[]; C.lines.forEach((l,li)=>{let cur=[];l.words.forEach((w,i)=>{cur.push(w);const nx=l.words[i+1],len=cur.map(c=>c.w).join(' ').length;if(cur.length===3||/[,.?!:]$/.test(w.w)||!nx||len>12||len+1+nx.w.length>17){groups.push({s:cur[0].s,e:cur[cur.length-1].e,ws:cur,li});cur=[]}})}); const SMALL=D.lang==='hi'; if(SMALL){groups.length=0;C.lines.forEach((l,li)=>{for(let g=0;;g++){const ws=l.words.filter(w=>w.g===g);if(!ws.length)break;groups.push({s:ws[0].s,e:ws[ws.length-1].e,ws,li})}})} groups.forEach((q,i)=>q.x=i<groups.length-1?Math.min(groups[i+1].s,q.e+.5):Math.min(VD-.12,q.e+.4));
const [CX,CY,CW]=[520,1412,760];
const smallCaptions=t=>{const G=groups.find(x=>t>=x.s-.03&&t<x.x);if(!G)return;const p=cl((t-G.s+.03)/.10),now=G.ws.reduce((a,w,i)=>t>=w.s-.03?i:a,0),sp=17,z0=62;g2.save();g2.translate(540,1448);g2.globalAlpha=.25+.75*p;g2.font=`800 ${z0}px Cap`;g2.textAlign='left';const wd=G.ws.map(w=>g2.measureText(w.w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(wd.length-1),k=Math.min(1,860/tot);g2.scale(k,k);let x=-tot/2;G.ws.forEach((w,i)=>{text(w.w,x,0,z0,i===now?'#ff9d1c':'#fff',12);x+=wd[i]+sp});g2.restore()};
const text=(s,x,y,size,fill,w=17)=>{g2.font=`800 ${size}px Cap`;g2.textBaseline='middle';g2.lineJoin='round';g2.shadowColor='rgba(0,0,0,.55)';g2.shadowBlur=22;g2.shadowOffsetY=6;g2.strokeStyle='#0b1016';g2.lineWidth=w;g2.strokeText(s,x,y);g2.shadowColor='transparent';g2.fillStyle=fill;g2.fillText(s,x,y)};
const captions=t=>{const G=groups.find(x=>t>=x.s-.03&&t<x.x);if(!G)return;const p=cl((t-G.s+.03)/.09);g2.save();g2.translate(CX,CY);g2.scale(.86+.14*p,.86+.14*p);g2.font='800 88px Cap';g2.textAlign='left';const tx=G.ws.map(w=>w.w.replace(/[,.:]$/,'').toUpperCase()), now=G.ws.reduce((a,w,i)=>t>=w.s-.03?i:a,0),sp=24,wd=tx.map(x=>g2.measureText(x).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(tx.length-1),k=Math.min(1,CW/tot);g2.scale(k,k);let x=-tot/2;tx.forEach((s,i)=>{const w=G.ws[i],say=i===now&&t<=w.e+.12,z=1+(say?.08*Math.sin(Math.PI*cl((t-w.s+.03)/.16)):0);g2.save();g2.translate(x+wd[i]/2,0);g2.scale(z,z);text(s,-wd[i]/2,0,88,say?'#ffd400':HOT.has(nrm(s))?'#4fc3ff':'#fff');g2.restore();x+=wd[i]+sp});g2.restore()};
const boxTags=t=>{const pv=new T.Vector3();K.tags.filter(q=>t>=q.t0&&t<q.t1).forEach(q=>{const a=typeof q.at==='function'?q.at(t):q.at;let x,y;if(a.px)[x,y]=a.px;else{if(a.isObject3D)a.getWorldPosition(pv);else pv.set(...a);pv.project(cam);if(pv.z>1)return;x=(pv.x*.5+.5)*W;y=(-pv.y*.5+.5)*H}const p=cl((t-q.t0)/.22)*(1-cl((t-q.t1+.16)/.16)),e=1-Math.pow(1-p,3);if(p<=.02)return;const z=q.size===62?44:q.size;g2.save();g2.font=`800 ${z}px Cap`;const w=g2.measureText(q.text).width+z*1.1,h=z*1.62,lx=cl(x+q.dx,w/2+50,1030-w/2),ly=cl(y+q.dy,190,1330);g2.globalAlpha=p;if(q.dx||q.dy){const ey=ly+(ly<y?h/2:-h/2);g2.strokeStyle='#fff';g2.lineWidth=4;g2.shadowColor='rgba(0,0,0,.55)';g2.shadowBlur=8;g2.beginPath();g2.moveTo(x,y);g2.lineTo(lerp(x,lx,e),lerp(y,ey,e));g2.stroke();g2.fillStyle='#fff';g2.beginPath();g2.arc(x,y,9,0,7);g2.fill()}g2.shadowColor='rgba(0,0,0,.4)';g2.shadowBlur=14;g2.translate(lx,ly);g2.scale(.9+.1*e,.9+.1*e);g2.fillStyle='rgba(10,14,22,.80)';g2.beginPath();g2.roundRect(-w/2,-h/2,w,h,z*.42);g2.fill();g2.shadowColor='transparent';g2.lineWidth=2.5;g2.strokeStyle=q.color==='#fff'?'rgba(255,255,255,.35)':q.color;g2.stroke();g2.fillStyle=q.color;g2.textAlign='center';g2.textBaseline='middle';g2.fillText(q.text,0,3);g2.restore()})};
const tagsAt=t=>{if(K.tagStyle==='box')return boxTags(t);const pv=new T.Vector3();K.tags.filter(q=>t>=q.t0&&t<q.t1).slice(-1).forEach(q=>{const a=typeof q.at==='function'?q.at(t):q.at;let x,y;if(a.px)[x,y]=a.px;else{if(a.isObject3D)a.getWorldPosition(pv);else pv.set(...a);pv.project(cam);x=(pv.x*.5+.5)*W;y=(-pv.y*.5+.5)*H}const p=back(t,q.t0,q.t0+.25)*(1-ss(t,q.t1-.15,q.t1));if(p<=.02)return;const lx=cl(x+q.dx,170,900),ly=cl(y+q.dy,250,1240);g2.save();g2.globalAlpha=cl(p);g2.strokeStyle='#fff';g2.lineWidth=7;g2.shadowColor='rgba(0,0,0,.6)';g2.shadowBlur=12;g2.beginPath();g2.moveTo(x,y);g2.lineTo(lerp(x,lx,p),lerp(y,ly,p));g2.stroke();g2.beginPath();g2.arc(x,y,11,0,7);g2.fillStyle='#fff';g2.fill();g2.translate(lx,ly);g2.scale(p,p);g2.textAlign='center';text(q.text,0,ly<y?-34:34,q.size||62,q.color,14);g2.restore()})};

// ---------------------------------------------------------------- one frame
const scene=(await (await import(`./scenes/${name}.js`)).default(K))||{}; let f0=null, clipImg=null, clipShot=null; const clipLen={};
// the frame of an AI clip that belongs to second t (made by make3d.py: data/clips/<name>/0001.jpg ..., 30 a second)
const prep=async t=>{let c=null;for(const x of (K.shotList||[]))if(t>=x.at-1e-4)c=x;clipShot=c&&c.clip?c:null;if(!clipShot){clipImg=null;return}const d=`data/clips/${c.clip}`;if(!clipLen[c.clip])clipLen[c.clip]=(await (await fetch(`${d}/n.json`)).json()).n;
  const i=cl(Math.round(((t-c.at)*(c.speed||1)+(c.from||0))*30)+1,1,clipLen[c.clip]);clipImg=await createImageBitmap(await (await fetch(`${d}/${String(i).padStart(4,'0')}.jpg`)).blob())};
const drawClip=t=>{const c=clipShot,L=K.shotList,e=(L[L.indexOf(c)+1]||{at:DUR}).at,z=lerp(...(c.zoom||[1,1]),cl((t-c.at)/(e-c.at))),[mx,my]=c.mid||[.5,.5];g2.drawImage(clipImg,-(z-1)*mx*W,-(z-1)*my*H,W*z,H*z)};
// a cloud that rolls over the camera and clears into the next shot: {at, wipe:{}, ...}.  It hides the cut between an AI clip and the 3D (or two places); wipe:{top,mid,low,rise,fall}: the lit, the middle and the shaded colour, seconds before and after the cut
const wipeT=[3,17,29,43].map(k=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');for(let i=0;i<34;i++){const a=hash(k+i)*6.283,r=Math.pow(hash(k+i*3+1),.7)*70,x=128+Math.cos(a)*r,y=128+Math.sin(a)*r,R=22+34*hash(k+i*7),q=g.createRadialGradient(x,y,0,x,y,R);q.addColorStop(0,'rgba(255,255,255,.46)');q.addColorStop(.6,'rgba(255,255,255,.22)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.beginPath();g.arc(x,y,R,0,7);g.fill()}return c}), wipeC={};
const lit=(i,cs)=>wipeC[i+cs]||(wipeC[i+cs]=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.drawImage(wipeT[i],0,0);g.globalCompositeOperation='source-in';const q=g.createLinearGradient(150,34,96,222);cs.forEach((z,j)=>q.addColorStop(j/(cs.length-1),z));g.fillStyle=q;g.fillRect(0,0,256,256);return c})());
const wipeAt=t=>{const c=(K.shotList||[]).find(x=>x.wipe&&t>x.at-(x.wipe.rise||.45)&&t<x.at+(x.wipe.fall||.45));if(!c)return;const {top='#ffd2a8',mid='#dcb2ac',low='#9886ac',rise=.45,fall=.45}=c.wipe,a=cl((t-c.at+rise)/rise),b=cl((t-c.at)/fall),n=120;
  const edge=lerp(H*1.10,-H*.30,a*a*(3-2*a)), al=1-b*b*(3-2*b); {const g=g2.createLinearGradient(0,edge+H*.10,0,edge+H*.50);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,mid);g2.globalAlpha=al*al;g2.fillStyle=g;g2.fillRect(0,0,W,H)}
  for(let i=0;i<n;i++){const v=(i+.5)/n,y=edge+v*H*1.40+90*(hash(i+3)-.5),x=(hash(i*7+1)-.5)*W*1.30+W/2,s=(300+330*hash(i*3+2))*(1+.9*b),dx=(x-W/2)*(1+.9*b)+W/2+18*Math.sin(t*3+i),dy=(y-H*.5)*(1+.9*b)+H*.5,o=cl((al-.85*hash(i+50)*b)*1.05);if(o<=.01||dy>H*1.25||dy<-s)continue;g2.globalAlpha=o;g2.save();g2.translate(dx,dy);g2.rotate((hash(i+9)-.5)*.7);g2.drawImage(lit(i%4,[top,mid,low]),-s/2,-s/2,s,s);g2.restore()} g2.globalAlpha=1};
const pose=t=>{seed=7;if(K.camera)K.camera(t);if(scene.frame)scene.frame(t);each.forEach(f=>f(t));S.updateMatrixWorld(true);planes.forEach(p=>p.world.set(p.n,p.c).applyMatrix4(p.g.matrixWorld));
  if(K.center)cam.setViewOffset(W,H,W/2-K.center[0],H/2-K.center[1],W,H);cam.updateProjectionMatrix()};
const draw=t=>{pose(t);if(!clipImg)(K.render?K.render(t):R.render(S,cam));                 // K.render: the film look of cine.js draws the picture itself (glow, grade)
  g2.filter=K.post.contrast===1&&K.post.saturate===1?'none':`contrast(${K.post.contrast}) saturate(${K.post.saturate})`;if(clipImg)drawClip(t);else g2.drawImage(R.domElement,0,0,W,H);g2.filter='none';
  if(K.post.vignette){const q=g2.createRadialGradient(W/2,H*.45,H*.30,W/2,H*.5,H*.72);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,`rgba(4,8,16,${K.post.vignette})`);g2.fillStyle=q;g2.fillRect(0,0,W,H)} wipeAt(t)};
// t = second of the version, s = second of the picture (the same unless the version has a warp)
const over=(t,s)=>{tagsAt(s);yearAt(s);countAt(s);followAt(t);titleAt(s);SMALL?smallCaptions(t):captions(t);g2.save();g2.globalAlpha=.55;g2.fillStyle='#fff';g2.font='600 30px Cap';g2.textAlign='center';g2.textBaseline='middle';g2.shadowColor='rgba(0,0,0,.5)';g2.shadowBlur=8;g2.fillText(K.handle??'@thereitgoes.daily',W/2,1668);g2.restore()};
window.frame=async(t,plain)=>{const s=pic(t);if(K.loopFade&&!f0&&t>VD-K.loopFade){await prep(pic(0));draw(pic(0));f0=document.createElement('canvas');f0.width=W;f0.height=H;f0.getContext('2d').drawImage(out,0,0)}
  await prep(s); draw(s); if(f0&&t>VD-K.loopFade){g2.globalAlpha=ss(t,VD-K.loopFade,VD);g2.drawImage(f0,0,0);g2.globalAlpha=1}
  if(!plain)over(t,s);
  return out.toDataURL('image/jpeg',.93)};
// only the words and labels, on nothing: laid over the clean picture afterwards (make3d.py, "layers")
window.words=async t=>{const s=pic(t);pose(s);g2.clearRect(0,0,W,H);over(t,s);return out.toDataURL('image/png')};
window.inside=()=>({fx:K.sounds.map(q=>({...q,at:+heard(q.at).toFixed(3)})),beds:K.beds.map(([k,db,...x])=>[k,db,...x.map(v=>+heard(v).toFixed(3))]),cuts:(K.cuts||[]).map(v=>+heard(v).toFixed(3))});
window.DUR=VD; window.K=K; await R.compileAsync?.(S,cam); window.ready=true;
}
