// The nine ghosts of the demo: where they are, how they behave when they are looked at, and their time-stop scenes
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import{Actor,loadChar,ghostAnim,grabAnim,B}from'./chars.js';import{avatar}from'./avatar.js';import{probeLit,setProbe}from'./world.js';import*as A from'./audio.js';import{UI,josa}from'./ui.js';import{gaze}from'./acting.js';import{quilt}from'./quilt.js';import{St}from'./stage.js';
const PI=Math.PI,{FH}=L,S=A.S;
/** at = fixed place in a zone, roam = rooms (SPOTS) it can be found in. real = the name it gets back when its picture is taken */
export const GHOSTS={
 g_pool:{n:'셋째 줄 3번',real:'김수진',at:{1:{room:'wc2',x:14.69,z:50.75,f:1,r:PI,c:[14.8,49.3],rad:5.6}},sp:2.2,wind:5,video:1,hit:'low',tip:'물 떨어지는 소리가 난다. 바닥을 기어 오니 움크리지 말고 <b>뛰어넘기</b>를 누르자'},
 g_lib:{n:'거꾸로 사서',real:'오미령',at:{1:{room:'lib2',x:14.4,z:12.2,f:1,r:0,c:[14.6,15],rad:9.5}},up:1,sp:2.5,wind:5,video:1,miss:3,tip:'천장에 매달려 있다. 움크리면 손이 잘 닿지 않는다'},
 g_quilt:{n:'빈 이불',br:1.3,real:'송아영',at:{1:{room:'nurse',x:31.62,z:44.2,f:0,r:PI/2,c:[34.4,44.7],rad:6.2}},sp:2.3,wind:7,video:1,tip:'숨을 들이쉴 때만 얼굴이 드러난다'},
 g_cook:{n:'긴 팔 배식원',br:.5,real:'강말자',at:{1:{room:'cafe',x:41.6,z:10.9,f:1,r:0,c:[38.5,15.5],rad:10.6}},sp:2.0,wind:4.6,miss:2,tip:'팔이 길다. 움크리면 두 번까지 머리 위로 지나간다'},
 g_curtain:{n:'커튼콜',br:.62,real:'백연희',at:{2:{room:'gym',x:46.2,z:13.5,f:0,h:.9,r:-PI/2,c:[36,13.5],rad:13.2}},sp:2.5,wind:6,video:1,tip:'박수를 쳐 주면 멈춰 선다. 대신 박수 소리가 멀리 들린다'},
 g_plaster:{n:'석고 얼굴',real:'윤채원',at:{1:{room:'art',x:31.5,z:43.5,f:1,r:1.2,c:[34.4,44.7],rad:6.6},3:{room:'art5',x:4.0,z:18.9,f:0,r:2.6,c:[4,15.3],rad:6.8}},sp:2.6,wind:4.6,tip:'눈을 떼면 자세가 바뀐다'},
 g_runner:{n:'마지막 주자',br:.55,real:'조한결',at:{4:{room:'field',x:29.75,z:12.3,f:0,r:PI/2,c:[29.75,19.5],rad:22}},sp:3.3,wind:5.8,tip:'운동장을 계속 돈다. 다가오면 바로 찍자'},
 g_lift:{n:'정원 초과',br:3.0,real:'문태오',at:{2:{room:'lift',x:13,z:42,f:0,r:0,c:[13,42],rad:9}},sp:0,wind:99,video:1,ride:1,tip:'한 명만 이쪽을 보고 있다'},
 g_face:{n:'얼굴을 안은 여자',real:'한정숙',roam:{1:['nurse','stack','cafe','empty','lounge','wc1'],2:['r24','lib3','coun','sci1','noname','r31'],3:['music','council','cook','r52','r61']},sp:2.3,wind:6,video:1,tip:'몸이 아니라 안고 있는 얼굴을 찍어야 한다'},
 g_mask:{n:'빨간 마스크',real:'서경아',roam:{1:['nurse','cwl','cafe','lounge','cr2','stack'],2:['cr3','coun','lib3','r44','sci2'],3:['clong','council','r61','wc5']},sp:2.9,wind:4,tip:'마스크를 벗는 순간이 기회다'},
 g_lock:{n:'사물함 속 머리',real:'임나래',roam:{1:['nurse','stack','cafe','empty','lounge','cr2'],2:['r24','coun','lib3','sci1','sci2','r31','r44','noname'],3:['council','music','cook','r52','r61']},sp:2.4,wind:4.4,tip:'숨기 전에 사물함을 휴대폰으로 비춰 보자'},
 g_leg:{n:'내 다리 내놔',real:'박판수',roam:{1:['stack','cafe','lounge','nurse'],2:['lib3','noname','sci2','cr3'],3:['clong','council']},sp:3.1,wind:4.2,tip:'콩콩 소리로 거리를 안다. 모퉁이에서 느려진다'},
 g_blink:{n:'다가오는 아이',real:'최은별',roam:{1:['cwl','cr2','cafe','stack'],2:['cr3','lib3','noname'],3:['clong']},sp:2.7,wind:4.6,tip:'가까울수록 선명하지만 다섯 번째에는 잡힌다'},
 g_tag:{n:'목 없는 술래',real:'정우람',roam:{1:['cafe','stack','lounge','cwl'],2:['noname','lib3'],3:['clong']},sp:3.3,wind:99,video:1,tip:'술래가 말하는 동안에만 움직인다'}};
/** taking a picture is quick: whoever wakes up waits only this share of the time she used to */
const HURRY=.74;for(const k in GHOSTS)if(GHOSTS[k].wind<50)GHOSTS[k].wind=+(GHOSTS[k].wind*HURRY).toFixed(2);
/** those who turn the head to the lens, before the body follows: share, quickness */
const STARE={g_pool:[.8,5],g_lib:[.8,4],g_cook:[.8,5],g_curtain:[.9,6],g_plaster:[.85,3],g_runner:[.8,8],g_mask:[1,7],g_leg:[.8,6],g_blink:[1,9]};
export const PLACE=id=>L.NAMES[id];
export const clip={value:new T.Vector4(-9,-9,-8,-8)};
/** a lamp never bleaches a ghost: x = how bright it gets, y = how much colour is left, z = how much of the shading. The edges of the figure stay in the dark */
export const GLOOM={value:new T.Vector3(.200,.68,.60)};
const HV=new T.Vector3();
/** where the face is: only what is near to it stands in the light. id = whose, a = the figure, o = the place in the world */
function faceOf(id,a,o){if(id==='g_face'){const p=a.b[B.chest],m=a.def.meta,f=m.pts.face,h=m.bones[B.chest];return o.set(f[0]-h[0],f[1]-h[1],f[2]-h[2]).applyMatrix4(p.matrixWorld)}const b=a.b[id==='g_tag'?B.neck:B.head];return o.set(0,id==='g_tag'?.04:.08,.02).applyMatrix4(b.matrixWorld)}
/** ghosts are cut to the phone screen; show=1 lets the bare eye see them, dith makes them thin */
function phoneOnly(m,hd){m.userData.k=(m.userData.k||'')+'C';m.customProgramCacheKey=()=>m.userData.k;m.userData.v={value:new T.Vector2(0,0)};const old=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{old&&old.call(m,s,r);s.uniforms.uClip=clip;s.uniforms.uShow=m.userData.v;s.uniforms.uGl=GLOOM;s.uniforms.uHd=hd;s.fragmentShader='uniform vec4 uClip;uniform vec2 uShow;uniform vec3 uGl,uHd;\n'+s.fragmentShader.replace('void main() {','void main() {\n if(uShow.x<.5&&(gl_FragCoord.x<uClip.x||gl_FragCoord.y<uClip.y||gl_FragCoord.x>uClip.z||gl_FragCoord.y>uClip.w))discard;\n if(uShow.y>0.&&fract(sin(dot(floor(gl_FragCoord.xy*.5),vec2(12.9898,78.233)))*43758.5453)<uShow.y)discard;').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
 {vec3 dd=reflectedLight.directDiffuse;float L_=dot(dd,vec3(.30,.59,.11))+1e-5,nz=clamp(dot(normal,normalize(vViewPosition)),0.,1.),ed=mix(.22,1.,pow(nz,1.2)),
 fd=1.-smoothstep(.26,1.15,length((-vViewPosition-uHd)*vec3(1.,.86,1.))),ul=smoothstep(-.30,.86,dot(normal,normalize(vec3(-.42,-.50,.76))));
 dd*=min(uGl.x*pow(L_,uGl.z),uGl.x*1.55)/L_;dd=mix(vec3(dot(dd,vec3(.30,.59,.11))),dd,uGl.y)*vec3(.92,1.,1.01);reflectedLight.directDiffuse=dd*ed*mix(.20,1.55,ul)*mix(.13,1.,fd);reflectedLight.directSpecular*=.55*mix(.2,1.,fd);
 reflectedLight.indirectDiffuse=reflectedLight.indirectDiffuse*mix(.35,1.,fd)+diffuseColor.rgb*vec3(.034,.050,.058)*ed*mix(.35,1.,fd)+diffuseColor.rgb*vec3(.085,.105,.110)*step(.5,uShow.x)*fd*fd*mix(.25,1.4,ul);}`)};return m}
export async function makeGhost(id){let a;
 if(id==='g_quilt')a=await quilt();
 else if(id==='g_lift')a=await crowd();
 else a=new Actor(await loadChar(id));
 if(id==='g_runner'){a.runs=1;const st=new T.MeshStandardMaterial({color:0x8f9189,roughness:.4}),bt=new T.Mesh(new T.CylinderGeometry(.017,.017,.30,12),st);bt.position.set(0,-.07,.02);bt.rotation.x=1.2;a.b[B.handR].add(bt);a.mats.bat=st}
 if(id==='g_cook'){const f=['foreL','foreR','handL','handR'].map(k=>a.b[B[k]]),p=f.map(o=>o.position.clone());a.arms=k=>f.forEach((o,i)=>o.position.copy(p[i]).multiplyScalar(i<2?1+(k-1)*.8:k));a.arms(a.al=1.5)}
 const hd={value:new T.Vector3(0,0,-2)};let fr=-1;for(const k in a.mats){const m=a.mats[k];if(m.userData.gd)continue;m.userData.gd=1;if(!m.isMeshBasicMaterial)probeLit(m);phoneOnly(m,hd)}
 for(const m of a.meshes){m.castShadow=false;m.receiveShadow=false;m.onBeforeRender=(R,s,cam)=>{if(fr!==R.info.render.frame){fr=R.info.render.frame;hd.value.copy(faceOf(id,a,HV)).applyMatrix4(cam.matrixWorldInverse)}}}
 a.root.visible=false;return a}
/** four people in the lift who are only on the picture. One of them looks round */
async function crowd(){const D=await Promise.all(['g_lifta','g_liftb'].map(loadChar)),A_=[0,1,0,1].map(k=>new Actor(D[k])),root=new T.Group(),mats={},at=[[-1.12,1.02,1],[1.12,1.04,1.02],[-1.18,-.86,1.05],[1.16,-.92,.95]],tint=[0xffffff,0xffffff,0x8d9aa6,0x9a8f80];
 A_.forEach((c,i)=>{const[x,z,k]=at[i];c.root.scale.multiplyScalar(k);c.root.position.set(x,0,z);c.root.rotation.y=Math.atan2(x,z)+(i%2?.12:-.12);c.seed=i*1.7+1;c.side=i%2?-1:1;c.turned=0;c.mats.body.color.set(tint[i]);root.add(c.root);for(const m in c.mats)mats[i+m]=c.mats[m]});
 const a={root,mats,meshes:A_.flatMap(c=>c.meshes),crew:A_,cur:0,part:{},t:0,step:0,look:1,get b(){return A_[a.cur].b},clear(){},all:0,anim(dt,st){a.t+=dt;A_.forEach((c,i)=>{const w=i===a.cur||a.all?1:0;c.turned+=(w-c.turned)*Math.min(1,dt*(w?2.2:5));ghostAnim(c,dt,'g_lift',st)})}};return a}
const G_phone=G=>G.phone&&G.tab==='cam';
const V=new T.Vector3(),V2=new T.Vector3(),QA=new T.Quaternion(),QB=new T.Quaternion(),EU=new T.Euler(),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));
export class Ghost{
 constructor(id,a,G,spot,key){Object.assign(this,GHOSTS[id],{id,a,G,key,room:spot.room,roam:GHOSTS[id].roam&&GHOSTS[id].roam[L.ZID]});this.def=GHOSTS[id];this.done=0;this.v=0;this.p={x:0,y:0,z:0};this.t=0;this.focus=0;this.vis=0;this.put(spot);G.scene.add(a.root)}
 put(s){if(this.asking)UI.askEnd();this.s=s;this.p.x=s.x;this.p.z=s.z;this.p.y=s.f*FH+(s.h||0);this.r=s.r;this.asked=0;this.st='idle';this.wt=this.def.wind;this.focus=0;this.seenT=0;this.ph=0;this.say=0;this.a.step=0;this.path=null;this.gp=0;this.sk=0;this.skT=0;this.wp=null;if(this.a.part&&this.a.part.mask)this.a.part.mask.visible=true;if(this.locker!==undefined)this.locker=null;
  if(this.id==='g_lock'){let b=null,d=1e9;for(const q of L.PROPS)if(q.t==='locker'&&q.hide&&q.f===s.f){const e=Math.hypot(q.x-s.x,q.z-s.z);if(e<d&&L.roomAt(q.f,q.x,q.z)===this.room){d=e;b=q}}if(b){this.locker=b;this.p.x=b.x;this.p.z=b.z;this.r=b.r;this.box=N.BOX.find(o=>o.k==='hide'&&b.x>o.x0&&b.x<o.x1&&b.z>o.z0&&b.z<o.z1&&Math.abs(o.y0-b.y)<.1)}}this.show(0)}
 /** the part that has to be in the picture */
 target(o){const k=this.id;if(k==='g_tag'){this.a.b[B.neck].getWorldPosition(o);return o}if(k==='g_face'){this.a.b[B.chest].updateWorldMatrix(true,false);return faceOf(k,this.a,o)}this.a.b[B.head].getWorldPosition(o);const u=this.up?-1:1;o.y+=.09*u;return o}
 show(v,d=0){this.vis=v;for(const k in this.a.mats){const u=this.a.mats[k].userData.v;if(u)u.value.set(v?1:0,d)}}
 /** solid, with short drop-outs like a bad film */
 flick(dt){this.fk=(this.fk??.6)-dt;if(this.fk<0)this.fk=.35+Math.random()*1.0;this.show(1,this.fk<.07?.90:this.fk<.13?.45:0)}
 inside(p,e=0){return L.floorOf(p.y)===this.s.f&&Math.hypot(p.x-this.s.c[0],p.z-this.s.c[1])<this.s.rad+e}
 dist(){const p=this.G.P.p;return Math.hypot(p.x-this.p.x,p.z-this.p.z)+Math.abs(p.y-this.p.y)*2}
 /** how well the phone sees it: 0 when out of the frame */
 view(cam,rect){this.target(V);const d=V.distanceTo(cam.position);V2.copy(V).project(cam);if(V2.z>1||d>13)return null;const w=St.w,h=St.h,x=(V2.x+1)/2*w,y=(1-V2.y)/2*h;if(x<rect[0]||x>rect[2]||y<rect[1]||y>rect[3])return null;if(!N.sees(cam.position,V,this.box))return null;const cx=(rect[0]+rect[2])/2,cy=(rect[1]+rect[3])/2,off=Math.hypot(x-cx,y-cy)/((rect[3]-rect[1])/2);return{d,off,x,y}}
 rate(v){let k=(v.off<.42?1:v.off<.8?.5:.12)*(v.d<1.1?.5:v.d<5?1:v.d<8?.55:.22);const c=this.id;
  if(c==='g_face'){const a=Math.atan2(this.G.P.p.x-this.p.x,this.G.P.p.z-this.p.z);if(Math.abs(wrap(a-this.r))>1.25)k=0}
  if(c==='g_mask')k*=this.a.part.mask.visible?.10:2.3;if(c==='g_blink')k*=[.12,.35,.62,1.0,1.7,2][this.a.step];if(c==='g_quilt')k*=.12+1.9*this.a.face;if(c==='g_curtain')k*=this.still>0?1.9:.42;if(c==='g_lift')k=v.off<.8?1.25*Math.min(1,this.a.crew[this.a.cur].turned**2):0;if(c==='g_runner')k*=1.5;if(c==='g_tag')k=v.d<2.9&&this.st==='aware'?k*2.4:0;return k*.62}
 why(v){const c=this.id;if(c==='g_face'){const a=Math.atan2(this.G.P.p.x-this.p.x,this.G.P.p.z-this.p.z);if(Math.abs(wrap(a-this.r))>1.25)return'안고 있는 얼굴이 보여야 합니다'}if(c==='g_mask'&&this.a.part.mask.visible)return'마스크를 쓰고 있다';if(c==='g_tag')return v.d>=2.9?'':'초점을 맞추는 중';if(c==='g_quilt'&&this.a.face<.35)return'얼굴이 드러날 때를 기다리자';if(c==='g_curtain'&&!(this.still>0))return'자꾸 움직인다';if(c==='g_lift')return'초점을 맞추는 중';if(v.d>7)return'너무 멀다';if(v.off>.8)return'가운데로';return'초점을 맞추는 중'}
 /** called once, the first time the phone catches it */
 noticed(){const G=this.G;if(this.st!=='idle')return;this.st='aware';this.t=0;this.wt=this.def.wind;this.nr=.75;if(G.phone)UI.glitch(.34);A.play('scream',null,{g:this.video?.28:.8,rate:this.video?.7:1});if(!this.video)S.sting(.8);if(this.id==='g_mask')this.askMask();if(this.id==='g_curtain')this.askClap();if(this.id==='g_cook')A.line('g_cook',{p:this.p,ref:9});if(this.id==='g_runner')A.line('g_run',{p:this.p,ref:12});if(this.id==='g_lock')this.G.shake=.5}
 async askMask(){const G=this.G;A.line('g_mask1');this.wt=8;this.asking=1;const v=await UI.ask('“나 예뻐?”',['예쁘다','안 예쁘다'],3700);this.asking=0;if(this.st!=='aware'||v===-2)return;this.a.part.mask.visible=false;A.line(v===0?'g_mask2':v===1?'g_mask3':'g_mask4');S.sting(1);A.play('scream',null,{g:.35,rate:1.15});this.wt=2.8;UI.sub(v===0?'“거짓말.” 마스크를 벗는다. <b>지금 찍자!</b>':v===1?'“그럼 너도 똑같이 만들어 줄게.” <b>지금 찍자!</b>':'“대답해.” 마스크를 벗는다. <b>지금 찍자!</b>',3000,1)}
 /** applause holds her still for a while, but it is heard far away */
 async askClap(){const G=this.G;if(this.asked>=3)return;this.asked++;A.line('g_clap',{g:1});this.wt=Math.max(this.wt,4.6);this.asking=1;const v=await UI.ask('“박수… 쳐 줘.”',['박수를 친다','가만히 있는다'],3400);this.asking=0;if(this.st!=='aware'||v===-2)return;if(v===0){S.clap(null);this.still=3.3;this.wt=3.9;G.noise(G.P.p,24);UI.sub('그녀가 멈춰 서서 웃는다. <b>지금 찍자!</b>',2600,1)}else{S.sting(.8);this.wt=1.25;UI.sub('웃음이 사라졌다. <b>빨리!</b>',2000,1)}}
 attack(rage){if(this.st==='attack'||this.st==='rage')return;if(this.ride){if(rage)this.save();return}if(this.asking)UI.askEnd();this.st=rage?'rage':'attack';this.t=0;this.path=null;this.miss=this.mt=this.past=0;this.pt=0;this.nx=.8;this.stuck=0;this.show(1,0);A.play('scream',this.p,{g:.9,ref:9,rate:rage?1.1:.95});this.G.shake=.9;if(G_phone(this.G))UI.glitch(.55);if(this.id==='g_leg')A.line('g_leg',{p:this.p,ref:7});if(this.id==='g_mask')this.a.part.mask.visible=false;if(this.locker){const q=this.locker;this.p.x=q.x+Math.sin(q.r)*.55;this.p.z=q.z+Math.cos(q.r)*.55;this.box=null}
  UI.sub(rage?'찍었다! <b>방 밖으로</b> 나가야 저장된다. 잡히면 사라진다':josa(this.n,'이','가')+' 쫓아온다! <b>방 밖으로</b>',3200)}
 escaped(){const G=this.G,r=this.st==='rage';if(r){this.save()}else{UI.sub('더는 따라오지 않는다',1800);this.move()}}
 save(){this.done=1;this.st='gone';this.a.root.visible=false;this.G.saved(this)}
 /** the last thing one sees. k = 0..1; answers where the light has to fall */
 grab(dt,cam,k,yaw){const a=this.a,up=this.up?1:0,o=V;this.t+=dt;a.root.visible=true;this.vis=1;const s=Math.sin(yaw),c=Math.cos(yaw),q=Math.min(1,k/.20),D=(this.id==='g_quilt'?.98:this.id==='g_tag'?.92:.66)-(this.id==='g_tag'?.30:this.id==='g_quilt'?.34:.21)*q*q*(3-2*q)-.04*k;a.root.position.set(cam.position.x+s*D,this.p.y,cam.position.z+c*D);a.root.rotation.set(0,yaw+PI,up*PI);if(a.arms)a.arms(1);
  grabAnim(a,dt,this.id,k);a.root.updateMatrixWorld(true);const h=a.b[B.head];if(h&&h.isBone&&this.id!=='g_tag'&&this.id!=='g_face'){QA.setFromEuler(EU.set(.06-.10*k,yaw+PI,(this.def.sp>2.5?-1:1)*(.30+.22*k)+Math.sin(this.t*53)*.05+up*PI,'YXZ'));h.parent.getWorldQuaternion(QB);h.quaternion.copy(QB.invert().multiply(QA));h.updateMatrixWorld(true)}
  const mid=q=>{this.target(q);if(h&&h.isBone&&this.id!=='g_tag'&&this.id!=='g_face')q.y-=(up?-1:1)*(this.id==='g_mask'?.095:this.a.look?.062:.078);return q};mid(o);const j=.012*(1-k*.4);a.root.position.x+=cam.position.x+s*D-o.x+(Math.random()-.5)*j;a.root.position.y+=cam.position.y-(this.id==='g_tag'?.16:this.id==='g_quilt'?-.10:.03)-o.y+(Math.random()-.5)*j;a.root.position.z+=cam.position.z+c*D-o.z+(Math.random()-.5)*j;a.root.updateMatrixWorld(true);this.show(1,0);if(!this.gp){this.gp=1;for(const m in a.mats)if(a.mats[m].userData.P)setProbe(a.mats[m],cam.position.x,this.p.y,cam.position.z,.8)}return mid(o)}
 /** goes back, or for the roaming ones to another room. q = without a word */
 move(q){if(this.roam){const G=this.G,u=G.ghosts.map(g=>g.key),o=this.roam.filter(r=>!u.includes(r)&&Math.hypot(L.SPOTS[r].x-G.P.p.x,L.SPOTS[r].z-G.P.p.z)>9);if(o.length){this.key=o[Math.random()*o.length|0];this.room=L.SPOTS[this.key].room;this.put(L.SPOTS[this.key]);if(!q)setTimeout(()=>UI.sub('귀신이 다른 방으로 옮겨 갔다. <b>지도</b>를 보자',2600),1900);this.cool=3;return}}this.put(this.s);this.cool=3}
 /** for a moment her shape is used for something else: f(dt) moves it and answers true when it is over */
 lend(f){this.loan=f}
 back(){const r=this.a.root;this.loan=null;this.show(0);r.visible=false;r.position.set(this.p.x,this.up?this.p.y+L.CH-.03:this.p.y,this.p.z);r.rotation.set(0,this.r,this.up?PI:0);r.updateMatrixWorld(true);this.cool=Math.max(this.cool||0,.6);if(this.a.gait)this.a.gait.new=1}
 place(p,r,st,dt,on,v=0){const a=this.a;a.root.position.set(p.x,p.y,p.z);a.root.rotation.set(0,r,0);a.root.visible=!!on;if(!on)return;ghostAnim(a,dt,this.id,st,v);this.show(1,0);if(!this.lp){this.lp=1;for(const k in a.mats)if(a.mats[k].userData.P)setProbe(a.mats[k],p.x,p.y,p.z,this.def.br||2.1)}}
 update(dt){const G=this.G,a=this.a,P=G.P;if(this.st==='gone')return;if(this.loan){if(this.loan(dt)===true){this.back();this.lp=0}return}this.t+=dt;if(this.cool>0)this.cool-=dt;const d=this.dist(),near=d<26&&Math.abs(P.p.y-this.p.y)<3;let st='idle';
  const cam=G.phone&&G.tab==='cam'&&G.mode==='play';
  if(this.st==='idle'){this.idle(dt,d,cam)}
  else if(this.st==='aware'){st=this.id==='g_mask'&&!a.part.mask.visible?'attack':'aware';this.aware(dt,d,cam)}
  else{st='attack';const x=this.p.x,z=this.p.z;this.chase(dt,d);if(this.st==='gone'||G.mode==='down')return;const w=Math.min(6,Math.hypot(this.p.x-x,this.p.z-z)/Math.max(dt,.004));this.v+=(w-this.v)*Math.min(1,dt*10);this.flick(dt)}
  if(st!=='attack')this.v=0;
  if(a.arms){const q=this.st==='attack'||this.st==='rage'?2.5:this.st==='aware'?2.0:1.5;a.al+=(q-a.al)*Math.min(1,dt*1.6);a.arms(a.al)}
  const vis=near&&(cam||this.vis||G.cine===this);a.root.visible=vis;if(!vis){a.t+=dt;return}
  a.root.position.set(this.p.x,this.up?this.p.y+L.CH-.03:this.p.y+(this.id==='g_lock'?(this.locker&&this.st!=='attack'&&this.st!=='rage'?-.13:-.32+Math.sin(this.t*3)*.07):0),this.p.z);a.root.rotation.set(0,this.r,this.up?PI:0);
  if(this.locker&&this.st!=='attack'&&this.st!=='rage'){a.root.position.x+=Math.sin(this.r)*.27;a.root.position.z+=Math.cos(this.r)*.27}
  // now and then the picture sticks: she stands still for a blink and is a step nearer the next moment
  if(st==='attack'&&!G.cine){this.ld=(this.ld||0)+dt;if(this.stuck>0){this.stuck-=dt;if(this.vp)a.root.position.copy(this.vp);if(this.stuck>0)return}else if((this.nx=(this.nx??.9)-dt)<0){this.nx=.55+Math.random()*1.1;this.stuck=.09+Math.random()*.10;this.vp=a.root.position.clone();return}dt=Math.min(.12,this.ld);this.ld=0}
  a.film=G.cine===this;ghostAnim(a,dt,this.id,this.pose||(this.st==='idle'?'idle':st),this.v);this.pose=null;
  // the head comes round to whoever holds the phone, before the body does
  {const q=STARE[this.id];if(q)gaze(a,dt,(this.st!=='idle'||a.film&&this.look)&&(cam||this.vis||a.film)?G.cam.position:null,this.gq=this.gq||{w:q[0],k:q[1],up:this.up,lim:1.25,body:.35,dn:.85,top:.85,noeyes:1})}
  this.pt2=(this.pt2||0)-dt;if(this.pt2<=0){this.pt2=.15;for(const k in a.mats)if(a.mats[k].userData.P)setProbe(a.mats[k],this.p.x,this.p.y,this.p.z,this.def.br||2.1)}}
 idle(dt,d,cam){const P=this.G.P,k=this.id;this.say-=dt;
  if(this.say<=0&&d<12){this.say=2.6+Math.random()*3.5;if(k==='g_pool')S.drip(this.p);else if(k==='g_leg'){this.say=1.15;S.hop(this.p)}else if(k==='g_tag'){this.say=9;if(d<10){S.chant(this.p,2.8);if(d<7)A.line('g_tag',{g:.8,rate:.8})}}else if(k!=='g_lock'||d<3.5)S.whisper(this.p,.35)}
  if(k==='g_runner'){this.lap(dt,3.6);return}if(k==='g_lift')return;if(k==='g_face')this.r+=dt*.32;if(k==='g_leg'){const c=this.s;this.ph+=dt*.35;this.p.x=c.x+Math.sin(this.ph)*1.1;this.p.z=c.z+Math.cos(this.ph*.8)*.9}
  if(k==='g_plaster'){this.r+=((Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z))-this.r)*Math.min(1,dt*.4)}
  // walking into one without the phone wakes it up as well
  if(this.G.mode==='play'&&!(this.cool>0)&&d<.85&&!P.hide&&k!=='g_lock'&&k!=='g_lib'){this.G.shake=.6;this.attack()}}
 /** round and round the track */
 lap(dt,v){const c=this.s.c,a=17.4,b=7.3;if(this.ph0==null)this.ph0=Math.random()*6.28;const s=Math.sin(this.ph0),q=Math.cos(this.ph0);this.ph0+=v*dt/Math.hypot(a*q,b*s);this.p.x=c[0]+a*Math.sin(this.ph0);this.p.z=c[1]-b*Math.cos(this.ph0);this.p.y=0;this.r=Math.atan2(a*Math.cos(this.ph0),b*Math.sin(this.ph0));this.foot(dt,.27,.9)}
 /** steps are heard when the feet really come down; while nobody sees her a clock beats them */
 foot(dt,per,v){const g=this.a.gait;if(this.a.root.visible&&g&&!g.new){if(g.hit){g.hit=0;S.step(this.p,v)}return}this.hop=(this.hop||0)-dt;if(this.hop<0){this.hop=per;S.step(this.p,v)}}
 aware(dt,d,cam){const G=this.G,P=G.P,k=this.id,to=Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z);
  if(k==='g_lift')return;if(this.still>0)this.still-=dt;
  // she comes off the track, circles and holds out the baton
  if(k==='g_runner'){this.wt-=dt;this.foot(dt,.25,1.1);if(d>3.4){this.r+=wrap(to-this.r)*Math.min(1,dt*6);this.p.x+=Math.sin(this.r)*5.2*dt;this.p.z+=Math.cos(this.r)*5.2*dt}else{const q=Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z)+dt*1.05,D=Math.max(2.5,d-dt*.2);this.p.x=P.p.x+Math.sin(q)*D;this.p.z=P.p.z+Math.cos(q)*D;this.r+=wrap(q+PI/2+.75-this.r)*Math.min(1,dt*8)}if(this.wt<=0)this.attack();if(!this.inside(P.p,2.5)){this.put(this.s);this.cool=2}return}
  if(k==='g_curtain'&&!this.asking&&!(this.still>0)&&this.wt<2.2&&this.asked<3&&this.asked>0&&cam)this.askClap();
  if(k==='g_tag')return this.tag(dt,d);
  if(k==='g_face'){this.r+=dt*1.0;this.wt-=dt}
  else{if(k!=='g_lock')this.r+=wrap(to-this.r)*Math.min(1,dt*3);if(k!=='g_blink')this.wt-=dt}
  if(k==='g_blink'){const n=Math.min(5,Math.floor(this.t/.65));if(n!==this.a.step){this.a.step=n;const D=Math.max(.95,d-(d-.95)/(6-n));const q=Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z),nx=P.p.x+Math.sin(q)*D,nz=P.p.z+Math.cos(q)*D,s=N.snap({x:nx,y:this.p.y,z:nz});if(s&&Math.hypot(s.x-nx,s.z-nz)<.9){this.p.x=nx;this.p.z=nz}this.gap=.16;S.thud(null);S.whisper(null,.5)}this.gap=(this.gap||0)-dt;this.a.root.visible=this.gap<=0;if(this.t>3.3)this.attack();return}
  if(k==='g_leg'){this.hop=(this.hop||0)-dt;if(this.hop<0){this.hop=.50;S.hop(this.p)}const D=Math.max(1.2,d-dt*.95);const q=Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z);this.p.x=P.p.x+Math.sin(q)*D;this.p.z=P.p.z+Math.cos(q)*D}
  // the picture jumps, and she is a little nearer
  if((k==='g_pool'||k==='g_cook'||k==='g_plaster'||k==='g_mask')&&!this.asking&&d>1.75&&(this.nr=(this.nr??.75)-dt)<0){this.nr=.55+Math.random()*.6;const x=this.p.x+Math.sin(to)*.36,z=this.p.z+Math.cos(to)*.36,s=N.snap({x,y:this.p.y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.32&&Math.abs(s.y-this.p.y)<.2){this.p.x=x;this.p.z=z;if(cam)UI.glitch(.15);S.whisper(this.p,.45)}}
  if(!cam)this.wt-=dt*.4;if(this.wt<=0)this.attack();if(!this.inside(P.p,2.5)){UI.sub('더는 따라오지 않는다',1500);this.put(this.s);this.cool=2}}
 // red light, green light
 tag(dt,d){const G=this.G,P=G.P;this.tt=(this.tt??0)-dt;this.away=this.away??Math.atan2(this.p.x-P.p.x,this.p.z-P.p.z);
  if(!this.phase){this.phase='say';this.len=2.15+Math.random()*1.0;this.tt=this.len;this.round=(this.round||0)+1;S.chant(this.p,this.len*.96);A.line('g_tag',{p:this.p,ref:12,rate:Math.max(.7,Math.min(1.5,2.6/this.len))});UI.sub('“무궁화 꽃이 피었습니다…” <b>지금 다가가자</b>',0,1)}
  if(this.phase==='say'){this.r+=wrap(this.away-this.r)*Math.min(1,dt*9);if(this.tt<=0){this.phase='look';this.tt=1.15;this.gr=.32;UI.sub('<b>멈춰!</b>',1300,1);S.thud(this.p)}}
  else{this.pose='turn';const to=Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z);this.r+=wrap(to-this.r)*Math.min(1,dt*12);this.gr-=dt;if(this.gr<0&&P.sp>.25){this.phase=null;this.away=undefined;this.round=0;UI.sub('움직였다!',1200,1);this.attack();return}if(this.tt<=0){this.phase=null;if(this.round>=7){this.round=0;this.away=undefined;this.attack();return}}}
  if(!this.inside(P.p,3)){this.phase=null;this.away=undefined;this.round=0;this.put(this.s);this.cool=2;UI.sub('놀이가 끝났다',1500)}}
 chase(dt,d){const G=this.G,P=G.P;if((this.mt=(this.mt||0)-dt)<0)this.miss=0;if(this.past>0&&!P.hide&&this.inside(P.p,this.st==='rage'?0:.6))return this.carry(dt);let sp=this.def.sp*(this.st==='rage'?1.1:1)*(this.t<.7?.15:1);const rage=this.st==='rage';if(!this.inside(P.p,rage?0:.6)||(P.hide&&!rage&&this.t>4&&d>2)){this.escaped();return}
  // down behind something low she is out of its sight; only the one on the floor and the one under the ceiling still see her
  const shd=P.mode==='crouch'&&!this.up&&this.def.hit!=='low'&&this.t>.7&&!!N.shield(this.p,P.p);this.hd=shd?(this.hd||0)+dt:Math.max(0,(this.hd||0)-dt*2.5);const lost=this.hd>.55;
  if(lost){if(!this.hdT){this.hdT=1;UI.sub(rage?'귀신이 놓쳤다. <b>움크린 채</b> 방 밖으로 나가자':'귀신이 놓쳤다. <b>움직이지 말자</b>',2600)}if(!rage&&this.hd>5.5){this.escaped();return}}else if(this.hd<=0)this.hdT=0;
  // somebody who hides with the picture in the phone has not got away yet: she goes round the room, and in the end she looks inside
  let go=P.p;if(lost&&!P.hide){this.wt2=(this.wt2||0)-dt;if(!this.wp||this.wt2<0||Math.hypot(this.wp.x-this.p.x,this.wp.z-this.p.z)<.4){this.wt2=2.8;this.path=null;const c=this.s.c,R=this.s.rad;this.wp=null;for(let i=0;i<14&&!this.wp;i++){const w=N.snap({x:c[0]+(Math.random()-.5)*R*1.5,y:this.p.y,z:c[1]+(Math.random()-.5)*R*1.5});if(w&&this.inside(w,-.8)&&N.shield(w,P.p)&&Math.hypot(w.x-P.p.x,w.z-P.p.z)>1.6)this.wp=w}}go=this.wp||{...this.p};sp*=.55}else if(P.hide&&rage){this.sk+=dt;if(!this.skT){this.skT=1;UI.sub('숨기만 해서는 저장되지 않는다. 틈을 봐서 <b>방 밖으로</b> 나가자',3600)}const o=P.hide;
   if(this.sk>12){go={x:o.fx,y:o.y,z:o.fz};if(this.skT<2){this.skT=2;S.whisper(this.p,.9);UI.sub('이쪽으로 온다! <b>나오자</b>',2200)}if(Math.hypot(this.p.x-o.fx,this.p.z-o.fz)<.75){G.caught(this);return}}
   else{this.wt2=(this.wt2||0)-dt;if(!this.wp||this.wt2<0||Math.hypot(this.wp.x-this.p.x,this.wp.z-this.p.z)<.4){this.wt2=2.6;this.path=null;const c=this.s.c,R=this.s.rad;this.wp=null;for(let i=0;i<14&&!this.wp;i++){const w=N.snap({x:c[0]+(Math.random()-.5)*R*1.5,y:this.up?P.p.y:this.p.y,z:c[1]+(Math.random()-.5)*R*1.5});if(w&&this.inside({...w,y:this.p.y},-.8)&&Math.hypot(w.x-o.fx,w.z-o.fz)>1.0)this.wp=w}}go=this.wp||P.p;sp*=.62}}else this.sk=Math.max(0,this.sk-dt)
  this.pt=(this.pt||0)-dt;const q=this.p,on={x:q.x,y:q.y,z:q.z};let tx=go.x,tz=go.z;
  if(!this.up&&!N.straight(on,go)){if(this.pt<=0||!this.path){this.path=N.path(on,go,9000);this.pt=.55}if(this.path&&this.path.length){const n=this.path[0];if(Math.hypot(n.x-q.x,n.z-q.z)<.35)this.path.shift();else{tx=n.x;tz=n.z}}}
  const a=Math.atan2(tx-q.x,tz-q.z),turn=Math.abs(wrap(a-this.r));this.r+=wrap(a-this.r)*Math.min(1,dt*(this.id==='g_leg'?3.2:7));if(this.id==='g_leg'){sp*=turn>.5?.35:1;this.hop=(this.hop||0)-dt;if(this.hop<0){this.hop=.42;S.hop(q)}}
  if(this.id==='g_plaster'){const lk=G.look(this);sp*=lk?.25:1.45;if(lk)this.pose='aware'}
  const m=Math.min(sp*dt,Math.hypot(tx-q.x,tz-q.z));q.x+=Math.sin(this.id==='g_leg'?this.r:a)*m;q.z+=Math.cos(this.id==='g_leg'?this.r:a)*m;if(!this.up){const g=N.ground(q.x,q.z,q.y+.2);if(g>=0)q.y=g}
  this.reach(d)}
 /** what her hands get. They come at the height of a standing child: over one who is down the first grip goes past, the next one does not.
  * She who crawls gets a child on the floor even sooner, but one who jumps is over her */
 reach(d){const G=this.G,P=G.P,k=this.id,low=P.mode==='crouch',fl=this.def.hit==='low',free=(this.miss||0)<(this.def.miss||1),over=free&&(fl?P.air||G.t0<(P.leap||0):low);
  if(P.hide||this.hd>.55||G.mode!=='play'||this.t<.7||d>=(over?k==='g_cook'?1.35:.95:fl?low?1.05:.78:k==='g_cook'?low?.70:1.75:low?.66:.78))return;
  if(!over)return G.caught(this);this.miss=(this.miss||0)+1;this.mt=6.5;this.past=1.15;this.pr=this.r;S.whoosh(P.p,.9);S.whisper(this.p,1);G.shake=.4;UI.sub(fl?'<b>발밑으로</b> 지나갔다! 지금 나가자':'손이 <b>머리 위로</b> 지나갔다! 지금 나가자',2200)}
 /** carried on past the child before she can turn round */
 carry(dt){const q=this.p;this.past-=dt;if(this.past>.35){const v=(this.def.sp+.7)*Math.min(1,this.past*1.6)*dt,x=q.x+Math.sin(this.pr)*v,z=q.z+Math.cos(this.pr)*v,s=this.up?{x,z,y:q.y}:N.snap({x,y:q.y,z});if(s&&Math.hypot(s.x-x,s.z-z)<.32&&Math.abs(s.y-q.y)<.25&&this.inside({x,y:q.y,z},.4)){q.x=x;q.z=z}}else this.path=null}
 // ---- time-stop scene: three short shots, returned as [seconds, camera(k), pose, jerk]
 scene(){const a=this.a,p=this.p,f=(d,s,y)=>[p.x+Math.sin(this.r)*d-Math.cos(this.r)*s,p.y+y,p.z+Math.cos(this.r)*d+Math.sin(this.r)*s],mix=(u,v,k)=>u.map((x,i)=>x+(v[i]-x)*k),e=k=>k*k*(3-2*k),k=this.id;
  if(k==='g_pool')return[[2.3,t=>({c:f(1.9,.5,.28),t:mix(f(0,0,.12),f(0,0,.95),e(t)),v:40}),'idle',0],[2.2,t=>({c:mix(f(.95,.12,.80),f(.60,.02,1.02),e(t)),t:f(0,0,1.16),v:40}),t=>t<.42?'idle':'aware',1],[1.5,t=>({c:f(1.7-t*1.1,0,1.1),t:f(0,0,1.12),v:50+t*16}),'attack',2]];
  if(k==='g_lib'){const H=L.CH;return[[2.4,t=>({c:f(2.4,1.0,.5),t:mix(f(0,0,H*.55),f(0,0,H-1.2),e(t)),v:52}),'idle',0],[2.1,t=>({c:mix(f(1.1,.35,H-1.75),f(.6,.05,H-1.62),e(t)),t:f(0,0,H-1.56),v:40,r:PI*e(t)*.5}),'idle',1],[1.5,t=>({c:f(2.6-t*2.0,0,1.45),t:f(0,0,H-1.5),v:56+t*14}),'attack',2]]}
  if(k==='g_quilt')return[[2.8,t=>({c:f(2.5-t*.5,1.5,1.25),t:f(.0,0,.72),v:36}),'idle',0],[2.4,t=>({c:mix(f(.55,.55,1.35),f(.05,.32,1.12),e(t)),t:f(-.55,0,.72),v:36}),'idle',1],[2.0,t=>({c:f(2.3-t*.7,.12,1.15),t:mix(f(-.2,0,.8),f(0,0,1.25),e(t)),v:46+t*8}),'aware',2]];
  if(k==='g_curtain')return[[3.0,t=>({c:f(8.4-t*1.6,1.6,.62),t:f(0,0,1.0),v:30}),'bow',0],[2.4,t=>({c:mix(f(1.5,.32,1.15),f(1.0,.06,1.42),e(t)),t:mix(f(.45,0,.95),f(0,0,1.50),e(t)),v:36}),t=>t<.35?'bow':'aware',1],[1.5,t=>({c:f(2.0-t*.8,.05,1.48),t:f(0,0,1.48),v:42+t*14}),'attack',2]];
  if(k==='g_lift')return[[2.6,t=>({c:[13+mix([0],[.25],t)[0],1.55,42.0],t:[13+Math.sin(-2.4+t*1.7)*1.1,1.35,42+Math.cos(-2.4+t*1.7)*1.1],v:62}),'idle',0],[2.4,t=>({c:[13,1.42,42.0],t:[13+Math.sin(.9-t*1.6)*1.1,1.42,42+Math.cos(.9-t*1.6)*1.1],v:50}),'idle',1],[1.5,t=>({c:[13,2.72,42.05],t:[13+Math.sin(t*2)*.2,.9,42.0],v:74,r:t*.5}),'all',2]];
  if(k==='g_face')return[[2.6,t=>{const q=this.r+PI-e(t)*PI*.93;return{c:[p.x+Math.sin(q)*1.9,p.y+1.45,p.z+Math.cos(q)*1.9],t:f(0,0,1.25),v:42}},'idle',0],[2.2,t=>({c:mix(f(1.05,.25,1.35),f(.72,.03,1.26),e(t)),t:f(.2,0,1.24),v:36}),'idle',1],[1.5,t=>({c:f(1.5-t*.62,0,1.26),t:f(.2,0,1.26),v:46+t*16}),'attack',2]];
  return[[2.5,t=>({c:f(-3.6+t*1.5,.5,1.2),t:f(0,0,1.0),v:40}),'idle',0],[2.1,t=>{const q=this.r+PI+.5+e(t)*1.6;return{c:[p.x+Math.sin(q)*1.05,p.y+1.62,p.z+Math.cos(q)*1.05],t:f(0,0,1.14),v:42}},'idle',1],[1.4,t=>({c:f(1.9-t*.7,.1,1.0),t:f(0,0,1.0),v:50+t*10}),'turn',2]]}
}
