// Motion for the 3D robots. All numbers are degrees.
// l=thigh swing fwd, k=knee bend, n=toe down, o=leg out, u=foot turn | a=arm swing fwd, b=arm out, e=elbow bend, t=arm twist, c=wrist, x=arm stretch
// pl/py/pr=pelvis lean/turn/roll, sl/sy/sr=spine lean/turn/roll, hl/hy=head, w/wl/wr=wings, m*=boom, cp=cape, g=sword, sq=squash, yw=whole body spin, fl=somersault, air/z/x=place
// Every blow is: coil - hold - snap (2 or 3 pictures) - hang - recover. The hold and the snap are what make it hit hard.
import {M3,add3,points3} from './p3d.js';
import {TIP} from './wear.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2,mix=(a,b,t)=>a+(b-a)*t,cl=(v,a,b)=>v<a?a:v>b?b:v,ez=t=>t<=0?0:t>=1?1:t*t*(3-2*t);
const wrap=a=>Math.atan2(S(a),C(a)),w180=d=>((d+540)%360+360)%360-180;
const kf=(p,k)=>{const n=k.length-1;if(p<=k[0][0])return k[0][1];if(p>=k[n][0])return k[n][1];let i=0;while(p>k[i+1][0])i++;const sl=j=>(k[j+1][1]-k[j][1])/(k[j+1][0]-k[j][0]),tn=j=>{if(j===0||j===n)return 0;const a=sl(j-1),b=sl(j);return a*b<=0?0:2*a*b/(a+b)};const w=k[i+1][0]-k[i][0],t=(p-k[i][0])/w,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*k[i][1]+(t3-2*t2+t)*w*tn(i)+(-2*t3+3*t2)*k[i+1][1]+(t3-t2)*w*tn(i+1)};
const seq=(p,ks)=>{const o={};for(const q of ks)for(const k in q[1])o[k]=0;for(const k in o)o[k]=kf(p,ks.map(q=>[q[0],q[1][k]??0]));return o};
const lerpP=(a,b,t)=>{const o={};for(const k in a)o[k]=mix(a[k]||0,b[k]||0,t);for(const k in b)if(!(k in a))o[k]=b[k]*t;return o};
// G guard, h moment of impact, w coil, s strike, f follow-through
const snap=(G,h,w,s,f,end=1)=>{const W={...G,...w},S1={...G,...s},F={...G,...s,...f};return[[0,lerpP(G,W,.5)],[h*.42,W],[h*.80,lerpP(G,W,1.07)],[h,S1],[h+.10,F],[h+(1-h)*.52,lerpP(G,F,.94)],[end,G]]};
const leap=(G,h,up,crouch,top,s,o={})=>{const F=o.fl||0;return[[0,lerpP(G,{...G,...crouch},.6)],[h*.22,{...G,...crouch}],[h*.62,{...G,...top,air:up,fl:F*.55}],[h*.86,{...G,...top,air:up*.94,fl:F}],[h,{...G,...s,air:0,fl:F}],[h+.06,{...G,...s,...(o.f||{}),air:0,fl:F}],[h+(1-h)*.55,{...G,...s,...(o.f||{}),sq:0,air:0,fl:F}],[1,{...G,fl:F}]]};
const cyc=(u,ks)=>{u=((u%1)+1)%1;const n=ks.length;let i=0;while(i<n-1&&u>=ks[i+1][0])i++;const g=j=>{const m=((j%n)+n)%n;return[ks[m][0]+Math.floor(j/n),ks[m][1]]};const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],t=(u-b[0])/h,m1=(c[1]-a[1])/(c[0]-a[0])*h,m2=(d[1]-b[1])/(d[0]-b[0])*h,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*b[1]+(t3-2*t2+t)*m1+(-2*t3+3*t2)*c[1]+(t3-t2)*m2};
const TH=[[0,40],[.13,24],[.29,-8],[.43,-38],[.55,-30],[.7,30],[.85,62]],KN=[[0,12],[.12,36],[.28,22],[.42,12],[.55,82],[.68,116],[.85,60]],TO=[[0,-18],[.1,0],[.28,0],[.42,44],[.56,66],[.73,24],[.89,-16]];
const ST={police:{amp:1.06,lean:26,arm:62,bounce:34,elb:88,out:6,stride:1.38,guard:1},fork:{amp:.84,lean:16,arm:44,bounce:16,elb:54,out:9,stride:1.06,guard:.6},dozer:{amp:.78,lean:44,arm:58,bounce:20,elb:20,out:10,stride:1.12,guard:.2},spike:{amp:.96,lean:24,arm:46,bounce:22,elb:48,out:11,stride:1.2,guard:.5},dual:{amp:.86,lean:19,arm:42,bounce:20,elb:50,out:6,stride:1.1,guard:.4}};
export function runPose(k,u,v=1){const s=ST[k],A=s.amp*(.5+.5*v),q=TAU*(u+.06),c=C(q),o={};
  for(const[d,x]of[['R',u],['L',u+.5]]){o['l'+d]=cyc(x,TH)*A+s.lean*.22;o['k'+d]=cyc(x,KN)*A;o['n'+d]=cyc(x,TO)*A;o['o'+d]=s.out*.5;o['u'+d]=3}
  o.aR=-6-s.arm*c;o.aL=-6+s.arm*c;o.eR=s.elb-26*c;o.eL=s.elb+26*c;o.bR=12+6*c;o.bL=12-6*c;o.tR=16;o.tL=16;
  o.py=12*c*A;o.sy=-32*c*A;o.hy=20*c*A;o.pl=s.lean*.42;o.sl=s.lean*.78+3*C(q*2);o.hl=-s.lean*.7;o.pr=-5*S(q)*A;o.sr=6*S(q)*A;o.air=s.bounce*Math.max(0,C(2*TAU*(u-.47)))*v;o.w=2+6*S(q*2);o.wl=-14*v;o.cp=34*v+6*S(q*2);o.sq=.035*C(2*TAU*(u-.47));
  if(k==='police'){o.aR=-58-9*c;o.eR=12;o.bR=30;o.g=-34;o.tR=0}
  if(k==='dual'){o.aR=-44-8*c;o.eR=14;o.bR=24;o.g=-20;o.tR=0}
  // the bulldozer gallops on its fists like a great ape
  if(k==='dozer'){o.aR=52-s.arm*c;o.aL=52+s.arm*c;o.eR=10+14*(c+1);o.eL=10+14*(1-c);o.bR=16;o.bL=16;o.tR=0;o.tL=0;o.hl=-40;o.pr=-7*S(q);o.sr=9*S(q)}
  return o}
const guard=(k,t)=>{const b=S(t*3),g=ST[k].guard;const o={lR:-20,lL:28,kR:24+3*b,kL:36+3*b,oR:12,oL:10,uR:20,uL:4,nR:4,nL:0,py:-18,pl:5,sl:9+2*b,sy:-10,hy:24,hl:-7-b,aR:mix(6,24,g)+3*b,aL:mix(12,56,g)-3*b,bR:18,bL:14,tR:mix(6,20,g),tL:mix(6,30,g),eR:mix(30,70,g)+4*b,eL:mix(34,88,g)-4*b,xR:0,xL:0,w:4*S(t*1.7),wl:0,cp:6+4*S(t*2),x:0,z:0,air:0,pr:0,sr:0,g:0,j:0,sq:.012*b,yw:0,fl:0,mx:0,my:2*b,mz:3*b};
  if(k==='police')Object.assign(o,{aR:34+3*b,eR:44,bR:22,tR:0,g:74+4*b,aL:44-3*b,eL:80});
  if(k==='dual')Object.assign(o,{aR:22+2*b,eR:36,g:52,tR:0,bR:20});
  if(k==='spike')Object.assign(o,{sl:16+2*b,bR:26,bL:24,aR:20,eR:46});
  if(k==='dozer')Object.assign(o,{sl:34+3*b,pl:12,hl:-38-2*b,aR:34+3*b,aL:44-3*b,eR:22+3*b,eL:20-3*b,bR:24,bL:22,tR:0,tL:0,lR:-14,lL:34,kR:30+3*b,kL:52+3*b,oR:16,oL:14});return o};
const LL={lL:66,kL:66,lR:-48,kR:8,nR:38},LR={lR:66,kR:66,lL:-48,kL:8,nL:38};// deep lunges
const CR={sl:32,pl:20,lR:66,kR:118,lL:62,kL:116,aR:-64,aL:-64,eR:30,eL:30,hl:-30,sq:-.10,wl:12};
const ATK={
 police:{
  // drawn over the shoulder, down across the body
  atk1:G=>snap(G,.40,{sy:-60,py:-22,aR:152,eR:92,bR:34,g:46,aL:66,eL:40,sl:-12,pl:-4,lL:36,kL:58,lR:4,kR:46,z:-46,sq:-.05,w:14,hy:40},{...LL,sy:46,py:18,aR:52,eR:2,bR:-26,g:6,xR:.26,aL:-46,eL:80,sl:34,pl:12,z:120,sq:.05,hy:-34,w:-20,wl:-10},{sy:60,aR:14,bR:-50,g:-6,z:132,sq:0}),
  // back-hand sweep
  atk2:G=>snap(G,.40,{sy:58,py:18,aR:52,eR:76,bR:-62,g:34,aL:-30,sl:18,pl:6,lR:20,kR:52,lL:24,kL:50,z:20,sq:-.05,hy:-30},{...LR,sy:-44,py:-18,aR:90,eR:0,bR:46,g:0,xR:.28,aL:-52,eL:54,sl:22,pl:9,z:128,sq:.04,hy:34,w:-20},{sy:-64,bR:96,z:138,sq:0}),
  // full turn with the blade held out
  atk3:G=>{const o={aR:86,eR:0,bR:74,g:0,xR:.22,aL:70,eL:14,bL:66,sl:12,py:0,sy:10,hy:0};return[[0,{...G,yw:-30,sl:14}],[.16,{...G,yw:-84,sl:20,pl:10,lR:30,kR:78,lL:40,kL:80,aR:40,bR:-60,eR:40,g:20,aL:30,bL:-20,sq:-.09}],[.28,{...G,yw:-92,sl:22,pl:10,lR:32,kR:82,lL:42,kL:84,aR:42,bR:-62,eR:42,g:20,aL:30,bL:-22,sq:-.10}],[.40,{...G,...o,yw:120,air:70,lL:10,kL:14,nL:30,lR:66,kR:84,z:60}],[.56,{...G,...o,yw:372,air:40,lL:4,kL:20,nL:20,lR:-30,kR:50,z:84}],[.68,{...G,...o,yw:384,bR:98,air:0,...LL,kL:78,sl:24,z:90}],[.82,{...G,yw:368,...LL,sl:20,aR:60,bR:70,z:60}],[1,{...G,yw:360}]]},
  // somersault, both hands, split the ground
  atk4:G=>leap(G,.53,720,CR,{sl:-26,lR:46,kR:112,lL:60,kL:120,aR:176,aL:168,eR:60,eL:64,bR:-4,bL:-10,g:52,w:20,wl:-20,sq:.06},{sl:52,pl:28,lL:92,kL:98,lR:-22,kR:76,nR:48,aR:54,aL:58,eR:0,eL:8,bR:-8,bL:-12,g:10,xR:.24,hl:-40,z:110,sq:-.13,w:-24,wl:30},{fl:360})},
 dozer:{
  atk1:G=>snap(G,.42,{sy:-46,py:-16,aR:178,eR:58,bR:26,sl:-20,pl:-8,aL:36,hl:4,lL:30,kL:44,lR:-4,kR:26,z:-26,sq:.07},{...LL,sy:34,py:14,aR:50,eR:0,bR:-6,xR:.30,sl:58,pl:22,aL:-30,eL:50,hl:-50,z:60,sq:-.12},{aR:40,sq:-.06}),
  atk2:G=>snap(G,.42,{sy:62,py:22,aL:14,eL:64,bL:96,sl:14,aR:44,eR:40,lR:14,kR:50,z:-10,sq:-.06},{...LR,sy:-56,py:-22,aL:92,eL:6,bL:-10,xL:.36,sl:32,pl:12,aR:-34,eR:60,z:64,sq:.05},{sy:-78,aL:84,bL:-52,sq:0}),
  atk3:G=>leap(G,.50,380,{...CR,aR:-20,aL:-20},{sl:-34,pl:-6,lR:34,kR:96,lL:44,kL:100,aR:184,aL:184,eR:50,eL:50,bR:8,bL:8,hl:22,sq:.09},{sl:64,pl:30,lL:88,kL:104,lR:20,kR:100,nR:46,aR:44,aL:44,eR:0,eL:0,bR:2,bL:2,xR:.34,xL:.34,hl:-60,z:40,sq:-.18})},
 fork:{
  atk1:G=>snap(G,.36,{sy:-62,py:-18,aR:-50,eR:98,bR:62,sl:-10,aL:52,eL:40,lL:28,kL:48,lR:2,kR:34,z:-34,my:-44,sq:-.05},{...LL,sy:48,py:16,aR:92,eR:4,bR:0,xR:.30,aL:-38,eL:70,sl:28,pl:10,z:54,my:44,sq:.04},{sy:66,aR:82,bR:-20,my:66,sq:0}),
  atk2:G=>snap(G,.36,{sy:62,py:18,aL:-46,eL:98,bL:64,sl:4,aR:40,eR:50,lR:24,kR:48,z:-8,my:54,sq:-.05},{...LR,sy:-50,py:-16,aL:94,eL:4,bL:0,xL:.30,aR:-38,eR:70,sl:28,pl:10,z:58,my:-44,sq:.04},{sy:-68,aL:84,bL:-20,my:-64,sq:0}),
  atk3:G=>snap(G,.48,{sl:-26,pl:-10,my:-90,mz:56,aR:60,aL:60,bR:44,bL:44,eR:60,eL:60,lL:34,kL:52,lR:-6,kR:30,z:-40,hl:18,sq:.07},{sl:50,pl:20,my:-94,mz:-62,aR:-46,aL:-46,bR:40,bL:40,lL:70,kL:84,lR:-40,kR:26,nR:34,z:62,hl:-38,sq:-.13},{mz:-54,sq:-.05})},
 spike:{
  atk1:G=>snap(G,.42,{sy:-64,py:-18,aR:150,eR:70,bR:56,aL:-36,sl:-16,z:-30,lL:30,kL:52,lR:0,kR:34,sq:.05,cp:-8},{...LL,sy:54,py:18,aR:54,eR:0,bR:-24,xR:.30,aL:-56,eL:40,sl:38,pl:12,z:62,cp:60,sq:.04},{sy:72,aR:18,bR:-44,cp:40,sq:0}),
  atk2:G=>snap(G,.42,{sy:64,py:20,aL:-66,eL:116,bL:24,aR:56,sl:-6,z:-36,lR:28,kR:54,sq:-.06},{...LR,sy:-54,py:-18,aL:92,eL:0,bL:-2,xL:.34,aR:-46,eR:60,sl:28,pl:10,z:80,cp:60,sq:.05},{z:90,cp:40,sq:0}),
  atk3:G=>leap(G,.49,300,{...CR,cp:-6},{sl:-26,lR:26,kR:92,nR:36,lL:60,kL:106,aR:172,aL:176,eR:40,eL:16,bR:26,bL:20,cp:-8,sq:.07},{sl:52,pl:26,lL:88,kL:96,lR:-18,kR:72,nR:44,aR:52,aL:56,eR:6,eL:0,xL:.26,hl:-40,z:56,cp:70,sq:-.14},{fl:360})},
 dual:{
  atk1:G=>snap(G,.42,{sy:-60,py:-18,aR:166,eR:80,bR:36,g:44,aL:62,eL:36,sl:-16,pl:-6,lL:32,kL:52,lR:0,kR:36,z:-46,sq:.05},{...LL,sy:48,py:18,aR:58,eR:0,bR:-22,g:6,xR:.24,aL:-44,eL:60,sl:36,pl:12,z:96,sq:.03},{sy:66,aR:16,bR:-46,g:-6,sq:0}),
  atk2:G=>snap(G,.44,{sy:66,py:20,aR:56,eR:62,bR:-60,g:26,aL:-30,sl:16,lR:20,kR:50,z:10,sq:-.05},{...LR,sy:-46,py:-16,aR:90,eR:0,bR:46,g:0,xR:.24,aL:-48,eL:44,sl:22,pl:8,z:98,sq:.03},{sy:-68,bR:92,sq:0}),
  atk3:G=>leap(G,.50,460,CR,{sl:-32,lR:22,kR:86,nR:40,lL:58,kL:100,aR:184,aL:178,eR:48,eL:54,bR:-6,bL:-12,g:46,hl:16,sq:.07},{sl:54,pl:28,lL:88,kL:94,lR:-18,kR:68,nR:44,aR:56,aL:56,eR:0,eL:14,bR:-8,bL:-14,g:8,xR:.22,hl:-40,z:90,sq:-.13},{fl:360})}};
const JUMP=(G,h,o)=>leap(G,.5,h,CR,{sl:-28,lR:28,kR:92,nR:38,lL:60,kL:104,nL:30,aR:176,aL:176,eR:30,eL:30,my:-90,mz:56,sq:.08},{sl:54,pl:28,lL:88,kL:100,lR:-18,kR:76,nR:44,aR:46,aL:46,eR:0,eL:0,xR:.2,xL:.2,my:-94,mz:-62,hl:-42,z:40,sq:-.16},o);
export function pose3(k,st,p,t,u,v,combo){const G=guard(k,t),A=ATK[k];if(A[st])return seq(p,A[st](G));
  switch(st){
    case'run':return runPose(k,u,v);
    case'dash':if(k==='police')return{...G,sl:44,pl:32,hl:-58,lL:86,kL:104,oL:4,lR:-56,kR:20,nR:62,oR:4,aR:96,eR:0,bR:4,g:0,xR:.2,tR:0,aL:-74,eL:14,bL:18,tL:0,py:14,sy:22,hy:-20,w:-34,wl:18,air:46,cp:80,sq:.06};
      return{...G,sl:k==='dozer'?56:42,pl:30,hl:-56,lL:82,kL:98,nL:6,oL:4,lR:-50,kR:28,nR:58,oR:4,aR:k==='dozer'?96:-74,aL:k==='dozer'?96:-66,xR:k==='dozer'?.2:0,xL:k==='dozer'?.2:0,eR:14,eL:14,bR:16,bL:16,tR:0,tL:0,py:-6,sy:8,w:-30,wl:16,air:40,cp:78,my:0,g:-20,sq:.05};
    case'brake':{const e=1-ez(p);return lerpP(G,{...G,lL:62,kL:22,nL:-22,lR:-4,kR:82,nR:24,sl:-26,pl:-16,hl:20,aR:58,aL:-40,eR:50,bR:48,bL:56,w:28,wl:22,cp:-16,my:20,sq:-.05,z:20},e)}
    case'beam':return seq(p,[[0,{...G,sl:22,aR:30,aL:30,kR:50,kL:54}],[.15,{...G,py:0,sy:0,hy:0,sl:-22,pl:-6,aR:-62,aL:-62,bR:48,bL:48,eR:24,eL:24,tR:0,tL:0,lL:36,kL:60,lR:-36,kR:30,nR:22,oR:22,oL:22,z:-40,w:34,wl:-14,g:-20}],[.9,{...G,py:0,sy:0,hy:0,sl:-14,pl:-4,aR:-56,aL:-56,bR:44,bL:44,eR:28,eL:28,tR:0,tL:0,lL:36,kL:64,lR:-36,kR:34,nR:22,oR:22,oL:22,z:-64,w:28,wl:-10,g:-20}],[1,G]]);
    case'spin':{const e=S(Math.min(1,p*1.12)*PI)**.6;return{...G,py:0,sy:0,hy:0,sl:4,lR:mix(0,40,e),kR:mix(20,80,e),oR:20,lL:-4,kL:12,nL:26*e,aR:mix(G.aR,88,e),aL:mix(G.aL,88,e),bR:84*e,bL:84*e,eR:2,eL:2,g:mix(G.g,0,e),xR:.2*e,air:96*e,w:-24,yw:ez(Math.min(1,p*1.05))*1800}}
    case'quake':return seq(p,JUMP(G,k==='fork'?300:420,{fl:360}));
    case'charge':{const q=runPose(k,u,1);return{...q,sl:46,pl:16,hl:-46,aR:84,aL:78,eR:70,eL:74,bR:6,bL:6,tR:30,tL:30,sy:q.sy*.35,my:-90,mz:-18}}
    case'drill':{const q=runPose(k,u,1);return{...q,sl:42,pl:18,hl:-46,aL:94,eL:0,bL:-2,tL:0,xL:.25,aR:-60,eR:30,bR:30,sy:-34,cp:70}}
    // six pile-driver blows, left and right in turn
    case'rage':{const n=p*6,i=Math.min(5,Math.floor(n)),f=n-i,R=i%2===0,up=kf(f,[[0,.35],[.34,1],[.5,1],[.66,-.12],[1,.35]]),d=R?1:-1,a=x=>mix(46,186,x),o={...G,sl:mix(60,8,Math.max(0,up)),pl:18,hl:-46,py:0,lL:52,kL:84,lR:44,kR:88,nR:16,oR:26,oL:26,sq:up<0?-.16:.05*up,sy:mix(34,-40,Math.max(0,up))*d,air:up>.6?40:0};o['a'+(R?'R':'L')]=a(up);o['e'+(R?'R':'L')]=up>0?46*up:0;o['x'+(R?'R':'L')]=up<0?.34:0;o['b'+(R?'R':'L')]=6;o['a'+(R?'L':'R')]=40;o['e'+(R?'L':'R')]=24;return o}
    // stand tall, beat the chest, roar
    case'roar':{const e=ez(p*7)*(1-ez((p-.88)*8)),r=ez((p-.60)*14),n=S(p*TAU*7.5);return lerpP(G,{...G,sl:-20-10*r,pl:-6,hl:-30-14*r,hy:0,sy:9*n*(1-r),py:0,lR:-8,lL:8,kR:12,kL:12,oR:20,oL:20,aR:mix(62+26*n,44,r),aL:mix(62-26*n,44,r),bR:mix(10,96,r),bL:mix(10,96,r),eR:mix(116,30,r),eL:mix(116,30,r),tR:mix(56,0,r),tL:mix(56,0,r),sq:.05+.03*Math.abs(n)+.05*r,cp:10},e)}
    case'nova':{const e=ez(p*5)*(1-ez((p-.9)*10)),b=p>.7?1:0;return{...G,py:0,sy:0,hy:0,air:150*e,sl:b?20:-20,aR:b?70:62,aL:b?70:62,bR:b?100:52,bL:b?100:52,eR:b?0:84,eL:b?0:84,xR:b?.2:0,xL:b?.2:0,lR:b?-10:40,lL:b?10:52,kR:b?20:90,kL:b?30:100,nR:36,nL:40,hl:b?-14:18,cp:20+22*S(t*14),sq:b?.08:-.06}}
    case'wave':return seq(p,ATK.dual.atk2(G));
    case'water':return seq(p,JUMP(G,340,{fl:360}));
    case'hold':return{...G,py:0,sy:0,hy:0,aR:178,eR:2,bR:4,g:2,aL:-14,eL:92,bL:44,sl:-14,lL:14,lR:-14,oR:18,oL:18,w:22};
    case'hit':{const e=1-ez(p);return lerpP(G,{...G,sl:-38,pl:-16,hl:-28,aR:60,aL:44,bR:70,bL:70,lL:46,kL:34,lR:-20,kR:52,z:-70,w:26,cp:-14,sq:-.05},e)}
    case'down':return seq(Math.min(1,p*1.5),[[0,{...G,sl:-34,aR:60,aL:60,bR:70,bL:70,air:60}],[.32,{...G,sl:24,pl:4,hl:28,lR:18,kR:96,nR:40,lL:22,kL:98,nL:40,aR:-6,aL:0,eR:20,eL:20,sq:-.08}],[.52,{...G,sl:28,pl:6,hl:34,lR:4,kR:94,nR:80,lL:4,kL:94,nL:80,aR:14,aL:14,eR:14,eL:14}],[1,{...G,sl:10,pl:78,hl:14,lR:2,kR:8,nR:70,lL:4,kL:10,nL:70,aR:62,aL:130,eR:30,eL:30,bR:44,bL:30,oR:8,oL:12}]]);
    case'win':{const e=ez(Math.min(1,p*(p<.02?0:3))+(p<.02?ez(p*60):0)),b=S(t*3);const q=k==='dozer'?{aR:166+8*S(t*7),aL:166-8*S(t*7),eR:20,eL:20,bR:20,bL:20,hl:-20}:{aR:172,eR:10+6*b,bR:14,tR:0,g:6,aL:-14,eL:96,bL:48};return lerpP(G,{...G,py:0,sy:0,hy:0,...q,sl:-9,pl:0,lL:12,lR:-12,kL:10,kR:10,oR:16,oL:16,w:20+4*b,sq:.03*Math.abs(b)},e)}
  }
  return G}
const LOW=['lR','lL','kR','kL','nR','nL','oR','oL','uR','uL','pl','pr'];
const YAW6=[0,52,128,180,-128,-52];
const BD=[[-32,32],[28,104],[96,156],[150,210]];
const sector=(d,cur)=>{const a=Math.abs(d),s=d<0?-1:1;if(cur!==null){const c=cur>3?cur-6:cur,A=Math.abs(c),b=BD[A];if((c===0||A===3||Math.sign(c)===s)&&a>=b[0]-5&&a<=b[1]+5)return cur}const q=a<30?0:a<100?1:a<153?2:3;return((q*s%6)+6)%6};
export class Ctl{constructor(k){this.k=k;this.cur=null;this.key='';this.b=1;this.u=0;this.yaw=.9;this.sec=1;this.t=0;this.pst='idle';this.brk=9;this.mv=0;this.tw=0;this.sp={w:[0,0],my:[0,0],cp:[0,0]};this.back=0;this.trail=[]}
  face(a){this.sec=sector(wrap(Math.atan2(C(a),S(a)))*180/PI,this.sec);return YAW6[this.sec]*PI/180}
  face2(a){return YAW6[sector(wrap(Math.atan2(C(a),S(a)))*180/PI,null)]*PI/180}
  // m: {st,p,combo,moving speed 0..1.5, move angle, aim angle, attacking while moving}
  step(dt,o){this.t+=dt;const k=this.k,run=o.v>.12,atk=o.st.startsWith('atk')||o.st==='beam'||o.st==='wave'||o.st==='rage';let st=o.st,p=o.p;
    if(st==='idle'&&this.pst==='run'&&this.fast>.55)this.brk=0;if(st!=='idle')this.brk=9;this.fast=run&&st==='run'?o.v:(st==='idle'?this.fast:0);if(st==='idle'&&this.brk<.30){st='brake';p=this.brk/.30;this.brk+=dt}
    let want,tw=0;const mvA=atk&&run;if(o.st==='win'||o.st==='hold'||o.st==='roar'){want=0;this.sec=0;this.back=0}else if(mvA){const f=this.face(o.move);let d=wrap(this.face2(o.aim)-f);const bk=Math.abs(d)>(this.back?1.5:1.95);this.back=bk?1:0;want=bk?wrap(f+PI):f;tw=cl(wrap(this.face2(o.aim)-want),-1.15,1.15)}else{this.back=0;want=o.st==='down'?this.yaw:this.face(run&&!atk&&o.st==='run'?o.move:o.aim)}
    const y0=this.yaw;let d=wrap(want-this.yaw);const rate=(o.st==='dash'?34:atk?28:18);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-20*dt,20*dt));const vy=dt>0?wrap(this.yaw-y0)/dt:0;this.tw+=(tw-this.tw)*(1-Math.exp(-22*dt));
    const H=M3[k]?M3[k].H:1000;this.u+=dt*(o.st==='charge'||o.st==='drill'?2.6:o.pxs/(ST[k].stride*o.h||200))*(this.back?-1:1);
    let q=pose3(k,st,p,this.t,this.u,Math.min(1,o.v));this.mv+=((mvA&&!(q.air>60)?1:0)-this.mv)*(1-Math.exp(-18*dt));
    if(this.mv>.01&&st!=='brake'){const r=runPose(k,this.u,Math.min(1,o.v*.8));const w=this.mv;for(const n of LOW)q[n]=mix(q[n]||0,r[n]||0,w);q.py=mix(q.py||0,r.py,w);q.z=(q.z||0)*(1-w);q.sy=(q.sy||0)+this.tw*57.3*w;q.hy=(q.hy||0)*(1-.5*w)}
    q.yw=w180(q.yw||0);q.fl=w180(q.fl||0);
    const key=st+(o.combo||0);if(key!==this.key){this.from=this.cur;this.b=this.from?0:1;this.dur=st==='run'?.11:st==='brake'?.06:st==='idle'?.15:st==='hit'||st==='dash'?.045:o.st.startsWith('atk')?.075:.08;this.key=key}
    if(this.b<1){this.b=Math.min(1,this.b+dt/this.dur);const e=ez(this.b),f=this.from,z={};for(const n in f)if(n==='yw'||n==='fl')z[n]=(q[n]||0)+w180(f[n]-(q[n]||0))*(1-e);else z[n]=mix(f[n],q[n]||0,e);for(const n in q)if(!(n in f))z[n]=q[n]*e;q=z}
    this.cur=q;this.pst=o.st;
    const out={...q};const spg=(n,f,s,c)=>{const v=this.sp[n];const h=Math.min(dt,.033);v[1]+=(f-v[0]*s-v[1]*c)*h;v[0]+=v[1]*h;return v[0]};const lift=(q.air||0)-(this.air||0);this.air=q.air||0;
    out.wl=(q.wl||0)+cl(spg('w',-lift/(dt||.016)*.05*(1000/H)-vy*12,200,13),-30,30);out.w=(q.w||0)+cl(this.sp.w[0]*.5,-14,14);out.my=(q.my||0)+cl(spg('my',-vy*520,130,11),-50,50);out.cp=(q.cp||0)+cl(spg('cp',-lift/(dt||.016)*.3,100,9),-30,50);out.cz=cl(-vy*4,-30,30);
    out.cp=cl(out.cp,-8,Math.max(0,64-(out.sl||0)-(out.pl||0)));
    if(!out.yw){const Y=this.yaw*57.2958,E=((Y+(out.py||0)+(out.sy||0)+540)%360)-180,a=Math.abs(Y);let lim;if(a<90){lim=Math.max(80,a+8);if(Math.abs(E)>lim)out.sy-=(Math.abs(E)-lim)*Math.sign(E)}else{lim=Math.min(100,a-8);if(Math.abs(E)<lim)out.sy+=(lim-Math.abs(E))*(E<0?-1:1)}}
    const prev=this.out,py=this.dy2;this.out=out;this.dy=(out.yw||0)*PI/180;this.dy2=this.yaw+this.dy;
    // blade path, sampled between pictures so a fast cut stays a clean arc
    const T=TIP[k],fast=atk||o.st==='spin'||o.st==='dash'||o.st==='water';for(const a of this.trail)a.t+=dt;this.trail=this.trail.filter(a=>a.t<.13);
    if(T&&fast&&prev&&o.s&&M3[k]){const N=10,yy=wrap(this.dy2-py);for(let i=1;i<=N;i++){const e=i/N,z={};for(const n in out)z[n]=n==='yw'||n==='fl'?(prev[n]||0)+w180((out[n]||0)-(prev[n]||0))*e:mix(prev[n]||0,out[n]||0,e);const P=points3(k,z,py+yy*e,o.s,T[0],[T[1],T[2]]);const L=this.trail[this.trail.length-1],d=L?Math.hypot(P[1][0]-L.b[0],P[1][1]-L.b[1]):0;this.trail.push({a:P[0],b:P[1],t:dt*(1-e),v:d/(dt/N||.003),x:o.x,y:o.y})}}
    return this}
  snap(){return{k:this.k,p:this.out,y:this.dy2}}
  add(s,q,o){return this.out?add3(this.k,this.out,this.dy2,s,q,o):null}}
export class Turn{constructor(a){this.sec=0;this.yaw=null;this.want(a);this.yaw=this.t}
  want(a){this.sec=sector(wrap(Math.atan2(C(a),S(a)))*180/PI,this.yaw===null?null:this.sec);this.t=YAW6[this.sec]*PI/180}
  step(dt,rate=11){const d=wrap(this.t-this.yaw);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-11*dt,11*dt));const y=this.yaw*180/PI,a=Math.abs(y);if(a<90){this.mir=y>0;this.rot=(y-(y>0?52:-52))*.55*PI/180}else{this.mir=y<0;this.rot=(180+(y<0?y+128:y-128)*.55)*PI/180}}}
export function bossPose(st,p,t,u,mv){const G=guard('spike',t),A=ATK.spike,e=ez(Math.min(1,p));const B=o=>lerpP(G,{...G,...o},e);
  switch(st){case'move':return mv?runPose('spike',u,.7):G;case'tdrill':return B(A.atk2(G)[2][1]);case'drill':return pose3('spike','drill',p,t,u,1);case'tclaw':return B(A.atk1(G)[2][1]);case'claw':return seq(p,[[0,A.atk1(G)[2][1]],[.22,A.atk1(G)[3][1]],[.5,A.atk1(G)[4][1]],[1,G]]);
    case'tslam':case'cast':return B({...G,sl:-22,pl:-4,aR:162,aL:162,bR:36,bL:36,eR:30,eL:20,hl:14,lR:-10,lL:10,oR:20,oL:20,sq:.04});case'slam':return{...seq(.11+p*.38,JUMP(G,0)),fl:w180(ez(p*1.1)*360),air:1000*S(Math.min(1,p)*PI)*.9};
    case'stun':return{...G,sl:34,pl:6,hl:30,lL:62,kL:92,lR:-8,kR:86,nR:60,aR:10,aL:14,bR:20,bL:20};case'dead':return pose3('spike','down',Math.min(1,p),t,u,1)}
  return G}
