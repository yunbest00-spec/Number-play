// 톱장승: he sees what his chest lamp lights, and hears what is loud. The longer the night, the closer he keeps to the child.
import*as T from'three';import*as L from'./level.js';import{E}from'./ease.js';import{hard}from'./chapters.js';import*as N from'./nav.js';import{stalkerAnim}from'./chars.js';import{setProbe}from'./world.js';import*as A from'./audio.js';import{UI}from'./ui.js';import{gaze}from'./acting.js';
const S=A.S,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),hyp=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z)+Math.abs(a.y-b.y)*2.2;
/** half opening of his lamp; what it lights up is what he can see */
export const CONE=.78;
export class Stalker{
 constructor(a,G){this.a=a;this.G=G;this.p={x:9.6,y:0,z:47.6};this.yaw=Math.PI;this.st='off';this.path=[];this.todo=[];this.sp=0;this.see=0;this.t=0;this.wait=0;this.step=0;this.lg=6;this.rp=0;this.fu=0;this.easy=0;this.V=new T.Vector3();a.root.visible=false}
 wake(p){if(p)Object.assign(this.p,p);this.st='patrol';this.path=[];this.todo=[];this.see=0;this.fu=0;this.a.root.visible=true;this.eng=this.eng||A.engine()}
 sleep(){this.st='off';this.fu=0;this.a.root.visible=false;if(this.eng)this.eng.set(this.p,0)}
 get heat(){return this.G.heat||0}
 get on(){return this.st!=='off'&&this.st!=='cut'}
 /** two of them at once is more than a person can deal with: while she has a ghost before the lens or behind her he does not notice her. Later in the story he does, from half as far; on the hard level always. 0 = deaf and blind, 1 = as ever */
 get dull(){const G=this.G;return this.st==='chase'||E.k>2||!(G.duel>0)?1:G.tight()<.6?0:.5}
 /** the moment a ghost begins to show itself he turns and goes somewhere else */
 shoo(p){if(!this.on||this.dull>0)return;this.fu=0;this.see=0;if(hyp(this.p,p)>20)return;let b=null,bd=0;for(let i=0;i<30;i++){const q=N.randomSpot(Math.random),d=q?hyp(q,p):0;if(d>bd&&isFinite(N.reach(this.p,q))){bd=d;b=q;if(d>26)break}}if(b){this.st='patrol';this.todo=[];this.wait=0;this.round=0;this.route(b)}}
 /** any noise in the building comes through here */
 hear(p,r,why){if(!this.on||this.st==='chase'||this.st==='peek'||this.G.grace>0||!(r*=this.dull))return false;const d=Math.hypot(p.x-this.p.x,p.z-this.p.z)+Math.abs(p.y-this.p.y)*1.7;if(d>r*(this.easy>0?.7:1.15))return false;const q=N.snap(p)||p;if(this.st!=='check'||hyp(q,this.goal||q)>2.5){this.route(q)}this.st='check';this.goal=q;this.lure=why==='item';this.t=0;if(!this.told||this.told<(this.G.t0*1000)-9000){this.told=(this.G.t0*1000);UI.ear('<b>톱장승이 소리를 들었다</b>',1);setTimeout(()=>UI.ear('',0),2600);A.play('laugh',this.p,{g:.8,ref:8,max:44})}return true}
 /** after he has caught her he goes to look somewhere else first */
 rest(p,sec){this.easy=sec;this.fu=this.reel=this.over=0;this.todo=[];this.path=[];this.see=0;if(!this.on)return;this.st='patrol';if(hyp(this.p,p)<24){let b=null,bd=0;for(let i=0;i<40;i++){const q=N.randomSpot(Math.random),d=q?hyp(q,p):0;if(d>bd&&isFinite(N.reach(q,p))){bd=d;b=q;if(d>30)break}}if(b)Object.assign(this.p,b)}}
 /** for a while he knows where the child is */
 fury(sec){if(!this.on)return;this.fu=Math.max(this.fu,sec);this.ft=0;if(this.st!=='chase'){this.st='check';this.lure=false;this.path=[]}A.play('laugh',this.p,{g:1,ref:16,max:80})}
 route(q){this.path=N.path(this.p,q)||[];this.rp=0}
 /** how far his lamp shows him a child who stands, or who is down */
 range(low,ch){const G=this.G,lit=G.light||G.phone,hot=this.heat;return((low?ch?12:lit?10.2:6.6:ch?17:lit?14.8:10)+hot*(low?.8:2.6))*(this.easy>0&&!ch?.72:1)+(this.fu>0?low?1.5:3:0)}
 /** nothing in between. He looks over desks and tables, but not at a child who is down behind them */
 open(low){const P=this.G.P;if(low&&N.shield(this.p,P.p))return false;return N.sees({x:this.p.x,y:this.p.y+1.65,z:this.p.z},{x:P.p.x,y:P.p.y+(low?P.flat>.25?.44:.56:1.12),z:P.p.z},null,low)}
 /** light in the dark. 1. her beam falls on him, from whatever side; 2. he looks along the corridor and sees the lamp itself; 3. he sees the bright patch she throws on a wall.
  * Answers how strongly he notices it; gp = the place he goes to */
 glare(){const G=this.G,P=G.P,t=G.torch;this.gp=null;if(!G.light||!t||G.mode!=='play'||G.grace>0||P.hide||G.ride||!this.dull)return 0;const o=t.position,d=this.gd=this.gd||new T.Vector3(),e=this.ge=this.ge||{x:0,y:0,z:0};d.copy(t.target.position).sub(o).normalize();e.x=this.p.x;e.y=this.p.y+1.45;e.z=this.p.z;const x=e.x-o.x,y=e.y-o.y,z=e.z-o.z,l=Math.hypot(x,y,z);
  if(l<17&&(x*d.x+y*d.y+z*d.z)/Math.max(.01,l)>(l<4?.88:.945)&&N.sees(o,e)){this.gp=P.p;return l<9?3.2:2.2}if(this.easy>0)return 0;
  const a=Math.abs(wrap(Math.atan2(-x,-z)-this.yaw));if(l<21&&a<1.10&&N.sees(e,o)){this.gp=P.p;return l<14?1.4:.75}
  const m=N.ray(o,d,13);if(m<12.9){const q={x:o.x+d.x*(m-.15),y:o.y+d.y*(m-.15),z:o.z+d.z*(m-.15)},u=q.x-this.p.x,v=q.z-this.p.z,k=Math.hypot(u,v);if(k<9.5&&Math.abs(q.y-this.p.y-1.1)<2.2&&Math.abs(wrap(Math.atan2(u,v)-this.yaw))<CONE+.30&&N.sees(e,q)){this.gp=N.snap({x:q.x,y:this.p.y,z:q.z})||P.p;return 1.15}}return 0}
 /** what the lamp shows him */
 sight(){const G=this.G,P=G.P,d=hyp(P.p,this.p),low=P.mode==='crouch',ch=this.st==='chase';this.sh=null;const du=this.dull;if(G.grace>0||d>21||P.hide||!du)return 0;const a=Math.abs(wrap(Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z)-this.yaw));
  // behind a cabinet only the light in her hand can give her away
  if(low&&(this.sh=N.shield(this.p,P.p))){const lit=(G.light||G.phone)&&d<8.5&&a<CONE+.25&&G.mode==='play';if(lit&&!(this.lk>G.t0)){this.lk=G.t0+6;UI.sub(G.phone?'<b>휴대폰 불빛</b>이 새어 나간다!':'<b>전등 불빛</b>이 새어 나간다!',2200)}return lit?.42:0}
  if(d>this.range(low,ch)*du||a>(ch?1.4:d<9?CONE+.10:CONE)||!this.open(low))return 0;return low&&!ch&&N.beside(P.p).length?1.5:(d<3.5?6:d<6?3.4:d<10?2.2:1.6)*(low&&d>2.2?.55:1)}
 /** for a child who is down: 1 = he would not see her from where he is, 2 = he would if he turned round, 0 = he is far away */
 cover(){const G=this.G,P=G.P,t=G.t0;if(!this.on||G.grace>0||this.reel>0||P.mode!=='crouch'||hyp(P.p,this.p)>17||Math.abs(P.p.y-this.p.y)>1.2||this.st==='chase'&&hyp(P.p,this.p)<2.4){this.cv=0;return 0}const v=this.st==='round'&&hyp(P.p,this.p)<6?4:hyp(P.p,this.p)<this.range(true,this.st==='chase')+.3&&this.open(true)?2:1;if(v!==this.cq){this.cq=v;this.ct=t}if(!this.cv||t-this.ct>.2)this.cv=v;return this.cv}
 /** hiding places near a point, the nearest first */
 near(p,r,n){return this.G.HIDE.filter(o=>Math.abs(o.y-p.y)<1&&Math.hypot(o.x-p.x,o.z-p.z)<r).sort((a,b)=>Math.hypot(a.x-p.x,a.z-p.z)-Math.hypot(b.x-p.x,b.z-p.z)).slice(0,n)}
 /** he knows she could be behind it: from his side he bends over the top and looks down */
 loom(b){return{loom:1,b,t:'low',x:(b.x0+b.x1)/2,y:b.y0,z:(b.z0+b.z1)/2,h:b.y1-b.y0}}
 lows(p,r,n){return N.LOW.filter(b=>Math.abs(b.y0-p.y)<.3&&b.y1-b.y0>.8&&!b.cur).map(b=>[Math.hypot((b.x0+b.x1)/2-p.x,(b.z0+b.z1)/2-p.z),b]).filter(q=>q[0]<r).sort((a,b)=>a[0]-b[0]).slice(0,n).map(q=>this.loom(q[1]))}
 update(dt){const G=this.G,P=G.P,a=this.a;if(!this.on)return;this.t+=dt;if(this.fu>0)this.fu-=dt;if(this.easy>0)this.easy-=dt;if(this.over>0)this.over-=dt;const s=G.mode==='play'?this.sight():0,d=hyp(P.p,this.p),hot=this.heat;this.see=Math.max(0,Math.min(1,this.see+(s?s*dt:-dt*.45)));if(s){this.last={...P.p};this.lt=(this.G.t0*1000)}
  // a light that is not his own
  if((this.gk=(this.gk||0)-dt)<=0){this.gk=.08;this.gv=this.glare()}this.gl=Math.max(0,Math.min(1,(this.gl||0)+(this.gv?this.gv*dt:-dt*.7)));
  if(this.gl>=.5&&this.gp&&this.st!=='chase'&&this.st!=='peek'&&!(this.reel>0)&&(this.gn=(this.gn||0)-dt)<=0){this.gn=.7;const q=N.snap(this.gp)||this.gp,first=this.st!=='check'||!this.lit;this.st='check';this.lure=false;this.lit=1;this.goal=q;this.t=0;this.route(q);if(first&&!(this.gt_>G.t0)){this.gt_=G.t0+7;UI.ear('<b>톱장승이 불빛을 봤다</b>',1);setTimeout(()=>UI.ear('',0),2600);A.play('laugh',this.p,{g:.9,ref:9,max:48});G.shake=Math.max(G.shake,.16);G.glared&&G.glared()}}
  if(this.lit&&this.gv>1.3&&this.st==='check')this.yaw+=wrap(Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z)-this.yaw)*Math.min(1,dt*6);if(this.st!=='check')this.lit=0;
  let sp=0,look='patrol';
  if(this.see>=.62&&this.st!=='chase'){const long=G.t0-(this.lc??-99)>13;this.st='chase';this.t=0;this.path=[];this.todo=[];this.beat=long&&d>4.2?.62:0;this.run=0;A.play('laugh',this.p,{g:1,ref:12,max:50});S.sting(.9);G.shake=Math.max(G.shake,.38);if(long&&d>3.4&&G.meet&&G.meet())return;UI.sub('들켰다! <b>숨거나 멀리 달아나자</b>',2600);A.music('explore',1.0)}
  // in his rage he keeps coming to where she is
  if(this.fu>0&&this.st!=='chase'&&this.st!=='peek'&&(this.ft=(this.ft||0)-dt)<=0){this.ft=2.2;if(!P.hide){this.goal=N.snap(P.p)||P.p;if(hyp(this.goal,this.p)>1.5){this.st='check';this.lure=false;this.route(this.goal)}}}
  if(this.reel>0){ // the saw has gone over her and drags him round
   this.reel-=dt;look='over';this.path=[];const k=1.45-this.reel;this.yaw+=dt*(k<.55?4.6:k<.95?.7:0)*this.rd;if(this.reel<=0)this.rp=0}
  else if(this.st==='chase'&&this.beat>0&&!P.hide){ // for the blink of an eye he only looks: the head snaps round, the saw goes up and howls
   this.lc=G.t0;this.beat-=dt;this.run=1.5;look='spot';this.path=[];this.yaw+=wrap(Math.atan2(P.p.x-this.p.x,P.p.z-this.p.z)-this.yaw)*Math.min(1,dt*11)}
  else if(this.st==='chase'){this.lc=G.t0;sp=(3.58+.04*hard(L.ZID)+.24*hot+(this.fu>0?.08:0))*E.saw;if(this.run>0){this.run-=dt;sp*=1.16}look='chase';const seen=(this.G.t0*1000)-(this.lt||0);if(P.hide){if(P.hideSeen){const f=this.front(P.hide);if(Math.hypot(f.x-this.p.x,f.z-this.p.z)<.7&&Math.abs(f.y-this.p.y)<1)return G.caught('saw');this.to(f,dt)}else{this.lose(G.t0*1000-(this.lt||0)<2600?P.hide:null)}}
   else if((d>17&&seen>1800)||seen>6400)this.lose();else if(this.sh&&seen>430&&d>1.35)this.lose(null,this.sh);else{const q=seen<3000?P.p:this.last;if(s&&Math.abs(P.p.y-this.p.y)<.1&&N.straight(this.p,P.p))this.path=[{...P.p}];else this.to(q,dt)}
   if(d<.98&&Math.abs(P.p.y-this.p.y)<1&&!P.hide&&G.mode==='play'&&G.grace<=0){if(P.mode!=='crouch'||this.over>0)return G.caught('saw');this.swing()}}
  else if(this.st==='check'){sp=this.fu>0?3.0:this.lure?2.65:2.45;if(!this.path.length){this.st='search';this.t=0;this.wait=1.1;this.home={...this.p};this.todo=this.near(this.p,6,1+(hot>.35?1:0));if(this.sh&&Math.random()<.7)this.todo.unshift(this.loom(this.sh));else if(Math.random()<.45)this.todo.unshift(...this.lows(this.p,5,1));this.span=(this.lure?7:8.5)+this.todo.length*4.5}}
  else if(this.st==='peek'){look='peek';const o=this.at,lm=G.looming&&G.looming.o===o;if(o)this.yaw+=wrap(Math.atan2((lm?P.p.x:o.x)-this.p.x,(lm?P.p.z:o.z)-this.p.z)-this.yaw)*Math.min(1,dt*5);
   // while his face is over her she must not move
   if(lm&&(G.looming.t+=dt)>.55&&(P.mode!=='crouch'||P.sp>.16||G.light||G.phone)){G.looming=null;this.at=null;this.sh=null;this.see=1;this.last={...P.p};this.lt=G.t0*1000;this.st='search';UI.sub('움직였다! <b>들켰다!</b>',1800);return}
   if((this.wait-=dt)<=0&&!G.peeking){this.st='search';this.wait=0;this.at=null;if(lm){G.looming=null;G.loomed&&G.loomed();if(Math.random()<.26+.34*hot){const q=N.snap(P.p);if(q){this.route(q);if(this.path.length){this.st='round';this.wait=6;UI.sub('이쪽으로 <b>돌아온다!</b> 움크린 채 반대쪽으로 돌자',2600)}}}}}}
  else if(this.st==='round'){look='search';sp=.92;if((this.wait-=dt)<=0||!this.path.length){this.st='search';this.wait=.5;this.path=[]}}
  else if(this.st==='search'){look='search';sp=1.62;if(!this.home)this.home={...this.p};if(this.wait>0){this.wait-=dt;sp=0}
   else if(!this.path.length){const o=this.todo[0];if(o){const f=this.stand(o);if(Math.hypot(f.x-this.p.x,f.z-this.p.z)<.5){this.todo.shift();this.at=o;this.st='peek';this.wait=1.9;if(o.loom){this.wait=2.9;S.creak(this.p);if(N.shield(this.p,P.p)===o.b&&P.mode==='crouch'&&G.mode==='play')G.loom(o)}else if(P.hide===o&&G.mode==='play')G.peek(o);else S.rattle(o)}else{this.route(f);if(!this.path.length)this.todo.shift()}}
    else{this.wait=.9+Math.random()*.8;for(let i=0;i<12;i++){const q=N.snap({x:this.home.x+(Math.random()-.5)*10,y:this.home.y,z:this.home.z+(Math.random()-.5)*10});if(q&&hyp(q,this.home)<7){this.route(q);break}}}}if(this.t>this.span&&!this.todo.length){this.st='patrol';this.path=[]}}
  else{sp=1.55;if(this.wait>0){this.wait-=dt;sp=0;look='search'}else if(!this.path.length){this.wait=Math.random()<.35?1.2+Math.random()*1.6:0;const w=this.round&&this.near(this.p,4.5,1)[0];this.round=0;if(w&&Math.random()<.25+.45*hot){this.home={...this.p};this.todo=[w];this.span=5;this.t=0;this.st='search'}else{this.route(this.pick());this.round=1}}
   this.lg-=dt;if(this.lg<0){this.lg=13+Math.random()*12;A.play('laugh',this.p,{g:.75,ref:6,max:36})}}
  // walk along the route
  if(sp&&this.path.length){const n=this.path[0],dx=n.x-this.p.x,dz=n.z-this.p.z,l=Math.hypot(dx,dz);if(l<.18||l<.55&&this.path.length>1&&N.straight(this.p,this.path[1])){this.path.shift()}else{const ch=this.st==='chase',w=Math.atan2(dx,dz),q=wrap(w-this.yaw),tr=ch?6:3.6;this.yaw+=Math.max(-dt*tr,Math.min(dt*tr,q));const aim=sp*(Math.abs(q)>1?.35:1)*(N.tread(this.p.x,this.p.z,this.p.y,this.O=this.O||{d:0})&&this.O.d?.68:1)*(!ch&&this.path.length===1?Math.min(1,.25+l*1.3):1);if(this.door(dx/l,dz/l,dt)){sp=0}else{this.go=(this.go||0)+(aim-(this.go||0))*Math.min(1,dt*(ch?7:4.5));const k=Math.min(l,this.go*dt);this.p.x+=dx/l*k;this.p.z+=dz/l*k;const g=N.ground(this.p.x,this.p.z,this.p.y+.1);if(g>=0)this.p.y+=(g-this.p.y)*Math.min(1,dt*14);this.step+=k;if(!a.root.visible&&this.step>.80){this.step=0;S.heavy(this.p)}}}}else sp=0;if(!sp)this.go=0;if(a.root.visible&&a.gait&&a.gait.hit){a.gait.hit=0;this.step=0;S.heavy(this.p)}
  if(look==='search'&&!sp&&this.st!=='peek')this.yaw+=Math.sin(this.t*1.1)*dt*1.4;
  if(L.ZID===4&&this.p.z>33.2)this.p.z=33.2;   /* the school gate */this.sp+=(sp-this.sp)*Math.min(1,dt*8);a.root.position.set(this.p.x,this.p.y,this.p.z);a.root.rotation.y=this.yaw;
  const far=d>27&&!G.cine;a.root.visible=!far;if(!far){// he bends as deep as her hiding place is low, and his face turns to her
   const hid=this.st==='peek'&&P.hide&&P.hide===this.at,lm=this.st==='peek'&&this.at&&this.at.loom,c=G.cam.position;a.deep=hid?Math.max(0,Math.min(1,(1.32-(c.y-this.p.y))/.95)):lm?.50:.55;stalkerAnim(a,dt,look==='over'||look==='spot'?look:d<1.6&&this.st==='chase'?'swing':look,this.sp);
   gaze(a,dt,hid?c:lm?this.V.set(this.at.x+(P.p.x-this.at.x)*.6+Math.cos(this.yaw)*Math.sin(this.t*1.9)*.8,this.p.y+.35,this.at.z+(P.p.z-this.at.z)*.6-Math.sin(this.yaw)*Math.sin(this.t*1.9)*.8):(this.st==='chase'&&!P.hide&&look!=='over')?this.V.set(P.p.x,P.p.y+(P.mode==='crouch'?.7:1.2),P.p.z):null,this.gq=this.gq||{w:.85,k:7,lim:1.0,body:.25,dn:.9,noeyes:1})}if(a.saw)a.saw.userData.spin(this.st==='chase'?this.t*3.1:this.t*.25);
  this.eng&&this.eng.set(this.p,this.st==='chase'?1:this.st==='check'||this.fu>0?.55:.18);this.pr=(this.pr||0)-dt;if(this.pr<0&&!far){this.pr=.12;for(const k in a.mats)if(a.mats[k].userData.P)setProbe(a.mats[k],this.p.x,this.p.y,this.p.z,1.5)}}
 /** a wide blow at the height of his chest: it goes over a child who is down, once. The next one comes lower */
 swing(){const G=this.G;this.over=8;this.reel=1.45;this.rd=1;this.sp=this.go=0;S.whoosh(G.P.p,1.2);S.heavy(this.p);G.shake=.55;UI.sub('톱이 <b>머리 위로</b> 지나갔다! 지금 달아나자',2400)}
 /** his wooden face comes down to hers */
 grab(dt,cam,k,yaw){const a=this.a,s=Math.sin(yaw),c=Math.cos(yaw),q=Math.min(1,k/.25),D=1.45-.36*q*q*(3-2*q);a.root.visible=true;a.root.rotation.set(0,yaw+Math.PI,0);a.root.position.set(cam.position.x+s*D,this.p.y,cam.position.z+c*D);stalkerAnim(a,dt,'swing',0);if(a.saw)a.saw.userData.spin(this.t*3.4);this.t+=dt;const b=a.b;b[1].rotation.x+=.30*q;b[2].rotation.x+=.34*q;b[3].rotation.x+=-.10;b[4].rotation.x+=-.24*q;b[4].rotation.z+=.20*q+Math.sin(this.t*41)*.02;a.root.updateMatrixWorld(true);b[4].getWorldPosition(this.V);this.V.y+=.10;a.root.position.x+=cam.position.x+s*D-this.V.x;a.root.position.y+=cam.position.y+.08-this.V.y;a.root.position.z+=cam.position.z+c*D-this.V.z;a.root.updateMatrixWorld(true);b[4].getWorldPosition(this.V);this.V.y+=.06;return this.V}
 to(q,dt){this.rp-=dt;if(this.rp<=0||!this.path.length){this.route(q);this.rp=.7}}
 /** out of sight: he looks into the hiding places round the point where he saw her last */
 lose(first,box){const hot=this.heat;this.st='search';this.t=0;this.wait=.9;this.path=[];this.home={...(this.last||this.p)};this.see=0;this.todo=this.near(this.home,8.5,4).sort(()=>Math.random()-.5).slice(0,1+(hot>.25?1:0)+(hot>.6?1:0));if(box)this.todo=[this.loom(box),...this.todo.slice(0,1)];else if(!first&&Math.random()<.5)this.todo=[...this.lows(this.home,6,1),...this.todo].slice(0,3);if(first){this.todo=[first,...this.todo.filter(o=>o!==first)].slice(0,3);this.wait=.4}this.span=9+this.todo.length*4.5;UI.sub('놓친 것 같다… 숨을 만한 곳을 <b>뒤지고 있다</b>',2600)}
 front(h){if(h.loom)return this.stand(h);return N.snap({x:h.fx??h.x+Math.sin(h.r)*.8,y:h.y,z:h.fz??h.z+Math.cos(h.r)*.8})||h}
 /** where he stands to look into it: a step back when there is room, so that his face can be seen from inside */
 stand(h){if(h.loom){const b=h.b,P=this.G.P.p,on=N.shield(this.p,P)===b,cl=(v,a,c)=>Math.max(a,Math.min(c,v)),x=cl(on?P.x:h.x,b.x0+.18,b.x1-.18),z=cl(on?P.z:h.z,b.z0+.18,b.z1-.18);let r=null,m=1e9;for(const q of[[x,b.z0-.42],[x,b.z1+.42],[b.x0-.42,z],[b.x1+.42,z]]){const s=N.snap({x:q[0],y:h.y,z:q[1]});if(!s||Math.hypot(s.x-q[0],s.z-q[1])>.36||Math.abs(s.y-h.y)>.1||Math.hypot(s.x-P.x,s.z-P.z)<.95)continue;const d=hyp(s,this.p);if(d<m){m=d;r=s}}return r||{...this.p}}const f=this.front(h),l=Math.hypot(f.x-h.x,f.z-h.z)||1,q={x:f.x+(f.x-h.x)/l*.74,y:f.y,z:f.z+(f.z-h.z)/l*.74},s=N.snap(q);return s&&Math.hypot(s.x-q.x,s.z-q.z)<.35&&Math.abs(s.y-f.y)<.1&&N.straight(s,f)?s:f}
 /** patrol points lean towards the child, more and more, but he does not know where the child is */
 pick(){const P=this.G.P.p,hot=this.heat,c=[];for(let i=0;i<26&&c.length<7;i++){const q=N.randomSpot(Math.random,q=>{const r=L.roomOf(q);return r&&r!=='lift'&&r!=='road'&&!['nurse','art','empty','wc1','wc2','wc3','wc4','wc5','coun','terr','music','council'].includes(r)&&!/^(\d{3}|n[abk])[msbvh]$/.test(r)||Math.random()<.25+.3*hot});if(!q)break;const d=hyp(q,P),me=hyp(q,this.p);if(me>6&&me<36&&d>(this.easy>0?15:4.5))c.push([d,q])}if(!c.length)return{x:L.WAKE[0][0],y:L.WAKE[0][1],z:L.WAKE[0][2]};c.sort((a,b)=>a[0]-b[0]);return(Math.random()<.42+.45*hot&&!(this.easy>0)?c[0]:c[Math.random()*c.length|0])[1]}
 /** true while a closed door is being pushed open */
 door(x,z,dt){for(const w of this.G.W.doors){const d=w.d,cx=d.ax==='x'?d.p:d.c,cz=d.ax==='x'?d.c:d.p;if(Math.abs(d.y-this.p.y)>1||w.open>.6||d.lift)continue;const l=Math.hypot(cx-this.p.x,cz-this.p.z);if(l<1.25&&((cx-this.p.x)*x+(cz-this.p.z)*z)>0){if(!w.want){w.want=1;w.slow=0;S.door({x:cx,y:d.y,z:cz});S.thud({x:cx,y:d.y,z:cz})}return true}}return false}
}
