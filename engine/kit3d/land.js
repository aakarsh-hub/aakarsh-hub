// THE LANDSCAPE EFFECTS (2 January 2027, his second list): water with ripples and reflections · wind in grass · golden light.  They sit on top of cine.js: README.md, "The film look".
//   import {land} from '../land.js';      const LD=land(CN);          // once, after cine(K)
//   LD.water({parent, y:.03, size:[300,500], at:[-160,60], bank:'+x'})   a river or lake that mirrors the world, with ripples that run and the sun's glitter.  water.set({sun:[x,y,z], sunColor, deep, haze, ...}) per shot
//   LD.grass(parent,{area:[x0,z0,x1,z1], n:12000, h:[.5,1.2]})           tall grass that bends in gusts.  grass.set({sun, amb, gust:[x,z,radius,strength], ...}) per shot
// Both are stateless in time: any second can be drawn by itself.
import * as T from 'three';

export const land=C=>{
  const K=C.K, {S,R,cam,W,H,hash}=K, pr=R.getPixelRatio(), w=Math.round(W*pr), h=Math.round(H*pr), V=(...a)=>new T.Vector3(...a), LD={};
  const NOISE=`float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}`;

  // ------------------------------------------------------------ WATER: a mirror with ripples (the mirrored world is drawn once more from below, as in C.wet), deep colour where we look down, the sun's glitter, haze far away
  LD.water=({parent=S,y=.03,size=[200,200],at=[0,0],res=.5,ripple=.022,scale=1,speed=1,far=420,bank=2.5,deep='#0c2436',haze='#d99a70',sun=[1,.12,0],sunColor='#ffd9a0',glitter=1.6,k=1}={})=>{
    const rt=new T.WebGLRenderTarget(Math.round(w*res),Math.round(h*res),{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter,magFilter:T.LinearFilter}), vc=new T.PerspectiveCamera(), tm=new T.Matrix4();
    const m=new T.ShaderMaterial({transparent:true,depthWrite:false,fog:false,toneMapped:false,
      uniforms:{t:{value:rt.texture},tm:{value:tm},time:{value:0},k:{value:k},rip:{value:ripple},sc:{value:scale},sp:{value:speed},far:{value:far},bank:{value:bank},hf:{value:new T.Vector2(size[0]/2,size[1]/2)},deep:{value:new T.Color(deep)},haze:{value:new T.Color(haze)},sun:{value:V(...sun).normalize()},sunC:{value:new T.Color(sunColor)},gl:{value:glitter}},
      vertexShader:`uniform mat4 tm;varying vec4 vR;varying vec3 vW;varying vec3 vL;void main(){vL=position;vec4 p=modelMatrix*vec4(position,1.);vW=p.xyz;vR=tm*p;gl_Position=projectionMatrix*viewMatrix*p;}`,
      fragmentShader:`uniform sampler2D t;uniform float time,k,rip,sc,sp,far,bank,gl;uniform vec2 hf;uniform vec3 deep,haze,sun,sunC;varying vec4 vR;varying vec3 vW;varying vec3 vL;${NOISE}
        float wv(vec2 p){float T=time*sp;return .50*ns(p*.55*sc+vec2(T*.42,T*.16))+.30*ns(p*1.7*sc+vec2(-T*.50,T*.38))+.20*ns(p*4.6*sc+vec2(T*.9,-T*.7));}
        void main(){vec2 p=vW.xz;vec3 v=cameraPosition-vW;float dist=length(v);v/=dist;float e=.12;
          vec2 g=vec2(wv(p+vec2(e,0.))-wv(p-vec2(e,0.)),wv(p+vec2(0.,e))-wv(p-vec2(0.,e)))/(2.*e);vec3 N=normalize(vec3(-g.x*.55,1.,-g.y*.55));
          float F=.03+.97*pow(1.-clamp(dot(v,N),0.,1.),5.);vec2 uv=vR.xy/vR.w+vec2(g.x,g.y*2.6)*rip*(.35+12./(12.+dist));vec3 c=texture2D(t,uv,.6).rgb;
          vec3 col=mix(deep,c,clamp(F*1.25+.16,0.,1.));float s=max(dot(reflect(-v,N),sun),0.);col+=sunC*(pow(s,220.)*6.+pow(s,24.)*.35)*gl;
          col=mix(col,haze,smoothstep(far*.35,far,dist)*.85);float a=smoothstep(0.,bank,hf.x-abs(vL.x))*smoothstep(0.,bank,hf.y-abs(vL.z));gl_FragColor=vec4(col*k,a);}`});
    const mesh=new T.Mesh(new T.PlaneGeometry(size[0],size[1]).rotateX(-Math.PI/2),m); mesh.position.set(at[0],y,at[1]); mesh.renderOrder=3; mesh.frustumCulled=false; parent.add(mesh);
    const n=V(0,1,0), rp=V(), cp=V(), view=V(), look=V(), tg=V(), rot=new T.Matrix4(), plane=new T.Plane(), clip=new T.Vector4(), q=new T.Vector4();
    const update=shadows=>{mesh.getWorldPosition(rp);cp.setFromMatrixPosition(cam.matrixWorld);view.subVectors(rp,cp);if(view.dot(n)>0)return;view.reflect(n).negate().add(rp);rot.extractRotation(cam.matrixWorld);look.set(0,0,-1).applyMatrix4(rot).add(cp);tg.subVectors(rp,look).reflect(n).negate().add(rp);
      vc.position.copy(view);vc.up.set(0,1,0).applyMatrix4(rot).reflect(n);vc.lookAt(tg);vc.far=cam.far;vc.near=cam.near;vc.updateMatrixWorld();vc.projectionMatrix.copy(cam.projectionMatrix);vc.projectionMatrixInverse.copy(cam.projectionMatrixInverse);
      tm.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(vc.projectionMatrix).multiply(vc.matrixWorldInverse);
      plane.setFromNormalAndCoplanarPoint(n,rp).applyMatrix4(vc.matrixWorldInverse);clip.set(plane.normal.x,plane.normal.y,plane.normal.z,plane.constant);const e=vc.projectionMatrix.elements;
      q.x=(Math.sign(clip.x)+e[8])/e[0];q.y=(Math.sign(clip.y)+e[9])/e[5];q.z=-1;q.w=(1+e[10])/e[14];clip.multiplyScalar(2/clip.dot(q));e[2]=clip.x;e[6]=clip.y;e[10]=clip.z+1-.003;e[14]=clip.w;
      mesh.visible=false;const au=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=shadows&&au;R.setRenderTarget(rt);R.render(S,vc);R.shadowMap.autoUpdate=au;mesh.visible=true;m.uniforms.time.value=C.time};
    const u=m.uniforms, mir={mesh,update,u,set:(o={})=>{if(o.sun)u.sun.value.set(...o.sun).normalize();if(o.sunColor)u.sunC.value.set(o.sunColor);if(o.deep)u.deep.value.set(o.deep);if(o.haze)u.haze.value.set(o.haze);for(const a of ['k','far']) if(o[a]!=null)u[a].value=o[a];if(o.ripple!=null)u.rip.value=o.ripple;if(o.glitter!=null)u.gl.value=o.glitter;if(o.speed!=null)u.sp.value=o.speed}};
    C.mirrors.push(mir); return mir};

  // ------------------------------------------------------------ WIND IN GRASS: blades that bend in gusts which travel over the field; near a passing train its own wind lays them flat (gust).  Shaded in two flat tones plus the light from behind: stylised, not counted blade by blade
  LD.grass=(parent,{area=[-10,-10,10,10],n=9000,h=[.45,1.1],width=.07,y=0,base='#2f3d1c',tip='#9bb04a',seed=1,keep=null,dir=[.2,0,1],amp=.55,speed=2.2,haze='#d99a70',dens=.004}={})=>{
    const seg=4, pos=[], idx=[]; for(let i=0;i<=seg;i++){const t=i/seg,ww=.5*(1-t*t*.92);pos.push(-ww,t,0, ww,t,0)} for(let i=0;i<seg;i++){const a=i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2)}
    const g=new T.InstancedBufferGeometry(); g.setAttribute('position',new T.Float32BufferAttribute(pos,3)); g.setIndex(idx); const off=[], inf=[]; let c=0, i=0;
    while(c<n&&i<n*6){i++;const x=area[0]+hash(i*3.1+seed)*(area[2]-area[0]),z=area[1]+hash(i*5.7+seed*2)*(area[3]-area[1]);if(keep&&!keep(x,z))continue;off.push(x,y,z);inf.push(h[0]+(h[1]-h[0])*hash(i*7.3+seed)**1.6,hash(i*9.1+seed)*6.283,hash(i*11.3+seed),.75+.5*hash(i*13.7+seed));c++}
    g.setAttribute('off',new T.InstancedBufferAttribute(new Float32Array(off),3)); g.setAttribute('inf',new T.InstancedBufferAttribute(new Float32Array(inf),4)); g.instanceCount=c;
    const m=new T.ShaderMaterial({side:T.DoubleSide,fog:false,toneMapped:false,
      uniforms:{time:{value:0},wd:{value:V(...dir).normalize()},amp:{value:amp},sp:{value:speed},wid:{value:width},gust:{value:new T.Vector4(0,0,1,0)},base:{value:new T.Color(base)},tip:{value:new T.Color(tip)},amb:{value:new T.Color('#6a5a50')},sunC:{value:new T.Color('#ffc890')},sun:{value:V(1,.2,0).normalize()},haze:{value:new T.Color(haze)},dens:{value:dens}},
      vertexShader:`attribute vec3 off;attribute vec4 inf;uniform float time,amp,sp,wid;uniform vec3 wd;uniform vec4 gust;varying float vT;varying float vK;varying vec3 vW;
        void main(){float t=position.y,cy=cos(inf.y),sy=sin(inf.y);vec3 p=vec3(position.x*wid*cy,0.,position.x*wid*sy);
          float ph=dot(off.xz,wd.xz)*.21-time*sp+sin(off.x*.11+off.z*.07)*2.2,gu=.5+.5*sin(ph);gu*=gu;float d=distance(off.xz,gust.xy),tr=gust.w*exp(-d*d/(gust.z*gust.z));
          float b=amp*(.22+.78*gu)+.10*sin(time*7.+inf.z*6.283+off.x)+tr;vec3 dr=normalize(wd+vec3(.25*sin(inf.z*9.),0.,.25*cos(inf.z*7.)));
          p+=dr*b*t*t*inf.x;p.y=inf.x*t*(1.-.32*min(b*b,1.)*t);vec4 wp=modelMatrix*vec4(p+off,1.);vW=wp.xyz;vT=t;vK=inf.w*(.8+.45*gu);gl_Position=projectionMatrix*viewMatrix*wp;}`,
      fragmentShader:`uniform vec3 base,tip,amb,sunC,sun,haze;uniform float dens;varying float vT;varying float vK;varying vec3 vW;
        void main(){vec3 v=normalize(cameraPosition-vW);float tone=step(.42,vT)*.5+step(.78,vT)*.5;vec3 c=mix(base,tip,tone)*vK*(amb+sunC*(.35+.65*vT));
          c+=sunC*pow(max(dot(-v,sun),0.),3.)*vT*vT*.55;float d=distance(cameraPosition,vW);gl_FragColor=vec4(mix(c,haze,1.-exp(-dens*dens*d*d)),1.);}`});
    const mesh=new T.Mesh(g,m); mesh.frustumCulled=false; parent.add(mesh); C.on(t=>{m.uniforms.time.value=t}); const u=m.uniforms;
    return {mesh,u,count:c,set:(o={})=>{if(o.sun)u.sun.value.set(...o.sun).normalize();if(o.sunColor)u.sunC.value.set(o.sunColor);if(o.amb)u.amb.value.set(o.amb);if(o.haze)u.haze.value.set(o.haze);if(o.gust)u.gust.value.set(...o.gust);if(o.amp!=null)u.amp.value=o.amp;if(o.dens!=null)u.dens.value=o.dens}}};

  return LD};
