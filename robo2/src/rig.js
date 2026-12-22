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
  const pass=()=>{for(const q of r.zs){const m=M[q[0]];c.save();c.transform(m[0],m[1],m[2],m[3],m[4],m[5]);c.drawImage(im,q[3],q[4],q[5],q[6],q[7],q[8],q[5],q[6]);c.restore()}};
  if(alpha<1)c.globalAlpha*=alpha;
  pass();
  if(glow>0){c.globalCompositeOperation='lighter';c.globalAlpha=Math.min(1,glow)*alpha;pass();}
  c.restore();
}
export function load(names,base,cb){let n=0;return Promise.all(names.map(k=>new Promise(res=>{const i=new Image();i.onload=()=>{IMG[k]=i;n++;cb&&cb(n/names.length);(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(res)};i.onerror=()=>{n++;res()};i.src=base+k+'.webp'})))}
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2;
export const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
export const outB=t=>{t=Math.min(1,Math.max(0,t))-1;return 1+2.7*t*t*t+1.7*t*t};
const seg=(p,a,b)=>ease((p-a)/(b-a));
const mix=(a,b,t)=>a+(b-a)*t;
const kf=(p,...k)=>{ // k: [t,v]...
  if(p<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(p<=k[i][0])return mix(k[i-1][1],k[i][1],ease((p-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
// ---- hero animation: returns [atlas, pose]
export function heroPose(ch,st,p,t,sp=1){
  if(ch==='police'){
    const b=S(t*3.2);
    switch(st){
      case'run':{const w=t*11.5*sp,q=(1-C(w))/2,k=S(w);return['prun',{_:{y:-Math.abs(S(w))*16,r:.05},body:0,
        thF:mix(-.12,1.12,q)-.05,shF:mix(.02,-.2,q)+(k<0?-k*1.0:0),thB:-mix(-.05,1.2,q),shB:mix(.1,.28,q)+(k>0?k*.85:0),
        upL:mix(.25,-.55,q),foL:mix(.05,-.35,q),head:.03*S(w*2)}]}
      case'dash':return['prun',{_:{y:-10,r:.34,sx:1.08,sy:.94},thF:-.25,thB:.15,upL:.5,foL:.2}];
      case'atk1':return['p_punch',{_:{x:kf(p,[0,-30],[.25,42],[1,0]),sx:kf(p,[0,.9],[.25,1.12],[.6,1],[1,1]),sy:kf(p,[0,1.05],[.25,.95],[.6,1],[1,1]),r:kf(p,[0,-.1],[.25,.08],[1,0])}}];
      case'atk2':return['p_punch',{_:{x:kf(p,[0,-20],[.22,56],[1,10]),y:kf(p,[0,0],[.22,-12],[.5,0]),sx:kf(p,[0,.86],[.22,1.2],[.6,1],[1,1]),sy:kf(p,[0,1.1],[.22,.9],[.6,1],[1,1]),r:kf(p,[0,.16],[.22,-.12],[1,0])}}];
      case'atk3':return['p_kick',{_:{y:kf(p,[0,0],[.3,-34],[.8,0]),r:kf(p,[0,-.5],[.32,.12],[1,0]),sx:kf(p,[0,.85],[.32,1.12],[1,1])}}];
      case'atk4':return p<.42?['p_leap',{_:{y:kf(p,[0,0],[.3,-150],[.42,-130]),r:kf(p,[0,-.3],[.42,.25])}}]:['p_punch',{_:{y:kf(p,[.42,-60],[.52,0],[1,0]),r:kf(p,[.42,.55],[.6,.2],[1,0]),sy:kf(p,[.42,1.1],[.55,.84],[.8,1],[1,1]),sx:kf(p,[.42,1],[.55,1.1],[.8,1])}}];
      case'spin':return['p_kick',{_:{y:-30-14*S(p*PI),r:.05,sx:C(p*TAU*3.5)}}];
      case'beam':return['pidle',{_:{y:0,x:kf(p,[0,0],[.15,-14],[.25,-6],[1,0])+(p>.15&&p<.9?S(t*70)*2:0),r:-.05},head:-.05,thL:.06,thR:-.06}];
      case'hit':return['pidle',{_:{x:-20*(1-p),r:-.22*(1-p)},head:-.2*(1-p)}];
      case'down':return['p_leap',{_:{r:-1.4*ease(p*2),y:-40*(1-p)}}];
      case'win':return['p_leap',{_:{y:-Math.abs(S(t*4))*30-10}}];
      default:return['pidle',{_:{sy:1+b*.008,sx:1-b*.005},head:b*.035,thL:-b*.012,shL:b*.02,thR:b*.012,shR:-b*.02}];
    }}
  if(ch==='fork'){const b=S(t*2.4);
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
  const b=S(t*2);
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
