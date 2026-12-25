// Chapter 3, the hospital: the way in, the cellar, somebody in drawer number 7, the ward that is called F, room 407.
import*as T from'three';import*as L from'./level.js';import*as N from'./nav.js';import*as A from'./audio.js';import{UI}from'./ui.js';import{dark,gain,setProbe}from'./world.js';import{Stage,fetchFriend,glow,card,mix,sm,ne,i_,josa,COL}from'./acts.js';import{labels}from'./ch2.js';import{wheelchair,lump,fold,ASLEEP}from'./props3.js';
const S=A.S,PI=Math.PI,FH=3.9,V=(x,y,z)=>new T.Vector3(x,y,z),BARE={bag:'none'},HALL={x:13,y:0,z:40.2},SEVEN={x:30.94,z:24.72},BED={x:41.0,z:25.6};
export const NOTES={8:[{id:'b1',x:16.5,z:33.52,h:1.128,r:.2,t:'야간 근무 기록  12월 24일',b:['407호 환자, 오늘도 변화 없음. 1년째 자고 있다.','보호자가 매일 같은 번호로 전화를 건다. 환자가 잃어버린 휴대폰 번호라고 한다. 받는 사람은 없다.','새벽 2시가 되면 병원 방송이 저절로 켜진다. 없는 환자를 부른다. 대답하지 말 것.']},{id:'b2',x:44.3,z:48.12,h:.765,y:FH,r:-.3,t:'기록실 서류  작년 12월 24일',b:['벌목 일을 하던 사람이 실려 왔다. 다친 곳은 없는데 밤새 같은 말만 했다.','“학교 앞 장승을 베라고 해서 베었다. 길을 넓힌다고. 톱이 박혀서 빠지지 않았다. 그런데 그게 톱을 꽂은 채로 일어나서 걸어갔다.”','“나를 쫓아온 게 아니다. 내 뒤에 있던 뭔가를 쫓아갔다.”']}],
 9:[{id:'b3',x:32.4,z:31.0,h:.858,r:.25,t:'안치실 대장',b:['7번 서랍은 작년 겨울부터 비어 있다. 그런데 밤마다 안에서 두드린다.','열어 보면 아무도 없고 이름표만 바뀌어 있다. 부르는 소리에 대답한 사람의 이름이 적힌다고 한다.',s=>`오늘 이름표: ${s.friends[1]}`]}],
 10:[{id:'b4',x:20.98,z:44.0,h:.765,y:FH,r:1.4,t:'간호 일지  407호 한윤슬',b:['작년 12월 24일 밤, 집에서 잠든 뒤로 깨어나지 않는다. 검사에는 아무 이상이 없다.','휴대폰을 쥔 모양 그대로 손이 굳어 있다. 그 휴대폰은 학교에서 없어졌다고 한다.','가끔 잠꼬대를 한다. “문지기가 없어요. 문이 열려 있어요.”']}]};
const rest=ch=>ch.G.book.filter(r=>r.z===L.ZID&&!r.done&&!r.ride).length;
/** front, tray and rails of drawer number 7. k = 0 shut ... 1 open */
function drawer(ch){const m=ch.c.mesh(e=>{e.box(0,0,0,.78,.62,.05,[.62,.64,.65],'metal');e.box(0,.24,.05,.30,.04,.05,[.40,.42,.43],'metal');e.box(0,.42,.027,.30,.135,.004,[.90,.88,.78]);e.box(0,.05,-1.0,.70,.03,1.95,[.52,.55,.56],'metal');for(const s of[-1,1])e.box(s*.35,.05,-1.0,.02,.09,1.95,[.46,.49,.50],'metal')});ch.grp.add(m);
 const n=card(.27,.115,170,75,(g,w,h)=>{g.fillStyle='#efe9d6';g.fillRect(0,0,w,h);g.fillStyle='#22201c';g.font='800 40px "Noto Sans KR","Noto Sans CJK KR",sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText('7',26,h/2+3);g.font='800 34px "Noto Sans KR","Noto Sans CJK KR",sans-serif';g.fillText(ch.c.save.friends[1],104,h/2+3)},{color:0x3a4146,toneMapped:true});n.position.set(0,.4875,.031);m.add(n);let v=-1;
 return k=>{if(Math.abs(k-v)<.001)return;v=k;m.position.set(SEVEN.x,.14,SEVEN.z+1.88*k);setProbe(m.material,SEVEN.x,.7,SEVEN.z+.6+1.2*k,1.1)}}
/** she lies there as she has lain for a year */
function sleeper(ch){const{G}=ch,m=ch.c.mesh(e=>{lump(e,.560,1.68,.92,[.60,.70,.68],.300,1.06,ASLEEP,18,24);fold(e,.566,1.68,.92,[.84,.84,.80],.300,1.06,ASLEEP)});m.position.set(BED.x,FH,BED.z);setProbe(m.material,BED.x,FH+.9,BED.z,1.6);ch.grp.add(m);const id=ch.run,z=L.ZID,g=ch.grp;
 return(async()=>{const st=new Stage(ch),f=await st.friend(3);if(!f||id!==ch.run||ch.grp!==g){if(f)st.end();return null}ch.c.scene.remove(f.a.root);g.add(f.a.root);f.a.root.visible=true;f.lie(BED.x,FH+.655,BED.z+.80,0,0);f.lying.arm=-.17;for(const k in f.a.part)if(/^c_sneak|^c_shoe/.test(k))f.a.part[k].visible=false;f.mood({sq:1,sm:.06,lo:.25});for(let i=0;i<30;i++)f.update(.05,0);st.all=[];return f})().catch(()=>null)}
export function enter(ch){const z=L.ZID;labels(ch,['B1','1','2','3','F']);ch.drawer=null;ch.sl=null;if(z===9){ch.drawer=drawer(ch);ch.drawer(ch.G.ghosts.some(g=>g.id==='g_morg'&&!g.done)?0:0);fetchFriend(1,ch.c.lit,BARE)}if(z===10){ch.sl=sleeper(ch);fetchFriend(1,ch.c.lit,BARE)}}
export function ahead(ch,to){if(to===9)fetchFriend(1,ch.c.lit,BARE);if(to===10)fetchFriend(3,ch.c.lit)}
// ================= the way in
const sign=(t,w,h,pw,ph,col,bg)=>card(w,h,pw,ph,(g,a,b)=>{if(bg){g.fillStyle=bg;g.fillRect(0,0,a,b)}g.fillStyle=col;g.font=`800 ${Math.round(b*.68)}px "Noto Sans KR","Noto Sans CJK KR",sans-serif`;g.textAlign='center';g.textBaseline='middle';g.fillText(t,a/2,b/2+b*.04)});
export async function begin(ch,again){const c=ch.c,{G,P,save}=c,F=save.friends[0],id=ch.run,on=()=>id===ch.run;
 if(!again){G.mode='cine';G.dim=.50;UI.show('hud',0);UI.sub('');A.music('');const st=new Stage(ch),h=st.hero(),wt=st.friend(0,BARE),X=17;UI.skip(()=>ch.skip=true);S.boom(.9);UI.titlecard(1,3);await st.wait(2.2);const f=await wt;if(!on())return st.end();UI.titlecard(0);
  const sg=st.add(sign('달그늘 병원',6.6,1.15,690,120,'#bfe9d4'));sg.position.set(X,FH+.62,23.80);sg.rotation.y=PI;for(const[w,q]of[[.42,1.5],[1.5,.42]]){const m=st.add(glow(w,q,0x2fd98a,{fog:false}));m.position.set(X-4.4,FH+.62,23.79);m.rotation.y=PI}
  UI.bars(1);UI.fade(0,900);A.music('night',.7,2);h.put(X-.45,0,5.0,0).walk([[X-.35,14.6]],1.32).mood('tense');f.show().put(X+.55,0,4.4,0).walk([[X+.60,14.0]],1.32).mood('tense');h.cold=f.cold=1.2;
  await st.shot(5.6,(k,t)=>{const e=sm(k);return[[mix(24.6,21.6,e),mix(.55,1.1,e),mix(5.2,9.6,e)],[mix(15.0,X,e),mix(7.4,1.9,sm(k*1.12)),mix(27,21.5,e)],mix(62,46,e)]},[[.5,()=>st.cap('12월 25일 새벽 2시 31분',2200)],[.7,()=>S.gust(.8)],[2.9,()=>st.cap('달그늘 병원. 불이 꺼진 지 한참 된 것 같은데, 로비만 밝다',2700)]]);
  // she stays outside
  h.stop();f.stop();h.put(X-.40,0,15.6,0);f.put(X+.62,0,14.5,-.12);h.look(f);f.look(V(X+3,FH+5,28));f.mood('doubt');for(let i=0;i<16;i++){h.r+=(.0+PI*.80-h.r)*.2;st.step(.03)}
  let l=st.len('ha9');await st.shot(l+.35,k=>st.over(h,f,{back:.80,side:-.44,h:.10,f:36}),[[.1,()=>{f.ges('talk',l,.5,.2);st.say(f,'나는 밖에서 창문을 볼게. 불이 켜지면, 전화할게.','ha9')}],[1.3,()=>{f.look(h);f.mood('tense')}]]);
  await st.shot(st.len('h31'+h.sx)+.35,k=>st.cu(h,{turn:-.40,dist:1.0,f:31}),[[.05,()=>{h.mood('gasp');st.say(h,'나 혼자 들어가?','h31')}],[.9,()=>h.mood('scared')]]);
  l=st.len('ha10');await st.shot(l+.3,k=>st.cu(f,{turn:mix(.40,.32,k),dist:mix(1.02,.90,k),f:31}),[[.05,()=>st.say(f,'둘 다 잡히면, 이름 불러 줄 사람이 없잖아.','ha10')],[l*.6,()=>f.mood('soft',{wet:.3})]]);
  // inside. The doors close by themselves, and the house speaks
  h.look(null);h.put(X,0,24.7,0).walk([[X,27.6]],1.05).mood('tense');f.put(X+.5,0,21.4,0);f.look(h);let fl=0;l=st.len('pa1');
  await st.shot(3.0,(k,t)=>[[mix(20.3,19.9,k),1.30,mix(32.4,31.8,k)],[X,1.16,25.6],mix(42,38,k)],[[.1,()=>S.door({x:X,y:0,z:24})],[1.5,()=>{S.smash({x:X,y:1,z:24});h.boo(1);h.mood('scared');h.look(()=>V(X,1.2,23.6));f.boo(1);fl=.7}],[1.9,()=>st.cap('자동문이 저절로 잠겼다',1500)]],(t,dt)=>{if(fl>0){fl-=dt;gain.value=Math.random()<.5?.25:1}else gain.value=1});gain.value=1;
  h.stop();h.put(X,0,27.6,PI*.12);h.look(V(X+5,3.4,33));if(!ch.skip)await st.shot(l+.6,(k,t)=>k<.45?st.cu(h,{turn:.42,dist:1.05,f:32}):[[mix(12.4,13.0,k),1.2,37.4],[mix(17.2,16.6,k),1.75,28],mix(52,46,k)],[[.1,()=>{S.chime({x:17,y:3,z:33});h.mood('doubt')}],[.9,()=>{A.line('pa1',{g:1.2});UI.sub('<i style="color:#9fd8c0">병원 방송</i>면회 시간이 끝났습니다. 남은 분은, 병실로 들어가 주세요.',(l+.4)*1000)}],[2.4,()=>h.mood('scared')]]);
  if(!on())return st.end();UI.skip(null);UI.sub('');UI.titlecard(0);await UI.fade(1,ch.skip?200:320);st.end();if(!on())return;ch.skip=false}
 Object.assign(P.p,{x:17,y:0,z:28.4});P.cy=P.yaw=0;P.cp=-.04;c.me().root.position.set(17,0,28.4);UI.fade(0,900);
 ch.here({lift:false,sub:'앨범에 병원 사진 칸이 여덟 개 생겼다. <b>지도</b>를 확인하자',ms:4200,wake:18000,say:'응급실 쪽에서 톱 소리가 들린다. <b>톱장승</b>이다'})}
// ================= while one plays
export const goal=ch=>L.ZID===9&&!rest(ch)&&!ch.ev.do7?['안치실 7번 서랍으로 가자','안에서 누가 두드린다']:null;
export const way=()=>'407호로 가자';
export const gateName=()=>'407호 열기';
/** the call for the nurse from a room where nobody lies */
function bell(ch){const{G,P}=ch.c,p=P.p,f=L.floorOf(p.y),q=ch.c.W().doors.map(w=>w.d).filter(d=>!d.lift&&!d.keep&&d.f===f).map(d=>({d,x:d.ax==='x'?d.p:d.c,z:d.ax==='x'?d.c:d.p})).filter(o=>{const e=Math.hypot(o.x-p.x,o.z-p.z);return e>7&&e<21}).sort(()=>Math.random()-.5)[0];if(!q)return;
 const g=new T.Group(),y=f*FH+2.36,ax=q.d.ax==='x';for(const s of[-1,1]){const m=glow(.20,.13,0xff9a3c);m.position.set(q.x+(ax?0:s*.14),y,q.z+(ax?s*.14:0));m.rotation.y=ax?(s>0?0:PI):s*PI/2;g.add(m)}ch.grp.add(g);const o={x:q.x,y:f*FH+1.4,z:q.z};let t=0,n=0;UI.sub('딩동. 아무도 없는 방에서 간호사를 부른다',2800);G.noise(o,24,'item');ch.c.night().jobs.push(dt=>{t+=dt;const k=Math.floor(t/1.15);if(k>=n&&n<5){n++;S.ding(o)}g.visible=t%.6<.38;if(t>6){g.parent&&g.parent.remove(g);return true}})}
export function tick(ch,dt){const z=L.ZID,{G,P,save}=ch.c,p=P.p,ev=ch.ev,rm=L.roomOf(p),D=save.friends[1];if(G.mode!=='play')return 0;
 if(z===8){if(!ev.pa3&&G.book.some(r=>r.z===8&&r.done)){ev.pa3=1;const sp={x:p.x,y:p.y+2.6,z:p.z+2};
   ch.soon(5200,()=>{S.chime(sp);ch.soon(1900,()=>{ch.cap(D+' (병원 방송)',COL[2],'아, 아. 코드 블루, 코드 블루. 크크, 나야, 나.','do1',{g:1.3});ch.soon(ch.len('do1')*1000+500,()=>{ch.cap(save.name,COL[0],'또 너냐? 어디야, 거기!','h32'+ch.sx);ch.soon(ch.len('h32'+ch.sx)*1000+500,()=>{ch.cap(D+' (병원 방송)',COL[2],'근데 이거 장난 아니야. 나보고 자꾸, 칠 번이래.','do2',{g:1.3,more:1500});ch.soon(ch.len('do2')*1000,()=>S.sting(.5))})})})})}
  if(!ev.bl&&p.y>2&&rm==='c2'){ev.bl=1;ch.soon(3800,()=>bell(ch))}}
 if(z===9){if(!ev.pa7){ev.pa7=1;ch.soon(9000,()=>{S.chime({x:p.x,y:2.6,z:p.z});ch.soon(1800,()=>{A.line('pa2',{g:1.25});UI.sub('<i style="color:#9fd8c0">병원 방송</i>칠 번 환자분. 자리로, 돌아가 주세요.',ch.len('pa2')*1000+900,1)})})}
  if(!rest(ch)&&!ev.do7){if((ch.kn=(ch.kn??.4)-dt)<0){ch.kn=2.1+Math.random()*1.2;const o={x:SEVEN.x,y:.5,z:SEVEN.z};for(let i=0;i<3;i++)setTimeout(()=>G.mode==='play'&&S.thud(o),i*210)}
   if(rm==='morg'&&Math.hypot(p.x-SEVEN.x,p.z-SEVEN.z-1)<1.5&&!P.hide){rescue(ch);return 1}}}
 if(z===10){if(!ev.w4&&p.y>2&&rm==='c4'){ev.w4=1;ch.soon(1600,()=>{S.ring(null);ch.soon(1500,()=>{ch.cap(save.friends[0]+' (전화)',COL[1],'4층 창문에, 누가 서 있어. 너 말고.','ha14',{more:1500});ch.soon(ch.len('ha14')*1000,()=>S.sting(.5))})})}
  if(ev.w4&&!ev.bl4&&G.book.some(r=>r.z===10&&r.done)){ev.bl4=1;ch.soon(11000,()=>bell(ch))}
  if(G.lift==='gate'&&rm==='w7'&&p.z<35.5){finale(ch);return 1}}
 return 0}
export function cleared(ch){const z=L.ZID,{G,save}=ch.c;
 if(z===9&&!ch.ev.do7){ch.drawer&&ch.drawer(0);S.gate({x:SEVEN.x,y:.4,z:SEVEN.z});UI.sub(`안치실 7번 서랍이 저절로 닫혔다. 안에서 <b>${save.friends[1]}</b> 목소리가 난다`,5000);ch.c.snap();return}
 if(z===10){if(G.lift)return;G.lift='gate';S.beep(980,.10,.5);UI.sub('마지막 칸이 찼다. 407호 문틈으로 <b>불빛</b>이 샌다',4600);G.noise({x:41.5,y:FH,z:37},60,'item');ch.c.snap();return}
 ch.liftOn()}
export async function gate(ch,w){const{G,P}=ch.c,id=ch.run,q={x:41.5,y:FH,z:37};if(G.lift!=='gate'){S.rattle(q);G.noise(q,8);return UI.sub('407호는 안에서 잠겨 있다. <b>빈칸</b>부터 채우자',2600)}P.busy=1;const ok=await UI.puzzle('pin',8,'407호의 잠금장치를 풀자');P.busy=0;if(id!==ch.run)return;if(!ok){S.rattle(q);G.noise(q,30);return UI.sub('덜컹! 소리가 복도에 울렸다',2000)}N.locked.delete('w7');w.want=1;S.door(q);G.noise(q,60,'item');UI.sub('문이 열렸다. <b>407호로!</b>',2600)}
// ================= the rides
const inside=(t,on=1)=>[[13,1.34+Math.sin(t*41)*.0035*on,43.0],[13+Math.sin(t*.5)*.10,1.50,40.2],60];
export async function ride(ch,z,on){const{G,save}=ch.c,w=ch.door(),n=s=>()=>{ch.num(s);S.tick()};
 if(z===8){// 3 was pressed. The lift goes down, further down than there is a house
  await ch.shot(4.9,(k,t)=>inside(t,t>1.7?1:0),[[.4,()=>UI.sub('3층을 눌렀다',1200)],[1.5,()=>{A.line('l_down',{g:1});UI.sub('“내려갑니다.”',2000)}],[1.8,()=>S.lift(null)],[2.0,()=>ch.num('▼')],[2.9,n('B1')],[3.7,n('B2')],[4.4,n('B3')]]);if(!on())return;
  const wc=ch.c.mesh(e=>wheelchair(e));wc.visible=false;ch.grp.add(wc);setProbe(wc.material,13,1,42,1.6);const at=[[13.0,40.98,.0],[13.25,41.35,-.12],[12.92,41.86,.05]];let on_=1;
  await ch.shot(5.0,(k,t)=>inside(t),[[.15,()=>S.flick(null)],[.95,()=>S.squeak({x:13,y:.4,z:41})],[2.2,()=>{S.flick(null);S.squeak({x:13,y:.4,z:41.4})}],[3.3,()=>{S.flick(null);S.squeak({x:13,y:.4,z:42});S.sting(.55)}],[4.35,()=>{S.flick(null);ch.num('B1')}]],(t,dt)=>{const s=t<.15?-1:t<.85?-2:t<2.2?0:t<2.62?-2:t<3.3?1:t<3.62?-2:t<4.35?2:t<4.6?-2:3;gain.value+=((s===-2?.02:s===3||s===-1?1:.55+.15*Math.sin(t*37))-gain.value)*Math.min(1,dt*30);wc.visible=s>=0&&s<3;if(wc.visible)wc.position.set(at[s][0],0,at[s][1]),wc.rotation.y=at[s][2]});gain.value=1;wc.visible=false;if(!on())return;
  await ch.shot(ch.len('l_down1')+.7,(k,t)=>inside(t,0),[[.05,()=>S.ding(null)],[.3,()=>{A.line('l_down1',{g:1});UI.sub('“지하, 1층입니다.”',1900)}]]);return}
 // 9 -> 10: he is let out where she waits
 const st=new Stage(ch),f=await st.friend(1,BARE),D=save.friends[1];if(!on()||!f)return st.end();f.show().put(12.25,0,41.45,.42);f.fear=.45;f.mood('scared');f.cold=1.3;f.look(V(13,1.25,43.0));G.lampK=0;
 await st.shot(3.4,(k,t)=>[[13.35,1.30+Math.sin(t*41)*.0035,43.35],[mix(12.35,12.5,k),1.16,41.3],mix(46,42,k)],[[.4,()=>st.cap(`${josa(D,'은','는')} 손이 얼음장 같다`,1900)],[.9,()=>{A.line('l_up',{g:1})}],[1.2,()=>S.lift(null)],[1.4,()=>ch.num('▲')],[2.5,n('1')],[3.0,()=>S.ding(null)]]);
 if(on()&&!ch.skip){dark.value.set(0,-1,-40.3,1);const lt=st.add(glow(.16,.16,0xfff2d2,{fog:false}));lt.position.set(13.2,1.3,24);w.want=1;S.door(HALL);f.fear=0;f.look(V(13.2,1.3,24));f.mood('soft');
  await st.shot(4.4,(k,t)=>[[13.30,1.38,43.2],[13.0,mix(1.2,1.12,k),mix(41,38,k)],mix(50,44,k)],[[.5,()=>f.walk([[13.0,40.6],[13.1,33]],2.7)],[.6,()=>st.cap(`1층. ${josa(D,'을','를')} 밖에 있는 ${i_(save.friends[0])}에게 보냈다`,2800)],[3.1,()=>{w.want=0;w.spd=.8;S.door(HALL)}]],t=>{lt.position.x=13.2+Math.sin(t*5.2)*.34;lt.position.y=1.42+Math.abs(Math.cos(t*5.2))*.12;if(f.p.z<36)f.show(false)});dark.value.w=0;w.spd=0;w.open=0;w.set=0;w.want=0}
 st.end();G.lampK=1;if(!on())return;await ch.shot(3.0,(k,t)=>inside(t),[[.1,()=>{S.lift(null);ch.num('▲')}],[1.0,n('2')],[2.0,n('3')],[2.4,()=>{S.ding(null);A.line('l_open',{g:1});UI.sub('“문이 열립니다.”',1300)}]])}
export function arrive(ch,z){if(z===9)ch.here({sub:'지하 1층. 추운 바람이 <b>안치실</b> 쪽에서 분다. 지도를 확인하자',wake:17000,say:'승강기 통로에서 무거운 것이 떨어졌다. <b>톱장승</b>이다'});else ch.here({sub:'3층 수술실. 위층은 숫자 4 대신 <b>F</b>라고 적혀 있다',wake:15000,say:'계단을 밟는 소리가 올라온다. <b>톱장승</b>이 따라왔다'})}
// ================= number seven
async function rescue(ch){const c=ch.c,{G,P,save}=c,id=ch.run,on=()=>id===ch.run,D=save.friends[1];ch.ev.do7=1;G.mode='cine';G.dim=.58;ch.skip=false;c.quiet(1);c.stalker().a.root.visible=false;UI.show('hud',0);UI.bars(1);UI.sub('');UI.dread(0);A.music('');if(save.seen.do7)UI.skip(()=>ch.skip=true);
 const st=new Stage(ch),h=st.hero(),X=SEVEN.x,wt=st.friend(1,BARE),[la,lb]=G.lampsOn();st.light(la,0xc4d8ee,6,X+.9,2.1,27.6,5.5);st.light(lb,0xffd2a0,3.6,X-1.2,1.1,27.2,2.2);h.put(X+.55,0,27.2,PI+.12);h.look(V(X,.5,SEVEN.z));h.mood('scared');h.pant=.25;let k7=0,to=0;ch.drawer(0);
 await st.shot(2.5,(k,t)=>[[mix(X-1.5,X-1.2,k),mix(.95,.85,k),mix(26.9,26.5,k)],[mix(X+.15,X,k),.55,mix(25.2,24.8,k)],mix(46,38,k)],[...[.1,.32,.54,1.3,1.5,1.7].map(t=>[t,()=>{S.thud({x:X,y:.5,z:24.7});G.shake=.25}]),[.6,()=>st.cap('쿵, 쿵, 쿵',1200)]]);
 const f=await wt;if(!on()||!f){st.end();return}f.show().lie(X,.30,SEVEN.z-.05,0,0);f.mood({sq:1,sm:-.1});f.cold=1.4;f.lying.arm=.5;const pull=dt=>{k7+=(to-k7)*Math.min(1,dt*4.2);ch.drawer(k7);f.a.root.position.z=SEVEN.z-.05+1.80*k7};pull(0);
 // it comes out by itself
 await st.shot(1.9,(k,t)=>[[mix(X+1.75,X+1.55,k),mix(1.35,1.25,k),mix(27.7,27.3,k)],[X,mix(.45,.40,k),mix(24.9,25.6,sm(k*1.5))],mix(48,42,k)],[[.25,()=>{to=1;S.gate({x:X,y:.4,z:25});h.boo(1);h.mood('gasp')}],[1.2,()=>S.whisper({x:X,y:.6,z:25},.6)]],(t,dt)=>pull(dt));k7=to=1;pull(0);
 // and he sits up
 h.put(X+.85,0,27.45,PI+.42);h.look(f);await st.shot(st.len('do3')+.7,(k,t)=>[[mix(X-.55,X-.42,k),mix(.98,1.04,k),mix(27.25,27.0,k)],[X+.02,t<.5?mix(.42,.86,sm((t-.30)/.2)):.93,mix(25.4,25.75,sm((t-.3)/.3))],mix(40,36,k)],[[.30,()=>{f.lying.to=1;f.lying.k=13;f.lying.arm=.2;S.sting(.95);G.shake=.7;h.boo(1.2);f.mood('scream')}],[.52,()=>{st.say(f,'푸하! 안 죽었어! 진짜 추웠다고!','do3')}],[1.2,()=>f.mood('scared',{op:.2})]],(t,dt)=>pull(0));if(!on())return st.end();
 await st.shot(st.len('h33'+h.sx)+.4,k=>st.cu(h,{turn:-.42,dist:1.05,f:33}),[[.05,()=>{h.mood('gasp');st.say(h,'너, 여기 들어가 있었어?','h33')}]]);
 let l=st.len('do4');f.lying.head=[.32,-.10];await st.shot(l+.5,(k,t)=>[[mix(X+.62,X+.55,k),1.02,mix(26.85,26.72,k)],[X+.02,.92,25.72],mix(34,31,k)],[[.1,()=>{f.mood('doubt');st.say(f,'누가 부르길래, 대답했지. 그다음부터 기억이 안 나.','do4')}],[l*.55,()=>f.mood('tense')]]);if(!on())return st.end();
 // the saw in the corridor
 h.look(V(34.4,1.3,37));await st.shot(2.3,(k,t)=>[[mix(X-1.3,X-1.1,k),1.25,mix(25.9,26.1,k)],[X+1.3,1.12,28.4],mix(44,40,k)],[[.05,()=>A.play('saw',{x:34.4,y:1,z:40},{g:.8,ref:14,max:70})],[.3,()=>{h.mood('scared');f.mood('scared');f.lying.head=[.7,0];h.r=PI*.24}],[.5,()=>st.cap('톱 소리다! 승강기로 뛰자',1800)]]);
 UI.skip(null);save.seen.do7=1;await UI.fade(1,260);G.lampsOff();st.end();if(!on())return;ch.skip=false;ch.drawer(1);Object.assign(P.p,{x:X+.9,y:0,z:27.6});P.pv=null;P.cy=P.yaw=.2;P.cp=-.04;c.me().root.position.set(X+.9,0,27.6);UI.fade(0,500);
 ch.here({lift:false,sub:`${josa(D,'은','는')} 승강기 앞에서 기다린다. <b>승강기를 부르자!</b>`,ms:3600,grace:6,wake:4500,say:'<b>톱장승</b>이 복도에 있다',at:{x:46,y:0,z:38.4}});ch.soon(3900,()=>ch.liftOn());c.snap()}
// ================= room 407
/** the park seen from the window: two rows of lamps that go out one after the other */
function park(){const g=new T.Group(),M=(w,h,c,x,y,z)=>{const m=glow(w,h,c,{fog:false});m.position.set(x,y,z);m.rotation.y=-PI/2;g.add(m);return m},l=[];const gnd=glow(240,240,0x05080b,{fog:false});gnd.rotation.x=-PI/2;gnd.position.set(120,-.4,28);g.add(gnd);M(160,14,0x060a0f,112,5,28);for(let i=0;i<9;i++)for(const s of[-1,1]){const x=24+i*8.4,z=28+s*(7.5-i*.55);M(.10,3.4,0x10161a,x+.03,1.3,z);const a=M(.62,.62,0xffdf9e,x,3.1,z),b=glow(4.6,3.0,0x3a3018,{fog:false,transparent:true,opacity:.75});b.rotation.x=-PI/2;b.position.set(x,-.36,z);g.add(b);l.push([a,b,i])}
 const hl=glow(26,9,0x070c10,{fog:false});hl.position.set(104,4,28);hl.rotation.y=-PI/2;g.add(hl);g.off=k=>{for(const[a,b,i]of l)a.visible=b.visible=i>=k};return g}
export async function finale(ch){const c=ch.c,{G,P,save}=c,id=ch.run,on=()=>id===ch.run,F=save.friends[0],w=c.W().doors.find(q=>q.d.id==='w7'),y=FH;G.mode='cine';G.lift='end';G.dim=.56;ch.skip=false;c.quiet(1);UI.show('hud',0);UI.bars(1);UI.sub('');UI.dread(0);A.music('');if(save.seen.end3)UI.skip(()=>ch.skip=true);
 const st=new Stage(ch),h=st.hero(),f=await Promise.resolve(ch.sl);if(!on()){st.end();return}w.want=1;w.open=1;w.set=0;const[la,lb]=G.lampsOn();
 // 1. he is at the door, and he closes it
 const b=st.big(41.5,y,40.4,PI,'chase',3.4,1);st.light(la,0xc4d6ea,6,42.4,y+2.1,37.6,5);st.light(lb,0xffc890,4.5,41.0,y+1.7,27.4,2.4);h.put(41.5,y,35.0,PI).walk([[41.6,31.2]],3.6);h.mood('scared');h.pant=.5;
 await st.shot(2.3,(k,t)=>[[mix(39.6,39.9,k),y+mix(1.05,1.2,k),mix(30.6,30.0,k)],[41.6,y+1.25,mix(36.2,35.4,k)],mix(46,42,k)],[[.1,()=>A.play('laugh',{x:41.5,y:y+1,z:39},{g:1,ref:14,max:60})]],(t,dt)=>{b.z=Math.max(37.25,b.z-dt*2.4);if(b.z<37.3){b.st='post';b.sp=0}st.bigStep(dt)});
 h.stop();h.put(41.7,y,31.2,0);h.look(V(41.5,y+1.8,37));h.mood('gasp');b.z=37.25;b.st='post';b.sp=0;let sh=0;
 await st.shot(5.6,(k,t)=>[[mix(42.5,42.2,k),y+mix(1.40,1.48,k),mix(30.1,30.9,k)],[41.5,y+mix(1.62,1.50,k),37],mix(38,30,k)],[[.2,()=>S.sting(.45)],[1.3,()=>st.cap('톱장승은 들어오지 않았다',1900)],[2.9,()=>{w.want=0;w.spd=.42;S.creak({x:41.5,y,z:36.6})}],[4.0,()=>st.cap('그리고, 문을 닫아 주었다',2200)]],(t,dt)=>{b.saw=Math.max(0,1-Math.max(0,t-.5)/1.2);if(t>4.9)c.stalker().a.root.visible=false;st.bigStep(dt)});st.bg=null;c.stalker().a.root.visible=false;w.spd=0;if(!on())return st.end();
 // 2. the one in the bed
 const hd=V(BED.x,y+.72,BED.z-.66);st.light(la,0xbcd0dc,5,43.0,y+2.2,27.6,3.4);st.light(lb,0xffc890,3.4,BED.x-.95,y+1.35,BED.z-.55,3.0);h.put(42.35,y,29.6,PI).walk([[42.05,26.5]],1.05);h.look(hd);h.mood('doubt');h.pant=.12;if(f)f.lying.k=3;const lay=dt=>{if(f)f.update(dt,st.t)};
 await st.shot(3.8,(k,t)=>[[mix(39.0,39.3,k),y+mix(1.65,1.45,k),mix(28.3,27.6,k)],[mix(41.6,41.2,k),y+mix(.95,.80,k),mix(26.6,25.6,k)],mix(48,40,k)],[[.4,()=>S.beep(920,.05,.09)],[1.5,()=>S.beep(920,.05,.09)],[2.6,()=>S.beep(920,.05,.09)],[1.0,()=>st.cap('407호. 한윤슬',2200)]],(t,dt)=>lay(dt));
 h.stop();h.put(42.05,y,26.35,PI+.75);h.look(hd);const face=(k,a=0)=>[[mix(BED.x+.62,BED.x+.46,k),y+mix(1.42,1.30,k),mix(BED.z-.18,BED.z-.30,k)],[BED.x,y+.73,BED.z-.66],mix(38,32,k)-a];
 await st.shot(3.0,(k,t)=>face(k),[[.6,()=>S.beep(920,.05,.09)],[1.7,()=>S.beep(920,.05,.09)],[2.8,()=>S.beep(920,.05,.09)]],(t,dt)=>lay(dt));
 let l=st.len('h34'+h.sx);await st.shot(l+.6,k=>st.cu(h,{turn:-.42,dist:1.0,f:31}),[[.1,()=>{h.mood('soft',{wet:.4});st.say(h,'이 언니야. 휴대폰 주인.','h34')}]],(t,dt)=>lay(dt));if(!on())return st.end();
 // she speaks without waking
 const who={name:'한윤슬',col:COL[4],a:f&&f.a};l=st.len('y3');let s=0;await st.shot(l+1.3,(k,t)=>face(k*.7+.3,2*k),[[.2,()=>{S.ring(null);G.shake=.2}],[1.0,()=>{st.say(who,'마지막 한 장이, 남았어. 공원에, 있어.','y3');s=1}]],(t,dt)=>{gain.value+=((t<.9?.6+.4*Math.sin(t*50):1)-gain.value)*Math.min(1,dt*20);lay(dt)});gain.value=1;
 l=st.len('y4');await st.shot(l+.7,(k,t)=>[[mix(BED.x-.50,BED.x-.40,k),y+1.26,BED.z-.36],[BED.x,y+.73,BED.z-.66],mix(33,30,k)],[[.1,()=>st.say(who,'그 사람 얼굴을, 찾아 줘.','y4')]],(t,dt)=>lay(dt));
 await st.shot(1.5,k=>st.cu(h,{turn:.40,dist:.98,f:31}),[[.1,()=>{h.mood('gasp');S.whisper(null,.4)}],[.9,()=>h.mood('scared')]]);if(!on())return st.end();
 // 3. out there the lamps go
 const pk=st.add(park());pk.position.set(46,y-7.2,0);pk.off(0);G.lampsOff();st.light(la,0x9fb4c4,5,43.4,y+2.0,30.6,2.4);h.put(44.7,y,28.6,PI/2);h.look(V(90,y-3,28));h.mood('tense');h.phone(1);h.ear=.01;l=st.len('ha11');
 await st.shot(l+.7,(k,t)=>[[mix(43.55,43.75,k),y+1.46,mix(29.35,29.15,k)],[47,y+mix(1.10,.85,k),28.3],mix(46,40,k)],[[.1,()=>S.ring(null)],[.55,()=>st.say({name:F,col:COL[1]},'야, 큰일 났어. 공원 쪽 가로등이, 다 꺼졌어.','ha11',{pre:' (전화)'})]]);let k0=0;
 await st.shot(6.2,(k,t)=>[[mix(45.5,47.2,sm(k)),y+mix(1.45,1.7,k),mix(28.6,28.2,k)],[92,y-mix(5.2,3.4,k),28],mix(44,30,sm(k))],[...[0,1,2,3,4,5,6,7,8].map(i=>[.7+i*.42,()=>{pk.off(++k0);S.flick(null)}]),[4.9,()=>{S.sting(.7);st.cap('공원이 있던 자리가, 통째로 어두워졌다',2200)}]]);if(!on())return st.end();
 UI.skip(null);UI.sub('');await UI.fade(1,900);st.end();st.bigOff();G.lampsOff();G.lampK=1;G.dim=undefined;if(!on())return;save.seen.end3=1;await ch.album();if(on())c.fin()}
