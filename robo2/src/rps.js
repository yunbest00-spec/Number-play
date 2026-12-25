// the medal machine of the old arcades: the hand in the lamp field flickers, the player stops it with a button.
// A win sets the light running round the ring and pays the number it stops on, a draw plays the same go again, a loss ends the go.
import * as A from './audio.js';
export const RING=[80,50,60,50,80,50,200,50,60,50,80,60],LOSE=10;
const N={s:'가위',r:'바위',p:'보'},BEAT={s:'p',r:'s',p:'r'},ALL=['s','r','p'];
// a robot's glove, drawn: thick rounded fingers with a dark rim and knuckle plates
const F={s:[[[62,96],[42,22]],[[92,96],[112,22]]],r:[],p:[[[50,92],[30,30]],[[68,88],[60,14]],[[88,88],[94,14]],[[106,92],[126,30]]]};
export const hand=(k,c='#ffb01e',d='#a85a00')=>{const f=F[k],L=(a,b,w,q)=>`<path d="M${a}L${b}" stroke="${q}" stroke-width="${w}" stroke-linecap="round"/>`,th=k==='p'?[[46,122],[14,92]]:null,fist=k==='p'?'':[0,1,2,3].filter(i=>k==='r'||i>1).map(i=>{const x=k==='r'?50+i*19:70+(i-2)*20,y=k==='r'?82:100;return`<rect x="${x-10}" y="${y-4}" width="19" height="34" rx="8" fill="${c}" stroke="#1a1030" stroke-width="5"/><rect x="${x-6}" y="${y+2}" width="11" height="8" rx="3" fill="#fff8"/>`}).join('');
  return`<svg viewBox="${k==='r'?'18 50 122 128':'0 0 156 176'}" aria-hidden="true">${f.map(([a,b])=>L(a,b,30,'#1a1030')).join('')}${th?L(...th,30,'#1a1030'):''}<path d="M40 88q38-20 76 0l4 42q-6 26-42 26t-42-26z" fill="#1a1030" stroke="#1a1030" stroke-width="10" stroke-linejoin="round"/>${f.map(([a,b])=>L(a,b,20,c)+L([a[0]*.62+b[0]*.38,a[1]*.62+b[1]*.38],[a[0]*.60+b[0]*.40,a[1]*.60+b[1]*.40],20,d)+L([b[0]-3,b[1]+2],[b[0]-3,b[1]+8],7,'#fff9')).join('')}${th?L(...th,20,c):''}<path d="M42 90q36-18 72 0l3 40q-6 22-39 22t-39-22z" fill="${c}"/><path d="M54 112h48v22q-24 14-48 0z" fill="${d}" opacity=".55"/>${fist}${k==='p'?'':`<path d="M44 128q22 12 44 0" stroke="#1a1030" stroke-width="24" stroke-linecap="round" fill="none"/><path d="M46 128q20 10 40 0" stroke="${c}" stroke-width="14" stroke-linecap="round" fill="none"/>`}<rect x="50" y="154" width="56" height="20" rx="5" fill="#3a4478" stroke="#1a1030" stroke-width="4"/></svg>`};
const $=s=>document.querySelector(s),PI=Math.PI,TAU=PI*2;
// the three hands as lamps, 27 x 27
const LED={};const led=k=>{if(LED[k])return LED[k];const n=27,c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d',{willReadFrequently:true}),L=(q,w,o)=>{g.globalCompositeOperation=o?'destination-out':'source-over';g.lineWidth=w;g.beginPath();q.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()};g.strokeStyle=g.fillStyle='#fff';g.lineCap=g.lineJoin='round';
  if(k==='p'){L([[9,16],[5.5,7.5]],3.4);L([[11.8,14],[10.6,3.4]],3.4);L([[15.6,14],[16.4,3.4]],3.4);L([[18.6,16],[21.8,7]],3.4);L([[9,20],[3.4,15.4]],3.4);L([[10.5,18.5],[17,18.5]],9)}
  else if(k==='s'){L([[11.4,14],[7.4,3.6]],3.8);L([[15.4,14],[20,3.6]],3.8);L([[10.5,18.6],[16.6,18.6]],9);L([[14.6,16.4],[14.6,20]],1.1,1);L([[18,16.4],[18,19.6]],1.1,1);L([[7.6,18.6],[12.6,21]],1.1,1)}
  else{L([[9,12.4],[18,12.4]],9);L([[9,17],[18,17]],10);for(const x of[9.8,13.6,17.4])L([[x,8],[x,14]],1.1,1);L([[6.6,17.4],[14.6,18.6]],1.1,1)}
  const d=g.getImageData(0,0,n,n).data,o=[];for(let y=0;y<n;y++)for(let x=0;x<n;x++)if(d[(y*n+x)*4+3]>120)o.push([(x+.5)/n*2-1,(y+.5)/n*2-1]);return LED[k]=o};
// o: goes, extra coins on a win, icon html of the coin, add(n) books the coins at once
export function rps(o,done){const d=$('#rps'),T0=o.goes,rnd=n=>Math.random()*n|0;let n=0,wins=0,got=0,bonus=0,st='',t=0,cur=rnd(3),mine=null,lit=-1,left=0,all=0,pay=0,hum=()=>0,raf=0,last=0,next=null,fresh=1;const res=[];
  d.innerHTML=`<div class="mch"><canvas></canvas><div class="mcp"><h2>가위바위보</h2><div class="rds"></div><p class="mms"></p><div class="mbt">${ALL.map(k=>`<button data-h="${k}"><span>${hand(k)}</span><b>${N[k]}</b></button>`).join('')}</div><button class="go fin">코인 받고 끝내기</button></div></div>`;
  const cv=d.querySelector('canvas'),g=cv.getContext('2d'),M=d.querySelector('.mms'),box=d.querySelector('.mch'),say=(a,b)=>{M.innerHTML=`<b>${a}</b>${b||''}`},cls=c=>box.className='mch '+c;
  const dots=()=>{d.querySelector('.rds').innerHTML=Array.from({length:T0+bonus},(_,q)=>`<span class="${res[q]===undefined?'':res[q]>0?'win':'lose'} ${q===n?'now':''}">${res[q]===undefined?q===T0?'보너스':q+1+'판':res[q]>0?'이김':'짐'}</span>`).join('')+`<em>${o.ic} ${got}</em>`};
  const go=(s,x)=>{st=s;t=0;next=x||null};
  const pick=(again)=>{cls('sp');mine=null;lit=-1;say(again?'비겼다! 다시!':n===T0?'보너스 한 판!':'가위, 바위…','하나를 눌러!');dots();hum();A.sfx('lever',10);hum=A.wheel();go('pick')};
  const book=v=>{got+=v;o.add(v)};
  const endGo=()=>{n++;if(n===T0&&T0>1&&wins===T0)bonus=1;dots();if(n<T0+bonus){pick();return}cls('end');lit=-1;say(wins>=T0?'모두 이겼다!':'끝!',`<u>${o.ic} ${got}</u>`);if(got>=100)A.sfx('win');go('end')};
  const press=h=>{if(st!=='pick')return;hum();A.sfx('reel',10);mine=h;cur=rnd(3);const c=ALL[cur];A.buzz(14);
    if(c===h){cls('draw');say('비겼다!','한 번 더!');A.sfx('ready',10);go('wait',()=>pick(1));return}
    if(BEAT[h]!==c){cls('lose');res[n]=0;book(LOSE);say('졌다!',`<u>${o.ic} +${LOSE}</u>`);A.sfx('no',10);dots();go('wait',endGo);return}
    // the number is drawn fairly, every field alike; the coins are booked before the light starts to run
    cls('win');wins++;const to=rnd(RING.length);pay=RING[to]+o.extra;res[n]=pay;book(pay);lit=rnd(RING.length);all=left=RING.length*3+(to-lit+RING.length)%RING.length;say('이겼다!','어디서 멈출까?');A.sfx('evo',10);go('wait',()=>go('run'))};
  d.querySelectorAll('[data-h]').forEach(b=>b.addEventListener('pointerdown',e=>{e.preventDefault();press(b.dataset.h)}));
  const stepTo=dt=>{t+=dt;if(st==='pick'){if(t>.085){t=0;cur=(cur+1)%3}}else if(st==='wait'){if(t>(box.classList.contains('win')?.9:1.25)&&next){const f=next;next=null;f()}}
    else if(st==='run'){const p=1-left/all,iv=.045+.30*p**5;if(t>=iv){t=0;lit=(lit+1)%RING.length;left--;A.sfx('tick',10,{r:1+.25*p});if(left<=0){A.sfx('reel',10);A.sfx(pay>=200?'win':'coins',10);A.buzz(pay>=200?[40,40,90]:30);say(pay>=200?'대박!':'이겼다!',`<u>${o.ic} +${pay}</u>`);cls('win pd');dots();go('paid')}}}
    else if(st==='paid'&&t>(pay>=200?2.8:1.9))endGo();draw()};
  let W=0;const draw=()=>{const r=cv.clientWidth;if(!r)return;const q=Math.min(2,devicePixelRatio||1);if(W!==r*q){W=cv.width=cv.height=Math.round(r*q)}const R=W/2,F=(s)=>`${s*R}px BHS,sans-serif`,clk=performance.now()/1000,L=RING.length;g.setTransform(1,0,0,1,R,R);g.clearRect(-R,-R,W,W);g.textAlign='center';g.textBaseline='middle';
    // outer signs: what happened
    const now=st==='wait'||st==='paid'||st==='run'?box.classList.contains('win')?'win':box.classList.contains('draw')?'draw':box.classList.contains('lose')?'lose':'':'';
    for(const[k,a0,a1,c,s]of[['win',-150,-30,'#e8322c','이겼다'],['draw',-22,82,'#f2c51e','비겼다'],['lose',98,202,'#3d8f4c','졌다']]){const A0=a0*PI/180,A1=a1*PI/180,on=now===k&&(st!=='wait'||Math.sin(clk*22)>-.3);g.beginPath();g.arc(0,0,R*.985,A0,A1);g.arc(0,0,R*.80,A1,A0,true);g.closePath();g.fillStyle=on?'#fff6c8':c;g.globalAlpha=on||!now?1:.45;g.fill();g.globalAlpha=1;g.lineWidth=R*.014;g.strokeStyle='#0d1440';g.stroke();g.font=F(.125);g.fillStyle=on?c:'#fff';const m=(A0+A1)/2,w=.17;[...s].forEach((ch,i)=>{const down=k!=='win',a=m+(i-(s.length-1)/2)*w*(down?-1:1);g.save();g.rotate(a+PI/2);g.translate(0,-R*.89);if(down)g.rotate(PI);g.fillText(ch,0,0);g.restore()})}
    // the ring of numbers
    for(let i=0;i<L;i++){const a=-PI/2+i*TAU/L,h=PI/L,v=RING[i],on=i===lit&&(st!=='paid'||Math.sin(clk*20)>-.2),big=v===200;g.beginPath();g.arc(0,0,R*.785,a-h,a+h);g.arc(0,0,R*.535,a+h,a-h,true);g.closePath();g.fillStyle=on?'#ffe14a':big?'#7a1fb8':i%2?'#1f7a4a':'#f7f4ea';g.fill();g.strokeStyle='#0d1440';g.lineWidth=R*.012;g.stroke();if(on){g.save();g.globalCompositeOperation='lighter';g.shadowColor='#ffd23c';g.shadowBlur=R*.12;g.fillStyle='#ffd23c55';g.fill();g.restore()}
      g.save();g.rotate(a+PI/2);g.translate(0,-R*.66);if(Math.sin(a)>.4)g.rotate(PI);g.font=F(big?.135:.15);g.fillStyle=on?'#7a1200':big?'#ffe14a':i%2?'#fff':'#c4241c';g.fillText(v,0,0);g.restore()}
    // the lamp field
    g.beginPath();g.arc(0,0,R*.52,0,TAU);g.fillStyle='#061a10';g.fill();g.lineWidth=R*.03;g.strokeStyle='#c9d2e6';g.stroke();const n2=27,z=R*.40,on=new Set(led(ALL[cur]).map(([x,y])=>Math.round((x+1)*n2/2-.5)+','+Math.round((y+1)*n2/2-.5))),flick=st==='wait'&&Math.sin(clk*22)<-.3,D=z/n2*2;
    for(let y=0;y<n2;y++)for(let x=0;x<n2;x++){const X=((x+.5)/n2*2-1)*z*1.08,Y=((y+.5)/n2*2-1)*z*1.08;if(X*X+Y*Y>(R*.485)**2)continue;const l=on.has(x+','+y)&&!flick;g.beginPath();g.arc(X,Y,D*.40,0,TAU);g.fillStyle=l?'#ff4a30':'#0f3521';g.fill();if(l){g.beginPath();g.arc(X-D*.08,Y-D*.08,D*.17,0,TAU);g.fillStyle='#ffc9a8';g.fill()}}};
  const loop=T=>{if(!d.classList.contains('on'))return;raf=requestAnimationFrame(loop);if(window.__stop)return;stepTo(Math.min(.1,last?(T-last)/1000:0));last=T};
  d.querySelector('.fin').onclick=()=>{cancelAnimationFrame(raf);hum();d.classList.remove('on');A.sfx('ok');done(got)};
  window.RP={step:stepTo,press,get st(){return st},get got(){return got},res,get pay(){return pay},get lit(){return RING[lit]},get cur(){return ALL[cur]}};
  d.classList.add('on');pick();raf=requestAnimationFrame(loop)}
