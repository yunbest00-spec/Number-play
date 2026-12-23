// Motion for the machines built from parts (spider, bat, worm, wheel, tank, foot soldier). Same units as move3.js: degrees and art pixels.
import {pose3,runPose,plant,kf,ez} from './move3.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,TAU=PI*2,mix=(a,b,t)=>a+(b-a)*t,max=Math.max,min=Math.min;
const LEGS=[];for(let i=0;i<4;i++)for(const s of['L','R'])LEGS.push([`l${i}${s}`,s==='L'?1:-1,((i+(s==='L'?0:1))%2)*PI,i]);
export const KIT=new Set(['spider','bat','worm','wheel','tank','troop']);
// st state, p 0..1, t clock, w walk phase, mv moving 0..1, e the machine itself (turret aim, roll, variant)
export function kitPose(k,st,p,t,w,mv,e={}){const o={};
  if(k==='spider'){const b=S(t*2.4);let lift=0,spread=0,low=0;
    if(st==='tell'||st==='tleap'){const q=ez(p*1.6);low=-34*q;lift=16*q;o.sq=-.06*q;o.bodyx=-10*q;o.abx=14*q}
    else if(st==='jump'){const q=S(p*PI);low=18*q;lift=-26*q;spread=1;o.bodyx=mix(-26,20,p);o.abx=-10}
    else if(st==='web'){const q=kf(p,[[0,0],[.3,1],[.55,-.6],[1,0]]);o.bodyx=-22*q;o.eyex=-16*q;low=-10*Math.abs(q);o.sq=.05*q}
    else if(st==='bite'){const q=kf(p,[[0,.2],[.35,1],[.5,-1],[1,0]]);o.bodyx=-16*q;o.bodyZ=-34*q;o.fLz=26*q;o.fRz=-26*q;low=8*q}
    else if(st==='stun'){low=-30;lift=10;o.pr=6*S(t*7);o.eyey=20*S(t*5)}
    o.bodyY=low+(mv?4*S(w*2):3*b);o.abz=mv?5*S(w):2*b;o.aby=mv?6*S(w+.6):0;if(!o.abx)o.abx=2*b;
    for(const[n,s,f,i]of LEGS){const a=w+f+i*.35,g=mv*(1-spread);o[n+'y']=-s*(20*C(a)*g)+(spread?s*(i<2?-14:14):0);o[n+'z']=lift+max(0,S(a))*24*g+(spread?S(t*40+i)*3:0)-low*.36+(mv?0:1.5*S(t*2.2+i*1.3+s))}
    if(st==='dead'){const q=ez(p*2.4);for(const[n,s,f,i]of LEGS){o[n+'z']=mix(o[n+'z'],72+6*S(i*3+s),q);o[n+'y']=mix(o[n+'y'],0,q)}o.pl=-150*ez(p*1.7);o.bodyY=mix(0,-18,q);o.air=60*S(min(1,p*1.6)*PI)}
    return o}
  if(k==='bat'){const f=t*(st==='swoop'?0:st==='tell'?17:mv>.2?13:10.5)+(e.sd||0)*9,q=S(f),fold=st==='swoop'?1:0;let z=12+44*q,y=10*C(f),x=0;
    if(fold){z=16+8*S(t*34);y=52}if(st==='tell'){const r=ez(p*1.5);z=mix(z,58+12*q,r);o.bodyx=-26*r;o.bodyY=26*r}if(st==='scream'){o.headx=-16;o.bodyx=-18;z=60+10*S(t*50);o.sq=.05*S(t*60)}if(st==='stun'){z=-34+10*q;o.pr=14*S(t*6);o.bodyY=-30}
    o.wLz=z;o.wRz=z;o.wLy=y;o.wRy=-y;o.bodyY=(o.bodyY||0)-13*q+6*S(t*2.1);o.bodyx=(o.bodyx||0)+(fold?66:mv*16);o.headx=(o.headx||0)-(fold?56:12+mv*16);o.fLx=fold?50:10*q;o.fRx=o.fLx;o.eLz=4*q;o.eRz=-4*q;
    if(st==='dead'){o.pr=400*p;o.bodyY=-150*p*p;o.wLz=o.wRz=70;o.pl=60*p}return o}
  if(k==='worm'){// e.up: 0 buried .. 1 fully out
    const u=e.up===undefined?1:e.up;o.s0Y=mix(-470,0,u);const b=S(t*2.2);let c=[4,-15,-11,2,16,22,18],hd=-34;
    if(st==='tell'){const q=ez(p*1.4);c=c.map((v,i)=>mix(v,[-6,-24,-20,-14,-4,8,12][i],q));hd=mix(hd,-6,q)}
    else if(st==='bite'){const q=kf(p,[[0,0],[.28,1],[.5,1],[1,0]]);c=c.map((v,i)=>mix(v,[8,12,14,15,14,10,6][i],q));hd=mix(hd,-26,q)}
    else if(st==='spit'){const q=kf(p,[[0,.6],[.3,1],[.45,-.9],[.62,-.6],[1,0]]);c=c.map((v,i)=>v-(i>2?9:6)*q);hd-=20*Math.abs(q);o.fLz=24*max(0,-q);o.fRz=-24*max(0,-q)}
    else if(st==='stun'){c=[2,6,10,14,18,24,26];hd=-10}
    for(let i=0;i<7;i++){o[`s${i}x`]=c[i]+3*S(t*2.4-i*.7);o[`s${i}z`]=(st==='stun'?7:4.2)*S(t*1.7-i*.8)*u;o[`s${i}y`]=0}
    o.headx=hd+4*b;o.heads=1;const j=st==='bite'?kf(p,[[0,.5],[.25,1],[.36,-.4],[1,0]]):.25+.25*S(t*5);o.fLy=(o.fLy||0)-26*j;o.fRy=26*j;
    if(st==='dead'){for(let i=0;i<7;i++){o[`s${i}x`]=mix(c[i],[30,20,16,14,12,10,8][i],ez(p*1.4));o[`s${i}z`]=12*S(i+p*3)*ez(p)}o.s0Y=-300*p*p}return o}
  if(k==='wheel'){o.bodyx=(e.roll||0)*180/PI;o.axz=e.lean||0;o.axY=(e.hop||0);if(st==='tell'){o.axZ=-26*ez(p*1.5);o.axx=-4;o.sq=-.04*S(p*PI)}if(st==='stun'){o.axz=mix(0,16,S(t*4)*.5+.5);o.axY=-3}
    if(st==='dead'){o.axz=mix(0,86,ez(p*1.4));o.axY=-92*ez(p*1.4);o.bodyx+=300*p}return o}
  if(k==='tank'){const r=mv?S(w*3):0;o.hullY=2.4*r+(mv?0:1.2*S(t*9));o.hullx=1.4*C(w*3)*mv;o.tury=e.tur||0;const q=st==='fire'?kf((p*(e.n5||3))%1,[[0,0],[.12,1],[.6,.2],[1,0]]):0;o.gLZ=-34*q;o.gRZ=-34*q;o.gLx=o.gRx=st==='tell'?-26*ez(p*1.5):st==='fire'?-26:-4;o.hullx+=-5*q;o.sq=-.02*q;if(st==='stun'){o.turz=5*S(t*8);o.gLx=o.gRx=14;o.eyex=20}
    if(st==='dead'){o.turY=260*S(min(1,p*1.25)*PI);o.turz=200*p;o.gLx=40;o.gRx=60;o.hullx=6*ez(p*3)}return o}
  return troopPose(st,p,t,w,mv,e)}
function troopPose(st,p,t,w,mv,e){const k='troop',v=e.kind||'spear',G=pose3(k,'idle',0,t+(e.sd||0)*3,0,0);
  if(v==='shield')Object.assign(G,{aL:62,eL:74,tL:34,bL:4,cL:0,aR:-10,eR:70,py:14,sy:20,hy:-26,sl:14});
  if(v==='spear')Object.assign(G,{aR:26,eR:64,bR:16,tR:0,aL:44,eL:66,g:0});
  if(v==='gun')Object.assign(G,{aR:36,eR:128,bR:34,tR:30,aL:30,eL:60});
  if(v==='flag')Object.assign(G,{aR:70,eR:34,bR:20,tR:0,aL:-8,eL:84,bL:34});
  let o=G;const arms=['aL','eL','tL','bL','aR','eR','tR','bR','cL','cR'];
  if(st==='move'&&mv>.05){const r=runPose(k,w/TAU,min(1,mv));o={...G,...r};const keep=v==='shield'?['aL','eL','tL','bL']:v==='spear'?['aR','eR','bR','tR']:v==='gun'?['aR','eR','bR','tR']:v==='flag'?['aR','eR','bR','tR']:[];for(const n of keep)o[n]=G[n];if(v==='shield'){o.sy=r.sy*.4+16;o.hy=-18}}
  else if(st==='tell'){const q=ez(p*1.5);const T=v==='shield'?{aL:40,eL:104,sy:44,py:18,lL:34,kL:60,lR:-14,kR:44,sl:2,z:-34}:v==='gun'?{sl:16,lL:58,kL:88,lR:-6,kR:92,nR:50,aR:40,eR:130}:v==='flag'?{sl:-14,aR:150,eR:14,hl:-14}:{aR:-46,eR:112,sy:-46,py:-18,lL:36,kL:62,lR:4,kR:48,sl:10,z:-36,sq:-.05};o=lerpP(G,{...G,...T},q)}
  else if(st==='atk'){const T=v==='shield'?{aL:84,eL:20,sy:-34,py:-14,lL:66,kL:60,lR:-46,kR:12,nR:36,sl:34,pl:12,z:40}:v==='gun'?{sl:-6,lL:58,kL:88,lR:-6,kR:92,nR:50,aR:40,eR:130,z:-18}:v==='flag'?{sl:-18,aR:172,eR:4,hl:-20}:{aR:120,eR:2,xR:.25,sy:16,py:8,lL:68,kL:62,lR:-50,kR:8,nR:38,sl:22,pl:10,z:70,aL:-34,eL:60,hy:-12};o=lerpP(G,{...G,...T},kf(p,[[0,.5],[.12,1.04],[.6,.96],[1,0]]))}
  else if(st==='stun'){o={...G,sl:28,hl:24+6*S(t*6),hy:26*S(t*4),sr:9*S(t*4),aR:-6,aL:-6,eR:20,eL:20,kR:44,kL:52,lR:12,lL:24}}
  else if(st==='dead')o=pose3(k,'down',p,t,0,0);
  else if(st==='jump'){o={...G,sl:20,lL:62,kL:100,lR:20,kR:104,nR:40,aR:120,eR:40,aL:-30,eL:50}}
  return st==='dead'||st==='jump'||st==='move'&&mv>.05?o:plant(k,o)}
const lerpP=(a,b,t)=>{const o={};for(const k in a)o[k]=mix(a[k]||0,b[k]||0,t);for(const k in b)if(!(k in a))o[k]=b[k]*t;return o};
