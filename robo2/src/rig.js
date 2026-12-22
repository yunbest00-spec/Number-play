import RIGS from './rigs.json';
export const IMG={};
export {RIGS};
const BASE={dual:-1,boss:-1,mantis:-1,scorp:-1,rhino:-1};
const rigOf=n=>RIGS[n]||RIGS[n.replace(/[23]$/,'')];
export const baseFlip=n=>BASE[n.replace(/[23]$/,'')]||1;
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
export function load(names,base,cb){let n=0;return Promise.all(names.map(k=>new Promise(res=>{const i=new Image();i.onload=()=>{IMG[k]=i;n++;cb&&cb(n/names.length);(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(res)};i.onerror=()=>{n++;res()};i.src=base+k+'.webp'})))}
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
const GD={x:0,air:0,torso:6,head:0,upL:-28,foL:62,upR:34,foR:138,thF:34,shF:8,ftF:0,thB:-26,shB:-32,ftB:0,wing:0,rr:0,pel:0};
const Q=o=>({...GD,...o});
const runLegs=(w,big=1)=>{const f=x=>{const th=10+40*big*S(x),k=12+88*big*Math.pow(Math.max(0,C(x+.45)),1.25);const st=C(x)<0;return[th,th-k,st?0:k*.55]};const a=f(w),b=f(w+PI);return{thF:a[0],shF:a[1],ftF:a[2],thB:b[0],shB:b[1],ftB:b[2]}};
function polPose(st,p,t,sp,mv){let q;const b=S(t*3.1);
  switch(st){
    case'run':{const w=t*10.5*sp,s=S(w);q={...GD,...runLegs(w),torso:17+3*C(w*2),pel:7,head:4,air:Math.max(0,C(w*2+.6))*11,upL:-6-52*s,foL:-6-52*s+62+16*s,upR:-6+52*s,foR:-6+52*s+72-10*s,wing:5+4*S(w*2+1)};break}
    case'dash':q=Q({torso:48,pel:26,thF:72,shF:-12,ftF:26,thB:-52,shB:-86,ftB:60,upL:-78,foL:-70,upR:-62,foR:-48,air:16,wing:-16,head:18});break;
    case'atk1':q=seqP(p,[[0,Q({torso:-6,upR:-38,foR:78,upL:20,foL:104,x:-14,wing:6})],[.2,Q({torso:-10,upR:-52,foR:66,x:-18,upL:26,foL:110})],[.42,Q({torso:24,pel:8,upR:92,foR:91,upL:-58,foL:30,thF:52,shF:4,thB:-44,shB:-50,ftB:14,x:38,wing:-10})],[.62,Q({torso:21,pel:6,upR:88,foR:90,upL:-52,foL:34,thF:50,shF:5,thB:-42,shB:-48,ftB:12,x:36,wing:-6})],[1,GD]]);break;
    case'atk2':q=seqP(p,[[0,Q({torso:4,upL:-62,foL:30,x:10})],[.18,Q({torso:-4,upL:-74,foL:22,upR:62,foR:110,x:6})],[.42,Q({torso:30,pel:10,upL:88,foL:93,upR:-30,foR:64,thF:56,shF:2,thB:-48,shB:-56,ftB:20,x:46,wing:-12})],[.62,Q({torso:27,pel:8,upL:84,foL:92,upR:-26,foR:66,thF:54,shF:3,thB:-46,shB:-54,ftB:18,x:44})],[1,GD]]);break;
    case'atk3':q=seqP(p,[[0,Q({torso:0,thF:52,shF:-30,ftF:24,thB:-6,shB:-14,x:4})],[.24,Q({torso:-14,pel:-8,thF:98,shF:4,ftF:-20,thB:-2,shB:-12,upR:-20,foR:60,upL:-60,foL:-20,x:14})],[.42,Q({torso:-30,pel:-22,thF:106,shF:103,ftF:-78,thB:-8,shB:-12,ftB:0,upR:-46,foR:-10,upL:-80,foL:-60,x:34,wing:-14,air:6})],[.62,Q({torso:-27,pel:-20,thF:102,shF:100,ftF:-76,thB:-8,shB:-12,upR:-42,foR:-6,upL:-76,foL:-54,x:32})],[1,GD]]);break;
    case'atk4':q=seqP(p,[[0,Q({torso:20,thF:62,shF:-24,thB:10,shB:-52,ftB:24,upL:-60,upR:-50,foR:-30,foL:-40})],[.3,Q({torso:-16,pel:-10,air:150,thF:74,shF:-34,ftF:30,thB:-24,shB:-84,ftB:52,upL:158,foL:172,upR:166,foR:176,wing:14})],[.42,Q({torso:-10,air:142,thF:66,shF:-30,ftF:28,thB:-20,shB:-78,ftB:48,upL:166,foL:178,upR:172,foR:182,wing:16})],[.53,Q({torso:52,pel:24,air:0,thF:92,shF:-14,ftF:0,thB:-30,shB:-78,ftB:36,upL:46,foL:34,upR:52,foR:36,x:26,wing:-20})],[.72,Q({torso:46,pel:20,thF:88,shF:-10,thB:-30,shB:-74,ftB:34,upL:42,foL:32,upR:48,foR:34,x:26,wing:-8})],[1,GD]]);break;
    case'spin':{const a=p*TAU*3.5;q=Q({torso:-20,pel:-16,thF:100,shF:99,ftF:-78,thB:-6,shB:-12,upR:100,foR:104,upL:-84,foL:-72,air:22+10*S(p*PI),wing:-20});q.sx=C(a);if(Math.abs(q.sx)<.18)q.sx=.18*Math.sign(q.sx||1);break}
    case'beam':q=seqP(p,[[0,Q({torso:16,upL:20,upR:40})],[.16,Q({torso:-14,pel:-4,upL:-66,foL:-28,upR:-48,foR:-16,thF:44,shF:2,thB:-38,shB:-44,ftB:8,x:-14,wing:26})],[.9,Q({torso:-10,pel:-4,upL:-62,foL:-24,upR:-44,foR:-12,thF:42,shF:3,thB:-36,shB:-42,ftB:6,x:-8,wing:22})],[1,GD]]);if(p>.15&&p<.9)q.x+=S(t*70)*1.6;break;
    case'hit':q=Q({torso:-24*(1-p)+4,head:-14*(1-p),upL:-60,foL:10,upR:10,foR:60,x:-18*(1-p),thB:-32,shB:-44});break;
    case'down':q=Q({torso:-20,upL:-100,foL:-90,upR:120,foR:140,thF:50,shF:20,thB:20,shB:-10,rr:-86*ease(p*1.6),air:26*S(Math.min(1,p*1.4)*PI)});break;
    case'win':{const k=ease(Math.min(1,p*3+(t%99>0?.0:0)));q=Q({torso:-4,upR:168*Math.min(1,k+.2),foR:176,upL:-34,foL:40+4*b,thF:26,shF:6,thB:-24,shB:-28,wing:12+3*b});break}
    default:q=Q({torso:6+1.6*b,head:-1.5*b,upL:-28-2*b,foL:62+3*b,upR:38+2*b,foR:138-3*b,thF:35+1.2*b,shF:7-1.6*b,thB:-26-1.2*b,shB:-32+1.4*b,wing:2.5*S(t*1.7)});
  }
  if(mv>.2&&(st==='atk1'||st==='atk2')){Object.assign(q,runLegs(t*10.5));q.x*=.3}
  return polSolve(q)}
function spikePose(st,p,t,sp,mv){const w=t*7*sp,k=S(w),b=S(t*2);const legs=v=>({lgL:S(w)*.32*v,lgR:-S(w)*.32*v});const L=mv>.2?legs(1):{lgL:0,lgR:0};
  switch(st){
    case'run':return{_:{y:-Math.abs(k)*14,r:.07},...legs(1),upL:.35+k*.3,foL:.3,upR:-k*.3,foR:-.15,cape:-.22+S(t*9)*.09,head:.03*k};
    case'dash':return{_:{r:.3,y:-8,sx:1.05},lgL:.5,lgR:-.3,upL:-.6,foL:.2,upR:.9,cape:-.6};
    case'atk1':return{_:{r:kf(p,[0,-.12],[.38,.2],[1,0]),x:kf(p,[0,-20],[.38,46],[1,0])},...L,upL:kf(p,[0,1.7],[.2,2.1],[.42,-.7],[.65,-.6],[1,0]),foL:kf(p,[0,.5],[.42,-.3],[1,0]),upR:-.3,cape:-.3};
    case'atk2':return{_:{r:kf(p,[0,-.1],[.4,.24],[1,0]),x:kf(p,[0,-24],[.4,60],[1,0])},...L,upR:kf(p,[0,-.3],[.2,-.5],[.42,1.6],[.68,1.55],[1,0]),foR:kf(p,[0,-.6],[.42,.2],[1,0])+S(t*60)*.03,upL:.4,cape:-.35};
    case'atk3':case'atk4':case'core':return{_:{y:kf(p,[0,0],[.32,-120],[.48,0]),r:kf(p,[0,0],[.32,-.2],[.5,.26],[1,0]),sy:kf(p,[.46,1],[.54,.86],[.8,1])},upL:kf(p,[0,0],[.32,2.4],[.5,-.3],[1,0]),upR:kf(p,[0,0],[.32,-2.2],[.5,.3],[1,0]),lgL:.2,lgR:-.2,cape:-.4};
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
    const c=this.lag.head===undefined&&this.lag.cape===undefined?this.cur:{...this.cur,...this.lag},out={_:{}};for(const n in c){const i=n.indexOf('.');if(i<0)out[n]=c[n];else if(n[0]==='_')out._[n.slice(2)]=c[n];else{const m=n.slice(0,i);(out[m]=out[m]||[0,0,0])[+n.slice(i+1)]=c[n]}}return out}}
// ---- hero animation: returns [atlas, pose]
export function heroPose(ch,st,p,t,sp=1,mv=0){
  if(ch==='police')return['pol',polPose(st,p,t,sp,mv)];
  if(ch==='spike')return['boss',spikePose(st,p,t,sp,mv)];
  const merge0=(q,run)=>{if(mv>.2)for(const k of['thL','shL','thR','shR'])q[1][k]=run[k];return q};
  if(ch==='fork'){const b=S(t*2.4);if(mv>.2&&(st==='atk1'||st==='atk2')){const o=heroPose(ch,st,p,t,sp,0);return merge0(o,heroPose(ch,'run',0,t,1,0)[1])}
    switch(st){
      case'run':{const w=t*7.5*sp,k=S(w),c2=C(w);return['fork',{_:{y:-Math.abs(k)*12,r:.05+k*.035},thL:-k*.36,shL:Math.max(0,c2)*.34+k*.12,thR:k*.36,shR:Math.max(0,-c2)*.34-.1*k,upL:k*.4,foL:-.3-.2*k,upR:-k*.4,foR:-.35+.2*k,boom:S(w*2)*.03,head:.03*k}]}
      case'dash':return['fork',{_:{r:.26,sx:1.05},thL:.25,shL:.2,thR:-.35,shR:.3,upR:-1.0,foR:-.6,upL:.4,foL:-.9}];
      case'atk1':return['fork',{_:{x:kf(p,[0,-22],[.35,34],[1,0]),r:kf(p,[0,-.12],[.35,.12],[1,0])},upR:kf(p,[0,.5],[.35,-1.5],[1,0]),foR:kf(p,[0,-1.7],[.35,-.05],[1,0]),upL:.3,foL:-.6,thL:.15,thR:-.18}];
      case'atk2':return['fork',{_:{x:kf(p,[0,-16],[.35,44],[1,0]),r:kf(p,[0,.1],[.35,.2],[1,0])},upL:kf(p,[0,1.0],[.35,-1.45],[1,0]),foL:kf(p,[0,-1.2],[.35,-.05],[1,0]),upR:.35,foR:-.8,thL:-.1,thR:-.15}];
      case'atk3':case'atk4':return['fork',{_:{x:kf(p,[0,0],[.3,-14],[.48,40],[1,0]),y:kf(p,[0,0],[.3,-24],[.46,0]),r:kf(p,[0,0],[.3,-.18],[.48,.26],[1,0]),sy:kf(p,[.4,1],[.5,.9],[.75,1])},boom:kf(p,[0,0],[.3,-.8],[.48,1.25],[.7,1.15],[1,0]),upL:.4,upR:-.4,foL:-.6,foR:-.6}];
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
    case'run':{const w=t*6.6*sp,k=S(w),c2=C(w);return['dual',{_:{y:-Math.abs(k)*14,r:.05+k*.02},thL:k*.34,shL:-Math.max(0,c2)*.3-k*.1,thR:-k*.34,shR:-Math.max(0,-c2)*.3+k*.1,upL:.45+k*.14,foL:.35,upR:-k*.34,foR:.3,head:-.02*k}]}
    case'dash':return['dual',{_:{r:.24,sx:1.05},upL:-.5,foL:-.2,upR:.5,foR:.5,thL:.35,shL:-.3,thR:-.3,shR:-.25}];
    case'atk1':return['dual',{_:{x:kf(p,[0,-20],[.4,50],[1,0]),r:kf(p,[0,-.16],[.4,.18],[1,0])},upL:kf(p,[0,2.9],[.22,3.1],[.42,.85],[.7,.6],[1,.2]),foL:kf(p,[0,.35],[.42,.1],[1,0]),upR:.4,foR:.5,thL:.22,thR:-.12}];
    case'atk2':return['dual',{_:{x:kf(p,[0,0],[.4,46],[1,0]),r:kf(p,[0,.18],[.42,-.1],[1,0])},upL:kf(p,[0,-.3],[.2,-.5],[.44,1.9],[.7,2.2],[1,.6]),foL:kf(p,[0,-.4],[.44,.25],[1,0]),upR:-.5,foR:.3,thL:.25,thR:-.15}];
    case'atk3':case'atk4':return['dual',{_:{y:kf(p,[0,0],[.32,-90],[.48,0]),r:kf(p,[0,0],[.32,-.25],[.5,.3],[1,0]),sy:kf(p,[.46,1],[.54,.88],[.8,1])},upL:kf(p,[0,1.4],[.3,3.5],[.5,.7],[.75,.62],[1,.1]),foL:kf(p,[0,.5],[.3,.5],[.5,.05],[1,0]),upR:kf(p,[0,0],[.3,-2.3],[.5,-.4],[1,0]),thL:.25,shL:-.2,thR:-.2}];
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
