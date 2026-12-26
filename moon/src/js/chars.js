// Characters: decode mesh data, build skinned meshes, procedural animation
import{V}from'./ver.js';import * as T from 'three';
export const B={hips:0,spine:1,chest:2,neck:3,head:4,jaw:5,armL:6,foreL:7,handL:8,armR:9,foreR:10,handR:11,thighL:12,shinL:13,footL:14,thighR:15,shinR:16,footR:17,clavL:18,clavR:19};
import{Gait}from'./gait.js';import{MO,Mover,loadMotion,twist,blend,whole,alive}from'./mocap.js';import{hang,Hang,swayMat}from'./sway.js';import{gaze,startle,gesture,reach,grip}from'./acting.js';
const PAR=[-1,0,1,2,3,4,18,6,7,19,9,10,0,12,13,0,15,16,2,2];
const cache={};let hairTex,longTex;
const texLoader=new T.TextureLoader();
export const loadTex=(u,srgb=true)=>new Promise((ok,no)=>texLoader.load(V(u),t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=srgb?2:1;ok(t)},undefined,()=>no(new Error(u))));
/** browsers remember a module that could not be fetched, so the next try asks under another name */
let tries=0;export const mod=u=>{const a=V(u);return import(a+(tries?(a.includes('?')?'&':'?')+'r='+tries:'')).catch(e=>{tries++;throw e})};
export function decode(meta,data){
  const s=atob(data),u8=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u8[i]=s.charCodeAt(i);
  return meta.meshes.map(m=>{
    let o=m.off;const n=m.nv,al=x=>(x+3)&~3,buf=u8.buffer;
    const p=new Int16Array(buf,o,n*3);o+=al(n*6);const nr=new Int8Array(buf,o,n*3);o+=al(n*3);
    const uv=new Uint16Array(buf,o,n*2);o+=n*4;const si=new Uint8Array(buf,o,n*4);o+=n*4;const sw=new Uint8Array(buf,o,n*4);o+=n*4;
    const c=new Uint8Array(buf,o,n*3);o+=al(n*3);const ix=new Uint16Array(buf,o,m.ni);
    const P=new Float32Array(n*3);for(let i=0;i<n*3;i++)P[i]=p[i]/32767*m.sc;
    const C=new Float32Array(n*3);for(let i=0;i<n*3;i++)C[i]=(c[i]/255)**2.2;
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(nr,3,true));g.setAttribute('uv',new T.BufferAttribute(uv,2,true));
    if(m.mo!=null){const d=new Int16Array(buf,m.mo,n*3),D=new Float32Array(n*3);for(let i=0;i<n*3;i++)D[i]=d[i]/32767*m.ms;g.morphAttributes.position=[new T.BufferAttribute(D,3)];g.morphTargetsRelative=true}
    if(m.alt){g.morphTargetsRelative=true;const A={position:[],normal:[],color:[]};for(const[q,ms]of m.alt){const d=new Int16Array(buf,q,n*3),e=new Int8Array(buf,q+al(n*6),n*3),f=new Uint8Array(buf,q+al(n*6)+al(n*3),n*3),D=new Float32Array(n*3),N=new Float32Array(n*3),K=new Float32Array(n*3);for(let i=0;i<n*3;i++){D[i]=d[i]/32767*ms;N[i]=(e[i]-nr[i])/127;K[i]=(f[i]/255)**2.2-C[i]}A.position.push(new T.BufferAttribute(D,3));A.normal.push(new T.BufferAttribute(N,3));A.color.push(new T.BufferAttribute(K,3))}Object.assign(g.morphAttributes,A)}
    g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4,true));g.setAttribute('color',new T.BufferAttribute(C,3));g.setIndex(new T.BufferAttribute(ix,1));
    return {tag:m.tag,g};
  });
}
/** pictures that several figures use are fetched once */
const pics={};export const picOf=f=>pics[f]=pics[f]||loadTex('./img/'+f,!/_n\./.test(f)).then(t=>{t.flipY=false;if(f==='cl_n.webp'){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(3,3)}t.needsUpdate=true;return t},e=>{delete pics[f];throw e});
/** the figures of the second making say themselves what they are made of */
const FOUR={has:n=>!/^(boy|girl|guard)$/.test(n)};
async function load4(name){const[{meta,data}]=await Promise.all([mod(`./ch/${name}.js`),loadMotion()]),tx={};await Promise.all([...new Set(Object.values(meta.mats).flatMap(m=>[m.map,m.nm].filter(Boolean)))].map(async f=>{tx[f]=await picOf(f)}));const mats={};
  for(const k in meta.mats){const m=meta.mats[k];if(m.flat){mats[k]=new T.MeshBasicMaterial({color:0x010101});continue}const o={vertexColors:true,roughness:m.r??.8,metalness:m.me||0,map:tx[m.map]};if(m.nm){o.normalMap=tx[m.nm];o.normalScale=new T.Vector2(m.ns||1,m.ns||1)}if(m.cut)Object.assign(o,{alphaTest:.38,alphaToCoverage:true,side:T.DoubleSide});mats[k]=new T.MeshStandardMaterial(o)}
  return cache[name]={meta,geos:decode(meta,data),mats,four:1}}
export async function loadChar(name){
  if(cache[name])return cache[name];if(FOUR.has(name))return load4(name);
  const [{meta,data},map]=await Promise.all([mod(`./ch/${name}.js`),loadTex(`./img/c_${name}.jpg`),loadMotion()]);
  hairTex=hairTex||await loadTex('./img/hair.png');
  map.flipY=false;map.needsUpdate=true;hairTex.flipY=false;hairTex.needsUpdate=true;
  const geos=decode(meta,data);if(meta.meshes.some(m=>m.tag==='hairL')&&!longTex){longTex=await loadTex('./img/hr_long.webp');longTex.flipY=false;longTex.needsUpdate=true}
  const body=new T.MeshStandardMaterial({map,vertexColors:true,roughness:.78,metalness:0});
  return cache[name]={meta,geos,map,mats:{
    body,face:body,hairL:new T.MeshStandardMaterial({map:longTex||null,vertexColors:true,roughness:.6,alphaTest:.4,alphaToCoverage:true,side:T.DoubleSide}),mask:new T.MeshStandardMaterial({map,vertexColors:true,roughness:.9,side:T.DoubleSide}),
    hair:new T.MeshLambertMaterial({map:hairTex,vertexColors:true,alphaTest:.45,alphaToCoverage:true,side:T.DoubleSide})}};
}
/** hair, straw and wide skirts of the second making follow late. The share of a point comes from where it is: the further from the head, or from the hips, the looser */
function swing(a){const M=a.def.meta,hd=M.bones[B.head],hy=M.bones[B.hips][1],add=(m,fn,bone,at,k,c,air,max)=>{const g=m.geometry;if(!g.attributes.aSw){const p=g.attributes.position,si=g.attributes.skinIndex,sw=g.attributes.skinWeight,o=new Float32Array(p.count);for(let i=0;i<p.count;i++)o[i]=fn(p.getX(i),p.getY(i),p.getZ(i),i,si,sw);g.setAttribute('aSw',new T.BufferAttribute(o,1))}const h=new Hang(a.b[bone],at,k,c,air,max);swayMat(m.material,h.u);(a.hangs=a.hangs||[]).push(h)},cl=v=>Math.max(0,Math.min(1,v));
  for(const t of['hair','straw']){const m=a.part&&a.part[t];if(m)add(m,(x,y,z)=>cl((Math.hypot(x-hd[0],y-hd[1]-.10,z-hd[2])-.17)/.62)**1.35,t==='hair'?B.head:B.chest,[0,-.22,-.05],t==='hair'?44:70,t==='hair'?3.2:5,1.5,t==='hair'?.16:.07)}
  // cloth that hangs from the hips has nothing to do with the shins
  const b=a.part&&a.part.body;if(b&&!M.meshes.some(q=>q.alt))add(b,(x,y,z,i,si,sw)=>{let leg=0;for(let k=0;k<4;k++){const j=si.getComponent(i,k);if(j===B.shinL||j===B.shinR||j===B.footL||j===B.footR||j>=B.neck&&j<=B.handR||j>=B.clavL)leg+=sw.getComponent(i,k)}return leg>.02?0:cl((hy-.12-y)/(hy*.85))**1.5},B.hips,[0,-.40,0],58,5.2,2.2,.13)}
export class Actor{
  constructor(def){
    this.def=def;this.root=new T.Group();const H=def.meta.bones;this.h=def.meta.h;
    this.b=H.map(()=>new T.Bone());H.forEach((p,i)=>{const q=PAR[i];if(q<0){this.b[i].position.set(...p);this.root.add(this.b[i])}else{this.b[i].position.set(p[0]-H[q][0],p[1]-H[q][1],p[2]-H[q][2]);this.b[q].add(this.b[i])}});
    this.hipY=H[0][1];this.hipZ=H[0][2];this.legLen=H[0][1]-H[14][1];
    this.root.updateMatrixWorld(true);const sk=new T.Skeleton(this.b);this.meshes=[];this.mats={};
    for(const{tag,g}of def.geos){const mt=this.mats[tag]=def.own?def.mats[tag]:def.mats[tag].clone();const m=new T.SkinnedMesh(g,mt);m.bind(sk,new T.Matrix4());m.frustumCulled=false;m.castShadow=true;m.receiveShadow=tag==='body';if(g.morphAttributes.position)(this.morphs=this.morphs||[]).push(m);this.root.add(m);this.meshes.push(m);(this.part=this.part||{})[tag]=m}
    if(def.four){swing(this);for(const k of['hair','straw','eye','void'])if(this.part[k])this.part[k].castShadow=false}
    this.cur=new Float32Array(60);this.tar=new Float32Array(60);this.hy=0;this.hz=0;this.thy=0;this.thz=0;this.ph=0;this.t=Math.random()*9;
  }
  set(b,x=0,y=0,z=0){const i=B[b]*3;this.tar[i]=x;this.tar[i+1]=y;this.tar[i+2]=z}
  add(b,x=0,y=0,z=0){const i=B[b]*3;this.tar[i]+=x;this.tar[i+1]+=y;this.tar[i+2]+=z}
  clear(){this.tar.fill(0);this.thy=0;this.thz=0}
  /** every joint is a critically damped spring: it starts softly and arrives softly. k = quickness */
  apply(dt,k=12){const w=k*1.75,x=w*dt,E=1/(1+x+.48*x*x+.235*x*x*x),C=this.cur,V=this.vel=this.vel||new Float32Array(62),G=this.tar;for(let i=0;i<60;i++){const c=C[i]-G[i],t=(V[i]+w*c)*dt;V[i]=(V[i]-w*t)*E;C[i]=G[i]+(c+t)*E}
    {const c=this.hy-this.thy,t=(V[60]+w*c)*dt;V[60]=(V[60]-w*t)*E;this.hy=this.thy+(c+t)*E}{const c=this.hz-this.thz,t=(V[61]+w*c)*dt;V[61]=(V[61]-w*t)*E;this.hz=this.thz+(c+t)*E}
    for(let i=0;i<20;i++)this.b[i].rotation.set(C[i*3],C[i*3+1],C[i*3+2]);this.b[0].position.x=0;this.b[0].position.y=this.hipY+this.hy;this.b[0].position.z=this.hipZ+this.hz}
  // legs: phase driven, foot plants; amp in radians, lift = knee bend
  legs(ph,amp,lift,base=0){for(const[s,o]of[['L',0],['R',Math.PI]]){const p=ph+o,sw=Math.sin(p),up=Math.max(0,Math.cos(p));this.set('thigh'+s,-sw*amp-up*lift*.45-base);this.set('shin'+s,up*lift*1.5+Math.max(0,-sw)*amp*.5+.08+base*2);this.set('foot'+s,sw*amp*.35-up*lift*.35+Math.max(0,-sw)*amp*.4-base)}}
}
/** the game lends the height of the floor here, so that everybody finds the steps of a stair */
export let floorFn=null;export const setFloor=f=>{floorFn=f};
/** legs of a figure. kind = way of walking (gait.js) */
export function walkOn(a,dt,kind,o){return(a.gait=a.gait||new Gait(a)).step(dt,kind,o)}
const lerp=(a,b,k)=>a+(b-a)*k,ease=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)};
const soft=(a,n,to,dt,k=10)=>{const o=a.ow=a.ow||{},c=o[n]||0;return o[n]=c+(to-c)*(1-Math.exp(-k*dt))},ss=(x,a,b)=>ease((x-a)/(b-a)),PQ=new T.Quaternion();
/** which loop of real motion belongs to which way of moving */
export const PLAY={idle:'idle',walk:'walk',run:'run',sneak:'sneak',crouch:'crouch',fear:'fear',back:'walk',calm:'calm',ready:'ready',huddle:'huddle',creep:'creep',cold:'cold',pant:'pant'};
const TP=new T.Vector3(),TP2=new T.Vector3(),TD=new T.Vector3(),TU=new T.Vector3();
/** human locomotion. st: idle|sneak|walk|run|crouch|jump|sit|fear. The root has to be in its place before this is called.
 *  o.ground = height of the floor, o.speed is only needed to walk on the spot, o.at = what she looks at (a point of the world), o.fear and o.pant 0..1,
 *  o.vary = now and then she does something while she waits, o.touch = {p, w, s, up} a hand on a thing, o.ges = [gesture, share, options] */
export function human(a,dt,st,speed,o={}){
  a.t+=dt;if(a.face)a.face.update(dt);const t=a.t,pn=soft(a,'pn',o.pant||0,dt,2),b=a.b;a.bp=(a.bp||0)+dt*(1.7+5.2*pn+(o.fear?1.6:0));const br=Math.sin(a.bp)*(1+2.2*pn);
  if(st==='sit'){a.clear();const le=o.lean||0;a.thy=o.y??-.38;a.set('thighL',-1.5,0,.08);a.set('thighR',-1.5,0,-.08);a.set('shinL',1.5);a.set('shinR',1.5);a.set('spine',.18+le*.55,Math.sin(t*.53)*.02,Math.sin(t*.37)*.015);a.set('chest',.12+br*.014+le*.45,Math.sin(t*.41+1)*.03);a.set('head',.1,Math.sin(t*.33)*.03,Math.sin(t*.47)*.02);a.set('armL',-.75,0,-.1);a.set('armR',-.75,0,.1);a.set('foreL',-.95);a.set('foreR',-.95);a.apply(dt,o.k||10);alive(a,dt,'calm',1.6,.22);if(a.gait)a.gait.new=1;if(a.mv)a.mv.has=0;hang(a,dt);return}
  // on the back; the scene turns the root by a quarter. up = 0 lies, 1 sits with straight legs
  if(st==='lie'){a.clear();const u=o.up||0,h=o.head||[0,0];a.set('hips',u*.86);a.set('spine',u*.34+br*.012);a.set('chest',u*.22+br*.020);a.set('neck',.10-u*.12,h[0]*.4);a.set('head',.12-u*.14+h[1],h[0]*.6);a.set('thighL',-u*.86-.02,0,.04);a.set('thighR',-u*.86-.02,0,-.04);a.set('shinL',.04);a.set('shinR',.04);a.set('footL',.35);a.set('footR',.35);const w=o.arm||0;a.set('armL',-.10-u*.50-w*.9,0,.10);a.set('armR',-.10-u*.50-w*.7,0,-.10);a.set('foreL',-.30-w*1.2,0,-.10);a.set('foreR',-.30-w*1.3,0,.10);a.apply(dt,o.k||7);if(a.gait)a.gait.new=1;if(a.mv)a.mv.has=0;hang(a,dt);return}
  const g=a.gait=a.gait||new Gait(a),m=a.mv=a.mv||new Mover(a),run=st==='run',sn=st==='sneak',cr=st==='crouch',air=st==='jump',sp=g.sp||0,go=g.on||sp>.22,w=g.w*(air?0:1);a.it=o.vary&&!go&&!o.fear&&o.aim==null&&!cr&&!sn&&!air&&!o.touch?(a.it||0)+dt:0;if(a.it>14.5)a.it=Math.random()*3;const tired=!go&&pn>.42&&!cr&&!sn&&!air&&o.aim==null&&!o.touch;a.lo=cr&&!go?(a.lo||0)+dt:0;const hud=cr&&a.lo>.22&&o.aim==null;
  const nm=PLAY[tired?'pant':a.it>8.8?'cold':st==='fear'||!go&&o.fear>.5&&!sn&&!cr&&!air&&o.aim==null?'fear':cr?(hud?'huddle':'crouch'):sn?(go?'sneak':'ready'):air?(a.was||'idle'):!go?(o.calm?'calm':'idle'):run?'run':o.fear>.5&&o.aim==null?'creep':'walk'],c=MO[nm];if(!air)a.was=!go?'idle':run?'run':'walk';const K=nm==='creep'?MO.walk:c;
  const amp=c.c?Math.max(cr||sn?.35:.45,Math.min(1.2,.42+.58*sp/((c.v||1)*g.ls_)))*(.35+.65*w):soft(a,'am',o.aim!=null?.30:o.calm?o.vary!==undefined?1:.55:.82,dt,5);m.play(nm,run?11:8).step(dt,c.c?g.ph:null,hud?.34:1,amp).pose();
  const ln=g.lean||0,bk=g.bank||0,cw=soft(a,'cw',cr&&!hud?1:0,dt,8);twist(b[1],ln*.5+.26*cw+(c.c&&w<.9?br*.006:0),0,-bk*.25);twist(b[2],ln*.32+.16*cw+(c.c&&w<.9?br*.012:0),0,-bk*.2);twist(b[3],-ln*.4-.20*cw,0,-bk*.1);twist(b[4],-ln*.35-.24*cw,0,bk*.2);
  const wa=soft(a,'air',air?1:0,dt,air?14:9);if(wa>.01){blend(b[6],-.42,0,.62,wa);blend(b[9],-.30,0,-.70,wa);blend(b[7],-.62,0,0,wa);blend(b[10],-.70,0,0,wa)}
  if(o.lean){twist(b[1],o.lean*.5,0,0);twist(b[2],o.lean*.3,0,0)}
  {const q=soft(a,'bd',o.touch&&o.touch.low||0,dt,11);if(q>.004){twist(b[1],q*1.05,0,0);twist(b[2],q*.75,0,0);twist(b[4],-q*.5,0,0)}}
  if(o.twist){twist(b[1],0,o.twist*.45,0);twist(b[2],0,o.twist*.55,0)}
  if(o.act&&!o.touch){const k=Math.sin(ease(o.act)*Math.PI);twist(b[1],.07*k,0,0);twist(b[2],.06*k,.14*k,0);blend(b[9],-1.28,0,-.06,k);blend(b[10],-.30,0,0,k)}
  // light in the hand: chest, head and arm keep to the view, the legs may go another way
  const wl=soft(a,'aim',o.aim!=null?1:0,dt,8);if(o.aim!=null)a.aimA=o.aim;if(wl>.01){const q=a.aimA||0;twist(b[2],-q*.10*wl,0,0);twist(b[3],-q*.22*wl,0,0);twist(b[4],-q*.42*wl,0,0);blend(b[9],AIM[0]-q*.40,AIM[1],AIM[2],wl*.94);blend(b[10],AIM[3]-q*.45,AIM[4],AIM[5],wl*.94);blend(b[11],AIM[6]-q*.12,AIM[7],AIM[8],wl)}if(a.hand)a.hand(wl);
  if(o.throwT!=null){const k=o.throwT,u=ease(k/.38),r=ease((k-.40)/.16),z=ease((k-.62)/.38),v=ss(k,0,.12)*(1-ss(k,.84,1));twist(b[1],lerp(-.05*u,.12,r)*(1-z),lerp(-.22*u,.20,r)*(1-z),0);twist(b[2],lerp(-.10*u,.16,r)*(1-z),lerp(-.52*u,.46,r)*(1-z),0);blend(b[9],lerp(lerp(-2.45*u,-1.15,r),-.1,z),0,lerp(-.42*u,.10,r)*(1-z),v);blend(b[10],lerp(lerp(-1.55*u,-.12,r),-.25,z),0,0,v);blend(b[11],lerp(-.5*u,.35,r)*(1-z),0,0,v);blend(b[6],lerp(-.95*u,.25,r)*(1-z),0,.15,v)}
  const lk=soft(a,'look',o.look||0,dt,9);if(Math.abs(lk)>.002){twist(b[3],0,lk*.38,0);twist(b[4],0,lk*.62,0)}
  if(o.ges)gesture(a,dt,o.ges[0],o.ges[1],o.ges[2]);else if(a.gs&&a.gs.w>0)gesture(a,dt,null,0,a.gs.o);const sk2=startle(a,dt);
  const O=m.out,X=m.px;PQ.set(O[0],O[1],O[2],O[3]);g.step(dt,run?'run':sn?'sneak':cr?'crouch':'walk',{ground:o.ground,air,pel:{q:PQ,x:X[0],y:X[1],z:X[2]},leg:K.leg,sink:soft(a,'sk',cr?hud?(a.hs??0):.17:0,dt,8)+sk2+soft(a,'tk',o.touch&&o.touch.low||0,dt,9),speed:o.tread?speed:0,still:o.still,fall:o.fall});
  {const kn=soft(a,'kn',nm==='pant'?1:0,dt,6);if(kn>.02){const R=a.root.rotation.y,k=a.root.scale.x;b[0].updateMatrixWorld(true);for(const[s,i,m]of[['L',13,1],['R',16,-1]]){b[i].getWorldPosition(TP2);TP2.x+=Math.sin(R)*.055*k+Math.cos(R)*m*.012;TP2.z+=Math.cos(R)*.055*k-Math.sin(R)*m*.012;TP2.y+=.095*k;reach(a,s,TP2,kn,TP.set(Math.cos(R)*m,-.1,-Math.sin(R)*m));grip(a,s,TD.set(Math.sin(R)*.55,-.8,Math.cos(R)*.55),TU.set(-Math.cos(R)*m,.1,Math.sin(R)*m),kn*.9)}}}
  if(o.at||a.gz&&a.gz.w>0)gaze(a,dt,o.at||null,o.gz);if(o.touch)hold(a,o.touch);hang(a,dt);
}
/** a hand on a thing: p = where, w = share, s = which hand (B = both, q = the other place), f = where the fingers point, t = where the thumb goes */
export function hold(a,o){const R=a.root.rotation.y,fx=Math.sin(R),fz=Math.cos(R),lx=fz,lz=-fx;for(const s of o.s==='B'?['L','R']:[o.s||'R']){const p=s==='L'&&o.q||o.p,m=s==='L'?1:-1;reach(a,s,p,o.w,TP.set(lx*m*.55,-1,lz*m*.55));grip(a,s,o.f?TD.set(...o.f):TD.set(fx-lx*m*.2,o.up??-.15,fz-lz*m*.2),o.t?TU.set(...o.t):TU.set(-lx*m*.6,.8,-lz*m*.6),o.w*.85)}}
/** the arm that holds the light: upper arm, forearm, hand */
export const AIM=[-.80,0,-.74,-1.18,.14,.12,-.10,0,0];
export function stalkerAnim(a,dt,st,speed){a.t+=dt;const t=a.t,b=a.b,g=a.gait=a.gait||new Gait(a),m=a.mv=a.mv||new Mover(a),run=st==='chase'||st==='swing'&&speed>1.6,sp=g.sp||0,go=g.on||sp>.18,w=g.w,ph=Math.cos(g.ph*Math.PI*2+.45),nm=!go?(st==='post'?'calm':'ready'):run||sp>3.1?'run':'hulk',c=MO[nm];
  m.play(nm,run?9:6).step(dt,c.c?g.ph:null,.8,c.c?Math.max(.5,Math.min(nm==='run'?.85:1.25,.45+.6*sp/((c.v||1)*g.ls_)))*(.35+.65*w):st==='post'?.35:.8).pose();
  const rn=soft(a,'rn',run?1:0,dt,8),ln=(g.lean||0)+.04+.13*rn;twist(b[1],ln*.55,0,0);twist(b[2],ln*.45,0,0);
  const pk=soft(a,'pk',st==='peek'?1:0,dt,3.4),su=soft(a,'su',st==='spot'?1:0,dt,st==='spot'?19:9),lk=soft(a,'look',st==='search'?Math.sin(t*1.15)*.72+Math.sin(t*.47)*.25:st==='peek'?Math.sin(t*1.9)*.34:st==='patrol'?Math.sin(t*.6)*.28+Math.sin(t*.23)*.16:0,dt,5);twist(b[3],-ln*.5,lk*.4,0);twist(b[4],-ln*.5,lk*.6,Math.sin(t*.7)*.05);
  // bent down to look into something; or drawn up to his full height because he has seen her
  if(pk>.01){const dp=a.deep??.55;twist(b[1],(.06+.44*dp)*pk,0,Math.sin(t*.8)*.05*pk);twist(b[2],(.08+.46*dp)*pk,0,0);twist(b[3],-(.04+.14*dp)*pk,0,0);twist(b[4],-(.08+.32*dp)*pk,0,(.20+Math.sin(t*1.3)*.14)*pk)}
  if(su>.01){const q=Math.sin(t*47)*.022*su;twist(b[1],-.15*su,0,q);twist(b[2],-.17*su,0,-q);twist(b[3],.12*su,0,.10*su);twist(b[4],.18*su+q,0,.16*su)}
  {b[0].updateMatrixWorld(true);TD.set(0,0,1).transformDirection(b[4].matrixWorld);const p=Math.atan2(-TD.y,Math.hypot(TD.x,TD.z)),to=pk>.01?lerp(.14,.34,pk):su>.3?.02:.14;twist(b[4],(to-p)*.62,0,0);twist(b[3],(to-p)*.30,0,0)}
  // both hands stay with the saw; it shakes while it runs
  const j=Math.sin(t*(run?61:37))*(.003+.009*rn),sw=soft(a,'sw',st==='swing'?1:0,dt,16),A=[lerp(-.28-ph*.07*w,-1.15-ph*.07,rn)+j,.15*rn,-.16-.02*rn,lerp(-.95,-.85,rn)+j],E=[lerp(-.62-ph*.05*w,-1.25-ph*.07,rn)+j,-.2*rn,-.38-.04*rn,lerp(-.82,-.72,rn)];
  if(sw>.01){const k=(t*1.35)%1,u=ease(k/.42),r=ease((k-.42)/.2),z=ease((k-.66)/.34),q=(v,o)=>lerp(v,o,sw);A[0]=q(A[0],lerp(lerp(-1.0,-2.45,u),-.85,r)-.15*z);A[1]=q(A[1],.1);A[2]=q(A[2],-.2);A[3]=q(A[3],lerp(-.9,-.55,r));E[0]=q(E[0],lerp(lerp(-.9,-2.15,u),-.75,r)-.15*z);E[1]=q(E[1],-.1);E[2]=q(E[2],-.5);E[3]=q(E[3],-.85);twist(b[1],lerp(-.08*u,.16,r)*(1-z)*sw,0,0);twist(b[2],lerp(-.12*u,.22,r)*(1-z)*sw,lerp(.30*u,-.34,r)*(1-z)*sw,0)}
  if(su>.01){const q=(v,o)=>lerp(v,o,su),z=Math.sin(t*63)*.03;A[0]=q(A[0],-2.30+z);A[1]=q(A[1],.1);A[2]=q(A[2],-.30);A[3]=q(A[3],-.80+z);E[0]=q(E[0],-1.12+z);E[1]=q(E[1],0);E[2]=q(E[2],.34);E[3]=q(E[3],-.42-z)}
  // a wide blow that finds nothing: the saw flies past at the height of his chest and drags him round with it
  a.ovt=st==='over'?(a.ovt||0)+dt:0;const ov=soft(a,'ov',st==='over'?1:0,dt,st==='over'?22:7);
  if(ov>.01){const k=st==='over'?a.ovt:1.45,u=ease((k-.04)/.34),r=ease((k-.42)/.30),z=ease((k-.92)/.45),q=(v,o)=>lerp(v,o,ov);A[0]=q(A[0],lerp(lerp(-1.48,-1.36,u),-.62,r));A[1]=q(A[1],0);A[2]=q(A[2],lerp(lerp(-.72,.42,u),.10,r));A[3]=q(A[3],lerp(-.22,-.50,r));E[0]=q(E[0],lerp(lerp(-1.30,-1.42,u),-.55,r));E[1]=q(E[1],0);E[2]=q(E[2],lerp(lerp(-.62,.30,u),-.20,r));E[3]=q(E[3],lerp(-.95,-.45,u));
   const y=lerp(lerp(-.62,.74,u),.50,r)*(1-z)*ov,x=lerp(lerp(.02,.16,u),.52,r)*(1-z)*ov;twist(b[1],x*.55,y*.5,-.10*u*(1-z)*ov);twist(b[2],x*.5,y*.6,-.12*u*(1-z)*ov);twist(b[3],-x*.3,-y*.3,0);twist(b[4],-x*.25,-y*.4,.12*r*(1-z)*ov)}
  blend(b[9],A[0],A[1],A[2],.95);blend(b[10],A[3],0,0,.95);blend(b[11],.35,0,0,.95);blend(b[6],E[0],E[1],E[2],.95);blend(b[7],E[3],0,0,.95);blend(b[8],0,0,0,.95);
  const O=m.out,X=m.px;PQ.set(O[0],O[1],O[2],O[3]);g.step(dt,run?'charge':'heavy',{ground:a.floor||floorFn,pel:{q:PQ,x:X[0],y:X[1]*.55,z:X[2]},leg:c.leg,speed:a.tread?speed:0,pitch:run?.06:.02});hang(a,dt)}
/** ghosts that touch the ground: way of walking when they wander and when they come */
const LEG={g_mask:['walk','walk'],g_cook:['walk','drag'],g_curtain:['walk','walk'],g_runner:['run','run'],g_tag:['walk','run'],g_face:['walk','drag'],g_pool:['walk','drag'],g_blink:['walk','drag'],g_lift:['walk','walk']};
const jaw=(a,v,dt,k=14)=>{a.jw=(a.jw||0)+(v-(a.jw||0))*(1-Math.exp(-k*dt));if(a.morphs){const q=Math.min(1.15,a.jw*1.15);for(const m of a.morphs)m.morphTargetInfluences[0]=q;a.b[5].rotation.set(a.jw*.30,0,0)}else a.b[5].rotation.set(a.jw,0,0)};
const stand=(a,dt,kind,st)=>{const k=LEG[kind];if(!k)return;const p=a.cur[0];walkOn(a,dt,k[st==='attack'?1:0],{pitch:p,ground:floorFn,hz:-Math.max(0,p-.12)*.32,calm:kind==='g_lift'||kind==='g_blink'?0:1})};
/** how they come once they are awake: motion of real people, only faster, on all fours, or played backwards. v = speed over the floor */
const rt=(a,n,v,lo,hi)=>Math.max(lo,Math.min(hi,v/((MO[n].v||.5)*(a.mv&&a.mv.k1||1))));
const HUNT={
 // down on hands and knees, the face always up
 g_pool(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'crawl',{rate:rt(a,'crawl',v,.6,5.0),amp:1.32,k:7});twist(b[3],-.34,0,.10);twist(b[4],-.44+Math.sin(t*31)*.03,Math.sin(t*2.1)*.16,.34+Math.sin(t*3.3)*.12);jaw(a,.55,dt)},
 g_lib(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'crawl',{rate:rt(a,'crawl',v,.6,5.0),amp:1.32,k:7});twist(b[3],-.40,0,0);twist(b[4],-.62,Math.sin(t*2.3)*.22,Math.sin(t*1.7)*.30);jaw(a,.62,dt)},
 g_cook(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'lurch',{rate:rt(a,'lurch',v,.7,3.0),k:7});const s=Math.sin(t*5.1)*.10;blend(b[6],-1.52+s,0,-.10,.9);blend(b[9],-1.46-s,0,.10,.9);blend(b[7],-.12,0,-.08,.9);blend(b[10],-.14,0,.08,.9);blend(b[8],.45,0,0,.9);blend(b[11],.45,0,0,.9);twist(b[4],-.2,0,.22+Math.sin(t*27)*.04);jaw(a,.5,dt)},
 // a puppet on strings
 g_curtain(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'flail',{rate:rt(a,'flail',v,.7,1.5),k:9});twist(b[4],0,0,.45+Math.sin(t*19)*.10);jaw(a,.60,dt)},
 g_runner(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'flail',{rate:rt(a,'flail',v,.8,1.9),k:9});twist(b[3],0,0,.30);twist(b[4],0,0,.38+Math.sin(t*23)*.10)},
 // she holds the face out in front of her
 g_face(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'drag',{rate:rt(a,'drag',v,.8,3.2),k:7});twist(b[3],.30,0,0);twist(b[4],.38,0,.2+Math.sin(t*21)*.05);blend(b[6],-1.30,0,.06,1);blend(b[7],-.62,0,-.34,1);blend(b[9],-1.24,0,-.06,1);blend(b[10],-.64,0,.34,1)},
 g_mask(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'wrong',{rate:rt(a,'wrong',v,.8,3.6),k:8});const s=Math.sin(t*6)*.12;blend(b[6],-1.28+s,0,-.12,.92);blend(b[9],-1.36-s,0,.12,.92);blend(b[7],-.34,0,0,.9);blend(b[10],-.30,0,0,.9);twist(b[3],0,0,.24);twist(b[4],.04,0,.30+Math.sin(t*25)*.07);jaw(a,.75,dt)},
 g_blink(a,dt,v){const t=a.t,b=a.b;whole(a,dt,'flail',{rate:rt(a,'flail',v,.8,1.8),k:12});twist(b[3],0,0,.34);twist(b[4],0,0,.40+Math.sin(t*27)*.12)},
 // only ever seen in a new pose
 g_plaster(a,dt,v){a.pt=(a.pt||0)-dt;if(a.pt<=0||a.free!==1){a.pt=.10+Math.random()*.22;a.pf=Math.random()*39;a.pn=Math.random()<.6?'flail':'lurch'}const m=whole(a,dt,a.pn,{rate:0,k:60});m.t=a.pf%MO[a.pn].f}};
/** right in front of the eyes: both hands past the face of the one who looks, the mouth far open. k = 0..1 how far it has come */
const FEEL={idle:{sm:-.25},aware:{op:.40,wi:1,br:.5,sm:-.4},bow:{sm:-.2},turn:{},attack:{op:1.25,wi:1,br:.9,ti:-.5,sm:-.2},grab:{op:1.65,wi:1,br:1,ti:-.7,sm:-.1},pain:{op:1.75,wi:.85,br:1,ti:1,sm:-.7,tr:1}};
const feel=(a,st,dt)=>{const f=a.face;if(!f||!f.mood)return;if(a.fe!==st){a.fe=st;f.mood(FEEL[st]||{});f.k=st==='grab'||st==='pain'?30:9}f.update(dt);f.nb=9};
export function grabAnim(a,dt,kind,k){a.t+=dt;feel(a,'grab',dt);const t=a.t,b=a.b;if(a.anim){a.anim(dt,'attack');return}if(kind==='g_lock'){jaw(a,.95,dt,30);return}
 whole(a,dt,'lurch',{rate:.15,k:40});const s=Math.sin(t*47)*.05,q=Math.min(1,k*1.4);if(kind==='g_face'){blend(b[6],-1.30,0,.06,1);blend(b[7],-.62,0,-.34,1);blend(b[9],-1.24,0,-.06,1);blend(b[10],-.64,0,.34,1)}
 else{blend(b[6],-1.10-.55*q+s,0,.30-.12*q,1);blend(b[7],-.55+.25*q,0,-.18,1);blend(b[8],-.55+s,0,0,1);blend(b[9],-1.18-.50*q-s,0,-.26+.10*q,1);blend(b[10],-.50+.22*q,0,.18,1);blend(b[11],-.60-s,0,0,1)}
 jaw(a,kind==='g_plaster'?.10:.95,dt,26);hang(a,dt)}
/** held back in pain: the hands still reach for her (u = 0), then everything bends backwards and they go up to the head (u = 1) */
const STAND={g_crow:1,g_doll:1,g_surg:1,g_dark:1,g_last:1};
export function painAnim(a,dt,kind,u){a.t+=dt;feel(a,'pain',dt);const t=a.t,b=a.b,S=Math.sin;if(a.anim){a.anim(dt,'attack');return}if(kind==='g_lock'){a.clear();a.set('neck',0,0,S(t*7)*.22);a.set('head',-.10-.40*u+S(t*31)*.08,S(t*12)*(.12+.40*u),S(t*9)*.34+S(t*47)*.06);a.set('jaw',.75);a.apply(dt,26);return}
 if(STAND[kind]&&HUNT[kind])HUNT[kind](a,dt,1.4);else if(u<.35)whole(a,dt,'lurch',{rate:.30,k:26});else whole(a,dt,'flail',{rate:.9+.6*u,k:11});const m=(x,y)=>x+(y-x)*u,s=S(t*43)*.06,z=S(t*37+1)*.06,p=.5+.5*S(t*10);
 if(kind==='g_face'){blend(b[6],-1.30+s,0,.06,1);blend(b[7],-.62,0,-.34,1);blend(b[9],-1.24-s,0,-.06,1);blend(b[10],-.64,0,.34,1)}
 else{blend(b[6],m(-1.36+s-.14*p,-2.12+s),0,m(.10,-.12),1);blend(b[7],m(-.34-.22*(1-p),-1.92+z),0,m(-.05,.34),1);blend(b[8],m(.42,-.20)+z,0,0,1);blend(b[9],m(-1.30+z-.16*(1-p),-1.74+z),0,m(-.12,-.02),1);blend(b[10],m(-.32-.22*p,-.42+.3*S(t*7)),0,m(.05,0),1);blend(b[11],m(.46,.62)+s,0,0,1)}
 if(a.neck)a.neck(1.18);twist(b[1],-.10-.22*u,S(t*8)*.16*u,S(t*6.1)*.12*u);twist(b[2],-.08-.24*u,S(t*9.3)*.20*u,S(t*7.7)*.14*u);twist(b[3],-.10*u,0,S(t*13)*.14);twist(b[4],-.05-.50*u+S(t*31)*.07,S(t*11.3)*(.10+.36*u),(.16+.12*u)*S(t*8.9)+S(t*47)*.05);
 jaw(a,kind==='g_plaster'?.10:1,dt,26);hang(a,dt)}
/** ghosts: st idle|aware|attack */
/** the ghosts of the later chapters bring their own way of standing and coming (more.js) */
export const POSES={},KIT={whole:(...q)=>whole(...q),twist:(...q)=>twist(...q),blend:(...q)=>blend(...q),rt,jaw,HUNT,LEG};
export function ghostAnim(a,dt,kind,st,v=0){if(a.anim)return a.anim(dt,st);feel(a,kind==='g_lift'&&a.turned>.5?'attack':st,dt);if(st==='attack'&&HUNT[kind]&&!a.film){a.t+=dt;HUNT[kind](a,dt,v);hang(a,dt);return}if(a.free===1){a.free=0;if(a.mv)a.mv.has=0;a.vel&&a.vel.fill(0);if(a.gait)a.gait.new=1}a.t+=dt*(st==='attack'?2.2:1);const t=a.t,tw=Math.sin(t*23)*Math.max(0,Math.sin(t*1.9)-.75)*.9,W=a.gait,gc=W?Math.cos(W.ph*Math.PI*2+.4)*W.w:0,ty=W?-(W.yaw||0):0;a.clear();
  if(POSES[kind]){if(POSES[kind](a,dt,st,t,tw,gc,ty)===1)return}
  else if(kind==='g_pool'){a.set('hips',.05);a.set('spine',.2);a.set('chest',.18,Math.sin(t*.8)*.05);a.set('neck',.1,0,.35+tw*.4);a.set('head',st==='idle'?.12:-.35,0,.32+tw);a.set('armL',st==='attack'?-1.5:.08,0,.05);a.set('armR',st==='attack'?-1.35:.02,0,-.05);a.set('foreL',-.12);a.set('foreR',-.1);a.set('thighL',.0,0,-.03);a.set('thighR',-.12,0,.05);a.set('shinR',.22)}
  else if(kind==='g_plaster'){const f=Math.floor(t*(st==='attack'?5:.7)),r=i=>((Math.sin(f*12.9+i*78.2)*43758.5)%1);a.set('spine',r(1)*.15,r(2)*.25);a.set('chest',r(3)*.1,r(4)*.3);a.set('neck',0,r(5)*.4,r(6)*.3);a.set('head',r(7)*.25,r(8)*.5,r(9)*.45);a.set('armL',-1.1+r(10)*.8,0,.25);a.set('foreL',-1.0+r(11)*.6);a.set('armR',-1.0+r(12)*.9,0,-.25);a.set('foreR',-1.2+r(13)*.6);if(st==='attack'){a.set('armL',-1.6,0,-.1);a.set('armR',-1.6,0,.1);a.set('foreL',-.2);a.set('foreR',-.2)}a.apply(dt,40);return}
  else if(kind==='g_face'){const br=Math.sin(t*1.1);a.set('hips',.03);a.set('spine',.12+br*.015,Math.sin(t*.5)*.06);a.set('chest',.10,Math.sin(t*.6)*.05);a.set('neck',.28,0,tw*.3);a.set('head',.42,Math.sin(t*.4)*.12,.16+tw*.6);const q=st==='attack'?.45:0;a.set('armL',-.50-q*1.0,0,-.02+q*.1);a.set('foreL',-1.10+q*.7,0,-.52+q*.4);a.set('armR',-.42-q*1.0,0,.02-q*.1);a.set('foreR',-1.12+q*.7,0,.52-q*.4);a.set('handL',-.2);a.set('handR',-.2)}
  else if(kind==='g_mask'){const w=st==='attack',s=gc;a.set('hips',.02);a.set('spine',w?.14:.03,ty*.5);a.set('chest',.03+Math.sin(t*1.2)*.012,ty*.5+s*.05);a.set('neck',0,0,w?.22:.05);a.set('head',w?.06:-.03,Math.sin(t*.5)*.08,(w?.24:.10)+tw);a.set('armL',w?-1.15+s*.12:.03,0,w?-.1:.10);a.set('foreL',w?-.42:-.16);a.set('armR',w?-1.25-s*.12:.03,0,w?.1:-.10);a.set('foreR',w?-.38:-.16)}
  else if(kind==='g_leg'){const w=st==='attack',f=w?1:.42;a.ph+=dt*(w?7.4:2.6);const u=(a.ph/Math.PI)%1,up=st==='idle'?0:Math.sin(u*Math.PI),land=1-Math.min(1,u*5);a.thy=(up*.24-land*.10)*(st==='idle'?0:f+.3);a.set('hips',.16,0,.05);a.set('spine',.22+land*.12);a.set('chest',.14,Math.sin(a.ph)*.08);a.set('neck',-.1,0,tw*.4);a.set('head',-.28,Math.sin(t*.8)*.14,.18+tw);a.set('thighL',st==='idle'?-.03:-.10-land*.35+up*.1,0,-.07);a.set('shinL',st==='idle'?.05:.15+land*.55);a.set('footL',st==='idle'?0:-.05-land*.2+up*.35);a.set('thighR',-.35-up*.25,0,.06);a.set('armL',w?-1.35-up*.25:-.55,0,w?-.05:.22);a.set('foreL',-.45);a.set('armR',w?-1.15-up*.3:-.35,0,w?.05:-.28);a.set('foreR',-.55);a.apply(dt,22);return}
  else if(kind==='g_lock'){a.set('neck',0,0,Math.sin(t*.9)*.12+tw);a.set('head',st==='attack'?-.25+Math.sin(t*9)*.05:-.02,Math.sin(t*.7)*(st==='idle'?.35:.1),Math.sin(t*.55)*.22+tw);a.set('jaw',st==='attack'?.42:.03)}
  // the cook: arms that reach the floor, or half the room
  else if(kind==='g_cook'){const w=st==='attack',q=st==='aware';const s=gc;a.set('hips',.06);a.set('spine',w?.34:.24,ty*.5,Math.sin(t*.5)*.05);a.set('chest',.22,ty*.5+Math.sin(t*.7)*.08);a.set('neck',-.10,0,tw*.4);a.set('head',-.28,Math.sin(t*.9)*.18,.10+tw);if(w||q){const u=q?Math.min(1,(a.up=(a.up||0)+dt*.7)):1;a.set('armL',-1.50*u+s*.10,0,-.16);a.set('foreL',-.10,0,-.10);a.set('armR',-1.42*u-s*.10,0,.16);a.set('foreR',-.14,0,.10);a.set('handL',.5*u);a.set('handR',.5*u)}else{a.up=0;a.set('armL',-.10+Math.sin(t*.8)*.05,0,.09);a.set('foreL',-.05);a.set('armR',-.06-Math.sin(t*.7)*.05,0,-.09);a.set('foreR',-.05)}}
  // the performer: one hand on the heart, a deep bow, and slowly up again
  else if(kind==='g_curtain'){const w=st==='attack',c=(t%5.2)/5.2,b=st==='bow'?1:st==='idle'?Math.max(0,Math.sin(Math.min(1,c*1.35)*Math.PI)):0,e=b*b*(3-2*b);const s=gc;a.set('hips',e*.42);a.set('spine',e*.50+(w?.16:0));a.set('chest',e*.34+Math.sin(t*1.1)*.012);a.set('neck',e*.25,0,st==='aware'?.16:0);a.set('head',e*.30-(w?.12:0),0,(st==='aware'?.34:w?.26:.03)+tw);a.set('thighL',-e*.42);a.set('thighR',-e*.42);if(w){a.set('armL',-1.5+s*.1,0,-.14);a.set('foreL',-.18);a.set('armR',-1.5-s*.1,0,.14);a.set('foreR',-.18)}else{a.set('armR',-.62-e*.1,0,.10);a.set('foreR',-1.72,0,.62);a.set('armL',-.18,0,.62+e*.42);a.set('foreL',-.30)}}
  // the last runner: always in full stride, or bent with the hands on the knees
  else if(kind==='g_runner'){const w=st!=='idle'||a.runs,s=gc;if(w){a.set('hips',.10);a.set('spine',.14,ty*.5);a.set('chest',.06,ty*.5+s*.10);a.set('neck',-.1);a.set('head',-.16,0,.38+tw);a.set('armL',s*.82,.1,.08);a.set('foreL',-1.42+s*.25,-.15);a.set('armR',st==='attack'?-1.52:-s*.82,-.1,-.08);a.set('foreR',st==='attack'?-.12:-1.35)}else{const b=Math.sin(t*3.4)*.03;a.set('hips',.62+b);a.set('spine',.42+b);a.set('chest',.10);a.set('neck',-.2);a.set('head',.12,0,.2+tw);a.set('thighL',-.72);a.set('thighR',-.72);a.set('shinL',.28);a.set('shinR',.28);a.set('armL',-.95,0,.04);a.set('armR',-.95,0,-.04);a.set('foreL',-.1);a.set('foreR',-.1)}}
  // people who stand too close
  else if(kind==='g_lift'){const k=a.seed||0;a.set('spine',.03+Math.sin(t*.7+k)*.01);a.set('chest',.03);a.set('neck',.12,0,Math.sin(k*3)*.05);a.set('head',.20,0,Math.sin(k*5)*.07+tw*.5);if(a.turned>0){const u=a.turned;a.set('neck',.02,u*1.25*(a.side||1),.10*u);a.set('head',-.04,u*1.55*(a.side||1),.22*u+tw)}a.set('armL',.02,0,.03);a.set('armR',.02,0,-.03);a.set('foreL',-.05);a.set('foreR',-.05)}
  else if(kind==='g_blink'){const k=a.step||0,r=i=>((Math.sin(k*12.9+i*78.2)*43758.5)%1);a.set('hips',.02,r(1)*.1);a.set('spine',.10,r(2)*.14,r(3)*.10);a.set('chest',.08,r(4)*.12);a.set('neck',.18-k*.03,0,r(5)*.06*k);a.set('head',.48-k*.14,r(6)*.10,(k%2?-1:1)*k*.085+tw);a.set('armL',st==='attack'?-1.45:.04,0,st==='attack'?-.05:.05);a.set('foreL',-.08);a.set('armR',st==='attack'?-1.35:.0,0,st==='attack'?.05:-.05);a.set('foreR',-.10);a.set('thighL',0,0,-.05);a.set('thighR',-.04,0,.04);a.apply(dt,st==='attack'?14:60);return stand(a,dt,kind,st)}
  else if(kind==='g_tag'){const w=st==='attack',s=gc;a.set('hips',w?.1:.02);a.set('spine',w?.16:.14,ty*.5);a.set('chest',.06,w?ty*.5+s*.08:Math.sin(t*2)*.03);if(st==='turn'){a.set('spine',.05,.18);a.set('chest',.0,.2);a.set('armL',.05,0,.25);a.set('armR',.05,0,-.25);a.set('foreL',-.5);a.set('foreR',-.5)}else if(w){a.set('armL',-1.5+s*.2,0,-.05);a.set('armR',-1.5-s*.2,0,.05);a.set('foreL',-.3);a.set('foreR',-.3)}else{a.set('armL',-2.05,0,-.28);a.set('foreL',-1.75,0,-.35);a.set('armR',-2.05,0,.28);a.set('foreR',-1.75,0,.35)}}
  else{a.set('spine',Math.sin(t*.7)*.06,0,Math.sin(t*.5)*.08);a.set('neck',-.25,0,0);a.set('head',st==='idle'?-.3:-.55,Math.sin(t*.9)*.3,tw);a.set('jaw',st==='attack'?.55:.05);a.set('armL',st==='attack'?-2.2:-2.85+Math.sin(t)*.1,0,.2);a.set('armR',st==='attack'?-2.1:-2.75-Math.sin(t*.8)*.1,0,-.2);a.set('foreL',-.25);a.set('foreR',-.3);a.set('thighL',0,0,-.05);a.set('thighR',-.3);a.set('shinR',.6)}
  a.apply(dt,9);stand(a,dt,kind,st);if(!a.face&&kind!=='g_lock'&&kind!=='g_plaster')jaw(a,kind==='g_lift'?.95*Math.max(0,(a.turned||0)-.35)/.65:st==='attack'?.85:st==='aware'?.16:0,dt,st==='attack'?9:2.5);hang(a,dt)}
let rustT;const rustPic=()=>{if(rustT)return rustT;const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');let q=7;const r=()=>(q=(q*16807)%2147483647)/2147483647;g.fillStyle='#8d8f86';g.fillRect(0,0,256,256);const blot=(n,f,a,b,k)=>{for(let i=0;i<n;i++){const x=r()*256,y=r()*256,s=a+r()*b;g.globalAlpha=k*(.4+.6*r());g.fillStyle=f[i%f.length];g.beginPath();for(let w=0;w<9;w++){const u=w/9*6.283,d=s*(.55+.6*r());g.lineTo(x+Math.cos(u)*d,y+Math.sin(u)*d)}g.fill()}};
  blot(60,['#5a4a3a','#6b6d66','#3d3a34'],10,30,.35);blot(150,['#5b2f17','#7a421f','#43210f'],3,13,.75);blot(260,['#8a5a30','#2a1a10','#a8703c'],1,3,.8);blot(90,['#191713','#0f0e0c'],2,9,.55);g.globalAlpha=.55;g.strokeStyle='#c9c6ba';for(let i=0;i<46;i++){const x=r()*256,y=r()*256,a=r()*6.3,l=6+r()*30;g.lineWidth=.5+r();g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}
  rustT=new T.CanvasTexture(c);rustT.colorSpace=T.SRGBColorSpace;rustT.wrapS=rustT.wrapT=T.RepeatWrapping;rustT.repeat.set(3.1,3.1);return rustT};
export function chainsaw(){const g=new T.Group(),M=(c,r=.5,m=.1)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,map:rustPic()}),teal=M(0x4d5a48,.72,.25),cream=M(0x8d8068,.8),dk=new T.MeshStandardMaterial({color:0x121110,roughness:.75,metalness:.2}),st=M(0xb8aea0,.46,.62),rust=M(0x7a4a2c,.9,.3);
  const put=(ge,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(ge,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;g.add(o);return o};
  // side profile extruded across the machine: shape x = forward, y = up
  const slab=(pts,w,m,x,bv=.012)=>{const s=new T.Shape();s.moveTo(...pts[0]);for(let i=1;i<=pts.length;i++){const p=pts[i%pts.length],q=pts[(i+1)%pts.length],h=[(p[0]+q[0])/2,(p[1]+q[1])/2];s.quadraticCurveTo(p[0],p[1],h[0],h[1])}const e=new T.ExtrudeGeometry(s,{depth:w,bevelEnabled:true,bevelSize:bv,bevelThickness:bv,bevelSegments:3,curveSegments:5});e.translate(0,0,-w/2);e.rotateY(-Math.PI/2);return put(e,m,x)};
  const tube=(pts,r,m)=>put(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),28,r,9),m);
  slab([[-.11,-.075],[.10,-.085],[.185,-.05],[.18,.045],[.09,.115],[-.05,.11],[-.13,.05]],.115,teal,0);slab([[-.07,.07],[.10,.075],[.09,.135],[-.04,.13]],.085,dk,0);slab([[.02,-.055],[.20,-.055],[.205,.035],[.03,.05]],.022,cream,-.078,.006);
  put(new T.CylinderGeometry(.074,.080,.03,26),cream,.080,.005,.02,0,0,Math.PI/2);put(new T.CylinderGeometry(.024,.024,.036,14),dk,.082,.005,.02,0,0,Math.PI/2);for(let i=0;i<10;i++){const q=i/10*Math.PI*2;put(new T.BoxGeometry(.004,.030,.007),dk,.0965,.005+Math.cos(q)*.049,.02+Math.sin(q)*.049,-q)}
  put(new T.BoxGeometry(.07,.055,.03),rust,.035,-.045,.195);tube([[0,.075,-.09],[0,.082,-.19],[0,.03,-.255],[0,-.045,-.225],[0,-.066,-.10]],.0145,dk);tube([[.092,-.045,.075],[.108,.06,.07],[.085,.165,.065],[0,.185,.062],[-.085,.165,.065],[-.108,.06,.07],[-.092,-.045,.075]],.0115,dk);
  {const s=new T.Shape();s.moveTo(-.085,0);s.quadraticCurveTo(0,.03,.085,0);s.lineTo(.07,.07);s.quadraticCurveTo(0,.10,-.07,.07);s.closePath();put(new T.ExtrudeGeometry(s,{depth:.006,bevelEnabled:false}),dk,0,.125,.145,-.25)}
  const L=.90,H=.044,z0=.17,bar=new T.Shape();bar.moveTo(0,-.030);bar.quadraticCurveTo(L*.45,-H-.006,L-.03,-H+.004);bar.quadraticCurveTo(L+.012,-H*.6,L+.012,0);bar.quadraticCurveTo(L+.012,H*.6,L-.03,H-.004);bar.quadraticCurveTo(L*.45,H+.006,0,.030);const bg=new T.ExtrudeGeometry(bar,{depth:.007,bevelEnabled:false});bg.translate(0,0,-.0035);bg.rotateY(-Math.PI/2);put(bg,st,-.045,-.005,z0);put(new T.BoxGeometry(.0085,.006,L*.72),dk,-.045,-.005,z0+L*.45);
  const n=76,tg=new T.InstancedMesh(new T.BoxGeometry(.013,.011,.012),dk,n);tg.castShadow=true;g.add(tg);const m4=new T.Matrix4(),P=2*L+Math.PI*H;g.userData.spin=t=>{for(let i=0;i<n;i++){let u=((i/n+t)%1)*P,y,z;const tall=i%2?.0045:.0015;if(u<L){y=H+tall;z=z0+u}else if(u<L+Math.PI*H){const a=(u-L)/H;y=(H+tall)*Math.cos(a);z=z0+L-.022+(H+tall)*Math.sin(a)}else{y=-H-tall;z=z0+L-(u-L-Math.PI*H)}m4.makeTranslation(-.045,y-.005,z);tg.setMatrixAt(i,m4)}tg.instanceMatrix.needsUpdate=true};g.userData.spin(0);
  // a rag tied round the handle, drops of old oil along the bar
  const rg=M(0x4a4236,.95);for(let i=0;i<4;i++){const o=new T.Mesh(new T.TorusGeometry(.021+.002*(i%2),.008,6,12),rg);o.position.set(0,.185-.002*i,.050+i*.009);o.rotation.y=Math.PI/2*(i%2?.93:1.04);g.add(o)}for(const[x,z,l]of[[.016,.05,.12],[-.012,.075,.085]]){const o=new T.Mesh(new T.PlaneGeometry(.022,l).translate(0,-l/2,0),rg);rg.side=T.DoubleSide;o.position.set(x,.17,z);o.rotation.set(.1,1.1*x*40,.12);g.add(o)}return g}
export function attachSaw(a){const s=chainsaw();s.position.set(.0,-.10,.20);s.rotation.set(1.15,0,0);a.b[B.handR].add(s);a.saw=s;return s}
/** round work lamp on the stalker's chest; its light is what he can see */
export function attachLamp(a){const g=new T.Group(),p=a.def.meta.pts.lamp,b=a.def.meta.bones[B.chest];const dk=new T.MeshStandardMaterial({color:0x2a2620,roughness:.6,metalness:.4}),gl=new T.MeshBasicMaterial({color:0xffe2ae});
  const c=new T.Mesh(new T.CylinderGeometry(.05,.042,.055,20).rotateX(Math.PI/2),dk),r=new T.Mesh(new T.TorusGeometry(.047,.007,8,22),dk),l=new T.Mesh(new T.CircleGeometry(.043,20),gl);r.position.z=.028;l.position.z=.0285;g.add(c,r,l);g.position.set(p[0]-b[0],p[1]-b[1],p[2]-b[2]+.02);g.rotation.x=.12;a.b[B.chest].add(g);a.lamp=l;return g}
const std=(c,r=.5,m=.2)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});
/** guard's long torch, held in the right hand */
export function attachTorch(a){const g=new T.Group(),k=std(0x1b1d20,.45,.6),s=std(0x9aa0a6,.3,.9);const add=(r1,r2,h,z,m)=>{const o=new T.Mesh(new T.CylinderGeometry(r1,r2,h,18).rotateX(Math.PI/2),m);o.position.z=z;g.add(o)};add(.019,.019,.22,0,k);add(.034,.021,.06,.14,k);add(.036,.036,.012,.174,s);const l=new T.Mesh(new T.CircleGeometry(.031,20),new T.MeshBasicMaterial({color:0xeaf4ff}));l.position.z=.181;g.add(l);g.position.set(0,-.085,.03);g.rotation.x=1.15;a.b[B.handR].add(g);a.torch=g;return g}
/** the found phone. In the hand it stands upright: the screen looks at the one who holds it, the light on the back shines ahead */
let scrT;const screenPic=()=>{if(scrT)return scrT;const c=document.createElement('canvas');c.width=128;c.height=256;const g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,256);q.addColorStop(0,'#cfeaf5');q.addColorStop(1,'#7fb4cc');g.fillStyle=q;g.fillRect(0,0,128,256);g.fillStyle='#17333f';g.beginPath();g.moveTo(40,78);g.lineTo(88,78);g.lineTo(80,112);g.lineTo(80,186);g.lineTo(48,186);g.lineTo(48,112);g.closePath();g.fill();g.fillStyle='#fff7cf';g.beginPath();g.moveTo(40,70);g.lineTo(88,70);g.lineTo(108,30);g.lineTo(20,30);g.closePath();g.fill();g.fillStyle='#fff';g.beginPath();g.arc(64,140,7,0,7);g.fill();scrT=new T.CanvasTexture(c);scrT.colorSpace=T.SRGBColorSpace;return scrT};
let glowT;export const glowPic=()=>{if(glowT)return glowT;const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.16,'rgba(236,244,255,.62)');q.addColorStop(.45,'rgba(200,222,255,.16)');q.addColorStop(1,'rgba(180,205,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64);glowT=new T.CanvasTexture(c);return glowT};
export function attachPhone(a){const g=new T.Group(),W=.084,H=.172,b=new T.Mesh(new T.BoxGeometry(W,H,.010),std(0x0c0e10,.35,.5)),s=new T.Mesh(new T.PlaneGeometry(W-.007,H-.010),new T.MeshBasicMaterial({map:screenPic()}));s.position.z=-.0054;s.rotation.y=Math.PI;const f=new T.Mesh(new T.CircleGeometry(.009,14),new T.MeshBasicMaterial({color:0xffffff}));f.position.set(.022,.064,.0056);
  const rim=new T.Mesh(new T.BoxGeometry(W+.004,H+.004,.0072),new T.MeshBasicMaterial({color:0x8fb9cb}));const halo=new T.Sprite(new T.SpriteMaterial({map:glowPic(),blending:T.AdditiveBlending,transparent:true,depthWrite:false,fog:false}));halo.scale.set(.42,.42,1);halo.position.set(.022,.064,.03);
  g.add(b,s,f,rim,halo);g.position.set(.020,-.098,.026);g.rotation.set(Math.PI/2,0,0);a.b[B.handR].add(g);a.phone=g;g.led=f;g.halo=halo;return g}
