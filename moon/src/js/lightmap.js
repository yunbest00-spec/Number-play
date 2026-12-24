// chart packing shared by the baker and the game: every architectural quad gets its own rectangle
export const LM={W:2048,H:2048,D:21};
/** the scale is lowered step by step when a zone does not fit */
export function pack(Q){for(let D=21;;D--){const r=pack1(Q,D);if(r)return r}}
function pack1(Q,D){const dn=q=>D*(q.d?q.d:q.o[1]>7?.3:q.m==='ceil'||q.m==='slat'?.5:1),R=Q.map((q,i)=>({i,w:Math.max(2,Math.ceil(Math.hypot(...q.u)*dn(q)))+2,h:Math.max(2,Math.ceil(Math.hypot(...q.v)*dn(q)))+2})),out=[];
 for(const r of R){r.f=r.h>r.w;if(r.f)[r.w,r.h]=[r.h,r.w]}R.sort((a,b)=>b.h-a.h||b.w-a.w);
 const sh=[];let top=0;for(const r of R){let s=sh.find(s=>s.h>=r.h&&s.h<=r.h*1.6+3&&s.x+r.w<=LM.W);if(!s){s={y:top,h:r.h,x:0};top+=r.h;sh.push(s)}r.x=s.x;r.y=s.y;s.x+=r.w;out[r.i]=r}
 if(top>LM.H)return null;LM.used=top;LM.D=D;return out}
// lightmap uv of a corner (a,b in 0..1 along u and v)
export function lmuv(r,a,b){if(r.f)[a,b]=[b,a];return[(r.x+1+a*(r.w-2))/LM.W,1-(r.y+1+b*(r.h-2))/LM.H]}
