// The night itself: the moon that runs out for every picture, things that are seen for a blink, and trouble that comes more and more often
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import*as A from'./audio.js';import{UI}from'./ui.js';import{gain,dark}from'./world.js';import{LN}from'./lines.js';
const S=A.S,PI=Math.PI,rnd=(a,b)=>a+Math.random()*(b-a),wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),pick=a=>a[Math.random()*a.length|0],mmss=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
/** seconds to find each ghost: plenty for the first, less for every one after it. (The fifth waits in the lift and has its own count.) */
export const LIMIT=[300,270,240,210,0,185,165,150];
const STAY=22;   // how long the moon stays covered
export class Night{
 constructor(c){this.c=c;this.flash=null;this.reset()}
 get G(){return this.c.G}
 get P(){return this.c.P}
 get n(){return this.c.shotN()}
 /** a new or a loaded night. s = saved record */
 reset(s){const G=this.c.G;this.jobs=[];this.dim=1;this.want=1;this.fl=0;this.over=0;this.sc=38;this.ur=55;this.gap=0;this.last='';this.once={};this.key='';this.tl=0;this.tm=0;this.bk=0;G.heat=0;G.tf=1;gain.value=1;dark.value.w=0;if(s&&s.tl>0){this.tl=Math.max(45,s.tl);this.tm=Math.max(this.tl,s.tm||0);this.key=s.z+'-'+s.g.filter(r=>r.done).length}UI.clock(-1);this.bulbs(1)}
 /** kept with the saved night */
 state(){return{tl:Math.round(this.tl),tm:this.tm}}
 bulbs(v){const W=this.c.W();for(const b of W&&W.bulbs||[])b.visible=!!v}
 /** another part of the school: everything that was going on stops */
 clear(){for(const g of this.G.ghosts)if(g.loan)g.back();this.jobs=[];this.want=1;this.dim=1;this.fl=0;this.over=0;this.bk=0;this.G.tf=1;gain.value=1;dark.value.w=0;this.gap=6;this.bulbs(1);UI.cls('bPhone','ring',0);if(this.fig)this.fig.visible=false;this.c.expo(1)}
 /** somebody has caught her: the same ghost, and the full time once more */
 caught(){this.clear();this.key='';this.sc=Math.max(this.sc,14);this.ur=Math.max(this.ur,20)}
 // ---- every frame of the game
 tick(dt){const{G,P}=this,z=L.ZID,sk=this.c.stalker();if(G.ride)return;
  this.clock(dt);G.heat=Math.max(0,Math.min(1,this.n/7*.80+(this.c.restZ()===1?.10:0)+(this.tl>0&&this.tl<45?.12:0)+(this.over>0?.2:0)));
  for(const j of[...this.jobs])if(j(dt)===true)this.jobs=this.jobs.filter(q=>q!==j);
  this.light(dt);if((this.mu=(this.mu||0)-dt)<0){this.mu=2;A.push(Math.max(G.heat,sk.st==='chase'?.9:0,this.over>0?1:0))}this.gap-=dt;const awake=G.ghosts.some(g=>!g.done&&!['idle','gone'].includes(g.st)),busy=P.busy||G.booking||awake||G.grace>0||sk.st==='chase'||sk.st==='peek'||this.over>0||this.gap>0||this.jobs.length;
  const run=dt*(1+1.25*G.heat);if(!busy||this.sc>1)this.sc-=run;if(!busy||this.ur>1)this.ur-=run;if(busy)return;
  if(this.ur<=0&&this.n>0&&(!G.lift||G.lift==='on'||G.lift==='gate')){if(this.urgent()){this.ur=rnd(50,74);this.gap=7;this.sc=Math.max(this.sc,9)}else this.ur=2.5}
  else if(this.sc<=0){if(this.scare()){this.sc=rnd(34,56);this.gap=6}else this.sc=2}}
 // ---- the moon
 /** time goes on while she searches, hides and runs from him, and stands still while a ghost is awake or a lock is being solved */
 clock(dt){const{G,P}=this,left=this.c.restZ(),n=this.n,k=L.ZID+'-'+n;if(!left||G.lift){if(this.tl||this.tm){this.tl=this.tm=0;UI.clock(-1)}this.key=G.lift?this.key:'';if(this.over>0)this.end();return}
  if(k!==this.key){this.key=k;this.tm=this.tl=LIMIT[Math.min(7,n)]||180;this.told=0;if(this.over>0)this.end();if(G.mode==='play')this.jobs.push((w=>t=>{const sk=this.c.stalker();if((w-=t)<0&&!P.hide&&sk.st!=='chase'&&!G.ghosts.some(g=>!g.done&&['aware','attack','rage'].includes(g.st))){UI.sub(`귀신을 찾을 시간 <b>${mmss(Math.max(1,this.tl))}</b>. 달이 다 가려지기 전에 찍자`,3800);return true}})(n?5.2:12.2))}
  if(this.over>0){this.over-=dt;UI.clock(0,0,2);if(this.over<=0)this.end(1);return}
  const awake=G.ghosts.some(g=>!g.done&&['aware','attack','rage'].includes(g.st));if(!awake&&!P.busy&&!G.booking&&!(G.grace>6))this.tl-=dt;
  const s=Math.max(0,this.tl);UI.clock(Math.ceil(s),s/this.tm,s<=30?1:0);
  if(s<60&&this.told<1&&this.tm>90){this.told=1;UI.sub('달이 가려지기까지 <b>1분</b> 남았다',2600);S.gust(.6)}
  if(s<=30&&this.told<2){this.told=2;UI.sub('<b>30초!</b> 달이 다 가려지면 톱장승이 너를 찾아낸다',3000);S.sting(.45)}
  if(s<=30){const q=Math.ceil(s*(s<10?2:1));if(q!==this.tk){this.tk=q;S.heart(s<10?.8:.45);if(s<10)S.tick()}}
  if(this.tl<=0)this.eclipse()}
 /** 달그늘: no moon, no lamps, and he knows where she is */
 eclipse(){const{G,P}=this,sk=this.c.stalker();this.over=STAY;this.want=.05;this.fl=.7;this.bulbs(0);S.sting(1);A.play('stop',null,{g:1});S.snuff();G.shake=.6;UI.cls('clock','over',1);UI.sub('달그늘이 졌다. <b>톱장승이 네가 있는 곳을 안다!</b> 숨자',4600);
  for(const g of G.ghosts)if(!g.done&&g.st==='idle'&&g.dist()>8&&!g.loan)g.move(1);if(sk.st==='off'){if(sk.wk>0){sk.wk=0;G.wakeAt()}}sk.fury(STAY)}
 /** the moon comes back; the next time is shorter */
 end(again){this.over=0;this.want=1;this.fl=.5;this.bulbs(1);this.c.stalker().fu=0;UI.cls('clock','over',0);if(again){this.tm=this.tl=Math.max(80,Math.round(this.tm*.62));this.told=0;S.good();UI.sub(`달빛이 돌아왔다. 이번에는 <b>${mmss(this.tm)}</b>. 귀신이 자리를 옮겼을 수 있다`,3800)}}
 // ---- light of the house: dims, flickers, goes out
 light(dt){const G=this.G;if(this.fl>0)this.fl-=dt;const act=this.fl>0||this.want<1||this.dim<.995||this.on;if(!act)return;this.on=1;this.dim+=(this.want-this.dim)*Math.min(1,dt*(this.want<this.dim?9:1.6));let k=this.dim;if(this.fl>0){this.fq=(this.fq||0)-dt;if(this.fq<0){this.fq=.03+Math.random()*.08;this.fv=Math.random()<.5?.12:1}k*=this.fv??1;G.tf=(this.fv??1)<.5?.25:1}else G.tf=1;
  gain.value=k;if(this.want===1&&this.dim>.99&&this.fl<=0){this.on=0;this.dim=1;gain.value=1;G.tf=1}}
 // ---- things seen for a blink
 body(){return pick(this.G.ghosts.filter(g=>!g.done&&g.st==='idle'&&!g.loan&&!g.ride&&g.dist()>6&&!['g_quilt','g_lock','g_lib'].includes(g.id)))||null}
 eye(){const c=this.c.cam.position;return{x:c.x,y:this.P.p.y+1.3,z:c.z}}
 /** a free place she is looking at, as far away as possible */
 ahead(lo,hi,wide=.45){const P=this.P,y=P.p.y,o=this.eye();let best=null;for(const a of[0,.15,-.15,.30,-.30,.45,-.45]){if(Math.abs(a)>wide)continue;const yaw=P.cy+a,d={x:Math.sin(yaw),y:0,z:Math.cos(yaw)},m=N.ray(o,d,hi+.7,true);for(let D=Math.min(hi,m-.7);D>=lo;D-=.8){const q={x:o.x+d.x*D,y,z:o.z+d.z*D},s=N.snap(q);if(s&&Math.hypot(s.x-q.x,s.z-q.z)<.45&&Math.abs(s.y-y)<.3&&N.sees(o,{x:s.x,y:s.y+1.3,z:s.z})){if(!best||D>best.D+1.2)best={p:s,D,yaw};break}}}return best}
 scare(){const n=this.n,K=['glimpse','glimpse','cross','behind','rattle','door'];if(n>0)K.push('call','cross','behind');if(n>1)K.push('face','behind');if(L.SKY)K.push('flashes','flashes');for(let i=0;i<5;i++){const k=pick(K);if(k===this.last)continue;if(this[k]()){this.last=k;return true}}return false}
 /** at the end of the corridor, for less than a second */
 glimpse(){const g=this.body(),a=this.G.phone?null:this.ahead(5.0,10.5);if(!g||!a)return false;const P=this.P,r=Math.atan2(P.p.x-a.p.x,P.p.z-a.p.z),stay=rnd(.55,1.0);let t=0,k=0;this.fl=.18;S.flick(a.p);g.lend(dt=>{t+=dt;const on=t>.14&&t<.14+stay;if(on&&!k){k=1;S.sting(.6);A.play('scream',null,{g:.14,rate:.55})}if(k===1&&!on){k=2;this.fl=.22;S.flick(a.p)}g.place(a.p,r,'aware',dt,on);return t>stay+.3});return true}
 /** somebody runs across, from one dark side to the other */
 cross(){const g=this.body(),a=this.G.phone?null:this.ahead(4.6,9.5,.3);if(!g||!a||['g_pool','g_face'].includes(g.id))return false;const e={x:Math.cos(a.yaw),z:-Math.sin(a.yaw)},o={x:a.p.x,y:a.p.y+.9,z:a.p.z},w=s=>Math.min(3.2,N.ray(o,{x:e.x*s,y:0,z:e.z*s},3.4,true)-.3),l=w(-1),m=w(1);if(l+m<2.3)return false;const s=Math.random()<.5?1:-1,A0=s>0?-l:-m,A1=s>0?m:l,v=4.4,q={...a.p};let t=0,f=0;g.lend(dt=>{t+=dt;const u=A0+v*t;q.x=a.p.x+e.x*s*u;q.z=a.p.z+e.z*s*u;f-=dt;if(f<0){f=.16;S.step(q,1.5)}if(!this.x0){this.x0=1;S.sting(.35)}g.place(q,Math.atan2(e.x*s,e.z*s),'attack',dt,u<A1,v);if(u>=A1){this.x0=0;return true}});return true}
 /** quick steps from behind that end right at her back, and a voice. Who turns round at once may see it */
 behind(){const P=this.P,G=this.G,o={x:P.p.x,y:P.p.y+1,z:P.p.z};if(P.hide||N.ray(o,{x:-Math.sin(P.cy),y:0,z:-Math.cos(P.cy)},4.5,true)<4.2)return false;const g=this.body(),see=g&&!G.phone&&Math.random()<.55;let t=0,n=0,w=0,y1=0,k=0;this.jobs.push(dt=>{t+=dt;const d=Math.max(.7,6.4-t*4.3),b={x:P.p.x-Math.sin(P.cy)*d,y:P.p.y,z:P.p.z-Math.cos(P.cy)*d};if(d>.75&&n<t/.165){n++;S.step(b,1.35)}
   if(d<=.75&&!w){w=1;y1=P.cy;A.line(pick(['w1','w2','w3','w4'].filter(i=>LN[i]))||'g_help',{p:{x:b.x,y:P.p.y+1.2,z:b.z},ref:4,g:1.25});S.breath(null,.25)}
   if(w){k+=dt;if(see&&k<2.6&&Math.abs(wrap(P.cy-y1))>1.9){const a=this.ahead(1.3,2.2,.2);if(a&&!g.loan&&g.st==='idle'){let q=0;const r=Math.atan2(P.p.x-a.p.x,P.p.z-a.p.z);A.play('scream',null,{g:.8,rate:1.2});S.sting(1);G.shake=.9;this.fl=.3;g.lend(dt=>{q+=dt;g.place(a.p,r,'aware',dt,q<.34);return q>.5})}return true}if(k>2.6)return true}});return true}
 /** something knocks from inside a locker as she goes by */
 rattle(){const P=this.P,o=this.c.HIDE.filter(o=>['locker','stall','cabinet'].includes(o.t)&&Math.abs(o.y-P.p.y)<1&&Math.hypot(o.x-P.p.x,o.z-P.p.z)<4.2&&P.hide!==o).sort((a,b)=>Math.hypot(a.x-P.p.x,a.z-P.p.z)-Math.hypot(b.x-P.p.x,b.z-P.p.z))[0];if(!o)return false;let t=0,n=0;this.jobs.push(dt=>{t+=dt;if(n<1){n=1;S.rattle(o);S.thud(o);this.G.shake=.35}if(n<2&&t>.55){n=2;S.rattle(o);S.thud(o);this.G.shake=.45}if(n<3&&t>1.5){n=3;S.whisper(o,.7)}return t>1.6});return true}
 /** a door that was open slams, or a closed one opens slowly by itself */
 door(){const P=this.P,o=this.eye(),D=this.c.W().doors.filter(w=>{const d=w.d,x=d.ax==='x'?d.p:d.c,z=d.ax==='x'?d.c:d.p,e=Math.hypot(x-P.p.x,z-P.p.z);return!d.lift&&!d.gate&&!N.locked.has(d.id)&&Math.abs(d.y-P.p.y)<1&&e>2.4&&e<9});const w=pick(D.filter(w=>w.want))||pick(D);if(!w)return false;const q={x:w.m.position.x,y:w.d.y,z:w.m.position.z};if(w.want){w.want=0;w.spd=5;S.door(q);setTimeout(()=>{S.thud(q);this.G.shake=Math.max(this.G.shake,.3);w.spd=0},170)}else{w.want=1;w.slow=1;A.play('creak',q,{g:.9,ref:6,rate:1.15})}return true}
 /** a missed call from herself */
 call(){if(this.once.call||this.P.hide)return false;this.once.call=1;S.buzzphone(null);setTimeout(()=>{if(this.G.mode==='play'){UI.sub(`부재중 전화 1통. 발신자: <b>${this.c.save.name}</b>`,3600);S.whisper(null,.5)}},900);return true}
 /** in the picture of the phone, and nowhere else: a face that fills it */
 face(){const G=this.G,g=this.body();if((this.once.face||0)>=2||!g||!G.phone||G.tab!=='cam'||G.aim||['g_tag'].includes(g.id))return false;this.once.face=(this.once.face||0)+1;const P=this.P;let t=0,k=0;g.lend(dt=>{t+=dt;if(!k){k=1;S.sting(1);A.play('scream',null,{g:.75,rate:1.25});G.shake=.7;UI.glitch(.7)}if(t<.42){g.grab(dt,this.c.cam,.25+t*1.4,P.cy);g.show(0)}else g.a.root.visible=false;return t>.5});return true}
 /** lightning over the field, and for that moment they stand there, nearer every time */
 flashes(){const P=this.P,sc=this.c.scene;if(!L.SKY)return false;if(!this.fig){const m=new T.MeshBasicMaterial({color:0x04060a,fog:false}),g=new T.Group(),b=new T.CylinderGeometry(.13,.20,1.05,10),h=new T.SphereGeometry(.105,12,10),l=new T.CylinderGeometry(.055,.045,.5,7);for(let i=0;i<7;i++){const f=new T.Group(),p=(q,x,y,z,r=0)=>{const o=new T.Mesh(q,m);o.position.set(x,y,z);o.rotation.z=r;f.add(o)};p(b,0,.78,0);p(h,(i%3-1)*.03,1.44,0);p(l,-.07,.25,0);p(l,.07,.25,0);p(l,-.21,.92,0,-.12);p(l,.21,.92,0,.12);g.add(f)}g.visible=false;sc.add(g);this.fig=g}if(this.fig.parent!==sc)sc.add(this.fig);
  const D=[13,9,6][Math.min(2,this.near||0)];this.near=((this.near||0)+1)%3;const yaw=P.cy;this.fig.children.forEach((f,i)=>{const a=yaw+(i-3)*.17,x=P.p.x+Math.sin(a)*D,z=P.p.z+Math.cos(a)*D,s=N.snap({x,y:0,z});f.visible=!!s&&Math.hypot(s.x-x,s.z-z)<1.4;f.position.set(x,0,z);f.rotation.y=a+PI});let t=0,k=0;this.jobs.push(dt=>{t+=dt;const on=t<.10||t>.19&&t<.40;this.c.expo(on?t<.10?4.2:1+3.4*(1-(t-.19)/.21):1);this.fig.visible=on||t>.10&&t<.19;if(!k&&t>.02){k=1;S.sting(.4)}if(k<2&&t>.55){k=2;S.boom(1)}if(t>.6){this.c.expo(1);this.fig.visible=false;return true}});return true}
 // ---- trouble
 urgent(){const n=this.n,z=L.ZID,K=['ring','ring'];if(n>1)K.push('blackout','stomp');if(n>2&&z<4)K.push('cast','cast','march','march','blackout');if(n>4)K.push('stomp','march');if(L.SKY)K.push('stomp','stomp');for(let i=0;i<6;i++){const k=pick(K);if(k===this.lastU&&K.length>2)continue;if(this[k]()){this.lastU=k;return true}}return false}
 /** the phone rings out loud: take it out, or he hears it */
 ring(){const{G,P}=this;if(G.phone||P.hide)return false;let t=0,n=0,r=0;UI.sub('휴대폰이 울린다! <b>휴대폰</b>을 꺼내 꺼야 한다',3000,1);UI.cls('bPhone','ring',1);this.jobs.push(dt=>{t+=dt;if(t>r){r+=2.0;S.ring(null)}if(G.phone){UI.cls('bPhone','ring',0);S.click();UI.sub(`끊었다. 발신자: <b>${pick([this.c.save.name,'없는 번호','000-0000-0000'])}</b>`,2600);return true}const R=[0,14,22,32,60][Math.min(4,Math.floor(t/1.7))];if(R&&n<Math.floor(t/1.7)){n++;G.noise(P.p,R,'item')}if(t>7.4){UI.cls('bPhone','ring',0);UI.sub('벨소리가 멈췄다. <b>톱장승이 온다</b>',2600);return true}});return true}
 blackout(sec=rnd(15,20)){if(L.SKY)return false;const G=this.G;let t=0;this.want=.03;this.fl=.45;this.bulbs(0);S.snuff();UI.sub('정전이다. <b>전등</b>에 의지하자',2800);this.jobs.push(dt=>{t+=dt;if(!this.b2&&t>sec*.45){this.b2=1;S.whisper(null,.7)}if(t>sec){this.b2=0;this.want=1;this.fl=.6;this.bulbs(1);S.flick(null);return true}if(this.over>0)return true});return true}
 /** the loudspeaker gives her away */
 cast(){const{G,P}=this,sk=this.c.stalker(),id=['t1','t2','t3'][(this.ci=((this.ci??-1)+1)%3)],tx={t1:'찾았다. 거기 있네.',t2:'뛰지 마. 발소리, 다 들려.',t3:'숨어도 소용없어.'}[id];if(!sk.on||!LN[id])return false;const sp={x:P.p.x+4,y:P.p.y+2.6,z:P.p.z};S.chime(sp);let t=0,k=0;this.jobs.push(dt=>{t+=dt;if(!k&&t>2.1){k=1;UI.sub(`<i style="color:#8fc7e8">교내 방송</i>${tx}`,3000,1);A.line(id,{p:sp,ref:14,g:1.3})}if(k===1&&t>2.3+LN[id][1]){k=2;G.noise(P.p,99,'item');UI.sub('방송이 네 위치를 알려 줬다. <b>자리를 옮기자</b>',3000);return true}});return true}
 /** he breaks through somewhere close, but not in sight */
 stomp(){const{G,P}=this,sk=this.c.stalker();if(!sk.on||P.hide||Math.hypot(sk.p.x-P.p.x,sk.p.z-P.p.z)<14&&Math.abs(sk.p.y-P.p.y)<1)return false;let q=null;const o={x:P.p.x,y:P.p.y+1.3,z:P.p.z};for(let i=0;i<60&&!q;i++){const s=N.randomSpot(Math.random,s=>Math.abs(s.y-P.p.y)<.4&&Math.hypot(s.x-P.p.x,s.z-P.p.z)>9&&Math.hypot(s.x-P.p.x,s.z-P.p.z)<17);if(s&&!N.sees(o,{x:s.x,y:s.y+1.5,z:s.z})){const r=N.reach(s,P.p);if(r>10&&r<30)q=s}}if(!q)return false;Object.assign(sk.p,q);sk.path=[];S.smash(q);setTimeout(()=>A.play('saw',q,{g:.9,ref:10,max:60}),620);G.shake=.7;UI.sub('쾅! 문이 부서지는 소리. <b>톱장승이 가까이 있다</b>',3200);sk.st='check';sk.lure=false;sk.goal=N.snap(P.p)||P.p;sk.route(sk.goal);return true}
 /** the lamps of the corridor go out one after the other, towards her. Then his lamp comes on at the far end */
 march(){const{G,P}=this,sk=this.c.stalker();if(L.SKY||!sk.on||P.hide||this.want<1)return false;const o={x:P.p.x,y:P.p.y+1.2,z:P.p.z};let best=null;for(const[x,z]of[[1,0],[-1,0],[0,1],[0,-1]]){const c=x*Math.sin(P.cy)+z*Math.cos(P.cy);if(c<.5)continue;const m=N.ray(o,{x,y:0,z},26,true);if(m>11&&(!best||m>best.m))best={x,z,m}}if(!best)return false;const far=N.snap({x:P.p.x+best.x*(best.m-1.2),y:P.p.y,z:P.p.z+best.z*(best.m-1.2)});if(!far||Math.abs(far.y-P.p.y)>.3)return false;
  const base=P.p.x*best.x+P.p.z*best.z,v=dark.value;v.set(best.x,best.z,base+best.m+1,1);let t=0,i=0,st=0;const N_=Math.max(3,Math.floor((best.m-4.5)/3.2));UI.sub('불이 하나씩 꺼진다…',2600,1);this.jobs.push(dt=>{t+=dt;if(!st){if(t>.62*(i+1)-.3){i++;const D=best.m-3.2*i;v.z=base+Math.max(3.6,D);const q={x:P.p.x+best.x*D,y:P.p.y+3,z:P.p.z+best.z*D};S.flick(q);S.thud(q);G.shake=Math.max(G.shake,.22);if(i>=N_){st=1;t=0}}}
   else if(st===1){if(t>.9){st=2;t=0;if(sk.st!=='chase'&&sk.st!=='peek'){Object.assign(sk.p,far);sk.path=[];sk.yaw=Math.atan2(-best.x,-best.z);A.play('laugh',far,{g:1,ref:16,max:70});UI.sub('어둠 끝에 <b>톱장승</b>이 있다! 숨자',2800);sk.st='check';sk.lure=false;sk.goal=N.snap(P.p)||P.p;sk.route(sk.goal)}}}
   else if(t>11){v.w=0;this.fl=.4;S.flick(null);return true}});return true}
}
