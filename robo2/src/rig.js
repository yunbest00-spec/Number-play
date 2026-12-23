import {vq} from './p3d.js';
import RIGS from './rigs.json';
export const IMG={};
export {RIGS};
const BASE={dual:-1,boss:-1,mantis:-1,scorp:-1,rhino:-1};
const rigOf=n=>RIGS[n]||RIGS[n.replace(/[23]$/,'')];
export const baseFlip=n=>BASE[n.replace(/[23]$/,'')]||1;
{const Z={thB:-1,shB:-2,ftB:-3,thF:-4,shF:-5,ftF:-6};for(const q of RIGS.pol.p)if(q[0]in Z)q[2]=Z[q[0]]}
const FAR={pol:['thF','shF','ftF','upR','foR']};
function shade(k){const f=FAR[k];if(!f)return;const im=IMG[k],c=document.createElement('canvas');c.width=im.width;c.height=im.height;const x=c.getContext('2d');x.drawImage(im,0,0);x.globalCompositeOperation='source-atop';x.fillStyle='rgba(12,16,52,.26)';for(const q of RIGS[k].p)if(f.includes(q[0]))x.fillRect(q[3],q[4],q[5],q[6]);IMG[k]=c}
for(const k in RIGS){const r=RIGS[k];r.idx={};r.p.forEach((q,i)=>r.idx[q[0]]=i);r.ord=[];
  // parents before children
  const done=new Set();const add=q=>{if(done.has(q[0]))return;if(q[1])add(r.p[r.idx[q[1]]]);done.add(q[0]);r.ord.push(q)};r.p.forEach(add);
  r.zs=[...r.p].sort((a,b)=>a[2]-b[2]);}
const M={};
// pose: {part:angle|[angle,dx,dy], _:{x,y,r,sx,sy}}  — pixels are source pixels, y down, origin at feet
export function drawRig(c,name,pose,flip,s,alpha=1,glow=0,tintFn){
  const r=rigOf(name),im=IMG[name];if(!im||!r)return;
  const o=pose._||{};const f=flip*baseFlip(name);
  c.save();c.scale(s*(f<0?-1:1),s);
  if(o.x||o.y)c.translate((o.x||0)*(f*flip<0?-1:1),o.y||0);
  if(o.r)c.rotate(o.r*(f*flip<0?-1:1));
  if(o.cy){c.translate(0,-o.cy);c.rotate((o.cr||0)*(f*flip<0?-1:1));c.translate(0,o.cy)}
  c.scale(o.sx||1,o.sy||1);
  for(const q of r.ord){let p=pose[q[0]],a=0,dx=0,dy=0;if(p!==undefined){if(typeof p==='number')a=p;else{a=p[0];dx=p[1]||0;dy=p[2]||0}}
    const m=M[q[0]]||(M[q[0]]=[1,0,0,1,0,0]);const co=Math.cos(a),si=Math.sin(a);
    if(!q[1]){m[0]=co;m[1]=si;m[2]=-si;m[3]=co;m[4]=dx;m[5]=dy}
    else{const P=M[q[1]],tx=q[9]+dx,ty=q[10]+dy;
      m[4]=P[0]*tx+P[2]*ty+P[4];m[5]=P[1]*tx+P[3]*ty+P[5];
      m[0]=P[0]*co+P[2]*si;m[1]=P[1]*co+P[3]*si;m[2]=-P[0]*si+P[2]*co;m[3]=-P[1]*si+P[3]*co}}
  const V=pose.$v,GL=pose.$g;const pass=(k)=>{for(const q of r.zs){let av=1;if(V&&V[q[0]]!==undefined){av=V[q[0]];if(av<=0)continue}if(k&&GL){av*=GL[q[0]]||0;if(av<=0)continue}const m=M[q[0]];c.save();if(av<1)c.globalAlpha*=av;c.transform(m[0],m[1],m[2],m[3],m[4],m[5]);c.drawImage(im,q[3],q[4],q[5],q[6],q[7],q[8],q[5],q[6]);c.restore()}};
  if(alpha<1)c.globalAlpha*=alpha;
  pass();
  if(GL){c.globalCompositeOperation='lighter';pass(1);pass(1);c.globalCompositeOperation='source-over'}
  if(glow>0){c.globalCompositeOperation='lighter';c.globalAlpha=Math.min(1,glow)*alpha;pass();}
  c.restore();
}
export function load(names,base,cb){let n=0;return Promise.all(names.map(k=>new Promise(res=>{const i=new Image();i.onload=()=>{IMG[k]=i;n++;cb&&cb(n/names.length);(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>{shade(k);res()})};i.onerror=()=>{n++;res()};i.src=base+vq(k+'.webp')})))}
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2;
export const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
export const outB=t=>{t=Math.min(1,Math.max(0,t))-1;return 1+2.7*t*t*t+1.7*t*t};
const seg=(p,a,b)=>ease((p-a)/(b-a));
const mix=(a,b,t)=>a+(b-a)*t;
const kf=(p,...k)=>{ // k: [t,v]... monotone cubic: speed carries through the keys, no stop at each one, no overshoot
  const n=k.length-1;if(p<=k[0][0])return k[0][1];if(p>=k[n][0])return k[n][1];let i=0;while(p>k[i+1][0])i++;
  const sl=j=>(k[j+1][1]-k[j][1])/(k[j+1][0]-k[j][0]),tn=j=>{if(j===0||j===n)return 0;const a=sl(j-1),b=sl(j);return a*b<=0?0:2*a*b/(a+b)};
  const w=k[i+1][0]-k[i][0],t=(p-k[i][0])/w,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*k[i][1]+(t3-2*t2+t)*w*tn(i)+(-2*t3+3*t2)*k[i+1][1]+(t3-t2)*w*tn(i+1)};
// ---- police: every pose is written as absolute limb angles (deg, 0 = down, + = forward) on ONE rig, so any two poses blend
const A0={upL:-73,foL:-25,upR:98,foR:95,thF:37,shF:14,thB:-29,shB:-32};const D2R=PI/180;
const LEG={F:[['thF',35*.92,-0+16*.92],['shF',45*.92,57*.92],['ftF',33*.92,147*.92]],B:[['thB',-40*.92,10*.92],['shB',-40*.92,70*.92],['ftB',-73*.92,118*.92]]};
const rot=(x,y,a)=>[x*C(a)-y*S(a),x*S(a)+y*C(a)];
function polSolve(q){ // q: torso,head,upL,foL,upR,foR,thF,shF,ftF,thB,shB,ftB,(deg) x,air,pel,wing,rr,sx
  const o={},pel=(q.pel||0)*D2R,tor=(q.torso||0)*D2R;o.torso=tor-pel;o.head=(q.head||0)*D2R-tor*.75;
  const abs=(n,a)=>-(a-A0[n])*D2R;
  const uL=abs('upL',q.upL)-tor*0;o.upL=uL-tor;o.foL=abs('foL',q.foL)-uL;const uR=abs('upR',q.upR);o.upR=uR-tor;o.foR=abs('foR',q.foR)-uR;
  const low=[];for(const k of['F','B']){const th=abs('th'+k,q['th'+k]),sh=abs('sh'+k,q['sh'+k]),ft=(q['ft'+k]||0)*D2R;o['th'+k]=th-pel;o['sh'+k]=sh-th;o['ft'+k]=ft-sh;
    // foot sole height below the hip centre
    const hip=rot(k==='F'?32.2:-36.8,k==='F'?14.7:9.2,pel),kn=rot(k==='F'?41.4:-36.8,k==='F'?52.4:64.4,th),an=rot(k==='F'?30.4:-67.2,k==='F'?135.2:108.6,sh);
    const heel=rot(k==='F'?-17:-37,k==='F'?35:60,ft),toe=rot(k==='F'?94:28,k==='F'?41:55,ft);low.push(hip[1]+kn[1]+an[1]+Math.max(heel[1],toe[1]))}
  const h=Math.max(...low);o.body=[pel,q.x||0,-h-(q.air||0)];
  const w=(q.wing||0)*D2R;o.wingA=w;o.wingB=-w;if(q.rr||q.sx||q.sy)o._={r:(q.rr||0)*D2R,sx:q.sx||1,sy:q.sy||1};o.h=h;return o}
const KEY=(p,k,ks)=>kf(p,...ks.map(a=>[a[0],a[1][k]]));
const seqP=(p,ks)=>{const o={};for(const k in ks[0][1])o[k]=KEY(p,k,ks);return o};
const GD={x:0,air:0,torso:6,head:0,upL:-28,foL:62,upR:34,foR:138,thF:34,shF:8,ftF:0,thB:-26,shB:-32,ftB:0,wing:0,rr:0,pel:0,sx:1,sy:1};
const Q=o=>({...GD,...o});
// one stride, 0 = heel touches the ground in front; smooth and endless
const cyc=(u,ks)=>{u=((u%1)+1)%1;const n=ks.length;let i=0;while(i<n-1&&u>=ks[i+1][0])i++;const g=j=>{const m=((j%n)+n)%n;return[ks[m][0]+Math.floor(j/n),ks[m][1]]};const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),h=c[0]-b[0],t=(u-b[0])/h,m1=(c[1]-a[1])/(c[0]-a[0])*h,m2=(d[1]-b[1])/(d[0]-b[0])*h,t2=t*t,t3=t2*t;return(2*t3-3*t2+1)*b[1]+(t3-2*t2+t)*m1+(-2*t3+3*t2)*c[1]+(t3-t2)*m2};
const TH=[[0,42],[.13,24],[.29,-8],[.43,-38],[.55,-30],[.7,28],[.85,62]],KN=[[0,10],[.12,34],[.28,22],[.42,12],[.55,78],[.68,112],[.85,62]],FT=[[0,-16],[.1,0],[.29,0],[.42,46],[.55,96],[.7,62],[.86,-6]];
const leg=u=>{const t=cyc(u,TH);return[t,t-cyc(u,KN),cyc(u,FT)]};
const runLegs=w=>{const u=w/TAU,b=leg(u),f=leg(u+.5);return{thB:b[0],shB:b[1],ftB:b[2],thF:f[0],shF:f[1],ftF:f[2]}};
function polPose(st,p,t,sp,mv){let q;const b=S(t*3.1);
  switch(st){
    // arms always swing against the leg on their own side: near arm (L) with the far leg, far arm (R) with the near leg
    case'run':{const w=t*9.4*sp,c=C(w+.38),l=runLegs(w),a=6-62*c,d=6+62*c;q={...GD,...l,torso:21+4*C(w*2+.6),pel:9+4*c,head:3,air:Math.max(0,C(2*(w-.47*TAU)))*20,upL:a,foL:a+78+22*(a/62),upR:d,foR:d+78+22*(d/62),x:0,wing:7+6*S(w*2+1)};break}
    case'brake':{const e=1-ease(p);const m=(a,b)=>a+(b-a)*e;q=Q({torso:m(6,-20),pel:m(0,-10),head:m(0,14),thF:m(34,58),shF:m(8,44),ftF:-22*e,thB:m(-26,8),shB:m(-32,-54),ftB:34*e,upL:m(-28,52),foL:m(62,96),upR:m(34,-34),foR:m(138,20),x:12*e,wing:20*e});break}
    case'dash':q=Q({torso:56,pel:30,thF:86,shF:-8,ftF:20,thB:-56,shB:-84,ftB:72,upL:-88,foL:-78,upR:-70,foR:-56,air:14,wing:-20,head:22,sx:1.1,sy:.94});break;
    // plant and coil -> hold -> snap -> hang on the hit -> settle
    case'atk1':q=seqP(p,[[0,Q({torso:-6,upL:-52,foL:44,upR:44,foR:120,thF:30,shF:-8,thB:-20,shB:-44,ftB:10,x:-10,wing:8})],[.2,Q({torso:-20,pel:-6,upL:-94,foL:22,upR:66,foR:116,thF:46,shF:-26,ftF:0,thB:-10,shB:-50,ftB:14,x:-26,wing:16,sx:.96,sy:.97})],[.31,Q({torso:-22,pel:-7,upL:-100,foL:18,upR:68,foR:114,thF:48,shF:-28,thB:-8,shB:-50,ftB:14,x:-30,wing:18,sx:.95,sy:.96})],[.385,Q({torso:32,pel:12,upL:92,foL:92,upR:-46,foR:48,thF:62,shF:2,thB:-54,shB:-60,ftB:30,x:58,wing:-18,sx:1.06,sy:.98})],[.6,Q({torso:29,pel:11,upL:88,foL:90,upR:-42,foR:50,thF:60,shF:3,thB:-52,shB:-58,ftB:28,x:54,wing:-12})],[1,GD]]);break;
    case'atk2':q=seqP(p,[[0,Q({torso:22,pel:6,upL:60,foL:120,upR:-40,foR:40,thF:52,shF:2,thB:-44,shB:-52,ftB:20,x:34})],[.18,Q({torso:-4,upL:42,foL:128,upR:-86,foR:8,thF:44,shF:-20,thB:-22,shB:-48,ftB:12,x:10,wing:14,sx:.96,sy:.97})],[.3,Q({torso:-8,upL:40,foL:128,upR:-94,foR:4,thF:44,shF:-24,thB:-18,shB:-48,ftB:12,x:4,wing:16,sx:.95,sy:.96})],[.385,Q({torso:38,pel:14,upL:-56,foL:30,upR:94,foR:94,thF:66,shF:0,thB:-56,shB:-66,ftB:36,x:72,wing:-18,sx:1.06,sy:.98})],[.6,Q({torso:35,pel:13,upL:-52,foL:34,upR:90,foR:92,thF:64,shF:1,thB:-54,shB:-64,ftB:34,x:68,wing:-12})],[1,GD]]);break;
    case'atk3':q=seqP(p,[[0,Q({torso:12,thF:44,shF:-40,ftF:26,thB:-4,shB:-20,x:8})],[.2,Q({torso:-10,pel:-8,thF:96,shF:-34,ftF:26,thB:2,shB:-26,upL:46,foL:120,upR:30,foR:110,x:4,sx:.96,sy:.95})],[.3,Q({torso:-12,pel:-9,thF:104,shF:-38,ftF:30,thB:4,shB:-28,upL:50,foL:124,upR:34,foR:112,x:2,sx:.95,sy:.94})],[.385,Q({torso:-36,pel:-26,thF:112,shF:108,ftF:-84,thB:-10,shB:-14,upL:-84,foL:-62,upR:-50,foR:-10,x:46,wing:-18,air:8,sx:1.06,sy:1.02})],[.62,Q({torso:-32,pel:-23,thF:106,shF:103,ftF:-80,thB:-9,shB:-13,upL:-78,foL:-56,upR:-46,foR:-6,x:42})],[.8,Q({torso:0,pel:-4,thF:80,shF:-20,ftF:18,thB:-12,shB:-20,x:24})],[1,GD]]);break;
    case'atk4':q=seqP(p,[[0,Q({torso:26,thF:66,shF:-34,thB:14,shB:-64,ftB:34,upL:-56,upR:-46,foR:-26,foL:-36})],[.14,Q({torso:36,pel:10,thF:82,shF:-46,ftF:0,thB:26,shB:-80,ftB:44,upL:-88,upR:-76,foR:-60,foL:-70,sx:1.05,sy:.9})],[.32,Q({torso:-22,pel:-12,air:176,thF:78,shF:-44,ftF:34,thB:-30,shB:-104,ftB:66,upL:164,foL:184,upR:172,foR:188,wing:20,sx:.95,sy:1.07})],[.45,Q({torso:-28,pel:-12,air:182,thF:74,shF:-50,ftF:34,thB:-26,shB:-108,ftB:66,upL:182,foL:204,upR:188,foR:210,wing:22})],[.53,Q({torso:58,pel:28,air:0,thF:98,shF:-20,ftF:0,thB:-34,shB:-86,ftB:44,upL:48,foL:34,upR:54,foR:36,x:34,wing:-26,sx:1.1,sy:.9})],[.74,Q({torso:52,pel:24,thF:94,shF:-16,thB:-34,shB:-82,ftB:42,upL:44,foL:32,upR:50,foR:34,x:34,wing:-10})],[1,GD]]);break;
    case'spin':{const a=p*TAU*3.5;q=Q({torso:-20,pel:-16,thF:100,shF:99,ftF:-78,thB:-6,shB:-12,upR:100,foR:104,upL:-84,foL:-72,air:22+10*S(p*PI),wing:-20});q.sx=C(a);if(Math.abs(q.sx)<.18)q.sx=.18*Math.sign(q.sx||1);break}
    case'beam':q=seqP(p,[[0,Q({torso:16,upL:20,upR:40})],[.16,Q({torso:-14,pel:-4,upL:-66,foL:-28,upR:-48,foR:-16,thF:44,shF:2,thB:-38,shB:-44,ftB:8,x:-14,wing:26})],[.9,Q({torso:-10,pel:-4,upL:-62,foL:-24,upR:-44,foR:-12,thF:42,shF:3,thB:-36,shB:-42,ftB:6,x:-8,wing:22})],[1,GD]]);if(p>.15&&p<.9)q.x+=S(t*70)*1.6;break;
    case'hit':q=Q({torso:-24*(1-p)+4,head:-14*(1-p),upL:-60,foL:10,upR:10,foR:60,x:-18*(1-p),thB:-32,shB:-44});break;
    case'down':q=Q({torso:-20,upL:-100,foL:-90,upR:120,foR:140,thF:50,shF:20,thB:20,shB:-10,rr:-86*ease(p*1.6),air:26*S(Math.min(1,p*1.4)*PI)});break;
    case'win':{const k=ease(Math.min(1,p*3+(t%99>0?.0:0)));q=Q({torso:-4,upR:168*Math.min(1,k+.2),foR:176,upL:-34,foL:40+4*b,thF:26,shF:6,thB:-24,shB:-28,wing:12+3*b});break}
    default:q=Q({torso:6+1.6*b,head:-1.5*b,upL:-28-2*b,foL:62+3*b,upR:38+2*b,foR:138-3*b,thF:35+1.2*b,shF:7-1.6*b,thB:-26-1.2*b,shB:-32+1.4*b,wing:2.5*S(t*1.7)});
  }
  if(mv>.2&&(st==='atk1'||st==='atk2')){Object.assign(q,runLegs(t*9.4));q.x*=.3;q.air=0}
  return polSolve(q)}
function spikePose(st,p,t,sp,mv){const w=t*7*sp,k=S(w),b=S(t*2);const legs=v=>({lgL:[k*.2*v,0,-Math.max(0,C(w))*34*v],lgR:[-k*.2*v,0,-Math.max(0,-C(w))*34*v]});const L=mv>.2?legs(1):{lgL:0,lgR:0};
  switch(st){
    case'run':return{_:{y:-Math.abs(k)*12,r:.13+k*.03},...legs(1.15),upL:-.1-k*.5,foL:.35-k*.25,upR:-.1+k*.42,foR:-.2+k*.2,cape:-.36+S(t*9)*.1,head:-.05-.03*k};
    case'brake':{const e=1-ease(p);return{_:{r:-.17*e,x:10*e},lgL:-.2*e,lgR:-.32*e,upL:.7*e,foL:.4*e,upR:-.6*e,foR:-.3*e,cape:.35*e}}
    case'dash':return{_:{r:.3,y:-8,sx:1.05},lgL:.5,lgR:-.3,upL:-.6,foL:.2,upR:.9,cape:-.6};
    case'atk1':return{_:{r:kf(p,[0,-.1],[.2,-.24],[.33,-.26],[.42,.3],[.62,.26],[1,0]),x:kf(p,[0,-8],[.2,-30],[.33,-34],[.42,66],[.62,60],[1,0]),sx:kf(p,[0,1],[.3,.95],[.42,1.07],[.6,1])},...L,upL:kf(p,[0,1.2],[.2,2.3],[.33,2.45],[.42,-.8],[.62,-.95],[1,0]),foL:kf(p,[0,.4],[.33,.7],[.42,-.35],[1,0]),upR:kf(p,[0,-.2],[.33,.5],[.42,-.7],[1,0]),cape:kf(p,[0,-.1],[.33,.3],[.45,-.6],[1,0])};
    case'atk2':return{_:{r:kf(p,[0,-.08],[.2,-.2],[.33,-.22],[.42,.28],[.64,.25],[1,0]),x:kf(p,[0,-10],[.2,-34],[.33,-38],[.42,84],[.64,78],[1,0]),sx:kf(p,[0,1],[.3,.95],[.42,1.08],[.6,1])},...L,upR:kf(p,[0,-.3],[.2,-.9],[.33,-1.],[.42,1.62],[.66,1.56],[1,0]),foR:kf(p,[0,-.5],[.33,-.8],[.42,.2],[1,0])+(p>.4&&p<.7?S(t*60)*.03:0),upL:kf(p,[0,.2],[.33,1.1],[.42,-.5],[1,0]),cape:kf(p,[0,-.1],[.33,.25],[.45,-.6],[1,0])};
    case'atk3':case'atk4':case'core':return{_:{y:kf(p,[0,0],[.12,8],[.33,-150],[.42,-154],[.49,0]),r:kf(p,[0,0],[.12,.12],[.35,-.26],[.42,-.28],[.5,.32],[.72,.28],[1,0]),sy:kf(p,[0,1],[.12,.86],[.24,1.08],[.46,1],[.52,.82],[.74,1]),sx:kf(p,[0,1],[.12,1.07],[.24,.95],[.46,1],[.52,1.1],[.74,1])},upL:kf(p,[0,0],[.12,-.5],[.35,2.6],[.42,2.7],[.5,-.4],[.72,-.35],[1,0]),upR:kf(p,[0,0],[.12,.5],[.35,-2.4],[.42,-2.5],[.5,.4],[.72,.35],[1,0]),lgL:.2,lgR:-.2,cape:kf(p,[0,0],[.3,.5],[.45,-.7],[1,0])};
    case'drill':return{_:{r:.24,y:S(t*50)*2-6},upR:1.6,foR:.25+S(t*60)*.03,upL:-.4,lgL:.45,lgR:-.35,cape:-.6};
    case'nova':return{_:{y:S(t*40)*1.6-10*S(p*PI)},upL:1.9,foL:.5,upR:-1.6,foR:-.4,cape:.2+S(t*14)*.1,head:-.12};
    case'hit':return{_:{r:-.16*(1-p),x:-16*(1-p)}};
    case'down':return{_:{r:-1.35*ease(p*1.6)}};
    case'win':return{_:{},upL:2.5+b*.05,foL:.3,upR:-.2,cape:S(t*2.6)*.08};
    default:return{_:{sy:1+b*.006},upL:.05+b*.04,foL:.06*b,upR:-.05-b*.03,foR:-.04*b,cape:.05+S(t*2.4)*.06,head:b*.02}}}
// ---- pose blending. Any state change glides from the pose that was on screen.
const LAG={wingA:12,wingB:12,head:16,cape:8};
export class Anim{constructor(){this.lag={};this.k='';this.cur=null;this.from=null;this.b=1}
  get(key,pose,dt,dur=.09){const flat={};for(const n in pose){const v=pose[n];if(typeof v==='number')flat[n]=v;else if(Array.isArray(v)){flat[n+'.0']=v[0];flat[n+'.1']=v[1]||0;flat[n+'.2']=v[2]||0}else if(n==='_')for(const m in v)flat['_.'+m]=v[m]}
    if(key!==this.k){this.k=key;this.from=this.cur;this.b=this.from?0:1;this.dur=dur}
    if(this.b<1){this.b=Math.min(1,this.b+dt/this.dur);const e=ease(this.b),f=this.from,o={};for(const n of new Set([...Object.keys(flat),...Object.keys(f)])){const d=n==='_.sx'||n==='_.sy'?1:0;o[n]=mix(f[n]??d,flat[n]??d,e)}this.cur=o}else this.cur=flat;
    for(const n in LAG)if(typeof this.cur[n]==='number'){const v=this.lag[n]??this.cur[n];this.lag[n]=v+(this.cur[n]-v)*Math.min(1,dt*LAG[n])}
    const c=this.lag.head===undefined&&this.lag.cape===undefined?this.cur:{...this.cur,...this.lag},out={_:{}};for(const n in c){const i=n.indexOf('.');if(i<0){if(Array.isArray(out[n]))out[n][0]+=c[n];else out[n]=c[n]}else if(n[0]==='_')out._[n.slice(2)]=c[n];else{const m=n.slice(0,i);if(!Array.isArray(out[m]))out[m]=[out[m]||0,0,0];out[m][+n.slice(i+1)]+=c[n]}}return out}}
// ---- hero animation: returns [atlas, pose]
export function heroPose(ch,st,p,t,sp=1,mv=0){if(ch==='dozer')ch='fork';
  if(ch==='police')return['pol',polPose(st,p,t,sp,mv)];
  if(ch==='spike')return['boss',spikePose(st,p,t,sp,mv)];
  const merge0=(q,run)=>{if(mv>.2)for(const k of['thL','shL','thR','shR'])q[1][k]=run[k];return q};
  if(ch==='fork'){const b=S(t*2.4);if(mv>.2&&(st==='atk1'||st==='atk2')){const o=heroPose(ch,st,p,t,sp,0);return merge0(o,heroPose(ch,'run',0,t,1,0)[1])}
    switch(st){
      case'run':{const w=t*7.5*sp,k=S(w),a=Math.max(0,C(w)),b2=Math.max(0,-C(w));return['fork',{_:{y:-Math.abs(k)*12,r:.09+k*.05},thL:[-k*.2,0,-a*30],shL:a*.42,thR:[k*.2,0,-b2*30],shR:-b2*.42,upL:.08+k*.46,foL:-.35-.3*k,upR:-.08+k*.46,foR:-.35+.3*k,boom:S(w*2-.6)*.07,head:-.04*k}]}
      case'brake':{const e=1-ease(p);return['fork',{_:{r:-.13*e,x:10*e},thL:-.12*e,thR:-.26*e,shR:-.1*e,upL:.7*e,foL:-.4*e,upR:-.7*e,foR:-.4*e,boom:.35*e}]}
      case'dash':return['fork',{_:{r:.26,sx:1.05},thL:.25,shL:.2,thR:-.35,shR:.3,upR:-1.0,foR:-.6,upL:.4,foL:-.9}];
      case'atk1':return['fork',{_:{x:kf(p,[0,-8],[.18,-28],[.29,-32],[.37,52],[.6,46],[1,0]),r:kf(p,[0,-.05],[.18,-.2],[.29,-.22],[.37,.2],[.6,.17],[1,0]),sx:kf(p,[0,1],[.28,.95],[.37,1.06],[.58,1])},upR:kf(p,[0,.3],[.18,.8],[.29,.9],[.37,-1.62],[.6,-1.52],[1,0]),foR:kf(p,[0,-1.],[.29,-1.9],[.37,.02],[.6,-.05],[1,0]),upL:kf(p,[0,.2],[.29,-.4],[.37,.7],[1,0]),foL:-.6,thL:.18,thR:-.22,boom:kf(p,[0,0],[.29,-.25],[.42,.35],[1,0])}];
      case'atk2':return['fork',{_:{x:kf(p,[0,-6],[.18,-22],[.29,-26],[.37,62],[.6,56],[1,0]),r:kf(p,[0,0],[.18,-.14],[.29,-.16],[.37,.26],[.6,.22],[1,0]),sx:kf(p,[0,1],[.28,.95],[.37,1.06],[.58,1])},upL:kf(p,[0,.5],[.18,1.3],[.29,1.4],[.37,-1.6],[.6,-1.5],[1,0]),foL:kf(p,[0,-.6],[.29,-1.5],[.37,.02],[.6,-.05],[1,0]),upR:kf(p,[0,-.2],[.29,-.5],[.37,.6],[1,0]),foR:-.8,thL:-.12,thR:-.18,boom:kf(p,[0,0],[.29,-.25],[.42,.35],[1,0])}];
      case'atk3':case'atk4':return['fork',{_:{x:kf(p,[0,0],[.2,-18],[.38,-24],[.48,56],[.7,50],[1,0]),y:kf(p,[0,0],[.36,-34],[.47,0]),r:kf(p,[0,0],[.2,-.22],[.39,-.27],[.48,.34],[.7,.3],[1,0]),sy:kf(p,[0,1],[.1,.93],[.3,1.05],[.45,1],[.51,.84],[.76,1])},boom:kf(p,[0,0],[.2,-.95],[.39,-1.1],[.48,1.4],[.72,1.3],[1,0]),upL:kf(p,[0,0],[.38,.9],[.48,-.5],[1,0]),upR:kf(p,[0,0],[.38,-.9],[.48,.4],[1,0]),foL:-.6,foR:-.6,thL:.1,thR:-.14}];
      case'quake':return['fork',{_:{y:kf(p,[0,0],[.35,-110],[.5,0]),r:kf(p,[0,0],[.35,-.2],[.5,.3],[1,0]),sy:kf(p,[.48,1],[.55,.8],[.8,1])},boom:kf(p,[0,0],[.35,-1.1],[.5,1.35],[.8,1.3],[1,0]),upL:kf(p,[0,0],[.35,2.4],[.5,-.4],[1,0]),upR:kf(p,[0,0],[.35,-2.4],[.5,-.7],[1,0]),thL:.2,shL:.2,thR:-.25,shR:.3}];
      case'charge':return['fork',{_:{r:.3+S(t*50)*.015,y:-Math.abs(S(t*24))*6},boom:.8,upR:-1.35,foR:-.3,upL:-1.1,foL:-.4,thL:.3*S(t*24),thR:-.3*S(t*24)}];
      case'hit':return['fork',{_:{x:-10*(1-p),r:-.12*(1-p)}}];
      case'down':return['fork',{_:{r:-1.35*ease(p*2)}}];
      case'win':return['fork',{_:{y:-Math.abs(S(t*4))*14},upL:2.6,foL:.2,upR:-2.6+.2*S(t*8),foR:-.2,boom:-.3}];
      default:return['fork',{_:{sy:1+b*.007},boom:b*.03,upL:.05+b*.03,foL:-.12-b*.03,upR:-.05-b*.03,foR:-.12+b*.03,head:b*.03}];
    }}
  // dual king (source faces left; angles are in source space)
  const b=S(t*2);if(mv>.2&&(st==='atk1'||st==='atk2')){const o=heroPose(ch,st,p,t,sp,0);return merge0(o,heroPose(ch,'run',0,t,1,0)[1])}
  switch(st){
    case'run':{const w=t*6.6*sp,k=S(w),a=Math.max(0,C(w)),b2=Math.max(0,-C(w));return['dual',{_:{y:-Math.abs(k)*14,r:.1+k*.03},thL:[k*.22,0,-a*46],shL:-a*.34,thR:[-k*.22,0,-b2*46],shR:-b2*.3,upL:.5-k*.2,foL:.3-k*.06,upR:.05+k*.5,foR:.45+k*.25,head:-.03*k}]}
    case'brake':{const e=1-ease(p);return['dual',{_:{r:-.13*e,x:12*e},thL:.26*e,shL:-.1*e,thR:.12*e,upL:mix(.12,.8,e),foL:.2*e,upR:-.6*e,foR:.5*e}]}
    case'dash':return['dual',{_:{r:.24,sx:1.05},upL:-.5,foL:-.2,upR:.5,foR:.5,thL:.35,shL:-.3,thR:-.3,shR:-.25}];
    case'atk1':return['dual',{_:{x:kf(p,[0,-6],[.2,-34],[.34,-40],[.43,78],[.64,70],[1,0]),r:kf(p,[0,-.05],[.2,-.22],[.34,-.25],[.43,.26],[.64,.22],[1,0]),sx:kf(p,[0,1],[.32,.96],[.43,1.06],[.6,1])},upL:kf(p,[0,1.6],[.2,3.3],[.34,3.5],[.43,.62],[.66,.48],[1,.2]),foL:kf(p,[0,.2],[.34,.6],[.43,0],[1,0]),upR:kf(p,[0,.1],[.34,-.6],[.43,.7],[1,0]),foR:.5,thL:.26,thR:-.16}];
    case'atk2':return['dual',{_:{x:kf(p,[0,20],[.2,-8],[.34,-14],[.45,70],[.66,64],[1,0]),r:kf(p,[0,.18],[.2,.26],[.34,.28],[.45,-.16],[.66,-.13],[1,0]),sx:kf(p,[0,1],[.32,.96],[.45,1.06],[.62,1])},upL:kf(p,[0,.2],[.2,-.6],[.34,-.75],[.45,2.2],[.68,2.45],[1,.4]),foL:kf(p,[0,0],[.34,-.6],[.45,.3],[1,0]),upR:kf(p,[0,0],[.34,.5],[.45,-.7],[1,0]),foR:.3,thL:.28,thR:-.18}];
    case'atk3':case'atk4':return['dual',{_:{y:kf(p,[0,0],[.12,8],[.34,-124],[.43,-128],[.5,0]),r:kf(p,[0,0],[.12,.14],[.34,-.28],[.43,-.31],[.51,.36],[.74,.31],[1,0]),sy:kf(p,[0,1],[.12,.88],[.26,1.06],[.47,1],[.53,.84],[.78,1]),sx:kf(p,[0,1],[.12,1.06],[.26,.96],[.47,1],[.53,1.09],[.78,1])},upL:kf(p,[0,.4],[.12,.1],[.34,3.5],[.43,3.7],[.51,.6],[.76,.52],[1,.1]),foL:kf(p,[0,.2],[.43,.6],[.51,0],[1,0]),upR:kf(p,[0,0],[.12,.4],[.34,-2.4],[.43,-2.5],[.51,-.3],[1,0]),thL:.26,shL:-.22,thR:-.22}];
    case'wave':return['dual',{_:{r:kf(p,[0,0],[.3,-.2],[.45,.22],[1,0]),x:kf(p,[.3,0],[.45,40],[1,0])},upL:kf(p,[0,.2],[.3,-.9],[.46,2.0],[.8,2.1],[1,0]),foL:kf(p,[0,0],[.3,-.6],[.46,.3],[1,0]),upR:.6,foR:.4,thL:.25,thR:-.15}];
    case'water':return['dual',{_:{y:kf(p,[0,0],[.25,-70],[.38,0]),sy:kf(p,[.36,1],[.44,.86],[.7,1])},upL:kf(p,[0,0],[.25,3.0],[.4,.3],[1,0]),foL:kf(p,[0,0],[.25,.3],[.4,-.2],[1,0]),upR:kf(p,[0,0],[.25,-2.8],[.4,-.9],[1,0])}];
    case'hold':return['dual',{_:{r:-.05,y:S(t*40)*1.5},upL:3.05,foL:.05,upR:-2.2,foR:-.6,thL:.12,thR:-.1}];
    case'hit':return['dual',{_:{r:-.08*(1-p)}}];
    case'down':return['dual',{_:{r:-1.3*ease(p*2)}}];
    case'win':return['dual',{_:{y:-Math.abs(S(t*3))*8},upL:2.95+.06*S(t*5),foL:.05,upR:.3,foR:.6}];
    default:return['dual',{_:{sy:1+b*.007},upL:.12+b*.03,foL:.06+b*.02,upR:-.06-b*.03,foR:.14,head:b*.02}];
  }}
// ---- enemies (angles in source space; most sources face left so + = clockwise in source)
export function foePose(kind,st,p,t,mv){
  const w=t*mv,k=S(w),c2=C(w);
  switch(kind){
    case'beetle':{const a=st==='tell'?-26*ease(p):st==='atk'?-60*S(p*PI):0;return{_:{y:a-Math.abs(k)*7,r:st==='tell'?-.22*ease(p):st==='atk'?.25:k*.04,sy:st==='tell'?1-.12*p:1},lgL:S(w*2)*.14,lgR:C(w*2)*.14}}
    case'drone':{const h=-150-S(t*2.3)*14;return{_:{y:h,r:st==='tell'?S(t*40)*.05:S(t*1.7)*.12,cy:165,cr:st==='atk'?p*TAU:0,sx:st==='tell'?1+.1*p:1,sy:st==='tell'?1+.1*p:1}}}
    case'mantis':return{_:{y:-Math.abs(k)*14+(st==='tell'?6:0),r:st==='tell'?-.2*ease(p):st==='atk'?.3:k*.03,sx:st==='atk'?1.12:1},arm:st==='tell'?1.6*ease(p):st==='atk'?kf(p,[0,1.7],[.3,-.9],[1,0]):k*.12,lgR:k*.2,head:st==='tell'?.2:c2*.05};
    case'rhino':return{_:{y:st==='atk'?-Math.abs(S(t*22))*14:-Math.abs(k)*5,r:st==='tell'?-.1*ease(p)+S(t*50)*.012:st==='atk'?.09:st==='stun'?S(t*10)*.04:k*.012},l1:st==='atk'?S(t*22)*.5:k*.28,l2:st==='atk'?-S(t*22)*.5:-k*.28,l3:st==='atk'?S(t*22+1)*.5:c2*.28,head:st==='tell'?.22*ease(p):st==='atk'?-.14:k*.03};
    case'scorp':return{_:{y:-Math.abs(k)*4},tail:st==='tell'?.42*ease(p):st==='atk'?kf(p,[0,.42],[.3,-.55],[1,0]):S(t*2)*.07,clL:st==='claw'?kf(p,[0,.5],[.4,-.5],[1,0]):k*.09,clR:st==='claw'?kf(p,[0,-.4],[.4,.45],[1,0]):-k*.09,lgL:S(w*1.5)*.08,lgR:C(w*1.5)*.08};
    case'gorilla':{const u=st==='tell'?ease(p):st==='atk'?1-ease(p*2.6):0;return{_:{y:st==='jump'?-260*S(p*PI):-Math.abs(k)*8,r:u*-.12+k*.025,sy:st==='atk'?kf(p,[0,1.05],[.3,.86],[1,1]):1+u*.05},upL:u*2.2+k*.26,foL:u*.3-Math.max(0,c2)*.25,upR:-u*2.2-k*.26,foR:-u*.3+Math.max(0,-c2)*.25,bkL:k*.18,bkR:-k*.18,head:-u*.18+k*.03}}
    case'boss':{const b=S(t*1.8);const o={_:{sy:1+b*.006,y:-Math.abs(k)*7},cape:.06+S(t*2.6)*.07,lgL:k*.16,lgR:-k*.16,upL:b*.05,foL:b*.06,upR:-b*.04,foR:-b*.05,head:b*.02};
      if(st==='tdrill'){const u=ease(p);o._.r=-.12*u;o.upR=.9*u;o.foR=.4*u}
      else if(st==='drill'){o._.r=.2;o._.y=S(t*50)*3;o.upR=1.55;o.foR=.25+S(t*60)*.03;o.lgL=.3;o.lgR=-.2;o.cape=-.5}
      else if(st==='tclaw'){const u=ease(p);o.upL=2.0*u;o.foL=.6*u;o._.r=-.1*u}
      else if(st==='claw'){o.upL=kf(p,[0,2],[.25,-.7],[1,0]);o.foL=kf(p,[0,.6],[.25,-.3],[1,0]);o._.r=kf(p,[0,-.1],[.25,.16],[1,0]);o._.x=kf(p,[0,0],[.25,50],[1,0])}
      else if(st==='tslam'||st==='cast'){const u=ease(Math.min(1,p*2));o.upL=2.3*u;o.upR=-1.9*u;o.foL=.4*u;o.foR=-.3*u;o._.y=S(t*50)*2}
      else if(st==='slam'){o._.y=-300*S(Math.min(1,p)*PI);o.upL=2.2*(1-p);o.upR=-2*(1-p);o.cape=-.5}
      else if(st==='stun'){o._.r=.12;o._.y=16;o.head=.25+S(t*4)*.05;o.upL=-.1;o.upR=.1}
      return o}
  }
  return{}}
