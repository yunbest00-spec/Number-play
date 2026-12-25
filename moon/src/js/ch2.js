// Chapter 2, the flats: the way in, two rides that go wrong, the floor without a button, the roof.
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import*as A from'./audio.js';import{UI}from'./ui.js';import{dark,gain}from'./world.js';import{Stage,fetchFriend,glow,card,mix,sm,ne,i_,COL}from'./acts.js';
const S=A.S,PI=Math.PI,FH=3.9,V=(x,y,z)=>new T.Vector3(x,y,z),HALL={x:13,y:0,z:40.2};
export const NOTES={5:[{id:'a1',x:17.7,z:31.96,h:1.07,y:FH,r:.2,t:'승강기 고장 안내',b:['1층 승강기 문이 열리지 않습니다. 지하 1층에서 타 주세요.','이 아파트는 8층까지입니다. 밤에 그 위층에서 호출이 들어와도 문을 열지 마십시오.','관리사무소']},{id:'a2',x:25.0,z:33.9,h:1.02,y:FH,r:-.2,t:'관리 일지  12월 23일',b:['승강기 기록에 또 14층이 찍혔다. 여덟 층짜리 건물에 14층이 있을 리 없다.','올라간 사람은 한 명인데 내려온 사람은 없다.','작년 이맘때 1404호라고 적힌 분실물 신고서가 한 장 있었다. 휴대폰, 초등학생. 이름 칸만 비어 있다.']}],
 6:[{id:'a3',x:29.36,z:33.12,h:.765,y:FH,r:1.4,t:s=>s.friends[0]+' 공책',b:['승강기에서 누가 내 이름을 부른다. 대답하면 안 된다.','단추가 하나 더 생겼다. 누르면 없는 층에 선다. 문패가 전부 1404호다.','거기 사는 언니가 그랬다. 자기 이름을 자꾸 잊어버린다고. 그래서 나도 내 이름을 적어 둔다.',s=>`${s.friends[0]}. ${s.friends[0]}. ${s.friends[0]}.`]}],
 7:[{id:'a4',x:38.96,z:33.12,h:.765,r:1.4,t:'책상 위의 일기',b:['12월 24일. 학교에서 분신사바를 했다. 신발장에서 주운 휴대폰을 옆에 놓고.','그날부터 집에 와도 집이 아니다. 문을 열면 또 우리 집이고, 나가면 또 복도다.','엄마가 부르는 소리가 난다. 병원 냄새가 난다. 나는 여기 있는데.','내 이름은 한윤슬. 누가 이걸 읽으면, 나 좀 찾아 줘.']}]};
const rest=ch=>ch.G.book.filter(r=>r.z===L.ZID&&!r.done&&!r.ride).length;
export function enter(ch){if(L.ZID>=6)fetchFriend(0,ch.c.lit,BARE);labels(ch,['B1','1','6','7','8'])}
/** numbers on the buttons of the lift, from below */
export function labels(ch,l){const m=card(.056,.60,56,600,(g,w,h)=>{g.fillStyle='#1c1d1e';g.font='800 34px sans-serif';g.textAlign='center';g.textBaseline='middle';l.forEach((t,i)=>g.fillText(t,w/2,h-60-i*120))});m.material.toneMapped=true;m.position.set(14.20,1.291,40.408);ch.grp.add(m)}
const BARE={bag:'none'};
// ================= the way in
/** a storey that does not exist: lit windows over the edge of the roof, and somebody at one of them */
function above(y){const g=new T.Group(),w=glow(30,2.9,0x0b1119,{fog:false});w.position.set(15,y+1.45,27.7);w.rotation.y=PI;g.add(w);for(let i=0;i<7;i++){const q=glow(1.9,1.5,[0xd9a860,0xc89a58,0xe0b878][i%3],{fog:false});q.position.set(3.6+i*3.8,y+1.5,27.66);q.rotation.y=PI;g.add(q);const b=glow(.07,1.5,0x0b1119,{fog:false});b.position.set(3.6+i*3.8,y+1.5,27.64);b.rotation.y=PI;g.add(b)}
 const s=card(.9,1.5,96,160,(c,W,H)=>{c.fillStyle='#070a0e';c.beginPath();c.ellipse(W/2,46,19,23,0,0,7);c.fill();c.beginPath();c.moveTo(W/2-24,40);c.quadraticCurveTo(W/2-34,96,W/2-22,112);c.lineTo(W/2+22,112);c.quadraticCurveTo(W/2+34,96,W/2+24,40);c.fill();c.beginPath();c.moveTo(W/2-18,72);c.quadraticCurveTo(W/2-40,84,W/2-40,H);c.lineTo(W/2+40,H);c.quadraticCurveTo(W/2+40,84,W/2+18,72);c.fill()},{fog:false});s.position.set(15.35,y+1.42,27.62);s.rotation.y=PI;g.add(s);return g}
export async function begin(ch,again){const c=ch.c,{G,P,save}=c,F=save.friends[0],id=ch.run,on=()=>id===ch.run;fetchFriend(0,c.lit,BARE);
 if(!again){G.mode='cine';G.dim=.46;UI.show('hud',0);UI.sub('');A.music('');const st=new Stage(ch),h=st.hero(),X=15,y=FH-.02,top=FH+3.35+7*2.95+.5;UI.skip(()=>ch.skip=true);
  const ex=st.add(above(top));ex.visible=false;const sg=st.add(card(7.2,.9,720,90,(g,w,q)=>{g.fillStyle='#1c2226';g.fillRect(0,0,w,q);g.fillStyle='#cdd3cc';g.font='800 58px "Noto Sans KR","Noto Sans CJK KR",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('달그늘 아파트  101동',w/2,q/2+3)},{color:0x8a94a0}));sg.position.set(X,FH+3.72,27.72);sg.rotation.y=PI;
  h.put(X+.5,y,8.4,0).walk([[X+.1,19.6]],1.35).mood('tense');h.cold=1.2;S.boom(.9);UI.titlecard(1,2);await st.wait(2.3);UI.titlecard(0);UI.bars(1);UI.fade(0,900);A.music('night',.7,2);
  await st.shot(6.0,(k,t)=>{const e=sm(k);return[[mix(21.2,18.2,e),FH+mix(.28,1.0,e),mix(5.6,11.6,e)],[mix(14.2,X,e),FH+mix(18.5,1.7,sm(k*1.12)),mix(28,21.5,e)],mix(62,46,e)]},[[.5,()=>st.cap('12월 25일 새벽 1시 26분',2300)],[.7,()=>S.gust(.9)],[3.1,()=>st.cap(`달그늘 아파트. ${ne(F)} 집이다`,2600)]]);
  // a light where no storey is
  h.stop();h.put(X+.1,y,19.4,0);ex.visible=true;
  await st.shot(1.7,()=>st.cu(h,{turn:.38,dist:1.35,h:-.16,f:34}),[[0,()=>{h.look(V(X,FH+30,28));h.mood('doubt')}],[.3,()=>S.gust(.5)]]);
  await st.shot(3.5,(k,t)=>[[X+.1,FH+1.25,17.6],[X+mix(-.8,.6,k),FH+mix(20.5,24.6,sm(k*1.3)),28],mix(50,24,sm(k*1.15))],[[.4,()=>st.cap('옥상 위에, 불 켜진 창문이 있다',1900)],[2.5,()=>{ex.visible=false;S.flick(null);S.sting(.55)}]]);
  // the call
  h.look(null);h.mood('tense');h.phone(1);let r=0;const ans=UI.ring(F,9000);S.ring(null);ans.then(()=>r=1);if(!ch.skip)await st.shot(9.2,k=>st.cu(h,{turn:-.42,dist:1.15,f:33}),[[2.6,()=>r||S.ring(null)],[5.2,()=>r||S.ring(null)]],()=>!!r);UI.ringEnd();h.ear=.01;
  const l=st.len('ha1');await st.shot(l+.4,k=>st.cu(h,{turn:mix(.55,.45,k),dist:mix(1.02,.90,k),f:31}),[[.1,()=>{st.say({name:F,col:COL[1]},'승강기 타지 마… 아니, 타야 돼. 나, 여기서 못 나가겠어.','ha1',{pre:' (전화)'});h.mood('soft')}],[1.6,()=>h.mood('doubt')],[l-1.5,()=>{h.mood('gasp');h.look(V(X+3,FH+14,28))}]]);
  await st.shot(st.len('h22'+h.sx)+.6,k=>st.cu(h,{turn:-.5,dist:1.0,f:31}),[[.1,()=>{h.mood('scared');st.say(h,'무슨 소리야? 여보세요?','h22')}]]);h.phone(0);h.look(null);
  // inside; the door shuts by itself
  h.put(X,FH,29.0,0).walk([[X,31.0]],1.05).mood('tense');if(!ch.skip){let fl=0;await st.shot(3.7,k=>[[mix(18.8,18.3,k),FH+1.32,mix(36.6,36.1,k)],[X,FH+1.15,30.4],mix(42,38,k)],[[.1,()=>S.door({x:X,y:FH,z:28})],[1.9,()=>{S.smash({x:X,y:FH+1,z:28});h.boo(1);h.mood('scared');h.look(()=>V(X,FH+1.2,27));fl=.7}],[2.3,()=>st.cap('현관문이 저절로 잠겼다',1700)]],(t,dt)=>{if(fl>0){fl-=dt;gain.value=Math.random()<.5?.25:1}else gain.value=1})}gain.value=1;
  if(!on())return st.end();UI.skip(null);UI.sub('');UI.ringEnd();UI.titlecard(0);await UI.fade(1,ch.skip?200:320);st.end();if(!on())return;ch.skip=false}
 Object.assign(P.p,{x:15,y:FH,z:31});P.cy=P.yaw=0;P.cp=-.04;c.me().root.position.set(15,FH,31);UI.fade(0,900);
 ch.here({lift:false,sub:'앨범에 빈칸이 여덟 개 생겼다. <b>지도</b>에서 귀신이 있는 곳을 확인하자',ms:4400,wake:17000,say:'지하에서 톱 소리가 올라온다. <b>톱장승</b>이 여기까지 따라왔다'});ch.soon(6200,()=>UI.sub('1층 승강기는 고장이다. <b>지하 1층</b>에서 타야 한다',3600))}
// ================= while one plays
export const goal=ch=>L.ZID===6&&!rest(ch)&&!ch.ev.a3?['804호로 가자',ch.c.save.friends[0]+' 공책 찾기']:null;
export const way=()=>'옥상으로 올라가자';
export const gateName=()=>'옥상 문 열기';
/** a car with nobody in it sounds its horn. He hears it too */
function horn(ch){const{G,P}=ch.c,p=P.p;if(p.y>2)return;const q=L.CARS.filter(c=>{const d=Math.hypot(c[0]-p.x,c[1]-p.z);return d>8&&d<21}).sort(()=>Math.random()-.5)[0];if(!q)return;const g=new T.Group();g.position.set(q[0],0,q[1]);g.rotation.y=q[2];for(const s of[-1,1]){const a=glow(.34,.16,0xffd9a0);a.position.set(s*.62,.62,2.23);const b=glow(.28,.16,0xff6030);b.position.set(s*.66,.66,-2.23);b.rotation.y=PI;g.add(a,b)}ch.grp.add(g);const o={x:q[0],y:.7,z:q[1]};let t=0,n=0;UI.sub('빵! 빵! 아무도 없는 차에서 경적이 울린다',2800);G.noise(o,26,'item');ch.c.night().jobs.push(dt=>{t+=dt;const k=Math.floor(t/.62);if(k>=n&&n<7){n++;S.honk(o)}g.visible=t%.62<.34;if(t>4.4){g.parent&&g.parent.remove(g);return true}})}
export function tick(ch,dt){const z=L.ZID,{G,P,save}=ch.c,p=P.p,ev=ch.ev,F=save.friends[0],rm=L.roomOf(p);if(G.mode!=='play')return 0;
 if(z===5){if(!ev.car&&rm==='park'&&p.z<33&&p.y<1){ev.car=1;ch.soon(1500,()=>horn(ch))}
  if(!ev.run&&G.book.some(r=>r.z===5&&r.done)){ev.run=1;ch.soon(9000,()=>ch.cap(F,COL[1],'위층에서 누가, 자꾸 뛰어.','ha2',{p:{x:p.x+2,y:p.y+3.2,z:p.z+1},ref:14,more:1200}))}}
 if(z===6&&!ev.in8&&p.y>2&&rm==='cor8'){ev.in8=1;ch.soon(700,()=>ch.cap(F,COL[1],'내 방에 공책 있어. 거기 다 적어 놨어.','ha3',{p:{x:33,y:5.2,z:33},ref:14,more:1300}))}
 if(z===7){if(!ev.nk&&/^nk[sl]/.test(rm)){ev.nk=1;S.whisper({x:40,y:1,z:33},.8);ch.soon(900,()=>ch.cap('▒▒▒',COL[4],'내 방이야. 들어와도 돼.','y1',{p:{x:40,y:1.2,z:33},ref:9,more:1300}))}
  if(G.lift==='gate'&&rm==='roof'&&p.z<39.4){finale(ch);return 1}}
 return 0}
export function read(ch,o){if(o.id==='a3'&&L.ZID===6&&!rest(ch)&&!ch.G.lift)ch.soon(1200,()=>ch.liftOn())}
export function cleared(ch){const z=L.ZID,{G,save}=ch.c,F=save.friends[0];
 if(z===6&&!ch.ev.a3){UI.sub(`${i_(F)}가 공책을 남겼다고 했다. <b>8층 804호</b>를 찾아 보자`,5000);ch.c.snap();return}
 if(z===7){if(G.lift)return;G.lift='gate';S.gate({x:16.6,y:FH,z:40});UI.sub('위에서 문고리 돌리는 소리가 난다',2600);ch.soon(2600,()=>ch.cap(F,COL[1],'옥상이야! 빨리 올라와!','ha5',{p:{x:16.6,y:5,z:38},ref:18,more:1300}));ch.soon(6400,()=>UI.sub('<b>계단으로 옥상에!</b> 톱장승도 들었다',3400));G.noise({x:16.6,y:0,z:41},60,'item');ch.c.snap();return}
 ch.liftOn()}
export async function gate(ch,w){const{G,P}=ch.c,id=ch.run,q={x:16.6,y:FH,z:40.6};if(G.lift!=='gate'){S.rattle(q);G.noise(q,8);return UI.sub('옥상 문은 잠겨 있다. 이 층의 <b>빈칸</b>부터 채우자',2600)}P.busy=1;const ok=await UI.puzzle('memo',12.5,'옥상 문의 비밀번호를 누르자');P.busy=0;if(id!==ch.run)return;if(!ok){S.rattle(q);G.noise(q,30);return UI.sub('덜컹! 소리가 계단을 타고 내려갔다',2000)}N.locked.delete('rf');w.want=1;S.door(q);G.noise(q,60,'item');UI.sub('문이 열렸다. <b>옥상으로!</b>',2600)}
// ================= the rides
const inside=(t,on=1)=>[[13,1.34+Math.sin(t*41)*.0035*on,43.0],[13+Math.sin(t*.5)*.10,1.56,40.2],60];
export async function ride(ch,z,on){const{G,save}=ch.c,w=ch.door(),n=s=>()=>{ch.num(s);S.tick()},sx=ch.sx,st=new Stage(ch);
 if(z===5){await ch.shot(5.4,(k,t)=>inside(t,t>2?1:0),[[1.5,()=>{A.line('l_up',{g:1});UI.sub('“올라갑니다.”',2000)}],[2.0,()=>S.lift(null)],[2.3,()=>ch.num('▲')],[2.9,n('1')],[3.7,n('2')],[4.5,n('3')],[5.2,n('4')]]);
  // it stops where nobody has pressed a button. The hall is dark
  if(on()&&!ch.skip){G.lampK=0;const b=st.big(12.42,0,35.9,.05);dark.value.set(0,-1,-40.3,1);await ch.shot(1.5,(k,t)=>inside(t,0),[[0,()=>{S.ding(null);S.rattle(null);A.line('l_four',{g:1});UI.sub('“4층입니다.”',1500)}],[.8,()=>{w.want=1;S.door(HALL)}]],(t,dt)=>st.bigStep(dt));
   let shut=0;await ch.shot(5.2,(k,t)=>[[13+.10*k,1.36,43.1],[mix(12.75,12.50,sm(t/2.4)),mix(1.42,1.62,sm(t/2.4)),38],mix(60,40,sm(t/3.2))],[[.2,()=>UI.sub('아무도 누르지 않은 층이다',1500)],[1.5,()=>{S.flick(null);S.sting(.7);G.lampK=1}],[1.75,()=>A.play('laugh',{x:12.4,y:1.4,z:36},{g:1,ref:16,max:70})],[2.5,()=>{w.want=0;w.spd=.42;S.door(HALL)}],[3.05,()=>{b.st='chase';b.sp=4.8;b.saw=1;A.play('saw',{x:12.4,y:1,z:37},{g:.8,ref:14,max:60})}]],(t,dt)=>{if(t>4.45)b.z=Math.max(38.5,b.z-dt*2.6);else if(t>3.05)b.z=Math.min(39.42,b.z+dt*4.9);if(!w.open&&t>3.4&&!shut){shut=1;G.lampK=0;return true}st.bigStep(dt)});G.lampK=0;ch.c.stalker().a.root.visible=false;
   if(on()){w.open=0;w.set=0;await ch.shot(1.3,(k,t)=>{const s=Math.max(0,1-t*1.3)*.07;return[[13+(Math.random()-.5)*s,1.34+(Math.random()-.5)*s,43.0],[13,1.5,40.2],58,(Math.random()-.5)*s]},[[0,()=>{S.smash({x:13,y:1,z:40.5});UI.sub('쾅!',800)}]])}
   st.bigOff();G.lampK=1;dark.value.w=0;w.spd=0}
  if(!on())return;await ch.shot(3.3,(k,t)=>inside(t),[[.1,()=>{S.lift(null);ch.num('▲')}],[.8,n('5')],[1.6,n('6')],[2.4,n('7')],[2.8,()=>{S.ding(null);A.line('l_seven',{g:1});UI.sub('“7층입니다.”',1400)}]]);
  await ch.shot(ch.len('h23'+sx)+.5,(k,t)=>inside(t,0),[[.1,()=>ch.cap(save.name,COL[0],'분명히, 8층을 눌렀는데.','h23'+sx)]]);return}
 // 7 -> the floor that has no button
 const bt=glow(.062,.062,0xff3418);bt.position.set(14.33,1.44,40.402);bt.visible=false;ch.grp.add(bt);
 await ch.shot(2.8,(k,t)=>inside(t,0),[[.9,()=>UI.sub('문이 닫혔는데 움직이지 않는다',1800)]]);if(!on())return;const F=save.friends[0],l=ch.len('ha4');
 await ch.shot(l+1.4,(k,t)=>[[mix(13.72,13.86,k),mix(1.50,1.46,k),mix(41.5,41.2,k)],[14.26,1.38,40.4],mix(40,32,k)],[[.5,()=>{bt.visible=true;S.tick();S.sting(.35)}],[.9,()=>ch.cap(F+' (전화)',COL[1],'방금 그 단추, 눌러. 나, 거기 있어.','ha4')],[l+.9,()=>{S.click();bt.material.color.set(0xffb070)}]]);if(!on())return;
 await ch.shot(5.6,(k,t)=>inside(t),[[.1,()=>S.lift(null)],[.2,()=>ch.num('▲')],...['8','9','10','11','12','13'].map((s,i)=>[.9+i*.62-i*i*.02,n(s)]),[1.6,()=>ch.cap(save.name,COL[0],'이 아파트, 8층이 끝이잖아.','h24'+sx)],[4.5,()=>{ch.num('?');S.rattle(null)}]],(t,dt)=>{gain.value+=((Math.random()<.10+t*.02?.2:1)-gain.value)*Math.min(1,dt*20)});gain.value=1;if(!on())return;
 await ch.shot(ch.len('l_none')+.9,(k,t)=>inside(t,0),[[.05,()=>S.ding(null)],[.3,()=>{A.line('l_none',{g:1});UI.sub('“다음은, 없는 층입니다.”',2400)}]])}
export function arrive(ch,z){if(z===6)ch.here({sub:'7층. 휴대폰 지도에서 <b>귀신이 있는 집</b>을 확인하자',wake:21000,say:'계단에서 톱을 끄는 소리가 올라온다. <b>톱장승</b>이다'});else ch.here({sub:'문패가 전부 1404호다. <b>지도</b>를 확인하자',wake:15000,say:'쿵… 쿵… 없는 층에도 <b>톱장승</b>이 따라왔다'})}
// ================= the roof
/** the hospital on the other side of the town. on(0..1): its sign and one row of windows */
function hospital(){const g=new T.Group(),M=(w,h,c,x,y,z,o)=>{const m=glow(w,h,c,{fog:false,...o});m.position.set(x,y,z);g.add(m);return m};M(30,17,0x0a0f16,0,8.5,0);M(9,22,0x0c121a,-9,11,.1);const L_=[],win=[];for(let j=0;j<4;j++)for(let i=0;i<8;i++){const m=M(1.7,1.5,0x101a24,-3+i*2.3,3+j*3.5,.2);if(j===3)win.push(m)}
 L_.push(M(1.2,4.2,0x39ff9a,-9,18,.3,{transparent:true}),M(4.2,1.2,0x39ff9a,-9,18,.31,{transparent:true}));const s=card(9.4,2.0,470,100,(c,w,h)=>{c.fillStyle='#c9ffe4';c.font='800 74px "Noto Sans KR","Noto Sans CJK KR",sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('달그늘 병원',w/2,h/2+4)},{fog:false});s.position.set(4.5,18.4,.3);g.add(s);L_.push(s);g.on=(v,n=0)=>{for(const m of L_){m.visible=v>.02;m.material.opacity=v}win.forEach((m,i)=>m.material.color.set(i<n?0xcfe6d6:0x101a24))};g.on(0);return g}
export async function finale(ch){const c=ch.c,{G,P,save}=c,id=ch.run,on=()=>id===ch.run,F=save.friends[0],w=c.W().doors.find(q=>q.d.id==='rf'),y=FH;G.mode='cine';G.lift='end';G.dim=.50;ch.skip=false;c.quiet(1);UI.show('hud',0);UI.bars(1);UI.sub('');UI.dread(0);A.music('');if(save.seen.end2)UI.skip(()=>ch.skip=true);
 const st=new Stage(ch),h=st.hero(),wt=st.friend(0,BARE);w.want=1;w.open=1;w.set=0;
 // 1. out into the open. He is close behind, and stops in the door
  const b=st.big(16.6,y,44.6,PI,'chase',3.8,1);h.put(16.6,y,39.4,PI).walk([[16.4,33.6]],3.9);h.mood('scared');h.pant=.5;
 await st.shot(2.9,(k,t)=>[[mix(14.2,14.6,k),y+mix(.7,1.0,k),mix(33.8,33.0,k)],[16.5,y+1.25,mix(39.6,37.6,k)],mix(44,40,k)],[[.1,()=>A.play('laugh',{x:16.6,y:y+1,z:42},{g:1,ref:14,max:60})]],(t,dt)=>{b.z=Math.max(40.75,b.z-dt*2.6);if(b.z<40.8){b.st='post';b.sp=0}st.bigStep(dt)});
 h.stop();const[la,lb]=G.lampsOn();st.light(la,0xc4d6ea,6,17.1,y+2.0,39.2,7);st.light(lb,0xffb070,3.4,15.9,y+.4,39.8,3.2);h.put(16.4,y,33.6,0);h.look(V(16.6,y+1.8,40.7));h.mood('gasp');b.z=40.75;b.st='post';b.sp=0;
 await st.shot(4.4,(k,t)=>[[mix(17.3,17.0,k),y+mix(1.46,1.54,k),mix(32.3,33.0,k)],[16.6,y+1.72,40.7],mix(36,28,k)],[[.3,()=>S.sting(.45)],[1.4,()=>st.cap('톱장승은 문밖으로 나오지 않았다. 문을 막고 서 있을 뿐이다',3000)]],(t,dt)=>{b.saw=Math.max(0,1-Math.max(0,t-.6)/1.4);G.lampK=mix(1,.5,Math.min(1,t/3));st.bigStep(dt)});
 const f=await wt;if(!on()||!f){st.end();return}
 // 2. somebody murmurs behind the sheets
 const fx=17.6,fz=23.4;f.show().put(fx,y,fz,.15);f.st='crouch';f.fear=.6;f.mood('cry',{wet:.4});f.look(()=>V(fx+.2,y+.1,fz+1.2));f.calm=0;h.look(V(fx,y+.8,fz));h.r=PI;
 await st.shot(3.4,(k,t)=>[[mix(18.9,18.5,k),y+mix(1.45,1.15,k),mix(30.2,28.4,k)],[fx,y+.62,fz],mix(42,32,k)],[[.2,()=>S.whisper({x:fx,y:y+.7,z:fz},1)],[.6,()=>st.cap('빨래 너머에서 누가 작은 소리로 중얼거린다',2600)],[1.7,()=>S.whisper({x:fx,y:y+.7,z:fz},.9)]],(t,dt)=>st.bigStep(dt));st.bg=null;c.stalker().a.root.visible=false;G.lampsOff();
 h.put(18.3,y,28.4,PI).walk([[17.75,24.9]],2.9);h.pant=.3;h.look(f);
 await st.shot(st.len('h25'+h.sx)+.8,(k,t)=>[[mix(15.6,15.9,k),y+1.05,mix(23.4,23.2,k)],[mix(18.0,17.8,k),y+1.05,mix(26.6,25.0,k)],38],[[.2,()=>{h.mood('smile');st.say(h,'여기 있었구나!','h25')}],[.9,()=>{f.look(h);f.mood('gasp',{wet:.5})}]]);
 f.st='idle';f.fear=0;f.look(h);f.mood('cry',{sm:.25,op:.05,wet:.8});h.pant=.12;h.stop();h.put(17.78,y,24.75,PI+.05);f.r=.1;for(let i=0;i<20;i++)f.update(.04,st.t);
 let l=st.len('ha6');await st.shot(l+.4,k=>st.cu(f,{turn:mix(.42,.34,k),dist:mix(.98,.86,k),f:31}),[[.1,()=>st.say(f,'왔구나. 네 이름 잊어버릴까 봐, 계속 외우고 있었어.','ha6')],[l*.55,()=>f.mood('soft',{wet:.7})]]);
 l=st.len('ha7');await st.shot(l+.3,k=>st.over(h,f,{back:.72,side:-.44,h:.12,f:34}),[[.1,()=>{f.mood('tense');f.ges('talk',l,.5,.2);st.say(f,'그 휴대폰 주인 말이야. 1404호 언니야. 이름은, <b>한윤슬</b>.','ha7')}],[l*.6,()=>h.mood('gasp')]]);
 l=st.len('ha8');await st.shot(l+.4,k=>st.cu(f,{turn:-.42,dist:mix(1.0,.88,k),f:30}),[[.1,()=>st.say(f,'언니는 살아 있어. 병원에서, 1년째 자고 있대.','ha8')]]);
 await st.shot(st.len('h26'+h.sx)+.5,k=>st.cu(h,{turn:.40,dist:1.0,f:31}),[[.1,()=>{h.mood('soft');st.say(h,'가자. 집에 가자.','h26')}]]);if(!on())return st.end();
 // 3. the owner of the phone has heard them
 const hs=st.add(hospital());hs.position.set(6,y-7,-44);hs.scale.setScalar(1.25);const far=V(4,y+6,-44);
 await st.shot(st.len('y2')+2.0,k=>st.over(f,h,{back:.8,side:.46,h:.08,f:36}),[[.2,()=>{S.ring(null);h.mood('gasp');f.mood('gasp',{wet:.3})}],[1.4,()=>st.say({name:'▒▒▒',col:COL[4]},'나도, 찾아 줘.','y2',{pre:' (휴대폰)'})]]);
 h.look(far);f.look(far);h.r=PI;f.r=PI;let o=0;await st.shot(5.4,(k,t)=>[[mix(18.9,18.6,k),y+mix(1.50,1.62,k),mix(28.0,26.6,k)],[mix(15,8,sm(k)),y+mix(1.6,6.2,sm(k)),mix(10,-44,sm(k))],mix(46,30,sm(k))],[[1.5,()=>{o=1;S.flick(null);S.sting(.5)}],[2.4,()=>st.cap('강 건너 병원에 불이 켜졌다',2600)],...[0,1,2,3,4,5,6,7].map(i=>[2.7+i*.22,()=>{hs.n=i+1;S.tick()}])],t=>{const v=!o?0:t<2.1?Math.sin(t*61)>0?1:.1:1;hs.on(v,hs.n||0)});if(!on())return st.end();
 await st.shot(2.4,(k,t)=>[[16.9,y+1.45,mix(33.4,33.9,k)],[16.6,y+1.6,40.6],36],[[.3,()=>st.cap('옥상 문 앞에는, 이제 아무도 없었다',2000)]]);if(!on())return st.end();
 UI.skip(null);UI.sub('');await UI.fade(1,900);st.end();st.bigOff();G.lampK=1;G.dim=undefined;if(!on())return;save.seen.end2=1;await ch.album();if(on())c.fin()}
