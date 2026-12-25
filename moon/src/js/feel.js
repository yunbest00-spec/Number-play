// What the child feels while she is played: where she looks, what her face does, how she breathes, starts, and what her hands touch.
import*as T from'three';import*as N from'./nav.js';import*as L from'./level.js';import{B}from'./chars.js';import{start,ease}from'./acting.js';import{Breath,Dust,mouth}from'./fx.js';import*as A from'./audio.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),cl=(v,a,b)=>v<a?a:v>b?b:v,h0=V(),v1=V(),v2=V();
/** what is in front of a piece of furniture: how high the hands go */
const TALL={locker:1.05,cabinet:1.0,shelf:1.0,bed:.42,fridge:1.0,desk:.60,tdesk:.62,crate:.45,basket:.35};
export class Feel{
 constructor(c){this.c=c;this.br=new Breath(c.scene,12);this.dust=new Dust(c.scene,150);this.bt=1;this.sh=0;this.gw=2;this.gl=0;this.np=null;this.nt=0;this.tc=null;this.o={};this.near=0;this.f=0;this.mood='';this.lk=V();this.see=0;this.sd=0}
 /** a noise, or something that has moved: she looks there for a moment */
 hear(p,sec=1.4,up=.9){this.np=V(p.x,(p.y||0)+up,p.z);this.nt=sec}
 fright(k=1){const a=this.c.me();start(a,k)}
 /** hands on something. k: door, search, pick, lift, open. sec = how long */
 touch(k,o,sec){const{P}=this.c,p=P.p,t={k,t:0,sec,p:V(),q:null,low:0};let fx,fz;
  if(k==='door'){const d=o.d,m=o.m.position,cx=d.ax==='x'?m.x:d.c,cz=d.ax==='x'?d.c:m.z,nx=d.ax==='x'?0:Math.sign(p.x-d.c)||1,nz=d.ax==='x'?Math.sign(p.z-d.c)||1:0;fx=-nx;fz=-nz;const e=d.w>1.5?-.0625*d.w:.375*d.w;t.p.set(cx+fz*e+nx*.055,d.y+1.03,cz-fx*e+nz*.055);t.leaf=o;t.l0=V().copy(m);t.f=[fx*.9,.42,fz*.9];
   // near enough to touch it, and in front of it
   t.go=[t.p.x+nx*.42-fz*.10,t.p.z+nz*.42+fx*.10]}
  else if(k==='search'){const dx=o.fx-o.x,dz=o.fz-o.z,l=Math.hypot(dx,dz)||1;fx=-dx/l;fz=-dz/l;const y=o.y+(TALL[o.t]??.62),q=Math.max(.05,l-.45),X=o.x-fx*(q+.03),Z=o.z-fz*(q+.03);t.p.set(X-fz*.13,y,Z+fx*.13);t.q=V(X+fz*.13,y,Z-fx*.13);t.b=[-fx*.15,-.02,-fz*.15];t.both=1;t.low=y-p.y<.5?.24:y-p.y<.75?.10:0;t.go=[o.x-fx*(q+.42),o.z-fz*(q+.42)]}
  else if(k==='pick'){const dx=o.x-p.x,dz=o.z-p.z,l=Math.hypot(dx,dz)||1;fx=dx/l;fz=dz/l;t.p.set(o.x,o.y+.07,o.z);t.low=o.y-p.y<.4?.42:.05;if(l>.42)t.go=[o.x-fx*.40,o.z-fz*.40]}
  else{const dx=o.x-p.x,dz=o.z-p.z,l=Math.hypot(dx,dz)||1;fx=dx/l;fz=dz/l;t.p.set(o.x,o.y,o.z);if(l>.60)t.go=[o.x-fx*.55,o.z-fz*.55]}
  t.r=Math.atan2(fx,fz);t.held=P.aim;
  // the hand on that side of the body, but never the one that holds the light
  const r=P.aim?P.yaw:t.r,sd=(t.p.x-p.x)*Math.cos(r)-(t.p.z-p.z)*Math.sin(r);t.s=t.both&&!P.aim?'B':P.aim||sd>0?'L':'R';if(t.both&&P.aim){t.p.copy(t.q);t.q=null}
  if(t.go){const dx=t.go[0]-p.x,dz=t.go[1]-p.z,l=Math.hypot(dx,dz),m=k==='door'?.66:.75;if(l>m)t.go=k==='door'?[p.x+dx/l*m,p.z+dz/l*m]:null}this.tc=t;return t}
 /** the body turns to the thing and takes the last step to it. Called while she cannot be steered */
 move(dt){const t=this.tc,{P}=this.c;if(!t||P.hide)return;if(!P.aim)P.yaw+=wrap(t.r-P.yaw)*Math.min(1,dt*15);else P.yaw+=cl(wrap(t.r-P.yaw),-.5,.5)*Math.min(1,dt*9);
  if(t.go&&t.t<.30){const dx=t.go[0]-P.p.x,dz=t.go[1]-P.p.z,l=Math.hypot(dx,dz);if(l>.02){const v=Math.min(l,Math.min(3.4,l*13)*dt);P.p.x+=dx/l*v;P.p.z+=dz/l*v}}}
 /** somebody who is after her, near enough to matter */
 foe(){const{G,P}=this.c,s=this.c.stalker();let b=null,d=15;if(s&&s.st==='chase'&&s.a.root.visible){const q=Math.hypot(s.p.x-P.p.x,s.p.z-P.p.z)+Math.abs(s.p.y-P.p.y)*2;if(q<d){d=q;b=s}}for(const g of G.ghosts)if((g.st==='attack'||g.st==='rage')&&!g.done){const q=g.dist();if(q<d){d=q;b=g}}this.fd=d;this.fb=b;return b}
 head(f){const b=f.a.b;if(f.id==='g_tag')b[B.neck].getWorldPosition(h0);else b[B.head].getWorldPosition(h0);h0.y+=.07;return h0}
 /** what human() needs for this moment */
 update(dt){const{G,P,cam}=this.c,me=this.c.me(),o=this.o,s=this.c.stalker(),seen=me.root.visible;this.t=(this.t||0)+dt;
  const foe=this.foe(),run=P.sp>1.2,calm=P.sp<.35,sd=s&&s.st!=='off'?Math.hypot(s.p.x-P.p.x,s.p.z-P.p.z)+Math.abs(s.p.y-P.p.y)*2.5:99;
  // how afraid she is, 0..1
  const aw=G.ghosts.some(g=>g.st==='aware'),want=Math.max(foe?1:0,aw?.7:0,cl(1-(sd-3)/9,0,1)*.9,(G.night&&G.night.over>0)?.75:0);this.f+=(want-this.f)*Math.min(1,dt*(want>this.f?5:.7));
  const jolt=G.shake-this.sh;this.sh=G.shake;if(jolt>.2&&(G.mode==='play'||G.mode==='tut'))start(me,Math.min(1,.35+G.shake*.8));
  // ---- eyes and head
  let at=null,gz=this.gz=this.gz||{};gz.lim=1.05;gz.body=.55;gz.k=8;gz.w=1;if(this.nt>0)this.nt-=dt;
  if(foe){if(run){this.gw-=dt;if(this.gw<0){this.gl=.70;this.gw=1.9+Math.random()*1.7}if(this.gl>0){this.gl-=dt;at=this.lk.copy(this.head(foe));gz.lim=1.28;gz.body=P.aim?.30:.80;gz.k=11}}else{at=this.lk.copy(this.head(foe));gz.body=P.aim?.25:.6}}
  else{this.gw=Math.min(this.gw,.5);this.gl=0;
   if(this.tc)at=this.lk.copy(this.tc.p);
   else if(this.nt>0&&this.np)at=this.lk.copy(this.np);
   else{if((this.sq=(this.sq||0)-dt)<0){this.sq=.2;this.see=0;if(sd<13&&s.a.root.visible&&Math.abs(s.p.y-P.p.y)<1.5){v1.set(P.p.x,P.p.y+1.15,P.p.z);if(N.sees(v1,{x:s.p.x,y:s.p.y+1.6,z:s.p.z}))this.see=1}}
    if(this.see&&!P.aim){at=this.lk.copy(this.head(s));gz.w=.9}
    else if(calm&&!P.aim){const a=G.act&&G.act();const q=a&&(a.k==='search'?[a.o.x,a.o.y+.55,a.o.z]:a.k==='pick'||a.k==='read'?[a.o.x,a.o.y+.05,a.o.z]:a.k==='save'?[a.o.x,a.o.y+.8,a.o.z]:null);if(q){at=this.lk.set(...q);gz.w=.75}}}}
  if(P.aim&&!foe&&!this.tc&&!(this.nt>0))at=null;if(at&&P.aim)gz.body=Math.min(gz.body,.25);
  o.at=at;o.gz=gz;o.look=at?0:P.hd||0;
  // ---- hands
  o.touch=null;if(this.tc){const t=this.tc;t.t+=dt;const k=t.t/t.sec;if(k>=1.25)this.tc=null;else{const w=ease(t.t/.13)*(1-ease((k-.72)/.5)),u=ease((t.t-.14)/.22);v1.copy(t.p);if(t.leaf){const m=t.leaf.m.position;v1.x+=(m.x-t.l0.x)*.8;v1.z+=(m.z-t.l0.z)*.8}if(t.b){v1.x+=t.b[0]*u;v1.y+=t.b[1]*u;v1.z+=t.b[2]*u;if(t.q)v2.copy(t.q).add(h0.set(t.b[0]*u,t.b[1]*u,t.b[2]*u))}
    if(seen){const R=me.b[t.s==='R'?B.armR:B.armL].getWorldPosition(h0),far=R.distanceTo(v1);if(far<1.12||t.k==='pick')o.touch={p:v1,q:t.q?v2:null,w,s:t.s,f:t.f,low:t.low*w}}}}
  // ---- breath and body
  const tired=P.tired||P.stam<.30;o.pant=foe?Math.min(.40,1-P.stam):tired?1:P.stam<.6?.35:0;o.fear=this.f>.34?1:0;o.calm=this.f<.13&&!aw&&!(G.shake>.05)?1:0;o.vary=this.f<.12&&!this.tc&&!(this.nt>0);
  if((this.bt-=dt)<0){const p=o.pant;this.bt=p>.6?.85:p>.3||this.f>.5?1.25:2.9+Math.random()*.6;const lit=G.light?1:.42;if(seen){const[m,d]=mouth(me);this.br.puff(m,d,(.45+.55*Math.max(p,this.f))*lit)}
   else if(P.hide){cam.getWorldDirection(v2);v1.copy(cam.position).addScaledVector(v2,.34);v1.y-=.13;this.br.puff(v1,v2,.55+.5*this.f)}}
  this.br.update(dt,1);
  // ---- face
  const m=foe?(P.tired?'pant':this.gl>0||!run?'gasp':'scared'):this.tc?'tense':aw?'gasp':sd<3.4&&P.mode==='crouch'&&calm?'shut':this.f>.30?'tense':tired?'pant':'calm';if(m!==this.mood&&me.face){this.mood=m;me.face.mood(m)}
  return o}
 /** dust in the light of her lamp */
 air(t,p,d,on){const s=this.c.R.getDrawingBufferSize(this.sz=this.sz||new T.Vector2());this.dust.update(t,this.c.cam.position,p,d,on,s.y)}
 /** another place, or another scene: nothing goes on from before */
 clear(){this.tc=null;this.nt=0;this.gl=0;this.f=0;this.sh=this.c.G.shake;this.mood='';for(const s of this.br.p){s.t=9;s.visible=false}}
}
