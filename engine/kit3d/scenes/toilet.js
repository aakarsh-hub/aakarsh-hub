// Why there is always water in a toilet: the bend holds a plug of water that keeps sewer gas out. The pipe itself bends from "early" (straight) to S.
// The floor is y = 0. The cut goes through the middle (z = 0); the front half is taken away.
import {cl,ss,on,lerp,back,ring,key} from '../kit.js';
export default K=>{
  const {T,S,mat,w,we,l,le,hash}=K, D=K.DUR, M=o=>new T.MeshStandardMaterial(o); K.sky('#f6a9b8');
  const g=K.group(), cut=K.cutter(g,{normal:[0,0,1],at:0}); cut.open(1);
  const plug=w(0,'plug'), sewer=w(1,'sewer'), early=l(2), stink=w(2,'stink'), up=w(2,'up'), y1775=w(3,'1775'), watch=w(3,'watchmaker'), bent=w(3,'bent'), water=w(4,'water'), dip=w(4,'dip'), smell=w(4,'smell'), past=we(4,'past'),
    flush=w(5,'flush'), wave=w(5,'wave'), over=w(5,'over'), last=w(6,'last'), behind=w(6,'behind'), again=w(6,'plugged'), smelly=l(7), dried=w(7,'dried'), fix=w(7,'flush');

  // ---- the room and the ground
  K.wall(mat.tiles('#ffb3c3','#f28ba2',[9,9]),-1.75,15,15); const tile=K.tex(256,256,(c,W,H)=>{c.fillStyle='#fdfdfd';c.fillRect(0,0,W,H);c.fillStyle='#23324a';c.fillRect(0,0,W/2,H/2);c.fillRect(W/2,H/2,W/2,H/2)},{repeat:[14,4]});
  // the pipe: twelve points. "early" = straight down, "bend" = the S. Point 5 is the top of the bend
  const straight=[.94,.72,.50,.28,.06,-.16,-.38,-.62,-.86,-1.10,-1.34,-1.58].map(y=>[.75,y]), bend=[[.75,.94],[.75,.69],[.43,.38],[.11,.69],[.11,1.05],[-.22,1.38],[-.55,1.05],[-.55,.55],[-.55,.02],[-.55,-.52],[-.55,-1.05],[-.55,-1.58]], TOP=5/11, IN=.022;
  const shape=k=>straight.map((p,i)=>[lerp(p[0],bend[i][0],k),lerp(p[1],bend[i][1],k)]), at=shape(1);
  const pOut=K.pipe(at,.245), pIn=K.pipe(at,.165), pA=K.pipe(at,.165,{from:IN,to:TOP}), pB=K.pipe(at,.165,{from:TOP,to:1}), all=[pOut,pIn,pA,pB], hollow=()=>K.add(g,pIn,mat.dark()), sewIn=K.cyl(.70,16,{axis:'x'}), inSewer=()=>K.add(g,sewIn,mat.dark(),0,-2.15);
  cut.add(K.add(g,K.box(16,6,5,0),M({color:'#6a4836',roughness:1}),0,-3.24,0),{cap:'#7c5743',minus:[hollow(),inSewer()],inner:null});
  cut.add(K.add(g,K.box(16,.24,5,.0),M({map:tile,roughness:.35}),0,-.12,0),{cap:'#d9dee6',minus:[hollow()],inner:null});
  cut.add(K.add(g,K.cyl(.86,16,{axis:'x'}),M({color:'#b85a35',roughness:.8}),0,-2.15),{cap:'#d9764c',minus:[inSewer(),hollow()],inner:null});
  const copper=M({color:'#e08a45',metalness:.55,roughness:.32,envMapIntensity:1.4}); const bore=hollow(), drain=inSewer(); cut.add(K.add(g,pOut,copper),{cap:'#ffb676',minus:[bore],inner:null});

  // ---- the toilet
  const china=M({color:'#f6f9fc',roughness:.16,envMapIntensity:.9}), wall=[[0,.86],[.19,.875],[.36,1.0],[.62,1.33],[.80,1.72],[.85,1.90]];
  cut.add(K.add(g,K.lathe([[0,0],[.56,0],[.56,.09],[.43,.24],[.39,.72],[.52,1.02],[.86,1.42],[.99,1.72],[1.0,1.90],[.93,1.94],...wall.slice().reverse()]),china,.75),{cap:'#cfdcec',minus:[hollow()],inner:null});
  cut.add(K.add(g,K.box(1.55,.26,1.3,.06),china,-.72,1.80,0),{cap:'#cfdcec'});
  const wood=M({color:'#d9974f',roughness:.45}); cut.add(K.add(g,K.lathe([[.70,1.95],[.70,2.00],[.74,2.035],[.98,2.035],[1.03,2.00],[1.03,1.95],[.70,1.95]]),wood,.75),{cap:'#ffd19a'}); const lid=K.add(g,K.cyl(1.0,.08,{axis:'x'}),wood,-.36,2.98,0,0,0,.14); lid.scale.set(1,1,.94);
  const tank=K.group(g,-.98,0,0); K.add(tank,K.box(.86,1.02,1.75,.12),china,0,2.44); K.add(tank,K.box(.98,.13,1.88,.06),china,0,3.0); const knob=K.group(tank,.0,2.72,.90); K.add(knob,K.cyl(.09,.08,{axis:'z'}),mat.steel()); K.add(knob,K.box(.44,.09,.07,.03),mat.steel(),.18,0,.05);

  cut.clean([[drain,'#4a3a3a'],[bore,'#9a5226']]);

  // ---- a plant that hates the smell
  const pot=K.group(g,-1.0,3.07,.18), leaves=[], green=new T.Color('#2fb552'), brown=new T.Color('#a98a2e'); K.add(pot,K.lathe([[0,0],[.17,0],[.24,.36],[.27,.36],[.27,.44],[.20,.44],[.20,.38],[0,.38]]),M({color:'#ff7a3d',roughness:.7}));
  for(let i=0;i<9;i++){const h=K.group(pot,0,.40,0), b=K.group(h), m=K.add(b,K.ball(1,20),M({color:'#2fb552',roughness:.5}),0,.36,0); m.scale.set(.085,.36,.03); h.rotation.y=i*2.4; leaves.push([b,m,i])}

  // ---- water and gas
  const bowl=K.add(g,K.lathe([...wall,[0,1.90]]),mat.dark(),.75); bowl.material.visible=false; const probe=(q)=>{const m=K.add(g,q,mat.dark());m.material.visible=false;m.castShadow=false;return m}; bowl.castShadow=false;
  const blue={color:'#1f9bf0',opacity:.80,edge:'#d8f3ff'}, wBowl=cut.fluid(bowl,blue), wA=cut.fluid(probe(pA),blue), wB=cut.fluid(probe(pB),{...blue,up:[0,-1,0]}), wC=cut.fluid(probe(pB),blue), muck=probe(sewIn); muck.position.set(0,-2.15,0); const wS=cut.fluid(muck,{color:'#6f7d22',opacity:.92,edge:'#c2d25a'});
  const top=K.add(g,new T.CircleGeometry(1,48),new T.MeshPhysicalMaterial({color:'#38a9f5',roughness:.08,transparent:true,opacity:.82,envMapIntensity:1.6}),.75,1.2,0,-Math.PI/2); top.castShadow=false; cut.clip(top); const wide=y=>{for(let i=1;i<wall.length;i++)if(y<wall[i][1]){const a=wall[i-1],b=wall[i];return lerp(a[0],b[0],cl((y-a[1])/(b[1]-a[1])))}return .84};
  const curve=()=>pIn.curve, spot=new T.Vector3(), gas=M({color:'#8be021',emissive:'#4aa800',emissiveIntensity:.35,transparent:true,opacity:.62,roughness:.9,depthWrite:false}), G0=K.ball(1,14);
  // along the route: 0 = in the sewer, 1 = at the bowl end of the pipe, above 1 = loose in the room
  const route=(u,i,t)=>{if(u<.12){const q=u/.12,e=curve().getPoint(1);return [lerp(e.x+(hash(i)*5-2.5),e.x,q),lerp(-1.78+.06*Math.sin(t*3+i),-1.5,q)]} if(u<=1){curve().getPoint(cl(1-(u-.12)/.88),spot);return [spot.x+.055*Math.sin(t*4+i*2.1),spot.y+.03*Math.sin(t*5+i)]} const q=u-1,a=hash(i+40)*2-1;return [.75+a*(.45+1.9*q)+.12*Math.sin(t*2+i),1.35+q*3.1+.1*Math.sin(t*2.6+i*1.3)]};
  let open=0, front=0, air=0, block=1, wetTo=9, wetFrom=9;                                          // open: the bend is not sealed.  front: how far the gas has got.  air: gas left in the room
  const held=1-.88*TOP+.0; K.swarm(g,64,G0,gas,(i,t,o)=>{const q=(t*.42+hash(i+7))%1,u=Math.sin(q*Math.PI)*(held-.035+.03*Math.sin(t*9+i)),[x,y]=route(u,i,t),z=-.06-.10*hash(i+3);o.x=x;o.y=y;o.z=u<.12?z-.35*hash(i+9):z;o.s=block*(u<.12?.15:.085)*(.75+.5*hash(i+5))*(y>wetTo&&y<wetFrom?0:1)}).castShadow=false;
  K.swarm(g,110,G0,gas,(i,t,o)=>{const q=(t*.36+hash(i+17))%1,u=q*2.0,[x,y]=route(u,i,t);const far=cl(u-1);o.x=x;o.y=y;o.z=u<1?-.06-.09*hash(i+3):lerp(-.1,(hash(i+60)*1.7-.95),cl(far*3));o.s=u>front?0:(u<1?open:air)*(u<.12?.15:u<1?.09:.11+.16*far)*(.75+.5*hash(i+5))*(1-ss(u,1.75,2.0))}).castShadow=false;
  // flush: water and paper that run along the pipe, and jets from the rim
  const foam=M({color:'#e9f8ff',roughness:.2,emissive:'#7fd0ff',emissiveIntensity:.25}), run=(t0,t1,speed)=>(i,t,o)=>{const a=lerp(t0,t1,hash(i+80)),u=(t-a)*speed;if(u<0||u>1.12)return;curve().getPoint(cl(u),spot);const e=u>1?(u-1)*6:0;o.x=spot.x+.085*Math.sin(i*2.3+t*16);o.y=spot.y+.06*Math.cos(i*1.7+t*13)-e;o.z=-.05-.09*hash(i+4);o.s=.030+.045*hash(i+6)};
  K.swarm(g,90,G0,foam,run(wave-.10,l(6)-.45,1.05)).renderOrder=950; K.swarm(g,40,G0,M({color:'#38a9f5',roughness:.1}),run(early-.05,early+.45,1.5)).renderOrder=950;
  const paper=K.swarm(g,5,new T.IcosahedronGeometry(1,1),M({color:'#ffffff',roughness:1,flatShading:true}),(i,t,o)=>{const a=wave+.10+i*.16,u=(t-a)*.72;if(t<flush-.35||u>1.1)return;if(u<0){const q=back(t,flush-.35+i*.05,flush+i*.05);o.x=.75+.34*Math.cos(i*1.26+t*2.2*ss(t,flush,wave+.4));o.y=lerp(2.7,wBowl.level+.03,cl(q));o.z=-.10-.24*Math.abs(Math.sin(i*1.26+t*2.2*ss(t,flush,wave+.4)))}else{curve().getPoint(cl(u),spot);o.x=spot.x;o.y=spot.y-(u>1?(u-1)*6:0);o.z=-.05}o.s=.085;o.rx=t*5+i;o.ry=t*4}); paper.renderOrder=950;
  K.swarm(g,70,G0,M({color:'#8fd6ff',roughness:.1}),(i,t,o)=>{const k=on(t,flush+.02,wave+.55,.12)+on(t,water-.15,dip-.1,.2)+on(t,fix-.06,D-.02,.08);if(k<.05)return;const q=(t*2.6+hash(i))%1,a=Math.PI+hash(i+5)*Math.PI;const y=lerp(1.86,Math.max(.95,wBowl.level<0?.95:wBowl.level),q),rr=Math.max(.05,wide(y)-.05);o.x=.75+Math.cos(a)*rr;o.z=Math.sin(a)*rr-.02;o.y=y;o.s=.040*k;o.sy=2}).castShadow=false;

  // ---- a watchmaker's watch
  const watchG=K.group(g,1.32,3.1,.85), gold=M({color:'#ffc53a',metalness:.9,roughness:.22,envMapIntensity:1.8}), swing=K.group(watchG,0,1.0,0), dial=K.tex(512,512,(c,W,H)=>{c.fillStyle='#fffdf5';c.fillRect(0,0,W,H);c.fillStyle='#1b2433';c.font='800 74px Cap';c.textAlign='center';c.textBaseline='middle';for(let i=1;i<=12;i++){const a=i/12*2*Math.PI;c.fillText(i,W/2+Math.sin(a)*188,H/2-Math.cos(a)*188)}});
  K.add(swing,K.cyl(.52,.20,{axis:'z'}),gold,0,-1.0); const face=K.add(swing,new T.CircleGeometry(.43,48),M({map:dial,roughness:.5}),0,-1.0,.104); K.add(swing,new T.TorusGeometry(.47,.05,16,60),gold,0,-1.0,.10); K.add(swing,new T.TorusGeometry(.12,.03,12,30),gold,0,-.36,0); K.add(swing,K.cyl(.07,.14),gold,0,-.45); K.add(swing,K.cyl(.018,1.6),gold,0,.5); const h1=K.group(swing,0,-1.0,.115), h2=K.group(swing,0,-1.0,.125); K.add(h1,K.box(.045,.24,.012,.004),mat.dark(),0,.10); K.add(h2,K.box(.028,.36,.012,.004),mat.dark(),0,.16);

  const push1=K.arrow(g), push2=K.arrow(g);
  K.tag([.43,.40,0],'PLUG',plug-.05,l(1)+.05,{dx:200,dy:170,color:'#8fdcff'}); K.tag([.43,.40,0],'PLUG',again-.02,le(6)+.05,{dx:200,dy:170,color:'#8fdcff'});
  K.shake=[[up,up+.5,.03],[bent+.1,bent+.5,.04],[wave,over+.3,.025]];
  K.orbit([[0,{at:[.05,.98,0],yaw:24,pitch:9,dist:12.0}],[w(0,'toilet'),{at:[.25,1.10,0],yaw:15,pitch:11,dist:8.0}],[plug+.1,{at:[.18,.86,0],yaw:8,pitch:7,dist:6.4}],[sewer,{at:[-.45,-1.15,0],yaw:15,pitch:3,dist:7.6}],
    [early+.55,{at:[.20,-.10,0],yaw:22,pitch:4,dist:10.6}],[stink,{at:[.60,-.75,0],yaw:14,pitch:2,dist:8.2}],[up+.05,{at:[.55,1.0,0],yaw:12,pitch:6,dist:8.6}],[le(2)+.35,{at:[.10,1.70,0],yaw:24,pitch:7,dist:11.6}],
    [lerp(y1775,watch,.5),{at:[.35,1.72,.1],yaw:16,pitch:5,dist:9.6}],[bent-.45,{at:[.15,.95,0],yaw:22,pitch:6,dist:10.6}],[bent+.45,{at:[.10,.62,0],yaw:12,pitch:5,dist:8.4}],[water+.5,{at:[.30,1.02,0],yaw:9,pitch:9,dist:7.2}],[dip,{at:[.22,.72,0],yaw:4,pitch:4,dist:5.6}],[smell+.2,{at:[-.22,.86,0],yaw:-5,pitch:1,dist:5.0}],[past,{at:[-.20,1.35,0],yaw:12,pitch:4,dist:8.2}],
    [flush+.15,{at:[.10,1.75,0],yaw:22,pitch:10,dist:9.8}],[wave+.25,{at:[.30,.95,0],yaw:12,pitch:8,dist:6.8}],[over+.1,{at:[-.25,.62,0],yaw:4,pitch:3,dist:6.4}],[l(6)+.1,{at:[-.35,-.35,0],yaw:10,pitch:3,dist:8.6}],[behind,{at:[.18,.78,0],yaw:10,pitch:6,dist:6.4}],[again+.2,{at:[.16,.72,0],yaw:5,pitch:4,dist:5.7}],
    [smelly+.5,{at:[.0,1.40,0],yaw:20,pitch:6,dist:10.4}],[dried+.15,{at:[.12,.90,0],yaw:12,pitch:4,dist:8.0}],[fix-.1,{at:[.05,1.25,0],yaw:22,pitch:8,dist:10.6}],[D,{at:[.05,.98,0],yaw:24,pitch:9,dist:12.0}]]);

  return {frame(t){
    // straight or bent
    const k=1-ss(t,early-.05,early+.55)+1.0*back(t,bent-.30,bent+.35)*(t>early+1?1:0), kk=key(t,[[0,1],[early-.05,1],[early+.5,0],[bent-.30,0],[bent-.29,0]]), b=t<bent-.3?kk:back(t,bent-.30,bent+.40)+.05*ring(t,bent+.25,3,5); if(all.k!==b){const q=shape(b);all.forEach(x=>x.bend(q));all.k=b}
    // the water.  1.215 = the top of the bend: it can never stand higher
    const FULL=1.215, go=wave-.06, tail=l(6)-.42, slosh=.012*Math.sin(t*6.5)+.03*ring(t,.05,1.3,2.2), stand=key(t,[[0,FULL],[early-.02,FULL],[early+.22,.60],[early+.40,-.6],[water-.2,-.6],[water,.30],[w(4,'sits'),.80],[dip+.1,FULL],[flush+.05,FULL],[go,FULL+.03],[wave+.30,1.52],[wave+.55,1.45],[over,.90],[l(6),.80],[behind-.30,.74],[behind,.86],[again,FULL],[smelly+.35,FULL],[dried+.10,.42],[fix-.02,.40],[D-.18,FULL],[D,FULL]])+slosh*(t<early||t>dip?1:0);
    const gone=on(t,early+.30,water-.1,.06)>.5, pull=t>go&&t<tail+.35; wBowl.level=gone||stand<.90?-99:stand; wA.level=gone?-99:pull?1.62:t>=tail+.35&&t<tail+.60?lerp(1.5,stand,ss(t,tail+.35,tail+.60)):Math.min(stand,1.30); top.visible=wBowl.level>0; top.position.y=wBowl.level; top.scale.setScalar(wide(wBowl.level));
    // during the flush: the front of the water falls from the top of the bend to the sewer (wB), and later its tail follows (wC)
    const down=lerp(1.5,-1.75,Math.pow(cl((t-go)/(over-go)),1.6)), end=lerp(1.6,-1.8,Math.pow(cl((t-tail)/.85),1.7)); wB.level=t>go&&t<tail?-down:-99; wC.level=t>=tail&&end>-1.7?end:-99; wB.edge.material.opacity=wC.edge.material.opacity=0; wetTo=t>go&&t<tail?down:-9; wetFrom=t>go&&t<tail?9:t>=tail&&end>-1.7?end:-9; wS.level=-2.36+.03*Math.sin(t*3.1)+.05*on(t,over,behind,.4);
    // the gas
    const leak=on(t,stink-.5,water+.9,.25), dry=ss(t,dried-.35,dried+.05)*(1-ss(t,fix+.02,fix+.22)); open=Math.max(t>early+.3&&t<dip-.2?1-ss(t,water+.3,dip-.2):0,dry); block=1-Math.max(on(t,early+.25,water+.75,.35),dry*.6); front=t<dip?lerp(.12,2.05,ss(t,early+.45,le(2)+.35)):lerp(.55,1.75,ss(t,dried-.30,fix+.1)); air=t<dip?1-ss(t,water+.5,smell+.1):1-ss(t,fix-.02,D-.12);
    if(t<dip&&t>water)open=Math.min(open,1-ss(t,water,water+.5));
    // the plant droops in the stink and stands up again
    const sad=Math.max(ss(t,up+.05,le(2)+.5)*(1-back(t,smell,smell+.7)),ss(t,dried+.2,fix-.1)*(1-ss(t,fix,D-.05))); leaves.forEach(([q,m,i])=>{q.rotation.z=lerp(.22+.10*(i%3)+.03*Math.sin(t*2.4+i),2.15+.2*hash(i),cl(sad));m.material.color.copy(green).lerp(brown,cl(sad)*.85)});
    knob.rotation.z=-.9*(on(t,flush-.05,flush+.45,.12)+on(t,fix-.08,fix+.30,.1)); lid.position.x=-.36+.02*ring(t,up+.1,6,3);
    // the watch swings in
    const inn=back(t,y1775-.05,y1775+.55)*(1-ss(t,bent+.35,bent+.8)); watchG.position.y=3.1+(1-inn)*4; watchG.visible=inn>.01; swing.rotation.z=.32*Math.sin(t*3.6); h1.rotation.z=-t*.9; h2.rotation.z=-t*10.8;
    const pu=on(t,bent-.45,bent+.25,.15), q=1-ss(t,bent-.25,bent+.2); push1.set([1.75,-.35,.45],[-1,0,0],pu); push2.set([-1.75+.2*q,.62,.45],[1,0,0],pu*.9);
  }}};
