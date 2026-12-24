// 톱장승: poor eyes, poor ears. He only sees what his chest lamp lights, and only hears what is loud.
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import{stalkerAnim}from'./chars.js';import{setProbe}from'./world.js';import*as A from'./audio.js';import{UI}from'./ui.js';
const S=A.S,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),hyp=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z)+Math.abs(a.y-b.y)*2.2;
export class Stalker{
 constructor(a,G){this.a=a;this.G=G;this.p={x:9.6,y:0,z:47.6};this.yaw=Math.PI;this.st='off';this.path=[];this.sp=0;this.see=0;this.t=0;this.wait=0;this.step=0;this.lg=6;this.rp=0;this.V=new T.Vector3();a.root.visible=false}
 wake(p){if(p)Object.assign(this.p,p);this.st='patrol';this.path=[];this.see=0;this.a.root.visible=true;this.eng=this.eng||A.engine()}
 sleep(){this.st='off';this.a.root.visible=false;if(this.eng)this.eng.set(this.p,0)}
 /** any noise in the building comes through here */
 hear(p,r,why){if(this.st==='off'||this.st==='cut'||this.st==='chase'||this.G.grace>0)return false;const d=Math.hypot(p.x-this.p.x,p.z-this.p.z)+Math.abs(p.y-this.p.y)*1.7;if(d>r)return false;const q=N.snap(p)||p;if(this.st!=='check'||hyp(q,this.goal||q)>2.5){this.route(q)}this.st='check';this.goal=q;this.lure=why==='item';this.t=0;if(!this.told||this.told<performance.now()-9000){this.told=performance.now();UI.ear('<b>톱장승이 소리를 들었다</b>',1);setTimeout(()=>UI.ear('',0),2600);A.play('laugh',this.p,{g:.8,ref:8,max:44})}return true}
 route(q){this.path=N.path(this.p,q)||[];this.rp=0}
 /** what the lamp shows him */
 sight(){const P=this.G.P,d=hyp(P.p,this.p),low=P.mode==='crouch',ch=this.st==='chase';if(this.G.grace>0||d>16||P.hide)return 0;const lit=this.G.light||this.G.phone,R=ch?14:lit?14.5:low?6.5:9,a=Math.abs(wrap(Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z)-this.yaw));if(d>R||a>(ch?1.25:lit&&d<9?.75:.60))return 0;if(!N.sees({x:this.p.x,y:this.p.y+1.65,z:this.p.z},{x:P.p.x,y:P.p.y+(low?.62:1.12),z:P.p.z}))return 0;return d<3.5?5:d<6?2.8:1.5}
 update(dt){const G=this.G,P=G.P,a=this.a;if(this.st==='off'||this.st==='cut')return;this.t+=dt;const s=G.mode==='play'?this.sight():0,d=hyp(P.p,this.p);this.see=Math.max(0,Math.min(1,this.see+(s?s*dt:-dt*.55)));if(s){this.last={...P.p};this.lt=performance.now()}
  let sp=0,look='patrol';
  if(this.see>=.62&&this.st!=='chase'){this.st='chase';this.t=0;this.path=[];A.play('laugh',this.p,{g:1,ref:12,max:50});S.sting(.9);G.shake=.35;UI.sub('들켰다! <b>숨거나 멀리 달아나자</b>',2600);A.music('explore',1.0)}
  if(this.st==='chase'){sp=3.45;look='chase';const seen=performance.now()-(this.lt||0);if(P.hide){if(P.hideSeen){const f=this.front(P.hide);if(Math.hypot(f.x-this.p.x,f.z-this.p.z)<.7&&Math.abs(f.y-this.p.y)<1)return G.caught('saw');this.to(f,dt)}else{this.lose()}}
   else if((d>14&&seen>1500)||seen>5200)this.lose();else{const q=seen<2600?P.p:this.last;if(s&&Math.abs(P.p.y-this.p.y)<.1&&N.straight(this.p,P.p))this.path=[{...P.p}];else this.to(q,dt)}
   if(d<.98&&Math.abs(P.p.y-this.p.y)<1&&!P.hide&&G.mode==='play'&&G.grace<=0)return G.caught('saw')}
  else if(this.st==='check'){sp=this.lure?2.3:2.05;if(!this.path.length){this.st='search';this.t=0;this.n=0;this.wait=1.4;this.span=this.lure?8:9.5;this.home={...this.p}}}
  else if(this.st==='search'){look='search';sp=1.35;if(this.wait>0){this.wait-=dt;sp=0}else if(!this.path.length){this.wait=1.5+Math.random();for(let i=0;i<12;i++){const q=N.snap({x:this.home.x+(Math.random()-.5)*8,y:this.home.y,z:this.home.z+(Math.random()-.5)*8});if(q&&hyp(q,this.home)<6){this.route(q);break}}}if(this.t>this.span){this.st='patrol';this.path=[]}}
  else{sp=1.3;if(this.wait>0){this.wait-=dt;sp=0;look='search'}else if(!this.path.length){this.wait=Math.random()<.45?1.4+Math.random()*2:0;this.route(this.pick())}
   this.lg-=dt;if(this.lg<0){this.lg=15+Math.random()*13;A.play('laugh',this.p,{g:.75,ref:6,max:36})}}
  // walk along the route
  if(sp&&this.path.length){const n=this.path[0],dx=n.x-this.p.x,dz=n.z-this.p.z,l=Math.hypot(dx,dz);if(l<.18||l<.55&&this.path.length>1&&N.straight(this.p,this.path[1])){this.path.shift()}else{const w=Math.atan2(dx,dz),q=wrap(w-this.yaw);this.yaw+=Math.max(-dt*(this.st==='chase'?6:3),Math.min(dt*(this.st==='chase'?6:3),q));const ch=this.st==='chase',aim=sp*(Math.abs(q)>1?.35:1)*(N.tread(this.p.x,this.p.z,this.p.y,this.O=this.O||{d:0})&&this.O.d?.68:1)*(!ch&&this.path.length===1?Math.min(1,.25+l*1.3):1);if(this.door(dx/l,dz/l,dt)){sp=0}else{this.go=(this.go||0)+(aim-(this.go||0))*Math.min(1,dt*(ch?7:4.5));const k=Math.min(l,this.go*dt);this.p.x+=dx/l*k;this.p.z+=dz/l*k;const g=N.ground(this.p.x,this.p.z,this.p.y+.1);if(g>=0)this.p.y+=(g-this.p.y)*Math.min(1,dt*14);this.step+=k;if(!a.root.visible&&this.step>.80){this.step=0;S.heavy(this.p)}}}}else sp=0;if(!sp)this.go=0;if(a.root.visible&&a.gait&&a.gait.hit){a.gait.hit=0;this.step=0;S.heavy(this.p)}
  if(look==='search'&&!sp)this.yaw+=Math.sin(this.t*1.1)*dt*1.1;
  if(L.SKY&&this.p.z>33.2)this.p.z=33.2;this.sp+=(sp-this.sp)*Math.min(1,dt*8);a.root.position.set(this.p.x,this.p.y,this.p.z);a.root.rotation.y=this.yaw;
  const far=d>26&&!G.cine;a.root.visible=!far;if(!far)stalkerAnim(a,dt,d<1.5&&this.st==='chase'?'swing':look,this.sp);if(a.saw)a.saw.userData.spin(this.st==='chase'?this.t*3.1:this.t*.25);
  this.eng&&this.eng.set(this.p,this.st==='chase'?1:this.st==='check'?.5:.18);this.pr=(this.pr||0)-dt;if(this.pr<0&&!far){this.pr=.12;for(const k in a.mats)if(a.mats[k].userData.P)setProbe(a.mats[k],this.p.x,this.p.y,this.p.z,1.5)}}
 to(q,dt){this.rp-=dt;if(this.rp<=0||!this.path.length){this.route(q);this.rp=.7}}
 lose(){this.st='search';this.t=0;this.span=10;this.wait=1.2;this.path=[];this.home={...this.p};this.see=0;UI.sub('놓친 것 같다… 아직 근처에 있다',2400)}
 front(h){return N.snap({x:h.x+Math.sin(h.r)*.8,y:h.y,z:h.z+Math.cos(h.r)*.8})||h}
 /** patrol points lean towards the child, but he does not know where the child is */
 pick(){const P=this.G.P.p;for(let i=0;i<24;i++){const q=N.randomSpot(Math.random,q=>{const r=L.roomOf(q);return r&&r!=='lift'&&r!=='road'&&!['nurse','art','empty','wc1','wc2','wc3','wc4','wc5','coun','terr','music','council'].includes(r)||Math.random()<.18});if(!q)break;const d=hyp(q,P),me=hyp(q,this.p);if(me>7&&me<34&&(i>8||(d<24&&d>5)))return q}return{x:L.WAKE[0][0],y:L.WAKE[0][1],z:L.WAKE[0][2]}}
 /** true while a closed door is being pushed open */
 door(x,z,dt){for(const w of this.G.W.doors){const d=w.d,cx=d.ax==='x'?d.p:d.c,cz=d.ax==='x'?d.c:d.p;if(Math.abs(d.y-this.p.y)>1||w.open>.6||d.lift)continue;const l=Math.hypot(cx-this.p.x,cz-this.p.z);if(l<1.25&&((cx-this.p.x)*x+(cz-this.p.z)*z)>0){if(!w.want){w.want=1;S.door({x:cx,y:d.y,z:cz});S.thud({x:cx,y:d.y,z:cz})}return true}}return false}
}
