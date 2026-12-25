// The way through the chapters: rides between the floors, voices of the friends, notes; the gate and the way home of chapter 1. The others: ch2.js, ch3.js, ch4.js
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import*as A from'./audio.js';import{UI,h}from'./ui.js';import{Ghost,GHOSTS,makeGhost}from'./ghosts.js';import{human,stalkerAnim,loadChar}from'./chars.js';import{gain,setProbe,probeLit}from'./world.js';import{V}from'./ver.js';import{LN}from'./lines.js';import{reach,grip,gesture,gaze,start,hand}from'./acting.js';import{Breath,Motes,mouth}from'./fx.js';import{B}from'./chars.js';import{CHAP,STOP,chOf,ord,outside}from'./chapters.js';import*as C2 from'./ch2.js';import*as C3 from'./ch3.js';import*as C4 from'./ch4.js';
const S=A.S,PI=Math.PI,later=(ms,f)=>setTimeout(f,ms),mix=(a,b,k)=>a+(b-a)*k,sm=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k)},CAB={x:13,z:42},SC={2:C2,3:C3,4:C4};
const FILES={g_dine:['g_dinea','g_dineb'],g_surg:['g_surg','g_surgb']};
/** pages from the night guard's desk */
const NOTES={1:[{id:'n1',x:15.75,z:23.6,h:1.02,r:.3,t:'숙직 일지  12월 20일',b:['분실물 상자의 휴대폰이 또 울렸다. 배터리도 없는데.','받으면 아무 말이 없고, 앨범에는 빈 사진만 여덟 장 있다. 사진 밑에 방 이름이 적혀 있다.','주인을 찾지 못했다. 교장 선생님은 버리지 말라고 하신다.']}],
 2:[{id:'n2',x:40.55,z:35.0,h:.76,r:1.2,y:3.9,t:'숙직 일지  12월 22일',b:['4층 끝 방의 문패를 떼었다. 무슨 방이었는지 아무도 기억하지 못한다.','의자 하나가 강당 쪽 유리창을 보고 있다. 치워도 아침이면 그 자리에 있다.','이름을 잊으면 자리에 묶이는 모양이다. 불러 줄 사람이 없으니까.']}],
 3:[{id:'n3',x:1.62,z:77.15,h:1.12,r:.1,t:'5학년 1반 출석부',b:['우리 반은 스물한 명이다. 그런데 출석부는 스물두 줄이다.','마지막 줄은 지워도 다시 생긴다. 글씨가 매일 조금씩 또렷해진다.','오늘은 네 이름처럼 보인다.']}],
 4:[{id:'n4',x:-6.12,z:31.8,h:.30,r:.35,big:1,t:'받침돌에 새긴 글',b:['문을 지키는 장승. 나쁜 것이 이 문을 ▒▒▒▒ 못하게 세움.','아래에 분필로 적은 글이 있다. ‘작년 겨울부터 장승이 안 보임. 누가 뽑아 갔나?’']}],...C2.NOTES,...C3.NOTES,...C4.NOTES};
export class Chapter{
 constructor(c){this.c=c;this.ev={};this.nm=[];this.run=0;this.skip=false;this.bd=null}
 get G(){return this.c.G}
 /** what belongs to chapters 2, 3 and 4 */
 get s(){return SC[chOf(L.ZID)]}
 get sx(){return this.c.save.look.sex==='boy'?'m':'g'}
 /** a new or a loaded night */
 reset(ev){this.run++;this.ev={...(ev||{})};this.G.ride=0;this.cur=null;this.pre=null}
 /** everything that belongs to the part of the school one has just come to */
 enter(){const{scene,mesh}=this.c;this.leave();const w=this.grp=new T.Group();scene.add(w);
  for(const o of NOTES[L.ZID]||[]){const y=o.y||0;const it={...o,y};if(!o.big){const m=mesh(e=>{e.box(0,0,0,.19,.006,.26,[.93,.90,.80]);for(let i=0;i<7;i++)e.box((i%3)*-.008,.0065,-.09+i*.028,.13-(i%3)*.02,.001,.006,[.25,.22,.24])});m.position.set(o.x,y+o.h,o.z);m.rotation.y=o.r;setProbe(m.material,o.x,y+1,o.z,2.2);m.material.userData.P&&m.material.userData.P.value.forEach(v=>v.addScalar(.10));w.add(m)}this.nm.push(it)}
  if(L.ZID===3)this.board();if(!outside(L.ZID))this.cabin();if(this.s)this.s.enter(this)}
 /** inside of the lift: rails, buttons and the number of the floor over the door */
 cabin(){const m=this.c.mesh(e=>{const s=[.62,.64,.66],k=[.10,.11,.12];for(const y of[.92]){e.rod([-1.62,y,-1.4],[-1.62,y,1.62],.018,s,'metal');e.rod([1.62,y,-1.0],[1.62,y,1.62],.018,s,'metal');e.rod([-1.62,y,1.62],[1.62,y,1.62],.018,s,'metal')}for(const[x,z]of[[-1.66,-1.2],[-1.66,.2],[-1.66,1.4],[1.66,-.8],[1.66,.3],[1.66,1.4]])e.box(x,.89,z,.06,.06,.05,s);
   e.box(1.26,.88,-1.62,.30,.92,.03,[.70,.71,.72],'metal');for(let i=0;i<5;i++)e.box(1.20,1.02+i*.12,-1.602,.062,.062,.014,i===4?[.95,.62,.20]:[.86,.84,.76]);for(let i=0;i<2;i++)e.box(1.33,1.02+i*.12,-1.602,.055,.055,.014,i?[.25,.55,.35]:[.60,.18,.14]);e.box(1.26,1.66,-1.602,.20,.07,.01,k);e.box(0,2.36,-1.62,.62,.26,.05,k)});m.position.set(CAB.x,0,CAB.z);setProbe(m.material,CAB.x,1,CAB.z,1.5);this.grp.add(m);
  const c=document.createElement('canvas');c.width=128;c.height=56;const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;this.num=s=>{const g=c.getContext('2d');g.fillStyle='#0a0506';g.fillRect(0,0,128,56);g.fillStyle='#ff5a30';g.font='800 44px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(s,64,31);t.needsUpdate=true};this.num(STOP[L.ZID][1]);const o=new T.Mesh(new T.PlaneGeometry(.50,.21),new T.MeshBasicMaterial({map:t,toneMapped:false,color:0xd8d8d8}));o.position.set(CAB.x,2.49,CAB.z-1.592);this.grp.add(o)}
 leave(){if(this.grp){this.c.scene.remove(this.grp);this.grp.traverse(o=>{if(o.geometry)o.geometry.dispose();const m=o.material;if(m){if(m.map&&m.map.isCanvasTexture)m.map.dispose();m.dispose()}});this.grp=null}this.nm=[];this.bd=null}
 notes(){return this.nm}
 read(o){const{G}=this;this.ev[o.id]=1;if(this.s&&this.s.read)this.s.read(this,o);S.paper(null);G.paused=1;A.duck(.3,.2);const w=t=>typeof t==='function'?t(this.c.save):t;UI.dialog(h('div',{class:'note'},h('h2',{text:w(o.t)}),...o.b.map(t=>h('p',{text:w(t)}))),h('div',{class:'row'},h('button',{class:'btn p',text:'덮기',on:{click:()=>{S.paper(null);this.c.resume()}}})))}
 /** the board in the hero's own class: somebody has called the roll */
 board(){const c=document.createElement('canvas');c.width=1024;c.height=384;const g=c.getContext('2d'),s=this.c.save;g.fillStyle='#1d3a31';g.fillRect(0,0,1024,384);for(let i=0;i<70;i++){g.fillStyle=`rgba(200,214,204,${Math.random()*.035})`;g.fillRect(Math.random()*900,Math.random()*340,80+Math.random()*260,14+Math.random()*40)}g.textBaseline='middle';const ch=(t,x,y,z,a=.86,r=0)=>{g.save();g.translate(x,y);g.rotate(r);g.font=`700 ${z}px "Nanum Pen Script","Gaegu","Noto Sans KR","Noto Sans CJK KR",sans-serif`;g.fillStyle=`rgba(232,236,226,${a})`;g.fillText(t,0,0);g.restore()};
  ch('12월 25일  결석',60,60,46);s.friends.forEach((n,i)=>{ch(n,90+i*210,150,58,.8-i*.14,-.02+i*.02);g.strokeStyle='rgba(222,120,110,.75)';g.lineWidth=6;g.beginPath();g.moveTo(80+i*210,156);g.lineTo(96+i*210+n.length*56,144);g.stroke()});ch('출석',60,246,46);ch(s.name,190,246,64,.95);ch('그리고 하나 더',90,330,50,.42,-.015);for(let i=0;i<2600;i++){g.fillStyle=`rgba(29,58,49,${Math.random()*.5})`;g.fillRect(Math.random()*1024,Math.random()*384,2.4,1.6)}
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;const q=new T.MeshLambertMaterial({map:t});probeLit(q);const m=new T.Mesh(new T.PlaneGeometry(3.34,1.04),q);m.receiveShadow=true;m.position.set(4,1.5,76.40);setProbe(q,4,1,77.2,1.4);this.grp.add(m)}
 // ---- small tools for the scenes
 next(){const G=this.G;return new Promise(r=>{if(G.manual){G.pump=dt=>{G.pump=null;r(dt)};return}const l=performance.now();requestAnimationFrame(()=>r(Math.min(.05,(performance.now()-l)/1000||.016)))})}
 /** one picture: length, camera(share, seconds), things that happen at a time */
 async shot(sec,cf,ev=[],tick){const{cam,scene,draw}=this.c;let t=0;const e=[...ev].sort((a,b)=>a[0]-b[0]);while(t<sec&&!this.skip){while(e.length&&e[0][0]<=t)e.shift()[1]();const dt=await this.next();if(this.G.paused)continue;t+=dt;this.G.t0+=dt;this.c.doors(dt);const end=tick&&tick(t,dt,Math.min(1,t/sec))===true;const[p,q,f,r]=cf(sm(t/sec),t);cam.position.set(...p);if(cam.fov!==f){cam.fov=f;cam.updateProjectionMatrix()}cam.up.set(0,1,0);cam.lookAt(...q);if(r)cam.rotateZ(r);{const h=hand(this.G.t0,.95*Math.min(1.2,(f||50)/42));cam.rotateY(h[0]);cam.rotateX(h[1]);cam.rotateZ(h[2])}this.c.lights();A.listen(cam.position,Math.atan2(q[0]-p[0],q[2]-p[2]));draw(scene,cam);if(end)break}for(const q of e)if(q[2])q[1]()}
 cap(name,col,text,id,o={}){UI.sub(`<i style="color:${col}">${name}</i>${text}`,(LN[id]?LN[id][1]:2)*1000+(o.more||600),this.G.mode==='cine'?0:1);A.line(id,{g:o.g||1.15,p:o.p||null,ref:o.ref||9});const f=/^(q\d|h\d)/.test(id)&&this.c.me().face;if(f)f.say(this.len(id),id)}
 len(id){return(LN[id]||[0,2])[1]}
 door(){return this.c.W().doors.find(w=>w.d.lift)}
 // ---- the lift
 cleared(){const G=this.G,id=this.run,z=L.ZID;if(G.mode!=='play'){if(G.mode!=='title')later(900,()=>id===this.run&&this.cleared());return}if(G.lift||L.ZID!==z)return;if(this.s)return this.s.cleared(this);
  if(z===4){G.lift='gate';UI.sub('앨범의 마지막 칸이 찼다. <b>교문으로 달리자!</b>',4600);later(1400,()=>{if(id===this.run)this.cap(this.c.save.name,'#e9dfb8','교문이다! 조금만 더!','q2'+this.sx)});G.noise({x:0,y:0,z:20},60,'item');this.c.snap();return}
  if(z===3&&!this.ev.e3){this.ev.e3=1;this.cap(this.c.save.friends[0],'#f0a9b6','다 찍었어? 그럼 나가. 뒤돌아보지 말고.','e3',{more:900});later(6200,()=>id===this.run&&this.liftOn());return}this.liftOn()}
 liftOn(){const G=this.G;if(G.lift||outside(L.ZID))return;G.lift='on';UI.sub(`이 층의 사진을 다 모았다. <b>${STOP[L.ZID][0]} 엘리베이터</b>에 불이 들어왔다`,4200);S.ding({x:13,y:0,z:40});this.c.snap()}
 async call(){const{G,P}=this.c;if(G.lift==='wait')return UI.sub('오는 중이다. 버티자',1500);if(G.lift!=='on')return UI.sub(G.lift==='open'?'문이 열려 있다':'전원이 꺼져 있다. 이 층의 사진을 다 모아야 움직일 것 같다',2400);const id=this.run;P.busy=1;const o=ord(L.ZID)-1,e=chOf(L.ZID)-1,ok=await UI.puzzle(['pin','memo','wire'][(o+e)%3],[8,13,9][(o+e)%3]-e*.4,'엘리베이터를 불러오자');P.busy=0;if(id!==this.run)return;const q={x:13,y:0,z:39.6};if(!ok){S.rattle(q);G.noise(q,16);return}this.ahead(L.ZID+1);G.lift='wait';G.liftT=[16,20,24][o]+e*2;S.lift(q);UI.sub('엘리베이터가 온다. 소리를 듣고 <b>톱장승이 온다!</b>',3600);later(1500,()=>id===this.run&&G.noise(q,60,'item'));if(o>0||e>0)later(3200,()=>id===this.run&&G.lift==='wait'&&this.c.night().blackout(G.liftT+1))}
 /** called every frame while one is playing */
 tick(dt){const{G,P}=this.c,p=P.p,z=L.ZID;if(G.ride)return this.s&&this.s.count?this.s.count(this,dt):this.count(dt);if(this.s&&this.s.tick(this,dt))return;if(z===4)return this.yard(dt);if(outside(z))return;const w=this.door(),inn=p.z>40.35&&p.x>11.25&&p.x<14.75&&p.z<43.8&&p.y<1;
  if(G.lift==='wait'){G.liftT-=dt;if(G.liftT<=0){G.lift='open';S.ding({x:13,y:0,z:40});UI.sub('도착했다! <b>엘리베이터에 타자</b>',3600);w.want=1}}
  if(G.lift==='open'&&inn&&p.z>40.95){this.ride();return}
  if(!G.lift||G.lift==='on'){if(inn)w.want=1;else if(w.want&&p.z<39.2){w.want=0;S.door({x:13,y:0,z:40.2})}}
  if(z===3&&!this.ev.r51&&L.roomOf(p)==='r51'){this.ev.r51=1;S.whisper({x:4,y:1,z:78},.9);this.cap(this.c.save.friends[2],'#f2c879','내 이름이… 생각이 안 나.','e1',{p:{x:4,y:1.2,z:78},ref:7,more:1200})}}
 /** the next part is fetched while one waits for the lift */
 ahead(to){const G=this.G;if(this.got===this.run+'-'+to)return;this.got=this.run+'-'+to;for(const f of!outside(to)?[`./bk/b${to}.bin`,`./img/lm${to}.jpg`]:[])fetch(V(f)).then(r=>r.arrayBuffer()).catch(()=>{});for(const r of G.book)if(r.z===to&&!/quilt|lift|last/.test(r.id))for(const n of FILES[r.id]||[r.id])loadChar(n).catch(()=>{});if(this.s&&this.s.ahead)this.s.ahead(this,to)}
 // ---- between the floors
 async ride(){const{G,P,cam,me,save,scene}=this.c,z=L.ZID,id=this.run,to=z+1,on=()=>id===this.run;G.mode='cine';G.lift='end';this.skip=false;this.c.quiet();const w=this.door();w.want=0;S.door({x:13,y:0,z:40.2});me().root.visible=false;UI.show('hud',0);UI.bars(1);UI.sub('');A.music('');gain.value=1;Object.assign(P.p,{x:CAB.x,y:0,z:CAB.z});P.sp=0;P.cy=P.yaw=PI;P.cp=0;if(save.seen['ride'+z])UI.skip(()=>this.skip=true);
  // the next floors are fetched while the doors close
  this.ahead(to);const rec=G.book.find(r=>r.id==='g_lift');if(this.s){await this.s.ride(this,z,on);if(!on())return;UI.skip(null);save.seen['ride'+z]=1;return this.land(to,id,on)}if(z===2&&rec&&!rec.done)this.pre=makeGhost('g_lift').catch(()=>null);
  const sh=t=>Math.sin(t*41)*.0035,up=z<3;
  await this.shot(5.4,(k,t)=>[[13,1.34+sh(t)*(t>2?1:0),43.0],[13+Math.sin(t*.5)*.12,1.58,40.2],60],[[1.6,()=>{A.line(up?'l_up':'l_down',{g:1});UI.sub(up?'“올라갑니다.”':'“내려갑니다.”',2200)}],[2.0,()=>S.lift(null)],[2.4,()=>this.num(up?'▲':'▼')],...(z===1?[[3.2,'2'],[4.8,'3']]:z===2?[[4.3,'4']]:[[3.0,'4'],[3.8,'3'],[4.6,'2']]).map(([t,s])=>[t,()=>{this.num(s);S.tick()}])]);
  if(!on())return;
  if(z===2&&rec&&!rec.done){UI.skip(null);this.skip=false;await this.over(rec);if(!on())return;save.seen.ride2=1}
  UI.skip(null);save.seen['ride'+z]=1;await this.shot(1.5,(k,t)=>[[13,1.34+sh(t),43.0],[13,1.42,40.2],58],[[.05,()=>this.num({1:'3',2:'5',3:'1'}[z])],[.2,()=>{S.ding(null)}],[.5,()=>{A.line('l_open',{g:1});UI.sub('“문이 열립니다.”',1500)}]]);if(!on())return;await this.land(to,id,on)}
 /** the next part of the house is there */
 async land(to,id,on){const{G,save}=this.c;
  await UI.fade(1,650);if(!on())return;UI.sub('');this.skip=false;for(;;){try{await this.c.go(to);break}catch(e){console.warn('ride',e);if(!on())return;await new Promise(r=>UI.dialog(h('h2',{text:'다음 층을 불러오지 못했습니다'}),h('p',{style:'margin:4px 0 14px',text:'인터넷 연결을 확인한 뒤 다시 눌러 주세요.'}),h('button',{class:'btn p',text:'다시 시도',on:{click:()=>{UI.panel('dlg',0);r()}}})))}}if(!on())return;save.seen['z'+to]=1;UI.fade(0,900);await(this.s?this.s.arrive(this,to):to===4?this.outside():this.arrive(to));if(on())this.c.snap()}
 /** a new night in chapter 2, 3 or 4 */
 async begin(again){const id=this.run;this.skip=false;await this.s.begin(this,again);if(id===this.run)this.c.snap()}
 /** goal line and button for the last way out of a chapter */
 goal(){return this.s&&this.s.goal?this.s.goal(this):null}
 way(){return this.s?this.s.way(this):'교문으로 나가자'}
 gateName(w){return this.s&&this.s.gateName?this.s.gateName(this,w):'교문 열기'}
 /** the common beginning of a new part: doors open, music, he follows after a while */
 here(o){const{G}=this.c;if(!outside(L.ZID)&&o.lift!==false){this.door().want=1;S.door({x:13,y:0,z:40.2})}G.mode='play';G.lift=null;G.dim=undefined;G.grace=o.grace||16;UI.bars(0);UI.show('hud',1);this.c.hudOn();A.music('explore',.85);if(o.sub)UI.sub(o.sub,o.ms||4000);if(o.wake)this.c.wake(o.wake,o.say,o.at)}
 /** after so many ms, if one is still playing the same part */
 soon(ms,f){const id=this.run,z=L.ZID;later(ms,()=>{if(id===this.run&&z===L.ZID&&this.G.mode==='play')f()})}
 async arrive(z,slot){const{G,P,save}=this.c,id=this.run,on=()=>id===this.run&&G.mode==='play';this.door().want=1;S.door({x:13,y:0,z:40.2});G.mode='play';G.lift=null;G.grace=16;A.music('explore',.85);
  UI.sub(z===2?'3층. 휴대폰 지도에서 <b>귀신이 있는 방</b>을 확인하자':'5층. 우리 교실이 있는 층이다. <b>지도</b>를 확인하자',3800);
  if(z===2&&!this.ev.pa){later(4600,()=>{if(!on())return;this.ev.pa=1;this.cap(save.name,'#e9dfb8','어? 여기, 3층인데.','q1'+this.sx);const f=save.friends[1],sp={x:20,y:2.6,z:37};later(3200,()=>{if(!on())return;S.chime(sp);later(2300,()=>{if(!on())return;this.cap(f+' (교내 방송)','#8fc7e8','아, 아. 마이크 테스트.','d1',{g:1.3});later(this.len('d1')*1000+300,()=>{if(!on())return;this.cap(f+' (교내 방송)','#8fc7e8','야, 너 아직 학교야? 문이 다 잠겼어. 5학년 교실로 올라와.','d2',{g:1.3});later(this.len('d2')*1000+700,()=>{if(!on())return;this.cap(f+' (교내 방송)','#8fc7e8','근데… 너 뒤에, 누구야?','d3',{g:1.3,more:1400});later(this.len('d3')*1000,()=>S.sting(.5))})})})})})}
  if(z===3&&!this.ev.up5)later(5200,()=>{if(!on())return;this.ev.up5=1;this.cap(save.friends[0],'#f0a9b6','얼굴이 사진에 남아야, 이름이 돌아온대.','e2',{p:{x:20,y:1.4,z:37.8},ref:9,more:1200})});
  this.c.wake(z===2?24000:15000,z===2?'계단에서 무거운 발소리가 올라온다. <b>톱장승</b>이다':'쿵… 쿵… <b>톱장승</b>이 5층까지 따라왔다')}
 // ---- 정원 초과: five in the lift, and only the phone can see four of them
 async over(rec){const{G,P,save}=this.c,id=this.run,a=await this.pre;if(!a||id!==this.run)return;let fl=1;const flick=(t,dt)=>{gain.value+=((Math.random()<.12?.10:fl)-gain.value)*Math.min(1,dt*18)};S.rattle(null);G.shake=.9;fl=.42;
  await this.shot(1.5,(k,t)=>{const s=Math.max(0,1-t)*.05;return[[13+(Math.random()-.5)*s,1.34+(Math.random()-.5)*s,43.0],[13,1.42,40.2],58,(Math.random()-.5)*s]},[[.1,()=>UI.sub('덜컹!',900)]],flick);
  await this.shot(6.2,(k,t)=>[[13,1.34,43.0-k*.6],[13+Math.sin(t*.8)*.5*k,1.5+k*.12,40.2],58],[[.5,()=>{this.num('만원');A.line('l_over',{g:1});UI.sub('“정원이… 초과되었습니다.”',2700)}],[3.4,()=>{A.line('l_one',{g:1});UI.sub('“한 명은, 내려 주세요.”',2600)}],[4.6,()=>S.whisper(null,.6)]],flick);if(id!==this.run)return;
  const g=new Ghost('g_lift',a,G,GHOSTS.g_lift.at[2],'lift');g.rec=rec;rec.room='lift';G.ghosts.push(g);this.cur={g,t:19,sw:5.4,fl:.42};G.ride=1;P.busy=1;P.mode='walk';G.batt=Math.max(G.batt,48);UI.bars(0);UI.show('hud',1);G.mode='play';A.music('explore',.6);UI.sub('아무도 없는데… <b>휴대폰</b>으로 둘러보자',4200);
  await new Promise(r=>this.done=r);if(id!==this.run)return;this.done=null;G.ride=0;P.busy=0;this.cur=null;if(G.phone)this.c.phone(false,1);gain.value=1;this.num('▲');S.lift(null);G.mode='cine';UI.show('hud',0);UI.bars(1);A.music('');G.lift='end';await this.shot(2.6,(k,t)=>[[13,1.34,42.4+k*.6],[13,1.42,40.2],58],[[.2,()=>UI.sub('불이 돌아왔다. 다시 올라간다',2000)]])}
 count(dt){const{G,P}=this.c,c=this.cur;if(!c)return;const g=c.g;if(g.done){if(this.done&&!c.end){c.end=1;later(G.manual?50:1700,()=>this.done&&this.done())}gain.value+=(1-gain.value)*Math.min(1,dt*2);return}
  P.p.x=CAB.x;P.p.z=CAB.z;P.p.y=0;c.t-=dt*(g.shown?1:.45);c.sw-=dt;gain.value+=((Math.random()<.06?.08:c.fl*(.35+.65*Math.max(0,c.t)/19))-gain.value)*Math.min(1,dt*16);
  if(c.sw<=0){c.sw=3.7+Math.random()*1.6;if(g.focus<.55){g.a.cur=(g.a.cur+1+(Math.random()*3|0))%4;g.focus=0;const w=g.a.crew[g.a.cur].root.position;S.whisper({x:13+w.x,y:1.3,z:42+w.z},.9)}}
  UI.goal(`정원 초과. ${Math.max(0,Math.ceil(c.t))}초`,g.shown?'이쪽을 보는 한 명을 찍자':'휴대폰으로 둘러보자');if(c.t<=0&&!c.bad){c.bad=1;this.again(c)}}
 async again(c){const{G}=this.c,id=this.run;G.mode='down';G.caughtN++;c.g.a.all=1;S.sting(1.2);A.line('eek'+this.sx,{g:1.3});A.play('scream',null,{g:.8});G.shake=1.4;if(G.phone)this.c.phone(false,1);await UI.fade(1,500);if(id!==this.run)return;c.g.a.all=0;c.g.focus=0;c.g.st='idle';c.g.cool=0;c.t=21;c.sw=5.4;c.bad=0;G.batt=Math.max(G.batt,48);await new Promise(r=>later(700,r));if(id!==this.run)return;G.mode='play';UI.fade(0,700);UI.sub('불이 다시 들어왔다. <b>이쪽을 보는 한 명</b>을 찾자',3200)}
 // ---- outside
 async outside(){const{G,P,me,cam,save}=this.c,id=this.run;UI.show('hud',0);UI.bars(1);A.music('night',.5,2);const m=me();m.root.visible=true;if(m.phone)m.phone.visible=false;S.gust(.9);let z=1.2;const sx=this.sx;
  await this.shot(6.4,(k,t)=>[[mix(4.6,3.4,k),mix(1.0,1.25,k),mix(13.5,11.2,k)],[mix(.3,0,k),mix(2.4,1.1,k),mix(0,4.4,k)],mix(44,36,k)],[[.3,()=>UI.sub('1층. 현관문이 열려 있다',2400)],[1.0,()=>S.door({x:0,y:0,z:.3})],[3.8,()=>UI.sub('앨범에 빈칸이 하나 남았다. <b>운동장</b>이다',2800)]],(t,dt)=>{const go=t>1.4&&z<5.2;if(go)z+=dt*1.9;const y=z<2.66?.48:z<3.2?.32:z<3.75?.16:0;m.root.position.set(0,y,z);m.root.rotation.y=0;human(m,dt,go?'walk':'idle',go?1.9:0,{look:go?0:Math.sin(t*1.3)*.5,ground:(x,q)=>q<2.66?.48:q<3.2?.32:q<3.75?.16:0});this.c.probe(0,y,z);if(m.gait&&m.gait.hit)S.step({x:0,y:0,z},.6)});if(id!==this.run)return;
  Object.assign(P.p,{x:0,y:0,z:5.2});P.cy=P.yaw=0;P.cp=-.04;UI.bars(0);UI.show('hud',1);this.c.hudOn();G.mode='play';G.lift=null;G.grace=14;A.music('explore',.7);this.c.wake(12000,'현관 유리문이 다시 열린다. <b>톱장승</b>이 따라 나왔다',{x:0,y:0,z:4.6})}
 yard(dt){const{G,P}=this.c;this.wind=(this.wind??4)-dt;if(this.wind<0){this.wind=9+Math.random()*9;S.gust(.35+Math.random()*.4)}if(P.p.z>35.1&&G.lift==='gate'&&this.G.mode==='play')this.home()}
 async gate(w_){if(this.s)return this.s.gate(this,w_);const{G,P}=this.c,id=this.run,w=this.c.W().doors[0],q={x:0,y:0,z:33.4};if(G.lift!=='gate'){S.rattle(q);G.noise(q,10);return UI.sub('빗장이 저절로 걸려 있다. 앨범의 <b>마지막 칸</b>이 비어 있다',2800)}P.busy=1;const ok=await UI.puzzle('wire',10,'교문의 빗장을 풀자');P.busy=0;if(id!==this.run)return;if(!ok){S.rattle(q);G.noise(q,30);return UI.sub('덜컹! 소리가 운동장에 울렸다',2000)}N.locked.delete('gt');w.want=1;S.gate(q);G.noise(q,60,'item');UI.sub('교문이 열린다! <b>밖으로!</b>',3000)}
 /** he does not follow beyond the gate */
 async home(){const{G,P,me,save,stalker,scene,cam}=this.c,id=this.run,on=()=>id===this.run,m=me(),sk=stalker(),sx=this.sx,w=this.c.W().doors[0];G.mode='cine';G.lift='end';this.skip=false;this.c.quiet(1);UI.show('hud',0);UI.bars(1);UI.sub('');UI.dread(0);A.music('');if(save.seen.home)UI.skip(()=>this.skip=true);w.want=1;w.open=Math.max(w.open,.9);
  m.root.visible=true;if(m.phone)m.phone.visible=false;const big=sk.a;sk.st='cut';big.root.visible=true;let hz=35.2,hr=0,bz=24,lamp=1,saw=1,at=null,pn=0,fe=0,bt=1;this.air&&this.air.dispose();const air=this.air=new Breath(scene,12),P3=(x,y,z)=>new T.Vector3(x,y,z),face=(n)=>{if(m.face)m.face.mood(n)};face('scared');sk.eng&&sk.eng.set({x:0,y:0,z:28},1);
  const pose=(dt,h,hs,b,bs)=>{m.root.position.set(.25,0,hz);m.root.rotation.y=hr;human(m,dt,h,hs,{look:0,at,pant:pn,fear:fe,calm:hs||fe||pn?0:1,gz:{k:5.5,body:.35,w:ear?.62:1}});if(fe||pn)m.b[2].rotateZ(Math.sin(G.t0*44)*.006);this.c.probe(.25,0,hz);air.update(dt,1);if((bt-=dt)<0){bt=pn>.3?.95:2.5;const[q,d]=mouth(m);air.puff(q,d,pn>.3?1.1:.75)}big.root.position.set(-.2,0,bz);big.root.rotation.y=0;sk.p={x:-.2,y:0,z:bz};sk.yaw=0;stalkerAnim(big,dt,b,bs);if(big.saw)big.saw.userData.spin(saw>.1?G.t0*3*saw:0);for(const k in big.mats)if(big.mats[k].userData.P)setProbe(big.mats[k],0,0,bz,1.5);G.lampK=lamp;if(ear>0){ear=Math.min(1,ear+dt*2);m.root.updateMatrixWorld(true);const hd=m.b[B.head].getWorldPosition(new T.Vector3()),hq=m.b[B.head].getWorldQuaternion(new T.Quaternion()),X=P3(-1,0,0).applyQuaternion(hq),Y=P3(0,1,0).applyQuaternion(hq),Z=P3(0,0,1).applyQuaternion(hq),k=sm(ear);
   // the phone stays at the ear wherever the head turns
   reach(m,'R',hd.clone().addScaledVector(X,.128).addScaledVector(Z,.030).addScaledVector(Y,-.050),k,P3(X.x*.8,-.8,X.z*.8+.2));grip(m,'R',Y.clone().addScaledVector(X,-.12).addScaledVector(Z,.10),X.clone().negate().addScaledVector(Z,.3),k*.9)}};let ear=0;
  // 1. out of the gate, he is close behind
  await this.shot(3.4,(k,t)=>[[mix(2.3,1.7,k),mix(1.0,1.25,k),mix(43.4,42.6,k)],[.1,1.25,mix(33,35,k)],mix(40,36,k)],[[.1,()=>A.play('laugh',{x:0,y:1,z:28},{g:1,ref:14,max:60})]],(t,dt)=>{hz=Math.min(39.2,hz+dt*3.6);bz=Math.min(32.9,bz+dt*3.7);pose(dt,hz<39.1?'run':'idle',hz<39.1?3.9:0,bz<32.8?'chase':'post',bz<32.8?3.6:0)});
  // 2. he stands at the line of the gate
  await this.shot(4.6,(k,t)=>[[mix(1.3,.9,k),mix(1.55,1.62,k),mix(36.2,35.4,k)],[-.2,1.72,32.9],mix(38,30,k)],[[.2,()=>S.sting(.5)],[2.6,()=>S.gust(.8)]],(t,dt)=>{hr=PI;pn=.38;at=P3(-.2,1.75,32.9);face('gasp');saw=Math.max(0,1-Math.max(0,t-1.2)/1.6);sk.eng&&sk.eng.set({x:0,y:0,z:33},saw*.9);pose(dt,'idle',0,'post',0)});if(!on())return;
  // 3. the child looks back
  let ev3=0;  await this.shot(this.len('q3'+sx)+2.2,(k,t)=>[[mix(-1.5,-1.2,k),1.30,mix(37.2,37.5,k)],[.25,1.26,39.2],mix(32,29,k)],[[.8,()=>this.cap(save.name,'#e9dfb8','왜… 안 따라오지?','q3'+sx)]],(t,dt)=>{saw=0;lamp=.42;fe=1;pn=.36;pose(dt,'idle',0,'post',0);if(t>.05&&!ev3){ev3=1;face('scared')}if(ev3===1&&t>this.len('q3'+sx)+.9){ev3=2;face('tense')}});
  // 4. the gate closes by itself. He stays there like a post
  await this.shot(6.0,(k,t)=>[[mix(.8,1.6,k),mix(1.35,1.7,k),mix(40.6,45.5,k)],[-.2,mix(1.6,1.5,k),32.9],mix(36,33,k)],[[.6,()=>{w.want=0;w.spd=.30;S.gate({x:0,y:0,z:34})}],[2.4,()=>UI.sub('톱장승은 교문을 넘지 않았다',3000)]],(t,dt)=>{lamp=Math.max(.04,.6-Math.max(0,t-3)/3);pose(dt,'idle',0,'post',0)});if(!on())return;
  sk.eng&&sk.eng.set({x:0,y:0,z:33},0);await UI.fade(1,this.skip?200:900);if(!on())return;
  // 5. on the way home
  at=null;fe=0;pn=0;face('calm');A.music('night',.6,2);let ringing=0;UI.fade(0,1200);
  // for a call the phone lies flat in the hand, from the ear to the mouth, and its lamp is off
  const g=m.phone,p0=g&&g.position.clone(),r0=g&&g.rotation.clone(),call=v=>{if(!g)return;g.visible=true;for(const o of[g.halo,g.led])if(o)o.visible=!v;if(v){g.position.set(-.026,-.062,.020);g.rotation.set(0,PI/2,0);g.rotateZ(.40)}else{g.position.copy(p0);g.rotation.copy(r0)}};
  const walk=(dt,sp)=>{hz+=dt*sp;hr=0;lamp=0;pose(dt,sp?'walk':'idle',sp,'post',0);if(m.gait&&m.gait.hit)S.step({x:.25,y:0,z:hz},.5)};hz=41.5;
  await this.shot(7.2,(k,t)=>[[mix(-1.7,-1.2,k),mix(1.05,1.15,k),hz+3.6],[.25,mix(1.45,1.25,k),hz],mix(40,34,k)],[[1.0,()=>UI.sub('12월 25일 새벽 0시 47분',2800)],[4.6,()=>S.gust(.6)]],(t,dt)=>walk(dt,1.35));if(!on())return;
  call(1);const ans=UI.ring(save.friends[0],9000);S.ring(null);let r=0;ans.then(()=>r=1);
  await this.shot(9.4,(k,t)=>[[mix(-1.0,-.85,k),1.28,hz+1.5],[.22,1.24,hz],33],[[2.6,()=>r||S.ring(null)],[5.2,()=>r||S.ring(null)]],(t,dt)=>{walk(dt,0);return!!r});UI.ringEnd();if(!on())return;ear=.01;
  const F=save.friends[0],hold=(sec,ev,d=1.1,y=1.27,sd=-.62)=>this.shot(sec,(k,t)=>[[.25+sd,y,hz+mix(d,d-.12,k)],[.25,1.24,hz],mix(32,29,k)],ev,(t,dt)=>walk(dt,0)),l=i=>this.len(i);
  at=P3(-.9,1.0,hz+3);face('soft');await hold(l('q4'+sx)+.5,[[.1,()=>this.cap(save.name,'#e9dfb8','여보세요?','q4'+sx)]]);
  await hold(l('f1')+.7,[[.05,()=>face('gasp')],[.9,()=>{at=P3(1.2,1.5,hz+4)}],[.1,()=>this.cap(F+' (전화)','#f0a9b6','나야. 나, 집에 왔는데.','f1')]],1.0,1.27,.55);
  await hold(l('q5'+sx)+.5,[[.1,()=>{face('smile');this.cap(save.name,'#e9dfb8','너 괜찮아? 지금 어디야?','q5'+sx)}]]);
  await hold(l('f2')+.9,[[1.2,()=>{face('doubt');at=P3(-1.6,.9,hz+3)}],[l('f2')-.6,()=>{face('scared');at=P3(-2,7,hz+24)}],[.1,()=>{this.cap(F+' (전화)','#f0a9b6','우리 아파트 승강기에… 없는 층이, 하나 더 있어.','f2')}]],.95,1.25,.5);
  await hold(l('f3')+1.4,[[.8,()=>{fe=1;face('gasp')}],[.1,()=>this.cap(F+' (전화)','#f0a9b6','거기서 누가, 자꾸 내 이름을 불러.','f3')],[l('f3')+.3,()=>{A.play('stop',null,{g:.6});S.sting(.5)}]],.85,1.25,-.4);
  await hold(l('q6'+sx)+1.0,[[.1,()=>this.cap(save.name,'#e9dfb8','여보세요? 여보세요!','q6'+sx)]],1.5,1.3,-.8);if(!on())return;
  UI.skip(null);UI.sub('');await UI.fade(1,900);air.dispose();if(!on())return;save.seen.home=1;G.lampK=1;sk.sleep();call(0);if(m.phone)m.phone.visible=false;
  // 6. the album is full, and then it has one page more
  await UI.finale(G.book.map(r=>({img:r.img,n:GHOSTS[r.id].n,real:GHOSTS[r.id].real})),{turn:()=>S.paper(null),write:()=>S.scratch(null,.8),boom:()=>{S.sting(1);A.play('stop',null,{g:.8})},next:CHAP[1].next});if(on())this.c.fin()}
 /** the album of a chapter: every ghost gets its name back, then a new page */
 album(){const G=this.G;return UI.finale(G.book.map(r=>({img:r.img,n:GHOSTS[r.id].n,real:GHOSTS[r.id].real})),{turn:()=>S.paper(null),write:()=>S.scratch(null,.8),boom:()=>{S.sting(1);A.play('stop',null,{g:.8})},next:CHAP[G.cn||1].next})}
}
