// Commands for combining, four seconds in the middle difficulty and three in the hard one: sums, pictures, patterns.
// The shadow quiz is too easy for the hard one and stays out of it.
import {IMG} from './rig.js';
const R=Math.random,ri=(a,b)=>a+Math.floor(R()*(b-a+1)),mix=a=>{const b=[...a];for(let i=b.length-1;i>0;i--){const j=ri(0,i);[b[i],b[j]]=[b[j],b[i]]}return b},pick=(a,n)=>mix(a).slice(0,n);
const jumble=a=>{let b;do b=mix(a);while(b.every((v,i)=>v===a[i])||b.every((v,i)=>v===a[a.length-1-i]));return b};
const near=(v,n,min=0)=>{const S=new Set();for(const d of mix([1,-1,2,-2,10,-10,3,-3]))if(S.size<n&&v+d>=min)S.add(v+d);return[...S]};
const btn=(k,html,ok)=>`<button data-k="${k}"${ok?' data-ok="1"':''}>${html}</button>`;
const CARS=['police','fire','medi','racer','fork','jet','dump','mixer','dozer','copter'];
const COL=['#ff5a6e','#4aa8ff','#ffc12e','#3fdc84','#c77aff'],SH={o:'<circle cx="12" cy="12" r="9"/>',t:'<path d="M12 2.500 22 21H2z"/>',s:'<path d="M3.500 3.500h17v17h-17z"/>',x:'<path d="m12 1.500 3.200 6.800 7.300.9-5.400 5.100 1.400 7.400L12 18l-6.500 3.700 1.400-7.400L1.500 9.200l7.300-.9z"/>',d:'<path d="M12 1.500 22 12 12 22.500 2 12z"/>'};
const shape=([s,c])=>`<svg viewBox="0 0 24 24" style="fill:${COL[c]}">${SH[s]}</svg>`;
const ARW={U:0,R:90,D:180,L:270},arrow=k=>`<svg viewBox="0 0 24 24" style="transform:rotate(${ARW[k]}deg)"><path d="M12 2 22 13h-6v9H8v-9H2z"/></svg>`;
const Q={
 // sums
 math(hard){let t,v;if(hard){const m=ri(0,2);if(m===0){const a=ri(3,9),b=ri(3,9);t=`${a} × ${b}`;v=a*b}else if(m===1){const a=ri(14,58),b=ri(6,28);t=`${a} + ${b}`;v=a+b}else{const a=ri(24,70),b=ri(7,19);t=`${a} − ${b}`;v=a-b}}else if(R()<.55){const a=ri(2,9),b=ri(2,9);t=`${a} + ${b}`;v=a+b}else{const b=ri(2,8),a=b+ri(1,9);t=`${a} − ${b}`;v=a-b}
  return{title:'정답을 눌러라!',body:`<div class="qq">${t} = <i>?</i></div>`,opts:mix([v,...near(v,hard?3:2)]).map(o=>btn(o,o,o===v)),big:1}},
 // what comes next
 seq(hard){const S=pick(Object.keys(SH),3).map((s,i)=>[s,(i*2+ri(0,1))%5]),P=hard?mix([[0,1,1],[0,0,1],[0,1,2]])[0]:mix([[0,1],[0,1,2]])[0],n=hard?7:5,L=[...Array(n)].map((_,i)=>S[P[i%P.length]]),a=S[P[n%P.length]];
  return{title:'다음에 올 모양은?',body:`<div class="qr">${L.map(shape).join('')}<i>?</i></div>`,opts:mix(S).map((q,i)=>btn(i,shape(q),q===a))}},
 // the piece that is missing from the picture
 piece(hard){const L=CARS.filter(k=>IMG['v_'+k]),who=pick(L,1)[0],C=3,W=2,n=hard?4:3;const im=IMG['v_'+who],w=im.width/C,h=im.height/W;const t=document.createElement('canvas');t.width=C;t.height=W;const T=t.getContext('2d',{willReadFrequently:true});T.drawImage(im,0,0,C,W);const d=T.getImageData(0,0,C,W).data,cells=[...Array(C*W).keys()].sort((a,b)=>d[b*4+3]-d[a*4+3]).slice(0,5),c=mix(cells),a=c[0];
  return{title:'빠진 조각을 찾아라!',body:`<canvas class="qb" width="360" height="200"></canvas>`,opts:mix(c.slice(0,n)).map(q=>btn(q,`<canvas width="150" height="120" data-c="${q}"></canvas>`,q===a)),
   draw(d){const B=d.querySelector('.qb'),x=B.getContext('2d'),s=Math.min(B.width*.96/im.width,B.height*.96/im.height),ox=(B.width-im.width*s)/2,oy=(B.height-im.height*s)/2;x.drawImage(im,ox,oy,im.width*s,im.height*s);const X=ox+(a%C)*w*s,Y=oy+(a/C|0)*h*s;x.fillStyle='#0a1230';x.fillRect(X,Y,w*s,h*s);x.strokeStyle='#ffe14a';x.lineWidth=4;x.setLineDash([9,7]);x.strokeRect(X+2,Y+2,w*s-4,h*s-4);x.fillStyle='#ffe14a';x.font='54px BHS,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText('?',X+w*s/2,Y+h*s/2+3);
    d.querySelectorAll('[data-c]').forEach(c=>{const q=+c.dataset.c,y=c.getContext('2d'),z=Math.min(c.width/w,c.height/h);y.drawImage(im,(q%C)*w,(q/C|0)*h,w,h,(c.width-w*z)/2,(c.height-h*z)/2,w*z,h*z)})}}},
 // whose shadow is it
 shadow(hard){const L=['police','dozer','spike','fork','B1','B2','B3','B4','B7','whl','spi','bat','tro2'],c=pick(L,hard?4:3),a=c[0];return{title:'누구의 그림자일까?',body:`<canvas class="qb sd" width="260" height="220" data-b="${a}"></canvas>`,opts:mix(c).map(q=>btn(q,`<canvas width="150" height="130" data-b="${q}"></canvas>`,q===a)),pics:1}},
 // copy the arrows
 arrow(hard){const n=hard?5:3,K=['L','U','D','R'],S=[];while(S.length<n){const k=K[ri(0,3)];if(!(S.length>1&&S[S.length-1]===k&&S[S.length-2]===k))S.push(k)}return{title:'화살표를 똑같이 눌러라!',body:`<div class="qr ar">${S.map((k,i)=>`<b data-i="${i}">${arrow(k)}</b>`).join('')}</div>`,opts:K.map(k=>btn(k,arrow(k))),want:S}},
 // numbers in order
 order(hard){const n=hard?5:4,down=hard&&R()<.5,S=[...Array(n)].map((_,i)=>i+1),W=down?[...S].reverse():S;return{title:down?`${n}부터 거꾸로 눌러라!`:'1부터 차례로 눌러라!',body:'',opts:jumble(S).map((k,i)=>`<button data-k="${k}" style="--q:${COL[(k*2)%5]}">${k}</button>`),want:W.map(String),big:1,round:1}}};
let last='';export function makeQuiz(hard){const K=Object.keys(Q).filter(k=>k!==last&&!(hard&&k==='shadow')&&(k!=='piece'||IMG.v_police)),t=last=K[ri(0,K.length-1)];return{type:t,...Q[t](hard)}}
export const quizOf=(t,hard)=>({type:t,...Q[t](hard)});export const QUIZ=Object.keys(Q);
