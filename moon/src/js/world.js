// Builds the school floor as merged meshes: baked light for everything that never moves, real lights for torches.
import * as T from 'three';
import*as L from'./level.js';import{V}from'./ver.js';
import{buildProps,doorMesh,CELL}from'./props.js';
import{pack,lmuv}from'./lightmap.js';
import{loadTex}from'./chars.js';import{decals}from'./decals.js';
const SC={terrazzo:[1.2,1.2],wood:[1.6,1.6],vinyl:[2,2],tile:[1.2,1.2],wtile:[1.2,1.2],paint:[3,3],panel:[2,3],brick:[1.5,1.5],ceil:[1.2,1.2],slat:[1.6,1.6],trim:[1,1]};
const ROUGH={terrazzo:.34,wood:.42,vinyl:.40,tile:.36,wtile:.38};
export const amb={value:new T.Vector3(.010,.012,.017)},gain={value:1};   // tiny floor so black never swallows the picture; gain = power flicker
/** a front of darkness that walks through the building: everything with x*dir.x+z*dir.y beyond the limit z loses its light by the share w */
/** how much of the house light is left while one plays: dim corners lose most of it, pools of light under a lamp keep more */
export const night={value:1};
/** how far the school has decayed: 0 = the school of the day, 1 = what it is once the game has been played */
export const rot={value:1},decay=v=>{rot.value=v;if(keep.dm){keep.dm.opacity=v;keep.dm.visible=v>.01}};
const NT='uniform float uNt;vec3 nt(vec3 c){float l=max(c.r,max(c.g,c.b));return c*mix(uNt,1.,.32*smoothstep(.05,.42,l))*step(0.,l);}\n';
export const dark={value:new T.Vector4(0,1,1e5,0)};
const DK='(1.-.98*uDk.w*smoothstep(-.8,.8,dot(vWp.xz,uDk.xy)-uDk.z))',VW=s=>{s.uniforms.uDk=dark;s.vertexShader='varying vec3 vWp;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vWp=(modelMatrix*vec4(position,1.)).xyz;')};
/** strength of the relief of every surface */
const REL={terrazzo:.55,wood:.85,vinyl:.6,tile:.9,wtile:.7,paint:1,panel:.85,brick:1.1,ceil:.8,slat:.9,trim:.7};
/** dirt that lies over everything (img/grime.webp): floors are worn and have wet places, walls are streaked from the ceiling and damp at the foot */
/* a lamp held close must not bleach what it shines on */
const KNEE='{vec3 d_=reflectedLight.directDiffuse;float m_=max(d_.r,max(d_.g,d_.b));reflectedLight.directDiffuse=d_/(1.+.42*max(0.,m_-.35));}';
const GR_V='varying vec3 vWn;\n',GR_F=`uniform sampler2D uGr;uniform float uRot;varying vec3 vWn;float gWet=0.;
vec3 grime(vec3 c,vec3 p,vec3 n){bool f=n.y>.5,o=n.y<-.5;float h=min(mod(p.y+.02,3.9)/3.22,.994);vec2 q=f?p.xz*.117+.21:o?p.zx*.087+.6:vec2((abs(n.x)>abs(n.z)?p.z:p.x+19.7)*.119,h);vec3 t=texture2D(uGr,q).rgb;float b=t.b-.5;
 if(f){float g=t.r+.16*b,d=smoothstep(.40,.88,g);gWet=smoothstep(.70,.82,g)*uRot;return c*mix(vec3(1.),vec3(.50,.45,.37),d*.56*uRot)*(1.-.36*gWet)*(1.+.34*b*uRot);}
 if(o)return c*mix(vec3(1.),vec3(.52,.45,.34),smoothstep(.62,.95,t.r+.2*b)*.7*uRot)*(1.+.24*b*uRot);
 return c*mix(vec3(1.),vec3(.34,.325,.25),t.g*.74*uRot)*(1.+.34*b*uRot);}\n`;
const RANGE=3.2,{FH}=L,names=['5-1','1학년','다목적실','화장실','보건실','행정실','도서관','식당','비상구','승강기','교무실','경비실','강당','2-4','상담실','과학실 1','과학실 2','준비실','동아리실','4-4','3-1','미술실','옥상','음악실','자치회실','실과실','빈 교실','5-4','5-3','5-2','교사실','6-1'];
const keep={mats:{},tex:{}};export const tex1=(u,srgb)=>keep.tex[u]=keep.tex[u]||loadTex(u,srgb).catch(e=>{delete keep.tex[u];throw e});
/** baked light of a zone: furniture vertices, then the probe grid */
export async function loadBake(z){const r=await fetch(V(`./bk/b${z}.bin`));if(!r.ok)throw new Error('bk'+z);return new Uint8Array(await r.arrayBuffer())}
/** builds the zone that level.js has switched to; dispose() frees it again */
export async function buildWorld(into,B,o={}){
 const scene=new T.Group(),{DOORS,SIGNS,LAMPS,TOP,ZID}=L;into.add(scene);
 const Q=L.buildQuads(),R=pack(Q),by={};
 const lm=await loadTex(ZID===1?'./img/lm.jpg':`./img/lm${ZID}.jpg`,true);lm.channel=1;lm.generateMipmaps=false;lm.minFilter=T.LinearFilter;
 Q.forEach((q,i)=>{const g=by[q.m]=by[q.m]||{p:[],n:[],uv:[],uv1:[],i:[]},n=[q.u[1]*q.v[2]-q.u[2]*q.v[1],q.u[2]*q.v[0]-q.u[0]*q.v[2],q.u[0]*q.v[1]-q.u[1]*q.v[0]],l=Math.hypot(...n),b=g.p.length/3,s=SC[q.m];n.forEach((v,k)=>n[k]=v/l);
  const fy=Math.abs(n[1])>.5?0:Math.floor((Math.min(q.o[1],q.o[1]+q.v[1])+.06)/FH)*FH;for(const[x,y]of[[0,0],[1,0],[1,1],[0,1]]){const p=q.o.map((v,k)=>v+q.u[k]*x+q.v[k]*y);g.p.push(...p);g.n.push(...n);g.uv.push(...(Math.abs(n[1])>.5?[p[0]/s[0],p[2]/s[1]]:Math.abs(n[0])>.5?[p[2]/s[0],(p[1]-fy)/s[1]]:[p[0]/s[0],(p[1]-fy)/s[1]]));g.uv1.push(...lmuv(R[i],x,y))}
  g.i.push(b,b+1,b+2,b,b+2,b+3)});
 const gr=await tex1('./img/grime.webp',false);gr.wrapS=gr.wrapT=T.RepeatWrapping;
 const hook=(m,dirt=1)=>{m.onBeforeCompile=s=>{VW(s);if(dirt){s.uniforms.uGr={value:gr};s.uniforms.uRot=rot;s.vertexShader=GR_V+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vWn=normal;');s.fragmentShader=GR_F+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n diffuseColor.rgb=grime(diffuseColor.rgb,vWp,vWn);').replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\n roughnessFactor=mix(min(.95,roughnessFactor*1.7),.07,gWet);').replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\n normal=normalize(mix(normal,nonPerturbedNormal,gWet*.92));')}s.uniforms.uAmb=amb;s.uniforms.uGain=gain;s.uniforms.uNt=night;s.fragmentShader=NT+'uniform vec3 uAmb;uniform float uGain;uniform vec4 uDk;varying vec3 vWp;\n'+s.fragmentShader.replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n '+KNEE+(dirt?'reflectedLight.indirectDiffuse*=clamp(1.+1.9*dot(normal-nonPerturbedNormal,(viewMatrix*vec4(.42,.80,.43,0.)).xyz),.30,1.9);':'')+'reflectedLight.indirectDiffuse=nt(reflectedLight.indirectDiffuse)*uGain*'+DK+';reflectedLight.indirectDiffuse+=uAmb*(.3+.7*uNt)*diffuseColor.rgb;')};return m};
 const mats=keep.mats;
 await Promise.all(Object.keys(by).map(async k=>{if(mats[k]){mats[k].lightMap=lm;return}const[t,nm]=await Promise.all([tex1(`./img/${k}.webp`),tex1(`./img/n_${k}.webp`,false)]);t.wrapS=t.wrapT=nm.wrapS=nm.wrapT=T.RepeatWrapping;t.anisotropy=o.aniso||4;nm.anisotropy=2;
  const d={map:t,normalMap:nm,normalScale:new T.Vector2(REL[k],REL[k]),lightMap:lm,lightMapIntensity:RANGE*Math.PI};mats[k]=hook(ROUGH[k]&&!o.low?new T.MeshStandardMaterial({...d,roughness:ROUGH[k],metalness:0}):new T.MeshLambertMaterial(d))}));
 for(const k in by){const g=by[k],G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(g.p,3));G.setAttribute('normal',new T.Float32BufferAttribute(g.n,3));G.setAttribute('uv',new T.Float32BufferAttribute(g.uv,2));G.setAttribute('uv1',new T.Float32BufferAttribute(g.uv1,2));G.setIndex(g.i);const m=new T.Mesh(G,mats[k]);m.receiveShadow=true;m.castShadow=k!=='ceil'&&k!=='slat';m.name=k;scene.add(m)}
 // marks on them
 {const t=await tex1('./img/decal.webp');t.anisotropy=o.aniso||4;let m=keep.dm;if(!m)m=keep.dm=hook(new T.MeshLambertMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,lightMapIntensity:RANGE*Math.PI,lightMap:lm}),0);m.lightMap=lm;const d=new T.Mesh(decals(Q,R),m);d.receiveShadow=true;d.name='marks';d.renderOrder=1;scene.add(d)}
 // furniture: one mesh, light baked per vertex
 const P=buildProps(),bl=B.subarray(0,P.p.length);loadProbes(B.subarray(P.p.length));
 const at=await tex1('./img/atlas.jpg');at.flipY=false;at.needsUpdate=true;const lin=P.c.map(v=>v**2.2);
 const mk=(e,b)=>{const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(e.p,3));G.setAttribute('normal',new T.Float32BufferAttribute(e.n,3));G.setAttribute('uv',new T.Float32BufferAttribute(e.uv,2));G.setAttribute('color',new T.Float32BufferAttribute(e.c.map(v=>v**2.2),3));if(b)G.setAttribute('bl',new T.BufferAttribute(b,3,true));G.setIndex(e.i);return G};
 let pm=keep.pm;if(!pm){pm=keep.pm=new T.MeshLambertMaterial({map:at,vertexColors:true});pm.onBeforeCompile=s=>{VW(s);s.uniforms.uAmb=amb;s.uniforms.uGain=gain;s.uniforms.uNt=night;s.uniforms.uGr={value:gr};s.uniforms.uRot=rot;s.vertexShader='attribute vec3 bl;varying vec3 vBl;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vBl=bl*bl*'+RANGE.toFixed(3)+';');s.fragmentShader=NT+'uniform vec3 uAmb;uniform float uGain;uniform vec4 uDk;uniform sampler2D uGr;uniform float uRot;varying vec3 vBl,vWp;\n'+s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\n {vec3 g=texture2D(uGr,vWp.xz*.31+vWp.yy*.27).rgb;float h=mod(vWp.y+.02,3.9);diffuseColor.rgb*=mix(vec3(1.),mix(vec3(1.),vec3(.58,.53,.44),smoothstep(.45,.95,g.r+.3*(g.b-.5))*.62)*(1.+.26*(g.b-.5))*mix(.62,1.,smoothstep(0.,.34,h)),uRot);}').replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n '+KNEE+'reflectedLight.indirectDiffuse+=(nt(vBl)*uGain*'+DK+'+uAmb*(.3+.7*uNt))*diffuseColor.rgb;')};}
 // one vertex buffer, one mesh per room so that rooms out of view are skipped
 const base=mk(P,bl),zs=[...P.zs,['end',P.i.length]],zi={},props={};for(let k=0;k<zs.length-1;k++){const z=zs[k][0],a=zi[z]=zi[z]||[];for(let t=zs[k][1];t<zs[k+1][1];t++)a.push(P.i[t])}
 for(const z in zi){const G=new T.BufferGeometry();for(const n in base.attributes)G.setAttribute(n,base.attributes[n]);G.setIndex(zi[z]);const b=new T.Box3(),v=new T.Vector3();for(const t of zi[z])b.expandByPoint(v.fromArray(P.p,t*3));G.boundingBox=b;G.boundingSphere=b.getBoundingSphere(new T.Sphere());const m=props[z]=new T.Mesh(G,pm);m.castShadow=z!=='shaft';m.receiveShadow=true;m.name=z;scene.add(m)}
 // doors: sliding, lit by the probe grid
 const doors=DOORS.map(d=>{const m=new T.Mesh(mk(doorMesh(d)),new T.MeshLambertMaterial({map:at,vertexColors:true}));m.position.set(d.ax==='x'?d.p:d.c,d.y,d.ax==='x'?d.c:d.p);if(d.ax==='z')m.rotation.y=Math.PI/2;m.castShadow=m.receiveShadow=true;probeLit(m.material);setProbe(m.material,m.position.x,d.y,m.position.z);scene.add(m);return{d,m,open:0,want:0}});
 // signs above the doors
 const st=await tex1('./img/signs.jpg'),sm=new T.MeshLambertMaterial({map:st});probeLit(sm);sm.userData.P.value.forEach(v=>v.set(.10,.11,.12));
 const sign=(t,x,y,z,r,w=.62,mat=sm)=>{const i=names.indexOf(t),g=new T.PlaneGeometry(w,w/2),u=g.attributes.uv;for(let k=0;k<4;k++)u.setXY(k,((i%4)+u.getX(k))/4,1-((i>>2)+1-u.getY(k))/8);const m=new T.Mesh(g,mat);m.position.set(x,y,z);m.rotation.y=r;scene.add(m);return m};
 for(const[t,f,x,z,r]of SIGNS)sign(t,x+Math.sin(r)*.13,f*FH+2.5,z+Math.cos(r)*.13,r);
 const ex=new T.MeshBasicMaterial({map:st,color:0xbfffd6}),red=new T.MeshBasicMaterial({color:0xff2a14}),dk=new T.MeshLambertMaterial({color:0x4a1410}),warm=new T.MeshBasicMaterial({color:0xffd9a0}),shade=new T.MeshStandardMaterial({color:0x2b2620,roughness:.7,side:T.DoubleSide});
 const put=(g,m,x,y,z,r=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.rotation.y=r;scene.add(o);return o},bulbs=[];
 for(const[x,y,z,,,k,r]of LAMPS){const s=Math.sin(r||0),c=Math.cos(r||0);if(k==='exit')sign('비상구',x+s*.02,y+.06,z+c*.02,r,.52,ex);
  else if(k==='alarm'){put(new T.BoxGeometry(.5,.62,.07),dk,x-s*.09,y-.42,z-c*.09,r);put(new T.SphereGeometry(.045,12,8),red,x-s*.03,y-.02,z-c*.03)}
  else if(k==='pend'){put(new T.CylinderGeometry(.10,.24,.18,20,1,true),shade,x,y+.10,z);put(new T.CylinderGeometry(.008,.008,.9,6),shade,x,y+.62,z);bulbs.push(put(new T.SphereGeometry(.055,14,10),warm,x,y+.02,z))}
  else if(k==='desk'){put(new T.CylinderGeometry(.05,.13,.13,18,1,true),shade,x,y+.03,z);put(new T.CylinderGeometry(.01,.01,.38,6),shade,x+.1,y-.18,z);bulbs.push(put(new T.SphereGeometry(.035,12,8),warm,x,y,z))}
  else if(k==='tube')bulbs.push(put(new T.BoxGeometry(1.2,.03,.1),new T.MeshBasicMaterial({color:0x9fc4b8}),x,(!L.SOLO&&y>4?FH:0)+3.14,z));else if(k==='cab')put(new T.BoxGeometry(1.3,.03,1.3),new T.MeshBasicMaterial({color:0xffe6c4}),x,3.17,z)}
 // glowing faces: vending machine, the lit kitchen hatch, the floor number over the lift
 const glow=(cell,w,h,x,y,z,r,col)=>{const g=new T.PlaneGeometry(w,h),u=g.attributes.uv,c=CELL[cell];for(let k=0;k<4;k++)u.setXY(k,(c[0]+.01+u.getX(k)*(c[2]-.02))/8,(c[1]+.01+(1-u.getY(k))*(c[3]-.02))/8);return put(g,new T.MeshBasicMaterial({map:at,color:col}),x,y,z,r)};
 for(const g of L.GLOWS)glow(...g);
 sky(into);
 return{doors,mats,props,lm,sign,atlas:at,mk,root:scene,bulbs,dispose(){into.remove(scene);lm.dispose();const seen=new Set();scene.traverse(q=>{if(q.geometry&&!seen.has(q.geometry)){seen.add(q.geometry);q.geometry.dispose()}const m=q.material;if(m&&!seen.has(m)&&m!==pm&&m!==keep.dm&&!Object.values(mats).includes(m)){seen.add(m);m.dispose()}})}}}
// moonlit town beyond the windows (invented skyline)
let out=null;function sky(into){if(!out){out=new T.Group();outside(out)}into.add(out);out.position.y=-L.BASE;out.visible=!L.SKY}
function outside(scene){const c=document.createElement('canvas');c.width=2048;c.height=1024;const g=c.getContext('2d'),HZ=886,G=g.createLinearGradient(0,0,0,HZ);G.addColorStop(0,'#0e1830');G.addColorStop(.55,'#1d2e4b');G.addColorStop(.9,'#3c5068');G.addColorStop(1,'#56656f');g.fillStyle=G;g.fillRect(0,0,2048,1024);let s=77;const r=()=>(s=s*16807%2147483647)/2147483647;
 for(let i=0;i<420;i++){g.fillStyle=`rgba(224,232,255,${r()**2*.8})`;const z=1+r()*1.3;g.fillRect(r()*2048,r()*640,z,z)}
 for(const[k,col,a]of[[0,'#2b3c47',84],[1,'#1c2a31',56]]){g.fillStyle=col;g.beginPath();g.moveTo(0,1024);for(let i=0;i<=128;i++){const x=i*16,t=i/128*6.28318;g.lineTo(x,HZ-a-Math.sin(t*3+k*2)*22-Math.sin(t*7+k)*11-Math.sin(t*13)*4)}g.lineTo(2048,1024);g.fill()}
 for(let i=0;i<30;i++){const x=i*68+r()*26,w=30+r()*26,h=90+r()**1.5*230;g.fillStyle=['#141d29','#1a2431','#10171f'][i%3];g.fillRect(x,HZ-h,w,h+140);g.fillStyle='rgba(150,180,215,.13)';g.fillRect(x,HZ-h,3,h);for(let a=0;a<w-7;a+=8)for(let b=0;b<h-8;b+=9)if(r()<.07){g.fillStyle=r()<.72?'rgba(255,212,146,.85)':'rgba(176,208,255,.7)';g.fillRect(x+4+a,HZ-h+5+b,3.6,4.2)}}
 g.fillStyle='#0c1216';g.fillRect(0,HZ+4,2048,140);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=T.RepeatWrapping;const B=o=>new T.MeshBasicMaterial({fog:false,toneMapped:false,...o});
 const m=new T.Mesh(new T.CylinderGeometry(90,90,110,64,1,true),B({map:t,side:T.BackSide,color:0xc8d2e0}));m.position.set(24,41,28);scene.add(m);
 const mo=new T.Mesh(new T.CircleGeometry(4.2,48),B({color:0xf6f1da}));{const d=new T.Vector3(-.62,.52,-.40).normalize().multiplyScalar(84);mo.position.set(20+d.x,2+d.y,30+d.z);mo.lookAt(20,2,30)}scene.add(mo);
 const hc=document.createElement('canvas');hc.width=hc.height=256;const q=hc.getContext('2d'),H=q.createRadialGradient(128,128,18,128,128,128);H.addColorStop(0,'rgba(200,215,240,.75)');H.addColorStop(.35,'rgba(150,175,215,.2)');H.addColorStop(1,'rgba(120,150,200,0)');q.fillStyle=H;q.fillRect(0,0,256,256);const ha=new T.Mesh(new T.PlaneGeometry(52,52),B({map:new T.CanvasTexture(hc),transparent:true,depthWrite:false,blending:T.AdditiveBlending}));ha.position.copy(mo.position).lerp(new T.Vector3(20,2,30),.02);ha.quaternion.copy(mo.quaternion);scene.add(ha);
 const sk=new T.Mesh(new T.CircleGeometry(95,40).rotateX(Math.PI/2),B({color:0x0e1830}));sk.position.set(24,95.5,28);scene.add(sk);const gr=new T.Mesh(new T.CircleGeometry(95,40).rotateX(-Math.PI/2),B({color:0x0c1216}));gr.position.set(24,-.6,28);scene.add(gr)}
// ---- probe grid: ambient cube per square metre for anything that moves
let PB=null,PG=null;function loadProbes(b){PB=b;PG=L.PROBE}
/** the open air has one light for every place */
export function flatProbe(v){PB=null;PG={flat:v}}
export function probeLit(m,P){m.userData.k=(m.userData.k||'')+'P';m.customProgramCacheKey=()=>m.userData.k;m.userData.P=P||{value:[0,1,2,3,4,5].map(()=>new T.Vector3())};const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old&&old.call(m,s,r);s.uniforms.uP=m.userData.P;s.uniforms.uGain=gain;s.uniforms.uAmb=amb;s.uniforms.uNt=night;s.fragmentShader=NT+'uniform vec3 uP[6];uniform float uGain;uniform vec3 uAmb;\n'+s.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 {vec3 wn=inverseTransformDirection(normal,viewMatrix);vec3 q=wn*wn;vec3 e=q.x*(wn.x>0.?uP[0]:uP[1])+q.y*(wn.y>0.?uP[2]:uP[3])+q.z*(wn.z>0.?uP[4]:uP[5]);reflectedLight.indirectDiffuse+=(nt(e)*uGain+uAmb*1.6*(.3+.7*uNt))*diffuseColor.rgb;}`)};return m}
/** for the child one plays: strong lamps do not bleach her, and a thin cold edge keeps her apart from the dark */
export const rim={value:new T.Vector3(.062,.088,.118)};
export function edgeLit(m,k=1,tm=1){m.userData.k=(m.userData.k||'')+'R';m.userData.rk={value:new T.Vector2(k,tm)};m.customProgramCacheKey=()=>m.userData.k;const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old&&old.call(m,s,r);s.uniforms.uRim=rim;s.uniforms.uRk=m.userData.rk;s.fragmentShader='uniform vec3 uRim;uniform vec2 uRk;\n'+s.fragmentShader.replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 {const vec3 W_=vec3(.30,.59,.11);float l1=dot(reflectedLight.directDiffuse,W_),l2=dot(reflectedLight.directSpecular,W_);reflectedLight.directDiffuse/=1.+max(0.,l1-.42/uRk.y)*1.25*uRk.y*uRk.y;reflectedLight.directSpecular*=.42/(uRk.y*uRk.y)/(1.+l2*2.6);
 float rf=uRk.x*pow(1.-clamp(abs(dot(normal,normalize(vViewPosition))),0.,1.),3.);reflectedLight.indirectDiffuse+=uRim*rf*(.40+diffuseColor.rgb*1.1);}`)};return m}
export function setProbe(m,x,y,z,k=1){if(!m.userData.P)return;if(PG&&PG.flat){PG.flat.forEach((c,d)=>m.userData.P.value[d].set(...c).multiplyScalar(k));return}if(!PB)return;const NX=PG.nx,NZ=PG.nz,X=Math.max(0,Math.min(NX-1.01,x-.5)),Z=Math.max(0,Math.min(NZ-1.01,z-PG.z0)),F=Math.max(0,Math.min(1,y/FH)),i=X|0,j=Z|0,a=X-i,b=Z-j,V=m.userData.P.value;for(let d=0;d<6;d++){let r=0,g=0,c=0;for(let f=0;f<2;f++){const q=f?F:1-F;if(q<.01)continue;for(let n=0;n<4;n++){const ii=i+(n&1),jj=j+(n>>1),w=q*(n&1?a:1-a)*(n>>1?b:1-b),o=(((f*NZ+jj)*NX+ii)*6+d)*3;r+=(PB[o]/255)**2*w;g+=(PB[o+1]/255)**2*w;c+=(PB[o+2]/255)**2*w}}V[d].set(r,g,c).multiplyScalar(RANGE*k)}}
