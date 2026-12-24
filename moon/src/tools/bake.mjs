import{writeFileSync}from'fs';import*as L from'../js/level.js';import{buildProps}from'../js/props.js';import{LM,pack}from'../js/lightmap.js';
const ZN=+process.argv[2]||1;L.use(ZN);const D='/home/claude/work/bake'+(ZN>1?ZN:'')+'/',F=(n,a)=>writeFileSync(D+n,Buffer.from(new Float32Array(a).buffer));
const ALB={terrazzo:[.33,.31,.28],wood:[.26,.15,.075],vinyl:[.32,.36,.34],tile:[.045,.048,.052],wtile:[.42,.43,.42],paint:[.38,.35,.29],panel:[.33,.19,.09],brick:[.17,.08,.055],ceil:[.42,.42,.40],slat:[.10,.09,.08],trim:[.14,.08,.04]};
const Q=L.buildQuads(),R=pack(Q),T=[],add=(o,s,k)=>o.map((v,i)=>v+s[i]*k);
for(const q of Q){const a=q.o,b=add(a,q.u,1),d=add(a,q.v,1),c=add(b,q.v,1),k=ALB[q.m];T.push(...a,...b,...c,...k,...a,...c,...d,...k)}
const P=buildProps(),lin=v=>Math.min(.8,v**2.2*.75);for(let i=0;i<P.i.length;i+=3){const t=[P.i[i],P.i[i+1],P.i[i+2]];for(const j of t)T.push(P.p[j*3],P.p[j*3+1],P.p[j*3+2]);T.push(lin(P.c[t[0]*3]),lin(P.c[t[0]*3+1]),lin(P.c[t[0]*3+2]))}
for(const d of L.DOORS){const w=d.w/2,y=d.y,b=(x0,z0,x1,z1)=>{for(const[p,q]of[[[x0,z0],[x1,z1]]])T.push(p[0],y,p[1],q[0],y,q[1],q[0],y+2.2,q[1],.22,.12,.06,p[0],y,p[1],q[0],y+2.2,q[1],p[0],y+2.2,p[1],.22,.12,.06)};d.ax==='x'?b(d.p-w,d.c,d.p+w,d.c):b(d.c,d.p-w,d.c,d.p+w)}
F('tris.bin',T);F('lamps.bin',L.LAMPS.flatMap(l=>[l[0],l[1],l[2],...l[3],l[4]]));
const X=[],idx=[];Q.forEach((q,i)=>{const r=R[i],n=[q.u[1]*q.v[2]-q.u[2]*q.v[1],q.u[2]*q.v[0]-q.u[0]*q.v[2],q.u[0]*q.v[1]-q.u[1]*q.v[0]],l=Math.hypot(...n);n.forEach((v,k)=>n[k]=v/l);const ct=[0,1,2].map(k=>q.o[k]+q.u[k]/2+q.v[k]/2+n[k]*.2),cl=(v,a,b)=>Math.min(b,Math.max(a,v)),fl=!L.SOLO&&ct[1]>L.FH-.05?1:0;
 // keep samples just inside the room that this face belongs to, so nothing is taken from behind a wall
 const rc=q.m==='trim'?null:L.RECTS.find(t=>t[0]===fl&&ct[0]>=t[2]&&ct[0]<t[4]&&ct[2]>=t[3]&&ct[2]<t[5]),wall=Math.abs(n[1])<.5,B=rc&&rc.slice(2);
 for(let y=0;y<r.h;y++)for(let x=0;x<r.w;x++){let a=Math.min(.996,Math.max(.004,(x-.5)/(r.w-2))),b=Math.min(.996,Math.max(.004,(y-.5)/(r.h-2)));if(r.f)[a,b]=[b,a];let p=[0,1,2].map(k=>q.o[k]+q.u[k]*a+q.v[k]*b);if(B&&q.o[1]<7.2&&q.o[1]>-.01&&!(L.TALL[rc[1]]&&q.o[1]>3)){const e=.115,op=(a,c)=>false;p=[Math.abs(n[0])>.5?p[0]:cl(p[0],B[0]+e,B[2]-e),wall?cl(p[1],.012+(fl?L.FH*(p[1]>=L.FH?1:0):0),1e9):p[1],Math.abs(n[2])>.5?p[2]:cl(p[2],B[1]+e,B[3]-e)]}X.push(...p,...n);idx.push(i,r.x+x,r.y+y)}});
F('lux.bin',X);writeFileSync(D+'luxi.bin',Buffer.from(new Int32Array(idx).buffer));writeFileSync(D+'rects.json',JSON.stringify(R));
const VX=[];for(let i=0;i<P.p.length;i+=3)VX.push(P.s[i]+P.n[i]*.008,Math.max(.02,P.s[i+1]+P.n[i+1]*.008),P.s[i+2]+P.n[i+2]*.008,P.n[i],P.n[i+1],P.n[i+2]);F('vtx.bin',VX);
const PR=[];for(const y of[1.0,L.FH+1.0])for(let z=0;z<L.PROBE.nz;z++)for(let x=0;x<L.PROBE.nx;x++)for(const n of[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])PR.push(x+.5,y,z+L.PROBE.z0,...n);F('prb.bin',PR);
console.log('tris',T.length/12,'lux',X.length/6,'vtx',VX.length/6,'probe',PR.length/6,'density',LM.D,'rows',LM.used);
