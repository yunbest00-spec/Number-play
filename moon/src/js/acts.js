// Actors, cameras and telephone calls for the scenes of chapters 2 to 4. (The opening of chapter 1 has its own stage: story.js.)
import*as T from'three';import{B,human,stalkerAnim}from'./chars.js';import{avatar}from'./avatar.js';import{setProbe,gain}from'./world.js';import{LN}from'./lines.js';import*as A from'./audio.js';import{UI,josa}from'./ui.js';import{reach,grip,start}from'./acting.js';import{Breath,mouth}from'./fx.js';import{FRIENDS}from'./story.js';
const S=A.S,PI=Math.PI,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a));export const mix=(a,b,k)=>a+(b-a)*k,sm=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)},V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const v1=V(),v2=V();
export const COL=['#e9dfb8','#f0a9b6','#8fc7e8','#f2c879','#c9b6e6','#e8c9a0'];     // hero, Harin, Doyun, Seoa, the girl of the phone, the gatekeeper
const bat=n=>{const c=n.charCodeAt(n.length-1);return c>=0xac00&&c<=0xd7a3&&(c-0xac00)%28>0};
/** 하린이네, 서아네 / 하린이, 서아 / 하린아, 서아야 */
export const ne=n=>n+(bat(n)?'이네':'네'),i_=n=>n+(bat(n)?'이':''),a_=n=>n+(bat(n)?'아':'야');export{josa};
/** somebody in a scene */
export class Actor2{
 constructor(a,name,col,sx){Object.assign(this,{a,name,col,sx,st:'idle',sp:0,y:0,at:null,fear:0,pant:0,ear:0,calm:1,path:null,bt:Math.random()*2,gl:0,lean:0,cold:1,ex:null})}
 get p(){return this.a.root.position}
 get r(){return this.a.root.rotation.y}
 set r(v){this.a.root.rotation.y=v}
 show(v=true){this.a.root.visible=v;return this}
 put(x,y,z,r=0){this.y=y;this.a.root.position.set(x,y,z);this.a.root.rotation.set(0,r,0);this.path=null;this.sp=0;this.probe();return this}
 probe(){const p=this.p;for(const k in this.a.mats)if(this.a.mats[k].userData.P)setProbe(this.a.mats[k],p.x,p.y,p.z,1.5);return this}
 /** along points; then = what the body does at the end */
 walk(pts,v=1.3,then='idle'){this.path=pts.map(q=>[...q]);this.v0=v;this.then=then;return this}
 stop(){this.path=null;this.sp=0;return this}
 /** on the back: x,y,z = where the feet are, r = where they point to. up = 0 lies ... 1 sits */
 lie(x,y,z,r=0,up=0){this.path=null;this.sp=0;this.lying={up,to:up,k:5,head:[0,0],arm:0};this.y=y;const g=this.a.root;g.position.set(x,y,z);g.rotation.set(-PI/2,r,0,'YXZ');this.probe();return this}
 rise(){this.lying=null;this.a.root.rotation.set(0,this.r,0,'XYZ');return this}
 look(o){this.at=o;return this}
 mood(n,o){this.a.face&&this.a.face.mood(n,o);return this}
 ges(n,sec,w=.55,t=.3,o={}){this.gs=n;this.gt=sec;this.gw=w;this.go={t,...o};return this}
 boo(k=1){start(this.a,k);return this}
 head(o=V()){this.a.root.updateMatrixWorld(true);return this.a.b[B.head].getWorldPosition(o).add(v2.set(0,.066,0))}
 where(){const o=this.at;return!o?null:typeof o==='function'?o():o.a?o.head(V()):o}
 update(dt,t){const a=this.a,p=this.p;if(this.path){const n=this.path[0];if(!n){this.path=null;this.st=this.then;this.sp=0}else{const dx=n[0]-p.x,dz=n[1]-p.z,l=Math.hypot(dx,dz);if(l<(this.path.length>1?.4:.10))this.path.shift();else{const r=Math.atan2(dx,dz);this.r+=Math.max(-4*dt,Math.min(4*dt,wrap(r-this.r)*Math.min(1,dt*7)));this.sp+=(this.v0-this.sp)*Math.min(1,dt*4);const k=Math.min(l,this.sp*dt),h=r+wrap(this.r-r)*.7;p.x+=Math.sin(h)*k;p.z+=Math.cos(h)*k;if(this.gy)p.y=this.y=this.gy(p.x,p.z,p.y);if(a.gait&&a.gait.hit){S.step({x:p.x,y:p.y,z:p.z},this.v0>2.4?.8:.42);this.probe()}}}}
  if(this.lying){const l=this.lying;l.up+=(l.to-l.up)*(1-Math.exp(-l.k*dt));human(a,dt,'lie',0,{up:l.up,head:l.head,arm:l.arm,k:Math.max(7,l.k*2),fear:this.fear,pant:this.pant});if(this.ex)this.ex(dt,t);return}
  if(this.gt>0)this.gt-=dt;const go=this.sp>.05&&this.path,st=go?this.v0>2.4?'run':'walk':this.st;this.lean+=(this.gl-this.lean)*Math.min(1,dt*3.5);
  human(a,dt,st,go?this.sp:0,{at:this.where(),pant:this.pant,fear:this.fear,calm:go||this.fear||this.pant?0:this.calm,look:0,lean:this.lean,ground:this.ground,aim:this.aim??null,ges:this.gt>0?[this.gs,this.gw,this.go]:[null,0,this.go||{}],gz:{k:5.5,body:.35,w:this.ear?.62:1,...this.gz}});
  if(this.ear>0)this.call(dt);if(this.ex)this.ex(dt,t)}
 /** the phone stays at the ear wherever the head turns */
 call(dt){const m=this.a;this.ear=Math.min(1,this.ear+dt*2);m.root.updateMatrixWorld(true);const hd=m.b[B.head].getWorldPosition(V()),hq=m.b[B.head].getWorldQuaternion(new T.Quaternion()),X=V(-1,0,0).applyQuaternion(hq),Y=V(0,1,0).applyQuaternion(hq),Z=V(0,0,1).applyQuaternion(hq),k=sm(this.ear);
  reach(m,'R',hd.clone().addScaledVector(X,.128).addScaledVector(Z,.030).addScaledVector(Y,-.050),k,V(X.x*.8,-.8,X.z*.8+.2));grip(m,'R',Y.clone().addScaledVector(X,-.12).addScaledVector(Z,.10),X.clone().negate().addScaledVector(Z,.3),k*.9)}
 /** for a call the phone lies flat in the hand and its lamp is off; for a picture it stands upright */
 phone(v){const g=this.a.phone;if(!g)return this;this.p0=this.p0||[g.position.clone(),g.rotation.clone()];g.visible=!!v;for(const o of[g.halo,g.led])if(o)o.visible=v===2;if(v===1){g.position.set(-.026,-.062,.020);g.rotation.set(0,PI/2,0);g.rotateZ(.40)}else{g.position.copy(this.p0[0]);g.rotation.copy(this.p0[1])}if(!v)this.ear=0;return this}}
/** one scene: who is in it, and the camera */
export class Stage{
 constructor(ch){this.ch=ch;this.c=ch.c;this.G=ch.G;this.all=[];this.t=0;this.id=ch.run;this.air=new Breath(this.c.scene,14);this.things=[]}
 get on(){return this.ch.run===this.id}
 get skip(){return this.ch.skip}
 hero(){const s=this.c.save,m=this.c.me(),h=this.me=new Actor2(m,s.name,COL[0],s.look.sex==='boy'?'m':'g');if(m.root.parent!==this.c.scene)this.c.scene.add(m.root);h.phone(0);h.show();this.all.push(h);return h}
 /** 0 Harin, 1 Doyun, 2 Seoa, 3 the owner of the phone */
 async friend(i,look={}){const a=await friendOf(i,look,this.c.lit);if(!this.on)return null;const f=new Actor2(a,i===3?'한윤슬':this.c.save.friends[i],COL[i+1],'');this.c.scene.add(a.root);a.root.rotation.set(0,0,0);f.fr=1;this.all.push(f);return f}
 add(o){this.c.scene.add(o);this.things.push(o);return o}
 step(dt){this.t+=dt;for(const k of this.all)if(k.a.root.visible){k.update(dt,this.t);if(k.cold&&(k.bt-=dt)<0){k.bt=k.pant>.3||k.fear?1.1:2.7;const[q,d]=mouth(k.a);this.air.puff(q,d,.8*k.cold)}}this.air.update(dt,.9)}
 async wait(sec){let t=0;while(t<sec&&!this.ch.skip&&this.on)t+=await this.ch.next()}
 shot(sec,cf,ev=[],tick){return this.ch.shot(sec,cf,ev,(t,dt,k)=>{this.step(dt);return tick&&tick(t,dt,k)})}
 len(id){return(LN[id]||[0,1.6])[1]}
 /** speaks a line; the mouth follows. pre = '(전화)' and the like */
 say(k,text,id,o={}){const q=LN[id]?id:id+(k.sx||''),s=this.len(q);UI.sub(`<i style="color:${o.col||k.col}">${k.name}${o.pre||''}</i>${text}`,s*1000+(o.more||600),0);A.line(q,{g:o.g||1.15,p:o.p||null,ref:o.ref||9});if(k.a&&k.a.face&&!o.off)k.a.face.say(s,q);return s}
 /** one of the two lamps that are kept for pictures */
 light(l,c,d,x,y,z,i){l.color.set(c);l.distance=d;l.position.set(x,y,z);l.intensity=i;return l}
 cap(t,ms=2600){UI.sub(t,ms)}
 /** close to one face: turn = from which side, dist, h = height of the camera over the eyes, side = the head stands beside the middle */
 cu(k,{turn=.45,dist=1,h=.02,f=30,side=0,dy=0}={}){const q=k.head(V()),o=k.fc=k.fc&&k.fc.distanceTo(q)<.5?k.fc:q.clone();o.lerp(q,.12);const r=k.r+turn,sx=Math.sin(r),cz=Math.cos(r),x=cz*side,z=-sx*side;return[[o.x+sx*dist+x,o.y+h,o.z+cz*dist+z],[o.x+x,o.y+dy-.02,o.z+z],f]}
 /** two people in one picture, seen over the shoulder of the first */
 over(a,b,{back=.75,side=.42,h=.10,f=34}={}){const p=a.head(V()),q=b.head(V()),d=v1.copy(q).sub(p).setY(0).normalize();return[[p.x-d.x*back-d.z*side,p.y+h,p.z-d.z*back+d.x*side],[mix(p.x,q.x,.86),mix(p.y,q.y,.9)-.04,mix(p.z,q.z,.86)],f]}
 /** the big man as a figure in the picture. st = his way of moving */
 big(x,y,z,r,st='post',sp=0,saw=0){const k=this.c.stalker(),a=k.a;k.st='cut';this.bg=this.bg||{};Object.assign(this.bg,{x,y,z,r,st,sp,saw});a.root.visible=true;return this.bg}
 bigStep(dt){const g=this.bg;if(!g)return;const k=this.c.stalker(),a=k.a;a.root.position.set(g.x,g.y,g.z);a.root.rotation.set(0,g.r,0);k.p={x:g.x,y:g.y,z:g.z};k.yaw=g.r;stalkerAnim(a,dt,g.st,g.sp);if(a.saw)a.saw.userData.spin(g.saw>.1?this.G.t0*3*g.saw:0);for(const q in a.mats)if(a.mats[q].userData.P)setProbe(a.mats[q],g.x,g.y,g.z,1.5);if(k.eng)k.eng.set({x:g.x,y:g.y,z:g.z},g.saw)}
 bigOff(){this.bg=null;const k=this.c.stalker();if(k.eng)k.eng.set(k.p||{x:0,y:0,z:0},0);k.sleep()}
 end(){for(const k of this.all){k.phone&&k.phone(0);if(k.fr)this.c.scene.remove(k.a.root)}for(const o of this.things){this.c.scene.remove(o);o.traverse(q=>{q.geometry&&q.geometry.dispose();const m=q.material;if(m){m.map&&m.map.dispose();m.dispose()}})}this.air.dispose();this.all=[];this.things=[]}}
/** 3 = the girl who sleeps, 4 = her mother stays outside the picture */
const SLEEPER={sex:'girl',hair:'long',bangs:'side',hairColor:'#1d1819',top:'knit',topColor:['#a9bcbc','#d9e2de'],bottom:'jogger',bottomColor:['#a9bcbc','#a9bcbc'],shoes:'sneakers',shoesColor:['#e8e4de','#e8e4de'],bag:'none'};
const kept={};async function friendOf(i,look,lit){const k=i+JSON.stringify(look);if(kept[k])return kept[k];const a=await avatar({...(i===3?SLEEPER:FRIENDS[i]),...look});lit(a);a.root.visible=false;return kept[k]=a}
/** fetched before a scene begins, so that nobody waits */
export const fetchFriend=(i,lit,look={})=>friendOf(i,look,lit).catch(()=>{});
/** a lit rectangle, for windows and signs in the distance */
export const glow=(w,h,c,o={})=>new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:c,toneMapped:false,...o}));
/** words or a drawing on a small picture: f(context, width, height) */
export const card=(w,h,pw,ph,f,o={})=>{const c=document.createElement('canvas');c.width=pw;c.height=ph;f(c.getContext('2d'),pw,ph);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,...o}))};
export{gain};
