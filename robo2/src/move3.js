// Motion for the 3D robots. All numbers are degrees.
// l=thigh swing fwd, k=knee bend, n=toe down, o=leg out, u=foot turn | a=arm swing fwd, b=arm out, e=elbow bend, t=arm twist, c=wrist
// pl/py/pr=pelvis lean/turn/roll, sl/sy/sr=spine lean/turn/roll, hl/hy=head, w/wl/wr=wings, m*=boom, cp=cape, g=sword. Turn + brings the right side forward.
import {M3,add3} from './p3d.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2,mix=(a,b,t)=>a+(b-a)*t,cl=(v,a,b)=>v<a?a:v>b?b:v,ez=t=>t<=0?0:t>=1?1:t*t*(3-2*t);
const wrap=a=>Math.atan2(S(a),C(a));
// smooth curve through keys [t,v]; speed carries through, never overshoots
const kf=(p,k)=>{const n=k.length-1;if(p<=k[0][0])return k[0][1];if(p>=k[n][0])return k[n][1];let i=0;while(p>k[i+1][0])i++;const sl=j=>(k[j+1][1]-k[j][1])/(k[j+1][0]-k[j][0]),tn=j=>{if(j===0||j===n)return 0;const a=sl(j-1),b=sl(j);return a*b<=0?0:2*a*b/(a+b)};const w=k[i+1][0]-k[i][0],t=(p-k[i][0])/w,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*k[i][1]+(t3-2*t2+t)*w*tn(i)+(-2*t3+3*t2)*k[i+1][1]+(t3-t2)*w*tn(i+1)};
const seq=(p,ks)=>{const o={};for(const q of ks)for(const k in q[1])o[k]=0;for(const k in o)o[k]=kf(p,ks.map(q=>[q[0],q[1][k]??0]));return o};
// one stride, 0 = heel touches the ground in front
const cyc=(u,ks)=>{u=((u%1)+1)%1;const n=ks.length;let i=0;while(i<n-1&&u>=ks[i+1][0])i++;const g=j=>{const m=((j%n)+n)%n;return[ks[m][0]+Math.floor(j/n),ks[m][1]]};const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],t=(u-b[0])/h,m1=(c[1]-a[1])/(c[0]-a[0])*h,m2=(d[1]-b[1])/(d[0]-b[0])*h,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*b[1]+(t3-2*t2+t)*m1+(-2*t3+3*t2)*c[1]+(t3-t2)*m2};
const TH=[[0,34],[.14,20],[.3,-6],[.44,-30],[.56,-24],[.72,22],[.86,48]],KN=[[0,14],[.12,30],[.28,20],[.43,16],[.57,72],[.7,98],[.86,50]],TO=[[0,-14],[.1,0],[.28,0],[.43,34],[.57,52],[.74,18],[.9,-12]];
// ---- per robot character
const ST={police:{amp:1,lean:15,arm:46,bounce:26,elb:82,out:7,stride:1.3,guard:1},fork:{amp:.72,lean:9,arm:32,bounce:10,elb:48,out:9,stride:1.0,guard:.5},spike:{amp:.84,lean:15,arm:34,bounce:16,elb:42,out:11,stride:1.14,guard:.4},dual:{amp:.74,lean:10,arm:30,bounce:14,elb:44,out:6,stride:1.05,guard:.3}};
export function runPose(k,u,v=1){const s=ST[k],A=s.amp*(.55+.45*v),q=TAU*(u+.06),c=C(q),o={};
  for(const[d,x]of[['R',u],['L',u+.5]]){o['l'+d]=cyc(x,TH)*A+(k==='police'?3:0);o['k'+d]=cyc(x,KN)*A;o['n'+d]=cyc(x,TO)*A;o['o'+d]=s.out*.55;o['u'+d]=3}
  // arms swing against the leg on the same side
  o.aR=-6-s.arm*c;o.aL=-6+s.arm*c;o.eR=s.elb-20*c;o.eL=s.elb+20*c;o.bR=12+5*c;o.bL=12-5*c;o.tR=16;o.tL=16;
  o.py=9*c*A;o.sy=-24*c*A;o.hy=15*c*A;o.pl=s.lean*.45;o.sl=s.lean*.75+2*C(q*2);o.hl=-s.lean*.6;o.pr=-3.5*S(q)*A;o.sr=4*S(q)*A;o.air=s.bounce*Math.max(0,C(2*TAU*(u-.47)))*v;o.w=5+4*S(q*2);o.wl=-6*v;o.cp=26*v+5*S(q*2);if(k==='dual'){o.aR=-34-7*c;o.eR=16;o.bR=20;o.g=-14;o.tR=0}return o}
const guard=(k,t)=>{const b=S(t*2.6),g=ST[k].guard;const o={lR:-10,lL:16,kR:16+1.5*b,kL:20+1.5*b,oR:9,oL:9,uR:16,uL:6,nR:0,nL:0,py:-12,pl:3,sl:4+1.4*b,sy:-6,hy:16,hl:-3-b,aR:mix(4,24,g)+2*b,aL:mix(8,46,g)-2*b,bR:14,bL:14,tR:mix(6,30,g),tL:mix(6,34,g),eR:mix(20,96,g)+3*b,eL:mix(24,84,g)-3*b,w:3*S(t*1.7),wl:0,cp:4+4*S(t*2),x:0,z:0,air:0,pr:0,sr:0,g:0,mx:0,my:1.5*b,mz:1.5*b};
  if(k==='dual'){o.aR=12+2*b;o.eR=26;o.g=26;o.tR=8;o.bR=17}if(k==='spike'){o.sl=9+1.5*b;o.bR=20;o.bL=18}return o};
const HT=.42;// moment of impact inside every attack
const ATK={
 police:{
  atk1:G=>[[0,{...G,sy:-34,py:-14,aR:-34,eR:112,bR:20,aL:58,eL:70,sl:0,lL:8,kL:34,lR:-6,kR:30,x:-10,z:-24,w:8}],[.24,{...G,sy:-52,py:-20,aR:-52,eR:122,bR:22,aL:66,eL:58,sl:-3,lL:24,kL:44,nL:-6,lR:-8,kR:36,z:-34,w:12}],[HT,{...G,sy:34,py:16,aR:88,eR:4,bR:4,tR:0,aL:-28,eL:104,sl:15,pl:7,lL:44,kL:46,lR:-36,kR:10,nR:26,z:62,hy:-30,w:-12}],[.56,{...G,sy:40,py:18,aR:84,eR:8,bR:2,tR:0,aL:-32,eL:104,sl:17,pl:8,lL:46,kL:50,lR:-38,kR:12,nR:28,z:70,hy:-34,w:-8}],[1,G]],
  atk2:G=>[[0,{...G,sy:36,py:14,aL:-26,eL:110,bL:20,aR:54,eR:80,sl:6,lL:36,kL:44,lR:-26,kR:18,nR:14,z:26}],[.24,{...G,sy:50,py:18,aL:-46,eL:120,bL:26,aR:58,eR:70,sl:3,lL:22,kL:40,lR:6,kR:44,z:10,w:10}],[HT,{...G,sy:-40,py:-16,aL:92,eL:6,bL:2,tL:0,aR:-26,eR:110,sl:17,pl:8,lR:46,kR:48,lL:-36,kL:12,nL:26,z:74,hy:36,w:-12}],[.56,{...G,sy:-46,py:-18,aL:88,eL:10,bL:0,tL:0,aR:-30,eR:110,sl:18,pl:9,lR:48,kR:52,lL:-38,kL:14,nL:28,z:82,hy:40,w:-8}],[1,G]],
  atk3:G=>[[0,{...G,sy:-20,lL:12,kL:34,lR:14,kR:62,nR:20,aR:30,aL:40,sl:4,z:12}],[.24,{...G,sy:-26,py:-10,sl:-6,pl:-6,lR:88,kR:112,nR:24,oR:4,lL:4,kL:24,aR:-30,eR:60,aL:52,eL:60,bL:26,bR:30,w:14}],[HT,{...G,sy:22,py:26,sl:-22,pl:-20,lR:104,kR:4,nR:-14,oR:2,lL:-14,kL:8,nL:8,aR:-52,eR:24,bR:34,aL:-22,eL:50,bL:44,hl:20,z:36,w:-14,air:6}],[.58,{...G,sy:24,py:28,sl:-20,pl:-19,lR:98,kR:10,nR:-10,lL:-14,kL:10,nL:8,aR:-48,eR:28,bR:34,aL:-18,eL:54,bL:42,hl:18,z:38}],[.78,{...G,lR:62,kR:84,nR:16,sl:4,lL:6,kL:22,z:24}],[1,G]],
  atk4:G=>[[0,{...G,sl:24,pl:14,lR:52,kR:92,lL:48,kL:90,aR:-40,aL:-40,eR:40,eL:40,hl:-20}],[.12,{...G,sl:28,pl:16,lR:62,kR:108,lL:58,kL:106,aR:-58,aL:-58,eR:30,eL:30,hl:-24,wl:10}],[.34,{...G,air:520,sl:-22,pl:-8,lR:30,kR:96,nR:40,lL:62,kL:104,nL:30,aR:172,aL:166,eR:48,eL:52,bR:10,bL:10,hl:10,w:18,wl:-16}],[.44,{...G,air:470,sl:-26,pl:-6,lR:34,kR:100,nR:40,lL:66,kL:100,nL:30,aR:182,aL:178,eR:40,eL:44,hl:16,w:18,wl:-18}],[.53,{...G,air:0,sl:44,pl:26,lL:86,kL:92,lR:-16,kR:72,nR:44,aR:58,aL:62,eR:8,eL:8,bR:-4,bL:-4,hl:-34,z:70,w:-20,wl:26}],[.7,{...G,air:0,sl:40,pl:24,lL:84,kL:94,lR:-16,kR:74,nR:44,aR:50,aL:54,eR:12,eL:12,bR:-2,bL:-2,hl:-30,z:70}],[1,G]]},
 fork:{
  atk1:G=>[[0,{...G,sy:-30,aR:-24,eR:70,bR:40,sl:0,z:-14,my:-16}],[.26,{...G,sy:-54,py:-14,aR:-40,eR:84,bR:58,sl:-4,aL:40,eL:50,lL:20,kL:36,z:-20,my:-34}],[HT,{...G,sy:44,py:14,aR:92,eR:22,bR:2,aL:-26,eL:60,sl:18,pl:6,lL:34,kL:38,lR:-26,kR:10,nR:18,z:28,my:30}],[.58,{...G,sy:58,py:18,aR:84,eR:38,bR:-14,aL:-30,eL:60,sl:19,pl:6,lL:36,kL:42,lR:-28,kR:12,nR:20,z:32,my:46}],[1,G]],
  atk2:G=>[[0,{...G,sy:40,aL:-22,eL:70,bL:40,z:10,my:30}],[.26,{...G,sy:56,py:16,aL:-40,eL:84,bL:58,sl:0,aR:36,eR:50,lR:18,kR:38,my:40}],[HT,{...G,sy:-44,py:-14,aL:94,eL:22,bL:2,aR:-26,eR:60,sl:18,pl:6,lR:34,kR:38,lL:-26,kL:10,nL:18,z:36,my:-30}],[.58,{...G,sy:-58,py:-18,aL:86,eL:38,bL:-14,aR:-30,eR:60,sl:19,pl:6,lR:36,kR:42,lL:-28,kL:12,nL:20,z:40,my:-44}],[1,G]],
  atk3:G=>[[0,{...G,sl:-4,my:-50,mz:6,aR:20,aL:20}],[.3,{...G,sl:-16,pl:-6,my:-88,mz:34,aR:40,aL:40,bR:30,bL:30,eR:60,eL:60,lL:22,kL:36,lR:-8,kR:22,z:-22,hl:12}],[.48,{...G,sl:36,pl:14,my:-92,mz:-46,aR:-30,aL:-30,bR:30,bL:30,lL:44,kL:56,lR:-26,kR:20,nR:22,z:40,hl:-26}],[.66,{...G,sl:34,pl:13,my:-92,mz:-42,aR:-28,aL:-28,bR:30,bL:30,lL:44,kL:58,lR:-26,kR:22,nR:22,z:40,hl:-24}],[1,G]]},
 spike:{
  atk1:G=>[[0,{...G,sy:-30,aR:70,eR:60,bR:40}],[.26,{...G,sy:-52,py:-14,aR:128,eR:62,bR:46,aL:-20,sl:-6,z:-16,lL:18,kL:34}],[HT,{...G,sy:46,py:16,aR:56,eR:8,bR:-16,aL:-40,eL:40,sl:26,pl:8,lL:40,kL:46,lR:-32,kR:12,nR:24,z:30,cp:40}],[.6,{...G,sy:58,py:18,aR:26,eR:14,bR:-26,aL:-44,eL:40,sl:28,pl:8,lL:42,kL:50,lR:-34,kR:14,nR:26,z:34,cp:30}],[1,G]],
  atk2:G=>[[0,{...G,sy:36,aL:-34,eL:88,bL:18}],[.26,{...G,sy:54,py:16,aL:-54,eL:104,bL:20,aR:40,sl:-2,z:-14,lR:16,kR:36}],[HT,{...G,sy:-46,py:-16,aL:90,eL:2,bL:0,aR:-34,eR:50,sl:20,pl:8,lR:42,kR:46,lL:-34,kL:12,nL:26,z:36,cp:40}],[.62,{...G,sy:-50,py:-18,aL:88,eL:3,bL:0,aR:-36,eR:50,sl:21,pl:8,lR:44,kR:50,lL:-36,kL:14,nL:28,z:42,cp:30}],[1,G]],
  atk3:G=>[[0,{...G,sl:20,lR:46,kR:84,lL:42,kL:82,aR:-30,aL:-30}],[.12,{...G,sl:24,lR:56,kR:100,lL:52,kL:98,aR:-46,aL:-46}],[.34,{...G,air:190,sl:-20,lR:20,kR:80,nR:36,lL:54,kL:90,nL:30,aR:160,aL:168,eR:40,eL:20,bR:24,bL:20,cp:-20}],[.49,{...G,air:0,sl:42,pl:22,lL:78,kL:88,lR:-14,kR:66,nR:40,aR:50,aL:56,eR:10,eL:4,hl:-30,z:28,cp:70}],[.68,{...G,air:0,sl:38,pl:20,lL:76,kL:90,lR:-14,kR:68,nR:40,aR:44,aL:50,eR:14,eL:6,hl:-28,z:28,cp:30}],[1,G]]},
 dual:{
  atk1:G=>[[0,{...G,sy:-26,aR:104,eR:70,bR:30,g:30,aL:30}],[.26,{...G,sy:-50,py:-14,aR:158,eR:74,bR:34,g:34,aL:54,eL:40,sl:-10,pl:-4,lL:22,kL:36,z:-26}],[HT,{...G,sy:42,py:16,aR:66,eR:6,bR:-14,g:14,aL:-30,eL:46,sl:28,pl:10,lL:44,kL:50,lR:-32,kR:12,nR:24,z:50}],[.6,{...G,sy:58,py:20,aR:24,eR:12,bR:-34,g:4,aL:-38,eL:46,sl:31,pl:11,lL:46,kL:54,lR:-34,kR:14,nR:26,z:58}],[1,G]],
  atk2:G=>[[0,{...G,sy:56,aR:34,eR:20,bR:-30,sl:20,z:30}],[.26,{...G,sy:66,py:18,aR:60,eR:46,bR:-52,g:18,aL:-20,sl:10,lR:12,kR:36,z:10}],[HT+.02,{...G,sy:-30,py:-12,aR:88,eR:4,bR:40,g:6,aL:-34,eL:40,sl:16,pl:7,lR:40,kR:44,lL:-32,kL:12,nL:24,z:52}],[.62,{...G,sy:-56,py:-18,aR:96,eR:6,bR:76,g:0,aL:-38,eL:40,sl:14,pl:6,lR:42,kR:48,lL:-34,kL:14,nL:26,z:58}],[1,G]],
  atk3:G=>[[0,{...G,sl:20,lR:42,kR:80,lL:38,kL:78,aR:-30,aL:-20}],[.14,{...G,sl:24,lR:52,kR:96,lL:48,kL:94,aR:-44,aL:-40,g:10}],[.36,{...G,air:330,sl:-24,lR:16,kR:74,nR:36,lL:50,kL:86,nL:30,aR:176,aL:172,eR:40,eL:48,bR:-6,bL:-10,g:36}],[.5,{...G,air:0,sl:42,pl:22,lL:78,kL:86,lR:-14,kR:62,nR:38,aR:58,aL:56,eR:4,eL:20,bR:-8,bL:-14,g:18,hl:-30,z:60}],[.7,{...G,air:0,sl:39,pl:20,lL:76,kL:88,lR:-14,kR:64,nR:38,aR:50,aL:50,eR:6,eL:20,bR:-8,bL:-14,g:14,hl:-28,z:60}],[1,G]]}};
const JUMP=(G,h)=>[[0,{...G,sl:22,lR:50,kR:92,lL:46,kL:90,aR:-40,aL:-40}],[.12,{...G,sl:28,lR:60,kR:108,lL:56,kL:106,aR:-56,aL:-56}],[.36,{...G,air:h,sl:-24,lR:24,kR:84,nR:38,lL:56,kL:96,nL:30,aR:168,aL:168,eR:30,eL:30,my:-88,mz:40}],[.5,{...G,air:0,sl:46,pl:24,lL:84,kL:94,lR:-14,kR:70,nR:40,aR:46,aL:46,eR:6,eL:6,my:-92,mz:-48,hl:-34,z:30}],[.76,{...G,air:0,sl:42,pl:22,lL:82,kL:96,lR:-14,kR:72,nR:40,aR:40,aL:40,eR:10,eL:10,my:-92,mz:-44,hl:-30,z:30}],[1,G]];
export function pose3(k,st,p,t,u,v,combo){const G=guard(k,t),A=ATK[k];if(A[st])return seq(p,A[st](G));
  switch(st){
    case'run':return runPose(k,u,v);
    case'dash':return{...G,sl:34,pl:26,hl:-46,lL:78,kL:92,nL:6,oL:4,lR:-40,kR:34,nR:52,oR:4,aR:-66,aL:-58,eR:16,eL:18,bR:16,bL:16,tR:0,tL:0,py:-6,sy:8,w:-26,wl:14,air:24,cp:70,my:0,g:10};
    case'brake':{const e=1-ez(p);return{...G,lL:mix(G.lL,48,e),kL:mix(G.kL,26,e),nL:-16*e,lR:mix(G.lR,-6,e),kR:mix(G.kR,62,e),nR:14*e,sl:mix(G.sl,-15,e),pl:mix(G.pl,-13,e),hl:14*e,aR:mix(G.aR,40,e),aL:mix(G.aL,-28,e),eR:mix(G.eR,58,e),bR:mix(G.bR,34,e),bL:mix(G.bL,40,e),w:22*e,wl:16*e,cp:mix(G.cp,-14,e),my:14*e}}
    case'beam':return seq(p,[[0,{...G,sl:14,aR:30,aL:30,kR:30,kL:34}],[.15,{...G,py:0,sy:0,hy:0,sl:-13,pl:-4,aR:-46,aL:-46,bR:36,bL:36,eR:34,eL:34,tR:0,tL:0,lL:22,kL:42,lR:-22,kR:26,nR:14,oR:18,oL:18,z:-22,w:26,wl:-10}],[.9,{...G,py:0,sy:0,hy:0,sl:-9,pl:-3,aR:-42,aL:-42,bR:34,bL:34,eR:36,eL:36,tR:0,tL:0,lL:22,kL:44,lR:-22,kR:28,nR:14,oR:18,oL:18,z:-30,w:22,wl:-8}],[1,G]]);
    case'spin':{const e=S(Math.min(1,p*1.15)*PI);return{...G,py:0,sy:0,hy:0,sl:3,lR:74*e,kR:8,nR:-6,oR:16,lL:-4,kL:12,nL:20*e,aR:8,aL:8,bR:92*e,bL:92*e,eR:6,eL:6,air:50*e,w:-18}}
    case'quake':return seq(p,JUMP(G,k==='fork'?190:300));
    case'charge':{const q=runPose(k,u*1.0,1);return{...q,sl:34,pl:12,hl:-34,aR:74,aL:70,eR:62,eL:66,bR:6,bL:6,tR:30,tL:30,sy:q.sy*.35,my:-90,mz:-14}}
    case'drill':{const q=runPose(k,u,1);return{...q,sl:30,pl:14,hl:-34,aL:92,eL:0,bL:-2,tL:0,aR:-50,eR:40,bR:24,sy:-30,cp:70}}
    case'nova':{const e=ez(p*5)*(1-ez((p-.9)*10)),b=p>.7?1:0;return{...G,py:0,sy:0,hy:0,air:90*e,sl:b?14:-12,aR:b?70:62,aL:b?70:62,bR:b?86:58,bL:b?86:58,eR:b?4:58,eL:b?4:58,lR:8,lL:-4,kR:30,kL:44,nR:36,nL:40,hl:b?-6:14,cp:20+18*S(t*14)}}
    case'wave':return seq(p,[[0,{...G,sy:46,aR:50,eR:50,bR:-50,sl:12}],[.27,{...G,sy:66,py:18,aR:66,eR:60,bR:-56,g:20,sl:10,lR:10,kR:36}],[.42,{...G,sy:-34,py:-12,aR:90,eR:2,bR:42,g:4,aL:-36,eL:40,sl:15,lR:42,kR:46,lL:-32,kL:12,nL:24,z:50}],[.62,{...G,sy:-60,py:-18,aR:96,eR:4,bR:80,g:0,aL:-38,eL:40,sl:13,lR:44,kR:50,lL:-34,kL:14,nL:26,z:56}],[1,G]]);
    case'water':return seq(p,JUMP(G,240));
    case'hold':return{...G,py:0,sy:0,hy:0,aR:176,eR:4,bR:6,g:4,aL:-10,eL:88,bL:40,sl:-9,lL:10,lR:-10,oR:14,oL:14,w:16};
    case'hit':{const e=1-ez(p);return{...G,sl:mix(G.sl,-24,e),pl:mix(G.pl,-12,e),hl:-18*e,aR:mix(G.aR,40,e),aL:mix(G.aL,30,e),bR:mix(G.bR,52,e),bL:mix(G.bL,52,e),lL:mix(G.lL,34,e),kL:mix(G.kL,30,e),lR:mix(G.lR,-14,e),kR:mix(G.kR,40,e),z:-50*e,w:18*e,cp:-10*e}}
    case'down':return seq(Math.min(1,p*1.5),[[0,{...G,sl:-22,aR:40,aL:40,bR:50,bL:50}],[.32,{...G,sl:20,pl:4,hl:24,lR:18,kR:96,nR:40,lL:22,kL:98,nL:40,aR:-6,aL:0,eR:20,eL:20}],[.52,{...G,sl:26,pl:6,hl:32,lR:4,kR:94,nR:80,lL:4,kL:94,nL:80,aR:14,aL:14,eR:14,eL:14}],[1,{...G,sl:10,pl:78,hl:14,lR:2,kR:8,nR:70,lL:4,kL:10,nL:70,aR:62,aL:130,eR:30,eL:30,bR:44,bL:30,oR:8,oL:12}]]);
    case'win':{const e=ez(Math.min(1,p*(p<.02?0:3))+(p<.02?ez(p*60):0)),b=S(t*3);return{...G,py:0,sy:0,hy:0,aR:mix(G.aR,170,e),eR:mix(G.eR,14+6*b,e),bR:16,tR:0,g:8,aL:mix(G.aL,-14,e),eL:mix(G.eL,96,e),bL:mix(G.bL,44,e),sl:-5*e,hl:-4,lL:8,lR:-8,kL:10,kR:10,oR:12,oL:12,w:14+3*b}}
  }
  return G}
const LOW=['lR','lL','kR','kL','nR','nL','oR','oL','uR','uL','pl','pr','air'];
// ---- live controller: one per robot on screen
const YAW6=[0,52,128,180,-128,-52];
// which of the six pictures-in-the-round fits a direction; sideways counts as front, and the current one is kept near a border
const BD=[[-32,32],[28,104],[96,156],[150,210]];
const sector=(d,cur)=>{const a=Math.abs(d),s=d<0?-1:1;if(cur!==null){const c=cur>3?cur-6:cur,A=Math.abs(c),b=BD[A];if((c===0||A===3||Math.sign(c)===s)&&a>=b[0]-5&&a<=b[1]+5)return cur}const q=a<30?0:a<100?1:a<153?2:3;return((q*s%6)+6)%6};
export class Ctl{constructor(k){this.k=k;this.cur=null;this.key='';this.b=1;this.u=0;this.yaw=.9;this.sec=1;this.t=0;this.pst='idle';this.brk=9;this.mv=0;this.tw=0;this.sp={w:[0,0],my:[0,0],cp:[0,0]};this.back=0}
  // screen direction -> one of six facings, with a little stickiness at the borders
  face(a){this.sec=sector(wrap(Math.atan2(C(a),S(a)))*180/PI,this.sec);return YAW6[this.sec]*PI/180}
  // m: {st,p,combo,moving speed 0..1.5, move angle, aim angle, attacking while moving}
  step(dt,o){this.t+=dt;const k=this.k,run=o.v>.12,atk=o.st.startsWith('atk')||o.st==='beam'||o.st==='wave';let st=o.st,p=o.p;
    if(st==='idle'&&this.pst==='run'&&this.fast>.55)this.brk=0;if(st!=='idle')this.brk=9;this.fast=run&&st==='run'?o.v:(st==='idle'?this.fast:0);if(st==='idle'&&this.brk<.34){st='brake';p=this.brk/.34;this.brk+=dt}
    // body turns towards travel; the chest aims at the target
    let want,tw=0;const mvA=atk&&run;if(o.st==='win'||o.st==='hold'){want=0;this.sec=0;this.back=0}else if(mvA){const f=this.face(o.move);let d=wrap(this.face2(o.aim)-f);const bk=Math.abs(d)>(this.back?1.5:1.95);this.back=bk?1:0;want=bk?wrap(f+PI):f;tw=cl(wrap(this.face2(o.aim)-want),-1.15,1.15)}else{this.back=0;want=o.st==='down'?this.yaw:this.face(run&&!atk&&o.st==='run'?o.move:o.aim)}
    const y0=this.yaw;let d=wrap(want-this.yaw);const rate=(o.st==='dash'?26:atk?20:13);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-15*dt,15*dt));const vy=dt>0?wrap(this.yaw-y0)/dt:0;this.tw+=(tw-this.tw)*(1-Math.exp(-16*dt));
    const H=M3[k]?M3[k].H:1000;this.u+=dt*(o.st==='charge'||o.st==='drill'?2.3:o.pxs/(ST[k].stride*o.h||200))*(this.back?-1:1);
    let q=pose3(k,st,p,this.t,this.u,Math.min(1,o.v));this.mv+=((mvA?1:0)-this.mv)*(1-Math.exp(-14*dt));
    if(this.mv>.01){const r=runPose(k,this.u,Math.min(1,o.v*.8));const w=this.mv;for(const n of LOW)q[n]=mix(q[n]||0,r[n]||0,w);q.py=mix(q.py||0,r.py,w);q.z=(q.z||0)*(1-w);q.sy=(q.sy||0)+this.tw*57.3*w;q.hy=(q.hy||0)*(1-.5*w)}
    // glide from whatever was on screen into the new motion
    const key=st+(o.combo||0);if(key!==this.key){this.from=this.cur;this.b=this.from?0:1;this.dur=st==='run'?.16:st==='brake'?.09:st==='idle'?.2:st==='hit'||st==='dash'?.07:o.st.startsWith('atk')?.13:.12;this.key=key}
    if(this.b<1){this.b=Math.min(1,this.b+dt/this.dur);const e=ez(this.b),f=this.from,z={};for(const n in f)z[n]=mix(f[n],q[n]||0,e);for(const n in q)if(!(n in f))z[n]=q[n]*e;q=z}
    this.cur=q;this.pst=o.st;
    // loose parts trail behind the body
    const out={...q};const spg=(n,f,s,c)=>{const v=this.sp[n];const h=Math.min(dt,.033);v[1]+=(f-v[0]*s-v[1]*c)*h;v[0]+=v[1]*h;return v[0]};const lift=(q.air||0)-(this.air||0);this.air=q.air||0;
    out.wl=(q.wl||0)+cl(spg('w',-lift/(dt||.016)*.09*(1000/H)-vy*10,170,15),-24,24);out.w=(q.w||0)+cl(this.sp.w[0]*.4,-10,10);out.my=(q.my||0)+cl(spg('my',-vy*420,120,12),-40,40);out.cp=(q.cp||0)+cl(spg('cp',-lift/(dt||.016)*.4,90,9),-30,40);out.cz=cl(-vy*3,-24,24);
    if(this.k==='spike')out.cp=cl(out.cp,-8,Math.max(0,58-(out.sl||0)-(out.pl||0)));
    // keep the chest from turning past the edge of the picture side we are looking at
    {const Y=this.yaw*57.2958,E=((Y+(out.py||0)+(out.sy||0)+540)%360)-180,a=Math.abs(Y);let lim;if(a<90){lim=Math.max(74,a+6);if(Math.abs(E)>lim)out.sy-=(Math.abs(E)-lim)*Math.sign(E)}else{lim=Math.min(106,a-6);if(Math.abs(E)<lim)out.sy+=(lim-Math.abs(E))*(E<0?-1:1)}}
    this.out=out;this.dy=o.st==='spin'?ez(Math.min(1,p*1.05))*TAU*4:0;return this}
  face2(a){return YAW6[sector(wrap(Math.atan2(C(a),S(a)))*180/PI,null)]*PI/180}
  snap(){return{k:this.k,p:this.out,y:this.yaw+this.dy}}
  add(s,q,o){return this.out?add3(this.k,this.out,this.yaw+this.dy,s,q,o):null}}
// ---- enemies: the picture faces 52 degrees left; its mirror faces right, its back covers the two rear directions
export class Turn{constructor(a){this.sec=0;this.yaw=null;this.want(a);this.yaw=this.t}
  want(a){this.sec=sector(wrap(Math.atan2(C(a),S(a)))*180/PI,this.yaw===null?null:this.sec);this.t=YAW6[this.sec]*PI/180}
  step(dt,rate=9){const d=wrap(this.t-this.yaw);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-9*dt,9*dt));const y=this.yaw*180/PI,a=Math.abs(y);if(a<90){this.mir=y>0;this.rot=(y-(y>0?52:-52))*.55*PI/180}else{this.mir=y<0;this.rot=(180+(y<0?y+128:y-128)*.55)*PI/180}}}
// the general uses the same skeleton as the playable robots
export function bossPose(st,p,t,u,mv){const G=guard('spike',t),A=ATK.spike,e=ez(Math.min(1,p));const B=o=>{const q={};for(const k in{...G,...o})q[k]=mix(G[k]||0,o[k]??G[k]??0,e);return q};
  switch(st){case'move':return mv?runPose('spike',u,.7):G;case'tdrill':return B(A.atk2(G)[1][1]);case'drill':return pose3('spike','drill',p,t,u,1);case'tclaw':return B(A.atk1(G)[1][1]);case'claw':return seq(p,[[0,A.atk1(G)[1][1]],[.25,A.atk1(G)[2][1]],[.5,A.atk1(G)[3][1]],[1,G]]);
    case'tslam':case'cast':return B({...G,sl:-14,pl:-4,aR:158,aL:158,bR:30,bL:30,eR:30,eL:20,hl:14,lR:-10,lL:10,oR:16,oL:16});case'slam':return{...seq(.12+p*.4,JUMP(G,0)),air:300/.3*S(Math.min(1,p)*PI)*.9};
    case'stun':return{...G,sl:30,pl:6,hl:26,lL:62,kL:92,lR:-8,kR:86,nR:60,aR:10,aL:14,bR:20,bL:20};case'dead':return pose3('spike','down',Math.min(1,p),t,u,1)}
  return G}
