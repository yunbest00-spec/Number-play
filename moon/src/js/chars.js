// Characters: decode mesh data, build skinned meshes, procedural animation
import{V}from'./ver.js';import * as T from 'three';
export const B={hips:0,spine:1,chest:2,neck:3,head:4,jaw:5,armL:6,foreL:7,handL:8,armR:9,foreR:10,handR:11,thighL:12,shinL:13,footL:14,thighR:15,shinR:16,footR:17,clavL:18,clavR:19};
import{Gait}from'./gait.js';
const PAR=[-1,0,1,2,3,4,18,6,7,19,9,10,0,12,13,0,15,16,2,2];
const cache={};let hairTex,longTex;
const texLoader=new T.TextureLoader();
export const loadTex=(u,srgb=true)=>new Promise((ok,no)=>texLoader.load(V(u),t=>{if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;ok(t)},undefined,()=>no(new Error(u))));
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
    g.setAttribute('skinIndex',new T.BufferAttribute(si,4));g.setAttribute('skinWeight',new T.BufferAttribute(sw,4,true));g.setAttribute('color',new T.BufferAttribute(C,3));g.setIndex(new T.BufferAttribute(ix,1));
    return {tag:m.tag,g};
  });
}
export async function loadChar(name){
  if(cache[name])return cache[name];
  const [{meta,data},map]=await Promise.all([mod(`./ch/${name}.js`),loadTex(`./img/c_${name}.jpg`)]);
  hairTex=hairTex||await loadTex('./img/hair.png');
  map.flipY=false;map.needsUpdate=true;hairTex.flipY=false;hairTex.needsUpdate=true;
  const geos=decode(meta,data);if(meta.meshes.some(m=>m.tag==='hairL')&&!longTex){longTex=await loadTex('./img/hr_long.webp');longTex.flipY=false;longTex.needsUpdate=true}
  const body=new T.MeshStandardMaterial({map,vertexColors:true,roughness:.78,metalness:0});
  return cache[name]={meta,geos,map,mats:{
    body,face:body,hairL:new T.MeshStandardMaterial({map:longTex||null,vertexColors:true,roughness:.6,alphaTest:.4,alphaToCoverage:true,side:T.DoubleSide}),mask:new T.MeshStandardMaterial({map,vertexColors:true,roughness:.9,side:T.DoubleSide}),
    hair:new T.MeshLambertMaterial({map:hairTex,vertexColors:true,alphaTest:.45,alphaToCoverage:true,side:T.DoubleSide})}};
}
export class Actor{
  constructor(def){
    this.def=def;this.root=new T.Group();const H=def.meta.bones;this.h=def.meta.h;
    this.b=H.map(()=>new T.Bone());H.forEach((p,i)=>{const q=PAR[i];if(q<0){this.b[i].position.set(...p);this.root.add(this.b[i])}else{this.b[i].position.set(p[0]-H[q][0],p[1]-H[q][1],p[2]-H[q][2]);this.b[q].add(this.b[i])}});
    this.hipY=H[0][1];this.hipZ=H[0][2];this.legLen=H[0][1]-H[14][1];
    this.root.updateMatrixWorld(true);const sk=new T.Skeleton(this.b);this.meshes=[];this.mats={};
    for(const{tag,g}of def.geos){const mt=this.mats[tag]=def.own?def.mats[tag]:def.mats[tag].clone();const m=new T.SkinnedMesh(g,mt);m.bind(sk,new T.Matrix4());m.frustumCulled=false;m.castShadow=true;m.receiveShadow=tag==='body';this.root.add(m);this.meshes.push(m);(this.part=this.part||{})[tag]=m}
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
/** human locomotion. st: idle|sneak|walk|run|crouch|jump|sit|fear. The root has to be in its place before this is called.
 *  o.ground = height of the floor, o.speed is only needed to walk on the spot */
export function human(a,dt,st,speed,o={}){
  a.t+=dt;if(a.face)a.face.update(dt);const t=a.t,br=Math.sin(t*1.7);a.clear();
  if(st==='sit'){const le=o.lean||0;a.thy=o.y??-.38;a.set('thighL',-1.5,0,.08);a.set('thighR',-1.5,0,-.08);a.set('shinL',1.5);a.set('shinR',1.5);a.set('spine',.18+le*.55,Math.sin(t*.53)*.02,Math.sin(t*.37)*.015);a.set('chest',.12+br*.014+le*.45,Math.sin(t*.41+1)*.03);a.set('head',.1,Math.sin(t*.33)*.03,Math.sin(t*.47)*.02);a.set('armL',-.75,0,-.1);a.set('armR',-.75,0,.1);a.set('foreL',-.95);a.set('foreR',-.95);a.apply(dt,o.k||10);if(a.gait)a.gait.new=1;return}
  const g=a.gait=a.gait||new Gait(a),run=st==='run',sn=st==='sneak',cr=st==='crouch',air=st==='jump',w=g.w*(air?0:1),sp=g.sp||0,b=g.ph*Math.PI*2+.40,c=Math.cos(b),yaw=g.yaw||0,list=g.list||0,ln=g.lean||0,bk=g.bank||0;
  // the trunk turns against the pelvis, so that the shoulders stay calm and the head looks ahead
  const net=(run?.10:.055)*c*w,twist=-yaw+net,ry=ln+(run?.17:sn?.20:cr?.62:.025+.018*Math.min(2,sp)*w);
  a.set('spine',ry*.52+br*.006,twist*.5,-list*.62-bk*.2);a.set('chest',ry*.34+br*.012,twist*.5,-list*.30-bk*.15);a.set('neck',-ry*.42,-net*.45,-bk*.1);
  // standing: the look wanders now and then
  a.lt=(a.lt??1)-dt;if(a.lt<0){a.lt=1.6+Math.random()*3.6;a.lx=Math.random()<.45?0:(Math.random()-.5)*.52;a.ly=(Math.random()-.5)*.12}const fr=(o.look||o.aim!=null||o.act?.12:1)*(1-w);a.lk=(a.lk||0)+((a.lx||0)*fr-(a.lk||0))*(1-Math.exp(-3.2*dt));
  a.set('head',-ry*.44+(a.ly||0)*fr+(cr?-.10:0),-net*.55+a.lk,list*.25);
  if(run){const A=.62+.05*Math.min(4,sp);a.set('armL',c*A+.02,.10,.12+.05*c);a.set('foreL',-1.36+c*.26,-.18);a.set('armR',-c*A+.02,-.10,-.12+.05*c);a.set('foreR',-1.36-c*.26,.18);a.set('handL',-.15);a.set('handR',-.15)}
  else if(cr){a.set('armL',-.55+c*.10*w,0,.12);a.set('foreL',-.95);a.set('armR',-.55-c*.10*w,0,-.12);a.set('foreR',-.95)}
  else if(sn){a.set('armL',-.30+c*.12*w,0,.10);a.set('foreL',-.78-c*.06*w);a.set('armR',-.30-c*.12*w,0,-.10);a.set('foreR',-.78+c*.06*w);a.set('handL',-.25,0,.1);a.set('handR',-.25,0,-.1)}
  else if(air){a.set('armL',-.42,0,.62);a.set('armR',-.30,0,-.70);a.set('foreL',-.62);a.set('foreR',-.70)}
  else{const A=(.13+.125*Math.min(2.2,sp))*w,sw=Math.sin(t*.9)*.012*(1-w),q=(1-c)/2,r=(1+c)/2;a.set('armL',c*A-.05*w+.02+sw,.05*w,-.030+.035*w+br*.006+list*.3);a.set('foreL',-.19-.07*w-q*A*.62,-.10*w);a.set('armR',-c*A-.05*w+.02-sw,-.05*w,.030-.035*w-br*.006+list*.3);a.set('foreR',-.19-.07*w-r*A*.62,.10*w);a.set('handL',-.05-q*A*.3);a.set('handR',-.05-r*A*.3);
    if(st==='fear'){a.set('armL',-1.0,0,-.35);a.set('foreL',-1.7);a.set('armR',-1.0,0,.35);a.set('foreR',-1.7);a.set('spine',-.1);a.set('head',.0)}}
  if(o.lean){a.add('spine',o.lean*.5);a.add('chest',o.lean*.3)}
  if(o.act){const k=Math.sin(ease(o.act)*Math.PI);a.set('armR',-1.28*k,0,-.06*k);a.set('foreR',-.30-.25*(1-k));a.add('chest',.06*k,.14*k);a.add('spine',.07*k)}
  if(o.throwT!=null){const k=o.throwT,u=ease(k/.38),r=ease((k-.40)/.16),z=ease((k-.62)/.38);a.set('armR',lerp(lerp(-2.45*u,-1.15,r),-.1,z),0,lerp(-.42*u,.10,r)*(1-z));a.set('foreR',lerp(lerp(-1.55*u,-.12,r),-.25,z));a.set('handR',lerp(-.5*u,.35,r)*(1-z));a.set('armL',lerp(-.95*u,.25,r)*(1-z),0,.15);a.add('chest',lerp(-.10*u,.16,r)*(1-z),lerp(-.52*u,.46,r)*(1-z));a.add('spine',lerp(-.05*u,.12,r)*(1-z),lerp(-.22*u,.20,r)*(1-z))}
  // light in the hand: chest, head and arm keep to the view, the legs may go another way
  if(o.aim!=null){const c_=o.aim;a.set('armR',-.50-c_*.40-c*(run?.10:.035)*w,0,-.05);a.set('foreR',-1.06-c_*.60);a.set('handR',-.06);a.add('chest',-c_*.10);a.add('head',-c_*.42);a.add('neck',-c_*.22)}
  if(o.look){a.add('neck',0,o.look*.38);a.add('head',0,o.look*.62)}
  if(o.twist){a.add('spine',0,o.twist*.45);a.add('chest',0,o.twist*.55)}
  a.apply(dt,o.k||(o.throwT!=null?20:run?17:air?13:12.5));g.step(dt,run?'run':sn?'sneak':cr?'crouch':'walk',{ground:o.ground,air,pitch:run?.10:cr?.10:sn?.05:.01,lean:0,speed:o.tread?speed:0,still:o.still,fall:o.fall});
}
export function stalkerAnim(a,dt,st,speed){a.t+=dt;const t=a.t,g=a.gait=a.gait||new Gait(a);a.clear();const run=st==='chase'||st==='swing'&&speed>1.6,w=g.w,c=Math.cos(g.ph*Math.PI*2+.45),yaw=g.yaw||0,list=g.list||0,ln=g.lean||0,net=(run?.12:.07)*c*w,ry=ln+(run?.34:.17);
  a.set('spine',ry*.55,(-yaw+net)*.5,-list*.55);a.set('chest',ry*.45+Math.sin(t*1.1)*.02,(-yaw+net)*.5,-list*.25);
  const lk=st==='search'?Math.sin(t*1.35)*.62+Math.sin(t*.53)*.22:st==='patrol'?Math.sin(t*.6)*.22+Math.sin(t*.23)*.14:0;a.set('neck',-ry*.4,lk*.4-net*.4);a.set('head',-ry*.35,lk*.6-net*.4,Math.sin(t*.7)*.06+list*.5);
  const j=run?Math.sin(t*61)*.010:Math.sin(t*37)*.003;
  if(st==='swing'){const k=(t*1.35)%1,u=ease(k/.42),r=ease((k-.42)/.2),z=ease((k-.66)/.34);a.set('armR',lerp(lerp(-1.0,-2.45,u),-.85,r)-.15*z,.1,-.2);a.set('foreR',lerp(-.9,-.55,r));a.set('armL',lerp(lerp(-.9,-2.15,u),-.75,r)-.15*z,-.1,-.5);a.set('foreL',-.85);a.add('chest',lerp(-.12*u,.22,r)*(1-z),lerp(.30*u,-.34,r)*(1-z));a.add('spine',lerp(-.08*u,.16,r)*(1-z))}
  else if(run){a.set('armR',-1.15+j-c*.07,.15,-.18);a.set('foreR',-.85+j);a.set('armL',-1.25+j-c*.07,-.2,-.42);a.set('foreL',-.72)}
  else{a.set('armR',-.28-c*.07*w+j,0,-.16);a.set('foreR',-.95+j);a.set('armL',-.62-c*.05*w,0,-.38);a.set('foreL',-.82)}
  a.set('handR',.35);a.apply(dt,st==='swing'?15:10);g.step(dt,run?'charge':'heavy',{pitch:run?.12:.05,speed:a.tread?speed:0,ground:a.floor||floorFn,calm:st==='chase'?0:1})}
/** ghosts that touch the ground: way of walking when they wander and when they come */
const LEG={g_mask:['walk','walk'],g_cook:['walk','drag'],g_curtain:['walk','walk'],g_runner:['run','run'],g_tag:['walk','run'],g_face:['walk','drag'],g_pool:['walk','drag'],g_blink:['walk','drag'],g_lift:['walk','walk']};
const stand=(a,dt,kind,st)=>{const k=LEG[kind];if(!k)return;const p=a.cur[0];walkOn(a,dt,k[st==='attack'?1:0],{pitch:p,ground:floorFn,hz:-Math.max(0,p-.12)*.32,calm:kind==='g_lift'||kind==='g_blink'?0:1})};
/** ghosts: st idle|aware|attack */
export function ghostAnim(a,dt,kind,st){if(a.anim)return a.anim(dt,st);a.t+=dt*(st==='attack'?2.2:1);const t=a.t,tw=Math.sin(t*23)*Math.max(0,Math.sin(t*1.9)-.75)*.9,W=a.gait,gc=W?Math.cos(W.ph*Math.PI*2+.4)*W.w:0,ty=W?-(W.yaw||0):0;a.clear();
  if(kind==='g_pool'){a.set('hips',.05);a.set('spine',.2);a.set('chest',.18,Math.sin(t*.8)*.05);a.set('neck',.1,0,.35+tw*.4);a.set('head',st==='idle'?.12:-.35,0,.32+tw);a.set('armL',st==='attack'?-1.5:.08,0,.05);a.set('armR',st==='attack'?-1.35:.02,0,-.05);a.set('foreL',-.12);a.set('foreR',-.1);a.set('thighL',.0,0,-.03);a.set('thighR',-.12,0,.05);a.set('shinR',.22)}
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
  else if(kind==='g_blink'){const k=a.step||0,r=i=>((Math.sin(k*12.9+i*78.2)*43758.5)%1);a.set('hips',.02,r(1)*.1);a.set('spine',.10,r(2)*.14,r(3)*.10);a.set('chest',.08,r(4)*.12);a.set('neck',.16,0,r(5)*.30);a.set('head',.34-k*.12,r(6)*.12,.30+r(7)*.35+tw);a.set('armL',st==='attack'?-1.45:.04,0,st==='attack'?-.05:.05);a.set('foreL',-.08);a.set('armR',st==='attack'?-1.35:.0,0,st==='attack'?.05:-.05);a.set('foreR',-.10);a.set('thighL',0,0,-.05);a.set('thighR',-.04,0,.04);a.apply(dt,st==='attack'?14:60);return stand(a,dt,kind,st)}
  else if(kind==='g_tag'){const w=st==='attack',s=gc;a.set('hips',w?.1:.02);a.set('spine',w?.16:.14,ty*.5);a.set('chest',.06,w?ty*.5+s*.08:Math.sin(t*2)*.03);if(st==='turn'){a.set('spine',.05,.18);a.set('chest',.0,.2);a.set('armL',.05,0,.25);a.set('armR',.05,0,-.25);a.set('foreL',-.5);a.set('foreR',-.5)}else if(w){a.set('armL',-1.5+s*.2,0,-.05);a.set('armR',-1.5-s*.2,0,.05);a.set('foreL',-.3);a.set('foreR',-.3)}else{a.set('armL',-2.05,0,-.28);a.set('foreL',-1.75,0,-.35);a.set('armR',-2.05,0,.28);a.set('foreR',-1.75,0,.35)}}
  else{a.set('spine',Math.sin(t*.7)*.06,0,Math.sin(t*.5)*.08);a.set('neck',-.25,0,0);a.set('head',st==='idle'?-.3:-.55,Math.sin(t*.9)*.3,tw);a.set('jaw',st==='attack'?.55:.05);a.set('armL',st==='attack'?-2.2:-2.85+Math.sin(t)*.1,0,.2);a.set('armR',st==='attack'?-2.1:-2.75-Math.sin(t*.8)*.1,0,-.2);a.set('foreL',-.25);a.set('foreR',-.3);a.set('thighL',0,0,-.05);a.set('thighR',-.3);a.set('shinR',.6)}
  a.apply(dt,9);stand(a,dt,kind,st)}
export function chainsaw(){const g=new T.Group(),M=(c,r=.5,m=.1)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m}),teal=M(0x23584c,.48,.15),cream=M(0xb9a982,.6),dk=M(0x17191b,.62,.2),st=M(0x9ba0a3,.32,.9),rust=M(0x5a3622,.85,.3);
  const put=(ge,m,x=0,y=0,z=0,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(ge,m);o.position.set(x,y,z);o.rotation.set(rx,ry,rz);o.castShadow=true;g.add(o);return o};
  // side profile extruded across the machine: shape x = forward, y = up
  const slab=(pts,w,m,x,bv=.012)=>{const s=new T.Shape();s.moveTo(...pts[0]);for(let i=1;i<=pts.length;i++){const p=pts[i%pts.length],q=pts[(i+1)%pts.length],h=[(p[0]+q[0])/2,(p[1]+q[1])/2];s.quadraticCurveTo(p[0],p[1],h[0],h[1])}const e=new T.ExtrudeGeometry(s,{depth:w,bevelEnabled:true,bevelSize:bv,bevelThickness:bv,bevelSegments:3,curveSegments:5});e.translate(0,0,-w/2);e.rotateY(-Math.PI/2);return put(e,m,x)};
  const tube=(pts,r,m)=>put(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(...p))),28,r,9),m);
  slab([[-.11,-.075],[.10,-.085],[.185,-.05],[.18,.045],[.09,.115],[-.05,.11],[-.13,.05]],.115,teal,0);slab([[-.07,.07],[.10,.075],[.09,.135],[-.04,.13]],.085,dk,0);slab([[.02,-.055],[.20,-.055],[.205,.035],[.03,.05]],.022,cream,-.078,.006);
  put(new T.CylinderGeometry(.074,.080,.03,26),cream,.080,.005,.02,0,0,Math.PI/2);put(new T.CylinderGeometry(.024,.024,.036,14),dk,.082,.005,.02,0,0,Math.PI/2);for(let i=0;i<10;i++){const q=i/10*Math.PI*2;put(new T.BoxGeometry(.004,.030,.007),dk,.0965,.005+Math.cos(q)*.049,.02+Math.sin(q)*.049,-q)}
  put(new T.BoxGeometry(.07,.055,.03),rust,.035,-.045,.195);tube([[0,.075,-.09],[0,.082,-.19],[0,.03,-.255],[0,-.045,-.225],[0,-.066,-.10]],.0145,dk);tube([[.092,-.045,.075],[.108,.06,.07],[.085,.165,.065],[0,.185,.062],[-.085,.165,.065],[-.108,.06,.07],[-.092,-.045,.075]],.0115,dk);
  {const s=new T.Shape();s.moveTo(-.085,0);s.quadraticCurveTo(0,.03,.085,0);s.lineTo(.07,.07);s.quadraticCurveTo(0,.10,-.07,.07);s.closePath();put(new T.ExtrudeGeometry(s,{depth:.006,bevelEnabled:false}),dk,0,.125,.145,-.25)}
  const L=.66,H=.036,z0=.17,bar=new T.Shape();bar.moveTo(0,-.030);bar.quadraticCurveTo(L*.45,-H-.006,L-.03,-H+.004);bar.quadraticCurveTo(L+.012,-H*.6,L+.012,0);bar.quadraticCurveTo(L+.012,H*.6,L-.03,H-.004);bar.quadraticCurveTo(L*.45,H+.006,0,.030);const bg=new T.ExtrudeGeometry(bar,{depth:.007,bevelEnabled:false});bg.translate(0,0,-.0035);bg.rotateY(-Math.PI/2);put(bg,st,-.045,-.005,z0);put(new T.BoxGeometry(.0085,.006,L*.72),dk,-.045,-.005,z0+L*.45);
  const n=58,tg=new T.InstancedMesh(new T.BoxGeometry(.013,.011,.012),dk,n);tg.castShadow=true;g.add(tg);const m4=new T.Matrix4(),P=2*L+Math.PI*H;g.userData.spin=t=>{for(let i=0;i<n;i++){let u=((i/n+t)%1)*P,y,z;const tall=i%2?.0045:.0015;if(u<L){y=H+tall;z=z0+u}else if(u<L+Math.PI*H){const a=(u-L)/H;y=(H+tall)*Math.cos(a);z=z0+L-.022+(H+tall)*Math.sin(a)}else{y=-H-tall;z=z0+L-(u-L-Math.PI*H)}m4.makeTranslation(-.045,y-.005,z);tg.setMatrixAt(i,m4)}tg.instanceMatrix.needsUpdate=true};g.userData.spin(0);return g}
export function attachSaw(a){const s=chainsaw();s.position.set(.0,-.10,.20);s.rotation.set(1.15,0,0);a.b[B.handR].add(s);a.saw=s;return s}
/** round work lamp on the stalker's chest; its light is what he can see */
export function attachLamp(a){const g=new T.Group(),p=a.def.meta.pts.lamp,b=a.def.meta.bones[B.chest];const dk=new T.MeshStandardMaterial({color:0x2a2620,roughness:.6,metalness:.4}),gl=new T.MeshBasicMaterial({color:0xffe2ae});
  const c=new T.Mesh(new T.CylinderGeometry(.05,.042,.055,20).rotateX(Math.PI/2),dk),r=new T.Mesh(new T.TorusGeometry(.047,.007,8,22),dk),l=new T.Mesh(new T.CircleGeometry(.043,20),gl);r.position.z=.028;l.position.z=.0285;g.add(c,r,l);g.position.set(p[0]-b[0],p[1]-b[1],p[2]-b[2]+.02);g.rotation.x=.12;a.b[B.chest].add(g);a.lamp=l;return g}
const std=(c,r=.5,m=.2)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});
/** guard's long torch, held in the right hand */
export function attachTorch(a){const g=new T.Group(),k=std(0x1b1d20,.45,.6),s=std(0x9aa0a6,.3,.9);const add=(r1,r2,h,z,m)=>{const o=new T.Mesh(new T.CylinderGeometry(r1,r2,h,18).rotateX(Math.PI/2),m);o.position.z=z;g.add(o)};add(.019,.019,.22,0,k);add(.034,.021,.06,.14,k);add(.036,.036,.012,.174,s);const l=new T.Mesh(new T.CircleGeometry(.031,20),new T.MeshBasicMaterial({color:0xeaf4ff}));l.position.z=.181;g.add(l);g.position.set(0,-.085,.03);g.rotation.x=1.15;a.b[B.handR].add(g);a.torch=g;return g}
/** the found phone */
export function attachPhone(a){const g=new T.Group(),b=new T.Mesh(new T.BoxGeometry(.074,.152,.009),std(0x0c0e10,.35,.5)),s=new T.Mesh(new T.PlaneGeometry(.066,.142),new T.MeshBasicMaterial({color:0x9cc3d6}));s.position.z=-.0052;s.rotation.y=Math.PI;const f=new T.Mesh(new T.CircleGeometry(.007,12),new T.MeshBasicMaterial({color:0xffffff}));f.position.set(.02,.058,.0052);g.add(b,s,f);g.position.set(.0,-.10,.035);g.rotation.x=1.45;a.b[B.handR].add(g);a.phone=g;return g}
