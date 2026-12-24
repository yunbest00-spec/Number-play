// The opening: the school at night, the library, the pen game that goes wrong.
import*as T from'three';import*as L from'./level.js';import{B,human}from'./chars.js';import{avatar}from'./avatar.js';import{setProbe,probeLit,amb,gain}from'./world.js';import{word,write}from'./scrawl.js';import{LN}from'./lines.js';import*as A from'./audio.js';import{UI}from'./ui.js';import{buildYard}from'./yard.js';
const S=A.S,PI=Math.PI,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),mix=(a,b,k)=>a+(b-a)*k,sm=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)},V=(x,y,z)=>new T.Vector3(x,y,z);
// ---- the table in the library where everything happens
const TB={x:3.9,z:17.0,r:-.2,h:.727},at=(lx,lz)=>[TB.x+lx*Math.cos(TB.r)+lz*Math.sin(TB.r),TB.z-lx*Math.sin(TB.r)+lz*Math.cos(TB.r)];
export const SEAT=[[.29,.60,1],[-.29,.60,1],[-.29,-.60,0],[.29,-.60,0]].map(([x,z,f])=>({p:at(x,z),r:TB.r+(f?PI:0)}));   // hero, girl A, boy B, girl C
export const START={x:at(1.75,1.45)[0],z:at(1.75,1.45)[1],r:PI};
const PW=1024,PH=732,WX=.42,WZ=.30;
/** the sheet of paper and what is written on it */
class Paper{
 constructor(){const base=this.base=document.createElement('canvas');base.width=PW;base.height=PH;const g=base.getContext('2d'),q=g.createRadialGradient(PW/2,PH/2,120,PW/2,PH/2,640);q.addColorStop(0,'#ddd6c4');q.addColorStop(1,'#b7ab90');g.fillStyle=q;g.fillRect(0,0,PW,PH);for(let i=0;i<2600;i++){g.fillStyle=`rgba(${i%3?'70,56,36':'255,250,235'},${(.02+Math.random()*.05).toFixed(3)})`;g.fillRect(Math.random()*PW,Math.random()*PH,1+Math.random()*3,1+Math.random()*3)}g.strokeStyle='rgba(80,64,44,.22)';g.lineWidth=2;for(const[a,b,c,d]of[[PW/2,0,PW/2+6,PH],[0,PH/2,PW,PH/2-5]]){g.beginPath();g.moveTo(a,b);g.lineTo(c,d);g.stroke()}
  write(g,word('예',90,46,112),1,7,'#2c2a30');write(g,word('아니오',640,50,102,1.02),1,7,'#2c2a30');const c=this.c=document.createElement('canvas');c.width=PW;c.height=PH;this.g=c.getContext('2d');this.t=new T.CanvasTexture(c);this.t.colorSpace=T.SRGBColorSpace;this.t.anisotropy=8;
  this.m=new T.Mesh(new T.PlaneGeometry(WX,WZ).rotateX(-PI/2),new T.MeshLambertMaterial({map:this.t}));this.m.receiveShadow=true;
  this.ring=[Array.from({length:70},(_,i)=>{const a=i/69*PI*4.3-1.2,r=(1+.05*Math.sin(i*.9))*(96+i*.45);return[PW/2+Math.cos(a)*r*1.15,262+Math.sin(a)*r]})];this.go=word('꺼져',300,428,206,1.14);this.help=[...word('구해',142,262,240,1.14),...word('ㅈ',142+240*2.28,262,240)];this.last=word('줘',142+240*2.28,262,240);this.pen={x:PW/2,y:PH/2,down:1};this.draw({})}
 /** shares of every piece of writing; answers with the place of the pen */
 draw({ring=0,go=0,help=0,wet=0}){const g=this.g;g.globalAlpha=1;g.drawImage(this.base,0,0);const red='#a31712';let q=null;if(ring>0)q=write(g,this.ring,ring,6,red);
  if(go>0){const w=write(g,this.go,go,11,'#b01410');if(!help)q=w}
  if(help>0)q=write(g,this.help,help,11,red);
  if(wet>0){write(g,this.help,1,17,'#6d0a08');write(g,this.last,1,19,'#6d0a08');write(g,this.help,1,10,'#8f0f0b');write(g,this.last,1,11,'#8f0f0b');for(let i=0;i<9;i++){const x=190+i*74+Math.sin(i*5)*20,l=60+90*Math.abs(Math.sin(i*2.3));g.strokeStyle='#7a0c09';g.lineWidth=5+3*Math.sin(i);g.lineCap='round';g.beginPath();g.moveTo(x,486);g.lineTo(x+3,486+l);g.stroke()}}
  if(q)this.pen=q;this.t.needsUpdate=true;return this.pen}
 /** pen point in the world */
 tip(o){const q=this.pen,[x,z]=at((q.x/PW-.5)*WX+.0,(q.y/PH-.5)*WZ);return o.set(x,TB.h+.004+(1-q.down)*.012,z)}}
// ---- small things on the table, made on the spot
const lam=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),std=(c,r=.5,o={})=>new T.MeshStandardMaterial({color:c,roughness:r,...o}),M=(g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;return o};
function lampMesh(){const g=new T.Group(),m=std(0x2f6b5a,.4),d=std(0x2a2c2f,.5);g.add(M(new T.CylinderGeometry(.075,.085,.022,24),m,0,.011,0));const a=M(new T.CylinderGeometry(.008,.008,.30,8),d,0,.165,0);a.rotation.z=.18;a.position.x=-.026;g.add(a);const s=M(new T.CylinderGeometry(.034,.088,.105,24,1,true),std(0x2f6b5a,.4,{side:T.DoubleSide}),-.10,.335,0);s.rotation.z=-.42;g.add(s);const b=new T.Mesh(new T.SphereGeometry(.027,14,10),new T.MeshBasicMaterial({color:0x222222}));b.position.set(-.112,.312,0);g.add(b);g.bulb=b;return g}
function candleMesh(){const g=new T.Group();g.add(M(new T.CylinderGeometry(.017,.019,.085,16),std(0xe9e0cc,.55,{emissive:0x3b3022}),0,.0425,0));g.add(M(new T.CylinderGeometry(.034,.030,.008,18),std(0x9a9da0,.35,{metalness:.6}),0,.004,0));const w=M(new T.CylinderGeometry(.0014,.0014,.012,5),std(0x1c1712,.9),0,.090,0);g.add(w);const c=document.createElement('canvas');c.width=64;c.height=128;const q=c.getContext('2d'),G=q.createRadialGradient(32,84,2,32,74,46);G.addColorStop(0,'rgba(255,252,232,1)');G.addColorStop(.25,'rgba(255,214,120,.95)');G.addColorStop(.6,'rgba(255,140,40,.45)');G.addColorStop(1,'rgba(255,100,20,0)');q.fillStyle=G;q.save();q.beginPath();q.moveTo(32,6);q.bezierCurveTo(54,58,52,112,32,118);q.bezierCurveTo(12,112,10,58,32,6);q.fill();q.restore();const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const f=new T.Sprite(new T.SpriteMaterial({map:t,blending:T.AdditiveBlending,depthWrite:false,transparent:true,fog:false}));f.scale.set(.026,.055,1);f.position.set(0,.116,0);f.visible=false;g.add(f);g.flame=f;return g}
function phoneMesh(){const g=new T.Group();g.add(M(new T.BoxGeometry(.072,.009,.148),std(0x15171a,.3)));const s=new T.Mesh(new T.PlaneGeometry(.064,.136).rotateX(-PI/2),new T.MeshBasicMaterial({color:0x07090b}));s.position.y=.0052;g.add(s);g.scr=s;return g}
/** dark red marks: a hand that was pulled away over the wood. No wound is ever shown */
function stainTex(kind){const c=document.createElement('canvas');c.width=512;c.height=512;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,512,512);let s=kind*77+5;const r=()=>(s=s*16807%2147483647)/2147483647;const dab=(x,y,a,b,t,al)=>{g.save();g.translate(x,y);g.rotate(t);g.scale(a,b);const G=g.createRadialGradient(0,0,.1,0,0,1);G.addColorStop(0,`rgba(112,8,7,${al})`);G.addColorStop(.72,`rgba(128,11,9,${al*.95})`);G.addColorStop(1,'rgba(150,20,16,0)');g.fillStyle=G;g.fillRect(-1,-1,2,2);g.restore()};
 const hand=(x,y,k,t,al)=>{g.save();g.translate(x,y);g.rotate(t);g.scale(k,k);dab(1,4,27,30,0,al);dab(-9,20,17,16,.3,al*.8);[[-17,-24,11],[-1,-29,11],[14,-26,11],[25,-16,9]].forEach(([a,b,q])=>dab(a,b,q,q*1.1,0,al*.9));[[-22,-60,-.17,23,8],[-3,-70,-.03,27,8.4],[16,-64,.11,24,8],[33,-46,.30,18,7]].forEach(([a,b,q,l,w])=>{dab(a,b,w,l,q,al*.92);dab(a+Math.sin(q)*l*.62,b-l*.62,w*1.12,l*.36,q,al*.8)});dab(-37,-14,8.6,23,-.92,al*.92);g.restore()};
 if(kind===0){for(let i=0;i<5;i++){const x=196+i*27;for(let y=130;y<470;y+=5){const k=(y-130)/340;dab(x+Math.sin(y*.02+i)*7+k*(i-2)*7,y,7.5*(1-k*.45),8,0,(.62-k*.50)*(.55+.45*r()))}}hand(250,130,1.5,.06,.86);for(let i=0;i<26;i++)dab(256+(r()-.5)*330,240+(r()-.5)*380,2+r()*5,2+r()*5,0,.55)}
 else if(kind===1){for(let y=30;y<490;y+=6){const k=y/490;for(let i=0;i<4;i++)dab(256+Math.sin(y*.012)*34+(i-1.5)*30*(1+.3*Math.sin(y*.03+i)),y,15+8*r(),9,0,(.60-k*.42)*(.3+.7*r()))}hand(214,84,1.35,-.32,.8);hand(318,150,1.3,.38,.72)}
 else if(kind===3){for(let y=12;y<500;y+=5){const k=y/500,f=Math.min(1,Math.min(k,1-k)*7);for(let i=0;i<4;i++)dab(256+Math.sin(y*.011+1)*30+(i-1.5)*34*(1+.25*Math.sin(y*.021+i)),y,13+7*r(),8,0,.52*f*(1-k*.55)*(r()>.10?.35+.65*r():0))}for(let i=0;i<18;i++)dab(256+(r()-.5)*300,r()*500,2+r()*6,2+r()*6,0,.5)}
 else{for(let i=0;i<46;i++){const a=r()*6.28,l=r()**1.7*210;dab(256+Math.cos(a)*l,256+Math.sin(a)*l,3+r()*13*(1-l/300),3+r()*11*(1-l/300),a,.62)}dab(256,256,74,60,.4,.80);dab(292,286,44,50,.9,.74)}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t}
const stain=(kind,w,h,x,y,z,r)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h).rotateX(-PI/2),new T.MeshBasicMaterial({map:stainTex(kind),transparent:true,depthWrite:false,toneMapped:false,fog:false,blending:T.CustomBlending,blendEquation:T.AddEquation,blendSrc:T.ZeroFactor,blendDst:T.SrcColorFactor,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3}));m.position.set(x,y,z);m.rotation.y=r;m.renderOrder=2;return m};
// ---- one child
const v1=V(),v2=V(),v3=V(),v4=V(),q1=new T.Quaternion(),q2=new T.Quaternion();
/** bends shoulder and elbow so that the wrist comes to a point of the world */
export function reach(a,s,t,w,out){const P=a.b[B['arm'+s]],F=a.b[B['fore'+s]],H=a.b[B['hand'+s]],k=a.root.scale.x,l1=F.position.length()*k,l2=H.position.length()*k;
 P.parent.updateWorldMatrix(true,false);P.updateMatrixWorld(true);const o=P.getWorldPosition(v1),d=v2.copy(t).sub(o),D=Math.max(.06,Math.min(d.length(),(l1+l2)*.992));d.normalize();const c=(l1*l1+D*D-l2*l2)/(2*l1*D),sn=Math.sqrt(Math.max(0,1-c*c)),p=v3.copy(out).addScaledVector(d,-out.dot(d)).normalize(),e=v4.copy(d).multiplyScalar(c).addScaledVector(p,sn).normalize();
 P.parent.getWorldQuaternion(q1).invert();q2.setFromUnitVectors(v2.copy(F.position).normalize(),e.applyQuaternion(q1));P.quaternion.slerp(q2,w);P.updateMatrixWorld(true);
 F.getWorldPosition(v1);v2.copy(t).sub(v1).normalize();P.getWorldQuaternion(q1).invert();v2.applyQuaternion(q1);q2.setFromUnitVectors(v3.copy(H.position).normalize(),v2);F.quaternion.slerp(q2,w);F.updateMatrixWorld(true)}
/** turns the hand: fingers point along f, thumb = where the thumb goes */
const mt4=new T.Matrix4(),hx=V(),hy=V(),hz=V();export function grip(a,s,f,thumb,w){const H=a.b[B['hand'+s]];hy.copy(f).normalize().negate();hz.copy(thumb).addScaledVector(hy,-thumb.dot(hy)).normalize();hx.crossVectors(hy,hz);mt4.makeBasis(hx,hy,hz);H.parent.getWorldQuaternion(q1).invert();q2.setFromRotationMatrix(mt4).premultiply(q1);H.quaternion.slerp(q2,w);H.updateMatrixWorld(true)}
class Kid{
 constructor(a,i,name,col,v){this.a=a;this.i=i;this.name=name;this.col=col;this.v=v;this.st='idle';this.sp=0;this.lean=0;this.gl=0;this.hR=null;this.hL=null;this.wR=this.wL=0;this.at=null;this.yaw=this.pit=0;this.y=0;this.k=0;this.jolt=0;this.sway=Math.random()*9;this.bag=null;for(const n in a.part)if(/^b_/.test(n))this.back=a.part[n]}
 put(x,z,r){this.a.root.position.set(x,this.y,z);this.a.root.rotation.y=r;this.probe();return this}
 probe(){const p=this.a.root.position;for(const k in this.a.mats)if(this.a.mats[k].userData.P)setProbe(this.a.mats[k],p.x,p.y,p.z,1.5)}
 /** walks along points, then sits down */
 walk(pts,sp=1.05){this.path=pts.map(q=>[...q]);this.v0=sp;this.st='walk';return this}
 seat(){const s=SEAT[this.i];this.st='sit';this.sp=0;this.path=null;this.put(s.p[0],s.p[1],s.r)}
 look(o){this.at=o;return this}
 mood(n,o){this.a.face&&this.a.face.mood(n,o);return this}
 update(dt,t){const a=this.a,p=a.root.position;if(this.path){const n=this.path[0];if(!n){this.path=null;this.st=this.then||'sit';this.sp=0;const s=SEAT[this.i];S.chair({x:p.x,y:0,z:p.z});this.sitT=0;this.from=[p.x,p.z,a.root.rotation.y]}else{const dx=n[0]-p.x,dz=n[1]-p.z,l=Math.hypot(dx,dz);if(l<.12)this.path.shift();else{const r=Math.atan2(dx,dz);a.root.rotation.y+=wrap(r-a.root.rotation.y)*Math.min(1,dt*7);const k=Math.min(l,this.v0*dt);p.x+=dx/l*k;p.z+=dz/l*k;this.sp=this.v0;this.stp=(this.stp||0)+k;if(this.stp>.62){this.stp=0;S.step({x:p.x,y:0,z:p.z},.34);this.probe()}}}}
  if(this.sitT!=null){this.sitT+=dt/.55;const s=SEAT[this.i],k=sm(this.sitT),f=this.from;p.x=mix(f[0],s.p[0],k);p.z=mix(f[1],s.p[1],k);a.root.rotation.y=f[2]+wrap(s.r-f[2])*k;if(this.sitT>=1){this.sitT=null;this.probe()}}
  this.lean+=(this.gl-this.lean)*Math.min(1,dt*3.2);this.jolt=Math.max(0,this.jolt-dt*1.5);
  human(a,dt,this.st,this.sp,{y:-.34,lean:this.lean-this.jolt*.75,k:this.st==='sit'?6:0,aim:this.lit&&this.st!=='sit'?-.10:null});const b=a.b;b[B.chest].rotation.x+=Math.sin(t*1.5+this.sway)*.012;b[B.chest].rotation.y+=(this.tw||0);
  if(this.laugh>0){this.laugh-=dt;const q=Math.sin(t*21)*.035*Math.min(1,this.laugh*2);b[B.chest].rotation.x+=q-.10;b[B.head].rotation.x+=q*1.4-.16}
  if(this.no>0){this.no-=dt;b[B.head].rotation.y+=Math.sin(t*11)*.26*Math.min(1,this.no*2)}
  a.root.updateMatrixWorld(true);let ty=0,tp=0;if(this.at){const g=typeof this.at==='function'?this.at():this.at.a?this.at.a.b[B.head].getWorldPosition(v3).add(v2.set(0,.07,0)):this.at;const h=b[B.head].getWorldPosition(v1);h.y+=.07;const dx=g.x-h.x,dz=g.z-h.z;ty=Math.max(-1.15,Math.min(1.15,wrap(Math.atan2(dx,dz)-a.root.rotation.y)));tp=Math.max(-.5,Math.min(this.bow??.46,-Math.atan2(g.y-h.y,Math.hypot(dx,dz))))}
  this.yaw+=(ty-this.yaw)*Math.min(1,dt*(this.fast||5));this.pit+=(tp-this.pit)*Math.min(1,dt*(this.fast||5));const lx=this.st==='sit'?this.lean*.45+.28:0;b[B.neck].rotation.y+=this.yaw*.38;b[B.head].rotation.y+=this.yaw*.62;b[B.neck].rotation.x+=(this.pit-lx)*.35;b[B.head].rotation.x+=(this.pit-lx)*.65;a.root.updateMatrixWorld(true);
  if(a.face)a.face.look(Math.max(-1,Math.min(1,(ty-this.yaw)*2.2)),-(this.dn||0));
  const R=a.root.rotation.y,ox=Math.cos(R),oz=-Math.sin(R);this.wR+=((this.hR?1:0)-this.wR)*Math.min(1,dt*6);this.wL+=((this.hL?1:0)-this.wL)*Math.min(1,dt*6);if(this.hR)this.lR=typeof this.hR==='function'?this.hR():this.hR;if(this.hL)this.lL=typeof this.hL==='function'?this.hL():this.hL;
  const fx=Math.sin(R),fz=Math.cos(R);
  if(this.wR>.01&&this.lR){reach(a,'R',this.lR,sm(this.wR),V(-ox*.55,-1,-oz*.55));if(this.pen)grip(a,'R',v1.copy(this.pen).sub(this.lR).setY(-.045),V(0,1,0),sm(this.wR));else grip(a,'R',V(fx-ox*-.25,-.30,fz-oz*-.25),V(ox,0,oz),sm(this.wR)*.8)}
  if(this.wL>.01&&this.lL){reach(a,'L',this.lL,sm(this.wL),V(ox*.55,-1,oz*.55));grip(a,'L',V(fx-ox*.35,this.up?.45:-.05,fz-oz*.35),V(-ox,0,-oz),sm(this.wL)*.95)}}
 wrist(s,o){return this.a.b[B['hand'+s]].getWorldPosition(o)}}
// ---- the whole opening. c = what the game lends: scene, cam, draw, torch, tbeam, mesh, save, lit, me, G, W
export async function opening(c){const{scene,cam,draw,torch,save,G}=c,sex=save.look.sex==='boy'?'m':'g',set=G.after=new T.Group();scene.add(set);let skip=false,T0=0,Y=null,big=null;const len=id=>(LN[id]||LN[id+sex]||[0,2])[1];
 const next=()=>new Promise(r=>{if(G.manual){G.pump=dt=>{G.pump=null;r(dt)};return}const l=performance.now();requestAnimationFrame(()=>r(Math.min(.05,(performance.now()-l)/1000||.016)))});
 // ---- friends
 const F=[{sex:'girl',hair:'long',bangs:'see',hairColor:'#2b2020',top:'uniform',topColor:['#343c5a','#7b2436'],bottom:'uskirt',bottomColor:['#1f2740','#5d638a'],shoes:'sneakers',shoesColor:['#e8e4de','#e8e4de'],bag:'basic',bagColor:['#7a3040','#8d4452']},{sex:'boy',hair:'s1',bangs:'full',hairColor:'#241d1c',top:'uniform2',topColor:['#272c42','#2f5a4c'],bottom:'slacks',bottomColor:['#3c3e43','#e8e4de'],shoes:'sneakers',shoesColor:['#8a2f2a','#3b3d42'],bag:'basic',bagColor:['#2f4a5e','#3f5f74']},{sex:'girl',hair:'bob',bangs:'full',hairColor:'#5a3826',top:'uniform3',topColor:['#272c42','#a5283a'],bottom:'uskirt',bottomColor:['#1f2740','#5d638a'],shoes:'sneakers',shoesColor:['#3b3d42','#e8e4de'],bag:'basic',bagColor:['#b08a3a','#c49c4a']}];
 const load=Promise.all([import('./yard.js'),...F.map(l=>avatar(l).then(c.lit))]);
 const spot=new T.SpotLight(0xffd3a0,0,7.5,1.22,.75,1.35);spot.castShadow=true;spot.shadow.mapSize.set(1024,1024);spot.shadow.camera.near=.05;spot.shadow.bias=-.0012;spot.shadow.normalBias=.012;spot.shadow.radius=3;const fill=new T.PointLight(0xffb676,0,4.6,1.5),fire=new T.PointLight(0xff9a45,0,4.2,1.6);
 const flat=c.flat;                                            // the first picture hides the loading
 UI.show('hud',0);UI.bars(1);UI.skip(()=>skip=true);
 const pose=(p,q,f,r=0)=>{cam.position.set(...p);if(cam.fov!==f){cam.fov=f;cam.updateProjectionMatrix()}cam.up.set(0,1,0);cam.lookAt(...q);if(r)cam.rotateZ(r)};
 let kids=[],step=()=>{},view=()=>draw(scene,cam);
 /** one picture: length, camera(share, seconds), things that happen at a time */
 const shot=async(sec,cf,ev=[],tick)=>{let t=0;const e=[...ev].sort((a,b)=>a[0]-b[0]);while(t<sec&&!skip){while(e.length&&e[0][0]<=t)e.shift()[1]();const dt=await next();t+=dt;T0+=dt;step(dt);tick&&tick(t,dt,Math.min(1,t/sec));const[p,q,f,r]=cf(Math.min(1,t/sec),t);pose(p,q,f,r);view()}};
 const cap=t=>UI.sub(t,0),off=()=>UI.sub(''),say=(k,text,id,o={})=>{const s=len(id);cap(`<i style="color:${k.col}">${k.name}</i>${text}`);A.line(LN[id]?id:id+sex,{g:o.g||1.15,p:o.p||null,ref:14});if(!o.quiet&&k.a.face)k.a.face.say(s*.92)};
 // ================= 1. the school from outside
 A.music('');await A.ready(['voice','creak'],3500);Y=c.yard||buildYard();c.compile&&await c.compile(Y.scene);view=()=>draw(Y.scene,cam);step=dt=>Y.update(dt,cam,1);A.music('explore',.75,2.5);const f0=UI.fade(0,1800);
 await shot(9.4,k=>{const e=sm(k);return[[mix(-2.8,-.9,e),mix(1.55,2.5,e),mix(47,29,e)],[mix(1.2,-9.5,sm((k-.30)/.7)),mix(9.4,4.6,sm((k-.25)/.75)),0],mix(46,38,e)]},[[1.2,()=>S.gust(.9)],[1.6,()=>cap('12월 24일 밤 11시 40분')],[4.6,()=>cap('달그늘 초등학교. 아무도 없어야 할 시간')],[5.4,()=>S.gust(.7)],[8.3,off]]);await f0;
 await UI.fade(1,skip?200:900);
 // ================= 2. the library is empty, then somebody whispers
 const got=await load,[a,b,d]=got.slice(1),me=c.me();const N_=save.friends,P_=new Kid(me,0,save.name,'#e9dfb8',sex),A_=new Kid(a,1,N_[0],'#f0a9b6','a'),B_=new Kid(b,2,N_[1],'#8fc7e8','b'),C_=new Kid(d,3,N_[2],'#f2c879','c');kids=[P_,A_,B_,C_];
 const mt=V(TB.x,TB.h,TB.z),pen=new T.Group();{pen.add(M(new T.CylinderGeometry(.0052,.0052,.118,12),std(0x9c1713,.35),0,.079,0),M(new T.CylinderGeometry(.0052,.0012,.020,12),std(0xd8d2c4,.4),0,.010,0),M(new T.CylinderGeometry(.0056,.0056,.012,12),std(0x5d0d0a,.4),0,.142,0))}
 const paper=new Paper(),lamp=lampMesh(),candle=candleMesh(),phone=phoneMesh();paper.m.rotation.y=TB.r;const put=(o,lx,lz,y=0,r=0)=>{const[x,z]=at(lx,lz);o.position.set(x,TB.h+y,z);o.rotation.y=TB.r+r;set.add(o);return o};put(paper.m,0,0,.002);put(lamp,.80,-.0,0,0);put(candle,-.36,-.02);put(phone,-.62,.12,.005,.5);put(pen,.20,.12);pen.rotation.set(0,.8,PI/2);pen.position.y+=.006;for(const o of[paper.m,candle,phone,pen])o.visible=false;for(const o of[paper.m,lamp,candle,phone,pen])o.traverse(m=>{const q=m.material;if(!q||q.isMeshBasicMaterial||q.isSpriteMaterial||q.userData.P)return;probeLit(q);setProbe(q,TB.x,TB.h+.1,TB.z,1.2)});
 const stools=SEAT.map(s=>{const m=c.mesh(e=>{e.cyl(0,.42,0,.17,.04,[.5,.33,.2],14,'wood');for(const q of[.8,2.4,3.9,5.5])e.rod([Math.sin(q)*.17,0,Math.cos(q)*.17],[Math.sin(q)*.1,.42,Math.cos(q)*.1],.014,[.34,.35,.37])});m.position.set(s.p[0],0,s.p[1]);m.rotation.y=s.r;setProbe(m.material,s.p[0],0,s.p[1],1.4);set.add(m);return m});
 // school bags that can be put down
 kids.forEach((k,i)=>{if(!k.back)return;const g=k.back.geometry;g.computeBoundingBox();const bb=g.boundingBox,m=new T.Mesh(g,k.back.material);m.castShadow=m.receiveShadow=true;m.position.set(-(bb.min.x+bb.max.x)/2,-(bb.min.y+bb.max.y)/2,-(bb.min.z+bb.max.z)/2);const o=new T.Group();o.add(m);o.visible=false;o.hh=(bb.max.y-bb.min.y)/2;o.mid=V((bb.min.x+bb.max.x)/2,(bb.min.y+bb.max.y)/2,(bb.min.z+bb.max.z)/2);set.add(o);k.bag=o});
 const drop=k=>{if(!k.bag||k.dt!=null||k.bag.visible)return;const s=SEAT[k.i],sd=k.i===0||k.i===3?1:-1,ex=at(sd*.80,(k.i<2?1:-1)*.86);k.dt=0;k.to=V(ex[0],k.bag.hh*.94,ex[1]);k.fr=k.a.root.localToWorld(k.bag.mid.clone());k.back.visible=false;k.bag.visible=true;S.zip({x:s.p[0],y:0,z:s.p[1]})};
 kids.forEach(k=>{scene.add(k.a.root);k.a.root.visible=true;k.mood('calm');for(const n in k.a.mats)k.a.mats[n].needsUpdate=false});
 scene.add(spot,spot.target,fill,fire);let lampOn=0,flame=0,flick=()=>1,wind=0,penOn=false,handsOn=false,torchOn=true;const glowS=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,1,32,32,32);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.18,'rgba(226,238,255,.55)');q.addColorStop(1,'rgba(180,205,255,0)');g.fillStyle=q;g.fillRect(0,0,64,64);const s=new T.Sprite(new T.SpriteMaterial({map:new T.CanvasTexture(c),blending:T.AdditiveBlending,transparent:true,depthWrite:false,fog:false}));s.scale.set(.55,.55,1);s.visible=false;set.add(s);return s})();const tip=V(),pj={ring:0,go:0,help:0,wet:0};let penF=0;
 const lampP=()=>{const q=lamp.bulb.getWorldPosition(v1);return q};
 step=dt=>{for(const k of kids)if(k.a.root.visible){k.update(dt,T0);if(k.dt!=null){k.dt+=dt/.75;const e=sm(k.dt),o=k.bag;o.position.lerpVectors(k.fr,k.to,e);o.position.y+=Math.sin(e*PI)*.10;o.rotation.set(-.42*e,k.a.root.rotation.y+e*.6,0);if(k.dt>=1){k.dt=null;S.bagdown(k.to)}}}
  const f=lampOn*flick(T0);lampP();spot.position.copy(v1);spot.target.position.set(mt.x,.55,mt.z);spot.intensity=2.1*f;fill.position.set(v1.x,v1.y+.16,v1.z);fill.intensity=.55*f;lamp.bulb.material.color.setRGB(.10+1.0*f,.10+.86*f,.10+.62*f);
  const w=1+.10*Math.sin(T0*9)+.07*Math.sin(T0*23.7)-wind*.35*Math.abs(Math.sin(T0*17));candle.flame.visible=flame>.02;candle.flame.scale.set(.026*(1+wind*.4),.055*w*flame,1);candle.flame.position.x=Math.sin(T0*7)*.0012+wind*.012*Math.sin(T0*13);candle.getWorldPosition(v2);fire.position.set(v2.x,v2.y+.14,v2.z);fire.intensity=.60*flame*w;
  if(penOn){penF=paper.tip(tip);pen.position.copy(tip);pen.rotation.set(.12+Math.sin(T0*2.1)*.04,TB.r,-.16+Math.cos(T0*1.7)*.05)}
  if(torchOn){const k=A_,h=k.wrist('R',v3),R=k.a.root.rotation.y;torch.position.set(h.x+Math.sin(R)*.10,h.y+.02,h.z+Math.cos(R)*.10);const sw=R+Math.sin(T0*.9)*.34;torch.target.position.set(torch.position.x+Math.sin(sw)*6,torch.position.y-.55+Math.sin(T0*1.3)*.45,torch.position.z+Math.cos(sw)*6);torch.intensity=5.5;torch.shadow.autoUpdate=true;glowS.visible=true;glowS.position.copy(torch.position)}else{torch.intensity=0;glowS.visible=false}};
 view=()=>draw(scene,cam);
 // they come in one behind the other through the hall
 const door=[[11.9,28.4],[11.3,25.0],[9.3,20.7]],way=(k,last)=>[...door.map(([x,z],i)=>[x+(k%2?.30:-.24)*(i<2?1:.5),z+(k%3)*.18]),...last];
 A_.put(12.4,31.0,PI+.15).walk(way(0,[at(-.9,1.75),at(-.30,1.02)]),1.22);C_.put(12.9,31.6,PI+.15).walk(way(1,[at(1.85,.8),at(1.5,-.9),at(.30,-1.02)]),1.26);P_.put(12.2,31.8,PI+.15).walk(way(2,[at(1.0,1.6),at(.30,1.02)]),1.22);B_.put(12.7,32.0,PI+.15).walk(way(3,[at(2.0,.5),at(1.6,-1.15),at(-.30,-1.06)]),1.34);
 [A_,C_,P_,B_].forEach(k=>{const p=k.path;k.path=null;k.st='idle';k.a.root.visible=false;k.go=()=>{k.path=p;k.st='walk';k.a.root.visible=true}});for(const k of kids)k.hR=null;A_.lit=1;if(!A_.a.phone){}
 const bg=amb.value.clone();gain.value=1.25;amb.value.multiplyScalar(1.7);for(const k of kids)k.a.root.visible=true;c.compile&&await c.compile(scene);for(const k of kids)k.a.root.visible=false;A.listen({x:7.4,y:1.3,z:19.6},.35);A.music('night',.42,3);UI.fade(0,1500);torchOn=false;
 const T1=5.2,TA=len('a1');
 await shot(T1+TA+.3,(k,t)=>{const e=sm(k);return[[mix(7.0,7.5,e),mix(1.28,1.18,e),mix(18.6,19.7,e)],[mix(11.0,11.5,e),mix(1.35,1.22,e),28],mix(46,38,e)]},[[1.0,()=>S.whisper({x:11,y:1,z:27},.7)],[1.5,()=>cap('어디선가 속삭이는 소리가 들린다')],[2.5,()=>S.whisper({x:12,y:1,z:28},.6)],[4.4,()=>off()],[4.2,()=>{torchOn=true;A_.go()}],[T1,()=>say(A_,'아, 조용히 좀 해! 경비 아저씨한테 들키겠다.','a1',{p:{x:11.6,y:1.2,z:27}})],[T1+1.3,()=>C_.go()],[T1+2.9,()=>P_.go()]]);
 await shot(len('c1')+len('b1')+1.3,(k,t)=>[[mix(7.5,7.35,k),mix(1.18,1.22,k),mix(19.7,19.45,k)],[mix(11.4,10.3,sm(k)),mix(1.18,1.05,k),mix(27.4,24.4,sm(k))],mix(38,41,k)],[[.05,()=>say(C_,'저번에 하영이가 해 봤는데, 엄청 무서웠대.','c1',{p:{x:10.8,y:1.2,z:25}})],[.5,()=>B_.go()],[len('c1')+.45,()=>{B_.mood('smile');say(B_,'ㅋㅋㅋ 지렸다던데?','b1',{p:{x:11.4,y:1.2,z:26}})}]]);
 // ================= 3. they sit down and unpack
 const mid=()=>v4.set(mt.x,.98,mt.z).clone();for(const k of kids)k.look(mid);
 await shot(len('p1')+2.2,k=>[[mix(7.9,7.4,k),1.50,mix(14.6,14.5,k)],[mix(6.6,5.6,k),.92,mix(19.4,18.6,k)],mix(43,40,k)],[[.5,()=>{P_.mood('smile');say(P_,'재밌겠다. 빨리 해 보자!','p1')}]]);
 {let t=0,go=true;const tick=dt=>{for(const k of kids)if(!k.path&&k.sitT==null&&k.st==='sit'){k.w8=(k.w8||0)+dt;if(k.w8>.2)drop(k)}if(kids.every(k=>k.w8>1.1))t+=dt};const cf=q=>[[mix(7.4,6.35,sm(q)),mix(1.50,1.30,q),mix(14.5,14.75,q)],[mix(5.6,4.1,sm(q)),mix(.92,.76,q),mix(18.6,17.1,sm(q))],mix(40,37,q)];off();let q=0;while(go&&!skip&&q<14){const dt=await next();q+=dt;T0+=dt;step(dt);tick(dt);const[p_,q_,f_]=cf(Math.min(1,q/7));pose(p_,q_,f_);view();if(t>.4)go=false}}
 if(skip)return finish();
 for(const k of kids){if(k.path||k.sitT!=null){k.path=null;k.sitT=null;k.seat()}drop(k);k.gl=-.16;k.bow=.30}
 // cameras: over the table towards one face, or beside the head
 const LS=[[1,1],[-1,1],[-1,-1],[1,-1]],near=(k,back=.12,side=.42,h=.26,f=34,dy=-.055)=>{const[sx,sz]=LS[k.i],[x,z]=at(sx*side,-sz*back),q=k.a.b[B.head].getWorldPosition(V());return[[x,TB.h+h,z],[q.x,q.y+.075+dy,q.z],f]};
 const face=(k,dist,side,up=.02,f=30)=>{const h=k.a.b[B.head].getWorldPosition(V());h.y+=.075;const r=k.a.root.rotation.y+side;return[[h.x+Math.sin(r)*dist,h.y+up,h.z+Math.cos(r)*dist],[h.x,h.y-.02,h.z],f]};
 const hold=(k,s,o,lx,lz,y=.10)=>{const[x,z]=at(lx,lz),g=V(x,TB.h+y,z);k['h'+s]=()=>g},rest=(k,s=1)=>{const[sx,sz]=LS[k.i],q=at(sx*.40,sz*.36),g=V(q[0],TB.h+.022,q[1]);k.hL=s?()=>g:null};
 // the lamp
 hold(C_,'R',0,.74,-.10,.10);A_.lit=0;
 await shot(len('b2')+1.6,k=>{const[x,z]=at(mix(2.05,1.9,k),mix(-1.05,-.95,k));return[[x,1.30,z],[mt.x,.90,mt.z],mix(35,32,k)]},[[.2,()=>{kids.forEach(k=>k.look(B_));B_.look(A_);say(B_,'큰 불은 켜지 마. 스탠드만 켜.','b2')}],[len('b2')+.35,()=>{S.light();lampOn=1;torchOn=false;C_.hR=null;kids.forEach(k=>{k.look(mid);k.probe()})}]]);
 // candle, paper, red pen
 candle.visible=true;hold(C_,'R',candle,-.24,-.16,.12);
 await shot(len('c2')+1.3,(k,t)=>{const[x,z]=at(mix(.02,.0,k),mix(1.62,1.54,k));const q=C_.a.b[B.head].getWorldPosition(V());return[[x,1.34,z],[mix(q.x,mt.x,.55),.98,mix(q.z,mt.z,.55)],mix(33,30,k)]},[[.1,()=>S.zip(mt)],[.35,()=>{C_.look(P_);say(C_,'초는 내가 가져왔어.','c2')}]],(t)=>{const e=sm(t/.9),[x,z]=at(-.36,-.02),w=C_.wrist('R',v3);candle.position.set(mix(w.x,x,e),mix(w.y-.05,TB.h,e),mix(w.z,z,e));if(t>1.0)C_.hR=null});
 paper.m.visible=true;pen.visible=true;hold(A_,'R',paper,.08,.17,.06);hold(A_,'L',paper,-.18,.17,.05);
 await shot(len('a2')+1.0,(k)=>{const[x,z]=at(.42,-1.02);const q=A_.a.b[B.head].getWorldPosition(V());return[[x,1.24,z],[mix(mt.x,q.x,.55),.90,mix(mt.z,q.z,.55)],mix(35,31,k)]},[[.1,()=>S.paper(mt)],[.4,()=>{A_.look(P_);say(A_,'종이랑 빨간 펜. 꼭 빨간색이어야 한대.','a2')}]],t=>{const e=sm(t/.8),[x,z]=at(0,mix(.42,0,e));paper.m.position.set(x,TB.h+.002+(1-e)*.05,z);if(t>1.4)A_.hL=A_.hR=null});
 phone.visible=true;
 await shot(len('b3')+len('a3')+1.3,k=>{const[x,z]=at(-1.75,.05);return[[x,1.10,z],[mix(mt.x,TB.x-.35,.35),.88,mt.z],mix(38,34,k)]},[[.2,()=>{B_.look(()=>phone.getWorldPosition(v4).clone());B_.mood('doubt');say(B_,'그 휴대폰은 뭐야?','b3')}],[len('b3')+.45,()=>{A_.look(B_);B_.look(A_);say(A_,'분실물 상자에 있던 거. 주인이 없대.','a3')}]]);
 // the match
 kids.forEach(k=>k.look(()=>candle.getWorldPosition(v4).add(v2.set(0,.12,0)).clone()));hold(P_,'R',candle,-.24,.10,.13);
 await shot(len('p2')+2.4,k=>{const[x,z]=at(-.98,.16);return[[x,TB.h+.24,z],[mix(candle.position.x,mt.x,.4),TB.h+.15,mix(candle.position.z,mt.z,.4)],mix(34,29,k)]},[[.2,()=>{say(P_,'불 붙인다.','p2')}],[len('p2')+.35,()=>S.match()],[len('p2')+1.5,()=>P_.hR=null]],(t)=>{flame=sm((t-len('p2')-.6)/.7)});
 await shot(len('a4')+.9,k=>near(A_,mix(.20,.12,k),.12,.27,33),[[.2,()=>{A_.mood('tense');A_.look(P_);say(A_,'명심해. 끝날 때까지, 절대로 손 놓으면 안 돼.','a4')}]]);
 // ================= 4. the pen game
 A.music('ritual',.95,1.6);off();penOn=true;const around=k=>{const r=k.a.root.rotation.y;k.pen=tip;return()=>v4.set(tip.x-Math.sin(r)*.090+Math.cos(r)*.004,tip.y+.052+(k.i%2)*.030+(k.i>1?.014:0),tip.z-Math.cos(r)*.090-Math.sin(r)*.004).clone()},pens=()=>{kids.forEach(k=>{k.gl=.12;k.hR=around(k);rest(k);k.look(()=>v4.set(tip.x,tip.y+.05,tip.z).clone());k.mood('calm');k.bow=.40;k.dn=0})};
 paper.draw(pj);pens();
 const over=(k,h0=1.60,h1=1.42,f=38,lx=0)=>{const[x,z]=at(lx,.17);return[[x,mix(h0,h1,k),z],[mt.x+lx*.5,TB.h,mt.z-.015],f]},all=(t,id)=>{const s=len(id);cap(t);A.line(id+sex,{g:1.2});for(const k of[P_,A_,C_])k.a.face.say(s*.9)};
 await shot(2.2,k=>{const[x,z]=at(mix(-1.5,-1.4,k),mix(1.25,1.15,k));return[[x,1.24,z],[mt.x,.88,mt.z],mix(37,34,k)]},[[.1,()=>S.paper(mt)]]);
 await shot(len('all1')+.6,k=>over(k,1.72,1.56),[[.3,()=>all('분신사바, 분신사바. 오셨으면 동그라미를 그려 주세요.','all1')]],t=>{pj.ring=Math.max(.001,sm((t-len('all1')*.45)/6)*.30);paper.draw(pj)});
 await shot(3.8,k=>{const[x,z]=at(mix(.60,.50,k),mix(.02,.0,k));return[[x,TB.h+mix(.34,.27,k),z],[mix(mt.x,tip.x,.6),TB.h+.03,mix(mt.z,tip.z,.6)],mix(36,31,k)]},[[0,off],[.1,()=>S.scratch(mt,3.2)]],(t,dt,k)=>{pj.ring=mix(.30,1,sm(k));paper.draw(pj)});
 await shot(len('c3')+.7,k=>near(C_,mix(.16,.06,k),.40,.24,33),[[.05,()=>{C_.mood('scared');C_.bow=-.10;C_.dn=1.1;C_.gl=.0;say(C_,'움직인다. 진짜 움직여!','c3')}]]);
 // somebody pushes
 await shot(2.4,k=>over(k,1.18,1.05,36),[[0,off],[.05,()=>S.scratch(mt,1.2)]],(t)=>{pj.go=Math.max(.001,Math.min(1,t/1.15));paper.draw(pj)});
 await shot(1.7,k=>{const[x,z]=at(mix(-.02,.0,k),mix(-.98,-1.06,k));return[[x,1.22,z],[at(0,.5)[0],1.10,at(0,.5)[1]],33,Math.sin(k*30)*.012*(1-k)]},[[0,()=>{cap('꺄악!');A.line('yell',{g:1.1});S.sting(.55);for(const k of kids){if(k===B_)continue;k.mood('scream');k.jolt=1;k.hR=k.hL=null;k.pen=null;k.bow=.2;k.look(()=>v4.set(tip.x,tip.y+.2,tip.z).clone())}for(const k of[P_,A_,C_])k.gl=-.42}]]);
 B_.hR=null;B_.pen=null;
 await shot(len('b4')+.5,k=>near(B_,mix(.20,.06,k),.24,.30,35),[[.05,()=>{B_.mood('laugh');B_.laugh=3.0;B_.gl=-.22;B_.look(A_);say(B_,'ㅋㅋㅋ 내가 했는데? 표정 봐, 대박!','b4')}]]);
 await shot(len('a6')+.45,k=>{const q=A_.a.b[B.head].getWorldPosition(V()),w=P_.a.b[B.head].getWorldPosition(V()),[x,z]=at(-.10,-.62);return[[x,TB.h+.34,z],[mix(q.x,w.x,.24),q.y+.04,mix(q.z,w.z,.24)],35]},[[.05,()=>{A_.mood('angry');A_.look(B_);A_.gl=.04;P_.mood('angry');P_.look(B_);C_.look(B_);hold(A_,'R',0,-.14,.10,.05);say(A_,'야! 심장 떨어지는 줄 알았잖아!','a6')}]]);
 A_.hR=null;
 await shot(len('c5')+.5,k=>near(C_,mix(.08,.02,k),-.32,.31,36),[[.05,()=>{C_.mood('angry');C_.look(B_);say(C_,'또 장난치면 죽어, 진짜.','c5')}]]);
 await shot(len('b5')+1.0,k=>{const[x,z]=at(.95,.95);const q=B_.a.b[B.head].getWorldPosition(V());return[[x,1.20,z],[mix(mt.x,q.x,.7),1.0,mix(mt.z,q.z,.7)],mix(34,31,k)]},[[.05,()=>{B_.mood('smile');B_.gl=-.12;B_.look(C_);say(B_,'알았어, 알았어. 이번엔 진짜 안 할게.','b5')}],[len('b5')+.1,()=>{off();S.paper(mt);pj.go=0;pj.ring=0;paper.draw(pj)}]]);
 // ================= 5. once more, and now nobody pushes
 A.duck(.55,1.2);pens();
 await shot(len('all2')+.7,k=>{const[x,z]=at(mix(-1.40,-1.15,k),mix(-1.10,-.95,k));return[[x,mix(1.36,1.24,k),z],[mt.x,.86,mt.z],mix(37,33,k)]},[[.5,()=>all('분신사바, 분신사바. 누구세요? 무엇을 원하세요?','all2')]]);
 pj.help=.001;paper.draw(pj);const wr=t=>t<.6?.001:t<2.2?mix(.001,.34,sm((t-.6)/1.6)):t<2.7?.34:t<4.5?mix(.34,.80,sm((t-2.7)/1.8)):t<4.9?.80:mix(.80,1,Math.min(1,(t-4.9)/.7));
 await shot(2.6,k=>{const[x,z]=at(mix(-.62,-.54,k),mix(.13,.11,k));return[[x,TB.h+.30,z],[mix(mt.x,tip.x,.6),TB.h+.03,mix(mt.z,tip.z,.6)],mix(35,31,k)]},[[0,off],[.6,()=>S.scratch(mt,1.6)],[1.8,()=>S.gust(.5)]],t=>{pj.help=wr(t);paper.draw(pj)});
 await shot(4.2,k=>over(k,1.22,1.08,37),[[.1,()=>S.scratch(mt,1.7)],[2.3,()=>S.scratch(mt,.7)]],t=>{pj.help=wr(t+2.6);paper.draw(pj)});
 await shot(len('c6')+1.6,k=>near(C_,mix(.14,.04,k),.40,.24,31),[[.3,()=>{C_.mood('tense');C_.bow=-.08;C_.dn=1.1;C_.gl=.0;say(C_,'구…  해…?','c6')}]]);
 await shot(len('p3')+.5,k=>near(P_,mix(.18,.08,k),.10,.30,34),[[.05,()=>{P_.mood('angry');P_.look(B_);P_.gl=.05;P_.bow=.2;C_.dn=0;say(P_,'야! 또 네가 그랬지!','p3')}]]);
 await shot(len('b6')+.4,k=>near(B_,mix(.20,.04,k),.10,.29,34),[[.05,()=>{B_.mood('scared');B_.look(P_);B_.no=2.2;B_.gl=-.12;B_.up=1;hold(B_,'L',0,-.02,-.36,.12);say(B_,'아니야! 이번엔 진짜 나 아니라고! 손에 힘도 안 줬어!','b6')}],[2.4,()=>B_.look(A_)]]);
 B_.up=0;rest(B_);
 await shot(len('a7')+1.6,k=>near(A_,mix(.22,.02,sm(k)),.40,.24,32),[[.7,()=>{A.music('explore',.5,.6);A_.mood('scared');A_.bow=-.10;A_.dn=1.1;A_.gl=-.05;A_.look(()=>v4.set(tip.x,tip.y+.05,tip.z).clone());say(A_,'그럼… 누가 쓴 거야?','a7')}]]);
 // ================= 6. the light
 big=c.big&&c.big();if(big){big.position.set(9.0,0,15.9);big.rotation.y=Math.atan2(mt.x-9.0,mt.z-15.9);big.visible=false}
 const fr=(t,k)=>{const n=Math.sin(t*37)+Math.sin(t*61.3)*.8+Math.sin(t*17.9)*.7;return n>k?1:.06};let ft=0,fk=9,was=1;flick=t=>{const v=fk>5?1:fr(t,fk);if(v<.5&&was>.5){S.flick(lamp.position)}was=v;return v};
 await shot(3.0,k=>{const[x,z]=at(-1.9,.9);return[[x,1.46,z],[mt.x+.1,.90,mt.z],mix(39,36,k)]},[[.2,()=>{off();fk=-1.3;S.buzz(lamp.position,.9,.3);kids.forEach(k=>{k.look(lamp.position.clone().add(V(-.06,.32,0)));k.bow=.2;k.dn=0;k.mood('tense')})}],[1.2,()=>{fk=9}],[1.9,()=>{fk=-.9;S.buzz(lamp.position,.7,.3)}]]);
 await shot(len('c7')+1.0,k=>near(C_,mix(.16,.08,k),.44,.26,32),[[.1,()=>{C_.mood('scared');C_.look(lamp.position.clone().add(V(0,.35,0)));say(C_,'불이… 왜 이래?','c7')}],[.6,()=>{fk=-.5;wind=.6;S.gust(1)}]]);
 await shot(len('a8')+.9,(k,t)=>{const[x,z]=at(-2.5,-.35);if(big)big.visible=t>1.15&&was<.5?false:t>1.15&&t<1.55;return[[x,1.40,z],[mt.x+.8,.98,mt.z-.1],mix(43,40,k),Math.sin(t*31)*.006]},[[.05,()=>{A_.mood('scream');A_.look(P_);pens();A_.mood('scream');kids.forEach(k=>k.mood(k===A_?'scream':'scared'));say(A_,'손 놓지 마! 놓으면 안 돼!','a8');wind=1.3;fk=-.2;S.buzz(lamp.position,1.8,.35)}],[1.2,()=>S.heavy({x:9,y:0,z:15.9})]]);
 // it goes out
 off();if(big)big.visible=false;S.puff();flame=0;fk=9;lampOn=0;S.snuff();S.flick(null);
 if(!skip)await UI.fade(1,60,'#000');A.music('');if(!skip){A.line('yell',{g:1.3});A.play('scream',null,{g:.75});}
 const D=[[.35,()=>S.chair(mt)],[.55,()=>S.broom(mt)],[.8,()=>S.thud(mt)],[1.05,()=>S.chair(mt)],[1.3,()=>S.thud(mt)]];await shot(3.4,()=>[[4,1.2,14],[4,1,17],40],D);
 // ================= 7. alone
 return finish();
 async function finish(){const cut=skip;for(const k of[A_,B_,C_])k.a.root.visible=false;if(big)big.visible=false;pj.ring=0;pj.go=0;pj.help=1;pj.wet=1;for(const o of[paper.m,pen,candle,phone])o.visible=true;kids.forEach(k=>{if(k.back)k.back.visible=k===P_;if(k.bag){const sd=k.i===0||k.i===3?1:-1,q=at(sd*.80,(k.i<2?1:-1)*.86);k.bag.visible=k!==P_;k.bag.position.set(q[0],k.bag.hh*.94,q[1]);k.bag.rotation.set(-.42,k.i*1.3,0);k.dt=null}});
  {const[x,z]=at(-.36,-.02);candle.position.set(x,TB.h,z);candle.rotation.set(0,0,0)}{const[x,z]=at(0,0);paper.m.position.set(x,TB.h+.002,z)}paper.draw(pj);penOn=false;{const[x,z]=at(.24,.19);pen.position.set(x,TB.h+.007,z);pen.rotation.set(0,1.1,PI/2)}
  // overturned stools and what is left on wood and floor
  [[1,1.45,.25,.4],[2,-1.52,-.18,1.9],[3,1.50,.22,-.7]].forEach(([i,rx,dx,ry])=>{const m=stools[i],s=SEAT[i];m.position.set(s.p[0]+Math.sin(s.r+PI)*.42+dx,.17,s.p[1]+Math.cos(s.r+PI)*.42);m.rotation.set(rx,ry,0)});
  const st=[stain(0,.40,.56,...pt(-.30,.30,TB.h+.004),TB.r+.3),stain(2,.30,.30,...pt(-.20,-.26,TB.h+.004),1.2),stain(0,.38,.54,...pt(.36,-.30,TB.h+.004),TB.r+PI-.2),stain(1,.92,2.5,...pt(-1.15,1.9,.006),TB.r-.55),stain(1,.86,2.1,5.75,.006,16.12,PI/2-.06),stain(3,.84,2.5,7.75,.006,16.00,PI/2-.02),stain(3,.80,2.6,9.95,.006,16.06,PI/2+.05),stain(2,.62,.62,...pt(-.8,-1.35,.006),.5)];function pt(x,z,y){const q=at(x,z);return[q[0],y,q[1]]}st.forEach(m=>set.add(m));
  torchOn=false;torch.intensity=0;wind=0;flame=0;P_.seat();P_.hR=P_.hL=null;P_.gl=.1;P_.mood('scared');P_.look(null);P_.w8=0;
  if(!cut){skip=false;UI.skip(()=>skip=true);lampOn=.52;fk=9;flick=t=>Math.sin(t*29)+Math.sin(t*13.3)>1.55?.15:1;S.flick(null);S.buzz(lamp.position,1.6,.16);UI.fade(0,900);A.music('explore',.55,4);
   P_.look(()=>v4.set(tip.x,TB.h,tip.z).clone());
   P_.a.root.visible=false;await shot(2.5,k=>{const[x,z]=at(mix(.03,-.03,k),mix(.33,.40,k));return[[x,TB.h+mix(.46,.60,k),z],[mt.x,TB.h,mt.z-.01],38,.05]});P_.a.root.visible=true;
   await shot(4.0,k=>{const[x,z]=at(mix(-.9,-1.25,k),mix(-2.4,-2.7,k));return[[x,mix(1.60,1.85,k),z],[mt.x+.1,.66,mt.z+.10],mix(40,44,k)]},[[1.9,()=>P_.look(()=>v4.set(...pt(-1.6,.6,1)).clone())],[2.9,()=>P_.look(()=>v4.set(...pt(1.8,-.8,1)).clone())]]);
   await shot(len('p4')+1.5,k=>face(P_,mix(1.0,.88,k),mix(.34,.22,k),-.04,30),[[.5,()=>say(P_,'…얘들아?','p4')]]);
   await shot(3.6,k=>{const e=sm(k);return[[mix(4.75,5.05,e),mix(1.20,1.26,e),mix(16.55,16.45,e)],[mix(6.4,9.6,e),mix(.0,.75,e),mix(16.1,16.0,e)],mix(47,43,e)]},[[0,()=>{off();S.gust(.8)}],[1.5,()=>S.heavy({x:13,y:0,z:15.8})]]);
   P_.st='idle';P_.gl=0;S.chair(mt);{const[x,z]=at(.46,1.16);P_.put(x,z,SEAT[0].r)}
   await shot(len('p5')+2.0,k=>{const[x,z]=at(mix(-2.5,-2.2,k),mix(2.4,2.1,k));return[[x,.62,z],[mix(mt.x,P_.a.root.position.x,.5),mix(.70,.86,k),mt.z+.3],mix(46,42,k)]},[[.7,()=>{P_.look(()=>v4.set(...pt(-2.4,1.2,1.2)).clone());say(P_,'다들… 어디 있어?','p5')}]]);
   await shot(len('p6')+1.0,k=>face(P_,mix(1.18,.92,k),mix(-.44,-.26,k),.0,31),[[.4,()=>{P_.look(()=>v4.set(...pt(2.2,.5,1.1)).clone());say(P_,'장난치지 마. 하나도 안 웃겨…','p6')}]]);
   // the phone that belongs to nobody
   const{c:pc,g:pg,t:ptx}=screen();phone.scr.material.map=ptx;phone.scr.material.color.set(0xffffff);phone.scr.material.needsUpdate=true;const gl=new T.PointLight(0x9fd8ff,0,1.6,1.6);
   P_.look(()=>phone.getWorldPosition(v4).clone());
   await shot(4.6,k=>{const[x,z]=at(-.62+.02,.62);const q=phone.position;return[[mix(x,q.x,.35*sm(k)),mix(1.10,.98,k),mix(z,q.z,.35*sm(k))],[q.x,TB.h,q.z-.01],mix(32,26,k)]},[[.3,()=>{off();S.buzzphone(phone.position)}],[1.5,()=>{A.line('g_shoot',{g:1.1});cap('주인 없는 휴대폰이 저절로 켜졌다. <b>찍어 줘</b>')}]],(t)=>{phone.position.x+=Math.sin(t*160)*.0004*(t>.3&&t<1.6)});
   await UI.fade(1,500)}
  // the table stays as it is; lights and actors go
  scene.remove(spot,spot.target,fill,fire);for(const k of[A_,B_,C_])scene.remove(k.a.root);if(c.big&&big)c.bigOff();if(P_.back)P_.back.visible=true;lamp.bulb.material.color.set(0x16130f);phone.visible=false;paper.draw(pj);me.root.visible=false;if(me.face)me.face.mood('calm').look(0,0);gain.value=1;amb.value.copy(bg);A.duck(1,.3);UI.skip(null);off();UI.bars(0);if(Y&&!c.yard)Y.dispose();cam.up.set(0,1,0)}
 function screen(){const c=document.createElement('canvas');c.width=256;c.height=544;const g=c.getContext('2d');g.fillStyle='#0a1a22';g.fillRect(0,0,256,544);g.fillStyle='#cfe9f2';g.font='700 40px sans-serif';g.textAlign='center';g.fillText('00:13',128,96);g.font='700 27px "Noto Sans KR",sans-serif';g.fillText('새 메시지 1',128,170);g.fillStyle='#142c37';g.fillRect(18,200,220,150);write(g,word('찾아줘',0,0,1),0.0001,1,'#fff');g.fillStyle='#f0f6f8';g.font='900 46px "Noto Sans KR",sans-serif';g.fillText('찍어 줘',128,292);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return{c,g,t}}}
