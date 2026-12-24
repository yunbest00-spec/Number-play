// The first stage is also a lesson. Whenever something new turns up the fight stops, everything but one button goes dark,
// and the fight goes on once the player has pressed it. The words are recordings that the father left on the phone.
import {G,doAttack,doDash,doSkill,finisher,canMerge,addFoe,clampPos,evLine,ptOf,view} from './game.js';import {K} from './world.js';
import {HERO,MOVE,moveOf,COMBO} from './data.js';import * as A from './audio.js';
const $=s=>document.querySelector(s),R=Math.random;let U=null,cur=null,T=0,gap=0,wait=0,moved=0,spawned=0,lx=0,ly=0;
export const setTeach=u=>U=u;const les=()=>U.save.les||(U.save.les={});
export const knows=k=>!!les()[k];
const BASE=['mv','atk','xp','dash','b1','b2'],ANY=['obj','mark','gau','mg','fin'],BTN={'#bA':'atk','#bD':'dash','#b1':'b1','#b2':'b2'};
export function learn(k){const L=les();if(L[k])return;L[k]=1;if(!L.all&&G.tut&&[...BASE,...ANY].every(q=>L[q])){L.all=1;G.later.push([1.2,()=>U.ban('훈련 완료','이제 진짜 대장이야!')])}U.store()}
const near=r=>{const m=G.me;let n=0;for(const e of G.foes)if(!e.dead&&!e.gone&&e.spawnT<=0&&Math.hypot(e.x-m.x,e.y-m.y)<r)n++;return n};
const MV={dash:'위험할 땐 파란 버튼! 바퀴로 휙 달려서 공격을 피한단다. 눌러 봐!',leap:'이 로봇은 대시 대신 높이 뛰어올라. 떨어진 곳에 있던 적이 크게 다친단다. 눌러 봐!',shove:'이 로봇은 짧게 돌진하면서 적을 멀리 밀어낸단다. 눌러 봐!',guard:'이 로봇은 피하지 않고 막아 낸단다. 3초 동안 거의 다치지 않아. 눌러 봐!',fly:'이 로봇은 날아올라 폭탄을 떨어뜨려. 대신 체력을 조금 쓴단다. 눌러 봐!'};
// q: what to light up. act: what the press does. Without act any touch goes on; free: the fight does not stop
const L={
 mv:{q:'#joy',free:1,when:()=>G.time>=0,t:()=>'왼쪽 화면에 손가락을 대고 밀어 봐. 로봇이 따라서 움직인단다.'},
 atk:{q:'#bA',when:()=>near(240)>0||wait>3,t:()=>'적이 왔구나! 빨간 버튼으로 공격해 봐. 꾹 누르고 있으면 계속 때린단다.',act:doAttack},
 xp:{q:'#xp',when:()=>gap>3&&G.gems.length>0,t:()=>'적이 떨어뜨린 파란 수정을 모아 보렴. 맨 위의 줄이 가득 차면 레벨이 올라!'},
 dash:{q:'#bD',when:()=>gap>3&&(G.me.lv>1||gap>12)&&near(280)>0&&G.me.dashCd<=0,t:()=>MV[moveOf(G.me.k)],act:()=>{doDash();if(G.me.dashCd<=0){G.me.st='idle';doDash()}}},
 b1:{q:'#b1',when:()=>gap>4&&(near(300)>2||gap>14)&&G.me.cds[0]<=0,t:()=>`필살기 '${sk(0)}'! 적이 모였을 때 누르면 한꺼번에 날려 버린단다. 눌러 봐!`,act:()=>skill(0)},
 b2:{q:'#b2',when:()=>gap>5&&(near(300)>2||gap>14)&&G.me.cds[1]<=0,t:()=>`두 번째 필살기 '${sk(1)}'! 쓰고 나면 숫자가 사라질 때까지 기다리면 된단다. 눌러 봐!`,act:()=>skill(1)},
 obj:{q:'#obj',when:()=>!!evLine(),t:()=>'해야 할 일과 남은 시간은 여기에 나온단다. 잠든 친구들 곁에서 적을 막아 줘!'},
 mark:{q:null,at:()=>{const q=G.marks.find(q=>q.e&&(q.e.boss||q.e.elite)&&q.t<.4);if(!q)return null;const v=view(),z=G.cam.z*v.Z,c=q.k==='c',d=c?0:Math.min(q.len*.4,190),x=q.x+(c?0:Math.cos(q.a)*d),y=q.y+(c?0:Math.sin(q.a)*d),r=c?q.r:110,X=v.W/2+(x-G.cam.x)*z,Y=v.H/2+(y*K-G.cam.y)*z;return[X-r*z,Y-r*K*z,r*2*z,r*2*K*z]},when:()=>G.marks.some(q=>q.e&&(q.e.boss||q.e.elite)&&q.t<.25),t:()=>`빨간 표시는 공격이 떨어질 자리야. 표시 밖으로 얼른 피하렴! ${MOVE[moveOf(G.me.k)].n} 버튼도 써 봐.`},
 gau:{q:'#bM',when:()=>G.mergeOK&&G.me.dual<=0&&gap>.5,t:()=>'이건 합체 게이지야. 적을 쓰러뜨릴 때마다 차오른단다. 가득 채워 보자!'},
 mg:{q:'#bM',when:()=>canMerge()&&gap>.6,t:()=>`합체 게이지가 가득 찼어! 버튼을 눌러서 ${COMBO[G.me.k].pn}${wa(COMBO[G.me.k].pn)} 합체해!`,act:()=>U.merge()},
 fin:{q:'#bM',when:()=>{const m=G.me;return m.dual>0&&m.fin&&m.finT<=0&&m.dualMax-m.dual>3.5&&(near(420)>2||m.dualMax-m.dual>7)},t:()=>'마지막 비밀 무기, 초필살기! 합체했을 때 딱 한 번 쓸 수 있는 가장 센 기술이야. 눌러 봐!',act:finisher}};
const wa=w=>(w.charCodeAt(w.length-1)-0xAC00)%28?'과':'와',sk=i=>HERO[G.me.form].sk[i].n,skill=i=>{doSkill(i);if(G.me.cds[i]<=0){G.me.st='idle';doSkill(i)}};
// where an element lies in the coordinates of the game, also when the page is turned
const rect=s=>{const r=$(s).getBoundingClientRect(),a=ptOf({clientX:r.left,clientY:r.top}),b=ptOf({clientX:r.right,clientY:r.bottom});return[Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.abs(a[0]-b[0]),Math.abs(a[1]-b[1])]};
const hideNew=()=>{for(const s in BTN)$(s).classList.toggle('nl',!!G.tut&&!knows(BTN[s])&&(!cur||cur.k!==BTN[s]))};
export function resetTeach(){cur=null;T=gap=wait=moved=spawned=0;const d=$('#les');d.className='';G.calm=G.tut&&!knows('atk')?1:0;if(G.me){lx=G.me.x;ly=G.me.y}hideNew()}
function open(k){const q=L[k];cur={...q,k};T=0;const d=$('#les'),full=k==='mv';d.className='on '+(q.free?'free ':'')+(q.act?'act ':'')+(q.free||q.act?'':'note ')+(k==='mv'?'sld ':'')+(k==='xp'||k==='obj'?'low ':'')+(k==='mark'?'upp ':'');hideNew();
  if(!q.free){G.mode='teach';G.hold=0;if(G.joy)G.joy.m=0;U.drop()}
  const h=$('#leH'),B=q.q?rect(q.q):q.at&&q.at();if(B){const[x,y,w,g]=B,rd=q.act||q.free||q.q==='#bM'||q.at,p=rd?Math.max(w,g)*.10:4;h.style.cssText=`left:${x-p}px;top:${y-p}px;width:${w+p*2}px;height:${g+p*2}px;border-radius:${rd?'50%':'8px'}`;const f=$('#leP');f.style.cssText=`left:${x+w*.5}px;top:${y+g*.52}px`;cur.box=[x-p,y-p,w+p*2,g+p*2]}else{h.style.cssText='left:50%;top:50%;width:0;height:0;border:0';cur.box=null}
  $('#leP').style.display=q.act||q.free?'':'none';const t=q.t();$('#leT').textContent=t;$('#leG').textContent=q.free||q.act?'':'화면을 누르면 계속해요';U.face($('#leF'),'dad',t);A.say('dad',t);A.sfx(q.free?'ui':'ready',10)}
function shut(){const q=cur;cur=null;gap=wait=0;$('#les').className='';A.hush();if(!q.free){G.mode='play';G.me.inv=Math.max(G.me.inv,.8)}learn(q.k);if(q.k.startsWith('mv_')===false&&q.k==='dash')learn('mv_'+moveOf(G.me.k));hideNew();if(q.k==='atk')G.calm=0;A.sfx('ok',10);if(q.act)q.act()}
export const teachKey=()=>{if(cur&&!cur.free&&T>.45)shut()};
export function teachTap(x,y){if(!cur||cur.free)return;if(T<.45)return;if(!cur.act){shut();return}const[a,b,w,h]=cur.box,r=Math.max(w,h)*.75;if(Math.hypot(x-a-w/2,y-b-h/2)<r)shut();else{const d=$('#les');d.classList.remove('miss');void d.offsetWidth;d.classList.add('miss');A.sfx('no',200)}}
// "no more lessons": everything is known at once
export function teachOff(){const S=les();for(const k of[...BASE,...ANY,'card'])S[k]=1;S.all=1;U.store();const free=cur&&cur.free;cur=null;$('#les').className='';A.hush();if(!free&&G.mode==='teach')G.mode='play';G.calm=0;hideNew();A.sfx('ui')}
export function teach(dt){const m=G.me;if(!m)return;T+=dt;
  if(cur){if(cur.free){if(G.mode!=='play'){return}moved+=Math.hypot(m.x-lx,m.y-ly);lx=m.x;ly=m.y;if(moved>150&&T>1)shut()}return}
  if(G.mode!=='play'||m.st==='down'||m.pend>0||G.bossDown)return;gap+=dt;
  if(!G.tut){const v=moveOf(m.k);if(v!=='dash'&&!knows('mv_'+v)&&G.S&&G.time>2.5&&near(300)>0&&m.dashCd<=0){L['mv_'+v]={...L.dash,t:()=>MV[v]};open('mv_'+v)}return}
  if(gap<.35)return;const n=BASE.find(k=>!knows(k));
  if(n==='atk'){if(!spawned){spawned=1;const P=G.L.sw[0][1];for(let i=0;i<4;i++){const a=(m.f>0?0:Math.PI)+(i-1.5)*.5;addFoe(P[R()*P.length|0],...clampPos(m.x+Math.cos(a)*250,m.y+Math.sin(a)*190))}}wait+=dt}
  if(n&&L[n].when()){open(n);return}if(knows('atk'))for(const k of ANY)if(!knows(k)&&L[k].when()){open(k);return}}
