// Motion for the 3D robots. All numbers are degrees.
// l=thigh swing fwd, k=knee bend, n=toe down, o=leg out, u=foot turn | a=arm swing fwd, b=arm out, e=elbow bend, t=arm twist, c=wrist, x=arm stretch
// pl/py/pr=pelvis lean/turn/roll, sl/sy/sr=spine lean/turn/roll, hl/hy=head, w/wl/wr=wings, m*=boom, cp=cape, g=sword, sq=squash, yw=whole body spin, fl=somersault, air/z/x=place
// Every blow is: coil - hold - snap (2 or 3 pictures) - hang - recover. The hold and the snap are what make it hit hard.
import {M3,add3,points3} from './p3d.js';
import {TIP} from './wear.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2,mix=(a,b,t)=>a+(b-a)*t,cl=(v,a,b)=>v<a?a:v>b?b:v,ez=t=>t<=0?0:t>=1?1:t*t*(3-2*t);export{ez};
const wrap=a=>Math.atan2(S(a),C(a)),w180=d=>((d+540)%360+360)%360-180;
export const kf=(p,k)=>{const n=k.length-1;if(p<=k[0][0])return k[0][1];if(p>=k[n][0])return k[n][1];let i=0;while(p>k[i+1][0])i++;const sl=j=>(k[j+1][1]-k[j][1])/(k[j+1][0]-k[j][0]),tn=j=>{if(j===0||j===n)return 0;const a=sl(j-1),b=sl(j);return a*b<=0?0:2*a*b/(a+b)};const w=k[i+1][0]-k[i][0],t=(p-k[i][0])/w,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*k[i][1]+(t3-2*t2+t)*w*tn(i)+(-2*t3+3*t2)*k[i+1][1]+(t3-t2)*w*tn(i+1)};
export const seqP=(p,ks)=>seq(p,ks);const seq=(p,ks)=>{const o={};for(const q of ks)for(const k in q[1])o[k]=0;for(const k in o)o[k]=kf(p,ks.map(q=>[q[0],q[1][k]??0]));return o};
const lerpP=(a,b,t)=>{const o={};for(const k in a)o[k]=mix(a[k]||0,b[k]||0,t);for(const k in b)if(!(k in a))o[k]=b[k]*t;return o};
// G guard, h moment of impact, w coil, s strike, f follow-through
const ab=o=>{const n=(o.sl||0)+(o.pl||0);if(o.AR!==undefined){o.aR=o.AR+n;delete o.AR}if(o.AL!==undefined){o.aL=o.AL+n;delete o.AL}if(o.MX!==undefined){o.mx=o.MX-n;delete o.MX}return o};
const snap=(G,h,w,s,f,end=1)=>{const W=ab({...G,...w}),S1=ab({...G,...s}),F=ab({...G,...s,...f});return[[0,lerpP(G,W,.5)],[h*.42,W],[h*.80,lerpP(G,W,1.07)],[h,S1],[h+.10,F],[h+(1-h)*.52,lerpP(G,F,.94)],[end,G]]};
const leap=(G,h,up,crouch,top,s,o={})=>{const F=o.fl||0,C1=ab({...G,...crouch}),T1=ab({...G,...top}),S1=ab({...G,...s}),S2=ab({...G,...s,...(o.f||{})});return[[0,lerpP(G,C1,.6)],[h*.22,C1],[h*.62,{...T1,air:up,fl:F*.55}],[h*.86,{...T1,air:up*.94,fl:F}],[h,{...S1,air:0,fl:F}],[h+.06,{...S2,air:0,fl:F}],[h+(1-h)*.55,{...S2,sq:0,air:0,fl:F}],[1,{...G,fl:F}]]};
const cyc=(u,ks)=>{u=((u%1)+1)%1;const n=ks.length;let i=0;while(i<n-1&&u>=ks[i+1][0])i++;const g=j=>{const m=((j%n)+n)%n;return[ks[m][0]+Math.floor(j/n),ks[m][1]]};const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],t=(u-b[0])/h,m1=(c[1]-a[1])/(c[0]-a[0])*h,m2=(d[1]-b[1])/(d[0]-b[0])*h,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*b[1]+(t3-2*t2+t)*m1+(-2*t3+3*t2)*c[1]+(t3-t2)*m2};
// style of each robot: lean, arm swing, elbow, leg spread, stride (in body heights), ground contact share, knee softness, bob
const ST={police:{lean:46,arm:50,elb:92,out:4,stride:1.56,con:.30,soft:.875,bob:.05,lift:.56,guard:1},fork:{lean:26,arm:46,elb:74,out:10,stride:1.12,con:.42,soft:.93,bob:.055,lift:.36,guard:.6},dozer:{lean:46,arm:0,elb:20,out:12,stride:1.62,con:.34,soft:.90,bob:.05,lift:.42,guard:.2},spike:{lean:52,arm:30,elb:20,out:8,stride:1.42,con:.32,soft:.86,bob:.05,lift:.50,guard:.5},dual:{lean:18,arm:40,elb:52,out:6,stride:1.16,con:.42,soft:.94,bob:.045,lift:.36,guard:.4},gkong:{lean:30,arm:40,elb:60,out:11,stride:1.12,con:.42,soft:.93,bob:.05,lift:.36,guard:.5},nspike:{lean:48,arm:40,elb:40,out:7,stride:1.40,con:.32,soft:.87,bob:.045,lift:.50,guard:.6},jet:{lean:50,arm:46,elb:84,out:4,stride:1.60,con:.28,soft:.87,bob:.05,lift:.56,guard:.8},panzer:{lean:20,arm:40,elb:62,out:9,stride:1.10,con:.44,soft:.93,bob:.045,lift:.34,guard:.5},sky:{lean:26,arm:40,elb:60,out:9,stride:1.14,con:.42,soft:.93,bob:.045,lift:.38,guard:.5},troop:{lean:14,arm:34,elb:60,out:5,stride:1.1,con:.44,soft:.94,bob:.03,lift:.3,guard:.7}};
export const strideOf=(k,v)=>ST[k].stride*(.5+.5*v);
// Running on planted feet: the path of each foot is laid out on the ground first, then hip and knee follow by geometry, so a foot that is down does not slide.
const GEO={};const geo=k=>{if(GEO[k])return GEO[k];const m=M3[k];if(!m)return null;const b=n=>m.bones[m.ix[n]],h=b('hipR'),f=m.foot;return GEO[k]={H:m.H,hx:Math.abs(h[2]),hy:h[3],L1:-b('knR')[3],L2:-b('anR')[3],hA:-f[3],hz:f[1],tz:f[2],sp:b('spine')[3],ch:b('chest')[3],shy:b('shR')[3],ua:-b('elR')[3],fa:-b('wrR')[3]}};
const DG=180/PI,cl1=x=>x<-1?-1:x>1?1:x;
// two-bone reach: z forward, d down; bend>0 knee forward, bend<0 elbow back. returns [upper angle, lower angle] from hanging straight down
const reach=(a,b,z,d,bend)=>{let r=Math.hypot(z,d);const f=Math.atan2(z,d);r=cl(r,Math.abs(a-b)*1.06+1,(a+b)*.998);return[(f+bend*Math.acos(cl1((a*a+r*r-b*b)/(2*a*r))))*DG,(f-bend*Math.acos(cl1((b*b+r*r-a*a)/(2*b*r))))*DG]};
const herm=(t,a,b,m)=>{const t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*a+(t3-2*t2+t)*m+(-2*t3+3*t2)*b+(t3-t2)*m};
// foot on the ground (heel strike, roll, push off), then folded up behind, knee through, reach
const stepAt=(x,D,con,v,LH)=>{x=((x%1)+1)%1;const h=D*con/2;if(x<con){const t=x/con;return[h-D*x,kf(t,[[0,-15*v],[.2,0],[.52,0],[.78,14],[1,44*v+8]]),0]}const t=(x-con)/(1-con);return[herm(t,-h,h,-D*(1-con)*.55),kf(t,[[0,44*v+8],[.2,72*v+8],[.48,46*v],[.8,-10*v],[1,-15*v]]),LH*kf(t,[[0,0],[.28,1],[.56,.82],[.83,.27],[1,0]])]};
const ankle=(G,P,n)=>{const r=n/DG,c=C(r),s=S(r),z=n>0?-G.tz:-G.hz;return[P-z+z*c+G.hA*s,G.hA*c-z*s]};
export function runPose(k,u,v=1){const s=ST[k],G=geo(k),q=TAU*(u+.05),c=C(q),A=.45+.55*v,o={};if(!G)return o;
  const ape=k==='dozer',D=strideOf(k,v)*G.H/1.14,con=mix(.60,s.con,v),leg=G.L1+G.L2,LH=leg*s.lift*A,B2=C(2*TAU*(u-con/2)),B1=C(TAU*(u-con/2));
  o.pl=s.lean*.42*A;o.py=(ape?0:9*c)*A;o.pr=(ape?0:-4*S(q))*A;
  const Hp=G.hA+leg*(s.soft+(1-v)*.03)-leg*s.bob*(ape?B1:B2)*A-G.hy*0;const pr=[0,0];
  // legs: the ape brings both feet down almost together, everyone else alternates
  [['R',u,-1],['L',u+(ape?.13:.5),1]].forEach(([d,x,g],i)=>{const[P,n,y]=stepAt(x,D,con,v,LH);pr[i]=y;const a=ankle(G,P,n),hz=-g*G.hx*S(o.py/DG);const[t,b]=reach(G.L1,G.L2,a[0]-hz,Hp+G.hy-a[1]-y,1);o['l'+d]=t+o.pl;o['k'+d]=t-b;o['n'+d]=n;o['o'+d]=s.out*.5;o['u'+d]=2});
  o.air=Math.min(pr[0],pr[1]);
  o.sl=s.lean*.78*A+(ape?0:3*C(q*2));o.sy=-28*c*A;o.hy=17*c*A;o.hl=-s.lean*.66*A;o.sr=5*S(q)*A;
  o.aR=-6-s.arm*c*A;o.aL=-6+s.arm*c*A;o.eR=s.elb-24*c;o.eL=s.elb+24*c;o.bR=13+5*c;o.bL=13-5*c;o.tR=16;o.tL=16;
  o.w=2+5*S(q*2);o.wl=-12*v;o.cp=32*v+6*S(q*2);o.sq=ape?-.05*B1*v:-.022*B2*v;
  // sword arm: held low behind, still riding the stride
  if(k==='police'){o.pl=17*A;o.sl=36*A;o.hl=-40*A;o.hy=10*c*A;o.sy=-13*c*A;o.aR=9-6*c;o.eR=10-5*c;o.bR=24-4*c;o.g=-24-5*c;o.gz=-6;o.bl=1;o.tR=0;o.aL=40+52*c*A;o.eL=84+20*c;o.bL=16;o.wl=-26*v;o.w=-8*v}
  // the digger is carried folded at the side and rocks with every stomp
  if(k==='fork'){o.pl=13*A;o.sl=27*A;o.hl=-30*A;o.sy=-20*c*A;o.bd=-1;o.bz=-196-26*c;o.by=196+18*S(q*2);o.bt=-58-6*c;o.bv=-20;o.aL=30+50*c*A;o.eL=78+18*c;o.bL=20}
  if(k==='gkong'){o.pl=14*A;o.sl=30*A;o.hl=-32*A;o.sy=-18*c*A;o.bd=-1;o.bz=-190-26*c;o.by=196+18*S(q*2);o.bt=-56-6*c;o.bv=-20;o.aL=46+40*c*A;o.eL=66+16*c;o.bL=26;o.wl=-10*v;o.wr=14}
  if(k==='nspike'){o.pl=18*A;o.sl=37*A;o.hl=-42*A;o.sy=-13*c*A;o.hy=10*c*A;o.aR=9-6*c;o.eR=10-5*c;o.bR=26-4*c;o.g=-22-5*c;o.gz=-6;o.bl=1;o.tR=0;o.aL=14+7*c;o.eL=6;o.bL=28;o.tL=0;o.yL=u*420;o.cp=20*v+6*S(q*2);o.wl=-22*v}
  if(k==='spike'){o.pl=19*A;o.sl=40*A;o.hl=-46*A;o.sy=-14*c*A;o.hy=10*c*A;o.aR=8-7*c;o.eR=26-6*c;o.bR=30;o.tR=0;o.aL=10+7*c;o.eL=6;o.bL=26;o.tL=0;o.yL=u*420;o.cp=20*v+6*S(q*2)}
  // the pilot runs bent low with the rifle tucked along the forearm, wings swept back
  if(k==='jet'){o.pl=17*A;o.sl=38*A;o.hl=-43*A;o.hy=10*c*A;o.sy=-13*c*A;o.aR=30-10*c;o.eR=72-6*c;o.bR=20;o.tR=-8;o.g=6;o.aL=34+52*c*A;o.eL=84+20*c;o.bL=16;o.wl=-30*v;o.w=-14*v}
  // the launcher stays on the shoulder and level, whatever the legs do
  if(k==='panzer'||k==='sky'){o.sy=-12*c*A;o.aR=46;o.eR=116;o.bR=22;o.tR=-10;o.gw=3*c;o.aL=26+46*c*A;o.eL=74+18*c;o.bL=24;if(k==='sky'){o.wl=-20*v;o.w=-6*v;o.aR=26-46*c*A;o.eR=74-18*c;o.tR=8}}
  if(k==='dual'){o.sy*=.62;o.aR=-18-9*c;o.eR=20-7*c;o.bR=24-6*c;o.g=-28-4*c;o.tR=0}
  if(ape){// two fists, then two feet: a bounding gallop. The fists are planted by the same geometry as the feet
    o.sl=s.lean*.80*A+13*B1*v;o.sy=9*S(q);o.hl=-46*A-10*B1*v;o.hy=-4*S(q);o.sr=4*S(q);const p0=o.pl/DG,p1=p0+o.sl/2/DG,p2=p0+o.sl/DG;const z0=G.sp*S(p0)+G.ch*S(p1)+G.shy*S(p2),y0=Hp+G.sp*C(p0)+G.ch*C(p1)+G.shy*C(p2),hand=104;
    for(const[d,x]of[['R',u+.56],['L',u+.44]]){const[P,,y]=stepAt(x,D,.30,v,(G.ua+G.fa)*.42*A);const[t,b]=reach(G.ua,G.fa,P*.92+34-z0,y0-hand-y,-1);o['a'+d]=t+p2*DG;o['e'+d]=b-t;o['c'+d]=-b*(y>0?.55:1);o['b'+d]=10;o['t'+d]=0}}
  return o}
const guard=(k,t)=>{const b=S(t*3),g=ST[k].guard;const o={lR:-20,lL:28,kR:24,kL:36,hd:(1+b)*4e-3*(M3[k]?M3[k].H:1000),oR:12,oL:10,uR:20,uL:4,nR:4,nL:0,py:-18,pl:5,sl:9+2*b,sy:-10,hy:24,hl:-7-b,aR:mix(6,24,g)+3*b,aL:mix(12,56,g)-3*b,bR:18,bL:14,tR:mix(6,20,g),tL:mix(6,30,g),eR:mix(30,70,g)+4*b,eL:mix(34,88,g)-4*b,xR:0,xL:0,w:4*S(t*1.7),wl:0,cp:6+4*S(t*2),x:0,z:0,air:0,pr:0,sr:0,g:0,j:0,sq:.012*b,yw:0,fl:0,mx:0,my:2*b,mz:3*b};
  if(k==='police')Object.assign(o,{lR:-26,lL:30,kR:18,kL:38,oR:14,oL:8,uR:30,py:-26,pl:4,sl:10+2*b,sy:-4,hy:28,hl:-8-b,aR:10+3*b,eR:26,bR:24,tR:0,g:34+3*b,gz:-14,bl:1,aL:34-3*b,eL:86,bL:20});
  if(k==='fork')Object.assign(o,{lR:-22,lL:26,kR:14,kL:30,oR:16,oL:14,uR:26,uL:10,py:-16,sl:6+2*b,pl:3,sy:-8,hy:22,hl:-6-b,bz:235,by:236+5*b,bt:34+4*b,bv:-12,bd:1,aL:26-3*b,eL:84,bL:26,tL:10});
  if(k==='gkong')Object.assign(o,{lR:-22,lL:26,kR:14,kL:30,oR:17,oL:15,uR:26,uL:10,py:-16,sl:8+2*b,pl:4,sy:-8,hy:22,hl:-8-b,bz:235,by:236+5*b,bt:34+4*b,bv:-14,bd:1,aL:44-3*b,eL:82,bL:30,tL:0,wr:14});
  if(k==='nspike')Object.assign(o,{lR:-32,kR:14,oR:13,uR:38,lL:42,kL:42,oL:8,uL:4,nR:0,py:-28,pl:4,sl:8+2*b,sy:-20,hy:44,hl:-10-b,aR:-8,bR:40,eR:36,tR:0,g:30,gz:-14,bl:1,aL:72,bL:-14,eL:14,tL:0,yL:0,cp:20+5*S(t*2)});
  if(k==='dual')Object.assign(o,{aR:22+2*b,eR:36,g:52,tR:0,bR:20});
  if(k==='spike')Object.assign(o,{lR:-34,kR:14,oR:12,uR:40,lL:46,kL:44,oL:8,uL:4,nR:0,py:-30,pl:4,sl:8+2*b,sy:-24,hy:48,hl:-10-b,aR:-10,bR:38,eR:70,tR:0,aL:74,bL:-18,eL:14,tL:0,yL:0,cp:22+5*S(t*2)});
  if(k==='jet')Object.assign(o,{lR:-26,lL:30,kR:18,kL:38,oR:14,oL:8,uR:30,py:-24,pl:4,sl:9+2*b,sy:-6,hy:26,hl:-8-b,aR:62+2*b,eR:46,bR:14,tR:0,g:8,aL:34-3*b,eL:86,bL:20,wl:0});
  if(k==='panzer'||k==='sky')Object.assign(o,{lR:-20,lL:26,kR:14,kL:30,oR:16,oL:14,uR:26,uL:10,py:-14,sl:5+2*b,pl:3,sy:-6,hy:18,hl:-6-b,aR:46,eR:116,bR:24,tR:-10,gw:0,aL:34-3*b,eL:88,bL:28,tL:6},k==='sky'?{aR:20-3*b,eR:80,bR:28,tR:6}:{});
  if(k==='dozer')Object.assign(o,{sl:34+3*b,pl:12,hl:-38-2*b,aR:34+3*b,aL:44-3*b,eR:22+3*b,eL:20-3*b,bR:24,bL:22,tR:0,tL:0,lR:-14,lL:34,kR:30,kL:52,oR:16,oL:14});return o};
// in quicker than out, like someone catching breath after a fight
const brt=(t,T=3.2)=>{const u=((t/T)%1+1)%1;return u<.40?ez(u/.40):1-ez((u-.40)/.60)};
const STAND={
 // the good hero: tall, chest open, blade lowered, eyes on the enemy
 police(t,G){const b=brt(t),d=brt(t-.25);return{...G,lR:-10,lL:12,kR:3+3*b,kL:7+3*b,oR:13,oL:13,uR:32,uL:12,nR:0,nL:0,hd:0,py:-20,pl:-3,pr:0,sl:-4-7*b,sy:2,sr:0,hy:18,hl:1+5*b,aR:8+3*d,bR:21+7*d,eR:22-4*d,tR:0,g:6-3*d,gz:-8,bl:.70,aL:-6+4*d,bL:24+7*d,eL:30-5*d,tL:0,w:3+5*b,wl:-2*b,cp:4+6*S(t*1.7),sq:.012*(b-.5),my:0,mz:0}},
 // the dark general: side-on and straight-backed, drill levelled at the enemy like a lance, claw drawn back, cape in the wind
 spike(t,G){const b=brt(t,3),d=brt(t-.2,3);return{...G,lR:-19,kR:1+3*b,oR:13,uR:44,nR:0,lL:25,kL:12+4*b,oL:9,uL:4,nL:0,hd:0,py:-36,pl:-2,pr:0,sl:-4-6*b,sy:-26,sr:0,hy:56,hl:2+5*b,aR:-20-4*d,bR:40+6*d,eR:58+6*d,tR:0,aL:82+3*d,bL:-22,eL:3,tL:0,yL:t*60,w:0,wl:0,cp:20+8*S(t*1.9),sq:.012*(b-.5),my:0,mz:0}},
 // the digger: legs like pillars, the great arm set down on its teeth in front, free fist clenched
 fork(t,G){const b=brt(t,3.6),d=brt(t-.3,3.6),j=.35*S(t*31);return{...G,lR:-8,kR:3+3*b,oR:17,uR:28,lL:10,kL:5+3*b,oL:16,uL:16,nR:0,nL:0,hd:0,py:-16,pl:-3,pr:0,sl:-5-6*b+j,sy:-4,sr:-2,hy:20,hl:4+5*b,bz:205,by:152,bt:-3+5*d,bv:-30,aL:-8+4*d,bL:30+6*d,eL:40-5*d,tL:8,cp:4,sq:.010*(b-.5)}},
 // the great ape machine: bucket planted, blade fist cocked across the chest, towers spread
 gkong(t,G){const b=brt(t,4),d=brt(t-.3,4),j=.3*S(t*31);return{...G,lR:-8,kR:3+3*b,oR:18,uR:28,lL:10,kL:5+3*b,oL:18,uL:18,nR:0,nL:0,hd:0,py:-14,pl:-3,pr:0,sl:-3-6*b+j,sy:-4,sr:0,hy:18,hl:2+5*b,bz:212,by:152,bt:-3+5*d,bv:-30,bd:1,aL:20+4*d,bL:34+5*d,eL:84-5*d,tL:0,w:0,wl:0,wr:14+3*b,cp:4,sq:.009*(b-.5)}},
 // the black knight: police blade low in one hand, drill levelled in the other
 nspike(t,G){const b=brt(t,3.2),d=brt(t-.25,3.2);return{...G,lR:-16,kR:2+3*b,oR:14,uR:40,nR:0,lL:20,kL:10+4*b,oL:11,uL:6,nL:0,hd:0,py:-30,pl:-3,pr:0,sl:-4-6*b,sy:-16,sr:0,hy:42,hl:2+5*b,aR:4-3*d,bR:28+6*d,eR:18-4*d,tR:0,g:12-3*d,gz:-14,bl:.74,aL:80+3*d,bL:-14,eL:4,tL:0,yL:t*60,w:4+5*b,wl:-2*b,cp:18+7*S(t*1.8),sq:.012*(b-.5),my:0,mz:0}},
 // the pilot: weight on one leg, rifle low along the thigh, wings half open
 jet(t,G){const b=brt(t,3),d=brt(t-.25,3);return{...G,lR:-9,lL:14,kR:2+3*b,kL:10+3*b,oR:12,oL:12,uR:30,uL:14,nR:0,nL:0,hd:0,py:-22,pl:-3,pr:0,sl:-4-6*b,sy:2,sr:0,hy:20,hl:1+5*b,aR:18+3*d,bR:24+5*d,eR:34-4*d,tR:-6,g:12-3*d,gz:0,aL:-10+4*d,bL:30+6*d,eL:46-5*d,tL:16,w:5+5*b,wl:-3*b,cp:4+6*S(t*1.7),sq:.012*(b-.5)}},
 // heavy armour: legs like posts, launcher on the shoulder, free fist at the hip
 panzer(t,G){const b=brt(t,3.8),d=brt(t-.3,3.8);return{...G,lR:-6,kR:2+3*b,oR:17,uR:28,lL:9,kL:5+3*b,oL:17,uL:18,nR:0,nL:0,hd:0,py:-16,pl:-3,pr:0,sl:-3-5*b,sy:-4,sr:0,hy:18,hl:2+4*b,aR:44+3*d,bR:24+3*d,eR:118-3*d,tR:-10,gw:6+2*d,aL:-24+3*d,bL:40+4*d,eL:88,tL:50,sq:.010*(b-.5)}},
 sky(t,G){const b=brt(t,3.8),d=brt(t-.3,3.8);return{...STAND.panzer(t,G),aR:-20+3*d,bR:42+4*d,eR:84,tR:44,aL:8+3*d,bL:30+5*d,eL:26-3*d,tL:0,gw:4+2*d,w:6+5*b,wl:-2*b}},
 // the giant king: feet planted wide, fist at the hip, blade resting low
 dual(t,G){const b=brt(t,3.8),d=brt(t-.3,3.8);return{...G,lR:-6,kR:2+3*b,oR:19,uR:30,lL:8,kL:4+3*b,oL:19,uL:20,nR:0,nL:0,hd:0,py:-14,pl:-4,pr:0,sl:-5-6*b,sy:0,sr:0,hy:12,hl:2+5*b,aR:10+3*d,bR:28+5*d,eR:18-3*d,tR:0,g:20-3*d,gz:-14,aL:-26+3*d,bL:46+4*d,eL:92,tL:58,w:4+5*b,wl:-2*b,cp:4+5*S(t*1.6),sq:.010*(b-.5),my:0,mz:0}},
};
// a side-on stance always opens toward the player: seen from the other side, legs and twist change over
export const TIPW={};export const sideOf=yaw=>{const y=Math.atan2(S(yaw),C(yaw));return(Math.abs(y)<=PI/2?1:-1)*(y<0?-1:1)};
const flipLR=q=>{const o={...q};for(const n of['l','k','o','u','n']){o[n+'R']=q[n+'L'];o[n+'L']=q[n+'R']}for(const n of['py','pr','sy','sr','hy'])o[n]=-(q[n]||0);return o};
export const stand=(k,t)=>{const G=guard(k,t);return STAND[k]?STAND[k](t,G):G};
const LL={lL:78,kL:74,lR:-40,kR:8,nR:40},LR={lR:78,kR:74,lL:-40,kL:8,nL:40};// deep lunges
const CR={sl:32,pl:20,lR:66,kR:118,lL:62,kL:116,aR:-64,aL:-64,eR:30,eL:30,hl:-30,sq:-.10,wl:12};
const ATK={
 police:{
  // drawn over the shoulder, down across the body
  atk1:G=>snap(G,.40,{sy:-60,py:-22,aR:152,eR:92,bR:34,g:46,aL:66,eL:40,sl:-12,pl:-4,lL:36,kL:58,lR:4,kR:46,z:-46,sq:-.05,w:14,hy:40},{...LL,sy:46,py:18,AR:74,eR:2,bR:-26,g:6,xR:.26,aL:-16,eL:80,sl:30,pl:12,z:120,sq:.05,hy:-34,w:-20,wl:-10},{sy:60,AR:26,bR:-46,g:-6,z:132,sq:0}),
  // back-hand sweep: the blade waits behind the left hip, never pointing at the enemy before the cut
  atk2:G=>snap(G,.40,{sy:58,py:18,aR:40,eR:60,bR:-80,g:-60,aL:-30,sl:18,pl:6,lR:20,kR:52,lL:24,kL:50,z:20,sq:-.05,hy:-30},{...LR,sy:-44,py:-18,AR:84,eR:0,bR:46,g:0,xR:.28,aL:-22,eL:54,sl:20,pl:9,z:128,sq:.04,hy:34,w:-20},{sy:-64,bR:96,z:138,sq:0}),
  // full turn with the blade held out
  atk3:G=>{const o={aR:86,eR:0,bR:74,g:0,xR:.22,aL:70,eL:14,bL:66,sl:12,py:0,sy:10,hy:0};return[[0,{...G,yw:-30,sl:14}],[.16,{...G,yw:-84,sl:20,pl:10,lR:30,kR:78,lL:40,kL:80,aR:40,bR:-60,eR:40,g:20,aL:30,bL:-20,sq:-.09}],[.28,{...G,yw:-92,sl:22,pl:10,lR:32,kR:82,lL:42,kL:84,aR:42,bR:-62,eR:42,g:20,aL:30,bL:-22,sq:-.10}],[.40,{...G,...o,yw:120,air:70,lL:10,kL:14,nL:30,lR:66,kR:84,z:60}],[.56,{...G,...o,yw:372,air:40,lL:4,kL:20,nL:20,lR:-30,kR:50,z:84}],[.68,{...G,...o,yw:384,bR:98,air:0,...LL,kL:78,sl:24,z:90}],[.82,{...G,yw:368,...LL,sl:20,aR:60,bR:70,z:60}],[1,{...G,yw:360}]]},
  // somersault, both hands, split the ground
  atk4:G=>leap(G,.53,720,CR,{sl:-26,lR:46,kR:112,lL:60,kL:120,aR:176,aL:168,eR:60,eL:64,bR:-4,bL:-10,g:52,w:20,wl:-20,sq:.06},{sl:52,pl:28,lL:92,kL:98,lR:-22,kR:76,nR:48,AR:58,AL:62,eR:0,eL:8,bR:-8,bL:-12,g:4,xR:.24,hl:-40,z:110,sq:-.13,w:-24,wl:30},{fl:360})},
 dozer:{
  atk1:G=>snap(G,.42,{sy:-46,py:-16,aR:178,eR:58,bR:26,sl:-20,pl:-8,aL:36,hl:4,lL:30,kL:44,lR:-4,kR:26,z:-26,sq:.07},{...LL,sy:34,py:14,AR:50,eR:0,bR:-6,xR:.30,sl:54,pl:20,AL:-6,eL:50,hl:-50,z:60,sq:-.12},{AR:42,sq:-.06}),
  atk2:G=>snap(G,.42,{sy:62,py:22,aL:14,eL:64,bL:96,sl:14,aR:44,eR:40,lR:14,kR:50,z:-10,sq:-.06},{...LR,sy:-56,py:-22,AL:80,eL:6,bL:-10,xL:.36,sl:30,pl:12,aR:4,eR:60,z:64,sq:.05},{sy:-78,AL:74,bL:-52,sq:0}),
  atk3:G=>leap(G,.50,380,{...CR,aR:-20,aL:-20},{sl:-34,pl:-6,lR:34,kR:96,lL:44,kL:100,aR:184,aL:184,eR:50,eL:50,bR:8,bL:8,hl:22,sq:.09},{sl:64,pl:30,lL:88,kL:104,lR:20,kR:100,nR:46,AR:44,AL:44,eR:0,eL:0,bR:2,bL:2,xR:.34,xL:.34,hl:-60,z:40,sq:-.18})},
 fork:{
  // overhead, teeth first into the ground
  atk1:G=>{const w={sl:-20,pl:-8,sy:-12,hl:14,bz:20,by:590,bt:160,bv:-6,aL:44,eL:60,bL:34,lL:30,kL:44,lR:-4,kR:26,z:-34,sq:.06},s={...LL,sl:46,pl:16,sy:16,hl:-42,bz:318,by:112,bt:-16,bv:2,aL:-34,eL:50,bL:40,z:62,sq:-.12};return[[0,lerpP(G,{...G,...w},.5)],[.17,{...G,...w}],[.30,{...G,...w,by:606,bt:168}],[.35,{...G,...s,sl:18,pl:4,bz:350,by:440,bt:70,sq:0}],[.40,{...G,...s}],[.50,{...G,...s,sq:-.05}],[.72,{...G,...s,by:118,sq:0}],[1,G]]},
  // the whole arm sweeps across like a wrecking ball
  atk2:G=>{const w={sy:-52,py:-22,hy:44,sl:8,bz:250,by:210,bt:36,bv:-132,aL:52,eL:70,lL:34,kL:52,lR:2,kR:40,z:-20,sq:-.05},s={...LL,sy:44,py:18,hy:-30,sl:18,pl:7,bz:330,by:176,bt:30,bv:74,aL:-26,eL:60,bL:34,z:70,sq:.03};return[[0,lerpP(G,{...G,...w},.5)],[.17,{...G,...w}],[.31,{...G,...w,bv:-140}],[.36,{...G,...s,sy:-10,py:-4,bv:-34,z:30}],[.42,{...G,...s}],[.54,{...G,...s,bv:100,sy:58}],[.74,{...G,...s,bv:96,sy:54}],[1,G]]},
  // bite into the ground, then rip upwards
  atk3:G=>{const w={sl:44,pl:18,hl:-46,sy:-10,bz:150,by:96,bt:-64,bv:-6,aL:50,eL:70,lL:56,kL:94,lR:18,kR:88,z:-20,sq:-.11},s={sl:-8,pl:-4,hl:6,sy:8,bz:345,by:400,bt:66,bv:2,aL:-36,eL:50,bL:46,lL:40,kL:36,lR:-26,kR:16,nR:26,z:54,sq:.08};return[[0,lerpP(G,{...G,...w},.55)],[.18,{...G,...w}],[.36,{...G,...w,bz:215,by:60,bt:-44}],[.43,{...G,...s,sl:26,pl:10,bz:320,by:120,bt:-4,sq:-.02}],[.48,{...G,...s}],[.58,{...G,...s,sl:-22,bz:250,by:590,bt:128,air:26}],[.78,{...G,...s,sl:-18,bz:236,by:580,bt:124,sq:0}],[1,G]]}},
 spike:{
  atk1:G=>snap(G,.42,{sy:-64,py:-18,aR:150,eR:70,bR:56,aL:-36,sl:-16,z:-30,lL:30,kL:52,lR:0,kR:34,sq:.05,cp:-8},{...LL,sy:54,py:18,AR:74,eR:0,bR:-24,xR:.30,aL:-20,eL:40,sl:34,pl:12,z:62,cp:60,sq:.04},{sy:72,AR:26,bR:-44,cp:40,sq:0}),
  atk2:G=>snap(G,.42,{sy:64,py:20,aL:-66,eL:116,bL:24,aR:56,sl:-6,z:-36,lR:28,kR:54,sq:-.06},{...LR,sy:-54,py:-18,AL:86,eL:0,bL:-2,xL:.34,aR:-12,eR:60,sl:26,pl:10,z:80,cp:60,sq:.05},{z:90,cp:40,sq:0}),
  atk3:G=>leap(G,.49,300,{...CR,cp:-6},{sl:-26,lR:26,kR:92,nR:36,lL:60,kL:106,aR:172,aL:176,eR:40,eL:16,bR:26,bL:20,cp:-8,sq:.07},{sl:52,pl:26,lL:88,kL:96,lR:-18,kR:72,nR:44,AR:52,AL:56,eR:6,eL:0,xL:.26,hl:-40,z:56,cp:70,sq:-.14},{fl:360})},
 dual:{
  atk1:G=>snap(G,.42,{sy:-60,py:-18,aR:166,eR:80,bR:36,g:44,aL:62,eL:36,sl:-16,pl:-6,lL:32,kL:52,lR:0,kR:36,z:-46,sq:.05},{...LL,sy:48,py:18,AR:74,eR:0,bR:-22,g:6,xR:.24,aL:-12,eL:60,sl:32,pl:12,z:96,sq:.03},{sy:66,AR:26,bR:-44,g:-6,sq:0}),
  atk2:G=>snap(G,.44,{sy:66,py:20,aR:56,eR:62,bR:-60,g:26,aL:-30,sl:16,lR:20,kR:50,z:10,sq:-.05},{...LR,sy:-46,py:-16,AR:84,eR:0,bR:46,g:0,xR:.24,aL:-18,eL:44,sl:20,pl:8,z:98,sq:.03},{sy:-68,bR:92,sq:0}),
  atk3:G=>leap(G,.50,460,CR,{sl:-32,lR:22,kR:86,nR:40,lL:58,kL:100,aR:184,aL:178,eR:48,eL:54,bR:-6,bL:-12,g:46,hl:16,sq:.07},{sl:54,pl:28,lL:88,kL:94,lR:-18,kR:68,nR:44,AR:56,AL:56,eR:0,eL:14,bR:-8,bL:-14,g:4,xR:.22,hl:-40,z:90,sq:-.13},{fl:360})}};
// ---------- second string (atk5-7) and the critical blow (atk9). lk = the legs belong to the blow, not to the run
const jab=(G,s,hs,hi)=>{const o=s==='R'?'L':'R',q=s==='R'?1:-1,K=[[0,G]];hs.forEach((h,i)=>{const f=[.55,.75,1][i],z=[30,66,140][i],L=s==='R'?LL:LR,lg={};for(const n in L)lg[n]=mix(G[n]||0,L[n],f);
  const bk={...G,...lg,['a'+s]:-26,['e'+s]:106,['b'+s]:18,['t'+s]:0,g:10,sy:-34*q,py:-12*q,['a'+o]:52,['e'+o]:58,sl:10,z:z-44,sq:-.03,hy:22*q},ot={...G,...lg,['a'+s]:hi[i]+26+11*i,['e'+s]:2,['b'+s]:-6,['t'+s]:0,['x'+s]:.34,g:0,sy:38*q,py:14*q,['a'+o]:-12,['e'+o]:70,sl:20+8*i,pl:6+3*i,z,sq:.04,hy:-26*q,cp:50};
  K.push([h-.075,bk],[h,ot],[h+.05,{...ot,z:z+8}])});K.push([.86,lerpP(G,K[K.length-1][1],.5)],[1,G]);return K};
const UP=(G,h,s,o={})=>{const n=s==='R'?'L':'R',q=s==='R'?1:-1;return snap(G,h,{sy:-54*q,py:-18*q,['a'+s]:30,['e'+s]:26,['b'+s]:30,['t'+s]:0,['a'+n]:64,['e'+n]:66,sl:44,pl:18,hl:-34,hy:26*q,lL:56,kL:100,lR:22,kR:98,nR:18,sq:-.12,z:-18,g:-24,...o.w},{sy:38*q,py:14*q,['a'+s]:124,['e'+s]:4,['b'+s]:6,['t'+s]:0,['x'+s]:.30,['a'+n]:-30,['e'+n]:72,sl:-18,pl:-8,hl:18,hy:-22*q,lL:30,kL:22,lR:-26,kR:26,nR:48,air:o.air||110,z:64,sq:.11,g:12,w:22,cp:-10,...o.s},{['a'+s]:162,['b'+s]:18,air:(o.air||110)*1.2,sq:.03,g:30,...o.f})};
const ORB=(G,a,n,o,h0,h1)=>[[0,{...G,yw:-26*n,sl:14}],[h0*.45,{...G,yw:-70,sl:22,pl:10,lR:32,kR:84,lL:42,kL:84,aR:36,bR:-56,eR:44,g:18,aL:34,bL:-24,eL:40,sq:-.10}],[h0*.8,{...G,yw:-78,sl:22,pl:10,lR:32,kR:84,lL:42,kL:84,aR:36,bR:-58,eR:44,g:18,aL:34,bL:-24,eL:40,sq:-.10}],[h0,{...G,...o,yw:70,lk:1}],[h1,{...G,...o,yw:a-10,lk:1}],[h1+(1-h1)*.4,{...G,...o,yw:a+10,sq:0,air:0,lk:1}],[1,{...G,yw:a}]];
// the two new giants borrow the strings of the robots they are made of, with their own weight
ATK.gkong={
  atk1:ATK.fork.atk1,
  // the blade fist: a haymaker that starts behind the hip
  atk2:G=>snap(G,.42,{sy:62,py:22,aL:14,eL:64,bL:88,sl:14,bz:240,by:240,bt:50,bv:-40,lR:14,kR:50,z:-10,sq:-.06},{...LR,sy:-56,py:-22,AL:80,eL:4,bL:-10,xL:.32,sl:30,pl:12,bz:120,by:230,bt:20,bv:-70,z:70,sq:.05},{sy:-76,AL:74,bL:-50,sq:0}),
  // bucket and blade together
  atk3:G=>leap(G,.50,400,{...CR,bz:170,by:130,bt:10,aL:-20},{sl:-32,pl:-6,lR:34,kR:96,lL:44,kL:100,aL:184,eL:50,bL:8,bz:10,by:620,bt:166,bv:0,hl:20,sq:.09},{sl:60,pl:28,lL:88,kL:104,lR:20,kR:100,nR:46,AL:46,eL:0,bL:2,xL:.3,bz:262,by:84,bt:-22,bv:4,hl:-56,z:40,sq:-.18})};
ATK.nspike={atk1:ATK.police.atk1,
  // drill straight through
  atk2:ATK.spike.atk2,
  atk3:ATK.dual.atk3};
const SECOND={
 police:{
  atk5:G=>UP(G,.40,'R'),
  // turning back-kick
  atk7:G=>{const c={sl:26,pl:10,lR:26,kR:86,lL:36,kL:84,aR:20,eR:70,bR:20,g:30,aL:44,eL:80,sq:-.09},k={lR:94,kR:2,nR:-14,oR:24,lL:-8,kL:16,nL:20,fr:1,sl:-34,pl:-20,hl:30,sy:-14,py:0,hy:14,aR:-34,bR:50,eR:26,g:-26,aL:34,bL:62,eL:54,lk:1};return[[0,{...G,yw:-14}],[.17,{...G,...c,yw:-52}],[.27,{...G,...c,yw:-58}],[.385,{...G,...k,kR:70,yw:-214,air:60,z:30}],[.47,{...G,...k,yw:-352,air:46,z:84,sq:.05}],[.60,{...G,...k,yw:-384,air:24,z:90}],[.78,{...G,yw:-366,sl:16,lL:40,kL:60,z:50}],[1,{...G,yw:-360}]]},
  // hand on the hilt, one step faster than the eye, and a long still finish
  atk9:G=>{const c={sl:44,pl:22,hl:-46,sy:54,py:20,hy:-40,aR:34,bR:-74,eR:78,g:34,aL:36,bL:-10,eL:86,lL:84,kL:118,lR:-34,kR:70,nR:52,sq:-.09,z:-30,w:20,lk:1},e={sl:34,pl:20,hl:-34,sy:-46,py:-18,hy:28,aR:126,bR:74,eR:0,g:0,xR:.28,aL:-14,eL:30,lL:96,kL:64,lR:-64,kR:4,nR:58,z:60,sq:.05,w:-30,wl:16,lk:1};return[[0,lerpP(G,{...G,...c},.6)],[.12,{...G,...c}],[.30,{...G,...c,sl:48,sq:-.11}],[.36,{...G,...e}],[.44,{...G,...e,bR:90}],[.74,{...G,...e,bR:94,z:52}],[.86,{...G,...lerpP(G,e,.4),lk:0,aR:120,g:40}],[1,G]]}},
 dozer:{
  atk5:G=>UP(G,.42,'R',{air:90,w:{sl:58,hl:-48},s:{sl:-24,hl:6}}),
  // both arms out like a helicopter
  atk6:G=>ORB(G,720,1,{aR:8,aL:8,bR:86,bL:86,eR:6,eL:6,xR:.28,xL:.28,sl:10,pl:4,hl:-24,sy:0,py:0,hy:0,lL:26,kL:46,lR:8,kR:42,oR:20,oL:20,air:16},.34,.70),
  // tear a rock out of the ground and throw it
  atk7:G=>{const d={sl:70,pl:26,hl:-62,aR:96,aL:96,eR:8,eL:8,bR:6,bL:6,lL:46,kL:96,lR:38,kR:96,sq:-.12,sy:0,py:0,hy:0,lk:1},u={sl:-14,pl:-6,hl:10,aR:178,aL:178,eR:18,eL:18,bR:4,bL:4,lL:24,kL:30,lR:-12,kR:24,sq:.07,sy:0,py:0,hy:0,rk:1,lk:1};return[[0,lerpP(G,{...G,...d},.6)],[.15,{...G,...d}],[.24,{...G,...d,rk:1}],[.40,{...G,...u}],[.50,{...G,...u,sl:-24,z:-30}],[.58,{...G,...LL,sl:50,pl:18,hl:-48,aR:148,aL:148,eR:0,eL:0,bR:2,bL:2,xR:.3,xL:.3,sy:0,py:0,hy:0,z:60,sq:-.05,rk:0,lk:1}],[.72,{...G,...LL,sl:50,pl:18,hl:-46,aR:112,aL:112,eR:8,eL:8,sy:0,py:0,z:60,lk:1}],[1,G]]},
  // thunderclap
  atk9:G=>{const o={sl:-30,pl:-10,hl:0,sy:0,py:0,hy:0,aR:-34,aL:-34,bR:82,bL:82,eR:16,eL:16,tR:0,tL:0,lL:26,kL:30,lR:-18,kR:34,oR:20,oL:20,sq:.09,z:-40,lk:1},c={...LL,sl:36,pl:14,hl:-34,sy:0,py:0,hy:0,aR:122,aL:122,bR:0,bL:0,tR:78,tL:78,eR:64,eL:64,xR:.2,xL:.2,z:70,sq:-.06,lk:1};return[[0,lerpP(G,{...G,...o},.5)],[.16,{...G,...o}],[.33,{...G,...o,aR:-46,aL:-46,sl:-34}],[.42,{...G,...c}],[.52,{...G,...c,z:78}],[.74,{...G,...c,z:70,sq:0}],[1,G]]}},
 fork:{
  // free fist: a hook from below
  atk5:G=>UP(G,.36,'L',{air:70,w:{bz:240,by:250,bt:50,bv:-40},s:{bz:150,by:220,bt:40,bv:-60}}),
  // full turn with the arm stretched out
  atk6:G=>ORB(G,360,1,{bz:372,by:168,bt:44,bv:-64,sl:14,pl:6,hl:-20,sy:0,py:0,hy:0,aL:60,bL:62,eL:40,lL:34,kL:56,lR:2,kR:44,oR:18,oL:18},.36,.62),
  // up, and down with everything
  atk7:G=>leap(G,.52,430,{...CR,bz:180,by:130,bt:20},{sl:-24,pl:-4,lR:60,kR:118,lL:70,kL:122,aL:150,bL:30,eL:40,bz:20,by:620,bt:165,bv:0,sq:.08,hl:10,lk:1},{sl:46,pl:18,lR:34,kR:82,lL:58,kL:88,oR:18,oL:18,aL:-30,bL:56,eL:30,hl:-46,bz:270,by:92,bt:-20,bv:0,sq:-.20,lk:1}),
  // dig in, tear a wave of lava out of the ground
  atk9:G=>{const u={sl:-26,pl:-10,hl:16,sy:0,py:0,hy:0,bz:30,by:640,bt:170,bv:0,aL:60,bL:40,eL:60,lL:24,kL:30,lR:-12,kR:22,sq:.08,z:-30,lk:1},d={sl:54,pl:20,hl:-50,sy:0,py:0,hy:0,bz:300,by:62,bt:-34,bv:0,aL:-20,bL:44,eL:50,lL:70,kL:98,lR:-20,kR:60,nR:30,sq:-.14,lk:1},r={sl:-30,pl:-12,hl:16,sy:0,py:0,hy:0,bz:352,by:470,bt:84,bv:0,aL:-44,bL:60,eL:36,lL:36,kL:16,lR:-28,kR:12,nR:20,air:40,z:30,sq:.12,lk:1};return[[0,lerpP(G,{...G,...u},.6)],[.12,{...G,...u}],[.19,{...G,...d}],[.33,{...G,...d,bz:262,by:44,bt:-52,sq:-.16}],[.42,{...G,...r}],[.53,{...G,...r,bz:180,by:690,bt:160,air:56}],[.76,{...G,...r,bz:180,by:680,bt:160,air:0,sq:0}],[1,G]]}},
 spike:{
  atk5:G=>UP(G,.42,'L',{air:120}),
  atk6:G=>ORB(G,360,1,{aR:90,bR:86,eR:4,xR:.25,aL:90,bL:80,eL:0,xL:.2,sl:14,pl:5,hl:-14,sy:0,py:0,hy:0,lL:40,kL:60,lR:-20,kR:40,oR:16,oL:14,cp:62,air:14},.38,.64),
  atk7:G=>jab(G,'L',[.26,.47,.70],[96,72,88]),
  // the whole body turns into a drill
  atk9:G=>{const c={sl:46,pl:22,hl:-40,sy:40,hy:-20,aL:-50,eL:90,bL:20,aR:40,eR:80,lL:66,kL:116,lR:40,kR:110,sq:-.13,z:-40,lk:1},f={pl:80,sl:8,hl:-20,sy:0,hy:0,sr:0,aL:176,eL:0,bL:2,tL:0,xL:.34,aR:6,eR:10,bR:10,lL:4,kL:6,lR:-4,kR:10,nL:70,nR:70,oL:2,oR:2,air:210,cp:20,lk:1};return[[0,lerpP(G,{...G,...c},.6)],[.14,{...G,...c,py:0}],[.26,{...G,...c,py:-30}],[.33,{...G,...f,py:200}],[.68,{...G,...f,py:1700,air:180}],[.76,{...G,sl:40,pl:16,hl:-30,lL:72,kL:92,lR:-30,kR:60,nR:40,aL:116,eL:10,aR:20,bR:40,py:1800,air:0,sq:-.14,lk:1}],[1,{...G,py:1800+(G.py||0)}]]}},
 dual:{
  atk5:G=>UP(G,.42,'R',{air:130}),
  // rocket fist
  atk6:G=>snap(G,.40,{sy:52,py:16,aL:-46,eL:104,bL:34,aR:30,eR:40,sl:-8,z:-50,lR:28,kR:56,lL:4,kL:44,sq:-.06},{...LR,sy:-52,py:-18,AL:86,eL:0,bL:-4,xL:.34,aR:0,eR:40,g:20,sl:28,pl:10,z:116,sq:.05},{z:126,sq:0}),
  atk7:G=>ORB(G,720,1,{aR:88,bR:82,eR:0,g:0,xR:.22,aL:80,bL:70,eL:10,sl:14,pl:4,hl:-14,sy:0,py:0,hy:0,lL:34,kL:52,lR:-16,kR:44,oR:16,oL:14,air:10},.32,.66),
  // high above everything, straight down
  atk9:G=>{const t={sl:-34,pl:-8,lR:40,kR:118,nR:40,lL:64,kL:112,nL:30,aR:186,aL:182,eR:30,eL:34,bR:-8,bL:-14,g:40,hl:14,sq:.08,w:26,lk:1},s={sl:62,pl:32,lL:92,kL:104,lR:-24,kR:84,nR:50,aR:150,aL:152,eR:0,eL:8,bR:-10,bL:-16,g:4,xR:.24,hl:-46,z:100,sq:-.20,w:-30,lk:1};return[[0,lerpP(G,{...G,...CR},.7)],[.12,{...G,...CR,sq:-.14}],[.34,{...G,...t,air:660}],[.46,{...G,...t,air:690}],[.54,{...G,...s,air:0}],[.60,{...G,...s,air:0,sq:-.16}],[.82,{...G,...s,sq:0}],[1,G]]}}};
SECOND.gkong={
  atk5:G=>UP(G,.42,'L',{air:90,w:{bz:240,by:240,bt:50,bv:-40},s:{bz:140,by:220,bt:40,bv:-60}}),
  // both arms out, two full turns
  atk6:G=>ORB(G,720,1,{bz:360,by:190,bt:46,bv:-76,aL:88,bL:80,eL:4,tL:0,sl:12,pl:4,hl:-22,sy:0,py:0,hy:0,lL:28,kL:46,lR:4,kR:42,oR:20,oL:20,air:14},.34,.70),
  atk7:SECOND.fork.atk7,
  // the ground itself is turned over: bucket and blade dig in, then heave
  atk9:G=>{const u={sl:-28,pl:-10,hl:14,sy:0,py:0,hy:0,bz:20,by:650,bt:172,bv:0,aL:176,bL:16,eL:26,lL:24,kL:30,lR:-12,kR:22,sq:.09,z:-30,lk:1},d={sl:62,pl:24,hl:-58,sy:0,py:0,hy:0,bz:286,by:64,bt:-34,bv:4,aL:98,bL:4,eL:0,xL:.2,lL:62,kL:100,lR:14,kR:92,nR:30,sq:-.16,lk:1},r={sl:-30,pl:-12,hl:14,sy:0,py:0,hy:0,bz:340,by:500,bt:96,bv:0,aL:150,bL:20,eL:10,lL:34,kL:18,lR:-26,kR:14,nR:20,air:50,z:30,sq:.13,lk:1};return[[0,lerpP(G,{...G,...u},.6)],[.13,{...G,...u}],[.20,{...G,...d}],[.36,{...G,...d,bz:250,by:46,bt:-54,sq:-.19}],[.45,{...G,...r}],[.56,{...G,...r,bz:190,by:690,bt:160,aL:176,air:70}],[.78,{...G,...r,bz:190,by:680,bt:160,aL:172,air:0,sq:0}],[1,G]]}};
SECOND.nspike={atk5:SECOND.police.atk5,atk6:SECOND.spike.atk7,
  // blade and drill held out, spinning
  atk7:G=>ORB(G,720,1,{aR:88,bR:80,eR:0,g:0,gz:0,bl:1,xR:.2,aL:90,bL:78,eL:0,xL:.15,sl:14,pl:4,hl:-14,sy:0,py:0,hy:0,lL:36,kL:54,lR:-18,kR:42,oR:16,oL:14,cp:62,air:12},.32,.66),
  atk9:SECOND.spike.atk9};
for(const k in SECOND)Object.assign(ATK[k]=ATK[k]||{},SECOND[k]);
const JUMP=(G,h,o)=>leap(G,.5,h,CR,{sl:-28,lR:28,kR:92,nR:38,lL:60,kL:104,nL:30,aR:176,aL:176,eR:30,eL:30,my:-90,MX:-96,sq:.08},{sl:54,pl:28,lL:88,kL:100,lR:-18,kR:76,nR:44,AR:46,AL:46,eR:0,eL:0,xR:.2,xL:.2,my:-92,MX:42,hl:-42,z:40,sq:-.16},o);
// Whatever the blow, a robot that is not in the air stands on both feet: the hip is set where both legs can reach, then knee and hip follow.
export function plant(k,o){const g=geo(k),a=o.air||0,w=1-ez((a-6)/36);if(!g||w<=0)return o;const pl=o.pl||0,L=g.L1+g.L2,Q={};let H=0;
  for(const d of['R','L']){const t=((o['l'+d]||0)-pl)/DG,s=t-(o['k'+d]||0)/DG,z=g.L1*S(t)+g.L2*S(s),h=ankle(g,0,o['n'+d]||0)[1];Q[d]=[z,h];const y=g.L1*C(t)+g.L2*C(s)+h;if(!(d==='R'&&o.fr>.5))H=Math.max(H,y)}
  H-=o.hd||0;const lim=d=>{const z=Q[d][0];return Math.sqrt(Math.max(1,(L*.996)**2-z*z))+Q[d][1]},H0=H*.80;const fr=o.fr>.5;H=Math.max(H0,Math.min(H,lim('L'),fr?1e9:lim('R')));
  for(const d of fr?['L']:['R','L']){let[z,h]=Q[d];const y=H-h,m=Math.sqrt(Math.max(0,(L*.996)**2-y*y));z=cl(z,-m,m);const[t,s]=reach(g.L1,g.L2,z,y,1);o['l'+d]=mix(o['l'+d]||0,t+pl,w);o['k'+d]=mix(o['k'+d]||0,t-s,w)}return o}
// digger arm: the pose says where the bucket hinge is (bz ahead, by above the ground), how it is tilted (bt) and which way the arm is slewed (bv); boom and stick follow by geometry
const DIG={fork:1,gkong:1.3};
export function dig(k,o){const A=DIG[k],g=A&&geo(k);if(!g||o.bz===undefined)return o;const pl=o.pl||0;let Hp=0;for(const d of['R','L']){const t=((o['l'+d]||0)-pl)/DG,s=t-(o['k'+d]||0)/DG;Hp=Math.max(Hp,g.L1*C(t)+g.L2*C(s)+ankle(g,0,o['n'+d]||0)[1])}
  const p0=pl/DG,p1=p0+(o.sl||0)/2/DG,p2=p0+(o.sl||0)/DG,z0=g.sp*S(p0)+g.ch*S(p1)+g.shy*S(p2),y0=Hp+g.sp*C(p0)+g.ch*C(p1)+g.shy*C(p2);const bd=o.bd===undefined?1:o.bd,far=[g.ua,g.fa,o.bz*A-z0,y0-o.by*A];let[t,b]=reach(...far,1);if(bd<1){const[t2,b2]=reach(...far,-1),w=(1-bd)/2;t=mix(t,t2,w);b=mix(b,b2,w)}o.aR=t+p2*DG;o.eR=b-t;o.cR=(o.bt||0)-b;o.bR=o.bb||0;o.tR=0;o.xR=0;o.vR=(o.bv||0)-(o.py||0)-(o.sy||0);return o}
const FEET=new Set(['fly','barr','mega','swarm','idle','ready','dash','brake','beam','hold','win','hit','roar','rage','wave','tell','stun']);
export function pose3(k,st,p,t,u,v,side){let o=poseRaw(k,st,p,t,u,v);if(st.startsWith('atk')||FEET.has(st))o=plant(k,o);if(o.gw!==undefined)o.g=o.gw+(o.sl||0)+(o.pl||0);if(side<0)o=flipLR(o);if((k==='spike'||k==='nspike')&&DRL.has(st))o.yL=t*1500%360;return DIG[k]?dig(k,o):o}
// ---------- the shooters: aim - fire - kick back - aim again. TWO.on = a pistol in each hand ----------
export const TWO={on:0};
const shoot=(G,hs,a,rc)=>{const A=ab({...G,...a}),R=ab({...G,...a,...rc}),K=[[0,lerpP(G,A,.45)],[hs[0]*.60,A]];hs.forEach((h,i)=>{K.push([h-.014,A],[h+.022,R]);if(i===hs.length-1)K.push([h+.17,lerpP(R,A,.75)])});K.push([1,G]);return K};
const JA=o=>TWO.on?{...o,AL:o.AR,eL:0,bL:0,tL:0,gL:0,sy:0,py:0}:o,JR=o=>TWO.on?{...o,AL:o.AR,eL:o.eR}:o;
const JAIM=o=>JA({py:-20,sy:20,hy:0,hl:-10,sl:9,pl:5,AR:89,eR:0,bR:0,tR:0,g:0,aL:70,eL:64,bL:-8,tL:10,lL:46,kL:52,lR:-32,kR:26,nR:24,w:16,wl:6,...o}),JKICK=o=>JR({AR:101,eR:14,sl:1,pl:1,z:-14,w:24,sq:-.03,...o});
ATK.jet={
  atk1:G=>shoot(G,[.28,.46,.64],JAIM(),JKICK()),
  // the muzzle sweeps from one side to the other
  atk2:G=>{const a=(y,k)=>ab({...G,...JAIM({sy:20+y,py:-20+y*.3,hy:-y*.6,AR:88,lL:40,kL:60,lR:-24,kR:44}),...(k?JKICK({AR:97}):{})});return[[0,lerpP(G,a(-46),.5)],[.18,a(-46)],[.26,a(-34)],[.28,a(-32,1)],[.38,a(-10)],[.41,a(-8,1)],[.51,a(14)],[.54,a(16,1)],[.64,a(38)],[.67,a(40,1)],[.80,a(44)],[1,G]]},
  // backflip, hangs on its engines and fires one great shot down
  atk3:G=>{const T=ab({...G,...JAIM({AR:66,sl:26,hl:-20,lL:36,kL:92,nL:30,lR:-6,kR:70,nR:44,w:30,wl:-10})});return[[0,lerpP(G,ab({...G,...CR}),.7)],[.12,ab({...G,...CR})],[.30,{...T,air:150,fl:-250,z:-40}],[.42,{...T,air:176,fl:-360,z:-50}],[.52,{...T,air:178,fl:-360,z:-50}],[.545,{...T,...ab({...G,...JAIM({AR:84,eR:22,sl:4}),lL:30,kL:80,lR:-20,kR:60}),air:186,fl:-360,z:-76}],[.70,{...T,air:150,fl:-360,z:-60}],[.84,{...G,air:0,fl:-360,kR:70,kL:74,lR:20,lL:26,sq:-.10}],[1,{...G,fl:-360}]]},
  // down on one knee, one shot through everything
  atk5:G=>shoot(G,[.50],JAIM({lL:78,kL:92,lR:-34,kR:88,nR:58,sl:12,z:20,AR:89}),JKICK({AR:116,eR:26,sl:-12,pl:-6,z:-34})),
  // arms wide, spinning
  atk6:G=>{const o={aR:88,eR:0,bR:74,g:0,aL:88,eL:0,bL:74,gL:0,sl:4,py:0,sy:0,hy:0,w:-20,lk:1,air:40};return[[0,{...G,yw:-20}],[.16,{...G,yw:-60,sl:18,kR:70,kL:70,lR:22,lL:26,sq:-.09,aR:40,aL:40}],[.26,{...G,...o,yw:0}],[.72,{...G,...o,yw:700}],[.86,{...G,yw:716,sl:12,kR:50,kL:54,lR:10,lL:16,sq:-.05}],[1,{...G,yw:720}]]},
  // wings open, missiles leave
  atk7:G=>shoot(G,[.40,.54],{py:-8,sy:8,hy:0,sl:26,pl:12,hl:-34,aR:-34,eR:24,bR:44,g:0,aL:-34,eL:24,bL:44,lL:52,kL:76,lR:-24,kR:52,nR:30,w:44,wl:-26,z:14},{sl:6,pl:2,w:58,z:-22,sq:-.04}),
  // flat over the enemies, bombs away
  atk9:G=>{const F={...G,py:0,sy:0,hy:0,pl:52,sl:34,hl:-70,lL:4,kL:10,nL:60,lR:-6,kR:8,nR:60,oR:5,oL:5,aR:-30,eR:8,bR:24,g:0,aL:-30,eL:8,bL:24,w:-26,wl:-20,lk:1};return[[0,lerpP(G,ab({...G,...CR}),.7)],[.14,ab({...G,...CR})],[.28,{...F,air:210,pl:20}],[.36,{...F,air:236}],[.74,{...F,air:236}],[.88,{...G,air:0,sl:26,kR:84,kL:88,lR:26,lL:30,sq:-.13}],[1,G]]}};
const TA=o=>({py:-12,sy:12,hy:0,sl:3,pl:4,hl:-4,sr:0,gw:0,aR:46,eR:116,bR:22,tR:-10,aL:62,eL:58,bL:-6,tL:10,lL:36,kL:44,lR:-28,kR:22,nR:18,...o}),TR=o=>({gk:-74,gw:15,sl:-13,pl:-5,z:-28,aR:34,kL:58,sq:-.05,hl:8,...o});
ATK.panzer={
  atk1:G=>shoot(G,[.36],TA(),TR()),
  atk2:G=>shoot(G,[.30,.58],TA({lL:44,kL:60}),TR({gk:-60})),
  // barrel to the sky: a shell that comes down from above
  atk3:G=>shoot(G,[.44],TA({gw:50,sl:-9,pl:0,hl:-14,lL:30,kL:70,lR:-14,kR:66,aR:60,eR:104}),TR({gw:58,sl:-20,z:-12,kL:96,kR:92,sq:-.13})),
  // the left fist: plates, tracks and all the weight behind it
  atk5:G=>snap(G,.42,{sy:58,py:20,aL:10,eL:84,bL:72,sl:12,aR:46,eR:116,gw:0,lR:18,kR:54,z:-14,sq:-.07},{...LR,sy:-54,py:-20,AL:84,eL:0,bL:-8,xL:.26,sl:26,pl:10,aR:46,eR:116,gw:0,z:84,sq:.05},{sy:-72,z:92,sq:0}),
  atk6:G=>shoot(G,[.24,.42,.60],TA({lL:50,kL:74,lR:-34,kR:54}),TR({gk:-50,gw:9,z:-16})),
  // on one knee, everything in one shot
  atk7:G=>shoot(G,[.52],TA({lL:78,kL:92,lR:-34,kR:90,nR:58,sl:8,gw:0}),TR({gk:-120,gw:26,sl:-24,z:-52,sq:-.09})),
  atk9:G=>{const A=TA({lL:78,kL:92,lR:-34,kR:90,nR:58,sl:6,gw:22}),R=TR({gk:-80,gw:34,lL:78,kL:96,lR:-34,kR:92,nR:58});return shoot(G,[.26,.38,.50,.62,.74],A,R)}};
const SA=o=>({py:0,sy:0,hy:0,sl:5,pl:4,hl:-6,gw:0,aR:-14,eR:74,bR:40,tR:20,aL:-14,eL:74,bL:40,tL:20,lL:38,kL:46,lR:-30,kR:24,nR:18,w:12,wl:4,...o}),SR=o=>({gk:-84,gw:12,sl:-14,pl:-5,z:-30,kL:60,sq:-.05,w:26,hl:8,...o});
ATK.sky={
  atk1:G=>shoot(G,[.36],SA(),SR()),
  atk2:G=>snap(G,.42,{sy:-58,py:-20,aR:14,eR:86,bR:70,sl:14,gw:0,lL:20,kL:56,z:-14,sq:-.07},{...LL,sy:52,py:20,AR:84,eR:0,bR:-8,xR:.30,sl:28,pl:12,gw:0,z:96,sq:.05,w:-16},{sy:70,z:104,sq:0}),
  atk3:G=>leap(G,.5,380,{...CR,gw:0},{sl:-22,lR:30,kR:92,nR:36,lL:52,kL:104,nL:30,aR:150,aL:150,eR:40,eL:40,bR:30,bL:30,gw:20,w:30,wl:-20,sq:.08},{sl:40,pl:22,lL:88,kL:100,lR:-14,kR:78,nR:44,AR:40,AL:40,eR:6,eL:6,bR:30,bL:30,gw:-6,hl:-40,z:40,sq:-.15,w:-20,wl:26},{fl:360}),
  atk5:G=>shoot(G,[.30,.44,.58],SA({sl:22,pl:12,hl:-30,w:42,wl:-22,aR:-34,aL:-34,eR:30,eL:30}),SR({gk:0,gw:0,w:54,sl:8})),
  // both cannons burn a line across the field
  atk6:G=>{const a=y=>({...G,...SA({sy:y,py:y*.35,hy:-y*.4,gk:-40,sl:-4,aR:60,aL:60,eR:60,eL:60,bR:10,bL:10})});return[[0,lerpP(G,a(-52),.5)],[.22,a(-54)],[.30,a(-48)],[.70,a(48)],[.80,a(52)],[1,G]]},
  atk7:G=>shoot(G,[.52],SA({lL:78,kL:92,lR:-34,kR:90,nR:58,sl:10}),SR({gk:-130,gw:22,sl:-24,z:-54,sq:-.09})),
  // finger to the sky: the satellite answers
  atk9:G=>{const U={...G,py:0,sy:0,hy:0,sl:-14,pl:-4,hl:-24,aR:176,eR:0,bR:6,tR:0,aL:-20,eL:88,bL:44,tL:50,lL:12,kL:10,lR:-12,kR:8,oR:18,oL:18,gw:60,w:30};return[[0,lerpP(G,ab({...G,...CR}),.6)],[.12,ab({...G,...CR,gw:0})],[.28,{...U,sq:.06}],[.40,U],[.80,U],[1,G]]}};
const DRL=new Set(['drill','atk2','atk7','atk9','atk6']);
function poseRaw(k,st,p,t,u,v,combo){const G=guard(k,t),A=ATK[k];if(A&&A[st])return seq(p,A[st](G));
  switch(st){
    case'idle':return stand(k,t);
    case'ready':return G;
    case'run':return runPose(k,u,v);
    case'dash':if(k==='jet')return{...G,pl:54,sl:30,hl:-64,py:0,sy:0,hy:0,lL:2,kL:12,nL:60,lR:-10,kR:6,nR:60,oR:5,oL:5,aR:-28,eR:8,bR:22,g:0,aL:-28,eL:8,bL:22,w:-28,wl:-22,air:62+5*S(t*40),cp:78,z:0,sq:.02};
      if(k==='panzer'||k==='sky')return{...G,sl:30,pl:20,hl:-40,py:-6,sy:6,hy:0,lL:70,kL:96,oL:10,lR:-34,kR:34,nR:30,oR:14,...(k==='sky'?{aR:-40,aL:-40,eR:20,eL:20,bR:26,bL:26,w:-20,wl:-14,air:40}:{aR:46,eR:116,aL:80,eL:70,bL:8,air:8+6*S(t*50)}),gw:0,sq:.02};
      if(k==='police')return skate(G,p,t);if(k==='nspike')return{...skate(G,p,t),aL:96,eL:2,bL:-6,yL:t*1400};if(k==='gkong')return{...G,sl:36,pl:22,hl:-48,py:-8,sy:14,hy:-6,lL:70,kL:92,oL:10,lR:-34,kR:34,nR:30,oR:14,bz:270,by:210,bt:46,bv:-14,aL:88,eL:20,bL:-4,tL:0,wr:14,air:8+6*S(t*50),sq:.02};
      if(k==='fork')return{...G,sl:34,pl:22,hl:-46,py:-8,sy:14,hy:-6,lL:70,kL:92,oL:10,lR:-34,kR:34,nR:30,oR:14,aL:-30,eL:60,bL:44,tL:0,bz:292,by:196,bt:46,bv:0,air:8+6*S(t*50),sq:.02};
      return{...G,sl:k==='dozer'?56:42,pl:30,hl:-56,lL:82,kL:98,nL:6,oL:4,lR:-50,kR:28,nR:58,oR:4,aR:k==='dozer'?96:-74,aL:k==='dozer'?96:-66,xR:k==='dozer'?.2:0,xL:k==='dozer'?.2:0,eR:14,eL:14,bR:16,bL:16,tR:0,tL:0,py:-6,sy:8,w:-30,wl:16,air:40,cp:78,my:0,g:-20,sq:.05};
    case'brake':{const e=1-ez(p);return lerpP(G,{...G,lL:62,kL:22,nL:-22,lR:-4,kR:82,nR:24,sl:-26,pl:-16,hl:20,aR:58,aL:-40,eR:50,bR:48,bL:56,w:28,wl:22,cp:-16,my:20,sq:-.05,z:20},e)}
    case'leap':return seq(p,(ATK[k].atk3||ATK.dozer.atk3)(G));
    case'fly':{const e=ez(p*7)*(1-ez((p-.86)*8)),f=k==='jet'?ATK.jet.atk9(G)[4][1]:{...G,sl:30,pl:34,hl:-52,py:0,sy:0,hy:0,lL:8,kL:14,lR:-12,kR:10,nR:40,nL:40,aR:-40,aL:-40,eR:20,eL:20,bR:26,bL:26,w:-20,wl:-14,gw:0,sq:.02};return lerpP(G,{...f,air:210+9*S(t*8),pr:9*S(t*4.5)},e)}
    case'beam':return seq(p,[[0,{...G,sl:22,aR:30,aL:30,kR:50,kL:54}],[.15,{...G,py:0,sy:0,hy:0,sl:-22,pl:-6,aR:-62,aL:-62,bR:48,bL:48,eR:24,eL:24,tR:0,tL:0,lL:36,kL:60,lR:-36,kR:30,nR:22,oR:22,oL:22,z:-40,w:34,wl:-14,g:-20}],[.9,{...G,py:0,sy:0,hy:0,sl:-14,pl:-4,aR:-56,aL:-56,bR:44,bL:44,eR:28,eL:28,tR:0,tL:0,lL:36,kL:64,lR:-36,kR:34,nR:22,oR:22,oL:22,z:-64,w:28,wl:-10,g:-20}],[1,G]]);
    case'spin':{const e=S(Math.min(1,p*1.12)*PI)**.6;return{...G,py:0,sy:0,hy:0,sl:4,lR:mix(0,40,e),kR:mix(20,80,e),oR:20,lL:-4,kL:12,nL:26*e,aR:mix(G.aR,88,e),aL:mix(G.aL,88,e),bR:84*e,bL:84*e,eR:2,eL:2,g:mix(G.g,0,e),xR:.2*e,air:96*e,w:-24,yw:ez(Math.min(1,p*1.05))*1800}}
    case'quake':if(DIG[k])return seq(p,leap(G,.5,330,{...CR,bz:180,by:130,bt:20},{sl:-26,pl:-4,lR:40,kR:104,lL:64,kL:116,aL:140,bL:34,eL:40,bz:10,by:640,bt:170,bv:0,sq:.08,hl:12},{sl:54,pl:22,lL:84,kL:104,lR:-14,kR:80,nR:40,aL:-34,bL:56,eL:30,hl:-48,bz:290,by:70,bt:-26,bv:0,z:40,sq:-.17}));return seq(p,JUMP(G,420,{fl:360}));
    case'charge':{const q=runPose(k,u,1);if(DIG[k])return{...q,sl:34,pl:14,hl:-42,sy:q.sy*.3,bz:300,by:118+8*S(t*40),bt:18,bv:0,aL:70,eL:80,bL:14};return{...q,sl:46,pl:16,hl:-46,aR:84,aL:78,eR:70,eL:74,bR:6,bL:6,tR:30,tL:30,sy:q.sy*.35,my:-90,mz:-18}}
    case'drill':{const q=runPose(k,u,1);return{...q,sl:42,pl:18,hl:-46,aL:94,eL:0,bL:-2,tL:0,xL:.25,aR:-60,eR:30,bR:30,sy:-34,cp:70}}
    case'strafe':{const f=ATK.jet.atk9(G)[4][1],e=ez(p*6)*(1-ez((p-.86)*8));return lerpP(G,{...f,air:200+8*S(t*9),pr:10*S(t*5)},e)}
    case'swarm':return seq(p,[...ATK[k][k==='sky'?'atk5':'atk7'](G).slice(0,-1).map(([a,o])=>[a*.75,o]),[.86,ATK[k][k==='sky'?'atk5':'atk7'](G)[1][1]],[1,G]]);
    case'barr':{const a=TA({gw:58,sl:-8,pl:0,hl:-16,lL:34,kL:74,lR:-16,kR:70,aR:62,eR:102}),n=p*7%1,k1=p>.1&&p<.86?kf(n,[[0,1],[.25,0],[1,0]]):0,e=ez(p*7)*(1-ez((p-.88)*9));return lerpP(G,{...G,...a,gk:-80*k1,sl:-8-8*k1,sq:-.08*k1,gw:58+6*k1},e)}
    case'mega':{const q=ATK.sky.atk7(G);return p<.40?lerpP(G,{...q[1][1],gk:-50*ez(p*3)+3*S(t*60)},ez(p*5)):seq(mix(.52,1,(p-.40)/.60),q)}
    // six pile-driver blows, left and right in turn
    case'rage':{const n=p*6,i=Math.min(5,Math.floor(n)),f=n-i,R=i%2===0,up=kf(f,[[0,.35],[.34,1],[.5,1],[.66,-.12],[1,.35]]),d=R?1:-1,a=x=>mix(46,186,x),o={...G,sl:mix(60,8,Math.max(0,up)),pl:18,hl:-46,py:0,lL:52,kL:84,lR:44,kR:88,nR:16,oR:26,oL:26,sq:up<0?-.16:.05*up,sy:mix(34,-40,Math.max(0,up))*d,air:up>.6?40:0};o['a'+(R?'R':'L')]=a(up);o['e'+(R?'R':'L')]=up>0?46*up:0;o['x'+(R?'R':'L')]=up<0?.34:0;o['b'+(R?'R':'L')]=6;o['a'+(R?'L':'R')]=40;o['e'+(R?'L':'R')]=24;return o}
    // stand tall, beat the chest, roar
    case'roar':{const e=ez(p*7)*(1-ez((p-.88)*8)),r=ez((p-.60)*14),n=S(p*TAU*7.5);return lerpP(G,{...G,sl:-20-10*r,pl:-6,hl:-30-14*r,hy:0,sy:9*n*(1-r),py:0,lR:-8,lL:8,kR:12,kL:12,oR:20,oL:20,aR:mix(62+26*n,44,r),aL:mix(62-26*n,44,r),bR:mix(10,96,r),bL:mix(10,96,r),eR:mix(116,30,r),eL:mix(116,30,r),tR:mix(56,0,r),tL:mix(56,0,r),sq:.05+.03*Math.abs(n)+.05*r,cp:10},e)}
    case'nova':{const e=ez(p*5)*(1-ez((p-.9)*10)),b=p>.7?1:0;return{...G,py:0,sy:0,hy:0,air:150*e,sl:b?20:-20,aR:b?70:62,aL:b?70:62,bR:b?100:52,bL:b?100:52,eR:b?0:84,eL:b?0:84,xR:b?.2:0,xL:b?.2:0,lR:b?-10:40,lL:b?10:52,kR:b?20:90,kL:b?30:100,nR:36,nL:40,hl:b?-14:18,cp:20+22*S(t*14),sq:b?.08:-.06}}
    case'wave':return seq(p,ATK.dual.atk2(G));
    case'water':return seq(p,JUMP(G,340,{fl:360}));
    case'hold':return{...G,py:0,sy:0,hy:0,aR:178,eR:2,bR:4,g:2,aL:-14,eL:92,bL:44,sl:-14,lL:14,lR:-14,oR:18,oL:18,w:22};
    case'hit':{const e=1-ez(p);return lerpP(G,{...G,sl:-38,pl:-16,hl:-28,aR:60,aL:44,bR:70,bL:70,lL:46,kL:34,lR:-20,kR:52,z:-70,w:26,cp:-14,sq:-.05},e)}
    case'down':if(DIG[k])G.bz=170,G.by=90,G.bt=-30;return seq(Math.min(1,p*1.5),[[0,{...G,sl:-34,aR:60,aL:60,bR:70,bL:70,air:60}],[.32,{...G,sl:24,pl:4,hl:28,lR:18,kR:96,nR:40,lL:22,kL:98,nL:40,aR:-6,aL:0,eR:20,eL:20,sq:-.08}],[.52,{...G,sl:28,pl:6,hl:34,lR:4,kR:94,nR:80,lL:4,kL:94,nL:80,aR:14,aL:14,eR:14,eL:14}],[1,{...G,sl:10,pl:78,hl:14,lR:2,kR:8,nR:70,lL:4,kL:10,nL:70,aR:62,aL:130,eR:30,eL:30,bR:44,bL:30,oR:8,oL:12}]]);
    case'win':if(DIG[k]){const e=ez(Math.min(1,p*(p<.02?0:3))+(p<.02?ez(p*60):0)),b=S(t*3);return lerpP(G,{...G,py:0,sy:0,hy:0,sl:-10,pl:0,lL:10,lR:-10,kL:6,kR:6,oR:18,oL:18,bz:70,by:640+16*b,bt:150+8*b,bv:-10,aL:-20,bL:46,eL:92,tL:56,hl:-6,sq:.03*Math.abs(b)},e)}{const e=ez(Math.min(1,p*(p<.02?0:3))+(p<.02?ez(p*60):0)),b=S(t*3);const q=k==='dozer'?{aR:166+8*S(t*7),aL:166-8*S(t*7),eR:20,eL:20,bR:20,bL:20,hl:-20}:{aR:172,eR:10+6*b,bR:14,tR:0,g:6,aL:-14,eL:96,bL:48};return lerpP(G,{...G,py:0,sy:0,hy:0,...q,sl:-9,pl:0,lL:12,lR:-12,kL:10,kR:10,oR:16,oL:16,w:20+4*b,sq:.03*Math.abs(b)},e)}
  }
  return G}
// the police car's own dash: down on the wheels, one leg carving out to the side, blade trailing over the ground
const skate=(G,p,t)=>{const j=S(t*46)*1.2;return{...G,wd:1,pl:26,sl:30+j,hl:-44,hy:6,py:-10,sy:-24,pr:-9,sr:-8,lL:88,kL:108,oL:4,uL:0,nL:0,lR:-6,kR:22,oR:46,uR:10,nR:0,aR:16,eR:4,bR:40,tR:0,g:-12,gz:-6,bl:1,aL:66,eL:92,bL:22,tL:0,w:-26,wl:-20,air:34,cp:80,sq:0}};
const LOW=['lR','lL','kR','kL','nR','nL','oR','oL','uR','uL','pl','pr'];
const yawOf=a=>Math.atan2(C(a),S(a));
export class Ctl{constructor(k){this.k=k;this.cur=null;this.key='';this.b=1;this.u=0;this.yaw=.9;this.t=0;this.pst='idle';this.brk=9;this.mv=0;this.tw=0;this.sp={w:[0,0],my:[0,0],cp:[0,0]};this.back=0;this.trail=[];this.side=0;this.va=0;this.acc=0;this.bank=0;this.cheat=0;this.rt=1;this.op=1;this.gz=0;this.tn=0}
  // o: {st,p,combo,moving speed 0..1.5, move angle, aim angle, scale, place}
  step(dt,o){this.t+=dt;const k=this.k,run=o.v>.12,atk=o.st.startsWith('atk')||o.st==='beam'||o.st==='wave'||o.st==='rage';let st=o.st,p=o.p;
    if(st==='idle'&&this.pst==='run'&&this.fast>.5)this.brk=0;if(st!=='idle')this.brk=9;this.fast=run&&st==='run'?o.v:(st==='idle'?this.fast:0);if(st==='idle'&&this.brk<.34){st='brake';p=this.brk/.34;this.brk+=dt}
    let want,tw=0;const mvA=atk&&run;if(o.st==='win'||o.st==='hold'||o.st==='roar'){want=0;this.back=0}else if(mvA){const f=yawOf(o.move);let d=wrap(yawOf(o.aim)-f);const bk=Math.abs(d)>(this.back?1.45:1.9);this.back=bk?1:0;want=bk?wrap(f+PI):f;tw=cl(wrap(yawOf(o.aim)-want),-1.2,1.2)}else{this.back=0;want=o.st==='down'?this.yaw:yawOf(run&&!atk&&o.st==='run'?o.move:o.aim)}
    // standing still: eyes first, the body follows only when the enemy is far to the side
    let gz=0;const still=st==='idle'||st==='brake';if(still&&!atk){if(o.gaze!==undefined){const yg=yawOf(o.gaze),d=wrap(yg-this.yaw);if(Math.abs(d)>.95)this.tn=1;else if(Math.abs(d)<.2)this.tn=0;want=this.tn?yg:this.yaw;gz=cl(d*57.3,-62,62)}else{want=this.yaw;this.tn=0}}else this.tn=0;this.gz+=(gz-this.gz)*(1-Math.exp(-(gz?8:14)*dt));this.rt=still?this.rt+dt:st==='run'?1:0
    const y0=this.yaw;let d=wrap(want-this.yaw);const rate=(o.st==='dash'?34:atk?22:still&&!atk?8:14);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-17*dt,17*dt));const vy=dt>0?wrap(this.yaw-y0)/dt:0;this.tw+=(tw-this.tw)*(1-Math.exp(-18*dt));
    const H=M3[k]?M3[k].H:1000,vv=Math.min(1,o.v);this.u+=dt*(o.st==='charge'||o.st==='drill'?2.2:o.pxs/(strideOf(k,vv)*o.h||200))*(this.back?-1:1);
    this.op+=(sideOf(this.yaw)-this.op)*(1-Math.exp(-13*dt));let q;if(still&&!atk&&st==='idle'){const w=ez((this.rt-.14)/.40),both=x=>{const a=this.op;return a>.98?pose3(k,x,0,this.t,0,0,1):a<-.98?pose3(k,x,0,this.t,0,0,-1):lerpP(pose3(k,x,0,this.t,0,0,1),pose3(k,x,0,this.t,0,0,-1),(1-a)/2)};q=w>=1?both('idle'):w<=0?both('ready'):lerpP(both('ready'),both('idle'),w)}else q=pose3(k,st,p,this.t,this.u,vv);this.mv+=((mvA&&!(q.air>60)&&!(q.lk>.5)?1:0)-this.mv)*(1-Math.exp(-16*dt));
    if(this.mv>.01&&st!=='brake'){const r=runPose(k,this.u,vv);const w=this.mv;for(const n of LOW)q[n]=mix(q[n]||0,r[n]||0,w);q.air=mix(q.air||0,r.air||0,w);q.py=mix(q.py||0,r.py,w);q.z=(q.z||0)*(1-w);q.sy=(q.sy||0)+this.tw*57.3*w;q.hy=(q.hy||0)*(1-.5*w)}
    q.yw=w180(q.yw||0);q.fl=w180(q.fl||0);if(q.py>180||q.py<-180)q.py=w180(q.py);
    // glide from whatever was on screen into the new motion
    const key=st+(o.combo||0);if(key!==this.key){this.from=this.cur;this.b=this.from?0:1;this.dur=st==='run'?.13:st==='brake'?.08:st==='idle'?.18:st==='hit'||st==='dash'?.05:o.st.startsWith('atk')?.085:.09;this.key=key}
    if(this.b<1){this.b=Math.min(1,this.b+dt/this.dur);const e=ez(this.b),f=this.from,z={};for(const n in f)if(n==='yw'||n==='fl'||n==='py')z[n]=(q[n]||0)+w180(f[n]-(q[n]||0))*(1-e);else z[n]=mix(f[n],q[n]||0,e);for(const n in q)if(!(n in f))z[n]=q[n]*e;q=z}
    this.cur=q;this.pst=o.st;
    const out={...q};if(Math.abs(this.gz)>.5){out.hy=(out.hy||0)+this.gz*.74;out.sy=(out.sy||0)+this.gz*.24}
    // weight: lean into speeding up, sit back when slowing down, bank into a turn
    const a0=dt>0?(o.v-this.va)/dt:0;this.va=o.v;const free=o.st==='run'||o.st==='idle';this.acc+=(cl(a0*2.6,-13,13)*(free?1:0)-this.acc)*(1-Math.exp(-9*dt));this.bank+=(cl(-vy*2.1,-15,15)*(run?1:.25)*(free||mvA?1:0)-this.bank)*(1-Math.exp(-12*dt));out.pl=(out.pl||0)+this.acc;out.sl=(out.sl||0)+this.acc*.6;out.pr=(out.pr||0)+this.bank;out.sr=(out.sr||0)+this.bank*.5;out.hl=(out.hl||0)-this.acc;
    const spg=(n,f,s,c)=>{const v=this.sp[n];const h=Math.min(dt,.033);v[1]+=(f-v[0]*s-v[1]*c)*h;v[0]+=v[1]*h;return v[0]};const lift=(q.air||0)-(this.air||0);this.air=q.air||0;
    out.wl=(q.wl||0)+cl(spg('w',-lift/(dt||.016)*.05*(1000/H)-vy*12,200,13),-30,30);out.w=(q.w||0)+cl(this.sp.w[0]*.5,-14,14);out.my=(q.my||0)+cl(spg('my',-vy*520,130,11),-50,50);out.cp=(q.cp||0)+cl(spg('cp',-lift/(dt||.016)*.3,100,9),-30,50);out.cz=cl(-vy*4,-30,30);
    out.cp=cl(out.cp,-8,Math.max(0,64-(out.sl||0)-(out.pl||0)));
    // legs keep the true heading; chest and face turn a little to the viewer when seen from the side, and a blow never shows the wrong side
    if(!out.yw){const Y=this.yaw*57.2958,a=Math.abs(Y),sg=Y<0?-1:1;if(a>104)this.side=1;else if(a<88)this.side=0;const ch=-sg*24*S(this.yaw)**2;this.cheat+=(ch-this.cheat)*(1-Math.exp(-14*dt));out.sy=(out.sy||0)+this.cheat*.8;out.hy=(out.hy||0)+this.cheat*.7;
      const E=((Y+(out.py||0)+out.sy+540)%360)-180,e=Math.abs(E);if(!this.side){if(e>86)out.sy-=(e-86)*.8*Math.sign(E)}else if(e<94)out.sy+=(94-e)*.8*(E<0?-1:1)}
    const prev=this.out,py=this.dy2;this.out=out;this.dy=(out.yw||0)*PI/180;this.dy2=this.yaw+this.dy;
    // blade path, sampled between pictures so a fast cut stays a clean arc
    const T=TIPW[k]!==undefined?TIPW[k]:TIP[k],fast=atk||o.st==='spin'||o.st==='dash'||o.st==='water';for(const a of this.trail)a.t+=dt;this.trail=this.trail.filter(a=>a.t<.13);
    if(T&&fast&&o.sw!==false&&prev&&o.s&&M3[k]){const N=10,yy=wrap(this.dy2-py);for(let i=1;i<=N;i++){const e=i/N,z={};for(const n in out)z[n]=n==='yw'||n==='fl'||n==='py'?(prev[n]||0)+w180((out[n]||0)-(prev[n]||0))*e:mix(prev[n]||0,out[n]||0,e);const P=points3(k,z,py+yy*e,o.s,T[0],[T[1],T[2]]);const L=this.trail[this.trail.length-1],d=L?Math.hypot(P[1][0]-L.b[0],P[1][1]-L.b[1]):0;this.trail.push({a:P[0],b:P[1],t:dt*(1-e),v:d/(dt/N||.003),x:o.x,y:o.y})}}
    return this}
  snap(){return{k:this.k,p:this.out,y:this.dy2}}
  add(s,q,o){return this.out?add3(this.k,this.out,this.dy2,s,q,o):null}}
const YAW6=[0,52,128,180,-128,-52];
const BD=[[-32,32],[28,104],[96,156],[150,210]];
const sector=(d,cur)=>{const a=Math.abs(d),s=d<0?-1:1;if(cur!==null){const c=cur>3?cur-6:cur,A=Math.abs(c),b=BD[A];if((c===0||A===3||Math.sign(c)===s)&&a>=b[0]-5&&a<=b[1]+5)return cur}const q=a<30?0:a<100?1:a<153?2:3;return((q*s%6)+6)%6};
export class Turn{constructor(a){this.sec=0;this.yaw=null;this.want(a);this.yaw=this.t}
  want(a){this.sec=sector(wrap(Math.atan2(C(a),S(a)))*180/PI,this.yaw===null?null:this.sec);this.t=YAW6[this.sec]*PI/180}
  step(dt,rate=11){const d=wrap(this.t-this.yaw);this.yaw=wrap(this.yaw+cl(d*(1-Math.exp(-rate*dt)),-11*dt,11*dt));const y=this.yaw*180/PI,a=Math.abs(y);if(a<90){this.mir=y>0;this.rot=(y-(y>0?52:-52))*.55*PI/180}else{this.mir=y<0;this.rot=(180+(y<0?y+128:y-128)*.55)*PI/180}}}
export function bossPose(st,p,t,u,mv){const G=guard('spike',t),A=ATK.spike,e=ez(Math.min(1,p));const B=o=>lerpP(G,{...G,...o},e);
  switch(st){case'move':return mv?runPose('spike',u,.7):G;case'tdrill':return B(A.atk2(G)[2][1]);case'drill':return pose3('spike','drill',p,t,u,1);case'tclaw':return B(A.atk1(G)[2][1]);case'claw':return seq(p,[[0,A.atk1(G)[2][1]],[.22,A.atk1(G)[3][1]],[.5,A.atk1(G)[4][1]],[1,G]]);
    case'tslam':case'cast':return B({...G,sl:-22,pl:-4,aR:162,aL:162,bR:36,bL:36,eR:30,eL:20,hl:14,lR:-10,lL:10,oR:20,oL:20,sq:.04});case'slam':return{...seq(.11+p*.38,JUMP(G,0)),fl:w180(ez(p*1.1)*360),air:1000*S(Math.min(1,p)*PI)*.9};
    case'stun':return{...G,sl:34,pl:6,hl:30,lL:62,kL:92,lR:-8,kR:86,nR:60,aR:10,aL:14,bR:20,bL:20};case'dead':return pose3('spike','down',Math.min(1,p),t,u,1)}
  return G}
