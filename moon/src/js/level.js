// The school as pure data and geometry rules: shared by the game, the path finder and the light baker.
// metres: x east, z south, y up. One storey is FH high, ceilings hang at CH. The house is loaded in zones of two storeys (zones.js).
import{ZONES,NAMES}from'./zones.js';import{FOOT2}from'./props2.js';import{FOOT3}from'./props3.js';import{FOOT4}from'./props4.js';export{NAMES};
export const FH=3.9,CH=3.2;
export let ZID=0,BASE=0,TOP=0,FL0=1,RECTS,HOLES,HOLES0,TALL,WOOD,ATR,YARD,FLOORS,USTAIR,SURF=[],DOORS,DUMMY,SHUT,OPEN,WINS,WALLS,PROPS,SIGNS,SAVES,LAMPS,CEIL,GLOWS,SPOTS,START,LIFT,LABELS,WAKE,GRID,PROBE,TRAPS,BOXES,SOLO,SKY,HOOK,MAT={},FLN=null,LOCK=null,CARS=null;
const made={};
/** furniture a child fits into, under or behind, besides the lockers, stalls and beds: how many of a kind in one room */
const HIDES={podium:2,table:3,lunch:4,otable:2,lab:2,counter:2,servery:1,cabinet:2,stand:1,vent:1,bikes:1,crate:1};
/** switches to another part of the school; everything below answers for that part from then on */
export function use(id){const z=made[id]=made[id]||ZONES[id]();ZID=id;
 BASE=z.BASE||0;TOP=z.TOP;FL0=z.FL0;RECTS=z.RECTS;HOLES=z.HOLES||[];HOLES0=z.HOLES0||[];TALL=z.TALL||{};WOOD=z.WOOD||null;ATR=z.ATR||null;YARD=z.YARD||[];FLOORS=z.FLOORS||{};USTAIR=z.USTAIR||[];DOORS=z.DOORS;DUMMY=z.DUMMY;SHUT=z.SHUT;OPEN=z.OPEN;WINS=z.WINS;WALLS=z.WALLS;PROPS=z.PROPS;SIGNS=z.SIGNS;SAVES=z.SAVES;LAMPS=z.LAMPS;CEIL=z.CEIL;GLOWS=z.GLOWS||[];SPOTS=z.SPOTS;START=z.START;LIFT=z.LIFT;LABELS=z.LABELS;WAKE=z.WAKE;GRID=z.GRID;PROBE=z.PROBE;TRAPS=z.TRAPS;BOXES=z.BOXES||[];SOLO=!!z.SOLO;SKY=!!z.SKY;HOOK=z.HOOK||{};MAT=z.MAT||{};FLN=z.FLN||null;LOCK=z.LOCK||null;CARS=z.CARS||null;
 {const c={};for(const p of PROPS)if(p.hide==null&&HIDES[p.t]){const k=p.f+(roomAt(p.f,p.x,p.z)||'')+p.t;p.hide=(c[k]=(c[k]||0)+1)<=HIDES[p.t]?2:0}}
 SURF=[];const sf=(l,r,f)=>SURF.push([l,r,f]);let C0=HOLES0;
 for(const r of RECTS)if(r[0]===0&&r[1]!=='sa'&&r[1]!=='sc'){let L=WOOD?cut(r.slice(2),WOOD):[r.slice(2)];for(const h of C0)L=L.flatMap(a=>cut(a,h));for(const a of L)sf(0,a,()=>0)}
 for(const r of RECTS)if(r[0]===1&&r[1]!=='sa'&&r[1]!=='sc'){let L=[r.slice(2)];for(const h of HOLES)L=L.flatMap(a=>cut(a,h));for(const a of L)sf(1,a,()=>FH)}
 if(WOOD)SURF.push([0,WOOD,(x,z)=>FH*Math.min(1,Math.max(0,(35.6-z)/8.6)),FH/24]);
 for(const t of USTAIR){const w=t.w/2,H=FH/2,k=(b)=>Math.min(1,Math.max(0,(b-1)/(t.e-1)));
  SURF.push([0,uRect(t,-w,0,w,1),()=>0],[0,uRect(t,0,1,w,t.e),(x,z)=>H*k(loc(t,x,z)[1]),H/12],[0,uRect(t,-w,t.e,w,t.d),()=>H],[1,uRect(t,-w,1,0,t.e),(x,z)=>FH-H*k(loc(t,x,z)[1]),H/12],[1,uRect(t,-w,0,w,1),()=>FH])}
 for(const s of z.SURFX||[])SURF.push(s);return z}
export const roomAt=(f,x,z)=>{for(const r of RECTS)if(r[0]===f&&x>=r[2]&&x<r[4]&&z>=r[3]&&z<r[5])return r[1];return null};
export const floorOf=y=>!SOLO&&y>FH*.55?1:0;
export const roomOf=p=>roomAt(floorOf(p.y),p.x,p.z);
const inR=(r,x,z,e=0)=>x>=r[0]-e&&x<=r[2]+e&&z>=r[1]-e&&z<=r[3]+e;
// U shaped stairs (USTAIR). origin = middle of the entrance edge, dir: 0 = runs south (+z), 1 = runs east (+x); flight 1 on the local +x side
const loc=(t,x,z)=>t.dir?[t.oz-z,x-t.ox]:[x-t.ox,z-t.oz];      // -> local x (flight side), local z (depth)
const wor=(t,a,b)=>t.dir?[t.ox+b,t.oz-a]:[t.ox+a,t.oz+b];
const uRect=(t,a0,b0,a1,b1)=>{const p=wor(t,a0,b0),q=wor(t,a1,b1);return[Math.min(p[0],q[0]),Math.min(p[1],q[1]),Math.max(p[0],q[0]),Math.max(p[1],q[1])]};
export function cut(a,h){const[x0,z0,x1,z1]=a,[p,q,r,s]=h;if(p>=x1-1e-6||r<=x0+1e-6||q>=z1-1e-6||s<=z0+1e-6)return[a];const o=[];if(q>z0)o.push([x0,z0,x1,q]);if(s<z1)o.push([x0,s,x1,z1]);const c=Math.max(z0,q),d=Math.min(z1,s);if(p>x0)o.push([x0,c,p,d]);if(r<x1)o.push([r,c,x1,d]);return o}
/** rooms under the open sky */
export const open=()=>RECTS.filter(r=>CM(r[1])==='none');
/** highest ground not more than a step above y; -1 when there is none */
export function ground(x,z,y,up=.5){let b=-1;for(const[,r,f]of SURF)if(inR(r,x,z,.001)){const h=f(x,z);if(h<=y+up&&h>b)b=h}return b}
/** where a sole comes to rest: like ground, but on stairs it is the top of the step and not the slope the body follows.
 *  o gets: d = depth of the step (0 = no stairs here), x,z = its middle, ux,uz = the way up */
export function tread(x,z,y,o){let b=-1,q=null;for(const s of SURF)if(inR(s[1],x,z,.001)){const h=s[2](x,z);if(h<=y+.5&&h>b){b=h;q=s}}if(o)o.d=0;if(b<y-.62)return y;if(!q||!q[3])return b;
 const f=q[2],st=q[3],e=.04,gx=(f(x+e,z)-f(x-e,z))/(2*e),gz=(f(x,z+e)-f(x,z-e))/(2*e),m=Math.hypot(gx,gz),i=Math.max(1,Math.ceil(b/st-.04));if(o&&m>.2){o.d=st/m;const k=((i-.5)*st-b)/(m*m);o.x=x+gx*k;o.z=z+gz*k;o.ux=gx/m;o.uz=gz/m}return i*st}
const holesOf=w=>[...DOORS.filter(d=>d.f===w.f&&d.ax===w.ax&&Math.abs(d.c-w.c)<.01).map(d=>({a:d.p-d.w/2,b:d.p+d.w/2,y0:0,y1:2.25,k:'door'})),...OPEN.filter(o=>o[0]===w.f&&o[1]===w.ax&&Math.abs(o[2]-w.c)<.01).map(o=>({a:o[3]-o[4]/2,b:o[3]+o[4]/2,y0:0,y1:o[5],k:'open'})),...WINS.filter(o=>o[0]===w.f&&o[1]===w.ax&&Math.abs(o[2]-w.c)<.01&&o[7]!=='dark').map(o=>({a:o[3],b:o[4],y0:o[5],y1:o[6],k:o[7]}))].filter(g=>g.b>w.a&&g.a<w.b).sort((a,b)=>a.a-b.a);
// ---- collision boxes {x0,z0,x1,z1,y0,y1,k}
export const FOOT={desk:[.68,.48,.74],chair:[.4,.4,.8],podium:[.7,.5,1.1],cubby:[.8,.42,1],locker:[.62,.56,1.95],sinks:[4.2,.62,.85],bucket:[.32,.32,.3],bed:[1,2.05,.6],curtain:[.08,2.1,2.1],cabinet:[1.1,.45,1.9],scale:[.4,.4,1.4],table:[1.7,.9,.76],stool:[.34,.34,.48],easel:[.6,.5,1.5],bust:[.4,.4,1.5],shelf:[3,.4,1.9],wbook:[4,.62,1.75],low:[4,.42,.95],half:[1.8,.52,1.06],rtable:[1.1,1.1,.45],otable:[1.9,1,.72],counter:[2.6,.7,1],trophy:[1.6,.45,1.9],sofa:[1.9,.8,.8],plant:[.45,.45,1.3],vend:[1,.8,1.85],lunch:[3.2,1.5,.76],servery:[4,.8,1],bin:[.5,.5,.8],ext:[.26,.26,.6],bench:[1.7,.42,.45],fount:[1.8,.5,.95],pillar:[.62,.62,3.9],rail:[4,.1,1.15],trays:[1.5,.5,1.2],cart:[.9,.5,1],cseat:[1.2,.9,1.2],stall:[0,0,0],
 vault:[1,.66,1.16],mats:[1.95,1.2,.7],roll:[1.85,1.65,.8],balls:[1.2,.75,.95],folds:[.5,.95,.95],lonely:[.45,.45,.85],lab:[2.4,1.05,.85],jars:[1.5,.45,1.9],bones:[.5,.5,1.75],piano:[1.5,.75,1.25],mstand:[.4,.35,1.2],drum:[.75,.75,.85],vent:[1.3,.8,1.3],tank:[2.4,2.4,2.8],bed2:[2.2,.8,.45],shed:[2.6,2.0,2.4],stand:[4.4,2.6,1.15],goal:[4.2,.3,2.1],hedge:[3,1.0,1.1],pipes:[2.6,1.7,1.5],slide:[.9,3.2,1.9],jungle:[1.9,1.9,1.9],hbar:[3.6,.16,1.9],swing:[3.4,.5,2.2],bikes:[3.6,1.4,1.05],taps:[2.6,.6,.95],crate:[.9,.7,.7],stump:[.95,.95,.55],...FOOT2,...FOOT3,...FOOT4};
export function buildCollision(){
 const B=[],add=(f,x0,z0,x1,z1,h=3.9,k='wall',y=f*FH,o)=>B.push({x0:Math.min(x0,x1),z0:Math.min(z0,z1),x1:Math.max(x0,x1),z1:Math.max(z0,z1),y0:y,y1:y+h,k,...o});
 for(const w of WALLS){let p=w.a;const X=w.ax==='x';for(const g of[...holesOf(w).filter(h=>h.k==='door'||h.k==='open'),{a:w.b,b:w.b}]){if(g.a>p+.01)X?add(w.f,p,w.c-.1,g.a,w.c+.1):add(w.f,w.c-.1,p,w.c+.1,g.a);p=Math.max(p,g.b)}}
 for(const s of SHUT)s[1]==='x'?add(s[0],s[3]-s[4]/2-.1,s[2]-.15,s[3]+s[4]/2+.1,s[2]+.05):add(s[0],s[2]-.15,s[3]-s[4]/2-.1,s[2]+.05,s[3]+s[4]/2+.1);
 for(const b of BOXES)add(...b);
 // the grand stairs: solid sides, open at the bottom only
 if(WOOD){add(0,19.3,27,19.5,35.5,4.9);add(0,27.9,27,28.1,35.5,4.9)}
 for(const t of USTAIR){const w=t.w/2;const b=(a0,b0,a1,b1,y,h)=>{const r=uRect(t,a0,b0,a1,b1);add(0,...r,h,'wall',y)};b(-w,1,-.0,1.12,0,3.0);b(-.06,1,.06,t.e,0,4.9);b(0,.96,w,1.06,FH,3)}
 for(const[,f,x,z,r]of SAVES){const s=Math.abs(Math.sin(r))>.5,w=s?.21:.31,d=s?.31:.21;add(f,x-w,z-d,x+w,z+d,.76,'prop')}
 for(const p of PROPS){const y=p.y;if(p.t==='stall'){const x=p.x,z=p.z;add(p.f,x-.75,z-.95+.2,x-.70,z+.95,2.1,'prop');if(p.k===3)add(p.f,x-.78-.0,z-.75,x-.73,z+.95,2.1,'prop');if(p.k===0)add(p.f,x+.70,z-.75,x+.75,z+.95,2.1,'prop');add(p.f,x-.3,z+.3,x+.3,z+.95,.5,'prop');continue}
  if(p.t==='curve'){for(let i=0;i<13;i++){const a=Math.PI+.18+i*(Math.PI-.36)/12,q=p.r;const lx=Math.cos(a)*p.R,lz=Math.sin(a)*p.R,x=p.x+lx*Math.cos(q)+lz*Math.sin(q),z=p.z-lx*Math.sin(q)+lz*Math.cos(q);add(p.f,x-.34,z-.34,x+.34,z+.34,.85,'prop',undefined,{cur:1})}continue}
  const f=FOOT[p.t];if(!f)continue;const w=p.w||f[0],d=f[1],c=Math.abs(Math.cos(p.r)),s=Math.abs(Math.sin(p.r)),W=w*c+d*s,Dd=w*s+d*c;add(p.f,p.x-W/2,p.z-Dd/2,p.x+W/2,p.z+Dd/2,f[2],p.hide?'hide':'prop',y+(p.up||0))}
 return B}
// ---- lightmapped quads: origin o, edges u,v (metres), material; normal = u x v; r = room rect used to keep samples inside
const FL={lib1:'vinyl',lib2:'vinyl',hall:'terrazzo',br:'terrazzo',cwl:'terrazzo',cwr:'terrazzo',cl2:'terrazzo',cr2:'terrazzo',cafe:'terrazzo',nurse:'vinyl',wc1:'tile',wc2:'tile',empty:'wood',art:'wood',sa:'terrazzo',sc:'terrazzo',lift:'vinyl',
 lib3:'wood',gym:'wood',br3:'terrazzo',cl3:'terrazzo',cr3:'terrazzo',r24:'wood',coun:'vinyl',wc3:'tile',cn4:'terrazzo',sci1:'vinyl',sci2:'vinyl',club:'vinyl',br4:'terrazzo',noname:'vinyl',cl4:'terrazzo',cr4:'terrazzo',r44:'wood',r31:'wood',wc4:'tile',
 cn5:'terrazzo',art5:'wood',terr:'terrazzo',music:'wood',council:'vinyl',br5:'terrazzo',cook:'vinyl',cl5:'terrazzo',r52:'wood',r51:'wood',wc5:'tile',cr5:'terrazzo',r61:'wood'};
const WL={wc3:'wtile',wc4:'wtile',wc5:'wtile',lib3:'panel',gym:'panel',br3:'panel',br4:'panel',br5:'panel',music:'panel',terr:'brick',sci1:'paint',wc1:'wtile',wc2:'wtile',hall:'panel',br:'panel',lib1:'panel',lib2:'panel',cafe:'brick',lift:'trim'},CL={lib3:'slat',br3:'slat',br4:'slat',br5:'slat',music:'slat',terr:'none',lib1:'slat',lib2:'slat',hall:'slat',br:'slat',cafe:'slat'};
const FM=k=>(MAT[k]||[])[0]||FL[k]||'terrazzo',WM=k=>(MAT[k]||[])[1]||WL[k]||'paint',CM=k=>(MAT[k]||[])[2]||CL[k]||'ceil';
const yard=(x,z)=>YARD.some(r=>x>r[0]&&x<r[2]&&z>r[1]&&z<r[3]);
export function buildQuads(){
 const Q=[],q=(o,u,v,m)=>Q.push({o,u,v,m});
 const flat=(r,y,m,up)=>up?q([r[0],y,r[3]],[r[2]-r[0],0,0],[0,0,r[1]-r[3]],m):q([r[0],y,r[1]],[r[2]-r[0],0,0],[0,0,r[3]-r[1]],m);
 for(const[f,id,...r]of RECTS){const y=f*FH;if(id==='sa'||id==='sc'){const t=USTAIR.find(t=>t.id===id),w=t.w/2;if(f===0)flat(uRect(t,-w,0,w,1),0,FM(id),1);else flat(r,FH+CH,'ceil',0);continue}
  let fl=[r],ce=[r];for(const h of HOLES){if(f===1)fl=fl.flatMap(a=>cut(a,h));else ce=ce.flatMap(a=>cut(a,h))}if(f===0){if(WOOD)fl=fl.flatMap(a=>cut(a,WOOD));for(const h of HOLES0)fl=fl.flatMap(a=>cut(a,h))}if((f===1||SOLO)&&ATR)ce=ce.flatMap(a=>cut(a,ATR));
  if(FLOORS[id])for(const[a,b,c,d,m]of FLOORS[id])flat([a,b,c,d],y,m,1);else for(const a of fl)flat(a,y,FM(id),1);
  if(TALL[id]){flat(r,y+TALL[id],'slat',0);continue}if(CM(id)!=='none')for(const a of ce)flat(a,y+CH,CM(id),0)}
 const T=.1,vert=(X,s,c,a,b,y0,y1,m)=>{if(b-a<.005||y1-y0<.005)return;const h=[0,y1-y0,0];X?s>0?q([a,y0,c],[b-a,0,0],h,m):q([b,y0,c],[a-b,0,0],h,m):s>0?q([c,y0,b],[0,0,a-b],h,m):q([c,y0,a],[0,0,b-a],h,m)};
 const K={q,flat,vert,T,Q};if(HOOK.ground)HOOK.ground(K);
 for(const w of WALLS){const X=w.ax==='x',B=w.f*FH,holes=holesOf(w);
  for(const s of[-1,1]){const cs=new Set([w.a,w.b]);const ed=r=>{if(X){cs.add(r[0]);cs.add(r[2])}else{cs.add(r[1]);cs.add(r[3])}};for(const r of RECTS)if(r[0]===w.f)ed(r.slice(2));if(w.f===0)HOLES.forEach(ed);
   const c=[...cs].filter(v=>v>=w.a-.001&&v<=w.b+.001).sort((a,b)=>a-b);
   for(let i=0;i<c.length-1;i++){const a=c[i],b=c[i+1];if(b-a<.02)continue;const m0=(a+b)/2,px=X?m0:w.c+s*.2,pz=X?w.c+s*.2:m0,k=roomAt(w.f,px,pz)||(yard(px,pz)?'yard':null);if(!k)continue;const vo=w.f===0&&(HOLES.some(h=>inR(h,px,pz))||k==='sa'||k==='sc'),H=TALL[k]&&w.f===0?CH:vo||k==='yard'?FH:CH,m=k==='yard'?'brick':WM(k),cc=w.c+s*T;
    let p=a;for(const h of holes.filter(h=>h.b>a&&h.a<b)){const ha=Math.max(a,h.a),hb=Math.min(b,h.b);vert(X,s,cc,p,ha,B,B+H,m);vert(X,s,cc,ha,hb,B,B+Math.min(h.y0,H),m);vert(X,s,cc,ha,hb,B+Math.min(h.y1,H),B+H,m);p=hb}vert(X,s,cc,p,b,B,B+H,m);
    // a room of several storeys: paint above the panels, with its own high windows
    if(TALL[k]&&w.f===0){let p=a;const Y=CH,Z=TALL[k];for(const h of holes.filter(h=>h.b>a&&h.a<b&&h.y1>Y)){const ha=Math.max(a,h.a),hb=Math.min(b,h.b);vert(X,s,cc,p,ha,Y,Z,'paint');vert(X,s,cc,ha,hb,Y,Math.max(Y,h.y0),'paint');vert(X,s,cc,ha,hb,h.y1,Z,'paint');p=hb}vert(X,s,cc,p,b,Y,Z,'paint')}}}
  for(const h of holes){const c0=w.c-T,c1=w.c+T,V=(o,u,v)=>q(o,u,v,'trim'),y0=B+h.y0,H=h.y1-h.y0;
   if(X){V([h.a,y0,c1],[0,0,-2*T],[0,H,0]);V([h.b,y0,c0],[0,0,2*T],[0,H,0]);V([h.a,y0+H,c0],[h.b-h.a,0,0],[0,0,2*T]);if(h.y0>.05)V([h.a,y0,c1],[h.b-h.a,0,0],[0,0,-2*T])}
   else{V([c0,y0,h.a],[2*T,0,0],[0,H,0]);V([c1,y0,h.b],[-2*T,0,0],[0,H,0]);V([c0,y0+H,h.a],[2*T,0,0],[0,0,h.b-h.a]);if(h.y0>.05)V([c0,y0,h.b],[2*T,0,0],[0,0,h.a-h.b])}}}
 if(HOOK.late)HOOK.late(K);
 for(const t of USTAIR){const w=t.w/2-.1,n=12,h=FH/2/n,d=(t.e-1)/n,ex=t.dir?[0,0,-1]:[1,0,0],ez=t.dir?[1,0,0]:[0,0,1],at=(a,y,b)=>{const p=wor(t,a,b);return[p[0],y,p[1]]},k=(v,s)=>v.map(c=>c*s),M='terrazzo';
  const up=(a0,b0,a1,b1,y,m)=>q(at(a0,y,b0),k(ez,b1-b0),k(ex,a1-a0),m),dn=(a0,b0,a1,b1,y,m)=>q(at(a0,y,b0),k(ex,a1-a0),k(ez,b1-b0),m),front=(a0,a1,b,y0,y1,m)=>q(at(a1,y0,b),k(ex,a0-a1),[0,y1-y0,0],m),back=(a0,a1,b,y0,y1,m)=>q(at(a0,y0,b),k(ex,a1-a0),[0,y1-y0,0],m),right=(a,b0,b1,y0,y1,m)=>q(at(a,y0,b1),k(ez,b0-b1),[0,y1-y0,0],m),left=(a,b0,b1,y0,y1,m)=>q(at(a,y0,b0),k(ez,b1-b0),[0,y1-y0,0],m);
  for(let i=0;i<n;i++){const y=h*(i+1),b=1+i*d;up(.06,b,w,b+d,y,M);front(.06,w,b,y-h,y,M);const Y=FH/2+y,c=t.e-i*d;up(-w,c-d,-.06,c,Y,M);back(-w,-.06,c,Y-h,Y,M)}
  up(-w,t.e,w,t.d-.1,FH/2,M);up(-w,.1,w,1,FH,M);dn(-w,.1,w,1,FH-.3,'ceil');back(.06,w,1,FH-.3,FH,'paint');front(-w,-.06,1,0,FH-.3,'paint');
  right(.06,1,t.e,0,FH+1,'paint');left(-.06,1,t.e,FH/2,FH+1,'paint');back(-.06,.06,t.e,FH/2,FH+1,'trim');front(-.06,.06,1,0,FH+1,'trim');up(-.06,1,.06,t.e,FH+1,'trim');
  {const a=at(.06,FH-.3,1),b=at(.06,FH*1.5-.3,t.e);q(a,k(ex,w-.06),b.map((v,i)=>v-a[i]),'ceil')}back(.06,w,t.e,FH*1.5-.3,FH+CH,'paint')}
 return Q}
use(1);
