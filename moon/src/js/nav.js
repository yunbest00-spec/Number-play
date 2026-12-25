// Collision, ground, sight lines and path finding on two storeys. No three.js here, so it also runs in the node tests.
import*as L from'./level.js';
const{FH,ground,floorOf}=L,C=.4,B=4;let W=122,H=117,X0=0,Z0=6,N=W*H,BW,BH,bk,DB=[];
export let BOX=[],doorBox={};                             // doorBox: id -> box, removed while the door is open
const near=(x,z)=>bk[Math.max(0,Math.min(BH-1,Math.floor((z-Z0)/B)+1))*BW+Math.max(0,Math.min(BW-1,Math.floor((x-X0)/B)+1))];
/** push a standing circle out of walls and furniture. p = {x,y,z} is changed in place; returns what was touched */
export function collide(p,r=.27,h=1.35,skip){let hit=null;for(let n=0;n<3;n++){let any=false;const T=(b)=>{if(b.y1<p.y+.32||b.y0>p.y+h||b===skip)return;const x=Math.max(b.x0,Math.min(b.x1,p.x)),z=Math.max(b.z0,Math.min(b.z1,p.z));let dx=p.x-x,dz=p.z-z,d=Math.hypot(dx,dz);if(d>=r)return;any=true;hit=b;if(d>1e-4){const k=(r-d)/d;p.x+=dx*k;p.z+=dz*k}else{const a=p.x-b.x0,c=b.x1-p.x,e=p.z-b.z0,f=b.z1-p.z,m=Math.min(a,c,e,f);if(m===a)p.x=b.x0-r;else if(m===c)p.x=b.x1+r;else if(m===e)p.z=b.z0-r;else p.z=b.z1+r}};for(const b of near(p.x,p.z))T(b);for(const b of DB)if(b.on)T(b);if(!any)break}return hit}
const slab=(b,o,d,m)=>{let t0=0,t1=m;for(const k of['x','y','z']){const lo=b[k+'0'],hi=b[k+'1'];if(Math.abs(d[k])<1e-9){if(o[k]<lo||o[k]>hi)return Infinity;continue}let a=(lo-o[k])/d[k],c=(hi-o[k])/d[k];if(a>c)[a,c]=[c,a];if(a>t0)t0=a;if(c<t1)t1=c;if(t0>t1)return Infinity}return t0};
/** free distance along a ray, at most m. tall = ignore low furniture. The storey slab counts as an obstacle */
export function ray(o,d,m,tall,skip){let t=m;for(const b of BOX){if(b===skip)continue;if(tall&&b.k!=='wall'&&b.y1-b.y0<1.5)continue;const s=slab(b,o,d,t);if(s<t)t=s}for(const b of DB)if(b.on){const s=slab(b,o,d,t);if(s<t)t=s}
 if(Math.abs(d.y)>1e-6)for(const y of L.SKY?[]:[FH-.68,FH,FH+3.18]){const s=(y-o.y)/d.y;if(s>0&&s<t){const x=o.x+d.x*s,z=o.z+d.z*s;if(y>FH+1||!CO.some(h=>x>h[0]&&x<h[2]&&z>h[1]&&z<h[3]))t=s}}return t}
/** all = low furniture hides as well (for a child who is down) */
export function sees(a,b,skip,all){const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,l=Math.hypot(dx,dy,dz);if(l<.01)return true;return ray(a,{x:dx/l,y:dy/l,z:dz/l},l,!all,skip)>=l-.02}
/** curtains one can walk through, but not look through */
let VE=[];export const veiled=(a,b)=>{for(const v of VE){const s=Math.sin(v.r),c=Math.cos(v.r),p=(a.x-v.x)*s+(a.z-v.z)*c,q=(b.x-v.x)*s+(b.z-v.z)*c;if(p*q>=0)continue;const t=p/(p-q),y=a.y+(b.y-a.y)*t;if(y<v.y0||y>v.y1)continue;const x=a.x+(b.x-a.x)*t-v.x,z=a.z+(b.z-a.z)*t-v.z;if(Math.abs(x*c-z*s)<v.w)return true}return false};
/** low furniture a child can get down behind: high enough for her back, low enough for him to look over */
export let LOW=[];
const cross=(b,a,p)=>{const x=p.x-a.x,z=p.z-a.z;let t0=0,t1=1;for(const[o,d,lo,hi]of[[a.x,x,b.x0,b.x1],[a.z,z,b.z0,b.z1]]){if(Math.abs(d)<1e-9){if(o<lo||o>hi)return false;continue}let u=(lo-o)/d,v=(hi-o)/d;if(u>v)[u,v]=[v,u];if(u>t0)t0=u;if(v<t1)t1=v;if(t0>t1)return false}return true};
/** the pieces next to p, the nearest first: [distance, box] */
export function beside(p,r=.86){const o=[];for(const b of LOW){if(Math.abs(b.y0-p.y)>.16)continue;const dx=Math.max(b.x0-p.x,0,p.x-b.x1),dz=Math.max(b.z0-p.z,0,p.z-b.z1);if(dx>r||dz>r)continue;const d=Math.hypot(dx,dz);if(d<r)o.push([d,b])}return o.length>1?o.sort((a,b)=>a[0]-b[0]):o}
/** the piece she has her back to, when it stands between her and somebody at the place from. Down behind it she cannot be seen from there, however near he is */
export function shield(from,p,r=.86){for(const[,b]of beside(p,r))if(cross(b,from,p))return b;return null}
// ---- grid: two layers of heights, NaN where nobody can stand
let HT,G,FR,ST,hk,CO=[],run=0;export const locked=new Set();let doorCell=new Map();
/** reads the zone that level.js has switched to */
export function build(){const g=L.GRID;W=g.w;H=g.h;X0=g.x0;Z0=g.z0;N=W*H;BOX=L.buildCollision();VE=L.PROPS.filter(p=>p.t==='curt3').map(p=>({x:p.x,z:p.z,r:p.r||0,w:(p.w||2)/2,y0:p.y+.34,y1:p.y+2.16}));LOW=BOX.filter(b=>{const h=b.y1-b.y0;return b.k!=='wall'&&h>.68&&h<1.46&&(b.cur||Math.max(b.x1-b.x0,b.z1-b.z0)>=.9)});doorBox={};locked.clear();
 for(const d of L.DOORS){const w=d.w/2;doorBox[d.id]=d.ax==='x'?{x0:d.p-w,x1:d.p+w,z0:d.c-.09,z1:d.c+.09,y0:d.y,y1:d.y+2.3,k:'door',on:1,id:d.id}:{x0:d.c-.09,x1:d.c+.09,z0:d.p-w,z1:d.p+w,y0:d.y,y1:d.y+2.3,k:'door',on:1,id:d.id}}DB=Object.values(doorBox);
 // coarse buckets keep the per-frame collision cost flat
 BW=Math.ceil(W*C/B)+3;BH=Math.ceil(H*C/B)+3;bk=Array.from({length:BW*BH},()=>[]);
 for(const b of BOX)for(let i=Math.max(0,Math.floor((b.x0-.6-X0)/B)+1);i<=Math.min(BW-1,Math.floor((b.x1+.6-X0)/B)+1);i++)for(let j=Math.max(0,Math.floor((b.z0-.6-Z0)/B)+1);j<=Math.min(BH-1,Math.floor((b.z1+.6-Z0)/B)+1);j++)bk[j*BW+i].push(b);
 // where a look upwards is not stopped by a ceiling
 CO=[...L.HOLES,...L.USTAIR.map(t=>t.dir?[t.ox+1,t.oz-t.w/2,t.ox+t.d,t.oz+t.w/2]:[t.ox-t.w/2,t.oz+1,t.ox+t.w/2,t.oz+t.d]),...L.open().map(r=>r.slice(2)),...(L.SOLO?L.HOLES0:[])];
 HT=[new Float32Array(N).fill(NaN),new Float32Array(N).fill(NaN)];
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const x=X0+(i+.5)*C,z=Z0+(j+.5)*C;for(const[l,r,f]of L.SURF)if(x>=r[0]&&x<=r[2]&&z>=r[1]&&z<=r[3]){const h=f(x,z),a=HT[l],k=j*W+i;if(!(a[k]>=h))a[k]=h}
  for(let l=0;l<2;l++){const k=j*W+i,h=HT[l][k];if(h!==h)continue;for(const b of near(x,z))if(b.y1>h+.35&&b.y0<h+1.5&&x>b.x0-.33&&x<b.x1+.33&&z>b.z0-.33&&z<b.z1+.33){HT[l][k]=NaN;break}}}
 doorCell=new Map();for(const d of L.DOORS){const w=d.w/2;for(let j=0;j<H;j++)for(let i=0;i<W;i++){const x=X0+(i+.5)*C,z=Z0+(j+.5)*C,b=doorBox[d.id];if(x>b.x0-.3&&x<b.x1+.3&&z>b.z0-.3&&z<b.z1+.3)doorCell.set((d.f*N)+j*W+i,d.id)}}
 G=new Float32Array(2*N);FR=new Int32Array(2*N);ST=new Uint32Array(2*N);hk=new Float32Array(2*N);run=0}
const cell=p=>{const i=Math.max(0,Math.min(W-1,Math.floor((p.x-X0)/C))),j=Math.max(0,Math.min(H-1,Math.floor((p.z-Z0)/C)));let best=-1,bd=1e9;for(let r=0;r<5&&best<0;r++)for(let b=-r;b<=r;b++)for(let a=-r;a<=r;a++){if(Math.max(Math.abs(a),Math.abs(b))!==r)continue;const x=i+a,y=j+b;if(x<0||y<0||x>=W||y>=H)continue;for(let l=0;l<2;l++){const k=y*W+x,h=HT[l][k];if(h!==h||Math.abs(h-p.y)>.9)continue;const d=Math.hypot(a,b)+Math.abs(h-p.y);if(d<bd){bd=d;best=l*N+k}}}return best};
export const pos=n=>{const l=n>=N?1:0,k=n-l*N;return{x:X0+(k%W+.5)*C,y:HT[l][k],z:Z0+((k/W|0)+.5)*C}};
const heap=[];
function push(n){heap.push(n);let i=heap.length-1;while(i){const p=(i-1)>>1;if(hk[heap[p]]<=hk[n])break;heap[i]=heap[p];i=p}heap[i]=n}
function pop(){const t=heap[0],n=heap.pop(),L=heap.length;if(L){let i=0;for(;;){let c=2*i+1;if(c>=L)break;if(c+1<L&&hk[heap[c+1]]<hk[heap[c]])c++;if(hk[heap[c]]>=hk[n])break;heap[i]=heap[c];i=c}heap[i]=n}return t}
const DI=[1,-1,0,0,1,1,-1,-1],DJ=[0,0,1,-1,1,-1,1,-1];
const ok=(n)=>{if(HT[n>=N?1:0][n%N]!==HT[n>=N?1:0][n%N])return false;const d=doorCell.get(n);return!(d&&locked.has(d))};
function step(n,d){const l=n>=N?1:0,k=n-l*N,i=k%W+DI[d],j=(k/W|0)+DJ[d];if(i<0||j<0||i>=W||j>=H)return-1;const h=HT[l][k],m=j*W+i;for(const q of[l,1-l]){const g=HT[q][m];if(g===g&&Math.abs(g-h)<.42&&ok(q*N+m))return q*N+m}return-1}
/** list of points from a to b, or null */
export function path(a,b,max=26000){const s=cell(a),t=cell(b);if(s<0||t<0)return null;run++;heap.length=0;const T=pos(t);const hh=n=>{const p=pos(n);return Math.hypot(p.x-T.x,p.z-T.z)+Math.abs(p.y-T.y)*2.2};G[s]=0;FR[s]=-1;ST[s]=run;hk[s]=hh(s);push(s);let c=0;const done=new Uint8Array(0);
 while(heap.length&&c++<max){const n=pop();if(n===t)break;const g=G[n];for(let d=0;d<8;d++){const m=step(n,d);if(m<0)continue;if(d>3){const p=step(n,DI[d]>0?0:1),q=step(n,DJ[d]>0?2:3);if(p<0||q<0)continue}const e=g+(d>3?.566:.4);if(ST[m]===run&&G[m]<=e+1e-4)continue;ST[m]=run;G[m]=e;FR[m]=n;hk[m]=e+hh(m);push(m)}}
 if(ST[t]!==run)return null;const r=[];for(let n=t;n>=0;n=FR[n])r.push(pos(n));r.reverse();const o=[];let i=0;while(i<r.length-1){let j=Math.min(r.length-1,i+14);for(;j>i+1;j--)if(straight(r[i],r[j]))break;o.push(r[j]);i=j}return o.length?o:[r[r.length-1]]}
/** the nearest place that test() likes, by foot from a. cost(p) = what a step there costs on top. Answers the points of the way, or null */
export function flee(a,test,cost,max=16000){const s=cell(a);if(s<0)return null;run++;heap.length=0;G[s]=0;FR[s]=-1;ST[s]=run;hk[s]=0;push(s);let c=0,t=-1;
 while(heap.length&&c++<max){const n=pop(),g=G[n];if(hk[n]<g-1e-4)continue;if(test(pos(n))){t=n;break}for(let d=0;d<8;d++){const m=step(n,d);if(m<0)continue;if(d>3){const p=step(n,DI[d]>0?0:1),q=step(n,DJ[d]>0?2:3);if(p<0||q<0)continue}const e=g+(d>3?.566:.4)+(cost?cost(pos(m)):0);if(ST[m]===run&&G[m]<=e+1e-4)continue;ST[m]=run;G[m]=e;FR[m]=n;hk[m]=e;push(m)}}
 if(t<0)return null;const r=[];for(let n=t;n>=0;n=FR[n])r.push(pos(n));r.reverse();const o=[];let i=0;while(i<r.length-1){let j=Math.min(r.length-1,i+14);for(;j>i+1;j--)if(straight(r[i],r[j]))break;o.push(r[j]);i=j}return o.length?o:[r[r.length-1]]}
export function straight(a,b){if(Math.abs(a.y-b.y)>.05&&Math.abs(a.x-b.x)>.05&&Math.abs(a.z-b.z)>.05)return false;const d=Math.hypot(b.x-a.x,b.z-a.z),n=Math.ceil(d/.2);let y=a.y;for(let i=1;i<=n;i++){const t=i/n,x=a.x+(b.x-a.x)*t,z=a.z+(b.z-a.z)*t,c=Math.floor((z-Z0)/C)*W+Math.floor((x-X0)/C);let g=NaN;for(let l=0;l<2;l++){const h=HT[l][c];if(h===h&&Math.abs(h-y)<.42&&ok(l*N+c))g=h}if(g!==g)return false;y=g}return true}
export const reach=(a,b)=>{const p=path(a,b);if(!p)return Infinity;let d=0,q=a;for(const n of p){d+=Math.hypot(n.x-q.x,n.z-q.z);q=n}return d};
/** a free standing place near p */
export const snap=p=>{const n=cell(p);return n<0?null:pos(n)};
export function randomSpot(rnd,ok2){for(let t=0;t<400;t++){const l=rnd()<.5?0:1,k=rnd()*N|0,h=HT[l][k];if(h!==h)continue;const p=pos(l*N+k);if(!ok2||ok2(p))return p}return null}
export{ground,floorOf};export const tread=L.tread;
build();
