// How a train changes tracks (Hindi and English voice over one picture).  1 = 1 m.  The train runs towards +z, the tips of the points are at z = 0, route B turns off to +x and ends on the second track at x = DX.
//   YD = the yard: ground, both routes, sleepers, masts, platform, goods wagons, far hills · SW = the two pointed rails (blades), motor, bar, lock, pebble, ruler of light · FR = the crossing with its gap, wing rails and the two extra (check) rails · SG = the signal
//   TR = the train: loco + coaches on route B (train(S)); the MAGENTA rim is the inner rim of its first left wheel · CAB = the driver's cab inside the loco · WS = one wheel set on a bright stage · CR = the control room · CO = inside a coach, with the world sliding past its window
import {ss,on,lerp,back,ring,key,cl} from '../kit.js'; import {real} from '../real.js'; import {people} from '../people.js'; import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export default async K=>{
  const {T,S,l,le,hash,DUR}=K, Q=await real(K), HP=await people(K), PI=Math.PI, H=PI/2, D2=PI/180, V=(...a)=>new T.Vector3(...a), M=o=>new T.MeshStandardMaterial(o), h=K.h;
  const flat=(c,o={})=>new T.MeshBasicMaterial({color:c,toneMapped:false,...o});
  K.tagStyle='box'; K.follow='FOLLOW FOR MORE HIDDEN JOURNEYS'; K.next='YOU PAID. DID THE MONEY MOVE?'; K.handle=K.lang==='en'?'@thereitgoes.daily':'@nevernoticed.world'; K.loopFade=.3; Q.look(9); K.post={contrast:1.07,saturate:1.24,vignette:.14};
  const noSh=m=>{m.castShadow=false;return m};
  const many=(p,geo,m,list,col)=>{const q=new T.InstancedMesh(geo,m,list.length),A=new T.Matrix4(),E=new T.Euler(),Z=new T.Quaternion(),c=new T.Color();list.forEach(([x,y,z,ry=0,s=1,rx=0,rz=0],i)=>{q.setMatrixAt(i,A.compose(V(x,y,z),Z.setFromEuler(E.set(rx,ry,rz)),V(s,s,s)));if(col)q.setColorAt(i,c.set(col(i)))});q.castShadow=q.receiveShadow=true;q.frustumCulled=false;p.add(q);return q};
  const softT=K.tex(128,128,c=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)});
  const glow=(p,c,s,o=.8)=>{const m=new T.Sprite(new T.SpriteMaterial({map:softT,color:c,transparent:true,opacity:o,depthWrite:false,blending:T.AdditiveBlending,fog:false}));m.scale.setScalar(s);p.add(m);return m};
  const MAG='#ff2bd6', TEAL='#0fa7b3', RED='#ff5a2a', GOLD='#ffc53d', LIME='#5dff5a';
  const steel=M({color:'#b4babf',metalness:.8,roughness:.34}), dark=M({color:'#25272b',metalness:.5,roughness:.6}), grey=M({color:'#8f989e',metalness:.35,roughness:.6}), rubber=M({color:'#141416',roughness:.9}), conc=M({color:'#bdb6aa',roughness:.95}), yel=M({color:GOLD,roughness:.5,metalness:.2,emissive:GOLD,emissiveIntensity:.18});
  const glassD=M({color:'#10202c',metalness:.6,roughness:.12}), white=M({color:'#f4f1ea',roughness:.6}), magM=M({color:MAG,emissive:MAG,emissiveIntensity:1.0,roughness:.4,side:T.DoubleSide}), wheelM=M({color:'#9aa1a6',metalness:.85,roughness:.32,side:T.DoubleSide});
  const rock=await Q.surface('rocks_ground_02',[300,300]), pave0=await Q.surface('concrete_pavement_02',[1,1]), wood0=await Q.surface('wood_table_worn',[1,1]);
  const grassT=K.tex(512,512,c=>{c.fillStyle='#7cc25a';c.fillRect(0,0,512,512);for(let i=0;i<260;i++){const x=hash(i*3+1)*512,y=hash(i*5+2)*512,r=14+hash(i*7+3)*46;c.fillStyle=['rgba(96,170,70,.35)','rgba(150,210,90,.30)','rgba(70,150,66,.28)','rgba(190,220,110,.22)'][i%4];for(const dx of [-512,0,512])for(const dy of [-512,0,512]){c.beginPath();c.arc(x+dx,y+dy,r,0,7);c.fill()}}}); grassT.wrapS=grassT.wrapT=T.RepeatWrapping; grassT.repeat.set(36,36);
  const grassM=M({map:grassT,roughness:1}), bedM=M({...Q.again(rock,[1,1]),roughness:1,side:T.DoubleSide}), bedP=h=>[[-2.45,0],[2.45,0],[1.75,h],[-1.75,h]]; bedM.color.setRGB(1.18,1.14,1.10);
  const shad=a=>{Object.assign(K.sun.shadow.camera,{left:-a,right:a,top:a,bottom:-a,far:60});K.sun.shadow.camera.updateProjectionMatrix()};

  // ================================================================ the two routes.  Bp(s) = route B at length s from the tips: [x, z, heading]
  const G=.8, DX=4.4, RR=60, TH=10*D2, YS=.22, Y0=YS+.172, WR=.46, Z1=RR*Math.sin(TH), X1=RR*(1-Math.cos(TH)), LS=(DX-2*X1)/Math.sin(TH), Z2=Z1+LS*Math.cos(TH), Z3=Z2+Z1, LB=[RR*TH,LS,RR*TH];
  const Bp=s=>{if(s<=0)return [0,s,0]; if(s<LB[0]){const a=s/RR;return [RR*(1-Math.cos(a)),RR*Math.sin(a),a]} s-=LB[0]; if(s<LB[1])return [X1+s*Math.sin(TH),Z1+s*Math.cos(TH),TH]; s-=LB[1]; if(s<LB[2]){const a=TH-s/RR;return [DX-RR*(1-Math.cos(a)),Z3-RR*Math.sin(a),a]} return [DX,Z3+s-LB[2],0]};
  const off=(s,u)=>{const [x,z,a]=Bp(s);return [x+Math.cos(a)*u,z-Math.sin(a)*u]}, ptsB=(a,b,u,st=.5)=>{const r=[];for(let s=a;s<b-1e-6;s+=st)r.push(off(s,u));r.push(off(b,u));return r};
  // a shape (across, up) carried along a flat path of [x,z] points; wide(i) narrows it, col(j) colours corner j
  const sweep=(prof,pts,col,wide)=>{const n=pts.length,m=prof.length,pos=[],c=[],idx=[],uv=[],C=new T.Color();for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)];let tx=b[0]-a[0],tz=b[1]-a[1];const L=Math.hypot(tx,tz)||1;tx/=L;tz/=L;const k=wide?wide(i/(n-1)):1;prof.forEach(([u,v],j)=>{pos.push(pts[i][0]+tz*u*k,v,pts[i][1]-tx*u*k);uv.push((pts[i][0]+tz*u*k)*.5,(pts[i][1]-tx*u*k)*.5);C.set(col?col(j):'#ffffff');c.push(C.r,C.g,C.b)})}
    for(let i=0;i<n-1;i++)for(let j=0;j<m;j++){const a=i*m+j,b=i*m+(j+1)%m,d=a+m,e=b+m;idx.push(a,b,d,b,e,d)}
    const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(idx);g.computeVertexNormals();return g};
  const railP=[[-.07,0],[.07,0],[.07,.02],[.012,.035],[.012,.125],[.036,.137],[.036,.172],[-.036,.172],[-.036,.137],[-.012,.125],[-.012,.035],[-.07,.02]], railC=j=>j===6||j===7?'#e6eaee':j===5||j===8?'#8a7a6c':'#70492f';
  const railM=M({vertexColors:true,metalness:.72,roughness:.40,side:T.DoubleSide}), blP=[[-.036,0],[.036,0],[.036,.172],[-.036,.172]], blC=j=>j>1?'#ffd23f':'#b98a1e';
  const rail=(p,pts,o={})=>{const q=K.add(p,sweep(o.prof||railP,pts,o.col||railC,o.wide),o.m||railM,0,YS,0);q.castShadow=q.receiveShadow=true;return q};
  const GAP=.6, sX=LB[0]+(G+G*Math.cos(TH)-X1)/Math.sin(TH), zX=off(sX,-G)[1], sH=7.5, ZH=7.5, THROW=.14;

  // ================================================================ YD: the yard
  const YD=K.group(), SKY='kloofendal_48d_partly_cloudy_puresky'; await Q.place(SKY,{floor:false,radius:430,bright:1.10});
  { const gr=noSh(K.add(YD,new T.PlaneGeometry(900,900).rotateX(-H),grassM,0,0,60)); gr.receiveShadow=true; for(const [pts,h] of [[[[0,-120],[0,226]],.16],[ptsB(0,238,0,1),.165]]){const b=noSh(K.add(YD,sweep(bedP(h),pts),bedM));b.receiveShadow=true}
    // sleepers: route A, route B after the two have parted, long timbers where they share the ground
    const sa=[],sb=[]; for(let z=-118;z<226;z+=.62)if(z<-.3||z>26)sa.push([0,.12,z]); for(let s=27.2;s<238;s+=.62){const [x,z,a]=Bp(s);sb.push([x,.12,z,a])}
    many(YD,K.box(2.6,.2,.26,0),conc,sa); many(YD,K.box(2.6,.2,.26,0),conc,sb);
    for(let z=0;z<26.2;z+=.62){const xc=Bp(z/Math.cos(TH*.5))[0];K.add(YD,K.box(2.6+xc,.2,.26,0),conc,xc/2,.12,z)}
    // the rails that never move
    rail(YD,[[-G,-120],[-G,226]]); rail(YD,ptsB(-120,238,G,1));
    const cA=[[G,ZH],[G,zX-GAP]]; for(const d of [.6,1.2,1.8])cA.push([G+d*Math.sin(TH),zX-GAP+d*Math.cos(TH)]); rail(YD,cA);
    const cB=ptsB(sH,sX-GAP,-G,.5), eB=cB[cB.length-1]; for(const d of [.6,1.2,1.8])cB.push([eB[0],eB[1]+d]); rail(YD,cB);
    rail(YD,[[G,zX+.03],[G,226]]); rail(YD,ptsB(sX+.03,238,-G,1));
    // masts and the wire above both tracks
    const mz=[]; for(let z=-96;z<226;z+=34)if(z!==40)mz.push(z); many(YD,K.box(.24,7.6,.24,0),grey,mz.flatMap(z=>[[-3.5,3.8,z],[DX+3.6,3.8,z]])); many(YD,K.box(DX+7.4,.22,.22,0),grey,mz.map(z=>[DX/2+.05,7.5,z])); many(YD,K.box(.06,1.7,.06,0),grey,mz.flatMap(z=>[[0,6.55,z],[DX,6.55,z]]));
    for(const x of [0,DX])noSh(K.add(YD,K.box(.03,.03,346,0),dark,x,5.72,53));
    // the platform beside the second track, with a roof, lamps and benches
    const pm=M({...Q.again(pave0,[3,70]),roughness:.9}); pm.color.setRGB(1.1,1.06,.98); const PX=DX+1.72; K.add(YD,K.box(6.2,1.15,168,0),pm,PX+3.1,.575,132); noSh(K.add(YD,K.box(.28,.02,168,0),flat(GOLD),PX+.42,1.16,132));
    const col=[]; for(let z=66;z<200;z+=11)col.push(z); many(YD,K.cyl(.11,3.4,{seg:14}),white,col.map(z=>[PX+3.4,2.85,z])); K.add(YD,K.box(5.0,.16,140,0),M({color:'#e9573f',roughness:.6}),PX+3.2,4.62,132); K.add(YD,K.box(5.2,.5,.3,0),white,PX+3.2,4.3,62.2);
    many(YD,K.box(.5,.09,1.7,0),M({color:'#2f6fb0',roughness:.6}),col.map(z=>[PX+4.9,1.62,z+5])); many(YD,K.box(.45,.45,.1,0),dark,col.flatMap(z=>[[PX+4.9,1.38,z+4.3],[PX+4.9,1.38,z+5.7]]));
    YD.lamps=col.filter((_,i)=>i%2===0).map(z=>{const g=glow(YD,'#ffe2a8',2.2,.35);g.position.set(PX+3.2,4.35,z+2);return g});
    // far away: a line of hills and trees all round
    const ht=K.tex(2048,128,c=>{c.clearRect(0,0,2048,128);for(const [col,base,amp,f] of [['#9db9c4',70,26,.006],['#7fa596',88,20,.013],['#5f8f70',104,12,.031]]){c.fillStyle=col;c.beginPath();c.moveTo(0,128);for(let x=0;x<=2048;x+=4)c.lineTo(x,base-amp*(.5+.5*Math.sin(x*f*2*PI/ (2048*f/Math.round(2048*f/ (2*PI)) ) ))*(.6+.4*Math.sin(x*.0307))-3*Math.sin(x*.21));c.lineTo(2048,128);c.fill()}});
    const hm=new T.MeshBasicMaterial({map:ht,transparent:true,side:T.BackSide,toneMapped:false,fog:false,depthWrite:false}); const hl=noSh(K.add(YD,new T.CylinderGeometry(400,400,46,96,1,true),hm,0,22,60)); hl.renderOrder=-1; YD.hm=hm; }

  // ================================================================ SW: the points.  points(k, short) k 0 = straight on, 1 = turned off to +x; short = how many metres the closing tip stops early
  const SW=K.group(YD), wide=q=>lerp(.12,1,ss(1-q,0,.45));
  const xc=s=>Bp(s)[0], bl=q=>lerp(.12,1,ss(q,0,.45));                       // q = 0 at the tip
  const lpts=[],rpts=[]; for(let i=0;i<=30;i++){const q=i/30,s=q*sH,o=off(s,-G);lpts.push([-G+Math.max(o[0]+G,.038+.036*bl(q)),o[1]]);rpts.push([G+Math.min(0,xc(s)-.038-.036*bl(q)),s])}
  const mkBlade=pts=>{const hp=pts[pts.length-1],g=K.group(SW,hp[0],0,hp[1]);const q=K.add(g,sweep(blP,pts.map(p=>[p[0]-hp[0],p[1]-hp[1]]),blC,x=>bl(x)),railM,0,YS,0);q.castShadow=q.receiveShadow=true;g.L=Math.hypot(pts[0][0]-hp[0],pts[0][1]-hp[1]);return g};
  const BLL=mkBlade(lpts), BLR=mkBlade(rpts);
  const BAR=K.group(SW); K.add(BAR,K.box(1.62,.035,.09,0),dark,0,YS+.018,.30); K.add(BAR,K.cyl(.026,3.0,{axis:'x',seg:14}),steel,-1.45,YS+.06,.30); for(const x of [-.72,.72])K.add(BAR,K.box(.10,.09,.12,0),grey,x,YS+.045,.30);
  const NOTCH=K.add(BAR,K.box(.16,.07,.05,0),dark,-1.28,YS+.06,.355);
  { const mb=K.group(SW,-2.55,0,.30); K.add(mb,K.box(1.05,.36,.62,.03),grey,0,.30,0); K.add(mb,K.box(1.09,.05,.66,.02),M({color:'#6f7a80',metalness:.4,roughness:.5}),0,.50,0); for(const z of [-.2,.2])K.add(mb,K.cyl(.03,.22,{axis:'x',seg:10}),dark,-.62,.24,z); K.add(mb,K.box(.18,.10,.02,0),yel,.2,.36,.315); K.add(mb,K.box(1.3,.12,.9,0),conc,0,.06,0); SW.motor=mb; SW.lamp=glow(mb,LIME,.5,0); SW.lamp.position.set(.2,.36,.36); }
  const BOLT=K.add(SW,K.box(.055,.055,.26,.008),M({color:GOLD,emissive:GOLD,emissiveIntensity:.5,roughness:.4,metalness:.3}),-1.28,YS+.06,.62); K.add(SW,K.box(.12,.07,.30,0),grey,-1.28,YS+.03,.72);
  const PEB=K.add(SW,new T.IcosahedronGeometry(.011,1),M({color:'#8b7f70',roughness:.95,flatShading:true}),-G+.047,YS+.155,.16); PEB.scale.set(1,1.25,1.5);
  const RUL=K.group(SW,-G+.043,YS+.172,.10); { const rt=K.tex(64,256,c=>{c.clearRect(0,0,64,256);c.fillStyle='rgba(120,255,240,.95)';c.fillRect(29,0,6,256);for(let y=8;y<256;y+=16){c.fillRect(y%64===8?6:16,y,y%64===8?52:32,3)}}); const m=new T.MeshBasicMaterial({map:rt,transparent:true,toneMapped:false,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending}); RUL.p=noSh(K.add(RUL,new T.PlaneGeometry(.045,.18).rotateY(H),m,0,0,0)); RUL.g=glow(RUL,'#78fff0',.16,.0); }
  const PHONE=K.group(SW); K.add(PHONE,K.box(.072,.009,.150,.004),M({color:'#15171c',roughness:.3,metalness:.5})); noSh(K.add(PHONE,new T.PlaneGeometry(.064,.140).rotateX(-H),flat('#9fd0ff'),0,.0052,0)); PHONE.rotation.y=H; PHONE.visible=false;
  const points=(k,short=0)=>{const kl=Math.min(k,1-short/THROW);BLL.rotation.y=-(1-kl)*THROW/BLL.L;BLR.rotation.y=k*THROW/BLR.L;BAR.position.x=.07-THROW*kl};
  const bolt=v=>{BOLT.position.z=lerp(.62,.42,v)};                                 // v 1 = home in its notch

  // ================================================================ FR: the extra rails opposite the crossing, and the signal
  const chM=M({vertexColors:true,metalness:.6,roughness:.45,emissive:GOLD,emissiveIntensity:0,side:T.DoubleSide});
  { const a=ptsB(sX-2.4,sX+2.4,G-.105,.4); a[0]=off(sX-2.4,G-.17); a[a.length-1]=off(sX+2.4,G-.17); rail(YD,a,{m:chM}); rail(YD,[[-G+.17,zX-2.4],[-G+.105,zX-2.0],[-G+.105,zX+2.0],[-G+.17,zX+2.4]],{m:chM}); }
  const SG=K.group(YD,-3.1,0,21); K.add(SG,K.cyl(.07,5.6,{seg:14}),grey,0,2.8,0); K.add(SG,K.box(.62,1.5,.36,.05),dark,0,5.5,0); K.add(SG,K.box(.9,.06,.5,0),grey,0,4.1,0);
  const lampR=flat('#ff2a1a'), lampG=flat('#2bff5e'); for(const [m,y] of [[lampR,5.86],[lampG,5.16]]){noSh(K.add(SG,K.cyl(.14,.05,{axis:'z',seg:24}),m,0,y,-.2));K.add(SG,K.cyl(.17,.26,{axis:'z',seg:20}),dark,0,y+.02,-.30).scale.set(1,1,1)}
  SG.r=glow(SG,'#ff3a22',2.2,.9); SG.r.position.set(0,5.86,-.36); SG.g=glow(SG,'#38ff6a',2.2,0); SG.g.position.set(0,5.16,-.36);
  const signal=g=>{lampR.color.set('#ff2a1a').multiplyScalar(lerp(1,.10,g));lampG.color.set('#2bff5e').multiplyScalar(lerp(.08,1,g));SG.r.material.opacity=.9*(1-g);SG.g.material.opacity=.95*g};
  // ================================================================ TR: the train.  train(S) puts the loco's nose at length S of route B
  const TR=K.group(), CARS=[], FLR=Y0+1.18, bodyM=c=>M({color:c,roughness:.42,metalness:.25}), roofM=M({color:'#dfe3e6',roughness:.5,metalness:.3});
  const treadG=K.lathe([[.09,-.075],[.455,-.075],[.46,-.055],[.46,.054],[.09,.054]],44).rotateZ(-H), rimG=K.lathe([[.455,.050],[.488,.054],[.502,.068],[.497,.084],[.455,.088]],44).rotateZ(-H), hubG=K.cyl(.15,.24,{axis:'x',seg:20});
  const wset=(p,z,rimM)=>{const g=K.group(p,0,Y0+WR,z);for(const s of [-1,1]){const w=K.group(g,s*(G+.011),0,0);w.scale.x=-s;K.add(w,treadG,wheelM);K.add(w,rimG,s<0&&rimM?rimM:wheelM);K.add(g,hubG,dark,s*(G+.011),0,0)}K.add(g,K.cyl(.078,1.7,{axis:'x',seg:16}),steel);return g};
  const bogie=(p,z,rimM)=>{const b=K.group(p,0,0,z);b.sets=[wset(b,1.28,rimM),wset(b,-1.28)];for(const s of [-1,1]){K.add(b,K.box(.13,.24,3.5,.03),dark,s*1.03,Y0+WR+.02,0);for(const z2 of [-.55,.55])K.add(b,K.cyl(.09,.26,{seg:14}),yel,s*1.03,Y0+WR+.27,z2)}K.add(b,K.box(2.2,.16,.5,.03),dark,0,Y0+WR+.05,0);return b};
  const coach=(len,c1)=>{const g=K.group(TR),b=K.group(g);b.shell=K.add(b,K.box(3.04,2.78,len,.26),bodyM(c1),0,FLR+1.39,0);K.add(b,K.box(2.7,.22,len-.5,.1),roofM,0,FLR+2.82,0);
    const wz=[];for(let z=-len/2+2.2;z<len/2-2;z+=1.72)wz.push(z);many(b,K.box(.03,.78,1.22,0),glassD,wz.flatMap(z=>[[-1.525,FLR+1.72,z],[1.525,FLR+1.72,z]]));
    for(const s of [-1,1]){K.add(b,K.box(.02,.17,len-.2,0),white,s*1.528,FLR+1.08,0);K.add(b,K.box(.02,.08,len-.2,0),yel,s*1.528,FLR+.86,0);for(const e of [-1,1])K.add(b,K.box(.03,1.95,.82,0),M({color:'#0a6f78',roughness:.5}),s*1.526,FLR+1.05,e*(len/2-1.0))}
    K.add(b,K.box(2.2,.5,len*.42,.05),dark,0,FLR-.3,0);for(const e of [-1,1])K.add(b,K.box(1.2,2.1,.5,.08),rubber,0,FLR+1.1,e*(len/2+.12));
    const c={g,body:b,bc:len/2-3.45,len};c.b=[bogie(g,c.bc),bogie(g,-c.bc)];CARS.push(c);return c};
  const loco=()=>{const len=19,g=K.group(TR),b=K.group(g);b.shell=K.add(b,K.box(3.04,2.9,len,.42),bodyM(RED),0,FLR+1.45,0);K.add(b,K.box(2.6,.2,len-1.5,.08),roofM,0,FLR+2.95,0);b.hl=[];
    for(const e of [-1,1]){K.add(b,K.box(2.5,.95,.06,.03),glassD,0,FLR+2.0,e*(len/2-.02),-e*.12,0,0);K.add(b,K.box(3.06,.5,.5,.05),yel,0,FLR+.42,e*(len/2-.23));for(const s of [-1,1]){noSh(K.add(b,K.cyl(.15,.06,{axis:'z',seg:20}),flat('#fff6d8'),s*.95,FLR+.95,e*(len/2+.005)));if(e>0){const gl=glow(b,'#fff1c4',1.6,.75);gl.position.set(s*.95,FLR+.95,len/2+.14);b.hl.push(gl)}}}
    for(const s of [-1,1]){K.add(b,K.box(.02,.75,1.0,0),glassD,s*1.528,FLR+2.0,len/2-1.5);K.add(b,K.box(.02,.22,len-.6,0),white,s*1.528,FLR+1.25,0);many(b,K.box(.03,.9,.12,0),dark,[...Array(16)].map((_,i)=>[s*1.53,FLR+1.95,-5+i*.5]))}
    const pg=K.group(b,0,FLR+3.05,-2);K.add(pg,K.tube([[0,0,-.9],[0,.62,0],[0,1.06,-.7]],.03,20),dark);K.add(pg,K.box(1.5,.05,.28,0),dark,0,1.08,-.7);K.add(pg,K.box(.9,.12,1.6,.02),grey,0,.02,0);
    const c={g,body:b,bc:5.9,len};c.b=[bogie(g,c.bc,magM),bogie(g,-c.bc)];CARS.push(c);return c};
  const LOCO=loco(); for(let i=0;i<6;i++)coach(21.4,TEAL);
  const glassy=(m,a,b,p)=>{const q=m.clone();q.transparent=true;q.depthWrite=false;q.side=T.DoubleSide;q.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`{float fr=pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),${p.toFixed(2)});diffuseColor.a=mix(${a.toFixed(3)},${b.toFixed(3)},fr);}\n#include <opaque_fragment>`)};q.customProgramCacheKey=()=>'glassy'+a+b+p;return q};
  CARS.forEach(c=>{c.solid=c.body.shell.material;c.glass=glassy(c.solid,.10,.95,1.5)}); const ghost=k=>CARS.forEach(c=>{c.body.shell.material=k?c.glass:c.solid;c.body.shell.renderOrder=k?4:0});
  const RIMG=glow(TR,MAG,1.5,.55);
  const place=(c,s)=>{const a=Bp(s+c.bc),b=Bp(s-c.bc),yw=Math.atan2(a[0]-b[0],a[1]-b[1]),d=Math.hypot(a[0]-b[0],a[1]-b[1])/2;c.g.position.set((a[0]+b[0])/2,0,(a[1]+b[1])/2);c.g.rotation.y=yw;c.b[0].position.z=d;c.b[1].position.z=-d;c.b[0].rotation.y=a[2]-yw;c.b[1].rotation.y=b[2]-yw;c.b.forEach(q=>q.sets.forEach(x=>x.rotation.x=s/WR))};
  const rimAt=S_=>{const [x,z,a]=Bp(S_-LOCO.len/2+LOCO.bc+1.28);return [x-Math.cos(a)*(G+.011),Y0+WR,z+Math.sin(a)*(G+.011)]};
  const train=(S_,o={})=>{let s=S_-LOCO.len/2;place(LOCO,s);s-=LOCO.len/2+.6;CARS.slice(1).forEach(c=>{s-=c.len/2;place(c,s);s-=c.len/2+.7});const r=rimAt(S_);RIMG.position.set(r[0]-.12,r[1]-.15,r[2]);RIMG.material.opacity=o.glow??.5;RIMG.scale.setScalar(o.gs||1.5);magM.emissiveIntensity=o.rim??1.1;ghost(o.ghost||0);LOCO.body.hl.forEach(g=>g.material.opacity=o.hl??.75)};

  // ================================================================ CAB: the driver's cab in the nose of the loco (its floor is y = 0 here).  Kavita sits on the +x side, the lever is at her right hand
  const CAB=K.group(LOCO.body,0,FLR+.04,0), cabM=M({color:'#d9d4c8',roughness:.8}), deskM=M({color:'#39404a',roughness:.6,metalness:.3});
  { K.add(CAB,K.box(2.9,.06,2.6,0),M({color:'#4a4f56',roughness:.9}),0,-.03,8.1); K.add(CAB,K.box(2.7,.30,.7,.06),deskM,0,1.0,9.0,-.28,0,0); K.add(CAB,K.box(2.7,.86,.12,0),deskM,0,.45,9.28);
    for(const x of [-1.42,1.42])K.add(CAB,K.box(.09,1.0,.1,0),cabM,x,1.95,9.38); K.add(CAB,K.box(.06,1.0,.08,0),cabM,0,1.95,9.40); K.add(CAB,K.box(2.92,.16,.5,0),cabM,0,2.55,9.2); K.add(CAB,K.box(2.92,.06,2.5,0),cabM,0,2.62,8.1);
    for(const s of [-1,1]){K.add(CAB,K.box(.06,.98,2.5,0),cabM,s*1.44,.49,8.1);K.add(CAB,K.box(.06,.3,2.5,0),cabM,s*1.44,2.45,8.1);K.add(CAB,K.box(.06,1.3,.12,0),cabM,s*1.44,1.65,6.9)}
    const seatM=M({color:'#27496d',roughness:.7}); K.add(CAB,K.box(.5,.1,.5,.04),seatM,.55,.42,7.98); K.add(CAB,K.box(.5,.8,.1,.04),seatM,.55,.86,7.70); K.add(CAB,K.cyl(.05,.4,{seg:10}),dark,.55,.2,7.98);
    K.add(CAB,K.box(.26,.84,.42,.03),deskM,.13,.42,8.42); CAB.lev=K.group(CAB,.13,.84,8.42); K.add(CAB.lev,K.cyl(.02,.28,{seg:10}),steel,0,.14,0); K.add(CAB.lev,new T.SphereGeometry(.05,16,12),M({color:'#e23b2e',roughness:.4}),0,.30,0);
    many(CAB,K.cyl(.075,.02,{axis:'z',seg:20}),flat('#bfe6ff'),[[.55,1.215,9.14,0,1.25,-1.85],[.86,1.215,9.14,0,1.25,-1.85],[-.5,1.215,9.14,0,1.25,-1.85],[-.82,1.215,9.14,0,1.25,-1.85]]).castShadow=false;
    CAB.gw=noSh(K.add(CAB,new T.TorusGeometry(.19,.016,10,40),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0,toneMapped:false,depthWrite:false}),.58,1.08,8.52,-.5,0,0)); }
  const KV=await HP.person('Female_Adult_09',CAB,{at:[.55,0,7.96],yaw:0,move:'f_sit_chair_idle_neutral_01',phase:1.3});

  // ================================================================ WS: one wheel set on a bright stage (line 2)
  const WS=K.group(); { const sl=M({...Q.again(rock,[3,4]),roughness:1}); sl.color.setRGB(1.2,1.1,.96); K.add(WS,K.box(3.8,.3,4.8,.05),sl,0,-.15,0); WS.tr=K.group(WS); many(WS.tr,K.box(2.6,.2,.26,0),conc,[-1.86,-1.24,-.62,0,.62,1.24,1.86].map(z=>[0,.12,z])); for(const s of [-1,1])rail(WS.tr,[[s*G,-2.3],[s*G,2.3]]);
    WS.set=wset(WS.tr,0,magM); WS.halo=glow(WS.tr,MAG,1.2,0); WS.halo.position.set(-G+.08,Y0,0.05); noSh(K.add(WS,new T.CircleGeometry(9,64).rotateX(-H),flat('#c9f0ff'),0,-.30,0)); }

  // ================================================================ CR: the control room (line 3).  The wall shows a yard as glowing lines; route(k) moves the lit way from straight on (green) to the side (magenta)
  const CR=K.group(), PW=7.2, PH_=3.2;
  { K.add(CR,K.box(12,5,.2,0),M({color:'#0d1b2e',roughness:.8}),0,2.5,-3.2); noSh(K.add(CR,new T.PlaneGeometry(14,10).rotateX(-H),M({color:'#18222f',roughness:.55,metalness:.25}),0,0,1)).receiveShadow=true;
    const pt=K.tex(1440,640,c=>{c.fillStyle='#071320';c.fillRect(0,0,1440,640);c.strokeStyle='rgba(60,120,170,.25)';c.lineWidth=1;for(let x=0;x<1440;x+=40){c.beginPath();c.moveTo(x,0);c.lineTo(x,640);c.stroke()}for(let y=0;y<640;y+=40){c.beginPath();c.moveTo(0,y);c.lineTo(1440,y);c.stroke()}
      c.lineCap='round';c.lineWidth=9;c.strokeStyle='#2fd3ff';const L=(a,b)=>{c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke()};L([60,400],[1380,400]);L([60,240],[1380,240]);L([420,400],[640,240]);L([880,240],[1080,120]);L([1080,120],[1380,120]);L([200,520],[1380,520]);L([760,400],[900,520]);
      c.fillStyle='#ffd34d';for(const [x,y] of [[300,400],[980,400],[500,240],[1200,240],[1200,120],[500,520]]){c.beginPath();c.arc(x,y,9,0,7);c.fill()}});
    noSh(K.add(CR,new T.PlaneGeometry(PW,PH_),new T.MeshBasicMaterial({map:pt,toneMapped:false}),0,2.55,-3.08)); K.add(CR,K.box(PW+.3,PH_+.3,.1,.03),M({color:'#1d2a3d',roughness:.5,metalness:.4}),0,2.55,-3.16);
    const u=(x,y)=>[(x/1440-.5)*PW,2.55+(.5-y/640)*PH_], seg=(a,b,c,w=.075)=>{const p=u(...a),q=u(...b),d=Math.hypot(q[0]-p[0],q[1]-p[1]);return noSh(K.add(CR,new T.PlaneGeometry(d+w,w),new T.MeshBasicMaterial({color:c,toneMapped:false,transparent:true}),(p[0]+q[0])/2,(p[1]+q[1])/2,-3.06,0,0,Math.atan2(q[1]-p[1],q[0]-p[0])))};
    CR.st=[seg([60,400],[1380,400],'#7dffb0')]; CR.tu=[seg([60,400],[420,400],MAG),seg([420,400],[640,240],MAG),seg([640,240],[1380,240],MAG)]; CR.dot=glow(CR,MAG,1.1,0); CR.dot.position.set(...u(530,320),-2.9);
    K.add(CR,K.box(3.4,.08,1.1,.02),M({color:'#233247',roughness:.5,metalness:.3}),0,.78,-.9); K.add(CR,K.box(3.2,.74,.06,0),M({color:'#1a2636',roughness:.7}),0,.39,-1.4); K.add(CR,K.box(3.0,.05,.5,.01),dark,0,.86,-1.05,-.32,0,0);
    const bt=[];for(let i=0;i<14;i++)bt.push([-1.3+i*.2,.90,-1.0]); many(CR,K.cyl(.035,.03,{seg:14}),flat('#ffffff'),bt,i=>['#35e0ff','#ffd34d','#7dffb0','#ff7a59'][i%4]).castShadow=false;
    CR.btnM=flat('#7a1466'); CR.btn=K.add(CR,K.cyl(.06,.05,{seg:20}),CR.btnM,.38,.845,-.62); CR.bg=glow(CR,MAG,.6,0); CR.bg.position.set(.38,.92,-.62); K.add(CR,K.box(.5,.08,.5,.04),dark,0,.44,.08); K.add(CR,K.box(.5,.6,.08,.04),dark,0,.8,.34); CR.l1=new T.PointLight('#35c8ff',6,9,1.6); CR.l1.position.set(0,2.6,-1.6); CR.add(CR.l1); CR.l2=new T.PointLight(MAG,0,6,1.6); CR.l2.position.set(.4,1.4,-.5); CR.add(CR.l2); }
  const OP=await HP.person('Male_Adult_10',CR,{at:[0,0,.06],yaw:180,move:'m_sit_chair_idle_neutral_01',phase:.7});
  const route=k=>{CR.st.forEach(m=>m.material.opacity=1-k);CR.tu.forEach(m=>m.material.opacity=k);CR.dot.material.opacity=.9*k};

  // ================================================================ CO: a window seat inside a coach (lines 11 and 12); OUT = the land outside, slide(d) moves it past
  const CO=K.group(), OUT=K.group(CO);
  { const wallM=M({color:'#d3e6e8',roughness:.7}), seatM=M({color:'#2d6fb5',roughness:.65}), tabM=M({...Q.again(wood0,[1,1]),roughness:.6});
    K.add(CO,K.box(.12,1.0,7,0),wallM,1.5,.5,0); K.add(CO,K.box(.12,.75,7,0),wallM,1.5,2.3,0); for(const z of [-3.1,-1.03,1.03,3.1])K.add(CO,K.box(.14,1.0,.22,.03),wallM,1.5,1.45,z); for(const z of [-2.06,0,2.06])for(const y of [1.22,1.5,1.78])K.add(CO,K.cyl(.011,1.86,{axis:'z',seg:8}),steel,1.47,y,z);
    K.add(CO,K.box(3.3,.08,7,0),M({color:'#5d6670',roughness:.8}),0,-.04,0); K.add(CO,K.box(3.3,.08,7,0),wallM,0,2.64,0); K.add(CO,K.box(.1,2.7,7,0),wallM,-1.55,1.3,0);
    for(const [z,ry] of [[-1.05,0],[1.05,PI]]){const b=K.group(CO,.55,0,z);b.rotation.y=ry;K.add(b,K.box(1.8,.12,.62,.05),seatM,0,.41,0);K.add(b,K.box(1.8,.8,.12,.05),seatM,0,.9,-.32);K.add(b,K.box(1.8,.38,.06,0),M({color:'#8b97a3',roughness:.7}),0,.19,-.28)}
    K.add(CO,K.box(.5,.04,.6,.015),tabM,1.16,.82,0); K.add(CO,K.cyl(.015,.5,{seg:8}),steel,1.3,.57,0,0,0,.5);
    CO.cup=K.group(CO,1.12,.84,.08); noSh(K.add(CO.cup,K.cyl(.036,.1,{r2:.042,seg:24}),new T.MeshPhysicalMaterial({color:'#ffffff',transparent:true,opacity:.30,roughness:.05,depthWrite:false}),0,.05,0)); CO.tea=K.add(CO.cup,K.cyl(.032,.07,{r2:.037,seg:24}),M({color:'#b5651d',roughness:.3}),0,.037,0); CO.steam=[0,1,2].map(()=>glow(CO.cup,'#ffffff',.09,0));
    const g2=grassT.clone(); g2.repeat.set(16,60); g2.needsUpdate=true; noSh(K.add(OUT,new T.PlaneGeometry(406,1500).rotateX(-H),M({map:g2,roughness:1}),197,-1.3,350)).receiveShadow=true;
    const wob=(k,z)=>5.0+k*4.4+1.9*Math.sin(z*.021+k*1.7)*ss(Math.sin(z*.013+k),-.2,.9)+(k>1?2.0*Math.sin(z*.016+k*.6):0), sl=[];
    for(let k=0;k<5;k++){const pc=[];for(let z=-200;z<=900;z+=3)pc.push([wob(k,z),z]); const bd=noSh(K.add(OUT,sweep(bedP(.16+.003*k),pc),bedM,0,-1.3,0)); bd.receiveShadow=true; for(const s of [-1,1])rail(OUT,pc.map(([x,z])=>[x+s*G,z])).position.y=-1.3+.2; for(let z=-200;z<900;z+=.62)sl.push([wob(k,z),-1.3+.12,z])}
    many(OUT,K.box(2.6,.2,.26,0),conc,sl).castShadow=false;
    const mz=[];for(let z=-190;z<900;z+=42)mz.push(z); many(OUT,K.box(.24,7.4,.24,0),grey,mz.map(z=>[7.2,2.4,z])); many(OUT,K.box(.24,7.4,.24,0),grey,mz.map(z=>[29,2.4,z+20]));
    CO.sun=glow(CO,'#ffc778',110,.9); CO.sun.position.set(267,82,194); CO.sun2=glow(CO,'#fff1d2',30,1); CO.sun2.position.set(265,81,193);
    for(const [x,y,z,c,w,h2,d] of [[.55,.62,1.12,'#e94f37',.46,.30,.3],[1.28,.93,-.2,'#2f8fe0',.07,.2,.07]])K.add(CO,K.box(w,h2,d,.03),M({color:c,roughness:.6}),x,y,z); for(const z of [-3.02,-1.1,1.1,3.02])K.add(CO,K.box(.03,.9,.16,.01),M({color:'#ff9a3c',roughness:.8}),1.42,1.47,z); }
  const SL=await HP.person('Male_Adult_07',CO,{at:[.98,0,-1.0],yaw:0,move:'m_sit_chair_idle_neutral_01',phase:2.1});
  const slide=d=>{OUT.position.z=110-d};
  // ================================================================ things every shot shares: lamps, sparks, dust, light drawn on the ground, the measuring light
  NOTCH.position.x=-1.21; CR.btn.position.z=CR.bg.position.z=-.48; K.add(CAB,K.box(2.9,2.62,.08,0),cabM,0,1.31,6.1); K.add(CAB,K.box(2.9,.06,.8,0),M({color:'#4a4f56',roughness:.9}),0,-.03,6.45); K.add(CAB,K.box(2.92,.06,.8,0),cabM,0,2.62,6.45); for(const s of [-1,1])K.add(CAB,K.box(.06,2.62,.8,0),cabM,s*1.44,1.31,6.45);
  many(CAB,K.cyl(.024,.02,{seg:12}),flat('#ffffff'),[...Array(14)].map((_,i)=>{const z0=i%2?-.15:.08;return [(i<9?-1.15+i*.11:.98+(i-9)*.09),1.156+.276*z0,8.959+.961*z0,0,1,-.28]}),i=>['#ff5a2a','#ffd34d','#7dffb0','#35e0ff'][i%4]).castShadow=false;
  { const scr=K.tex(256,160,c=>{c.fillStyle='#06121f';c.fillRect(0,0,256,160);for(let i=0;i<9;i++){c.fillStyle=['#35e0ff','#7dffb0','#ffd34d','#ff5bea'][i%4];c.fillRect(14,14+i*15,40+hash(i+3)*170,7)}}); for(const [x,z,ry] of [[-1.0,-1.15,.25],[-.38,-1.22,.05],[1.0,-1.12,-.3]])noSh(K.add(CR,K.box(.52,.34,.03,0),flat('#ffffff',{map:scr}),x,1.08,z,-.18,ry,0)); const h2=noSh(K.add(CO,new T.CylinderGeometry(400,400,46,96,1,true),YD.hm,0,20,0)); h2.renderOrder=-1; }
  for(const a of [0,2.09,4.19])noSh(K.add(CAB.gw,K.box(.36,.012,.012,0),CAB.gw.material,0,0,0,0,0,a));
  const xray=()=>LOCO.body.children.forEach(c=>{if(c!==LOCO.body.shell&&c!==CAB&&c.material!==yel)c.visible=false});
  LOCO.ext=LOCO.body.children.filter(c=>c!==CAB);
  const PL=[0,1,2,3].map(()=>{const p=new T.PointLight('#fff',0,9,1.6);S.add(p);return p}), lit=(i,c,v,x,y,z,d=9)=>{PL[i].color.set(c);PL[i].intensity=v;PL[i].position.set(x,y,z);PL[i].distance=d};
  const SPK=new T.InstancedMesh(K.box(.006,.006,.05,0),flat('#ffd27a',{fog:false}),150); SPK.frustumCulled=false; S.add(SPK); let sk=0; const sA=new T.Matrix4(), sQ=new T.Quaternion();
  const sparks=(t,a,b,[x,y,z],{n=70,v=2.2,size=1,side=[1,0,0]}={})=>{for(let i=0;i<n&&sk<150;i++){const life=.28+.25*hash(i+2),per=life+.05,tt=t-a-hash(i*3)*per,c=Math.floor(tt/per),q=tt-c*per,t0=a+hash(i*3)*per+c*per;if(tt<0||t0>b||q>life)continue;const r=j=>hash(i*17+c*31+j)-.5,d=V(side[0]*.7+r(1)*1.5,.5+r(2)*1.6,side[2]*.7+r(3)*1.5).multiplyScalar(v),p=V(x+d.x*q,y+d.y*q-4.9*q*q,z+d.z*q),vel=V(d.x,d.y-9.8*q,d.z).normalize();sQ.setFromUnitVectors(V(0,0,1),vel);const s=size*(1-q/life*.7);SPK.setMatrixAt(sk++,sA.compose(p,sQ,V(s,s,s)))}};
  const FX=K.group(), DU=[...Array(16)].map(()=>{const m=new T.Sprite(new T.SpriteMaterial({map:softT,color:'#e6d8bd',transparent:true,opacity:0,depthWrite:false,fog:false}));FX.add(m);return m}); let du=0;
  const dust=(t,t0,[x,y,z],{n=5,life=1.1,r=.5,rise=.5,drift=[0,0,0],o=.45,id=0}={})=>{for(let i=0;i<n&&du<16;i++){const q=(t-t0-i*.05)/life;if(q<=0||q>=1)continue;const m=DU[du++],a=hash(id*13+i*7+1)*6.28,rr=r*(.3+.7*hash(id*5+i*3+2))*ss(q,0,.5);m.position.set(x+Math.cos(a)*rr+drift[0]*q,y+rise*q*(.5+hash(i+id)),z+Math.sin(a)*rr+drift[2]*q);m.scale.setScalar((.25+.9*q)*r*1.6);m.material.opacity=o*Math.sin(Math.PI*Math.min(1,q*1.15))*(1-q*.3)}};
  const strip=(pts,w,c,y)=>{const m=noSh(K.add(YD,sweep([[-w/2,0],[w/2,0]],pts),new T.MeshBasicMaterial({color:c,transparent:true,opacity:0,toneMapped:false,depthWrite:false,side:T.DoubleSide,fog:false}),0,y,0));m.receiveShadow=false;m.renderOrder=3;return m};
  const ribA=strip([[0,-40],[0,110]],.55,'#6dffb0',YS+.012), ribB=strip(ptsB(0,112,0,.5),.55,MAG,YS+.014), lineA=[strip([[G,4],[G,zX-GAP]],.075,GOLD,Y0+.004),strip([[G,zX+.03],[G,26]],.075,GOLD,Y0+.004)], lineB=[strip(ptsB(4,sX-GAP,-G,.4),.075,MAG,Y0+.005),strip(ptsB(sX+.03,26,-G,.4),.075,MAG,Y0+.005)], lines=(a,b=a)=>{lineA.forEach(m=>m.material.opacity=a);lineB.forEach(m=>m.material.opacity=b)};
  const CAPS=[[G,zX-GAP,0],[...off(sX-GAP,-G),TH]].map(([x,z,ry])=>noSh(K.add(YD,K.box(.09,.19,.012,0),flat(GOLD,{transparent:true,opacity:0}),x,YS+.09,z,0,ry,0)));
  const GAU=K.group(SW,-G+.02,Y0+.05,.015); { const gt=K.tex(256,48,c=>{c.clearRect(0,0,256,48);c.fillStyle='rgba(120,255,240,.95)';c.fillRect(0,21,256,6);for(let x=4;x<256;x+=12)c.fillRect(x,x%48===4?4:12,3,x%48===4?40:24)});
    GAU.p=noSh(K.add(GAU,new T.PlaneGeometry(.26,.05),new T.MeshBasicMaterial({map:gt,transparent:true,toneMapped:false,side:T.DoubleSide,depthWrite:false,blending:T.AdditiveBlending,fog:false}))); GAU.dot=glow(GAU,'#aefff5',.07,.95); GAU.g=glow(GAU,'#78fff0',.5,.25); }
  const RING=noSh(K.add(YD,new T.TorusGeometry(.46,.018,10,64).rotateX(H),flat(GOLD,{transparent:true,opacity:0,fog:false,depthWrite:false}),G,Y0+.03,zX-.3));
  const PB=K.group(SW,G-.113,Y0+.05,.02); noSh(K.add(PB,K.box(.142,.008,.010,0),flat(MAG))); for(const s of [-1,1])noSh(K.add(PB,K.box(.008,.05,.010,0),flat(MAG),s*.071,0,0)); glow(PB,MAG,.3,.12); PHONE.position.set(G-.107,YS+.0055,.02); PHONE.scale.z=.93;
  const SHF=K.group(CO); { const sm=new T.MeshBasicMaterial({color:'#ffe2ac',transparent:true,opacity:.075,depthWrite:false,blending:T.AdditiveBlending,side:T.DoubleSide,toneMapped:false,fog:false});
    for(const z0 of [-2.06,0,2.06])for(const dz of [-.62,0,.62]){const g=new T.BufferGeometry(),x0=1.44,x1=-.95,w=x0-x1,z=z0+dz; g.setAttribute('position',new T.Float32BufferAttribute([x0,1.9,z, x0,1.02,z, x1,1.02-w*.314,z-w*.714, x1,1.9-w*.314,z-w*.714],3)); g.setIndex([0,1,2,0,2,3]); noSh(K.add(SHF,g,sm)).receiveShadow=false} }
  const shad2=a=>shad(a), HAZE='#d3e9f6', day=(at,{u=.42,light=1.12,from=[-6,9,-5],sun=1,area=9,near=120,far=520,tint=[.88,.98,1.12],colour,haze=HAZE}={})=>{Q.use(SKY,u,at,{light,from,sun,tint,colour});shad(area);S.fog=new T.Fog(haze,near,far)};
  const spin=d=>CARS.forEach(c=>c.b.forEach(q=>q.sets.forEach(x=>x.rotation.x=d/WR)));
  const S0=-60, CZ=S0-LOCO.len/2, CY=FLR+.04, cw=(x,y,z)=>[x,y+CY,z+CZ];
  const reset=()=>{YD.position.set(0,0,0);OUT.position.x=0;ghost(0);LOCO.ext.forEach(c=>c.visible=true);CAB.visible=false;PHONE.visible=PB.visible=GAU.visible=PEB.visible=RUL.visible=false;RING.material.opacity=0;RING.scale.setScalar(1);[ribA,ribB,...lineA,...lineB,...CAPS].forEach(m=>m.material.opacity=0);chM.emissiveIntensity=0;du=0;DU.forEach(m=>m.material.opacity=0);SW.lamp.material.opacity=0;SW.motor.position.set(-2.55,0,.30);PL.forEach(p=>p.intensity=0);CAB.gw.material.opacity=0;bolt(0);SG.r.scale.setScalar(2.2);SG.g.scale.setScalar(2.2)};
  const shots=[], shot=(at,show,cam,play)=>shots.push({at,show:[...show,SPK,FX],...cam,play:(t,q)=>{sk=0;reset();play(t,q);SPK.count=sk;SPK.instanceMatrix.needsUpdate=true}});

  // ================================================================ the shots.  L = start of each line · F(i,p) = the moment p of the way through line i (both voices share these)
  const L=[...Array(13)].map((_,i)=>l(i)), C=.10, E=i=>i<12?L[i+1]:DUR, F=(i,p)=>lerp(L[i],E(i),p); K.shake=[];
  const T0b=F(0,.50),T1=L[1]-C,T1b=F(1,.55),T2=L[2]-C,T2b=F(2,.40),T3=L[3]-C,T3b=F(3,.44),TCK=F(3,.86),T4=L[4]-C,T4b=F(4,.48),TCL=T4b+.95,T5=L[5]-C,T6=L[6]-C,TSQ=T6+1.0,T6b=F(6,.42),TK1=T6b+.40,TK2=T6b+1.0,T6c=F(6,.752),T7=L[7]-C,TC7=T7+.62,TB7=T7+1.30,T7b=F(7,.40),TG7=T7b+.30,T7c=F(7,.62),T8=L[8]-C,T8b=F(8,.42),T9=L[9]-C,TGAP=lerp(T8b,T9,.667),T10=L[10]-C,T10b=F(10,.46),T11=L[11]-C,TKa=F(11,.42),TKb=TKa+.17,TJ=F(11,.76),T12=L[12]-C,T12b=F(12,.36), SHORT=.02;
  let NOSE=[0,3.5,0], KNOB=cw(.13,1.14,8.42), RIM2=[-.745,.38,0];
  // 0  the train comes at us; then the whole train goes over onto the other track
  shot(0,[YD,TR],{fov:52,sway:.01,keys:[[0,[-.16,.66,-35.2],[-.25,1.9,-70]],[T0b,[-.40,.52,-34.6],[-.80,.80,-42]]]},t=>{const q=cl(t/T0b),S_=-88+48.5*(1-(1-q)**2); day([0,0,-40],{from:[-5,8,6],area:16}); points(1); signal(1); train(S_,{rim:1.6,glow:.55,gs:1.2}); NOSE=[.9,3.3,S_-1]; const r=rimAt(S_); sparks(t,T0b-1.0,T0b,[r[0]+.05,r[1]-.44,r[2]],{n:26,v:2.4,size:.8,side:[.6,0,1]}); dust(t,T0b-1.3,[-.8,.3,S_-6],{n:6,r:1.4,rise:.8,o:.3,id:1})});
  K.shake.push([.7,T0b,.02]);
  shot(T0b,[YD,TR],{fov:40,sway:.02,keys:[[T0b,[9.5,7.5,46],[1.4,1.2,12]],[T1,[8.6,9.5,50],[2.0,1.0,16]]]},t=>{const S_=lerp(-2,46,cl((t-T0b)/(T1-T0b))); day([2,0,18],{from:[5,9,9],area:34}); points(1); signal(1); train(S_,{rim:1.4,glow:.7,gs:2.4})});
  // 1  Kavita's cab: the train stands still here and the yard slides under it
  const cab=(t,Sr)=>{day(cw(0,1,8),{from:[-4,8,7],area:6,light:1.18}); points(1); signal(1); train(S0); spin(Sr); YD.position.z=S0-Sr; CAB.visible=true; LOCO.ext.forEach(c=>c.visible=false); KV.pose(t)};
  shot(T1,[YD,TR],{fov:56,sway:.012,keys:[[T1,cw(.18,1.78,6.32),cw(.42,1.30,9.6)],[T1b,cw(.12,1.70,6.55),cw(.45,1.28,10.2)]]},t=>{const q=cl((t-T1)/(T1b-T1)),Sr=-80+30*q+3*q*q; cab(t,Sr); const a=.38*Math.sin((t-T1)*2.6-.3); CAB.lev.rotation.x=a; KNOB=cw(.13,.84+.30*Math.cos(a),8.42+.30*Math.sin(a)); KV.reach('R',KNOB,{k:1}); KV.look(cw(.3,1.3,12),.5)});
  shot(T1b,[YD,TR],{fov:44,sway:.01,keys:[[T1b,cw(1.22,1.52,9.12),cw(.50,1.16,8.1)],[T2,cw(1.12,1.50,9.08),cw(.50,1.15,8.1)]]},t=>{const q=cl((t-T1b)/(T2-T1b)),Sr=-47+24*q; cab(t,Sr); const u=t-T1b,k=ss(u,.15,.6)*(1-ss(u,1.55,2.0)); CAB.lev.rotation.x=0; KV.reach('R',cw(.13,1.14,8.42),{k:1}); KV.reach('L',cw(.76,1.12,8.47),{k}); KV.look(cw(.58,1.08,8.6),.6*k); CAB.gw.material.opacity=.85*ss(u,.35,.7)*(1-ss(u,1.25,1.6))*(.75+.25*Math.sin(u*40)); CAB.gw.rotation.z=.5*Math.sin(u*3)});
  // 2  under the loco to the wheel; then one wheel set on a bright stage
  shot(T2,[YD,TR],{fov:48,sway:.01,keys:[[T2,[-.02,.74,S0+.55],[-.74,.66,S0-2.32]],[T2b,[-.12,.56,S0-.95],[-.79,.47,S0-2.32]]]},t=>{const d=-95+24*(t-T2); day([-.5,0,S0-2],{from:[-5,6,7],area:5,light:1.25}); points(1); signal(1); train(S0,{rim:1.8,glow:.9,gs:1.3}); spin(d); YD.position.z=S0-d; sparks(t,T2+.7,T2b,[-.764,.40,S0-2.30],{n:22,v:1.7,size:.55,side:[.5,0,-1]}); lit(0,MAG,1.6,-.6,.5,S0-2.1,1.6)});
  shot(T2b,[WS],{fov:40,sway:.008,keys:[[T2b,[1.6,1.1,4.6],[-.3,.6,0]],[T2b+1.6,[.45,.72,3.0],[-.6,.5,.2]],[T3,[-.2,.52,2.2],[-.76,.42,.5]]]},t=>{const u=t-T2b; Q.room({colour:'#a9e4ff',light:1.15,sun:2.8,from:[4,7,6],at:[0,.3,0],warm:'#fff6e6',soft:4}); S.fog=null; shad(3); const x=.20*Math.sin(u*2.3)*ss(u,.9,1.6), z=-.8+.40*u; WS.tr.position.x=x; WS.set.position.z=z; WS.set.rotation.x=z/WR; magM.emissiveIntensity=1.1+.9*(.5+.5*Math.sin(u*7)); WS.halo.material.opacity=.55+.25*Math.sin(u*7); WS.halo.position.z=z+.02; RIM2=[x-.745,.38,z]; if(u>.9)sparks(t,T2b+.9,T3,[x-.763,.395,z],{n:14,v:1.1,size:.45,side:[Math.cos(u*2.3)>0?1:-1,0,0]})});
  // 3  from above: the way is set straight on; then the control room and the click
  shot(T3,[YD],{fov:44,sway:.02,keys:[[T3,[-4,33,-16],[.6,0,8]],[T3b,[-1.4,8.5,-9.5],[1.6,0,13]]]},t=>{const u=t-T3,w=.5+.5*Math.sin(u*6.6+1.7); day([1,0,10],{area:34}); points(0); signal(0); ribA.material.color.set('#6dffb0'); ribA.material.opacity=ss(u,.15,.5)*(.95-.5*w); ribB.material.opacity=ss(u,.3,.7)*(.2+.7*w)});
  shot(T3b,[CR],{fov:50,sway:.012,keys:[[T3b,[1.5,1.62,3.0],[-.55,1.75,-3]],[TCK,[1.0,1.50,2.45],[-.5,1.72,-3]],[T4,[.9,1.46,2.3],[-.45,1.7,-3]]]},t=>{Q.room({colour:'#0c1626',light:.62,sun:1.3,from:[3,5,6],at:[0,1,0],warm:'#a8dcff',soft:6}); S.fog=null; shad(5); OP.pose(t); const k=ss(t,TCK-.75,TCK-.08),pr=ss(t,TCK-.06,TCK)*(1-ss(t,TCK+.12,TCK+.3)),on=ss(t,TCK,TCK+.06); OP.reach('R',[.38,.90-.02*pr,-.48],{k}); OP.look([.3,1.0,-.8],.5*k); CR.btn.position.y=.845-.012*pr; CR.btnM.color.set('#7a1466').lerp(new T.Color('#ff5bea'),on); CR.bg.material.opacity=.9*on; CR.l2.intensity=5*on; route(ss(t,TCK+.02,TCK+.2)); lit(0,'#35c8ff',3.5,-1.5,2.2,-1.4,7)});
  // 4  the motor pushes the bar; from above both pointed rails slide, one way shuts and the other opens
  const kA=t=>.40*ss(t,T4+.55,T4b+.02)**1.6, kB=t=>lerp(.40,1,ss(t,T4b,TCL));
  shot(T4,[YD],{fov:46,sway:.012,keys:[[T4,[-4.3,1.0,-1.6],[-2.4,.35,.3]],[T4b,[-3.5,.62,-1.0],[-1.4,.30,.32]]]},t=>{const on=ss(t,T4+.45,T4+.6); day([-1.5,0,.3],{from:[-5,7,-6],area:4,light:1.2}); signal(0); points(kA(t)); SW.motor.position.x=-2.55+.004*on*Math.sin(t*160); SW.motor.position.y=.003*on*Math.sin(t*131); dust(t,T4+.6,[-1.95,.25,.30],{n:5,r:.35,rise:.25,o:.35,id:3}); lit(0,GOLD,1.2*on,-2.3,.6,.1,1.5)});
  shot(T4b,[YD],{fov:48,sway:.015,keys:[[T4b,[-.25,2.3,-2.4],[-.05,.3,1.4]],[TCL+.25,[.0,3.0,-2.9],[.1,.25,2.6]],[T5,[.25,8.5,-5.5],[1.2,0,14]]]},t=>{const a=ss(t,TCL+.15,TCL+.6); day([0,0,4],{area:14}); signal(0); points(kB(t)); sparks(t,TCL,TCL+.14,[-.765,.40,.25],{n:30,v:1.3,size:.5,side:[-1,0,0]}); dust(t,TCL,[-.76,.26,.6],{n:6,r:.45,rise:.3,o:.4,id:4}); dust(t,TCL-.5,[.7,.26,.7],{n:4,r:.4,rise:.25,o:.3,id:5}); ribA.material.color.set('#ff4a3a'); ribA.material.opacity=.55*a; ribB.material.opacity=.9*a*(.8+.2*Math.sin(t*9))});
  K.shake.push([TCL,TCL+.3,.012]);
  // 5  the tip, close as a cliff: a light measures the crack
  shot(T5,[YD],{fov:36,sway:.004,keys:[[T5,[-.50,1.05,-.85],[-.765,.37,.25]],[T6,[-.69,.66,-.27],[-.762,.39,.22]]]},t=>{const u=t-T5,s=ss(u,.5,.9); day([-.76,.3,.2],{from:[-6,6,-5],area:1.2,light:1.25}); signal(0); points(1); GAU.visible=true; GAU.p.material.opacity=.95*s; GAU.dot.material.opacity=s; GAU.dot.position.x=.11*Math.sin(u*4.2); GAU.g.material.opacity=.28*s; lit(0,'#78fff0',.9*s,-.78,.5,-.05,.9)});
  // 6  a pebble falls in, the tip stops short, the lock knocks twice and goes back, the signal stays red
  const pebIn=t=>{const q=cl((t-T6-.05)/.42),a=[-.82,.62,.02],b=[-G+.047,YS+.157,.16],h=t>T6+.47?.03*Math.sin(Math.PI*cl((t-T6-.47)/.16)):0; PEB.visible=true; PEB.position.set(lerp(a[0],b[0],q),lerp(a[1],b[1],q*q)+h,lerp(a[2],b[2],q)); PEB.rotation.set(q*9,q*5,0)}, k6=t=>lerp(.70,1,ss(t,T6+.55,TSQ));
  shot(T6,[YD],{fov:38,sway:.005,keys:[[T6,[-.50,.95,-.62],[-.76,.39,.2]],[T6b,[-.66,.66,-.25],[-.757,.39,.18]]]},t=>{day([-.76,.3,.2],{from:[-6,6,-5],area:1.2,light:1.25}); signal(0); points(k6(t),SHORT); pebIn(t); sparks(t,TSQ-.03,TSQ+.1,[-.758,.395,.17],{n:16,v:.8,size:.32,side:[1,0,-.5]})});
  K.shake.push([TSQ-.03,TSQ+.2,.006]);
  const knock=(t,a)=>Math.sin(Math.PI*cl((t-a+.22)/.34))**2;
  shot(T6b,[YD],{fov:40,sway:.006,keys:[[T6b,[-1.86,.66,1.30],[-1.28,.29,.47]],[T6c,[-1.66,.54,1.08],[-1.28,.28,.44]]]},t=>{day([-1.28,.2,.5],{from:[-6,6,5],area:1.6,light:1.25}); signal(0); points(1,SHORT); PEB.visible=true; PEB.position.set(-G+.047,YS+.157,.16); bolt(.58*Math.max(knock(t,TK1),knock(t,TK2))); [TK1,TK2].forEach(a=>sparks(t,a-.05,a+.08,[-1.28,.29,.385],{n:18,v:.9,size:.35,side:[0,0,1]})); lit(0,'#ff4a3a',1.2,-1.1,.6,.9,1.6)});
  K.shake.push([TK1-.05,TK1+.15,.006],[TK2-.05,TK2+.15,.006]);
  shot(T6c,[YD],{fov:40,sway:.012,keys:[[T6c,[-.2,1.0,11.0],[-3.0,5.2,21]],[T7,[-2.6,1.6,14.6],[-3.1,5.5,21]]]},t=>{day([-3,0,19],{from:[4,7,-8],area:10}); points(1,SHORT); signal(0); SG.r.material.opacity=.75+.25*Math.sin(t*8); SG.r.scale.setScalar(2.6); lit(0,'#ff3a22',2.2,-3.1,5.6,20.2,5)});
  // 7  the pebble flies out, the tip shuts, the lock goes home, green, and the train comes
  const pebOut=t=>{const q=cl((t-T7-.12)/.5); PEB.visible=q<1; PEB.position.set(-G+.047-.55*q,YS+.157+.9*q-1.6*q*q,.16-.35*q); PEB.rotation.set(q*14,q*9,0)};
  shot(T7,[YD],{fov:40,sway:.006,keys:[[T7,[-.58,.82,-.42],[-.76,.39,.18]],[T7+.66,[-.62,.74,-.34],[-.76,.39,.18]],[TB7-.1,[-1.72,.60,1.22],[-1.28,.29,.46]],[T7b,[-1.66,.56,1.12],[-1.28,.28,.44]]]},t=>{const on=ss(t,TB7,TB7+.08); day([-1,.2,.4],{from:[-6,6,2],area:2.2,light:1.25}); signal(0); points(1,SHORT*(1-ss(t,T7+.38,TC7))); pebOut(t); sparks(t,TC7-.02,TC7+.1,[-.764,.395,.2],{n:20,v:.9,size:.35,side:[-1,0,0]}); bolt(ss(t,TB7-.14,TB7)); SW.lamp.material.opacity=.95*on; lit(0,LIME,1.6*on,-2.2,.55,.55,2); sparks(t,TB7-.02,TB7+.06,[-1.28,.29,.37],{n:10,v:.6,size:.3,side:[0,0,1]})});
  K.shake.push([TC7,TC7+.2,.006]);
  shot(T7b,[YD],{fov:40,sway:.012,keys:[[T7b,[-1.7,1.3,13.6],[-3.1,5.5,21]],[T7c,[-1.35,1.15,12.2],[-3.1,5.3,21]]]},t=>{const g=ss(t,TG7,TG7+.1); day([-3,0,19],{from:[4,7,-8],area:10}); points(1); bolt(1); signal(g); SG.g.scale.setScalar(2.2+1.8*g*(1-ss(t,TG7+.1,TG7+.5))); lit(0,'#38ff6a',2.6*g,-3.1,5.0,20.2,6)});
  shot(T7c,[YD,TR],{fov:54,sway:.03,keys:[[T7c,[-2.35,.52,3.4],[-.3,1.8,-30]],[lerp(T7c,T8,.45),[-2.4,.55,3.45],[0,1.8,-9]],[lerp(T7c,T8,.75),[-2.5,.6,3.6],[.7,1.7,8]],[T8,[-2.6,.66,3.7],[2.6,1.5,22]]]},t=>{const q=cl((t-T7c)/(T8-T7c)),S_=-36+66*q; day([-1,0,2],{from:[-7,6,4],area:14}); points(1); signal(1); bolt(1); train(S_,{rim:1.5,glow:.7}); SW.lamp.material.opacity=.9; dust(t,T7c+.5,[-1.2,.3,1.5],{n:8,r:1.6,rise:.9,o:.34,drift:[-.8,0,1.5],id:7}); sparks(t,lerp(T7c,T8,.58),T8,[-.765,.40,1.2],{n:30,v:2.2,size:.7,side:[-1,0,.6]})});
  K.shake.push([T7c+.35,T8+.25,.03]);
  // 8  where the two rails cross; then, through the see-through loco, the magenta rim goes through the gap
  shot(T8,[YD,TR],{fov:46,sway:.015,keys:[[T8,[4.4,5.6,8.0],[.9,.2,14.2]],[T8b,[2.6,2.5,12.4],[.82,.3,14.25]]]},t=>{const u=t-T8,a=ss(u,.2,.6); day([.8,0,14],{from:[6,8,-3],area:9}); points(1); signal(1); train(5.2+1.2*u,{rim:1.4,glow:.6}); lines(.9*a); CAPS.forEach(m=>m.material.opacity=a); RING.material.opacity=.95*ss(u,.9,1.3)*(.7+.3*Math.sin(u*9)); RING.scale.setScalar(1+.12*Math.sin(u*9))});
  shot(T8b,[YD,TR],{fov:30,sway:.006,keys:[[T8b,[2.30,.62,17.9],[.84,.44,14.1]],[T9,[2.05,.54,17.3],[.86,.42,14.3]]]},t=>{const q=cl((t-T8b)/(T9-T8b)),S_=sX-1.9+2.4*q+2.32,r=rimAt(S_); day([.8,.3,14.2],{from:[7,6,5],area:3,light:1.25}); points(1); signal(1); train(S_,{rim:2.0,glow:.9,gs:1.1,ghost:1,hl:0}); xray(); lines(.45,.25); CAPS.forEach(m=>m.material.opacity=.95); lit(0,MAG,1.3,1.0,.5,14.3,1.6); sparks(t,TGAP-.12,TGAP+.2,[r[0]+.05,.40,r[2]],{n:16,v:.7,size:.3,side:[1,0,1]})});
  K.shake.push([TGAP-.03,TGAP+.15,.004]);
  // 9  from the front: the extra rail holds the other wheel
  shot(T9,[YD,TR],{fov:44,sway:.008,keys:[[T9,[2.75,.66,20.6],[1.75,.80,15.2]],[T10,[2.62,.56,20.2],[1.85,.72,16.0]]]},t=>{const q=cl((t-T9)/(T10-T9)),S_=14.9+3.2*q,p=off(sX+.6,G-.105),w=off(S_-2.32,G-.06); day([1.8,.3,16],{from:[5,6,9],area:5,light:1.22}); points(1); signal(1); train(S_,{rim:1.8,glow:.8,gs:1.2,ghost:1,hl:0}); xray(); chM.emissiveIntensity=.9+.5*Math.sin(t*7); lit(0,GOLD,1.4,p[0]-.2,.6,p[1]+.5,1.8); sparks(t,T9+.5,T10,[w[0],.40,w[1]],{n:12,v:.7,size:.3,side:[-1,0,1]})});
  // 10  from high up the train bends away; then down to a phone lying in the gap the rail left
  shot(T10,[YD,TR],{fov:26,sway:.02,keys:[[T10,[-2.2,8.5,-26],[2.4,1.5,24]],[T10b,[-1.6,10,-22],[2.8,1.5,30]]]},t=>{const q=cl((t-T10)/(T10b-T10)); day([2,0,16],{area:40}); points(1); signal(1); train(44+42*q,{rim:1.2,glow:.5})});
  shot(T10b,[YD],{fov:40,sway:.008,keys:[[T10b,[1.9,3.6,-2.6],[.72,.25,.2]],[T10b+1.0,[.55,1.3,-.9],[.69,.24,.04]],[T11,[.50,.80,-.44],[.69,.24,.03]]]},t=>{const a=ss(t,T10b+.9,T10b+1.3); day([.7,.2,.1],{from:[5,7,-6],area:2.2,light:1.25}); points(1); signal(1); bolt(1); PHONE.visible=true; PB.visible=a>0; PB.scale.x=Math.max(.001,a); lit(0,MAG,.25*a,.7,.6,-.1,1.2)});
  // 11, 12  in the coach: the tea trembles, a head tips; then out of the window, where the tracks run together and apart
  const ride=t=>{const j=Math.max(0,t-TJ),o=t>TJ?1:0,hop=.014*Math.exp(-j*9)*Math.abs(Math.sin(j*26))*o,tr=.0016*Math.sin(t*61)+.0012*Math.sin(t*97),nod=.30*ss(t,TJ,TJ+.25)*(1-.5*ss(t,TJ+.6,TJ+1.4)); day([.6,.8,0],{from:[7,2.2,5],area:5,light:1.0,near:60,far:420,colour:'#ffd6a0',tint:[1.08,.97,.84],haze:'#f3dfc6'}); slide(40+26*(t-T11)); SL.pose(t); CO.cup.position.set(1.12+tr,.84+hop,.08+.6*tr); CO.cup.rotation.z=.05*Math.exp(-j*6)*Math.sin(j*20)*o+2*tr; CO.tea.rotation.x=3*tr+.12*Math.exp(-j*5)*Math.sin(j*17)*o; CO.steam.forEach((m,i)=>{const q=(t*.35+i/3)%1;m.position.set(.01*Math.sin(t*2+i*2),.11+.16*q,.01*Math.cos(t*1.7+i));m.scale.setScalar(.05+.09*q);m.material.opacity=.22*Math.sin(Math.PI*q)}); SL.bend('Bip01_Head',[1,0,0],.28+nod); SL.bend('Bip01_Spine1',[1,0,0],.06+.2*nod)};
  shot(T11,[CO],{fov:48,sway:.02,keys:[[T11,[-.80,1.46,1.62],[1.10,.95,-.25]],[T12,[-.42,1.32,1.12],[1.15,.92,-.35]]]},t=>ride(t));
  K.shake.push([TKa,TKa+.12,.006],[TKb,TKb+.12,.006],[TJ,TJ+.4,.02]);
  shot(T12,[CO],{fov:48,sway:.02,keys:[[T12,[-.42,1.32,1.12],[1.15,.92,-.35]],[T12b,[.95,1.50,.05],[6.5,.2,6.0]]]},t=>ride(t));
  shot(T12b,[CO],{fov:50,sway:.03,keys:[[T12b,[1.82,1.50,.25],[10.3,.3,8.6]],[DUR,[1.95,1.68,.7],[11.4,.5,10.0]]]},t=>{ride(t); OUT.position.x=-1.6*ss(t,T12b,DUR)});

  // ================================================================ words in the picture (English, short) and the sounds, next to what moves
  const Tg=(at,s,a,b,o={})=>K.tag(at,s,a,b,o);
  Tg(()=>NOSE,'NO STEERING WHEEL',.55,T0b-.05,{dx:120,dy:-330});
  Tg(()=>KNOB,'FASTER / SLOWER',T1+.7,T1b-.05,{dx:60,dy:-260});
  Tg(()=>RIM2,'THE RIM',T2b+.7,T3-.05,{dx:260,dy:-200,color:MAG});
  Tg(()=>[-2.55,.62,.30],'POINT MOTOR',T4+.5,T4b-.05,{dx:150,dy:-300});
  Tg(()=>[-.05,.4,21],'CLOSED',TCL+.45,T5-.05,{dx:-250,dy:-170,color:'#ff6a5a'}); Tg(()=>[2.8,.4,21],'OPEN',TCL+.6,T5-.05,{dx:170,dy:-230,color:MAG});
  Tg(()=>[-.765,.40,.02],'TIP CLOSED',F(5,.62),T6-.05,{dx:150,dy:-330,color:'#7dffb0'});
  Tg(()=>[-G+.047,.39,.16],'A FEW MILLIMETERS STOP IT',TSQ+.15,T6b-.05,{dx:40,dy:-420,size:50});
  Tg(()=>[-1.28,.30,.42],'LOCKED',TB7+.05,T7b-.03,{dx:140,dy:-300,color:LIME});
  Tg(()=>[G,.42,zX-.3],'GAP',T8+1.1,T9-.05,{dx:170,dy:-300,color:GOLD});
  Tg(()=>{const p=off(sX+1.4,G-.105);return [p[0],.44,p[1]]},'EXTRA RAIL',T9+.6,T10-.05,{dx:-330,dy:-240,color:GOLD});
  Tg(()=>[G-.107,.45,.02],'≈ 14 cm',T10b+1.25,T11-.05,{dx:120,dy:-300,color:MAG});
  { const c=(t,k,g,...a)=>K.sfx(t,k,g,...a), B=K.bed;
    B('wind',-40,0,T1); B('cabin',-37,T1,T2b); B('room',-42,T2b,T3); B('wind',-40,T3,T3b); B('room',-39,T3b,T4); B('wind',-40,T4,T11); B('cabin',-35,T11,DUR);
    c(.05,'train_whistle',.20); c(.5,'train_pass',.30); c(T0b,'whoosh',.22); c(T0b+.2,'train_pass',.22);
    c(T1+.1,'whoosh',.16); c(F(1,.25),'ratchet_short',.16); c(T1b+.75,'buzz',.10); c(T1b+1.5,'pop',.16);
    c(T2,'whoosh',.2); c(T2+.7,'metal_hit',.12); c(T2b,'ding',.12); c(T2b+1.2,'iron_knock',.10);
    c(T3,'whoosh',.18); c(T3b,'swish',.16); c(TCK,'button_beep',.30); c(TCK+.02,'switch',.30);
    c(T4+.5,'drill',.12); c(T4+.6,'stone_scrape',.26); c(T4b+.1,'stone_scrape',.24); c(TCL,'iron_clang',.34);
    c(T5,'swish',.14); c(F(5,.35),'typing',.10); c(F(5,.72),'ding',.14);
    c(T6+.45,'stones_fall',.22); c(TSQ,'metal_hit',.22); c(TK1,'iron_knock',.30); c(TK2,'iron_knock',.30); c(T6c,'buzz',.14);
    c(T7+.25,'pop',.18); c(TC7,'iron_clang',.30); c(TB7,'switch',.32); c(TG7,'ding',.26); c(T7c-.5,'riser',.2); c(T7c,'train_whistle',.22); c(T7c+.15,'train_pass',.40);
    c(T8,'whoosh',.18); c(TGAP,'iron_knock',.26); c(TGAP+.12,'iron_knock',.2); c(T9,'swish',.14); c(F(9,.5),'metal_hit',.14);
    c(T10,'whoosh',.2); c(T10+.1,'train_pass',.20); c(T10b,'swish',.18); c(T10b+1.2,'pop',.14);
    c(TKa,'iron_knock',.26); c(TKb,'iron_knock',.26); c(TJ,'thud',.26); c(TJ+.05,'glass_clink',.22); c(T11+.4,'snore',.08); c(T12b,'whoosh',.14); c(F(12,.6),'iron_knock',.18); c(F(12,.6)+.16,'iron_knock',.16); }
  K.shots(shots); return {};
};
