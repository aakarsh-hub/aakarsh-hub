// Why there is always water in a toilet: the bend holds a plug of water that keeps sewer gas out. The pipe itself bends from "early" (straight, the queen's) to S.
// Nev sits on it in a crown and a ruff from the first frame, unexplained; line 2 explains it (a queen on her throne), the smell launches him, he comes back when it is fixed, and the crown lands again for the loop.
// The floor is y = 0. The cut goes through the middle (z = 0); the front half is taken away.
import {cl,ss,on,lerp,back,ring,key} from '../kit.js';
import {Nev,ruff,crown as Crown} from '../nev.js';
export default K=>{
  const {T,S,mat,w,we,l,le,hash}=K, D=K.DUR, M=o=>new T.MeshStandardMaterial(o); K.sky('#f6a9b8');
  const g=K.group(), cut=K.cutter(g,{normal:[0,0,1],at:0}); cut.open(1);
  const hold=w(1,'holding'), sewer=w(1,'sewer'), early=l(2)-.12, queen=w(2,'queen'), stink=w(3,'stink'), up=w(3,'up'), y1775=w(4,'1775'), watch=w(4,'watchmaker'), took=w(4,'took'), bent=w(5,'bent'),
    water=w(6,'water'), dip=w(6,'dip'), smell=w(6,'smell'), past=we(6,'past'), flush=w(7,'flush'), wave=w(7,'pushes'), over=w(7,'out'), leaves_=w(7,'leaves'), fresh=w(7,'fresh'), again=w(7,'plug'),
    smells=w(8,'smells'), dried=w(8,'dried'), fix=w(8,'flush'), full=w(8,'back'), kid=w(9,'kid');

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
  K.swarm(g,90,G0,foam,run(wave-.10,leaves_-.45,1.05)).renderOrder=950; K.swarm(g,40,G0,M({color:'#38a9f5',roughness:.1}),run(early-.05,early+.45,1.5)).renderOrder=950;
  const paper=K.swarm(g,5,new T.IcosahedronGeometry(1,1),M({color:'#ffffff',roughness:1,flatShading:true}),(i,t,o)=>{const a=wave+.10+i*.16,u=(t-a)*.72;if(t<flush-.35||u>1.1)return;if(u<0){const q=back(t,flush-.35+i*.05,flush+i*.05);o.x=.75+.34*Math.cos(i*1.26+t*2.2*ss(t,flush,wave+.4));o.y=lerp(1.75,wBowl.level+.03,cl(q));o.z=-.10-.24*Math.abs(Math.sin(i*1.26+t*2.2*ss(t,flush,wave+.4)))}else{curve().getPoint(cl(u),spot);o.x=spot.x;o.y=spot.y-(u>1?(u-1)*6:0);o.z=-.05}o.s=.085;o.rx=t*5+i;o.ry=t*4}); paper.renderOrder=950;
  K.swarm(g,70,G0,M({color:'#8fd6ff',roughness:.1}),(i,t,o)=>{const k=on(t,flush+.02,wave+.55,.12)+on(t,water-.15,dip-.1,.2)+on(t,fix-.06,fix+.85,.08);if(k<.05)return;const q=(t*2.6+hash(i))%1,a=Math.PI+hash(i+5)*Math.PI;const y=lerp(1.86,Math.max(.95,wBowl.level<0?.95:wBowl.level),q),rr=Math.max(.05,wide(y)-.05);o.x=.75+Math.cos(a)*rr;o.z=Math.sin(a)*rr-.02;o.y=y;o.s=.040*k;o.sy=2}).castShadow=false;

  // ---- a watchmaker's watch
  const watchG=K.group(g,1.32,3.1,.85), gold=M({color:'#ffc53a',metalness:.9,roughness:.22,envMapIntensity:1.8}), swing=K.group(watchG,0,1.0,0), dial=K.tex(512,512,(c,W,H)=>{c.fillStyle='#fffdf5';c.fillRect(0,0,W,H);c.fillStyle='#1b2433';c.font='800 74px Cap';c.textAlign='center';c.textBaseline='middle';for(let i=1;i<=12;i++){const a=i/12*2*Math.PI;c.fillText(i,W/2+Math.sin(a)*188,H/2-Math.cos(a)*188)}});
  K.add(swing,K.cyl(.52,.20,{axis:'z'}),gold,0,-1.0); const face=K.add(swing,new T.CircleGeometry(.43,48),M({map:dial,roughness:.5}),0,-1.0,.104); K.add(swing,new T.TorusGeometry(.47,.05,16,60),gold,0,-1.0,.10); K.add(swing,new T.TorusGeometry(.12,.03,12,30),gold,0,-.36,0); K.add(swing,K.cyl(.07,.14),gold,0,-.45); K.add(swing,K.cyl(.018,1.6),gold,0,.5); const h1=K.group(swing,0,-1.0,.115), h2=K.group(swing,0,-1.0,.125); K.add(h1,K.box(.045,.24,.012,.004),mat.dark(),0,.10); K.add(h2,K.box(.028,.36,.012,.004),mat.dark(),0,.16);

  // ---- Nev on the throne
  const N=.58, SEAT=2.03-.88*N, nev=Nev(K,g,{scale:N}), crown=nev.wear(Crown(K)), collar=nev.wear(ruff(K),'neck'), flying=Crown(K); crown.position.y=nev.top; flying.scale.setScalar(N); g.add(flying);
  const launch=up+.04, landed=past+.40, dressed=kid-.02;
  const push1=K.arrow(g), push2=K.arrow(g);
  K.tag([.43,.40,0],'PLUG',hold-.05,w(1,'the')+.05,{dx:150,dy:180,color:'#8fdcff'}); K.tag([-.55,-.95,0],'SEWER GAS',sewer-.10,l(2)-.12,{dx:240,dy:-150,color:'#b4ff5a'}); K.tag([.75,.30,0],'NO BEND',w(2,'flushing')+.05,l(3)-.02,{dx:-250,dy:-70,color:'#ff9a8f'}); K.tag([.43,.38,0],'S-BEND',bent+.42,le(5)+.45,{dx:120,dy:200});
  K.year([[early+.05,'1590s'],[y1775-.05,1590,y1775+1.05,1775],[water-.10,'TODAY'],[past,'']]); K.tag([.43,.40,0],'PLUG',again-.02,le(7)+.05,{dx:150,dy:180,color:'#8fdcff'});
  K.shake=[[up+.1,up+.6,.03],[bent+.1,bent+.5,.04],[wave,over+.3,.025]];
  const start={at:[.08,1.86,0],yaw:24,pitch:8,dist:13.0};
  K.orbit([[0,start],[w(0,'water')+.15,{at:[.30,1.70,0],yaw:14,pitch:11,dist:9.2}],[w(0,'toilet')+.35,{at:[.28,1.10,0],yaw:6,pitch:9,dist:7.2}],[hold+.25,{at:[.16,.74,0],yaw:2,pitch:5,dist:5.7}],[w(1,'back')+.35,{at:[.10,.66,0],yaw:0,pitch:4,dist:5.5}],[sewer+.05,{at:[-.38,-1.15,0],yaw:14,pitch:3,dist:7.6}],[le(1)+.15,{at:[-.34,-1.08,0],yaw:20,pitch:2,dist:7.9}],
    [queen+.15,{at:[.42,3.05,-.2],yaw:20,pitch:3,dist:7.5}],[w(2,'had'),{at:[.42,2.95,-.2],yaw:12,pitch:4,dist:7.9}],[w(2,'toilet')+.1,{at:[.35,1.80,0],yaw:14,pitch:5,dist:11.4}],[stink+.1,{at:[.60,-.45,0],yaw:12,pitch:2,dist:8.4}],[w(3,'right')+.1,{at:[.52,1.75,0],yaw:10,pitch:4,dist:9.4}],[up+.10,{at:[.40,2.75,0],yaw:15,pitch:4,dist:10.4}],[le(3)+.35,{at:[.20,2.95,0],yaw:20,pitch:6,dist:11.4}],
    [y1775+.45,{at:[.40,1.95,.1],yaw:15,pitch:5,dist:9.6}],[y1775+1.45,{at:[.62,2.10,.1],yaw:8,pitch:4,dist:8.4}],[watch+.25,{at:[.50,1.80,.1],yaw:12,pitch:5,dist:9.0}],[took+.45,{at:[.20,.62,0],yaw:20,pitch:5,dist:9.6}],[bent-.25,{at:[.15,.52,0],yaw:24,pitch:6,dist:9.8}],[bent+.45,{at:[.10,.55,0],yaw:12,pitch:5,dist:8.0}],[le(5)+.35,{at:[.14,.72,0],yaw:4,pitch:7,dist:7.4}],
    [water+.45,{at:[.30,1.02,0],yaw:9,pitch:9,dist:7.0}],[dip+.05,{at:[.22,.72,0],yaw:4,pitch:4,dist:5.6}],[smell+.25,{at:[-.22,.86,0],yaw:-5,pitch:1,dist:5.0}],[past-.05,{at:[-.05,1.45,0],yaw:10,pitch:4,dist:8.0}],[landed,{at:[.28,2.35,0],yaw:18,pitch:6,dist:9.4}],
    [flush+.20,{at:[.28,2.05,0],yaw:21,pitch:9,dist:9.4}],[wave+.45,{at:[.30,1.05,0],yaw:12,pitch:8,dist:7.0}],[over,{at:[-.25,.62,0],yaw:4,pitch:3,dist:6.4}],[leaves_,{at:[-.35,-.35,0],yaw:10,pitch:3,dist:8.6}],[again,{at:[.18,.78,0],yaw:10,pitch:6,dist:6.2}],[le(7)+.10,{at:[.16,.72,0],yaw:3,pitch:4,dist:5.6}],
    [smells+.25,{at:[.30,2.35,0],yaw:18,pitch:5,dist:9.4}],[w(8,'may'),{at:[.18,1.25,0],yaw:12,pitch:4,dist:8.0}],[dried+.25,{at:[.15,.90,0],yaw:6,pitch:4,dist:6.9}],[we(8,'out')+.35,{at:[.32,2.45,0],yaw:14,pitch:5,dist:9.2}],[fix+.15,{at:[.28,1.95,0],yaw:20,pitch:8,dist:9.6}],[full+.25,{at:[.18,1.05,0],yaw:12,pitch:7,dist:7.4}],[l(9)+.35,{at:[.18,1.95,0],yaw:20,pitch:8,dist:10.6}],[kid-.10,{at:[.14,2.25,0],yaw:23,pitch:7,dist:11.6}],[D,start]]);

  return {frame(t){
    // straight or bent
    const k=1-ss(t,early-.05,early+.55)+1.0*back(t,bent-.30,bent+.35)*(t>early+1?1:0), kk=key(t,[[0,1],[early-.05,1],[early+.5,0],[bent-.30,0],[bent-.29,0]]), b=t<bent-.3?kk:back(t,bent-.30,bent+.40)+.05*ring(t,bent+.25,3,5); if(all.k!==b){const q=shape(b);all.forEach(x=>x.bend(q));all.k=b}
    // the water.  1.215 = the top of the bend: it can never stand higher
    const FULL=1.215, go=wave-.06, tail=leaves_-.42, slosh=.012*Math.sin(t*6.5)+.03*ring(t,.05,1.3,2.2), stand=key(t,[[0,FULL],[early-.02,FULL],[early+.22,.60],[early+.40,-.6],[water-.2,-.6],[water,.30],[w(6,'sits'),.80],[dip+.1,FULL],[flush+.05,FULL],[go,FULL+.03],[wave+.30,1.52],[wave+.55,1.45],[over,.90],[leaves_,.80],[fresh-.05,.74],[fresh+.15,.86],[again,FULL],[smells+.1,FULL],[dried+.15,.42],[fix-.02,.40],[full+.1,FULL],[D,FULL]])+slosh*(t<early||t>dip?1:0);
    const gone=on(t,early+.30,water-.1,.06)>.5, pull=t>go&&t<tail+.35; wBowl.level=gone||stand<.90?-99:stand; wA.level=gone?-99:pull?1.62:t>=tail+.35&&t<tail+.60?lerp(1.5,stand,ss(t,tail+.35,tail+.60)):Math.min(stand,1.30); top.visible=wBowl.level>0; top.position.y=wBowl.level; top.scale.setScalar(wide(wBowl.level));
    // during the flush: the front of the water falls from the top of the bend to the sewer (wB), and later its tail follows (wC)
    const down=lerp(1.5,-1.75,Math.pow(cl((t-go)/(over-go)),1.6)), end=lerp(1.6,-1.8,Math.pow(cl((t-tail)/.85),1.7)); wB.level=t>go&&t<tail?-down:-99; wC.level=t>=tail&&end>-1.7?end:-99; wB.edge.material.opacity=wC.edge.material.opacity=0; wetTo=t>go&&t<tail?down:-9; wetFrom=t>go&&t<tail?9:t>=tail&&end>-1.7?end:-9; wS.level=-2.36+.03*Math.sin(t*3.1)+.05*on(t,over,fresh,.4);
    // the gas
    const leak=on(t,stink-.5,water+.9,.25), dry=ss(t,dried-.35,dried+.05)*(1-ss(t,fix+.02,fix+.22)); open=Math.max(t>early+.3&&t<dip-.2?1-ss(t,water+.3,dip-.2):0,dry); block=1-Math.max(on(t,early+.25,water+.75,.35),dry*.6); front=t<dip?lerp(.12,2.05,ss(t,l(3)-.15,up+.45)):lerp(.55,1.75,ss(t,dried-.30,fix+.1)); air=t<dip?1-ss(t,water+.5,smell+.1):1-ss(t,fix-.02,full+.35);
    if(t<dip&&t>water)open=Math.min(open,1-ss(t,water,water+.5));
    // the plant droops in the stink and stands up again
    const sad=Math.max(ss(t,up-.15,up+.45)*(1-back(t,smell,smell+.7)),ss(t,dried+.2,fix-.1)*(1-back(t,fix+.15,full+.35))); leaves.forEach(([q,m,i])=>{q.rotation.z=lerp(.22+.10*(i%3)+.03*Math.sin(t*2.4+i),2.15+.2*hash(i),cl(sad));m.material.color.copy(green).lerp(brown,cl(sad)*.85)});
    knob.rotation.z=-.9*(on(t,flush-.05,flush+.45,.12)+on(t,fix-.08,fix+.30,.1)); lid.position.x=-.36+.02*ring(t,up+.1,6,3);
    // Nev: the queen on her throne -> launched by the smell -> back when it is fixed -> smells it again when the plug is dry -> crowned again for the loop
    const a=t-launch, away=a>0&&t<landed-.34, fly=a>0&&a<1.5, wear=t<launch||t>=dressed-.30, wave_=Math.max(on(t,queen-.05,w(2,'flushing')+.10,.18),on(t,w(9,"you'll")-.08,D-.60,.18));
    crown.visible=collar.visible=wear; if(t>=dressed-.30){const q=t>=dressed?1:ss(t,dressed-.30,dressed); crown.position.y=nev.top+(1-q)*5; collar.scale.setScalar(Math.max(.01,back(t,dressed-.05,dressed+.25)))}else{crown.position.y=nev.top; collar.scale.setScalar(1)}
    flying.visible=fly; if(fly){flying.position.set(.60-.95*a,3.97+3.4*a-2.7*a*a,-.28+1.0*a); flying.rotation.set(2.4*a,t*.5,3.9*a)}
    const drop=t>=landed-.34&&t<landed?1-Math.pow(cl((t-landed+.34)/.34),2):0, bounce=.24*Math.exp(-Math.max(0,t-landed)*7)*Math.cos((t-landed)*15)*(t>=landed?1:0)+.13*Math.exp(-Math.max(0,t-dressed)*8)*Math.cos((t-dressed)*16)*(t>=dressed?1:0);
    const sniff=on(t,smells-.10,dried+.05,.25), stinks=on(t,dried-.05,fix+.42,.22), bob=on(t,wave,leaves_,.3), look=key(t,[[0,[-.30,.34,.02]],[w(0,'water'),[-.10,.52,.04]],[le(0),[-.05,.55,0]],[l(2)-.10,[-.45,.0,0]],[queen+.05,[-.62,-.16,.05]],[w(2,'toilet'),[-.55,-.12,0]],[stink,[-.30,.30,0]],[w(3,'right'),[-.15,.58,0]],[launch,[-.45,-.25,0]],[landed,[-.55,.0,.0]],[landed+.35,[-.60,-.05,.16]],[flush,[-.20,.45,0]],[over,[-.10,.60,0]],[le(7),[-.35,.1,0]],[smells,[-.62,-.10,.20]],[dried,[-.25,.50,0]],[dried+.30,[-.70,-.18,-.10]],[fix+.1,[-.35,.40,0]],[full+.2,[-.55,.0,.12]],[kid-.35,[-.45,-.30,0]],[kid+.05,[-.45,.12,0]],[w(9,"you'll"),[-.62,-.14,.06]],[w(9,'answer')+.35,[-.62,-.10,-.05]],[D,[-.30,.34,.02]]]);
    const kick=.10*Math.sin(t*3.3), rest_=[[-.66,1.22,.72],[.66,1.22,.72]], up_=[[-.95,3.3,.2],[.95,3.3,.2]], face=[[-.52,2.62,1.02],[.52,2.62,1.02]], mix=(A,B,k)=>A.map((v,i)=>lerp(v,B[i],k)), up1=a>0&&t<landed+.05?1:0;
    let L=mix(rest_[0],face[0],stinks), R=mix(mix(rest_[1],[1.12,2.72+.12*Math.sin(t*10),.45],wave_),face[1],stinks); if(up1){L=up_[0];R=up_[1]}
    nev.pose(t,{show:!away||a<.85,x:.60+(away?.55*a:0),y:SEAT+(away?1.2*a+8.5*a*a:0)+drop*4.6+.035*bob*Math.sin(t*13),z:-.28,yaw:1.0+(away?2.2*a:0),lean:away?-.5*a:.03*Math.sin(t*2.1),tip:-.10*stinks+(away?-.2*a:0),sq:(away?-.22*ss(a,0,.12):0)+(drop>0?-.18:0)+bounce,head:look,L,R,legs:[1.36+kick-.5*up1,1.36-kick-.7*up1],wide:Math.max(on(t,w(3,'right')-.1,launch+1.2,.2),on(t,dried-.05,fix+.2,.2),.6*on(t,wave,over,.2)),shut:.95*Math.max(on(t,landed+.12,landed+.62,.12),on(t,w(9,'answer')+.06,w(9,'answer')+.46,.10))});
    // the watch swings in
    const inn=back(t,y1775-.05,y1775+.55)*(1-ss(t,bent+.35,bent+.8)); watchG.position.y=3.1+(1-inn)*4; watchG.visible=inn>.01; swing.rotation.z=.32*Math.sin(t*3.6); h1.rotation.z=-t*.9; h2.rotation.z=-t*10.8;
    const pu=on(t,took+.20,bent+.25,.15), q=1-ss(t,bent-.25,bent+.2); push1.set([1.75,-.35,.45],[-1,0,0],pu); push2.set([-1.75+.2*q,.62,.45],[1,0,0],pu*.9);
  }}};
