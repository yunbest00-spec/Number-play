// The nine ghosts of the demo: where they are, how they behave when they are looked at, and their time-stop scenes
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import{Actor,loadChar,ghostAnim,B}from'./chars.js';import{avatar}from'./avatar.js';import{probeLit,setProbe}from'./world.js';import*as A from'./audio.js';import{UI,josa}from'./ui.js';import{St}from'./stage.js';
const PI=Math.PI,{FH}=L,S=A.S;
export const GHOSTS={
 g_pool:{n:'셋째 줄 3번',room:'wc2',spot:{x:14.69,z:50.75,f:1,r:PI,c:[14.8,49.3],rad:5.6},sp:2.2,wind:5,video:1,tip:'물 떨어지는 소리가 나면 가까이 있다'},
 g_lib:{n:'거꾸로 사서',room:'lib2',spot:{x:14.4,z:12.2,f:1,r:0,c:[14.6,15],rad:9.5},up:1,sp:2.5,wind:5,video:1,tip:'천장을 올려다보자'},
 g_plaster:{n:'석고 얼굴',room:'art',spot:{x:31.5,z:43.5,f:1,r:1.2,c:[34.4,44.7],rad:6.6},sp:2.6,wind:4.6,tip:'눈을 떼면 자세가 바뀐다'},
 g_face:{n:'얼굴을 안은 여자',roam:['nurse','stack','cafe','empty','lounge','wc1'],sp:2.3,wind:6,video:1,tip:'몸이 아니라 안고 있는 얼굴을 찍어야 한다'},
 g_mask:{n:'빨간 마스크',roam:['nurse','cwl','cafe','lounge','cr2','stack'],sp:2.9,wind:4,tip:'마스크를 벗는 순간이 기회다'},
 g_lock:{n:'사물함 속 머리',roam:['nurse','stack','cafe','empty','lounge','cr2'],sp:2.4,wind:4.4,tip:'숨기 전에 사물함을 휴대폰으로 비춰 보자'},
 g_leg:{n:'내 다리 내놔',roam:['stack','cafe','lounge','nurse'],sp:3.1,wind:4.2,tip:'콩콩 소리로 거리를 안다. 모퉁이에서 느려진다'},
 g_blink:{n:'다가오는 아이',roam:['cwl','cr2','cafe','stack'],sp:2.7,wind:4.6,tip:'가까울수록 선명하지만 다섯 번째에는 잡힌다'},
 g_tag:{n:'목 없는 술래',roam:['cafe','stack','lounge','cwl'],sp:3.3,wind:99,video:1,tip:'술래가 말하는 동안에만 움직인다'}};
export const PLACE=id=>L.NAMES[id];
export const clip={value:new T.Vector4(-9,-9,-8,-8)};
/** ghosts are cut to the phone screen; show=1 lets the bare eye see them, dith makes them thin */
function phoneOnly(m){m.userData.k=(m.userData.k||'')+'C';m.customProgramCacheKey=()=>m.userData.k;m.userData.v={value:new T.Vector2(0,0)};const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old&&old.call(m,s,r);s.uniforms.uClip=clip;s.uniforms.uShow=m.userData.v;s.fragmentShader='uniform vec4 uClip;uniform vec2 uShow;\n'+s.fragmentShader.replace('void main() {','void main() {\n if(uShow.x<.5&&(gl_FragCoord.x<uClip.x||gl_FragCoord.y<uClip.y||gl_FragCoord.x>uClip.z||gl_FragCoord.y>uClip.w))discard;\n if(uShow.y>0.&&fract(sin(dot(floor(gl_FragCoord.xy*.5),vec2(12.9898,78.233)))*43758.5453)<uShow.y)discard;').replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n reflectedLight.indirectDiffuse+=diffuseColor.rgb*vec3(.085,.115,.125);')};return m}
export async function makeGhost(id){let a;
 if(id==='g_blink')a=await avatar({sex:'girl',ghost:1,hair:'long',bangs:'',hairColor:'#17171a',top:'uniform3',topColor:['#23262b','#5b6468'],bottom:'uskirt',bottomColor:['#1d2024','#3a4144'],shoes:'sneakers',shoesColor:['#15171a','#25292c'],bag:'none'});
 else if(id==='g_tag')a=await avatar({sex:'boy',ghost:1,nohead:1,top:'varsity',topColor:['#2f5a58','#d5dad4'],bottom:'jogger',bottomColor:['#2f5a58','#d5dad4'],shoes:'sneakers',shoesColor:['#b9bfba','#3b5a58'],bag:'none'});
 else a=new Actor(await loadChar(id));
 for(const k in a.mats){const m=a.mats[k];if(m.userData.gd)continue;m.userData.gd=1;if(!m.isMeshBasicMaterial)probeLit(m);phoneOnly(m)}
 for(const m of a.meshes){m.castShadow=false;m.receiveShadow=false}
 if(a.look)a.root.traverse(o=>{if(o.isMesh&&o.material.isMeshBasicMaterial&&!o.material.userData.v)phoneOnly(o.material)});a.root.visible=false;return a}
const V=new T.Vector3(),V2=new T.Vector3(),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
export class Ghost{
 constructor(id,a,G,spot,key){Object.assign(this,GHOSTS[id],{id,a,G,key,room:spot.room||GHOSTS[id].room});this.def=GHOSTS[id];this.done=0;this.p={x:0,y:0,z:0};this.t=0;this.focus=0;this.vis=0;this.put(spot);G.scene.add(a.root)}
 put(s){if(this.asking)UI.askEnd();this.s=s;this.p.x=s.x;this.p.z=s.z;this.p.y=s.f*FH;this.r=s.r;this.st='idle';this.wt=this.def.wind;this.focus=0;this.seenT=0;this.ph=0;this.say=0;this.a.step=0;this.path=null;if(this.a.part&&this.a.part.mask)this.a.part.mask.visible=true;if(this.locker!==undefined)this.locker=null;
  if(this.id==='g_lock'){let b=null,d=1e9;for(const q of L.PROPS)if(q.t==='locker'&&q.hide&&q.f===s.f){const e=Math.hypot(q.x-s.x,q.z-s.z);if(e<d&&L.roomAt(q.f,q.x,q.z)===this.room){d=e;b=q}}if(b){this.locker=b;this.p.x=b.x;this.p.z=b.z;this.r=b.r;this.box=N.BOX.find(o=>o.k==='hide'&&b.x>o.x0&&b.x<o.x1&&b.z>o.z0&&b.z<o.z1&&Math.abs(o.y0-b.y)<.1)}}this.show(0)}
 /** the part that has to be in the picture */
 target(o){const k=this.id;if(k==='g_tag'){this.a.b[B.neck].getWorldPosition(o);return o}if(k==='g_face'&&this.a.part.face){const p=this.a.b[B.chest];p.updateWorldMatrix(true,false);o.set(0,.16,.20).applyMatrix4(p.matrixWorld);return o}this.a.b[B.head].getWorldPosition(o);const u=this.up?-1:1;o.y+=.09*u;return o}
 show(v,d=0){this.vis=v;for(const k in this.a.mats){const u=this.a.mats[k].userData.v;if(u)u.value.set(v?1:0,d)}}
 inside(p,e=0){return L.floorOf(p.y)===this.s.f&&Math.hypot(p.x-this.s.c[0],p.z-this.s.c[1])<this.s.rad+e}
 dist(){const p=this.G.P.p;return Math.hypot(p.x-this.p.x,p.z-this.p.z)+Math.abs(p.y-this.p.y)*2}
 /** how well the phone sees it: 0 when out of the frame */
 view(cam,rect){this.target(V);const d=V.distanceTo(cam.position);V2.copy(V).project(cam);if(V2.z>1||d>13)return null;const w=St.w,h=St.h,x=(V2.x+1)/2*w,y=(1-V2.y)/2*h;if(x<rect[0]||x>rect[2]||y<rect[1]||y>rect[3])return null;if(!N.sees(cam.position,V,this.box))return null;const cx=(rect[0]+rect[2])/2,cy=(rect[1]+rect[3])/2,off=Math.hypot(x-cx,y-cy)/((rect[3]-rect[1])/2);return{d,off,x,y}}
 rate(v){let k=(v.off<.42?1:v.off<.8?.5:.12)*(v.d<1.1?.5:v.d<5?1:v.d<8?.55:.22);const c=this.id;
  if(c==='g_face'){const a=Math.atan2(this.G.P.p.x-this.p.x,this.G.P.p.z-this.p.z);if(Math.abs(wrap(a-this.r))>1.25)k=0}
  if(c==='g_mask')k*=this.a.part.mask.visible?.10:2.3;if(c==='g_blink')k*=[.12,.35,.62,1.0,1.7,2][this.a.step];if(c==='g_tag')k=v.d<2.9&&this.st==='aware'?k*2.4:0;return k*.62}
 why(v){const c=this.id;if(c==='g_face'){const a=Math.atan2(this.G.P.p.x-this.p.x,this.G.P.p.z-this.p.z);if(Math.abs(wrap(a-this.r))>1.25)return'안고 있는 얼굴이 보여야 합니다'}if(c==='g_mask'&&this.a.part.mask.visible)return'마스크를 쓰고 있다';if(c==='g_tag')return v.d>=2.9?'':'초점을 맞추는 중';if(v.d>7)return'너무 멀다';if(v.off>.8)return'가운데로';return'초점을 맞추는 중'}
 /** called once, the first time the phone catches it */
 noticed(){const G=this.G;if(this.st!=='idle')return;this.st='aware';this.t=0;this.wt=this.def.wind;A.play('scream',null,{g:this.video?.28:.8,rate:this.video?.7:1});if(!this.video)S.sting(.8);if(this.id==='g_mask')this.askMask();if(this.id==='g_lock')this.G.shake=.5}
 async askMask(){const G=this.G;A.line('g_mask1');this.wt=9;this.asking=1;const v=await UI.ask('“나 예뻐?”',['예쁘다','안 예쁘다'],4600);this.asking=0;if(this.st!=='aware'||v===-2)return;this.a.part.mask.visible=false;A.line(v===0?'g_mask2':v===1?'g_mask3':'g_mask4');S.sting(1);A.play('scream',null,{g:.35,rate:1.15});this.wt=3.4;UI.sub(v===0?'“거짓말.” 마스크를 벗는다. <b>지금 찍자!</b>':v===1?'“그럼 너도 똑같이 만들어 줄게.” <b>지금 찍자!</b>':'“대답해.” 마스크를 벗는다. <b>지금 찍자!</b>',3000,1)}
 attack(rage){if(this.st==='attack'||this.st==='rage')return;if(this.asking)UI.askEnd();this.st=rage?'rage':'attack';this.t=0;this.path=null;this.pt=0;this.show(1,.42);A.play('scream',this.p,{g:.9,ref:9,rate:rage?1.1:.95});this.G.shake=.6;if(this.id==='g_leg')A.line('g_leg',{p:this.p,ref:7});if(this.id==='g_mask')this.a.part.mask.visible=false;if(this.locker){const q=this.locker;this.p.x=q.x+Math.sin(q.r)*.55;this.p.z=q.z+Math.cos(q.r)*.55;this.box=null}
  UI.sub(rage?'찍었다! <b>방 밖으로 나가야</b> 앨범에 저장된다':josa(this.n,'이','가')+' 쫓아온다! <b>방 밖으로</b>',3200)}
 escaped(){const G=this.G,r=this.st==='rage';if(r){this.save()}else{UI.sub('더는 따라오지 않는다',1800);this.move()}}
 save(){this.done=1;this.st='gone';this.a.root.visible=false;this.G.saved(this)}
 /** goes back, or for the roaming ones to another room */
 move(){if(this.roam){const G=this.G,u=G.ghosts.map(g=>g.key),o=this.roam.filter(r=>!u.includes(r)&&Math.hypot(L.SPOTS[r].x-G.P.p.x,L.SPOTS[r].z-G.P.p.z)>9);if(o.length){this.key=o[Math.random()*o.length|0];this.room=L.SPOTS[this.key].room;this.put(L.SPOTS[this.key]);setTimeout(()=>UI.sub('귀신이 다른 방으로 옮겨 갔다. <b>지도</b>를 보자',2600),1900);this.cool=3;return}}this.put(this.s);this.cool=3}
 update(dt){const G=this.G,a=this.a,P=G.P;if(this.st==='gone')return;this.t+=dt;if(this.cool>0)this.cool-=dt;const d=this.dist(),near=d<26&&Math.abs(P.p.y-this.p.y)<3;let st='idle';
  const cam=G.phone&&G.tab==='cam'&&G.mode==='play';
  if(this.st==='idle'){this.idle(dt,d,cam)}
  else if(this.st==='aware'){st=this.id==='g_mask'&&!a.part.mask.visible?'attack':'aware';this.aware(dt,d,cam)}
  else{st='attack';this.chase(dt,d);this.show(1,.30+.22*Math.sin(this.t*17)+(Math.random()<.06?.4:0))}
  const vis=near&&(cam||this.vis||G.cine===this);a.root.visible=vis;if(!vis){a.t+=dt;return}
  a.root.position.set(this.p.x,this.up?this.p.y+L.CH-.03:this.p.y+(this.id==='g_lock'?(this.locker&&this.st!=='attack'&&this.st!=='rage'?-.13:-.32+Math.sin(this.t*3)*.07):0),this.p.z);a.root.rotation.set(0,this.r,this.up?PI:0);
  if(this.locker&&this.st!=='attack'&&this.st!=='rage'){a.root.position.x+=Math.sin(this.r)*.27;a.root.position.z+=Math.cos(this.r)*.27}
  ghostAnim(a,dt,this.id,this.pose||(this.st==='idle'?'idle':st));this.pose=null;
  this.pt2=(this.pt2||0)-dt;if(this.pt2<=0){this.pt2=.15;for(const k in a.mats)if(a.mats[k].userData.P)setProbe(a.mats[k],this.p.x,this.p.y,this.p.z,2.1)}}
 idle(dt,d,cam){const P=this.G.P,k=this.id;this.say-=dt;
  if(this.say<=0&&d<12){this.say=2.6+Math.random()*3.5;if(k==='g_pool')S.drip(this.p);else if(k==='g_leg'){this.say=1.15;S.hop(this.p)}else if(k==='g_tag'){this.say=9;if(d<10){S.chant(this.p,2.8);if(d<7)A.line('g_tag',{g:.8,rate:.8})}}else if(k!=='g_lock'||d<3.5)S.whisper(this.p,.35)}
  if(k==='g_face')this.r+=dt*.32;if(k==='g_leg'){const c=this.s;this.ph+=dt*.35;this.p.x=c.x+Math.sin(this.ph)*1.1;this.p.z=c.z+Math.cos(this.ph*.8)*.9}
  if(k==='g_plaster'){this.r+=((Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z))-this.r)*Math.min(1,dt*.4)}
  // walking into one without the phone wakes it up as well
  if(this.G.mode==='play'&&!(this.cool>0)&&d<.85&&!P.hide&&k!=='g_lock'&&k!=='g_lib'){this.G.shake=.6;this.attack()}}
 aware(dt,d,cam){const G=this.G,P=G.P,k=this.id,to=Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z);
  if(k==='g_tag')return this.tag(dt,d);
  if(k==='g_face'){this.r+=dt*1.0;this.wt-=dt}
  else{if(k!=='g_lock')this.r+=wrap(to-this.r)*Math.min(1,dt*3);if(k!=='g_blink')this.wt-=dt}
  if(k==='g_blink'){const n=Math.min(5,Math.floor(this.t/.8));if(n!==this.a.step){this.a.step=n;const D=Math.max(.95,d-(d-.95)/(6-n));const q=Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z),nx=P.p.x+Math.sin(q)*D,nz=P.p.z+Math.cos(q)*D,s=N.snap({x:nx,y:this.p.y,z:nz});if(s&&Math.hypot(s.x-nx,s.z-nz)<.9){this.p.x=nx;this.p.z=nz}this.gap=.16;S.thud(null);S.whisper(null,.5)}this.gap=(this.gap||0)-dt;this.a.root.visible=this.gap<=0;if(this.t>4.05)this.attack();return}
  if(k==='g_leg'){this.hop=(this.hop||0)-dt;if(this.hop<0){this.hop=.62;S.hop(this.p)}const D=Math.max(1.2,d-dt*.75);const q=Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z);this.p.x=P.p.x+Math.sin(q)*D;this.p.z=P.p.z+Math.cos(q)*D}
  if(!cam)this.wt-=dt*.4;if(this.wt<=0)this.attack();if(!this.inside(P.p,2.5)){UI.sub('더는 따라오지 않는다',1500);this.put(this.s);this.cool=2}}
 // red light, green light
 tag(dt,d){const G=this.G,P=G.P;this.tt=(this.tt??0)-dt;this.away=this.away??Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z);
  if(!this.phase){this.phase='say';this.len=2.5+Math.random()*1.1;this.tt=this.len;this.round=(this.round||0)+1;S.chant(this.p,this.len*.96);A.line('g_tag',{p:this.p,ref:12,rate:Math.max(.7,Math.min(1.5,2.6/this.len))});UI.sub('“무궁화 꽃이 피었습니다…” <b>지금 다가가자</b>',0,1)}
  if(this.phase==='say'){this.r+=wrap(this.away-this.r)*Math.min(1,dt*9);if(this.tt<=0){this.phase='look';this.tt=1.35;this.gr=.32;UI.sub('<b>멈춰!</b>',1300,1);S.thud(this.p)}}
  else{this.pose='turn';const to=Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z);this.r+=wrap(to-this.r)*Math.min(1,dt*12);this.gr-=dt;if(this.gr<0&&P.sp>.25){this.phase=null;this.away=undefined;this.round=0;UI.sub('움직였다!',1200,1);this.attack();return}if(this.tt<=0){this.phase=null;if(this.round>=7){this.round=0;this.away=undefined;this.attack();return}}}
  if(!this.inside(P.p,3)){this.phase=null;this.away=undefined;this.round=0;this.put(this.s);this.cool=2;UI.sub('놀이가 끝났다',1500)}}
 chase(dt,d){const G=this.G,P=G.P;let sp=this.def.sp*(this.st==='rage'?1.1:1)*(this.t<.7?.15:1);if(!this.inside(P.p,this.st==='rage'?0:.6)||(P.hide&&this.t>4&&d>2)){this.escaped();return}
  this.pt=(this.pt||0)-dt;const q=this.p,on={x:q.x,y:q.y,z:q.z};let tx=P.p.x,tz=P.p.z;
  if(!this.up&&!N.straight(on,P.p)){if(this.pt<=0||!this.path){this.path=N.path(on,P.p,9000);this.pt=.55}if(this.path&&this.path.length){const n=this.path[0];if(Math.hypot(n.x-q.x,n.z-q.z)<.35)this.path.shift();else{tx=n.x;tz=n.z}}}
  const a=Math.atan2(tx-q.x,tz-q.z),turn=Math.abs(wrap(a-this.r));this.r+=wrap(a-this.r)*Math.min(1,dt*(this.id==='g_leg'?3.2:7));if(this.id==='g_leg'){sp*=turn>.5?.35:1;this.hop=(this.hop||0)-dt;if(this.hop<0){this.hop=.42;S.hop(q)}}
  if(this.id==='g_plaster'){const lk=G.look(this);sp*=lk?.25:1.45;if(lk)this.pose='aware'}
  const m=Math.min(sp*dt,Math.hypot(tx-q.x,tz-q.z));q.x+=Math.sin(this.id==='g_leg'?this.r:a)*m;q.z+=Math.cos(this.id==='g_leg'?this.r:a)*m;if(!this.up){const g=N.ground(q.x,q.z,q.y+.2);if(g>=0)q.y=g}
  if(d<.78&&this.t>.7&&!P.hide&&G.mode==='play'){const r=this.st==='rage';G.caught(this,r)}}
 // ---- time-stop scene: three short shots, returned as [seconds, camera(k), pose, jerk]
 scene(){const a=this.a,p=this.p,f=(d,s,y)=>[p.x+Math.sin(this.r)*d-Math.cos(this.r)*s,p.y+y,p.z+Math.cos(this.r)*d+Math.sin(this.r)*s],mix=(u,v,k)=>u.map((x,i)=>x+(v[i]-x)*k),e=k=>k*k*(3-2*k),k=this.id;
  if(k==='g_pool')return[[2.3,t=>({c:f(1.9,.5,.28),t:mix(f(0,0,.12),f(0,0,.95),e(t)),v:40}),'idle',0],[2.0,t=>({c:mix(f(1.0,.1,1.0),f(.62,.02,1.22),t),t:f(0,0,1.22),v:38}),'idle',1],[1.5,t=>({c:f(1.7-t*1.1,0,1.1),t:f(0,0,1.12),v:50+t*16}),'attack',2]];
  if(k==='g_lib'){const H=L.CH;return[[2.4,t=>({c:f(2.4,1.0,.5),t:mix(f(0,0,H*.55),f(0,0,H-1.2),e(t)),v:52}),'idle',0],[2.1,t=>({c:mix(f(1.1,.35,H-1.75),f(.6,.05,H-1.62),e(t)),t:f(0,0,H-1.56),v:40,r:PI*e(t)*.5}),'idle',1],[1.5,t=>({c:f(2.6-t*2.0,0,1.45),t:f(0,0,H-1.5),v:56+t*14}),'attack',2]]}
  if(k==='g_face')return[[2.6,t=>{const q=this.r+PI-e(t)*PI*.93;return{c:[p.x+Math.sin(q)*1.9,p.y+1.45,p.z+Math.cos(q)*1.9],t:f(0,0,1.25),v:42}},'idle',0],[2.2,t=>({c:mix(f(1.05,.25,1.35),f(.72,.03,1.26),e(t)),t:f(.2,0,1.24),v:36}),'idle',1],[1.5,t=>({c:f(1.5-t*.62,0,1.26),t:f(.2,0,1.26),v:46+t*16}),'attack',2]];
  return[[2.5,t=>({c:f(-3.6+t*1.5,.5,1.2),t:f(0,0,1.0),v:40}),'idle',0],[2.1,t=>{const q=this.r+PI+.5+e(t)*1.6;return{c:[p.x+Math.sin(q)*1.05,p.y+1.62,p.z+Math.cos(q)*1.05],t:f(0,0,1.14),v:42}},'idle',1],[1.4,t=>({c:f(1.9-t*.7,.1,1.0),t:f(0,0,1.0),v:50+t*10}),'turn',2]]}
}
